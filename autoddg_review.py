"""Review-gated evidence audit and revision for saved AutoDDG prose.

No model, paid service or automatic semantic judge. Source provenance and exact
review bindings are machine-checked; factual interpretations require review.
"""
import hashlib
from pathlib import Path
import re
from local_codebook import csv_shape,norm,sha

VERSION='1.0'
CATEGORIES=('row_unit','population','time','measures','units','denominator','conditioning','uncertainty')
APPROVED={'assistant_source_reviewed','independent_human_reviewed'}


def text_sha(text):return hashlib.sha256(text.encode()).hexdigest()


def sentences(text):
    """Preserve the exact stripped sentence text used by review attestations."""
    return [s.strip() for s in re.split(r'(?<=[.!?])\s+(?=[A-Z])',text.strip()) if s.strip()]


def locate_sources(packet,source_root):
    matches=[]
    for csv in source_root.rglob(packet['csv_filename']):
        pdf=csv.parent/packet['documentation']['filename']
        if pdf.exists() and sha(csv)==packet['csv_sha256'] and sha(pdf)==packet['documentation']['sha256']:
            matches.append((csv,pdf))
    if len(matches)!=1:raise ValueError('Expected one hash-matched CSV/PDF pair: '+packet['dataset_id'])
    return matches[0]


def validate(packet,source_root):
    if text_sha(packet['baseline'])!=packet['baseline_sha256']:raise ValueError('Baseline hash mismatch')
    csv,pdf=locate_sources(packet,source_root)
    rows,columns=csv_shape(csv)
    if rows!=packet['rows'] or len(columns)!=packet['columns']:raise ValueError('Observed dimensions differ')
    ids=[f['fact_id'] for f in packet['facts']]
    if len(ids)!=len(set(ids)):raise ValueError('Duplicate fact ID')
    from pypdf import PdfReader
    page_text={i:norm(p.extract_text() or '') for i,p in enumerate(PdfReader(pdf).pages,1)}
    regions=None;verified=0
    for fact in packet['facts']:
        if fact['review_state'] not in APPROVED|{'needs_review','source_conflict'}:raise ValueError('Unknown review state')
        if not set(fact['categories'])<=set(CATEGORIES):raise ValueError('Unknown evidence category')
        if fact['review_state'] in APPROVED and not fact.get('review_note'):raise ValueError('Approved fact lacks review note')
        if not fact['evidence']:raise ValueError('Fact has no evidence')
        for evidence in fact['evidence']:
            if evidence.get('bbox'):
                if regions is None:
                    import pdfplumber
                    regions=pdfplumber.open(pdf)
                source=norm(regions.pages[evidence['page']-1].crop(evidence['bbox']).extract_text() or '')
            else:source=page_text[evidence['page']]
            if norm(evidence['quote']) not in source:raise ValueError('Evidence quote not found: '+fact['fact_id'])
            verified+=1
    if regions is not None:regions.close()
    allowed=set(ids);baseline_sentences=set(sentences(packet['baseline']))
    for review in packet.get('sentence_reviews',[]):
        if review['sentence'] not in baseline_sentences or text_sha(review['sentence'])!=review['sentence_sha256']:
            raise ValueError('Sentence attestation does not match baseline')
        if not set(review['supporting_fact_ids'])<=allowed:raise ValueError('Unknown supporting fact')
        if not set(review.get('complete_fact_ids',[]))<=allowed:raise ValueError('Unknown complete fact')
    for check in packet.get('coverage_review',[]):
        if check['fact_id'] not in allowed:raise ValueError('Unknown coverage fact')
        if check.get('excerpt') and check['excerpt'] not in packet['baseline']:raise ValueError('Invented baseline excerpt')
    return dict(csv_sha256=sha(csv),documentation_sha256=sha(pdf),verified_quotes=verified,
                observed_rows=rows,observed_columns=len(columns),source_files_verified=True)


