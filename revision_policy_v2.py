"""Fact-level retention policy with reviewed wording and explicit budget overflow.

A controlled assembler, not a model or automatic semantic judge. Correct
clauses from mixed baseline sentences are represented by reviewed facts.
"""
import copy,csv,json,math,re,statistics
from pathlib import Path
import autoddg_review as old
from local_codebook import sha
from second_review.review_utils import sentence_units

VERSION='2.0'
APPROVED=old.APPROVED


def canonical(text):return re.sub(r'\s+',' ',text.strip()).casefold()


def is_dimension_restatement(text,packet):
    return bool(re.search(r'\b'+'(?:'+re.escape(f"{packet['rows']:,}")+'|'+str(packet['rows'])+')'+r'\s+rows\b',text,re.I)
                and re.search(r'\b'+str(packet['columns'])+r'\s+columns\b',text,re.I))


def validate_packet(packet,source_root):
    if packet['baseline_sha256']!=old.text_sha(packet['baseline']):raise ValueError('Baseline changed')
    csv_path,pdf=old.locate_sources(packet,source_root)
    ids={f['fact_id'] for f in packet['facts']}
    if len(ids)!=len(packet['facts']):raise ValueError('Duplicate fact ID')
    # Reuse the old source verifier only for PDF quotations, not its assembly policy.
    pdf_packet=copy.deepcopy(packet)
    pdf_packet['facts']=[dict(f,evidence=[e for e in f['evidence'] if e.get('kind','pdf')=='pdf'])
                         for f in packet['facts'] if any(e.get('kind','pdf')=='pdf' for e in f['evidence'])]
    pdf_packet['sentence_reviews']=[];pdf_packet['coverage_review']=[]
    proof=old.validate(pdf_packet,source_root)
    with csv_path.open(newline='',encoding='utf-8-sig') as stream:rows=list(csv.DictReader(stream))
    csv_checks=[]
    for fact in packet['facts']:
        if fact['review_state'] not in APPROVED|{'needs_review','source_conflict'}:raise ValueError('Unknown review state')
        if not fact['evidence']:raise ValueError('No evidence')
        if fact['review_state']in APPROVED and not fact.get('review_note'):raise ValueError('Approved fact lacks review note')
        if not set(fact['categories'])<=set(old.CATEGORIES):raise ValueError('Unknown category')
        for span in fact.get('retains_original_spans',[]):
            if span['baseline_sha256']!=packet['baseline_sha256'] or span['text']not in packet['baseline']:
                raise ValueError('Retention review belongs to different original text')
        seen_variants=set()
        for variant in fact['variants']:
            if variant['review_state']not in APPROVED|{'needs_review','source_conflict'}:raise ValueError('Unknown variant review state')
            if variant['variant_id']in seen_variants:raise ValueError('Duplicate variant ID')
            seen_variants.add(variant['variant_id'])
            if old.text_sha(variant['text'])!=variant['text_sha256']:raise ValueError('Variant text changed after review')
            if variant['review_state']in APPROVED and not variant.get('review_note'):raise ValueError('Unreviewed wording')
            if is_dimension_restatement(variant['text'],packet):raise ValueError('Dimension repetition in a fact')
            if variant['review_state']in APPROVED and any(e.get('kind')=='csv_statistic'and e.get('operation')=='mean'for e in fact['evidence']) and not re.search(r'\bunweighted\b',variant['text'],re.I):
                raise ValueError('Computed cell means must state unweighted interpretation')
        for e in fact['evidence']:
            if e.get('kind','pdf')!='csv_statistic':continue
            op=e['operation'];column=e.get('column')
            if op=='missing_cells':value=sum(not v.strip() or v.lower()in {'nan','na','null'} for row in rows for v in row.values())
            elif op=='schema_contains':value=column in (rows[0]if rows else {})
            else:
                if column not in rows[0]:raise ValueError('Unknown numeric column')
                values=[float(row[column])for row in rows if row[column].strip()and row[column].lower()not in {'na','nan','null'}]
                if op=='mean':value=statistics.mean(values)
                elif op=='min':value=min(values)
                elif op=='max':value=max(values)
                else:raise ValueError('Unknown CSV operation')
            if not math.isclose(float(value),float(e['expected']),rel_tol=1e-10,abs_tol=1e-10):raise ValueError('CSV statistic changed')
            csv_checks.append(dict(fact_id=fact['fact_id'],operation=op,column=column,value=value))
    proof.update(csv_checks=csv_checks,packet_sha256=old.text_sha(json.dumps(packet,sort_keys=True)))
    return proof


