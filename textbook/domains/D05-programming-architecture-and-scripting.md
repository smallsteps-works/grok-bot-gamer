# D05 — Programming, Architecture & Scripting

> **Scope:** Clean, strictly typed, modular game code that boots reliably, never hides circular dependencies, and produces immutable versioned builds.

## 1. Subdomains
- **Project Layout & Separation:** Server / Client / Shared boundaries, data-driven config tables, single source of truth for remote/event names.
- **Strict Typing & Static QA:** `--!strict` Luau + `selene` + `stylua` + `luau-lsp`; typed GDScript/TypeScript/C#.
- **Isolated Boot & Lifecycle:** HUD initializes first; services start inside isolated `pcall` wrappers so one subsystem never hangs the whole game.
- **Immutable Versioned Builds:** never overwrite a passing build; record SHA-256 hashes (Protocol 4).

## 2. Smart Defaults (Silent)
- Every Roblox project wires **Tier 0 `test_boot_integrity.luau`** into `build.sh` and `run.luau` to block circular `require` loops, missing remotes, stray non-lobby `SpawnLocation`s, and disabled entry scripts.
- Use official machine-readable docs (`llms.txt`, API dumps) before guessing any API signature.
- **Complexity Check (Protocol 17):** before writing a custom framework, plugin system, or abstraction, ask whether an engine built-in, a vetted MIT library, or a ~30-line script gives the same result. Delete unused systems before optimizing or automating them.
- Simulate on a fixed, clamped timestep and keep edge-triggered input per tick (`ch_fixed_timestep_input`).

## 3. Verified AI / Superintelligence Integrations
- **Official LLM-Ready Knowledge:** Roblox `llms.txt`, `best-practices.json`, 682-class API dump, `RoDocs-MCP`, `rbx-doc-search`.
- **Codebase Gardening (Protocol 9):** turn every recurring bug class into a deterministic linter or test rule.
- **Version-accurate Three.js skills (§6.18):** `CloudAI-X/threejs-skills` (MIT) gives coding agents short, r188-pinned notes that correct outdated three.js APIs; load only the skills a task needs and clone at a pinned commit. [CROSS_ENGINE §6.18](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md##618-threejs-version-accurate-agent-skills-paper-shaders-spark-splat-rendering-and-model-viewer-previews-vetted-december-28-2026).

## 4. Failure Modes & Trade-Offs
- **Circular `require` boot hang (`fm_circular_require_boot_hang`):** kills `Main.server` before remotes exist, hanging every client HUD.
- **Missing remote (`fm_missing_remote`) & stray `SpawnLocation` (`fm_stray_spawn_location`):** caught automatically by Tier 0 boot gate.

## 4.5 Challenge Playbook & Micro-Insights

Apply these silently under Core Principle #0. Surface a detail only when the creator hits the symptom or asks. Each entry is a `challenge` node in `ontology.json`.

### Dropped or doubled inputs with a fixed timestep (`ch_fixed_timestep_input`)
- **Symptom:** Presses are missed on high-refresh displays or fire twice on slow ones.
- **Fix:** Run simulation on an accumulator with a clamped frame time, interpolate rendering by alpha, and keep a separate per-tick input state.
- **Concrete settings & micro-insights:**
  - Clamp frame time (Gaffer on Games uses 0.25 s) to avoid the spiral of death.
  - Render with alpha = accumulator / dt between the previous and current state.
  - Accumulate input edges into a tick-input state and clear pressed/released after each tick; split mouse delta across the ticks of that frame.
- **Trade-off:** Determinism and stability vs. up to one tick of display latency and more careful input handling.
- **Sources:** [1](https://gafferongames.com/post/fix_your_timestep/) [2](https://jakubtomsu.github.io/posts/input_in_fixed_timestep/)

### Jittery interpolated motion or frame-rate-dependent smoothing (`ch_interpolation_damping`)
- **Symptom:** Objects streak on teleport, fight the interpolator, or camera follow changes with FPS.
- **Fix:** Move interpolated nodes only in the physics step, reset interpolation after transforms jumps, and use exponential damping.
- **Concrete settings & micro-insights:**
  - Godot: test physics interpolation at 10 ticks/s to expose mistakes, and call reset_physics_interpolation() after setting a teleported transform.
  - Frame-rate-independent smoothing: lerp(a, b, 1 - pow(r, dt)), where r is the fraction left after one second.
- **Trade-off:** Smoothing hides noise and tick steps but adds latency.
- **Sources:** [1](https://docs.godotengine.org/en/stable/tutorials/physics/interpolation/using_physics_interpolation.html) [2](https://www.rorydriscoll.com/2016/03/07/frame-rate-independent-damping-using-lerp/)

### Many entities: choosing an ECS and handling recycled IDs (`ch_ecs_entity_lifetime`)
- **Symptom:** Thousands of objects strain a scene graph, or a stored entity ID suddenly points at a new entity.
- **Fix:** Adopt an ECS only when entity counts or threading justify it, and make stored references safe against ID reuse.
- **Concrete settings & micro-insights:**
  - bitECS recycles removed IDs immediately. Mark entities with a Removed component and delete them in a batch at the end of the frame, or turn on ID versioning.
  - Keep bitECS components in flat typed arrays for cache-friendly iteration.
  - Becsy entity handles are short-lived; call hold() to keep one. Ship the @lastolivegames/becsy/perf build, which drops safety checks.
- **Trade-off:** Throughput and parallelism vs. more ceremony and fewer engine integrations; small games are fine with scene scripts.
- **Options:** `res_bitecs`, `res_becsy`
- **Sources:** [1](https://github.com/NateTheGreatt/bitECS) [2](https://github.com/LastOliveGames/becsy)

### Audited Resources

| Resource | Repo & Commit Audited | License | Protocol 20 Verdict | Best Fit & Trade-Offs |
| --- | --- | --- | --- | --- |
| **bitECS** | [`NateTheGreatt/bitECS`](https://github.com/NateTheGreatt/bitECS) (`1585cdb`, 2025-12-06) | **MPL-2.0** | Clean | Many-entity web simulations; file-level copyleft on modified MPL files and immediate ID recycling. |
| **Becsy** | [`LastOliveGames/becsy`](https://github.com/LastOliveGames/becsy) (`c92f00b`, 2026-10-01) | **MIT** | Clean with care: runtime codegen via new Function and a prepack step; install the published package | Threaded web simulations; stricter structure and CSP concerns from runtime codegen. |
| **Godot Open RPG** | [`gdquest-demos/godot-open-rpg`](https://github.com/gdquest-demos/godot-open-rpg) (`d59f2f7`, 2026-10-13) | **MIT (code); demo assets licensed separately** | Caveated: vendored dialogic has no top-level license file and an editor update check; one derived sprite credit cites a source that is normally CC-BY; reuse code and replace assets | Learning turn-based architecture; large to fork wholesale. |

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_boot_broken` (Trigger C), `qr_playtest_ready` (Trigger B).
- **Detailed References:** [LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md) · [test_boot_integrity.luau](../../engines/roblox/templates/tests/test_boot_integrity.luau) · [AI_SKILLS_AND_KNOWLEDGE.md](../../engines/roblox/AI_SKILLS_AND_KNOWLEDGE.md)
- **Challenge Nodes:** `ch_fixed_timestep_input`, `ch_interpolation_damping`, `ch_ecs_entity_lifetime` (look up with `scripts/qr.py --id` or `--neighbors`).
