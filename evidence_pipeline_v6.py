"""Local hardening for shared-document scope and merged PDF cells."""
import argparse
import json
from pathlib import Path
import re

import pdfplumber
import evidence_pipeline_v5 as prior
from local_codebook import canonical,column_matches,norm,sha
from structured_codebook_v3 import record,word_lines

VERSION='6.0'


def context_applies(item,page,csv_name):
    """A file-specific paragraph applies only to that file, including its continuations."""
    block=norm(page.crop(item['bbox']).extract_text() or '')
    if re.match(r'^[•●]\s*\w+:',block):return False
    named=re.match(r'^[•●]?\s*([A-Za-z0-9_.-]+\.csv)\b',block)
    if named and named.group(1)!=csv_name:return False
    # Unanchored pronouns can hide a preceding paragraph's file/geographic scope.
    if re.match(r'^(?:These|Those|Such|They|It)\b',item['quote']) and not named:return False
    if re.match(r'^For (?:high school|college|ZIP)',item['quote'],re.I) and not any(
            word in canonical(csv_name) for word in ['school','college','zip']):return False
    return True


def scope_matches(title,csv_name):
    tokens=[t.lower() for t in re.findall(r'[A-Za-z]+',title) if t.lower() not in {'level','data','code','codes'}]
    filename=canonical(csv_name)
    return bool(tokens) and any(canonical(t) in filename for t in tokens)


def label_rows(page,description_x,start=0):
    """Top-aligned label/description blocks under an explicit two-column header.

    Cut at every label, including unmatched labels. Never lend a neighboring
    variable's text to a matched label. Ambiguous/truncated blocks are omitted.
    """
    lines=word_lines(page);anchors=[]
    for line in lines:
        if line[0]['top']<start:continue
        left=[w for w in line if w['x1']<description_x-2]
        right=[w for w in line if w['x0']>=description_x-2]
        label=norm(' '.join(w['text'] for w in left))
        if not label or not re.fullmatch(r'[a-z0-9_\[\] ]+',label):continue
        # Wrapped label continuation is not a new definition if the right-hand
        # text is a continuation line. Fail closed instead of binding fragments.
        anchors.append((line[0]['top'],label,right))
    result=[]
    for i,(top,label,right) in enumerate(anchors):
        if not right or not re.match(r'^[A-Z0-9“]',right[0]['text']):continue
        end=anchors[i+1][0]-1 if i+1<len(anchors) else page.height-25
        # A following explicit heading or table header bounds this row too.
        for line in lines:
            y=line[0]['top'];text=norm(' '.join(w['text'] for w in line))
            if top<y<end and (text.endswith('Statistics') or text.startswith('Variable Name')
                             or re.match(r'^\d+(?:\.\d+)*\s+[A-Z]',text)
                             or (y>page.height*.85 and re.fullmatch(r'\d+|Page \d+ of \d+',text))):
                end=y-1
        if end<=top:continue
        box=(description_x-1,top-1,page.width,end)
        quote=norm(page.crop(box).extract_text() or '')
        if not quote:continue
        if len(quote.split())>15 and not re.search(r'[.!?)]$',quote):continue
        if re.search(r'\b(?:and|or|of|the|to|for|by|with)$',quote,re.I):continue
        result.append((label,quote,box))
    return result


def bullet_rows(page,columns):
    """Read field bullets and retain their formula/denominator continuation lines."""
    groups=[];current=[]
    for line in word_lines(page):
        text=norm(' '.join(w['text'] for w in line))
        if re.match(r'^[•●]\s+',text):
            if current:groups.append(current)
            current=[line]
        elif current:
            if re.match(r'^Page \d|^[A-Z][A-Za-z ]+:$',text):groups.append(current);current=[]
            else:current.append(line)
    if current:groups.append(current)
    result=[]
    for group in groups:
        text=norm(' '.join(w['text'] for line in group for w in line))
        match=re.match(r'^[•●]\s*([A-Za-z][A-Za-z0-9_\[\]]*):',text)
        if not match:continue
        matches=column_matches(match.group(1),columns)
        if not matches:continue
        box=(min(w['x0'] for line in group for w in line)-.1,
             min(w['top'] for line in group for w in line)-.1,
             max(w['x1'] for line in group for w in line)+.1,
             max(w['bottom'] for line in group for w in line)+.1)
        quote=norm(page.crop(box).extract_text() or '')
        result.append(record('field_definition',quote,page.page_number,box,
            field_pattern=match.group(1),matched_columns=matches,extraction='explicit_field_bullet'))
    return result


