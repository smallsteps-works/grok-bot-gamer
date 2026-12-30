# Meta Quest (Meta Horizon Store) Rules Précis

> **Not authoritative.** Summary in our own words, last verified **2026-12-30**. The live pages win. Index: [scripts/platform_rules_index.json](../../scripts/platform_rules_index.json).

**Confidence:** medium. Pages were read through a web fetch on 2026-12-30; direct downloads returned HTTP 400, so no fingerprints are stored.

## Sources

| ID | Source | What it covers |
|---|---|---|
| meta_vrc | [Meta Horizon Store Virtual Reality Check (VRC) guidelines](https://developers.meta.com/horizon/resources/publish-quest-req/) (updated Dec 15, 2026) | Store requirements checklist |
| meta_content | [Content Guidelines](https://developers.meta.com/horizon/policy/content-guidelines/) (updated Dec 2, 2026) | Allowed content, children |
| meta_privacy | [Privacy Policy Requirements](https://developers.meta.com/horizon/policy/privacy-policy/) | Privacy policy contents |

## Summary

- Store apps must meet required VRC items covering packaging, performance, function, security, assets, ads, privacy, content and publishing.
- **Children:** the Content Guidelines list "applications directed to children or users under the age of 10" as not allowed. A kid-friendly Quest game must not be directed to children under 10; check the live page and Meta's current age rules before planning a children's Quest game.
- Content must not include pornography, excessive violence, hate, harassment, real-money gambling or cash-out of in-game currency, promotion of self-harm, deceptive content, or exploitation of sensitive events. Mature content is generally judged against an R-movie threshold.
- Developers are responsible on an ongoing basis for user conduct and user-generated content in their app. Apps with user-generated content must provide a way for users to report conduct.
- Ads must follow the advertising policy; ad-supported apps need a "Contains Ads" label; ads must not mimic system UI or cause accidental clicks.
- Privacy: a public HTTPS privacy policy that explains what user data is processed, how, why, and how to request deletion; process data only as described; keep the link current in the submission dashboard.
- Metadata must match in-app content.
- Analytics: Developer Dashboard engagement and funnel analytics; see [OUTCOME_FEEDBACK.md](../OUTCOME_FEEDBACK.md) §4.

## Built-in systems to use

Developer Dashboard User Engagement and Funnel analytics, platform reporting tools, VRC checklist.

## Open questions

- Direct downloads returned HTTP 400, so fingerprints are not stored.
- Whether Meta offers a separate path for teen audiences or parent-managed child accounts on Quest was not verified.
- Loot box odds disclosure on the Horizon Store was not found in the pages read.
