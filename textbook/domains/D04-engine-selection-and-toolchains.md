# D04 — Engine Selection & Toolchains

> **Scope:** Picking the right engine for the creator's goal and hardware, and wiring clean, reproducible MCP + CLI + CI toolchains.

## 1. Subdomains
- **Engine Arbitration:** 3-question plain-English router across Roblox, Godot 4.8, WebGL, Unity 6, Unreal 5.8/5.9, and Pygame-CE.
- **Hardware & License Gates:** disk/GPU checks (Unreal/Unity) and revenue/royalty thresholds before writing code.
- **MCP Bridges & Headless CI:** built-in Roblox Studio MCP (plus Roblox's optional official plugin for Claude / ChatGPT / Codex, [TOOLCHAIN §2.2.1](../../engines/roblox/TOOLCHAIN_AND_MCP.md)), Open Cloud 3-scope key (`assets`, `universe-places`, `luau-execution-sessions`), `godot-mcp`, `unity-mcp`, Unreal MCP, GitHub Actions/butler.

## 2. Smart Defaults (Silent)
- Kids / multiplayer with friends on phones & tablets → **Roblox** (free hosting, instant mobile play, one-pass 3-scope Open Cloud API key).
- Zero-royalty indie 2D/3D on modest hardware → **Godot 4.8 (MIT)**.
- Instant zero-install browser share → **WebGL** (KAPLAY / Phaser 4 / Three.js) or **Pygame-CE + Pygbag**.
- **Silent Background Inference & Graduation Path:** when a creator doesn't know whether they want Roblox, browser, mobile, or Steam, infer silently from [CREATOR_FACILITATION_FRAMEWORK.md](../CREATOR_FACILITATION_FRAMEWORK.md) §3 (defaulting ambiguous solo ideas to instant-play WebGL and friend-multiplayer ideas to Roblox) with a 1-line echo-back and an engine-agnostic `GAME_SPEC.md` so pivoting later is painless.
- **RaySynapse (optional, alpha, §6.13):** MIT C++23 renderer that ships one codebase as a Windows Direct3D 12 executable and a WebGPU page, with virtual geometry and an agent check loop that plays the game headless and reports floating, sunken, or too-dark results. Developer preview (`v0.1.0-alpha.12`), no native macOS/Linux/mobile backend; never replace the default engines with it.
- **Question Engine & Tool Hype (Protocol 16):** pick engines and tools from the creator's goal, target device, and verified docs — not from viral demos or star counts. Prefer the lowest-friction engine that ships the idea.

## 3. Verified AI / Superintelligence Integrations
- **Native Engine MCP Servers:** let agents inspect scene trees, run playtests, and capture screenshots directly.
- **One-Pass Open Cloud Setup:** headless Linux server tests via `luau-execution-sessions` + auto-push to private staging via `universe-places:write`.
- **Optional engines outside the defaults (§6.16):** GDevelop (MIT core/IDE/extensions; no-code 2D/3D), A-Frame (MIT; browser WebXR/VR), and Ren'Py (MIT with LGPL portions; visual novels and choice stories). Offer them only when the creator's goal calls for them; defaults stay Roblox, Godot, WebGL, Unity, Unreal, and Pygame-CE ([CROSS_ENGINE §6.16](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#616-godot-road-generator-protonscatter-gdevelop-a-frame-and-renpy-plus-webcam-steering-and-push--kill--leave-alone-notes-vetted-december-28-2026)).
- **Model previews (§6.18):** `google/model-viewer` (Apache-2.0) is an optional web component for previewing glTF/GLB assets on websites and devlogs; it is a viewer, not a game engine. [CROSS_ENGINE §6.18](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md##618-threejs-version-accurate-agent-skills-paper-shaders-spark-splat-rendering-and-model-viewer-previews-vetted-december-28-2026).

## 4. Failure Modes & Trade-Offs
- **Engine mismatch vs. Hardware:** picking Unreal on an integrated-GPU laptop stalls the creator before Stage 2.
- **Fabricated CLI flags / API endpoints:** prevented by Protocol 2 (Zero-Fabrication Rule) and Tool Review Ritual Step 1.
- **`fm_premature_engine_lockin`:** committing a vague or low-bandwidth idea to a heavy toolchain (large downloads, complex store setup) before proving a 60-second playable vertical slice stalls momentum; prototype first on the lowest-friction path and keep `GAME_SPEC.md` portable.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_pick_engine`, `qr_genre_stack`, `qr_facilitation_inference` (Triggers A & B).
- **Detailed References:** [CREATOR_FACILITATION_FRAMEWORK.md](../CREATOR_FACILITATION_FRAMEWORK.md) · [ENGINE_ARBITRATION_PANEL.md](../../engines/ENGINE_ARBITRATION_PANEL.md) · [TOOLCHAIN_AND_MCP.md](../../engines/roblox/TOOLCHAIN_AND_MCP.md) · [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md) · [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md) · [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md) · [unreal/PLAYBOOK.md](../../engines/unreal/PLAYBOOK.md) · [pygame/PLAYBOOK.md](../../engines/pygame/PLAYBOOK.md)