def choose(facts,budget):
    """Multiple-choice knapsack over reviewed wording; no unreviewed compression.

    Lexicographic objective: required facts, retained original facts, all facts,
    then prefer shorter wording. A skip is always recorded as an omission.
    """
    states={0:((0,0,0),())}
    for fact in facts:
        options=[v for v in fact['variants'] if v['review_state']in APPROVED]
        next_states=dict(states)
        for used,(score,chosen)in states.items():
            for variant in options:
                cost=len(variant['text'].split())
                if used+cost>budget:continue
                gain=(int(fact.get('essential',False)),int(bool(fact.get('retains_original_spans'))),1)
                proposal=(tuple(a+b for a,b in zip(score,gain)),chosen+((fact['fact_id'],variant['variant_id']),))
                key=used+cost
                if key not in next_states or proposal[0]>next_states[key][0]or(proposal[0]==next_states[key][0]and proposal[1]<next_states[key][1]):
                    next_states[key]=proposal
        states=next_states
    best=max(states,key=lambda cost:(states[cost][0],-cost))
    return list(states[best][1])


def render(prefix,selections,facts):
    byid={f['fact_id']:f for f in facts};pieces=[prefix];seen=set();trace=[]
    for id,variant_id in selections:
        fact=byid[id];variant=next(v for v in fact['variants']if v['variant_id']==variant_id)
        key=canonical(variant['text'])
        if key not in seen:
            pieces.append(variant['text']);seen.add(key)
        trace.append(dict(fact_id=id,variant_id=variant_id,text=variant['text'],evidence=fact['evidence'],
                          retains_original_spans=fact.get('retains_original_spans',[]),reason=fact['purpose']))
    text=' '.join(pieces)
    # Exact duplicate wording may share coverage, but is never printed twice.
    units=sentence_units(text)
    duplicates=[s for s in units if units.count(s)>1]
    return text,trace,sorted(set(duplicates))


def revise(packet,verification,word_budget=120):
    if not verification.get('source_files_verified')or verification['csv_sha256']!=packet['csv_sha256']or verification['documentation_sha256']!=packet['documentation']['sha256']:
        raise ValueError('Verify matching source files first')
    if verification.get('packet_sha256')!=old.text_sha(json.dumps(packet,sort_keys=True)):
        raise ValueError('Packet changed after verification')
    conflicts=[f['fact_id']for f in packet['facts']if f['review_state']=='source_conflict']
    if conflicts:return dict(status='blocked_source_conflict',description=None,full_description=None,conflict_fact_ids=conflicts)
    approved=[f for f in packet['facts']if f['review_state']in APPROVED and any(v['review_state']in APPROVED for v in f['variants'])]
    if not approved:return dict(status='blocked_no_reviewed_facts',description=None,full_description=None)
    prefix=f"This dataset contains {packet['rows']:,} rows and {packet['columns']} columns."
    chosen=choose(approved,word_budget-len(prefix.split()))
    brief,trace,duplicates=render(prefix,chosen,approved)
    # An uncapped evidence-complete view prevents budget-limited loss being hidden.
    full_choices=[(f['fact_id'],next((v for v in f['variants']if v['variant_id']=='full'and v['review_state']in APPROVED),
                       next(v for v in f['variants']if v['review_state']in APPROVED))['variant_id'])for f in approved]
    full,full_trace,full_duplicates=render(prefix,full_choices,approved)
    included={pair[0]for pair in chosen}
    omissions=[dict(fact_id=f['fact_id'],essential=f.get('essential',False),retains_original=bool(f.get('retains_original_spans')),
                    reason='Not selected within the fixed brief budget',evidence=f['evidence'])for f in approved if f['fact_id']not in included]
    unreviewed=[f['fact_id']for f in packet['facts']if f['review_state']not in APPROVED]
    if len(brief.split())>word_budget:raise AssertionError('Word limit exceeded')
    if duplicates or full_duplicates:raise AssertionError('Duplicate sentence in output')
    return dict(version=VERSION,status='draft_with_explicit_brief_omissions'if omissions or unreviewed else'draft_requires_review',
        description=brief,full_description=full,word_budget=word_budget,brief_words=len(brief.split()),full_words=len(full.split()),
        brief_characters=len(brief),full_characters=len(full),included_fact_ids=sorted(included),
        full_included_fact_ids=[id for id,_ in full_choices],brief_omissions=omissions,unreviewed_fact_ids=unreviewed,
        edit_trace=trace,full_edit_trace=full_trace,dimension_statements=1,duplicate_sentences=[],
        model_calls=0,paid_api_calls=0,
        limitation='Known, assistant-reviewed fact and wording bank. Coverage counts are assembly/retention checks, not independent semantic accuracy. The full view has no comparable word cap; assess the brief separately.')
