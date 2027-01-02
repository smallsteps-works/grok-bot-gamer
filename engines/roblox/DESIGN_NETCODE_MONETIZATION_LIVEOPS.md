# Roblox Engine Pack — Game Design, Netcode, DataStores, Monetization & LiveOps

> **Engine Pack:** `engines/roblox/` (Phase 1)  
> **Applies to:** [Stages 1, 8, 9, 10, 11, 12, 13, 14](../../lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md)  
> **Core Protocols Enforced:** [Protocol 1 (Scripted Math), Protocol 3 (Economy & `ProcessReceipt` Ledger), Protocol 5 (Playtest & Legibility Gate), Protocol 11 (Autoresearch Balance Loop), Protocol 13 (May 2026 Compliance & Approvals)](../../GAMING_BOT_OPERATING_MANUAL.md)

---

## Executive Summary & Architectural Takeaways for Grok Bot Gaming

A beginner with an idea and an AI builder can now assemble a playable Roblox prototype in hours rather than months—which means **game design clarity, server-authoritative security, crash-safe data/economy engineering, cross-platform controls, policy compliance, and discovery/LiveOps** are what separate shipped hits from dead places.

Six high-leverage truths surfaced repeatedly across X developer threads and 2025–2026 Roblox platform updates:
1. **The First 30 Seconds Decide D1 Retention:** Games without a legible scene, immediate action, and a concrete reward (item, badge, or currency drop—not just a "Welcome" popup) inside the first 30 seconds bleed half their players before minute two.
2. **Server Authority Is Now Native, But Input Validation Still Rules:** Roblox launched native **Server Authority** (prediction + rollback for physics/movement) into Studio Beta in Dec 2025 and GA in July 2026, eliminating basic speed/fly hacks without custom physics code—yet every `RemoteEvent`, `RemoteFunction`, `ProximityPrompt`, and shop transaction still requires strict server-side type, range, `NaN`, permission, and token-bucket rate-limit validation.
3. **DataStore & Purchase Handling = Accounting Ledger Discipline:** Using `ProfileStore` (session locking) and idempotent `MarketplaceService.ProcessReceipt` keyed on `receiptInfo.PurchaseId` mirrors double-entry bookkeeping: never trust a client balance, never grant a receipt twice, and never overwrite state without atomic `UpdateAsync` + session locks.
4. **Input Action System (IAS) Replaced Legacy Controls:** Roblox officially released **Input Action System (IAS)** in June 2026 and is phasing out legacy default PlayerScripts by 2027. Beginners should build cross-platform (PC, mobile, console) controls on IAS from day one instead of hardcoding keyboard keys.
5. **Monetization & Policy Compliance Tightened in 2025–2026:** **Creator Rewards** (daily engagement + audience expansion) replaced legacy Engagement-Based / Premium Payouts in July 2025; **Robux-payable In-Game Subscriptions** launched April 2026; and Roblox expanded its **Paid Random Items** policy in May 2026 to cover luck boosts, pity systems, and combination/enhancement rolls—requiring `PolicyService` gating and exact 100%-sum numerical odds disclosures.
6. **Discovery Runs on Thumbnails, Personalization, and LiveOps:** Activating **2+ active 16:9 (1920×1080) thumbnails** enables Home Page Thumbnail Personalization (reported lifts up to +50% CTR). Pair **Experience Configs** (`ConfigService`, up to 1,000 live keys without restarts) with **Experiments** (native A/B testing) and **Analytics Funnels** to iterate on live data instead of guessing.

---

## 1. Game Design, Core Loops & Genre Blueprints

### 1.1 Proven Beginner-Friendly Roblox Core Loops

Every sustainable Roblox game has a tight **core loop** (the 15–90 second repeatable action cycle) paired with a **meta loop** (what brings players back on Day 7 and Day 30). The full nested-loop spec, economy and progression rules, and the automated loop check are in [Game Loop Design](../../playbooks/game-loop-design.md).

| Genre | Core Loop (30–90s) | Meta / Long-Term Hook | Beginner MVP Scope | Common Pitfall |
| --- | --- | --- | --- | --- |
| **Obby / +1 Obby** | Jump obstacles → hit checkpoint → earn stage/speed | Rebirth/cosmetic trails, leaderboards, "+1 stat per second" simulation meta | 20–30 handcrafted stages + 3 checkpoints per zone | Pure obbies are hard to monetize and lose mid/long-term retention unless paired with a progression meta (noted by `@adaugusta`). |
| **Tycoon** | Passive income ticks / droppers → step on upgrade pad → unlock new base section → higher income rate | Rebirths, prestige multipliers, co-op/neighbor visiting, customization | 1 base plot template, 15–25 upgrade pads, 1 rebirth tier | Dead waiting time with nothing to do between purchases; fix with active mini-tasks or collection runs. |
| **Simulator / Collector** | Click/harvest/swing → fill backpack → sell for currency → buy stronger tool/pet/egg | New worlds/biomes, index/collection book, trading, leaderboards | 1 starter zone + 1 unlockable zone, 5 tools, 1 egg/crate | Relying on clone templates without a fresh mechanical twist—returning players of the original game burn out immediately (`@script_ing`). |
| **Round-Based / Party** | Short lobby countdown (15–30s) → 2–4 min match/minigame → podium & rewards | Cosmetics, titles, win streaks, seasonal map rotation | 1 lobby + 3 simple minigames/maps | Empty-server death spiral; must gracefully support 1–2 players or bots so solo joiners can play immediately. |
| **Horror / Co-op Escape** | Explore atmospheric map → solve simple objective/key → evade threat → escape | Multiple chapters, unlockable survival gear, co-op revives | 1 compact map, 1 AI threat, 3 key/switch objectives | Overly dark lighting or unclear objectives causing instant drop-off in the first 60 seconds. |
| **RPG / Action PvP** | Fight mob/player → earn XP/loot → equip/upgrade → tackle harder zone/opponent | Builds/classes, dungeons, clan/ranked seasons | 1 combat arena, 2–3 weapons, 1 enemy type or PvP queue | Over-scoping content before combat feel (hitstop, feedback, camera, controls) is fun. |

