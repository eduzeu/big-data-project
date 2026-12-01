"""Budgeted whole-excerpt selection. Purely local; no learned models or services."""
import argparse
import copy
import json
from pathlib import Path
import re

from local_codebook import sha
from structured_codebook_v3 import describe as extract

VERSION = '4.0'
# These weights are development choices, not accuracy probabilities.
WEIGHTS = {
    'overview': 24, 'row_unit': 24, 'sample': 15, 'conditioning': 15,
    'population': 12, 'uncertainty': 18, 'time': 10, 'units': 8,
    'coding': 14, 'operational_definition': 18, 'denominator': 8,
    'definition': 10, 'income_household': 10, 'income_individual': 8,
    'employment': 10, 'education': 8, 'credit': 10, 'balance': 10,
    'poverty': 10, 'mobility': 10, 'conditional_rate': 12, 'normalization': 8,
}
FEATURES = tuple(WEIGHTS)


def features(record):
    """Recognize descriptive roles, excluding routine IDs and incidental dates."""
    text = record['quote'].lower()
    field = record.get('field_pattern', '').lower()
    context = record['kind'] == 'context'
    identifier = bool(re.match(r'^(?:name of|.*?fips code|.*? zone code|.*? abbreviation|.*?centroid (?:latitude|longitude))\b', text))
    administrative = identifier or bool(re.match(r'^(?:indicator for|the table is sorted|appendix |see )', text))
    if administrative:
        return set()
    f = set()
    if context and re.search(r'\b(?:this (?:table|dataset|file) (?:reports|contains|provides)|each file reports)\b', text):
        f.add('overview')
    if context and re.search(r'\bwe provide predictions of outcomes\b', text):
        f.add('overview')
    if re.search(r'\b(?:each row|one row|each observation|one observation)\b', text):
        f.add('row_unit')
    if context and re.search(r'\bby (?:college|county|commuting zone|census tract)\b', text):
        f.add('row_unit')
    if re.search(r'\b(?:born|birth cohorts?|took the|sample|permanent residents|candidates for)\b', text):
        f.add('sample')
    if re.search(r'\b(?:parents?|children|students|residents|individuals|households)\b', text):
        f.add('population')
    if re.search(r'\b(?:parent|parental|income)\b', text) and re.search(r'\b(?:percentile|quintile|quartile|income bin)\b', text):
        f.add('conditioning')
        if re.search(r'(?:percentile|quintile|quartile)\s*\([^)]*\d|(?:\d+(?:st|th|nd|rd)?(?:,\s*(?:(?:and|or)\s+)?|\s+(?:and|or)\s+)){1,}\d+(?:st|th|nd|rd)?\s+(?:percentile|quintile)', text):
            f.add('coding')
    if re.search(r'\b(?:indicator for whether|calculated as|defined as|i\.e\.,|own plus)\b', text):
        f.add('operational_definition')
    if re.search(r'\b(?:among all|fraction of all|per child|per student|relative to other|as a proportion)\b', text):
        f.add('denominator')
    if re.search(r'\b(?:standard error|variance|confidence interval)\b', text):
        f.add('uncertainty')
    if re.search(r'\b(?:age|aged|born|birth|cohort|measured|between|during|in 20|in 19|2019- ?2023)\b', text) and re.search(r'\d', text):
        f.add('time')
    if re.search(r'\b(?:dollars|percentile rank|income rank|fraction|score|in %)\b|[%$]', text):
        f.add('units')
    substantive = bool(re.search(r'\b(?:mean|median|average|fraction|rate|rank|score|ratio|effect|outcome|income difference|poverty|mobility|earnings)\b', text))
    if substantive and (not context or re.search(r'\b(?:indicator for whether|measure|calculated|defined|ratio)\b', text)):
        f.add('definition')
    for name, regex in {
        'income_household': r'\bhousehold (?:income|earnings)\b',
        'income_individual': r'\bindividual income\b',
        'employment': r'\b(?:employment|employed|w-2|self-employment)\b',
        'education': r'\b(?:attendance|application|attending|test takers|test-takers|admission|graduation|enrollment)\b',
        'credit': r'\b(?:vantage|credit score)\b',
        'balance': r'\b(?:loan|mortgage|balance)\b',
        'poverty': r'\bpoverty\b',
        'mobility': r'\b(?:upward mobility|income difference|causal effect)\b',
        'conditional_rate': r'\bratio of\b|\bconditional on application\b',
        'normalization': r'\b(?:relative|unweighted|reweighted|standardized)\b',
    }.items():
        if re.search(regex, text):
            if name in {'income_household', 'income_individual'} and (not substantive or 'mean predicted outcome' in text or 'parent household income group' in text):
                continue
            f.add(name)
    # A field label alone is never credited with defining its meaning.
    return f


