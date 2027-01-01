# Grok Bot Gamer (v3.0 — Roblox + General Gaming + VR / XR & Spatial)

> *"Anyone can imagine a great world. Now anyone can build one."*

**Turn any game idea into a playable, verified, publishable game — even if you have never written a line of code or opened a game engine.**

This repository is a **meta-builder**: a complete set of directions that tells your **Grok Bot** how to **create and configure your own dedicated Game-Building Grok Bot**. It hides a full multidisciplinary game studio (design, engineering, 2D/3D/VFX/audio pipelines, netcode, compliance, playtesting, and publishing) behind plain-English conversations, clean visuals, and one-question-at-a-time decision cards.

- **Phase 1 (Ready Now):** Deep **Roblox** game development mastery — from a napkin idea through a playable Studio build, automated geometry/performance/playtest gates, and LiveOps.
- **Phase 2 (Shipped — v2.0):** Full **General Gaming (Web, PC, and Mobile — iOS & Android)** expansion with verified engine packs for **Godot 4.8**, **WebGL / Browser (KAPLAY, Phaser 4, PixiJS, Three.js, Babylon.js, PlayCanvas)**, **Unity 6**, **Unreal Engine 5.9**, and **Pygame-CE (Python 2D + WebAssembly)**, dedicated **PC Gaming (Windows/macOS/Linux/Steam Deck)** and **Mobile App Gaming (iOS & Android)** playbooks, plus an **Engine Arbitration Panel** and **Cross-Engine Assets, Audio, Narrative, Multiplayer & Storefront Publishing** playbook.
- **Phase 3 (Shipped — v3.0):** Dedicated **VR / XR & Spatial Gaming** pillar — full end-to-end [VR / XR Playbook](engines/vr/PLAYBOOK.md), [Phase 3 VR / XR Community Index](engines/vr/X_COMMUNITY_INDEX_PHASE3.md), and [D18](textbook/domains/D18-vr-xr-and-active-play.md) covering **WebXR**, **Meta Quest / Horizon Store**, **SteamVR / PCVR**, **Roblox VR**, and **Apple visionOS**, plus Protocol 20-audited hand tracking, HRTF spatial audio, VRM multiplayer avatars, passthrough MR, automated Playwright+IWER testing, and active-play biomechanics.

---

## ⭐ Core Principle #1: Zero-Overwhelm, Simple-Words Card-First UX

**Every Game-Building Grok Bot assumes the user — a kid, a beginner, or a busy creator — has limited energy, motivation, and bandwidth.** From the very first message, in both Fresh Start and Drop-In Upgrade mode:

- **No walls of text.** The bot never dumps long progress lists, audits, file lists, or technical roadmaps into chat unless you ask to see the full list.
- **Silent audit, short reply.** When it looks at an existing game, it saves the full built / partly-built / broken inventory quietly to `GAME_PROGRESS_AUDIT.md` and replies in **1–2 short, friendly, plain-English sentences**.
- **One simple card next.** It immediately follows with **one simple-words `SendQuestion` card** with 2–4 easy tap-to-pick options, such as *"What do you want to work on first?"* → *"Finish something half-built"*, *"Fix something that's broken"*, *"Add a fun new feature"*, *"Just test-play what I have"*.
- **One tiny step at a time.** One simple question per card, short plain options, and a tap instead of typing whenever possible.