def candidate_alerts(sentence,facts):
    """Narrow ontology mismatch warnings; never semantic verdicts or approvals."""
    if re.search(r"\b(?:not|never|without|rather than|instead of)\b|n't\b",sentence,re.I):return []
    approved=[f for f in facts if f['review_state'] in APPROVED]
    alerts=[]
    cz=[f['fact_id'] for f in approved if 'row_unit' in f['categories'] and 'commuting zone' in f['text'].lower()]
    if cz and re.search(r'\bcities\b|\beach city\b',sentence,re.I) and re.search(r'\b(?:dataset|rows?|entries|identifiers?|each)\b',sentence,re.I):
        alerts.append(dict(rule='possible_geographic_unit_mismatch',fact_ids=cz,reason='Reviewed row unit is commuting zone; sentence may call those units cities. Review scope before deciding.'))
    quartiles=[f['fact_id'] for f in approved if re.search(r'quartile.*income|income.*quartile',f['text'],re.I)]
    if quartiles and re.search(r'life expectancy',sentence,re.I) and re.search(r'\b(?:four|4|calendar) quarters\b',sentence,re.I):
        alerts.append(dict(rule='possible_income_group_vs_calendar_period_mismatch',fact_ids=quartiles,reason='Reviewed grouping is income quartiles; sentence uses quarters in the life-expectancy description.'))
    quintiles=[f['fact_id'] for f in approved if re.search(r'quintile',f['text'],re.I) and re.search(r'parents?|income',f['text'],re.I)]
    if quintiles and not quartiles and re.search(r'(?:quartile.{0,25}parental income|parental income.{0,25}quartile)',sentence,re.I):
        alerts.append(dict(rule='possible_parent_income_group_mismatch',fact_ids=quintiles,reason='Reviewed parent-income grouping uses quintiles; sentence may describe quartiles.'))
    return alerts


def audit(packet,description=None):
    description=packet['baseline'] if description is None else description
    bound=text_sha(description)==packet.get('reviews_description_sha256')
    facts={f['fact_id']:f for f in packet['facts']}
    attestations={r['sentence_sha256']:r for r in packet.get('sentence_reviews',[])} if bound else {}
    imported=packet.get('coverage_review',[]) if bound else []
    output=[]
    for index,sentence in enumerate(sentences(description),1):
        attestation=attestations.get(text_sha(sentence))
        findings=[c for c in imported if c.get('excerpt') and c['excerpt'] in sentence]
        bad=[c for c in findings if c['label']=='incorrect']
        if attestation and bad:raise ValueError('Review inputs disagree on a preserved sentence')
        direct=[f['fact_id'] for f in facts.values() if f['review_state'] in APPROVED and sentence==f['text']]
        if attestation:
            approved=all(facts[id]['review_state'] in APPROVED for id in attestation['supporting_fact_ids'])
            status='reviewed_supported_sentence' if approved else 'needs_review'
            refs=attestation['supporting_fact_ids'] if approved else []
        elif direct:status='exact_approved_fact';refs=direct
        elif bad:status='contains_prior_reviewed_error';refs=[c['fact_id'] for c in bad]
        else:status='unverified_sentence';refs=[]
        output.append(dict(sentence_id=f'S{index}',text=sentence,sentence_sha256=text_sha(sentence),
                           status=status,supporting_fact_ids=refs,rule_alerts=candidate_alerts(sentence,list(facts.values())),
                           imported_review_findings=[dict(check_id=c['check_id'],label=c['label'],reason=c['reason']) for c in findings]))
    checklist={}
    for category in CATEGORIES:
        eligible=[f for f in facts.values() if category in f['categories']]
        checklist[category]=dict(fact_ids=[f['fact_id'] for f in eligible],
            state='source_conflict' if any(f['review_state']=='source_conflict' for f in eligible)
            else 'reviewed_evidence_available' if any(f['review_state'] in APPROVED for f in eligible)
            else 'needs_review' if eligible else 'not_established_in_packet')
    return dict(description_sha256=text_sha(description),prior_reviews_bound_to_this_description=bound,
        sentence_audit=output,checklist=checklist,imported_target_reviews=imported,
        blocked_fact_ids=[f['fact_id'] for f in facts.values() if f['review_state']=='source_conflict'],
        unreviewed_fact_ids=[f['fact_id'] for f in facts.values() if f['review_state']=='needs_review'],
        limitation='Imported findings are existing source-review annotations, not automatic judgments. Unverified does not mean false. Category availability is not a semantic completeness score.')


