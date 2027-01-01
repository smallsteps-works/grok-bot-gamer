#!/usr/bin/env python3
"""Score a council run against a frozen benchmark (zero dependencies).

Usage: python3 retrieval-council/score.py retrieval-council/BENCH_v1.json RUN.json
Refuses to score if the benchmark's queries no longer match its frozen sha256.
Metrics per strategy: recall@5, recall@10 (share of expected nodes found, averaged per query),
wrong-node rate (share of queries whose rank-1 node is not an expected node), MRR, latency.
"""
import hashlib, json, sys
from pathlib import Path


def bench_hash(queries):
    return hashlib.sha256(json.dumps(queries, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode('utf-8')).hexdigest()


def main():
    bench = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
    frozen = bench.get('sha256')
    actual = bench_hash(bench['queries'])
    if frozen != actual:
        print(f'BENCHMARK DRIFT: frozen {frozen} != actual {actual}. Do not edit a frozen benchmark; add a new version.')
        return 2
    run = json.loads(Path(sys.argv[2]).read_text(encoding='utf-8'))
    exp = {q['qid']: set(q['expected']) for q in bench['queries']}
    out = {}
    for st, r in run['results'].items():
        r5 = r10 = h1 = mrr = 0.0
        n = 0
        for row in r['rankings']:
            e = exp.get(row['qid'])
            if not e:
                continue
            t = row['top']
            n += 1
            r5 += len(e & set(t[:5])) / len(e)
            r10 += len(e & set(t[:10])) / len(e)
            h1 += 1 if t and t[0] in e else 0
            mrr += next((1 / (i + 1) for i, x in enumerate(t) if x in e), 0)
        if n != len(exp):
            print(f'{st}: ranked {n} of {len(exp)} benchmark queries')
        out[st] = dict(n=n, recall5=round(r5 / n, 3), recall10=round(r10 / n, 3), wrong_node_rate=round(1 - h1 / n, 3),
                       mrr=round(mrr / n, 3), latency_ms_median=r.get('latency_ms_median'), latency_ms_p95=r.get('latency_ms_p95'))
    print(f'benchmark {bench["version"]} sha256 {actual[:12]} OK; corpus {run.get("meta", {}).get("corpus_hash")}')
    for st, v in sorted(out.items(), key=lambda kv: (-kv[1]['mrr'], -kv[1]['recall10'])):
        print(f"{st:15s} R@5={v['recall5']:.3f} R@10={v['recall10']:.3f} wrong@1={v['wrong_node_rate']:.3f} "
              f"MRR={v['mrr']:.3f} lat_med={v['latency_ms_median']}ms p95={v['latency_ms_p95']}ms")
    Path(sys.argv[2]).with_suffix('.scores.json').write_text(json.dumps(out, indent=1) + '\n', encoding='utf-8')
    return 0


if __name__ == '__main__':
    sys.exit(main())
