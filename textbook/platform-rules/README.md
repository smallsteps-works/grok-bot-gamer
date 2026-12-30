# Platform Rules Précis (Protocol 26)

> **These summaries are never authoritative.** They are short notes, written in our own words, that help a game bot know what to look for. The **live rules of each platform always win**. Every game bot must read the live rules itself at project start and again before publishing or updating, and an independent compliance-checker agent must check the game against those live rules and then cross-check this précis ([Protocol 26](../../GAMING_BOT_OPERATING_MANUAL.md)).

## Why précis and not copies

Copying every platform's rules would raise licensing questions and leave copies that quietly go stale. Instead each précis holds:

- a short summary in our own words of the rules that matter for building and publishing a game, with kid-friendly games in mind first (Phase 1 is Roblox);
- the official source URLs;
- `last_verified`: the date someone last read the live source and confirmed the summary;
- a fingerprint (SHA-256) of each source page's normalized visible text, so a later fetch can detect that the page changed;
- a confidence level (`high`, `medium`, `low`) and the open questions that could not be confirmed.

The machine-readable index is [scripts/platform_rules_index.json](../../scripts/platform_rules_index.json). `python3 scripts/platform_rules_check.py` validates it offline and lists stale précis (more than 30 days past `last_verified`). `python3 scripts/platform_rules_check.py --fetch` re-reads the sources and reports changed fingerprints. Fetching is never required in CI.

## Platforms

| Platform | Précis | Depth |
|---|---|---|
| Roblox (Phase 1) | [roblox.md](roblox.md) | Deepest: Terms and Creator Terms, Community Standards, paid random items, content ratings and Kids/Select, chat and text, privacy and third-party data |
| Steam | [steam.md](steam.md) | Summary |
| Google Play | [google-play.md](google-play.md) | Summary |
| Apple App Store | [apple-app-store.md](apple-app-store.md) | Summary |
| Meta Quest (Meta Horizon Store) | [meta-quest.md](meta-quest.md) | Summary |
| itch.io | [itch-io.md](itch-io.md) | Summary |
| Web / WebGPU hosting | [web-hosting.md](web-hosting.md) | Basics |

Analytics, privacy and disclosure rules for measuring how a game is played are already summarized per platform in [OUTCOME_FEEDBACK.md](../OUTCOME_FEEDBACK.md) §4. The précis link there instead of repeating it.

## Compliance report

The compliance checker follows [Blinded Independent Verification (Protocol 27)](../../playbooks/blind-independent-verification.md). It receives the game, target platforms, audience and the standard Protocol 26 checklist, without the builder's compliance conclusions, reasoning, self-assessment or confidence. It opens the live official rules itself and uses an alternate route, such as playing the game and observing purchases, chat and data behavior in a private test. It records those findings first, then compares them with the précis and reconciles any difference with the builder's view. Both views inform each fix, and every confirmed failure gets a regression check.

The compliance-checker agent writes its findings with [COMPLIANCE_REPORT_TEMPLATE.md](COMPLIANCE_REPORT_TEMPLATE.md).

## Reporting a rule change

When the live rules differ from a précis, the difference is recorded as an anonymized platform-rule report under the creator's existing Protocol 21 opt-in, then turned into a précis update pull request. Use the [platform rule change form](../../.github/ISSUE_TEMPLATE/platform-rule-change.yml). Never include creator names, account names, game titles, place IDs, links to a creator's game, or private project details.

## Staleness

A précis is **stale** when today is more than 30 days after its `last_verified`. A stale précis can still be used as a checklist of what to look for, but the checker must say it is stale, and the live-rules read becomes the only basis for pass or fail. The weekly Monday sweep runs the staleness check and refreshes the major platforms (Roblox first).
