# Grok Bot Gamer

> *"Anyone can imagine a great world. Now anyone can build one."*

**Turn any game idea into a playable, verified, publishable game — even if you have never written a line of code or opened a game engine.**

This repository is a **meta-builder**: a complete set of directions that tells your **Grok Bot** how to **create and configure your own dedicated Game-Building Grok Bot**. It hides a full multidisciplinary game studio (design, Luau engineering, 3D/VFX/audio pipelines, netcode, compliance, playtesting, and LiveOps) behind plain-English conversations, clean visuals, and one-question-at-a-time decision cards.

- **Phase 1 (Ready Now):** Deep **Roblox** game development mastery — from a napkin idea through a playable Studio build, automated geometry/performance/playtest gates, and LiveOps.
- **Phase 2 (Built-In Architecture):** Seamless expansion to **General Gaming** (Godot, Unity, Unreal, WebGL/Phaser/Three.js, and more) using the exact same Stages 0–14 lifecycle and 15 core protocols.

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

Already have a Roblox `.rbxl` file, a Rojo repository, an existing game-building bot, or half-written scripts? **Do not start over.**

1. Open your existing game bot (or a Grok Bot chat with your project).
2. Paste the raw drop-in patch link:
   `https://raw.githubusercontent.com/smallsteps-works/grok-bot-gamer/main/UPGRADE_PATCH_DROP_IN.md`
3. Say:

> **Apply this Game-Building Grok Bot upgrade patch to my existing game project without overwriting or losing any of my current files, code, assets, rules, or conversation history.**

Your bot will **back up and SHA-256 hash every existing file first**, silently audit where your game stands across Stages 0–14, preserve 100% of your prior work and custom rules, show you a plain-English summary of what it kept, and build forward cleanly from there.

---

### Automatic Live Upstream GitHub Sync (Protocol 15 — Always Current)

Treat `https://github.com/smallsteps-works/grok-bot-gamer` (`main`) as a **live upstream knowledge base**, not a one-time static copy (full spec in [LIVE_UPSTREAM_SYNC.md](LIVE_UPSTREAM_SYNC.md)):
1. **Isolated Read-Only Clone:** At setup, your bot clones this repo into `gaming-reference/grok-bot-gamer/`, completely separate from your game files.
2. **Tier A — Push/Release Event Auto-Sync (When GitHub Is Connected):** During bot creation, Grok Bot checks for a GitHub connector and offers a GitHub event routine listening for `push` / `release` events so improvements sync automatically the moment they land.
3. **Tier B — Scheduled Routine Fallback (Works for Everyone, Zero GitHub Account Needed):** Sets up a lightweight daily (`@every 24h`) or weekly routine running `bash scripts/sync_upstream.sh --apply` (`git pull --ff-only` + SHA-256 diff).
4. **Tier C — Pre-Stage Freshness Check:** Runs a quick `--apply` sync before starting any major new stage (Stages 0–14) or release build.
5. **Non-Destructive Safety Rule:** Silently absorbs additive repos, CC0 assets, and API/compliance updates (1-line notice only if relevant to your active game), **never** overwrites your game files or custom rules, and always asks first on breaking protocol changes or before running newly changed scripts.

---

## What Your Game-Building Grok Bot Can Build (Phase 1: Roblox)

| Game Style | What the Bot Handles for You |
|---|---|
| **Obby / Adventure / Platformer** | Checkpoints, hazards, moving platforms, clear visual signposting, mobile-friendly jump tuning, and automated clearance/geometry checks. |
| **Tycoon / Simulator / Idle** | Reconciled economy math (sources vs. sinks), deterministic Monte Carlo balance sims, crash-safe `ProfileStore` saves, and satisfying audio/VFX feedback. |
| **Roleplay / Social / Sandbox** | Modular worlds, mobile-safe UI (`48 px+` touch targets), NPC pathing & legibility checks, and kid-safe compliance guardrails. |
| **Racing / Action / Arena** | Server-authoritative movement & input validation, low-latency `Blink`/`ByteNet` networking, Input Action System (IAS) controls for PC/Mobile/Console, and MicroProfiler frame budgets. |
| **Any Original Idea** | Starts from first principles—echoes your idea back in plain English, designs a playable 60-second vertical slice first, and grows it step by step. |

---

## What Makes This Gaming Bot Different

