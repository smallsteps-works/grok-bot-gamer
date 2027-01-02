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

### Wave 6 challenge nodes (34)

Merged from the Wave 6 parallel research streams (December 29, 2026). Each entry mirrors one shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Roblox place restored to an older version in Studio, but players still get the broken version (`ch_roblox_version_restore_not_published`)
- **Symptom:** The creator says: I rolled back to yesterday's version, but players still see the broken update.
- **Fix:** Restore the earlier version (Studio Window > Version History > Open Local Copy > Save to Roblox As, or Creator Dashboard > Places > Version History > Restore). Then open the place in Studio and publish it, and restart servers so players move to the restored version.
- **Concrete settings & micro-insights:**
  - Cause: restoring a version only saves it as a new version; it does not publish it, and players already in servers stay on the running version until servers restart.
  - Roblox Version History docs: restoring a place to a previous version does not automatically publish the changes; if the place is public and the restored version should replace the live one, open it in Studio, publish it, and restart servers.
  - Restoring creates a new version of the place rather than deleting newer versions, so the bad version stays in history and can be reopened.
  - Version notes are required when publishing, and Studio can draft publish notes by summarizing the version notes written between the previous publish and the current one; no notes means no summary.
  - Save with notes shortcut: Ctrl+Alt+S on Windows, Cmd+Option+S on macOS; named checkpoints make the last known good version findable during a rollback.
  - Self-check: after a rollback, compare the published version number and publish time on the place with the restored version; if the live published version is newer than the restore, the rollback is not live yet.
  - Self-check: join a fresh server after the restart and confirm a marker from the restored build (for example a version string printed at server start) is present.
