"""Compare stage 2 labels across the original run and the two reruns in run1/ and run2/.

For each extraction found under run1/: gold-rule and extracted-rule labels from the original
(evaluation_outputs/<extractor>/<stem>/2_match.json), run1 and run2. Reports per extraction the coverage of
each run and the share of rules with the same label in all three, and overall Fleiss' kappa. Free.
"""
import glob, json, os, collections

HERE = os.path.dirname(os.path.abspath(__file__))
EVAL = os.path.dirname(HERE)


def labels(path):
    j = json.load(open(path, encoding='utf-8'))
    return ({g['id']: g['status'] for g in j['gold']}, {c['id']: c['status'] for c in j['cand']})


def coverage(g):
    return (sum(v == 'covered' for v in g.values()) + 0.5 * sum(v == 'partial' for v in g.values())) / len(g)


def fleiss(items):
    """items: list of label lists (same number of raters each)."""
    n = len(items[0]); cats = sorted({l for it in items for l in it})
    P = [(sum(it.count(c) ** 2 for c in cats) - n) / (n * (n - 1)) for it in items]
    pj = [sum(it.count(c) for it in items) / (len(items) * n) for c in cats]
    Pbar, Pe = sum(P) / len(P), sum(p * p for p in pj)
    return (Pbar - Pe) / (1 - Pe) if Pe < 1 else 1.0


rows, G, C = [], [], []
for p1 in sorted(glob.glob(os.path.join(HERE, 'run1', '**', '2_match.json'), recursive=True)):
    rel = os.path.relpath(p1, os.path.join(HERE, 'run1'))
    paths = [os.path.join(EVAL, rel), p1, os.path.join(HERE, 'run2', rel)]
    if not all(os.path.exists(p) for p in paths):
        print('incomplete:', rel); continue
    runs = [labels(p) for p in paths]
    gids, cids = list(runs[0][0]), list(runs[0][1])
    g_items = [[r[0][i] for r in runs] for i in gids]
    c_items = [[r[1][i] for r in runs] for i in cids]
    G += g_items; C += c_items
    disagree = collections.Counter(tuple(sorted(set(it))) for it in g_items if len(set(it)) > 1)
    rows.append((rel.split(os.sep)[-2], os.sep.join(rel.split(os.sep)[:-2]), len(gids), len(cids),
                 [round(coverage(r[0]), 3) for r in runs],
                 sum(len(set(it)) == 1 for it in g_items) / len(g_items),
                 sum(len(set(it)) == 1 for it in c_items) / max(len(c_items), 1), dict(disagree)))

print('| Extraction | Extractor | Gold | Extracted | Coverage (orig, r1, r2) | Range | Gold same x3 | Extracted same x3 |')
print('|---|---|---:|---:|---|---:|---:|---:|')
for stem, ex, ng, nc, cov, ga, ca, _ in rows:
    print(f'| {stem} | {ex} | {ng} | {nc} | {", ".join(f"{c:.2f}" for c in cov)} | {max(cov)-min(cov):.3f} | {ga:.1%} | {ca:.1%} |')
print()
print(f'Gold rules: {len(G)}, same label in all 3 runs: {sum(len(set(i))==1 for i in G)/len(G):.1%}, Fleiss kappa {fleiss(G):.3f}')
print(f'Extracted rules: {len(C)}, same label in all 3 runs: {sum(len(set(i))==1 for i in C)/len(C):.1%}, Fleiss kappa {fleiss(C):.3f}')
print('Gold-rule disagreements by label set:', dict(sum((collections.Counter(r[7]) for r in rows), collections.Counter())))
