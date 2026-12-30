# Steam Rules Précis

> **Not authoritative.** Summary in our own words, last verified **2026-12-30**. The live pages win. Index: [scripts/platform_rules_index.json](../../scripts/platform_rules_index.json).

**Confidence:** medium-high. The Steamworks onboarding rules, Content Survey and Subscriber Agreement were read on 2026-12-30. The Steam Distribution Agreement itself is not public as a normal web page, so its terms are known only through the summaries in Steamworks docs and the court-filed copy cited in [OUTCOME_FEEDBACK.md](../OUTCOME_FEEDBACK.md) §4.

## Sources

| ID | Source | What it covers |
|---|---|---|
| steam_onboarding | [Onboarding: Rules and Guidelines](https://partner.steamgames.com/doc/gettingstarted/onboarding) | Content that should not be published |
| steam_survey | [Content Survey](https://partner.steamgames.com/doc/gettingstarted/contentsurvey) | Required disclosures, ratings, AI content |
| steam_assets | [Graphical Asset Rules](https://partner.steamgames.com/doc/store/assets/rules) | Store art |
| steam_inventory | [Steam Inventory Schema](https://partner.steamgames.com/doc/features/inventory/schema) | Random item generators |
| steam_ssa | [Steam Subscriber Agreement](https://store.steampowered.com/subscriber_agreement/) | Age 13+, user rules |

## Summary

- Published content must comply with the Steam Distribution Agreement, the Subscriber Agreement, Steam Online Conduct guidelines and the Steam Privacy Policy.
- Steam lists content that should not be published, including hate speech, unlabeled or non-age-gated adult content, content the developer lacks rights to, illegal content, content that exploits children, malware, credential or payment phishing, ad-supported applications, blockchain apps that issue or exchange cryptocurrency or NFTs, and content that breaks payment-processor rules.
- Before review, the developer completes a Content Survey with general content (which generates regional ratings), mature content (all adult content in the build must be disclosed, even if inaccessible), and generative AI content (pre-generated and live-generated, with guardrails for live generation). Completing the survey does not excuse breaking the content rules.
- After approval, some survey answers can only be changed by contacting Steam Support, so updates that change content need a survey check.
- Steam accounts require users to be at least 13, and Steam says it is not intended for children under 13. Kid-friendly games on Steam still have parents and younger siblings as players; apply Protocol 19.
- Steamworks inventory supports random generators (chests). No Steamworks rule requiring odds disclosure was found in the pages read; local laws in some regions may still require it, and Apple and Google both require it. Treat odds disclosure as required by the honest-engagement rule regardless.
- Analytics and privacy: prefer Steam's aggregated reporting; see [OUTCOME_FEEDBACK.md](../OUTCOME_FEEDBACK.md) §4.

## Built-in systems to use

Steamworks sales and traffic reporting, Content Survey ratings, Steam Families settings, Steam Cloud saves.

## Open questions

- Steam Distribution Agreement text was not read directly.
- Whether Steam requires loot box odds disclosure: not found in the pages read.
