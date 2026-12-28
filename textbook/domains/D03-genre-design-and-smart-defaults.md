# D03 — Genre Design & Smart Defaults

> **Scope:** Giving every game player-expected Roblox/indie conventions out of the box so low-bandwidth creators only need to bring their 1–2 unique creative ideas.

## 1. Subdomains
- **7 Core Genre Playbooks:** round-based/party, lane runners/racers, obbies, tycoons, simulators, tower defense, social/RP, plus FPS/action and mixed-genre rules.
- **Lobby & Match Flow:** dismiss welcome card → roam lobby → glowing floor **Play Zone / queue pad** with countdown (never yank players immediately).
- **Role-Decomposed Genre Stack:** pick **one vetted commercial-safe piece per role** (engine control, assets, gameplay systems, AI brains, world, sky, VFX, SFX, and **tester**).

## 2. Smart Defaults (Silent)
- **Lane runners / track racers:** lock character facing forward down the track (~5° yaw lean on lane change); keep 360° free-roam in lobbies.
- **Obbies:** generous coyote time, instant checkpoint feedback, zero progress-wiping traps.
- **Mixed genres:** pick one primary genre's camera and HUD; borrow only mechanics from the secondary genre.
- **Question Genre Cargo Cults (Protocol 16):** genre conventions are player expectations, not laws. Keep a convention only if it helps this game's players; drop copied systems (extra currencies, battle passes, daily-reward mazes) that add friction without fun.

## 3. Verified AI / Superintelligence Integrations
- **Automatic Genre Classification & Kit Retrieval:** map the creator's plain-English pitch to the matching genre UX playbook and vetted starter kit.
- **Role-Decomposed Stack Assembly:** assemble a complete MIT/CC0 stack (e.g., Godot FPS: `godot-mcp` + `Godot-simple-FPS-weapon-system` + `LimboAI` + `Terrain3D` + `Sky3D` + `maneki-vfx` + `jsfxr` + `GUT`).
- **Racing roads and story games (§6.16):** for racing or driving games in Godot, the MIT Godot Road Generator builds editable roads and lane traffic on top of a racing starter kit. For visual novels, Dialogic 2 (MIT) stays the Godot default; Ren'Py (MIT with LGPL portions) is an optional dedicated story engine ([CROSS_ENGINE §6.16](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#616-godot-road-generator-protonscatter-gdevelop-a-frame-and-renpy-plus-webcam-steering-and-push--kill--leave-alone-notes-vetted-december-28-2026)).

## 4. Failure Modes & Trade-Offs
- **Reuse vs. Originality:** reuse vetted mechanics and CC0 kits for the 80% expected baseline, then customize the creator's 1–2 signature twists.
- **Multi-repo integration drift:** combining repos lowers the floor, but quality is won in integration (frame budget, feel, unified lighting mood).

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_genre_defaults`, `qr_genre_stack` (Trigger A; verified at Trigger B).
- **Detailed References:** [GENRE_UX_CONVENTIONS.md](../../engines/roblox/GENRE_UX_CONVENTIONS.md) · [GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md) · [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md)
