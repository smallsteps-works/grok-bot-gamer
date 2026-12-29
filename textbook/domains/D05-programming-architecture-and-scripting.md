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

### Save file corrupted by a crash, kill or failed rename mid-write (`ch_atomic_save_write_recovery`)
- **Symptom:** Players report a lost save after a crash or power cut; the save file is empty, truncated or will not parse.
- **Fix:** Never open the live save with WRITE. Write the payload to <save>.tmp, flush and read it back to verify length, copy the current save to .bak only if it still parses, then rename the temp over the live file. If the rename fails, leave everything and retry; never fall back to copying over the live file. On load try primary, then backup, then fresh data, and tell the player when a backup was restored.
- **Concrete settings & micro-insights:**
  - FileAccess.open(path, WRITE) truncates the existing file first, so an interrupted direct write destroys the old save too.
  - Godot 4.3 on Windows: DirAccess.rename_absolute() over an existing file returns OK and replaces it; while another handle held the destination open (antivirus-style), it returned err=1 (Failed) and left the old file and the temp file intact, so retrying later is safe.
  - A failed rename is a no-op; copying the temp over the live file opens a window where the live file is a truncated prefix. One shipped kit's README claimed 'committed with a rename' while its code copied into the live file (checked at commit d8136b4).
  - Rename gives atomic visibility, not durability: Godot exposes no fsync for the file or its directory, and FileAccess.flush() only reaches the OS cache. Keep backup generations when power-loss durability matters.
  - A full disk can produce a short file without an error, so verify the temp file's byte count or content before committing.
  - Only promote the current primary to .bak if it still parses; otherwise a corrupt primary overwrites the last good backup. Write the backup itself via temp + rename.
  - Use JSON.new().parse() instead of JSON.parse_string() when probing saves, because parse_string() logs an engine error for expected corruption.
  - Unity: File.Replace(temp, main, backup) swaps in the new file and keeps the previous one as .bak in one call; load through main -> bak -> new data so the game never fails to boot, and clamp parsed values (e.g. level 1..100, hp >= 1).
  - Meta's save guidance: keep at least two alternating autosave files, never start an autosave while one is running, store a checksum, and load the title screen before touching save data so a bad save cannot black-screen startup.
  - Test recovery by truncating the save to half its length and confirming the backup loads.
