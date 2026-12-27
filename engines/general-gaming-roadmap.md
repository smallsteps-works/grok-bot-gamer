# General Gaming Expansion — Phase 2 Shipped (v2.0) & Phase 3 Roadmap

## 1. Phase 2 Status: SHIPPED (v2.0 — December 26, 2026)

Phase 2 expands **Grok Bot Gamer** beyond Roblox into five full, beginner-proof, live-verified game engine packs plus shared cross-engine assets, narrative, audio, multiplayer, and storefront publishing playbooks — all sharing the same **15 Core Protocols**, **5-Card Onboarding**, **Non-Destructive Drop-In Upgrade**, and **Live Upstream GitHub Sync**.

| # | Engine Pack / Core Playbook | Target Platforms | License | Direct Link |
|---|---|---|---|---|
| **0** | **Engine Arbitration Panel** | All (3-question router + hardware gates) | MIT | [ENGINE_ARBITRATION_PANEL.md](ENGINE_ARBITRATION_PANEL.md) |
| **0b** | **Cross-Engine Assets, Audio, Narrative, Multiplayer & Publishing** | itch.io, Steam, iOS, Google Play, Web | MIT | [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) |
| **0c** | **General Gaming Lifecycle (12 Stages)** | All non-Roblox engines | MIT | [../lifecycle/GENERAL_GAMING_LIFECYCLE.md](../lifecycle/GENERAL_GAMING_LIFECYCLE.md) |
| **0d** | **Phase 2 Verified X Community Index (62 Posts)** | Godot, WebGL, Unity, Unreal, Pygame, Publishing | MIT | [X_COMMUNITY_INDEX_PHASE2.md](X_COMMUNITY_INDEX_PHASE2.md) |
| **1** | **Roblox** *(Phase 1)* | Mobile, Tablet, PC, Console | Platform / MIT templates | [roblox/TOOLCHAIN_AND_MCP.md](roblox/TOOLCHAIN_AND_MCP.md) |
| **2** | **Godot 4.8** *(Phase 2)* | PC, Web, Mobile, itch.io, Steam | **MIT** | [godot/PLAYBOOK.md](godot/PLAYBOOK.md) |
| **3** | **WebGL / Browser** *(Phase 2)* | Instant Browser (KAPLAY, Phaser 4, PixiJS, Three.js, Babylon, PlayCanvas) | **MIT / Apache-2.0** | [webgl/PLAYBOOK.md](webgl/PLAYBOOK.md) |
| **4** | **Unity 6** *(Phase 2)* | Mobile (iOS/Android), PC, VR/XR | Free Personal <$200k | [unity/PLAYBOOK.md](unity/PLAYBOOK.md) |
| **5** | **Unreal Engine 5.8 / 5.9** *(Phase 2)* | High-end PC, Console, Web (5.9), UEFN | 5% royalty >$1M | [unreal/PLAYBOOK.md](unreal/PLAYBOOK.md) |
| **6** | **Pygame-CE + Pygbag** *(Phase 2)* | Desktop Python + 1-command WebAssembly (itch.io) | **LGPL-2.1 + MIT** | [pygame/PLAYBOOK.md](pygame/PLAYBOOK.md) |

---

## 2. Engine-Pack Contract (Kept Uniform Across All Packs)

Every engine pack in `engines/<engine>/` provides:
1. **Verified Toolchain & MCP / CLI Workflow** — headless build/test commands, live MCP bridges, and zero-fabrication version/license facts.
2. **Automated Testing & Playtest Legibility Gate** — headless unit/sim tests paired with real rendered screenshot checks (never trusting dummy-renderer-only CI).
3. **Starter Templates & Verified MIT/CC0 Kits** — copy-ready starter configs/workflows and commercial-safe genre starters.
4. **Export & Storefront Guidance** — itch.io-first launchpad graduating to Web portals, Steam, or mobile stores.

---

## 3. Phase 3 Roadmap (Future Expansion Ideas)

- **Console Certification & Porting Pack:** Nintendo Switch / PlayStation / Xbox indie developer registration, TRC/XR compliance checklists, and controller-first certification gates (Godot/Unity/Unreal).
- **VR / XR & Spatial Gaming Pack:** OpenXR playbooks for Quest / PCVR / WebXR (comfort/motion-sickness guardrails, 72–90 Hz frame-budget gates, hand/controller interaction kits).
- **Modding & UGC Ecosystems Pack:** Steam Workshop integration, sandboxed Lua/WASM mod APIs, Minecraft/Factorio/UEFN creator pipelines, and community safety moderation.
- **Rust / Bevy & Native C++ Pack:** Optional systems-programmer engine pack (`bevy`, `raylib`, `SDL3`) for advanced developers who explicitly want ECS/native performance.
