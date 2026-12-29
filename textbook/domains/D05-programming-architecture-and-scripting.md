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

### Wave 4 challenge nodes (33)

Merged from the Wave 4 parallel research streams (December 28, 2026). Each entry mirrors one shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Client-visible scripts and secrets can be read by exploiters (`ch_roblox_replicated_script_decompile`)
- **Symptom:** Server logic, passwords or unreleased content placed in ReplicatedStorage, ReplicatedFirst or other replicated containers is readable by exploiters.
- **Fix:** Treat everything replicated to a client as public: keep server-only Scripts and ModuleScripts in ServerStorage or ServerScriptService, never put secrets in replicated scripts, and keep unreleased content out of the production universe.
- **Concrete settings & micro-insights:**
  - Roblox access-control docs: any LocalScript, Script with RunContext Client, or ModuleScript can be decompiled once replicated, even if it is disabled, never required, or never run on the client.
  - Server-only Scripts and ModuleScripts in ServerStorage or ServerScriptService cannot be decompiled because they never replicate.
  - DevForum 1152907: a ModuleScript runs once per Lua environment, so the server and each client hold separate copies; client-side code cannot be kept private, so put checks on the server.
  - Access-control docs: keeping development and test places in separate private universes is described as the only reliable way to keep unreleased content confidential; content gated by in-game logic can still be data-mined once published.
  - DevForum 1268367: a server Script in Workspace that requires a module in ServerStorage stays server-side; the module itself is not exposed by that require.
- **Trade-off:** Splitting shared modules into server and client halves adds files, but keeps server rules and secrets off the client.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/security/access-control.md) [2](https://web.archive.org/web/2025/https://devforum.roblox.com/t/how-to-securely-use-modulescript-in-client-and-server/1152907) [3](https://web.archive.org/web/2025/https://devforum.roblox.com/t/can-exploiters-access-module-script-through-require-of-a-serverscript/1268367)
- **Linked challenges:** `pairs_with` `ch_server_authoritative_validation`: Readable client code means the server must enforce rules.; `pairs_with` `ch_roblox_shared_module_server_branch`: Mixed server/client modules leak the server branch.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.55.

### One ModuleScript mixes server-only and client-only code (`ch_roblox_shared_module_server_branch`)
- **Symptom:** A shared module branches on RunService:IsServer() and the server branch, including hardcoded checks, shows up in the decompiled client copy.
- **Fix:** Split the module: server logic in ServerStorage or ServerScriptService, client logic in replicated modules, and communication through RemoteEvents.
- **Concrete settings & micro-insights:**
  - Access-control docs call a ModuleScript with server-only and client-only code in the same script ill-advised, because decompilation exposes the server logic and makes bugs easier to find.
  - The docs' example decompiled result keeps the server branch and its hardcoded password string, with local names replaced by generated names.
  - DevForum 3627849: the server replicates ReplicatedStorage to every client; the client copy of a module can be manipulated, the server copy cannot.
  - Same thread: client and server run separate Lua contexts, so requiring the same module on each side returns a different table; tables passed through remotes are copied.
- **Trade-off:** Two modules instead of one shared file, in exchange for not shipping server rules to clients.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/security/access-control.md) [2](https://web.archive.org/web/2025/https://devforum.roblox.com/t/question-about-replicatedstorage-security-and-server-side-behavior/3627849)
- **Linked challenges:** `pairs_with` `ch_roblox_remote_nan_payload`: Server handlers must validate what clients send.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.5.

### Client-context Script runs twice or sits where it is replicated (`ch_roblox_runcontext_client_double_run`)
- **Symptom:** A Script with RunContext Client placed in StarterPlayerScripts or StarterCharacterScripts runs twice, or server code is placed in ReplicatedStorage where clients receive it.
- **Fix:** Follow the documented layout: one client-context Script in ReplicatedStorage, one server-context Script in ServerScriptService, shared modules in ReplicatedStorage, and LocalScripts only in the Starter containers.
- **Concrete settings & micro-insights:**
  - Script locations docs: a Script defaults to RunContext Legacy, a server script that only runs in server containers such as ServerScriptService or Workspace.
  - RunContext Server can also run in ReplicatedStorage, but the docs call that a poor location because the contents replicate to clients.
  - RunContext Client in StarterCharacterScripts or StarterPlayerScripts runs both the original script and the copy, which the docs call undesirable.
  - Recommended pattern: give each ModuleScript a start() so all modules load before any of them begins executing.
  - Docs advise against attaching scripts directly to Workspace instances; tag them and drive them from one module with CollectionService.
- **Trade-off:** Single entry scripts make boot order explicit but require modules to separate loading from starting.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/locations.md)
- **Linked challenges:** `pairs_with` `ch_roblox_boot_replication_order`: Entry script placement decides when client code starts.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.6.

### Shared module state assumed to sync between client and server (`ch_roblox_client_server_module_copies`)
- **Symptom:** A value written into a ReplicatedStorage module on the client is expected on the server, or a server module is expected to hide its code from clients.
- **Fix:** Treat module tables as per-context state. Send changes through remotes and validate them on the server; keep confidential logic out of replicated modules.
- **Concrete settings & micro-insights:**
  - DevForum 3627849 (Spacerator): client and server are separate Lua contexts, so requiring the same module on each side gives a new table, not the other side's table.
  - Same reply: anything sent between client and server is serialized and copied, and functions cannot be transferred between contexts.
  - Same thread: exploiters can read the logic inside replicated modules even though they cannot change the server's copy.
  - DevForum 1152907: ModuleScripts are not a bridge between client and server; client modules should call remotes, with handlers in ServerScriptService.
- **Trade-off:** Explicit remotes add code but make the authority boundary visible.
- **Sources:** [1](https://web.archive.org/web/2025/https://devforum.roblox.com/t/question-about-replicatedstorage-security-and-server-side-behavior/3627849) [2](https://web.archive.org/web/2025/https://devforum.roblox.com/t/how-to-securely-use-modulescript-in-client-and-server/1152907)
- **Linked challenges:** `pairs_with` `ch_roblox_replicated_script_decompile`: Separate copies do not make replicated code private.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.5.

### WaitForChild without a timeout hangs client startup (`ch_roblox_waitforchild_no_timeout`)
- **Symptom:** Output shows 'Infinite yield possible on ... WaitForChild(...)' and nothing after that line runs, so the HUD or client boot never finishes.
- **Fix:** Pass a timeout to WaitForChild, handle the nil result, and find the earlier cause: a typo, an object that exists only on the other side, streaming, or an earlier error that stopped the creator.
- **Concrete settings & micro-insights:**
  - Instance reference: if a WaitForChild call exceeds 5 seconds and no timeOut was given, a warning is printed that the thread may yield indefinitely.
  - With timeOut, the call returns nil after that many seconds instead of yielding forever.
  - FindFirstChild is the more efficient alternative for objects assumed to exist.
  - MattQ checklist: names are case-sensitive and spaces count; a part created by a LocalScript exists only on that client, so a server WaitForChild for it never returns.
  - ChildAdded on the client does not guarantee descendants replicated with the child; the reference says to WaitForChild those descendants.
- **Trade-off:** Timeouts turn hangs into handled errors, but callers must decide what to do when the object is missing.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Instance.yaml) [2](https://mattqdev.github.io/blog/fix-infinite-yield-possible-waitforchild-roblox)
- **Linked challenges:** `pairs_with` `ch_roblox_streaming_waitforchild`: Streaming is one cause of a missing child.; `fails_via` `fm_circular_require_boot_hang`: A boot that never creates the expected object leaves clients waiting.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.45.

### Client boot code runs before the objects it needs exist (`ch_roblox_boot_replication_order`)
- **Symptom:** A loading-screen script in ReplicatedFirst requires modules from ReplicatedStorage too early, or client scripts assume a fixed replication order.
- **Fix:** Use the documented order: ReplicatedFirst scripts run first and can only rely on ReplicatedFirst contents; wait for game.Loaded before depending on the rest; PlayerScripts and client scripts in ReplicatedStorage run after loading.
- **Concrete settings & micro-insights:**
  - Replication order docs: ReplicatedFirst LocalScripts can safely get objects from ReplicatedFirst without WaitForChild, but not from other services.
  - Using WaitForChild in ReplicatedFirst for other services works but negates the benefit of early replication.
  - Unless parented to ReplicatedFirst, LocalScripts do not run until the game has loaded (DataModel:IsLoaded docs).
  - After Loaded, LocalScripts in PlayerScripts (copied from StarterPlayerScripts) and client Scripts in ReplicatedStorage run; then the character spawns and StarterCharacterScripts run.
  - ReplicatedFirst docs: objects used by a ReplicatedFirst LocalScript should also be parented to ReplicatedFirst, or they may replicate late.
  - The engine does not guarantee the order in which objects replicate; a property change can arrive before or after a RemoteEvent fired after it.
- **Trade-off:** Early loading screens start sooner but must carry their own dependencies.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/attributes.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/DataModel.yaml) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/ReplicatedFirst.yaml)
- **Linked challenges:** `pairs_with` `ch_roblox_waitforchild_no_timeout`: Early scripts are where unbounded waits hurt most.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.55.

### Client scripts restart, duplicate or hold stale GUI references after respawn (`ch_roblox_starter_script_respawn_lifecycle`)
- **Symptom:** Input handling stops or restarts when the character respawns, or code keeps a reference to a GUI that was replaced.
- **Fix:** Put client code that must survive respawn in StarterPlayerScripts; put per-character code in StarterCharacterScripts and expect it to restart; re-acquire character and GUI references after respawn.
- **Concrete settings & micro-insights:**
  - DevForum 3292566: StarterCharacterScripts are cloned into the character every respawn, so the script restarts from the beginning.
  - StarterPlayerScripts are cloned once, when the player first joins, into PlayerScripts, and persist through death.
  - Same thread: server Scripts do not run in PlayerScripts, and the server cannot see PlayerScripts contents, so it cannot delete a LocalScript there without asking the client through a remote.
  - Input handling is given as the example that belongs in StarterPlayerScripts so it does not stop on respawn.