> **First-Principles Warning on Templates (`@script_ing`):** Cloning a trending template verbatim ("Don't Wake the Sleeping X") fails because players who already played the original experience treat your clone as a repeat session and churn fast. Use genre blueprints for *structure*, not copy-pasted themes or mechanics.

### 1.2 FTUE (First-Time User Experience — The First 30–60 Seconds)

Official Roblox Onboarding docs and X creator audits converge on the same rule: **FTUE is not a text popup tutorial—it is the player's gut feeling of legibility, agency, and payoff in the first 30–90 seconds.**

**The First 60 Seconds Template** (synthesized from Roblox Creator Hub Onboarding docs & community UX playbooks):
- **0–3s (Readable Spawn):** Spawn facing the action with zero wall-of-text dialogs. Clear focal landmark and directional cue (beam, glowing pad, or arrow).
- **3–10s (First Action Available):** One obvious, zero-friction interaction (collect an object, step on a free starter pad, swing a tool).
- **10–20s (First Reward + Juice):** Concrete drop—an item, badge, or currency burst with audio, particle, and UI feedback. In an X audit of 40 Roblox games under 50K visits, `@Veximo_` observed that games achieving 20%+ D1 retention consistently delivered an actual reward (item/badge/currency) within 30 seconds, whereas games without one lost half their players before minute two.
- **20–45s (First Decision / Upgrade):** Let the player immediately spend that first reward to feel progression.
- **45–60s (Preview Bigger Goal + Social Cue):** Show a visible next milestone (locked gate, next tier, other players' cool bases/gear) so the player forms a goal before leaving.

**Beginner Audit Habit (`@TrevorJoey`, `@smartyrbx`):** Record a fresh alt account playing your game blind. Watch the exact second they hesitate, spin the camera, or stop moving—and fix that single friction point before adding new features.

**Genre UX smart defaults:** For the player-expected lobby flow, camera and movement rules, HUD layout, mobile touch ergonomics, and anti-patterns of each genre, apply [GENRE_UX_CONVENTIONS.md](GENRE_UX_CONVENTIONS.md) by default during spec and build.

### 1.3 Retention Drivers (D1 / D7 / D30, Session Length & Social Hooks)

- **D1 Retention:** Driven almost entirely by FTUE completion, core-loop clarity, and game feel (impact, smooth UI, responsive camera/controls — `@official21202`).
- **D7 Retention:** Driven by *replayability* and multi-session goals (progression trees, unlockable zones, collection indexes, daily quests)—not spamming hollow login rewards (`@_nmwm__`).
- **D30 Retention:** Increasingly weighted by Roblox's Home Recommendations algorithm (`@EvanZir`). Driven by social/multiplayer loops (co-op goals, trading, leaderboards, friend invites, altruistic helping mechanics highlighted in RDC25 talks) and predictable LiveOps content cadence.

### 1.4 Scoping an MVP So a Beginner Actually Ships

For Grok Bot Gaming's guided workflow, enforce a strict **Vertical Slice MVP**:
1. **One Core Loop, End-to-End:** Action → Reward → Upgrade → Repeat.
2. **One Map / Zone:** Polish lighting, readability, and 60 FPS mobile performance in a small space before building World 2.
3. **Zero Premature Systems:** Ship without clans, complex trading, or 50 cosmetics. Add them only after D1 retention and onboarding funnel completion prove the core loop works.
4. **Ship to Private/Unlisted Playtest Early:** Validate with 3–5 real testers watching their first 60 seconds before spending a single dollar on Sponsored Ads.

---

## 2. Multiplayer Netcode, Server Authority & Anti-Cheat

### 2.1 The Golden Rule: Never Trust the Client

Every `LocalScript`, client memory value, and incoming network packet can be inspected, modified, or spoofed by exploiters (`@rainstyn`, Roblox Client-Server Boundary docs). **Client-only anti-cheat checks are trivially bypassed and should never be relied upon as a security boundary.**

**Rule of Intent vs. Execution:**
- The **client** sends *intent* ("I clicked buy on `Sword_Iron`" or "I fired toward direction `D`").
- The **server** owns *state and execution* (looks up the canonical price from a server table, checks balance, deducts currency, grants the item, and replicates the result).

### 2.2 Validating RemoteEvents, RemoteFunctions & Client-Triggered Instances

From official Roblox `Securing the client-server boundary` documentation:
1. **Context / Permission Validation:** Is the player alive, in the right match state, within interaction distance, and authorized to perform this action?
2. **Type & Structure Validation:** Check `typeof(arg) == "number"` (or use a typed networking IDL like Blink/Zap/ByteNet). Reject unexpected tables, oversized strings, or deeply nested payloads.
3. **Value Validation & The `NaN` Trap:** Always check bounds (`amount > 0 and amount <= MAX`) AND guard against `NaN` (`if amount ~= amount then return end`) and `math.huge` (`math.abs(amount) == math.huge`). In Luau, `NaN < 0` evaluates to `false`, which lets exploiters bypass naive `if amount < 0 then return end` shop checks and corrupt balances!
4. **Token-Bucket Rate Limiting:** Wrap every `RemoteEvent` handler in a per-player cooldown or token bucket so exploiters cannot flood the server with 1,000 requests/sec to lag or DoS the instance.
5. **Securing Built-In Triggers:** `ProximityPrompt`, `ClickDetector`, and `DragDetector` all fire server events initiated by clients—always re-verify distance (`(playerPos - targetPos).Magnitude <= maxDist + tolerance`), line-of-sight/state, and cooldown on the server.
6. **Client-to-Client Relay:** Never blindly relay arbitrary client payloads to other clients (prevents chat/UI spoofing and rich-text/asset spam).

### 2.3 Native Roblox Server Authority (2025–2026)

- **Timeline:** Studio Beta launched **Dec 9, 2025** (`@Roblox`), and **General Availability rolled out July 2026** (`@HelloItsVG`, `@Roblox`).
- **How It Works:** Moves physics and character simulation authority to the server while running **client-side prediction + server rollback/reconciliation**, blocking classic physics-based exploits (speed hacks, fly hacks, noclip, teleport) without writing brittle custom anti-cheat scripts.
- **Real-World Trade-Offs (from X devs):**
  - Great default for competitive combat, racing, sports, and obbies where physics integrity matters.
  - Community developers (`@zeejayym`, `@SmileyTheGoober`) note that high-latency players can feel harsher rollback/misprediction when Roblox spins up servers far from the player's region, so fast-paced games still benefit from tuning rollback tolerances and pairing Server Authority with gameplay-level sanity checks.

### 2.4 Open-Source Networking & Anti-Cheat Modules

| Project | Category | Why It Matters for Beginners / Grok Bot Gaming | Source |
| --- | --- | --- | --- |
| **Blink** (`1Axen/blink`) | Buffer Networking IDL Compiler | Compiles schemas into ultra-fast Luau buffer serialization; automatically **validates all client-sent types/bounds** before game code runs and shrinks bandwidth. | `https://github.com/1Axen/blink` |
| **ByteNet / Zap / BridgeNet2** | Typed Networking Libraries | Popular open-source alternatives for structured, lower-bandwidth RemoteEvent abstraction with schema validation. | Community comparisons (e.g., `RoExpress/COMPARISON.md`) |
| **roblox-movement-anticheat** (`rayanux/roblox-movement-anticheat`) | Server-Side Movement Anti-Cheat | Lightweight, configurable server-side movement sample validation and rubber-band correction for places not using full Server Authority. | `https://github.com/rayanux/roblox-movement-anticheat` |
| **Chickynoid** | Server-Authoritative Character Controller | Well-known open-source reference architecture for custom server-authoritative character movement & rollback on Roblox. | Open-source Roblox ecosystem |

### 2.5 Common Beginner Exploit Vectors Checklist
- Passing negative or `NaN` quantities to a shop `BuyItem` remote.
- Sending the item's *price* from the client instead of looking up the price by `itemId` on the server.
- Allowing a client to pass arbitrary damage numbers or target any player across the map on a `DealDamage` remote.
- Leaving `RemoteEvent` admin/debug commands accessible without checking `player.UserId` against an explicit server allowlist.
- Storing currency or inventory inside client-editable attributes/values and reading them back on the server.

---

## 3. DataStore Reliability & Economy Integrity

### 3.1 Session Locking & Why Raw `SetAsync` Causes Data Loss & Item Duping

In Roblox, players can disconnect and rejoin another server in seconds—or crash mid-session—before the previous server finishes saving. Using raw `DataStore:GetAsync()` + `SetAsync()` causes:
- **Last-write-wins overwrites** (wiping recent purchases or progress).
- **Item duplication exploits** (player trades an item on Server A, crashes/leaves before save, rejoins Server B with the old snapshot).

**The Industry Standard: `ProfileStore` (`MadStudioRoblox/ProfileStore`)**
- Created by `@lolerismad` (successor to `ProfileService`), used by top Roblox titles including *Grow A Garden* and the #1 Roblox experience (`@lolerismad` on X).
- Enforces **session locking** via atomic `UpdateAsync` loops: only one server can hold a player's active profile lock at a time, with periodic auto-saving, graceful release on `PlayerRemoving` / `game:BindToClose`, and `Profile:Reconcile()` to safely backfill new schema fields on updates.

**Cross-Server Crash-Safe Transactions: `Accord` (`@frrazers`, Dec 2026)**
- Open-source DataStore library combining ProfileStore-style player data with **cross-server atomic transactions that survive server crashes**, specifically targeting trade item-duplication bugs when a server dies mid-trade.

### 3.2 `ProcessReceipt` Idempotency = Accounting / Bookkeeping Ledger Discipline

> **Direct Cross-Bot Synergy (Bookkeeping Accountant Bot → Grok Bot Gaming):**  
> Roblox's `MarketplaceService.ProcessReceipt` callback is a **financial ledger settlement loop**. Roblox may invoke `ProcessReceipt` **multiple times for the exact same purchase** (if a server crashes before returning `PurchaseGranted`, or on rejoin). Treating it like a double-entry ledger prevents both double-granting exploits and lost-purchase player support nightmares.

**Mandatory `ProcessReceipt` Rules (Official Roblox Docs + ProfileStore DevProducts Guide):**
1. **Only ONE `ProcessReceipt` callback** can be assigned per place (assigning a second overwrites the first).
2. **Idempotency Key = `receiptInfo.PurchaseId`:** Before granting anything, check if `PurchaseId` is already recorded in the player's persisted purchase ledger (e.g., a bounded list/map inside `Profile.Data.ProcessedReceipts` or an `UpdateAsync`-backed receipts DataStore).
3. **Grant + Record Atomically, Confirm Persistence First:**
   - If `PurchaseId` is already recorded → return `Enum.ProductPurchaseDecision.PurchaseGranted` immediately *without* granting again.
   - Otherwise → mutate `Profile.Data` to both grant the reward AND append `PurchaseId`, wait for `Profile` save confirmation (`Profile.LastSavedData` updated), and **only then** return `Enum.ProductPurchaseDecision.PurchaseGranted`.
   - If the player's profile isn't loaded or saving fails → return `Enum.ProductPurchaseDecision.NotProcessedYet` so Roblox safely retries later (and refunds the player automatically if unprocessed after 3 days).
4. **Audit Trail:** Keep a ring buffer (e.g., last 50–100 `PurchaseId`s) per profile so the DataStore payload never hits the 4 MB key limit while guaranteeing idempotency across retries.

### 3.3 Data Versioning, Migration & Rollback Safety
- **Always include `SchemaVersion = 1` in `Profile.Data`.**
- **Additive changes:** Use `Profile:Reconcile()` to populate new default keys without touching existing player data.
- **Breaking migrations:** Write pure, deterministic migration functions (`v1 -> v2 -> v3`) that run on load *before* gameplay starts, and test them on cloned staging DataStore scopes before publishing (`@RoyaleHistory` / `@_VoidDweller` highlight how unguarded schema updates wipe player inventories).
- **Never delete old keys immediately** in a major migration; keep a read-only backup key or shadow field for 1–2 releases in case a rollback is needed.

---

## 4. Performance, Memory & Cross-Platform Optimization

### 4.1 Profiling with MicroProfiler
- **MicroProfiler** (`Ctrl+Alt+F6` / Studio & mobile dumps) is the primary tool for diagnosing frame-time spikes against a **16.6 ms (60 FPS)** or **33.3 ms (30 FPS low-end mobile)** frame budget.
- Common beginner culprits visible in MicroProfiler:
  - Unthrottled `RunService.Heartbeat` / `RenderStepped` loops doing raycasts, `FindFirstChild` tree scans, or UI layout recalculations every frame.
  - Excessive `StreamingEnabled` load/unload churn (`heartbeatInternal > waitUntilEmpty > process > task()` spikes reported on DevForum).
  - Unanchored parts with unnecessary `CanCollide` / `CanTouch` / `CanQuery` enabled.

### 4.2 Luau Heap & Memory Leak Prevention
- **Primary Leak Sources in Roblox:**
  1. Disconnected players left in server tables (`playerData[player] = ...` never cleared on `PlayerRemoving`).
  2. Orphaned `RBXScriptConnection`s on destroyed UI/instances or global services (`RunService`, `UserInputService`).
  3. Uncleaned `task.spawn` / `while true do` loops holding upvalue references to destroyed characters or maps.
- **Standard Open-Source Pattern:** Use a lifecycle cleanup container—**Trove** (`Sleitnick/RbxUtil`) or **Janitor** (`howmanysmall/Janitor`)—to bind every connection, temporary instance, and task to an entity/session and call `:Destroy()` / `:Clean()` in one line. (Lightweight frameworks like **Loom**, shared by `@amirthekingg`, bundle object pooling + Trove cleanup by default.)

### 4.3 `StreamingEnabled` Best Practices
- Turn on `Workspace.StreamingEnabled = true` for large maps so mobile devices (which make up the majority of Roblox's playerbase) don't OOM-crash.
- **Critical Beginner Gotcha:** Under `StreamingEnabled`, `LocalScript`s cannot assume `workspace.SomePart` exists at join time!
  - Use `CollectionService` tags (`GetInstanceAddedSignal` / `GetInstanceRemovedSignal`) or `WaitForChild` with timeouts for streamed objects.
  - Set `ModelStreamingMode = Enum.ModelStreamingMode.Atomic` on small interactive models (e.g., a shop stand or vehicle) whose parts must arrive together, and `Persistent` only for essential global landmarks.

### 4.4 Cross-Platform Input: Input Action System (IAS) vs. `ContextActionService`
- **Major 2026 Platform Shift:** Roblox launched **Input Action System (IAS)** in Studio Beta (May 2025) and **officially released IAS in June 2026** (`@Roblox`, `@RoUtil`). Roblox is moving its default PlayerScripts to IAS and phasing out legacy default scripts by **2027**.
- **Why Beginners Should Use IAS:** Define abstract *actions* (`Jump`, `Interact`, `Attack`, `Sprint`) once, then bind keyboard, mouse, gamepad, and touch UI buttons declaratively—without writing fragile device-detection hacks (`@TenebrisNoctua` notes Roblox intentionally pushes abstract input + responsive UI scaling APIs rather than explicit device-type APIs).
- **Legacy Note:** `ContextActionService` still works for simple contextual mobile buttons, but new tutorials and Grok Bot Gaming templates should default to **Input Action System (IAS)**.

### 4.5 Mobile Frame Budgets, Localization & Accessibility
- **Mobile-First UX:** Keep tap targets large (minimum ~44–48px equivalent), avoid hover-only tooltips, test in Studio's Device Emulator (iPhone SE / low-end Android), and use `UIScale` / `UIAspectRatioConstraint` / `AutomaticSize` instead of pixel-offset layouts.
- **Localization:** Enable Roblox's Cloud Localization Table and avoid concatenating translated strings inside Luau code (use parameterized format strings like `"You earned {amount} Coins"`).
- **Accessibility:** Add `alt` text to thumbnails, support colorblind-friendly visual cues (icons + shapes, not color alone), keep text contrast high, and provide volume/SFX/music sliders + reduced-motion toggles.

---

## 5. Monetization, Compliance & Safety

### 5.1 Monetization Pillars (2025–2026 Current State)

| Mechanism | Best Use Case | Key 2025–2026 Platform Rules |
| --- | --- | --- |
| **Game Passes** | Permanent account unlocks (VIP, 2× Carry Capacity, Extra Plot, Radio) | Check ownership via `UserOwnsGamePassAsync` + cache in server session; also listen to `PromptGamePassPurchaseFinished` for instant in-session unlock. |
| **Developer Products** | Repeatable consumables (Currency packs, revives, boosts, gift passes) | Must be fulfilled idempotently via `MarketplaceService.ProcessReceipt` (`PurchaseId` ledger). |
| **In-Game Subscriptions** | Monthly VIP perks, seasonal clubs, recurring cosmetic drops | As of **April 10, 2026**, players can **pay for in-game subscriptions with Robux** (`@Roblox`), dramatically lowering friction for younger/mobile audiences. |
| **Creator Rewards** *(replaced Premium Payouts)* | Passive revenue from engaged daily players & bringing new/returning users | **Launched July 24, 2025**, replacing legacy Engagement-Based Payouts (EBP / Premium Payouts) and Creator Affiliate programs. Pays via two transparent tracks: **Daily Engagement Reward** and **Audience Expansion Reward**. |
| **UGC / Avatar Items** | Branded cosmetics sold inside your experience | Great viral loop when players wear your game's items across Roblox. |

### 5.2 `PolicyService` & Expanded Paid Random Items Compliance (May 2026)

Roblox expanded its **Paid Random Items** policy in **May 2026** (`@RoUtil`, official Creator Hub `paid-random-items.md`). Any randomized item purchased **directly with Robux OR indirectly with Robux-purchasable currency** is covered—including:
- **Capsule items:** Prize wheels, pet eggs, loot chests.
- **Enhancement items:** Potions with random duration, upgrade scrolls with success/fail chance.
- **Combination items:** Fusing/synthesizing two eggs for a chance at a higher rarity.
- **Probability modifiers:** **Luck boosts, pity systems, enhanced resource drops, rate-up scrolls.**

**Mandatory Compliance Checklist:**
1. **Call `PolicyService:GetPolicyInfoForPlayerAsync(player)` on join** (wrapped in `pcall`, cached per session).
2. **Gate restricted features:**
   - If `policy.ArePaidRandomItemsRestricted == true` → hide or disable all paid random item purchases (and Robux-funded luck boosts/eggs) for that player (required in regions like Belgium/Netherlands/etc.).
   - Check `policy.AllowedExternalLinkReferences` before displaying Discord/X/YouTube links in-game.
   - Check `policy.IsPaidItemTradingAllowed` before enabling trading of paid items.
3. **Display Exact Numerical Odds Prior to Purchase:**
   - Show all possible final outcomes as **probability percentages summing to 100%**.
   - If too many items exist to fit in 3D view, provide a clickable popup clearly labeled **"Info"** or **"Details"** (a bare `(i)` icon without a descriptive word is **not compliant**).
   - For long decimals, round to ≥4 decimal places past the first non-zero digit and include the official rounding disclaimer.

### 5.3 Content Maturity Labels & Kid-Safe Design
- **Content Maturity Questionnaire** (Creator Hub → Audience → Content Maturity, replacing legacy Age Guidelines): Must be completed accurately before publishing or your experience is restricted/unplayable for most accounts.
- **Kid-Safe Design Defaults:**
  - Filter all user-generated text (custom pet names, signs, clan tags) through `TextService:FilterStringAsync`—never display unfiltered player input.
  - Avoid dark patterns (fake countdown timers, misleading close buttons, accidental one-tap Robux prompts placed where players spam-click).
  - Never solicit off-platform PII or unmoderated voice/chat handles.

---

## 6. Publishing, Discovery, Analytics & LiveOps

### 6.1 Roblox Analytics Dashboard & Benchmarks

Official Creator Hub Analytics (`analytics-dashboard.md`, `funnel-events`, `retention`) provides built-in instrumentation with **50th–90th percentile benchmarks against similar experiences** and **retention broken down by acquisition source** (launched Oct 2025):
- **Onboarding & Custom Funnels (`AnalyticsService:LogOnboardingFunnelStepEvent` / `LogFunnelStepEvent`):** Track every step of the first 60 seconds (`Joined → Moved → First Action → First Reward → First Upgrade`) to see the exact step where players drop off.
- **Economy Events (`AnalyticsService:LogEconomyEvent`):** Track currency sources (faucets) vs. sinks to catch hyperinflation or paywalls early.
- **Core KPIs Evaluated by Studios & Roblox Discovery (`@RoScouts`, Creator Hub):**
  1. **D1 / D7 / D30 Retention** (e.g., Roblox's own benchmark example shows a typical peer band around ~12%–19% D1; top-performing breakout games push 20%+ D1).
  2. **Average Session Time / Engagement**
  3. **QPTR (Qualified Play-Through Rate) & Home Recommendation CTR**
  4. **Monetization (ARPDAU / Payer Conversion)**

### 6.2 Home Recommendations, Thumbnails, Personalization & Ads

- **Algorithm Shift (2025–2026):** Roblox updated its *Recommended for You* algorithm (`@Roblox`, March 2025) and placed heavier weight on **D30 retention** (`@EvanZir`, Dec 2026). Games that hook players fast *and* sustain multi-week communities outperform one-week viral spikes.
- **Thumbnails & Personalization (`thumbnails.md`):**
  - Upload **16:9 images at 1920×1080 px** (`.png`/`.jpg`; up to 10 slots, plus up to 3 free gameplay video uploads/month).
  - **Activate 2 or more thumbnails** to turn on **Home Page Thumbnail Personalization**—Roblox automatically matches the highest-converting thumbnail to each user segment (Roblox docs report lifts up to **+50%**).
  - **Design Rule (`@FundsaMentalism`):** Compare your icon/thumbnail side-by-side with top chart games: **one clear focal subject/face, high-contrast bright color, one readable visual promise**—never a blurry raw Studio lobby screenshot.
- **Roblox Sponsored Ads & CTR Reality Check (`@CaptainAmado`, `@FundsaMentalism`, `@do_glitched`):**
  - Roblox guidance: aim above **1% CTR** minimum, target **3%–5%+ CTR** for efficient spend.
  - **Never scale ad spend before fixing FTUE and thumbnails:** Spending $180 at 1.1% CTR with 0% D1 retention proves the *thumbnail and first 30 seconds* are broken, not the ad system.

### 6.3 LiveOps: Experience Configs, Experiments & Update Cadence

- **Experience Configs (`ConfigService`, `configs.md`):**
  - Store up to **1,000 live key-value configs** (`string`, `number`, `boolean`, or `JSON`) on Creator Hub and read them via `ConfigService:GetConfigAsync():GetValue("key")`—**no server restarts or republishes required**.
  - Use cases: feature flags (kill-switch a buggy mechanic instantly), live economy/boss tuning, scheduled holiday events, and targeted values (e.g., extra starter shield for new players).
- **Experiments (Native A/B Testing):**
  - Run controlled A/B tests directly on onboarding steps (e.g., guided arrow vs. dialogue popup), shop prices, or reward pacing, and read causal D1/funnel lift right in Creator Hub.
- **Release Checklist & Cadence:**
  1. Complete Content Maturity Questionnaire + `PolicyService` audit.
  2. Verify `ProfileStore` session locking + `ProcessReceipt` idempotency in a live multi-server test.
  3. Test on Mobile Emulator (touch IAS controls + `StreamingEnabled` + <33ms frame time).
  4. Instrument Onboarding Funnel (`AnalyticsService`) + activate ≥2 1920×1080 thumbnails.
  5. Maintain a sustainable **weekly or bi-weekly LiveOps cadence** (small QoL/bugfix drops + scheduled content updates + Config-driven weekend events) without burning out.

---

## 7. Notable X Threads, Creators & Open-Source Releases Found

### 7.1 Verified X Posts & Creator Takeaways

| Creator | Date | Engagement | Verified URL | Key Takeaway |
| --- | --- | --- | --- | --- |
| **@0xKense1** | 2026-11-21 | 1,545L / 90RT / 2,361BM | `https://x.com/0xKense1/status/2124248203629306061` | Curated 14 open-source GitHub repos for AI-assisted Roblox Studio dev (Rojo, Wally, typed networking, ProfileStore data saving, Studio MCP, Luau agent skills). |
| **@EvanZir** | 2026-12-04 | 992L / 78RT / 324BM | `https://x.com/EvanZir/status/2128881302178775406` | Deep-dive critique on Roblox's 2026 Home Recommendations shift toward D30 retention and why new games must build sticky communities quickly. |
| **@Roblox** | 2025-05-19 | 899L / 60RT / 87BM | `https://x.com/Roblox/status/1924559244881494278` | Official launch announcement of **Input Action System (IAS)** Studio Beta for cross-platform controls. |
| **@Roblox** | 2026-07-13 | 647L / 71RT / 79BM | `https://x.com/Roblox/status/2076704750897070371` | Official **Server Authority** rollout post highlighting fewer exploits and consistent physics gameplay. |
| **@Roblox** | 2026-04-10 | 616L / 58RT / 60BM | `https://x.com/Roblox/status/2042634412316357054` | Official announcement that players can pay for **in-game subscriptions with Robux**. |
| **@Roblox** | 2025-03-31 | 503L / 34RT / 31BM | `https://x.com/Roblox/status/1906746417991000244` | Launch of updated **Recommended for You** algorithm and transparent **Creator Analytics Dashboard**. |
| **@lolerismad** | 2025-06-16 | 372L / 7RT / 90BM | `https://x.com/lolerismad/status/1934666444660150570` | Author of **ProfileStore** & **Replica** confirming top hits (*Grow A Garden*, #1 Roblox game) rely on ProfileStore in production. |
| **@RoUtil** | 2026-06-11 | 281L / 12RT / 101BM | `https://x.com/RoUtil/status/2065136799790293135` | **Input Action System (IAS)** official GA release; notes legacy default PlayerScripts will be phased out by 2027. |
| **@RoUtil** | 2026-05-26 | 191L / 4RT / 72BM | `https://x.com/RoUtil/status/2059344970994053348` | Summary of Roblox's expanded **Paid Random Items** policy (eggs, crates, pity systems, luck boosts) and `PolicyService` enforcement. |
| **@script_ing** | 2025-11-28 | 65L / 3RT / 37BM | `https://x.com/script_ing/status/1994386565678703010` | First-principles argument against raw template cloning; why originality drives D1/D7 retention and new-player discovery. |
| **@HelloItsVG** | 2026-07-09 | 60L / 5RT / 8BM | `https://x.com/HelloItsVG/status/2075276876017258895` | Breakdown of **Server Authority** GA: prediction + rollback blocks speed/physics hacks without custom anti-cheat code. |
| **@smartyrbx** | 2026-10-05 | 36L / 0RT / 27BM | `https://x.com/smartyrbx/status/2107134750049919193` | "Make your game idiot-proof first"—perfect core loops fail if onboarding bleeds players before they try it. |
| **@frrazers** | 2026-12-19 | 24L / 0RT / 16BM | `https://x.com/frrazers/status/2134113613879415097` | Open-source release of **Accord**: ProfileStore-style DataStore library with crash-safe cross-server trade transactions. |
| **@amirthekingg** | 2026-03-24 | 6L / 2RT / 1BM | `https://x.com/amirthekingg/status/2036344430140006862` | Open-source release of **Loom**: lightweight Roblox framework bundling safe networking, DataStores, object pooling, and Trove memory cleanup. |
| **@TrevorJoey** | 2026-07-03 | 4L / 0RT / 0BM | `https://x.com/TrevorJoey/status/2073142321537761535` | Practical FTUE debugging method: record a fresh alt account's first 30 seconds and fix the exact moment they hesitate. |
| **@FundsaMentalism** | 2026-12-13 | 3L / 0RT / 1BM | `https://x.com/FundsaMentalism/status/2132170298548191443` | Real Sponsored Ads postmortem ($180, 1.1% CTR, 71 plays, 0 D1): why weak thumbnails/game pages—not Roblox Ads—kill acquisition. |
| **@Veximo_** | 2026-09-18 | 1L / 0RT / 0BM | `https://x.com/Veximo_/status/2101045605447680107` | Audit of 40 small Roblox games (<50K visits): 20%+ D1 games all delivered a concrete item/badge/currency reward inside the first 30 seconds. |

### 7.2 Verified Open-Source Repositories & Official Primary References

**Open-Source Repositories:**
- **ProfileStore (DataStore + Session Locking):** `https://github.com/MadStudioRoblox/ProfileStore` (DevProducts guide: `https://madstudioroblox.github.io/ProfileStore/devproducts/`)
- **Blink (Typed Buffer Networking IDL + Validation):** `https://github.com/1Axen/blink`
- **Server-Side Movement Anti-Cheat:** `https://github.com/rayanux/roblox-movement-anticheat`
- **Roblox Obsidian Vault (Game Design & First-60s Onboarding Reference):** `https://github.com/Filhao2019/Roblox-Obsidian-Vault/blob/main/02%20Game%20Design/Onboarding%20and%20First%20Session.md`

**Official Roblox Creator Hub Primary Docs:**
- **Client-Server Security Boundary:** `https://create.roblox.com/docs/scripting/security/client-server-boundary`
- **MarketplaceService.ProcessReceipt:** `https://create.roblox.com/docs/reference/engine/classes/MarketplaceService/ProcessReceipt`
- **PolicyService:** `https://create.roblox.com/docs/reference/engine/classes/PolicyService`
- **Paid Random Items Policy Guidelines:** `https://create.roblox.com/docs/production/monetization/paid-random-items`
- **Creator Rewards (replaced Premium Payouts):** `https://create.roblox.com/docs/creator-rewards`
- **Content Maturity & Compliance:** `https://create.roblox.com/docs/production/promotion/content-maturity`
- **Onboarding (FTUE):** `https://create.roblox.com/docs/production/game-design/onboarding`
- **Analytics Dashboard & Funnel Events:** `https://create.roblox.com/docs/production/analytics/analytics-dashboard` and `https://create.roblox.com/docs/production/analytics/funnel-events`
- **Thumbnails & Home Page Personalization:** `https://create.roblox.com/docs/production/publishing/thumbnails`
- **Experience Configs (`ConfigService`):** `https://create.roblox.com/docs/production/configs`
- **Experiments (A/B Testing):** `https://create.roblox.com/docs/production/experiments`
- **MicroProfiler:** `https://create.roblox.com/docs/performance-optimization/microprofiler`

## Wave 2 Challenge Playbook & Micro-Insights

Apply these silently under Core Principle #0. Surface a detail only when the creator hits the symptom or asks. Each entry is a `challenge` or `failure_mode` node in `ontology/shards/`.

#### Roblox game cannot reach players under 16 (`ch_roblox_kids_select_publish`)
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

## Wave 44 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[Roblox progression analytics events are logged but do not appear in Roblox charts](../../textbook/domains/D16-publishing-marketing-monetization-and-liveops.md):** `ch_roblox_progression_analytics_events_not_shown_in_charts` ([D16 shard](../../ontology/shards/D16.jsonl)). Record level progression with AnalyticsService:LogCustomEvent() or the funnel events used by Roblox analytics. Send custom events from a server Script in a published game, because custom events cannot be sent from the client or Studio. Self-check: Scan scripts for the four progression logging calls and, in a published test build, send the replacement event and check the corresponding analytics view.
- **[Roblox bulk badge lookup returns a different order or omits badges from other experiences](../../textbook/domains/D16-publishing-marketing-monetization-and-liveops.md):** `ch_roblox_getuserbadges_unordered_and_omits_cross_experience_badges` ([D16 shard](../../ontology/shards/D16.jsonl)). Build a lookup table keyed by each returned BadgeId instead of matching positions. Split requests into batches of up to 100. Run server checks for cross-experience badges while the player is in the server, and do not permanently store a missing cross-experience badge as unowned based on an offline lookup. Self-check: Process a test response with some badges missing and the remaining entries reordered, and compare the unlock decisions with the expected result for each BadgeId.
- **[Roblox screenshots saved by the game do not appear when reading the capture gallery](../../textbook/domains/D16-publishing-marketing-monetization-and-liveops.md):** `ch_roblox_gallery_read_excludes_game_saved_screenshots` ([D16 shard](../../ontology/shards/D16.jsonl)). Keep a client-side list of the captures the game itself takes during the current session and show that list alongside the gallery results. Do not use ReadCapturesFromGalleryAsync() as the sole record of screenshots created by the game. Self-check: In a client play test, take a screenshot with CaptureScreenshot(), save it through PromptSaveCapturesToGallery(), and compare the gallery read result with the game's combined view.
- **[Roblox PlayerOwnsAssetAsync errors for private inventories or gives unusable results for passes and products](../../textbook/domains/D16-publishing-marketing-monetization-and-liveops.md):** `ch_roblox_playerownsasset_inventory_visibility_and_wrong_item_types` ([D16 shard](../../ontology/shards/D16.jsonl)). Check other players' assets from a server Script and wrap the yielding call in pcall. Use MarketplaceService:UserOwnsGamePassAsync() for passes, and record developer product purchases in the game's server-side data store. Self-check: Test the shop logic with an asset, a pass and a developer product, and simulate a thrown inventory query; verify that each case uses the right lookup and that an error is not treated as a confirmed purchase or non-purchase.
- **[Roblox event RSVP prompts return an error after the event starts](../../textbook/domains/D16-publishing-marketing-monetization-and-liveops.md):** `ch_roblox_event_rsvp_fails_after_event_starts` ([D16 shard](../../ontology/shards/D16.jsonl)). On the client, load events with SocialService:GetUpcomingExperienceEventsAsync() instead of hardcoding an event ID. That list includes events that are currently active, so check each event's HasStarted field. Show the optional RSVP prompt only when HasStarted is false, and switch the button to join or hide it when the event starts. Let the player dismiss the prompt without penalty. Self-check: Run the event UI against upcoming, started and other-experience event fixtures and record whether it calls the RSVP methods.
- **[Roblox Player:IsVerified() always returns false in Studio tests](../../textbook/domains/D16-publishing-marketing-monetization-and-liveops.md):** `ch_roblox_player_isverified_always_false_in_studio` ([D16 shard](../../ontology/shards/D16.jsonl)). Call Player:IsVerified() only from a server Script. Inject a test value for Studio tests without shipping that bypass to live servers, and verify the real behavior in a published test environment. Explain plainly to unverified players why a feature needs verification. Self-check: Run the automated server test with verified and unverified fixtures, and statically check that no LocalScript calls Player:IsVerified().
