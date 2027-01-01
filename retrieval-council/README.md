# Retrieval council (RGBH-186)

Frozen retrieval benchmark and competing strategies for reaching the right ontology node.
See [COUNCIL_STEP.md](COUNCIL_STEP.md) for the standing per-wave procedure and keep rule.

- `BENCH_v1.json`: 297 real creator problems (forum and Stack Exchange titles) mapped to expected nodes by provenance. Frozen; sha256 in `BENCH_v1.sha256`.
- `council.py`: strategies (bm25, qr_fts5, bge, potion, graph, taxonomy, engine routing, hybrid RRF, rerank). Needs numpy; embedding and rerank strategies also need fastembed and model2vec in a local venv.
- `score.py`: zero-dependency scorer (recall@5, recall@10, wrong-node rate, MRR, latency). Refuses to run on a drifted benchmark.
- `paired.py`: paired sign test between a champion and a challenger.
- `LEDGER.jsonl`: every proposal, critic check and keep/discard decision.
