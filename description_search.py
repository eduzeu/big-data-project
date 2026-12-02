"""Evaluate dataset discovery with frozen queries and the same BM25 searcher."""
from collections import Counter
import hashlib
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CONDITIONS = ('csv_baseline', 'strict_paper_only', 'documentation_assisted')


def clean_description(text):
    text = re.sub(r'\[[^\]\n]+\]', '', text)
    text = re.sub(r'^This dataset contains [\d,]+ rows and [\d,]+ columns\.\s*', '', text)
    return text.strip()


def tokenize(text):
    return re.findall(r'[a-z0-9]+', text.lower())


def rank(query, documents):
    """Return positive-score hits only; tied scores share expected metrics below."""
    counts = {key: Counter(tokenize(text)) for key, text in documents.items()}
    lengths = {key: sum(value.values()) for key, value in counts.items()}
    avg = sum(lengths.values()) / len(counts) if counts else 0
    if not avg:
        return []
    df = Counter(term for value in counts.values() for term in value)
    hits = []
    for key, count in counts.items():
        score = 0
        for term in set(tokenize(query)):
            tf = count[term]
            if tf:
                idf = math.log(1 + (len(counts) - df[term] + .5) / (df[term] + .5))
                score += idf * tf * 2.5 / (tf + 1.5 * (.25 + .75 * lengths[key] / avg))
        if score > 0:
            hits.append({'dataset_id': key, 'score': score})
    return sorted(hits, key=lambda item: (-item['score'], item['dataset_id']))


def metrics(hits, relevant):
    # Each frozen query names one specific requested table. Average across all
    # positions in a tied score group instead of breaking ties using dataset IDs.
    match = next((h for h in hits if h['dataset_id'] == relevant), None)
    if match is None:
        return dict(mrr=0., hit_at_1=0., hit_at_3=0., ndcg_at_3=0.)
    before = sum(h['score'] > match['score'] + 1e-12 for h in hits)
    tied = sum(abs(h['score'] - match['score']) <= 1e-12 for h in hits)
    positions = range(before + 1, before + tied + 1)
    return dict(mrr=sum(1 / r for r in positions) / tied,
                hit_at_1=sum(r <= 1 for r in positions) / tied,
                hit_at_3=sum(r <= 3 for r in positions) / tied,
                ndcg_at_3=sum(1 / math.log2(r + 1) for r in positions if r <= 3) / tied)


def evaluate(comparison, queries, names):
    rows = []
    conditions = comparison.get('condition_order', CONDITIONS)
    for mode in ('description_only', 'title_and_description'):
        for condition in conditions:
            docs = {}
            for d in comparison['datasets']:
                value = d['conditions'][condition]
                text = '' if value['status'] == 'abstained' else clean_description(value['description'])
                docs[d['dataset_id']] = (names[d['dataset_id']] + '\n' if mode == 'title_and_description' else '') + text
            for q in queries:
                hits = rank(q['query'], docs)
                rows.append(dict(mode=mode, condition=condition, query_id=q['query_id'],
                                 **metrics(hits, q['relevant_dataset']), ranking=hits))
    summary = []
    for mode in ('description_only', 'title_and_description'):
        for condition in conditions:
            selected = [r for r in rows if r['mode'] == mode and r['condition'] == condition]
            summary.append(dict(mode=mode, condition=condition, queries=len(selected),
                **{m: sum(r[m] for r in selected) / len(selected)
                   for m in ('mrr', 'hit_at_1', 'hit_at_3', 'ndcg_at_3')}))
    return dict(summary=summary, per_query=rows)


def main():
    import argparse
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--comparison', type=Path, default=ROOT/'evaluation/comparison.json')
    p.add_argument('--queries', type=Path, default=ROOT/'evaluation/search_queries.json')
    p.add_argument('--output', type=Path, default=ROOT/'evaluation/search_results.json')
    a = p.parse_args()
    source = json.loads(a.queries.read_text())
    names = {d['dataset_id']: d['name'] for d in json.loads((ROOT/'papers/manifest.json').read_text())['datasets']}
    queries = source['queries']
    if len({q['query_id'] for q in queries}) != len(queries) or any(q['relevant_dataset'] not in names for q in queries):
        raise ValueError('Invalid query IDs or relevance labels')
    result = evaluate(json.loads(a.comparison.read_text()), queries, names)
    result.update(query_provenance=source['provenance'],
        query_sha256=hashlib.sha256(a.queries.read_bytes()).hexdigest(),
        comparison_sha256=hashlib.sha256(a.comparison.read_bytes()).hexdigest(),
        method='BM25 k1=1.5 b=0.75; lower-case alphanumeric tokens; tie-averaged metrics; no zero-score results',
        limitations=['Assistant-authored development queries after inspecting the collection; not a blind benchmark.',
                     'Ten candidates and one designated relevant table per query; broader relevance is not assessed.',
                     'Generation methods and output lengths differ. These results do not isolate retrieval augmentation.',
                     'Documentation-assisted descriptions had access to the same source definitions used to design queries.',
                     'Abstentions contribute no description text; all ten candidates and all queries are retained.'])
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps(result, indent=2)+'\n')
    for row in result['summary']:
        print(row)


if __name__ == '__main__':
    main()
