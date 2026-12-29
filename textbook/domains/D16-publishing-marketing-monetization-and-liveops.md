# D16 — Publishing, Marketing, Monetization & LiveOps

> **Scope:** Frictionless private playtest pushes, safe public launches, deterministic trailers & thumbnails, ethical monetization, and zero-breakage live updates.

## 1. Subdomains
- **Private Staging vs. Public Live (Roblox):** keep one permanent **Private Test/Staging** place for auto-pushed builds and a separate **Public Live** place updated only on explicit owner approval. Auto-resolve `universeId` via `GET https://apis.roblox.com/universes/v1/places/{placeId}/universe`.
- **One-Click Rejoin Prompt:** after every private staging push, give the creator the plain-English prompt: *"Leave the game and then [click here to open the improved version](https://play.roblox.com/games/start?placeId=<PLACE_ID>)!"*
- **Deterministic Trailers & Thumbnails (§6.7):** code-rendered `render(t)` scenes stepped by headless Chrome/Playwright into `ffmpeg` (seeded randomness, zero CSS transitions, contact sheet reviewed before full render, main cut synced to music drop, **frame 1 already shows the picture**).
- **Micro-Niche Discovery & Evidence-Grounded Outreach:** never market generically to "gamers" and **never invent game details or fake player quotes**. Ground outreach in the last 3 real strangers who liked the game (or honest friend comparisons if none exist), rank 3 candidate micro-niches by **solo reachability**, and for the winner list 5 exact communities, their native vocabulary, a non-spam first message, and a 1-week checklist. For Steam, treat a **playable demo** (measured by median playtime and wishlist conversion) as essential.
- **Storefronts, Monetization & LiveOps:** itch.io (`butler`), Steam capsules, Roblox Passes (`/monetization/passes`), ethical non-predatory passes, immutable release logs (Protocol 8).

## 2. Smart Defaults (Silent)
- Never start a trailer on a black frame; keep the hook understandable on mute; frame vertical edits separately rather than center-cropping widescreen.
- Never push to Public Live or create paid items without explicit owner approval.
- **Ethical by Default (Protocol 19):** monetization is optional, clearly priced, and never pressured; no dark patterns, fake countdowns, or pay-to-win surprises. Question growth hacks and ad-spend advice against real retention data (Protocol 16).

## 3. Verified AI / Superintelligence Integrations
- **Deterministic `render(t)` Motion Pipeline:** Playwright + `ffmpeg` (x264 crf 17) + beat-sync loudness jump detection + keyframe contact sheets.
- **Agent HTML-to-Video Editor (Optional):** `heygen-com/hyperframes` (Apache-2.0) — agent-driven HTML-to-video trailer/clip editor that complements deterministic `render(t)` pipelines.
- **Open Cloud Auto-Push:** one-pass 3-scope key pushes passing `.rbxl` builds straight to private staging.

## 4. Failure Modes & Trade-Offs
- **Nondeterministic render (`fm_nondeterministic_render`):** CSS transitions or `Math.random()` causing jittery, irreproducible trailer frames.
- **Black first frame (`fm_black_first_frame`):** ruins autoplay thumbnails and store click-through.

## 4.5 Challenge Playbook & Micro-Insights

Apply these silently under Core Principle #0. Surface a detail only when the creator hits the symptom or asks. Each entry is a `challenge` or `failure_mode` node in `ontology/shards/`.

### Roblox game cannot reach players under 16 (`ch_roblox_kids_select_publish`)
- **Symptom:** The game is public but unavailable to players under 16, or an update unexpectedly requires the all-ages publishing requirements again.
- **Fix:** Decide the audience before launch. For under-16 reach, complete verification, 2FA, and the full maturity questionnaire, then pay the refundable fee or hold Plus/Premium for 2 consecutive months, and pass evaluation or expedited review.
- **Concrete settings & micro-insights:**
  - Kids are ages 5-8 and can access Minimal or Mild. Select is age-checked 9-15 and can access Minimal, Mild, or Moderate. Age-checked 16+ can access all rated content except Restricted 18+.
  - Publishing to under-16 audiences requires creator age check, identity verification (facial age estimation under 18, government ID at 18+), and 2-step verification.
  - The all-ages publishing fee is 1,000 Robux per game and is refundable. The expedited review fee is 50,000 Robux per game. An alternative is an active Roblox Plus or Premium subscription that is at least 2 months old.
  - Evaluation starts by showing the game only to age-checked users 16+. It completes after 100 unique plays by highly engaged age-checked users within 60 days. Engagement is evaluated hourly.
  - A highly engaged player is judged by account tenure, playtime in the game, and platform spend anywhere on Roblox in the last 60 days, not spend in this game. Free games can qualify.
  - The publishing-fee page says the fee is refunded if the game maintains 25 highly engaged players for 60 days without moderation. The Kids and Select FAQ says the fee is automatically refunded 90 days after eligibility, or 90 days after payment if never eligible, unless the game is permanently removed for Community Standards violations.
  - If the subscription later expires, the game stays published for all ages. The fee or subscription is required again when publishing a new game or updating an existing one for all ages.
  - For 16+ only, the creator account must be in good standing and at least 2 days old, and age verified. Answering No to the age-restricted question yields Content May Vary and releases only to age-checked 16+.
  - Permanent moderation removes the refund.
