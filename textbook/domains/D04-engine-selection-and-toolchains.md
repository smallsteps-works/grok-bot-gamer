# D04 — Engine Selection & Toolchains

> **Scope:** Picking the right engine for the creator's goal and hardware, and wiring clean, reproducible MCP + CLI + CI toolchains.

## 1. Subdomains
- **Engine Arbitration:** 3-question plain-English router across Roblox, Godot 4.8, WebGL, Unity 6, Unreal 5.8/5.9, and Pygame-CE.
- **Hardware & License Gates:** disk/GPU checks (Unreal/Unity) and revenue/royalty thresholds before writing code.
- **MCP Bridges & Headless CI:** built-in Roblox Studio MCP, Open Cloud 3-scope key (`assets`, `universe-places`, `luau-execution-sessions`), `godot-mcp`, `unity-mcp`, Unreal MCP, GitHub Actions/butler.

## 2. Smart Defaults (Silent)
- Kids / multiplayer with friends on phones & tablets → **Roblox** (free hosting, instant mobile play, one-pass 3-scope Open Cloud API key).
- Zero-royalty indie 2D/3D on modest hardware → **Godot 4.8 (MIT)**.
- Instant zero-install browser share → **WebGL** (KAPLAY / Phaser 4 / Three.js) or **Pygame-CE + Pygbag**.
- **Question Engine & Tool Hype (Protocol 16):** pick engines and tools from the creator's goal, target device, and verified docs — not from viral demos or star counts. Prefer the lowest-friction engine that ships the idea.

## 3. Verified AI / Superintelligence Integrations
- **Native Engine MCP Servers:** let agents inspect scene trees, run playtests, and capture screenshots directly.
- **One-Pass Open Cloud Setup:** headless Linux server tests via `luau-execution-sessions` + auto-push to private staging via `universe-places:write`.

## 4. Failure Modes & Trade-Offs
- **Engine mismatch vs. Hardware:** picking Unreal on an integrated-GPU laptop stalls the creator before Stage 2.
- **Fabricated CLI flags / API endpoints:** prevented by Protocol 2 (Zero-Fabrication Rule) and Tool Review Ritual Step 1.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_pick_engine`, `qr_genre_stack` (Triggers A & B).
- **Detailed References:** [ENGINE_ARBITRATION_PANEL.md](../../engines/ENGINE_ARBITRATION_PANEL.md) · [TOOLCHAIN_AND_MCP.md](../../engines/roblox/TOOLCHAIN_AND_MCP.md) · [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md) · [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md) · [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md) · [unreal/PLAYBOOK.md](../../engines/unreal/PLAYBOOK.md) · [pygame/PLAYBOOK.md](../../engines/pygame/PLAYBOOK.md)