- **Trade-off:** Persistent scripts must reconnect to each new character instead of capturing it once.
- **Sources:** [1](https://web.archive.org/web/2025/https://devforum.roblox.com/t/is-there-a-difference-between-placing-localscripts-in-startercharacterscripts-and-starterplayerscripts/3292566) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/attributes.md)
- **Linked challenges:** `pairs_with` `ch_roblox_boot_replication_order`: Respawn re-runs only the character scripts.; `pairs_with` `ch_roblox_streamout_cleanup_leak`: D13: respawn and stream-out both invalidate held instance references.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.5.

### Code after change_scene_to_file runs on a scene already removed (`ch_godot_change_scene_immediate_removal`)
- **Symptom:** After change_scene_to_file(), later lines fail because get_tree() is null, or data meant for the next scene is lost.
- **Fix:** Make the scene change the last action of the outgoing scene; pass data through an autoload; to reach the new scene, await SceneTree.scene_changed.
- **Concrete settings & micro-insights:**
  - SceneTree docs: the current scene node is removed from the tree immediately; from then on get_tree() on the outgoing scene returns null and current_scene is null until the new scene is added.
  - At the end of the frame the old scene is freed and the new scene is added; the docs compare this to queue_free.
  - Docs: to reliably access the new scene, await the scene_changed signal.
  - Issue 85852: in 4.2 change_scene_to_* stopped being deferred internally; the current scene is deleted immediately and the new one added shortly after.
  - Issue 85251 (search excerpt, not read in full): get_tree() returned null right after change_scene_to_file() in _process, printing Parameter "data.tree" is null.
- **Trade-off:** Immediate removal keeps both scenes from running together, but code written for the old deferred behavior breaks.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/classes/class_scenetree.rst) [2](https://gitmemories.com/godotengine/godot/issues/85852) [3](https://saltmire.github.io/godot-4-change-scene-not-working.html)
- **Linked challenges:** `pairs_with` `ch_godot_pause_timer_default`: Autoloads survive scene changes and carry transition data.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.6.

### Scene change from a physics or area signal throws errors (`ch_godot_change_scene_physics_callback`)
- **Symptom:** Changing scene inside body_entered or area_entered prints errors such as 'This function can't be used during the in/out signal' or 'Removing a CollisionObject node during a physics callback is not allowed'.
- **Fix:** Defer the scene change with call_deferred, and guard triggers so a scene change happens once.
- **Concrete settings & micro-insights:**
  - Issue 85852: changing scene from a body_entered handler produced locked-state and physics-callback removal errors; the recommended workaround in the issue is change_scene_to_file.bind(path).call_deferred().
  - Saltmire: body_entered fires during the physics step, and changing scene removes every Area and CollisionShape right then; defer so it runs after the step.
  - Saltmire: a player can overlap a trigger with more than one shape, so body_entered fires twice; guard with a flag and set_deferred("monitoring", false).
  - Saltmire: prefer an exported PackedScene over a path string, because the resource is tracked by UID across renames.
- **Trade-off:** Deferring delays the change to the end of the frame, which is usually invisible.
- **Sources:** [1](https://gitmemories.com/godotengine/godot/issues/85852) [2](https://saltmire.github.io/godot-4-change-scene-not-working.html)
- **Linked challenges:** `pairs_with` `ch_godot_change_scene_immediate_removal`: Same immediate-removal behavior seen from physics callbacks.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.85, novelty 0.55.

### Signal to the next scene is emitted before it connects (`ch_godot_signal_missed_after_scene_change`)
- **Symptom:** An autoload signal emitted around a scene change never reaches the new scene, because the new scene connects in _ready() after the emit.
- **Fix:** Store the data in an autoload and read it in the new scene's _ready(), or connect earlier (for example in _init) when the signal can fire before _ready.
- **Concrete settings & micro-insights:**
  - Forum 133294: change_scene_to_file frees the old scene immediately, but the new scene is not ready yet; connecting in _ready() was too late because the signal had already been emitted. The reply suggested connecting in _init().
  - SceneTree docs: the new scene is added at the end of the frame, so there is a gap with no current_scene.
  - Saltmire: anything the new scene needs goes into an autoload beforehand, and the new scene reads it in its own _ready().
- **Trade-off:** Pulling state in _ready avoids timing races but requires the autoload to hold the data.
- **Sources:** [1](https://forum.godotengine.org/t/signals-after-switching-scenes/133294.json) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/classes/class_scenetree.rst) [3](https://saltmire.github.io/godot-4-change-scene-not-working.html)
- **Linked challenges:** `pairs_with` `ch_godot_change_scene_immediate_removal`: The gap between removal and addition is where signals get lost.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.55.

### Coroutine resumes after its owner or target was freed (`ch_godot_await_after_free`)
- **Symptom:** Errors such as "Resumed function 'flash()' after await, but class instance is gone" or 'previously freed instance' appear after a scene change, death or queue_free during an await.
- **Fix:** Never await something that can outlive the awaiting object; prefer Timer nodes in the same scene; after every await, check is_instance_valid() on captured node references.
- **Concrete settings & micro-insights:**
  - Forum 16229 (voidshine): rule 'never await anything that might outlive you'; SceneTree timers and tree idle_frame signals outlive a freed scene, so use Timer nodes that die with the caller.
  - Forum 16229: one reply said the error can crash exported games, and replaced yields with Timer nodes.
  - Saltmire: a freed node reference is not null, so if target: and target != null can both pass; is_instance_valid() is the check that catches it.
  - Saltmire: treat every await as a checkpoint; a hit flash that awaits a timer should re-check the enemy, or use a tween created by the enemy's own create_tween(), which dies with it.
  - Forum 140845 (Godot 4.7): a coroutine awaiting a 10 s timer never printed after its owner was freed; a reply pointed to cancel_pending_functions() when the script is destroyed. Whether the debugger still reports the resume depends on version.
- **Trade-off:** Timer nodes and validity checks add setup but remove lifetime races.
- **Sources:** [1](https://forum.godotengine.org/t/resumed-function-after-yield-but-class-instance-is-gone/16229.json) [2](https://saltmire.github.io/godot-4-previously-freed-instance-error.html) [3](https://forum.godotengine.org/t/any-help-about-orphan-coroutine/140845.json)
- **Linked challenges:** `pairs_with` `ch_godot_orphan_node_leak`: Both are object-lifetime leaks around scene changes.; `pairs_with` `ch_godot_pause_timer_default`: SceneTree timers outlive scenes and ignore pause by default.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.62.

### Awaited signal emitted again during resume logs errors (`ch_godot_await_signal_reemit_errors`)
- **Symptom:** Awaiting a signal and emitting it again right after resuming logs "Resumed function '_ready()' after await, but script is gone" and 'Attempt to disconnect a nonexistent connection'.
- **Fix:** Avoid re-emitting the awaited signal from inside the resumed continuation; treat the logged errors as the known ONE_SHOT ordering bug rather than a freed object.
- **Concrete settings & micro-insights:**
  - Issue 89439 (Godot 4.2, closed): await connects GDScriptFunctionState resume with CONNECT_ONE_SHOT; ONE_SHOT connections are disconnected after the connected method runs, so a re-emit during resume calls resume again.
  - Maintainers described the await behavior as otherwise correct and the errors as superfluous.
  - Minimal case: async_func() awaits my_signal, then emits it; _ready calls async_func() and emits my_signal.
- **Trade-off:** Restructuring emission order avoids the error without engine changes.
- **Sources:** [1](https://errorism.dev/issues/godotengine-godot-errors-when-firing-a-signal-just-after-awaiting-on-that-signal)
- **Linked challenges:** `pairs_with` `ch_godot_await_after_free`: Similar error text, different cause.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.6.

### Death handled twice because queue_free is deferred (`ch_godot_double_death_before_free`)
- **Symptom:** Two hits in the same physics frame both see hp <= 0, so XP, death sounds or kill counters fire twice.
- **Fix:** Guard the death path with a dead flag or is_queued_for_deletion(), and disable a projectile's monitoring right after it hits.
- **Concrete settings & micro-insights:**
  - Saltmire: queue_free() deletes at the end of the frame, so both callbacks in the same frame see a valid node.
  - Guard pattern: if dead: return; set dead = true before died.emit(), drop_xp() and queue_free().
  - Bullets should set_deferred("monitoring", false) then queue_free() so one bullet cannot register on two enemies in its last frame.
  - Letting the victim handle its own damage through its hurtbox signal means connections disappear with the victim.
- **Trade-off:** A flag is simple but must be reset when pooling reuses the node.
- **Sources:** [1](https://saltmire.github.io/godot-4-previously-freed-instance-error.html)
- **Linked challenges:** `pairs_with` `ch_multi_hit_registration_priority`: Hit registration rules decide how many hits count.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.45.

### Progress lost when a mobile app is suspended or killed (`ch_mobile_suspend_save_lifecycle`)
- **Symptom:** Closing the game from the app switcher loses progress because saving was tied to quit.
- **Fix:** Save when the app is paused or loses focus, keep the save short, and do not rely on quit callbacks on mobile.
- **Concrete settings & micro-insights:**
  - Godot quit-request docs: mobile has no equivalent of NOTIFICATION_WM_CLOSE_REQUEST; the only place to run code before quitting is when the app is suspended, via NOTIFICATION_APPLICATION_PAUSED.
  - On both Android and iOS the app can be killed while suspended at any time by the user or the OS.
  - On iOS, a task started by the pause notification has approximately 5 seconds; past that iOS kills the app instead of pausing it.
  - Godot forum 80606: saving on NOTIFICATION_APPLICATION_PAUSED or NOTIFICATION_WM_GO_BACK_REQUEST worked for the asker.
  - Unity OnApplicationQuit docs: on mobile the OS can quit a suspended app and Unity might be unable to call it; treat every loss of focus as an exit and save in OnApplicationFocus.
  - Unity: iOS apps suspend rather than quit, so OnApplicationQuit is not called; use OnApplicationPause.
- **Trade-off:** Saving on every pause costs a write each time the player switches apps.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/inputs/handling_quit_requests.rst) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/classes/class_node.rst) [3](https://forum.godotengine.org/t/auto-saving-on-adroid/80606.json) [4](https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnApplicationQuit.html)
- **Linked challenges:** `pairs_with` `ch_atomic_save_write_recovery`: A save interrupted by a kill must stay recoverable.; `pairs_with` `ch_ios_watchdog_launch_termination`: Long work during lifecycle callbacks risks termination.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.5.

### Android Back button quits the game instead of pausing (`ch_godot_android_back_quit_notification`)
- **Symptom:** Pressing Back on Android exits the game, and save or pause logic tied to Back never runs as expected.
- **Fix:** Know that Quit On Go Back is on by default; handle NOTIFICATION_WM_GO_BACK_REQUEST for pause or save, and disable auto quit only if the game handles Back itself.
- **Concrete settings & micro-insights:**
  - Godot docs: on Android, Back exits the application if Application > Config > Quit On Go Back is checked, which is the default; it fires NOTIFICATION_WM_GO_BACK_REQUEST.
  - Node docs: NOTIFICATION_WM_GO_BACK_REQUEST is 1007 and implemented only on Android.
  - NOTIFICATION_APPLICATION_PAUSED is 2015 and specific to Android and iOS; FOCUS_OUT (2017) is implemented on desktop and mobile.
- **Trade-off:** Handling Back yourself requires a pause menu path so players can still leave.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/inputs/handling_quit_requests.rst) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/classes/class_node.rst)
- **Linked challenges:** `pairs_with` `ch_mobile_suspend_save_lifecycle`: Back-exit is one path to losing unsaved progress.; `pairs_with` `ch_android_predictive_back_handling`: Hypothesis, untested (D11): Android back handling.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.45.

### OnApplicationPause fires at startup and quit is unreliable (`ch_unity_onapplicationpause_initial_call`)
- **Symptom:** Pause or save logic runs once at startup, or never runs on mobile quit.
- **Fix:** Expect OnApplicationPause(false) during initialization, ignore that first call if needed, and save on pause or focus loss rather than quit.
- **Concrete settings & micro-insights:**
  - Unity docs: all MonoBehaviours receive OnApplicationPause while initializing, just after Awake, with status false on first entering Play mode.
  - Unity does not call OnApplicationPause when the Editor toolbar Pause button is toggled.
  - For a standalone Player, OnApplicationPause triggers when the Player is windowed and smaller than full screen and hidden by another application.
  - As a coroutine, OnApplicationPause is evaluated twice during the initial frame: once early and once in the normal coroutine update.
  - The Web platform does not support OnApplicationQuit because of how browser tabs close.
- **Trade-off:** Guarding the startup call adds a flag but prevents false pause handling.
- **Sources:** [1](https://docs.unity3d.com/6000.0/Documentation/ScriptReference/MonoBehaviour.OnApplicationPause.html) [2](https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnApplicationQuit.html)
- **Linked challenges:** `pairs_with` `ch_mobile_suspend_save_lifecycle`: Same suspend-save rule in Unity.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.5.

### Android GL context lost on pause leaves blank or broken rendering (`ch_android_gl_context_loss_resume`)
- **Symptom:** After returning from the background, the game shows a white or blank screen, missing textures, or lost render targets.
- **Fix:** Assume the EGL context may be lost on pause: recreate GL resources in the surface-created callback, and keep CPU-side copies or regeneration paths for runtime-only resources such as render targets.
- **Concrete settings & micro-insights:**
  - GLSurfaceView reference: setPreserveEGLContextOnPause defaults to false, so the EGL context is released when paused and recreated when resumed.
  - When preserve is true, the context may be preserved; on devices that support only a limited number of EGL contexts it must still be released.
  - onPause should be called when rendering should stop, such as in Activity.onStop; onResume is typically called in Activity.onStart and recreates the context if necessary.
  - GLSurfaceView.Renderer onSurfaceCreated is called when the rendering thread starts and whenever the EGL context is lost (search excerpt of the reference).
- **Trade-off:** Preserving the context avoids reloads where supported, but cannot be relied on across devices.
- **Sources:** [1](https://developer.android.com/reference/android/opengl/GLSurfaceView)
- **Linked challenges:** `pairs_with` `ch_webgl_context_lost_restore`: Same restore-all-GPU-resources problem on the web.; `pairs_with` `ch_android_vulkan_fallback`: Renderer choice affects how surface loss is handled.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.55.

### Game loop stops or slows in a hidden browser tab (`ch_web_hidden_tab_raf_and_timers`)
- **Symptom:** In a background tab the game freezes, simulation crawls, or timers fire once per second or once per minute.
- **Fix:** Drive rendering with requestAnimationFrame, which pauses while hidden; do not run simulation on chained setTimeout/setInterval in hidden tabs; handle visibilitychange to pause or resync deliberately.
- **Concrete settings & micro-insights:**
  - MDN: requestAnimationFrame calls are paused in most browsers when running in background tabs or hidden iframes.
  - Chrome 57 post: since Chrome 11 each independent timer runs no more than once per second in background tabs; pages playing audible audio are exempt, and silent streams do not grant the exemption.
  - Chrome 57 budget throttling applies after 10 seconds in the background; the budget regenerates at 0.01 seconds per second; apps with audio, WebSockets or WebRTC are exempt from the budget but still limited to once per second.
  - Chrome 88 intensive throttling checks timers once per minute when the page has been hidden more than 5 minutes, the timer chain count is 5 or greater, the page has been silent at least 30 seconds, and WebRTC is not in use.
  - Chrome advises splitting background work into chunks of 50 ms or less.
- **Trade-off:** Pausing while hidden is predictable, but multiplayer or idle games may need server-side time instead.
- **Sources:** [1](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame) [2](https://developer.chrome.com/blog/background_tabs/) [3](https://developer.chrome.com/blog/timer-throttling-in-chrome-88)
- **Linked challenges:** `pairs_with` `ch_webxr_visibility_pause`: XR sessions have their own visibility states.; `pairs_with` `ch_fixed_timestep_input`: A resumed loop must clamp the accumulated frame time.; `pairs_with` `ch_web_audio_scheduler_stalls_hidden_tabs`: Hypothesis, untested (D10): hidden-tab throttling measured for audio schedulers.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.55.

### Huge delta time when returning to a background tab (`ch_web_delta_spike_on_tab_return`)
- **Symptom:** After switching back to a tab, objects jump far away, collisions fail, or animations leap because the frame delta includes the hidden time.
- **Fix:** Reset the clock when the page becomes visible, clamp delta, and use an accumulator with a maximum frame time; in three.js use Timer.connect(document).
- **Concrete settings & micro-insights:**
  - three.js forum 35359: returning from an inactive tab makes Clock.getDelta() produce a large delta that breaks collision detection or moves objects by extreme values.
  - The asker fixed it by ignoring the update when the delta was above 1 (second).
  - three.js Timer source: connect(document) listens to visibilitychange; on becoming visible it calls reset(), and update() sets delta to 0 while document.hidden is true.
  - Timer.update() should be called once per simulation step before getDelta(), so repeated reads return the same value.
- **Trade-off:** Dropping hidden time means game time does not advance while hidden, which idle games may not want.
- **Sources:** [1](https://discourse.threejs.org/t/mesh-disappears-at-page-refresh-when-using-timestamp-to-calculate-position-in-render-loop/35359.json) [2](https://raw.githubusercontent.com/mrdoob/three.js/dev/src/core/Timer.js)
- **Linked challenges:** `pairs_with` `ch_fixed_timestep_input`: Clamped frame time prevents the spiral of death.; `pairs_with` `ch_web_hidden_tab_raf_and_timers`: Hidden-tab throttling is what creates the gap.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.5.

### Browser game loses progress when the tab closes or is discarded (`ch_web_save_on_hidden_not_unload`)
- **Symptom:** Saving in unload or beforeunload misses mobile tab closes, and progress is lost.
- **Fix:** Treat the hidden state from visibilitychange as the last reliable time to save; use synchronous or commit-style writes there.
- **Concrete settings & micro-insights:**
  - Chrome Page Lifecycle: the unload event does not fire in many typical situations, including closing a tab from the tab switcher on mobile or closing the browser app from the app switcher.
  - Chrome: rely on visibilitychange and consider hidden the last reliable time to save app and user data.
  - beforeunload is not reliable as an end-of-session signal; some browsers require user interaction before it fires.
  - IndexedDB commit() starts the commit right away, which suits freeze or visibilitychange handlers, but onsuccess may not run if the page is freezing or terminating.
  - MDN Page Visibility example pauses audio when hidden and resumes only if it was playing before.
- **Trade-off:** Saving on every hide writes more often but survives mobile kills.
- **Sources:** [1](https://developer.chrome.com/docs/web-platform/page-lifecycle-api) [2](https://developer.mozilla.org/en-US/docs/Web/API/Page_Visibility_API)
- **Linked challenges:** `pairs_with` `ch_save_storage_location_traps`: Browser storage can also be evicted.; `pairs_with` `ch_atomic_save_write_recovery`: Saves during termination must be atomic.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.5.

### WebGL context lost on mobile background leaves a blank canvas (`ch_webgl_context_lost_restore`)
- **Symptom:** After backgrounding a mobile browser, the canvas goes blank and the console repeats 'THREE.WebGLRenderer: Context Lost.'
- **Fix:** Handle webglcontextlost with preventDefault(), rebuild GPU resources on webglcontextrestored, and keep a reload fallback if restore never comes.
- **Concrete settings & micro-insights:**
  - MDN: webglcontextlost fires when the user agent detects the drawing buffer was lost; it does not bubble.
  - three.js WebGLRenderer calls event.preventDefault() on context lost, and on restore re-runs initGLContext() while preserving info and shadow map settings.
  - three.js forum 55772: iOS/iPadOS Safari 17 beta backgrounding produced Context Lost; a three.js maintainer said apps should listen for webglcontextrestored and recreate WebGL entities such as render targets, and that most demos ignore the event.
  - Same thread: one user worked around it with canvas.addEventListener('webglcontextlost', () => window.location.reload()).
  - Forum 56829: context loss was also reported when system RAM was nearly exhausted.
- **Trade-off:** Full restore logic is more work than reloading, but avoids losing in-memory game state.
- **Sources:** [1](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/webglcontextlost_event) [2](https://raw.githubusercontent.com/mrdoob/three.js/dev/src/renderers/WebGLRenderer.js) [3](https://discourse.threejs.org/t/context-lost-when-backgrounding-safari-on-ios-17-developer-beta-8/55772.json)
- **Linked challenges:** `pairs_with` `ch_threejs_dispose_gpu_memory`: Both track GPU resource ownership in three.js.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.85, novelty 0.55.

### Web audio stays silent after an interruption or tab switch (`ch_web_audio_interrupted_resume`)
- **Symptom:** Sound does not come back after a phone call, backgrounding or tab switch, or resume logic only handles the suspended state.
- **Fix:** Watch AudioContext statechange and distinguish suspended (paused by the app) from interrupted (paused by the system); resume when appropriate and allowed.
- **Concrete settings & micro-insights:**
  - MDN: suspended means the context was paused by AudioContext.suspend() from a user action inside the app, and is resumed with resume().
  - interrupted means the context was paused by something outside the app's control; the browser decides when to pause and unpause.
  - MDN suggests handling interrupted by pausing an audio stream to avoid wasting resources while the app is not used.
- **Trade-off:** Auto-resuming may be blocked until a user gesture on some browsers.
- **Sources:** [1](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/state) [2](https://developer.mozilla.org/en-US/docs/Web/API/Page_Visibility_API)
- **Linked challenges:** `pairs_with` `ch_web_audio_autoplay_unlock`: Both depend on audio context state and user gestures.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.45.

### Strict mode flags WaitForChild results as plain Instance (`ch_luau_strict_waitforchild_cast`)
- **Symptom:** Under --!strict, assigning WaitForChild(...) to a typed variable such as TextLabel warns: Type 'Instance' could not be converted into 'TextLabel'.
- **Fix:** Cast the result to the expected class (for example :: TextLabel), or annotate the variable; do not turn off strict mode to silence it.
- **Concrete settings & micro-insights:**
  - DevForum 2765072: local counter: TextLabel = WaveLabel:WaitForChild("Counter") reports Type 'Instance' could not be converted into 'TextLabel'; the code still runs.
  - A reply suggested removing --!strict and the annotations; that hides the warning by giving up checking.
  - Luau type docs: casts with :: are themselves checked; one operand must be a subtype of the other, or one must be any.
  - Roblox type-checking docs show casting through any when types are unrelated.
- **Trade-off:** Casts assert a class the checker cannot prove; a wrong cast fails at runtime.
- **Sources:** [1](https://web.archive.org/web/2025/https://devforum.roblox.com/t/wait-for-child-returning-wrong-type/2765072) [2](https://luau.org/types/) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/luau/type-checking.md)
- **Linked challenges:** `pairs_with` `ch_roblox_waitforchild_no_timeout`: A cast does not protect against a timed-out nil result.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.5.

### FindFirstChild typed as Instance instead of optional (`ch_luau_findfirstchild_non_optional`)
- **Symptom:** Strict mode does not warn that FindFirstChild can return nil, and downcasting its result to an optional subclass fails.
- **Fix:** Know this is a deliberate checker choice; check for nil explicitly, and if a cast is needed, cast through any to the optional subclass.
- **Concrete settings & micro-insights:**
  - DevForum 2599989: reporter expected Instance? and could not downcast to Folder?; workaround was (player:FindFirstChild("leaderstats") :: any) :: Folder?.
  - Roblox staff reply: the non-optional return was chosen to balance false positive errors, and might change after type inference improvements; making Base to Derived? casts work was suggested as a short-term fix.
  - A workaround reply used a cast to the specific class.
- **Trade-off:** Explicit nil checks are safer than casts but more verbose.
- **Sources:** [1](https://web.archive.org/web/2025/https://devforum.roblox.com/t/the-return-type-of-findfirstchild-is-incorrect/2599989)
- **Linked challenges:** `pairs_with` `ch_luau_strict_waitforchild_cast`: Both are Instance lookup typing gaps.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.55.

### Turning on --!strict floods a codebase with warnings (`ch_luau_strict_gradual_migration`)
- **Symptom:** Adding --!strict to existing scripts produces many errors, and teams respond by removing strict mode.
- **Fix:** Migrate file by file: keep untouched files in nonstrict, add --!strict to new or cleaned modules, annotate function parameters, returns and module exports first, and fix casts at Instance lookups.
- **Concrete settings & micro-insights:**
  - Roblox docs: --!nocheck disables checking, --!nonstrict asserts variable types only when annotated, --!strict asserts all types; Workspace.LuauTypeCheckMode sets the default mode.
  - Luau types page: in nonstrict, a variable the checker cannot type early is inferred as any, so errors can pass silently.
  - Luau RFC 'New non-strict mode': strict and non-strict used different inference engines, and changing a module's mode could cause errors in its users; the RFC makes both share one engine and differ only in reported errors.
  - The RFC's goal for non-strict is to minimize false positives, reporting only likely defects such as runtime errors or values guaranteed to be nil.
- **Trade-off:** Gradual migration leaves mixed checking for a while, but avoids a single huge fix-up.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/luau/type-checking.md) [2](https://luau.org/types/) [3](https://raw.githubusercontent.com/luau-lang/rfcs/master/docs/new-nonstrict.md)
- **Linked challenges:** `pairs_with` `ch_luau_new_solver_strict_optin`: Solver choice changes which strict errors appear.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.5.

### Strict scripts behave differently under the new Luau type solver (`ch_luau_new_solver_strict_optin`)
- **Symptom:** New type errors appear in unchanged --!strict code after a Studio update, or new-solver features do not work in strict scripts.
- **Fix:** Check Workspace.UseNewLuauTypeSolver before chasing new errors; strict places opt in explicitly, and the property can only be changed in the Properties window.
- **Concrete settings & micro-insights:**
  - roblox-dev-skill notes: at general release on 2025-11-20 the new solver was on by default for nonstrict and nocheck scripts only; strict-mode users opt in.
  - Same notes: Studio 0.742 still publishes DFFlagStudioLuauNewSolverOptOutPlacesWithStrictScripts = True, so a place with --!strict scripts keeps the old solver until Workspace.UseNewLuauTypeSolver is set.
  - Same notes: the property is NotScriptable; a game script cannot write it (lacking capability PluginOrOpenCloud, tested in Studio 0.742).
  - Same notes: engine 0.739 typechecks generics more strictly inside function bodies, which can surface new errors in code that used to pass; described as a soundness fix.
  - Luau 2026 recap: luau-analyze now uses the new solver by default.
- **Trade-off:** Opting strict projects into the new solver unlocks newer features but can change diagnostics.
- **Sources:** [1](https://raw.githubusercontent.com/MSayib/roblox-dev-skill/master/references/luau-fundamentals.md) [2](https://luau.org/news/2026-12-18-luau-recap-language-2026/)
- **Linked challenges:** `pairs_with` `ch_roblox_native_parallel_luau`: Both are Luau toolchain settings with version-dependent behavior.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.6.

### AI writes Godot 3 code or wrong callbacks in Godot 4 projects (`ch_ai_godot_version_drift_review`)
- **Symptom:** AI-generated GDScript uses KinematicBody2D, move_and_slide(velocity, up), string connect(), or moves physics bodies in _process, and may still lint.
- **Fix:** Review AI diffs for version drift: renamed classes, changed signatures, deprecated connection syntax, physics in the wrong callback, and upward node paths; add a deterministic guard for known Godot 3 patterns.
- **Concrete settings & micro-insights:**
  - Surmado lists five recurring AI mistakes: Godot 3 node types (KinematicBody2D instead of CharacterBody2D), arguments to move_and_slide(), physics movement in _process(), string-based connect(), and hardcoded parent or sibling paths.
  - Surmado: placing CharacterBody2D movement in _process() lints, compiles and runs, but behaves inconsistently across hardware and frame rates.
  - Surmado: string connections lose compile-time validation, so a renamed method breaks silently at runtime.
  - ai-gamedev-kit gd_guard.py is a post-edit hook that blocks Godot 3 syntax such as yield(, export var, onready var, .instance(), Pool*Array, File/Directory.new(), change_scene(, OS.get_ticks_msec and master/puppet func, and prints the Godot 4 form.
  - The guard strips strings and comments before matching, and checks old class names on extends lines separately.
- **Trade-off:** Pattern guards catch known drift but not logic errors or hallucinated APIs outside their list.
- **Sources:** [1](https://www.surmado.com/blog/ai-mistakes-in-godot-4-code) [2](https://raw.githubusercontent.com/Danm72/ai-gamedev-kit/main/tools/hooks/gd_guard.py) [3](https://raw.githubusercontent.com/Danm72/ai-gamedev-kit/main/README.md)
- **Linked challenges:** `pairs_with` `ch_agent_game_unplayed_done`: Review must be paired with running the game.; `pairs_with` `ch_agent_instruction_file_poisoning`: Hypothesis, untested (D04): agent supply-chain review.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.6.

### AI suggests obsolete Unity APIs (`ch_ai_unity_obsolete_api_review`)
- **Symptom:** AI-written C# uses FindObjectOfType, Rigidbody.velocity or legacy input, producing obsolete warnings or wrong behavior in Unity 6.
- **Fix:** Check each API name against the Scripting Reference for the project's Unity version; the obsolete warning names the replacement.
- **Concrete settings & micro-insights:**
  - UhiyamaLab: FindObjectOfType<T>() became FindFirstObjectByType<T>(), or FindAnyObjectByType<T>() when any instance will do.
  - FindObjectsOfType<T>() became FindObjectsByType<T>(FindObjectsSortMode.None); None is fastest but order is not guaranteed.
  - Rigidbody.velocity was renamed linearVelocity in Unity 6; the 2D version is also linearVelocity.
  - Unity 6.4 deprecated FindFirstObjectByType and the FindObjectsByType overload taking FindObjectsSortMode; replacements are FindAnyObjectByType<T>() and no-argument FindObjectsByType<T>().
  - UhiyamaLab notes AI assistants can suggest old APIs depending on training date; specify current Unity 6 APIs and verify names.
- **Trade-off:** Version-specific replacements mean a fix for one Unity 6 minor can warn again in another.
- **Sources:** [1](https://uhiyama-lab.com/en/notes/unity/unity6-api-migration-guide/)
- **Linked challenges:** `pairs_with` `ch_ai_godot_version_drift_review`: Same training-data version drift across engines.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.5.

### AI writes legacy Roblox globals and patterns (`ch_ai_roblox_legacy_api_review`)
- **Symptom:** AI-generated Luau uses spawn, delay or wait, camelCase methods, or parents instances before configuring them.
- **Fix:** Review for legacy scheduler globals and replace them with the task library; set Parent last; check renamed Async methods.
- **Concrete settings & micro-insights:**
  - roblox-dev-skill migration table: spawn(func) -> task.spawn(func), delay(n, func) -> task.delay(n, func), wait(n) -> task.wait(n); the globals use a legacy scheduler with throttling.
  - task.wait() returns the actual elapsed time.
  - Setting Parent triggers replication and ChildAdded, so configure the instance first and set Parent last.
  - camelCase aliases such as findFirstChild still work, but PascalCase is the documented standard.
  - GetTranslatorForPlayer() was deprecated in engine 0.740 in favor of GetTranslatorForPlayerAsync(), which yields.
- **Trade-off:** Mechanical replacements are safe for scheduling, but Async renames can add yielding.
- **Sources:** [1](https://raw.githubusercontent.com/MSayib/roblox-dev-skill/master/references/legacy-migration.md)
- **Linked challenges:** `pairs_with` `ch_ai_godot_version_drift_review`: Same review checklist pattern for legacy APIs.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.45.

### Interpolated nodes moved in _process, tweens or animations jitter (`ch_godot_interpolation_moved_outside_physics`)
- **Symptom:** With physics interpolation on, objects jitter; the jitter may not show on the developer's machine but does for some players.
- **Fix:** Move interpolated objects and run gameplay logic in _physics_process; set tween, animation and navigation movement that drives transforms to physics timing; remember parents move children.
- **Concrete settings & micro-insights:**
  - Godot docs: setting the transform of interpolated objects outside the physics tick makes the interpolated position incorrect and causes jitter, which may not be visible on your machine but will occur for some players.
  - Godot tries to produce editor warnings when this is detected.
  - Tweening, animation and navigation should use physics timing if they move interpolated objects.
  - Test by temporarily setting Physics Ticks per Second to a low value such as 10.
  - Tick-rate guide: low 10-30 for CPU savings with added input delay; 30-60 for first person; 60+ for racing.
- **Trade-off:** Running logic on physics ticks adds up to one tick of latency for input-driven visuals.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/physics/interpolation/using_physics_interpolation.rst)
- **Linked challenges:** `pairs_with` `ch_interpolation_damping`: Extends the existing interpolation node with timing rules.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.45.

### Teleport or spawn streaks because interpolation reset is missing or out of order (`ch_godot_interpolation_reset_order`)
- **Symptom:** A respawned or spawned object visibly streaks from its old position or the origin, or a spawned bullet stands still for a tick.
- **Fix:** Set the transform, then call reset_physics_interpolation(); for a moving start, set the transform expected after the first tick right after the reset.
- **Concrete settings & micro-insights:**
  - Docs: reset_physics_interpolation() sets the stored previous transform equal to the current transform, so interpolating between them shows no movement.
  - Standing start: set initial transform, then reset.
  - Moving start (for example a bullet): set initial transform, reset, then immediately set the transform expected after the first tick of motion, avoiding a one-tick delay standing still.
  - Docs: call it in the correct order, otherwise unwanted streaking appears.
  - Humza Tariq: put the reset where the teleport happens, not where the artifact is noticed.
- **Trade-off:** Resetting is cheap, but missing one call site leaves a one-frame streak.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/physics/interpolation/using_physics_interpolation.rst) [2](https://humzatariq.ca/notes/godot-camera-jitter-physics-interpolation/)
- **Linked challenges:** `pairs_with` `ch_interpolation_damping`: Adds the moving-start order to the existing reset advice.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.4.

### Camera jitters after enabling physics interpolation (`ch_godot_camera_rig_interpolation_off`)
- **Symptom:** Enabling physics interpolation smooths the player but makes a first-person or follow camera jitter, especially on high-refresh displays.
- **Fix:** Keep the body interpolated, but turn physics interpolation off on the camera rig or yaw pivot that is rotated every rendered frame; follow the target's interpolated transform.
- **Concrete settings & micro-insights:**
  - Forum 148067: two overlapping causes, fixed-step judder and camera rotations applied in _unhandled_input out of sync with _physics_process.
  - Fix: CharacterBody3D > YawPivot > PitchPivot > Camera3D; rotate YawPivot, use YawPivot.basis for movement, enable interpolation project-wide but disable it on YawPivot; test at a physics rate like 10.
  - Without interpolation, cache mouse rotations and apply them in _physics_process; smoother in time with physics but can feel sloppy at low physics rates.
  - Forum 112804: a Top Level camera rig updated in _process from GetGlobalTransformInterpolated(), with interpolation disabled on the camera nodes, eliminated camera jitter; character meshes then needed interpolation too.
  - Advanced docs: before Godot 4.5, parents did not propagate interpolated transforms to children, which could cause clunking in the first child with interpolation Off; older tutorials recommended top_level cameras for that reason. Fixed in 4.5.
  - Advanced docs: interpolation is per local transform; a child set to Off still inherits an interpolated parent transform.
- **Trade-off:** Manual camera control gives immediate mouse response but moves responsibility for smoothing into camera code.
- **Sources:** [1](https://forum.godotengine.org/t/jitter-free-camera-3d-guide/148067.json) [2](https://forum.godotengine.org/t/camera-jitter-persists-through-physics-interpolation/112804.json) [3](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/physics/interpolation/advanced_physics_interpolation.rst) [4](https://forum.godotengine.org/t/camera-jitter-with-physics-interpolation/112186.json)
- **Linked challenges:** `pairs_with` `ch_camera_follow_interpolated_target`: Same follow-the-interpolated-target rule.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.5.

### Physics interpolation behaves differently for 2D particles and server-created bodies (`ch_godot_interpolation_2d_3d_differences`)
- **Symptom:** GPUParticles2D jitter or misbehave with interpolation on, or bodies created through low-level physics servers are not interpolated.
- **Fix:** Use CPUParticles2D for interpolated 2D particles or turn interpolation off on the particle node; interpolate server-created 3D bodies manually; do not use get_global_transform_interpolated() in 2D.
- **Concrete settings & micro-insights:**
  - 2D/3D docs: only CPUParticles2D are supported for physics interpolation in 2D; GPU 2D particles are not yet interpolated, so convert to CPUParticles2D and keep a backup.
  - Docs recommend at least 20-30 ticks per second to keep particles looking fluid.
  - get_global_transform_interpolated() is currently only available for 3D.
  - 2D interpolation is implemented on the server side, so it affects bodies created with low-level servers; 3D interpolation is on the scene side and does not, so those must be interpolated manually.
  - Using docs: in 2D, visible collision shapes follow interpolation; in 3D they do not and can appear slightly ahead of the visual, which is not a bug.
- **Trade-off:** Switching to CPU particles can cost performance for large counts.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/physics/interpolation/2d_and_3d_physics_interpolation.rst) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/physics/interpolation/using_physics_interpolation.rst)
- **Linked challenges:** `pairs_with` `ch_godot_interpolation_moved_outside_physics`: Same interpolation contract, backend differences.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.6.

### Wave 4 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Roblox: any replicated LocalScript, Client-RunContext Script or ModuleScript can be decompiled, even if disabled or never run; keep server-only code in ServerStorage or ServerScriptService.
- Roblox layout: one Client-RunContext Script in ReplicatedStorage and one Server-RunContext Script in ServerScriptService; a Client-RunContext Script in Starter containers runs twice.
- Roblox boot order: ReplicatedFirst scripts run first and can rely only on ReplicatedFirst objects; LocalScripts elsewhere wait for Loaded; PlayerScripts run after loading; StarterCharacterScripts run after the character spawns and restart on respawn.
- WaitForChild warns after 5 seconds without a timeout; pass a timeout and handle nil.
- Godot 4.2+: change_scene_to_* removes the current scene immediately; get_tree() is null until the new scene is added at end of frame; await scene_changed to access the new scene; defer changes from physics callbacks.
- Godot await: never await something that can outlive the caller; re-check is_instance_valid() after await.
- Mobile: save on pause/suspend; iOS allows about 5 seconds in the pause notification; Android Back quits by default.
- Android GLSurfaceView releases the EGL context on pause by default; recreate GL resources on surface creation.
- Browser: rAF pauses in hidden tabs; background timers at most once per second; Chrome intensive throttling once per minute after >5 minutes hidden under its conditions; reset clocks on visibilitychange; save on hidden, not unload.
- Luau strict: cast WaitForChild results to the expected class; FindFirstChild is typed non-optional by design; strict places opt into the new solver via Workspace.UseNewLuauTypeSolver.
- AI code review: check for engine-version drift (Godot 3 names, Unity obsolete APIs, Roblox spawn/wait/delay) and run the game.
- Godot physics interpolation: move interpolated nodes only on physics ticks; reset after teleports in the documented order; turn interpolation off on mouse-driven camera rigs; 2D GPU particles are not interpolated.

### Wave 6 challenge nodes (38)

Merged from the Wave 6 parallel research streams (December 29, 2026). Each entry mirrors one shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Godot prints 'Resources still in use at exit' when the game quits while a sound is playing, and GDExtension audio can crash on exit (`fm_godot_audio_playback_leak_on_quit`)
- **Symptom:** The game closes, and the console shows 'WARNING: ObjectDB instances leaked at exit' and 'ERROR: Resources still in use at exit' naming AudioStreamPlayback and the sound file; sometimes the game crashes as it closes.
- **Fix:** Before quitting, stop every AudioStreamPlayer, detach extension-owned AudioEffects from buses, and wait until the playback is released (a short timer or processing frames) before calling get_tree().quit(). Treat the exit warning as a real leak signal, not noise.
- **Concrete settings & micro-insights:**
  - Godot issue 76745 (4.0.2): quitting 0.3 s into a sound prints leaked AudioStreamPlaybackOggVorbis, OggPacketSequence, AudioStreamOggVorbis and OggPacketSequencePlayback; the reporter saw it about 50% of the time and only when launched from the command line.
  - Cause (bluenote10): the audio server keeps a stopped playback in FADE_OUT_TO_DELETION and frees it later, so quitting before that reports it as leaked.
  - Workaround (GustJc, confirmed on 4.2.2 Windows build): stop all audio streams and await 0.1 s before quit(), intercepting NOTIFICATION_WM_CLOSE_REQUEST with auto-accept quit off.
  - Dec 2026 report on 4.7.1: after stop(), stream = null and free(), the playback WeakRef was still alive in 5/5 runs and 3/5 runs leaked; processing frames (max 1 s) until the WeakRef cleared gave 0/5 leaks. stop() alone does not release the playback synchronously.
  - GDExtension variant (4.7.1): extensions are deinitialised before the AudioServer is deleted, so the late unref reads freed extension class data; a minimal extension leaked in 6 of 8 runs but exited 0 in 12 of 12, while a large addon crashed with 0xC0000005 in about 9 of 10.
  - A leaked line with no class name, 'Leaked instance: :<id>', signals the extension case; AddressSanitizer kept the page mapped and reported nothing, so a clean ASan run is not proof.
  - Stopping only players, or only detaching the bus effect, still crashed 8/10; doing both a frame or two before quit() gave 0/10 and 0/62 across configurations.
  - Self-check: run the exported or command-line build with --verbose, quit while music and an effect play, and fail on 'leaked at exit', 'still in use at exit' or a non-zero exit code; repeat at least 10 times because the leak is intermittent.
- **Trade-off:** Waiting a few frames before quit delays closing slightly but removes intermittent exit leaks and extension exit crashes.
- **Sources:** [1](https://gitmemories.com/godotengine/godot/issues/76745)
- **Linked challenges:** `pairs_with` `ch_godot_orphan_node_leak`: Exit leak reports also list orphan nodes; separate audio-server timing from real orphans.; `pairs_with` `ch_soak_test_memory_leaks`: Soak tests should also scan exit logs.; `pairs_with` `ch_godot_orphan_nodes_never_entered_tree`: Separate exit leak causes (D13).
- **Evidence prior:** measured postmortem or peer consensus, validity 0.86, novelty 0.7.

### Godot orphan checks report stray nodes during a scene change even when nothing leaks (`fm_godot_orphan_count_transient_during_scene_change`)
- **Symptom:** The console prints 'Stray Node' lines for buttons and the scene root while switching scenes, so the bot thinks there is a leak although the debugger monitor shows zero orphans.
- **Fix:** Sample orphan counts only at stable points such as _ready() of the new scene or after a frame, not inside tree_entered, tree_exiting or tree_exited callbacks; compare counts across repeated visits to the same scene.
- **Concrete settings & micro-insights:**
  - Forum 130904 (Godot 4.5.1): reloading a one-button scene printed stray Button and Node2D entries from tree callbacks while the Debugger Monitor showed zero orphan nodes.
  - A reply explained that change_scene_to_packed instantiates the new scene, then change_scene_to_node removes the current nodes without deleting them; exit callbacks see all new-scene nodes plus already removed old nodes as orphans.
  - The swap happens on the next SceneTree::process via _flush_scene_change, which frees old nodes and adds new ones; enter callbacks see new-scene nodes not yet added.
  - Printing orphans in _ready() showed none, because by then the engine had freed or added them.
  - Self-check: record Performance OBJECT_ORPHAN_NODE_COUNT in _ready after each scene change and fail only if it rises across repeated visits; ignore stray prints from tree callbacks.
- **Trade-off:** Stable-point sampling avoids false alarms but can miss nodes that are orphaned and freed within the same frame.
- **Sources:** [1](https://forum.godotengine.org/t/trying-to-understand-print-orphan-nodes/130904.json)
- **Linked challenges:** `pairs_with` `ch_godot_orphan_node_leak`: Adds when orphan diagnostics are trustworthy.; `pairs_with` `ch_godot_change_scene_immediate_removal`: Scene change timing affects code that runs during the swap.; `pairs_with` `ch_godot_orphan_nodes_never_entered_tree`: Transient orphans versus real never-added orphans (D13).
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.7.

### Godot orphan nodes pile up because a variable holding a new node is overwritten before it is freed (`fm_godot_orphan_reference_overwritten_before_free`)
- **Symptom:** Memory grows and print_orphan_nodes() lists many unnamed stray nodes; freeing them 'does not work' because the code frees a different object.
- **Fix:** Assign the returned object directly (var result = source.perform_move(...)) instead of creating a node first, or free the created node before overwriting the variable; prefer RefCounted for data-only helper objects.
- **Concrete settings & micro-insights:**
  - Forum 48969 (Godot 4.2.1, chess state simulation): 'var result_state:GameState = GameState.new()' followed by 'result_state = test_state.perform_move(...)' orphaned the freshly created GameState.
  - kahshmick: printing result_state.name before queue_free showed 'TestState1', so queue_free ran on the same object twice while the orphan had no reference left.
  - Fix used: 'var result_game:GameState = test_state.perform_move(result_moves[move])'.
  - Forum 48798: stray nodes printed as 'Stray Node: (Type: Node)' with no name; naming potential culprits makes them identifiable, and connecting the main scene's tree_exiting to print_orphan_nodes() lists what accumulated.
  - Self-check: lint for 'X.new()' assigned to a variable that is reassigned before any add_child, free or queue_free; run the scene and compare orphan counts before and after the routine.
- **Trade-off:** Using RefCounted for simulation states removes manual freeing but changes type checks and editor tooling.
- **Sources:** [1](https://forum.godotengine.org/t/not-able-to-queue-free-orphan-nodes/48969.json) [2](https://forum.godotengine.org/t/finding-orphan-nodes/48798.json)
- **Linked challenges:** `pairs_with` `ch_godot_orphan_node_leak`: Specific cause of unnamed orphans.; `pairs_with` `ch_godot_orphan_nodes_never_entered_tree`: Another orphan cause (D13).
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.65.

### Godot prints 'RID allocations of type ... were leaked at exit' or 'Pages in use exist at exit' (`fm_godot_rid_leak_unfreed_server_objects_and_parked_nodes`)
- **Symptom:** After closing the game the console shows RID leak errors, sometimes only in exported builds, and the game may take seconds to close.
- **Fix:** Free server objects with the matching free_rid before exit, add created nodes to the tree or free them, and do not park physics nodes outside the tree. Export a debug build and run it with --verbose to see which resource stayed.
- **Concrete settings & micro-insights:**
  - Forum 80251 (smix8): RID leaks happen when code using PhysicsServer create calls does not call PhysicsServer.free_rid() before shutdown; orphan nodes outside the tree can also cause RID leaks because many nodes delete their internal RIDs only when freed, for example parked Area2D or PhysicsBody2D nodes.
  - Forum 68827 (Windows exported build, Godot 4.2.1/4.3): closing took 2-3 seconds only in the build; after cutting most of the project down, the cause was BoxMeshes and MeshInstances3Ds created but never added to a scene tree, found by exporting with Debug on and running with --verbose.
  - Forum 71252: intermittent exit RID leaks; one case traced with --verbose to duplicate instances of the same node name in a parent scene file, visible only in the text file.
  - Self-check: run debug exports headless with --verbose through a scripted route and quit; fail on 'RID allocations of type', 'Pages in use exist at exit' or 'Leaked instance dependency', and repeat because some exit leaks are intermittent.
- **Trade-off:** Debug exports and verbose logs add noise from engine bugs, so compare against an empty project on the same engine version.
- **Sources:** [1](https://forum.godotengine.org/t/what-is-the-cause-of-this-error-leaked-at-exit/80251.json) [2](https://forum.godotengine.org/t/pages-in-use-at-exit-when-closing/68827.json) [3](https://forum.godotengine.org/t/x-rid-allocations-of-type-type-were-leaked-at-exit/71252.json)
- **Linked challenges:** `pairs_with` `ch_godot_orphan_node_leak`: Orphan nodes can keep server RIDs alive.; `pairs_with` `ch_threejs_dispose_gpu_memory`: Same class of problem: GPU/server resources outlive their owners.; `pairs_with` `ch_leak_soak_handle_and_native_container_checks`: Leak soak checks (D13).
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.65.

### Godot warns that a Thread was destroyed without its completion realized, or hangs or crashes on scene change or exit (`fm_godot_thread_destroyed_without_wait_to_finish`)
- **Symptom:** On changing scenes or quitting, the console warns 'A Thread object is being destroyed without its completion having been realized' or 'A Semaphore object is being destroyed while one or more threads are still waiting on it'; sometimes the game freezes on close.
- **Fix:** Give worker threads a stop flag they check between chunks, wake waiting semaphores with post(), and call wait_to_finish() before the owner leaves the tree or the game quits.
- **Concrete settings & micro-insights:**
  - Thread class docs: when a Thread's reference count reaches zero it must not hold any Mutex locked, must not be waiting on a Semaphore, and wait_to_finish() should have been called on it, to avoid crashes or deadlocks.
  - wait_to_finish() joins the thread and returns the Callable's output; check is_alive() is false to know it will not block.
  - Forum 112298 (Godot 4.4, save loading via change_scene_to_file): pathfinding worker threads owned by the map scene produced both warnings on scene change; advice was a cancel flag checked in smaller chunks and waiting for the thread.
  - Forum 140029 (Godot 4.6.3): await inside a worker thread resumes on the thread that emits the signal, usually the main thread, which is unsafe; use OS.delay_msec() or OS.delay_usec() for thread sleeps instead of SceneTree timers.
  - Self-check: run a debug build through scene changes and quit, and fail on '~Thread: A Thread object is being destroyed' or '~Semaphore: A Semaphore object is being destroyed' warnings; lint thread owners for a missing wait_to_finish() in _exit_tree or close handlers.
- **Trade-off:** Joining threads on exit can stall closing if a worker ignores its stop flag.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/classes/class_thread.rst) [2](https://forum.godotengine.org/t/changing-scene-while-worker-threads-are-running/112298.json) [3](https://forum.godotengine.org/t/any-way-to-make-a-non-frame-dependent-timer-in-gdscript/140029.json)
- **Linked challenges:** `pairs_with` `ch_godot_change_scene_immediate_removal`: Scene changes also tear down scene-owned threads.; `pairs_with` `ch_unity_memory_profiler_scene_unload_diff`: Scene unload checks (D13).
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.55.

### Godot reports leaked resources at exit or keeps scenes in memory because static variables hold them (`fm_godot_static_variables_keep_resources_loaded`)
- **Symptom:** After closing, the log lists resources still in use; memory does not drop after leaving levels that were cached.
- **Fix:** Clear static caches on shutdown or mark scripts with @static_unload when the static data can be reset; avoid storing self or cyclic references in RefCounted objects, or use weakref().
- **Concrete settings & micro-insights:**
  - GDScript reference: since GDScript classes are resources, static variables prevent the script from being unloaded even with no instances left; clean up manually or use @static_unload if the data can be reset.
  - Forum 3040 (Godot 3 era, imported thread): resources cached in a dictionary to avoid disk hitches were reported missing references at close; a reply suspected cyclic references between loaded scenes and suggested --verbose to see details.
  - Lead from a search excerpt (full thread unavailable): Issue 82882: a RefCounted class storing 'b = self' leaked every instance created in _process; a contributor said stored self references are no different from other references and suggested weakref().
  - Forum 95406 quotes the RefCounted docs: instances caught in a cyclic reference are not freed automatically.
  - Self-check: after quitting a debug run with --verbose, fail on 'Resources still in use at exit'; grep scripts for static var that hold resources and check they are cleared or annotated.
- **Trade-off:** @static_unload resets static data, which breaks code that expected caches to persist.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/scripting/gdscript/gdscript_basics.rst) [2](https://forum.godotengine.org/t/solved-unable-to-manage-some-leaked-instance-on-exit/3040.json) [3](https://forum.godotengine.org/t/conditions-that-cause-memory-leaks/95406.json)
- **Linked challenges:** `pairs_with` `fm_godot_audio_playback_leak_on_quit`: Both show up as exit leak messages with different causes.; `same_root_cause` `ch_unity_static_state_persists_domain_reload_off`: Static lifetime issue in Unity (D13).
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.55.

### Godot RefCounted objects leak when their signal is connected to a lambda that captures self (`fm_godot_lambda_captures_self_refcounted_leak`)
- **Symptom:** Memory grows over a session, and on exit Godot reports 'Leaked instance: RefCounted:<id>' with no class name.
- **Fix:** Connect a named method instead of a lambda that captures self, or store the lambda and disconnect it when done; keep an explicit reference to any RefCounted whose method is used through a Callable, because the Callable does not keep it alive.
- **Concrete settings & micro-insights:**
  - Lead from a search excerpt (full thread unavailable): Issue 102327 (Godot 4, Feb 2025): 'foo_signal.connect(func(): print(self))' inside a RefCounted class leaked; connecting the method on_foo did not. A maintainer called it a circular-reference edge case.
  - Lead from a search excerpt (full thread unavailable): Issue 74990: a Callable referencing a RefCounted method does not keep the object alive; only CallableCustom can hold a reference. A 2026 contributor noted the lambda workaround leaks instead (issue 102327).
  - Forum 111346 (Godot 4.4.1): a signal connection is not a reference; a RefCounted whose only link is its connected signal is freed and its signals disconnected. One reply suggested signals are weak to avoid cycles.
  - Object docs: connections to lambda functions cannot be made persistent.
  - Self-check: lint RefCounted classes for '.connect(func' lambdas that mention self or members; run the scene repeatedly and fail if exit logs list leaked RefCounted instances.
- **Trade-off:** Named methods are easier to disconnect but need the target object kept alive explicitly.
- **Sources:** [1](https://forum.godotengine.org/t/do-signal-connections-prevent-refcounted-garbage-collection/111346.json) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/classes/class_object.rst)
- **Linked challenges:** `pairs_with` `ch_godot_await_after_free`: Both involve callbacks outliving the objects they reference.; `same_root_cause` `ch_godot_refcounted_lambda_cycle_leak_exit_crash`: Covers issue 126165; this node adds the signal-connection and Callable lifetime rules (D13).
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.7.

### Godot logs 'Lambda capture at index N was freed. Passed null instead' when a delayed lambda runs after its captured node was freed (`fm_godot_lambda_capture_freed_object_error`)
- **Symptom:** After an enemy dies or a scene changes, the console shows an error about a freed lambda capture, and the delayed action does nothing or fails.
- **Fix:** Do not capture nodes that may be freed before a delayed call; capture an instance id and look it up, connect the lambda to the node's own lifetime, or use a Timer owned by the node. Disconnect lambdas tied to objects that are freed.
- **Concrete settings & micro-insights:**
  - Lead from a search excerpt (full thread unavailable): Issue 117840 (Godot 4.6.1): error text 'Lambda capture at index 1 was freed. Passed "null" instead.'; the error is raised because the object is captured at all, even if the lambda checks it.
  - Lead from a search excerpt (full thread unavailable): Issue 79707 (fixed for 4.2 in PR 81605): a lambda connected to a signal in a persistent location, referencing a node that was freed, crashed on emit with 'Can't get method on CallableCustom "(lambda)"' and signal 11.
  - GDScript reference: local variables are captured by value once, when the lambda is created.
  - Self-check: run automated play that frees objects while timers, tweens and signals are pending, and fail on 'Lambda capture at index' errors in the log.
- **Trade-off:** Looking up by instance id adds code but avoids both the error and stale references.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/scripting/gdscript/gdscript_basics.rst)
- **Linked challenges:** `pairs_with` `ch_godot_await_after_free`: Same freed-object timing problem with await.; `pairs_with` `ch_godot_retry_duplicate_signal_connections`: Duplicate lambda connections on retry (D02).
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.65.

### A Godot lambda or callback uses an old value of a counter or flag, or cannot update the outer variable (`fm_godot_lambda_capture_by_value_stale_scalar`)
- **Symptom:** A delayed callback prints an old score or state, or a counter updated inside a lambda never changes outside it.
- **Fix:** Store shared mutable scalars in a member variable, or wrap them in an array or dictionary so content changes are shared; heed CONFUSABLE_CAPTURE_REASSIGNMENT warnings.
- **Concrete settings & micro-insights:**
  - GDScript reference: locals are captured by value once; after 'x = "Hello"' the lambda still prints 42.
  - A lambda cannot reassign an outer local; assigning inside shadows it and raises CONFUSABLE_CAPTURE_REASSIGNMENT, and after the call the outer x is unchanged.
  - Pass-by-reference types (arrays, dictionaries, objects) share content changes until the variable is reassigned; 'a.append(1)' is visible outside, 'a = [2]' is not.
  - Forum 139458 (Godot 4.6.3): practitioners used a one-element array or dictionary, or an inner class, to let lambdas update counters.
  - Self-check: treat CONFUSABLE_CAPTURE_REASSIGNMENT as an error in CI; add a test that changes the outer value after creating the lambda and asserts the callback sees the intended value.
- **Trade-off:** Wrapping scalars in arrays works but loses type clarity.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/scripting/gdscript/gdscript_basics.rst) [2](https://forum.godotengine.org/t/what-is-the-proper-way-to-make-nested-functions-in-gdscript/139458.json)
- **Linked challenges:** `pairs_with` `fm_godot_lambda_capture_freed_object_error`: Capture timing also explains stale values.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.5.

### An interaction prompt stays on screen after the target object is destroyed (Godot freed reference compares equal to null) (`fm_godot_freed_target_compares_as_null_missed_change`)
- **Symptom:** The player interacts with a box and it disappears, but the 'press E' prompt stays until they look at something else.
- **Fix:** Track whether a target was held with a separate flag and test is_instance_valid(), or connect the target's tree_exiting signal to clear it and emit target_lost, disconnecting when the target changes.
- **Concrete settings & micro-insights:**
  - Forum 146924 (Godot 4.7.2): a RayCast3D interaction prompt stayed after the box called queue_free(); the asker found the stored target becomes a freed object that evaluates equal to null, so 'target != new_target' was false.
  - Fix used by the asker: add target_found and check 'target_found and not is_instance_valid(target)'.
  - Final working version connected target.tree_exiting to a handler that emits the lost signal and disconnects in remove_target().
  - A freed node reference is not null, so 'if target:' can still pass; is_instance_valid() is the reliable check.
  - Self-check: automated test aims at an interactable, frees it, waits one physics frame and asserts the prompt is hidden and target_lost fired once.
- **Trade-off:** Signal-based cleanup is precise but must disconnect to avoid stacking connections.
- **Sources:** [1](https://forum.godotengine.org/t/code-not-working-as-expected/146924.json)
- **Linked challenges:** `pairs_with` `ch_godot_await_after_free`: Freed references need is_instance_valid checks.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.7.

### Godot C# handlers keep firing or leak because a lambda subscribed with += cannot be removed with -= (`fm_godot_csharp_lambda_event_cannot_unsubscribe`)
- **Symptom:** After restarting a level, events fire extra times or on objects that no longer exist.
- **Fix:** Store the handler in a named method or a delegate variable, and unsubscribe it in _ExitTree with -=.
- **Concrete settings & micro-insights:**
  - Forum 101189 (Godot 4.3 C#): a lambda connected with += cannot be disconnected with -=; extract a named method or store the function in a variable, and disconnect in _ExitTree().
  - Example given: 'eventHandler += (sender, args) => ...' followed by '-= (sender, args) => ...' does not remove it because the compiler creates a new delegate instance each time.
  - Self-check: restart the level five times and assert each event handler runs once per event; lint C# files for '+= (' lambda subscriptions without a matching stored delegate.
- **Trade-off:** Named methods add boilerplate but make lifetime explicit.
- **Sources:** [1](https://forum.godotengine.org/t/gc-in-c-via-godot-4-3-and-memory-leak-with-using-operator-to-signals/101189.json)
- **Linked challenges:** `pairs_with` `fm_godot_lambda_captures_self_refcounted_leak`: Lambda connection lifetime issues in GDScript.; `same_root_cause` `ch_unity_static_event_stale_listener_next_level`: Stale listener (D02).; `same_root_cause` `fm_unity_domain_reload_off_static_event_duplicates`: Duplicate event handlers (D04).
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.55.

### Unity camera shakes or stutters while following a Rigidbody character even though the frame rate is high (`fm_unity_rigidbody_follow_camera_jitter_interpolation`)
- **Symptom:** The character moves, but the camera and world jitter or judder, worse on 120 Hz or 144 Hz screens.
- **Fix:** Set the followed Rigidbody's Interpolate to Interpolate (or Rigidbody2D equivalent), keep the camera in LateUpdate, and do not move the camera in FixedUpdate.
- **Concrete settings & micro-insights:**
  - Unity manual (6000.7): jitter happens when physics updates are slower than the frame rate, most noticeable when a camera tracks a physics-driven Rigidbody; Interpolate is None by default.
  - Interpolate uses the poses from the previous two physics updates and lags by one physics update; it is more accurate than Extrapolate when velocity varies or other physics affects the body.
  - Extrapolate predicts from current velocity, can visibly overshoot collision bounds and correct next frame, and suits only constant velocity with no other influences.
  - With interpolation or extrapolation enabled the physics system controls the transform; follow any direct non-physics transform change with Physics.SyncTransforms(), otherwise Unity ignores it.
  - Terresquall: even if the frame rate equals the physics rate, frames are not always synchronised, so jitter can remain without interpolation.
  - ToanLB: moving the camera into FixedUpdate limits camera updates to 50 per second, so a 120 Hz display stutters at 50 Hz.
  - Self-check: in an editor test, move the Rigidbody at constant speed for 300 frames, record camera-relative target position per frame, and fail if per-frame displacement varies beyond a small tolerance while interpolation is None; warn at startup if a followed Rigidbody has interpolation None.
- **Trade-off:** Interpolate adds one physics step of visual latency (20 ms at the default step); Extrapolate removes latency but can overshoot.
- **Sources:** [1](https://docs.unity3d.com/Documentation/Components/rigidbody-interpolation.html) [2](https://blog.terresquall.com/2021/12/fix-jittery-camera-movement-in-unity-with-rigidbody-interpolate/) [3](https://toanlb.dev/en/posts/camera-jitter-follow-player-decision-tree/)
- **Linked challenges:** `pairs_with` `ch_interpolation_damping`: General interpolation and damping guidance.; `pairs_with` `ch_godot_camera_rig_interpolation_off`: Godot equivalent camera interpolation issue.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.45.

### Unity camera still jitters after enabling Rigidbody interpolation (`fm_unity_camera_reads_rigidbody_position_not_transform`)
- **Symptom:** Interpolation is on, but the follow camera still shakes.
- **Fix:** Read transform.position and transform.rotation of the followed object, not rigidbody.position or rigidbody.rotation.
- **Concrete settings & micro-insights:**
  - Lead from a search excerpt (full thread unavailable): Unity Discussions 1552099: a custom camera set its position from playerRb.position in LateUpdate and did not follow the interpolated position; Cinemachine tracks the interpolated transform.
  - Terresquall comment thread: the transform's position and rotation are what get interpolated; rigidbody.position and rigidbody.rotation update at the physics timestep.
  - Self-check: lint camera and follow scripts for '.position' reads on a Rigidbody or Rigidbody2D reference; in a play test compare camera target samples with the transform and fail if they match rigidbody.position at render time.
- **Trade-off:** None significant; reading the transform is the intended path.
- **Sources:** [1](https://blog.terresquall.com/2021/12/fix-jittery-camera-movement-in-unity-with-rigidbody-interpolate/)
- **Linked challenges:** `requires` `fm_unity_rigidbody_follow_camera_jitter_interpolation`: Interpolation must be enabled for the transform to be interpolated.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.7.

### Cinemachine camera jitters because its Update Method does not match how the target moves and whether it is interpolated (`fm_unity_cinemachine_update_method_interpolation_mismatch`)
- **Symptom:** A Cinemachine camera following the player jitters or moves in steps, while the player itself looks fine.
- **Fix:** Leave Update Method on SmartUpdate (the default) and move Rigidbodies only from physics callbacks; if the target is interpolated use LateUpdate or SmartUpdate, if not interpolated use FixedUpdate or SmartUpdate.
- **Concrete settings & micro-insights:**
  - CinemachineBrain source (main branch): UpdateMethod defaults to SmartUpdate, described as the recommended setting; BlendUpdateMethod defaults to LateUpdate.
  - Tooltip: use FixedUpdate if all targets are animated during FixedUpdate (for example Rigidbodies), LateUpdate if all targets are animated during the normal Update loop.
  - The FixedUpdate camera update runs from a coroutine after WaitForFixedUpdate, 'to ensure that it happens after all physics updates have taken place', because FixedUpdate can be called multiple times per frame.
  - ManualUpdate logs an error if called from FixedUpdate.
  - Lead from a search excerpt (full thread unavailable): Unity Discussions 1628761 (Cinemachine staff guidance): if the Rigidbody is moved correctly, SmartUpdate always works; interpolated target: LateUpdate or SmartUpdate; non-interpolated target: FixedUpdate or SmartUpdate; moving a Rigidbody in Update is wrong, read input in Update and apply it in FixedUpdate.
  - Self-check: editor script lists CinemachineBrain UpdateMethod and each followed Rigidbody's interpolation and logs mismatches; play test records camera position deltas and fails on alternating zero and double steps.
- **Trade-off:** FixedUpdate camera updates sync with physics but update only at the physics rate.
- **Sources:** [1](https://raw.githubusercontent.com/Unity-Technologies/com.unity.cinemachine/main/com.unity.cinemachine/Runtime/Behaviours/CinemachineBrain.cs)
- **Linked challenges:** `pairs_with` `fm_unity_rigidbody_follow_camera_jitter_interpolation`: Interpolation setting decides the camera update choice.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.6.

### Unity follow camera jitters for a Transform-moved character, or pixel-art cameras shimmer during slow pans (`fm_unity_camera_update_order_and_pixel_snap_jitter`)
- **Symptom:** The camera trails and jitters behind a character moved by script, or pixel edges vibrate when the camera pans slowly.
- **Fix:** Move gameplay objects in Update and follow in LateUpdate; for pixel art use PixelPerfectCamera or snap only the final rendered position while keeping a continuous smoothing state.
- **Concrete settings & micro-insights:**
  - ToanLB: script execution order between different scripts in Update is not deterministic; if the camera runs first it reads the previous frame position.
  - LateUpdate runs after all Update calls in the scene; [DefaultExecutionOrder] orders components within a phase, it does not replace LateUpdate.
  - Pixel snapping formula: round(position * PPU) / PPU; never feed the snapped coordinate back into SmoothDamp state.
  - Vector3.Lerp with speed * deltaTime is frame-rate dependent; use SmoothDamp or t = 1 - exp(-decayRate * deltaTime).
  - Self-check: lint camera follow code that writes transform in Update; run the follow at 30 and 144 fps for one second and assert the same final position within tolerance.
- **Trade-off:** Pixel snapping gives crisp pixels but can make slow motion step.
- **Sources:** [1](https://toanlb.dev/en/posts/camera-jitter-follow-player-decision-tree/)
- **Linked challenges:** `pairs_with` `ch_interpolation_damping`: Frame-rate independent damping.; `pairs_with` `ch_unity_pixel_perfect_camera_jitter`: Pixel Perfect Camera import and scaling checks for shimmering pixel-art cameras.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.55.

### The game runs too fast on 120/144/240 Hz monitors or too slow on weak devices (`fm_frame_rate_dependent_speed_high_refresh`)
- **Symptom:** Players say the game is on fast forward, enemies cannot be dodged, timers run out early, or jumps fall short.
- **Fix:** Multiply per-frame changes by delta time, run physics and gameplay rules on the fixed step, and replace frame counters with time-based timers. Test at 30 fps and uncapped.
- **Concrete settings & micro-insights:**
  - Bugnet guide: at 144 fps per-frame code runs 2.4 times as often as at 60; reproduce by turning VSync off and capping at 30 then 240 with Application.targetFrameRate and QualitySettings.vSyncCount (Unity), Engine.max_fps (Godot), or t.MaxFPS (Unreal).
  - Godot: use the delta argument in _process and keep physics in _physics_process, 60 ticks per second by default; use Timer nodes or create_timer instead of counters.
  - GameMaker Step runs at room speed, not refresh rate, unless game speed is raised or delta_time is mixed with frame counts; alarms and image_speed count steps.
  - ncase/trust issue 127: the game ran fast on non-60 Hz displays, still playable at 144 Hz but problematic around 240 Hz.
  - Self-check: run a scripted scenario twice, once capped at 30 fps and once at 240 fps, and compare distance travelled, timer values and animation progress after the same wall-clock time; fail if they differ beyond tolerance.
- **Trade-off:** Delta-time movement is frame-rate independent but not deterministic across frame rates; fixed steps are deterministic but need interpolation.
- **Sources:** [1](https://bugnet.io/blog/how-to-fix-your-game-running-too-fast-on-high-refresh-rate-monitors)
- **Linked challenges:** `pairs_with` `ch_fixed_timestep_input`: Fixed timestep loop design.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.4.

### Browser game physics runs faster on high-refresh monitors (Matter.js, Phaser Arcade, Babylon Lite Havok) (`fm_web_physics_step_once_per_animation_frame`)
- **Symptom:** Web players on gaming monitors see objects fall and move about twice as fast.
- **Fix:** Drive physics with an accumulator of real elapsed time and a fixed step, independent of animation frame rate, and render with interpolation.
- **Concrete settings & micro-insights:**
  - Matter.js issue 702: Newton's Cradle demo ran twice as fast on a 160 Hz monitor as on 60 Hz; runner.deltaMin and deltaMax clamped frame delta assuming 60 Hz; maintainer suggested Runner.create({ fps: 120 }) as a stopgap and a fixed timestep as the proper fix.
  - Same thread: setVelocity() set velocity per last-frame delta, which differs with refresh rate (issue 637).
  - Lead from a search excerpt (full thread unavailable): Phaser issue 4529 (3.17): Arcade Physics ran faster at higher frame rates; in v3.17.0 Phaser always made at least 1 physics step per game update, so physics ran too fast when the physics rate was smaller than the animation rate.
  - Lead from a search excerpt (full thread unavailable): Babylon Lite issue 332: createHavokWorld() advanced Havok by a fixed 1/60 s once per rendered frame; about twice as fast on 120 Hz, about 2.4 times on 144 Hz, about half speed at 30 FPS.
  - Self-check: run the web build with CPU throttling or a fake requestAnimationFrame at 60 and 144 callbacks per second in a headless browser, simulate a falling body for 2 seconds, and assert positions match.
- **Trade-off:** Accumulator loops need a clamp on long frames to avoid spiral-of-death catch-up.
- **Sources:** [1](https://gitmemories.com/liabru/matter-js/issues/702)
- **Linked challenges:** `pairs_with` `fm_frame_rate_dependent_speed_high_refresh`: General per-frame speed bug.; `pairs_with` `ch_fixed_timestep_input`: Accumulator pattern.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.6.

### Jolt Physics samples run too fast on high-refresh monitors (`fm_jolt_samples_fixed_step_per_vsync_frame`)
- **Symptom:** Physics samples look sped up on a 120 Hz or faster monitor.
- **Fix:** Match the sample Update Frequency to the monitor refresh rate, or drive the simulation with an accumulator; for games, step physics by elapsed time, not per frame.
- **Concrete settings & micro-insights:**
  - JoltPhysics issue 864: the author explained the sample app uses VSync to display frames but a fixed 60 Hz physics step, avoiding interpolation to show exact physics output and avoiding variable delta for determinism.
  - Workaround: Physics Settings / Update Frequency set to the monitor refresh rate.
  - Self-check: when using engine samples as references, check whether the sample loop steps once per frame before copying its timing.
- **Trade-off:** Matching update frequency to refresh ties determinism to the display.
- **Sources:** [1](https://gitmemories.com/jrouwe/JoltPhysics/issues/864)
- **Linked challenges:** `pairs_with` `fm_web_physics_step_once_per_animation_frame`: Same once-per-frame stepping pattern.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.5.

### Unity button or key presses are missed or fire twice, especially at high frame rates (`fm_unity_input_pressed_checked_in_wrong_update_phase`)
- **Symptom:** Jump or shoot sometimes does nothing, or happens twice from one press; it changes with frame rate.
- **Fix:** If Update Mode is Process in FixedUpdate, read WasPressedThisFrame only in FixedUpdate; if it is Dynamic Update, read it only in Update.
- **Concrete settings & micro-insights:**
  - Input System 1.16 manual: with Process in FixedUpdate, using WasPressedThisFrame or WasReleasedThisFrame in Update might miss events or return true across multiple consecutive frames depending on whether the frame rate is slower or faster than the fixed time step.
  - Conversely, with Dynamic Update, reading them in FixedUpdate might miss events or return true on multiple frames.
  - Self-check: automated input test injects one press per trial across 60 trials at 30, 60 and 144 fps and asserts exactly one action per press.
- **Trade-off:** Buffering presses into a per-tick input state avoids phase coupling.
- **Sources:** [1](https://docs.unity3d.com/Packages/com.unity.inputsystem@1.16/manual/timing-missed-duplicate-events.html)
- **Linked challenges:** `pairs_with` `ch_fixed_timestep_input`: Per-tick input state.; `fails_via` `fm_fixed_timestep_input_loss`: Fixed-step input loss failure mode.
- **Evidence prior:** primary code or spec, validity 0.95, novelty 0.6.

### Unity mobile game runs at 30 fps on a 120 Hz phone, or at an unexpected frame rate (`fm_unity_mobile_default_30fps_and_android_refresh_divisor`)
- **Symptom:** The game looks choppy on a high-refresh phone, or runs at 20 fps after asking for 25.
- **Fix:** Set Application.targetFrameRate explicitly to the desired rate (or the display refresh rate from Screen.currentResolution.refreshRateRatio) on mobile, and choose rates that divide the refresh rate.
- **Concrete settings & micro-insights:**
  - Application.targetFrameRate docs: accepts an integer above 0 or -1 (default).
  - Mobile: when vSyncCount = 0 and targetFrameRate = -1, content renders at a fixed 30 fps to conserve battery, independent of the native refresh rate.
  - Desktop: with vSyncCount 0 and targetFrameRate -1, content renders at the native display refresh rate.
  - Android: if the specified rate does not evenly divide the refresh rate, it is rounded down to the nearest divisor; on a 60 Hz Android display, targetFrameRate 25 renders at 20 fps.
  - Self-check: on device or emulator, log Application.targetFrameRate and measured fps after startup; fail if measured fps is about 30 while the design targets 60.
- **Trade-off:** Higher frame rates drain battery and heat phones.
- **Sources:** [1](https://docs.unity3d.com/ScriptReference/Application-targetFrameRate.html)
- **Linked challenges:** `pairs_with` `fm_frame_rate_dependent_speed_high_refresh`: Frame-rate changes expose per-frame logic.
- **Evidence prior:** primary code or spec, validity 0.95, novelty 0.6.

### Godot motion jitters on monitors whose refresh rate is not 60 Hz (`fm_godot_physics_refresh_mismatch_jitter`)
- **Symptom:** On a 144 Hz monitor the character or background judders while the frame rate counter is high.
- **Fix:** Enable physics interpolation, and keep objects that interact visually in the same time source; consider input lag for fixed-frame genres.
- **Concrete settings & micro-insights:**
  - Godot jitter docs: the most typical jitter happens when physics frequency (usually 60 Hz) differs from monitor refresh rate; check whether the monitor differs from 60 Hz.
  - Only some objects jitter when one is processed in the physics step and another in the idle step.
  - Physics interpolation increases input lag for physics-tick behaviour such as player movement; consider this for fixed-framerate games like fighting or rhythm games.
  - Self-check: capture frame positions of a moving physics body at a simulated 144 Hz render rate and fail if displacement alternates between zero and double steps.
- **Trade-off:** Interpolation smooths motion but adds input lag.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/rendering/jitter_stutter.rst)
- **Linked challenges:** `pairs_with` `ch_godot_interpolation_moved_outside_physics`: Interpolation misuse causes its own jitter.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.4.

### Bevy Changed<T> or is_changed() fires every frame even though the value did not change (`fm_bevy_changed_fires_on_mut_deref_without_value_change`)
- **Symptom:** Systems that should run only when health, settings or a transform change run every frame; expensive rebuilds (meshes, UI, colliders) happen constantly and the game slows down.
- **Fix:** Use set_if_neq() (or compare before assigning) when the value may be unchanged, and avoid taking &mut access just to read. Use bypass_change_detection only when the mutation is intentionally invisible.
- **Concrete settings & micro-insights:**
  - Bevy book: change detection is triggered when a component or resource is mutably dereferenced; Mut<T> and ResMut<T> implement DerefMut that marks the item changed. Reading through a mutable query or ResMut does not trigger it, but dereferencing or taking a mutable borrow does.
  - Book: set_if_neq() and similar helpers update the component only if the new value is different, which requires PartialEq.
  - Bevy cheatbook: calling a function that takes &mut T triggers change detection even if the function does not mutate the value.
  - DetectChangesMut docs: bypass_change_detection() mutates without updating the change tick and is risky; set_changed() flags a change manually, which interior mutability needs.
  - Issue 2348: users asked for mutable access without triggering change detection; maintainers warned that untracked mutation is a footgun.
  - Self-check: add a debug system that counts Changed<T> events per frame for components that drive rebuilds, and fail a test if the count stays non-zero across frames while inputs are constant.
- **Trade-off:** set_if_neq needs PartialEq and compares every write; bypassing detection can hide real changes from other systems.
- **Sources:** [1](https://bevy.org/learn/book/control-flow/change-detection/)
- **Linked challenges:** `pairs_with` `ch_bevy_minor_version_breaking_changes`: Bevy APIs change between minor versions; recheck change-detection helpers.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.5.

### A Bevy system reacts to a change one frame late (`fm_bevy_change_detection_one_frame_delay_ordering`)
- **Symptom:** A UI label, sound or effect updates one frame after the value changed, or a reaction is skipped in some schedules.
- **Fix:** Order the detecting system after the changing system with explicit ordering, or accept the delay; systems that run only sometimes still see all changes since their last run.
- **Concrete settings & micro-insights:**
  - Bevy book: change detection applies to each ECS system separately; a system sees whatever changes occurred since the last time it ran, including systems that only run sometimes (states or run conditions), so changes are not missed.
  - Book warning: potential 1-frame delay if the system causing the change runs after the system checking for changes; pay attention to schedule order or use explicit system ordering.
  - Self-check: test that changes a component and asserts the reaction in the same frame; if it fails, log system order in the schedule.
- **Trade-off:** Explicit ordering constrains parallelism between systems.
- **Sources:** [1](https://bevy.org/learn/book/control-flow/change-detection/)
- **Linked challenges:** `pairs_with` `fm_bevy_changed_fires_on_mut_deref_without_value_change`: Other change-detection pitfall.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.5.

### Bevy RemovedComponents in FixedUpdate misses removals done in Update (`fm_bevy_removed_components_missed_in_fixed_update`)
- **Symptom:** Cleanup that depends on a component being removed, such as despawning a collider or freeing a slot, sometimes does not happen.
- **Fix:** Use an OnRemove observer or component hook for removals, or read RemovedComponents in Update.
- **Concrete settings & micro-insights:**
  - Bevy book: RemovedComponents can miss component removals when used in FixedUpdate; OnRemove observers or component hooks are generally better and give access to the component values being removed.
  - Issue 16520 (Bevy 0.14.2): a reproduction printed 6 of 10 removals when reading RemovedComponents in FixedUpdate.
  - Cheatbook: removal data is cleared at the end of every frame.
  - Self-check: test removes components across many frames at a render rate where FixedUpdate sometimes skips, and asserts every removal triggered cleanup exactly once.
- **Trade-off:** Observers run immediately at removal time, which changes ordering relative to systems.
- **Sources:** [1](https://bevy.org/learn/book/control-flow/change-detection/)
- **Linked challenges:** `pairs_with` `fm_bevy_changed_fires_on_mut_deref_without_value_change`: Change-detection family.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.6.

### Bevy change detection stops seeing very old changes in long-running games or servers (`fm_bevy_change_ticks_expire_on_long_running_apps`)
- **Symptom:** After many hours of continuous running, a system that rarely runs, or a component that has not changed for a long time, behaves as if nothing changed, or old state is treated inconsistently.
- **Fix:** Do not rely on change detection for state that can stay unchanged for hours; store explicit dirty flags or versions for long-lived data, and restart or design long-running servers with this limit in mind.
- **Concrete settings & micro-insights:**
  - bevy_ecs source (docs.rs latest): CHECK_TICK_THRESHOLD = 518_400_000, commented as 1000 ticks per frame * 144 frames per second * 3600 seconds per hour.
  - MAX_CHANGE_AGE = u32::MAX - (2 * CHECK_TICK_THRESHOLD - 1) = 3,258,167,296; the docs say change detection will not work for any ticks older than this.
  - At the budgeted 518,400,000 ticks per hour, MAX_CHANGE_AGE is reached after about 6.3 hours of continuous running; games with fewer ticks per frame reach it later.
  - Tick docs: ticks are periodically scanned and clamped so they never get older than the maximum, and the clamp keeps results deterministic.
  - Issue 6327 proposed u64 ticks; a comment estimated a game with 2,000 systems at 60 ticks per second would exceed the maximum change age after about 7 hours.
  - Self-check: for server builds, add a soak test that advances simulated ticks past MAX_CHANGE_AGE (or inspects world change tick) and asserts long-idle dirty state is still handled by explicit flags.
- **Trade-off:** Explicit dirty flags cost memory and bookkeeping but do not expire.
- **Sources:** [1](https://docs.rs/crate/bevy_ecs/latest/source/src/change_detection/tick.rs)
- **Linked challenges:** `pairs_with` `fm_bevy_changed_fires_on_mut_deref_without_value_change`: Change-detection family.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.7.

### Web game save fails with TransactionInactiveError after awaiting something inside an IndexedDB transaction (`fm_indexeddb_transaction_inactive_after_await`)
- **Symptom:** Saving works in testing but sometimes the progress is not saved, and the console shows TransactionInactiveError.
- **Fix:** Prepare all data before opening the transaction, and inside it await only IndexedDB requests. Do not await fetch, timers or other promises between the first and last request.
- **Concrete settings & micro-insights:**
  - MDN IDBTransaction: a transaction is active in the task that created it and in microtasks of its request success or error handlers, and inactive otherwise; it auto-commits when no outstanding requests remain.
  - MDN Using IndexedDB: if you create a transaction and return to the event loop without using it, it becomes inactive.
  - idb library README (ISC): do not await other things between the start and end of a transaction; awaiting a fetch closes the transaction so the later put fails, while awaiting IndexedDB requests themselves is fine.
  - MDN: an unhandled request error aborts and rolls back the transaction unless the error is stopped from propagating.
  - Self-check: lint save code for await of non-IDB promises between indexedDB transaction creation and completion; run a save test that injects a slow fetch and asserts the saved record is present after reload.
- **Trade-off:** Preparing data first can mean reading more into memory before writing.
- **Sources:** [1](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API/Using_IndexedDB) [2](https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction) [3](https://raw.githubusercontent.com/jakearchibald/idb/main/README.md)
- **Linked challenges:** `pairs_with` `ch_web_save_on_hidden_not_unload`: Web save timing.; `pairs_with` `ch_atomic_save_write_recovery`: Atomic save recovery.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.6.

### Web game loses progress in private browsing or when storage is full (`fm_indexeddb_private_mode_or_quota_write_failure`)
- **Symptom:** In a private window, or on a nearly full device, the player finishes a level and the progress is gone after reload, sometimes with no error shown.
- **Fix:** Keep game state in memory as well, handle open and write errors, show a warning when saving fails, and offer export. Request persistent storage where supported.
- **Concrete settings & micro-insights:**
  - web.dev IndexedDB best practices: some browsers do not allow writing to IndexedDB in private browsing, and a full disk can block writes; keep state in memory so the game still works.
  - MDN Using IndexedDB: in private or incognito mode, IndexedDB data lasts in memory until the session closes.
  - Self-check: run the web build in a private window and with storage blocked or quota exceeded in a headless browser, play, reload, and assert either the save restored or a visible save-failure warning appeared.
- **Trade-off:** Warnings add UI, but silent save loss is worse.
- **Sources:** [1](https://web.dev/articles/indexeddb-best-practices-app-state) [2](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API/Using_IndexedDB)
- **Linked challenges:** `pairs_with` `ch_save_storage_location_traps`: Browser storage eviction and location traps.; `pairs_with` `ch_browser_save_safari_seven_day_eviction`: Browser storage eviction (D02).
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.5.

### Web game freezes or crashes the tab when saving a large state (`fm_indexeddb_large_single_record_main_thread_freeze`)
- **Symptom:** The game hitches or the tab crashes when it autosaves, worse as the save grows.
- **Fix:** Split state into smaller records and write only what changed.
- **Concrete settings & micro-insights:**
  - web.dev IndexedDB best practices: do not store the entire state tree as a single record; structured clone happens on the main thread and large writes can freeze or crash the tab; split records and write only changes.
  - Self-check: measure main-thread time of each save with the Performance API in an automated run with a large save, and fail if a save blocks longer than a frame budget.
- **Trade-off:** Split records need a schema and versioning.
- **Sources:** [1](https://web.dev/articles/indexeddb-best-practices-app-state)
- **Linked challenges:** `pairs_with` `ch_save_schema_versioning`: Split records need schema versions.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.55.

### Web game hangs on loading after an update when another tab has the old version open (`fm_indexeddb_upgrade_blocked_by_other_tab`)
- **Symptom:** After an update, the game stays on the loading screen in a new tab while an older tab is open.
- **Fix:** Handle db.onversionchange by closing the connection, and handle the blocked event by telling the player to close other tabs.
- **Concrete settings & micro-insights:**
  - MDN Using IndexedDB: during a version upgrade, onblocked fires until other tabs close their connections; handle db.onversionchange by closing the database.
  - Self-check: automated test opens the game in two pages, bumps the database version in the second, and asserts the first closes its connection and the second opens within a timeout.
- **Trade-off:** Closing the connection mid-game requires reopening before the next save.
- **Sources:** [1](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API/Using_IndexedDB)
- **Linked challenges:** `pairs_with` `ch_save_schema_versioning`: Schema upgrades.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.6.

### Safari on iOS breaks IndexedDB after the game is sent to the background during a save (`fm_safari_indexeddb_background_internal_error`)
- **Symptom:** On an iPhone, the player switches apps during play and afterwards progress stops saving until the page is reloaded.
- **Fix:** Save on visibilitychange to hidden as early as possible, detect IndexedDB errors and reopen or reload the database connection, and keep an in-memory copy to rewrite after recovery.
- **Concrete settings & micro-insights:**
  - WebKit bug 197050 (reported on iOS 12): after the error, later transactions reported the database was closing and reopening hung.
  - The bug notes visibilitychange may arrive only after returning to the foreground, which can be too late for a save.
  - Workaround reported: reload the page or reopen the database.
  - Self-check: on iOS Safari, background the page during repeated saves, return, and assert a later save succeeds or the game recovers by reopening.
- **Trade-off:** Reloading recovers storage but loses unsaved in-memory state unless it is kept.
- **Sources:** [1](https://bugs.webkit.org/show_bug.cgi?id=197050)
- **Linked challenges:** `pairs_with` `ch_web_save_on_hidden_not_unload`: Save when hidden.; `pairs_with` `ch_mobile_suspend_save_lifecycle`: Mobile suspend save.; `pairs_with` `ch_browser_save_safari_seven_day_eviction`: Safari storage behaviour (D02).
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.65.

### Firefox reports an IndexedDB save complete before it is flushed to disk (`fm_firefox_indexeddb_relaxed_durability`)
- **Symptom:** The game said it saved, but after a crash the latest progress is missing.
- **Fix:** For critical saves, request strict durability where supported, and keep redundant saves so the previous good save survives.
- **Concrete settings & micro-insights:**
  - MDN Using IndexedDB: Firefox 40 and later relaxed durability, so complete can fire before data is flushed to disk; readwriteflush is an experimental durability option.
  - Self-check: kill the browser process immediately after the complete event in an automated test and assert the save or the previous save loads.
- **Trade-off:** Strict durability is slower.
- **Sources:** [1](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API/Using_IndexedDB)
- **Linked challenges:** `pairs_with` `ch_atomic_save_write_recovery`: Keep previous good save.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### Android game save is missing or stale after reinstall or moving to a new phone (`fm_android_backup_rules_differ_by_target_sdk`)
- **Symptom:** After reinstalling or switching phones, the player starts from zero, or old progress overwrites new progress.
- **Fix:** Store saves in getFilesDir or databases, never in cache or noBackupFilesDir. Provide both dataExtractionRules (cloud-backup and device-transfer sections) and fullBackupContent, and exclude files that must not be restored.
- **Concrete settings & micro-insights:**
  - Android Auto Backup docs: backs up shared preferences, files from getFilesDir and getDir, databases, and getExternalFilesDir; excludes cache, code cache and noBackupFilesDir.
  - Cloud backup limit is 25 MB per app; above it onQuotaExceeded() is called and data is not backed up to the cloud.
  - Backup runs when backup is enabled, at least 24 hours have passed since the last backup, the device is idle, and it is on Wi-Fi unless the user opted into mobile-data backups.
  - allowBackup defaults to true.
  - For apps targeting Android 12 (API 31) or higher, on some manufacturers allowBackup=false disables cloud backup and restore but does not disable device-to-device transfers.
  - Android 12 and higher with target 31 and higher use android:dataExtractionRules with cloud-backup, device-transfer and cross-platform-transfer sections; fullBackupContent rules must also be specified for Android 11 and lower.
  - If a section is missing, that transfer mode is fully enabled except for no-backup and cache directories.
  - Self-check: parse AndroidManifest.xml and backup XML files; fail if saves live under cache or noBackupFilesDir, if targetSdk >= 31 lacks dataExtractionRules, or if fullBackupContent is missing. Then run the bmgr backup and restore test.
- **Trade-off:** Including saves in backup restores progress but can restore stale state if saves are not versioned.
- **Sources:** [1](https://developer.android.com/identity/data/autobackup)
- **Linked challenges:** `pairs_with` `ch_save_storage_location_traps`: Save location traps.; `pairs_with` `ch_mobile_suspend_save_lifecycle`: Mobile save lifecycle.; `pairs_with` `ch_engine_target_sdk_mismatch_google_play`: Raising the target SDK changes which Android backup rules apply.
- **Evidence prior:** primary code or spec, validity 0.95, novelty 0.6.

### Android backup and restore of game saves is never tested before release (`fm_android_backup_restore_untested`)
- **Symptom:** Players report lost progress after reinstalling, which the developer cannot reproduce by normal play.
- **Fix:** Use the bmgr test procedure: enable backup, force a backup, uninstall and reinstall, restore, and check the save.
- **Concrete settings & micro-insights:**
  - Android test backup docs: the test requires Android 6.0 (API level 23) or higher; adb shell bmgr enable true enables backup.
  - The documented script backs up, pulls the APK, uninstalls, reinstalls, and restores through the transport.
  - Self-check: CI job on an emulator plays to a checkpoint, runs the bmgr backup/uninstall/reinstall/restore sequence, relaunches and asserts the checkpoint is loaded.
- **Trade-off:** Emulator tests do not cover every manufacturer backup behaviour.
- **Sources:** [1](https://developer.android.com/identity/data/testingbackup)
- **Linked challenges:** `verifies` `fm_android_backup_rules_differ_by_target_sdk`: Tests the backup rules.; `pairs_with` `ch_save_migration_fixture_testing`: Save fixture testing.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.6.

### iOS game save disappears after restoring from iCloud or iTunes backup, or the system purges it (`fm_ios_save_in_caches_or_excluded_from_backup`)
- **Symptom:** After restoring a phone, the player's progress is gone, or progress vanishes after the device frees space.
- **Fix:** Put saves in Documents or Library/Application Support, keep caches and downloads out of backups, and if a file must be excluded set isExcludedFromBackup after it exists and again after every save.
- **Concrete settings & micro-insights:**
  - Marco Eidinger, summarising Apple guidance: Documents and Library/Application Support are backed up; Library/Caches and tmp are not.
  - Golden rule: any file that can be re-created or downloaded should be excluded from the backup.
  - isExcludedFromBackup exists only to guide the system; it is not a guarantee that items never appear in a backup or on a restored device.
  - Some operations commonly made to user documents reset the property to false, so it should not be used on user documents, and an excluded file's resource values should be set each time it is saved.
  - The API works only on existing files; calling it before the file exists throws an error.
  - Self-check: inspect save paths in code for Caches or tmp; on a device, back up, delete and restore the app, and assert the save loads.
- **Trade-off:** Backing up saves restores progress but large saves count against backup size.
- **Sources:** [1](https://blog.eidinger.info/prevent-your-apps-files-from-being-included-in-icloud-backup)
- **Linked challenges:** `pairs_with` `ch_save_storage_location_traps`: Save location traps.; `pairs_with` `ch_mobile_suspend_save_lifecycle`: Mobile save lifecycle.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.55.

### Roblox project depends on Knit, which is archived and no longer maintained (`fm_roblox_knit_archived_framework_dependency`)
- **Symptom:** Generated Roblox code uses Knit APIs that no longer receive fixes, or type checking and autocomplete fail across services.
- **Fix:** Use simple ModuleScript services and controllers loaded by one server Script and one client LocalScript, with explicit RemoteEvents; if networking helpers are needed, wrap remotes and validate types at runtime.
- **Concrete settings & micro-insights:**
  - Knit ARCHIVAL.md: the repository is archived and Knit is no longer maintained.
  - Knit README: Knit cannot fully benefit from Luau types and intellisense; the service-like architecture role can be done with ModuleScripts, and the networking bridge role wraps RemoteEvents, UnreliableRemoteEvents and RemoteFunctions, where network data needs runtime type checks.
  - Knit license file is MIT-style (Copyright 2024 Stephen Leitnick).
  - Self-check: scan the project for require paths or package names referencing Knit and flag them for migration; check that services are ModuleScripts required from a single entry script.
- **Trade-off:** Plain modules need the developer to define init order and networking conventions.
- **Sources:** [1](https://raw.githubusercontent.com/Sleitnick/Knit/master/README.md) [2](https://raw.githubusercontent.com/Sleitnick/Knit/main/ARCHIVAL.md)
- **Linked challenges:** `pairs_with` `ch_roblox_client_server_module_copies`: Module state is per context.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.6.

### Roblox game sometimes starts with missing systems because separate Scripts run in an undefined order (`fm_roblox_multi_script_startup_race`)
- **Symptom:** Sometimes the game loads fine, sometimes a feature is missing or errors at start, and retrying changes the result.
- **Fix:** Use one server Script and one client LocalScript as entry points; require modules, run their Init in a declared order, then Start. Avoid relying on script execution order.
- **Concrete settings & micro-insights:**
  - Knit docs execution model: one server Script and one client LocalScript start the framework; Knit.Start() returns a Promise; errors in KnitInit become rejected promises; services cannot be created after Start.
  - DevForum discussions describe single-script architecture as one script requiring modules, with the benefit of a clear execution order, while multiple scripts can race. Those threads were read only as search excerpts, so no figures are taken from them.
  - Community loaders such as Registry and Game Initializer advertise control over initialization order and dependency management.
  - Self-check: start the place many times in automated tests and assert all services report initialised; lint for cross-script dependencies through shared globals or _G.
- **Trade-off:** A single entry point centralises startup but makes that script a bottleneck to review.
- **Sources:** [1](https://raw.githubusercontent.com/Sleitnick/Knit/master/README.md)
- **Linked challenges:** `pairs_with` `fm_roblox_knit_archived_framework_dependency`: ModuleScript service pattern.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.76, novelty 0.55.

### Roblox errors with 'Requested module was required recursively' at startup (`fm_roblox_circular_module_require`)
- **Symptom:** The game fails to start with a recursive require error, sometimes only after adding a new feature.
- **Fix:** Break the cycle: move shared code into a third module, pass dependencies in Init, or require the other module lazily inside a function after loading.
- **Concrete settings & micro-insights:**
  - Roblox creator docs on modules: circular requires error with 'Requested module was required recursively'.
  - Self-check: build a require graph by scanning require() calls in ModuleScripts and fail on cycles; run the place and fail on the recursive require error.
- **Trade-off:** Lazy requires hide dependencies and can move errors to runtime.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/module.md)
- **Linked challenges:** `pairs_with` `fm_roblox_multi_script_startup_race`: Startup architecture.; `same_root_cause` `ch_luau_circular_require_boot_failure`: Same recursive require error; the existing node adds the boot-integrity gate.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.45.

### Roblox module state set on the server is not seen on the client, or vice versa (`fm_roblox_module_state_not_shared_across_sides`)
- **Symptom:** A value stored in a shared module on the server is nil or default on the client.
- **Fix:** Treat module state as per side; replicate through RemoteEvents, attributes or replicated instances.
- **Concrete settings & micro-insights:**
  - Roblox creator docs on modules: require runs once and returns the same reference on the same side; requiring from both client and server returns a unique reference per side.
  - Self-check: lint ReplicatedStorage modules that store mutable state written by server scripts and read by client scripts without replication.
- **Trade-off:** Replication adds latency and validation work.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/module.md)
- **Linked challenges:** `pairs_with` `ch_roblox_client_server_module_copies`: Per-context module copies.; `pairs_with` `ch_roblox_shared_module_server_branch`: Shared modules expose server branches.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.4.

### Wave 6 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Godot exit leaks: stop audio and let frames pass before quit(); with GDExtension audio, also detach extension-owned bus effects a frame or two before quit(). In one 4.7.1 report, stop plus stream = null plus free still leaked in 3 of 5 runs, while waiting until the playback WeakRef cleared gave 0 of 5.
- Sample Godot orphan counts in _ready, not in tree_entered, tree_exiting or tree_exited, because scene changes temporarily leave nodes outside the tree.
- GDScript lambdas capture locals by value once; signal connections do not keep RefCounted objects alive; a lambda capturing self connected to its own signal leaks.
- Unity: interpolate followed Rigidbodies, follow in LateUpdate, read the Transform rather than Rigidbody.position, and keep Cinemachine on SmartUpdate unless there is a reason not to.
- High refresh: never advance gameplay or physics once per rendered frame; test at 30 and 240 fps.
- Unity Input System: read WasPressedThisFrame in the same update phase that processes input.
- Unity mobile renders at 30 fps by default when vSyncCount is 0 and targetFrameRate is -1.
- Bevy Changed<T> triggers on mutable dereference; use set_if_neq. Changes older than MAX_CHANGE_AGE (3,258,167,296 ticks) are not detected.
- IndexedDB: do not await non-IndexedDB promises inside a transaction.
- Android backup: provide dataExtractionRules and fullBackupContent; keep saves out of cache and noBackupFilesDir; cloud backup limit is 25 MB per app.
- iOS: saves belong in Documents or Library/Application Support, not Caches or tmp.
- Roblox: Knit is archived; use ModuleScript services from one entry script per side.

## Subdomain Synopses & Meta-Thoughts

Category-level synthesis written by the subdomain leads and domain stewards over the Wave 4 worker findings. Each synopsis explains the recurring mechanism behind a group of challenges; each meta-thought records the design principle or process lesson that follows. Hypotheses are labelled and remain untested until a playtest or field report confirms them.

### D05.1 Modular Server/Client Architecture & Project Layout

**Nodes:** `ch_roblox_replicated_script_decompile`, `ch_roblox_shared_module_server_branch`, `ch_roblox_runcontext_client_double_run`, `ch_roblox_client_server_module_copies`

The Roblox boundary is a replication boundary, not a visibility setting. Roblox's access-control docs say any LocalScript, Client-RunContext Script or ModuleScript can be decompiled once it reaches a client, even if disabled, never required or never run; only server-only scripts in ServerStorage or ServerScriptService stay unreadable. The docs' own example shows a shared module that branches on IsServer() decompiling with its server branch and hardcoded password intact. DevForum threads add the runtime side: a ModuleScript runs once per Lua environment, and client and server are separate Lua contexts, so the same required module yields different tables on each side, and data crossing a remote is serialized and copied. Layout mistakes compound this: the script-locations docs say a Client-RunContext Script in StarterPlayerScripts or StarterCharacterScripts runs both the original and the copy, and a Server-RunContext Script in ReplicatedStorage is replicated to clients. The documented layout is one Client-RunContext Script in ReplicatedStorage, one Server-RunContext Script in ServerScriptService, shared modules in ReplicatedStorage, and module start() functions so every module loads before any starts.

**Meta-thought:** Treat 'is this instance replicated?' as the first review question for any Roblox code or data, and treat separate module copies as a feature: they make the authority boundary explicit. Confidentiality and authority are different problems. Separate copies stop clients from changing server state, but they do nothing to hide code. So the fix for leaks is placement (server-only containers), while the fix for cheating is server validation. Unreleased content follows the same rule: the docs say a separate private universe is the only reliable way to keep it confidential.

### D05.2 Isolated Boot, Lifecycle & Scene Transitions (Roblox boot, Godot scene changes and awaits)

**Nodes:** `ch_roblox_waitforchild_no_timeout`, `ch_roblox_boot_replication_order`, `ch_roblox_starter_script_respawn_lifecycle`, `ch_godot_change_scene_immediate_removal`, `ch_godot_change_scene_physics_callback`, `ch_godot_signal_missed_after_scene_change`, `ch_godot_await_after_free`, `ch_godot_await_signal_reemit_errors`, `ch_godot_double_death_before_free`

Boot and transition bugs are ordering bugs. On Roblox, the replication-order docs lay out a sequence: ReplicatedFirst contents load and its client scripts run first, and they can rely only on ReplicatedFirst objects; then Loaded fires; then PlayerScripts and client scripts in ReplicatedStorage run; then the character spawns and StarterCharacterScripts run. LocalScripts outside ReplicatedFirst do not run until the game has loaded. WaitForChild without a timeout prints the infinite-yield warning after 5 seconds and can wait forever; with a timeout it returns nil. Hangs also come from typos, objects that exist only on the other side, streaming, or an earlier error that stopped the creator. StarterCharacterScripts restart on every respawn, while StarterPlayerScripts are cloned once. In Godot 4.2 and later, change_scene_to_* removes the current scene immediately, so get_tree() and current_scene are null until the new scene is added at the end of the frame. Calling it from body_entered or area_entered produces physics-callback errors unless it is deferred. Signals emitted around the change can arrive before the new scene connects in _ready. Await adds lifetime risk: a coroutine that awaits a SceneTree timer or another longer-lived signal can resume after its owner is freed, and a freed reference is not null, so only is_instance_valid() catches it. A separate Godot 4.2 bug logs similar 'script is gone' errors when an awaited signal is re-emitted during resume, because ONE_SHOT connections disconnect after the callback.

**Meta-thought:** The common fix is to make lifetime and order explicit. Put each wait behind a timeout or a known lifecycle event (Loaded, scene_changed, _ready of the new scene). Make destructive operations (scene change, death, free) the last thing a callback does, deferred when physics is involved. Treat every await as a point where the world may have changed, and prefer waits whose lifetime is tied to the caller, such as Timer nodes in the same scene. Similar error text can have different causes: 'after await, but script is gone' can mean a freed owner or the re-emit bug, so check which object disappeared before changing code.

### D05.2 App lifecycle on mobile and in the browser (suspend, context loss, hidden tabs)

**Nodes:** `ch_mobile_suspend_save_lifecycle`, `ch_godot_android_back_quit_notification`, `ch_unity_onapplicationpause_initial_call`, `ch_android_gl_context_loss_resume`, `ch_web_hidden_tab_raf_and_timers`, `ch_web_delta_spike_on_tab_return`, `ch_web_save_on_hidden_not_unload`, `ch_webgl_context_lost_restore`, `ch_web_audio_interrupted_resume`

Across mobile and web, the reliable moment to save is when the app or page stops being visible, not when it quits. Godot docs say mobile has no close-request equivalent and the app can be killed while suspended; save on NOTIFICATION_APPLICATION_PAUSED, and on iOS finish within about 5 seconds. Android Back exits by default (Quit On Go Back) and fires NOTIFICATION_WM_GO_BACK_REQUEST. Unity says not to rely on OnApplicationQuit on mobile and to save on focus loss; OnApplicationPause is also delivered once with false during initialization. Android's GLSurfaceView releases the EGL context on pause by default (setPreserveEGLContextOnPause defaults to false), so GL resources must be recreated when the surface is created again. In browsers, requestAnimationFrame pauses in hidden tabs; background timers run at most once per second, and Chrome 88 intensive throttling drops chained timers to once per minute after more than 5 minutes hidden, a chain count of 5 or more, at least 30 seconds of silence and no WebRTC. Returning to a tab produces a large delta unless the clock is reset on visibilitychange, as three.js Timer does. Chrome calls hidden the last reliable time to save, because unload often does not fire on mobile. Mobile Safari backgrounding has produced WebGL context loss, which needs preventDefault on loss and resource rebuild on restore.

**Meta-thought:** Model lifecycle as explicit states (visible/running, hidden/paused, suspended, context lost, restored) and decide for each one what pauses, what saves and what must be rebuilt. Wall-clock time keeps moving while frames stop, so any loop that resumes must clamp or reset its delta. GPU resources are caches of CPU-side intent: anything created only on the GPU, such as render targets, needs a regeneration path. Audio is its own lifecycle: Web Audio distinguishes suspended (paused by the app) from interrupted (paused by the system).

### D05.3 Static QA, Typing & Code Gardening (Luau strict, AI code review)

**Nodes:** `ch_luau_strict_waitforchild_cast`, `ch_luau_findfirstchild_non_optional`, `ch_luau_strict_gradual_migration`, `ch_luau_new_solver_strict_optin`, `ch_ai_godot_version_drift_review`, `ch_ai_unity_obsolete_api_review`, `ch_ai_roblox_legacy_api_review`

Strict Luau friction clusters around Instance lookups. WaitForChild returns plain Instance, so assigning it to a TextLabel variable warns under --!strict even though the code runs; the fix is a cast, not removing strict mode. FindFirstChild is typed as non-optional on purpose: Roblox staff said this balances false positives, and downcasting to an optional subclass needed a cast through any. Migration works best file by file, with nonstrict as the default and strict on new or cleaned modules. The Luau RFC on the new non-strict mode notes that strict and non-strict used different inference engines, so changing a module's mode could cause errors in its users. Practitioner notes say the new solver became default for nonstrict and nocheck at general release on 2025-11-20, while places with --!strict scripts stay on the old solver until Workspace.UseNewLuauTypeSolver is set. AI-generated game code fails mostly by version drift: Godot 3 names and signatures in Godot 4, Unity APIs obsoleted in Unity 6 (and again in 6.4 for the Find family), and Roblox legacy scheduler globals spawn/delay/wait. Some of these lint and run, such as physics movement in _process, so review needs engine-version checks and runtime tests, and deterministic guards such as gd_guard.py can block known old patterns.

**Meta-thought:** Separate checker limitations from real defects. A strict warning on a WaitForChild result is a typing gap with a known cast; a FindFirstChild result that may be nil is a real runtime risk the checker deliberately does not flag. For AI code, the recurring failure is confident use of an older engine version, so the cheapest defense is a version-pinned API reference plus small regex guards for known legacy forms, followed by actually running the game. Guards catch drift, not logic errors.

### D05.4 Timestep, Interpolation & Frame-Rate Independence (Godot physics interpolation)

**Nodes:** `ch_godot_interpolation_moved_outside_physics`, `ch_godot_interpolation_reset_order`, `ch_godot_camera_rig_interpolation_off`, `ch_godot_interpolation_2d_3d_differences`

Godot physics interpolation assumes interpolated transforms change only on physics ticks. The docs warn that setting an interpolated transform outside the tick gives jitter that may not show on the developer's machine but will for some players, and that tweens, animations, navigation and parent movement count too. Teleports and spawns need reset_physics_interpolation() after setting the transform; a moving start such as a bullet then sets the transform expected after the first tick, or it stands still for a tick. Cameras are the main exception: mouse-driven rigs rotate every rendered frame, so forum fixes keep the body interpolated but turn interpolation off on the YawPivot or camera rig and follow the interpolated transform. Before Godot 4.5, parents did not propagate interpolated transforms to children, which is why older advice used top_level cameras. 2D and 3D differ: only CPUParticles2D are interpolated in 2D, get_global_transform_interpolated() is 3D only, and 3D interpolation does not affect bodies created through low-level servers.

**Meta-thought:** Interpolation is a per-node contract layered on a project switch. Enabling it changes what transform reads mean for cameras, HUD markers and anything that reads one node in _process and writes another. Test at a low tick rate such as 10 and on a high-refresh display, because 60 Hz can hide alternating offsets. Keep the existing interpolation node for the basics and use these nodes for timing, reset order, camera opt-out and 2D/3D backend differences.

### D05.7 Memory and handle leaks: Godot exit leaks, orphan nodes, RID leaks, threads, lambda and signal lifetimes

**Nodes:** `fm_godot_audio_playback_leak_on_quit`, `fm_godot_orphan_count_transient_during_scene_change`, `fm_godot_orphan_reference_overwritten_before_free`, `fm_godot_rid_leak_unfreed_server_objects_and_parked_nodes`, `fm_godot_thread_destroyed_without_wait_to_finish`, `fm_godot_static_variables_keep_resources_loaded`, `fm_godot_lambda_captures_self_refcounted_leak`, `fm_godot_lambda_capture_freed_object_error`, `fm_godot_lambda_capture_by_value_stale_scalar`, `fm_godot_freed_target_compares_as_null_missed_change`, `fm_godot_csharp_lambda_event_cannot_unsubscribe`

Godot exit leak messages mix real leaks with timing artifacts. Audio playbacks are released by the audio server on a later mix step, so quitting while a sound plays prints 'Resources still in use at exit'; when the playback belongs to a GDExtension, the late release can crash on exit because extensions are deinitialised first. The proven workaround is to stop players, detach extension-owned bus effects, and let frames pass until the playback WeakRef clears before quit(). Orphan prints taken inside tree_entered, tree_exiting or tree_exited during a scene change list temporary nodes, so orphan counts should be sampled in _ready. Unnamed orphans often come from a variable that was overwritten before the node was freed. RID leaks come from server objects never freed with free_rid, nodes or meshes created but never added to the tree, parked physics nodes, duplicate same-name nodes hidden in a scene text file, or an exception during exit cleanup. Threads must be cancelled and joined with wait_to_finish(). For lambdas, a lambda capturing self and connected to its own RefCounted signal forms a cycle, while a Callable to a method does not keep a RefCounted alive; lambdas capture locals by value once; a freed capture raises 'Lambda capture at index N was freed'; and a freed node reference compares equal to null, so change checks miss the loss.

**Meta-thought:** Exit diagnostics are noisy, so the bot should classify each exit message by cause before changing code: audio-server timing, transient scene-swap orphans, real orphaned nodes, unfreed server RIDs, or unjoined threads. Repeated command-line runs with --verbose, counted over at least ten quits, turn intermittent leak reports into a pass/fail check. D13 already covers orphans that never entered the tree and the RefCounted lambda cycle exit crash, so this stream adds the causes and diagnostics around them rather than repeating them.

### D05.4 Frame timing: Unity camera jitter and high refresh rate bugs

**Nodes:** `fm_unity_rigidbody_follow_camera_jitter_interpolation`, `fm_unity_camera_reads_rigidbody_position_not_transform`, `fm_unity_cinemachine_update_method_interpolation_mismatch`, `fm_unity_camera_update_order_and_pixel_snap_jitter`, `fm_frame_rate_dependent_speed_high_refresh`, `fm_web_physics_step_once_per_animation_frame`, `fm_jolt_samples_fixed_step_per_vsync_frame`, `fm_unity_input_pressed_checked_in_wrong_update_phase`, `fm_unity_mobile_default_30fps_and_android_refresh_divisor`, `fm_godot_physics_refresh_mismatch_jitter`

Unity camera jitter while following a Rigidbody comes from physics stepping at the fixed rate (0.02 s, 50 Hz by default) while frames render faster. Enable Rigidbody interpolation, keep the camera in LateUpdate, and read the Transform, because Rigidbody.position is not interpolated. CinemachineBrain defaults to SmartUpdate; an interpolated target suits LateUpdate or SmartUpdate, a non-interpolated target suits FixedUpdate or SmartUpdate. Script-moved characters jitter when the camera updates before movement in Update, and pixel snapping must not feed back into smoothing. High refresh bugs come from advancing logic, physics or timers once per rendered frame: Matter.js clamped deltas assuming 60 Hz, Phaser Arcade stepped at least once per update, Babylon Lite Havok advanced 1/60 per frame, and Jolt samples stepped 60 Hz once per VSync frame. Unity Input System press checks must be read in the update phase that processes input, and Unity mobile defaults to 30 fps when vSyncCount is 0 and targetFrameRate is -1.

**Meta-thought:** Most 'it runs too fast' and 'it jitters' reports are one of two timing mismatches: per-frame work tied to refresh rate, or render frames sampling physics poses. The bot can catch both without a player: run the same scripted scenario at 30 and 240 fps and compare outcomes, and record per-frame displacement of followed targets to detect alternating zero and double steps.

### D05.5 Bevy change detection pitfalls

**Nodes:** `fm_bevy_changed_fires_on_mut_deref_without_value_change`, `fm_bevy_change_detection_one_frame_delay_ordering`, `fm_bevy_removed_components_missed_in_fixed_update`, `fm_bevy_change_ticks_expire_on_long_running_apps`

Bevy marks a component changed when it is mutably dereferenced, not when its value differs, so writing the same value or passing &mut T to a function triggers Changed<T>; set_if_neq avoids false changes. Detection is per system and sees changes since that system last ran, so a detector that runs before the writer reacts one frame late. RemovedComponents in FixedUpdate can miss removals because removal data is cleared at the end of each frame; OnRemove observers are safer. Change ticks are u32 and are clamped; changes older than MAX_CHANGE_AGE (3,258,167,296 ticks) are no longer detected, about 6.3 hours at the source comment's budget of 518,400,000 ticks per hour.

**Meta-thought:** Change detection is a performance hint with lifetime and ordering rules, not a reliable record of state changes. Generated Bevy code should use explicit state for logic that must not miss or double-fire, and use Changed only as an optimisation guarded by tests.

### D05.6 Save reliability: IndexedDB on the web and mobile backup on app update or reinstall

**Nodes:** `fm_indexeddb_transaction_inactive_after_await`, `fm_indexeddb_private_mode_or_quota_write_failure`, `fm_indexeddb_large_single_record_main_thread_freeze`, `fm_indexeddb_upgrade_blocked_by_other_tab`, `fm_safari_indexeddb_background_internal_error`, `fm_firefox_indexeddb_relaxed_durability`, `fm_android_backup_rules_differ_by_target_sdk`, `fm_android_backup_restore_untested`, `fm_ios_save_in_caches_or_excluded_from_backup`

IndexedDB transactions auto-commit when control returns to the event loop with no outstanding requests, so awaiting fetch or timers inside a transaction makes later writes fail with TransactionInactiveError. Private browsing may forbid writes or keep data only in memory, and quota or disk-full errors fail writes, so state should stay in memory and failures should be surfaced. Large single-record writes clone on the main thread and can freeze the tab. Version upgrades block while other tabs keep the database open unless they close on versionchange. Safari on iOS has broken IndexedDB after backgrounding during writes, and Firefox relaxed durability can report completion before flushing. On Android, Auto Backup excludes cache and noBackupFilesDir, limits cloud backup to 25 MB per app, and uses dataExtractionRules for Android 12 and later while older versions read fullBackupContent; allowBackup=false may still allow device-to-device transfer on some manufacturers. On iOS, Documents and Library/Application Support are backed up, Caches and tmp are not, and isExcludedFromBackup is guidance that can be reset.

**Meta-thought:** Save loss is usually silent until a reload, reinstall or restore. The useful checks are destructive on purpose: reload after a save with injected delays, run in private mode, kill the process after completion, and run backup, uninstall, reinstall and restore with bmgr, then assert the checkpoint loads.

### D05.1 Roblox script architecture: frameworks, single-script startup and module rules

**Nodes:** `fm_roblox_knit_archived_framework_dependency`, `fm_roblox_multi_script_startup_race`, `fm_roblox_circular_module_require`, `fm_roblox_module_state_not_shared_across_sides`

Knit is archived and no longer maintained, and it cannot fully benefit from Luau types and intellisense; its service role can be done with ModuleScripts. A single entry Script on the server and one LocalScript on the client that require modules and initialise them in a declared order avoids startup races between independent scripts. Circular requires raise 'Requested module was required recursively'. A module required from both client and server returns a unique reference per side, so module state is not shared across the boundary.

**Meta-thought:** Architecture advice for Roblox should be judged by the failures it prevents: startup races, recursive requires and cross-side state assumptions. Plain ModuleScript services with one entry point per side give deterministic order without a dependency on an unmaintained framework. DevForum architecture threads were reachable only as search excerpts, so practitioner claims there are labelled and carry no figures.

### Cross-domain links

Typed edges that connect this domain to other domains after the Wave 4 merge. Hypothesis links are untested.

- `ch_ai_godot_version_drift_review` (D05) **pairs_with** `ch_agent_game_unplayed_done` (D17): Review must be paired with running the game.
- `ch_ai_godot_version_drift_review` (D05) **pairs_with** `ch_agent_instruction_file_poisoning` (D04): Hypothesis, untested (D04): agent supply-chain review.
- `ch_android_gl_context_loss_resume` (D05) **pairs_with** `ch_android_vulkan_fallback` (D13): Renderer choice affects how surface loss is handled.
- `ch_deckbuilder_action_queue_order` (D03) **pairs_with** `ch_godot_pause_timer_default` (D05): Action delays should use pausable timers.
- `ch_dropin_editor_stale_buffer_overwrite` (D01) **pairs_with** `ch_atomic_save_write_recovery` (D05): Both recover lost file content from a known-good copy.
- `ch_godot_android_back_quit_notification` (D05) **pairs_with** `ch_android_predictive_back_handling` (D11): Hypothesis, untested (D11): Android back handling.
- `ch_godot_await_after_free` (D05) **pairs_with** `ch_godot_orphan_node_leak` (D14): Both are object-lifetime leaks around scene changes.
- `ch_godot_camera_rig_interpolation_off` (D05) **pairs_with** `ch_camera_follow_interpolated_target` (D06): Same follow-the-interpolated-target rule.
- `ch_godot_double_death_before_free` (D05) **pairs_with** `ch_multi_hit_registration_priority` (D06): Hit registration rules decide how many hits count.
- `ch_godot_input_propagation_order` (D11) **pairs_with** `ch_godot_pause_timer_default` (D05): Pause menus combine input handling with pause behaviour (D05).
- `ch_horde_spatial_grid_data_layout` (D03) **pairs_with** `ch_ecs_entity_lifetime` (D05): Swap removal and stable ids are entity lifetime concerns.
- `ch_input_to_sound_latency_measurement` (D10) **pairs_with** `ch_fixed_timestep_input` (D05): Physics-tick input adds up to one tick of delay.
- `ch_interp_timeline_catchup_slowdown` (D12) **pairs_with** `ch_interpolation_damping` (D05): D05 smoothing of visual motion.
- `ch_levelup_choice_pause_semantics` (D03) **pairs_with** `ch_godot_pause_timer_default` (D05): Godot scene tree timers ignore pause by default.
- `ch_mobile_suspend_save_lifecycle` (D05) **pairs_with** `ch_ios_watchdog_launch_termination` (D14): Long work during lifecycle callbacks risks termination.
- `ch_roblox_replicated_script_decompile` (D05) **pairs_with** `ch_server_authoritative_validation` (D15): Readable client code means the server must enforce rules.
- `ch_roblox_server_authority_misprediction` (D12) **requires** `ch_fixed_timestep_input` (D05): D05 fixed simulation step.
- `ch_roblox_shared_module_server_branch` (D05) **pairs_with** `ch_roblox_remote_nan_payload` (D12): Server handlers must validate what clients send.
- `ch_roblox_starter_script_respawn_lifecycle` (D05) **pairs_with** `ch_roblox_streamout_cleanup_leak` (D13): D13: respawn and stream-out both invalidate held instance references.
- `ch_roblox_waitforchild_no_timeout` (D05) **fails_via** `fm_circular_require_boot_hang` (router): A boot that never creates the expected object leaves clients waiting.
- `ch_roblox_waitforchild_no_timeout` (D05) **pairs_with** `ch_roblox_streaming_waitforchild` (D13): Streaming is one cause of a missing child.
- `ch_rollback_partial_restore_and_deferred_deletion` (D12) **pairs_with** `ch_ecs_entity_lifetime` (D05): Entity lifetime handling affects rollback.
- `ch_rollback_state_scope_and_serialization` (D12) **requires** `ch_cross_platform_determinism` (D05): D05 determinism.
- `ch_screen_shake_noise_frequency_refresh` (D10) **pairs_with** `ch_interpolation_damping` (D05): Frame-rate-dependent smoothing has the same root cause.
- `ch_threejs_webgpu_entrypoint_bundle` (D04) **pairs_with** `ch_threejs_dispose_gpu_memory` (D05): three.js runtime memory is a separate concern from download size.
- `ch_unity_low_level_animation_crowd` (D13) **trades_off_against** `ch_unity_gc_spikes_pooling` (D05): Crowd updates also allocate if characters are spawned and destroyed instead of pooled.
- `ch_variable_jump_release_cut` (D03) **pairs_with** `ch_fixed_timestep_input` (D05): Hold windows counted in ticks need presses latched between ticks.
- `ch_web_audio_interrupted_resume` (D05) **pairs_with** `ch_web_audio_autoplay_unlock` (D10): Both depend on audio context state and user gestures.
- `ch_web_hidden_tab_raf_and_timers` (D05) **pairs_with** `ch_web_audio_scheduler_stalls_hidden_tabs` (D10): Hypothesis, untested (D10): hidden-tab throttling measured for audio schedulers.
- `ch_web_hidden_tab_raf_and_timers` (D05) **pairs_with** `ch_webxr_visibility_pause` (D18): XR sessions have their own visibility states.
- `ch_browser_restart_listener_leak` (D02) **same_root_cause** `fm_godot_csharp_lambda_event_cannot_unsubscribe` (D05): Listeners that are never removed pile up across restarts or scene changes.
- `ch_browser_save_safari_seven_day_eviction` (D02) **pairs_with** `ch_save_storage_location_traps` (D05): Storage location decides persistence.
- `ch_browser_save_safari_seven_day_eviction` (D02) **pairs_with** `ch_web_save_on_hidden_not_unload` (D05): Browser save timing and storage limits.
- `ch_godot_json_save_numeric_keys_lost` (D02) **pairs_with** `ch_save_schema_versioning` (D05): Load-time normalization belongs with save migrations.
- `ch_godot_pause_survives_scene_change_menu_frozen` (D02) **pairs_with** `ch_godot_pause_timer_default` (D05): Pause behavior of timers and menus.
- `ch_ios_audio_silent_after_interruption` (D10) **pairs_with** `ch_web_audio_interrupted_resume` (D05): Interruptions leave audio silent on web too.
- `ch_roblox_place_save_failure_recovery_files` (D16) **pairs_with** `ch_atomic_save_write_recovery` (D05): Recovery copies after failed writes.
- `ch_roblox_profile_migration_reconcile_versions` (D12) **pairs_with** `ch_save_schema_versioning` (D05): General save schema versioning (D05).
- `ch_roblox_tutorial_gui_reset_on_respawn` (D02) **pairs_with** `ch_roblox_starter_script_respawn_lifecycle` (D05): Respawn lifecycle decides which client code and GUI survive.
- `ch_roblox_ui_missing_until_character_loads` (D02) **pairs_with** `ch_roblox_starter_script_respawn_lifecycle` (D05): Client container lifecycle.
- `ch_steam_beta_branch_save_incompatibility` (D16) **requires** `ch_save_schema_versioning` (D05): Versioned saves allow detection and backup.
- `ch_trail_connects_across_teleport` (D10) **pairs_with** `ch_godot_interpolation_reset_order` (D05): Teleport streaks also come from interpolation resets.
- `ch_unity_scriptableobject_progress_lost_in_build` (D02) **pairs_with** `ch_save_storage_location_traps` (D05): Where the save file lives also decides whether it survives.
- `fm_android_backup_restore_untested` (D05) **pairs_with** `ch_save_migration_fixture_testing` (D16): Save fixture testing.
- `fm_android_backup_rules_differ_by_target_sdk` (D05) **pairs_with** `ch_engine_target_sdk_mismatch_google_play` (D16): Raising the target SDK changes which Android backup rules apply.
- `fm_bevy_changed_fires_on_mut_deref_without_value_change` (D05) **pairs_with** `ch_bevy_minor_version_breaking_changes` (D04): Bevy APIs change between minor versions; recheck change-detection helpers.
- `fm_fp_compiler_fma_transcendental_desync` (D12) **pairs_with** `ch_cross_platform_determinism` (D05): Cross-platform determinism overview (D05).
- `fm_godot_audio_playback_leak_on_quit` (D05) **pairs_with** `ch_godot_orphan_node_leak` (D14): Exit leak reports also list orphan nodes; separate audio-server timing from real orphans.
- `fm_godot_audio_playback_leak_on_quit` (D05) **pairs_with** `ch_godot_orphan_nodes_never_entered_tree` (D13): Separate exit leak causes (D13).
- `fm_godot_audio_playback_leak_on_quit` (D05) **pairs_with** `ch_soak_test_memory_leaks` (D14): Soak tests should also scan exit logs.
- `fm_godot_csharp_lambda_event_cannot_unsubscribe` (D05) **same_root_cause** `ch_unity_static_event_stale_listener_next_level` (D02): Stale listener (D02).
- `fm_godot_csharp_lambda_event_cannot_unsubscribe` (D05) **same_root_cause** `fm_unity_domain_reload_off_static_event_duplicates` (D04): Duplicate event handlers (D04).
- `fm_godot_lambda_capture_freed_object_error` (D05) **pairs_with** `ch_godot_retry_duplicate_signal_connections` (D02): Duplicate lambda connections on retry (D02).
- `fm_godot_lambda_captures_self_refcounted_leak` (D05) **same_root_cause** `ch_godot_refcounted_lambda_cycle_leak_exit_crash` (D13): Covers issue 126165; this node adds the signal-connection and Callable lifetime rules (D13).
- `fm_godot_orphan_count_transient_during_scene_change` (D05) **pairs_with** `ch_godot_orphan_node_leak` (D14): Adds when orphan diagnostics are trustworthy.
- `fm_godot_orphan_count_transient_during_scene_change` (D05) **pairs_with** `ch_godot_orphan_nodes_never_entered_tree` (D13): Transient orphans versus real never-added orphans (D13).
- `fm_godot_orphan_reference_overwritten_before_free` (D05) **pairs_with** `ch_godot_orphan_node_leak` (D14): Specific cause of unnamed orphans.
- `fm_godot_orphan_reference_overwritten_before_free` (D05) **pairs_with** `ch_godot_orphan_nodes_never_entered_tree` (D13): Another orphan cause (D13).
- `fm_godot_rid_leak_unfreed_server_objects_and_parked_nodes` (D05) **pairs_with** `ch_godot_orphan_node_leak` (D14): Orphan nodes can keep server RIDs alive.
- `fm_godot_rid_leak_unfreed_server_objects_and_parked_nodes` (D05) **pairs_with** `ch_leak_soak_handle_and_native_container_checks` (D13): Leak soak checks (D13).
- `fm_godot_static_variables_keep_resources_loaded` (D05) **same_root_cause** `ch_unity_static_state_persists_domain_reload_off` (D13): Static lifetime issue in Unity (D13).
- `fm_godot_thread_destroyed_without_wait_to_finish` (D05) **pairs_with** `ch_unity_memory_profiler_scene_unload_diff` (D13): Scene unload checks (D13).
- `fm_indexeddb_private_mode_or_quota_write_failure` (D05) **pairs_with** `ch_browser_save_safari_seven_day_eviction` (D02): Browser storage eviction (D02).
- `fm_roblox_circular_module_require` (D05) **same_root_cause** `ch_luau_circular_require_boot_failure` (D14): Same recursive require error; the existing node adds the boot-integrity gate.
- `fm_safari_indexeddb_background_internal_error` (D05) **pairs_with** `ch_browser_save_safari_seven_day_eviction` (D02): Safari storage behaviour (D02).
- `fm_unity_camera_update_order_and_pixel_snap_jitter` (D05) **pairs_with** `ch_unity_pixel_perfect_camera_jitter` (D08): Pixel Perfect Camera import and scaling checks for shimmering pixel-art cameras.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_boot_broken` (Trigger C), `qr_playtest_ready` (Trigger B).
- **Detailed References:** [LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md) · [test_boot_integrity.luau](../../engines/roblox/templates/tests/test_boot_integrity.luau) · [AI_SKILLS_AND_KNOWLEDGE.md](../../engines/roblox/AI_SKILLS_AND_KNOWLEDGE.md)
- **Challenge Nodes:** `ch_fixed_timestep_input`, `ch_interpolation_damping`, `ch_ecs_entity_lifetime`, `ch_atomic_save_write_recovery`, `ch_save_schema_versioning`, `fm_save_path_redirected_by_cloud_sync`, `ch_save_storage_location_traps`, `ch_godot_pause_timer_default`, `ch_unity_gc_spikes_pooling`, `ch_ecs_system_order_commands`, `ch_hot_reload_state_pitfalls`, `ch_threejs_dispose_gpu_memory`, `ch_cross_platform_determinism`, `ch_roblox_native_parallel_luau` (look up with `scripts/qr.py --id` or `--neighbors`).
