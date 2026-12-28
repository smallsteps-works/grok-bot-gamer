# D06 — Gameplay Systems, AI & Physics

> **Scope:** Responsive combat/weapons, inventories, economies, readable enemy/NPC AI, and predictable physics across genres.

## 1. Subdomains
- **Combat, Weapons & Abilities:** resource-based weapon configs, separate shoot/reload/ammo/animation modules, hit detection.
- **Inventory, Crafting & Economy:** single-source item definitions, double-entry currency ledgers, anti-dupe validation.
- **NPC AI & Pathfinding:** finite state machines, behavior trees, readable attack telegraphs, navigation meshes.
- **Physics & Movement Feel:** coyote time, jump buffering, braking vs. pickup-range tuning so movement feels snappy rather than slippery.

## 2. Smart Defaults (Silent)
- Tune braking distance against pickup/interaction radius so players do not overshoot coins, pads, or doors.
- Prefer deterministic behavior trees/FSMs (`LimboAI`, `Beehave`) over live LLM calls for real-time NPCs (zero latency, zero API cost, kid-safe).
- **Simplest Fun System (Protocol 17):** start with the smallest gameplay system that is fun (for example simple chase AI before behavior trees) and add depth only when playtests show the loop needs it.

## 3. Verified AI / Superintelligence Integrations
- **Behavior-Tree Tooling:** `limbonaut/limboai` (MIT, C++ GDExtension) and `bitbrain/beehave` (MIT) for Godot; modular Luau state machines for Roblox.
- **Modular Weapon Starter:** `Jeh3no/Godot-simple-FPS-weapon-system` (MIT, Godot 4.4–4.7; code only — supply own CC0 sprites/SFX).
- **Narrative Scripting:** `ink-luau` (MIT), `godot_dialogue_manager` (MIT), `YarnSpinner-Godot-GDScript` (MIT).

## 4. Failure Modes & Trade-Offs
- **Wiring AI brains to maps:** always test enemy navmesh/obstacle edge cases (diagonal wall-walks, stuck corners) before calling AI done.
- **Realism vs. Responsiveness:** favor snappy arcade control and readable telegraphs over sluggish physics simulation.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_genre_stack`, `qr_save_data` (Triggers A & B).
- **Detailed References:** [GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md) · [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md) · [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md)
