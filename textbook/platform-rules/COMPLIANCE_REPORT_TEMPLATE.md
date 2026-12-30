# Platform Compliance Report Template (Protocol 26)

Saved silently in the project folder as `PLATFORM_COMPLIANCE_REPORT.md`. Never paste it into creator chat; summarize in one or two plain sentences (Core Principle #0). Do not include creator names, game titles, place IDs or private links in any copy shared with the repository.

Give the checker a blank copy of this report. Fill in the first sections without seeing the builder's assessment; fill in reconciliation afterward. See [Blinded Independent Verification (Protocol 27)](../../playbooks/blind-independent-verification.md).

```markdown
# Platform Compliance Report

- Platform(s): <roblox | steam | google_play | apple_app_store | meta_quest | itch_io | web_hosting>
- Check point: <project_start | pre_publish | pre_update>
- Checked on: <YYYY-MM-DD>
- Checker: independent compliance-checker agent (not the building agent)
- Blinding: <blind | partially_blind | not_independent>; anything disclosed: <none | details>
- Checker route(s): <live official rules | runtime playtest | test purchase | platform built-in check | other>; if no alternate route was available, why
- Target audience: <kids | under_16 | mixed | 16_plus | adults>
- Précis last_verified: <YYYY-MM-DD>  Précis stale (>30 days): <yes|no>
- Live sources read: <list of URLs with read date; list any that could not be fetched>

## Findings

| # | Rule (short, own words) | Live source (URL + section) | Status (pass / fail / not_applicable / unverified) | Précis match (yes / no / précis_missing) | Evidence in the game | Fix or note |
|---|---|---|---|---|---|---|
| 1 | | | | | | |

## Reconciliation (fill in after the blinded findings)

| # | Builder's route and view | Checker's route and view | Combined fix or explanation | Regression check |
|---|---|---|---|---|
| 1 | | | | |

## Live rules vs précis differences

| # | Platform | Source URL | What the précis says | What the live rules say | Suggested précis change |
|---|---|---|---|---|---|

## Built-in platform systems

| Need (analytics, chat, policy checks, ratings, reporting) | Built-in system used | If not used, why |
|---|---|---|

## Result

- Blocking failures: <count>
- Unverified items (source not reachable): <count>
- Précis differences to report back: <count>
- Report-back status: <not_needed | local_only_no_opt_in | drafted_for_creator_review | submitted_with_opt_in>
- Owner approval for publishing (Protocol 13): <pending | given>
```

**Status meanings.** `pass`: the game meets the live rule with evidence. `fail`: it does not; fix before publishing. `not_applicable`: the rule does not apply to this game. `unverified`: the live source could not be read; never mark unverified items as pass.

**Précis match.** `yes` if the précis agrees with the live rule, `no` if they differ (add a row to the differences table), `précis_missing` if the précis does not cover the rule.
