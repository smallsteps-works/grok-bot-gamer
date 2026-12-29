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
- Use real-world units and a fixed 60 Hz physics step (`ch_rigid_body_stability`).

## 3. Verified AI / Superintelligence Integrations
- **Behavior-Tree Tooling:** `limbonaut/limboai` (MIT, C++ GDExtension) and `bitbrain/beehave` (MIT) for Godot; modular Luau state machines for Roblox.
- **Modular Weapon Starter:** `Jeh3no/Godot-simple-FPS-weapon-system` (MIT, Godot 4.4–4.7; code only — supply own CC0 sprites/SFX).
- **Narrative Scripting:** `ink-luau` (MIT), `godot_dialogue_manager` (MIT), `YarnSpinner-Godot-GDScript` (MIT).

## 4. Failure Modes & Trade-Offs
- **Wiring AI brains to maps:** always test enemy navmesh/obstacle edge cases (diagonal wall-walks, stuck corners) before calling AI done.
- **Realism vs. Responsiveness:** favor snappy arcade control and readable telegraphs over sluggish physics simulation.

## 4.5 Challenge Playbook & Micro-Insights

Apply these silently under Core Principle #0. Surface a detail only when the creator hits the symptom or asks. Each entry is a `challenge` node in `ontology.json`.

### Jittery hand tracking, pointer or motion input (`ch_motion_jitter_filter`)
- **Symptom:** Tracked hands, rays or motion input shake at rest, and heavy smoothing makes them lag.
- **Fix:** Use a 1 euro filter: an adaptive low-pass whose cutoff rises with speed, cutoff = min_cutoff + beta * |filtered speed|.
- **Concrete settings & micro-insights:**
  - Tune in two steps: start beta = 0 and min_cutoff = 1 Hz; lower min_cutoff until rest jitter is gone, then raise beta until fast motion stops lagging.
  - beta depends on units; probe by factors of 10 starting near 0.001 or 0.0001.
  - Guard against a zero time delta between samples (the reference divides by it). Filter quaternion components consistently; the Unity port handles non-continuous quaternions.
- **Trade-off:** Stability at rest vs. residual lag at low speed.
- **Options:** `res_one_euro_filter`, `res_one_euro_filter_unity`
- **Sources:** [1](https://cristal.univ-lille.fr/~casiez/1euro/) [2](https://github.com/jaantollander/OneEuroFilter) [3](https://github.com/DarioMazzanti/OneEuroFilterUnity)

### Jittery interpolated motion or frame-rate-dependent smoothing (`ch_interpolation_damping`)
- **Symptom:** Objects streak on teleport, fight the interpolator, or camera follow changes with FPS.
- **Fix:** Move interpolated nodes only in the physics step, reset interpolation after transforms jumps, and use exponential damping.
- **Concrete settings & micro-insights:**
  - Godot: test physics interpolation at 10 ticks/s to expose mistakes, and call reset_physics_interpolation() after setting a teleported transform.
  - Frame-rate-independent smoothing: lerp(a, b, 1 - pow(r, dt)), where r is the fraction left after one second.
- **Trade-off:** Smoothing hides noise and tick steps but adds latency.
- **Sources:** [1](https://docs.godotengine.org/en/stable/tutorials/physics/interpolation/using_physics_interpolation.html) [2](https://www.rorydriscoll.com/2016/03/07/frame-rate-independent-damping-using-lerp/)

### Unstable 2D physics: sinking, jitter and ghost collisions (`ch_rigid_body_stability`)
- **Symptom:** Stacks wobble, bodies snag on tile seams, fast objects tunnel, or joints explode.
- **Fix:** Work in metre-scale units, step at a fixed 60 Hz with substeps, use chain shapes for terrain and keep joints reasonably soft.
- **Concrete settings & micro-insights:**
  - Box2D: moving shapes about 0.1–20 m, static up to 50 m, world within 20 km of the origin; linear slop is 5 mm (one float step at 20 km is 1.95 mm).
  - Do not use pixels as meters; convert at draw time or call b2SetLengthUnitsPerMeter() before creating a world. b2MakeBox takes half extents.
  - Step at a fixed 60 Hz with 4 substeps and do not go slower.
  - constraintHertz is clamped to 0.25 x the substep rate (60 Hz by default); lowering it toward 30 Hz softens joints. Damping ratio 1 removes oscillation; keep connected mass ratios below about 10:1.
  - Create bodies at their final position and read events after every step. Use chain shapes for terrain to avoid ghost collisions at seams.
  - Bullets get continuous collision against dynamic and kinematic bodies but not against other bullets; a speed limit is a cheaper alternative.
- **Trade-off:** More substeps and bullets buy stability at CPU cost.
- **Options:** `res_box2d`, `res_rapier`
- **Sources:** [1](https://github.com/erincatto/box2d/blob/main/docs/best_practices.md)

### Audited Resources

| Resource | Repo & Commit Audited | License | Protocol 20 Verdict | Best Fit & Trade-Offs |
| --- | --- | --- | --- | --- |
| **OneEuroFilter reference implementations** | [`jaantollander/OneEuroFilter`](https://github.com/jaantollander/OneEuroFilter) (`f96d1e7`, 2021-07-04) | **MIT** | Clean | Tiny smoothing for noisy motion; guard zero time steps and tune per unit system. |
| **Box2D** | [`erincatto/box2d`](https://github.com/erincatto/box2d) (`ce85c00`, 2026-12-28) | **MIT** | Clean (build script and docs wording were false positives) | Custom-engine 2D physics; engines with built-in physics rarely need it directly. |

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_genre_stack`, `qr_save_data` (Triggers A & B).
- **Detailed References:** [GENRE_KITS_AND_CHARACTERS.md](../../engines/roblox/GENRE_KITS_AND_CHARACTERS.md) · [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md) · [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md)
- **Challenge Nodes:** `ch_motion_jitter_filter`, `ch_interpolation_damping`, `ch_rigid_body_stability` (look up with `scripts/qr.py --id` or `--neighbors`).