- **Trade-off:** Restoring without publishing is safe for editing but leaves players on the bad build; publishing and restarting fixes players but disconnects or migrates them.
- **Sources:** [1](https://create.roblox.com/docs/projects/version-history) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/version-history.md) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/update-games.md)
- **Linked challenges:** `requires` `ch_roblox_update_mixed_server_versions`: A restored version reaches players only after servers restart.; `requires` `ch_liveops_rollback_save_compat`: Check save compatibility before rolling back.; `pairs_with` `qr_roblox_publish_test`: Publishing and test flow.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.62.

### After a Roblox update, some servers run the new version and some the old, so players see different games or data behaves inconsistently (`ch_roblox_update_mixed_server_versions`)
- **Symptom:** Some players say the update is there, others say nothing changed, and progress or purchases behave differently depending on which server they joined.
- **Fix:** After publishing, restart servers from Creator Dashboard > Configurations > Server management. Select Restart only servers with outdated versions, and use Delay server restart (1 to 60 minutes) so players can leave on their own. Handle DataModel.ServerRestartScheduled to warn players and save.
- **Concrete settings & micro-insights:**
  - Cause: publishing updates the place for new servers, but existing servers keep running the version they started with until they empty or are restarted.
  - Roblox update docs: if servers are not restarted, players move to the new version only as old servers empty and shut down; if the underlying player data format changes, restart servers.
  - Restart delay (server bleed-off) can be set between 1 and 60 minutes.
  - On restart Roblox stops matchmaking to servers marked for shutdown, but players can still join them through invites, teleports, or joining a user from their profile, so old-version servers can still receive players during the delay.
  - After the delay, players on the same old server are teleported together to the same replacement server running the new version.
  - ServerRestartScheduled passes restartTime, source (DeveloperUpdate for published updates, RobloxMaintenance for infrastructure) and optional attributes.
  - To shut a game down completely, revoke public access; restarting servers alone lets players reconnect.
  - Self-check: log game.PlaceVersion at server start; after a restart, query or observe that no active server reports an older PlaceVersion.
  - Self-check: if the update changes the saved data schema, fail the release checklist unless a server restart is planned and old and new schemas are compatible.
- **Trade-off:** Letting old servers drain avoids disconnects but extends mixed-version play; restarting converges quickly but interrupts sessions.
- **Sources:** [1](https://create.roblox.com/docs/projects/update-games) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/update-games.md)
- **Linked challenges:** `pairs_with` `ch_roblox_session_lock_shutdown`: Restarts trigger shutdown saves that must finish within the shutdown window.; `pairs_with` `ch_save_migration_fixture_testing`: Mixed versions read and write the same data.; `pairs_with` `ch_roblox_configs_staged_rollout`: Configs can release timed content without a new place version.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.66.

### Automated Roblox publish through Open Cloud reports success, but the live game does not change (`ch_roblox_opencloud_publish_saved_not_published`)
- **Symptom:** The bot says it published the update, but the game still shows the old version.
- **Fix:** Send PATCH to the Assets API with assetType Place and published true, then poll GET operations/{operationId} until done is true and check that response.isPublished is true and no error is present. Create the API key under a user account with universe publish permission.
- **Concrete settings & micro-insights:**
  - Cause: the place upload defaults to an unpublished saved version unless the published query parameter is explicitly true, and completion is reported only by polling the operation.
  - Open Cloud place publishing docs: you must explicitly set published to true; otherwise the upload saves as a new, unpublished asset version.
  - A save-only request (published false) needs universe-places:write instead of universe:publish.
  - Publishing returns an Operation ID rather than a version number; poll until done is true. On success response.revisionId is the new version number and isPublished is true; on failure the operation contains an error Status with code and message.
  - Group-owned API keys cannot be granted the publish permission; create the key under a user account.
  - The API does not update certain instance types: EditableImage, EditableMesh, PartOperation, SurfaceAppearance or BaseWrap; publish from Studio after modifying them.
  - Self-check: treat an upload as published only when the polled operation has done true, no error, and isPublished true; otherwise report the publish as not live.
  - Self-check: if the place contains the unsupported instance types and they changed, route the publish to Studio.
- **Trade-off:** Automation speeds releases but adds silent failure states (saved-only uploads, async errors) that must be polled and verified.
- **Sources:** [1](https://create.roblox.com/docs/cloud/guides/usage-place-publishing) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud/guides/usage-place-publishing.md)
- **Linked challenges:** `pairs_with` `tool_cicd_opencloud`: Open Cloud deployment tooling.; `pairs_with` `ch_open_cloud_luau_scopes_and_side_effects`: API key scope discipline.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.7.

### Roblox start place replaced by the wrong place, or a test copy published over the live place (`ch_roblox_start_place_overwrite_and_new_place`)
- **Symptom:** The game now starts in the test map, or the main map disappeared after publishing.
- **Fix:** To add a separate place: File > Publish As, pick the game, choose Add as a new place. To change the start place: back up the current start place to a file or new place, open the new start place from the dashboard, use File > Publish As (not Publish), select the current start place and Overwrite, then restart servers if live.
- **Concrete settings & micro-insights:**
  - Cause: the start place cannot be swapped instantly, and choosing Publish while overwriting publishes the place over itself instead of replacing the start place.
  - Roblox publishing docs: the start place cannot be instantly swapped with another place, but the current start place can be overwritten.
  - When overwriting, do not select Publish, because that publishes the place over itself.
  - Publish As > Add as a new place creates an additional place inside the same game, which works as a separate development or staging place.
  - Newly published games are accessible only to the creator, users with Edit access, and permitted group members until released.
  - You can release up to 5 never-before-released games per day; revoking public access and releasing again does not count toward this limit.
  - Self-check: before any Publish As overwrite, export the target place with Save to File or Download a Copy and record its Place ID; abort if the chosen target Place ID is not the intended one.
  - Self-check: keep a development place id separate from the live start place id in project settings, and refuse publishes from the development copy to the live id without an explicit release step.
- **Trade-off:** Separate places isolate testing but add teleport and asset duplication work; one place is simpler but every publish is live.
- **Sources:** [1](https://create.roblox.com/docs/production/publishing/publish-games-and-places) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/place-files.md)
- **Linked challenges:** `pairs_with` `qr_roblox_publish_test`: Private staging and test flow.; `pairs_with` `ch_roblox_version_restore_not_published`: Version history can recover an overwritten place.; `pairs_with` `ch_roblox_place_save_failure_recovery_files`: Local backups before risky publishes.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.6.

### Roblox Studio fails to save or publish a place, and recent work seems lost (`ch_roblox_place_save_failure_recovery_files`)
- **Symptom:** Studio says it could not save, and the latest changes are missing when the place is reopened.
- **Fix:** Look for auto-recovery files (Windows: the RobloxStudio AutoSaves folder under Local AppData; Mac: Library/Application Support/Roblox/RobloxStudio/AutoSaves). If the place is near the 100 MB limit, reduce size: remove redundant parts, simplify terrain, use Box or Hull collision fidelity, or split into multiple places linked by teleports.
- **Concrete settings & micro-insights:**
  - Cause: a save to Roblox fails, for example when the place exceeds the 100 MB limit, and the local work is kept only in Studio recovery files.
  - Roblox place files docs: if saving to Roblox fails due to the file size limit, Studio automatically generates a backup recovery file.
  - With collaboration enabled and saving failing, Studio backs up the last three save attempts as recovery files; with collaboration disabled it uses the Auto-Recovery settings.
  - The place file limit is 100 MB; obfuscated or unclear script text in models does not compress well and might be a malicious backdoor.
  - Horizontal terrain layers of the same material compress better than sloped layers; wireframe view can reveal holes or misplaced water under the surface.
  - Box and Hull collision fidelity are more memory efficient than Default.
  - Serialization and upload happen per place, so splitting into places linked by teleports lets a game grow place by place.
  - Self-check: before publishing, export the place and compare its size to the 100 MB limit; warn above a safety margin and list the largest models.
  - Self-check: after any failed save, list recovery files newer than the last successful save and offer them before continuing.
- **Trade-off:** Aggressive size reduction can change visuals or collision; splitting places adds teleport loading.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/place-files.md) [2](https://create.roblox.com/docs/projects/place-files)
- **Linked challenges:** `pairs_with` `ch_atomic_save_write_recovery`: Recovery copies after failed writes.; `pairs_with` `ch_roblox_start_place_overwrite_and_new_place`: Local copies before overwrites.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.55.

### In a collaborative Roblox place, script changes a teammate made are missing from the published game (`ch_roblox_drafts_not_committed_before_publish`)
- **Symptom:** My teammate fixed the script, but the live game still has the old bug.
- **Fix:** Open the Drafts window and commit pending scripts before publishing or collaborative testing. If another collaborator committed the same script, compare and merge from server before committing.
- **Concrete settings & micro-insights:**
  - Cause: with Drafts mode on, script edits are local and uncommitted, and publishing or testing uses the committed versions.
  - Roblox collaboration docs: in Drafts mode you edit and test scripts without affecting the game for others; after drafting, commit to the shared repository and use collaborative testing to test the committed version.
  - Drafts mode is disabled by default and enabled in Experience Settings > Enable Drafts Mode.
  - Drafts are saved to the local file system and persist between Studio sessions on the same machine, so they can look saved while not being shared.
  - A green plus icon marks a script another collaborator committed while you edited it; a red cross marks a script deleted by a collaborator, which Restore Script puts back into Workspace.
  - Live scripting auto-saves every 5 minutes, and saved versions are logged in script history.
  - Self-check: before publish, list the Drafts window; fail the publish if any draft is uncommitted.
  - Self-check: compare the committed script source in the shared place with the local draft to confirm the fix is present.
- **Trade-off:** Drafts isolate unfinished work but add a commit step that is easy to forget before release.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/collaboration.md) [2](https://create.roblox.com/docs/projects/collaboration)
- **Linked challenges:** `pairs_with` `ch_roblox_version_restore_not_published`: Version history of commits.; `pairs_with` `qr_roblox_publish_test`: Publish checklist.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.64.

### Steam upload succeeds, but players or reviewers still download the old build or nothing (`ch_steam_default_branch_not_set_live`)
- **Symptom:** The update uploaded fine, but the game on Steam is still the old version, or it will not install.
- **Fix:** After upload, set the build live manually in App Admin > Builds, first on a beta branch for testing. For a released game, approve the default-branch authorization prompt (Steam Mobile Authenticator or SMS). Confirm the branch has a live build before testing installs.
- **Concrete settings & micro-insights:**
  - Cause: a SteamPipe upload creates a build but cannot set the default branch live automatically, and released games require authorization before the default branch changes.
  - SteamPipe docs: SetLive names a beta branch to set live after a successful build; the default branch cannot be set live automatically and must be done through the App Admin panel.
  - Builds docs: if a released game sets a build live on default, anyone who owns the game receives that update, so be ready before setting it live.
  - Released games require an additional authorization step for builds set live on default; the prompt goes to the Steam Mobile Authenticator if configured, otherwise by SMS.
  - Invalid content configuration at install can mean no build has been set live on the branch being installed from.
  - Preview builds only output logs and a file manifest, which is a good way to check file mappings, filters and properties before uploading.
  - Self-check: after an upload, read the Builds page and confirm the intended build id is live on the intended branch; never infer liveness from a successful upload exit code.
  - Self-check: run a Preview build first and compare the manifest file list with the expected packaged output.
- **Trade-off:** Manual default promotion and authorization slow automation but prevent accidental live updates.
- **Sources:** [1](https://partner.steamgames.com/doc/sdk/uploading) [2](https://partner.steamgames.com/doc/store/application/builds) [3](https://partner.steamgames.com/doc/store/application/branches)
- **Linked challenges:** `pairs_with` `ch_steam_build_review_launch_failures`: Review fails when the build is not live on default.; `pairs_with` `ch_steam_depot_missing_or_not_in_package`: Install failures after upload.; `pairs_with` `proto_04_immutable_builds`: Track which build is live.
- **Evidence prior:** primary code or spec, validity 0.95, novelty 0.6.

### Steam install gives an empty folder, missing files, or fails to launch on Mac or Linux after upload (`ch_steam_depot_missing_or_not_in_package`)
- **Symptom:** The game installed but the folder is empty, or it works on Windows but installs nothing on Mac or Linux.
- **Fix:** In the depot build script set FileMapping LocalPath to the packaged output with a recursive pattern, review FileExclusion rules, and confirm each depot id in the app build script. Add every platform depot to the package under All Associated Packages, then inspect the build manifest before setting live.
- **Concrete settings & micro-insights:**
  - Cause: a platform depot is missing from the build or not included in the package being deployed, so that platform installs no files.
  - SteamPipe troubleshooting: Mac and/or Linux builds not installing any files is often caused by alternate depots not being added to the package being deployed; check Depots Included on the package.
  - Failed DepotBuild status = 6 can mean the account lacks permissions, the app id is wrong, or steamcmd cannot find depot contents because ContentRoot or LocalPath is invalid or empty.
  - Failed to get application info can mean a new app's Steamworks configuration was not published; new apps need a SteamPipe install directory and a depot.
  - Build manifests list every file in a depot build with size, SHA1 hash and flags, and can be viewed on the Your Builds page.
  - Build errors are written to the output directory log files, not only the console; content_log.txt lists SteamPipe operations and errors.
  - Bugnet guide: point FileMapping at the correct build output, include subfolders with recursive mapping, and verify the uploaded depot file list before setting live.
  - Self-check: diff the uploaded manifest file list against the local packaged folder for each platform depot; fail if any expected executable or data folder is missing.
  - Self-check: confirm each depot id appears in the package depot list before release.
- **Trade-off:** Recursive mappings are convenient but can ship debug files or secrets unless exclusions are reviewed.
- **Sources:** [1](https://partner.steamgames.com/doc/sdk/uploading) [2](https://bugnet.io/blog/how-to-fix-steam-depot-build-missing-files-upload)
- **Linked challenges:** `pairs_with` `ch_steam_build_review_launch_failures`: Missing depots stop launch in review.; `pairs_with` `ch_steam_default_branch_not_set_live`: Upload and release steps.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.58.

### Players who try a Steam beta branch, or return from it, find saves that will not load (`ch_steam_beta_branch_save_incompatibility`)
- **Symptom:** I switched back to the normal version and my save is broken or will not load.
- **Fix:** Before shipping a beta branch, test loading saves both ways. If incompatible, say so on the branch and in the announcement, provide a way to continue progress (for example chapter select), and tell players to back up saves. For a rollback, move the bad build to a public beta branch only if saves are compatible.
- **Concrete settings & micro-insights:**
  - Cause: selecting a branch replaces the installed build, and a save written by one version may use a format the other version cannot load.
  - Steam branches docs: as soon as a player selects a branch, Steam downloads it and replaces the currently installed branch.
  - Little Witch in the Woods (Steam news, Oct 2022) shipped new content on a beta branch to keep the official branch stable and reduce save resets; it stated save files from the previous version cannot be used in the beta and beta saves are only available in the beta, and added chapter selection matching earlier progress.
  - The same notice later reported that saving in the beta and then continuing in the previous version left the save unable to load normally, and asked players to move or back up beta saves.
  - Cozy Game Restoration (Dec 2026) rolled back an internals update to a public beta branch and stated save data between the versions is compatible so players can hop back and forth.
  - Returning to a branch does not restore older saves; cloud sync can carry changed saves to another device.
  - Self-check: run the previous build against saves written by the new build and the new build against old saves; record both results in the release checklist.
  - Self-check: if either direction fails, require a save backup step or versioned save folder before exposing the branch.
- **Trade-off:** Beta branches let eager players test early but split the save population when formats differ.
- **Sources:** [1](https://partner.steamgames.com/doc/store/application/branches) [2](https://store.steampowered.com/news/app/1594940/view/3423324562289042626) [3](https://store.steampowered.com/news/app/3581230/view/398169224348961068) [4](https://la24x.com/en/gaming/steam-beta-branch-save-checklist/)
- **Linked challenges:** `pairs_with` `ch_liveops_rollback_save_compat`: Existing rollback and save compatibility node.; `pairs_with` `ch_steam_cloud_saves`: Cloud sync spreads changed saves.; `requires` `ch_save_schema_versioning`: Versioned saves allow detection and backup.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.6.

### A Roblox update corrupts or changes player data and there is no clean earlier copy to restore (`ch_roblox_datastore_snapshot_before_update`)
- **Symptom:** After the update some players lost items or have broken data, and we cannot find their old data.
- **Fix:** Before publishing any update that changes data storage logic, take a data store snapshot (Open Cloud Snapshot Data Stores, once a day). To restore one player, list versions with ListVersionsAsync, read the closest earlier version with GetVersionAsync, and overwrite the current value with it.
- **Concrete settings & micro-insights:**
  - Cause: only the first write per key per UTC hour is versioned and backups expire 30 days after being overwritten, so a bad data update can outlive its restore points.
  - Roblox versioning docs: SetAsync, UpdateAsync and IncrementAsync create versioned backups using the first write to each key in each UTC hour.
  - Versioned backups expire 30 days after a new write overwrites them; the latest version never expires.
  - RemoveAsync leaves a tombstone, so GetAsync returns nil, but older versions remain retrievable through ListVersionsAsync and GetVersionAsync.
  - The Snapshot Data Stores Open Cloud API can snapshot all data stores in a game once a day; take a snapshot before publishing an update that changes data storage logic.
  - ListVersionsAsync, GetVersionAsync, ListKeysAsync and ListDataStoresAsync do not use caching and always fetch the latest backend data.
  - Self-check: if a release diff touches DataStore keys or data schema, require a snapshot timestamp from the same day before publishing.
  - Self-check: after release, sample player keys and compare schema version fields against the expected version; flag keys that fail to decode.
- **Trade-off:** Snapshots and version restores protect against bad updates but restore points are coarse (hourly versions, daily snapshots).
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud-services/data-stores/versioning-listing-and-caching.md) [2](https://create.roblox.com/docs/cloud-services/data-stores/versioning-listing-and-caching)
- **Linked challenges:** `pairs_with` `ch_save_migration_fixture_testing`: Test migrations on fixture saves.; `pairs_with` `ch_cloud_save_rollback_known_good`: Restore last known good versions.; `pairs_with` `ch_liveops_rollback_save_compat`: Rollback safety depends on data compatibility.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.62.

### Roblox purchase appears during the session but disappears later, or a retried receipt is granted twice (`ch_roblox_receipt_saved_before_grant_confirmed`)
- **Symptom:** I bought coins, saw them, and after rejoining they were gone.
- **Fix:** Follow the documented order: confirm player data loaded without errors, check the PurchaseId is not already processed, award in memory, record the PurchaseId in memory, save to the DataStore, and return PurchaseGranted only if the save succeeded; otherwise return NotProcessedYet. Use session locking so the in-memory data is current.
- **Concrete settings & micro-insights:**
  - Cause: the item is awarded in memory before the DataStore save; confirming the receipt before that save succeeds loses the purchase if the save fails.
  - Roblox player data and purchasing docs: a handled purchase means it was not previously handled, is reflected in the current session, and has been saved to a DataStore.
  - Required steps before PurchaseGranted: verify the PurchaseId is not recorded, award in memory, record the PurchaseId in memory, and write the player data to the DataStore.
  - If the save fails after the in-memory award, the player receives the purchase for free for the duration of the session.
  - If a PurchaseId is recorded as processed but not reflected in a saved DataStore value, return NotProcessedYet; if it is processed and saved, return PurchaseGranted.
  - Session locking removes the need to re-read the latest PurchaseId history from the DataStore and avoids races when the same receipt runs on another server.
  - Self-check: in a Studio test, force the purchase save to fail (for example with a mock DataStore) and assert the handler returns NotProcessedYet and the PurchaseId is not marked saved.
  - Self-check: replay the same receipt twice and assert the item is granted once.
- **Trade-off:** Saving on every purchase adds DataStore writes but makes grants durable.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud-services/data-stores/player-data-purchasing.md) [2](https://create.roblox.com/docs/cloud-services/data-stores/player-data-purchasing)
- **Linked challenges:** `pairs_with` `ch_roblox_processreceipt_idempotency`: Existing idempotency node; this adds the save-confirmation ordering.; `pairs_with` `ch_roblox_session_lock_shutdown`: Session locking keeps purchase history current.; `pairs_with` `ch_reconnect_session_lock_stale_load`: Stale loads can lose purchase records.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.5.

### A Roblox config change is edited but players do not see it, or a bad live value needs to be reverted fast (`ch_roblox_configs_staged_rollout`)
- **Symptom:** I changed the event setting, but nothing changed in the live game.
- **Fix:** After editing, test the staged value in Studio, then Publish now or Publish over 15 min, and add a publish message. To revert, open History, Restore the earlier change (this discards existing staged changes), then publish.
- **Concrete settings & micro-insights:**
  - Cause: edited configs are staged and visible only in Studio play sessions until published, so live servers keep the previously published values.
  - Roblox configs docs: after creation a config moves to a staged state available to the team in Studio play sessions, not to players in live experiences.
  - Publish now reaches all players almost instantly, roughly between 15 seconds and 1 minute; Publish over 15 min is a gradual rollout; clients may take a few minutes to reflect changes.
  - Up to 1,000 active configs; values can be string, number, boolean or JSON; strings and JSON up to 100,000 characters.
  - Restoring a config from History stages the before value and discards any existing staged changes.
  - ConfigService is only available to server scripts; calling it from a client script errors.
  - Configs can launch timed content or hide new content until release without publishing a new place version.
  - Self-check: after publishing a config, read back the active value from the Configs page or History and compare it with the intended value.
  - Self-check: fail a release if a config the new code reads is still staged.
- **Trade-off:** Instant publish is fast but spreads mistakes fast; gradual rollout limits blast radius but delays fixes.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/configs.md) [2](https://create.roblox.com/docs/production/configs)
- **Linked challenges:** `pairs_with` `liveops_discovery_config`: Live config tuning overview.; `pairs_with` `ch_roblox_update_mixed_server_versions`: Configs change values without server restarts.; `pairs_with` `qr_liveops_update`: Safe live update checklist.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.66.

### itch.io upload does not appear, is tagged for the wrong platform, or a browser build will not play (`ch_itch_butler_channel_and_processing`)
- **Symptom:** I uploaded the game to itch.io but players cannot find the download, or the browser version does not run.
- **Fix:** Push with butler push <directory> user/game:channel using lowercase channel names containing win, linux, mac/osx or android. For browser games, tag the channel HTML5 / Playable in browser and set the page kind to HTML. Wait for processing only if you need the smaller patch; players can update meanwhile.
- **Concrete settings & micro-insights:**
  - Cause: channel names set initial platform tags, HTML5 builds are not tagged automatically, and a build can be live while its optimized patch is still processing.
  - butler manual: pushing to a new channel makes a file appear on the game page; pushing to the same channel updates that file once processed.
  - Channel names containing win/windows, linux, mac/osx or android are tagged for those platforms; channels cannot yet be tagged by architecture.
  - The backend rejects builds whose total uncompressed size exceeds 30 GB.
  - The first patch is computed with a block-based rsync-style diff and low-quality Brotli; the backend later re-diffs with bsdiff and higher-quality Brotli, which for a large game can take around 30 minutes.
  - Players can update with the default patch while processing runs; the optimized patch replaces it automatically.
  - Typical later pushes contain maybe 5% to 20% fresh data.
  - Self-check: after pushing, list the channel builds and confirm the new build id is present and the channel tags match the intended platform.
  - Self-check: for HTML5, confirm index.html is at the root of the pushed directory and the channel is tagged playable in browser.
- **Trade-off:** Delta uploads are fast and cheap, but channel naming and tagging mistakes hide builds.
- **Sources:** [1](https://itch.io/docs/butler/pushing.html) [2](https://itch.io/docs/butler/)
- **Linked challenges:** `solves` `res_itchio_butler`: butler uploader resource.; `pairs_with` `pub_storefronts_itch_steam_mobile`: Storefront overview.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.55.

### Godot trailer recorded with Movie Maker has audio drifting out of sync, or the file will not open in an editor (`ch_godot_movie_maker_audio_sync_and_quit`)
- **Symptom:** The trailer sound slowly drifts away from the picture, or the video editor cannot open the recording.
- **Fix:** Record with --write-movie and --fixed-fps, set Movie Writer Mix Rate Hz to a value divisible by the recorded FPS, and quit with the window close button, get_tree().quit(), --quit-after N, or Movie Quit On Finish on a non-looping AnimationPlayer instead of F8 or Ctrl+C.
- **Concrete settings & micro-insights:**
  - Cause: if the audio mix rate is not divisible by the recorded FPS, audio and video drift; stopping with F8 or Ctrl+C skips writing duration metadata.
  - Godot docs: compared with real-time recording, non-real-time recording always has perfect frame pacing and never exhibits dropped frames or stuttering; faster hardware changes render time, not output.
  - Movie Writer Mix Rate Hz must be divisible by the recorded FPS to prevent audio from desynchronizing over time.
  - Stopping with F8 (Cmd+. on macOS) or Ctrl+C is not recommended: AVI files end up improperly formatted with no duration information, PNG sequences keep images but the WAV lacks duration, and OGV may have slightly different video and audio durations.
  - AVI output is limited to 4 GB.
  - Movie Maker is not designed for capturing real-time gameplay footage; OBS or similar recorders intercept the compositor better.
  - --quit-after N renders N frames before quitting, which makes trailer length deterministic.
  - Self-check: verify mix_rate % fps == 0 before recording.
  - Self-check: after recording, probe the file with ffprobe and fail if duration is missing or video and audio durations differ by more than one frame.
- **Trade-off:** Offline rendering is deterministic but slower than real time and cannot capture live player input easily.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/animation/creating_movies.rst) [2](https://docs.godotengine.org/en/stable/tutorials/animation/creating_movies.html)
- **Linked challenges:** `pairs_with` `qr_trailer_thumbnail`: Deterministic trailer pipeline.
- **Evidence prior:** primary code or spec, validity 0.95, novelty 0.7.

### Unity Recorder produces no recording, no audio, or records from the wrong camera (`ch_unity_recorder_capture_limits`)
- **Symptom:** The trailer recording never starts, has no sound, or shows the wrong view.
- **Fix:** Run recordings in an Editor session with graphics, not -batchmode. Record third-party audio (FMOD, Wwise) separately and combine it. Set Default Speaker Mode to Mono or Stereo. For URP/HDRP use a Tagged Camera; for URP 2D Targeted Camera, capture Game View or a Render Texture instead.
- **Concrete settings & micro-insights:**
  - Cause: Unity Recorder does not support -batchmode, FMOD or Wwise audio, or more than two audio channels, so automated captures fail or record without sound.
  - Unity Recorder 5.1 known issues: in -batchmode the graphics pipeline is not initialized and the recording never starts.
  - Recorder records only Unity built-in audio engine samples, not FMOD Studio or Wwise.
  - Only Mono or Stereo audio recording is supported; with more than two channels, Recorder Clips with audio are skipped in Play mode and cannot start from the Recorder window.
  - SRP projects cannot use ActiveCamera in Movie or Image Sequence recorders; use a Tagged Camera.
  - Targeted Camera recording is unavailable with the URP 2D Renderer.
  - Movie Recorder does not support H.264 MP4 or ProRes on Linux, and ProRes is not supported on Windows Arm64.
  - Time.captureFramerate set to a non-zero value makes frame updates occur at precise intervals of 1 / captureFramerate for recording.
  - Self-check: before an automated capture, assert the Editor is not in batch mode, the speaker mode is mono or stereo, and the output file exists and has non-zero size and an audio stream when audio is expected.
- **Trade-off:** Automated headless capture is attractive for bots but Recorder needs a graphics-enabled Editor.
- **Sources:** [1](https://docs.unity3d.com/Packages/com.unity.recorder@5.1/manual/KnownIssues.html) [2](https://docs.unity3d.com/6000.3/Documentation/Manual/time-capture-frame-rate.html)
- **Linked challenges:** `pairs_with` `qr_trailer_thumbnail`: Trailer pipeline.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.68.

### Browser game trailer recorded by automation looks different on every run, stutters, or drops frames (`ch_browser_realtime_capture_nondeterminism`)
- **Symptom:** The recorded clip is choppy, shorter than expected, or different each time the bot records it.
- **Fix:** For web trailers, use deterministic frame stepping: launch chrome-headless-shell with deterministic mode and begin-frame control, request frames on demand, and advance virtual time by 1/fps per frame. Use the recorder's own wait methods, because the page clock is frozen between frames.
- **Concrete settings & micro-insights:**
  - Cause: real-time screen recording samples frames by wall clock, so dropped or uneven frames vary between runs; deterministic capture steps frames with beginFrame instead.
  - puppeteer-capture author (Feb 2026): screencast approaches capture frames as Chrome produces them, so under load fewer frames are captured and output is shorter or unevenly spaced.
  - HeadlessExperimental.beginFrame requests one layout-paint-composite cycle on demand; with --deterministic-mode and --enable-begin-frame-control the page clock advances only when requested.
  - Standard page.waitForTimeout does not work in deterministic mode; use the recorder timing methods.
  - Platform support is Linux and Windows, not macOS; it needs chrome-headless-shell, not --headless=new.
  - Known edge cases: setting the viewport after starting capture needs a small delay; Chrome 117-120 had intermittent crashes with deterministic mode flags.
  - puppeteer-capture is MIT licensed (read from the raw LICENSE file).
  - Self-check: record the same script twice and compare frame counts and per-frame hashes; fail if they differ.
  - Self-check: assert output frame count equals duration times fps.
- **Trade-off:** Deterministic capture is reproducible but depends on an experimental CDP domain and does not run on macOS.
- **Sources:** [1](https://alexey-pelykh.com/blog/why-i-built-puppeteer-capture/) [2](https://raw.githubusercontent.com/alexey-pelykh/puppeteer-capture/main/README.md) [3](https://raw.githubusercontent.com/alexey-pelykh/puppeteer-capture/main/LICENSE)
- **Linked challenges:** `solves` `fm_nondeterministic_render`: Removes timing variance from capture.; `pairs_with` `ch_headless_chromium_webgl_swiftshader_optin`: Headless WebGL needs software rendering enabled.; `pairs_with` `qr_trailer_thumbnail`: Trailer pipeline.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.7.

### Trailer exported for a store stutters, has duplicated frames, or audio drifts after conversion (`ch_ffmpeg_cfr_conversion_frame_drops`)
- **Symptom:** The uploaded trailer looks jerky or the sound slowly goes out of sync.
- **Fix:** Convert with an explicit constant frame rate (-fps_mode cfr -r 60 or 30) that matches the capture rate when possible, keep audio at 44.1 or 48 kHz, and check output durations. Prefer capturing at the target frame rate so no frames are duplicated or dropped.
- **Concrete settings & micro-insights:**
  - Cause: the default fps_mode auto lets the muxer choose constant or variable frame rate, so conversion to a required store frame rate can duplicate or drop frames.
  - ffmpeg docs: -fps_mode cfr duplicates and drops frames to achieve exactly the requested constant frame rate; vfr passes timestamps through or drops frames to prevent two frames sharing a timestamp; auto chooses between cfr and vfr depending on muxer capabilities and is the default.
  - -frame_drop_threshold default is -1.1 frame units; it controls how far behind frames can be before dropping.
  - -shortest finishes encoding when the shortest output stream ends, which can truncate a trailer if audio is shorter than video.
  - Steam trailer upload accepts up to 1920x1080 at 30/29.97 or 60/59.94 fps, 5,000+ Kbps, H.264 and AAC preferred; audio is filtered down to stereo.
  - Steam trailer processing errors most commonly come from unusual resolution or unsupported audio sample rates; use 44 kHz or 48 kHz.
  - Self-check: ffprobe the output and assert r_frame_rate equals avg_frame_rate (constant), the frame rate is 30 or 60 for Steam, audio sample rate is 44100 or 48000, and audio/video durations differ by less than one frame.
- **Trade-off:** Constant frame rate is predictable for stores but duplicates or drops frames when converting from other rates.
- **Sources:** [1](https://ffmpeg.org/ffmpeg.html) [2](https://partner.steamgames.com/doc/store/trailer)
- **Linked challenges:** `pairs_with` `ch_godot_movie_maker_audio_sync_and_quit`: Source recordings from Godot.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.6.

### Steam store page review rejects capsule images for extra text, scores, awards or sale messages (`ch_steam_capsule_text_rules_rejection`)
- **Symptom:** Steam says my capsule images do not meet the rules and the store page is not approved.
- **Fix:** Remove all text except the title and official subtitle from base capsules. For update or event messaging, upload an Artwork Override lasting at most 14 days, localize its text into at least the languages the game supports, and describe only currently available new content.
- **Concrete settings & micro-insights:**
  - Cause: base capsules include text other than the game title and official subtitle, such as review scores, awards, discounts or calls to action.
  - Steam graphical asset rules (effective Sept 1, 2022): base capsules are limited to game artwork, the game name and any official subtitle; no review scores, award names or logos, discount copy, calls to action, other products, or other miscellaneous text.
  - Artwork Overrides with text must have a length limit of 14 days and localize text into at least the languages the game supports.
  - Override text may describe only a current major update or currently available content; not Wishlist now, Pre-purchase now, or Available Oct 4th.
  - Library capsule must include the logo and no other text; Library Hero must contain artwork only; Library Logo only the logotype and optional logomark.
  - All capsules must contain a readable product logo/name, have accurate dimensions, and be PG-13 appropriate even for Adult Only games.
  - Games not adhering may have limits to visibility and be ineligible for featuring in official Steam sales and events.
  - Self-check: OCR each base capsule and fail if detected text is not part of the game title or subtitle; check override durations are 14 days or less and localized.
- **Trade-off:** Promotional text can raise attention but risks rejection and lost featuring.
- **Sources:** [1](https://partner.steamgames.com/doc/store/assets/rules) [2](https://partner.steamgames.com/doc/store/review_process) [3](https://partner.steamgames.com/doc/store/assets/libraryassets)
- **Linked challenges:** `pairs_with` `ch_steam_capsule_sizes_small_legibility`: Size and legibility requirements.; `pairs_with` `ch_quest_store_asset_vrc`: Similar no-extra-text rules on Quest.; `pairs_with` `ch_steam_ai_content_disclosure`: Marketing assets are covered by AI disclosure.
- **Evidence prior:** primary code or spec, validity 0.95, novelty 0.55.

### Steam capsule upload is rejected for wrong dimensions, or the logo is unreadable in search lists (`ch_steam_capsule_sizes_small_legibility`)
- **Symptom:** Steam will not accept my capsule, or nobody can read my game name in the search results.
- **Fix:** Export header 920x430, small 462x174, main 1232x706 and vertical 748x896 (current 2x templates), library capsule 600x900, library hero 3840x1240 with critical content inside the 860x380 safe area. Make the logo nearly fill the small capsule and preview it at 120x45.
- **Concrete settings & micro-insights:**
  - Cause: capsules exported at the wrong dimensions, or with a small logo, become unreadable when the small capsule is generated down to 120x45.
  - Steam store assets: small capsule upload 462x174 px; 120x45 and 184x69 are generated from it; the logo should be readable at the smallest size and in most cases nearly fill the small capsule.
  - Header capsule 920x430, main capsule 1232x706, vertical capsule 748x896.
  - Steamworks announcement: templates moved to 2x sizes for store small, header, main and vertical capsules and the library header capsule; previous sizes were accepted until November 1 (year not stated in the excerpt read).
  - Library hero is 3840x1240 with a safe area of 860x380 that stays uncropped; library logo must be 1280 px wide and/or 720 px tall on transparent background.
  - Screenshots must be at least 5, at least 1920x1080 and 16:9, and show gameplay.
  - Self-check: read pixel dimensions of every uploaded asset and compare with the required sizes; downscale the small capsule to 120x45 and check logo contrast against its background.
- **Trade-off:** Large logos read well at small sizes but leave less room for key art.
- **Sources:** [1](https://partner.steamgames.com/doc/store/assets/standard) [2](https://partner.steamgames.com/doc/store/assets/libraryassets) [3](https://store.steampowered.com/news/group/4145017/view/4354502761457447460)
- **Linked challenges:** `pairs_with` `ch_steam_capsule_text_rules_rejection`: Content rules for the same assets.; `pairs_with` `pub_storefronts_itch_steam_mobile`: Storefront overview.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.5.

### Roblox home page thumbnail tests give misleading results or a good thumbnail is removed too early (`ch_roblox_thumbnail_personalization_qptr`)
- **Symptom:** I tested new thumbnails, but the numbers look strange and plays did not improve.
- **Fix:** Activate 2 to 5 homepage thumbnails under 3 MB and 1920x1080, keep multiple active instead of picking one winner, test new thumbnails with major updates, and compare qualified play through rate and average playtime per thumbnail after data populates.
- **Concrete settings & micro-insights:**
  - Cause: personalization only runs with 2 or more active thumbnails, so a single thumbnail gets no personalized split.
  - Roblox thumbnails docs: personalization only starts when 2 or more thumbnails are active; activate 2-5 thumbnails.
  - During testing, games using thumbnail personalization had an average increase of +8.5% in qualified play through rate, and some games had +50%.
  - The algorithm first shows each thumbnail to a random set of users, then gives more impressions to the winning thumbnail for each group while still giving others minimal traffic.
  - Qualified play through rate is qualified plays divided by impressions from home page recommendations; qualified plays are users who actively engage for a significant amount of time.
  - Roblox recommends keeping multiple thumbnails active; an example notes a thumbnail that later became second-best would have been missed if removed early.
  - Homepage thumbnails must be under 3 MB and 1920x1080 pixels.
  - Self-check: before judging a test, confirm at least two thumbnails are active and each has enough impressions; compare QPTR rather than raw impressions.
- **Trade-off:** More active thumbnails improve adaptation but split impressions and slow conclusions.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/publishing/thumbnails.md) [2](https://create.roblox.com/docs/production/publishing/thumbnails)
- **Linked challenges:** `pairs_with` `liveops_discovery_config`: Discovery and thumbnail overview.; `pairs_with` `ch_roblox_thumbnail_video_rejection_quota`: Thumbnail content rules.; `requires` `ch_roblox_icon_thumbnail_dimensions`: Correct aspect ratio avoids stretched thumbnails.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.6.

### Roblox video thumbnail is rejected and uses up one of the monthly uploads (`ch_roblox_thumbnail_video_rejection_quota`)
- **Symptom:** My gameplay video was rejected and now I cannot upload another this month.
- **Fix:** Upload authentic gameplay from the player's perspective. Allowed: varied camera angles, minor brightness or contrast changes, highlight sequences of real mechanics, in-game UI text, catalog music, and a logo overlay. Avoid added narration, lyric music, real-life footage, enhanced graphics, and promotional text such as discounts or free items.
- **Concrete settings & micro-insights:**
  - Cause: rejected video thumbnails still count against the monthly upload quota of 3.
  - Roblox thumbnails docs: uploaded video thumbnails are free with a monthly quota of 3 uploads.
  - Videos that do not adhere to the policies are rejected for distribution and count against the monthly quota of 3 video uploads.
  - Not permitted: misrepresented gameplay, artificial visuals beyond what players experience, external content, spoken audio such as voice-overs or music with lyrics, and advertisements or subjective claims.
  - Xbox, PlayStation and VR headsets do not currently support video thumbnails.
  - Up to 10 images or videos can be featured on a detail page.
  - Self-check: before upload, review the video for audio tracks with speech or lyrics and overlay text with promotional claims; warn before spending a quota slot.
- **Trade-off:** Cinematic edits can look better but risk rejection and quota loss.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/publishing/thumbnails.md)
- **Linked challenges:** `pairs_with` `ch_roblox_thumbnail_personalization_qptr`: Homepage thumbnail testing.; `pairs_with` `ch_content_id_claims_game_audio`: Music licensing in promotional videos.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.62.

### Roblox icon or thumbnail looks stretched, blurry, or has key text covered by the player count (`ch_roblox_icon_thumbnail_dimensions`)
- **Symptom:** My thumbnail looks squashed and the title at the bottom is hidden.
- **Fix:** Upload thumbnails at 16:9, ideally 1920x1080, and icons square at least 512x512. Keep essential text and elements away from the bottom of thumbnails, and preview icons at small sizes like 150x150.
- **Concrete settings & micro-insights:**
  - Cause: thumbnails are stretched to 16:9 regardless of upload ratio, and bottom text can be covered by metadata such as player count.
  - Roblox thumbnails docs: displayed thumbnails are stretched to 16:9 regardless of the upload aspect ratio.
  - Avoid placing essential text or elements at the bottom of the thumbnail, as metadata like the player count may cover it.
  - Roblox icons docs: icons should be square and at least 512x512; in some places icons scale down to 150x150, so preview at smaller sizes.
  - Only one icon can be displayed per locale.
  - Self-check: read image dimensions; fail thumbnails whose ratio is not 16:9 and icons that are not square or below 512x512.
- **Trade-off:** Strict sizing is easy to check automatically and prevents silent stretching.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/publishing/thumbnails.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/publishing/experience-icons.md)
- **Linked challenges:** `pairs_with` `ch_roblox_thumbnail_personalization_qptr`: Thumbnail testing.; `pairs_with` `qr_trailer_thumbnail`: Thumbnail pipeline.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.45.

### Steam game cannot be released because a trailer is still converting, or the first trailer shows no gameplay (`ch_steam_trailer_order_and_processing`)
- **Symptom:** Release is blocked because the trailer is processing, or visitors see logos instead of gameplay.
- **Fix:** Upload trailers early, make the first listed trailer primarily gameplay with HUD visible, and categorize trailers. If release is blocked by conversion, wait or cancel the trailer request and resubmit after release; do not delete and resubmit while waiting, which moves it to the back of the queue.
- **Concrete settings & micro-insights:**
  - Cause: a trailer is still converting, or the trailer is missing, and Steam cannot release the game while conversion is pending.
  - Steam trailers docs: a trailer is required as part of the release process.
  - You cannot release your game while a trailer is converting.
  - Processing is a FIFO queue and may take a few hours; deletion and re-submission moves the trailer to the back of the queue.
  - The first two valid trailers are shown before any screenshots; remaining trailers appear after screenshots.
  - Microtrailers are 6-second loops made of six 1-second clips from the first video visible on the store page and cannot be customized.
  - Custom trailer poster must be a frame from the video itself at 1920x1080.
  - Discovery Queue viewers may give less than 10 seconds, possibly without audio.
  - Self-check: before release, confirm no trailer is in converting state and the first trailer is categorized Gameplay.
- **Trade-off:** Uploading early avoids release blocks but trailers may need updating as the game changes.
- **Sources:** [1](https://partner.steamgames.com/doc/store/trailer)
- **Linked challenges:** `requires` `ch_ffmpeg_cfr_conversion_frame_drops`: Trailer encoding must meet format requirements.; `pairs_with` `qr_trailer_thumbnail`: Trailer pipeline.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.58.

### itch.io game page is reachable by link but never appears in browse, search or recommendations (`ch_itch_page_discovery_quality_rules`)
- **Symptom:** My itch.io page works, but it never shows up when people browse.
- **Fix:** Provide a cover image (315:250 ratio, 630x500 preferred) and 3 to 5 screenshots, tag accurately including generative AI use, avoid publishing before ready, do not recreate pages for a boost, avoid constant or frequent sales, and do not upload only keys or links to other stores.
- **Concrete settings & micro-insights:**
  - Cause: a quality guideline failure removes the page from the discovery index while the direct URL still works.
  - itch.io quality guidelines: failing to adhere may remove a page from the discovery index; it remains accessible by direct URL or profile.
  - itch.io getting started: cover images should respect a 315:250 aspect ratio; 315x250 is a minimum, 630x500 is better; screenshots can be any size, 3 to 5 recommended.
  - Guidelines include: do not re-create a page with the same content to give it a boost; a project should not be constantly on sale; avoid creating sales too frequently.
  - Adult content must be labeled; ignoring classification can remove all of a creator's pages from discovery or disable payments.
  - Self-check: before publishing, verify a cover exists with 315:250 ratio, at least 3 screenshots exist, and tags are relevant.
- **Trade-off:** Discovery rules limit promotion tricks but reward complete, accurate pages.
- **Sources:** [1](https://itch.io/docs/creators/quality-guidelines) [2](https://itch.io/docs/creators/getting-started)
- **Linked challenges:** `pairs_with` `pub_storefronts_itch_steam_mobile`: Storefront overview.; `pairs_with` `ch_itch_asset_license_extra_restrictions`: itch asset licensing.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.55.

### Steam release is delayed because the store page was submitted late, the build was submitted before the store page, or the Coming Soon period is too short (`ch_steam_release_timeline_gates`)
- **Symptom:** I finished the game but cannot release it on Steam yet.
- **Fix:** Plan backwards: pay the app fee, submit the store page at least 7 business days before it should go live, post it as Coming Soon after approval and keep it up at least 2 weeks, submit the build for review after the store page, then press Release App yourself.
- **Concrete settings & micro-insights:**
  - Cause: release steps are ordered and time-gated: store page review comes before build review, reviews take time, and Coming Soon must run for at least two weeks.
  - Steam release process: submit the store page for review before the build can be submitted for review.
  - Store presence review typically takes 3-5 business days; submit at least 7 days before you want it live to account for changes.
  - New products must have a Coming Soon page up for at least two weeks before releasing.
  - Approved titles do not release themselves; the developer presses Release App, then Publish Now and Release Now.
  - Publishing a Coming Soon page or releasing requires Publish app changes to Steam and Manage pricing and discounts permissions.
  - Steam Direct fee is $100 USD per app, not refundable, recoupable after at least $1,000.00 Adjusted Gross Revenue; it cannot be paid with Steam wallet funds, and only the payer can activate the app credit.
  - Self-check: compute the earliest release date as max(coming soon post date + 14 days, review completion) and warn if the planned date is earlier.
- **Trade-off:** Early store pages gather wishlists but require art direction stable enough not to confuse early wishlisters.
- **Sources:** [1](https://partner.steamgames.com/doc/store/releasing) [2](https://partner.steamgames.com/doc/store/coming_soon) [3](https://partner.steamgames.com/doc/gettingstarted/appfee) [4](https://partner.steamgames.com/doc/store/review_process)
- **Linked challenges:** `pairs_with` `ch_steam_build_review_launch_failures`: Build review failures.; `requires` `ch_steam_trailer_order_and_processing`: Trailer must finish converting before release.; `pairs_with` `pub_storefronts_itch_steam_mobile`: Storefront overview.
- **Evidence prior:** primary code or spec, validity 0.95, novelty 0.55.

### Steam discount or price change is rejected or cannot be scheduled because of cooldown or duration rules (`ch_steam_discount_cooldown_conflicts`)
- **Symptom:** Steam will not let me set this sale or change my price.
- **Fix:** Check the cooldown table before scheduling: price increases, releases, launch discounts and standard discounts trigger a 30-day cooldown; price decreases and seasonal sales do not. Keep discounts between 10% and 95%, launch discounts at most 40% and 7 to 14 days, and standard discounts 1 to 14 days.
- **Concrete settings & micro-insights:**
  - Cause: discount rules enforce 30-day cooldowns and launch discount limits, so a planned discount can be refused when it overlaps a recent one.
  - Steam discounting docs: discounts cannot be below 10% or above 95%; launch discounts cannot exceed 40%.
  - Discounts cannot run shorter than 1 day or longer than 14 days; launch discounts cannot run shorter than 7 days or longer than 14 days.
  - Any discount of 20% or greater can automatically trigger wishlist notifications.
  - Price increases trigger a 30-day cooldown and are not possible within 30 days of product release; price decreases do not trigger a cooldown.
  - Seasonal sales are exempt from cooldowns created by other discounts.
  - Base price cannot be changed during an active discount or while a discount is scheduled.
  - Self-check: given planned discounts and price changes, compute cooldown windows and flag overlaps before submitting.
- **Trade-off:** Frequent discounts can boost visibility but cooldown rules constrain timing.
- **Sources:** [1](https://partner.steamgames.com/doc/marketing/discounts)
- **Linked challenges:** `pairs_with` `ch_steam_release_timeline_gates`: Launch discount is set near release date.; `pairs_with` `qr_liveops_update`: LiveOps planning.
- **Evidence prior:** primary code or spec, validity 0.95, novelty 0.6.

### Launch sales forecast from wishlists is far off, leading to wrong expectations (`ch_steam_wishlist_launch_forecast_variance`)
- **Symptom:** I expected a certain number of sales from my wishlists and got far fewer.
- **Fix:** Estimate with a range: report low, median and high scenarios, note price and genre effects, and compare against the game's own wishlist notification data after launch.
- **Concrete settings & micro-insights:**
  - Cause: wishlist-to-sales ratios differ widely by game, price and study, so one multiplier gives a misleading forecast.
  - GameDiscoverCo (Simon Carless, 2025): median wishlist balance to Week 1 sales was 0.17x for games launching with more than 10k wishlists, ranging as low as 10% of that and as high as 10x; for games over 25k wishlists the median was 0.15x, dropping to 0.10x for games priced above $10.
  - How To Market A Game benchmarks citing Simon Carless (study date June 2020): median first-week wishlist conversion 15% under 4,999 wishlists, 20% for 5,000-39,999, 23% for 40,000-99,999, 25% for 100,000+.
  - Game Developer wishlist survey of 14 regular or Early Access launches: average 10.5%, median about 6.9% first-week conversion of wishlists; Early Access to full launch conversions averaged and had median 2.4%; median 0.36 sales per wishlist including organic sales.
  - How To Market A Game launch wishlist benchmarks (updated June 2026): 5000 bronze, 8000 silver, 50,000 gold, 90,000 diamond tier values.
  - Self-check: when the bot forecasts launch sales, output a range with sources and dates, and label estimates as uncertain.
- **Trade-off:** Forecasts help planning but single multipliers mislead.
- **Sources:** [1](https://newsletter.gamediscover.co/p/the-state-of-steam-wishlist-conversions) [2](https://howtomarketagame.com/benchmarks/) [3](https://www.gamedeveloper.com/business/how-many-wishlists-should-you-have-when-launching-on-steam-)
- **Linked challenges:** `pairs_with` `ch_steam_release_timeline_gates`: Coming soon pages collect wishlists.; `pairs_with` `ch_steam_discount_cooldown_conflicts`: Wishlist notifications from discounts.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.5.

### iOS game is rejected under Guideline 2.1 because the reviewer cannot log in or content is incomplete (`ch_ios_review_demo_account_and_backend`)
- **Symptom:** Apple rejected my game saying the reviewer could not access it or it was incomplete.
- **Fix:** Before submitting, remove placeholders, test on device, provide an active demo account or an approved built-in demo mode, keep backend services on during review, and make sure in-app purchases are complete and visible or explain missing ones in review notes.
- **Concrete settings & micro-insights:**
  - Cause: review cannot reach account features when no working demo account is provided or the backend is unavailable.
  - App Review Guideline 2.1(a): submissions should be final versions with all necessary metadata and fully functional URLs; include demo account info and turn on the back-end service if the app includes a login.
  - If a demo account cannot be provided due to legal or security obligations, a built-in demo mode may be included in lieu of a demo account with prior approval by Apple.
  - 2.1(b): in-app purchases must be complete, up-to-date, visible and functional; explain in review notes if configured items cannot be found.
  - 2.2: demos, betas and trial versions do not belong on the App Store; use TestFlight.
  - Self-check: run a review preflight that logs in with the demo credentials against the production backend and opens every in-app purchase screen.
- **Trade-off:** Demo accounts need maintenance so they keep working during review.
- **Sources:** [1](https://developer.apple.com/app-store/review/guidelines/)
- **Linked challenges:** `pairs_with` `ch_ios_review_preflight`: Existing iOS preflight node.; `fails_via` `fm_mobile_review_rejection`: Review rejection failure mode.
- **Evidence prior:** primary code or spec, validity 0.95, novelty 0.45.

### iOS game built as a web wrapper is rejected under Guideline 4.2 Minimum Functionality (`ch_ios_minimum_functionality_web_wrapper`)
- **Symptom:** Apple rejected my game because it is just a website in an app.
- **Fix:** Ship the game as a native or bundled experience with app-like features rather than loading a remote website in a web view; if offering HTML5 mini games, comply with 4.7 requirements such as an index of offered software and age restrictions.
- **Concrete settings & micro-insights:**
  - Cause: the app mainly repackages a website and does not add enough app functionality.
  - App Review Guideline 4.2: an app should include features, content, and UI that elevate it beyond a repackaged website; if not particularly useful, unique, or app-like, it does not belong on the App Store.
  - 4.2.3(ii): if the app needs to download additional resources on initial launch, disclose the download size and prompt users first.
  - 4.7 allows HTML5 and JavaScript mini apps and mini games, streaming games, chatbots and plug-ins, with extra rules in 4.7.1 through 4.7.5.
  - 4.7.4: provide an index of software and metadata with universal links to all software offered in the app.
  - Apple Developer Forums threads on 4.2 returned a browser verification page, so practitioner details were not read.
  - Self-check: flag iOS builds whose main content is a remote URL loaded in a web view with no bundled gameplay or native features.
- **Trade-off:** Web wrappers are quick to ship but risk rejection; bundled builds take more packaging work.
- **Sources:** [1](https://developer.apple.com/app-store/review/guidelines/)
- **Linked challenges:** `pairs_with` `ch_ios_review_preflight`: Existing iOS preflight node.; `fails_via` `fm_mobile_review_rejection`: Review rejection failure mode.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.5.

### After updating a game to target Android 16 (API 36) for Google Play, back button, layout or large-screen behavior breaks (`ch_android16_target36_behavior_changes`)
- **Symptom:** After the update, the back button quits the game, buttons hide under the status bar, or the game rotates on a tablet.
- **Fix:** Migrate back handling to predictive back APIs or temporarily set android:enableOnBackInvokedCallback to false. Apply window insets for edge-to-edge. Check the manifest appCategory: games are excepted from the large-screen orientation change, and a temporary resizability opt-out exists but will not apply when targeting API 37.
- **Concrete settings & micro-insights:**
  - Cause: targeting API 36 turns on Android 16 behavior changes, including predictive back by default and disabled edge-to-edge opt-out.
  - Android 16 behavior changes: for apps targeting API 36 on Android 16+, predictive back animations are enabled by default, and onBackPressed is not called and KEYCODE_BACK is not dispatched anymore.
  - windowOptOutEdgeToEdgeEnforcement is deprecated and disabled for apps targeting API 36 on Android 16 devices.
  - For apps targeting API 36, orientation, resizability and aspect ratio restrictions are ignored on displays with smallest width >= 600dp; exceptions include games based on the android:appCategory flag.
  - The temporary opt-out PROPERTY_COMPAT_ALLOW_RESTRICTED_RESIZABILITY will not apply when targeting API level 37.
  - Self-check: build the release bundle, read targetSdkVersion from the merged manifest, and if it is 36 or higher run tests for back navigation, insets overlap on HUD buttons, and rotation on a sw600dp emulator.
- **Trade-off:** Targeting the required API keeps the game publishable but activates behavior changes that need testing.
- **Sources:** [1](https://developer.android.com/about/versions/16/behavior-changes-16) [2](https://developer.android.com/google/play/requirements/target-sdk)
- **Linked challenges:** `requires` `ch_play_target_api_billing_deadlines`: Target API deadlines drive the upgrade.; `pairs_with` `ch_android_predictive_back_handling`: Predictive back handling.; `pairs_with` `ch_mobile_cutout_safe_area`: Insets and safe areas.
- **Evidence prior:** primary code or spec, validity 0.95, novelty 0.66.

### Google Play rejects an upload because the engine exported a lower target API than required (`ch_engine_target_sdk_mismatch_google_play`)
- **Symptom:** Google Play says my app targets an old API level even though I updated the engine.
- **Fix:** Check the merged manifest targetSdkVersion of the uploaded bundle. In Godot, use a version whose Android template targets the required API or set the export target SDK; in Unity set Target API Level in Player Settings and keep Compile API Level equal or higher.
- **Concrete settings & micro-insights:**
  - Cause: the engine export target API is lower than the level Google Play requires, or the compile API is set lower than the target API.
  - Godot master platform/android/java/app/config.gradle: compileSdk 36, minSdk 24, targetSdk 36 (master branch at read time; released versions may differ).
  - Unity 6 docs: Target API Level and Compile API Level are independent; Compile API Level defaults to Automatic (Highest Installed).
  - Unity: changing Target API Level does not require installing the corresponding SDK platform; a manually set Compile API Level lower than Target API Level triggers a warning and can cause the build to fail.
  - Google Play: starting August 31, 2026, new apps and updates must target Android 16 (API 36) or higher, with an extension available to November 1, 2026.
  - Android game export guide: Google Play requires 64-bit architectures; if armeabi-v7a is selected, arm64-v8a must also be selected.
  - Self-check: after export, run a manifest dump on the AAB/APK and fail if targetSdkVersion is below the current Play requirement.
- **Trade-off:** Upgrading engine versions to meet target API can introduce regressions.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot/master/platform/android/java/app/config.gradle) [2](https://docs.unity3d.com/Manual/android-setup-target-api.html) [3](https://developer.android.com/google/play/requirements/target-sdk) [4](https://developer.android.com/games/engines/godot/godot-export)
- **Linked challenges:** `pairs_with` `ch_play_target_api_billing_deadlines`: Existing deadline node.; `pairs_with` `ch_android_16kb_page_size`: Other Play upload requirements.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.6.

### Roblox experience notifications are not delivered to players who opted in (`ch_roblox_experience_notifications_delivery`)
- **Symptom:** I sent an update notification but players say they never got it.
- **Fix:** Check eligibility (at least 100 visits, not under moderation), confirm the recipient opted in, respect one notification per day per user from a given experience, and read delivery feedback. Keep notifications personalized and actionable.
- **Concrete settings & micro-insights:**
  - Cause: eligibility, opt-in, throttles of one per user per day per experience, moderation and mention rules can drop a notification without an obvious error.
  - Roblox notifications eligibility: minimum 100 visits since launch; the game must not be under moderation.
  - Each user can receive one notification per day from a given experience, and the sender receives feedback when a user's throttle limit is reached.
  - Non-delivery cases include not opted in, per-experience throttle reached, aggregate daily throttle reached, invalid parameters, and moderated notification strings.
  - For notifications with user mentions, non-delivery occurs if the receiver and mentioned user are not friends, or the mentioned user disabled friend activity updates.
  - Games must not require users to turn on notifications to participate or advance.
  - Self-check: log send responses and count throttled or undelivered results; do not report a notification campaign as delivered based only on request success.
- **Trade-off:** More notifications can re-engage players but throttles and spam prevention limit reach.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/promotion/experience-notifications.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/includes/experience-notifications/eligibility.md) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/includes/experience-notifications/delivery-system.md) [4](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/includes/experience-notifications/guidelines.md)
- **Linked challenges:** `pairs_with` `ch_roblox_events_trending_requirements`: Event start notifications.; `pairs_with` `qr_liveops_update`: LiveOps updates.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.62.

### A Roblox event does not appear in Trending Events or sends players to the wrong place (`ch_roblox_events_trending_requirements`)
- **Symptom:** My event is not showing in charts, or players joining the event spawn in the wrong map.
- **Fix:** Make the event public, schedule it so it is active within 7 days, and promote RSVPs. Check the event place setting if players should spawn in the start place. Use a unique event thumbnail.
- **Concrete settings & micro-insights:**
  - Cause: Trending Events eligibility needs an active public event started within the last 7 days and at least 1,000 RSVPs.
  - Roblox events docs: at most 10 ongoing or upcoming events can be published.
  - Trending Events in Experiences requires an active event started within the last 7 days, a minimum of 1,000 RSVPs, and visibility to all players.
  - If the event place is not the start place, anyone joining through event-specific surfaces spawns in the event place.
  - Private events are not visible to players without access and do not appear on the detail page.
  - Self-check: before promoting, verify the event is public, the event place id is intended, and the thumbnail passed moderation.
- **Trade-off:** Event places can showcase new content but surprise players expecting the normal start.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/promotion/experience-events.md)
- **Linked challenges:** `pairs_with` `ch_roblox_experience_notifications_delivery`: Notifications to opted-in players.; `pairs_with` `ch_roblox_configs_staged_rollout`: Timed content release.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.6.

### A Roblox experiment cannot be changed after scheduling, or results are inconclusive (`ch_roblox_experiments_configuration_locked`)
- **Symptom:** I set up an A/B test wrong and cannot fix it, or the results say nothing.
- **Fix:** Review duration (14 to 60 days), rollout, variants and split before scheduling. Prefer simple 50/50 tests with large rollouts and check the minimum detectable effect.
- **Concrete settings & micro-insights:**
  - Cause: experiment configuration is locked after scheduling, so later edits are rejected and only rescheduling is possible.
  - Roblox experiments docs: experiments run for between 14 and 60 days.
  - After scheduling, configuration such as duration, rollout percentage and variants cannot be changed, but it can be rescheduled.
  - In-game experiments allow up to two variants and one control; matchmaking experiments allow up to three variants and only one matchmaking experiment at a time.
  - Example: 40% rollout with a 50/50 split means about 20% of users receive the control and 20% the variant within the experiment.
  - Self-check: before scheduling, print the configuration summary for confirmation and estimate sample size against the minimum detectable effect.
- **Trade-off:** Longer experiments detect smaller effects but delay decisions.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/experiments.md)
- **Linked challenges:** `pairs_with` `ch_roblox_configs_staged_rollout`: Experiments vary config values.; `pairs_with` `ch_roblox_thumbnail_personalization_qptr`: Thumbnail testing.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.58.

### Wave 6 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Roblox rollback: restoring a version does not publish it; publish and restart servers. Restart delay can be 1 to 60 minutes; invites, teleports and profile joins can still reach old servers during the delay.
- Open Cloud place publishing saves an unpublished version unless published is true; poll the operation until done and check isPublished.
- Steam: the default branch cannot be set live automatically; released games need authorization for default-branch changes.
- Godot Movie Maker: mix rate must be divisible by recorded FPS; do not stop with F8 or Ctrl+C.
- Unity Recorder: no capture in -batchmode; no FMOD/Wwise audio; mono/stereo only.
- Steam capsules: only artwork, title and subtitle on base capsules; overrides with text limited to 14 days and localized.
- Roblox thumbnail personalization needs 2 or more active thumbnails; rejected video thumbnails count against 3 uploads per month.
- Steam: store page review before build review; Coming Soon at least two weeks; cannot release while a trailer converts.
- Android 16 target: predictive back on by default; edge-to-edge opt-out disabled; games excepted from large-screen orientation change.

### Wave 7 challenge nodes (7)

Merged from the Wave 7 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Player cannot buy a consumable pack again, or a paid item never arrives after the purchase seemed to fail (`fm_consumable_purchase_not_consumed_blocks_rebuy`)
- **Symptom:** I bought the coin pack but can't buy it again, or it says I already own it and I never got the coins.
- **Failure class:** persistence_data_loss
- **Root cause:** Store purchases remain in an owned or unacknowledged state until the game finishes them, so an interrupted finish leaves the item undelivered or blocks the next purchase.
- **Fix:** On billing connection and startup, query existing purchases and process any PURCHASED ones not yet acknowledged or consumed. When a purchase returns ITEM_ALREADY_OWNED, query purchases and deliver the owned one instead of showing an error. Grant first, then consume consumables; if consumption fails, record the token and retry on the next connection.
- **Signals:** ITEM_ALREADY_OWNED; BillingResponseCode.ITEM_ALREADY_OWNED
  - Variant (android): queryPurchasesAsync on connection; on ITEM_ALREADY_OWNED recover unacknowledged purchases; consumeAsync consumables after granting and retry failed consumptions.
- **Self-check (runtime):** With license testers, buy a consumable, kill the app before consumption, relaunch and check the item is delivered and the product can be bought again. Force a consume failure and check the retry clears it on next connection. Buy the same consumable twice in a row. Pass when: Interrupted purchases are delivered on relaunch, consumables can be repurchased, and no ITEM_ALREADY_OWNED error reaches the player.
- **Concrete settings & micro-insights:**
  - Practitioner billing guide: without consuming a consumable, the user cannot repurchase it and attempting to do so returns ITEM_ALREADY_OWNED; consuming implicitly acknowledges.
  - Same guide: ITEM_ALREADY_OWNED happens when the app crashed after receiving the purchase but before acknowledging, a network error prevented acknowledgement, or an acknowledgement error was not retried.
  - Same guide: on ITEM_ALREADY_OWNED, query existing purchases and process unacknowledged PURCHASED ones; also process them on startup when the billing client connects.
  - Same guide: if consume fails, the user has the content but cannot buy again, and the purchase may be refunded after three days if not acknowledged; keep pending consumption tokens and retry.
  - Android docs: consumable one-time products need a consumption request before they can be bought again.
- **Trade-off:** Automatic recovery can re-deliver a purchase, so grants must be idempotent by purchase token.
- **Sources:** [1](https://www.revenuecat.com/blog/engineering/google-play-edge-cases) [2](https://developer.android.com/google/play/billing/billing_onetime)
- **Linked challenges:** `same_root_cause` `ch_play_purchase_acknowledge_refund`: Same acknowledgement lifecycle; this node covers the blocked repurchase and recovery path.; `pairs_with` `ch_storekit_unfinished_transactions_restore`: Unfinished transactions on another store.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.55.

### Player buys several units of a pack in one purchase but receives only one (`fm_multiquantity_purchase_granted_as_one`)
- **Symptom:** I bought five packs at once but only got one.
- **Failure class:** persistence_data_loss
- **Root cause:** A single purchase record can represent several units, so granting a fixed one unit per purchase loses the rest.
- **Fix:** When granting a consumable, multiply by the purchase quantity reported by the store. Record the purchase token with the granted quantity so a repeated delivery does not grant again.
- **Signals:** purchase.quantity; received fewer items than purchased
  - Variant (android): Grant purchase.quantity units for consumables and key the grant by purchase token.
- **Self-check (runtime):** Simulate or test-purchase a consumable with quantity 3 and compare the granted amount with 3 times the unit amount; replay the same purchase token and confirm no extra grant. Pass when: Granted amount equals unit amount times quantity, and replays grant nothing more.
- **Concrete settings & micro-insights:**
  - Practitioner billing guide: a user can buy multiple units of a consumable in one transaction; the quantity is available on the purchase object, and ignoring it grants fewer items than paid for.
  - Same guide: multi-quantity must be enabled on the product in the store console.
- **Trade-off:** Supporting multi-quantity adds a field to grant logic and receipts, but avoids under-delivery.
- **Sources:** [1](https://www.revenuecat.com/blog/engineering/google-play-edge-cases)
- **Linked challenges:** `same_root_cause` `fm_consumable_purchase_not_consumed_blocks_rebuy`: Same consumable delivery flow.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.6.

### Steam purchase is granted before payment is finalized, or refunded and charged-back purchases keep their items (`fm_store_purchase_granted_before_finalized_or_reversed`)
- **Symptom:** Someone got items without paying, or kept items after a refund.
- **Failure class:** persistence_data_loss
- **Root cause:** Payment finality and later reversals are decided by the store, so grants must follow confirmed finalization and be reversible when settlement changes.
- **Fix:** Use a unique order ID per purchase. Finalize on the server after authorization, and grant only when finalization succeeds. Store granted order IDs so repeated callbacks do not grant twice. Call the settlement report regularly, at least daily, and remove items tied to refunded, charged-back or fraud-reversed transactions where possible.
- **Signals:** FinalizeTxn error; Refunded; Chargedback; RefundedSuspectedFraud
  - Variant (steam): Grant only after successful FinalizeTxn, dedupe by order ID, poll GetReport at least daily, claw back reversed transactions.
- **Self-check (runtime):** In the Steam sandbox, run a purchase and assert no grant happens before FinalizeTxn succeeds; replay the authorization callback and assert one grant; feed a report entry with a reversed status and assert the clawback runs. Pass when: Grants happen once per finalized order ID, and reversed orders trigger clawback.
- **Concrete settings & micro-insights:**
  - Steamworks docs: the order ID is a unique 64-bit number assigned by the game and is the key to the transaction.
  - Steamworks docs: a successful FinalizeTxn response means the purchase was accepted and the items should be granted; an error means it did not complete.
  - Steamworks docs: the purchasing server must regularly call GetReport for settlement changes, at least once daily, and may call it as often as every minute.
  - Steamworks docs: when a transaction enters a reversed state such as Refunded, PartialRefund, Chargedback or fraud refunds, the backend should attempt to claw back the associated items.
- **Trade-off:** Clawbacks can upset players who spent the items, but leaving reversed purchases granted invites refund abuse.
- **Sources:** [1](https://partner.steamgames.com/doc/features/microtransactions/implementation)
- **Linked challenges:** `same_root_cause` `ch_idempotency_key_retry_grants`: Order ID acts as the idempotency key.; `pairs_with` `ch_play_purchase_acknowledge_refund`: Mobile store acknowledgement.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.6.

### Browser game update is deployed, but returning players keep seeing the old version (`fm_web_cached_shell_serves_old_build`)
- **Symptom:** I uploaded the fix, but players say they still see the old game or a broken screen.
- **Failure class:** build_publish_toolchain
- **Root cause:** Offline caches and service workers sit between the server and the player, so a correct deploy does not change what a returning player runs until the worker script itself changes, old clients release it, and cached entry files are refreshed.
- **Fix:** Treat the four update states separately: make sure the browser fetches a changed service worker (serve it with no-cache and change its bytes or its precache revision), expect a new worker to wait until every old tab or installed window closes, serve navigation HTML network-first and hashed assets cache-first, and migrate saved local data. Do not force skipWaiting plus clients.claim on games with code-split bundles or local databases; instead detect the waiting worker and reload when it is safe.
- **Signals:** registration.waiting; Failed to fetch dynamically imported module; VersionError
- **Self-check (runtime):** After deploy, fetch the live entry HTML and the version marker it references and compare with the built version. In a headless browser, load the game once, deploy the new build to the same local server, reload, and read the running version marker; also open a second tab to reproduce the waiting state. Pass when: A returning session runs the new version marker, or shows the update prompt and runs it after reload.
- **Concrete settings & micro-insights:**
  - Practitioner article: 'the service worker didn't update' covers four states: no newer script fetched, new worker waiting behind an open page, active worker serving a stale cache, and updated code with incompatible stored data.
  - Same article: if the app files change but sw.js stays byte-identical, for example when the precache list lives outside sw.js, the browser has no reason to install anything.
  - Same article: serve sw.js with Cache-Control: no-cache and make sure a CDN is not holding the old file.
  - Same article: refreshing a single tab usually does not activate a waiting worker, because the old page stays alive during reload; the new worker takes over only once every controlled tab is closed.
  - Same article: skipWaiting plus clients.claim leaves open tabs running old JavaScript while the new worker handles requests; an old tab can lazy-load a hashed chunk that no longer exists, and an IndexedDB version upgrade can be blocked by the old tab.
  - Recommended pattern: versioned precache names, network-first for navigations, cache-first for hashed assets, and skipWaiting only when the user accepts an update and the page reloads right after.
- **Trade-off:** Forcing activation updates faster but can mix versions in one tab; waiting is safer but leaves long-lived tabs on the old build until they close.
- **Sources:** [1](https://dev.to/deanliu/four-ways-a-service-worker-update-fails-and-why-skipwaiting-isnt-the-fix-5aa0)
- **Linked challenges:** `same_root_cause` `ch_steam_default_branch_not_set_live`: Both leave players on an older build after a successful upload.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.7.

### Roblox game is published, but images, sounds or models that scripts load by ID do not appear for players because they are still drafts (`fm_roblox_script_loaded_asset_draft_unpublished`)
- **Symptom:** The new pictures or sounds show up when I test in Studio, but players see nothing there.
- **Failure class:** build_publish_toolchain
- **Root cause:** Publishing a place publishes the draft assets it references directly, but references that exist only as IDs inside scripts are invisible to that step, so those assets stay drafts and fail for players.
- **Fix:** Before publishing, open Asset Manager and manually publish every draft asset that scripts load by ID, such as assets loaded with InsertService:LoadAsset or IDs assigned to Decal.Texture or Sound.SoundId. If an asset was still under moderation review at publish time, publish the game or the asset again after review completes, because reviewed assets are not published automatically later.
- **Signals:** Draft; asset failed to load
- **Self-check (static):** Scan scripts for asset ID strings and LoadAsset calls, list the referenced asset IDs, and compare them with asset status in Asset Manager or the Assets API; flag any referenced asset whose latest version is a draft or under review before publishing. Pass when: Every asset ID referenced by scripts is published.
- **Concrete settings & micro-insights:**
  - Roblox draft status docs (beta): a Draft version loads only in Studio for the creator and Team Create collaborators and does not load for players, including in the creator's own published experiences.
  - Same docs: when a place is published, Studio automatically publishes most draft assets the place uses, but not assets a script loads by ID at runtime, such as with InsertService:LoadAsset(), or IDs a script assigns to a property like Decal.Texture or Sound.SoundId.
  - Same docs: assets still under moderation review are not published automatically later, so publish the game or the assets again after review completes.
  - Same docs: publishing a draft is irreversible, and exposing a draft by sharing it publishes its latest version.
- **Trade-off:** Drafts keep unfinished assets away from players, but script-loaded assets need an explicit publish step that is easy to miss.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/assets/draft-status.md)
- **Linked challenges:** `same_root_cause` `ch_roblox_drafts_not_committed_before_publish`: Both leave changes visible in Studio but absent for players.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### App Store upload is rejected because the build uses a privacy-sensitive API without a usage description (`fm_ios_missing_privacy_purpose_string`)
- **Symptom:** The upload to the app store was rejected by email, saying a purpose string is missing.
- **Failure class:** build_publish_toolchain
- **Root cause:** Store upload validation scans the binary for privacy-sensitive API use, including use introduced by SDKs, and rejects it when the matching purpose string is absent or empty.
- **Fix:** Find the key named in the rejection, and add it to Info.plist with a sentence explaining what the game does with that data. If an SDK pulls in the API and the game does not use it, add an honest description or remove that SDK feature. Check the built Info.plist before upload.
- **Signals:** ITMS-90683; Missing purpose string in Info.plist; NSCameraUsageDescription
- **Self-check (build):** After building for iOS, list privacy-sensitive symbols linked in the binary and SDK frameworks, then read the built Info.plist and fail if any required NS...UsageDescription key is missing or empty. Pass when: Every privacy-sensitive API found in the build has a non-empty purpose string.
- **Concrete settings & micro-insights:**
  - Rejection guide: ITMS-90683 means the binary uses a privacy-sensitive API such as camera, location, photos or contacts, but Info.plist has no usage description explaining why.
  - Same guide: the key may be missing, or it may exist but be empty.
  - Same guide: if an SDK pulls in the API and the game does not use it, still add an honest description or remove the SDK feature.
  - Related upload errors listed by the same guide: ITMS-91053 missing API declaration, ITMS-91061 missing privacy manifest for a third-party SDK, ITMS-91056 invalid privacy manifest.
- **Trade-off:** Adding descriptions for SDK-triggered APIs passes upload checks but shows players a permission prompt that must be worded honestly.
- **Sources:** [1](https://ptkd.com/app-store/errors/itms-90683)
- **Linked challenges:** `pairs_with` `ch_privacy_manifest_invalid_values`: Both are iOS upload-time privacy checks.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.55.

### Google Play rejects an update because it is signed with a different upload key than the one registered (`fm_android_upload_signing_key_mismatch`)
- **Symptom:** The store will not accept my update and says it was signed with the wrong key.
- **Failure class:** build_publish_toolchain
- **Root cause:** The store identifies the uploader by the certificate that signed the upload; a build signed with a debug key, a regenerated keystore or another machine's key fails that identity check.
- **Fix:** Sign release builds with the registered upload key. Compare the SHA1 fingerprint of the keystore used by the build with the upload certificate shown under App integrity / App signing in Play Console. If the upload key was lost or compromised, request an upload key reset in Play Console rather than creating a new app.
- **Signals:** signed with the wrong key; Your Android App Bundle is signed with the wrong key
- **Self-check (build):** Before upload, print the signing certificate fingerprint of the release artifact and compare it with the recorded upload certificate fingerprint for the app; fail if they differ or if the artifact is debug-signed. Pass when: The release artifact's certificate fingerprint matches the registered upload certificate.
- **Concrete settings & micro-insights:**
  - Android signing docs: with app bundles, the bundle is signed with an upload key before upload, and Play App Signing signs the distributed APKs with the app signing key.
  - Same docs: Google uses the upload certificate to verify identity; a separate upload key allows requesting an upload key reset if the key is lost or compromised.
  - Same docs: for apps not opted in to Play App Signing, losing the app signing key loses the ability to update the app.
  - Same docs: to use the same signing key across multiple stores, supply your own signing key when configuring Play App Signing instead of letting Google generate one.
  - Search excerpt only (lead, not confirmed): a Unity Build Automation support article advises comparing the SHA1 fingerprint with the one expected under App Integrity > App Signing.
- **Trade-off:** Play App Signing protects the signing key and allows upload key resets, but the upload key must still be stored safely by the creator.
- **Sources:** [1](https://developer.android.com/studio/publish/app-signing)
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.55.

### Wave 7 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Google Play consumables cannot be rebought until consumed; ITEM_ALREADY_OWNED should trigger recovery of owned purchases.
- Steam items are granted only after FinalizeTxn succeeds; poll GetReport at least daily for reversals.
- After publishing, probe the version players receive; a deployed web build can be hidden by a cached service worker, and Roblox draft assets stay unpublished when the place is published.

### Wave 8 challenge nodes (4)

Merged from the Wave 8 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A paid item is given twice after restarting the app, or a purchase stays pending and is refunded (`fm_store_pending_purchase_redelivered_grants_twice`)
- **Symptom:** I bought something, the app closed, and later I got it twice; or I paid and the item never arrived and the money came back.
- **Failure class:** persistence_data_loss
- **Root cause:** Stores deliver a purchase again until it is confirmed, and may report it as pending after confirmation, so granting must be keyed by transaction id and recorded durably.
- **Fix:** Grant each purchase once per store transaction id, saving the id with the grant before confirming the purchase. On startup fetch purchases, handle pending orders that were not granted, and treat already confirmed non-consumables as owned. If confirmation fails because the store already finished the transaction, treat it as complete.
- **Signals:** OnPurchasePending is fired more than once for the same order; DuplicateTransaction; pending event received after the purchase has already been confirmed
  - Variant (unity, Unity IAP 5.x and later; DuplicateTransaction on Apple from 5.4.2): Subscribe to OnPurchasePending and OnPurchasesFetched, call FetchPurchases() after connecting at startup, grant idempotently by transaction id, then ConfirmPurchase; keep the PendingOrder to retry confirmations, since OnPurchaseConfirmed delivers a FailedOrder.
- **Self-check (runtime):** In a store test environment, buy a consumable, kill the app during the pending handler before confirmation, relaunch, and count grants; relaunch again after confirmation and count grants. Replay the same transaction id twice. Pass when: Each transaction id grants exactly once across crashes and relaunches, and pending orders are confirmed after the grant is saved.
- **Concrete settings & micro-insights:**
  - Unity IAP purchases docs: if the app crashes during the OnPurchasePending handler, it is invoked again the next time Unity IAP initializes; implement your own de-duplication logic.
  - Same docs: if purchases are not confirmed, the store sends them back, and some stores may refund automatically; consumables already fulfilled are not returned by the store.
  - Same docs: DuplicateTransaction means the store already finished the transaction, reported for Apple platforms as of Unity IAP 5.4.2; don't retry, treat the purchase as complete.
  - Unity support article (Unity IAP 5.x and later): relying only on OnPurchasePending can deliver duplicate transactions for the same order during app initialization, even after confirmation, because store backend timing can briefly report purchases as pending; use FetchPurchases at startup and handle OnPurchasesFetched.
- **Trade-off:** Keeping granted transaction ids needs storage and trimming rules; trimming too early allows a late redelivery to grant again.
- **Sources:** [1](https://docs.unity.com/en-us/iap/purchases.md) [2](https://support.unity.com/hc/en-us/articles/51103147891220-Handling-Duplicate-OnPurchasePending-Events-on-app-startup-in-IAP)
- **Linked challenges:** `same_root_cause` `ch_roblox_processreceipt_idempotency`: Same redelivery-until-acknowledged pattern on Roblox receipts.; `pairs_with` `ch_storekit_unfinished_transactions_restore`: StoreKit unfinished transactions are the same redelivery mechanism.; `same_root_cause` `fm_consumable_purchase_not_consumed_blocks_rebuy`: Unconfirmed or unconsumed purchases are redelivered or block rebuying.; `same_root_cause` `ch_idempotency_key_retry_grants`: Key each grant by a stable id so redelivery cannot grant twice.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### A quest or achievement looks complete but never gives its reward after an update lowered the requirement (`fm_completion_not_reevaluated_after_requirement_change`)
- **Symptom:** My quest shows all the kills done, but I never got the reward, even after rejoining.
- **Failure class:** persistence_data_loss
- **Root cause:** Completion checks run on progress events, so a change to the requirement itself does not trigger them, leaving already-qualifying saved progress unrewarded.
- **Fix:** On load, after migrating and clamping saved counters to current targets, check completion for every active entry and grant rewards once, guarded by a key such as quest id plus accepted time. Do this before expiring time-boxed entries so finished dailies still pay.
- **Signals:** quest complete but no reward; unrewarded forever
  - Variant (roblox): Fixed-order rejoin reconciliation: load and lock, migrate, archive orphaned quests, clamp targets, check completion and grant once, expire time-boxed quests, replicate one snapshot.
- **Self-check (runtime):** Save progress just below a requirement, lower the requirement in the definitions below the saved progress, load, and check the reward is granted exactly once after repeated rejoins. Pass when: The reward is granted once on the first load after the change and never again.
- **Concrete settings & micro-insights:**
  - Roblox quest systems guide: a player logs off at 9 of 10 kills, the requirement is lowered to 8 overnight, and on rejoin the quest sits visibly complete but unrewarded forever because nothing re-evaluated completion.
  - Same guide: lowering a requirement needs no version bump; clamp at load with min(current, newTarget).
  - Same guide: grant during reconciliation, after target clamping and before expiry checks, guarded by an idempotency key of questId plus acceptedAt.
  - Same guide: a single if version differs then wipe branch deletes progress of players returning after a long break; use a migration ladder instead.
- **Trade-off:** Reconciliation adds load-time work, but it fixes silent stuck states after content changes.
- **Sources:** [1](https://simplified.media/guides/roblox-quest-systems)
- **Linked challenges:** `same_root_cause` `ch_roblox_profile_migration_reconcile_versions`: Load-time reconciliation after content changes.; `pairs_with` `ch_roblox_update_mixed_server_versions`: Old servers may still apply old requirements during rollout.
- **Evidence prior:** single practitioner report, validity 0.6, novelty 0.75.

### The game or build was uploaded or published, but the page or game is still a draft or not released, so players cannot find or play it (`fm_publish_target_left_in_draft_or_unreleased`)
- **Symptom:** I uploaded my game and it says it worked, but my friends cannot open it or download it.
- **Failure class:** build_publish_toolchain
- **Root cause:** Storefronts separate storing a build or page from making it visible: a new page starts as a draft, a new game starts private, and a hosted project link plays whichever build is marked primary, so a successful upload says nothing about what players can reach.
- **Fix:** Treat uploading, publishing and releasing as separate steps. After publishing, check the visibility or audience setting of the page or game, and open the public link from a signed-out browser to confirm players can reach and play it.
- **Signals:** Draft; Visibility & access; Manage Audience; Primary build
  - Variant (web): On itch.io, set Visibility & access to Public and save; confirm the page is not left in Draft and downloads are not disabled.
  - Variant (roblox): Publishing stores the place; release the game and set its audience under Publish settings > Manage Audience before expecting players to join.
  - Variant (playcanvas): Make the new build the primary build so the project link plays it.
- **Self-check (runtime):** After publishing, read the visibility or audience state from the platform settings or API, and request the public URL without the creator's login. For hosted builds with a primary flag, compare the primary build with the newest build. Pass when: The page or game is public (or intentionally restricted), the signed-out request reaches playable or downloadable content, and the primary build is the intended one.
- **Concrete settings & micro-insights:**
  - itch.io access control docs: Draft is the default visibility state; the project is only accessible by people who can edit it and people with the secret link, and others will not be able to download or purchase it.
  - Same docs: a draft project is only linked from the dashboard and will not show up anywhere else on itch.io; moving a public project back to draft cuts off everyone who had access.
  - itch.io getting indexed docs: publishing means selecting the Public option under Visibility & access and saving; 'Disable new downloads & purchases' or 'Unlisted in search & browse' opt out of indexing.
  - itch.io butler troubleshooting: butler requires an existing project page and does not create one, so a push can succeed to a page that is still a draft.
  - Roblox publishing docs: by default, new games are only accessible to the creator, users with Edit access, and permitted group members until the game is released to the public.
  - PlayCanvas publishing docs: the primary build is the build the project's link plays; a newer build in history is not what players get until it is made primary.
- **Trade-off:** Keeping a draft is useful while finishing the page, so the check belongs at release time rather than blocking uploads.
- **Sources:** [1](https://itch.io/docs/creators/access-control) [2](https://itch.io/docs/creators/getting-indexed) [3](https://itch.io/docs/butler/troubleshooting.html) [4](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/publishing/publish-games-and-places.md) [5](https://developer.playcanvas.com/user-manual/editor/publishing/)
- **Linked challenges:** `same_root_cause` `ch_steam_default_branch_not_set_live`: Steam likewise stores an upload without making it the build players get.; `same_root_cause` `ch_roblox_opencloud_publish_saved_not_published`: Saving and publishing are separate on Roblox too.; `same_root_cause` `ch_itch_butler_channel_and_processing`: Butler channel state decides what the itch.io page offers.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.62.

### Changes made in the editor after publishing do not appear in the hosted build until a new build is made and published (`fm_hosted_build_is_snapshot_not_live_project`)
- **Symptom:** I changed my game and saved, but the online version still shows the old game.
- **Failure class:** build_publish_toolchain
- **Root cause:** A published web build is a frozen copy of the project at build time, so later editor changes exist only in the project until a new build is produced and promoted.
- **Fix:** Remember that a hosted build is a snapshot. After editing, make a new build, publish it, make it the one the public link plays, and then open the public link to confirm the change is there.
- **Signals:** Primary build; Build history
  - Variant (playcanvas): Publish a new build after editing and set it as the primary build.
- **Self-check (runtime):** Record the project's last edit time and the time and identity of the primary published build. Fail if the project was edited after the primary build was made. Pass when: The primary published build was made after the latest project edit, and the public link serves it.
- **Concrete settings & micro-insights:**
  - PlayCanvas publishing docs: a build is a snapshot of the scenes chosen, packaged with everything they need to run on their own; changes made in the Editor afterwards don't affect a build until a new one is made.
  - Same docs: Primary build shows the build that the project's link plays, once one has been published; Build history lists published and downloaded builds.
  - Roblox update docs (related, already covered): publishing updates new servers, while running servers keep the old version until restarted.
- **Trade-off:** Snapshots make releases reproducible, at the cost of an explicit rebuild step after every change.
- **Sources:** [1](https://developer.playcanvas.com/user-manual/editor/publishing/)
- **Linked challenges:** `same_root_cause` `fm_publish_target_left_in_draft_or_unreleased`: Both are gaps between the creator's latest work and what the public link serves.; `same_root_cause` `fm_web_cached_shell_serves_old_build`: Both leave players on an older build after an update.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.5.

### Wave 8 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Unity IAP pending purchases are redelivered until confirmed; grant once per transaction id and fetch purchases at startup.
- After lowering a quest requirement, re-check completion on load and grant once.
- Draft is the default itch.io visibility; new Roblox games stay private until released; a PlayCanvas link plays the primary build.

### Wave 9 challenge nodes (1)

Merged from the Wave 9 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A game update builds its remote content, but players cannot load it because the remote catalog, hash file and bundles were not uploaded to the host (`fm_remote_content_built_but_not_uploaded_to_host`)
- **Symptom:** After the update, some levels or items never load, or the new content never shows up.
- **Failure class:** build_publish_toolchain
- **Root cause:** Remote content is produced by a content build into a local folder and served from a separate host, so a successful player build does not mean the remote catalog and bundles reached the URL players load from.
- **Fix:** After every full content build or content update build, upload the remote catalog, its hash file and the remote bundles to the host at the URL used by the remote Load Path. Verify from a clean install or cleared cache that the remote content loads before releasing the player update.
- **Signals:** upload your remote catalog, catalog hash file, and remote bundles; Build Remote Catalog
  - Variant (unity): Upload the remote catalog, catalog hash file and remote bundles after each full or update content build, and check the hosted hash matches.
- **Self-check (build):** After a content build, list the remote build output (catalog, catalog hash and bundles) and request each file from the remote Load Path URL; fail if any is missing or the hash does not match the newly built hash. Pass when: The hosted catalog hash matches the latest content build and every remote bundle it references is downloadable.
- **Concrete settings & micro-insights:**
  - Unity Addressables 1.20 remote content distribution docs: after building a full build or an update, you must upload the remote catalog, catalog hash file and remote bundles to the hosting service.
  - Same docs: the catalog and its hash file are built to the Build Path and must be uploaded so they can be accessed at the URL specified by the Load Path.
  - Same docs: always perform a full content build before rebuilding the player when preparing to publish or update the full application.
  - Same docs: profiles switch remote URLs between local testing, local hosting, staging and CDN, so a build made with the wrong profile can point at the wrong host.
- **Trade-off:** Uploading remote content separately allows updates without republishing the player, but it adds a release step that is easy to forget.
- **Sources:** [1](https://docs.unity3d.com/Packages/com.unity.addressables@1.20/manual/RemoteContentDistribution.html)
- **Linked challenges:** `same_root_cause` `ch_steam_default_branch_not_set_live`: Both are uploads that succeed locally while players still receive old or missing content.; `same_root_cause` `ch_steam_depot_missing_or_not_in_package`: Both ship a release whose content never reaches players.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.7.

### Wave 9 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- After an Addressables content build, upload the remote catalog, hash file and bundles and verify the hosted hash.

### Wave 12 challenge nodes (4)

Merged from the Wave 12 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Google Play rejects an upload because the APK or app bundle is marked debuggable (`fm_google_play_rejects_debuggable_build`)
- **Symptom:** Google Play won't accept my Android build and says it is debuggable.
- **Failure class:** build_publish_toolchain
- **Root cause:** Store release tracks reject debuggable packages for security. Development settings or bundled extensions can mark a build debuggable without the developer noticing.
- **Fix:** Build a release version with debugging disabled, and check project settings and packages that can turn debugging on. In the reported case, disabling the built-in Ads extension in the Unity Services window removed duplicate ad library errors and allowed the upload. Inspect the built manifest for android:debuggable="true" before uploading.
- **Signals:** You uploaded a debuggable APK or Android App Bundle; android:debuggable
- **Versions:** Unity Android builds.
- **Self-check (build):** Inspect the built APK or AAB manifest for the debuggable flag before upload. Pass when: The release build is not debuggable.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 179953 (Unity, Google Play, accepted answer): upload failed with "You uploaded a debuggable APK or Android App Bundle. For security reasons you need to disable debugging before it can be published in Google Play."
  - Accepted answer: the upload succeeded after disabling the built-in Ads extension in the Unity Services window, which also removed duplicate ads errors after a build.
- **Trade-off:** Release builds hide debug information, so keep a separate development build for testing.
- **Sources:** [1](https://gamedev.stackexchange.com/q/179953)
- **Linked challenges:** `same_root_cause` `fm_android_manifest_merger_adds_unexpected_permissions`: Both are Android manifest contents changed by settings or packages that block publishing.
- **Evidence prior:** single practitioner report, validity 0.62, novelty 0.66.

### The Google Play listing shows the wrong required Android version while the build is in alpha or beta testing (`fm_google_play_alpha_beta_shows_wrong_min_android`)
- **Symptom:** I set the minimum Android version, but the store page says the game requires a much older version.
- **Failure class:** build_publish_toolchain
- **Root cause:** Store listings derive requirements from the uploaded package, but test tracks can display them incorrectly. Verifying the package itself separates a build problem from a store display problem.
- **Fix:** Check the minimum SDK actually built into the APK with aapt, for example aapt d badging, and make sure the manifest sets minSdkVersion and targetSdkVersion. If the listing is wrong only while the build is on an alpha or beta track, it is a known store display issue, and the production listing shows the correct version.
- **Signals:** Requires Android: 1.6 and up; minSdkVersion
- **Versions:** Unity Android export; Google Play alpha/beta tracks.
- **Self-check (build):** Run aapt d badging on the uploaded build and compare sdkVersion with the store listing. Pass when: The package minSdkVersion matches the intended minimum, and the production listing shows it.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 67234 (Unity Android, accepted answer): minimum API level set to 2.3.3 (API level 10), but the store showed "Requires Android: 1.6 and up".
  - Accepted answer: publishing as alpha or beta is a known bug where Google Play incorrectly shows the 1.6 requirement; production shows the correct number.
  - Accepted answer: check the APK with aapt d badging or aapt l -a, and set uses-sdk minSdkVersion and targetSdkVersion.
- **Trade-off:** Waiting for production to confirm the listing delays verification.
- **Sources:** [1](https://gamedev.stackexchange.com/q/67234)
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Steam leaderboard score submissions silently do nothing until the leaderboard has been fetched (`fm_steam_leaderboard_submit_before_fetch`)
- **Symptom:** My game says it sends scores to the Steam leaderboard, but no scores ever appear.
- **Failure class:** build_publish_toolchain
- **Root cause:** Some online service wrappers finish initializing a leaderboard handle only after a request completes. Submitting before that leaves the submission without a ready target.
- **Fix:** Fetch the leaderboard entries before submitting scores, for example by requesting the global scores once the leaderboard is found, then submit. In the reported Facepunch.Steamworks case, submissions worked only after a fetch.
- **Signals:** FetchScores; IsValid; AddScore
- **Versions:** Facepunch.Steamworks.
- **Self-check (runtime):** Submit a test score after startup and read back the leaderboard. Pass when: The submitted score appears on the leaderboard.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 151939 (Unity, Facepunch.Steamworks, accepted answer): leaderboards were valid but score submissions did not take effect.
  - Accepted answer: fetch the scores first, for example with a global scores request for the top entries; submissions worked afterwards.
- **Trade-off:** An extra fetch adds a network request at startup.
- **Sources:** [1](https://gamedev.stackexchange.com/q/151939)
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A Unity WebGL build shows only the Unity logo in Chrome when opened directly from disk, but runs in Firefox (`fm_unity_webgl_blank_when_opened_from_file_in_chrome`)
- **Symptom:** My web game loads in Firefox, but in Chrome it just shows the logo and never starts.
- **Failure class:** build_publish_toolchain
- **Root cause:** Browsers restrict pages loaded from file URLs, and Chrome blocks loading the build data files that way. The game must be served over HTTP.
- **Fix:** Serve the WebGL build over HTTP from a local web server or hosting, instead of opening index.html from the file system. Chrome blocks the requests a WebGL build makes when the page is loaded from a file URL.
- **Signals:** file://; Unity logo
- **Versions:** Unity 5.3 WebGL report.
- **Self-check (runtime):** Open the build through a local HTTP server in Chrome and Firefox. Pass when: The game loads and runs in both browsers when served over HTTP.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 117349 (Unity 5.3 WebGL, accepted answer): the build showed the Unity logo and no loading screen in Chrome, but ran in Firefox.
  - Accepted answer: WebGL does not work in Chrome when run from the file system.
- **Trade-off:** Running a local server adds a step to testing.
- **Sources:** [1](https://gamedev.stackexchange.com/q/117349)
- **Linked challenges:** `same_root_cause` `fm_web_asset_url_root_or_base_path`: Both leave a web build blank because of how its files are delivered.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Wave 12 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Check release builds are not debuggable before uploading to Google Play.

### Wave 13 challenge nodes (1)

Merged from the Wave 13 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A Cocos Creator Android build fails when targeting a new Android API level because the generated Gradle project still uses an older Gradle plugin (`fm_cocos_android_target_api_gradle_plugin_too_old`)
- **Symptom:** My Android build fails after I raise the target API level to meet the store requirement.
- **Failure class:** build_publish_toolchain
- **Root cause:** Generated native projects copy tool versions at generation time, so later edits to the engine template do not reach them, and an old Gradle plugin cannot process resources of a newer Android platform.
- **Fix:** A new target API level can need a newer Android Gradle plugin and Gradle version. Update them in the generated native build project that actually builds, not only in the engine template file, because changing the template does not update projects already generated. Then rebuild.
- **Signals:** Failed to load resources table in APK; android-35
- **Versions:** Reported on Cocos Creator 3.7.4 targeting Android API 35.
- **Self-check (build):** Build the Android release with the required target API level and read the Gradle log. Pass when: The Android build completes and the produced package targets the required API level.
- **Concrete settings & micro-insights:**
  - Cocos forum thread (Cocos Creator 3.7.4): building with Target API Level android-35 failed in the make stage, with errors loading the resources table in the android-35 android.jar.
  - The reporter fixed it by updating the Gradle version properly: changing the Gradle plugin version in native/engine/google-play/build.gradle did not change the plugin version of the generated build projects, so the generated projects had to be changed.
  - A reply reported using Gradle plugin 8.4.1 with Gradle 8.6 for a Cocos 2.x build.
- **Trade-off:** Editing generated projects works but must be repeated if the project is regenerated; updating the engine template keeps future exports correct.
- **Sources:** [1](https://forum.cocosengine.org/t/android-build-fails-when-targeting-api-level-35-android-15/62235)
- **Linked challenges:** `pairs_with` `ch_play_target_api_billing_deadlines`: Store target API requirements drive these upgrades.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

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

### D16.1 Private staging, publishing, version history and rollback

**Nodes:** `ch_roblox_version_restore_not_published`, `ch_roblox_update_mixed_server_versions`, `ch_roblox_opencloud_publish_saved_not_published`, `ch_roblox_start_place_overwrite_and_new_place`, `ch_roblox_place_save_failure_recovery_files`, `ch_roblox_drafts_not_committed_before_publish`, `ch_steam_default_branch_not_set_live`, `ch_steam_depot_missing_or_not_in_package`, `ch_steam_beta_branch_save_incompatibility`, `ch_roblox_datastore_snapshot_before_update`, `ch_roblox_receipt_saved_before_grant_confirmed`, `ch_roblox_configs_staged_rollout`, `ch_itch_butler_channel_and_processing`

Most publishing failures in this batch are silent state mismatches: an action reports success while the live artifact is unchanged. On Roblox, restoring a version does not publish it, Open Cloud uploads are saved unpublished unless published is true and must be polled to done, Drafts-mode script edits stay local until committed, and publishing does not move players off old servers until they empty or servers are restarted (restart delay 1 to 60 minutes; invites and teleports can still reach old servers). On Steam, uploads never set the default branch live automatically, released games need an extra authorization for default, and platform depots missing from the package install nothing. Rollback safety depends on save compatibility: Little Witch in the Woods shipped new content on a beta branch and warned that beta saves cannot load in the previous version, while Cozy Game Restoration rolled back and stated saves were compatible. Roblox keeps hourly versioned DataStore backups that expire 30 days after being overwritten, and recommends a snapshot before data-logic changes. Purchase grants must be saved durably before PurchaseGranted. Configs are staged until published and reach players in roughly 15 seconds to 1 minute.

**Meta-thought:** Treat every publish, restore, upload and config edit as unconfirmed until a read-back check shows the live version, branch or value changed. Pair each release with a save-compatibility check in both directions and a data snapshot.

### D16.2 Deterministic capture, trailers, capsules, thumbnails and store art

**Nodes:** `ch_godot_movie_maker_audio_sync_and_quit`, `ch_unity_recorder_capture_limits`, `ch_browser_realtime_capture_nondeterminism`, `ch_ffmpeg_cfr_conversion_frame_drops`, `ch_steam_capsule_text_rules_rejection`, `ch_steam_capsule_sizes_small_legibility`, `ch_roblox_thumbnail_personalization_qptr`, `ch_roblox_thumbnail_video_rejection_quota`, `ch_roblox_icon_thumbnail_dimensions`, `ch_steam_trailer_order_and_processing`, `ch_itch_page_discovery_quality_rules`

Deterministic capture is available per engine: Godot Movie Maker renders offline with perfect frame pacing but needs the audio mix rate divisible by FPS and a clean quit (F8 or Ctrl+C leaves AVI/WAV files without duration); Unity Recorder cannot record in -batchmode, cannot record FMOD/Wwise audio, and skips audio when more than two channels are configured; browser capture is deterministic only with beginFrame stepping. ffmpeg defaults to fps_mode auto, so store exports should set cfr explicitly and be probed. Store art failures are mostly rule and dimension checks: Steam base capsules allow only artwork, title and subtitle; small capsules shrink to 120x45; Roblox thumbnails stretch to 16:9 and video rejections count against a monthly quota of 3; Roblox thumbnail personalization starts at 2 active thumbnails and reported an average +8.5% qualified play through rate in testing. Steam cannot release while a trailer converts.

**Meta-thought:** Automate media checks with file probes (dimensions, aspect ratio, frame rate mode, durations, audio streams) and OCR for capsule text; these catch most review rejections before submission.

### D16.3 Storefronts, review gates, mobile target requirements and liveops

**Nodes:** `ch_steam_release_timeline_gates`, `ch_steam_discount_cooldown_conflicts`, `ch_steam_wishlist_launch_forecast_variance`, `ch_ios_review_demo_account_and_backend`, `ch_ios_minimum_functionality_web_wrapper`, `ch_android16_target36_behavior_changes`, `ch_engine_target_sdk_mismatch_google_play`, `ch_roblox_experience_notifications_delivery`, `ch_roblox_events_trending_requirements`, `ch_roblox_experiments_configuration_locked`

Steam release has ordered gates: store page review before build review, typically 3-5 business days with submission at least 7 days ahead, Coming Soon for at least two weeks, and manual release. The $100 fee is recouped after $1,000 adjusted gross revenue. Discount rules impose 30-day cooldowns with seasonal exemptions. Wishlist forecasts vary widely: GameDiscoverCo reports a median 0.17x wishlist-to-Week-1-sales ratio for launches above 10k wishlists, with a 10x to 0.1x spread. Apple 2.1 requires demo accounts and working backends; 4.2 rejects repackaged websites. Targeting Android 16 changes back handling and edge-to-edge behavior, while games are excepted from the large-screen orientation change. Roblox notifications are throttled to one per user per day per experience, and events need 1,000 RSVPs for Trending.

**Meta-thought:** Encode store timelines and discount cooldowns as date arithmetic checks, and treat target SDK upgrades as behavior-change upgrades that need back-button and inset tests.

### Wave 12 Build, publish and toolchain failures (build_publish_toolchain)

**Nodes:** `fm_skeletal_import_crash_from_leftover_blend_shape_inputs`, `fm_unity_meta_files_disabled_loses_references_in_git`, `fm_unity_package_cache_edit_reset_on_reload`, `fm_editor_crash_on_open_from_stale_script_cache`, `fm_unity_android_license_stale_after_account_change`, `fm_google_play_rejects_debuggable_build`, `fm_google_play_alpha_beta_shows_wrong_min_android`, `fm_steam_leaderboard_submit_before_fetch`, `fm_unity_webgl_build_breaks_on_parent_package_json_module`, `fm_unity_webgl_blank_when_opened_from_file_in_chrome`, `fm_unreal_source_build_plugin_location_dll_errors`

Setup and publishing failures come from managed or cached state: meta files not tracked, package cache edits restored, stale script caches, stale license files, debuggable release builds, and store test tracks showing wrong requirements. License texts must ship with OFL fonts.

**Meta-thought:** Clone fresh, reload the project, inspect built manifests, and list bundled license texts.

### Wave 44 domain synopsis: D16

D16: Live-ops data and web releases can omit information or retain old assets when lookup results, event timing or cached file definitions are misunderstood.

**Domain meta-thought (steward-D16):** Match ownership and rewards by identifier, record live events with channels that display them, and test published assets through actual requests.

### Wave 44: Purchase and reward lookups that must use the right data (syn_D16_5_w44)

*D16.5 Ethical Monetization & LiveOps; synthesized for lead-D16-5 and steward-D16.*

Roblox bulk badge results are unordered and can omit badges from other experiences for absent users. PlayerOwnsAssetAsync() checks assets, not passes or developer products, and client queries about other players depend on inventory visibility.

**Setup conditions:** roblox (creator docs, January 1, 2027).

**Nodes:** `ch_roblox_getuserbadges_unordered_and_omits_cross_experience_badges`, `ch_roblox_playerownsasset_inventory_visibility_and_wrong_item_types`.

**Backlog assignments:** `D16.5-011`.

**Meta-thought:** Match rewards by identifier and run authoritative ownership checks on the server.

**Hypotheses:** Consider but test: Replaying fixture responses with missing and reordered ownership entries could prevent reward regressions. Test: run the reward code against ordered, reordered and incomplete fixtures.

### Wave 44: Live events, analytics and captures that omit data (syn_D16_4_w44)

*D16.4 Discovery, Marketing & Evidence-Grounded Outreach; synthesized for lead-D16-4 and steward-D16.*

Roblox progression analytics calls currently do not display in Roblox-provided charts. Reading the capture gallery excludes screenshots taken and saved through the game's capture calls. The upcoming-events list can include active events, but RSVP prompts work only before an event starts.

**Setup conditions:** roblox (creator docs, January 1, 2027).

**Nodes:** `ch_roblox_progression_analytics_events_not_shown_in_charts`, `ch_roblox_gallery_read_excludes_game_saved_screenshots`, `ch_roblox_event_rsvp_fails_after_event_starts`.

**Backlog assignments:** `D16.4-006`.

**Meta-thought:** Confirm that recorded live-ops data reaches the view or feature that is supposed to use it.

**Hypotheses:** Consider but test: A pre-release checklist that sends one event of each analytics type and reads back available captures could reveal missing live-ops data. Test: run the checklist in a published test experience.

### Wave 44: Release tests and asset updates that retain old or untested state (syn_D16_1_w44)

*D16.1 Private Staging, Public Live & Release Management; synthesized for lead-D16-1 and steward-D16.*

Roblox verification checks always return false in Studio. Phaser files retain the base URL present when they were added, removePack() retains the pack definition in the JSON cache, and video loader completion does not mean the video itself downloaded.

**Setup conditions:** phaser (4.3.0), roblox (creator docs, January 1, 2027).

**Nodes:** `ch_roblox_player_isverified_always_false_in_studio`, `ch_phaser_setbaseurl_does_not_redirect_queued_files`, `ch_phaser_removepack_keeps_pack_definition_in_json_cache`, `ch_phaser_video_loader_completes_before_video_downloads`.

**Backlog assignments:** `D16.1-012`.

**Meta-thought:** Test releases against actual network requests and published-environment behavior, and clear cached definitions when replacing an asset pack.

**Hypotheses:** Consider but test: Comparing the network requests of two consecutive web releases could detect assets loaded from a previous release. Test: publish two test builds with distinct asset paths and compare their request logs.

### Wave 44 cross-domain links

- `ch_roblox_player_isverified_always_false_in_studio` (D16) **pairs_with** `ch_roblox_getplayerplaceinstance_returns_jobid_not_reserved_id` (D03): Both Roblox APIs behave differently or do not work in Studio.
- `ch_phaser_setbaseurl_does_not_redirect_queued_files` (D16) **pairs_with** `ch_phaser_loader_path_missing_trailing_slash` (D17): Both concern Phaser loader URL construction.
- `ch_phaser_removepack_keeps_pack_definition_in_json_cache` (D16) **pairs_with** `ch_babylon_optimizeindices_does_not_remove_unused_vertices` (D13): Cleanup or optimization calls can leave some related data behind.
- `ch_phaser_video_loader_completes_before_video_downloads` (D16) **pairs_with** `ch_phaser_maxretries_applies_only_to_later_files` (D13): Both concern Phaser loading behavior.

### Wave 49 domain synopsis: D16

D16: Release, discovery and monetization settings have timing and platform rules, and web games must boot and load on weak devices and networks.

**Domain meta-thought (steward-D16):** Check documented limits before changing genres or prices, log analytics from the supported side, and test boot and loading fallbacks.

### Wave 49: Roblox discovery settings and invite data (syn_D16_2_w49)

*D16.2 Deterministic Trailers, Thumbnails & Capsules; synthesized for lead-D16-2 and steward-D16.*

Discovery and promotion settings have timing rules. A Roblox genre can change only once every 30 days, and invite launch data can take a few seconds to appear in GetJoinData() and is limited to 200 characters.

**Setup conditions:** roblox (creator-docs 5ed90bf).

**Nodes:** `ch_roblox_genre_change_limited_to_once_per_30_days`, `ch_roblox_invite_launch_data_missing_right_after_join`.

**Backlog assignments:** `D16.2-010`.

**Meta-thought:** Choose genres carefully, and wait for invite launch data before using it.

**Hypotheses:** 

### Wave 49: Roblox private servers and economy analytics (syn_D16_5_w49)

*D16.5 Ethical Monetization & LiveOps; synthesized for lead-D16-5 and steward-D16.*

Monetization and analytics have rules that are easy to miss. Changing a Roblox private server price cancels all active subscriptions, and private servers cannot be combined with paid access. Economy events are sent only from the server in published games, with positive amounts for sinks.

**Setup conditions:** roblox (creator-docs 5ed90bf).

**Nodes:** `ch_roblox_private_server_price_change_cancels_subscriptions`, `ch_roblox_economy_events_missing_from_dashboard`.

**Backlog assignments:** `D16.5-012`.

**Meta-thought:** Set private server prices before subscriptions exist, and log economy events from the server in published games.

**Hypotheses:** 

### Wave 49: Web game boot and asset loading fallbacks (syn_D16_1_w49)

*D16.1 Private Staging, Public Live & Release Management; synthesized for lead-D16-1 and steward-D16.*

Release builds must survive weak devices and networks. Phaser AUTO threw when WebGL context creation failed even though Canvas was available, and loader retries finished too quickly on flaky networks until exponential backoff and a default of 5 retries were added.

**Setup conditions:** phaser (Phaser 4.3.0 source 8ae5a21).

**Nodes:** `ch_phaser_auto_renderer_throws_when_webgl_context_creation_fails`, `ch_phaser_loader_gives_up_too_quickly_on_flaky_network`.

**Backlog assignments:** `D16.1-013`.

**Meta-thought:** Test boot with WebGL context creation failing, and test loading on throttled, lossy networks.

**Hypotheses:** 

### Wave 49 cross-domain links

- `ch_phaser_auto_renderer_throws_when_webgl_context_creation_fails` (D16) **pairs_with** `fm_webgl_context_restored_unreliable_prefer_new_context` (D14): Both concern WebGL context availability on the web.

### Wave 51 domain synopsis: D16

**Roblox publishing changes can alter live behavior (syn_D16_roblox_w51):** Publishing, transferring ownership, changing configuration, or changing monetization can affect running servers and access on specific platforms. Test these changes before and after release.

**Nodes:** `ch_roblox51_config_snapshot_or_initial_load_failure`, `ch_roblox51_subscription_benefits_persist_after_expiry`, `ch_roblox51_group_ownership_transfer_breaks_assets_or_api`, `ch_roblox51_paid_access_unavailable_on_xbox`, `ch_roblox51_localization_mixed_parameter_specifiers`, `ch_roblox51_webhook_delivery_stops_after_retries`, `ch_roblox51_badge_award_fails_for_departed_or_other_player`

**VR publishing needs capability checks and fallbacks (syn_D16_vr_w51):** Published VR builds must provide the right platform startup data and handle unsupported or deprecated extensions. Test the actual release build on more than one runtime.

**Nodes:** `ch_openxr_recommended_layer_resolution_zero`, `ch_openxr_android_instance_creation_missing_platform_info`, `ch_openxr_headset_id_used_for_device_branching`, `ch_openxr_deprecated_android_anchor_persistence`, `ch_webxr51_render_state_change_not_immediate`

**Web releases need device fallbacks and safe save migration (syn_D16_web_w51):** A web release must select assets supported by each device and preserve saves across versions. Test fallback assets and rollback scenarios with existing player data.

**Nodes:** `ch_web51_astc_hdr_profile_not_supported`, `ch_web51_indexeddb_rollback_version_error`

**Wave 51 cross-domain links:**

- `ch_openxr_recommended_layer_resolution_zero` (D16) **pairs_with** `ch_roblox51_multiple_materials_on_one_mesh` (D08): Both require checking resource limits and rendering setup for the target platform.
- `ch_roblox51_badge_award_fails_for_departed_or_other_player` (D16) **pairs_with** `ch_roblox_awardbadge_must_run_on_server` (D15): Both describe conditions for awarding Roblox badges from the server.
- `ch_web51_astc_hdr_profile_not_supported` (D16) **pairs_with** `ch_web51_float_texture_linear_filter_incomplete` (D08): Both require checking a specific graphics capability instead of assuming a general extension implies it.
- `ch_web51_indexeddb_rollback_version_error` (D16) **pairs_with** `ch_web51_indexeddb_save_data_clone_error` (D12): Both require preserving the previous browser save after an error.

### Wave 55 domain synopsis: D16

**Roblox publishing workflows must account for the 30-day experience genre change cooldown, the 500 MB + 1 MB/lifetime-player Extended Services DataStore base, and non-zero Wally publish exit codes. (syn_D16_roblox_liveops_w55)**

**Nodes:** `ch_wally55_publish_exits_zero_on_registry_rejection`, `ch_roblox55_experience_genre_change_30_day_cooldown`, `ch_roblox55_extended_services_datastore_storage_base_500mb`

**Godot 4.8+ and OpenXR Vendors 5.2.1-stable resolve Android XR eye-tracking permissions, hybrid-app detection, iOS/visionOS release provisioning UUIDs, Android GDExtension paths, and LipO page-aligned binary crashes. (syn_D16_godot_export_w55)**

**Nodes:** `ch_openxrvendors55_hybrid_app_detection_order_android`, `ch_openxrvendors55_eye_tracked_foveated_rendering_missing_permission`, `ch_godot55_ios_visionos_release_provisioning_profile_reads_debug_env`, `ch_godot55_android_gdextension_uses_copied_lib_path_not_source`, `ch_godot55_lipo_export_crashes_when_binary_size_page_aligned`

**Phaser v4.3.0 VisibilityHandler migration, PixiJS v8.24.0 protocol-relative CDN URL and alias-override fixes, Three.js r188 fetch priority/cache controls, PlayCanvas glTF texture embedding, and Bevy mobile settings paths streamline web and mobile publishing. (syn_D16_web_cdn_publishing_w55)**

**Nodes:** `ch_phaser55_visibility_handler_removed_moved_into_game`, `ch_pixijs55_protocol_relative_cdn_urls_404_as_relative_paths`, `ch_bevy55_mobile_ignores_bevy_settings_dir_env`, `ch_playcanvas55_gltf_exporter_reencodes_textures_needs_cpu_copy`, `ch_pixijs55_assets_resolver_stale_src_on_readded_alias`, `ch_threejs55_loaders_lack_fetch_priority_and_http_cache_controls`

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
- `ch_android16_target36_behavior_changes` (D16) **pairs_with** `ch_android_predictive_back_handling` (D11): Predictive back handling.
- `ch_android16_target36_behavior_changes` (D16) **pairs_with** `ch_mobile_cutout_safe_area` (D11): Insets and safe areas.
- `ch_browser_realtime_capture_nondeterminism` (D16) **pairs_with** `ch_headless_chromium_webgl_swiftshader_optin` (D14): Headless WebGL needs software rendering enabled.
- `ch_cloud_save_conflict_timestamp_lock` (D12) **pairs_with** `ch_cloud_save_conflict_resolution` (D16): Existing conflict policy node (D16).
- `ch_engine_target_sdk_mismatch_google_play` (D16) **pairs_with** `ch_android_16kb_page_size` (D14): Other Play upload requirements.
- `ch_itch_butler_channel_and_processing` (D16) **pairs_with** `pub_storefronts_itch_steam_mobile` (router): Storefront overview.
- `ch_itch_page_discovery_quality_rules` (D16) **pairs_with** `ch_itch_asset_license_extra_restrictions` (D08): itch asset licensing.
- `ch_itch_page_discovery_quality_rules` (D16) **pairs_with** `pub_storefronts_itch_steam_mobile` (router): Storefront overview.
- `ch_roblox_configs_staged_rollout` (D16) **pairs_with** `liveops_discovery_config` (router): Live config tuning overview.
- `ch_roblox_opencloud_publish_saved_not_published` (D16) **pairs_with** `ch_open_cloud_luau_scopes_and_side_effects` (D04): API key scope discipline.
- `ch_roblox_opencloud_publish_saved_not_published` (D16) **pairs_with** `tool_cicd_opencloud` (router): Open Cloud deployment tooling.
- `ch_roblox_place_save_failure_recovery_files` (D16) **pairs_with** `ch_atomic_save_write_recovery` (D05): Recovery copies after failed writes.
- `ch_roblox_profile_migration_reconcile_versions` (D12) **requires** `ch_save_migration_fixture_testing` (D16): Fixture saves from each release (D16).
- `ch_roblox_receipt_saved_before_grant_confirmed` (D16) **pairs_with** `ch_reconnect_session_lock_stale_load` (D14): Stale loads can lose purchase records.
- `ch_roblox_receipt_saved_before_grant_confirmed` (D16) **pairs_with** `ch_roblox_session_lock_shutdown` (D12): Session locking keeps purchase history current.
- `ch_roblox_thumbnail_personalization_qptr` (D16) **pairs_with** `liveops_discovery_config` (router): Discovery and thumbnail overview.
- `ch_roblox_thumbnail_video_rejection_quota` (D16) **pairs_with** `ch_content_id_claims_game_audio` (D15): Music licensing in promotional videos.
- `ch_roblox_update_mixed_server_versions` (D16) **pairs_with** `ch_roblox_session_lock_shutdown` (D12): Restarts trigger shutdown saves that must finish within the shutdown window.
- `ch_steam_beta_branch_save_incompatibility` (D16) **requires** `ch_save_schema_versioning` (D05): Versioned saves allow detection and backup.
- `ch_steam_beta_branch_save_incompatibility` (D16) **pairs_with** `ch_steam_cloud_saves` (D12): Cloud sync spreads changed saves.
- `ch_steam_capsule_sizes_small_legibility` (D16) **pairs_with** `pub_storefronts_itch_steam_mobile` (router): Storefront overview.
- `ch_steam_default_branch_not_set_live` (D16) **pairs_with** `proto_04_immutable_builds` (router): Track which build is live.
- `ch_steam_release_timeline_gates` (D16) **pairs_with** `pub_storefronts_itch_steam_mobile` (router): Storefront overview.
- `fm_android_backup_restore_untested` (D05) **pairs_with** `ch_save_migration_fixture_testing` (D16): Save fixture testing.
- `fm_android_backup_rules_differ_by_target_sdk` (D05) **pairs_with** `ch_engine_target_sdk_mismatch_google_play` (D16): Raising the target SDK changes which Android backup rules apply.
- `fm_profilestore_messageasync_unprocessed_repeat` (D12) **pairs_with** `ch_roblox_processreceipt_idempotency` (D16): Same idempotent-grant principle for paid items (D16).
- `fm_roblox_datastore_version_history_hourly` (D12) **pairs_with** `ch_cloud_save_rollback_known_good` (D16): Cloud-save restore points on other platforms (D16).
- `fm_roblox_datastore_version_history_hourly` (D12) **pairs_with** `ch_liveops_rollback_save_compat` (D16): Snapshot before storage-logic updates (D16).
- `fm_roblox_datastore_version_history_hourly` (D12) **pairs_with** `ch_roblox_datastore_snapshot_before_update` (D16): Version history is hourly, so take a snapshot before a data-changing update.
- `fm_roblox_purchaseid_cache_eviction_double_grant` (D12) **pairs_with** `ch_roblox_processreceipt_idempotency` (D16): Idempotency depends on retaining PurchaseIds (D16).
- `fm_roblox_purchaseid_cache_eviction_double_grant` (D12) **pairs_with** `ch_roblox_receipt_saved_before_grant_confirmed` (D16): Stored PurchaseId history must survive for the double-grant check to hold.
- `fm_roblox_receipt_ack_before_saved` (D12) **pairs_with** `ch_roblox_processreceipt_idempotency` (D16): Receipt idempotency rules this node extends with save confirmation (D16).
- `fm_roblox_receipt_ack_before_saved` (D12) **same_root_cause** `ch_roblox_receipt_saved_before_grant_confirmed` (D16): Same rule: return PurchaseGranted only after the PurchaseId is saved; D16 adds forced-save-failure and double-replay checks.
- `fm_roblox_studio_mcp_save_point_publish_confusion` (D04) **same_root_cause** `ch_roblox_version_restore_not_published` (D16): Saving or restoring a Roblox version does not publish it.
- `fm_butler_file_changed_during_push` (D04) **pairs_with** `ch_itch_butler_channel_and_processing` (D16): Channel and processing behavior for itch.io uploads.
- `fm_destructive_restore_paths_untested` (D05) **requires** `ch_save_migration_fixture_testing` (D16): Fixture saves from past releases.
- `fm_ios_missing_privacy_purpose_string` (D16) **pairs_with** `ch_privacy_manifest_invalid_values` (D15): Both are iOS upload-time privacy checks.
- `fm_itch_html5_zip_layout_or_limits` (D04) **pairs_with** `ch_itch_butler_channel_and_processing` (D16): itch.io upload channels and HTML5 tagging.
- `fm_migration_result_not_saved_or_future_version_applied` (D12) **pairs_with** `ch_liveops_rollback_save_compat` (D16): Rollback exposes newer saves to older builds.
- `fm_store_purchase_granted_before_finalized_or_reversed` (D16) **same_root_cause** `ch_idempotency_key_retry_grants` (D14): Order ID acts as the idempotency key.
- `fm_completion_not_reevaluated_after_requirement_change` (D16) **same_root_cause** `ch_roblox_profile_migration_reconcile_versions` (D12): Load-time reconciliation after content changes.
- `fm_store_pending_purchase_redelivered_grants_twice` (D16) **same_root_cause** `ch_idempotency_key_retry_grants` (D14): Key each grant by a stable id so redelivery cannot grant twice.
- `fm_roblox_revert_overwritten_by_collaborator_autosave` (D17) **pairs_with** `ch_roblox_drafts_not_committed_before_publish` (D16): Other collaboration traps where local or shared script state differs from what is published.
- `fm_sprite_atlas_late_binding_not_supplied` (D08) **pairs_with** `fm_remote_content_built_but_not_uploaded_to_host` (D16): A late-bound Sprite Atlas that ships as remote content stays blank unless both the upload and the atlasRequested handler work.
- `fm_google_play_rejects_debuggable_build` (D16) **same_root_cause** `fm_android_manifest_merger_adds_unexpected_permissions` (D15): Both are Android manifest contents changed by settings or packages that block publishing.
- `fm_unity_webgl_blank_when_opened_from_file_in_chrome` (D16) **same_root_cause** `fm_web_asset_url_root_or_base_path` (D04): Both leave a web build blank because of how its files are delivered.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_roblox_publish_test`, `qr_trailer_thumbnail`, `qr_micro_niche_outreach`, `qr_monetization`, `qr_liveops_update` (Triggers A & B).
- **Detailed References:** [TOOLCHAIN_AND_MCP.md](../../engines/roblox/TOOLCHAIN_AND_MCP.md) · [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [PC Gaming Playbook](../../engines/pc/PLAYBOOK.md) · [Mobile (iOS & Android) Playbook](../../engines/mobile/PLAYBOOK.md) · [DESIGN_NETCODE_MONETIZATION_LIVEOPS.md](../../engines/roblox/DESIGN_NETCODE_MONETIZATION_LIVEOPS.md)
- **Challenge Nodes:** `ch_roblox_kids_select_publish`, `ch_steam_build_review_launch_failures`, `ch_quest_store_asset_vrc`, `ch_play_target_api_billing_deadlines`, `ch_play_purchase_acknowledge_refund`, `ch_storekit_unfinished_transactions_restore`, `ch_roblox_processreceipt_idempotency`, `ch_roblox_paid_random_items_disclosure`, `ch_loot_box_odds_store_disclosure`, `ch_save_migration_fixture_testing`, `ch_cloud_save_conflict_resolution`, `ch_cloud_save_rollback_known_good`, `ch_liveops_rollback_save_compat`, `ch_steam_ai_content_disclosure` (look up with `scripts/qr.py --id` or `--neighbors`).

### Wave 15 challenge nodes (3)

Merged from the Wave 15 research streams (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **The MonoGame Android splash or loading background is distorted on some screens** (`fm_monogame_android_splash_background_stretched_fitxy`; engine monogame; platforms mobile; code type csharp; game types any)
  - Symptom: My loading screen background is stretched on some Android devices.
  - Fix: The splash image scale type fitXY stretches the image to the screen. Use centerInside so the image keeps its aspect ratio and fits inside the screen, and set the SplashTheme accordingly.
  - Root cause: A scale type that fills both dimensions ignores the image aspect ratio, so screens with different ratios distort it.
  - Self-check (runtime): Launch on devices or emulators with different aspect ratios and compare the splash proportions. Pass when: The splash keeps its aspect ratio on every screen.
  - Sources: https://community.monogame.net/t/how-to-prevent-background-from-distorting-when-using-syncaidius-android-load-screen-workaround/19197
- **A published MonoGame Windows build crashes on startup although the normal build runs** (`fm_monogame_published_windows_build_crashes_on_startup`; engine monogame; platforms pc; code type csharp; game types any)
  - Symptom: The game runs from the build output, but the published Windows build crashes at startup.
  - Fix: Check that the publish configuration matches the configuration you tested. One reply advises building installers from the normal output directory instead of dotnet publish, because publish optimization can exclude assemblies needed through reflection. Make sure the required .NET runtime is included or installed.
  - Root cause: A distribution build can differ from the tested build in configuration or trimming, so it can fail even when the tested build works.
  - Self-check (build): Launch the exact package that will be distributed on a clean machine. Pass when: The distributed package starts and runs.
  - Sources: https://community.monogame.net/t/startup-crash-with-the-published-windows-build/21442
- **An Android game is hidden in the store for tablets or other devices because a permission implies a hardware feature** (`fm_android_play_filters_devices_by_implied_features`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: My game does not appear in the store on tablets, even though it should run there.
  - Fix: Google Play filters apps by the hardware features they use, declared with uses-feature. Permissions are for security and use uses-permission, but some permissions imply a feature: for example, requesting Bluetooth access implies the Bluetooth feature, and phone-state access implies telephony. Even with no uses-feature tags, Play infers features from declared permissions. If the feature is optional, declare it explicitly with android:required="false" (for telephony, android.hardware.telephony), and check at run time whether the feature exists before using it, because it is no longer guaranteed.
  - Root cause: Store device filtering is driven by required hardware features, and permissions can imply features, so an optional capability can silently exclude devices.
  - Self-check (build): Inspect the merged manifest and the store device catalogue for implied required features. Pass when: Every optional feature is declared with required false, and supported device types are not filtered out.
  - Sources: https://gamedev.stackexchange.com/q/112865

### Wave 16 challenge nodes (3)

Merged from verified local-triage drafts (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Cocos hot-update check does nothing the second time in one session** (`fm_cocos_assetsmanager_second_checkupdate_ignored`; engine cocos; platforms mobile; code type cpp; game types any)
  - Symptom: After cancelling a detected hot update, checking again without restarting the game does nothing.
  - Fix: The reporter patched the engine so that a check made while _updateState is UP_TO_DATE downloads the version information again instead of returning early.
  - Root cause: An update manager that latches its state after one check will refuse or short-circuit later checks in the same session.
  - Self-check (runtime): Run checkUpdate, cancel, then run checkUpdate again in the same session. Pass when: The second check fetches the version again.
  - Sources: https://forum.cocos.org/t/topic/102334
- **Cocos jsb.fileUtils.removeDirectory fails without a trailing slash** (`fm_cocos_removedirectory_needs_trailing_slash`; engine cocos; platforms mobile; code type js_ts; game types any)
  - Symptom: removeDirectory returns false and the hot-update folder is not removed.
  - Fix: Pass an absolute path that ends with a forward slash, such as remote-asset/.
  - Root cause: File-system helpers that expect a directory path can reject paths without the trailing separator.
  - Self-check (runtime): Create a test folder, remove it with removeDirectory, and check the return value. Pass when: removeDirectory returns true and the folder is gone.
  - Sources: https://forum.cocos.org/t/topic/39566
- **Unity Android app icon appears inside a white circle or border** (`fm_unity_android_adaptive_icon_white_border`; engine unity; platforms mobile; code type none; game types any)
  - Symptom: When targeting Android API 26 or higher, the app icon shows up inside a white circle.
  - Fix: In Unity Player Settings for Android, set the Adaptive icon with an opaque background layer and a foreground layer with alpha, keeping the foreground art within the central two-thirds.
  - Root cause: Android's adaptive icons are composed from separate background and foreground layers, so a single legacy icon is padded by the launcher.
  - Self-check (runtime): Install the build on an Android 8 or newer device and inspect the launcher icon. Pass when: The icon fills the launcher mask without a white border.
  - Sources: https://gamedev.stackexchange.com/q/162091, https://gamedev.stackexchange.com/q/149713

### Wave 17 challenge nodes (1)

Merged from verified local-triage drafts (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Cocos2d-x Lua game shows a black screen on 64-bit Android 11** (`fm_cocos2dx_lua_android11_arm64_black_screen_luajit_32bit`; engine cocos; platforms mobile; code type unknown; game types any)
  - Symptom: A cocos2d-x Lua 3.17.2 game shows a black screen on Android 11 phones when built with arm64-v8a and target SDK 30; Android 10 phones and armeabi-v7a builds are fine, and C++ projects are fine.
  - Fix: Replace the LuaJIT library with a 64-bit compatible build and make sure the compiled Lua bytecode is also 64-bit.
  - Root cause: The LuaJIT library or bytecode in use was not compatible with 64-bit builds.
  - Self-check (build): Build with arm64-v8a and target SDK 30 and launch on an Android 11 device. Pass when: The game starts and renders normally.
  - Sources: https://forum.cocos.org/t/topic/116060

### Wave 19 challenge nodes (18)

Merged from verified local-triage drafts (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Cocos2d-x game updated for iOS 6 does not attach its view controller correctly** (`fm_cocos2dx_ios6_root_view_controller_not_set`; engine cocos; platforms mobile; code type cpp, swift_objc; game types any)
  - Symptom: Updating a full-screen Cocos2d-x game for iOS 6 and the taller iPhone screen needs the window setup changed.
  - Fix: In didFinishLaunching, compare the system version with 6.0. On iOS 6 or later call [window setRootViewController:viewController]; on iOS 5 or earlier use [window addSubview:viewController.view].
  - Root cause: iOS 6 changed how the root view controller is attached to the window.
  - Self-check (build): Launch on iOS 6 and on an older iOS version. Pass when: The game view appears correctly on both.
  - Sources: https://gamedev.stackexchange.com/q/37600
- **Unity iOS builds cannot be started directly from the command line** (`ch_unity_ios_command_line_build_with_executemethod`; engine unity; platforms mobile; code type csharp; game types any)
  - Symptom: An automated build on a Mac needs to produce the Unity iOS project without using the editor UI.
  - Fix: Write an editor C# script with a static method that switches the build target to iPhone and calls BuildPipeline.BuildPlayer, and run it from the command line with -executeMethod.
  - Root cause: The Unity command line does not build iOS directly, so a script method must be executed.
  - Self-check (build): Run Unity in batch mode with -executeMethod pointing at the build method. Pass when: The iOS Xcode project is produced.
  - Sources: https://gamedev.stackexchange.com/q/62623
- **Unity Android build fails with a Gradle error** (`fm_unity_android_gradle_build_error_stale_cache`; engine unity; platforms mobile; code type csharp; game types any)
  - Symptom: Building for Android in Unity 2019.1.6 fails with a Gradle build error.
  - Fix: Check and update the JDK and SDK paths in Unity, install the SDK build tools, and delete the local Gradle cache folder so it is downloaded again.
  - Root cause: A corrupted or incompatible local Gradle cache or SDK/JDK configuration.
  - Self-check (build): Rebuild for Android after clearing the cache. Pass when: The Gradle build succeeds.
  - Sources: https://gamedev.stackexchange.com/q/173524
- **SDL2 native code never starts on Android** (`fm_android_sdl2_native_main_never_called_without_sdlactivity`; engine android; platforms mobile; code type java_kotlin, cpp; game types any)
  - Symptom: Native code that calls SDL_CreateWindow and SDL_Init works on Windows but is never entered from the Android Java app.
  - Fix: Make the Java activity extend SDLActivity, and compile SDL_android_main.c with the native library so nativeInit runs SDL_main.
  - Root cause: The Java activity did not extend SDLActivity, so SDL's native entry point was never called.
  - Self-check (build): Launch the Android app. Pass when: SDL_main runs and the SDL window is created.
  - Sources: https://gamedev.stackexchange.com/q/110352
- **LibGDX texture fails to load because the file path is wrong** (`fm_libgdx_texture_file_path_relative_to_working_directory`; engine libgdx; platforms pc, mobile, web; code type java_kotlin; game types any)
  - Symptom: Drawing sprites in LibGDX throws a file loading exception for the texture.
  - Fix: Make the path relative to the working directory, including the subfolder the file is in, and print the absolute path at runtime to check where the game is looking.
  - Root cause: The path given to the Texture constructor does not match where the file is relative to the working directory.
  - Self-check (runtime): Load the texture and log the resolved absolute path. Pass when: The texture loads without an exception.
  - Sources: https://gamedev.stackexchange.com/q/26211
- **LibGDX Android APK export duplicates the assets folder** (`fm_libgdx_android_project_linked_to_desktop_duplicates_assets`; engine libgdx; platforms mobile; code type java_kotlin; game types any)
  - Symptom: Exporting the Android APK includes a second copy of the assets folder.
  - Fix: Split the project into a shared module for code and base libraries, a desktop module with its linked assets and desktop libraries, and an Android module with the Android activity and the original assets.
  - Root cause: The Android project linked against the desktop project, so the export copied the desktop project's linked assets folder too.
  - Self-check (build): Export the APK and list its contents. Pass when: The assets folder appears only once.
  - Sources: https://gamedev.stackexchange.com/q/27598
- **LibGDX main class does not initialize on the Android launcher** (`fm_libgdx_android_gdx_jar_not_in_libs_folder`; engine libgdx; platforms mobile; code type java_kotlin; game types any)
  - Symptom: The LibGDX game fails to start on an Android device.
  - Fix: Put gdx.jar in a folder named exactly libs in the Android project.
  - Root cause: gdx.jar was not in the Android project's libs folder, so it was missing at runtime.
  - Self-check (build): Install and launch on the device. Pass when: The game starts.
  - Sources: https://gamedev.stackexchange.com/q/25945
- **Cocos2d-x Windows project fails to build when imported to Android** (`fm_cocos2dx_android_library_names_case_mismatch`; engine cocos; platforms mobile; code type cpp; game types any)
  - Symptom: A Cocos2d-x project from Windows fails to link on Android.
  - Fix: Rename the libraries to the names the Android build expects, for example cocos2dx to cocos2d and CocosDenshion to cocosdenshion.
  - Root cause: Library names did not match the Android build, which is case-sensitive.
  - Self-check (build): Build the Android project. Pass when: The libraries link.
  - Sources: https://gamedev.stackexchange.com/q/25814
- **Android ndk-build fails on a standard header used by glm** (`fm_android_ndk_glm_fails_missing_limits_default_stl`; engine android; platforms mobile; code type cpp; game types any)
  - Symptom: An NDK build that includes glm fails because <limits> is not found, even though glm.hpp itself is found.
  - Fix: Add APP_STL := gnustl_static to Application.mk, or another full C++ runtime listed in the NDK C++ support document.
  - Root cause: The default NDK C++ runtime is stripped down and lacks standard library headers such as <limits>.
  - Self-check (build): Rebuild with the full C++ runtime selected. Pass when: The standard headers are found and the build succeeds.
  - Sources: https://gamedev.stackexchange.com/q/47128
- **Unity FAT Android APK is twice the size of an ARMv7 APK** (`ch_unity_android_split_armv7_x86_apks_by_version_code`; engine unity; platforms mobile; code type csharp; game types any)
  - Symptom: Selecting FAT (ARMv7 + x86) instead of ARMv7 doubles the APK size.
  - Fix: Publish separate ARMv7 and x86 APKs with the same package name, give the x86 APK a higher versionCode than the ARM APK, and upload both in the Google Play Console.
  - Root cause: not stated
  - Self-check (build): Upload both APKs and check the delivered APK per device type. Pass when: Each device gets its matching APK.
  - Sources: https://gamedev.stackexchange.com/q/116027
- **Unity Android Gradle build fails with Invalid command android** (`fm_unity_android_invalid_command_android_old_sdk_tools`; engine unity; platforms mobile; code type csharp; game types any)
  - Symptom: Building for Android with Gradle fails with 'Invalid command android' and 'Unable to list target platforms'.
  - Fix: Update Unity to a patched release: 5.4.5p2, 5.5.3p3, 5.6.0p3 or 2017.1 beta 5 or later, which fixes building with the newer Android SDK.
  - Root cause: A known bug in older Unity versions that broke with the newer Android SDK tools.
  - Self-check (build): Build for Android after updating Unity. Pass when: The build succeeds without downgrading the SDK.
  - Sources: https://gamedev.stackexchange.com/q/142688
- **Unity Remote for Android does not connect** (`fm_unity_remote_android_sdk_path_not_detected`; engine unity; platforms mobile; code type csharp; game types any)
  - Symptom: Unity Remote 5 on an Android phone does not work with the editor.
  - Fix: In Edit > Preferences > External Tools, manually set the Android SDK path to the SDK installed with Unity, close the editor, open Unity Remote on the connected phone, then reopen the project.
  - Root cause: The editor did not pick up the Android SDK path automatically.
  - Self-check (runtime): Reconnect Unity Remote after setting the path. Pass when: The phone shows the game view.
  - Sources: https://gamedev.stackexchange.com/q/174728
- **Cocos Creator 2.3.1 Mac build reports a missing prefab** (`fm_cocos_creator_mac_build_prefab_missing_resave`; engine cocos; platforms pc; code type js_ts; game types any)
  - Symptom: On the Mac version of Cocos Creator 2.3.1, building fails saying a prefab is missing, although it is still in the resources folder. Version 2.3.0 built fine.
  - Fix: Open and re-save the prefab file, then build again.
  - Root cause: not stated
  - Self-check (build): Rebuild after re-saving the prefab. Pass when: The build succeeds.
  - Sources: https://forum.cocos.org/t/2-3-1-mac-2-3-0-bug/89772
- **Cocos Creator 3.6.1 build shows a black screen on Android and iOS** (`fm_cocos_creator_mobile_black_screen_auto_atlas`; engine cocos; platforms mobile; code type js_ts; game types any)
  - Symptom: A Cocos Creator 3.6.1 project builds but shows a black screen on Android and iOS, with an error reading 'packs' of undefined. Enabling all modules and clearing caches did not help.
  - Fix: Delete the auto-atlas that was added recently and rebuild.
  - Root cause: A recently added auto-atlas caused the failure; the reporter suspected its sibling folder of DragonBones animation files but did not confirm this.
  - Self-check (build): Rebuild and run on a phone after removing the auto-atlas. Pass when: The game renders.
  - Sources: https://forum.cocos.org/t/topic/140907
- **Unity cannot find the Android SDK installed by Android Studio** (`ch_unity_find_android_studio_sdk_folder`; engine unity; platforms mobile; code type none; game types any)
  - Symptom: A Unity Android build needs the Android SDK folder, which is hard to find.
  - Fix: Look in the hidden AppData folder on Windows, which can be opened by typing %appdata% in Explorer, or the default SDK folder on other systems, then enter the SDK path in Unity under Edit > Preferences > External Tools.
  - Root cause: The SDK installed by Android Studio is in a hidden folder that Unity does not always detect.
  - Self-check (build): Build for Android after setting the SDK path. Pass when: Unity finds the SDK and builds.
  - Sources: https://gamedev.stackexchange.com/q/93209
- **Cocos Creator 2D WeChat mini game build packages 3D resources** (`fm_cocos_creator_2d_wechat_build_includes_3d_resources`; engine cocos; platforms mobile, web; code type js_ts; game types any)
  - Symptom: A 2D project built for WeChat mini games includes 3D resources.
  - Fix: In the build settings, check the 3D module option and then uncheck it again, which refreshes the setting. A later version was planned to fix it.
  - Root cause: not stated
  - Self-check (build): Rebuild after toggling the 3D module. Pass when: The package no longer contains 3D resources.
  - Sources: https://forum.cocos.org/t/topic/158443
- **Cocos Creator 3.8.6 Android build fails after Gradle upgrade** (`fm_cocos_creator_android_build_gradle_plugin_version_mismatch`; engine cocos; platforms mobile; code type js_ts; game types any)
  - Symptom: Packaging for Android fails; Gradle had been upgraded to 8.2.1 because compileSdk was 34, and the gradle properties did not set the NDK version.
  - Fix: For the working setup reported (Cocos Creator 3.8.5, API 33, NDK 23), set the Android Gradle plugin version to 8.0.2 in the project settings and in build.gradle, then build again.
  - Root cause: The Gradle plugin version did not match the project's Android configuration.
  - Self-check (build): Build the Android project after setting the plugin version. Pass when: The build succeeds.
  - Sources: https://forum.cocos.org/t/topic/165956
- **Cocos Creator 3.8.1 project build fails to resolve engine files** (`fm_cocos_creator_build_fails_when_started_from_dashboard`; engine cocos; platforms pc; code type none; game types any)
  - Symptom: Building a Cocos Creator 3.8.1 project fails with an error that it could not resolve an engine module.
  - Fix: Do not start the editor from Cocos Dashboard; start Cocos Creator directly as administrator.
  - Root cause: When launched from Cocos Dashboard, the subprocess could not inherit the needed permission token.
  - Self-check (build): Build after starting the editor directly. Pass when: The build succeeds.
  - Sources: https://forum.cocos.org/t/topic/167688

### Wave 20 challenge nodes (9)

Added by Wave 20 thin-coverage research (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **GDevelop one-click iOS packaging fails with an archive error** (`ch_gdevelop_ios_packaging_certificate_setup_and_opaque_icon`; engine gdevelop; platforms mobile; code type visual_scripting; game types any)
  - Symptom: One-click packaging for the iOS App Store fails with ARCHIVE FAILED and Command failed with exit code 65: xcodebuild, and the log also mentions CocoaPods.
  - Fix: Check the certificate and provisioning profile setup first; the project owner said the failure was the certificate setup, not CocoaPods. Follow the documented process, including the certificate signing request downloaded from GDevelop rather than one made with OpenSSL, and choose the correct iOS distribution option. Also make sure app icon images are fully opaque, because the build fails if icons are transparent.
  - Root cause: The visible CocoaPods messages hid the real signing problem, and a later failure came from a transparent icon.
  - Self-check (build): Run the iOS one-click packaging and read the full log for signing and icon errors. Pass when: The iOS archive completes.
  - Sources: https://github.com/4ian/GDevelop/issues/7784, https://github.com/4ian/GDevelop/issues/7786
- **A GameMaker GX.games YYC zip build stays on Downloading when hosted on itch.io** (`ch_gamemaker_gx_yyc_zip_stuck_downloading_on_itch`; engine gamemaker; platforms web; code type none; game types any)
  - Symptom: A GX.games YYC build packaged as a zip and uploaded to itch.io as a browser game stays on the Downloading screen forever. The VM export works.
  - Fix: Update to LTS 2026.1, where this was fixed. The zip used the wrong names for the main html and js files: the packaged index.html was missing parts that runner.html contained. A community workaround renamed runner.html to index.html and rebuilt runner-sw.js as runner.js.
  - Root cause: The YYC zip package referenced html and js files that did not match the files it shipped.
  - Self-check (build): Upload the YYC zip to the target host and start the game. Pass when: The game loads past the Downloading screen.
  - Sources: https://github.com/YoYoGames/GameMaker-Bugs/issues/15683, https://github.com/YoYoGames/GameMaker-Bugs/issues/11422
- **GameMaker browser exports play no audio at the start** (`ch_gamemaker_browser_audio_silent_until_interaction`; engine gamemaker; platforms web; code type none; game types any)
  - Symptom: In browser exports, audio groups play no music or sound effects; sometimes changing rooms starts some audio.
  - Fix: Browsers do not allow audio until the player interacts, such as clicking the game area. Start or restart audio after that interaction. The manual mentioned only HTML5, and staff agreed it should also mention GX.games and anything running in a web browser.
  - Root cause: Browser autoplay rules block audio before a user gesture.
  - Self-check (runtime): Load the browser build and listen before and after clicking the game. Pass when: Audio plays after the first interaction.
  - Sources: https://github.com/YoYoGames/GameMaker-Bugs/issues/12498
- **GameMaker iOS archive uses a different version than Game Options** (`ch_gamemaker_ios_archive_version_overrides_build_number`; engine gamemaker; platforms mobile; code type none; game types any)
  - Symptom: When distributing an iOS app with the Archive feature, the version number does not match the build number set in Game Options.
  - Fix: Update to a release with the fix, verified in the 2024.800 beta and later picked to LTS 2022.0.3.78. The short version number in the plist used the wrong entry from the IDE, and Xcode favored that plist value over the value shown in the Xcode IDE.
  - Root cause: The generated plist carried a wrong short version entry that overrode the intended build number.
  - Self-check (build): Archive the iOS build and compare the version in the archive with Game Options. Pass when: The archived version matches the intended build number.
  - Sources: https://github.com/YoYoGames/GameMaker-Bugs/issues/5676
- **Google Play rejects a GameMaker Android bundle for a conflicting content provider authority** (`ch_gamemaker_android_fileprovider_authority_conflict`; engine gamemaker; platforms mobile; code type none; game types any)
  - Symptom: Uploading the Android App Bundle fails with: Please remove conflicting items from the manifest and try again. Another developer is using the following content provider authority: .fileprovider. GameMaker 2024.6.
  - Fix: In 2024.6, update the extension's manifest to use the GameMaker package macro for the Android package name instead of the Gradle applicationId macro. From the 2024.800 betas, external Gradle and Android Studio macros are expanded as expected.
  - Root cause: The extension used a Gradle macro that the build did not expand, leaving a generic authority that collided.
  - Self-check (build): Upload the built bundle to the store console. Pass when: The upload is accepted without the fileprovider conflict.
  - Sources: https://github.com/YoYoGames/GameMaker-Bugs/issues/6534
- **A sideloaded libGDX Android app crashes at launch when native libraries are missing** (`ch_libgdx_android_missing_natives_crash_on_launch`; engine libgdx; platforms mobile; code type java_kotlin; game types any)
  - Symptom: An Android install that lacks the native libraries, for example an APK extracted for one architecture and sideloaded, crashes with ExceptionInInitializerError before app code can show a message.
  - Fix: Publish as an Android App Bundle or offer a universal APK for sideloading. A library change moved native loading out of the static initializer (pull request 6590, merged 2021-07-07). A reported workaround used a plain launcher Activity that loads natives and starts the game Activity, showing an error message if loading fails.
  - Root cause: Natives were loaded in a static initializer, so a failure happened before any app code could catch it.
  - Self-check (runtime): Install a package missing natives on a test device and launch it. Pass when: The app shows an error instead of crashing immediately, or the distributed package always contains natives.
  - Sources: https://github.com/libgdx/libgdx/issues/5795, https://github.com/libgdx/libgdx/pull/6590
- **A libGDX Android release build crashes at startup only with R8** (`ch_libgdx_r8_release_crash_poolmanager`; engine libgdx; platforms mobile; code type java_kotlin; game types any)
  - Symptom: After upgrading to libGDX 1.14.0, Android release builds crash at startup with ExceptionInInitializerError caused by Attempt to add pool with already existing class in PoolManager.addPool. Debug builds work, and 1.13.1 was stable.
  - Fix: Update to libGDX 1.14.1, where this was fixed. A maintainer noted 1.14.0 did not support R8 full mode out of the box and needed custom rules.
  - Root cause: R8 optimization changed classes in a way that made the pool manager see a duplicate pool class.
  - Self-check (build): Build and launch the minified release build on a device. Pass when: The release build starts without the PoolManager error.
  - Sources: https://github.com/libgdx/libgdx/issues/7738
- **A headset browser says WebXR is not supported when loading from a local network server** (`ch_webxr_requires_https_except_localhost`; engine web; platforms web, vr; code type js_ts; game types vr_interaction)
  - Symptom: A WebXR sample served from a laptop with a plain HTTP server and opened on a Quest 3 over the local network shows that the browser does not support WebXR.
  - Fix: Serve WebXR over HTTPS. WebXR requires HTTPS unless the page comes from a localhost origin.
  - Root cause: WebXR is limited to secure contexts.
  - Self-check (runtime): Open the page on the headset over HTTPS and check WebXR support. Pass when: The page reports WebXR support and can start a session.
  - Sources: https://github.com/immersive-web/webxr-samples/issues/186
- **An iOS game adds an explicit quit button** (`ch_ios_apps_should_not_add_quit_button`; engine ios; platforms mobile; code type unknown; game types any)
  - Symptom: A developer wants to add a quit button to an iOS game.
  - Fix: Do not add an explicit quit button. The iOS guidelines encourage never quitting programmatically and always being ready to stop when the user leaves the app; a quit button may risk rejection and wastes limited screen space.
  - Root cause: iOS expects apps to handle being suspended or stopped by the system rather than quitting themselves.
  - Self-check (static): Review the UI for a quit or exit button on iOS. Pass when: No quit button is shown on iOS.
  - Sources: https://gamedev.stackexchange.com/q/17709

### Wave 24 challenge nodes (12)

Added by Wave 24 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **DataStore storage fills up, and compressing data yourself does not help** (`ch_roblox_datastore_storage_limit_and_precompression`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A game approaches its DataStore storage limit, or stores pre-compressed strings expecting to save space.
  - Fix: Keep stored data small, and do not pre-compress it: data stores compress automatically, and pre-compression adds CPU cost and may reduce compression. Remember deleted data stores still count toward usage during retention.
  - Root cause: Storage is limited per game to 500 MB plus 1 MB per lifetime user, measured on the compressed size of the latest version of each key.
  - Self-check (measure): Track stored bytes per player and compare with 500 MB + 1 MB times lifetime users. Pass when: Usage stays well below the limit and data is stored uncompressed by the game.
  - Sources: https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud-services/data-stores/error-codes-and-limits.md

- **DataStore requests are dropped when a throttle queue fills** (`ch_roblox_datastore_queue_full_drops_requests`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Under heavy DataStore use, requests fail with error codes 301 to 306 saying the request was throttled and the queue was full.
  - Fix: Reduce request frequency by keeping player data in memory and saving on leave and shutdown, batch values into one key, and handle dropped requests instead of assuming they were queued.
  - Root cause: Throttled requests wait in queues of at most 30 requests each; once a queue is full, further requests are dropped. UpdateAsync uses both the read and write budgets.
  - Self-check (log): Log DataStore errors during a load test with many players joining and leaving. Pass when: No 301 to 306 queue-full errors occur.
  - Sources: https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/cloud-services/data-stores/error-codes-and-limits.md

- **Wally packages make folders built by Rojo non-archivable** (`fm_rojo_wally_package_sets_folders_not_archivable`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: Folders that come from a Wally package end up with Archivable set to false in rbxl or rbxm files built by Rojo, so cloning or saving them fails.
  - Fix: Update to Rojo 7.4.4 or later, or set Archivable back to true after building.
  - Root cause: The package contents carried Archivable false into the built instances.
  - Self-check (build): Build a project with Wally packages and check Archivable on package folders. Pass when: Package folders are archivable.
  - Sources: https://github.com/rojo-rbx/rojo/issues/957

- **rojo build turns off WeldConstraint.Enabled** (`fm_rojo_build_sets_weldconstraint_enabled_false`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: In Rojo 7.2.1, weld constraints generated by rojo build have Enabled set to false, while rojo serve keeps the value. Welded tools fall apart in the built place.
  - Fix: Update to Rojo 7.4.3 or later, where the problem no longer reproduces, and check welds in built places after upgrading.
  - Root cause: WeldConstraint.Enabled became non-serializable and its state moved to a State property, which the build path did not restore.
  - Self-check (build): Build the place and inspect WeldConstraint.Enabled on welded models. Pass when: Enabled matches the source model.
  - Sources: https://github.com/rojo-rbx/rojo/issues/645

- **array_union with a blank array returns the wrong result on GX.games** (`fm_gamemaker_gx_array_union_blank_array_wrong_result`; engine gamemaker; platforms web; code type none; game types any)
  - Symptom: On GX.games VM and YYC exports, array_union of [1, 2, 3, 4] with an empty array does not return the expected union.
  - Fix: Update to a runtime that includes the nightly fix, and test array functions on GX.games separately from desktop.
  - Root cause: not stated
  - Self-check (runtime): Call array_union with one empty array in a GX.games build. Pass when: The result equals the non-empty array.
  - Sources: https://github.com/YoYoGames/GameMaker-Bugs/issues/16631

- **Colyseus shuts down before async room disposal finishes** (`fm_colyseus_shutdown_before_async_dispose_finishes`; engine colyseus; platforms web, mobile; code type js_ts; game types multiplayer)
  - Symptom: When many rooms are active and onDispose is async, shutting down the server does not wait for all rooms to finish disposing. Redis keeps references to rooms that no longer exist, and data saved in onDispose can be lost.
  - Fix: Update to a version that waits for async disposal, and keep shutdown dependencies such as Redis open until every onDispose has resolved.
  - Root cause: Shutdown tracked a room count that was decremented before the async dispose resolved.
  - Self-check (runtime): Shut down a server with several rooms whose onDispose awaits a save, then inspect saved data and Redis. Pass when: Every room finished saving before dependencies closed.
  - Sources: https://github.com/colyseus/colyseus/issues/823

- **Redis presence subscriptions leak memory across Colyseus instances** (`fm_colyseus_redis_presence_subscription_leak`; engine colyseus; platforms web, mobile; code type js_ts; game types multiplayer)
  - Symptom: A Colyseus game leaked memory for months, but only after moving to multiple instances with Redis presence.
  - Fix: Make sure every presence subscription is unsubscribed, including subscriptions created inside the framework, and watch memory after scaling to multiple instances.
  - Root cause: Subscriptions on presence were not released, and circular references also held memory.
  - Self-check (measure): Run multiple instances with Redis presence under load and record heap size over hours. Pass when: Heap size stays stable.
  - Sources: https://github.com/colyseus/colyseus/issues/842

- **A new client receives empty or stale state after changes while the room had no clients** (`fm_colyseus_empty_room_state_changes_give_new_client_stale_state`; engine colyseus; platforms web, mobile; code type js_ts; game types multiplayer)
  - Symptom: In a room with autoDispose false, after the last client leaves and the state changes with no clients connected, the next client to join receives empty or stale state.
  - Fix: Update to @colyseus/core 0.17.37 or later.
  - Root cause: Changes made while no clients were connected were not included in the full state encoded for the next client.
  - Self-check (runtime): Join, leave, change state while empty, then join again and compare state. Pass when: The new client receives the current state.
  - Sources: https://github.com/colyseus/colyseus/issues/917

- **Host PlayerObject becomes null after despawning a transferred client player object** (`fm_unity_ngo_host_playerobject_null_after_despawn_transferred_object`; engine unity_ngo; platforms pc, mobile, console, vr; code type csharp; game types multiplayer)
  - Symptom: When a client player object spawned with SpawnAsPlayerObject and marked DontDestroyWithOwner is transferred to the host and later despawned, the host's own PlayerObject becomes null.
  - Fix: Update to NGO v2.11.1 or later, which includes the fix from pull request 3931.
  - Root cause: Despawning the transferred object cleared the host's player object reference because both were owned by the host.
  - Self-check (runtime): Transfer a client player object to the host, despawn it, and read the host's PlayerObject. Pass when: The host's PlayerObject is still valid.
  - Sources: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/3938

- **React-lua assigns a key to non-element children and errors on re-render** (`fm_react_lua_key_assigned_to_non_element_children`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: When a false or nil child from conditional rendering is followed by a table, React-lua assigns a key prop to that table, and a re-render can throw a misleading createTextInstance error. The same pattern works in ReactJS.
  - Fix: Update React-lua to the release with the fix, or avoid placing plain tables after conditional false children.
  - Root cause: updateFromMap lacked the check that skips children that are not React elements.
  - Self-check (runtime): Render a component with a conditional false child followed by a table child and force a re-render. Pass when: The re-render completes without error.
  - Sources: https://github.com/Roblox/react-lua/issues/5

- **ByteNet sendToAll arrives out of order relative to targeted sends** (`fm_bytenet_sendtoall_out_of_order_with_targeted_sends`; engine luau; platforms roblox; code type luau; game types multiplayer)
  - Symptom: When sendToAll is mixed with sendTo, sendToList or sendToAllExcept, messages sent with sendToAll can arrive before earlier targeted messages.
  - Fix: Send to all players by looping over Players:GetPlayers() and using the per-player send, so all messages share one path.
  - Root cause: sendToAll used a separate server send function from the targeted sends, so ordering between them was not preserved.
  - Self-check (runtime): Alternate targeted sends and sendToAll with sequence numbers and check the order received on each client. Pass when: Messages arrive in send order.
  - Sources: https://github.com/ffrostfall/ByteNet/issues/31

- **Setting patchRate to 0 stops Colyseus clock intervals and timeouts** (`fm_colyseus_patchrate_zero_stops_clock_timers`; engine colyseus; platforms web, mobile; code type js_ts; game types multiplayer)
  - Symptom: Setting patchRate = 0 to stop state patches also stops this.clock intervals and timeouts, so room timers never fire.
  - Fix: Do not use patchRate = 0 to pause timers; control timers separately, and update to a version where patchRate does not affect the clock.
  - Root cause: The room clock was driven by the patch interval, so a zero patch rate stopped it.
  - Self-check (runtime): Set patchRate to 0 and schedule a clock timeout and interval. Pass when: The timers fire.
  - Sources: https://github.com/colyseus/colyseus/issues/869

### Wave 26 challenge nodes (10)

Added by Wave 26 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Roblox pass free trial leaves players with permanent items or currency** (`fm_roblox_pass_free_trial_grants_permanent_benefits`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A player starts a free trial of a Roblox pass and keeps the pass's items, currency or unlocks after the trial ends or the pass is refunded.
  - Fix: Apply pass benefits from a live UserOwnsGamePassAsync() check whenever access matters, and do not save trial benefits. Before granting one-time permanent rewards, confirm permanent ownership with GetPassOwnershipAsync() and its Owned field.
  - Root cause: PromptGamePassPurchaseFinished reports purchaseSuccess true when a free trial starts, and UserOwnsGamePassAsync also returns true during a trial.
  - Self-check (runtime): In a Studio playtest, start a pass trial, end or expire it, and respawn the player while inspecting inventory, currency and saved data. Pass when: Temporary benefits disappear when access ends, and no permanent reward was granted for the trial.
  - Sources: https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/monetization/passes.md

- **Roblox asset copied to another game is missing or shows a different asset** (`fm_roblox_asset_rbxgameasset_breaks_in_other_game`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: An object moved from one Roblox game to another loads no image, or loads a different image with the same name.
  - Fix: Use rbxassetid references for assets that must work across multiple games, and reserve rbxgameasset for assets used only within the current game.
  - Root cause: rbxgameasset resolves a friendly asset name only within the current game.
  - Self-check (static): Scan the project for rbxgameasset:// strings before moving or publishing content to another game, and load each such asset in the destination. Pass when: Cross-game content contains only rbxassetid references, and every asset resolves to the intended file.
  - Sources: https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/assets/index.md

- **Roblox players still join an old server during a delayed restart** (`fm_roblox_restart_old_servers_still_accept_invites`; engine roblox; platforms roblox; code type luau; game types multiplayer)
  - Symptom: After a Roblox update starts a delayed server restart, some players still reach servers running the old version, or a player is interrupted mid-activity.
  - Fix: Restart only servers with outdated versions, listen for DataModel.ServerRestartScheduled, and use it to warn players, save progress or move them to updated servers at a suitable moment.
  - Root cause: A restart stops matchmaking from the Play button, but players can still enter the old server through invites, teleports or another user's profile.
  - Self-check (runtime): Simulate ServerRestartScheduled in a test and check that players receive the warning and that their data is saved before the restart time. Pass when: Saved progress is complete, and clients are directed to the updated version.
  - Sources: https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/projects/update-games.md

- **Publishing or restoring Roblox configs overwrites other configuration changes** (`fm_roblox_publish_configs_overwrites_target_game`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Copying Roblox configs from a development game to another game removes configs that existed only in the target, or restoring one config discards changes that were staged.
  - Fix: Compare the source and target config lists before using Publish As. Before restoring, record any staged changes, and test staged values in Studio before publishing.
  - Root cause: Publishing configs to another experience completely overwrites that experience's configs, and restoring a config discards existing staged changes.
  - Self-check (static): In the release check, diff the current target configs against the configs about to be published and list every key that would be removed or changed. Pass when: Every removed or changed key is an intended change, and no unintended staged change is lost.
  - Sources: https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/configs.md

- **Roblox live-event updates sent with MessagingService never reach some servers** (`fm_roblox_messaging_service_lost_live_event_updates`; engine roblox; platforms roblox; code type luau; game types multiplayer)
  - Symptom: Some Roblox servers miss a global announcement or live-event change broadcast through MessagingService.
  - Fix: Keep critical state in persistent or shared storage and use messages only as notifications. Send small identifiers and have servers read the current state on startup and periodically.
  - Root cause: MessagingService delivery is best effort and not guaranteed, and messages and topics have size and rate limits.
  - Self-check (runtime): Drop a message in a test and check that every server still reaches the correct state; measure the serialized size of each message type. Pass when: All servers converge on the stored state, and every message is within the size limit.
  - Sources: https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/MessagingService.yaml

- **Roblox localized interface fails when loading a player's translator** (`fm_roblox_translator_load_failure_breaks_localized_ui`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: On a poor connection, a Roblox game cannot load the player's translator, and dynamic interface text errors or disappears.
  - Fix: Load translators through a helper module that wraps GetTranslatorForPlayerAsync() and GetTranslatorForLocaleAsync() in pcall and falls back to the source language. Replace the current translator only when a language switch succeeds.
  - Root cause: Translator loading is an asynchronous network call that can occasionally fail because of connectivity problems.
  - Self-check (runtime): Mock a failed player translator and a failed fallback translator separately, then render the localized interface. Pass when: The interface shows source-language text or a defined fallback and raises no errors.
  - Sources: https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/localization/localize-with-scripting.md

- **GameMaker HTML5 game shows a white screen after switching to a broken runtime** (`fm_gamemaker_html5_runtime_obfuscation_white_screen`; engine gamemaker; platforms web; code type unknown; game types any)
  - Symptom: After updating GameMaker, HTML5 games, including a brand-new project with a sprite, showed a white screen and reference errors at startup because of obfuscation.
  - Fix: Update to GameMaker IDE v2024.14.2.213 with runtime v2024.14.2.256, where the fix was verified, or rebuild with a previously working runtime.
  - Root cause: The failure came from the GameMaker HTML5 runtime version itself rather than from the game's code.
  - Self-check (build): In CI, export a minimal HTML5 project containing a sprite and run it in a browser, collecting console errors. Pass when: The game starts with no uncaught reference errors.
  - Sources: https://github.com/YoYoGames/GameMaker-Bugs/issues/13261

- **Armory HTML5 export fails on sounds when the ffmpeg path is not set** (`fm_armory_html5_sound_export_missing_ffmpeg`; engine armory; platforms web; code type haxe; game types any)
  - Symptom: Exporting an Armory game to HTML5 converted only the first WAV sound to OGG and then failed because an expected MP3 file did not exist.
  - Fix: Set the path to the ffmpeg binary in Armory's preferences and export again.
  - Root cause: The HTML5 exporter could not perform the expected audio conversion because the ffmpeg path in preferences was unset, and the error did not name that cause.
  - Self-check (build): Export a scene with at least two WAV sounds to HTML5 and check that every sound file referenced by the exported data exists. Pass when: The export finishes without errors and every referenced audio file is present.
  - Sources: https://github.com/armory3d/armory_legacy/issues/2435

- **Colyseus game embedded in Discord cannot connect to a scaled server** (`fm_colyseus_discord_embedded_scaled_server_connection`; engine colyseus; platforms web; code type js_ts; game types multiplayer)
  - Symptom: A Colyseus client running inside a Discord Activity failed to connect when the server was scaled across processes using publicAddress.
  - Fix: Use colyseus.js 0.15.25 or later and pass a custom URL builder, or apply the same endpoint rewrite described in the issue, together with Discord's URL mappings.
  - Root cause: The embedded platform required proxied URLs. Mapping fixed the matchmaking HTTP requests, but the connection endpoints generated for scaled servers still needed rewriting.
  - Self-check (runtime): Launch the game inside the embedded host against a multi-process server and record matchmaking and WebSocket connection results. Pass when: Both matchmaking requests and the game connection succeed.
  - Sources: https://github.com/colyseus/colyseus/issues/707

- **MonoGame content build fails on older Linux systems because of a newer glibc requirement** (`fm_monogame_linux_content_build_glibc_requirement`; engine monogame; platforms pc; code type csharp; game types any)
  - Symptom: MonoGame 3.8.5-preview.6 could not build content on Steam Linux Runtime 3.0, which provides glibc 2.31.
  - Fix: Update to MonoGame 3.8.6 or later, where the content pipeline was built for the sniper runtime. Downgrading to 3.8.4.1 was a temporary workaround.
  - Root cause: The always-loaded texture path moved to a new native library, libmgpipeline.so, which had been built with a dependency on glibc 2.38.
  - Self-check (build): Inspect native libraries in the build with objdump -T for GLIBC symbol versions, and build content inside the oldest supported Linux environment. Pass when: No required glibc version exceeds the oldest supported system, and content builds successfully there.
  - Sources: https://github.com/MonoGame/MonoGame/issues/9412

### Wave 29 challenge nodes (4)

Added by Wave 29 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **An Armory Linux HashLink build shows a black screen because the binary runs away from its data folder** (`fm_armory_linux_hashlink_black_screen_binary_away_from_data`; engine armory; platforms pc; code type haxe; game types any)
  - Symptom: A published Linux HashLink build opens a black screen, and the log says the scene data could not be loaded.
  - Fix: Move the built binary into the linux-hl folder that contains the data folder, and run it from there.
  - Root cause: The build output is placed in a Release or Debug subfolder, but the runtime loads assets relative to the working folder, so it cannot find ./data/Scene.arm.
  - Self-check (runtime): Run the published Linux build and check the log for missing blob errors and that the scene renders. Pass when: The scene loads and renders from the published build.
  - Sources: https://github.com/armory3d/armory_legacy/issues/2949

- **A disabled Roblox badge cannot be earned** (`fm_roblox_disabled_badge_cannot_be_awarded`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Players never receive a badge even though the award code runs.
  - Fix: Enable the badge. A disabled badge is not shown on the game page and cannot be earned. Check IsEnabled from GetBadgeInfoAsync before awarding.
  - Root cause: The badge enabled setting controls whether players can earn it, independent of the award call.
  - Self-check (runtime): Read badge info for each awarded badge and check IsEnabled, then award it to a test player. Pass when: Enabled badges are awarded, and disabled badges are flagged before release.
  - Sources: https://create.roblox.com/docs/production/publishing/badges

- **Roblox deep link launch data is too large, not encoded, or trusted as authentic** (`fm_roblox_deeplink_launch_data_over_200_bytes_or_untrusted`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A deep link fails to carry its data, or the game trusts launch data that a user can edit.
  - Fix: URL-encode special characters, keep the decoded launch data at or below 200 bytes, store complex data as JSON and decode it on the server, and never put confidential data in launch data or trust it without validation.
  - Root cause: Launch data is fully visible in the URL and users can modify it, and decoded launch data cannot exceed 200 bytes.
  - Self-check (runtime): Open deep links with encoded data, data over 200 bytes, and modified data, and check how the server handles each. Pass when: Valid launch data arrives intact, oversized data is rejected or shortened, and modified data is validated.
  - Sources: https://create.roblox.com/docs/production/promotion/deeplinks

- **Roblox developer product purchases are handled with PromptProductPurchaseFinished instead of ProcessReceipt** (`fm_roblox_promptproductpurchasefinished_used_to_grant_products`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Developer products bought outside the game, or purchases whose prompt event is missed, are not granted reliably, and listed products can stop showing outside the game.
  - Fix: Grant developer products only in the MarketplaceService.ProcessReceipt callback: validate the user id, product id and status, grant the item when the receipt is open, and acknowledge only after granting. Do not use PromptProductPurchaseFinished to process purchases.
  - Root cause: ProcessReceipt is the callback that reads and acknowledges purchases, including purchases made outside the game, and Roblox checks it on an ongoing basis for listed products.
  - Self-check (runtime): Buy a developer product inside the game and from the game details page Store tab, and check each is granted once. Pass when: Every purchase is granted through ProcessReceipt and acknowledged after granting.
  - Sources: https://create.roblox.com/docs/production/monetization/developer-products

### Wave 31 challenge nodes (3)

Added by Wave 31 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **A Roblox badge image is cropped to a circle, so edge details and text are cut off** (`fm_roblox_badge_image_cropped_to_circle`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: Important details or text near the edges of a badge image disappear after upload.
  - Fix: Use a 512 x 512 template and keep important details inside the circular area. Also enable the badge: a disabled badge is not shown on the game page and cannot be earned.
  - Root cause: The upload trims and crops the badge image into a circular icon.
  - Self-check (runtime): Upload a badge image with markers near the corners and view the badge icon. Pass when: All important details remain visible inside the circle.
  - Sources: https://create.roblox.com/docs/production/publishing/badges

- **Repeating words in a Roblox game name or description can demote the game** (`fm_roblox_repeated_keywords_can_demote_game`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A name or description repeats keywords to attract search, and the game is demoted.
  - Fix: Keep the name consistent and do not repeat keywords or add irrelevant keywords. Frequent renaming also makes the game harder to find by a previous name.
  - Root cause: Repeated words or phrases in the name or description may result in demotion.
  - Self-check (runtime): Review the name and description for repeated keywords before publishing. Pass when: The name and description describe the game without repeated keyword stuffing.
  - Sources: https://create.roblox.com/docs/production/publishing/publish-games-and-places

- **Younger Roblox early testers cannot preview a game above their allowed maturity rating** (`fm_roblox_early_testers_blocked_by_maturity_rating`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: An invited early tester cannot open the preview. Testers under 16 cannot preview a game rated above the maturity rating their parent allows, and testers under 18 cannot preview a Restricted game.
  - Fix: Check the game maturity rating and the tester age before inviting early testers, and tell testers if the rating blocks the preview.
  - Root cause: Early tester previews still apply content maturity limits by age.
  - Self-check (runtime): Invite testers under 16 and under 18 to a preview with a higher or Restricted rating, and record who can enter. Pass when: Only testers allowed by the maturity rating can open the preview.
  - Sources: https://create.roblox.com/docs/production/publishing/publish-games-and-places

### Wave 33 Thin-Coverage Challenge Playbook & Micro-Insights

#### Roblox paid random items violate policy without PolicyService gating, 100% odds disclosure, and ad-reward ban (`ch_roblox_paid_random_items_policy_odds_ad_ban`)
- **Symptom:** A Roblox experience gets moderated or blocked in restricted regions (e.g. Belgium/Netherlands/UK) due to undisclosed odds, un-gated paid randomness, or ad-gated random rewards.
- **Fix:** Call `PolicyService:GetPolicyInfoForPlayerAsync(player)` on join and disable all paid random generators (including paid shop refreshes and paid-chain random bonuses) when `ArePaidRandomItemsRestricted` is true (and paid trading when `IsPaidItemTradingAllowed` is false). Before purchase, display every outcome with percentages summing to exactly 100%, update odds dynamically for pity/non-duplicate pools, ensure every outcome is usable, and NEVER grant random rewards for watching video ads.
- **Micro-insights:**
  - Per Roblox Paid Random Items Policy (and Protocol 26 `textbook/platform-rules/roblox.md`), paid shop refreshes and purchase chains ending in a 'free' random item count as paid random items.
  - Random rewards for watching video ads are prohibited by Roblox Advertising Standards even though no Robux is spent.
  - A bare `(i)` icon is not sufficient disclosure—use a visible pre-purchase 'Info' or 'Details' popup showing all outcomes and exact odds.
- **Self-check (static):** Audit every Robux and ad-reward flow: assert `PolicyService:GetPolicyInfoForPlayerAsync` gates all random paid items, verify displayed odds sum to 100.00%, and fail if any ad-reward grants a random outcome.
- **Sources:** [1](https://create.roblox.com/docs/production/monetization/paid-random-items)

#### Roblox MarketplaceService.ProcessReceipt double-grants or drops Developer Product purchases without idempotent receipt persistence (`ch_roblox_processreceipt_idempotent_grant`)
- **Symptom:** Players either pay Robux and lose their item after a server crash, or receive the same currency pack multiple times across rejoins.
- **Fix:** Assign `MarketplaceService.ProcessReceipt` once in a single server script, check a persisted `PurchaseId` ledger inside `DataStore:UpdateAsync` before granting, return `NotProcessedYet` if the `UpdateAsync` fails, and return `PurchaseGranted` ONLY after the grant + `PurchaseId` are durably committed.
- **Micro-insights:**
  - Only ONE `ProcessReceipt` callback can exist per Roblox server; assigning it in a second script silently overwrites the first.
  - Roblox retries unprocessed receipts for up to 3 days before refunding the buyer if `PurchaseGranted` is never returned.
- **Self-check (runtime):** Invoke the `ProcessReceipt` handler twice with the identical `PurchaseId` in a Studio test and assert the player's balance increments exactly once and both calls return `PurchaseGranted`.
- **Sources:** [1](https://create.roblox.com/docs/production/monetization/developer-products)

#### Roblox custom UI text boxes or unfiltered player strings violate chat moderation guidelines (`ch_roblox_textchatservice_filtering_age_compliance`)
- **Symptom:** User-created signs, pet names, or custom chat messages bypass Roblox's safety filter or display raw unfiltered strings to minors.
- **Fix:** Use `TextChatService` for all in-experience chat, filter every persisted or broadcast user-editable string on the server via `TextService:FilterStringAsync` (calling `GetNonChatStringForBroadcastAsync` or per-recipient `GetNonChatStringForUserAsync`), and never filter on the client or display unfiltered fallback text if filtering errors.
- **Micro-insights:**
  - Per Roblox Chat System Guidelines (`create.roblox.com/docs/chat/guidelines`), even 'Quick Words' or preset phrases must not allow players to assemble bypass profanity or PII.
  - Developer-authored static strings do not require runtime filtering, but ANY string concatenated with user input does.
- **Self-check (static):** Scan all RemoteEvents accepting string arguments from clients and assert every string shown to other players passes through `TextChatService` or `TextService:FilterStringAsync` on the server.
- **Sources:** [1](https://create.roblox.com/docs/chat/guidelines)

#### Unity NGO despawning a client-owned NetworkObject triggers null NetworkVariableDeltaMessage send (`ch_unity_ngo_client_owned_despawn_delta_null`)
- **Symptom:** Console floods with null-reference exceptions on `NetworkVariableDeltaMessage` right after a client-owned projectile or pickup is destroyed by the server.
- **Fix:** Guard client-side `NetworkVariable` writes with `if (!IsSpawned || !IsOwner) return;`, stop local mutation coroutines inside `OnNetworkDespawn()`, and stay on an NGO release containing the fix for #2136.
- **Micro-insights:**
  - Tracked in Unity-Technologies/com.unity.netcode.gameobjects#2136.
  - Always pair `OnNetworkSpawn` subscriptions with teardown in `OnNetworkDespawn`, not only `OnDestroy`.
- **Self-check (runtime):** In a 2-peer NGO test, mutate a client-owned `NetworkVariable` every tick while the server despawns the object; assert zero null-reference exceptions on either peer.
- **Sources:** [1](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/2136)

#### Unity NGO ownership transfer fires spurious NetworkVariable OnValueChanged callbacks (`ch_unity_ngo_ownership_change_spurious_onvaluechanged`)
- **Symptom:** Handing off a shared object (ball, vehicle, weapon) triggers duplicate sound effects, VFX, or state transitions from `OnValueChanged`.
- **Fix:** Make every `OnValueChanged(prev, next)` callback idempotent and early-return when `prev.Equals(next)`, and test ownership handoff with mixed `NetworkVariableWritePermission` settings.
- **Micro-insights:**
  - Documented in Unity-Technologies/com.unity.netcode.gameobjects#3054.
  - Idempotent `OnValueChanged` handlers also protect against late-join initial-state sync bursts.
- **Self-check (runtime):** Transfer ownership of a multi-variable `NetworkObject` back and forth 10 times without changing values and assert zero duplicate VFX/SFX triggers.
- **Sources:** [1](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/3054)

#### Unity NGO NetworkAnimator logs false errors on conditional triggered transitions to sub-state Exit (consider_but_test) (`ch_unity_ngo_networkanimator_exit_transition_false_error`)
- **Symptom:** Spawning networked characters spams `Debug.LogError` from `NetworkAnimator.ParseStateMachineStates` even though transitions work visually.
- **Fix:** Upgrade Unity Netcode for GameObjects to v2.11.0 or newer (where sub-state Exit transition parsing was addressed), or route conditional sub-state exits through an explicit transition state instead of directly to `Exit`.
- **Micro-insights:**
  - Tracked in Unity-Technologies/com.unity.netcode.gameobjects#3912; maintainer pointed to NGO v2.11.0 (kept as consider_but_test until verified on target project version).
- **Self-check (log):** Spawn a `NetworkAnimator` prefab using sub-state conditional Exit transitions and assert zero `ParseStateMachineStates` error logs.
- **Sources:** [1](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/3912)

#### bevy_replicon receives client messages before AuthorizedClient despite docs claiming they are ignored (`ch_bevy_replicon_authorized_client_unfiltered_messages`)
- **Symptom:** Server gameplay systems process `FromClient<M>` commands sent by newly connected clients before login/handshake authorization completes.
- **Fix:** Explicitly query `Query<(), With<AuthorizedClient>>` (and reject/ignore messages whose `from_client.client_id` lacks `AuthorizedClient`) in every server gameplay message handler, and upgrade to a `bevy_replicon` release fixing #806.
- **Micro-insights:**
  - Audited directly from source in simgine/bevy_replicon#806 (`server/message.rs` `receive` & `shared/message/client_message.rs` `receive_typed`).
  - Never rely on transport-layer docs alone for auth boundaries—enforce `AuthorizedClient` explicitly in gameplay systems.
- **Self-check (runtime):** Write an integration test that connects a client without inserting `AuthorizedClient`, sends a gameplay `FromClient<M>` message, and asserts the server rejects it.
- **Sources:** [1](https://github.com/simgine/bevy_replicon/issues/806)

#### bevy_replicon silently drops acknowledged buffered mutations when a newer update advances ConfirmHistory (`ch_bevy_replicon_buffered_mutation_confirm_history_loss`)
- **Symptom:** Under packet reordering or jitter, an infrequent component change (such as health or equipment) is silently lost on the client while the server believes it was acknowledged.
- **Fix:** Upgrade to a `bevy_replicon` version containing the fix for #797 (which preserves per-component mutation ordering against `ConfirmHistory`), and run packet-reordering fuzz tests on replicated gameplay components.
- **Micro-insights:**
  - Documented in simgine/bevy_replicon#797: acknowledging buffered mutations before they apply makes any subsequent `ConfirmHistory` skip permanent.
  - Simulated 5–10% packet reordering in local tests exposes this bug quickly, whereas clean localhost tests never trigger it.
- **Self-check (runtime):** Run a client-server test injecting out-of-order update + mutate packets for two distinct components on one entity and assert both components converge to server state.
- **Sources:** [1](https://github.com/simgine/bevy_replicon/issues/797)

#### bevy_replicon recursive despawn leaves stale Signatures and FixedUpdate misses ServerEvents on older Bevy (`ch_bevy_replicon_recursive_despawn_and_fixedupdate_events`)
- **Symptom:** Client logs `Entity despawned` errors on replicated resource removal, leaks stale `Signature` entries on parent despawn, or misses server events in `FixedUpdate`.
- **Fix:** Upgrade past `bevy_replicon` #800/#801 (and Bevy >= 0.12.1 for #86), avoid attaching unmatched `Signature` children beneath server-despawned parents without cleanup, and drain replicated events in `Update` into a fixed-step buffer when gameplay consumes them in `FixedUpdate`.
- **Micro-insights:**
  - Tracked across simgine/bevy_replicon#800, #801, and #86.
  - Buffering network events from `Update` into a `FixedUpdate` queue is a clean engine-agnostic pattern that prevents variable-vs-fixed timestep event drops.
- **Self-check (runtime):** Despawn a parent with an unmatched child and a replicated resource entity, and fire 20 server events while client FPS varies; assert zero despawn errors and 20/20 events processed.
- **Sources:** [1](https://github.com/simgine/bevy_replicon/issues/800) [2](https://github.com/simgine/bevy_replicon/issues/801) [3](https://github.com/simgine/bevy_replicon/issues/86)

#### Colyseus client.reconnect() fails with 'session expired' unless server enters allowReconnection() on unconsented drop (`ch_colyseus_reconnect_allowreconnection_session_expired`)
- **Symptom:** Players refreshing a browser tab or briefly switching Wi-Fi/cellular cannot rejoin their match and see `session expired`.
- **Fix:** In `onLeave(client, consented)` (or `onDrop` in Colyseus 0.17+), when `!consented`, `await this.allowReconnection(client, 20)` inside a `try/catch` to reserve the seat, persist `room.reconnectionToken` in `sessionStorage`, and explicitly close stale sockets on SPA navigation.
- **Micro-insights:**
  - Confirmed by maintainer in colyseus/colyseus#424: `client.reconnect()` only succeeds while the server is actively awaiting `allowReconnection`.
  - Colyseus 0.17+ (#893) adds `onDrop()` and automatic client-side reconnection on abnormal WebSocket closure.
- **Self-check (runtime):** Drop the client WebSocket unconsented (disable network for 3 s or reload tab), call `reconnect(token)`, and assert the player resumes their exact room entity and state.
- **Sources:** [1](https://github.com/colyseus/colyseus/issues/424) [2](https://github.com/colyseus/colyseus/issues/893)

#### Colyseus @colyseus/schema crashes getFullState on player join when a Schema field holds undefined (`ch_colyseus_schema_undefined_field_crashes_full_state_join`)
- **Symptom:** A Colyseus room runs fine with initial players, then crashes immediately when a late-joiner or reconnecting player requests full state.
- **Fix:** Initialize every nested `Schema` field to a valid instance (never `undefined`), use `map.delete(key)` / `array.splice(i, 1)` instead of assigning `undefined`, and validate full-state serialization in unit tests.
- **Micro-insights:**
  - Confirmed in colyseus/colyseus#561: `SchemaSerializer.getFullState` walks every schema slot on new client join and calls `assertInstanceType`.
  - Always include a late-joiner test after gameplay mutations in CI to catch schema-slot corruption.
- **Self-check (runtime):** Mutate room state (spawn/remove players and items), then connect a fresh late-joining client and assert `getFullState` succeeds with zero exceptions.
- **Sources:** [1](https://github.com/colyseus/colyseus/issues/561)

#### Colyseus MatchMaker RoomListingData client count can drift after rapid client reconnections (`ch_colyseus_matchmaker_roomlisting_client_count_drift`)
- **Symptom:** Server browser shows wrong player counts or blocks new players from joining a room that actually has open seats after reconnects.
- **Fix:** Keep `maxClients` headroom or compute authoritative player seats from `room.state.players.size` in custom metadata (`setMetadata`), unlock rooms explicitly when `clients.length < maxClients`, and upgrade to current Colyseus 0.16+/0.17+ releases.
- **Micro-insights:**
  - Reported in colyseus/colyseus#423; reconciling lobby UI counts with room metadata prevents ghost-full rooms.
  - Always pair `allowReconnection` timeouts with `this.unlock()` if a reserved seat expires.
- **Self-check (runtime):** Disconnect and reconnect 3 clients rapidly, then query `matchMaker.query()` and assert reported client count matches `room.clients.length`.
- **Sources:** [1](https://github.com/colyseus/colyseus/issues/423)

## Wave 36: Challenge Playbook & Micro-Insights

### Roblox post-update teleport storms exhaust low-CCU MemoryStore SortedMap SetAsync budgets, misdiagnosed as TeleportService throttling (`ch_roblox_update_teleport_storm_memorystore_sortedmap_throttle`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Right after publishing a major update (e.g., 100-300 CCU spiking to ~800 CCU), players cannot join or create lobbies and errors look like TeleportService rate limiting, while logs show MemoryStore SortedMap SetAsync throttling.
- **Fix:** Stop calling SortedMap:SetAsync on every player join/leave/state change; mark the server entry dirty in memory and flush at most once every 60 seconds on a heartbeat, plus one final write inside game:BindToClose().
- **Self-check (measure):** Instrument SortedMap:SetAsync call counts per server per minute under simulated rapid joins/leaves and assert <= 1 write/minute steady state. Pass when: ServerList SortedMap writes stay at <= 1/min per server with zero MemoryStore throttle errors.
- **Micro-insights:** MemoryStore write budgets scale with concurrent player count (CCU), making low-CCU games (100-300 CCU) especially vulnerable during update-driven server restarts. Exact cadence: dirty-flag + 60-second heartbeat flush + BindToClose final write cuts SortedMap writes by orders of magnitude. Roblox Creator Documentation: a request unit quota applies to all MemoryStoreService API calls, equal to 1000 + 120 times the number of concurrent users per minute, so the budget is smaller when fewer users are concurrent. The teleport-storm diagnosis and the 60-second flush cadence remain consider but test.
- **Official source note:** Roblox Creator Documentation: a request unit quota applies to all MemoryStoreService API calls, equal to 1000 + 120 times the number of concurrent users per minute, so the budget is smaller when fewer users are concurrent. The teleport-storm diagnosis and the 60-second flush cadence remain consider but test.
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased
- **Sources:** https://create.roblox.com/docs/cloud-services/memory-stores

### Roblox Manage Audience can stick on Final review in progress (>48h) after TextChatService approval, locking experience to 16+ (`ch_roblox_manage_audience_stuck_final_review_after_textchat`)
- **Platforms / Engine / Language:** roblox | `roblox` | none
- **Symptom:** More than 48 hours (up to 5+ days) after TextChatService review approval, Creator Hub Manage Audience still displays 'Final review in progress' and locks under-16 players out.
- **Fix:** Wait past the 48-hour window, verify the text-limit compliance warning has cleared, then file a Roblox DevForum Bug Report including the exact Universe ID, published fix version number, and UTC timestamp so Roblox staff manually re-enqueue the audience review.
- **Self-check (log):** After publishing a TextChatService compliance update, check Creator Hub Manage Audience at T+48h and confirm the experience is no longer locked to 16+. Pass when: Audience status clears 'Final review in progress' within 48h or a bug report with Universe ID + version is escalated.
- **Micro-insights:** Exact SLA threshold: Roblox states Final review takes up to 48 hours; staying stuck beyond 48 hours indicates a dropped queue item requiring staff re-enqueue.
- **Sources:** https://devforum.roblox.com/t/manage-audience-stuck-on-final-review-in-progress-for-5-days-after-textchatservice-review-approved-game-locked-to-16/5030488

### First-time Roblox DevEx requests auto-decline after 14 days if the Tipalti registration email never arrives (`ch_roblox_devex_declined_missing_tipalti_email_resubmit`)
- **Platforms / Engine / Language:** roblox | `roblox` | none
- **Symptom:** DevEx request is declined after ~14 days with 'Failed to complete Tipalti registration' even though no Tipalti registration email was received.
- **Fix:** Contact Roblox Support explicitly requesting a new Tipalti registration email, complete Tipalti onboarding, and submit a replacement DevEx request (allowed within the same calendar month after a Tipalti-timeout cancellation).
- **Self-check (log):** Track first DevEx submission date; if no Tipalti invite arrives in inbox/spam by day 5, open a Roblox Support ticket before the day-14 auto-decline. Pass when: Tipalti registration completes prior to day 14 or reissued invite enables same-month resubmission.
- **Micro-insights:** Exact window: uncompleted Tipalti registrations time out and cancel the DevEx request after 14 days. A Tipalti-cancelled request does not burn your once-per-month DevEx submission slot.
- **Sources:** https://devforum.roblox.com/t/devex-request-declined-due-to-missing-tipalti-registration-email/4996365

### Production bundlers tree-shake Babylon.js WebXR features when enabled via WebXRFeatureName strings (`ch_babylon_webxr_production_treeshaking_strips_features`)
- **Platforms / Engine / Language:** vr, web | `babylon` | js_ts
- **Symptom:** WebXR features (such as DOM overlay or hit-test) initialize cleanly in local dev server but fail to construct in deployed production builds on the exact same device.
- **Fix:** Import each WebXR feature class directly and reference its static Name property (e.g., WebXRDomOverlay.Name instead of WebXRFeatureName.DOM_OVERLAY) so the bundler preserves the class and its registration side effect.
- **Self-check (build):** Run a minified production build, serve it over HTTPS, and verify every enabled WebXR feature constructs without 'feature not found' errors. Pass when: All WebXR features initialize identically in production bundle and dev server.
- **Micro-insights:** WebXRFeatureName intentionally holds plain strings without class imports so unused features can be tree-shaken.
- **Sources:** https://forum.babylonjs.com/t/issue-with-webxr-feature-initialization-in-production-environment/56887

### WebXR Plane Detection on Quest 3 Passthrough returns zero planes until Space Setup or initiateRoomCapture() runs (`ch_babylon_webxr_quest3_plane_detection_initiate_room_capture`)
- **Platforms / Engine / Language:** vr, web | `babylon` | js_ts
- **Symptom:** Babylon.js WebXR Plane Detection works on Android AR but detects zero planes on Quest 3 Passthrough.
- **Fix:** Detect empty plane sets on Quest 3 and invoke xrHelper.baseExperience.sessionManager.session.initiateRoomCapture() (or prompt the user to complete Space Setup) so Quest 3 supplies detectedPlanes.
- **Self-check (runtime):** Launch WebXR passthrough on a Quest 3 profile without prior Space Setup and verify the app invokes initiateRoomCapture() or guides the user cleanly. Pass when: detectedPlanes populates after room capture with no silent infinite wait.
- **Micro-insights:** FeatureManager.GetAvailableFeatures() lists engine-known features, not device runtime support; test actual feature attachment and room capture availability.
- **Sources:** https://forum.babylonjs.com/t/webxr-plane-detection-on-quest-3-passthrough/57422

### Linux builds compiled on newer distros fail to launch on Steam Deck due to newer glibc symbols (`ch_godot_steam_deck_linux_export_glibc_steam_linux_runtime`)
- **Platforms / Engine / Language:** pc | `godot` | gdscript, cpp
- **Symptom:** Linux build runs on the developer workstation but fails immediately on Steam Deck with a GLIBC_2.xx not found loader error.
- **Fix:** Compile Linux export templates and native extensions inside the Steam Linux Runtime 4.0 OCI container (e.g., via Distrobox, shipping glibc 2.41 matching stable SteamOS).
- **Self-check (build):** Inspect maximum required GLIBC symbol on the exported Linux binary via objdump -T <bin> | grep GLIBC_ and compare against target Steam Linux Runtime version. Pass when: Max required GLIBC version <= Steam Linux Runtime baseline and binary launches on Steam Deck.
- **Micro-insights:** Building inside the official Steam Linux Runtime OCI image pins glibc and shared library ABIs to the exact SteamOS runtime target.
- **Sources:** https://forum.godotengine.org/t/steam-deck-cant-launch-linux-build-due-to-outdated-glibc-version-build-targeting-newer-glibc-version/143218

### Godot web exports show stale input bindings when a saved .tres resource overrides updated script defaults (`ch_godot_web_export_tres_serialized_input_overrides_script_default`)
- **Platforms / Engine / Language:** web | `godot` | gdscript
- **Symptom:** Input bindings match expectations in the Godot editor and local desktop runs, but unexpectedly revert to old keys after exporting to Web.
- **Fix:** Inspect and re-save any .tres settings resources so serialized values match current defaults, and avoid maintaining two conflicting sources of truth between script defaults, .tres resources, and user:// configs.
- **Self-check (runtime):** Launch the exported web build in an incognito browser (empty IndexedDB/user://) and verify every input action matches the intended default binding. Pass when: All default keybindings in a clean web export match the desktop specification.
- **Micro-insights:** In Godot, a saved .tres file freezes property values at save time; later edits to the backing script's default values apply only to newly created resources.
- **Sources:** https://forum.godotengine.org/t/input-settings-are-changed-unexpectedly-when-exporting-to-web/142919

### Godot Android export fails with Apksigner returned with error #2 when Godot and Android Studio use different JDK versions (`ch_godot_android_apksigner_error_2_mismatched_jdk`)
- **Platforms / Engine / Language:** mobile | `godot` | gdscript
- **Symptom:** Android debug or release APK export fails consistently with 'Apksigner returned with error #2'.
- **Fix:** Install and configure the exact same JDK version for both Android Studio/SDK and Godot Editor Settings -> Export -> Android -> Java SDK Path, then re-export.
- **Self-check (build):** Compare java -version on Godot's configured Java SDK Path against Android Studio's JDK and run a headless Android debug APK export. Pass when: JDK versions match and APK signing exits with code 0.
- **Micro-insights:** Mismatched keytool/apksigner JDK versions can generate keystore formats or invoke Java flags incompatible with the SDK's apksigner.
- **Sources:** https://forum.godotengine.org/t/apksigner-returned-with-error-2-when-trying-to-export-a-project-to-android/131126

### Godot 4 C# (.NET 8) exports bundle oversized DLLs unless PublishTrimmed is enabled in .csproj (`ch_godot_csharp_net8_export_publishtrimmed_dll_size`)
- **Platforms / Engine / Language:** pc, mobile | `godot` | csharp
- **Symptom:** Exported Godot 4 C# game directory contains tens of megabytes of .NET DLLs even for a tiny casual game.
- **Fix:** Add <PublishTrimmed>true</PublishTrimmed> inside a <PropertyGroup> in the project's .csproj so unused .NET framework assemblies and types are stripped at export time, then test reflection-heavy code paths.
- **Self-check (build):** Export with <PublishTrimmed>true</PublishTrimmed>, measure exported data directory size, and smoke-test all save/load and reflection paths. Pass when: Exported DLL footprint drops substantially and zero MissingMethodException/reflection errors occur at runtime.
- **Micro-insights:** Godot 3 Mono could shrink runtime dependencies down to ~2.1-3 MB; .NET 8 requires explicit PublishTrimmed to reclaim unused BCL footprint.
- **Sources:** https://forum.godotengine.org/t/c-net-dlls-too-large-after-export/134428

## Wave 44: Challenge Playbook & Micro-Insights

### Roblox progression analytics events are logged but do not appear in Roblox charts (`ch_roblox_progression_analytics_events_not_shown_in_charts`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A live game records level starts, completions and failures, but the developer cannot find those events on the analytics charts.
- **Root cause:** The reference entries for AnalyticsService:LogProgressionEvent(), LogProgressionStartEvent(), LogProgressionCompleteEvent() and LogProgressionFailEvent() each say that the event does not currently display in any Roblox-provided charts.
- **Fix:** Record level progression with AnalyticsService:LogCustomEvent() or the funnel events used by Roblox analytics. Send custom events from a server Script in a published game, because custom events cannot be sent from the client or Studio.
- **Self-check (runtime):** Scan scripts for the four progression logging calls and, in a published test build, send the replacement event and check the corresponding analytics view. Pass when: Every metric required by a release dashboard uses an event type that appears in that view.
- **Micro-insights:** Synopsis: Live events, analytics and captures that omit data (syn_D16_4_w44). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_player_isverified_always_false_in_studio`: Live behavior must be checked outside assumptions made from Studio.
- **Playbooks:** [roblox/DESIGN_NETCODE_MONETIZATION_LIVEOPS.md](../../engines/roblox/DESIGN_NETCODE_MONETIZATION_LIVEOPS.md#wave-44-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/AnalyticsService), [2](https://create.roblox.com/docs/production/analytics/custom-events)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox bulk badge lookup returns a different order or omits badges from other experiences (`ch_roblox_getuserbadges_unordered_and_omits_cross_experience_badges`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A rewards screen unlocks the wrong reward, or reports that a player lacks a badge earned in another experience.
- **Root cause:** BadgeService:GetUserBadgesAsync() returns only badges the player owns, in no guaranteed order, with at most 100 badge IDs per call. On a server, if the user has not recently been in the server, badges unrelated to the requesting experience are omitted as if unowned. A client can query only its local user.
- **Fix:** Build a lookup table keyed by each returned BadgeId instead of matching positions. Split requests into batches of up to 100. Run server checks for cross-experience badges while the player is in the server, and do not permanently store a missing cross-experience badge as unowned based on an offline lookup.
- **Self-check (runtime):** Process a test response with some badges missing and the remaining entries reordered, and compare the unlock decisions with the expected result for each BadgeId. Pass when: Each reward depends only on the presence of its own BadgeId.
- **Micro-insights:** Synopsis: Purchase and reward lookups that must use the right data (syn_D16_5_w44). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_playerownsasset_inventory_visibility_and_wrong_item_types`: Both look up items owned by a player.
- **Playbooks:** [roblox/DESIGN_NETCODE_MONETIZATION_LIVEOPS.md](../../engines/roblox/DESIGN_NETCODE_MONETIZATION_LIVEOPS.md#wave-44-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/BadgeService)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox screenshots saved by the game do not appear when reading the capture gallery (`ch_roblox_gallery_read_excludes_game_saved_screenshots`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A photo mode or trailer-capture feature saves screenshots to the gallery, but they are missing from the game's own gallery view.
- **Root cause:** CaptureService:ReadCapturesFromGalleryAsync() is client-side and does not return captures taken with CaptureService:CaptureScreenshot() and subsequently saved with CaptureService:PromptSaveCapturesToGallery().
- **Fix:** Keep a client-side list of the captures the game itself takes during the current session and show that list alongside the gallery results. Do not use ReadCapturesFromGalleryAsync() as the sole record of screenshots created by the game.
- **Self-check (runtime):** In a client play test, take a screenshot with CaptureScreenshot(), save it through PromptSaveCapturesToGallery(), and compare the gallery read result with the game's combined view. Pass when: The game's view shows the screenshot it just saved, and the user still decides whether to save or share it.
- **Micro-insights:** Synopsis: Live events, analytics and captures that omit data (syn_D16_4_w44). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_phaser_video_loader_completes_before_video_downloads`: Both affect capture, trailer and promotional media.
- **Playbooks:** [roblox/DESIGN_NETCODE_MONETIZATION_LIVEOPS.md](../../engines/roblox/DESIGN_NETCODE_MONETIZATION_LIVEOPS.md#wave-44-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/CaptureService)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox PlayerOwnsAssetAsync errors for private inventories or gives unusable results for passes and products (`ch_roblox_playerownsasset_inventory_visibility_and_wrong_item_types`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Checking another player's owned items from a client raises an error, or a shop fails to recognize that a player bought a pass or developer product.
- **Root cause:** MarketplaceService:PlayerOwnsAssetAsync() can throw HTTP 403 when a LocalScript checks another player whose inventory is not visible to that client. It is not for passes, which use a separate ID system, or developer products, which can be bought repeatedly and are not owned.
- **Fix:** Check other players' assets from a server Script and wrap the yielding call in pcall. Use MarketplaceService:UserOwnsGamePassAsync() for passes, and record developer product purchases in the game's server-side data store.
- **Self-check (runtime):** Test the shop logic with an asset, a pass and a developer product, and simulate a thrown inventory query; verify that each case uses the right lookup and that an error is not treated as a confirmed purchase or non-purchase. Pass when: Every item type uses its corresponding ownership check, and query errors are handled separately.
- **Micro-insights:** Synopsis: Purchase and reward lookups that must use the right data (syn_D16_5_w44). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `fm_roblox_promptproductpurchasefinished_used_to_grant_products`: Developer product purchases must be recorded by the game.
- **Playbooks:** [roblox/DESIGN_NETCODE_MONETIZATION_LIVEOPS.md](../../engines/roblox/DESIGN_NETCODE_MONETIZATION_LIVEOPS.md#wave-44-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox event RSVP prompts return an error after the event starts (`ch_roblox_event_rsvp_fails_after_event_starts`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A lobby button that invites players to sign up for a live event stops working once the event begins.
- **Root cause:** SocialService:PromptRsvpToEventAsync() displays a prompt to the local player and works only for events in the current experience that have not started. SocialService:GetEventRsvpStatusAsync() has the same restrictions.
- **Fix:** On the client, load events with SocialService:GetUpcomingExperienceEventsAsync() instead of hardcoding an event ID. That list includes events that are currently active, so check each event's HasStarted field. Show the optional RSVP prompt only when HasStarted is false, and switch the button to join or hide it when the event starts. Let the player dismiss the prompt without penalty.
- **Self-check (runtime):** Run the event UI against upcoming, started and other-experience event fixtures and record whether it calls the RSVP methods. Pass when: RSVP methods are called only for upcoming events in the current experience.
- **Micro-insights:** Synopsis: Live events, analytics and captures that omit data (syn_D16_4_w44). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_events_trending_requirements`: Both concern Roblox experience events.
- **Playbooks:** [roblox/DESIGN_NETCODE_MONETIZATION_LIVEOPS.md](../../engines/roblox/DESIGN_NETCODE_MONETIZATION_LIVEOPS.md#wave-44-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/SocialService)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox Player:IsVerified() always returns false in Studio tests (`ch_roblox_player_isverified_always_false_in_studio`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A release candidate always shows a verification-required screen during Studio playtests, or the client crashes when it tries to check verification.
- **Root cause:** Player:IsVerified() can only be called on the backend server and raises an error on the client. It always returns false in Studio. It checks account verification signals and is distinct from the verified badge.
- **Fix:** Call Player:IsVerified() only from a server Script. Inject a test value for Studio tests without shipping that bypass to live servers, and verify the real behavior in a published test environment. Explain plainly to unverified players why a feature needs verification.
- **Self-check (runtime):** Run the automated server test with verified and unverified fixtures, and statically check that no LocalScript calls Player:IsVerified(). Pass when: Both verified and unverified paths work in tests, and live builds contain no verification bypass.
- **Micro-insights:** Synopsis: Release tests and asset updates that retain old or untested state (syn_D16_1_w44). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_getplayerplaceinstance_returns_jobid_not_reserved_id`: Both Roblox APIs behave differently or do not work in Studio.
- **Playbooks:** [roblox/DESIGN_NETCODE_MONETIZATION_LIVEOPS.md](../../engines/roblox/DESIGN_NETCODE_MONETIZATION_LIVEOPS.md#wave-44-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Player)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Changing the Phaser CDN base URL after queuing assets loads some files from the old release (`ch_phaser_setbaseurl_does_not_redirect_queued_files`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** After switching a web release to a new CDN or rolling back to another asset host, some assets still come from the previous location.
- **Root cause:** Phaser Loader File stores the loader's base URL, path and prefix when the file is added. LoaderPlugin.setBaseURL(), setPath() and setPrefix() affect only files added afterward.
- **Fix:** Call this.load.setBaseURL() and setPath() before adding any files for that release. If files were already queued with the wrong host, configure the correct base URL and create a new load for those assets rather than expecting the queued files to change.
- **Self-check (runtime):** Record every asset request during a test that loads versioned release assets, including files added before and after loader configuration. Pass when: Every relative asset request goes to the host and release path intended for that build.
- **Micro-insights:** Synopsis: Release tests and asset updates that retain old or untested state (syn_D16_1_w44). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `pairs_with` `ch_phaser_removepack_keeps_pack_definition_in_json_cache`: Both can leave a web release using old asset data.; `pairs_with` `ch_phaser_loader_path_missing_trailing_slash`: Both concern Phaser loader URL construction.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-44-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/loader/LoaderPlugin.js), [2](https://github.com/phaserjs/phaser/blob/v4.3.0/src/loader/File.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

### A Phaser asset pack update reuses the old pack definition after removePack (`ch_phaser_removepack_keeps_pack_definition_in_json_cache`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** After removing an asset pack to load an updated version, the original pack definition is still present in the JSON cache.
- **Root cause:** LoaderPlugin.removePack() removes the resources listed in a pack from the animation manager, texture manager and caches, but it does not remove the pack itself from the JSON cache. When loading a pack under a key already present in the JSON cache, LoaderPlugin.addFile() checks keyExists() and File.hasCacheConflict() and silently skips queueing the new pack file while keeping the old JSON cache entry.
- **Fix:** After this.load.removePack(), remove the old pack definition with this.cache.json.remove() before loading the updated pack under the same key, or use a different versioned key for each release.
- **Self-check (runtime):** Load a pack, remove its resources, check whether its JSON definition remains, remove that definition, and load a changed pack under the same key. Pass when: The updated pack definition is queued and replaces the old entry in the JSON cache.
- **Micro-insights:** Synopsis: Release tests and asset updates that retain old or untested state (syn_D16_1_w44). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `pairs_with` `ch_babylon_optimizeindices_does_not_remove_unused_vertices`: Cleanup or optimization calls can leave some related data behind.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-44-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/loader/LoaderPlugin.js), [2](https://github.com/phaserjs/phaser/blob/v4.3.0/src/loader/File.js), [3](https://github.com/phaserjs/phaser/blob/v4.3.0/src/loader/filetypes/PackFile.js), [4](https://github.com/phaserjs/phaser/blob/v4.3.0/src/cache/BaseCache.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

### A Phaser release check passes even though a trailer or intro video is missing (`ch_phaser_video_loader_completes_before_video_downloads`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** The loading screen finishes successfully, but an intro video fails or stalls when it starts playing.
- **Root cause:** Phaser VideoFile.load() resolves the final URL and immediately marks the file as loaded. The Video game object fetches the actual video later, so loader completion does not prove that the video exists or can be played.
- **Fix:** Check published video URLs separately in the release test, and listen for the Video game object's error event to show a fallback or let the player skip an unavailable video.
- **Self-check (runtime):** Run a release test with one valid video URL and one missing video URL, record loader completion, then try to play both videos. Pass when: The missing video is detected by the release test or the playback error handler, and the game continues to its fallback.
- **Micro-insights:** Synopsis: Release tests and asset updates that retain old or untested state (syn_D16_1_w44). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `pairs_with` `ch_phaser_maxretries_applies_only_to_later_files`: Both concern Phaser loading behavior.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-44-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/loader/filetypes/VideoFile.js), [2](https://github.com/phaserjs/phaser/blob/v4.3.0/src/gameobjects/video/Video.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

## Wave 49: Challenge Playbook & Micro-Insights

### A Roblox game is listed under the wrong genre and cannot be changed right away (`ch_roblox_genre_change_limited_to_once_per_30_days`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A new game was given a genre too early, or Roblox changed the genre, and the creator cannot correct it immediately.
- **Root cause:** A game's genre can be changed only once every 30 days. Roblox can also change a genre it judges incorrect, and a creator who disagrees can appeal once.
- **Fix:** Choose the genre only when you are confident what genre the game is. If Roblox changes the genre and you think it is a mistake, confirm the change on the Game details page and submit an appeal through Roblox Support (Experience Genre help category) with the game's universe ID; Roblox usually answers within a few days. If the appeal is accepted, the genre returns to the previous one; if rejected, it stays and cannot be appealed again. Changing the genre through the regular selection flow while an appeal is pending cancels that appeal's review.
- **Self-check (runtime):** Record the date of the last genre change, and before changing it check that 30 days have passed and that no appeal is pending. Pass when: Genre changes respect the 30-day limit, and a pending appeal is not cancelled by a manual change.
- **Micro-insights:** Synopsis: Roblox discovery settings and invite data (syn_D16_2_w49). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/production/publishing/experience-genres.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A friend who joins a Roblox game from an invite arrives without the invite's launch data (`ch_roblox_invite_launch_data_missing_right_after_join`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** When a friend joins through an invite notification, the game reads Player:GetJoinData() at once and finds no launch data, so routing or personalization for the invited friend does not happen.
- **Root cause:** Launch data from an invite can take a few seconds to appear after the friend joins. Launch data is also limited to 200 characters.
- **Fix:** On the server, wait until the launch data arrives before using it, as the documentation's sample shows, and decode JSON with HttpService:JSONDecode() if several values were encoded. Keep launch data within 200 characters, and always pass inviteOptions with the launch data as the second parameter of SocialService:PromptGameInvite().
- **Self-check (runtime):** Send an invite with launch data, join from the notification, and log GetJoinData() on the server every fraction of a second until the data appears. Pass when: The invited player is routed or personalized correctly once the launch data arrives, and nothing fails if it arrives a few seconds late.
- **Micro-insights:** Synopsis: Roblox discovery settings and invite data (syn_D16_2_w49). Custom invite notification text must include {experienceName}. API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Linked challenges:** `pairs_with` `fm_roblox_deeplink_launch_data_over_200_bytes_or_untrusted`: Both concern Roblox launch data read with GetJoinData().
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/production/promotion/invite-prompts.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Changing a Roblox private server price cancels every active subscription (`ch_roblox_private_server_price_change_cancels_subscriptions`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** After the creator changes the private server price, players who paid for private servers lose their subscriptions.
- **Root cause:** Changing the price of private servers cancels all active subscriptions; affected players automatically receive a private message about the change. Private servers also cannot be enabled together with paid access.
- **Fix:** Decide the private server price before launch and avoid changing it while subscriptions are active. Do not combine private servers with paid access in Robux or local currency. MarketplaceService:PromptVIPServerPurchase() lets a player set up and join a new private server from inside the game at the configured price, but it only creates new private servers; players must reach existing ones from outside the game.
- **Self-check (runtime):** On a test game, check the private server settings, confirm paid access is off, and prompt a purchase with PromptVIPServerPurchase(); check that an existing private server owner is not offered a way back into it through the prompt. Pass when: The price is unchanged while subscriptions are active, paid access and private servers are not both on, and the in-game prompt only creates new private servers.
- **Micro-insights:** Synopsis: Roblox private servers and economy analytics (syn_D16_5_w49). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/production/monetization/private-servers.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox economy events do not appear in the analytics dashboard, or sinks show the wrong sign (`ch_roblox_economy_events_missing_from_dashboard`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Economy events logged by the game do not show up in the economy dashboard, or spending is recorded with the wrong sign.
- **Root cause:** Economy events can be sent only from the server and only in published games, not from the client or Studio. The amount should always be a positive number for both sources and sinks; the dashboard shows sinks as negative numbers.
- **Fix:** Log economy events from server scripts in a published game, pass positive amounts for sinks as well as sources, and check the dashboard after playing the published game.
- **Self-check (runtime):** Play the published game, trigger a source and a sink, and check the economy dashboard for both. Pass when: Both events appear, and sinks are shown as negative by the dashboard.
- **Micro-insights:** Synopsis: Roblox private servers and economy analytics (syn_D16_5_w49). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/production/analytics/economy-events.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Phaser game set to AUTO never starts on a device where WebGL context creation fails (`ch_phaser_auto_renderer_throws_when_webgl_context_creation_fails`)
- **Platforms / Engine / Language:** web, mobile | `phaser` | js_ts
- **Symptom:** With type Phaser.AUTO, the game fails to boot with 'WebGL unsupported' on some devices or browsers, even though the Canvas renderer is included.
- **Root cause:** CreateRenderer picked WebGL when Features.webGL was true, but that feature check can pass while creating the context still fails, for example on blacklisted GPUs, devices that hit their WebGL context limit, some embedded webviews, and background-throttled tabs on game portals.
- **Fix:** Update Phaser to 4.3.0 or later (PR #7371). When WebGL renderer creation fails under AUTO, Phaser now falls back to the Canvas renderer.
- **Self-check (runtime):** Force WebGL context creation to fail, for example by exhausting contexts or blocking WebGL, start the game with AUTO, and check that it boots. Pass when: The game starts with the Canvas renderer instead of throwing.
- **Micro-insights:** Synopsis: Web game boot and asset loading fallbacks (syn_D16_1_w49). API names were checked against Phaser 4.3.0 source (8ae5a21).
- **Linked challenges:** `pairs_with` `fm_webgl_context_restored_unreliable_prefer_new_context`: Both concern WebGL context availability on the web.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/8ae5a21b1791f766c4778fe3b664603a4658a566/src/core/CreateRenderer.js), [2](https://github.com/phaserjs/phaser/pull/7371)
- **Attribution:** Phaser source, licensed MIT; content paraphrased

### Phaser asset loading fails on a slow or flaky connection because retries happen too quickly (`ch_phaser_loader_gives_up_too_quickly_on_flaky_network`)
- **Platforms / Engine / Language:** web, mobile | `phaser` | js_ts
- **Symptom:** On a poor connection, assets fail to load even though a later retry would succeed, because the loader retried only briefly.
- **Root cause:** Loader retries had little delay between attempts, so all retries could finish in under 100 ms.
- **Fix:** Update Phaser to 4.3.0 or later (PR #7370). Retries now use exponential backoff, and the default maxRetries is 5, which extends possible recovery to about 3 seconds. Listen for the FILE_LOAD_RETRY event to show retry progress; FILE_LOAD_ERROR now also receives the error event. maxRetries moved to the XHR settings object, so it can be set per file.
- **Self-check (runtime):** Throttle the network and drop some requests while loading, and record how long the loader keeps retrying before reporting failure. Pass when: Temporary network failures are recovered by retries, and permanent failures are reported with the error details.
- **Micro-insights:** Synopsis: Web game boot and asset loading fallbacks (syn_D16_1_w49). Behavior change: code that set maxRetries in a file config should set it in the XHR settings instead. API names were checked against Phaser 4.3.0 source (8ae5a21).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/8ae5a21b1791f766c4778fe3b664603a4658a566/src/loader/File.js), [2](https://github.com/phaserjs/phaser/blob/8ae5a21b1791f766c4778fe3b664603a4658a566/src/loader/LoaderPlugin.js), [3](https://github.com/phaserjs/phaser/pull/7370)
- **Attribution:** Phaser source, licensed MIT; content paraphrased

## Wave 51: Challenge Playbook & Micro-Insights

### VR UI swapchain gets a zero-sized resolution recommendation (`ch_openxr_recommended_layer_resolution_zero`)
- **Platforms / Engine / Language:** vr | `vr` | c, cpp
- **Symptom:** A dynamically resized VR interface becomes zero-sized or fails its resolution query after a frame delay.
- **Root cause:** xrGetRecommendedLayerResolutionMETA returns {0,0} with isValid XR_FALSE when the runtime has no recommendation, and it returns XR_ERROR_TIME_INVALID for a predictedDisplayTime older than the latest xrWaitFrame.
- **Fix:** Query xrGetRecommendedLayerResolutionMETA using the predicted display time from the current frame. Resize or change the image rectangle only when isValid is XR_TRUE and both dimensions are positive; otherwise keep the current resolution.
- **Self-check (runtime):** Feed the resize logic an invalid zero recommendation, a valid recommendation, and the current frame time. Pass when: Only the valid recommendation changes the swapchain or image rectangle.
- **Micro-insights:** Synopsis: VR publishing needs capability checks and fallbacks (syn_D16_vr_w51). API names were checked against Khronos OpenXR specification 1.1.67 (release-1.1.67).
- **Linked challenges:** `pairs_with` `ch_roblox51_multiple_materials_on_one_mesh`: Both require checking resource limits and rendering setup for the target platform.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/meta/meta_recommended_layer_resolution.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### Android VR release fails to start OpenXR with a validation failure (`ch_openxr_android_instance_creation_missing_platform_info`)
- **Platforms / Engine / Language:** vr, mobile | `vr` | c, cpp
- **Symptom:** A VR game that starts on PC exits during OpenXR initialization on an Android headset.
- **Root cause:** The Android XR runtime requires Java VM and activity information when creating an instance and returns XR_ERROR_VALIDATION_FAILURE if that information is missing or invalid.
- **Fix:** If XR_KHR_loader_init and XR_KHR_loader_init_android are available, call xrInitializeLoaderKHR with XrLoaderInitInfoAndroidKHR before other OpenXR calls except xrGetInstanceProcAddr. Enable XR_KHR_android_create_instance and chain XrInstanceCreateInfoAndroidKHR containing the JavaVM and the driving Activity to XrInstanceCreateInfo for xrCreateInstance.
- **Self-check (runtime):** Cold-start the signed Android build on a supported headset and log each initialization result. Pass when: The loader initializes and xrCreateInstance succeeds without XR_ERROR_VALIDATION_FAILURE.
- **Micro-insights:** Synopsis: VR publishing needs capability checks and fallbacks (syn_D16_vr_w51). API names were checked against Khronos OpenXR specification 1.1.67 (release-1.1.67).
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/khr/khr_loader_init.adoc), [2](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/khr/khr_loader_init_android.adoc), [3](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/khr/khr_android_create_instance.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### VR game breaks on new headsets because of device-specific checks (`ch_openxr_headset_id_used_for_device_branching`)
- **Platforms / Engine / Language:** vr | `vr` | c, cpp
- **Symptom:** A VR release applies old workarounds or disables features incorrectly on a newer or renamed headset.
- **Root cause:** OpenXR is designed to avoid explicit per-device logic. XR_META_headset_id is a temporary extension that the specification says will be deprecated, and its UUID may differ for some applications.
- **Fix:** Choose features from OpenXR extensions and system capability properties instead of headset identifiers. Use XR_META_headset_id only for a narrowly required workaround, keep a default path for unknown headsets, and do not enable it by default in middleware.
- **Self-check (runtime):** Run compatibility selection with a known headset ID, an unknown ID, and a runtime that does not expose the extension. Pass when: Every case starts, and optional features follow the capabilities reported by the runtime.
- **Micro-insights:** Synopsis: VR publishing needs capability checks and fallbacks (syn_D16_vr_w51). API names were checked against Khronos OpenXR specification 1.1.67 (release-1.1.67).
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/meta/meta_headset_id.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### VR update uses a deprecated Android anchor persistence extension (`ch_openxr_deprecated_android_anchor_persistence`)
- **Platforms / Engine / Language:** vr, mobile | `vr` | c, cpp
- **Symptom:** A new version of an Android VR or mixed reality app builds its saving feature on XR_ANDROID_device_anchor_persistence, or loses saved anchors after changing its package name.
- **Root cause:** XR_ANDROID_device_anchor_persistence is deprecated, and it stores anchors per Android package name. Its replacement is split across several extensions.
- **Fix:** For new development, prefer XR_EXT_spatial_persistence and XR_EXT_spatial_persistence_operations when supported. If an existing release still uses the Android extension, keep the package name, declare and request android.permission.SCENE_UNDERSTANDING_COARSE at runtime, and retain the old path only as a migration fallback.
- **Self-check (runtime):** Install the previous release, save an anchor, upgrade in place, and also test a fresh install on a runtime exposing only the replacement extensions. Pass when: Fresh installs save and restore anchors through the new extensions, and upgrades have a defined migration or recovery path.
- **Micro-insights:** Synopsis: VR publishing needs capability checks and fallbacks (syn_D16_vr_w51). API names were checked against Khronos OpenXR specification 1.1.67 (release-1.1.67).
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/android/android_device_anchor_persistence.adoc), [2](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/ext/ext_spatial_persistence.adoc), [3](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/ext/ext_spatial_persistence_operations.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### Roblox live config is published but running servers keep old values or fail to start (`ch_roblox51_config_snapshot_or_initial_load_failure`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A Roblox live configuration change appears in Studio, but a running game keeps using old values, or the game errors when the first configuration load fails.
- **Root cause:** Configuration values are read from snapshots that must be refreshed to receive updates. ConfigService:GetConfigAsync throws if the config fails to load and has never loaded before.
- **Fix:** Wrap the initial ConfigService:GetConfigAsync call in pcall and use safe fallback values on failure. Connect ConfigSnapshot.UpdateAvailable and call ConfigSnapshot:Refresh(), then reapply the values to gameplay. Make sure staged changes have been published.
- **Self-check (runtime):** Publish a test change while a server is running, then simulate an initial load failure. Pass when: The running server applies the new value without restarting, and an initial failure starts the game with the fallback values.
- **Micro-insights:** Synopsis: Roblox publishing changes can alter live behavior (syn_D16_roblox_w51). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/production/configs.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox subscription benefits remain after cancellation or are delayed after purchase (`ch_roblox51_subscription_benefits_persist_after_expiry`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A player keeps Roblox subscription-only benefits after the subscription ends, or buys a subscription while in game and does not receive it.
- **Root cause:** Subscriptions are recurring and can be revoked. Benefits saved permanently in a data store do not disappear automatically, and subscription status must be checked on the server.
- **Fix:** Check MarketplaceService:GetUserSubscriptionStatusAsync on the server when the player joins and on Players.UserSubscriptionStatusChanged. Grant subscription benefits only while IsSubscribed is true and revoke subscription-only benefits otherwise. Preserve benefits from any earlier permanent pass, and offer subscriptions only on supported regions and platforms.
- **Self-check (runtime):** Test an active subscriber, a subscription purchased during a session, an expired subscriber, and a player who owns the replaced pass. Pass when: Each player receives exactly the benefits they currently own, and former pass holders keep their permanent pass benefits.
- **Micro-insights:** Synopsis: Roblox publishing changes can alter live behavior (syn_D16_roblox_w51). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/production/monetization/subscriptions.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox game loses assets or API access after transfer to a group (`ch_roblox51_group_ownership_transfer_breaks_assets_or_api`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** After transferring a Roblox game to a group, some scripts or assets fail, Open Cloud automation is denied, or edits made during the transfer are missing.
- **Root cause:** Private modules and InsertService assets may still belong to the previous owner, Open Cloud API key permissions depend on the user who last generated the key, and changes made during the active transfer are not carried over.
- **Fix:** Before transferring, upload private ModuleScript and InsertService assets to the receiving group and recreate or replace user-owned packages as needed. Stop editing once the transfer process begins. Afterward, test every Open Cloud integration and create new API keys under an account with appropriate access if needed, then release the game again.
- **Self-check (runtime):** Compare a pre-transfer checklist of private assets, packages, and API integrations with a post-transfer play test. Pass when: All required assets load, all integrations have the needed permissions, and the game is available again under the group.
- **Micro-insights:** Synopsis: Roblox publishing changes can alter live behavior (syn_D16_roblox_w51). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/projects/game-ownership-transfer.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox game disappears from Xbox after enabling paid access (`ch_roblox51_paid_access_unavailable_on_xbox`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A Roblox game that worked on Xbox is no longer available there after the creator starts charging for access.
- **Root cause:** Roblox games with paid access are not available on Xbox. Paid access also cannot be enabled at the same time as private servers.
- **Fix:** Check target platforms before enabling paid access. If Xbox availability or private servers are required, keep access free and use other honest, optional purchases, or clearly accept and communicate the platform limitation.
- **Self-check (runtime):** Review the game's enabled devices and access settings in a pre-release checklist. Pass when: The chosen access model matches every platform and private-server feature the release promises.
- **Micro-insights:** Synopsis: Roblox publishing changes can alter live behavior (syn_D16_roblox_w51). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/production/monetization/paid-access-robux.md), [2](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/production/monetization/private-servers.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox translated score or status message fails to format (`ch_roblox51_localization_mixed_parameter_specifiers`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A Roblox message that includes a player name and a score displays incorrectly in some languages.
- **Root cause:** A single localization entry with multiple parameters must use either all named string parameters or all numbered parameters.
- **Fix:** Rewrite each localization entry to use one parameter style consistently, for example {PlayerName} with {Score:int}, or {1} with {2:int}. Pass values in the corresponding named table or ordered list, and check every translation for the same parameters.
- **Self-check (runtime):** Scan localization entries for mixed parameter styles and format each entry in every supported locale. Pass when: Every entry uses one style and displays all supplied values in every locale.
- **Micro-insights:** Synopsis: Roblox publishing changes can alter live behavior (syn_D16_roblox_w51). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/production/localization/translate-dynamic-content.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox webhooks stop arriving after the receiving server goes offline (`ch_roblox51_webhook_delivery_stops_after_retries`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** After an outage on an external server, Roblox webhook notifications no longer arrive even though the server is online again.
- **Root cause:** When delivery fails, Roblox retries a notification five times. If the notification still fails after five attempts, Roblox stops sending it and assumes the URL is no longer valid.
- **Fix:** Make the receiver acknowledge notifications promptly and process them afterward. Recover missed events from the underlying service data. If the webhook stopped, update the webhook configuration with a reachable URL as the documentation directs, then use Test Response on the Webhooks configuration page.
- **Self-check (runtime):** Make a test endpoint unavailable, restore it, and send a Test Response notification. Pass when: The test notification reaches the restored endpoint, and any events missed during the outage are recovered.
- **Micro-insights:** Synopsis: Roblox publishing changes can alter live behavior (syn_D16_roblox_w51). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/cloud/webhooks/webhook-notifications.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox badge is not awarded after a delayed reward or queried for another player (`ch_roblox51_badge_award_fails_for_departed_or_other_player`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A Roblox badge fails when the reward happens after the player leaves, or a leaderboard script cannot read another player's badges from the client.
- **Root cause:** Badge awards must run on the server and require the player to be in that server. Clients may query badges only for the local player; other players' badges must be queried by a server script.
- **Fix:** In Creator Hub, select the game and open Badge Service from the Monitoring dropdown to inspect statuses such as UserNotInGame, NonLocalPlayerQuery, and Forbidden. Award badges from a server Script while the player is present, or save a pending award and grant it when the player returns. Query other players' badges on the server and cache repeated lookups.
- **Self-check (runtime):** Award a badge to a present player, simulate a player leaving before a delayed reward and rejoining, and query badges for another player. Pass when: Every earned badge is eventually awarded, and no badge request produces UserNotInGame or NonLocalPlayerQuery.
- **Micro-insights:** Synopsis: Roblox publishing changes can alter live behavior (syn_D16_roblox_w51). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Linked challenges:** `pairs_with` `ch_roblox51_subscription_benefits_persist_after_expiry`: Both require server-side checks when granting or removing player benefits.; `pairs_with` `ch_roblox_awardbadge_must_run_on_server`: Both describe conditions for awarding Roblox badges from the server.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/production/publishing/badge-observability.md), [2](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/production/publishing/badges.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### WebXR build reads old camera clipping distances right after changing them (`ch_webxr51_render_state_change_not_immediate`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** A browser VR game changes depthNear or depthFar and immediately reads XRSession.renderState, still seeing the previous values.
- **Root cause:** XRSession.updateRenderState queues changes, which take effect between frame boundaries.
- **Fix:** Call XRSession.updateRenderState and keep the requested values in game code if they are needed immediately. Verify XRSession.renderState in the next XR animation frame, and do not call updateRenderState after the session has ended.
- **Self-check (runtime):** Change depthNear, read renderState immediately and again in the next session frame. Pass when: The next frame reports and renders with the new clipping distance.
- **Micro-insights:** Synopsis: VR publishing needs capability checks and fallbacks (syn_D16_vr_w51). API names were checked against the specification sources named in this node.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-51-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/immersive-web/webxr/blob/0662ded8f98c60b8fb518e9650d9220ad2a3bfaf/index.bs)
- **Attribution:** immersive-web/webxr specification, licensed under the W3C Software and Document License; content paraphrased

### Web game loads HDR ASTC textures on a device that supports only LDR ASTC (`ch_web51_astc_hdr_profile_not_supported`)
- **Platforms / Engine / Language:** web | `webgl` | js_ts, glsl_hlsl_wgsl
- **Symptom:** Some compressed textures fail or look wrong on particular mobile browsers even though WEBGL_compressed_texture_astc is available.
- **Root cause:** WEBGL_compressed_texture_astc can expose an LDR profile, an HDR profile, or both; the presence of the extension does not mean every ASTC profile is supported.
- **Fix:** Call getSupportedProfiles on the WEBGL_compressed_texture_astc extension. Download HDR ASTC assets only if the returned profiles include "hdr"; otherwise download LDR ASTC assets if "ldr" is present, or an uncompressed or alternative fallback.
- **Self-check (runtime):** Simulate devices returning only ldr, only hdr, both, and no extension, and record which asset variant is requested. Pass when: Each device downloads only a texture format it supports.
- **Micro-insights:** Synopsis: Web releases need device fallbacks and safe save migration (syn_D16_web_w51). API names were checked against Khronos WebGL extension registry (2b9666b).
- **Linked challenges:** `pairs_with` `ch_web51_float_texture_linear_filter_incomplete`: Both require checking a specific graphics capability instead of assuming a general extension implies it.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/WebGL/blob/2b9666b8a8d14939e0f3133b6b1e74f0e41b8d4b/extensions/WEBGL_compressed_texture_astc/extension.xml)
- **Attribution:** Khronos WebGL specification registry; content paraphrased

### Rolling back a web game release prevents saved games from opening (`ch_web51_indexeddb_rollback_version_error`)
- **Platforms / Engine / Language:** web | `web` | js_ts
- **Symptom:** After a web game update migrates its IndexedDB save and the release is rolled back, the older game cannot open the player's save and reports VersionError.
- **Root cause:** IndexedDB rejects opening an existing database with a lower version than the stored database version.
- **Fix:** Keep save migrations backward compatible, or ship a forward fix instead of deploying an older database version. Before a breaking migration, preserve a copy of the previous save in a separate store or database, and never delete the player's database automatically after VersionError.
- **Self-check (runtime):** Open a test save with the new version, then start the previous release against the same browser profile. Pass when: The previous release either reads the save or shows a recoverable message, and the stored save remains intact.
- **Micro-insights:** Synopsis: Web releases need device fallbacks and safe save migration (syn_D16_web_w51). API names were checked against the specification sources named in this node.
- **Linked challenges:** `pairs_with` `ch_web51_indexeddb_save_data_clone_error`: Both require preserving the previous browser save after an error.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/w3c/IndexedDB/blob/f9f83f196f8501429282ff1747ebcbe35d41381a/index.bs)
- **Attribution:** w3c/IndexedDB specification, licensed under the W3C Document License; content paraphrased

## Wave 55: Challenge Playbook & Micro-Insights

Added by Wave 55 thin-coverage research (January 2, 2027). Each entry mirrors its sharded micro-node and links to primary sources.

### Wally publish exits with code 0 even when the package registry rejects the upload (`ch_wally55_publish_exits_zero_on_registry_rejection`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau, rust
- **Symptom:** A CI release workflow running 'wally publish' reports green success even though the registry returned an HTTP 4xx/5xx rejection and the package was never published.
- **Root cause:** src/commands/publish.rs printed the HTTP error status and body to stdout and returned Ok(()) instead of returning an error.
- **Fix:** Update to Wally v0.4.0-alpha.1 or later (pull request #274), which bails with a non-zero exit code when response.status().is_success() is false. On older Wally releases, parse stdout for 'Error:' in CI scripts.
- **Trade-off:** CI pipelines fail loudly on rejected package versions, preventing silent release-tag drift.
- **Self-check (build):** Run wally publish against a mock or rejected package version in CI and inspect $?. Pass when: wally publish returns a non-zero exit status whenever the registry returns a non-2xx HTTP status.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/UpliftGames/wally/pull/274), [2](https://github.com/UpliftGames/wally/commit/1dafb5bcbdcf)
- **Attribution:** Wally source and pull requests, licensed MPL-2.0; content paraphrased

### Roblox Creator Dashboard locks experience genre changes for 30 days after each update (`ch_roblox55_experience_genre_change_30_day_cooldown`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A team experimenting with Roblox discovery categories updates an experience's genre on Creator Dashboard and is locked out from changing it again during a launch campaign.
- **Root cause:** Roblox enforces a 30-day cooldown between experience genre changes (updated from the older 3-month rule documented in Roblox/creator-docs#1604).
- **Fix:** Validate genre and subgenre classification against Roblox's official Experience Genres taxonomy before public launch, and schedule any genre re-categorization at least 30 days apart.
- **Trade-off:** Prevents rapid A/B testing of storefront genre tags, so genre positioning must be settled during pre-launch playtesting.
- **Self-check (static):** Include a pre-launch checklist item verifying the selected Roblox experience genre and subgenre against Creator Docs before publishing. Pass when: The target genre matches the core gameplay loop and no genre change is planned within the next 30 days.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/pull/1604), [2](https://github.com/Roblox/creator-docs/commit/95480d25138a)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0; content paraphrased

### Roblox Extended Services DataStore storage quota starts at a 500 MB base (+ 1 MB per lifetime player), not 100 MB (`ch_roblox55_extended_services_datastore_storage_base_500mb`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Capacity spreadsheets built from outdated Extended Services documentation underestimate free base DataStore storage by 5x (100 MB vs 500 MB), triggering premature archival or over-budgeting.
- **Root cause:** The Extended Services pricing table previously listed a stale 100 MB base instead of matching the DataStore limits specification of 500 MB + 1 MB x lifetime players (corrected in Roblox/creator-docs#1605).
- **Fix:** Budget DataStore storage against the verified formula 500 MB + (1 MB * lifetime players) and monitor per-player save payload sizes so growth stays below 1 MB per lifetime player.
- **Trade-off:** Keeping per-player saves well under 1 MB ensures storage scales linearly with player count without hitting Extended Services overage charges.
- **Self-check (measure):** Measure serialized DataStore payload size per player across 100 test saves and compare projected storage against 500 MB + 1 MB * lifetime players. Pass when: Mean per-player storage remains comfortably below 1 MB and total usage stays within quota.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/pull/1605), [2](https://github.com/Roblox/creator-docs/commit/b91e9fe89a57)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0; content paraphrased

### Godot OpenXR Vendors Android hybrid app detection fails when checked before verifying the hybrid app feature flag (`ch_openxrvendors55_hybrid_app_detection_order_android`)
- **Platforms / Engine / Language:** vr, mobile | `godot` | cpp, gdscript
- **Symptom:** Exported Android XR / Meta Quest APKs misdetect hybrid 2D-panel/spatial launch mode when xr/hybrid_app/enabled is evaluated before confirming the hybrid app feature is present.
- **Root cause:** GodotOpenXRHybridAppInternal.kt queried xr/hybrid_app/enabled before checking whether the hybrid app feature was enabled in the build.
- **Fix:** Update to Godot OpenXR Vendors 5.2.1-stable or later (pull request #558), which checks for the hybrid app feature before reading xr/hybrid_app/enabled.
- **Trade-off:** Prevents false hybrid-mode activation in pure immersive Android builds.
- **Self-check (runtime):** Export both a standard immersive APK and a hybrid APK with Godot OpenXR Vendors 5.2.1-stable and launch each on headset. Pass when: The immersive APK launches directly into XR without hybrid-panel fallback, and the hybrid APK detects its configured mode.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-55-troubleshooting), [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-55-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/GodotVR/godot_openxr_vendors/pull/558), [2](https://github.com/GodotVR/godot_openxr_vendors/commit/38bbab5fff85)
- **Attribution:** Godot OpenXR Vendors plugin source and pull requests, licensed MIT; content paraphrased

### Godot OpenXR Vendors omits Android eye-tracking permission when eye-tracked foveated rendering is enabled without eye-gaze interaction (`ch_openxrvendors55_eye_tracked_foveated_rendering_missing_permission`)
- **Platforms / Engine / Language:** vr, mobile | `godot` | cpp
- **Symptom:** Enabling eye-tracked foveated rendering on Android XR or Meta Quest builds fails silently at runtime because the APK manifest lacks the eye-tracking permission unless eye-gaze interaction is also enabled.
- **Root cause:** android_xr_export_plugin.cpp and meta_export_plugin.cpp only injected the eye-tracking Android permission when eye-gaze interaction was enabled, ignoring standalone eye-tracked foveated rendering.
- **Fix:** Update to Godot OpenXR Vendors 5.2.0-stable or later (verified in 5.2.1-stable, pull request #551), which automatically requests the eye-tracking permission whenever eye-tracked foveated rendering is enabled.
- **Trade-off:** Users see the OS eye-tracking permission prompt at launch, which is required by store policy for dynamic foveation.
- **Self-check (build):** Enable eye-tracked foveated rendering with eye-gaze interaction disabled, export an Android APK, and inspect AndroidManifest.xml. Pass when: The exported manifest declares the required eye-tracking permission for Android XR / Meta.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-55-troubleshooting), [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-55-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/GodotVR/godot_openxr_vendors/pull/551), [2](https://github.com/GodotVR/godot_openxr_vendors/commit/4d2623bfea27)
- **Attribution:** Godot OpenXR Vendors plugin source and pull requests, licensed MIT; content paraphrased

### Phaser v4.3.0 removes standalone Phaser.Core.VisibilityHandler() and moves tab-visibility handling into Game (`ch_phaser55_visibility_handler_removed_moved_into_game`)
- **Platforms / Engine / Language:** web, mobile | `phaser` | js_ts
- **Symptom:** Web portal wrappers or custom analytics/ad-pause hooks that instantiate or monkey-patch Phaser.Core.VisibilityHandler() throw undefined errors after upgrading to Phaser v4.3.0.
- **Root cause:** Pull request #7438 removed Phaser.Core.VisibilityHandler() as a breaking change and moved visibility, blur, and focus handling directly into Phaser.Game.
- **Fix:** Subscribe to Phaser.Core.Events.HIDDEN, VISIBLE, BLUR, and FOCUS on game.events instead of referencing Phaser.Core.VisibilityHandler().
- **Trade-off:** Cleaner lifecycle ownership inside Game, but requires updating any portal SDK integration that touched VisibilityHandler directly.
- **Self-check (static):** Grep the codebase for VisibilityHandler and verify ad/audio pause hooks listen to game.events. Pass when: Zero references to Phaser.Core.VisibilityHandler remain and tab-switch audio/pause works in Phaser v4.3.0.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/pull/7438), [2](https://github.com/phaserjs/phaser/commit/2737aeff63e5)
- **Attribution:** Phaser source and pull requests, licensed MIT; content paraphrased

### PixiJS Assets.load() turns protocol-relative CDN URLs ('//cdn.example.com/...') into broken 404 relative paths (`ch_pixijs55_protocol_relative_cdn_urls_404_as_relative_paths`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** Calling Assets.load('//cdn.example.com/img/bunny.png') on a published web game requests https://game.example.com/cdn.example.com/img/bunny.png and fails with HTTP 404.
- **Root cause:** src/utils/path.ts treated '//' prefixes as ordinary relative paths instead of resolving them against the current page's protocol.
- **Fix:** Update to PixiJS v8.24.0 or later (pull request #12522), which resolves protocol-relative URLs using the page's protocol (or specify explicit https:// CDN URLs).
- **Trade-off:** Explicit https:// URLs remain best practice, while v8.24.0 prevents 404s when third-party web portals inject protocol-relative asset manifests.
- **Self-check (runtime):** Resolve a protocol-relative URL '//cdn.example.com/sprite.png' via PixiJS path utilities or Assets.load on an https:// page. Pass when: The resolved request URL is 'https://cdn.example.com/sprite.png' rather than prefixed with the page origin.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/pull/12522), [2](https://github.com/pixijs/pixijs/commit/b384afce0e10)
- **Attribution:** PixiJS source and pull requests, licensed MIT; content paraphrased

### Godot iOS and visionOS export reads ENV_APPLE_PLATFORM_PROFILE_UUID_DEBUG instead of _RELEASE for release provisioning profiles (`ch_godot55_ios_visionos_release_provisioning_profile_reads_debug_env`)
- **Platforms / Engine / Language:** mobile, vr | `godot` | cpp
- **Symptom:** CI pipelines exporting iOS or visionOS release builds via environment variables fail code signing or sign with the debug provisioning profile because the release UUID env var is ignored.
- **Root cause:** editor_export_platform_apple_embedded.h passed ENV_APPLE_PLATFORM_PROFILE_UUID_DEBUG instead of ENV_APPLE_PLATFORM_PROFILE_UUID_RELEASE when resolving release_provisioning_profile_uuid.
- **Fix:** On Godot 4.8-stable and earlier, set application/provisioning_profile_uuid_release directly in export_presets.cfg during CI. Pull request #126548 (merged on master after 4.8-stable, unreleased) fixes the env var lookup to ENV_APPLE_PLATFORM_PROFILE_UUID_RELEASE.
- **Trade-off:** Prevents accidental App Store / TestFlight upload rejections due to debug provisioning profiles.
- **Self-check (build):** Export an iOS/visionOS release IPA in CI with distinct debug and release provisioning profile UUID env vars set and inspect embedded.mobileprovision. Pass when: The exported release IPA embeds the release provisioning profile UUID.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-55-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-55-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/126548), [2](https://github.com/godotengine/godot/commit/d55ddfff0d45)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### Godot on Android resolves GDExtension library path to the temporary copy instead of the packaged source path (`ch_godot55_android_gdextension_uses_copied_lib_path_not_source`)
- **Platforms / Engine / Language:** mobile, vr | `godot` | cpp
- **Symptom:** Android mobile and Quest/Android XR builds using GDExtensions fail to locate sibling native assets or break path-based extension resolution because OS_Android reports the copied cache path rather than the source library path.
- **Root cause:** platform/android/os_android.cpp returned the temporary copied .so path when loading GDExtension libraries on Android.
- **Fix:** On Godot 4.8-stable and earlier, avoid deriving asset paths from the loaded GDExtension binary path on Android. Pull request #126792 (merged on master after 4.8-stable, unreleased) updates OS_Android to use the source library path for GDExtensions.
- **Trade-off:** Aligns Android GDExtension path resolution with desktop and iOS exports.
- **Self-check (runtime):** Export an Android APK with a GDExtension plugin and inspect the resolved library path logged at startup. Pass when: The GDExtension loads cleanly and resolves against the source library path.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-55-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-55-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/126792), [2](https://github.com/godotengine/godot/commit/b5b348525cab)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### Godot universal macOS/iOS LipO exporter crashes when an input binary's byte size is an exact multiple of the page size (`ch_godot55_lipo_export_crashes_when_binary_size_page_aligned`)
- **Platforms / Engine / Language:** pc, mobile | `godot` | cpp
- **Symptom:** Exporting a universal Apple binary intermittently crashes inside Godot's built-in LipO packer whenever one architecture slice happens to land on an exact page-size boundary.
- **Root cause:** editor/export/lipo.cpp and FileAccessPackedByteArray mishandled zero-padding edge cases when a slice size was already aligned to the page size.
- **Fix:** Update to Godot 4.8-stable or later (pull request #125595, backported to 4.7 via #125600), which handles page-aligned binary slices cleanly in LipO.
- **Trade-off:** None; eliminates seemingly random Apple release export crashes caused by minor binary size changes.
- **Self-check (build):** Run Godot's LipO universal binary export with a test binary padded to an exact 4096/16384-byte multiple. Pass when: LipO produces a valid universal Mach-O binary with exit code 0.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-55-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-55-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/125595), [2](https://github.com/godotengine/godot/commit/d8bde8186fd8)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### Bevy mobile builds on iOS and Android ignore BEVY_SETTINGS_DIR, breaking sandboxed preferences persistence (`ch_bevy55_mobile_ignores_bevy_settings_dir_env`)
- **Platforms / Engine / Language:** mobile | `bevy` | rust
- **Symptom:** Setting BEVY_SETTINGS_DIR to the mobile app's writable sandbox directory has no effect on iOS or Android, causing Bevy Settings reads/writes to fail on read-only paths.
- **Root cause:** crates/bevy_platform/src/dirs/mod.rs did not honor BEVY_SETTINGS_DIR across all Unix targets including iOS and Android.
- **Fix:** Pull request #26303 (merged on main after Bevy v0.20.1, unreleased) honors BEVY_SETTINGS_DIR on all Unix platforms including iOS and Android so mobile launchers can point Bevy at the app sandbox directory.
- **Trade-off:** Requires the native iOS/Android host wrapper to set BEVY_SETTINGS_DIR to the OS sandbox documents/files directory before Bevy boots.
- **Self-check (runtime):** Set BEVY_SETTINGS_DIR to the iOS/Android app sandbox path at startup and verify Bevy Settings writes persist across app restarts. Pass when: Settings files are created inside the sandbox directory and reload on next launch.
- **Playbooks:** [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/bevyengine/bevy/pull/26303), [2](https://github.com/bevyengine/bevy/commit/37f26e0fd378)
- **Attribution:** Bevy Engine source and pull requests, dual-licensed MIT or Apache-2.0; content paraphrased

### PlayCanvas glTF exporter forces GPU render-target readback and texture re-encoding instead of embedding original image assets (`ch_playcanvas55_gltf_exporter_reencodes_textures_needs_cpu_copy`)
- **Platforms / Engine / Language:** web, mobile | `playcanvas` | js_ts
- **Symptom:** Exporting user-generated content or runtime scenes to glTF from PlayCanvas balloons file size, degrades compressed textures, or fails when textures lack a CPU copy.
- **Root cause:** GltfExporter relied on CPU texture copies or render-target round-trips instead of embedding the original image asset bytes directly.
- **Fix:** Pull request #10497 (merged on main-v3 after PlayCanvas v2.25.0, targeting Engine V3, unreleased) embeds original image files for texture assets in GltfExporter and reads back textures without requiring a CPU copy.
- **Trade-off:** Preserves original image compression and avoids main-thread canvas re-encoding stalls during UGC export.
- **Self-check (measure):** Export a scene with PNG/WebP texture assets via GltfExporter and verify exported image byte size and absence of render-target readback stalls. Pass when: Original texture bytes are embedded directly without lossy re-encoding.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/playcanvas/engine/pull/10497), [2](https://github.com/playcanvas/engine/commit/943d8e551234)
- **Attribution:** PlayCanvas Engine source and pull requests, licensed MIT; content paraphrased

### PixiJS Assets resolver keeps serving the old URL when an alias is re-registered with a new cache-busting src (`ch_pixijs55_assets_resolver_stale_src_on_readded_alias`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** Hot-swapping a LiveOps banner or event sprite by re-adding an existing alias with a new cache-busting query string (e.g., my.png?t=1 -> my.png?t=2) logs an overwrite warning but still resolves to the old URL.
- **Root cause:** Resolver.ts logged 'already has key ... overwriting' when an alias was added a second time but failed to replace the stored asset mapping with the new src.
- **Fix:** Update to PixiJS v8.24.0 or later (pull request #12477), which resolves the newly registered src whenever an alias is re-added.
- **Trade-off:** Make sure to unload the previously cached texture before reloading the alias so GPU memory is not retained.
- **Self-check (runtime):** Register alias 'banner' with 'banner.png?t=1', then re-register 'banner' with 'banner.png?t=2', and call Assets.resolver.resolve('banner'). Pass when: resolve('banner').src returns 'banner.png?t=2'.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/pull/12477), [2](https://github.com/pixijs/pixijs/commit/9fc4122aba63)
- **Attribution:** PixiJS source and pull requests, licensed MIT; content paraphrased

### Three.js asset loaders previously lacked fetch priority and HTTP cache controls for tuning web game CDN startup waterfalls (`ch_threejs55_loaders_lack_fetch_priority_and_http_cache_controls`)
- **Platforms / Engine / Language:** web, mobile, vr | `threejs` | js_ts
- **Symptom:** Critical first-frame models and textures compete equally with low-priority background assets in the browser network queue, or LiveOps manifests serve stale HTTP-cached responses.
- **Root cause:** Three.js loaders did not expose fetch priority or Request.cache controls and did not forward them to internally created FileLoader/ImageBitmapLoader sub-loaders.
- **Fix:** Update to Three.js r188 or later (pull request #34936), which adds Loader.setPriority() and Loader.setCache() and forwards both settings to internally created sub-loaders.
- **Trade-off:** Setting priority='high' on too many assets dilutes scheduling gains; reserve 'high' for first-frame hero/UI assets and 'low' for streaming chunks.
- **Self-check (runtime):** Call loader.setPriority('high') and loader.setCache('no-cache') on a Three.js r188 loader and inspect the resulting fetch requests in Chrome DevTools Network panel. Pass when: Network requests reflect High fetch priority and bypass stale HTTP cache as configured.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/pull/34936), [2](https://github.com/mrdoob/three.js/commit/00e83040432b)
- **Attribution:** Three.js source and pull requests, licensed MIT; content paraphrased
