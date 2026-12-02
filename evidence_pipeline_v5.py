"""Local evidence extraction and budgeted selection, with explicit omitted facts."""
import argparse
import copy
import json
from pathlib import Path
import re

import pdfplumber
import fact_selection as previous_selector
from local_codebook import column_matches, csv_shape, norm, sha
from structured_codebook_v3 import aliases, record, ruled_rows, unruled_typed_rows, word_lines

VERSION = '5.0'
NEW_WEIGHTS = {
    'percentage': 22, 'percentage_points': 24, 'dollars': 18,
    'denominator_reference': 20, 'conditioning_reference': 18,
    'shrinkage': 18, 'geography_vintage': 10, 'uncertainty': 22,
    'household_definition': 18, 'individual_definition': 18, 'cohort_range': 12,
}
WEIGHTS = {**previous_selector.WEIGHTS, **NEW_WEIGHTS}


def roles(item):
    if item.get('unbound_alias'):return set()
    result = previous_selector.features(item)
    text = item['quote'].lower()
    if re.search(r'\bpercentage points?\b|\bpercent(?:age)?[- ]point', text):
        result.add('percentage_points')
    if re.search(r'\bpercent(?:age)?\b|%', text) and not re.search(r'\bpercentage points?\b|\bpercent(?:age)?[- ]point', text):
        result.add('percentage')
    if re.search(r'\bdollars?\b|\$', text):
        result.add('dollars')
    if re.search(r'\b(?:relative to|divided by|denominator|among all|per child|per student)\b', text):
        result.add('denominator_reference')
    if re.search(r'\bparents?\b', text) and re.search(r'\b(?:25th|75th|percentiles?|quintiles?|quartiles?)\b', text):
        result.add('conditioning_reference')
    if re.search(r'\b(?:shrunk|shrinkage|shrink)\b', text):
        result.add('shrinkage')
    if 'fips' in text and re.search(r'\b(?:19|20)\d\d\b', text):
        result.add('geography_vintage')
    if re.search(r'\b(?:standard errors?|variances?|confidence intervals?)\b', text):
        result.add('uncertainty')
    if 'household income' in text and re.search(r'\b(?:spous|own plus|own earnings)', text):
        result.add('household_definition')
    if 'individual income' in text and re.search(r'\b(?:own|only)\b', text):
        result.add('individual_definition')
    if re.search(r'\b(?:birth cohorts?|born)\b',text) and len(re.findall(r'\b(?:19|20)\d\d\b',text))>=2:
        result.add('cohort_range')
    if item['kind']=='field_qualifier' and re.search(r'\[[^\]]+\].*?\d',text):
        result.add('coding')
    # Plural effects/outcomes/rates carry definitions too. A generic heading does not.
    if item['kind'] != 'context' and re.search(r'\b(?:effects?|outcomes?|rates?|means?|fractions?|ranks?|averages?)\b', text):
        result.add('definition')
    return result


def paragraph_records(page, end):
    """Split introductory prose at physical paragraph/list boundaries, not abbreviations.

    Numbered definitions and the prose after them are retained separately; one
    long list cannot cause all subsequent definitions to exceed a sentence cap.
    """
    lines = [line for line in word_lines(page) if line[0]['top'] < end - 1]
    groups, current = [], []
    for line in lines:
        text = norm(' '.join(w['text'] for w in line))
        if re.fullmatch(r'(?:Description|Introduction:?|Codebook|\d+)', text, re.I):
            if current: groups.append(current); current=[]
            continue
        if re.match(r'^(?:Codebook for|Online (?:Data )?Table|Table \d)', text) and not current:
            continue
        start_list = bool(re.match(r'^(?:\d+[).]|[•●])\s+', text))
        if current:
            last = current[-1]
            gap = min(w['top'] for w in line)-max(w['bottom'] for w in last)
            starts_prose = bool(re.match(r'^(?:We |The (?:causal |estimates|data)|This |Each |Notes?:)', text))
            previous = norm(' '.join(w['text'] for w in last))
            if start_list or gap > 4 or (starts_prose and re.search(r'[.:)]$', previous)):
                groups.append(current); current=[]
        current.append(line)
    if current:groups.append(current)
    results=[]
    for group in groups:
        box=(min(w['x0'] for line in group for w in line)-.1,
             min(w['top'] for line in group for w in line)-.1,
             max(w['x1'] for line in group for w in line)+.1,
             max(w['bottom'] for line in group for w in line)+.1)
        text=norm(page.crop(box).extract_text() or '')
        if re.match(r'^(?:Online (?:Data )?Table|Codebook for|Table \d)',text):
            prose=re.search(r'\b(?:This table|This dataset|We provide|Each row)\b',text)
            if prose:text=text[prose.start():]
            else:continue
        numbered=re.match(r'^\d+[).]\s+([A-Za-z][A-Za-z0-9_]*):\s+',text)
        pieces=[text] if numbered else re.split(r'(?<=[.!?])\s+(?=[A-Z“\"])',text)
        for piece in pieces:
            if not 5<=len(piece.split())<=100:continue
            if re.search(r'\b(?:http|copyright|disclosure review board|release authorization)\b',piece,re.I):continue
            if not re.search(r'\b(?:income|outcomes?|table|data|row|child|children|parents?|percent|rank|cohort|age|born|probability|estimates?|employment|earnings|standard error|variance)\b',piece,re.I):continue
            results.append(record('context',piece,page.page_number,box,matched_columns=[],
                                  extraction='introductory_paragraph',
                                  **({'documented_alias':numbered.group(1)} if numbered else {})))
        continue
    return results


