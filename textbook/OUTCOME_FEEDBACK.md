# Anonymous Game-Outcome Feedback Loop (Real-World Signal for Protocol 22 and Genre-Mood Priors)

> **Agent-side design.** This describes how a finished game's anonymous, aggregate outcomes can tell the bot which ethos principles and tactics actually worked for a genre and mood. It is a design plus platform rules, not a tracking SDK. Nothing here authorizes collecting player data; publishing and any data collection still need owner approval (Protocol 13).

> **Plain-English Promise:** After a game is out, the bot can learn from how players actually play it: how far they get, how it spreads, and how often they come back. It uses the platform's own summary numbers wherever possible, never anything that identifies a player, tells players about it in the game's terms or description, and shares results onward only if the creator says yes.

---

## 1. What the Owner Asked For

Different genres have different moods, so bots apply **likelihood first** ([GAME_ETHOS.md](GAME_ETHOS.md) §4), **then test what works best**. The real-world test is that "the game created by the bot is somehow tracked or gives anonymous feedback on its success (how much of the game gets played, how much it spreads, how often players replay)". This is disclosed "in the terms of service for the game (unless metrics are banned by a given platform)".

---

## 2. The Three Outcome Signals

| Signal | Meaning | Preferred source (platform aggregate) | Normalized score |
|---|---|---|---|
| **Played** (completion and depth) | How far players get: onboarding and progression funnel completion, share of players reaching key milestones, average session time, first-session minute-by-minute retention | Platform funnel and engagement dashboards; server-side funnel or custom events only when the dashboard lacks the milestone | Funnel completion of the main progression path, and session depth relative to the genre benchmark when one exists |
| **Spread** | How the game reaches new players: visits, impressions, new users, share-link visits, store conversion | Platform acquisition dashboards | New users and share-driven visits relative to the game's own earlier weeks (trend, not absolute size) |
| **Replay** | How often players return: D1 / D7 retention, sessions per player | Platform retention and engagement dashboards | D1 and D7 relative to the game's own baseline or a published genre benchmark |

Composite outcome score (0..1), used only as evidence:

`outcome = 0.40 * played + 0.25 * spread + 0.35 * replay`

Each component is scaled against the **same game's earlier version** or a same-genre baseline, so a small game is not punished for its size. The weights are a starting proposal (`consider_but_test`), to be revisited once real outcome data exists.

**Guard against metric gaming.** Outcome gains never justify breaking the honest-engagement rule ([GAME_ETHOS.md](GAME_ETHOS.md) §2). A version that raises replay through pressure mechanics fails the gate regardless of its numbers. Revenue is deliberately not an outcome signal here.

---

## 3. Flow

