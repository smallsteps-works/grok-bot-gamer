# Roblox Rules Précis (Phase 1, deepest)

> **Not authoritative.** Summary in our own words, last verified **2026-12-30**. Always read the live pages linked below before relying on any line here. Sources, fingerprints, confidence and open questions are also in [scripts/platform_rules_index.json](../../scripts/platform_rules_index.json).

**Confidence:** high for the Creator Hub docs and Community Standards (read in full on 2026-12-30); medium for the Terms of Use (read through a web fetch because direct download returned 403).

## Sources

| ID | Source | What it covers |
|---|---|---|
| rbx_terms | [Roblox Terms of Use (User Terms and Creator Terms)](https://en.help.roblox.com/hc/en-us/articles/115004647846) | Creator responsibilities, questionnaire, user personal information, AI tools, analytics confidentiality |
| rbx_standards | [Community Standards](https://about.roblox.com/community-standards) | Content rules, paid random items, trading, off-platform links, ads, economy |
| rbx_paid_random | [Paid random items policy guidelines](https://create.roblox.com/docs/production/monetization/paid-random-items) | Odds disclosure and PolicyService treatments |
| rbx_ratings | [Content ratings](https://create.roblox.com/docs/production/promotion/content-maturity) | Content Ratings Questionnaire, maturity labels, IARC |
| rbx_kids_select | [Roblox Kids and Select](https://create.roblox.com/docs/production/publishing/kids-and-select) | Account tiers, publishing requirements for under-16 audiences |
| rbx_chat | [Chat system guidelines](https://create.roblox.com/docs/chat/guidelines) | TextChatService, editable text, Quick Words |
| rbx_safety | [How you can help us make Roblox safer](https://create.roblox.com/docs/safety) | UGC safeguards, filtering, PolicyService, safety analytics |
| rbx_social | [Social media links](https://create.roblox.com/docs/production/promotion/social-media-links) | Allowed ways to point to social links |
| rbx_ip | [IP guidelines](https://create.roblox.com/docs/production/publishing/ip-guidelines) | Intellectual property |
| (analytics) | See [OUTCOME_FEEDBACK.md](../OUTCOME_FEEDBACK.md) §4 | Built-in analytics and privacy limits for outcome metrics |

## 1. Terms of Use and Creator Terms

- The Terms of Use page shows an effective date of November 1, 2026 and is split into User Terms and Creator Terms. Creators using Studio, the Creator Store, Creator Hub, APIs or other developer products are also bound by the Creator Terms.
- Creators are responsible for making sure their game follows the Roblox Terms, and that players in their game are not breaking them. They should watch for violations and notify Roblox.
- Before a game is available to anyone, the creator must complete the maturity and compliance questionnaire, and must keep its answers accurate, complete and up to date. The creator is not entitled to any particular label.
- Game Rules written by a creator are optional, must not contradict the Roblox Terms, and the creator must moderate them and report Roblox Terms violations found while doing so.
- **User personal information (Creator Terms 5.4):** if a creator receives personal information about a user, it must be protected from unauthorized third-party access. Creators may not sell or share it with third parties unless the Creator Terms allow it, and may not use it to build or enrich profiles or segments on individual users, devices or browsers across Roblox or other sites, or to link user data with other personal information.
- **Creator Analytics (Creator Terms 3.3):** benchmarking information from Creator Analytics must be kept confidential and used only to evaluate the creator's own game. Do not publish benchmark numbers in field reports.
- **AI tools (Creator Terms 3.6):** games that use AI that interacts with players must disclose that the AI is not human and that its output is generated and may be wrong, must make AI interaction apparent, and must take reasonable measures against AI risks. Roblox may restrict AI tools for specific age groups.
- Creators must not copy another creator's work unless it is permitted or offered for reuse in the Creator Store.

## 2. Community Standards (what matters most for kid-friendly games)

- Safety rules prohibit child exploitation, harassment, discrimination, and content that promotes self-harm or dangerous offline challenges.
- No romantic or sexual content, including suggestive settings, and no depicting private spaces such as bathroom stalls or bedrooms in games labeled Social Hangouts.
- No depiction or promotion of regulated goods such as alcohol, tobacco, vaping or drugs, and no realistic modern firearms outside in-game items.
- Gambling: references and unplayable gambling imagery can be allowed, but simulated or real gambling where Robux or items of value are exchanged is prohibited.
- No profanity, including evasive spellings.
- Misleading, duplicative or confusingly similar metadata used to drive discovery is prohibited, as are games made only to send users off Roblox.
- Respect intellectual property; infringing content is removed on valid takedown requests.
- **Personal information:** sharing or requesting personal information such as emails, addresses, phone numbers or off-Roblox handles may be prohibited depending on age.
- **Off-platform links:** external URLs may only be shared through the Social Links feature on game, group or profile pages, and only age-checked users 16+ can open social links. Other attempts to direct users off Roblox are prohibited. In game, point players to the links on the game's page instead of writing URLs.
- **Misusing Roblox systems:** failing to use required PolicyService and TextChatService APIs for covered features is listed as a violation, as are obfuscated or hidden scripts that mislead users, and third-party kick or ban tools that skip the Roblox APIs.
- **Advertising:** since May 4, 2026, non-Roblox ad integrations must be registered and use Roblox advertising tools. Games may not make programmatic calls to third-party advertising or measurement services, may not share personally identifiable engagement data with advertisers, may not build personalized activity profiles, and ads may not be personalized for users under 18.
- **Economy:** no off-platform sale of on-platform items, no third-party Robux trading, no removing paid functionality without notice, and no soliciting charitable donations (a tip jar that gives nothing in return is allowed).
- Contests offering Robux or real-money prizes may not be promoted without Roblox's involvement.

## 3. Monetization and paid random items

- A paid random item is a random outcome bought directly with Robux or indirectly with currency, keys, tickets or tokens bought with Robux. Capsule items (eggs, chests, wheels), enhancement items, combination items and probability modifiers (luck boosts, pity systems, rate-up items) are covered. A paid bundle that includes a random item is a paid random item, and a chain of paid purchases that ends in a "free" random item counts too. A paid shop refresh counts.
- Before purchase, eligible users must see every possible outcome and its numerical odds as percentages that sum to exactly 100%. If the list is too long, an "Info" or "Details" pop-up visible before purchase is acceptable; a bare (i) symbol is not.
- Long decimals may be rounded to at least four decimal places past the first non-zero digit, with a rounding disclaimer. Items with identical odds may share one statement.
- If odds change (pity, luck boosts, weekday or weekend rates), show the updated odds before each purchase, or disclose the pity threshold.
- If each outcome can be obtained only once, update the remaining odds for that user.
- Every outcome must give some benefit; an outcome that gives nothing usable (for example a skin for a weapon the player does not own) is not allowed.
- **PolicyService:** call `PolicyService:GetPolicyInfoForPlayerAsync()`. When `ArePaidRandomItemsRestricted` is true, the player may not use paid random item generators. Allowed alternatives include a free earnable path, a disclosed fixed sequence, direct purchase of a specific outcome, hiding the item, an unavailability message, or moving the player away. When `IsPaidItemTradingAllowed` is false, the player may not trade paid items or paid random outcomes.
- Random rewards for watching video ads are prohibited by the Advertising Standards even though they are not paid random items.
- Free random rewards earned by gameplay without Robux do not require odds disclosure, but the honest-engagement rule in [GAME_ETHOS.md](../GAME_ETHOS.md) still applies.
- Kid-friendly default: prefer no paid random items at all; if the creator wants them, apply every rule above and Protocol 19.

## 4. Content ratings, experience guidelines and age groups

- Content ratings have up to two parts: regional IARC age ratings (shown in some regions) and the Roblox content maturity rating (shown everywhere). A game without ratings is restricted for all players, and inaccurate ratings can lead to moderation of the game and account.
- Roblox is moving to a new rating flow: games in Kids and Select get IARC ratings pre-filled by Roblox reviewers for the creator to review and accept; new games answer the age-restricted question first.
- Maturity labels: **Minimal** and **Mild** can reach Kids (ages 5–8) and Select (ages 9–15); **Moderate** can reach Select and players 16+; **Content May Vary** reaches only age-checked users 16+; **Restricted** reaches only age-verified users 18+.
- Answer the questionnaire from the most mature content players can encounter, counting only content the creator makes, not avatars players bring in. If an update changes an answer, the questionnaire must be updated and resubmitted.
- Uploaded assets such as images, meshes and audio have their own rules; realistic or excessive violence, blood, crude humor or romantic themes may be moderated regardless of the rating.
- **Kids and Select publishing:** to reach players under 16, the creator (or group owner) needs an account in good standing, verification (facial age estimation under 18, government ID at 18+), 2-step verification, a Minimal, Mild or Moderate rating, and either a refundable per-game fee or an active Roblox Plus or Premium subscription at least 2 months old. The game then goes through evaluation: it is shown first to age-checked users 16+, and becomes eligible after 100 unique plays by highly engaged age-checked users within 60 days, plus a safety review. An expedited review is available for a refundable 50,000 Robux fee.
- For 16+ only, the account must be in good standing, at least 2 days old and age verified.
- Chat is off by default for Kids accounts, and off for self-declared Select accounts until they are age-checked.
- Metadata (icons, thumbnails, titles, descriptions) must follow the Community Standards, represent the gameplay accurately, and suit a broad audience: no age-restricted content, heavy blood, weapons pointed at the viewer, horrifying characters, toilets or excretion, gambling in use, or weapons near sensitive locations.
- Safety design guidance: for games available to users under 18, avoid settings mainly in private spaces such as bedrooms or bathrooms; games set mainly in adult settings such as night clubs or bars should be limited to 18+. Safeguard player-created content with pre-moderation, limited reach or preset options, and watch in-game avatar editors for abuse.

## 5. Chat and player text

- Chat is any feature that lets players hold a back-and-forth conversation in under 60 seconds, and it must go through TextChatService. Games that let players converse outside it may be taken down.
- Editable text others can see (signs, pet names, bulletin boards) must be filtered and rate-limited to at least one minute per player. Comments must not allow replies.
- Direct chat channels must be marked with `TextChannel:SetDirectChatRequester()`; use the `CanUserChatAsync`, `CanUsersChatAsync` and `CanUsersDirectChatAsync` checks to match the UI to each player's permissions.
- By May 2027, preset phrases players can send, especially in chat, must go through Quick Words.
- Unfiltered player text can get a game removed after reports or detection.

## 6. Privacy and third-party data

- Creator Terms 5.4 (above) limits how creators use personal information about users.
- A Roblox staff reminder on the Developer Forum (June 2, 2026) says protected user information includes Roblox User IDs, usernames, display names and individual behavioral history, and that creators may not track users across third-party platforms, build behavioral profiles outside Roblox, send individual user data to outside services, bypass privacy settings with rich-presence style exports, or expose one user's data to another. Official OAuth and Open Cloud APIs are the recommended route, and ordinary backend hosting is supported if it does not track users across games or export data to social or chat platforms. Source: [DevForum reminder](https://devforum.roblox.com/t/a-reminder-about-user-privacy-and-third-party-integrations/4665118).
- Built-in analytics: use Creator Dashboard analytics and `AnalyticsService` events, which stay inside Roblox. Details and limits: [OUTCOME_FEEDBACK.md](../OUTCOME_FEEDBACK.md) §4.
- The Safety dashboard in the Creator Dashboard shows abuse reports per channel; use it as the built-in safety signal.

## 7. Built-in systems to use

| Need | Built-in system |
|---|---|
| Regional and age policy checks | `PolicyService` |
| Chat, filtering, privacy settings | `TextChatService`, `TextService` filtering, Quick Words |
| Ratings and audience | Content Ratings Questionnaire, Manage Audience page |
| Analytics | Creator Dashboard analytics, `AnalyticsService`, Experiments |
| Safety signals | Safety dashboard abuse reports |
| Moderation actions | `BanAsync`, `Kick` |
| Social links | Social Links on the game page |

## Open questions

- The Terms of Use could not be downloaded directly (HTTP 403); it was read through a web fetch, so no fingerprint is stored for it.
- The DevForum reminder page renders its post with scripts, so its fingerprint would not reflect the post text; it is indexed without a fingerprint.
- The "Creator Analytics Terms of Use" page mentioned in the Community Standards was not found when fetched for OUTCOME_FEEDBACK.md; its contents remain unverified.
- The Kids and Select page says the publishing fee is refunded 90 days after eligibility or payment; earlier repo notes also mention a 25-highly-engaged-player condition on the fee page. Check the live fee page before quoting refund timing.
- The exact scope of Advertising Integrations registration for small games is summarized from the Community Standards only.

## Rule changes noticed versus earlier repo content

- The ratings docs now describe a transition to IARC ratings and a "Content Ratings Questionnaire"; older repo text calls it the "Content Maturity Questionnaire". The Creator Terms still say "Maturity & Compliance Questionnaire".
- The ratings docs describe pre-filled IARC ratings for games already in Kids and Select, which earlier repo text does not mention.
- The paid random items guidance adds details earlier repo text does not list: paid shop refreshes, chains of paid purchases ending in a free random item, outcomes that must give a benefit, updated odds when outcomes can be won only once, and no random rewards for video ads.