def extract(csv_path, pdf_path):
    rows, columns = csv_shape(csv_path)
    fields, contexts, dictionary, warnings = [], [], [], set()
    intro_open=True;alias_x=None
    with pdfplumber.open(pdf_path) as document:
        for page in document.pages:
            tables=page.find_tables()
            fields.extend(ruled_rows(page,columns,warnings))
            if not tables:fields.extend(unruled_typed_rows(page,columns))
            extra,alias_x=aliases(page,bool(alias_x),alias_x)
            dictionary.extend(extra)
            if intro_open:
                lines=word_lines(page)
                headers=[line[0]['top'] for line in lines
                         if 'Description' in [w['text'] for w in line]
                         and any(w['text'] in {'Variable','Name','Type'} for w in line)]
                exact_codebook=[line[0]['top'] for line in lines if norm(' '.join(w['text'] for w in line))=='Codebook']
                boundaries=[t.bbox[1] for t in tables]+headers+exact_codebook
                end=min(boundaries+[page.height-20])
                contexts.extend(paragraph_records(page,end))
                if boundaries:intro_open=False
    qualifiers=[]
    for base in fields:
        if ' • ' not in base['quote']:continue
        parts=base['quote'].split(' • ')
        base['full_quote']=base['quote'];base['quote']=parts[0]
        for part in parts[1:]:
            qualifiers.append(record('field_qualifier','• '+part,base['page'],base['bbox'],
                matched_columns=base['matched_columns'],parent_record=base,
                field_pattern=base['field_pattern'],extraction='documentary_bullet'))
    all_records=contexts+fields+qualifiers
    # Generic Outcome/Description dictionaries remain bound to actual field families.
    for base in list(fields):
        pattern=base['field_pattern']
        if '[outcome]' not in pattern:continue
        for alias in dictionary:
            expanded=pattern.replace('[outcome]',alias['alias'])
            matches=column_matches(expanded,columns)
            if matches:
                all_records.append(record('family_definition',alias['quote'],alias['page'],alias['bbox'],
                    field_pattern=expanded,matched_columns=matches,parent_record=base,
                    extraction='documented_outcome_dictionary'))
    # Numbered aliases may be outcome names or explicit placeholder values.
    # Bind only by substituting into a documentary family and matching actual CSV columns.
    for item in contexts:
        alias=item.get('documented_alias')
        if not alias:continue
        direct=column_matches(alias,columns)
        bindings=[dict(field_pattern=alias,matched_columns=direct)] if direct else []
        for base in fields:
            for token in re.findall(r'\[[^\]]+\]',base['field_pattern']):
                expanded=base['field_pattern'].replace(token,alias)
                matches=column_matches(expanded,columns)
                if matches:bindings.append(dict(field_pattern=expanded,matched_columns=matches))
        if bindings:
            item['alias_bindings']=bindings
            item['matched_columns']=sorted({c for b in bindings for c in b['matched_columns']})
        else:
            item['unbound_alias']=True
            warnings.add('An introductory alias could not be bound to any documented CSV family.')
    unique=[];seen=set()
    for item in all_records:
        key=(item['page'],item.get('field_pattern'),item['quote'])
        if key not in seen:unique.append(item);seen.add(key)
    for i,item in enumerate(unique,1):item['evidence_id']=f'E{i}'
    for item in unique:
        parent=item.pop('parent_record',None)
        if parent:
            item['requires_evidence']=parent['evidence_id']
            item['family_context']=parent['quote']
        item['selection_roles']=sorted(roles(item))
    mapped=sorted({c for item in unique for c in item['matched_columns']})
    return dict(rows=rows,columns=columns,records=unique,mapped_columns=mapped,
                unresolved_columns=[c for c in columns if c not in mapped],warnings=sorted(warnings),
                csv_sha256=sha(csv_path),documentation_sha256=sha(pdf_path))