| Pillar | What It Means for You |
|---|---|
| **Zero-Jargon 5-Card Onboarding** | One question at a time with plain-English choices, an *"Explain simpler / show me a visual"* option, and free-text answers — inspired by [smallsteps-works/grok-bot-accountant](https://github.com/smallsteps-works/grok-bot-accountant) and [smallsteps-works/grok-bot-engineer](https://github.com/smallsteps-works/grok-bot-engineer). |
| **15 Battle-Tested Engineering, Ledger & Auto-Sync Protocols** | Scripted math only (never mental arithmetic), Zero-Fabrication API Rule, double-entry `ProcessReceipt` & economy ledger reconciliation, never-overwrite versioned builds with SHA-256 hashes, and Three-Tier Maker/Checker verification. |
| **Playtest & Legibility Gate** | Automated builds are not enough. Before calling any build "ready," the bot verifies spawn-view sightlines, sign facing, NPC paths, first-60-second objective clarity, and external asset upload status. |
| **2026 Modern Roblox Stack Out of the Box** | Uses the official **Built-in Roblox Studio MCP Server**, **Rokit**, **Rojo**, **Lune**, **Selene**, **StyLua**, **ProfileStore**, **Blink/ByteNet**, **Vide/Fusion**, **Input Action System (IAS)**, and **Asphalt/Mantle** — automatically steering clear of archived legacy tools. |
| **Compliance & Safety First** | Enforces Roblox Community Standards, **May 2026 Paid Random Items** rules, `PolicyService` regional checks, Content Maturity labels, CC0/MIT asset license tracking, and explicit human approval before publishing, uploading, or spending. |
| **Phase 2 General Gaming Ready** | Top-level lifecycle (Stages 0–14), protocols, and `ontology.json` are engine-neutral so Godot, Unity, Unreal, and WebGL engine packs snap straight in. |

---

## Repository Map

| Path | Purpose |
|---|---|
| [GAMING_BOT_OPERATING_MANUAL.md](GAMING_BOT_OPERATING_MANUAL.md) | Complete standing instructions for Grok Bot to create and run the specialized Game-Building Bot (all 15 protocols). |
| [LIVE_UPSTREAM_SYNC.md](LIVE_UPSTREAM_SYNC.md) | Three-tier Automatic Live Upstream GitHub Sync protocol (GitHub push/release routine, daily/weekly scheduled fallback, pre-stage check, and non-destructive safety rules). |
| [UPGRADE_PATCH_DROP_IN.md](UPGRADE_PATCH_DROP_IN.md) | Step-by-step non-destructive drop-in upgrade protocol for existing game projects and bots. |
| [skills/gamer-getting-started/SKILL.md](skills/gamer-getting-started/SKILL.md) | Beginner-proof onboarding skill (auto-detects Fresh Start vs. Drop-In; 5 single-question cards + idea confirmation gate). |
| [lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md](lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md) | Master Stages 0–14 development guide from Idea Capture to LiveOps with goals, exit gates, and verified tools/X threads. |
| [engines/roblox/TOOLCHAIN_AND_MCP.md](engines/roblox/TOOLCHAIN_AND_MCP.md) | Built-in Roblox Studio MCP, Open Cloud Luau Execution, 57 verified open-source repos, and legacy-to-modern migration map. |
| [engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md](engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md) | Blender + Roblox plugin, Creator Hub 3D/PBR/audio limits, CC0 asset libraries, VFX/UI kits, and AI 3D cleanup gate. |
| [engines/roblox/DESIGN_NETCODE_MONETIZATION_LIVEOPS.md](engines/roblox/DESIGN_NETCODE_MONETIZATION_LIVEOPS.md) | Genre blueprints, FTUE, Server Authority & anti-cheat, `ProfileStore` + `ProcessReceipt` ledger, IAS, May 2026 compliance, and LiveOps. |
| [engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md) | Copy-ready `--!strict` Luau starter patterns: Rojo boundaries, Remote validation, `ProfileStore` + `ProcessReceipt` ledger, IAS cross-platform input, FTUE state machine, and playtest geometry audit. |
| [engines/roblox/GENRE_KITS_AND_CHARACTERS.md](engines/roblox/GENRE_KITS_AND_CHARACTERS.md) | 23 official Roblox reference templates (Place & Universe IDs), forkable genre starter kits across 8 genres (permissive vs. copyleft/study-only), CC0 rigged character & animation packs, drop-in gameplay systems, and the 5-step Safe-Forking & Anti-Clone protocol with `require(numericId)` backdoor scan. |
| [engines/roblox/X_COMMUNITY_INDEX.md](engines/roblox/X_COMMUNITY_INDEX.md) | Categorized index of 73 unique verified X threads & builders across every Roblox development pillar. |
| [engines/roblox/templates/rokit.toml](engines/roblox/templates/rokit.toml) | Ready-to-copy starter templates: `rokit.toml`, `default.project.json`, `selene.toml`, `stylua.toml`, `scripts/build.sh`, and `tests/economy_sim.luau` (1,000-seed Lune balance gate). |
| [engines/general-gaming-roadmap.md](engines/general-gaming-roadmap.md) | Phase 2 engine-pack contract and roadmap for Godot, Unity, Unreal, WebGL/Phaser/Three.js, and more. |
| [ontology.json](ontology.json) | Machine-readable typed knowledge graph of Stages 0–14, protocols, tools, assets, compliance gates, and typed edges. |
| [X_ARTICLE.md](X_ARTICLE.md) | Companion public explainer post and long-form X Article for sharing this bot builder. |
| [scripts/sync_upstream.sh](scripts/sync_upstream.sh) | Runnable non-destructive upstream sync helper (`--init`, `--check`, `--apply`) with SHA-256 diff reporting and safety categories. |
| [scripts/verify_repo.py](scripts/verify_repo.py) | Automated repo release gate (privacy/local-path scan, ontology integrity, internal link verification, template & script syntax checks). |

---

## Phase 1 -> Phase 2 Vision

1. **Phase 1 (Complete):** Deep Roblox mastery — because Roblox gives a beginner instant cross-platform publishing (mobile, tablet, PC, console), built-in multiplayer hosting, a native Studio MCP bridge, and a massive open-source Luau ecosystem.
2. **Phase 2 (Next):** Plug in dedicated engine packs under `engines/<engine>/` for **Godot 4**, **Unity**, **Unreal Engine 5**, and **WebGL (Phaser / Three.js)** — reusing the exact same onboarding cards, Stages 0–14 lifecycle, and 15 core protocols. See [engines/general-gaming-roadmap.md](engines/general-gaming-roadmap.md).

---

## License

MIT License — see [LICENSE](LICENSE).
