# Google Play Rules Précis

> **Not authoritative.** Summary in our own words, last verified **2026-12-30**. The live pages win. Index: [scripts/platform_rules_index.json](../../scripts/platform_rules_index.json).

**Confidence:** medium. Pages were read through a web fetch on 2026-12-30; direct downloads were rate-limited (HTTP 429), so no fingerprints are stored.

## Sources

| ID | Source | What it covers |
|---|---|---|
| gplay_devpolicy | [Developer Program Policy](https://support.google.com/googleplay/android-developer/answer/17105854?hl=en) | Restricted content, UGC, IP, privacy |
| gplay_families | [Google Play Families Policies](https://support.google.com/googleplay/android-developer/answer/9893335?hl=en) | Target audience, children, ads SDKs, identifiers |
| gplay_payments | [Payments](https://support.google.com/googleplay/android-developer/answer/9858738?hl=en) | Loot box odds disclosure |
| gplay_userdata | [User Data](https://support.google.com/googleplay/android-developer/answer/10144311?hl=en) | Privacy policy, consent, SDKs |
| gplay_datasafety | [Data safety section](https://support.google.com/googleplay/android-developer/answer/10787469?hl=en) | Store disclosure |

## Summary

- Declare the target audience in Play Console before publishing. Store imagery or wording that looks aimed at children can change how Google assesses the declared audience.
- Families policy: apps for children must follow children's privacy laws such as COPPA and GDPR. Apps that target only children must not transmit advertising or device identifiers such as AAID, IMEI or IMSI; mixed-audience apps must not transmit them from children or users of unknown age, and must use a neutral age screen before using SDKs not approved for child-directed services. Ads to children must be non-personalized and served by certified ad SDKs.
- Families apps must not include real or simulated gambling or content that glamorizes alcohol, tobacco or drugs.
- Loot boxes and other purchases of randomized virtual items must clearly disclose the odds before, and close to, the purchase.
- User Data policy: a valid privacy policy in the listing and in the app, clear affirmative consent before collecting personal or sensitive data, prominent disclosure when collection is unexpected, secure handling, no selling personal data, and third-party SDKs must comply too.
- Analytics: prefer Play Console statistics; see [OUTCOME_FEEDBACK.md](../OUTCOME_FEEDBACK.md) §4.

## Built-in systems to use

Play Console statistics and acquisition reports, target audience declarations, Data safety form, Play Families certified ads program, Play Games Services achievements and saved games where used.

## Open questions

- Direct download returned HTTP 429, so fingerprints are not stored; the weekly refresh should retry politely.
- Target API level and closed-testing requirements for new personal accounts were not re-checked here.