def extract(csv_path,pdf_path):
    base=prior.extract(csv_path,pdf_path);columns=base['columns'];retained=[];extra=[]
    allowed_pages={};description_x=None;active=True
    with pdfplumber.open(pdf_path) as doc:
        for page in doc.pages:
            lines=word_lines(page)
            # Explicit subsection headings scope multi-table documentation.
            for line in lines:
                text=norm(' '.join(w['text'] for w in line))
                title=re.match(r'^\d+\.\d+\s+(.+?)\s+Data$',text)
                if title:active=scope_matches(title.group(1),csv_path.name)
            allowed_pages[page.page_number]=active
            ambiguous=set()
            headers=[]
            for table in page.find_tables():
                rows=table.extract()
                for row,geometry in zip(rows,table.rows):
                    if len(row)==2 and row[0] and len(row[0].splitlines())>1 and geometry.cells[-1]:
                        ambiguous.add(tuple(round(v,3) for v in geometry.cells[-1]))
            for item in base['records']:
                if item['page']!=page.page_number:continue
                if item['kind']=='context':
                    if context_applies(item,page,csv_path.name):
                        full=norm(page.crop(item['bbox']).extract_text() or '')
                        if re.match(r'^[•●]?\s*'+re.escape(csv_path.name)+r'\b',full):
                            item=dict(item);item['quote']=full;item['scope_filename']=csv_path.name
                        retained.append(item)
                elif active and tuple(item['bbox']) not in ambiguous:
                    retained.append(item)
            if not active:continue
            # Recover sample prose even when a PDF table detector mistakes prose
            # elsewhere on the overview page for a table boundary.
            full_box=(0,0,page.width,page.height)
            whole=norm(page.extract_text() or '')
            for sentence in re.split(r'(?<=[.!?])\s+(?=[A-Z])',whole):
                if re.search(r'\bprimary analysis sample\b',sentence,re.I) and len(sentence.split())<=100:
                    extra.append(record('context',sentence,page.page_number,full_box,matched_columns=[],extraction='explicit_primary_sample_sentence'))
            for narrative in prior.paragraph_records(page,page.height-20):
                if re.search(r'\b(?:primary analysis sample|the sample includes)\b',narrative['quote'],re.I) and context_applies(narrative,page,csv_path.name):
                    extra.append(narrative)
            for line in lines:
                words=[w['text'] for w in line]
                if 'Description' in words and 'Variable' in words and 'Type' not in words:
                    x=next(w['x0'] for w in line if w['text']=='Description')
                    headers.append((line[0]['top'],x))
            start=0
            if headers:description_x=headers[0][1];start=headers[0][0]+5
            if description_x:
                for label,quote,box in label_rows(page,description_x,start):
                    matches=column_matches(label,columns)
                    if matches:
                        extra.append(record('field_definition',quote,page.page_number,box,
                            field_pattern=label,matched_columns=matches,extraction='top_aligned_two_column'))
            extra.extend(bullet_rows(page,columns))
    # Remove dependencies whose parent was rejected by scope/geometry checks.
    kept_ids={r['evidence_id'] for r in retained}
    retained=[r for r in retained if not r.get('requires_evidence') or r['requires_evidence'] in kept_ids]
    # Drop raw context copies of field bullets; their complete field records include formulas.
    retained=[r for r in retained if not (r['kind']=='context' and re.match(r'^[•●]\s*\w+:',r['quote']))]
    records=[];seen=set();old_to_new={}
    for item in retained+extra:
        key=(item.get('field_pattern'),item['quote'])
        if key in seen:continue
        seen.add(key)
        item=dict(item)
        old_id=item.get('evidence_id');new_id=f'E{len(records)+1}'
        if old_id:old_to_new[old_id]=new_id
        item['evidence_id']=new_id;records.append(item)
    for item in records:
        if item.get('requires_evidence'):item['requires_evidence']=old_to_new[item['requires_evidence']]
    # Split lengthy field definitions into a core and explicit dependent qualifiers.
    atomic=[]
    for item in records:
        if item['kind']=='field_definition' and len(item['quote'].split())>35:
            parts=re.split(r'(?<=[.!?])\s+(?=[A-Z])',item['quote'])
            if len(parts)>1:
                item['full_quote']=item['quote'];item['quote']=parts[0]
                for part in parts[1:]:
                    if not re.search(r'\b(?:error|noise|county|outside|high school|calculated|denominator|income|friends|sampling|privacy|generated)\b',part,re.I):continue
                    atomic.append(record('field_qualifier',part,item['page'],item['bbox'],
                        field_pattern=item.get('field_pattern',''),matched_columns=item['matched_columns'],
                        requires_evidence=item['evidence_id'],extraction='dependent_definition_sentence'))
        item['selection_roles']=sorted(prior.roles(item))
    for item in atomic:item['evidence_id']=f'E{len(records)+1}';records.append(item)
    base['records']=records
    base['mapped_columns']=sorted({c for r in records for c in r['matched_columns']})
    base['unresolved_columns']=[c for c in columns if c not in base['mapped_columns']]
    base['warnings']+=['Merged multi-label cells are rejected; only explicitly bounded or top-aligned definitions are accepted.']
    return base


