"""Free, source-bound codebook parser. Earlier frozen parsers remain unchanged."""
import argparse
import json
from pathlib import Path
import re

import pdfplumber
from local_codebook import canonical, column_matches, csv_shape, intro_sentences, norm, sha

VERSION = '3.0-development'
CATEGORIES = {
    'row_unit': r'\b(?:each row|one row|one observation|each observation)\b',
    'time': r'\b(?:19\d\d|20\d\d|cohort|age|year)\b',
    'groups': r'\b(?:race|gender|percentile|quintile|quartile|parent)\b',
    'units': r'\b(?:dollars|percent|percentile|rank|score|fraction|rate)\b|[%$]',
    'uncertainty': r'\b(?:standard error|variance|confidence interval)\b',
}


def categories(text, kind):
    result = [k for k, regex in CATEGORIES.items() if re.search(regex, text, re.I)]
    if kind in {'field_definition', 'family_definition'}:
        result.append('measures')
    return result


def record(kind, quote, page, bbox, **extra):
    quote = norm(quote)
    return dict(kind=kind, quote=quote, page=page,
                bbox=[round(v, 3) for v in bbox],
                categories=categories(quote, kind), **extra)


def ruled_rows(page, columns, warnings):
    """Use complete physical cells; never infer a row from centered label text."""
    result = []
    for table in page.find_tables():
        rows = table.extract()
        for row, geometry in zip(rows, table.rows):
            if len(row) not in (2, 3):
                warnings.add('Skipped complex merged table rows with more than three cells.')
                continue
            label, definition = row[0], row[-1]
            if not label or not definition:
                continue
            if len(row) == 3 and norm(row[1] or '').lower() not in {'num', 'numeric', 'char', 'string'}:
                continue
            # Multi-line field labels are separate explicitly listed identifiers.
            for pattern in label.splitlines():
                matches = column_matches(norm(pattern), columns)
                if re.fullmatch(r'\[[^\]]+\]', norm(pattern)):
                    warnings.add('Skipped a bare placeholder that could match arbitrary CSV fields.')
                    continue
                if not matches:
                    continue
                if re.search(r'\b(?:same as above|see above)\b', definition, re.I):
                    warnings.add('Skipped a definition requiring unresolved above-row context.')
                    continue
                result.append(record('field_definition', definition, page.page_number,
                                     geometry.cells[-1], field_pattern=norm(pattern),
                                     matched_columns=matches, extraction='ruled_cell'))
    return result


def word_lines(page):
    lines = []
    for word in sorted(page.extract_words(), key=lambda w: (round(w['top'] / 3), w['x0'])):
        if not lines or abs(lines[-1][0]['top'] - word['top']) > 3:
            lines.append([word])
        else:
            lines[-1].append(word)
    return [sorted(line, key=lambda w: w['x0']) for line in lines]


def unruled_typed_rows(page, columns):
    """Only top-aligned typed rows under an explicit Variable/Type/Description header."""
    lines = word_lines(page)
    header = next((line for line in lines if 'Type' in [w['text'] for w in line]
                   and 'Description' in [w['text'] for w in line]), None)
    if not header:
        return []
    desc_x = next(w['x0'] for w in header if w['text'] == 'Description')
    type_x = next(w['x0'] for w in header if w['text'] == 'Type')
    anchors = []
    for line in lines:
        if line[0]['top'] <= header[0]['top']:
            continue
        types = [w for w in line if w['text'] in {'Num', 'Numeric', 'String', 'Char'}
                 and abs(w['x0'] - type_x) < 6]
        if not types:
            continue
        label = norm(' '.join(w['text'] for w in line if w['x1'] < type_x))
        anchors.append((line[0]['top'], label))
    result = []
    for i, (top, label) in enumerate(anchors):
        end = anchors[i + 1][0] - 1 if i + 1 < len(anchors) else None
        # The last row needs an explicit end marker; never swallow notes/footer.
        if end is None:
            ends = [line[0]['top'] - 1 for line in lines if line[0]['top'] > top
                    and re.match(r'^(Notes?|References?):?$', line[0]['text'])]
            if not ends:
                continue
            end = min(ends)
        matches = column_matches(label, columns)
        if not matches:
            continue
        box = (desc_x - 1, top - 1, page.width, end)
        text = page.crop(box).extract_text() or ''
        if text:
            result.append(record('field_definition', text, page.page_number, box,
                                 field_pattern=label, matched_columns=matches,
                                 extraction='typed_top_aligned_block'))
    return result