def mask_value(mask):
    return sum(WEIGHTS[name] for i, name in enumerate(FEATURES) if mask & (1 << i))


def select(records, budget, beam_width=2048):
    """Search combinations of complete excerpts, with explicit evidence dependencies.

    A bounded deterministic beam avoids greedily spending most of the budget on
    the first long definition. Repeated roles earn no additional coverage value.
    This is a heuristic optimizer, not an exact solution or factuality judge.
    """
    dependencies = {r['requires_evidence'] for r in records if r.get('requires_evidence')}
    ids = {r['evidence_id']: i for i, r in enumerate(records)}
    parents = sorted(dependencies)
    parent_bits = {name: 1 << i for i, name in enumerate(parents)}
    # State adds a capped count of substantive definitions. This small bonus
    # allows useful additional measures to fill spare budget without rewarding IDs.
    states = {(0, 0, 0, 0): ()}
    seen_quotes = set()
    for index, record in enumerate(records):
        if record['quote'] in seen_quotes:
            continue
        seen_quotes.add(record['quote'])
        roles = features(record)
        mask = sum(1 << FEATURES.index(name) for name in roles)
        if not mask and record['evidence_id'] not in dependencies:
            continue
        cost = len(record['quote'].split()) + len(record.get('field_pattern', '').split())
        required = parent_bits.get(record.get('requires_evidence'), 0)
        # The extraction order places parents before aliases. Fail closed otherwise.
        if record.get('requires_evidence') and ids.get(record['requires_evidence'], index) >= index:
            continue
        offered = parent_bits.get(record['evidence_id'], 0)
        expanded = dict(states)
        bonus = int((record['kind'] in {'field_definition', 'family_definition'} or 'operational_definition' in roles)
                    and 'definition' in roles and 'mean predicted outcome' not in record['quote'].lower())
        for (used, covered, held, definitions), chosen in states.items():
            if used + cost > budget or (required and not held & required):
                continue
            key = (used + cost, covered | mask, held | offered, min(6, definitions + bonus))
            proposal = chosen + (index,)
            if key not in expanded or proposal < expanded[key]:
                expanded[key] = proposal
        if len(expanded) > beam_width:
            # Keep high coverage per cost as well as absolute coverage. Future
            # excerpts can improve a short partial solution without losing space.
            rank = lambda item: (mask_value(item[0][1]) + 2 * item[0][3] + 12 * (budget - item[0][0]) / max(budget, 1),
                                 -item[0][0], tuple(-v for v in item[1]))
            states = dict(sorted(expanded.items(), key=rank, reverse=True)[:beam_width])
        else:
            states = expanded
    best = max(states, key=lambda key: (mask_value(key[1]) + 2 * key[3], -key[0], tuple(-i for i in states[key])))
    return [records[i] for i in states[best]]


def describe(csv_path, pdf_path, word_budget=120):
    result = copy.deepcopy(extract(csv_path, pdf_path, word_budget))
    records = result['records']
    prefix = f"This dataset contains {result['rows']:,} rows and {len(result['columns'])} columns."
    chosen = select(records, word_budget - len(prefix.split()))
    result['description'] = '\n\n'.join([prefix] + [
        (r['field_pattern'] + ': ' if r.get('field_pattern') else '') + r['quote'] for r in chosen])
    if len(result['description'].split()) > word_budget:
        raise AssertionError('Word budget exceeded')
    result['version'] = VERSION
    result['parser_sha256'] = result.pop('code_sha256')
    result['selector_sha256'] = sha(Path(__file__))
    result['selected_evidence'] = [r['evidence_id'] for r in chosen]
    result['selection_roles'] = {r['evidence_id']: sorted(features(r)) for r in records}
    for name, coverage in result['coverage'].items():
        coverage['selected_evidence'] = [r['evidence_id'] for r in chosen if name in r['categories']]
    result['limitation'] = ('Whole-excerpt local selection over the frozen v3 parser. Lexical roles and documentary '
                            'pattern matches are not accuracy or completeness scores. Extraction omissions remain. '
                            'No model calls. Requires source-based semantic review.')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--csv', required=True, type=Path)
    parser.add_argument('--documentation', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--word-budget', default=120, type=int)
    args = parser.parse_args()
    if args.output.exists():
        parser.error('Choose a new output file')
    if args.word_budget < 30:
        parser.error('Use at least 30 words')
    result = describe(args.csv, args.documentation, args.word_budget)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(result['description'])


if __name__ == '__main__':
    main()