1. **Likelihood first.** The bot picks ethos principles from [scripts/genre_mood_priors.json](../scripts/genre_mood_priors.json).
2. **Pre-release test.** Close alternatives may be compared with small blind Protocol 22 trials when usage headroom allows.
3. **Platform check before release.** Look up the target platform in §4. If the platform bans the needed collection, skip it and rely on whatever aggregate dashboard the platform provides, or on playtests.
4. **Disclosure.** Add the disclosure clause (§5) to the game's terms, privacy policy or store description, as the platform requires.
5. **Prefer platform aggregates.** Read the platform's own dashboards (already aggregated). Add custom events only for a milestone the dashboard does not show, logged server-side, with no identifiers in event names or custom fields.
6. **Local record.** The creator (or the bot with the creator's access) records aggregate numbers locally in `.grok-bot-local/outcome_feedback.jsonl` (gitignored): `genre`, `mood`, `platform`, `ethos_principle_ids`, `played`, `spread`, `replay`, `cohort_size`, `period_days`, `source` (dashboard or custom events). No game title, creator name, player IDs or URLs.
7. **Update priors.** For each principle used, blend the outcome into its genre-mood prior with the Protocol 22 shrinkage formula: `posterior = (n0 * prior + sum(outcome_scores)) / (n0 + n_outcomes)`. Count an outcome only when `cohort_size >= 100` players and `period_days >= 7`, so noise from tiny samples does not move priors. The honest-engagement gate is never updated.
8. **Share onward only with creator opt-in.** Anonymized outcome summaries may join the Protocol 21 field-report pipeline only after the creator agrees to the existing opt-in wording: *"Allow me (your Game-Building Grok Bot) to compare the efficiency and quality of different resources as I create your game, and update the background resources with this anonymized information to optimize your gaming development (no personal info, game titles, or private files)."* The same rules apply: scrubbed text, opt-in submission only, 3-creator minimum before community rankings change. Without opt-in, outcomes stay local to that creator's bot.

---

## 4. Per-Platform Rules (Checked December 30, 2026)

Broader platform rules (terms, content, monetization, ratings, privacy) are summarized as non-authoritative précis in [platform-rules/](platform-rules/README.md) under Protocol 26. Always read the live rules.

Prefer platform-provided aggregate analytics everywhere. "Custom tracking" means code in the game that records player behavior.

| Platform | Aggregate analytics the platform provides | Custom tracking | Must disclose | Banned or restricted |
|---|---|---|---|---|
| **Roblox** | Creator Dashboard: Retention (D1/D7/D30, cohort tables, 7D playtime per user), Engagement (average session time, new-user first-session retention by minute), Acquisition (new users by source, share-link visits). [Retention](https://create.roblox.com/docs/production/analytics/retention), [Engagement](https://create.roblox.com/docs/production/analytics/engagement), [Acquisition](https://create.roblox.com/docs/production/analytics/acquisition) | `AnalyticsService` funnel, journey, economy and custom events; server-side only, published games only; up to 100 custom event names, 3 custom fields; custom-field values collapse into "Other" after 8,000 combined values; charts take about 24 h. [Event types](https://create.roblox.com/docs/production/analytics/event-types), [Custom events](https://create.roblox.com/docs/production/analytics/custom-events), [Funnel events](https://create.roblox.com/docs/production/analytics/funnel-events). Experiments can A/B test playtime and retention. [Experiments](https://create.roblox.com/docs/production/experiments) | Roblox itself collects and aggregates; keep any creator privacy notice accurate | Creators may not track Roblox users across third-party platforms, build behavioral profiles outside Roblox, send individual user data to outside services, or expose one user's data to another; protected data includes User IDs, usernames, display names and individual behavioral history. [Roblox staff reminder, June 2026](https://devforum.roblox.com/t/a-reminder-about-user-privacy-and-third-party-integrations/4665118). [Community Standards](https://about.roblox.com/community-standards) restrict sharing or requesting personal information. **Design rule:** keep outcome data inside Roblox analytics; never export per-player records off platform. |
| **Steam (PC)** | Steamworks Sales Data (sales and usage data generated by Valve, "aggregate and anonymous with respect to individual Steam Account Owners") and aggregated store traffic reporting; Steam ended Google Analytics support citing player privacy and built aggregated reporting into Steam instead. [Steamworks traffic reporting note](https://partner.steamgames.com/doc/marketing/google_analytics) | Allowed in principle through the developer's own systems, subject to law and the developer's privacy policy | Developer must comply with applicable laws and its own privacy policy when processing personal data (Steam Distribution Agreement §8.2(d); text consulted in a [public court-filed copy](https://storage.courtlistener.com/recap/gov.uscourts.wawd.298754/gov.uscourts.wawd.298754.713.0.pdf)). Put the disclosure in the game's privacy policy or EULA shown on the store page | No Steam rule found that bans anonymous aggregate gameplay metrics. Do not collect personal data beyond what is disclosed. |
| **Google Play (Android)** | Play Console statistics and acquisition reports (acquisitions, returning users, store listing performance). [Play Console acquisition and retention](https://support.google.com/googleplay/android-developer/answer/6263332?hl=en) | Allowed with disclosure | Privacy policy, Data safety section, and consent for personal and sensitive data; disclose access, collection, use and sharing. [User Data policy](https://support.google.com/googleplay/android-developer/answer/13316080?hl=en) | Families apps targeting children must not transmit AAID, IMEI and other persistent identifiers from children (or users of unknown age in mixed audiences), and must not collect persistent identifiers from children. [Families policy](https://play.google.com/about/families/ads-monetization). Persistent device IDs must not be linked to personal data. |
| **Apple App Store (iOS, iPadOS, macOS)** | App Store Connect Analytics: downloads, sessions, active devices, retention; usage data comes only from users who agreed to share diagnostics and usage with developers, and is aggregated or not personally identifying. [App usage](https://developer.apple.com/help/app-store-connect-analytics/engagement/app-usage/), [App Analytics & Privacy](https://www.apple.com/legal/privacy/data/en/app-analytics/) | Allowed with disclosure and consent | Privacy policy link in App Store Connect and in the app; privacy nutrition labels; consent for collecting user or usage data even if anonymous. [Guidelines 5.1.1](https://developer.apple.com/app-store/review/guidelines/) | App Tracking Transparency permission is required to track users across other companies' apps and websites or share with data brokers; first-party aggregate analytics is not tracking. [ATT](https://developer.apple.com/support/user-privacy-and-data-use/). Kids Category and apps primarily for kids should not include third-party analytics, and Kids Category apps may not send personally identifiable or device information to third parties (Guidelines 1.3, 5.1.4). |
| **Meta Quest (VR)** | Developer Dashboard User Engagement (active users, time spent per user and session, retention; needs 100+ lifetime active users) and Funnel analytics (store exposure to conversion). [User Engagement](https://developers.meta.com/horizon/resources/publish-user-engagement), [Funnel analytics](https://developers.meta.com/vr/resources/publish-funnel-analytics/) | Allowed if described in the privacy policy | Public HTTPS privacy policy stating what user data is processed, how, why, and how to request deletion; link kept current in the submission dashboard. [Privacy policy requirements](https://developers.meta.com/horizon/policy/privacy-policy/), VRC.Quest.Privacy.1–5 | Process user data only as the privacy policy describes. No Quest rule found that bans aggregate gameplay metrics. |

**Children's privacy (COPPA, US) applies across platforms** when a game is directed to children under 13 or knowingly collects their data. Under the COPPA Rule, "personal information" includes a persistent identifier that can recognize a user over time and across services (for example an IP address, device serial number or unique device identifier), and "collection" includes passive tracking. Persistent identifiers may be used without parental consent only for support for internal operations, which includes analyzing the functioning of the service, and may not be used to contact a specific individual, amass a profile on a specific individual, or for any other purpose. [16 CFR Part 312](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-C/part-312). The amended Rule's general compliance date was April 22, 2026 ([Federal Register, April 22, 2025](https://www.federalregister.gov/documents/2025/04/22/2025-05904/childrens-online-privacy-protection-rule)).

**Design consequence:** collect only aggregate counts, never persistent identifiers, never per-player profiles, never cross-service tracking. Aggregate numbers that cannot identify a player are the safest fit for kid and mixed audiences. This is a design summary, not legal advice; the creator or owner decides on publishing.

**Where metrics are banned:** no platform reviewed bans aggregate gameplay metrics outright. Restrictions are about identifiers, third-party sharing, tracking across services, and disclosure. If a platform, region or the creator forbids metrics, the bot skips outcome collection for that game and tests with playtests and Protocol 22 trials only.

**Not verified:** the Roblox "Creator Analytics Terms of Use" help-center page appeared in search results but returned "not found" when fetched, so no claim here relies on it.

---

## 5. Template Disclosure Clause

For the game's terms of service, privacy policy, or store description. Fill the brackets; remove lines that do not apply.

> **Anonymous gameplay statistics.** To understand how players enjoy [Game] and to improve it, [Developer] uses anonymous, aggregated gameplay statistics: how far players progress, how long and how often they play, whether they return, and how new players find the game. These statistics are [provided by the platform's own analytics / recorded by the game as totals]. They do not include names, account identifiers, contact details, precise location, or anything else that identifies a player, and they are not used to build profiles of individual players or to track players across other apps or websites. [If the creator has opted in:] Totals may be shared in anonymized form with the tools used to build and improve games, without the game's title or any player information. Questions or deletion requests: [contact].

For kid audiences, keep the clause, avoid any identifier, and follow the platform's kids rules in §4.

---

## 6. Consider but Test

- `ethos_cbt_outcome_weighting`: blending the outcome score into Protocol 22 composite scores (for example as a sixth metric once post-release data exists). Test: compare later games whose ethos was chosen with outcome-adjusted priors against prior-only choices.
- Outcome composite weights (0.40 / 0.25 / 0.35) and the minimum cohort of 100 players over 7 days are starting proposals.
- Using spread as a signal can reward thumbnails and marketing rather than ethos; compare spread only within the same store presentation.

---

## 7. Related

- [GAME_ETHOS.md](GAME_ETHOS.md) — principles and likelihood-first priors
- [APPROACH_COMPARISON.md](APPROACH_COMPARISON.md) — Protocol 22 trials, priors and budget tiers
- [RESOURCE_BENCHMARKS.md](RESOURCE_BENCHMARKS.md) — Protocol 21 opt-in anonymized field reports
- `ch_outcome_metrics_privacy_disclosure` (D15), `ch_roblox_telemetry_privacy` (D15), `ch_roblox_onboarding_funnel_dropoff` (D02)
