#!/usr/bin/env python3
"""Paired keep/discard check: python3 paired.py BENCH.json RUN.json CHAMPION CHALLENGER
Counts queries where the challenger's first expected-node rank is better / worse than the champion's,
with a two-sided exact sign-test p-value (zero dependencies)."""
import json, math, sys
bench = json.load(open(sys.argv[1])); run = json.load(open(sys.argv[2]))
exp = {q['qid']: set(q['expected']) for q in bench['queries']}
def ranks(st):
    return {r['qid']: next((i for i, x in enumerate(r['top']) if x in exp[r['qid']]), 99) for r in run['results'][st]['rankings']}
a, b = ranks(sys.argv[3]), ranks(sys.argv[4])
w = sum(1 for q in a if b[q] < a[q]); l = sum(1 for q in a if b[q] > a[q]); n = w + l
p = min(1.0, 2 * sum(math.comb(n, i) for i in range(0, min(w, l) + 1)) / 2 ** n) if n else 1.0
print(f'{sys.argv[4]} vs {sys.argv[3]}: better {w}, worse {l}, ties {len(a) - n}, sign-test p={p:.3f}')
