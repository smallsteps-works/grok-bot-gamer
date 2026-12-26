# Phase 2 Roadmap — Expanding to General Gaming

**Current Phase (Phase 1):** Deep **Roblox** mastery (`engines/roblox/`).  
**Next Phase (Phase 2):** General Gaming — plugging in dedicated engine packs for **Godot 4**, **Unity**, **Unreal Engine 5**, **WebGL (Phaser / Three.js)**, and lightweight Python/2D engines without changing a single beginner onboarding card or core protocol.

---

## 1. Why the Architecture Expands Cleanly

Everything at the top level of `grok-bot-gamer` is **engine-neutral**:
- **Onboarding:** [../skills/gamer-getting-started/SKILL.md](../skills/gamer-getting-started/SKILL.md) (5 plain-English cards + Drop-In detection).
- **14 Core Protocols:** [../GAMING_BOT_OPERATING_MANUAL.md](../GAMING_BOT_OPERATING_MANUAL.md) (Scripted Math, Zero-Fabrication API Rule, Asset & Economy Ledger, Immutable Versioned Builds, Playtest & Legibility Gate, Three-Tier Maker/Checker, Codebase Gardening, Approval Gates).
- **15 Lifecycle Stages (0–14):** [../lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md](../lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md) (Idea -> GDD -> Setup -> Greybox -> Core Code -> 3D/Art -> UI -> Audio/VFX -> Multiplayer -> Persistence -> Cross-Platform/Compliance -> QA/Playtest -> Monetization/Analytics -> Publishing -> LiveOps).
- **Knowledge Graph (`ontology.json`):** Every engine-specific node carries `"engine": "roblox"` (or `"core"`), so adding `"engine": "godot"` or `"engine": "webgl"` never breaks or renumbers existing IDs.

---

## 2. The Engine-Pack Contract

Every new Phase 2 engine lives at `engines/<engine>/` and must implement the exact same contract:

| Required File | Purpose |
|---|---|
| `TOOLCHAIN_AND_MCP.md` | Pinned, open-source/official CLI & MCP bridges, headless build commands, lint/format/test tools, and legacy-to-modern migration map. |
| `ASSETS_3D_VFX_AUDIO_UI.md` | Engine-specific mesh/texture/audio import limits, Blender export scripts, CC0 asset mappings, VFX/UI kits, and Asset Upload/Import Verification Check. |
| `DESIGN_NETCODE_MONETIZATION_LIVEOPS.md` | Engine-specific networking/authority, save-file/cloud persistence, store/platform compliance (Steam, itch.io, App Store, Google Play, Web), profiling, and LiveOps. |
| `X_COMMUNITY_INDEX.md` | Live-verified X threads, open-source builders, and community releases for that engine. |
| `templates/` | Starter project layout, pinned toolchain config, linter/formatter config, and a one-command Tier 0 `scripts/build.sh` (non-overwriting versioned builds + Geometry/Performance/Playtest checks). |

---

## 3. Planned Phase 2 Engine Packs (Priority Order)

| Priority | Engine Pack | Target Platforms | License | Why Beginners & AI Love It |
|---|---|---|---|---|
| **1 (Live)** | **`engines/roblox/`** | Mobile, Tablet, PC, Console (Roblox) | Platform / MIT toolchain | Instant multiplayer hosting, massive built-in audience, native Studio MCP, headless Lune pipeline. |
| **2 (Next)** | **`engines/webgl/`** (Phaser 3 / Three.js / PlayCanvas) | Instant browser link (Phone + PC, zero install) | MIT | Zero download friction—share a URL and friends play immediately; trivial headless Playwright playtesting & automated screenshot legibility checks. |
| **3** | **`engines/godot/`** (Godot 4 + GDScript/C#) | PC, Web, Mobile, itch.io, Steam | MIT | 100% open-source, tiny text-based `.tscn`/`.tres` scene files that Git and LLMs read/diff cleanly, headless Linux export & GUT unit testing. |
| **4** | **`engines/unity/`** (Unity + C#) | Mobile, PC, Console, XR | Proprietary (Free tier) | Huge ecosystem for mobile & indie 3D/2D commercial releases; mature C# testing and store pipelines. |
| **5** | **`engines/unreal/`** (Unreal Engine 5) | High-end PC, Console | Source-available (Royalty) | Photorealistic 3D and AAA visuals when a creator explicitly targets high-end hardware. |
| **6** | **`engines/pygame/`** (Python / Pygame-CE) | Desktop / Education | LGPL / Open Source | Ideal for educational 2D prototypes and rapid classroom game-design exercises. |

---

## 4. Phase 2 Engine Arbitration Panel (Choosing the Right Engine)

When Phase 2 is active and a beginner answers Card 2 with *"Not sure — pick the easiest one for my idea"*, the bot runs a lightweight **Engine Arbitration Panel** (modeled on the Engineering Bot's Language & Stack Arbitration Panel) scoring four criteria:
1. **Player Reach & Friction:** Does the user want instant phone/multiplayer reach (Roblox), a shareable web link (WebGL), or a standalone Steam/itch.io download (Godot/Unity)?
2. **AI-Codegen & Headless Verification Reliability:** How cleanly can the bot lint, unit-test, and inspect the build headlessly on Linux?
3. **Visual & Performance Fit:** 2D arcade, stylized 3D multiplayer, or photorealistic desktop?
4. **License, Cost & Maintenance:** Zero-fee open source vs. store fees and royalties.

The bot records the choice in a short plain-English decision note inside `GAME_SPEC.md` so the user always knows *why* that engine was picked.