def revise(packet,verification,word_budget=120):
    if not verification.get('source_files_verified'):raise ValueError('Verify local source files before revising')
    if verification.get('csv_sha256')!=packet['csv_sha256'] or verification.get('documentation_sha256')!=packet['documentation']['sha256']:
        raise ValueError('Verification receipt belongs to different sources')
    checked=audit(packet);facts={f['fact_id']:f for f in packet['facts']}
    if checked['blocked_fact_ids']:
        return dict(status='blocked_source_conflict',description=None,audit=checked,edits=[],
                    reason='Resolve the flagged source disagreement before automatically revising the description.')
    approved=[f for f in facts.values() if f['review_state'] in APPROVED]
    if not approved:
        return dict(status='blocked_no_reviewed_facts',description=None,audit=checked,edits=[],
                    reason='Provenance alone is insufficient. Review field binding, scope and meaning first.')
    prefix=f"This dataset contains {packet['rows']:,} rows and {packet['columns']} columns."
    budget=word_budget-len(prefix.split());selected=[];edits=[];complete=set()
    reviews={r['sentence_sha256']:r for r in packet.get('sentence_reviews',[])}
    # Reserve room for all reviewed essential facts before keeping optional prose.
    reserve=sum(len(f['text'].split()) for f in approved if f.get('essential'))
    for claim in checked['sentence_audit']:
        preserve=claim['status'] in {'reviewed_supported_sentence','exact_approved_fact'}
        cost=len(claim['text'].split())
        if preserve and cost+reserve<=budget:
            selected.append(claim['text']);budget-=cost
            complete.update(reviews.get(claim['sentence_sha256'],{}).get('complete_fact_ids',[]))
            if claim['status']=='exact_approved_fact':complete.update(claim['supporting_fact_ids'])
            edits.append(dict(operation='keep',sentence_id=claim['sentence_id'],text=claim['text'],fact_ids=claim['supporting_fact_ids']))
        else:
            edits.append(dict(operation='remove_from_draft',sentence_id=claim['sentence_id'],text=claim['text'],
                reason='Not verified as a whole sentence' if not preserve else 'Budget reserved for essential evidence',
                status=claim['status']))
    added=[]
    for fact in sorted(approved,key=lambda f:(not f.get('essential',False),f.get('priority',50),f['fact_id'])):
        if fact['fact_id'] in complete:continue
        cost=len(fact['text'].split())
        if cost>budget:continue
        selected.append(fact['text']);budget-=cost;complete.add(fact['fact_id']);added.append(fact['fact_id'])
        edits.append(dict(operation='add_reviewed_fact',fact_id=fact['fact_id'],text=fact['text'],evidence=fact['evidence']))
    omitted=[f['fact_id'] for f in approved if f['fact_id'] not in complete]
    unresolved_essential=[f['fact_id'] for f in facts.values() if f.get('essential') and f['fact_id'] not in complete]
    text=' '.join([prefix]+selected)
    if len(text.split())>word_budget:raise AssertionError('Budget exceeded')
    return dict(status='draft_with_unresolved_essentials' if unresolved_essential else 'draft_requires_independent_review',
                description=text,words=len(text.split()),word_budget=word_budget,audit=checked,edits=edits,
                included_fact_ids=sorted(complete),omitted_reviewed_fact_ids=omitted,
                unresolved_essential_fact_ids=unresolved_essential,
                checklist={category:dict(**entry,included_fact_ids=[id for id in complete if category in facts[id]['categories']])
                           for category,entry in checked['checklist'].items()},
                independent_human_review_completed=all(f['review_state']=='independent_human_reviewed' for f in approved),
                method='Deterministic assembly of reviewed facts with whole-sentence preservation. Not fresh model generation or an automatic semantic accuracy result.')