def aliases(page, enabled=False, previous_x=None):
    """Read an explicit Outcome/Description dictionary, including top-of-page continuation."""
    lines = word_lines(page)
    header = next((line for line in lines if [w['text'] for w in line] == ['Outcome', 'Description']), None)
    if header:
        key_x, desc_x = header[0]['x0'], header[1]['x0']
        start = header[0]['bottom']
    elif enabled and previous_x and lines and lines[0][0]['top'] < 100:
        key_x, desc_x = previous_x
        start = 0
    else:
        return [], None
    starts = []
    for line in lines:
        if line[0]['top'] <= start:
            continue
        left = [w for w in line if w['x0'] < desc_x - 5]
        if len(left) == 1 and abs(left[0]['x0'] - key_x) < 3 and re.fullmatch('[a-z][a-z0-9_]*', left[0]['text']):
            right = [w for w in line if w['x0'] >= desc_x - 2]
            if right:
                starts.append((left[0]['text'], left[0]['top']))
    result = []
    for i, (key, top) in enumerate(starts):
        end = starts[i+1][1] - 1 if i+1 < len(starts) else page.height - 25
        box = (desc_x - 1, top - 1, page.width, end)
        text = norm(page.crop(box).extract_text() or '')
        if text:
            result.append(record('alias_definition', text, page.page_number, box, alias=key))
    return result, (key_x, desc_x)


def select(records, budget):
    """Cover distinct evidence categories before adding overlapping excerpts."""
    selected, covered, used = [], set(), 0
    remaining = list(records)
    while remaining:
        def priority(r):
            new = set(r['categories']) - covered
            return (8 * ('row_unit' in new) + 3 * len(new)
                    + (3 if r['kind'] == 'family_definition' else 0)
                    + (1 if r['kind'] == 'field_definition' else 0)
                    + min(len(r['quote'].split()), 20) / 20
                    - (5 if re.search(r'\b(?:name|identifier|code|latitude|longitude|abbreviation)\b', r['quote'], re.I) and len(r['quote'].split()) < 12 else 0))
        eligible = [r for r in remaining if not r.get('requires_evidence') or any(s['evidence_id'] == r['requires_evidence'] for s in selected)]
        if not eligible:
            break
        eligible.sort(key=lambda r: (-priority(r), len(r['quote'].split()), r['page'], r['quote']))
        chosen = eligible[0]
        remaining.remove(chosen)
        # Bound labels as well as quotes in the fixed description budget.
        label = chosen.get('field_pattern', '')
        cost = len(chosen['quote'].split()) + len(label.split())
        if used + cost > budget:
            continue
        if chosen.get('requires_evidence') and not any(r.get('evidence_id') == chosen['requires_evidence'] for r in selected):
            continue
        if any(chosen['quote'] == r['quote'] for r in selected):
            continue
        selected.append(chosen)
        covered.update(chosen['categories'])
        used += cost
    return selected