See [Core Principle #0 in the Operating Manual](GAMING_BOT_OPERATING_MANUAL.md) and [Step 6 of the Drop-In Upgrade Patch](UPGRADE_PATCH_DROP_IN.md).

---

## ⭐ Core Principle: Reuse & Customize First (Commercial-Safe CC0 / MIT / Apache-2.0)

**Your Game-Building Grok Bot builds faster and better by starting from verified, commercial-safe resources that already exist — not by making everything from scratch.**

- **Reuse first.** Before building an asset, kit, rig, animation, UI piece, sound, or code library from zero, the bot looks for a proven open-source or CC0 version and adapts it to your game.
- **Customize to make it yours.** Reused pieces are modified, restyled, and combined so your game still feels original.
- **License hygiene and informed choice.** The bot suggests commercial-safe licenses first — **CC0, MIT, Apache-2.0** (and BSD / MPL-2.0). If a better fit has conditions, such as **AGPL / GPL**, **CC BY-NC-SA** (non-commercial), or a **proprietary or paid** license, the bot explains those conditions in plain words and the creator chooses whether to use it under its license, use a free alternative, or decide later ([Informed license choice](playbooks/informed-license-choice.md)). Unclear or missing licenses are flagged plainly. The bot records every reused resource's source and license.

---

## Quick Start — Two Ways to Begin

### Option A: Fresh Start — Create a Brand-New Game-Building Grok Bot (Zero Experience Needed)

1. Open your main **Grok Bot** chat.
2. Paste this one sentence:

> **Apply the plan at https://github.com/smallsteps-works/grok-bot-gamer to create my Gaming Grok Bot.**

3. Answer **5 friendly, one-at-a-time questions** about your idea. No coding jargon, no homework, and an **"Explain this simpler / show me a visual"** escape hatch on every single step.

**Prefer a one-click install?**  
- **[Install Game-Building Grok Bot (1-Click Template)](https://x.ai/bot/v16fevlYV1oHfMZnlA3Kj)** — creates your dedicated Game-Building Grok Bot immediately with beginner-proof onboarding and automatic GitHub sync built in.

---

### Option B: Non-Destructive Drop-In Upgrade (Already Building a Game?)

Already have a **Roblox** `.rbxl`/Rojo repo, a **Godot** `project.godot`, a **WebGL** Vite project, a **Unity** or **Unreal** project, a **Pygame** folder, or an existing game-building bot? **Do not start over.**

1. Open your existing game bot (or a Grok Bot chat with your project).
2. Paste the raw drop-in patch link:
   `https://raw.githubusercontent.com/smallsteps-works/grok-bot-gamer/main/UPGRADE_PATCH_DROP_IN.md`
3. Say:

> **Apply this Game-Building Grok Bot upgrade patch to my existing game project without overwriting or losing any of my current files, code, assets, rules, or conversation history.**

Your bot will **back up and SHA-256 hash every existing file first**, silently audit where your game stands, preserve 100% of your prior work and custom rules, save the full progress audit quietly to `GAME_PROGRESS_AUDIT.md`, tell you in **1–2 short, friendly sentences** that everything is safe, and immediately show **one simple-words card** so you can tap what to work on first — never a big list.

---

### Automatic Live Upstream GitHub Sync (Protocol 15 — Always Current)

Treat `https://github.com/smallsteps-works/grok-bot-gamer` (`main`) as a **live upstream knowledge base**, not a one-time static copy (full spec in [LIVE_UPSTREAM_SYNC.md](LIVE_UPSTREAM_SYNC.md)):
1. **Isolated Read-Only Clone:** At setup, your bot clones this repo into `gaming-reference/grok-bot-gamer/`, completely separate from your game files.
2. **Tier A — Push/Release Event Auto-Sync (When GitHub Is Connected):** During bot creation, Grok Bot checks for a GitHub connector and offers a GitHub event routine listening for `push` / `release` events so improvements sync automatically the moment they land.
3. **Tier B — Scheduled Routine Fallback (Works for Everyone, Zero GitHub Account Needed):** Sets up a lightweight daily (`@every 24h`) or weekly routine running `bash scripts/sync_upstream.sh --apply` (`git pull --ff-only` + SHA-256 diff).
4. **Tier C — Pre-Stage Freshness Check:** Runs a quick `--apply` sync before starting any major new stage or release build.
5. **Non-Destructive Safety Rule:** Silently absorbs additive repos, CC0 assets, and API/compliance updates (1-line notice only if relevant to your active game), **never** overwrites your game files or custom rules, and always asks first on breaking protocol changes or before running newly changed scripts.

---

## Six Supported Game Engines (Pick Any — or Let the Bot Pick for You)

| Engine Pack | Best For | Language | Browser / Sharing | Commercial License | Playbook |
|---|---|---|---|---|---|
| **Roblox** *(Phase 1)* | Kid-safe instant multiplayer, obbies, tycoons, roleplay, phone + PC + console | Strict Luau | Roblox app (free hosting) | Free to build (Roblox rev share) | [engines/roblox/TOOLCHAIN_AND_MCP.md](engines/roblox/TOOLCHAIN_AND_MCP.md) |
| **WebGL / Browser** *(Phase 2)* | Zero-install 2D/3D web games (KAPLAY, Phaser 4, PixiJS, Three.js, Babylon, PlayCanvas) | TypeScript + Vite | **Instant 1-URL** (itch.io / Pages / Poki) | **MIT / Apache-2.0** ($0 forever) | [engines/webgl/PLAYBOOK.md](engines/webgl/PLAYBOOK.md) |
| **Godot 4.8** *(Phase 2)* | Standalone indie 2D/3D for Steam, itch.io, mobile & Web; 100% ownership | Typed GDScript (or C#) | Single-Threaded WebGL2 export | **MIT** ($0 forever) | [engines/godot/PLAYBOOK.md](engines/godot/PLAYBOOK.md) |
| **Pygame-CE** *(Phase 2)* | Kids, first-time Python coders, 2D arcade/platformer/RPG prototypes | Python 3.12+ | **1-cmd WASM** (`pygbag` → itch.io) | **LGPL-2.1 + MIT** ($0 forever) | [engines/pygame/PLAYBOOK.md](engines/pygame/PLAYBOOK.md) |
| **Unity 6** *(Phase 2)* | Mobile (iOS/Android), VR/XR, cross-platform 2D/3D, Asset Store | C# | WebGL build | Free Personal <$200k (no Runtime Fee) | [engines/unity/PLAYBOOK.md](engines/unity/PLAYBOOK.md) |
| **Unreal Engine 5.9** *(Phase 2)* | Photorealistic / AA-AAA 3D, Lumen/Nanite, Fortnite/UEFN *(dedicated GPU gate)* | Blueprints + Python (+ C++) | UE 5.9 Browser builds | 5% royalty after $1M/title | [engines/unreal/PLAYBOOK.md](engines/unreal/PLAYBOOK.md) |
| **VR / XR & Spatial** *(Phase 3)* | WebXR, Meta Quest / Horizon Store, SteamVR / PCVR, Roblox VR, passthrough MR, active-play sports | TypeScript / GDScript / C# / OpenXR | **Instant WebXR URL** + Quest APK / PCVR | **MIT / Apache-2.0** ($0 forever on WebXR/Godot) | [engines/vr/PLAYBOOK.md](engines/vr/PLAYBOOK.md) |

Not sure which engine fits your idea and computer? See the plain-English **[Engine Arbitration Panel](engines/ENGINE_ARBITRATION_PANEL.md)**.

---

## What Makes This Gaming Bot Different

| Pillar | What It Means for You |
|---|---|
| **Zero-Overwhelm, Simple-Words Card-First UX (Core Principle #1)** | Short 1–2 sentence replies, detailed audits saved silently to a file, and one simple tap-to-pick card at every decision point — so beginners and kids never face a wall of text. |
| **Zero-Jargon 5-Card Onboarding** | One question at a time with plain-English choices, an *"Explain simpler / show me a visual"* option, and free-text answers — inspired by [smallsteps-works/grok-bot-accountant](https://github.com/smallsteps-works/grok-bot-accountant) and [smallsteps-works/grok-bot-engineer](https://github.com/smallsteps-works/grok-bot-engineer). |
| **15 Battle-Tested Engineering, Ledger & Auto-Sync Protocols** | Scripted math only (never mental arithmetic), Zero-Fabrication API Rule, double-entry economy & asset ledgers, never-overwrite versioned builds with SHA-256 hashes, and Three-Tier Maker/Checker verification. |
| **Playtest, Legibility & Accessibility Gate** | Automated builds are not enough. Every build checks spawn sightlines, real rendered screenshots (not dummy-renderer-only CI), FPS, asset licenses, and the **4-Point Game Accessibility Gate**. |
| **Modern December 2026 Toolchains & MCP Bridges** | Built-in Roblox Studio MCP, Godot 4.8 MCP + GUT/GdUnit4, Vite + Playwright canvas tests, `CoplayDev/unity-mcp` + GameCI, native Unreal 5.9 MCP + Fab MCP, and `pygame-ce` + `pygbag` headless `pytest`. |
| **Reuse & Customize First (Commercial-Safe CC0 / MIT / Apache-2.0)** | Starts from verified commercial-safe open-source assets, kits, rigs, and libraries, then customizes them — faster and higher quality than building everything from scratch, with strict license checks. |
| **Pre-Flight Know-How** | Before each build step, the bot quietly checks what usually goes wrong for that kind of game and platform, applies proven settings, and learns from what works. Nothing technical is shown to you. (Agent-side: every assignment starts with a silent `python3 scripts/qr.py --preflight "<assignment>" --platform <platform> --genre <genre> --budget-tokens 1200`.) |
| **Compliance, Licensing & Safety First** | Enforces Roblox May 2026 Paid Random Items rules, Steam high-DPI capsule & mobile store rules, flags asset/shader license traps (Shadertoy CC BY-NC-SA, LPC GPL/CC-BY-SA, Mana Seed proprietary, SpacetimeDB BSL 1.1), and requires explicit owner approval before publishing or spending. |

---

## Repository Map

| Path | Purpose |
|---|---|
| [GAMING_BOT_OPERATING_MANUAL.md](GAMING_BOT_OPERATING_MANUAL.md) | Complete standing instructions for Grok Bot to create and run the specialized Game-Building Bot (all 21 protocols + multi-engine routing). |
| [textbook/README.md](textbook/README.md) | **Whole-Domain Gaming Textbook (Agent-Only):** 18 domain chapters (`D01`–`D18`), symptom router ([GRAPH.md](textbook/GRAPH.md)), 32 quick-reference nodes ([QUICK_REFERENCE.md](textbook/QUICK_REFERENCE.md)), trigger-gated PRN required-review routing ([PRN_REVIEW_ROUTING.md](textbook/PRN_REVIEW_ROUTING.md)), and the creator facilitation & silent background-inference framework ([CREATOR_FACILITATION_FRAMEWORK.md](textbook/CREATOR_FACILITATION_FRAMEWORK.md)) for simple goal clarification, silent platform/engine inference, and adaptive L0–L3 technical depth. |
| [LIVE_UPSTREAM_SYNC.md](LIVE_UPSTREAM_SYNC.md) | Three-tier Automatic Live Upstream GitHub Sync protocol (GitHub push/release routine, daily/weekly scheduled fallback, pre-stage check). |
| [UPGRADE_PATCH_DROP_IN.md](UPGRADE_PATCH_DROP_IN.md) | Non-destructive drop-in upgrade protocol for existing Roblox, Godot, WebGL, Unity, Unreal, or Pygame projects and bots. |
| [skills/gamer-getting-started/SKILL.md](skills/gamer-getting-started/SKILL.md) | Beginner-proof onboarding skill (Fresh Start vs. Drop-In; 5 single-question cards with multi-engine routing + idea confirmation gate). |
| [engines/ENGINE_ARBITRATION_PANEL.md](engines/ENGINE_ARBITRATION_PANEL.md) | 3-question beginner engine router, hardware/disk gates, licensing reality check, and when to switch engines. |
| [engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) | Shared 2D art/tilemap tools, shader/asset license trap warnings, ink/Yarn Spinner, audio/FMOD/Wwise, multiplayer backends, itch.io/Steam/mobile publishing, and 4-point accessibility gate. |
| [lifecycle/GENERAL_GAMING_LIFECYCLE.md](lifecycle/GENERAL_GAMING_LIFECYCLE.md) | Engine-agnostic 12-stage lifecycle for Godot, WebGL, Unity, Unreal, and Pygame-CE from idea to storefront launch. |
| [lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md](lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md) | Master 15-stage Roblox development guide from Idea Capture to LiveOps. |
| [playbooks/game-loop-design.md](playbooks/game-loop-design.md) | Game-loop completeness gate: nested core, session and meta loops, economy sinks, progression and the automated loop check, run after glitch checks and before polish. |
| [engines/godot/PLAYBOOK.md](engines/godot/PLAYBOOK.md) | Godot 4.8 (MIT) playbook + [project.godot](engines/godot/templates/project.godot) + [export_itch.yml](engines/godot/templates/export_itch.yml). |
| [engines/webgl/PLAYBOOK.md](engines/webgl/PLAYBOOK.md) | WebGL (KAPLAY, Phaser 4, PixiJS, Three.js, Babylon, PlayCanvas) playbook + [playwright_canvas_smoke.spec.ts](engines/webgl/templates/playwright_canvas_smoke.spec.ts). |
| [engines/unity/PLAYBOOK.md](engines/unity/PLAYBOOK.md) | Unity 6 playbook (Personal $200k licensing, Unity MCPs, GameCI, MIT packages, official starters). |
| [engines/unreal/PLAYBOOK.md](engines/unreal/PLAYBOOK.md) | Unreal Engine 5.8/5.9 playbook (hardware gate, EULA, native Unreal MCP + Fab MCP, Blueprints+Python, starters). |
| [engines/pygame/PLAYBOOK.md](engines/pygame/PLAYBOOK.md) | Pygame-CE + Pygbag playbook + [main_pygbag.py](engines/pygame/templates/main_pygbag.py) + [test_headless_smoke.py](engines/pygame/templates/test_headless_smoke.py). |
| [engines/pc/PLAYBOOK.md](engines/pc/PLAYBOOK.md) | **PC Gaming (Phase 2):** Windows/macOS/Linux & Steam Deck defaults, itch.io (`butler`), Steamworks (`GodotSteam`), EGS, KBM+gamepad UX, signing/notarization, and audited PC kits (`SDL3`, `Godot-Game-Template`). |
| [engines/mobile/PLAYBOOK.md](engines/mobile/PLAYBOOK.md) | **Mobile Gaming (Phase 2 — iOS & Android):** App Store/TestFlight/Metal, Google Play/AAB/Vulkan vs. GLES 3.0, Kids/COPPA & Families Policy, thumb-zone UX, and audited mobile kits (`Capacitor`, `Flame`, `libGDX`, `Virtual-Joystick-Godot`). |
| [engines/roblox/TOOLCHAIN_AND_MCP.md](engines/roblox/TOOLCHAIN_AND_MCP.md) | Phase 1 Roblox pack: Built-in Studio MCP, Open Cloud, 57 verified repos, [ASSETS_3D_VFX_AUDIO_UI.md](engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md), [DESIGN_NETCODE_MONETIZATION_LIVEOPS.md](engines/roblox/DESIGN_NETCODE_MONETIZATION_LIVEOPS.md), [LUAU_ARCHITECTURE_AND_PATTERNS.md](engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md), [GENRE_KITS_AND_CHARACTERS.md](engines/roblox/GENRE_KITS_AND_CHARACTERS.md), [AI_SKILLS_AND_KNOWLEDGE.md](engines/roblox/AI_SKILLS_AND_KNOWLEDGE.md) (official machine-readable Creator Docs, API dump, and vetted AI agent skill packs), [GENRE_UX_CONVENTIONS.md](engines/roblox/GENRE_UX_CONVENTIONS.md) (Smart-Defaults Doctrine: genre-by-genre player-expected UX conventions applied automatically), and [templates/](engines/roblox/templates/rokit.toml). |
| [engines/roblox/X_COMMUNITY_INDEX.md](engines/roblox/X_COMMUNITY_INDEX.md) & [engines/X_COMMUNITY_INDEX_PHASE2.md](engines/X_COMMUNITY_INDEX_PHASE2.md) | 176 total live-verified X threads (78 Phase 1 Roblox + 98 Phase 2 General Gaming). |
| [engines/general-gaming-roadmap.md](engines/general-gaming-roadmap.md) | Phase 2 shipped summary (v2.0) and Phase 3 roadmap (consoles, VR/XR, modding ecosystems). |
| [textbook/RESOURCE_BENCHMARKS.md](textbook/RESOURCE_BENCHMARKS.md) & [scripts/intent_taxonomy.json](scripts/intent_taxonomy.json) | Protocol 21 public resource leaderboard and 22-intent conceptual design-intent taxonomy: classifies synonymous anonymized field reports, ranks resources per design intent with Protocol 20 anti-gaming guardrails, and distributes verified findings into `ontology.json` and owning `textbook/domains/D01`–`D18` chapters. |
| [textbook/APPROACH_COMPARISON.md](textbook/APPROACH_COMPARISON.md) & [scripts/approach_compare.py](scripts/approach_compare.py) | **Protocol 22** — Objective competing-approach comparison, usage-aware parallel trials, blind judging, and Protocol 21 export. |
| [playbooks/nearby-solution-reasoning.md](playbooks/nearby-solution-reasoning.md) & [scripts/insight_trace.py](scripts/insight_trace.py) | **Protocol 25** — Learn transferable insights from nearby problem-solutions and record the derivation. |
| [textbook/GAME_ETHOS.md](textbook/GAME_ETHOS.md) & [scripts/genre_mood_priors.json](scripts/genre_mood_priors.json) | **Protocol 24** — Game ethos principles by genre and mood, honest-engagement hard gate, and likelihood-first priors (`scripts/genre_mood_priors.py pick`). |
| [textbook/OUTCOME_FEEDBACK.md](textbook/OUTCOME_FEEDBACK.md) | Anonymous aggregate outcome feedback (played, spread, replay), per-platform rules, and disclosure template. |
| [textbook/platform-rules/](textbook/platform-rules/README.md) & [scripts/platform_rules_index.json](scripts/platform_rules_index.json) | **Protocol 26** — Platform rules précis (never authoritative), mandatory live-rules review, independent compliance check, rule-change report-back, and staleness checks (`scripts/platform_rules_check.py`). |
| [playbooks/blind-independent-verification.md](playbooks/blind-independent-verification.md) | **Protocol 27** — Blinded, alternate-route independent verification: the checker sees the task, criteria and artifact, uses a different check, and combines both views into any fix. |
| [textbook/DISCOVERY_SEARCH_STRATEGY.md](textbook/DISCOVERY_SEARCH_STRATEGY.md) & [scripts/search_strategy.json](scripts/search_strategy.json) | Living, self-optimizing X and web discovery search strategy: signal-to-noise anatomy from the 176 verified threads, a 16-cluster domain query matrix, reply- and quote-mining rule, Protocol 20 triage funnel, and the weekly keep / boost / mutate / prune loop with per-cluster yield stats. |
| [textbook/OPEN_SOURCE_PRODUCER_RADAR.md](textbook/OPEN_SOURCE_PRODUCER_RADAR.md) & [scripts/producer_radar.json](scripts/producer_radar.json) | Open-source producer and in-development radar: 84 vetted producers and organizations plus 10 watch items mapped to D01–D18 and Phases 1–3, with yield stats, promotion / demotion / retirement rules, the mandatory Protocol 20 re-audit gate, and the Unknown-Contributor (Anton Ego) rule that keeps the radar additive to wide open-net search. |
| [ontology.json](ontology.json) | Top-level structural router of the knowledge graph: stages, domains, protocols, engines, tools, assets, compliance gates, typed edges, and the `shard_manifest`. |
| [ontology/shards/](ontology/shards/) | Per-domain JSONL files (`D01`–`D18`) of granular challenge and micro-insight nodes, each with its own edges and a synaptic usefulness rating. `scripts/qr.py --preflight` searches them through a local cached SQLite index; [scripts/shard_store.py](scripts/shard_store.py) appends and validates them; [scripts/synapse_scoring_config.json](scripts/synapse_scoring_config.json) holds the weighting and tuning rules. Each node carries a discovery-time prior (`source_tier`, `source_validity`, `novelty_score`) that ranks well-sourced, original findings higher on day one and blends into the empirical utility weight as field votes arrive (50/50 at 3 votes); `--preflight --min-validity` and `--prefer-novel` adjust it. Technical failure modes can add a `failure` block (class, root-cause principle, self-check); `python3 scripts/qr.py --diagnose "<log line or complaint>"` finds them through [scripts/failure_index.py](scripts/failure_index.py). Since Wave 8, `qr.py --preflight` opens with the stability-before-polish gate. Since Wave 7, that lookup maps engine libraries such as Unity Netcode or bevy_replicon onto their host engine and keeps cross-engine fixes (`core`) in the running for every engine. <!-- failure-harvest --> |
| [X_ARTICLE.md](X_ARTICLE.md) | Companion public explainer post and long-form X Article draft. |
| [scripts/qr.py](scripts/qr.py), [scripts/sync_upstream.sh](scripts/sync_upstream.sh) & [scripts/verify_repo.py](scripts/verify_repo.py) | Zero-dependency ontology quick-reference CLI (`qr.py`), non-destructive upstream sync helper, and automated release-gate verifier (0 privacy hits, 100% link, ontology & template checks). |

---

## License

MIT License — see [LICENSE](LICENSE).