- **Trade-off:** Launching 16+ first avoids the fee and evaluation delay but excludes younger players. Paying 50,000 Robux can speed review for a timed launch and does not lower the safety standard.
- **Sources:** [1](https://create.roblox.com/docs/production/publishing/kids-and-select) [2](https://create.roblox.com/docs/production/publishing/publish-games-and-places)

### Wave 3 challenge nodes (13)

Merged from the Wave 3 parallel research streams (December 28, 2026). Each entry mirrors one shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Steam build review fails because the game does not download, launch, exit cleanly, or match its store page claims (`ch_steam_build_review_launch_failures`)
- **Symptom:** Build review returns problems: game does not launch, missing DLLs, crash on quit, cloud saves not syncing, or listed features missing.
- **Fix:** Do a fresh install through Steam on a clean machine, launch from the library, play at least five minutes, and quit from the in-game menu. Set the reviewed build live on default, make devcomp and store packages contain the same depots, select redistributables, build Release, and list only working features and languages.
- **Concrete settings & micro-insights:**
  - If the build is not live on the default branch, or its depot is not in both the Developer Comp and store packages, Steam downloads no files and the game will not launch.
  - Uploaded builds cannot be set live on default automatically; do it manually in App Admin.
  - Some engines such as Unity expect the data folder to have the same name as the executable; renaming one without the other stops launch.
  - 'invalid app config' usually means unpublished Steamworks changes.
  - Review machines are wiped between installs; missing redistributables (Unreal needs DirectX and Visual C++) prevent launch. Debug builds depend on debug Visual C++ DLLs ending in D, like MSVCP100D.dll.
  - Around 2 GB or more, do not ship everything inside a single executable; avoid encrypted assets because they cause large updates.
  - The 'played through Steam for five minutes' checklist item needs playtime within the past 7 days, or since the last build if older.
  - Steam Cloud checks sync between two computers; turn off 'Cloud support for developers only', check the configured save path and quota.
  - 'Captions available' means captions for non-verbal audio, not subtitles.
  - macOS builds need to be 64-bit; every listed platform needs its own launch option pointing at the right executable.
  - Store page: submit at least 7 business days before it should go live; English is required in text fields; at least one trailer must be marked gameplay; capsules should contain artwork and game name only.
- **Trade-off:** A clean-machine Steam install test takes time but catches most launch rejections.
- **Sources:** [1](https://partner.steamgames.com/doc/store/review_process) [2](https://partner.steamgames.com/doc/store/application/branches)
- **Linked challenges:** `pairs_with` `ch_steam_deck_verification`: Deck verification checks (D16).; `pairs_with` `ch_steam_cloud_saves`: Cloud save configuration (D12).; `pairs_with` `proto_05_playtest_legibility`: Playtest gate before submission.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.7.

### Quest submission fails store asset VRCs for cover art or screenshots (`ch_quest_store_asset_vrc`)
- **Symptom:** Review rejects the store listing assets even though the build passes.
- **Fix:** Use cover art with clear title/logo branding and minimal extra copy; upload five unique screenshots from real gameplay without overlays.
- **Concrete settings & micro-insights:**
  - VRC.Quest.Asset.2: store cover art images must have clear branding without extraneous text, taglines, or banners.
  - VRC.Quest.Asset.5: screenshots must be representative of the app and not contain additional logos, text, or iconography.
  - Five unique images that reflect real in-app experiences are required; reused screenshots or added text/banners cause failures.
  - VRC.Quest.Functional.6: do not include headsets or controllers of other platforms in the title, store assets or in-app experience.
- **Trade-off:** Plain gameplay screenshots convert less than marketing composites but pass review.
- **Sources:** [1](https://developers.meta.com/vr/resources/publish-common-vrc-failures/)
- **Linked challenges:** `pairs_with` `qr_trailer_thumbnail`: Store asset pipeline.; `pairs_with` `ch_quest_functional_vrc_failures`: Functional Quest checks (D14).
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.55.

### Google Play blocks new releases or updates because target API or Play Billing Library versions are too old (`ch_play_target_api_billing_deadlines`)
- **Symptom:** Play Console warns that the app targets an old API level or uses a deprecated billing library, and updates cannot be submitted.
- **Fix:** Target API 36 for phone apps, upgrade Play Billing Library to a supported version (8 or 9), and check that the merged manifest keeps com.google.android.play.billingclient.version.
- **Concrete settings & micro-insights:**
  - Starting August 31, 2026: new apps and updates must target Android 16 (API level 36) or higher; Wear OS and Automotive OS 35+, Android TV and Android XR 34+.
  - Existing apps must target Android 15 (API 35) or higher to remain available to new users on newer Android versions; extension available to November 1, 2026.
  - Play Billing Library deprecation cycle is two years. Version 7: new app/update deadline August 31, 2026, extension November 1, 2026. Version 8: August 31, 2027 / November 1, 2027. Version 9: August 31, 2028 / November 1, 2028.
  - If a deprecation warning persists after upgrading, check that AndroidManifest.xml contains com.google.android.play.billingclient.version; manifest merging may remove it.
  - Billing dependencies only appear in APKs that require the com.android.vending.BILLING permission.
- **Trade-off:** Upgrading engines and billing libraries close to deadlines risks regressions; upgrade early and regression-test purchases.
- **Sources:** [1](https://developer.android.com/google/play/requirements/target-sdk) [2](https://developer.android.com/google/play/billing/deprecation-faq)
- **Linked challenges:** `requires` `ch_android_16kb_page_size`: Targeting API 35+ also requires 16 KB support.; `pairs_with` `ch_play_purchase_acknowledge_refund`: Billing upgrades can break acknowledgement.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.64.

### Google Play silently refunds purchases about three days later, or entitlements are granted for pending purchases (`ch_play_purchase_acknowledge_refund`)
- **Symptom:** Players lose purchased items after about three days with refunds they did not request, or receive items for purchases still pending.
- **Fix:** When a purchase is PURCHASED and not acknowledged, grant entitlement then acknowledge (consume for consumables; consuming counts as acknowledging). On billing client connection and in onResume call queryPurchasesAsync for INAPP and SUBS and run the same check. Never acknowledge PENDING purchases; grant only when state is PURCHASED.
- **Concrete settings & micro-insights:**
  - Consumables go through consumeAsync, and consuming counts as acknowledging, so do not call both.
  - The resume/connection query picks up purchases missed when the app was killed mid-purchase, bought on another device, or paid in cash later.
  - Only the first subscription purchase needs acknowledgement; renewals do not.
  - License-tester purchases are refunded within minutes instead of days, so buy each product as a tester and wait about ten minutes to test acknowledgement.
  - Look in Play Console order management for refunds about three days after purchase without a refund request; after a Billing Library upgrade check the resume query first.
  - Server-side verification: purchaseToken is globally unique and can be a primary key; reject reused tokens; verify with Purchases.products:get or subscriptionsv2:get.
  - Grant entitlement only when purchase state is PURCHASED; a spike of CANCELED purchases may mean entitlements were granted while PENDING.
  - For illegitimate purchases, explicitly refund/revoke rather than letting auto-refund happen, which is ambiguous with processing timeouts; remove linkedPurchaseToken entitlements on subscription upgrades.
- **Trade-off:** Server acknowledgement is more robust but needs a backend; client acknowledgement is simpler but vulnerable to network loss.
- **Sources:** [1](https://dev.to/maltig/fixing-google-plays-3-day-refund-acknowledge-in-three-places-3g1p) [2](https://developer.android.com/google/play/billing/security) [3](https://developer.android.com/google/play/billing/integrate)
- **Linked challenges:** `pairs_with` `ch_play_target_api_billing_deadlines`: Billing library upgrades.; `pairs_with` `ch_storekit_unfinished_transactions_restore`: Equivalent unfinished-transaction handling on iOS.; `requires` `proto_03_asset_economy_ledger`: Idempotent purchase ledger.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.7.

### iOS purchases are lost after a crash or Ask to Buy approval, or Restore Purchases does not return owned items (`ch_storekit_unfinished_transactions_restore`)
- **Symptom:** A player pays but gets nothing after the app closed mid-purchase, a parent-approved purchase never arrives, or previously bought unlocks are missing after reinstall.
- **Fix:** Create a task that iterates Transaction.updates as soon as the app launches; also check Transaction.unfinished. Verify each transaction, grant the entitlement, then call finish(). Provide a Restore Purchases button that calls AppStore.sync() and refreshes currentEntitlements; do not restore automatically at launch.
- **Concrete settings & micro-insights:**
  - Transaction.updates receives transactions that occur outside the app, such as Ask to Buy approvals, offer code redemptions and App Store purchases, and purchases completed on another device.
  - If there are unfinished transactions, the updates listener receives them once, immediately after launch; without a listener task at launch the app may miss them.
  - Transaction.unfinished can list unfinished transactions at any time; a transaction is unfinished until finish() is called.
  - Finish only after delivering content; for on-demand resources, after the download completes.
  - currentEntitlements emits non-consumables and latest subscription transactions; refunded or revoked products and consumables do not appear. Use unfinished or all for unfinished consumables.
  - In the updates handler, remove access when revocationDate is set.
  - Apple: do not automatically restore purchases, especially at launch, because restoring prompts for App Store credentials. Restoring completed transactions creates a new restored transaction for each completed one; refreshing a receipt does not create transactions and only needs to be done once.
  - If a user buys a product they already own, the App Store creates a regular transaction but does not charge again; unlock it like an original purchase.
- **Trade-off:** A launch listener adds startup work but prevents lost purchases; explicit restore keeps user control.
- **Sources:** [1](https://developer.apple.com/documentation/storekit/transaction/updates) [2](https://developer.apple.com/documentation/storekit/transaction/unfinished) [3](https://developer.apple.com/documentation/storekit/transaction/currententitlements) [4](https://developer.apple.com/documentation/storekit/restoring-purchased-products)
- **Linked challenges:** `pairs_with` `ch_ios_review_preflight`: Restore Purchases is a 3.1.1 review item (D16).; `pairs_with` `ch_play_purchase_acknowledge_refund`: Android equivalent.; `requires` `proto_03_asset_economy_ledger`: Idempotent grant ledger.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.68.

### Roblox developer product purchases are lost, granted twice, or never retried after NotProcessedYet (`ch_roblox_processreceipt_idempotency`)
- **Symptom:** A player pays Robux but receives nothing, receives the item twice, or a purchase stays pending until they buy something else or rejoin.
- **Fix:** Set ProcessReceipt once in one server Script. For each receipt, check whether receiptInfo.PurchaseId was already granted; grant and persist the PurchaseId atomically (for example in the player's saved data), and only then return PurchaseGranted. Return NotProcessedYet if the player is absent or saving fails. Do not rely on the official sample's pcall success alone.
- **Concrete settings & micro-insights:**
  - ProcessReceipt is called for unresolved purchases when a purchase completes, when a successful purchase prompt appears, and when a user joins the server.
  - No time-based retry: after NotProcessedYet, the callback is called again on the same server only if the user initiates another developer product purchase or rejoins any server of the experience.
  - No timeout for yielded callbacks; a callback can yield as long as the server runs and its result is still accepted.
  - The callback for a specific purchase might run on two different servers at the same time if the user joins the second server before the callback returns on the first.
  - The result might fail to be recorded on the backend even if PurchaseGranted is returned; the purchase then remains unresolved and is delivered again, so grants must be idempotent by PurchaseId.
  - If no ProcessReceipt callback is implemented, receipts are auto-acknowledged and cannot be retrieved later.
  - Multiple pending purchases for a user are delivered in a non-deterministic order.
  - Unresolved purchases are not removed or refunded after the escrow period expires.
  - The official developer products sample returns PurchaseGranted whenever the handler pcall succeeds, even if the handler did not return true; the docs warn handlers must return true for success.
  - Roblox does not record per-user developer product purchase history; store it yourself if needed.
  - BindReceiptHandler is a newer alternative; a bound handler takes precedence and unmatched receipts fall through to ProcessReceipt.
  - Listed developer products sold outside the game need a correct ProcessReceipt; Roblox checks continuously and flags products with a banner, removing only outside-game eligibility. Cross-game developer product sales were disabled starting May 30, 2026.
- **Trade-off:** Durable idempotent grants add a DataStore write per purchase but prevent loss and duplication.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/MarketplaceService.yaml) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/monetization/developer-products.md)
- **Linked challenges:** `requires` `proto_03_asset_economy_ledger`: PurchaseId-idempotent receipt ledger.; `pairs_with` `ch_roblox_session_lock_shutdown`: Session locking protects purchase records across servers (D12).; `pairs_with` `ch_roblox_datastore_ordered_retries`: Retry ordering for writes (D12).
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.72.

### Roblox paid random items miss odds disclosure rules or regional restrictions (`ch_roblox_paid_random_items_disclosure`)
- **Symptom:** A loot box, egg, spin or paid reroll is moderated, or players in restricted regions can still buy random outcomes.
- **Fix:** Show all outcomes and numeric odds before purchase; update odds for remaining unique outcomes, active boosts and pity; explain paid odds modifiers numerically. Call PolicyService:GetPolicyInfoForPlayerAsync and for ArePaidRandomItemsRestricted users offer an allowed alternative; block trading of paid outcomes when IsPaidItemTradingAllowed is false.
- **Concrete settings & micro-insights:**
  - Indirect purchases count: keys, re-roll tokens or spin tickets bought with Robux require odds disclosure before spending them.
  - Odds must be probability percentages summing to exactly 100%; long decimals may be rounded to four or more decimal places past the first non-zero digit with a rounding disclaimer.
  - A standalone (i) symbol without a descriptive word like 'Info' or 'Details' is not sufficient for the pop-up disclosure.
  - If players can obtain only one instance of an outcome, remaining odds must be updated for that user.
  - Pity: if each purchase changes the next odds, show updated odds before each purchase; if fixed until a threshold, disclose the number of purchases required.
  - A sequence of paid purchases ending in a free random item is a paid random item; a paid shop refresh is too.
  - Paid random items must give a non-zero benefit: a skin for a weapon the user does not own is not allowed.
  - Rewarded video ads must not reward randomized items under Roblox Advertising Standards.
  - Allowed treatments for restricted users include free earnable path, disclosed deterministic order, direct purchase priced by expected value (10 Robux at 5% -> 200 Robux), hiding, blocking with a message, or teleporting away.
- **Trade-off:** Dynamic odds UI is more work but required when boosts, pity or uniqueness change probabilities.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/monetization/paid-random-items.md)
- **Linked challenges:** `requires` `comp_paid_random_items`: Existing compliance node on PolicyService and odds.; `pairs_with` `ch_loot_box_odds_store_disclosure`: Store odds rules on Apple and Google.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.6.

### Mobile game selling randomized items does not disclose odds where the store requires (`ch_loot_box_odds_store_disclosure`)
- **Symptom:** Review rejects the game or regulators flag missing or misleading odds for randomized purchases.
- **Fix:** Put odds for each item type on or next to the purchase screen, keep them accurate when rates change, and check regional requirements for target markets.
- **Concrete settings & micro-insights:**
  - Apple guideline 3.1.1 (as quoted, last updated June 8, 2026): apps offering loot boxes or other mechanisms providing randomized virtual items for purchase must disclose the odds of receiving each type of item prior to purchase.
  - Google Play Payments policy: mechanisms to receive randomized virtual items from a purchase must clearly disclose the odds in advance of, and in close and timely proximity to, that purchase.
  - FTC's January 2025 Genshin Impact settlement announcement alleged deceptive odds and cost claims and required disclosing loot box odds and exchange rates for multi-tiered virtual currency.
  - Korea: probability disclosure duty under Article 33(2) of the Game Industry Promotion Act took effect March 22, 2024; by May 8, 2024 the ministry reported 105 violations in 64 games and 6 inquiries about alleged false probability information.
- **Trade-off:** Visible odds can reduce impulse purchases but are required and build trust.
- **Sources:** [1](https://www.apparentlylaw.com/research/gacha-odds-disclosure-what-app-stores-and-foreign-law-require)
- **Linked challenges:** `pairs_with` `ch_roblox_paid_random_items_disclosure`: Roblox odds rules.; `pairs_with` `ch_ios_review_preflight`: 3.1.1 loot box odds in preflight.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.55.

### An update changes save structure and older saves load without error but lose or duplicate progress (`ch_save_migration_fixture_testing`)
- **Symptom:** After an update, equipment is missing, a completed objective is available again, or a renamed objective loses completion, with no load error.
- **Fix:** Define which released save versions are accepted and whether older builds can read migrated saves. Preserve the original before conversion, apply small explicit steps that define behavior for absent, unexpected or retired values, validate data and gameplay results, and test with fixtures from real release boundaries including repeated load, unsupported newer version and invalid input.
- **Concrete settings & micro-insights:**
  - A readable save is not proof of preserved progress; check player-facing facts such as completed objectives staying complete.
  - Renamed identifiers need explicit mapping; after migration, reopen the save and confirm the reward is not granted again.
  - Silently defaulting important progress can hide defects; decide which conditions allow continuation, need fallback, or must stop migration.
  - Record the producing build and expected facts for each fixture; a fixture that opens in the editor does not prove a packaged build restores it on a target device.
  - Distinguish 'this version cannot read that save' from 'the file is damaged' in failure messages; do not tell players to delete their only copy.
  - Glimvale V1.0.15 save-issue apology: the small team reworked much of the save system, adding save validation and corruption detection, compatibility checks after updates, and recovery that isolates corrupted data instead of letting it affect the rest of the save, plus fixes for synchronization issues when switching between villages.
  - Starting an asynchronous save is not the same as successful completion; tie success feedback to the completion result.
- **Trade-off:** Fixture maintenance costs time each release but catches silent progress loss before players do.
- **Sources:** [1](https://qorpo.world/save-game-migration-recovery-testing) [2](https://store.steampowered.com/news/app/3403590/view/704398048038486795)
- **Linked challenges:** `pairs_with` `ch_save_schema_versioning`: Schema versioning basics (D05).; `pairs_with` `ch_atomic_save_write_recovery`: Crash-safe writes (D05).; `pairs_with` `ch_liveops_rollback_save_compat`: Rollback depends on save compatibility.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.58.

### Cloud saves conflict across devices, or linking a guest account overwrites existing progress (`ch_cloud_save_conflict_resolution`)
- **Symptom:** Progress from one device overwrites another, a conflict dialog appears repeatedly, or a guest player's progress replaces or is replaced by cloud progress.
- **Fix:** Load the latest cloud data on start and resume, save regularly, and use optimistic concurrency (write lock/version) on writes. On conflict, keep both copies and prefer asking the player with metadata (time played, last modified) rather than picking by newest timestamp alone. For guest sign-in, show both local and cloud progress before replacing either.
- **Concrete settings & micro-insights:**
  - Unity Cloud Save: reads and writes return a writeLock; saving with a stale writeLock returns an error. Omit writeLock when creating a new item; setting writeLock to null overwrites any existing value.
  - Google Play Games cloud save guidance: if a guest with significant local progress links to an account with cloud progress, do not automatically overwrite; recommended option shows both local and cloud progress so the player chooses.
  - Guest mode progress is tied to a single device and is not saved or restored to the cloud.
  - Play Games Saved Games: binary data max 3 MB, cover image max 800 KB; offline writes sync asynchronously after reconnection, which is a common conflict source.
  - Steam Cloud syncs before and after every session; split frequently changing state from rarely changing state into separate files to reduce uploads; files of 256 MB or more may get a non-optimal storage endpoint.
  - Steam Auto-Cloud root OS restriction locks files to that OS; keep [Cross-Platform] even if only one platform ships today.
  - PlayFab Game Saves preserves the discarded branch of a conflict, and RollbackToLastConflict restores the save that lost the most recent conflict.
- **Trade-off:** Asking players avoids silent loss but adds UI; automatic rules are smoother but can discard progress.
- **Sources:** [1](https://docs.unity.com/en-us/cloud-save/concepts/write-locks) [2](https://developer.android.com/games/pgs/savedgames) [3](https://partner.steamgames.com/doc/features/cloud) [4](https://learn.microsoft.com/en-us/xbox/playfab/player-progression/game-saves/rollback)
- **Linked challenges:** `pairs_with` `ch_steam_cloud_saves`: Steam Cloud setup (D12).; `pairs_with` `ch_save_storage_location_traps`: Local storage conflicts (D05).; `pairs_with` `ch_cloud_save_rollback_known_good`: Rollback after bad conflict choices.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.66.

### A bad upload or update corrupts cloud saves and there is no earlier version to restore (`ch_cloud_save_rollback_known_good`)
- **Symptom:** Players report corrupted or regressed cloud saves after an update, and support cannot recover earlier progress.
- **Fix:** Use a cloud save service with version history, or keep server-side versions yourself. Restore by creating a new version identical to the earlier state rather than deleting history. Trigger last-known-good rollback after load failure, failed integrity checks, or crashes during save.
- **Concrete settings & micro-insights:**
  - PlayFab Game Saves rollback creates a new version whose contents match the earlier state and preserves original version history; other devices syncing after rollback see it as a normal update.
  - A version becomes 'known good' automatically when it was successfully loaded and later replaced by a newer upload.
  - RollbackToLastKnownGood suits suspected bad latest uploads; RollbackToLastConflict restores the branch that lost the last conflict resolution.
  - If no eligible restore point exists, rollback falls back to syncing the current latest version; check synced files afterwards to confirm rollback happened.
  - DisableClientRollbackToLastKnownGood and DisableClientRollbackToLastConflictLoser restrict rollback to support tools and Game Manager.
  - PFGameSaveFilesAddUserWithUiAsync can be called only once per user; to roll back an already added user, call PFGameSaveFilesUninitializeAsync first and wait.
- **Trade-off:** Version history costs storage and backend complexity but turns save disasters into recoverable incidents.
- **Sources:** [1](https://learn.microsoft.com/en-us/xbox/playfab/player-progression/game-saves/rollback)
- **Linked challenges:** `pairs_with` `ch_cloud_save_conflict_resolution`: Conflict losers are preserved.; `pairs_with` `ch_atomic_save_write_recovery`: Local backup generations (D05).
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### A bad update must be rolled back, but newer saves or migrated data cannot be read by the old build (`ch_liveops_rollback_save_compat`)
- **Symptom:** After reverting to a previous build, players' saves from the new version fail to load, or a server rollback refuses players saved at the newer version.
- **Fix:** Before release, test loading new-version saves in the previous build. If incompatible, do not roll back the binary alone; ship a forward fix or restore data. On Steam, set the previous build live on default and move the new build to a public beta branch; tell players about save compatibility.
- **Concrete settings & micro-insights:**
  - Cozy Game Restoration (Steam, Dec 2026) rolled back an internals update and moved it to a new public beta branch, stating save data between the versions is compatible so players can hop back and forth; the developer said the game auto-backs up if there is a save mismatch.
  - Steam branches: switching branch replaces the installed build; uploaded builds cannot be set live on default automatically.
  - Returning to a stable branch does not restore older saves; a save written by a newer build may not load in the stable build, and cloud sync can carry changed saves to another device.
  - Metaplay: after a Logic Version update, reverting to an older server can cause data loss because older logic may not interpret data written by newer logic; incompatible changes are safe to roll back only if no player has been persisted at the new version (for example during maintenance).
  - Metaplay refuses Logic Version rollbacks by default; to roll back, deploy a server whose supported range spans old and new, set the max client version back, then deploy the old server.
  - Entity schema migrations have no reverse; once saved at the new schema, an older server cannot load the entity, and database rollback discards data written since the update.
  - Ship client-only changes as patch versions instead of bumping the shared logic version, so no server rollback is needed.
- **Trade-off:** Bidirectional save compatibility constrains data changes but makes rollback cheap; forward fixes avoid rollback risk but take longer.
- **Sources:** [1](https://store.steampowered.com/news/app/3581230/view/398169224348961068) [2](https://partner.steamgames.com/doc/store/application/branches) [3](https://docs.metaplay.io/feature-cookbooks/game-updates-and-versioning/rolling-back-a-release) [4](https://la24x.com/en/gaming/steam-beta-branch-save-checklist/)
- **Linked challenges:** `requires` `ch_save_migration_fixture_testing`: Fixture tests across versions.; `pairs_with` `ch_save_schema_versioning`: Schema versions (D05).; `pairs_with` `qr_liveops_update`: Safe LiveOps update QR.; `pairs_with` `proto_04_immutable_builds`: Keep previous builds available.; `requires` `ch_save_schema_versioning`: D05 schema versioning enables compatibility checks.; `pairs_with` `ch_cloud_save_rollback_known_good`: UNTESTED HYPOTHESIS: pair build rollback on beta branches with cloud known-good restore for players whose saves were written by the bad build.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.74.

### Steam content survey AI disclosure is missing or misclassified (`ch_steam_ai_content_disclosure`)
- **Symptom:** Store review asks for AI disclosure details, or the survey is filled inconsistently.
- **Fix:** Classify AI use: workflow tools (no disclosure), pre-generated content shipped in the game or marketing (describe it), and live generation during gameplay (check the live-generation box and describe safeguards).
- **Concrete settings & micro-insights:**
  - Valve's updated disclosure (reported January 16, 2026): no disclosure needed for 'AI powered tools' such as code helpers used for workflow efficiency.
  - Disclosure is needed for AI used to generate content for the game and for AI content generated during gameplay, if assets appear in-game or in marketing material.
  - Disclosure covers the game plus associated material like marketing assets or the store page; a text box describes the use.
  - Steam review guidance: make sure to include answers to the AI survey, including whether the game incorporates live generation.
- **Trade-off:** Disclosure adds a form step and may affect perception, but missing it holds review.
- **Sources:** [1](https://www.gamedeveloper.com/business/valve-tweaks-and-clarifies-ai-disclosure-rules-for-steam) [2](https://partner.steamgames.com/doc/store/review_process)
- **Linked challenges:** `pairs_with` `ch_steam_build_review_launch_failures`: Store review checklist.; `pairs_with` `asset_ai_cleanup_gate`: AI asset provenance.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.6.

### Wave 3 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Steam build review: default branch live, depot in devcomp and store packages, redistributables selected, Release build, data folder name matches executable, five minutes played via Steam in last 7 days, Cloud 'developers only' off.
- Quest asset VRCs: cover art without extra text; five unique real screenshots without overlays.
- Play: target API 36 for new apps/updates from Aug 31, 2026; Billing Library 7 deadline Aug 31, 2026 (extension Nov 1, 2026).
- Play purchases: acknowledge/consume only PURCHASED; re-query on connect and resume; unacknowledged purchases refund after 3 days; license-tester purchases refund within minutes.
- StoreKit 2: start Transaction.updates listener at launch; finish after delivery; currentEntitlements excludes consumables and refunded items; do not auto-restore at launch.
- Roblox ProcessReceipt: no timed retry, can run on two servers, PurchaseGranted may fail to record, auto-acknowledged if unimplemented; grant idempotently by PurchaseId.
- Roblox paid random items: percentages sum to 100%, indirect purchases count, dynamic odds for pity/boosts/uniqueness, non-zero benefit, PolicyService restrictions.
- Rollback: keep saves compatible both ways; move bad update to beta branch; version history with known-good restore; schema migrations are not reversible.

## Subdomain Synopses & Meta-Thoughts

Category-level synthesis written by the subdomain leads and domain stewards over the Wave 3 worker findings. Each synopsis explains the recurring mechanism behind a group of challenges; each meta-thought records the design principle or process lesson that follows. Hypotheses are labelled and remain untested until a playtest or field report confirms them.

### Store review readiness (Steam, Quest, Google Play)

**Nodes:** `ch_steam_build_review_launch_failures`, `ch_quest_store_asset_vrc`, `ch_play_target_api_billing_deadlines`, `ch_steam_ai_content_disclosure`

Review failures are mostly configuration and claim mismatches rather than gameplay bugs: builds not live on default, depots missing from packages, missing redistributables, debug builds, store features not in the build, marketing text on screenshots, outdated target API or billing library versions, and missing AI disclosures.

**Meta-thought:** Run a clean-machine install through the store client, verify every store-page claim in the submitted build, and track platform deadlines (Play target API 36 and Billing Library 7 deadline August 31, 2026; 16 KB page support for updates from February 1, 2027) as release blockers.

### Purchase completion, restore and ethical monetization

**Nodes:** `ch_play_purchase_acknowledge_refund`, `ch_storekit_unfinished_transactions_restore`, `ch_roblox_processreceipt_idempotency`, `ch_roblox_paid_random_items_disclosure`, `ch_loot_box_odds_store_disclosure`

All three purchase systems redeliver uncompleted purchases and can deliver the same purchase more than once: Play refunds unacknowledged purchases after three days, StoreKit 2 redelivers unfinished transactions once at launch, and Roblox ProcessReceipt can run on two servers and may fail to record PurchaseGranted. Paid random items face disclosure rules on Roblox, Apple and Google, with Roblox adding dynamic odds and regional restrictions.

**Meta-thought:** Use one idempotent grant ledger keyed by the platform purchase identifier (PurchaseId, purchaseToken, transaction id), grant durably first, then acknowledge/consume/finish. Re-query pending purchases on resume/launch. Treat odds disclosure as dynamic UI tied to boosts, pity and uniqueness, not a static image.

### Save migration, cloud conflicts, hotfix and rollback

**Nodes:** `ch_save_migration_fixture_testing`, `ch_cloud_save_conflict_resolution`, `ch_cloud_save_rollback_known_good`, `ch_liveops_rollback_save_compat`

Save failures are often silent: files load but progress is wrong, conflicts overwrite the wrong side, and rollbacks fail because newer data cannot be read by older builds. Practitioners respond with fixture saves from real releases, optimistic concurrency (write locks), preserved conflict losers, version history with known-good restore points, and beta branches for rolled-back updates.

**Meta-thought:** Treat save compatibility as a release contract in both directions: before shipping, load old saves in the new build and new saves in the previous build. Keep versioned copies so rollback and conflict recovery never destroy data, and make conflict resolution a player-visible choice when both sides hold meaningful progress.

### Cross-domain links

Typed edges that connect this domain to other domains after the Wave 3 merge. Hypothesis links are untested.

- `ch_account_deletion_signin_apple_revoke` (D15) **pairs_with** `ch_ios_review_preflight` (D16): 5.1.1 account deletion in preflight (D16).
- `ch_android_16kb_page_size` (D14) **constrains** `ch_play_target_api_billing_deadlines` (D16): Target API 36 updates also need 16 KB support.
- `ch_apple_declared_age_range_regions` (D15) **constrains** `ch_ios_review_preflight` (D16): Age handling affects review readiness.
- `ch_cloud_save_conflict_resolution` (D16) **pairs_with** `ch_save_storage_location_traps` (D05): Local storage conflicts (D05).
- `ch_cloud_save_conflict_resolution` (D16) **pairs_with** `ch_steam_cloud_saves` (D12): Steam Cloud setup (D12).
- `ch_cloud_save_rollback_known_good` (D16) **pairs_with** `ch_atomic_save_write_recovery` (D05): Local backup generations (D05).
- `ch_coppa_neutral_age_screen` (D15) **pairs_with** `ch_roblox_kids_select_publish` (D16): D16 under-16 audience rules.
- `ch_ios_compat_mode_review_devices` (D14) **fails_via** `fm_mobile_review_rejection` (D16): Compatibility crashes become 2.1 rejections.
- `ch_ios_compat_mode_review_devices` (D14) **pairs_with** `ch_ios_review_preflight` (D16): iOS review preflight (D16).
- `ch_ios_watchdog_launch_termination` (D14) **fails_via** `fm_mobile_review_rejection` (D16): Launch kills surface as review crashes.
- `ch_ios_watchdog_launch_termination` (D14) **pairs_with** `ch_mobile_asset_delivery` (D16): Large content should load after first frame (D16).
- `ch_liveops_rollback_save_compat` (D16) **pairs_with** `ch_save_schema_versioning` (D05): Schema versions (D05).
- `ch_liveops_rollback_save_compat` (D16) **pairs_with** `proto_04_immutable_builds` (router): Keep previous builds available.
- `ch_liveops_rollback_save_compat` (D16) **pairs_with** `qr_liveops_update` (router): Safe LiveOps update QR.
- `ch_liveops_rollback_save_compat` (D16) **requires** `ch_save_schema_versioning` (D05): D05 schema versioning enables compatibility checks.
- `ch_play_purchase_acknowledge_refund` (D16) **requires** `proto_03_asset_economy_ledger` (router): Idempotent purchase ledger.
- `ch_play_target_api_billing_deadlines` (D16) **requires** `ch_android_16kb_page_size` (D14): Targeting API 35+ also requires 16 KB support.
- `ch_privacy_manifest_invalid_values` (D15) **pairs_with** `ch_ios_review_preflight` (D16): Existing preflight covers ITMS-91053/91055 (D16).
- `ch_quest_store_asset_vrc` (D16) **pairs_with** `ch_quest_functional_vrc_failures` (D14): Functional Quest checks (D14).
- `ch_quest_store_asset_vrc` (D16) **pairs_with** `qr_trailer_thumbnail` (router): Store asset pipeline.
- `ch_replay_input_fuzzing_invariants` (D14) **pairs_with** `ch_save_migration_fixture_testing` (D16): UNTESTED HYPOTHESIS: fuzz random save mutations and old-fixture loads to find migration crashes automatically.
- `ch_roblox_paid_random_items_disclosure` (D16) **requires** `comp_paid_random_items` (router): Existing compliance node on PolicyService and odds.
- `ch_roblox_processreceipt_idempotency` (D16) **pairs_with** `ch_roblox_datastore_ordered_retries` (D12): Retry ordering for writes (D12).
- `ch_roblox_processreceipt_idempotency` (D16) **pairs_with** `ch_roblox_session_lock_shutdown` (D12): Session locking protects purchase records across servers (D12).
- `ch_roblox_processreceipt_idempotency` (D16) **requires** `proto_03_asset_economy_ledger` (router): PurchaseId-idempotent receipt ledger.
- `ch_save_migration_fixture_testing` (D16) **pairs_with** `ch_atomic_save_write_recovery` (D05): Crash-safe writes (D05).
- `ch_save_migration_fixture_testing` (D16) **pairs_with** `ch_save_schema_versioning` (D05): Schema versioning basics (D05).
- `ch_steam_ai_content_disclosure` (D16) **pairs_with** `asset_ai_cleanup_gate` (router): AI asset provenance.
- `ch_steam_build_review_launch_failures` (D16) **pairs_with** `ch_steam_cloud_saves` (D12): Cloud save configuration (D12).
- `ch_steam_build_review_launch_failures` (D16) **pairs_with** `proto_05_playtest_legibility` (router): Playtest gate before submission.
- `ch_storekit_unfinished_transactions_restore` (D16) **requires** `proto_03_asset_economy_ledger` (router): Idempotent grant ledger.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_roblox_publish_test`, `qr_trailer_thumbnail`, `qr_micro_niche_outreach`, `qr_monetization`, `qr_liveops_update` (Triggers A & B).
- **Detailed References:** [TOOLCHAIN_AND_MCP.md](../../engines/roblox/TOOLCHAIN_AND_MCP.md) · [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [PC Gaming Playbook](../../engines/pc/PLAYBOOK.md) · [Mobile (iOS & Android) Playbook](../../engines/mobile/PLAYBOOK.md) · [DESIGN_NETCODE_MONETIZATION_LIVEOPS.md](../../engines/roblox/DESIGN_NETCODE_MONETIZATION_LIVEOPS.md)
- **Challenge Nodes:** `ch_roblox_kids_select_publish`, `ch_steam_build_review_launch_failures`, `ch_quest_store_asset_vrc`, `ch_play_target_api_billing_deadlines`, `ch_play_purchase_acknowledge_refund`, `ch_storekit_unfinished_transactions_restore`, `ch_roblox_processreceipt_idempotency`, `ch_roblox_paid_random_items_disclosure`, `ch_loot_box_odds_store_disclosure`, `ch_save_migration_fixture_testing`, `ch_cloud_save_conflict_resolution`, `ch_cloud_save_rollback_known_good`, `ch_liveops_rollback_save_compat`, `ch_steam_ai_content_disclosure` (look up with `scripts/qr.py --id` or `--neighbors`).