def describe(csv_path, pdf_path, word_budget=120):
    rows, columns = csv_shape(csv_path)
    records, warnings, dictionary, contexts = [], set(), [], []
    alias_x = None
    with pdfplumber.open(pdf_path) as doc:
        for page in doc.pages:
            tables = page.find_tables()
            records.extend(ruled_rows(page, columns, warnings))
            if not tables:
                records.extend(unruled_typed_rows(page, columns))
            new_aliases, detected_x = aliases(page, bool(alias_x), alias_x)
            dictionary.extend(new_aliases)
            alias_x = detected_x
            if page.page_number == 1:
                # Extract context only above the first physical table/header.
                lines = word_lines(page)
                headers = [line[0]['top'] for line in lines
                           if 'Description' in [w['text'] for w in line]
                           and any(w['text'] in {'Variable', 'Name', 'Type'} for w in line)]
                end = min([t.bbox[1] for t in tables] + headers + [page.height])
                box = (0, 0, page.width, end)
                for item in intro_sentences(page.crop(box).extract_text() or '', 1):
                    contexts.append(record('context', item['quote'], 1, box, matched_columns=[]))
    # Bind dictionary aliases only through an explicit documented [outcome] family.
    for base in list(records):
        pattern = base['field_pattern']
        if '[outcome]' not in pattern:
            continue
        for alias in dictionary:
            expanded = pattern.replace('[outcome]', alias['alias'])
            matches = column_matches(expanded, columns)
            if matches:
                records.append(record('family_definition', alias['quote'], alias['page'], alias['bbox'],
                                      field_pattern=expanded, matched_columns=matches,
                                      family_context=base['quote'], family_page=base['page'],
                                      family_bbox=base['bbox'], extraction='documented_outcome_alias'))
    all_records = contexts + records
    for i, r in enumerate(all_records, 1):
        r['evidence_id'] = f'E{i}'
    # A family alias needs its conditioning sentence in the rendered description.
    for r in all_records:
        if r['kind'] == 'field_definition' and '[outcome]' in r['field_pattern']:
            r['full_quote'] = r['quote']
            r['quote'] = re.split(r'(?<=[.!?])\s+(?=[A-Z•])', r['quote'])[0]
            r['categories'] = categories(r['quote'], r['kind'])
        if r['kind'] == 'family_definition':
            parent = next(b for b in records if b['kind'] == 'field_definition' and b['page'] == r['family_page'] and b['bbox'] == r['family_bbox'])
            r['requires_evidence'] = parent['evidence_id']
    prefix = f'This dataset contains {rows:,} rows and {len(columns)} columns.'
    selected = select(all_records, word_budget - len(prefix.split()))
    text = '\n\n'.join([prefix] + [(r.get('field_pattern', '') + ': ' if r.get('field_pattern') else '')
                                    + r['quote'] for r in selected])
    if len(text.split()) > word_budget:
        raise AssertionError('Word budget exceeded')
    matched = sorted({c for r in records for c in r['matched_columns']})
    coverage = {k: dict(available_evidence=[r['evidence_id'] for r in all_records if k in r['categories']],
                        selected_evidence=[r['evidence_id'] for r in selected if k in r['categories']])
                for k in [*CATEGORIES, 'measures']}
    return dict(version=VERSION, rows=rows, columns=columns, description=text,
                word_budget=word_budget, model_calls=0, paid_api_calls=0,
                csv_sha256=sha(csv_path), documentation_sha256=sha(pdf_path), code_sha256=sha(Path(__file__)),
                records=all_records, selected_evidence=[r['evidence_id'] for r in selected],
                coverage=coverage, mapped_columns=matched,
                unresolved_columns=[c for c in columns if c not in matched], warnings=sorted(warnings),
                limitation='Development prototype. Category tags are lexical availability signals, not verified completeness. '
                'Physical cells improve row binding but do not establish source applicability. '
                'Aliases retain family context in metadata; excerpts do not reproduce every qualifier. '
                'No learned generation or independent accuracy assessment.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--csv', type=Path, required=True)
    parser.add_argument('--documentation', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--word-budget', type=int, default=120)
    args = parser.parse_args()
    if args.output.exists():
        parser.error('Choose a new output path to preserve previous runs')
    if args.word_budget < 30:
        parser.error('Use at least 30 words')
    result = describe(args.csv, args.documentation, args.word_budget)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(result['description'])


if __name__ == '__main__':
    main()