def select(records,budget,beam_width=4096):
    """Preserve distinct roles and unit variants with a bounded whole-excerpt search."""
    names=tuple(WEIGHTS);dependencies={r['requires_evidence'] for r in records if r.get('requires_evidence')}
    parents={name:1<<i for i,name in enumerate(sorted(dependencies))}
    states={(0,0,0,0):()};seen=set()
    def value(key):
        return sum(WEIGHTS[n] for i,n in enumerate(names) if key[1]&(1<<i))+2*key[3]
    for index,item in enumerate(records):
        if item['quote'] in seen:continue
        seen.add(item['quote'])
        active=roles(item);mask=sum(1<<names.index(name) for name in active)
        if not mask and item['evidence_id'] not in dependencies:continue
        cost=len(item['quote'].split())+len(item.get('field_pattern','').split())
        required=parents.get(item.get('requires_evidence'),0);offered=parents.get(item['evidence_id'],0)
        bonus=int('definition' in active or 'documented_alias' in item)
        expanded=dict(states)
        for (used,covered,held,count),chosen in states.items():
            if used+cost>budget or (required and not held&required):continue
            key=(used+cost,covered|mask,held|offered,min(8,count+bonus));proposal=chosen+(index,)
            if key not in expanded or proposal<expanded[key]:expanded[key]=proposal
        if len(expanded)>beam_width:
            states=dict(sorted(expanded.items(),key=lambda pair:(value(pair[0])+12*(budget-pair[0][0])/max(1,budget),-pair[0][0],tuple(-v for v in pair[1])),reverse=True)[:beam_width])
        else:states=expanded
    best=max(states,key=lambda key:(value(key),-key[0],tuple(-v for v in states[key])))
    return [records[i] for i in states[best]]


def describe(csv_path,pdf_path,word_budget=120):
    result=extract(csv_path,pdf_path)
    prefix=f"This dataset contains {result['rows']:,} rows and {len(result['columns'])} columns."
    selected=select(result['records'],word_budget-len(prefix.split()))
    result.update(version=VERSION,word_budget=word_budget,code_sha256=sha(Path(__file__)),
                  dependencies={'fact_selection.py':sha(Path(previous_selector.__file__)),
                                'structured_codebook_v3.py':sha(Path(__file__).with_name('structured_codebook_v3.py')),
                                'local_codebook.py':sha(Path(__file__).with_name('local_codebook.py'))},
                  model_calls=0,paid_api_calls=0,
                  selected_evidence=[r['evidence_id'] for r in selected],
                  description='\n\n'.join([prefix]+[(r['field_pattern']+': ' if r.get('field_pattern') else '')+r['quote'] for r in selected]))
    available=set().union(*(roles(r) for r in result['records'])) if result['records'] else set()
    covered=set().union(*(roles(r) for r in selected)) if selected else set()
    result['available_but_unselected_roles']=sorted(available-covered)
    result['unselected_evidence']=[r['evidence_id'] for r in result['records'] if r not in selected]
    result['limitation']='Whole source excerpts; lexical roles are not semantic completeness scores. Missing definitions, ambiguous document scope and extraction errors remain possible. Omitted evidence is explicit; no independent review.'
    if len(result['description'].split())>word_budget:raise AssertionError('Word budget exceeded')
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--csv',type=Path,required=True);parser.add_argument('--documentation',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True);parser.add_argument('--word-budget',type=int,default=120)
    args=parser.parse_args()
    if args.output.exists():parser.error('Choose a new output path')
    if args.word_budget<30:parser.error('Use at least 30 words')
    result=describe(args.csv,args.documentation,args.word_budget)
    args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(result['description'])


if __name__=='__main__':main()
