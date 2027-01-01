# General Gaming Lifecycle (Engine-Agnostic 12-Stage Outline)

> **How this relates to Phase 1:** Roblox projects use the detailed 15-stage Roblox outline in [ROBLOX_LIFECYCLE_OUTLINE.md](ROBLOX_LIFECYCLE_OUTLINE.md). Non-Roblox games (**Godot 4, WebGL, Unity 6, Unreal 5.9, Pygame-CE**) follow this streamlined **12-stage engine-agnostic lifecycle**, obeying the exact same **15 Core Protocols** in [../GAMING_BOT_OPERATING_MANUAL.md](../GAMING_BOT_OPERATING_MANUAL.md).

> **STABILITY-BEFORE-POLISH GATE:** Start no finesse or visual polish work until every glitch self-check passes (no script errors in the logs, no multiplayer desync, no save loss or corruption, input that works on every target device, and a frame-time and memory budget that is met). Only after that gate passes, apply the visual target: Roblox-compatible quality comparable to classic top-down action-adventure games, made with original art only and no third-party IP. Rerun the self-checks after each polish pass. Full rule: [Stability-Before-Polish Gate](../GAMING_BOT_OPERATING_MANUAL.md#stability-before-polish-gate).

> **INDEPENDENT REVIEW (Protocol 27):** Keep the builder's self-checks. When a separate agent reviews or verifies the build, follow [Blinded Independent Verification (Protocol 27)](../playbooks/blind-independent-verification.md): blind it to the builder's reasoning and self-assessment, use a different verification route where possible, and base any fix on both views. Always apply before publishing, for compliance and for monetization; sample routine changes.

---

## Stage Map: Idea to Live Storefront

| Stage | Name | Plain-English Goal | Mandatory Exit Gate |
| --- | --- | --- | --- |
| **Stage 0** | **Idea Capture & Engine Arbitration** | 5 single-question onboarding cards (or Drop-In audit) + [Engine Arbitration Panel](../engines/ENGINE_ARBITRATION_PANEL.md) + hardware gate. | Owner confirms plain-English echo-back; `GAME_SPEC.md` saved with chosen engine & rationale. |
| **Stage 1** | **Core Loop & Vertical Slice GDD** | Define the 30-second fun loop, win/loss/progression rules, and smallest possible playable slice. | 1-page GDD + ASCII loop diagram approved; scope fits a 1-weekend vertical slice. |
| **Stage 2** | **Engine Toolchain & Repo Setup** | Scaffold from a verified MIT/CC0 starter kit, initialize Git, and wire headless CLI build/test commands. | Clean repo builds & passes a 1-command headless smoke check (no manual-only setup). |
| **Stage 3** | **Greybox Playable MVP** | Build the core movement, physics, and 1 complete loop using simple colored shapes / placeholder audio. | Core loop is genuinely fun in greybox before investing in art! Then, after the glitch self-checks pass and before polish, the loop spec passes the game-loop gate ([Game Loop Design](../playbooks/game-loop-design.md)). |
| **Stage 4** | **Pure-Logic Simulation & Automated Tests** | Separate pure game rules (damage, economy, waves, scoring) from rendering; add deterministic unit/sim tests. | Headless unit/balance tests pass (`pytest` / `vitest` / `GUT` / `gdUnit4` / Unity Test Framework / Unreal Automation). |
| **Stage 5** | **Art, Levels & Asset Ledger** | Add 2D/3D art (Kenney CC0, Pixelorama, Blender, LDtk/Tiled, Fab) and log every asset's SPDX license in `ASSET_LEDGER.md`. Offer assets with license conditions through [Informed license choice](../playbooks/informed-license-choice.md). | Zero unlicensed assets or unmet license conditions (Shadertoy CC BY-NC-SA only within its terms or with permission, credited LPC, purchased Mana Seed); all files load cleanly. |
| **Stage 6** | **UI/UX, Controls & Accessibility** | Build Title, HUD, Pause, Settings, and Game Over screens supporting keyboard, mouse, gamepad, and/or touch. | Passes the **4-Point Accessibility Gate** (remappable controls, WCAG AA ≥ 4.5:1 text, colorblind-safe icons, subtitles + volume sliders). |
| **Stage 7** | **Audio, VFX & "Game Juice"** | Add SFX (jsfxr/ChipTone), music (LMMS/CC0/FMOD/Wwise), hit-stop, screen shake, particles, and feedback cues. | Audio normalized (-14 to -16 LUFS); every player action gives immediate visual + audio feedback. |
| **Stage 8** | **Multiplayer & Persistence (Optional)** | Wire saves (JSON/localStorage/cloud) and, if multiplayer, authoritative rooms (ENet, Colyseus, Nakama, Mirror/FishNet). | Save/load round-trip tested; multiplayer syncs cleanly without client-trusted economy/health cheats. |
| **Stage 9** | **Headless Playtest & Legibility Gate** | Run automated boot/input/FPS tests AND inspect real rendered screenshots (remember: `--headless` dummy renderers miss GPU/shader bugs!). | Zero runtime/console errors, target FPS met, HUD legible on target resolutions, human playtest pass complete. |
| **Stage 10** | **Immutable Release Build & CI/CD** | Versioned, SHA-256 hashed release builds (`v0.1.0`, `v1.0.0`) exported automatically via GitHub Actions (`butler`, GameCI, Vite, `pygbag`). | Reproducible build artifacts archived without overwriting prior versions; release log updated. |
| **Stage 11** | **Storefront Launch (itch.io → Web / Steam / Mobile)** | Launch first on **itch.io** ($0, instant WebGL playtest), then graduate to **Steam** (high-DPI capsules, demo, genre fests) or **iOS / Google Play**. | Explicit owner approval before any public publish, upload, or store fee; all store compliance checklists green. |
| **Stage 12** | **Post-Launch Patches & Community** | Collect playtest feedback, turn every bug into a permanent automated regression test (Protocol 9), and ship clean versioned updates. | Changelog published; regression test added for every player-reported bug. |

---

## Engine Pack Routing by Stage

- **Godot 4.8:** [../engines/godot/PLAYBOOK.md](../engines/godot/PLAYBOOK.md)
- **WebGL (KAPLAY / Phaser 4 / Three.js / Babylon.js / PlayCanvas):** [../engines/webgl/PLAYBOOK.md](../engines/webgl/PLAYBOOK.md)
- **Unity 6:** [../engines/unity/PLAYBOOK.md](../engines/unity/PLAYBOOK.md)
- **Unreal Engine 5.8 / 5.9:** [../engines/unreal/PLAYBOOK.md](../engines/unreal/PLAYBOOK.md)
- **Pygame-CE + Pygbag:** [../engines/pygame/PLAYBOOK.md](../engines/pygame/PLAYBOOK.md)
- **Roblox (15-Stage Deep Outline):** [ROBLOX_LIFECYCLE_OUTLINE.md](ROBLOX_LIFECYCLE_OUTLINE.md)
- **Shared 2D Art, Audio, Narrative, Multiplayer & Storefronts:** [../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md)