- **Trade-off:** Temp + rename + backups costs extra writes and disk space and still cannot guarantee power-loss durability without fsync; direct writes are simpler but can destroy the only copy.
- **Sources:** [1](https://dev.to/rileyfastdigital/crash-safe-saves-in-godot-4-atomic-writes-bak-recovery-and-schema-migrations-3je3) [2](https://bzy375544.itch.io/godot4-save-settings-vault-lite/devlog/1790648/atomic-saving-in-godot-4-what-rename-absolute-actually-does-when-it-fails) [3](https://uhiyama-lab.com/en/notes/unity/unity-save-data-versioning-migration/) [4](https://developers.meta.com/horizon/documentation/unreal/ps-save-game-best-practices/)

### Game update breaks or silently mangles players' old saves (`ch_save_schema_versioning`)
- **Symptom:** Returning players lose progress, get zeroed stats, or find their inventory changed after an update.
- **Fix:** Put schema_version in the save document, register one migration per version step, and run them in order from the saved version to the current one. Refuse saves newer than the game. Save stable string IDs for items, not table indices.
- **Concrete settings & micro-insights:**
  - Unity JsonUtility.FromJson leaves the class's field initializer in place when the JSON lacks the key: declaring saveVersion = 2 makes old saves without the field claim version 2 and skip migration. Leave the version field uninitialized so missing reads as 0.
  - Chain migrations v_n -> v_n+1 rather than writing direct jumps; a missing step means the save must be discarded.
  - Schema version is independent of the build/app version; bump it whenever the save structure changes.
  - Saving an item as 'entry 3 in the item table' silently changes every inventory when the table is reordered; store IDs like potion_small.
  - Default the data structure first, then overwrite with loaded data, so new fields get sensible values.
  - After migrating, save immediately so the next launch does not repeat the conversion.
  - During development, loading old saves can create 'zombie data' crashes; Meta suggests deferring save loading until after the title screen and, on Quest, disabling Cloud Backup only on the local headset, never on the Developer Dashboard.
  - Quest Cloud Backup allows 100 MiB per backup; exclude shader caches, which engines may pre-warm into the app's files directory.
- **Trade-off:** Stepwise migrations keep old players but accumulate code that must be kept and tested against fixture saves from every shipped version.
- **Sources:** [1](https://uhiyama-lab.com/en/notes/unity/unity-save-data-versioning-migration/) [2](https://developers.meta.com/horizon/documentation/unreal/ps-save-game-best-practices/) [3](https://dev.to/rileyfastdigital/crash-safe-saves-in-godot-4-atomic-writes-bak-recovery-and-schema-migrations-3je3)

### Save Path Redirected or Synced by OneDrive / Browser Eviction (`fm_save_path_redirected_by_cloud_sync`)
- **Failure mode:** Saves vanish, revert or fork because the OS or browser moved or evicted the storage: OneDrive folder backup redirects Windows Documents, and browsers may evict best-effort storage.
- **Seen when:** `ch_save_storage_location_traps`

### Saves disappear or conflict because of OneDrive, cloud folders or browser storage eviction (`ch_save_storage_location_traps`)
- **Symptom:** A player's saves are missing after a OneDrive change, an older save reappears, files named with the PC name appear, or a browser game forgets progress after days away.
- **Fix:** Ask the OS for the real Documents/user-data location instead of hard-coding paths, write saves atomically, avoid syncing a file while the game writes it, and on the web store saves in IndexedDB and request persistent storage.
- **Concrete settings & micro-insights:**
  - OneDrive folder backup relocates Documents, Desktop and Pictures to C:\Users\<you>\OneDrive\...; games that ask Windows where Documents is follow it. Check Documents > Properties > Location.
  - Turning off OneDrive Documents backup points Documents back to the local folder, but already-backed-up saves stay in the OneDrive folder, so games start fresh until they are moved back with games closed.
  - OneDrive conflict copies are named with the PC's name; OneDrive does not know when a game is running, so it is a poor cross-PC save sync.
  - Files marked online-only may not be present on disk; 'Always keep on this device' avoids that for save folders.
  - Web: best-effort storage (IndexedDB, Cache API) can be evicted; Chromium and Firefox evict least-recently-used origins when disk is full.
  - Safari (iOS/iPadOS 13.4+, Safari 13.1+ on macOS) caps script-writable storage at seven days of Safari use without interaction, except for installed home-screen PWAs; navigator.storage.persist() requests persistent storage.
  - Private browsing may use smaller quotas and deletes data when the session ends.
- **Trade-off:** Using OS-resolved per-user paths and persistent web storage is more work than fixed paths or localStorage, but avoids support cases that look like game bugs.
- **Sources:** [1](https://hoard.services/guides/onedrive-game-saves) [2](https://web.dev/articles/storage-for-the-web)

### Timers, tweens or coroutines keep running (or stop) unexpectedly while paused (`ch_godot_pause_timer_default`)
- **Symptom:** Enemies attack, cooldowns expire or delayed spawns happen while the game is paused; or restarting the level keeps old score/state.
- **Fix:** Create gameplay timers with process_always = false (create_timer(t, false)), set pause-menu nodes to PROCESS_MODE_WHEN_PAUSED, and explicitly reset autoload state when restarting.
- **Concrete settings & micro-insights:**
  - SceneTree.create_timer(time_sec, process_always = true, ...) keeps running while the SceneTree is paused by default; proposal #9924 (open, labelled breaks-compat) asks to flip the default.
  - Tweens pause by default with the SceneTree, or with their bound node, so timers and tweens behave differently under the same pause.
  - A project-level wrapper such as pausable_timer() that always passes false avoids missing one call site.
  - get_tree().reload_current_scene() does not reset autoload singletons; reset their variables explicitly in a restart method.
- **Trade-off:** Making timers pausable by default matches expectation but pause-screen timers then need process_always = true explicitly.
- **Sources:** [1](https://github.com/godotengine/godot-proposals/issues/9924) [2](https://forum.godotengine.org/t/how-to-make-singletons-autoloads-reload-upon-get-tree-reload-current-scene/65629)

### Periodic frame hitches from garbage collection, and pooling bugs (`ch_unity_gc_spikes_pooling`)
- **Symptom:** Frame time spikes of tens of milliseconds during combat or spawning; or pooled enemies intermittently start damaged, buffed or with old velocity.
- **Fix:** Remove allocations from Update/FixedUpdate/LateUpdate hot paths (reuse buffers, structs instead of payload classes, no LINQ), and if pooling, reset every mutable field on release and track borrow/return counts.
- **Concrete settings & micro-insights:**
  - Unity's incremental GC default time slice is 3,000,000 ns (3 ms) per frame via GarbageCollector.incrementalTimeSliceNanoseconds.
  - Incremental GC slices only the mark phase; if allocation outruns marking (reported around 200-500 KB of garbage per frame under heavy spawning), the runtime falls back to a forced stop-the-world collection, with reported spikes around 60 ms.
  - Unity uses the Boehm GC, which is non-generational and non-compacting, so heap fragmentation can force slow OS allocations for large contiguous buffers.
  - Write barriers add a small cost to reference assignments, so total GC CPU over many frames can be higher than stop-the-world even though spikes are smaller.
  - Pool pitfalls: forgetting to return an object gives no error; state leaks between uses if Release misses a field; multiple references need manual ref counting; collections are hard to pool because they resize; pools are not thread-safe or reentrant by default.
  - Pool metrics catch bugs early: returns > borrows means double returns or new objects pushed in; borrows > returns means leaks.
  - Clear lists on release instead of dropping the reference, so the backing array is reused.
- **Trade-off:** Zero-allocation code and pools reduce spikes but add bookkeeping and new bug classes (stale state, leaks); incremental GC smooths spikes but raises baseline CPU cost.
- **Sources:** [1](https://toanlb.dev/en/posts/does-incremental-gc-really-solve-unity-stuttering/) [2](https://docs.unity3d.com/6000.4/Documentation/ScriptReference/Scripting.GarbageCollector-incrementalTimeSliceNanoseconds.html) [3](https://www.jacksondunstan.com/articles/3829)

### ECS systems run in an unexpected order, or deferred commands apply out of order (`ch_ecs_system_order_commands`)
- **Symptom:** Input feels one frame late, change detection misses a frame, or a Bevy game panics intermittently with 'Could not insert a bundle ... because it doesn't exist'.
- **Fix:** Add explicit .before/.after/.chain ordering or system sets for order-sensitive systems; keep ambiguous order only where a one-frame delay is harmless. Defer structural changes through command buffers and avoid despawning an entity that has pending inserts from the same frame.
- **Concrete settings & micro-insights:**
  - Bevy runs non-conflicting systems in parallel; when systems conflict, their relative order is nondeterministic by default and can change every frame.
  - Wrong order usually delays effects by one frame; for input handling that is noticeable lag.
  - Bevy issue #10122 (0.11.2): command buffers of systems that should be synchronized were sometimes applied in reverse system order, panicking in about 10% of runs when spawn and despawn happened in the same frame; maintainers stated commands are supposed to run in system order.
  - Unity Entities: 'Structural changes are not allowed during iteration' - use an EntityCommandBuffer to defer them until after iteration.
  - Archetype ECS: adding or removing components moves the entity to another archetype and copies its components; Bevy caches these moves as archetype graph edges. Tables iterate cache-friendly but make add/remove slower; sparse sets are the reverse.
  - Archetypes and tables are never destroyed until the World is dropped, so many distinct component combinations keep memory around.
  - Unity: when scripts share the same execution order, the order between them is not deterministic across builds, machines or versions; the Editor's Script Execution Order value overrides [DefaultExecutionOrder]; execution order does not affect [RuntimeInitializeOnLoadMethod], OnDisable or OnDestroy; with additive scenes the order applies one scene at a time.
- **Trade-off:** Explicit ordering makes behaviour predictable but reduces parallelism; leaving order ambiguous can be faster where timing does not matter.
- **Sources:** [1](https://bevy-cheatbook.github.io/programming/system-order.html) [2](https://github.com/bevyengine/bevy/issues/10122) [3](https://taintedcoders.com/bevy/archetypes) [4](https://docs.unity3d.com/Packages/com.unity.entities@6.4/manual/ecs-workflow-example-ecb.html) [5](https://docs.unity3d.com/6000.4/Documentation/Manual/script-execution-order.html)

### Hot reload or fast Play mode leaves stale or corrupt state (`ch_hot_reload_state_pitfalls`)
- **Symptom:** Second Play mode run starts with old counters or duplicate event handlers; after a hot reload, globals reset or the game crashes.
- **Fix:** Reset static fields and static event subscribers explicitly when domain reload is off, and keep hot-reloadable game state in a host-owned memory block that survives DLL swaps; full-reset when layouts change.
- **Concrete settings & micro-insights:**
  - Unity 6: the Editor does not perform domain reload on entering Play mode by default; static variables and static event subscribers persist between Play sessions, and non-serialized fields keep Play-mode values on returning to Edit mode.
  - Reset statics with [OnExitingPlayMode] / [OnEnteringPlayMode]; code that also runs in Edit mode must reset on entering Play mode.
  - [AutoStaticsCleanup] requires the declaring type and its containing types to be partial, otherwise analyzer error UAL0012 (or CS0260). It re-evaluates inline initializers but never re-runs static constructors.
  - With domain reload off, ExecuteInEditMode scripts skip OnDisable on Play entry, and with scene reload off they skip OnDestroy.
  - Native DLL hot reload is not helpful when struct memory layout changes or when game memory stores function pointers into the old DLL.
  - Compare size_of(GameMemory) before and after reload and force a full reset if it differs; this does not catch layout changes inside pointed-to heap structs.
  - Globals declared in the game DLL reset on reload; make them pointers into the persistent GameMemory and re-bind them in the hot_reloaded callback.
- **Trade-off:** Skipping reloads speeds iteration but shifts responsibility for clean startup state onto the code; full domain reloads are slower but reset everything.
- **Sources:** [1](https://docs.unity3d.com/Manual/domain-reloading.html) [2](https://zylinski.se/posts/hot-reload-gameplay-code/)

### Three.js GPU memory grows across level or scene changes (`ch_threejs_dispose_gpu_memory`)
- **Symptom:** Browser memory or renderer.info.memory climbs after each level change; mobile Safari reloads the page for high memory use.
- **Fix:** On level switch, traverse the old scene and call geometry.dispose(), material.dispose() and texture.dispose() for resources no longer needed.
- **Concrete settings & micro-insights:**
  - Removing an object from the scene graph does not delete its WebGL buffers.
  - Textures are not freed when their material is disposed; dispose textures separately.
  - Disposed geometries, materials and textures can be recreated by the engine if reused, costing re-uploads and possibly shader compiles; disposed controls and renderers cannot be reused.
  - renderer.info.memory can still report geometries and textures after a full cleanup because three.js keeps internal resources (e.g. for material.envMap, scene.background, scene.environment) that are reused, not leaked.
- **Trade-off:** Aggressive disposal frees memory but causes re-creation cost if assets are reused soon after.
- **Sources:** [1](https://threejs.org/manual/pages/how-to-dispose-of-objects.html)

### Replays or lockstep multiplayer desync across platforms (`ch_cross_platform_determinism`)
- **Symptom:** Two clients or a replay diverge after minutes; desyncs appear only between different platforms.
- **Fix:** Replace gameplay floats with fixed-point math, use deterministic libraries, drive logic from a fixed tick fed only by inputs, and seed randomness explicitly.
- **Concrete settings & micro-insights:**
  - Cross-platform deterministic lockstep should avoid regular floats; most built-in Unity/Unreal gameplay systems (physics, navigation, animation transitions) rely on floats and cannot be used as-is.
  - Lockstep bandwidth scales with player count and inputs, not unit count, so large unit counts are cheap to network.
  - Lockstep needs an input buffer built before the match; if any player's inputs for the tick are missing, the game waits, so one bad connection stalls everyone.
  - Rollback predicts missing inputs and resimulates when real inputs arrive, avoiding freezes.
  - Because only inputs are exchanged, directly altering game state is hard to cheat.
- **Trade-off:** Determinism enables cheap sync and replays but costs fixed-point math, engine-system replacements and input delay.
- **Sources:** [1](https://zacksinisi.com/deterministic-lockstep-networking-demystified/)

### Luau --!native and Parallel Luau that do not pay off or fail to compile (`ch_roblox_native_parallel_luau`)
- **Symptom:** Adding --!native or Actors does not speed the game up, increases server startup, or hits native code size limits.
- **Fix:** Mark hot numeric functions with @native, annotate Vector3 parameters, measure with the Script Profiler, and split parallel work across many Actors while keeping require and instance writes in the serial phase.
- **Concrete settings & micro-insights:**
  - Native code generation is supported for server-side scripts and for client-side scripts on Android. Do not assume desktop, iOS, or console clients run client scripts natively.
  - Putting --!native on every script increases startup compile time and memory, and there is a total native-code limit. After that limit, remaining code runs interpreted. Prefer @native on hot functions.
  - Native compilation assumes a + b is numeric and t.X is a table access. An unannotated Vector3 argument is assumed to be a table and gets extra checks. Annotate Vector3 parameters.
  - getfenv/setfenv, math library calls with non-numeric arguments, and wrongly typed arguments can deoptimize or fall back to interpretation. Breakpoints disable native execution for that function.
  - Limits: one code block over 64K instructions, one function over 32K internal blocks, or one script over 1 million instructions stops native compilation for that code. debug.dumpcodesize() in Server view reports native size against the limit.
  - Scripts under an Actor still run serially until task.desynchronize() or ConnectParallel. Scripts in the same Actor always run sequentially, so one Actor for all NPCs does not parallelize them.
  - require() cannot run in the desynchronized parallel phase. Require modules first in serial code.
  - For raycast validation, the docs suggest 64 or more Actors even on 4-core devices so work can balance, but not so many that the system becomes hard to maintain. Divide by logic units.
  - Parallel code generally cannot write the DataModel. Compute in parallel, then task.synchronize() before writing instances. WriteVoxels must run in the serial phase.
  - Long unyielding work can still lag even in parallel. API members with no thread-safety tag default to Unsafe.
- **Trade-off:** Native code and more Actors can raise throughput for numeric or embarrassingly parallel work, but they add memory, startup cost, and synchronization points that can erase the gain on small workloads.
- **Sources:** [1](https://create.roblox.com/docs/luau/native-code-gen) [2](https://create.roblox.com/docs/scripting/multithreading)

### Audited Resources

| Resource | Repo & Commit Audited | License | Protocol 20 Verdict | Best Fit & Trade-Offs |
| --- | --- | --- | --- | --- |
| **bitECS** | [`NateTheGreatt/bitECS`](https://github.com/NateTheGreatt/bitECS) (`1585cdb`, 2025-12-06) | **MPL-2.0** | Clean | Many-entity web simulations; file-level copyleft on modified MPL files and immediate ID recycling. |
| **Becsy** | [`LastOliveGames/becsy`](https://github.com/LastOliveGames/becsy) (`c92f00b`, 2026-10-01) | **MIT** | Clean with care: runtime codegen via new Function and a prepack step; install the published package | Threaded web simulations; stricter structure and CSP concerns from runtime codegen. |
| **Godot Open RPG** | [`gdquest-demos/godot-open-rpg`](https://github.com/gdquest-demos/godot-open-rpg) (`d59f2f7`, 2026-10-13) | **MIT (code); demo assets licensed separately** | Caveated: vendored dialogic has no top-level license file and an editor update check; one derived sprite credit cites a source that is normally CC-BY; reuse code and replace assets | Learning turn-based architecture; large to fork wholesale. |

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_boot_broken` (Trigger C), `qr_playtest_ready` (Trigger B).
- **Detailed References:** [LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md) · [test_boot_integrity.luau](../../engines/roblox/templates/tests/test_boot_integrity.luau) · [AI_SKILLS_AND_KNOWLEDGE.md](../../engines/roblox/AI_SKILLS_AND_KNOWLEDGE.md)
- **Challenge Nodes:** `ch_fixed_timestep_input`, `ch_interpolation_damping`, `ch_ecs_entity_lifetime`, `ch_atomic_save_write_recovery`, `ch_save_schema_versioning`, `fm_save_path_redirected_by_cloud_sync`, `ch_save_storage_location_traps`, `ch_godot_pause_timer_default`, `ch_unity_gc_spikes_pooling`, `ch_ecs_system_order_commands`, `ch_hot_reload_state_pitfalls`, `ch_threejs_dispose_gpu_memory`, `ch_cross_platform_determinism`, `ch_roblox_native_parallel_luau` (look up with `scripts/qr.py --id` or `--neighbors`).
