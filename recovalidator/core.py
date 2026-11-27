import math

def ranking_metrics(ranking, relevant, k):
    if k < 1 or len(ranking) != len(set(ranking)):
        raise ValueError('Positive k and unique ranked IDs are required')
    relevant = set(relevant)
    if not relevant:
        raise ValueError('At least one relevant item is required')
    hits = [int(item in relevant) for item in ranking[:k]]
    dcg = sum(hit / math.log2(i + 2) for i, hit in enumerate(hits))
    ideal = sum(1 / math.log2(i + 2) for i in range(min(k, len(relevant))))
    return {'recall': sum(hits) / len(relevant), 'ndcg': dcg / ideal,
            'mrr': next((1 / (i + 1) for i, hit in enumerate(hits) if hit), 0.)}

from collections import Counter
import numpy as np

def run(data):
    catalog = set(data['catalog'])
    popularity = Counter(i for history in data['train'].values() for i in set(history))
    metrics = {'popularity': [], 'candidate': []}
    per_user = []
    recommendations = set()
    skipped = 0
    for user, relevant in data['test'].items():
        seen = set(data['train'].get(user, []))
        eligible = catalog - seen
        relevant = set(relevant) & eligible
        if not relevant:
            skipped += 1
            continue
        candidate = data['rankings'][user]
        if not set(candidate) <= eligible:
            raise ValueError('Rankings contain seen or unavailable items')
        baseline = sorted(eligible, key=lambda i: (-popularity[i], i))
        recommendations.update(candidate[:data['k']])
        row = {'user': user}
        for name, ranking in [('popularity', baseline), ('candidate', candidate)]:
            value = ranking_metrics(ranking, relevant, data['k'])
            metrics[name].append(value)
            row[name] = value
        per_user.append(row)
    if not per_user:
        raise ValueError('No evaluable users')
    return {'dataset': data['dataset'], 'k': data['k'], 'users': len(per_user), 'skipped_users': skipped,
            'means': {name: {key: float(np.mean([r[key] for r in rows])) for key in rows[0]} for name, rows in metrics.items()},
            'candidate_catalog_coverage': len(recommendations) / len(catalog), 'per_user': per_user}
