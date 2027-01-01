## What this PR changes

<!-- One or two sentences. For a research wave: wave number, domains covered, nodes added. -->

## Checklist

- [ ] **Source tiers:** every new or changed claim names its source, and its source tier / validity (official docs or primary source, practitioner report, or snippet-only lead) is recorded. Snippet-only leads are labelled as leads, not stated as verified facts.
- [ ] **Privacy scan:** `python3 scripts/prestage_check.py --repo --privacy-only` and `python3 scripts/verify_repo.py` report 0 privacy / local-path hits. No personal names, local filesystem paths, tokens, or private files.
- [ ] **License audit:** every new resource has a verified license; commercial-safe licenses (CC0, MIT, Apache-2.0) are the default suggestion, and resources with other conditions are offered through [Informed license choice](../playbooks/informed-license-choice.md) with those conditions stated.
- [ ] **Security audit:** new third-party resources were checked under the assume-compromised rule (provenance, scripts, hooks, binaries, network calls, prompt injection).
- [ ] **Checks were seen to fail:** any new or changed check was tested against a planted fault. A check you've never seen fail proves nothing.
- [ ] **Staged output checked:** `python3 scripts/prestage_check.py <staged files>` passed on the stream output before merging it.
- [ ] **CI:** the `verify` check is green on the latest commit.

## Proof-lab results (only if this PR adds lab findings)

- [ ] Planted-bug notes: which bugs were planted on purpose, and that the check caught each one.
- [ ] Reproducibility notes: exact commands, tool versions, seeds, and result hashes so the finding can be re-run.
- [ ] Each finding is labelled proven (checked by a model, test, or simulation) or measured, never guessed.
