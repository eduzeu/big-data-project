"""Local extractive CSV/codebook descriptions. No model, credentials or network."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import re

VERSION='2.0'


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def norm(text):return ' '.join(text.split())
def canonical(text):return re.sub('[^a-z0-9]','',text.lower())


def column_matches(pattern,columns):
    """Expand documentary field-family placeholders lexically, without semantics."""
    if pattern in columns:return [pattern]
    parts=re.split(r'(\[[^\]]+\])',pattern)
    regex=''.join('[a-z0-9]+' if p.startswith('[') and p.endswith(']') else re.escape(canonical(p)) for p in parts)
    if not regex:return []
    return [c for c in columns if re.fullmatch(regex,canonical(c))]


def csv_shape(path):
    with path.open(newline='',encoding='utf-8-sig') as stream:
        reader=csv.reader(stream);columns=next(reader)
        if not columns or len(set(columns))!=len(columns):raise ValueError('Empty or duplicate CSV columns')
        rows=sum(1 for row in reader if row)
    if not rows:raise ValueError('Empty CSV')
    return rows,columns


def field_rows(text,columns,page):
    """Conservative layout-table rows; stop at any new documentary identifier."""
    records=[];current=None
    for line in text.splitlines():
        cells=re.split(r'\s{2,}',line.strip()) if line.strip() else []
        typed=re.match(r'^\s*(.*?)\s{2,}(?:Num|String|Char|Numeric)\s{2,}(.+)$',line)
        if typed:cells=[typed.group(1),typed.group(2)]
        if not cells:continue
        key=cells[0]
        identifier=bool(re.fullmatch(r'[A-Za-z][A-Za-z0-9_\[\].*()-]*',key))
        matches=column_matches(key,columns)
        identifier=identifier or bool(matches)
        if identifier and len(cells)>=2:
            if current:records.append(current)
            current=None
            if matches:
                content=[c for c in cells[1:] if c not in {'Num','String','Numeric','string','numeric'}]
                # Multiple non-type cells may be merged category/description
                # columns. Do not silently concatenate a broken PDF table.
                if len(content)==1:current=dict(kind='field_definition',field_pattern=key,matched_columns=matches,
                    page=page,parts=[' '.join(content)],raw_lines=[line])
        elif current:
            # Continuations must stay in the description column. A left-aligned
            # paragraph or another unmatched row ends the current definition.
            indent=len(line)-len(line.lstrip())
            if indent>=12 and not re.search(r'\b(?:Variable Name|Description|Codebook|Reference)\b',line):
                # A following unanchored line may belong to a vertically centered
                # neighboring field. Fail closed instead of joining it.
                current=None
            else:records.append(current);current=None
    if current:records.append(current)
    result=[]
    for record in records:
        quote=norm(' '.join(record.pop('parts')))
        raw='\n'.join(record.pop('raw_lines'))
        # All retained words must be present in the corresponding physical lines.
        if not 2<=len(quote.split())<=70:continue
        if re.search(r'[-:]$',quote) or re.search(r'\b(?:only|and|or|for|in|of|the|with|to|as|by)$',quote,re.I):continue
        if not re.match(r'^(?:mean|median|average|total|fraction|share|percent|standard error|number|count|indicator|calculated|expected|annual|absolute|relative|unweighted|test-score|(?:[a-z]+ )?population)\b',quote,re.I):continue
        if len(quote.split())<5 and not re.match(r'^(?:mean|median|share|fraction|percent|total|average|number|count|indicator)\b',quote,re.I):continue
        if re.search(r'(?:standard error of|expectancy by)\s+(?:race-?adjusted|unadjusted)',quote,re.I):continue
        record.update(quote=quote,source_lines=raw)
        result.append(record)
    return result


def intro_sentences(text,page):
    # On the original development PDFs, documentation prose precedes the first
    # codebook/table heading. No test-dataset-specific field or wording rules.
    lines=text.splitlines();body=[]
    for line in lines:
        stripped=line.strip()
        if len(norm(' '.join(body)))>100 and re.match(r'^(?:Codebook|Raw Variable Name|Stata Variable Name|Variable\s+(?:Name|Type|Description))\b',stripped,re.I):break
        body.append(line)
    text=norm(' '.join(body))
    # Discard a title by beginning at an explicit prose cue when one exists.
    match=re.search(r'\b(?:This (?:table|dataset|data set|file|codebook)|Each file|We (?:report|measure|define|provide)|There is one|Each (?:row|observation))\b',text)
    if match:text=text[match.start():]
    sentences=re.split(r'(?<=[.!?])\s+(?=[A-Z])',text)
    result=[]
    for sentence in sentences:
        words=sentence.split()
        if not 7<=len(words)<=65:continue
        if not sentence.endswith(('.', '!', '?')):continue
        if re.search(r'\b(?:References?|Disclosure Review Board|http|copyright|contact|funding)\b',sentence,re.I):continue
        if re.search(r'\b(?:Tables\s+\d|these tables|Table\s+\d[a-z]?\s+(?:and|or))\b',sentence,re.I):continue
        if not re.search(r'\b(?:table|dataset|row|observation|income|percent|rate|rank|age|year|sample|population|county|counties|college|standard error|median|mean|measure|cohort|estimates?|adjusted|unadjusted|uncertainty|born|outcomes?)\b',sentence,re.I):continue
        result.append(dict(kind='context',page=page,quote=sentence,matched_columns=[]))
    return result


def score(candidate):
    text=candidate['quote'].lower()
    value=4 if candidate['kind']=='field_definition' else 3
    if re.search(r'\b(?:one row|one observation|each row|this table reports|this table provides)\b',text):value+=6
    if re.search(r'\b(?:percentile|quartile|quintile|denominator|per student|standard error|median|income rank|ratio|percent|share)\b',text):value+=3
    if re.search(r'\b(?:19\d\d|20\d\d|ages?|years?|cohorts?)\b',text):value+=1
    if candidate['kind']=='field_definition':
        value+=min(len(candidate['matched_columns']),4)
        if len(candidate['quote'].split())<5:value-=4
        if re.search(r'\b(?:identifier|fips|name|id)\b',text) and len(text.split())<12:value-=4
    return value


def select(candidates,budget):
    # Prefer informative complete excerpts and avoid spending the budget twice
    # on near-identical demographic/identifier definitions.
    selected=[];used=0
    ranked=sorted(candidates,key=lambda c:(-score(c),c['page'],c['quote']))
    for c in ranked:
        words=set(re.findall('[a-z0-9]+',c['quote'].lower()))
        if any(len(words & set(re.findall('[a-z0-9]+',s['quote'].lower())))/max(len(words),1)>.85 for s in selected):continue
        cost=len(c['quote'].split())+(len(c.get('field_pattern','').split()) if c['kind']=='field_definition' else 0)
        if used+cost>budget:continue
        if sum(s['kind']=='context' for s in selected)>=3 and c['kind']=='context':continue
        selected.append(dict(c));used+=cost
        if len(selected)>=7:break
    return selected


def describe(csv_path,pdf_path=None,word_budget=120):
    rows,columns=csv_shape(csv_path)
    prefix=f'This dataset contains {rows:,} rows and {len(columns)} columns.'
    result=dict(version=VERSION,method='csv_only' if pdf_path is None else 'codebook_extractive',
        csv_filename=csv_path.name,csv_sha256=sha(csv_path),rows=rows,columns=columns,
        word_budget=word_budget,paid_api_calls=0,model_calls=0,network_calls=0,
        code_sha256=sha(Path(__file__)),dimension_prefix=prefix)
    if pdf_path is None:
        available=max(0,word_budget-len(prefix.split())-2)
        chosen=columns[:min(12,available)]
        text=prefix+' Columns include '+', '.join(chosen)+'.'
        result.update(description=text,excerpts=[],matched_columns=[],unresolved_columns=columns,
            limitation='Schema-only local comparator: lists observed fields without inferring their meanings. It is not AutoDDG.')
        return result
    from pypdf import PdfReader
    reader=PdfReader(pdf_path);candidates=[];page_hashes={}
    for page,handle in enumerate(reader.pages,1):
        text=handle.extract_text(extraction_mode='layout') or ''
        page_hashes[str(page)]=hashlib.sha256(text.encode()).hexdigest()
        candidates+=field_rows(text,columns,page)
        # Later pages often contain unanchored continuation prose from other
        # tables; context extraction is restricted to the first PDF page.
        if page==1:candidates+=intro_sentences(text,page)
    budget=word_budget-len(prefix.split())
    excerpts=select(candidates,budget)
    lines=[prefix]
    for i,e in enumerate(excerpts,1):
        e['evidence_id']=f'E{i}';e['score']=score(e)
        lines.append((e['field_pattern']+': ' if e['kind']=='field_definition' else '')+e['quote'])
    matched=sorted({c for e in excerpts for c in e['matched_columns']})
    result.update(description='\n\n'.join(lines),excerpts=excerpts,
        documentation_filename=pdf_path.name,documentation_sha256=sha(pdf_path),page_text_sha256=page_hashes,
        candidate_count=len(candidates),matched_columns=matched,
        unresolved_columns=[c for c in columns if c not in matched],
        limitation='Verbatim excerpts, not an LLM paraphrase. Exact text does not establish applicability; ambiguity, stale documentation or layout errors can remain. Unmapped fields are unresolved, not necessarily absent from the documentation.')
    if len(result['description'].split())>word_budget:raise AssertionError('Word budget exceeded')
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--csv',type=Path,required=True);p.add_argument('--documentation',type=Path)
    p.add_argument('--word-budget',type=int,default=120);p.add_argument('--output',type=Path,required=True)
    args=p.parse_args()
    if args.word_budget<30:p.error('Use a word budget of at least 30')
    if args.output.exists():p.error('Preserve previous results; choose a new output file')
    result=describe(args.csv,args.documentation,args.word_budget)
    args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(result['description'])


if __name__=='__main__':main()
