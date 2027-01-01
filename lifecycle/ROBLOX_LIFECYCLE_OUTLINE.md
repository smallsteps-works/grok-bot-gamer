# Master Roblox Game Development Lifecycle (Stages 0–14)

This outline maps the complete journey from a napkin idea to a live, thriving Roblox experience. **Stages 0–14 are intentionally engine-neutral at the top level** so Phase 2 engine packs (Godot, Unity, Unreal, WebGL) reuse the exact same milestones and exit gates.

Every stage below specifies:
- **Beginner Goal** (plain English — what the user actually cares about)
- **What the Bot Does** (the hidden studio work)
- **Deliverables** (concrete project artifacts)
- **Exit Gate** (what must pass before advancing)
- **Verified Open-Source Tools & X Community References** (all live-verified Dec 2026)

> **STABILITY-BEFORE-POLISH GATE:** Start no finesse or visual polish work until every glitch self-check passes (no script errors in the logs, no multiplayer desync, no save loss or corruption, input that works on every target device, and a frame-time and memory budget that is met). Only after that gate passes, apply the visual target: Roblox-compatible quality comparable to classic top-down action-adventure games, made with original art only and no third-party IP. Rerun the self-checks after each polish pass. Full rule: [Stability-Before-Polish Gate](../GAMING_BOT_OPERATING_MANUAL.md#stability-before-polish-gate).

> **INDEPENDENT REVIEW (Protocol 27):** Keep the builder's self-checks. When a separate agent reviews or verifies the build, follow [Blinded Independent Verification (Protocol 27)](../playbooks/blind-independent-verification.md): blind it to the builder's reasoning and self-assessment, use a different verification route where possible, and base any fix on both views. Always apply before publishing, for compliance and for monetization; sample routine changes. For Roblox, compare a headless Lune test with a private Studio playtest, and compare server state with client state.

---

## Stage 0 — Idea Capture & Framing
- **Beginner Goal:** "Tell me your game idea like you're telling a friend."
- **What the Bot Does:** Runs [../skills/gamer-getting-started/SKILL.md](../skills/gamer-getting-started/SKILL.md) (5 single-question cards or Drop-In audit), separates the player fantasy from mechanics, identifies audience/platform/session length, sorts Must-Haves vs. Nice-to-Haves, and echoes the idea back.
- **Deliverables:** `GAME_SPEC.md` (player fantasy, target audience, success metric, Must/Want table).
- **Exit Gate:** Owner explicitly confirms the plain-English echo-back card.
- **Verified References:**
  - Originality vs. raw template cloning — `@script_ing` (https://x.com/script_ing/status/1994386565678703010)
  - Zero-coding-experience beginner shipping a live Roblox game via AI + Studio MCP — `@AndyImpLabs` (https://x.com/AndyImpLabs/status/2127080969219772653)

---

## Stage 1 — Concept, Core Loop & Game Design Document (GDD)
- **Beginner Goal:** "Decide what the player does every minute — and why the first 30 seconds feel awesome."
- **What the Bot Does:** Runs the First-Principles Design Loop (Protocol 10): drafts 2–3 concepts including a minimal **Vertical Slice / MVP**, designs the 30–60 second First-Time User Experience (FTUE) with an immediate concrete reward, locks coordinate frames & naming (`docs/NOMENCLATURE.md`), sketches the high-level economy, and drafts the nested loop spec (core verb, session, meta loop) in [../playbooks/game-loop-design.md](../playbooks/game-loop-design.md).
- **Deliverables:** `docs/GDD.md`, core-loop diagram, `docs/NOMENCLATURE.md`, top-down map or screen-flow sketch v0.1.
- **Exit Gate:** Owner approves the GDD via plain-English cards; every Must-Have has a measurable test.
- **Verified References:**
  - 40-game FTUE audit (20%+ D1 games deliver a concrete reward in <60s) — `@Veximo_` (https://x.com/Veximo_/status/2101045605447680107)
  - "Make your game idiot-proof first" onboarding lesson — `@smartyrbx` (https://x.com/smartyrbx/status/2107134750049919193)
  - First-30-second fresh alt-account FTUE audit — `@TrevorJoey` (https://x.com/TrevorJoey/status/2073142321537761535)
  - Detailed guides: [../engines/roblox/DESIGN_NETCODE_MONETIZATION_LIVEOPS.md](../engines/roblox/DESIGN_NETCODE_MONETIZATION_LIVEOPS.md), [../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md), and [../LIVE_UPSTREAM_SYNC.md](../LIVE_UPSTREAM_SYNC.md)

---

## Stage 2 — Toolchain & Project Setup
- **Beginner Goal:** "Set up the behind-the-scenes workshop automatically so everything saves safely."
- **What the Bot Does:** Initializes Git, copies starter configs from [../engines/roblox/templates/rokit.toml](../engines/roblox/templates/rokit.toml) (`rokit.toml`, `default.project.json`, `selene.toml`, `stylua.toml`, `scripts/build.sh`), connects **Built-in Roblox Studio MCP** (or headless Lune build pipeline), and initializes `builds/RELEASE_LOG.json` and `docs/ASSET_LEDGER.md`.
- **Deliverables:** Working Git repo, pinned `rokit.toml`, `default.project.json`, green initial `scripts/build.sh` smoke build.
- **Lighting Check:** The starter [default.project.json](../engines/roblox/templates/default.project.json) explicitly sets `Lighting.Technology` (`ShadowMap`), because Compatibility Lighting is sunset and unset builds trigger Studio's migration dialog ([details](../engines/roblox/TOOLCHAIN_AND_MCP.md#55-compatibility-lighting-is-sunset--set-lightingtechnology-in-rojolune-builds-verified-dec-2026)).
- **Exit Gate:** Tier 0 `scripts/build.sh` exits 0 and generates `builds/game-v0.1.rbxl` with a SHA-256 hash.
- **Verified Tools & X References:**
  - **Rokit** (https://github.com/rojo-rbx/rokit), **Rojo** (https://github.com/rojo-rbx/rojo), **Lune** (https://github.com/lune-org/lune)
  - Automatic Live Upstream GitHub Sync: [../LIVE_UPSTREAM_SYNC.md](../LIVE_UPSTREAM_SYNC.md) & [../scripts/sync_upstream.sh](../scripts/sync_upstream.sh), **Wally** (https://github.com/UpliftGames/wally), **Pesde** (https://github.com/pesde-pkg/pesde)
  - **Built-in Roblox Studio MCP** (https://create.roblox.com/docs/studio/mcp) — 3-step quick-connect `@zerolinesdev` (https://x.com/zerolinesdev/status/2129638801069035768) & safety check `@Saniorz` (https://x.com/Saniorz/status/2127131099872612598)
  - Detailed guide: [../engines/roblox/TOOLCHAIN_AND_MCP.md](../engines/roblox/TOOLCHAIN_AND_MCP.md)

---

## Stage 3 — Greybox MVP / Playable Vertical Slice
- **Beginner Goal:** "Play a rough blocky version of the core game right away to prove it's fun before making it pretty."
- **What the Bot Does:** Builds a playable native-Roblox greybox world (no unuploaded external meshes!), implements the core 60-second loop, runs the Geometry Gate (clearances, ground support, no floating/clipping parts) and initial Monte Carlo timing/balance check, and hands the user `v0.1` to play.
- **Deliverables:** Playable `builds/game-v0.1.rbxl`, Geometry Gate report, 5-item human playtest card.
- **Exit Gate:** User plays the greybox and confirms the core loop feels fun and understandable, and the glitch self-checks for the slice pass (Stability-Before-Polish Gate). Then the game-loop gate runs before any finesse or visual polish: the loop spec passes `python3 scripts/check_game_loop.py` ([Game Loop Design](../playbooks/game-loop-design.md)).
- **Verified Tools & X References:**
  - **Lune** `@lune/roblox` headless world baking & geometry checks (https://github.com/lune-org/lune)
  - **10-tool AI Roblox coding checklist** — `@iamappceo` (https://x.com/iamappceo/status/2130652697091031120)
  - **Genre starter kits & official templates:** before greyboxing from scratch, match the genre to one permissive foundation and run the 5-step Safe-Forking & Anti-Clone Adoption Protocol (including the `require(numericId)` backdoor scan): [../engines/roblox/GENRE_KITS_AND_CHARACTERS.md](../engines/roblox/GENRE_KITS_AND_CHARACTERS.md)

---

## Stage 4 — Core Luau Architecture
- **Beginner Goal:** "Build clean, bug-free game rules that won't break as we add features."
- **What the Bot Does:** Structures plain modular `--!strict` Luau (single-script server & client bootstrappers, cleanly separated `ServerScriptService`, `ReplicatedStorage`, `StarterPlayerScripts`), adds memory-safe cleanup (`Trove` or `Janitor`), typed signals (`LemonSignal`), and headless Lune unit tests.
- **Deliverables:** Strict Luau modules, unit test suite passing in Lune, Selene + StyLua + `luau-analyze` 0 errors.
- **Exit Gate:** Tier 0 gate green (format, lint, strict types, 100% unit tests passing).
- **Verified Tools & X References:**
  - **Selene** (https://github.com/Kampfkarren/selene), **StyLua** (https://github.com/JohnnyMorganz/StyLua), **Luau-LSP** (https://github.com/JohnnyMorganz/luau-lsp), **Darklua** (https://github.com/seaofvoices/darklua)
  - **RbxUtil / Trove** (https://github.com/Sleitnick/RbxUtil), **Janitor** (https://github.com/howmanysmall/Janitor), **LemonSignal** (https://github.com/Data-Oriented-House/LemonSignal), **Jecs** ECS for large simulations (https://github.com/Ukendio/jecs)
  - 2026 Luau stack consensus — `@CeloAlze` (https://x.com/CeloAlze/status/2136392070940021230)
  - Copy-ready strict Luau architecture & starter patterns: [../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md)

---

## Stage 5 — World, 3D Assets, Characters & Animation
- **Beginner Goal:** "Replace the grey blocks with great-looking characters, props, environments, and animations."
- **What the Bot Does:** Sources CC0/MIT models & PBR textures (or builds/cleans meshes via Blender + `Roblox/roblox-blender-plugin`), enforces Creator Hub hard limits (`<= 20,000 tris/MeshPart`, 5-map PBR `SurfaceAppearance`, proper `CollisionFidelity`), applies the 4-step AI 3D cleanup gate if using AI meshes, logs every asset in `ASSET_LEDGER.md`, and verifies Asset Upload-Status (Protocol 6).
- **Deliverables:** Updated `ASSET_LEDGER.md` (100% licensed, verified `rbxassetid://` or baked native geometry), lighting/skybox pass, character/NPC animations. Assets with license conditions follow [Informed license choice](../playbooks/informed-license-choice.md).
- **Exit Gate:** Zero `LOCAL_ONLY` or `rbxassetid://0` placeholders in playtest build; Geometry Gate & Performance Budget Gate green.
- **Verified Tools & X References:**
  - **Roblox Blender Plugin** (https://github.com/Roblox/roblox-blender-plugin), **Blender MCP** ([https://github.com/ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender), formerly `ahujasid/blender-mcp`; GPL-3.0 from v2.4.0, MIT through v2.3.4; the tool license does not encumber exported `.glb`/`.fbx` meshes), **Kenney** (https://kenney.nl/assets), **Quaternius** (https://quaternius.com), **Poly Haven** (https://polyhaven.com), **ambientCG** (https://ambientcg.com)
  - Procedural IK leg movement — `@luaupawed` (https://x.com/luaupawed/status/2130161331781423120); 33 CC0 4K Roblox skyboxes — `@VSNHRY` (https://x.com/VSNHRY/status/2134294442706370660); Code-driven Roblox animation skill — `@wendy7756` (https://x.com/wendy7756/status/2136139647495643295)
  - Detailed guide: [../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md](../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md)
  - **Rigged characters, CC0 animation packs, IK, NPC pathfinding & behavior trees:** [../engines/roblox/GENRE_KITS_AND_CHARACTERS.md](../engines/roblox/GENRE_KITS_AND_CHARACTERS.md)

---

## Stage 6 — UI / UX (Mobile-First)
- **Beginner Goal:** "Make menus, buttons, and HUD crystal clear on phones, tablets, PCs, and consoles."
- **What the Bot Does:** Builds responsive UI using **Vide + Charm** or **Fusion** (with `OnyxUI` or `React-Lua` where appropriate), enforces `>= 48 px` touch targets, `CoreUISafeInsets`, `UIScale`/`UISizeConstraint`, `GuiButton.Activated`, shared theme tokens, and runs automated UI overlap/overflow checks.
- **Deliverables:** Responsive HUD, main menu, shop/inventory UI, UI QA report across phone/tablet/desktop viewports.
- **Exit Gate:** Zero clipped text or unreachable buttons on 16:9 desktop and compact phone screens; Playtest Legibility check green.
- **Verified Tools & X References:**
  - **Vide** (https://github.com/centau/vide), **Charm** (https://github.com/littensy/charm), **Fusion** (https://github.com/dphfox/Fusion), **OnyxUI** (https://github.com/loneka/onyx-ui), **TopbarPlus** (https://github.com/1ForeverHD/TopbarPlus), **Iris** debug UI (https://github.com/SirMallard/Iris)
  - **UILint** scanner — `@UILint` (https://x.com/UILint/status/2134374315370086555); **Figma Importer Assistant** — `@iGottic` (https://x.com/iGottic/status/2128962246529167391); 24 CC0 UI icons — `@moonspiid` (https://x.com/moonspiid/status/2132430905394466994)

---

## Stage 7 — Audio, VFX & Game Feel ("Juice")
- **Beginner Goal:** "Make every jump, hit, coin pickup, and win feel super satisfying."
- **What the Bot Does:** Adds CC0 sound effects & music via Roblox's modern Audio API (`AudioPlayer`, `AudioEmitter`, `AudioListener`, `AudioDeviceOutput`), wires 3D/particle VFX (`Prisma`, `FlipFX` / starter packs), subtle camera shake & tweens, and ensures every audio file has verified licensing and upload status.
- **Deliverables:** Audio manifest in `ASSET_LEDGER.md`, VFX library wired to gameplay events, audio volume/mix balance pass.
- **Exit Gate:** All SFX/music play cleanly without clipping; particle counts stay inside mobile frame budgets.
- **Verified Tools & X References:**
  - **Prisma 3D Particle Library** — `@spectralwiz` (https://x.com/spectralwiz/status/2130110988250919295)
  - **21-effect starter VFX pack** — `@NiftyyD24` (https://x.com/NiftyyD24/status/2136264630854963602); **FlipFX pack** — `@LohanRBX` (https://x.com/LohanRBX/status/2128612595070357621)
  - CC0 SFX/Music: **Kenney Audio**, **Sonniss GDC**, **Freesound (CC0)**, **OpenGameArt**, **jsfxr** (see `ASSETS_3D_VFX_AUDIO_UI.md`)

---

## Stage 8 — Multiplayer, Netcode & Anti-Cheat
- **Beginner Goal:** "Make sure playing with friends is smooth and cheaters can't ruin the game."
- **What the Bot Does:** Enforces the Golden Rule (*never trust the client*), enables native **Roblox Server Authority** (2026 GA) for movement/physics, generates buffer-packed typed remotes with **Blink** or **ByteNet**, validates every `RemoteEvent`/`RemoteFunction`/`ProximityPrompt` on the server (type, range, `NaN`, distance, ownership, token-bucket rate limits).
- **Deliverables:** Typed network schema, server validation tests, anti-cheat checklist pass.
- **Exit Gate:** Server rejects malformed, out-of-range, `NaN`, and spammed remote calls in automated tests.
- **Verified Tools & X References:**
  - **Blink** (https://github.com/1Axen/blink), **ByteNet** (https://github.com/ffrostfall/ByteNet), **Zap** (https://github.com/red-blox/zap), **rayanux/roblox-movement-anticheat** (https://github.com/rayanux/roblox-movement-anticheat)
  - **Server Authority GA** — `@Roblox` (https://x.com/Roblox/status/2076704750897070371) & `@HelloItsVG` (https://x.com/HelloItsVG/status/2075276876017258895)

---

## Stage 9 — Persistence & DataStores
- **Beginner Goal:** "Never lose a player's progress, coins, or items — even if a server crashes."
- **What the Bot Does:** Integrates **ProfileStore** (session-locked `UpdateAsync`, replacing legacy ProfileService) or **Accord** (for cross-server trading), implements schema versioning & safe migrations, and enforces double-entry `ProcessReceipt` idempotency keyed on `receiptInfo.PurchaseId`.
- **Deliverables:** `DataManager` module, schema version migration tests, crash/duplicate-receipt idempotency tests.
- **Exit Gate:** Duplicate `PurchaseId` test grants reward exactly once; schema migration test upgrades old saves without data loss.
- **Verified Tools & X References:**
  - **ProfileStore** (https://github.com/MadStudioRoblox/ProfileStore) — `@lolerismad` (https://x.com/lolerismad/status/1934666444660150570)
  - **Accord** (https://github.com/frrazer/accord) — `@frrazers` (https://x.com/frrazers/status/2134113613879415097)
  - **Lapis** (https://github.com/nezuo/lapis)

---

## Stage 10 — Cross-Platform, Localization & Compliance
- **Beginner Goal:** "Make the game play great on phones, tablets, PCs, and consoles — and follow every Roblox rule."
- **What the Bot Does:** Wires **Input Action System (IAS)** (2026 GA, replacing legacy PlayerScripts) for unified keyboard/touch/gamepad controls, sets up localization tables, verifies Content Maturity questionnaire answers, runs `PolicyService:GetPolicyInfoForPlayerAsync()` regional checks, and validates **May 2026 Paid Random Items** rules.
- **Deliverables:** IAS action map, compliance checklist report, `PolicyService` integration, zero IP/trademark violations.
- **Exit Gate:** All compliance checks pass; controls verified across touch, mouse/keyboard, and gamepad.
- **Verified Tools & X References:**
  - **Input Action System (IAS)** — `@Roblox` (https://x.com/Roblox/status/1924559244881494278) & `@RoUtil` (https://x.com/RoUtil/status/2065136799790293135)
  - **May 2026 Paid Random Items Policy** — `@RoUtil` (https://x.com/RoUtil/status/2059344970994053348)

---

## Stage 11 — Profiling, QA & Human Playtesting
- **Beginner Goal:** "Test it like a real player on a regular phone, find every rough edge, and polish it smooth."
- **What the Bot Does:** Runs the Performance Budget Gate (`StreamingEnabled`, part/shadow budgets, Luau heap/memory-leak check via `Trove`), MicroProfiler frame-time check (<16.6ms target), **Playtest & Legibility Gate** (Protocol 5), Autoresearch balance loop (1,000-seed Monte Carlo), and Tier 1 fresh-context review before handing the user a structured human playtest card.
- **Deliverables:** Performance & MicroProfiler summary, Monte Carlo balance report, Tier 1 review notes, human playtest checklist, `docs/garden-log.md` guardrails for every bug found.
- **Exit Gate:** Tier 0 + Tier 1 green, and human playtest confirms spawn legibility, fun pacing, and smooth phone performance.
- **Verified Tools & X References:**
  - **Jest-Lua** (https://github.com/jsdotlua/jest-lua), **Lune** headless runner (https://github.com/lune-org/lune), **Iris** debug UI (https://github.com/SirMallard/Iris), **Cmdr** debug console (https://github.com/evaera/Cmdr)

---

## Stage 12 — Monetization & Analytics
- **Beginner Goal:** "Add fair, optional ways to earn Robux and see what players love (without annoying kids)."
- **What the Bot Does:** Models economy sources/sinks in code (reconciled to the integer), designs ethical Game Passes, Developer Products, Robux Subscriptions (Apr 2026), and Creator Rewards alignment, wires Roblox Analytics funnels (`LogOnboardingFunnelStepEvent`, economy & custom events), and gates every paid random item with `PolicyService` + exact 100%-sum odds.
- **Deliverables:** Reconciled economy simulation, monetization & policy checklist, analytics funnel catalog.
- **Exit Gate:** Economy tie-out passes; policy audit green; **explicit owner approval before creating any paid product.**
- **Verified References:**
  - **Robux In-Game Subscriptions** — `@Roblox` (https://x.com/Roblox/status/2042634412316357054)
  - **Recommended for You & Creator Analytics** — `@Roblox` (https://x.com/Roblox/status/1906746417991000244)

---

## Stage 13 — Publishing, Discovery, Thumbnails & Icons
- **Beginner Goal:** "Launch your game with eye-catching art so players actually click and stay."
- **What the Bot Does:** Prepares experience title, plain-English description, 512×512 icon, **2+ active 16:9 (1920×1080) thumbnails** to unlock Home Page Thumbnail Personalization, configures Open Cloud / Mantle / Asphalt / `rbxcloud` deployment scripts (staged but **never auto-published**), and runs the **Tier 2 Deep Audit**.
- **Deliverables:** Storefront kit (icon, 2+ thumbnails, metadata), Tier 2 audit sign-off, private beta launch plan, release notes.
- **First-Experience Bootstrap (verified Dec 27, 2026):** New accounts have an empty `My Experiences` list, and the first Universe/Place cannot be created from Open Cloud or the web dashboard alone — publish once from Roblox Studio to create the first Private experience ([details](../engines/roblox/TOOLCHAIN_AND_MCP.md#56-new-accounts-have-no-starter-experience--bootstrap-once-from-studio-verified-dec-27-2026)).
- **Open Cloud Place Publishing (Dec 2026):** Update an existing place with `PATCH https://apis.roblox.com/assets/v1/assets/{placeId}` (`assetType: Place`, `published: true`, permission `universe:publish`) ([details](../engines/roblox/TOOLCHAIN_AND_MCP.md#57-publishing-an-existing-place-via-open-cloud-updated-dec-2026-endpoint)).
- **Exit Gate:** Tier 2 audit 100% green AND **explicit owner approval** before publishing or running any ads.
- **Verified Tools & X References:**
  - **Asphalt** (https://github.com/jackTabsCode/asphalt), **Mantle** (https://github.com/blake-mealey/mantle), **rbxcloud** (https://github.com/Sleitnick/rbxcloud)
  - Sponsored Ads reality check (fix FTUE before spending!) — `@FundsaMentalism` (https://x.com/FundsaMentalism/status/2132170298548191443)

---

## Stage 14 — LiveOps, Updates & Community
- **Beginner Goal:** "Keep players coming back with fresh updates, events, and fast bug fixes — without breaking live saves."
- **What the Bot Does:** Uses `ConfigService` / Experience Configs for live tuning without full restarts, tracks D1/D7/D30 retention and funnel drop-offs, ships versioned immutable updates with rollback plans, runs a **weekly (never hourly) discovery sweep** for new open-source tools/APIs, and pulls upstream `grok-bot-gamer` updates safely.
- **Deliverables:** LiveOps update calendar, versioned changelogs, metrics review notes, rollback checklist.
- **Exit Gate:** Every live update passes Tier 0 + Playtest & Legibility Gate + explicit owner approval before publishing.
- **Verified References:**
  - 2026 Home Recommendations & D30 retention focus — `@EvanZir` (https://x.com/EvanZir/status/2128881302178775406)
  - Detailed guide: [../engines/roblox/DESIGN_NETCODE_MONETIZATION_LIVEOPS.md](../engines/roblox/DESIGN_NETCODE_MONETIZATION_LIVEOPS.md)
