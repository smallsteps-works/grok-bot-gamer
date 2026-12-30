# Apple App Store Rules Précis

> **Not authoritative.** Summary in our own words, last verified **2026-12-30**. The live pages win. Index: [scripts/platform_rules_index.json](../../scripts/platform_rules_index.json).

**Confidence:** high for the guidelines read on 2026-12-30 (page marked "Last Updated: October 16, 2026").

## Sources

| ID | Source | What it covers |
|---|---|---|
| apple_guidelines | [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) | Kids Category, purchases, privacy, kids data |
| apple_kids | [Kids apps and age-appropriate design](https://developer.apple.com/app-store/kids-apps/) | Age range APIs, parental permissions |

## Summary

- **Kids Category (1.3):** no links out of the app, purchasing opportunities or other distractions unless behind a parental gate; no sending personally identifiable or device information to third parties; should not include third-party analytics or advertising, with limited exceptions that collect no identifiers. Once in the category, later updates must keep meeting these rules.
- **Kids data (5.1.4):** apps intended primarily for kids should not include third-party analytics or advertising. Kids Category apps, or apps that can share personal information from minors, need a privacy policy and must follow children's privacy laws. Words like "For Kids" in metadata are reserved for the Kids Category.
- **Loot boxes (3.1.1):** apps offering loot boxes or other paid randomized virtual items must disclose the odds of each item type before purchase.
- **Privacy (5.1.1):** every app links a privacy policy in App Store Connect and in the app, explaining data collected, uses, third parties, retention and deletion. Collecting user or usage data needs consent even if anonymous, and data collection should be minimized.
- Age ratings come from the App Store Connect age rating questionnaire; declared age range and parental permission APIs can help tailor experiences for children.
- Analytics: App Store Connect analytics is aggregated and opt-in for users; see [OUTCOME_FEEDBACK.md](../OUTCOME_FEEDBACK.md) §4.

## Built-in systems to use

App Store Connect Analytics, age rating questionnaire, parental gates, Declared Age Range and PermissionKit, privacy nutrition labels.

## Open questions

- Regional age-assurance laws referenced by the Significant Change API were not reviewed in detail.
