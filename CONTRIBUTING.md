# Contributing

Thanks for helping improve the Game-Building Grok Bot knowledge base. Please open an issue first for large changes, and keep personal names, local paths, tokens, and private files out of every contribution.

## Pull-request wave flow

Research waves no longer go straight to `main`. Each wave lands through one pull request:

1. Create a branch `wave-N` from the latest `main`.
2. Merge the wave's staged stream output on that branch, then run the checks locally:
   `python3 scripts/shard_store.py validate`, `python3 scripts/qr.py --check`,
   `python3 scripts/prestage_check.py <staged files>`, and `python3 scripts/verify_repo.py`.
3. Commit, push `wave-N`, and open one pull request for the wave. Fill in the pull request checklist.
4. Wait for the `verify` CI check to pass. Fix anything that fails on the same branch.
5. Independent reviews of submitted nodes follow [Blinded Independent Verification (Protocol 27)](playbooks/blind-independent-verification.md). The director reviews and merges the pull request. `main` is protected: changes arrive through pull requests, and force-pushes and deletion are blocked.
6. Tag the merge commit `wave-N` and publish a short GitHub release with notes from the wave.

## Checks

- A check you've never seen fail proves nothing. When adding or changing a check, plant a fault and confirm the check catches it.
- `scripts/prestage_check.py` flags local paths, private tokens, and unverified numeric claims in staged stream files. `--repo --privacy-only` scans the committed repository for local paths and private tokens.

## Future proof-lab gate

A proof lab is planned that builds and tests games under strict constraints and records findings it has proven by running checks, models, or simulations. Once it is integrated, lab results will arrive as pull requests too, and will additionally need:

- planted-bug evidence showing the lab's checks catch known faults;
- reproducibility notes (commands, tool versions, seeds, result hashes);
- each finding labelled proven or measured, never guessed;
- the lab's own schema check inside `scripts/verify_repo.py`.

Bots may merge their own pull requests only after the automated checks and an independent review pass; that review follows [Blinded Independent Verification (Protocol 27)](playbooks/blind-independent-verification.md) within its budget.

## Submitting a node derived from nearby solutions

Submit one complete node per line in a JSONL file. Older nodes and directly sourced nodes may omit `insight_trace`. A node derived from neighboring solutions should include it and carry the `nearby_derived` tag. The same `insight_trace` object is stored on the accepted node. See [Protocol 25](playbooks/nearby-solution-reasoning.md) for the format.

Run `python3 scripts/insight_trace.py validate <submission.jsonl> --require-trace`, then `python3 scripts/prestage_check.py <submission.jsonl>`. Maintainers add accepted nodes with `python3 scripts/shard_store.py append <submission.jsonl>`. Sharing a derived node is opt-in and requires an anonymized contribution; the [derived-node issue form](.github/ISSUE_TEMPLATE/derived-node.yml) is an alternative to a pull request.