def roles(item):
    if item['kind']=='context' and re.search(r'\b(?:exclude|drop|restrictions|Citing the Data)\b',item['quote'],re.I):return set()
    normalized=dict(item)
    normalized['quote']=re.sub(r'^[•●]\s*\w+:\s*','',item['quote'])
    result=prior.roles(normalized)
    text=normalized['quote'].lower()
    if re.search(r'\bprimary analysis sample\b',text):result.add('primary_sample')
    if re.search(r'\bbaseline definition\b',text):result.add('primary_measure')
    if item.get('scope_filename'):
        result.add('overview')
        if 'unique' in text:result.add('row_unit')
    if re.search(r'\b(?:probability|share|proportion|fraction|ratio)\b',text):result.add('definition')
    if item.get('field_pattern') and re.search(r'\b(?:age|aged)\s*\d+\b',text):result.add('location_age:'+item['field_pattern'])
    if re.search(r'\b(?:privacy|noise)\b',text):result.add('privacy_noise')
    for denominator in re.findall(r'\b[a-z][a-z0-9_]*\s*/\s*([a-z][a-z0-9_]*)\b',text):
        result.add('formula_denominator:'+denominator)
    return result


def select(records,budget):
    # Same bounded search as v5, with source-specific denominator distinctions.
    all_roles=set().union(*(roles(r) for r in records)) if records else set()
    weights={name:prior.WEIGHTS.get(name,26 if name=='primary_measure' else 24 if name=='primary_sample' else 20 if name.startswith('formula_denominator:') else 14) for name in sorted(all_roles)}
    names=tuple(weights);dependencies={r['requires_evidence'] for r in records if r.get('requires_evidence')}
    parents={name:1<<i for i,name in enumerate(sorted(dependencies))};states={(0,0,0,0):()};seen=set()
    def value(key):return sum(weights[n] for i,n in enumerate(names) if key[1]&(1<<i))+2*key[3]
    for index,item in enumerate(records):
        if item['quote'] in seen:continue
        seen.add(item['quote']);active=roles(item)
        if not active and item['evidence_id'] not in dependencies:continue
        mask=sum(1<<names.index(n) for n in active);cost=len(item['quote'].split())+len(item.get('field_pattern','').split())
        required=parents.get(item.get('requires_evidence'),0);offered=parents.get(item['evidence_id'],0)
        expanded=dict(states)
        for (used,covered,held,count),chosen in states.items():
            if used+cost>budget or(required and not held&required):continue
            key=(used+cost,covered|mask,held|offered,min(8,count+int('definition' in active)))
            proposal=chosen+(index,)
            if key not in expanded or proposal<expanded[key]:expanded[key]=proposal
        states=dict(sorted(expanded.items(),key=lambda pair:(value(pair[0])+12*(budget-pair[0][0])/max(budget,1),-pair[0][0],tuple(-v for v in pair[1])),reverse=True)[:4096]) if len(expanded)>4096 else expanded
    best=max(states,key=lambda key:(value(key),-key[0],tuple(-v for v in states[key])))
    return [records[i] for i in states[best]]


def describe(csv_path,pdf_path,word_budget=120):
    result=extract(csv_path,pdf_path)
    prefix=f"This dataset contains {result['rows']:,} rows and {len(result['columns'])} columns."
    chosen=select(result['records'],word_budget-len(prefix.split()))
    result.update(version=VERSION,code_sha256=sha(Path(__file__)),word_budget=word_budget,
        selected_evidence=[r['evidence_id'] for r in chosen],model_calls=0,paid_api_calls=0,
        description='\n\n'.join([prefix]+[(r['field_pattern']+': ' if r.get('field_pattern') else '')+r['quote'] for r in chosen]))
    available=set().union(*(roles(r) for r in result['records'])) if result['records'] else set()
    covered=set().union(*(roles(r) for r in chosen)) if chosen else set()
    result['available_but_unselected_roles']=sorted(available-covered)
    result['unselected_evidence']=[r['evidence_id'] for r in result['records'] if r not in chosen]
    result['limitation']='Local source-bound prototype. Section/file scope and row alignment are conservative heuristics. Whole-excerpt correctness still needs human review; missing roles are lexical indicators, not semantic completeness scores.'
    if len(result['description'].split())>word_budget:raise AssertionError('Word budget exceeded')
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--csv',required=True,type=Path);p.add_argument('--documentation',required=True,type=Path);p.add_argument('--output',required=True,type=Path)
    args=p.parse_args()
    if args.output.exists():p.error('Choose a new output')
    result=describe(args.csv,args.documentation)
    args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(result,indent=2)+'\n');print(result['description'])


if __name__=='__main__':main()
