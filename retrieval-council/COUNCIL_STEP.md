# Retrieval council step (RGBH-186)

A standing, paced step that any hourly research wave can run. Goal: get bots to the right ontology
node (problem, failure mode, fix) first time, and keep it that way as the graph grows toward 500k+ nodes.
Method follows Protocol 27 (blinded, alternate-route verification) and the blinded A/B plus zero-lift
ablation approach credited to Lauren Tan (@poteto), which this council weights favourably at first.
That weighting is a prior, not proof, and it is re-scored as benchmark evidence comes in.

## Budget per wave (pace within the weekly usage)

- At most **one** proposal per wave. Local CPU only: BM25/FTS5, local embedding and rerank models in a local venv. No cloud model calls for scoring.
- Scoring makes no judge calls (labels are frozen). The blinded critic is the only model-using role, and it is optional when weekly usage is above 60%.
- Stop the step after about 10 minutes of box CPU. If usage is above 80%, skip the step and log `skipped: usage`.

## Roles

1. **Proposer.** Pick the top item from the consider-but-test list below, or a new idea. Write the hypothesis and the predicted change (for example "MRR +0.02, p95 under 50 ms") in `LEDGER.jsonl` **before** running. Implement it as one new `s_<name>` strategy in `council.py`. Never edit the champion in place.
2. **Blinded critic.** A separate agent or session. It gets only the diff and the benchmark path, not the proposer's numbers or reasoning. It re-runs the benchmark from a clean checkout and recomputes the metrics by a second route (its own scorer or a spreadsheet, not `score.py`). It also runs one ablation: remove the new component and check the lift disappears. It writes its own numbers to the ledger.
3. **Lander.** Only when the proposer and critic numbers agree and the keep rule passes, land it through the normal wave PR flow (`verify` green, `scripts/verify_repo.py` with 0 privacy hits). Nothing merges unverified.

## Commands

```bash
<venv>/bin/python retrieval-council/council.py run --strategies qr_fts5,<challenger> --out /tmp/council-run.json
python3 retrieval-council/score.py retrieval-council/BENCH_v1.json /tmp/council-run.json   # refuses if the benchmark hash drifted
python3 retrieval-council/paired.py retrieval-council/BENCH_v1.json /tmp/council-run.json qr_fts5 <challenger>
```

## Keep rule (mechanical, fail closed)

Keep a challenger as the new champion only if **all** of these hold:

- The benchmark hash matches (`score.py` refuses otherwise). Never edit `BENCH_v1.json`; add `BENCH_v2.json` with its own hash.
- MRR is at least 0.01 above the champion, the wrong-node rate is not worse, and recall@10 is not worse by more than 0.005.
- The paired sign test (`paired.py`) gives p < 0.05, or p < 0.10 in two separate waves.
- Latency p95 is at most 50 ms at the current scale. Projected cost at 500k nodes is written down: embeddings at float32 are about 0.75 GB for 500k x 384, so int8 or an ANN index is needed.
- The critic's ablation shows the lift comes from the new component.

If it fails, log `discard` with the reason. Unproven ideas are never deleted: they move to the consider-but-test list with the test that would prove or refute them.

## Current state (v1, 2027-01-01, corpus dc49a18, 3,465 nodes, 297 queries)

Champion: **qr_fts5** (the production `scripts/qr.py` FTS5 path), because no challenger passed the keep rule.
Best raw scores: **fts5_rerank** (FTS5 + bge-small RRF, then a MiniLM cross-encoder over the top 30). It is not significant against qr_fts5 (37 better, 30 worse, p = 0.46) and p95 is about 540 ms.
Full numbers are in `results/v1-run.scores.json` and `results/v1-run-b.scores.json`. Every decision is in `LEDGER.jsonl`.

## Consider-but-test list (unproven, kept with a test)

| Idea | Test that proves or refutes it |
|---|---|
| fts5_rerank as champion | Passes the keep rule on BENCH_v2 (creator-language track), with p95 under 50 ms after a smaller or int8 reranker |
| fts5_bge_rrf (cheap hybrid, R@10 0.936) | Sign test p < 0.05 against qr_fts5 on v1+v2 combined; p95 under 50 ms |
| Graph walk, fixed (v1 let neighbours outrank seeds, wrong-node rate 0.633) | Neighbour weight at most 0.2 of the seed score; wrong-node rate at or below qr_fts5 |
| Taxonomy routing as a soft prior, not a hard top-3 domain filter (v1 R@10 0.626) | Add a domain-centroid bonus to FTS5 scores; R@10 not worse, MRR up |
| Engine routing as a soft boost (hard filter lost recall) | Same test as above, restricted to queries that name an engine |
| Local-AI query rewrite (symptom to canonical terms) | Fleet drafts rewrites offline; score on v2; must beat qr_fts5 MRR by 0.01 |
| Agentic lexical loop ("grep first", several FTS5 queries refined by a local AI) | Fleet runs it offline on v1 and v2; compare MRR and wall time |
| potion-base-8M (static embeddings) as a cheap first stage at 500k | Recall@50 of potion against qr_fts5 on v1; index build time and memory at a synthetic 500k |
| Field-weighted BM25 (name x3, tags x2) | Already partly in qr_fts5; ablate the weights to check for lift |

## Benchmark v2 (next)

v1 labels come from provenance (the node cites the question's thread), so node names often paraphrase the question and lexical methods are favoured.
v2 should add real creator wording from the games' garden logs and chats, labelled by two independent routes (decision judge, then a local-AI fleet judge). Only agreed labels count.
In the first attempt, only 4 of 40 garden problems had agreeing labels and 22 disagreed, so that track was left out of v1.
