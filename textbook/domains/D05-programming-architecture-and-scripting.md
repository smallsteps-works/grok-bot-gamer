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
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/security/access-control.md)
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
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/security/access-control.md)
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
- **Sources:** [1](https://create.roblox.com/docs/scripting/modules) 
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
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/attributes.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/StarterCharacterScripts.yaml) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/StarterPlayerScripts.yaml)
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
- **Sources:** [1](https://github.com/JohnnyMorganz/luau-lsp/blob/main/scripts/globalTypes.d.luau) [2](https://luau.org/types/) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/luau/type-checking.md)
- **Linked challenges:** `pairs_with` `ch_roblox_waitforchild_no_timeout`: A cast does not protect against a timed-out nil result.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.5.

### FindFirstChild result used without a nil check (`ch_luau_findfirstchild_non_optional`)
- **Symptom:** Code uses the result of FindFirstChild without checking whether the child exists.
- **Fix:** Check the FindFirstChild result for nil before using it. The API reference says FindFirstChild returns nil if no child with that name exists, and current Luau type definitions declare it as Instance?.
- **Concrete settings & micro-insights:**
  - DevForum 2599989: reporter expected Instance? and could not downcast to Folder?; workaround was (player:FindFirstChild("leaderstats") :: any) :: Folder?.
  - Roblox staff reply: the non-optional return was chosen to balance false positive errors, and might change after type inference improvements; making Base to Derived? casts work was suggested as a short-term fix.
  - A workaround reply used a cast to the specific class.
- **Trade-off:** Explicit nil checks are safer than casts but more verbose.
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Instance/FindFirstChild) [2](https://github.com/JohnnyMorganz/luau-lsp/blob/main/scripts/globalTypes.d.luau)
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

### Wave 7 challenge nodes (23)

Merged from the Wave 7 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A script never runs and prints no error because it sits in a container that does not execute that script type (`fm_script_silent_wrong_execution_container`)
- **Symptom:** I added the script, pressed Play, and nothing happened. There is no error.
- **Failure class:** script_errors
- **Root cause:** Engines start a script only when its type and its place in the hierarchy match an execution rule. A mismatch skips the script without raising an error.
- **Fix:** Place each script where its type is allowed to run. Keep one server Script in ServerScriptService and one client Script with RunContext Client in ReplicatedStorage, or put LocalScripts in StarterPlayerScripts, StarterCharacterScripts, StarterGui or StarterPack. Do not expect scripts stored in ServerStorage to run, and do not put LocalScripts in ReplicatedStorage or Workspace.
- **Signals:** script never runs; no error in Output; LocalScripts do not run from this location
- **Versions:** RunContext Client and Server are the current model; Legacy remains the default for a newly created Script.
- **Self-check (static):** List every Script and LocalScript with its parent chain, class and RunContext. Flag a legacy Script outside Workspace and ServerScriptService, a LocalScript outside the Starter containers and ReplicatedFirst, any script under ServerStorage, and a LocalScript under ReplicatedStorage or Workspace. Pass when: Every script is in a container documented to run its type and RunContext.
- **Concrete settings & micro-insights:**
  - Roblox Script reference: a legacy Script runs when Enabled is true and it is a descendant of Workspace or ServerScriptService. If it or an ancestor is destroyed, its thread stops.
  - Roblox script locations: LocalScripts do not run from ReplicatedStorage. Scripts do not run from ServerStorage, though server ModuleScripts can be stored there and required.
  - A Script whose RunContext stays Legacy is a server script and only runs in a server container. RunContext Client can run from ReplicatedStorage. A client-context Script in StarterPlayerScripts or StarterCharacterScripts runs twice because the starter container is copied.
  - LocalScripts are documented to run from StarterCharacterScripts, StarterPlayerScripts, StarterGui and StarterPack.
- **Trade-off:** A single entry script per side makes placement obvious, but models sold as packages may need scripts inside the model, and those need an explicit RunContext.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/locations.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/includes/engine-comparisons/script-locations.md) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Script.yaml)
- **Linked challenges:** `same_root_cause` `ch_roblox_agent_client_code_wrong_container`: The agent-specific case of client code placed in a server container.; `same_root_cause` `ch_roblox_runcontext_client_double_run`: RunContext and container together decide whether a script runs once, twice or not at all.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.55.

### Startup or update code never runs because the object, component or script is inactive or disabled (`fm_lifecycle_skipped_while_inactive_or_disabled`)
- **Symptom:** The object is in the game, but its behavior never starts.
- **Failure class:** script_errors
- **Root cause:** Lifecycle callbacks are gated by an active or enabled flag. When the gate is closed the engine skips the callback and does not report an error.
- **Fix:** Before treating missing behavior as a logic bug, check that the object is active in the hierarchy, the component or script is enabled, and the node is allowed to process. Enable it, or delay setup until it is enabled.
- **Signals:** Start is not called; coroutine never starts; PROCESS_MODE_DISABLED; Enabled is false
  - Variant (unity): Activate the GameObject and enable the MonoBehaviour. Start runs on the frame the script becomes enabled, once per lifetime.
  - Variant (godot): Keep process_mode out of PROCESS_MODE_DISABLED unless the node should not process, and make sure no ancestor forces disabled through inherit. The node must be inside the tree.
  - Variant (roblox): Set BaseScript.Enabled true. Toggling it from false to true starts a fresh run of the script.
- **Self-check (runtime):** After load, for every gameplay script, record whether its object is active, the component is enabled, and processing is allowed. Log a heartbeat from the expected startup callback. Pass when: Every script that should run has emitted its startup heartbeat, or is intentionally inactive and listed as such.
- **Concrete settings & micro-insights:**
  - Unity Start: Start is called on the frame when a script is enabled, just before its first Update. It may run on a later frame than Awake if the script is not enabled at initialization. Start runs once in the script lifetime.
  - Unity example on the Start page: if the GameObject starts inactive, Start and Update run only after it is activated; a component unchecked in the Inspector does not call Start.
  - Godot Node: PROCESS_MODE_DISABLED never processes. PROCESS_MODE_INHERIT uses the parent. A node that is not inside the tree cannot process, regardless of process mode.
  - Roblox BaseScript.Enabled false prevents the script from running. Setting Enabled from false to true starts a fresh run.
  - A Unity practitioner guide says StartCoroutine on an inactive GameObject or a disabled MonoBehaviour does not start the coroutine and throws nothing. That coroutine detail is a practitioner report; the Start rule itself is from the Unity manual.
- **Trade-off:** Leaving objects inactive is a valid way to delay setup, but any code that assumes Start already ran will see uninitialized state.
- **Sources:** [1](https://docs.unity3d.com/ScriptReference/MonoBehaviour.Start.html) [2](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/Node.xml) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/BaseScript.yaml) [4](https://bugnet.io/blog/fix-unity-coroutine-not-starting)
- **Linked challenges:** `same_root_cause` `fm_script_silent_wrong_execution_container`: Both skip script execution with no error, one by container and one by an enabled gate.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### A newly created node does not run _ready because it was not added to the scene tree (`fm_instance_created_but_not_entered_tree`)
- **Symptom:** The new object is created, but the code that should set it up never runs.
- **Failure class:** script_errors
- **Root cause:** Creation and tree entry are separate steps. Ready and process callbacks belong to tree entry, so a created node that is never parented stays inert without an error.
- **Fix:** After creating or instantiating a node, add it to the scene tree with add_child or an equivalent parent call. Do not assume instantiate alone enters the tree.
- **Signals:** _ready() not called; instantiate is not add_child
- **Self-check (static):** Find instantiate and new results that are stored or returned. Check that each gameplay instance is passed to add_child or add_sibling on a path that runs. In a headless run, assert is_inside_tree and is_node_ready for spawned gameplay nodes. Pass when: Every spawned gameplay node is inside the tree and ready.
- **Concrete settings & micro-insights:**
  - Godot notifications docs: when a script or standalone scene is instantiated, nodes are not added to the SceneTree, so only _init runs. _enter_tree and _ready run when the scene is added to the SceneTree.
  - Godot forum, 4.1.2: a Control that was instantiated but not added did not print from _ready, because instantiate is not add_child.
  - Godot Node docs: _ready is called only once. Removing a node and adding it again does not call _ready a second time unless request_ready is used before re-adding.
- **Trade-off:** Keeping a node outside the tree avoids running gameplay code, which is useful for templates, but callers must remember to add it.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/best_practices/godot_notifications.rst) [2](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/Node.xml) [3](https://forum.godotengine.org/t/script-on-control-node-doesnt-run/38468.json)
- **Linked challenges:** `same_root_cause` `fm_lifecycle_skipped_while_inactive_or_disabled`: Both leave lifecycle callbacks uncalled without an error.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.66.

### An instanced node shows up, but its script does not run because the script was missing or overwritten (`fm_attached_script_replaced_or_missing_on_instance`)
- **Symptom:** It works when I run this scene alone, but inside the level the script does nothing.
- **Failure class:** script_errors
- **Root cause:** A node runs only the script currently attached to it. If the instance lost that script, or the built-in script property was overwritten, callbacks never start and the assignment itself is valid.
- **Fix:** Check that the instance in the parent scene still has its script attached. Do not assign a variable named script unless the intent is to replace the node's script.
- **Signals:** child scenes scripts not running; _ready() will not be executed
- **Self-check (static):** For each instanced scene, compare the script on the instance root with the script on the source scene root. Search scripts for assignments to the script property and flag them unless the replacement is intentional. Pass when: Every instance keeps the expected script, and no accidental script-property assignment remains.
- **Concrete settings & micro-insights:**
  - Godot forum, solved, 4.2: child scene scripts did not run in the level because the player instance in the level had no script attached. Deleting and re-adding the instance restored the script.
  - Godot forum, solved, 4.2.2: assigning button.script replaced the attached script, so _ready never ran. The author meant a custom variable, but script is a real Node property, so the assignment produced no error.
- **Trade-off:** Replacing a script at runtime is possible, but it silently drops the previous script's callbacks.
- **Sources:** [1](https://forum.godotengine.org/t/child-scenes-scripts-not-running/70265.json) [2](https://forum.godotengine.org/t/ready-not-calling-when-adding-new-button-to-tree/128993.json)
- **Linked challenges:** `same_root_cause` `fm_instance_created_but_not_entered_tree`: The node exists, but the callback that should start it never runs.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.7.

### A script seems not to run because Play starts a different scene or an old duplicate of the edited scene (`fm_play_runs_different_scene_than_edited`)
- **Symptom:** The change works when I run this scene, but not when I start the game.
- **Failure class:** script_errors
- **Root cause:** The running scene is chosen by the launch mode and the main-scene setting, not by which scene was last edited. A script in an unlaunched copy never runs.
- **Fix:** Confirm which scene Run Project starts, and edit that scene rather than a duplicate. Compare the main scene path with the scene that contains the new script.
- **Signals:** run project; run current scene; script isn't running
- **Self-check (static):** Read the project's main scene. If a recent edit is in a different scene, launch the main scene headless and check that the edited node and script are present in the running tree. Pass when: The scene that Play starts contains the edited script.
- **Concrete settings & micro-insights:**
  - Godot forum, solved, 4.2.2: the script did not run on F5 because F5 runs the main scene, not the scene being edited.
  - Godot forum, solved, 4.5.1: Run Project loaded the main scene, but the pause script had been added to an old duplicate of that scene. Run Current Scene on the edited duplicate worked.
- **Trade-off:** Running the current scene is useful while building, but it hides a wrong main-scene setting.
- **Sources:** [1](https://forum.godotengine.org/t/why-isnt-my-script-running/62063.json) [2](https://forum.godotengine.org/t/script-in-main-scene-does-not-run-if-i-click-the-run-project-button-but-it-does-work-if-i-click-run-current-scene/132643.json)
- **Linked challenges:** `same_root_cause` `fm_attached_script_replaced_or_missing_on_instance`: The script exists, but not on the node that actually runs.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.76, novelty 0.64.

### Bevy state setup does not run as expected because StatesPlugin is missing or was added too late (`fm_bevy_states_never_run_without_states_plugin`)
- **Symptom:** The game never enters the state that should start play.
- **Failure class:** script_errors
- **Root cause:** A feature that depends on a plugin schedule does not run if that plugin is absent or not yet added when the feature is registered.
- **Fix:** Add DefaultPlugins, or StatesPlugin, before calling init_state, insert_state, add_computed_state or add_sub_state. Treat the missing-plugin warning as a failed startup check.
- **Signals:** States were added to the app, but StatesPlugin is not installed.
- **Self-check (log):** Run the app headless for a few frames and scan the log for the missing StatesPlugin warning. Also check that plugin registration precedes state registration in source order. Pass when: The warning is absent and the expected state is entered.
- **Concrete settings & micro-insights:**
  - Bevy issue 14160: when states are added without StatesPlugin, the log can contain: States were added to the app, but StatesPlugin is not installed.
  - Commenters noted the plugin is included in DefaultPlugins, so the message should also mention DefaultPlugins, and that init_state must run after add_plugins.
  - The issue was still open when mirrored; the warning text is the usable signal, not a claimed fixed version.
- **Trade-off:** Minimal plugin sets start faster but omit StatesPlugin unless it is added explicitly.
- **Sources:** [1](http://www.gitmemories.com/bevyengine/bevy/issues/14160)
- **Linked challenges:** `same_root_cause` `ch_playcanvas_explicit_component_registration`: A system silently does nothing because its registration step was skipped.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.6.

### A child reads parent setup in its own _ready and finds it missing, because children become ready first (`fm_child_ready_runs_before_parent_ready`)
- **Symptom:** At the start, a child object cannot see something its parent was supposed to prepare.
- **Failure class:** script_errors
- **Root cause:** Initialization callbacks have a fixed tree or phase order that is easy to assume is the opposite. A dependent read placed in the earlier callback sees state the later callback has not written yet.
- **Fix:** Do not read parent initialization from a child _ready if the parent sets it in its own _ready. Initialize shared data earlier, have the parent push data down after it is ready, or defer the child read until the parent is ready. In Unity, put dependency setup in Awake and dependent use in Start.
- **Signals:** _ready; children before parents; sceneLoaded
  - Variant (unity): Initialize dependencies in Awake and consume them in Start. Do not rely on order among scripts that share the default execution order. sceneLoaded fires after OnEnable and before Start.
  - Variant (godot): Remember children run _ready before parents. Let the parent push data to children, or wait until the parent is ready.
- **Self-check (runtime):** On startup, log the order of child and parent ready callbacks. Assert that any value a child reads from its parent is already set, including after additive scene loads. Pass when: No child reads a parent value before that value is initialized.
- **Concrete settings & micro-insights:**
  - Godot scene tree docs: _ready is the exception to top-to-bottom tree order. A parent _ready runs only after all child _ready calls, a post-order traversal.
  - Godot notifications docs: _enter_tree cascades downward from the root; then leaf nodes call _ready and the calls go back up to the root.
  - Unity Start docs: Start is not called on any object until Awake has been called on every object in the scene. If A depends on B, initialize B in Awake and A in Start.
  - Unity execution order docs: SceneManager.sceneLoaded is raised after OnEnable but before Start for objects in the scene.
  - When several Unity scripts share the same execution order, the order between them is not deterministic across builds, machines or versions.
- **Trade-off:** Deferring a child read by one frame hides the order bug but adds a frame of delay and can race with later changes.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/scripting/scene_tree.rst) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/best_practices/godot_notifications.rst) [3](https://docs.unity3d.com/ScriptReference/MonoBehaviour.Start.html) [4](https://docs.unity3d.com/6000.0/Documentation/Manual/execution-order.html) [5](https://docs.unity3d.com/6000.4/Documentation/Manual/script-execution-order.html)
- **Linked challenges:** `same_root_cause` `ch_godot_signal_missed_after_scene_change`: Both are startup ordering mistakes where a listener or reader runs on the wrong side of the producer.; `pairs_with` `ch_ecs_system_order_commands`: ECS order is a separate mechanism, but the same rule applies: do not assume an undocumented order.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.58.

### A delayed callback uses a destroyed Unity object, and a C# null check does not catch it (`fm_destroyed_unity_object_compares_unequal_with_csharp_null`)
- **Symptom:** After something is destroyed, a later action errors, and the error text differs between the editor and the phone.
- **Failure class:** script_errors
- **Root cause:** Destroying the native object leaves a managed wrapper behind. Language-level null checks do not see that destroyed state, so a later callback touches a dead object.
- **Fix:** Do not use an object after Destroy. Check with == null or != null, which Unity overloads for destroyed objects. Do not use is null, ?. or ?? for UnityEngine.Object references. Clear stored references when destroying if later code might run.
- **Signals:** MissingReferenceException: The object of type 'GameObject' has been destroyed but you are still trying to access it.; UnassignedReferenceException; NullReferenceException
- **Versions:** Unity 6.0 and later: builds report NullReferenceException where the Editor reports MissingReferenceException or UnassignedReferenceException.
- **Self-check (static):** Find UnityEngine.Object references checked with is null, ?., or ??, and callbacks or coroutines that use a reference after Destroy. Flag those checks. In play mode, destroy the object, advance time past the delayed callback, and scan the log. Pass when: Destroyed Unity objects are tested with == null, and the delayed callback does not log MissingReferenceException or NullReferenceException.
- **Concrete settings & micro-insights:**
  - Unity Support, updated November 12, 2026, applies to Unity 6.0 and later: Destroy removes the native object, but the C# wrapper remains until garbage collection.
  - Editor: accessing a destroyed object throws MissingReferenceException, The object of type 'GameObject' has been destroyed but you are still trying to access it. A build throws NullReferenceException.
  - An unassigned built-in field is a fake null in the Editor and throws UnassignedReferenceException, for example The variable target of Enemy has not been assigned. In a build it is a real null and throws NullReferenceException. Fields typed as user scripts are real null in both.
  - In a build log, a destroyed object tends to show Unity methods such as UnityEngine.Object.GetName at the top of the stack; an unassigned field starts in the script. Release stack traces omit file and line unless a development build or detailed IL2CPP stack traces are enabled.
- **Trade-off:** Unity's overloaded == is slower than a raw null check, but it is the check that sees destroyed objects.
- **Sources:** [1](https://support.unity.com/hc/en-us/articles/115000404563-Why-am-I-getting-MissingReferenceException-in-the-Editor-and-a-NullReferenceException-on-mobile-devices-when-running-the-same-piece-of-code)
- **Linked challenges:** `same_root_cause` `ch_unity_agent_version_api_mixup`: The agent review node mentions fake null checks among several version mistakes; this node is the lifetime mechanism itself.; `same_root_cause` `ch_unity_static_event_stale_listener_next_level`: A static event can keep a destroyed listener and throw when invoked.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.5.

### A stored node reference is used after that node was freed (`fm_stored_reference_used_after_node_freed`)
- **Symptom:** After leaving a menu or deleting an object, the next action errors and does nothing.
- **Failure class:** script_errors
- **Root cause:** A variable holds the object identity, not a copy. Freeing the object leaves every stored reference pointing at freed memory.
- **Fix:** Do not keep a reference to a node after queue_free or free unless you check is_instance_valid before use. If the node must be kept, remove_child instead of freeing it, or duplicate it before freeing the original.
- **Signals:** previously freed; Attempt to call function 'instantiate' in base 'previously freed' on a null instance
- **Self-check (static):** Find stored node references that outlive the node, especially across scene transitions. After a free, require is_instance_valid before the next use. Run the transition twice and scan for previously freed. Pass when: No previously freed error appears, and every later use checks validity or uses a node that was not freed.
- **Concrete settings & micro-insights:**
  - Godot forum, solved, 4.4.1: Attempt to call function instantiate in base previously freed on a null instance happened because a transition stored the outgoing scene and then freed it, and a return button later used the stored reference.
  - Assignment copies the reference, not the node. duplicate makes a separate node; remove_child detaches without deleting the node.
- **Trade-off:** Keeping detached nodes avoids stale references but leaks them if nothing frees them later.
- **Sources:** [1](https://forum.godotengine.org/t/attempt-to-call-function-instantiate-in-base-previously-freed-on-a-null-instance/111763.json)
- **Linked challenges:** `same_root_cause` `ch_godot_await_after_free`: Await resumes into a freed owner; this node is a stored reference used later without an await.; `same_root_cause` `fm_destroyed_unity_object_compares_unequal_with_csharp_null`: Same lifetime mistake on another engine.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.48.

### A timer or delegate still calls a destroyed Unreal actor because Destroy does not make IsValid false immediately (`fm_destroyed_actor_still_valid_until_collected`)
- **Symptom:** After an enemy or object is removed, something still runs on it, or the game later crashes.
- **Failure class:** script_errors
- **Root cause:** Destruction is a request, not an immediate invalidation. External timers and delegates can still call the object while validity checks still succeed.
- **Fix:** In EndPlay, clear timers owned by the actor, for example ClearTimer or ClearAllTimersForObject, and unbind delegates. If a callback can still arrive, set a destroyed flag at the start of EndPlay and return early. Use IsActorBeingDestroyed when the caller must skip actors already marked for destruction. Do not treat IsValid alone as proof the actor should still run.
- **Signals:** IsValid; IsActorBeingDestroyed; EndPlay
- **Self-check (static):** For actors that start timers or bind delegates, check that EndPlay clears those timers and unbinds delegates, or sets a destroyed flag checked by the callback. In a test, destroy the actor and advance time past the timer interval. Pass when: No callback runs gameplay logic on an actor after Destroy.
- **Concrete settings & micro-insights:**
  - Practitioner UE5 write-up: Destroy requests garbage collection; it does not free the actor immediately. IsValid can remain true after Destroy and after EndPlay.
  - Timers and subsystems keep calling through delegates until they are cleared. Clear timers in EndPlay, and guard GetWorldTimerManager because the world may already be gone at level end.
  - A destroyed flag set before other EndPlay cleanup blocks late callbacks even if the registration cannot be removed.
- **Trade-off:** Clearing timers is precise; a destroyed flag is a backstop when the caller cannot be unbound.
- **Sources:** [1](https://www.lancarse.co.jp/blog/2026/05/01/%e3%80%90ue5%e3%80%91%e7%a0%b4%e6%a3%84%e6%b8%88%e3%81%bf%e3%81%aeactor%e3%81%ab%e3%82%a2%e3%82%af%e3%82%bb%e3%82%b9%e3%81%97%e3%81%aa%e3%81%84%e3%81%9f%e3%82%81%e3%81%ae%e6%96%b9%e6%b3%95/)
- **Linked challenges:** `same_root_cause` `fm_stored_reference_used_after_node_freed`: Callbacks and stored references outlive the object.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.67.

### Restarting a scene makes one event run twice, then three times, because listeners on long-lived emitters were added again (`fm_scene_restart_duplicates_long_lived_listeners`)
- **Symptom:** After I restart or come back to the level, one action happens two or three times.
- **Failure class:** script_errors
- **Root cause:** Scene shutdown cleans listeners owned by destroyed scene objects, but not listeners registered on emitters that survive the scene. Restart registers them again.
- **Fix:** On the scene SHUTDOWN event, remove listeners that were added to emitters that outlive the scene: the scene's own events, game events, registry, scale, sound, textures, anims, and other scenes. Use once for the shutdown cleanup itself. Do not call removeAllListeners on the scene events, because the scene systems listen there.
- **Signals:** SHUTDOWN; handler then runs twice, then three times
- **Self-check (runtime):** Restart the scene three times and count how often a scale, sound or scene-event handler runs for one event. Pass when: Each event runs the handler once after repeated restarts.
- **Concrete settings & micro-insights:**
  - Phaser events guide: shutdown destroys Game Objects, cameras, tweens and timers, and removes listeners on input, keyboard and load.
  - Listeners are not removed from this.events, this.game.events, this.registry.events, this.scale, this.sound, this.textures, this.anims, or another scene's events.
  - A listener added in create on one of those emitters is added again each start, so the handler runs twice, then three times.
  - removeAllListeners on the scene events, or off with no function, removes the scene system's own listeners and the scene stops working.
  - Multiplayer case: socket handlers registered in create() are re-registered on every scene restart, causing duplicate or stale handlers; keep the socket outside scenes and remove its handlers on shutdown.
- **Trade-off:** A shared event bus avoids holding another scene, but each scene must still unsubscribe on shutdown.
- **Sources:** [1](https://phaser.io/oss/docs/phaser/concepts/events) [2](https://phaser.discourse.group/t/multiplayer-with-socket-io-restart-reconnection-problem/2679)
- **Linked challenges:** `same_root_cause` `fm_unity_domain_reload_off_static_event_duplicates`: Repeated starts accumulate handlers that were never removed.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.6.

### Save works in the editor but is gone after restart in the exported or packaged game (read-only project path) (`fm_save_written_to_readonly_project_path`)
- **Symptom:** It saved fine while I was testing, but in the downloaded game my progress is gone every time I restart.
- **Failure class:** persistence_data_loss
- **Root cause:** Development environments make the project directory writable, while shipped builds pack or protect it, so a save path that is relative to the project succeeds in the editor and silently fails or writes elsewhere after export.
- **Fix:** Write every save, settings file and slot under the engine's per-user writable path, never under the project or install folder. Check the result of every open, directory creation and write, and log the resolved absolute path. Test persistence in an exported build, not only in the editor.
- **Signals:** Unavailable; Couldn't open file because: File not found; save works in editor but not in export
  - Variant (godot): Replace res:// with user:// for all runtime writes; user:// maps to app_userdata/[project_name] under Godot's data folder by default, or to the OS app-data folder when use_custom_user_dir is on.
  - Variant (unity): Build save paths with Path.Combine(Application.persistentDataPath, fileName); do not rely on relative paths.
- **Self-check (runtime):** Static scan: flag any save, settings or slot path that starts with res:// or is relative without the engine user-data prefix. Then run the exported build headless or in a smoke test, save, read back the file at the resolved user-data path, restart the build and load. Pass when: No save path points into the project folder, every write reports success, and the restarted exported build loads the saved values.
- **Concrete settings & micro-insights:**
  - Godot docs: use user:// instead of res:// for saves because the project file system is likely read-only at runtime; user:// is created automatically and guaranteed writable even in exported projects.
  - Godot 4.4.1 export report: creating res://save returned OK in the editor but Unavailable in the exported build, and the following file open failed because the file did not exist.
  - Unity docs: some APIs treat relative paths as relative to the project directory on Windows Editor and other non-mobile platforms, not persistentDataPath; pass Path.Combine(Application.persistentDataPath, name).
  - Unity docs: on Web, persistentDataPath is inside the browser IndexedDB file system, formed as idbfs plus an MD5 hash of the URL of the directory containing the page; the file name and query parameters do not change it.
  - Unity docs: tvOS persistentDataPath is not supported and returns an empty string.
  - Signal for the Godot case: Unavailable from DirAccess.make_dir_absolute on a res:// path in an exported build.
- **Trade-off:** Writing into the project folder is convenient for inspecting saves during development, but it hides export-only failures until players report them.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/io/data_paths.rst) [2](https://forum.godotengine.org/t/make-dir-not-available-when-exported/110464.json) [3](https://docs.unity3d.com/ScriptReference/Application-persistentDataPath.html) [4](https://bugnet.io/blog/fix-godot-save-load-game-data-not-persisting)
- **Linked challenges:** `same_root_cause` `ch_unity_scriptableobject_progress_lost_in_build`: Both pass in the editor and lose progress only in the shipped build.; `pairs_with` `ch_save_storage_location_traps`: Where the persistent folder really is.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.5.

### Browser build saves during play but the save is gone after closing or reloading the page (in-memory file system not synced) (`fm_web_memory_filesystem_not_flushed`)
- **Symptom:** I saved and it looked fine, but when I closed the browser and came back my progress was gone.
- **Failure class:** persistence_data_loss
- **Root cause:** A browser build writes to an in-memory file system that is persisted to browser storage only by an explicit or automatic synchronization step, so a write that is never synced is lost when the page goes away.
- **Fix:** After each save in a browser build, explicitly synchronize the in-memory file system to browser storage, or turn on the engine option that does it automatically. Also save when the page loses focus or becomes hidden. Verify with a full tab close and reopen, not a refresh.
- **Signals:** Error: syncfs failed!; FS.syncfs; JS_FileSystem_Sync; autoSyncPersistentDataPath
- **Versions:** Manual sync documented through Unity 2022.3; autoSyncPersistentDataPath documented for Unity 6 templates.
  - Variant (unity, Unity 6 web templates): Set autoSyncPersistentDataPath: true in the Web template config, or call JS_FileSystem_Sync() / FS.syncfs(false, cb) after writes; call PlayerPrefs.Save() at each progress point on WebGL.
- **Self-check (runtime):** Serve the web build, start a new game, change a saved value, close the tab completely, open a new tab at the same URL and read the value. Also check the web template config for autoSyncPersistentDataPath or a sync call after each save. Pass when: The value survives a full tab close, and either automatic sync is enabled or every save path calls the sync function.
- **Concrete settings & micro-insights:**
  - Unity Web templates manual: autoSyncPersistentDataPath true makes all file writes inside Application.persistentDataPath persist for the next visit; if unset or false, file modifications must be synced manually by calling the JS_FileSystem_Sync() JavaScript function.
  - Unity PlayerPrefs docs: on Web, Unity stores up to 1 MB of PlayerPrefs data using the browser's IndexedDB API.
  - Practitioner write-up: on WebGL, PlayerPrefs writes to the in-memory file system and reaches IndexedDB only on sync; Unity syncs on quit, but a browser has no reliable quit event, so call PlayerPrefs.Save() at save points and on focus loss.
  - Same write-up: for file saves under persistentDataPath, call FS.syncfs(false) after writing through a JavaScript plugin; a practitioner note says newer Unity versions added autoSyncPersistentDataPath for this.
  - Test trap from the same write-up: refreshing the tab can still show data held in the browser write path; close the tab fully or restart the browser for a real new-session test, and test on the production host rather than localhost.
- **Trade-off:** Syncing after every save adds asynchronous work and a small delay; automatic sync is simpler but depends on the template configuration being kept.
- **Sources:** [1](https://docs.unity3d.com/2022.3/Documentation/Manual/webgl-templates.html) [2](https://docs.unity3d.com/ScriptReference/PlayerPrefs.html) [3](https://bugnet.io/blog/fix-unity-webgl-indexeddb-not-persisting) [4](https://qiita.com/Butterfly-Dream/items/d6cc0db1936dac5fe2dd)
- **Linked challenges:** `same_root_cause` `ch_web_save_on_hidden_not_unload`: Both lose browser progress because the last write never reached durable storage.; `pairs_with` `fm_firefox_indexeddb_relaxed_durability`: Completion can be reported before the flush.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.62.

### Players lose all progress after an update that renamed the game, company or bundle identifier (`fm_save_folder_moves_when_identity_changes`)
- **Symptom:** After the update my save slots are empty, as if I never played.
- **Failure class:** persistence_data_loss
- **Root cause:** The persistent folder is derived from project identity strings, so changing those strings changes the folder and the game stops seeing saves that are still on disk.
- **Fix:** Treat company name, product name, bundle identifier and custom user directory name as frozen after release. If a change is unavoidable, on first launch look for the previous folder or preference store and copy saves forward before creating new data. Print the resolved save path in logs to confirm where the build reads.
- **Signals:** save slots empty after update; new save folder created after rename
  - Variant (unity): Keep Company Name, Product Name and Bundle Identifier unchanged; migrate from the old LocalLow or Application Support folder if they must change. Remember editor and build PlayerPrefs live in different stores.
  - Variant (godot): Keep project name and custom_user_dir_name stable; if changed, copy user:// contents from the old directory on first start.
- **Self-check (build):** Record company name, product name, bundle identifier and custom user dir settings in a release manifest. On each release build compare them with the previous release; if changed, require a migration step that copies the old folder, and run an upgrade test: save in the previous build, install the new build over it, launch. Pass when: Identity settings are unchanged, or the upgrade test loads the previous build's save.
- **Concrete settings & micro-insights:**
  - Unity persistentDataPath docs: Windows uses AppData/LocalLow/<companyname>/<productname>; Linux uses $XDG_CONFIG_HOME/unity3d/Company/ProjectName; a GUID based on the Bundle Identifier is part of persistentDataPath on mobile, and keeping the same Bundle Identifier keeps the same location across updates.
  - Unity persistentDataPath docs: the macOS player uses ~/Library/Application Support/unity.<company>.<product>, but uses the editor path if that directory already exists, so a build on a development Mac can load editor saves.
  - Unity PlayerPrefs docs: Windows stores PlayerPrefs under Software\<Company>\<Product>, while the editor uses Software\Unity\UnityEditor\<Company>\<Product>, so a build cannot read values saved in the editor; macOS player prefs use the bundle identifier plist.
  - Practitioner guide: the path contains company and product name, so changing them after release means the game probably will not find existing saves.
  - Godot docs: the user:// folder name comes from the project name unless custom_user_dir_name is set, and can be overridden per platform with feature tags.
- **Trade-off:** Renaming can be a branding need, but without a folder migration it silently orphans every player's saves.
- **Sources:** [1](https://docs.unity3d.com/ScriptReference/Application-persistentDataPath.html) [2](https://docs.unity3d.com/ScriptReference/PlayerPrefs.html) [3](https://vervecode.dev/en/gamedev/unity-save-json/) [4](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/io/data_paths.rst)
- **Linked challenges:** `same_root_cause` `ch_save_storage_location_traps`: Both make an existing save invisible because the game looks in a different place.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### Browser game embedded on a portal loses progress between visits, while the same build works when opened directly (`fm_cross_site_iframe_storage_not_persisted`)
- **Symptom:** When I play it on the game site my progress keeps resetting, but it saves when I open the game by itself.
- **Failure class:** persistence_data_loss
- **Root cause:** Storage in a cross-site iframe is partitioned or blocked by tracking prevention, and writes can report success while nothing is kept, so persistence must be proven by reading back after a reload.
- **Fix:** Do not trust a successful storage write inside an embedded frame. On startup write a probe value, and on the next load check it; if storage does not persist, tell the player and offer a link that opens the game top-level, plus a save code to copy and paste. Keep a server or account save where possible.
- **Signals:** localStorage writes succeed but do not persist; progress reset after reload in embed; OS.is_userfs_persistent() returns false
  - Variant (godot): Write a probe file to user:// and read it on next load; do not rely on OS.is_userfs_persistent() alone, which can give false positives and returns false before any file is written.
  - Variant (web): Probe localStorage or IndexedDB with a write and reload; if missing, show a warning and a link to open the game top-level, and offer save export.
- **Self-check (runtime):** In an automated browser, load the game inside a cross-site iframe with tracking prevention enabled, write a probe save, reload the frame, and read it back; also run the game top-level for comparison. Pass when: The probe survives reload inside the iframe, or the game shows the persistence warning with a top-level link or save-code option.
- **Concrete settings & micro-insights:**
  - Portal support thread: games are embedded in an iframe on a different domain for security and site-locking; on a tablet browser with cross-site tracking prevention on by default, localStorage writes succeed but do not persist across reloads.
  - Same thread: feature detection by catching localStorage errors does not work in that case because the calls succeed; the suggested workaround that did work was opening the frame URL in a new tab.
  - Community forum report: saved games in an embedded browser game were deleted after the mobile browser was cleared from memory, while desktop saves persisted; replies attribute it to iframe storage handling on that platform.
  - Godot web export docs: persistence of user:// needs IndexedDB allowed, and a game in an iframe also needs third-party cookies enabled; private browsing prevents persistence, and OS.is_userfs_persistent() can give false positives.
  - Godot forum thread: is_userfs_persistent() returned false when only a directory was created and no file written, so probe by writing a file.
- **Trade-off:** Opening the game in its own tab fixes storage but takes players away from the portal page; a save code works everywhere but adds a manual step.
- **Sources:** [1](https://itch.io/t/2636350/localstorage-doesnt-work-for-html5-games-on-ipad-by-default) [2](https://intfiction.org/t/local-storage-clears-on-mobile-browsers-deleting-saved-games/74647) [3](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/export/exporting_for_web.rst) [4](https://forum.godotengine.org/t/indexeddb-not-working-on-html5-export/21179)
- **Linked challenges:** `same_root_cause` `ch_browser_save_safari_seven_day_eviction`: Both lose browser saves through browser storage policy rather than game code.; `pairs_with` `fm_indexeddb_private_mode_or_quota_write_failure`: Private mode also prevents persistence.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.6.

### Save silently fails because its subfolder was never created, or the file name differs in letter case on another platform (`fm_save_subdirectory_missing_or_case_mismatch`)
- **Symptom:** My save never appears, or it works on one computer but the game starts fresh on another.
- **Failure class:** persistence_data_loss
- **Root cause:** A file write needs its parent folder to exist and its path to match exactly on case-sensitive file systems; when either fails and the result is ignored, the save is silently skipped.
- **Fix:** Before writing into a subfolder, create it and check the result. Define each save path once as a constant so writing and reading use identical spelling. Check every open result and surface failures in logs instead of continuing.
- **Signals:** Failed to open file; save missing on Linux but present on Windows
  - Variant (godot): Call DirAccess.make_dir on the subfolder under user:// before FileAccess.open, check the open result with get_open_error(), and keep one lowercase path constant.
  - Variant (godot): Before FileAccess.open in WRITE mode, ensure the parent directory exists with DirAccess.make_dir_recursive(), because the docs state a created file must be in an already existing directory.
- **Self-check (static):** Collect every save path string in the project; flag writes into subfolders without a preceding directory creation, and flag pairs of paths that differ only by letter case. Then run a save-restart-load test on a case-sensitive file system or container. Pass when: Every subfolder write is preceded by directory creation, all references to a save use one identical path, and the case-sensitive test reloads the save.
- **Concrete settings & micro-insights:**
  - Godot FileAccess docs: when creating a file it must be in an already existing directory; to recursively create directories for a file path use DirAccess.make_dir_recursive().
  - Practitioner guide: the user:// base directory exists automatically but subdirectories do not; saving to user://saves/slot1.json without creating saves can fail.
  - Lead, single practitioner guide only: Windows is case-insensitive but Linux and exported packs are case-sensitive, so writing user://SaveGame.json and opening user://savegame.json works on Windows and fails on Linux.
  - Same guide: always check for a null result after opening a file and read the open error for diagnostics.
- **Trade-off:** Creating folders and checking results adds a few lines, but prevents saves that appear to work and never land.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/classes/class_fileaccess.rst) [2](https://bugnet.io/blog/fix-godot-save-load-game-data-not-persisting)
- **Linked challenges:** `same_root_cause` `fm_save_written_to_readonly_project_path`: Both are save path problems that fail without an obvious error.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.5.

### Save recovery is never tested, so a crash, corrupted file, cleared storage, reinstall or bad update loses progress (`fm_destructive_restore_paths_untested`)
- **Symptom:** After a crash, reinstall or update, my save is gone and nothing brought it back.
- **Failure class:** persistence_data_loss
- **Root cause:** Recovery paths run only after rare failures, so defects in them stay hidden until a real failure destroys progress; deliberately causing each failure proves recovery works.
- **Fix:** Before release, run a destructive restore suite on each target platform: kill the process during a save; truncate or corrupt the main save; delete the main save but keep the backup; clear browser site data and restore from a save code or account; reinstall or restore from platform backup; load fixtures from every previous release; open a newer-version save in an older build. After each step, load and compare player-facing progress.
- **Signals:** save file empty or truncated after a crash; old saves crash after an update; save from beta build silently loses data
  - Variant (roblox): Include DataStore version restore and snapshot restore in the suite, and test failed loads do not save defaults.
  - Variant (web): Include clearing site data and restoring from a save code or account, and test embedded and private modes.
- **Self-check (runtime):** Automate the checklist: for each scenario (kill mid-write, truncated main file, missing main file with backup, cleared web storage with export code, reinstall or backup restore, old-version fixtures, future-version save) restore a known progress snapshot, run the scenario, relaunch and compare progress facts. Pass when: Every scenario ends with the saved progress restored or a clear recovery message, and no scenario overwrites a recoverable save with defaults.
- **Concrete settings & micro-insights:**
  - Practitioner checklist: writes go through temp file plus rename with a .bak, and killing the process mid-save leaves a loadable save.
  - Same checklist: a corrupted main file, truncated by hand, loads from .bak with a message; every past release's sample save loads through the migration chain in an automated test; newer-version saves are refused with a clear message.
  - Same checklist: autosave runs only at safe points, rotates and never overwrites manual slots; a forced cloud conflict shows both saves and loads the one the player picks.
  - Same checklist: save works in editor but fails in build when writing next to the executable or into the project folder.
  - Corruption guide: interrupted writes are the most frequent cause of corruption; overlapping autosave and manual save can interleave data.
  - Migration guide: keep a backup before migration and migrate in memory, writing to a temp file and swapping, so an interrupted migration leaves the original untouched.
- **Trade-off:** The suite costs time on every platform and release, but catches unrecoverable save loss before players hit it.
- **Sources:** [1](https://www.skillsdirectory.com/skills/aimwear23-save-systems) [2](https://bugnet.io/blog/how-to-prevent-save-file-corruption-bugs-in-your-game) [3](https://toanlb.dev/en/posts/game-save-schema-migration-unity/) [4](https://qorpo.world/save-game-migration-recovery-testing)
- **Linked challenges:** `requires` `ch_atomic_save_write_recovery`: Atomic writes and backups are what recovery relies on.; `requires` `ch_save_migration_fixture_testing`: Fixture saves from past releases.; `pairs_with` `fm_android_backup_restore_untested`: Platform backup restore testing.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.76, novelty 0.55.

### A Godot character moves far too slowly, and slower still at higher frame rates (`fm_character_velocity_scaled_by_delta_twice`)
- **Symptom:** My character barely moves, and it moves differently when the game runs slower or faster.
- **Failure class:** physics_collision
- **Root cause:** A per-second speed multiplied by the step time becomes a per-step distance; if the mover multiplies by step time again, displacement shrinks with the step length and depends on tick rate.
- **Fix:** Keep CharacterBody velocity in units per second. Pass velocity directly to move_and_slide, and pass velocity times delta only to move_and_collide. Call both from _physics_process.
- **Signals:** character moves very slowly; motion vector instead of velocity
- **Self-check (static):** Scan scripts for assignments to velocity that multiply by delta before move_and_slide, and for move_and_slide calls outside _physics_process; flag move_and_collide calls that pass a raw per-second velocity. Pass when: No move_and_slide velocity is pre-multiplied by delta, and movement runs in _physics_process.
- **Concrete settings & micro-insights:**
  - Godot CharacterBody3D and CharacterBody2D docs: a common mistake is setting velocity to the desired velocity multiplied by delta, which produces a motion vector (meters or pixels) instead of a speed.
  - move_and_slide should run in _physics_process, because it uses the physics step's delta automatically; otherwise the simulation runs at an incorrect speed.
  - Godot character tutorial: move_and_collide takes a relative movement vector, typically velocity multiplied by the frame timestep delta.
  - Godot character tutorial warns to handle physics body movement in _physics_process and not to set position directly.
- **Trade-off:** None significant; using the physics step also keeps motion consistent.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/CharacterBody3D.xml) [2](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/CharacterBody2D.xml) [3](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/physics/using_character_body_2d.rst)
- **Linked challenges:** `same_root_cause` `fm_frame_rate_dependent_speed_high_refresh`: Motion scaled by the wrong time base.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### Jumps or falls reach different heights on different frame rates (`fm_acceleration_integrated_without_half_term`)
- **Symptom:** My jump is higher on my fast computer than on my slow one.
- **Failure class:** physics_collision
- **Root cause:** With variable steps, the order of updating velocity and position changes how much acceleration contributes, and the error per step depends on step length, so different frame rates follow different trajectories.
- **Fix:** Integrate accelerated motion with position += velocity * dt + 0.5 * acceleration * dt * dt, then velocity += acceleration * dt, or run it on a fixed step.
- **Signals:** jump height differs by frame rate
- **Self-check (measure):** Replay a scripted jump at a 30 fps and a 144 fps frame cap and compare apex height and landing time. Pass when: Apex height and time to land agree within a small tolerance across frame rates.
- **Concrete settings & micro-insights:**
  - Frame-rate independence write-up: velocity += acceleration * delta_time followed by position += velocity * delta_time gives different results at 60 fps and 30 fps.
  - The frame-rate independent form is position += velocity * delta_time + 0.5 * acceleration * delta_time^2, then velocity += acceleration * delta_time, which updates position with the average velocity over the step.
  - Evaluating motion from absolute elapsed time is always frame-rate independent because the number of iterations does not change elapsed time.
  - A function is frame-rate independent when one step of length x equals two steps whose lengths add to x.
- **Trade-off:** Fixed-step physics avoids the issue but needs interpolation for rendering.
- **Sources:** [1](https://marcospereira.me/2023/11/15/frame-rate-independent-lerp/)
- **Linked challenges:** `same_root_cause` `fm_frame_rate_dependent_speed_high_refresh`: Frame-rate dependent motion.; `pairs_with` `ch_interpolation_damping`: Frame-rate independent smoothing.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.68.

### Objects slow down or slide differently after changing the physics tick rate (`fm_physics_damping_depends_on_tick_rate`)
- **Symptom:** After I changed the physics rate, things slide farther or stop sooner than before.
- **Failure class:** physics_collision
- **Root cause:** Per-tick multiplicative damping compounds once per tick, so its per-second effect depends on how many ticks run per second.
- **Fix:** When changing physics ticks per second, retune damping values and compare motion over equal real time; do not assume a proportional change.
- **Signals:** damping changed after tick rate change
- **Self-check (measure):** Record a sliding body's speed over one second at the old and new tick rates after any tick-rate change. Pass when: Speed decay over equal real time matches the previous tuning within tolerance.
- **Concrete settings & micro-insights:**
  - Godot ProjectSettings: during each physics tick velocity is multiplied by 1.0 - combined_damp / physics_ticks_per_second.
  - Godot warns damping is simulation tick rate dependent; changing physics_ticks_per_second may significantly change outcomes and feel, and the needed damp change is not proportional.
  - Suggested damp values are 0 to 30; a value equal to or greater than the tick rate stops the object in one iteration.
  - Default physics ticks per second is 60; below about 30, physics behavior can break down.
- **Trade-off:** Higher tick rates improve fast-object accuracy but cost CPU.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/ProjectSettings.xml)
- **Linked challenges:** `same_root_cause` `fm_frame_rate_dependent_speed_high_refresh`: Step-count dependent update.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.66.

### Browser game bodies move on some frames and not others on high-refresh screens (`fm_arcade_fixed_step_stutters_on_high_refresh`)
- **Symptom:** Movement looks jerky on my high-refresh monitor even though the frame rate is high.
- **Failure class:** physics_collision
- **Root cause:** A fixed-step simulation rendered without interpolation shows zero or more steps per displayed frame, and when rendering outpaces the step rate some frames show no movement.
- **Fix:** Raise the Arcade fps to match high-refresh displays, or set fixedStep false to step once per frame with the frame's length, and check that gameplay stays consistent.
- **Signals:** bodies move on some frames and not on others
- **Self-check (measure):** Run the web build with requestAnimationFrame simulated at 144 Hz and record body positions each rendered frame; count frames with zero displacement while the body is moving. Pass when: A moving body changes position on nearly every rendered frame, or interpolation hides the steps.
- **Concrete settings & micro-insights:**
  - Phaser Arcade docs: with fixedStep true, the default, the world takes steps of 1 / fps seconds, as many each frame as needed, which can be none.
  - On a display that refreshes faster than fps, bodies move on some frames and not on others; raise fps, or set fixedStep false, which takes one step every frame as long as the frame was.
  - fps and timeScale are not used when fixedStep is false.
  - Default Arcade config shows fixedStep true and fps 60.
- **Trade-off:** fixedStep false makes motion depend on frame length unless other logic compensates; higher fps costs more steps.
- **Sources:** [1](https://phaser.io/oss/docs/phaser/concepts/physics/arcade)
- **Linked challenges:** `pairs_with` `fm_godot_physics_refresh_mismatch_jitter`: Refresh and step-rate mismatch.; `fix_conflicts_with` `fm_web_physics_step_once_per_animation_frame`: Disabling fixedStep removes stutter but can bring back frame-rate-dependent physics; prefer a higher step rate or interpolation when consistency matters.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.64.

### One action triggers the effect of a previous, different action (`fm_stale_previous_action_state_replayed`)
- **Symptom:** Using one move also plays the effect of an earlier move.
- **Failure class:** script_errors
- **Root cause:** A remembered value from an earlier action is sent with the next action, and the receiver starts the effect when either the current action or the stale value matches.
- **Fix:** Send only state that belongs to the current action, clear remembered 'last' values when an action ends, and start effects only from the current action type.
- **Self-check (runtime):** Perform action A with a variant, then action B, for every pair of actions that share state. Pass when: None of action A's effects play during action B.
- **Concrete settings & micro-insights:**
  - Stale cached state bugs appear only in sequences, so single-action tests pass.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/scripting/events/remote.md)
- **Linked challenges:** `pairs_with` `ch_run_state_shared_mutable_default`: State carried across runs.
- **Evidence prior:** single practitioner report, validity 0.58, novelty 0.55.

### The game does not pause during a transition even though pause was set (`fm_godot_pause_cleared_by_other_script`)
- **Symptom:** During a fade or transition, the game keeps running even though it should be paused.
- **Failure class:** script_errors
- **Root cause:** Another node's code keeps setting the tree back to unpaused, so a pause set elsewhere is immediately undone.
- **Fix:** Find every place that writes the paused state, give one owner control of pausing, and make other systems request pause instead of clearing it.
- **Self-check (runtime):** During each transition, log every write to the paused state with its source, and check the tree stays paused until the transition ends. Pass when: The game stays paused for the whole transition.
- **Concrete settings & micro-insights:**
  - The reported case was traced to selection-wheel code that constantly unpaused the game.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://forum.godotengine.org/t/get-tree-paused-true-not-working-when-setting-unrelated-node-process-mode-to-when-paused/96925)
- **Linked challenges:** `pairs_with` `ch_godot_pause_timer_default`: Pause behavior.; `pairs_with` `ch_godot_pause_survives_scene_change_menu_frozen`: Pause left on.
- **Evidence prior:** single practitioner report, validity 0.62, novelty 0.55.

### Wave 7 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Godot res:// is read-only in exports; saves go to user://. Unity relative paths can resolve to the project folder; use persistentDataPath.
- Unity WebGL persists persistentDataPath writes only with autoSyncPersistentDataPath true or a manual JS_FileSystem_Sync/FS.syncfs call.
- A failed load must not be replaced by defaults that the next save writes over the old file.
- Godot move_and_slide uses velocity per second and applies delta itself; do not multiply velocity by delta.
- Accelerated motion: position += v*dt + 0.5*a*dt^2 for frame-rate independence.

### Wave 8 challenge nodes (13)

Merged from the Wave 8 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### After a retry, old values, old start data or destroyed objects come back because state lives outside what the restart resets (`fm_restart_keeps_state_outside_restarted_scope`)
- **Symptom:** I press retry and the level starts with the old score or lives, the wrong character, or it freezes with an error.
- **Failure class:** script_errors
- **Root cause:** A restart re-runs only part of the setup. State held in code that runs once (constructors, module scope), in data carried over from the last start, or in references to objects destroyed by the previous run survives into the new run.
- **Fix:** Reset per-run state where the restart actually re-runs. In Phaser put resets in init(data), which runs on every start, not in the constructor, which runs once. Pass explicit data to restart, or pass {} to clear the data kept from the last start. Call this.data.reset() for scene data that should not survive, and keep module-level variables in one reset function. Assign scene properties such as the player on every create, so no property still points at an object destroyed by the previous run.
- **Signals:** Cannot read properties of undefined (reading 'velocity'); restart() with no data reuses the data from the last start; constructor runs once
- **Versions:** Phaser 3 and Phaser 4 scene lifecycle.
  - Variant (godot): Autoloads survive reload_current_scene and change_scene, so call one reset function that restores autoload values from constants before reloading; keep values that must persist, such as shop purchases, separate from values that must reset.
  - Variant (godot): If a restart leaves the player showing the death sprite, set the starting sprite or AtlasTexture region in the player's _ready(), and reset any dead flag there.
- **Self-check (runtime):** Play until a per-run value changes (score, lives, chosen character), restart or retry twice with different choices, and compare per-run values and object references with a fresh start. Scan scene classes for state set in the constructor and for restart() or start() calls without data. Pass when: After each restart every per-run value equals its fresh-start value, and no scene property references an object destroyed in the previous run.
- **Concrete settings & micro-insights:**
  - Phaser scenes skill (Phaser 4.3): constructor runs once, when the Scene is added; init(data) runs on every start and restart, so reset state there, not in the constructor.
  - Same skill: restart() with no data, or start(key) with none, reuses the data from the last start; pass {} to clear it.
  - Same skill: this.data belongs to the Scene and keeps its values across a restart until this.data.reset() is called.
  - Phaser forum, solved, 'This scene is not starting if you change variables': after returning to the menu and picking a different character, the fight scene failed with "Cannot read properties of undefined (reading 'velocity')" because this.player1 was assigned only inside an if for one character, so on the next run it still held the sprite destroyed when the scene stopped, whose body was removed. Fix: assign the sprite on every create.
  - Phaser forum, solved, 'Restarting entire game': global variables survived stopping scenes and launching the menu again; the accepted reply was window.location.reload(), which resets everything but also reloads assets. Prefer an explicit reset of the globals.
  - Phaser forum, solved, constructor and scene re-use: an instance variable kept its value from the previous scene run because the constructor runs once; a shutdown handler was needed to reset it.
- **Trade-off:** Resetting everything on restart loses values that should carry over, such as total score across levels; keep those in the registry or a deliberate persistent store.
- **Sources:** [1](https://raw.githubusercontent.com/phaserjs/phaser/master/skills/scenes/SKILL.md) [2](https://phaser.discourse.group/t/this-scene-is-not-starting-if-you-change-variables/14472.json) [3](https://phaser.discourse.group/t/restarting-entire-game/15457.json) [4](https://phaser.discourse.group/t/constructor-scene-re-use-and-parallel-instance/6613.json)
- **Linked challenges:** `same_root_cause` `fm_scene_restart_duplicates_long_lived_listeners`: Both are restart leftovers, but that node is about duplicated listeners rather than stale values.; `same_root_cause` `ch_godot_pause_timer_default`: That node also says to reset autoload state explicitly when restarting.; `same_root_cause` `ch_checkpoint_respawn_resets_or_repeats`: Respawn by reload rebuilds the scene but not autoload state.; `pairs_with` `fm_held_input_stuck_after_focus_loss`: Held input state can also be lost or carried wrongly across a restart.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.62.

### Starting another scene stops the caller, or launching a scene that is already running restarts it (`fm_scene_transition_call_stops_or_restarts_wrong_scene`)
- **Symptom:** My score display or timer stops when the next screen opens, or the on-screen display resets when something tries to show it again.
- **Failure class:** script_errors
- **Root cause:** Scene-control calls have side effects on the caller or on the target's existing state. Choosing the call by its name rather than its documented effect stops or restarts a scene that should keep running.
- **Fix:** Use launch to run a scene alongside the current one; start stops the calling scene and removes its timers. Before calling launch, run or switch on a scene that might already be running, paused or asleep, check isActive, because those calls restart it.
- **Signals:** this.scene.start shuts down the scene that called it; launch or run on a running Scene restarts it
- **Self-check (static):** List every scene.start, launch, run and switch call. Flag start used where the caller must keep running, and launch, run or switch on a key that may already be active without an isActive guard. In a runtime smoke test, start the overlay twice and check its state is kept. Pass when: No caller that must keep running uses start, and no already-running scene is restarted unintentionally.
- **Concrete settings & micro-insights:**
  - Phaser forum, solved, 'Registry doesn't work when scenes start later': the registry updates stopped because this.scene.start('SceneB') shut down the calling scene and removed its timer event; this.scene.launch starts the new scene in parallel and fixed it.
  - Phaser scenes skill: start(key) stops this Scene and starts key; launch(key) starts key alongside this Scene.
  - Same skill: starting a Scene which is already running, paused or asleep restarts it; this includes launch or run on a running Scene and switch to a paused Scene. Check this.scene.isActive(key) first.
  - Same skill: these methods are queued and run at the start of the next game step, so the other Scene is not running on the next line.
- **Trade-off:** Keeping both scenes running means both keep updating and receiving input; pause the one that should not react.
- **Sources:** [1](https://phaser.discourse.group/t/registry-doesnt-work-when-scenes-start-later/7172.json) [2](https://raw.githubusercontent.com/phaserjs/phaser/master/skills/scenes/SKILL.md)
- **Linked challenges:** `same_root_cause` `fm_restart_keeps_state_outside_restarted_scope`: An unintended restart also brings back restart-state problems.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### Data sent when waking or resuming a scene is ignored because init and create do not run again (`fm_wake_or_resume_data_never_reaches_init`)
- **Symptom:** I come back from a menu or mini-game and the level ignores what I chose or where I should appear.
- **Failure class:** script_errors
- **Root cause:** Waking or resuming a scene continues it without re-running its start callbacks, so start-time data handling never sees the new data.
- **Fix:** Read data sent to wake or resume in a WAKE or RESUME event listener, as (sys, data). Do not expect init or create to run again. Remove that listener on SHUTDOWN so it is not added again after a restart.
- **Signals:** init and create don't run again; WAKE
- **Self-check (runtime):** Sleep or pause the scene, wake or resume it with test data, and assert the scene applied that data. Pass when: Data passed to wake or resume is applied by the scene.
- **Concrete settings & micro-insights:**
  - Phaser scenes skill: data given to pause, resume, sleep, wake, and to a switch or run which wakes or resumes a Scene, reaches only that event's listeners, as (sys, data); init and create don't run again.
  - Phaser forum, solved, 'Scene wake data': data passed with this.scene.wake('mainscene', { exitpoint }) is read in a wake listener, this.events.on('wake', ...) with (sys, data).
  - Same thread: if the scene restarts, remove the pause and sleep listeners on shutdown to avoid duplicate handlers.
- **Trade-off:** Handling wake data in a listener adds a second entry path beside init; keep both calling one apply-data function.
- **Sources:** [1](https://raw.githubusercontent.com/phaserjs/phaser/master/skills/scenes/SKILL.md) [2](https://phaser.discourse.group/t/scene-wake-data/6297.json)
- **Linked challenges:** `same_root_cause` `ch_godot_signal_missed_after_scene_change`: Both lose data passed across a scene change because the receiver's handler does not run at that moment.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.66.

### Restart makes the scene run twice as fast because cleanup removed the shutdown handler that stops the old run (`fm_cleanup_handler_removed_by_broad_off_call`)
- **Symptom:** Every time I restart, the game, particles or animations run faster and faster.
- **Failure class:** script_errors
- **Root cause:** Engine lifecycle events carry the engine's own cleanup listeners. A broad off call removes them, so the old run is never torn down and keeps updating alongside the new run.
- **Fix:** Never remove all listeners for a lifecycle event the engine itself uses. Register cleanup with once('shutdown', handler) and remove only your own named listeners. Do not call off('shutdown') or off('destroy') with no function, and do not remove the scene's update handling.
- **Signals:** frequency doubles; sprite animations doubles too; did not let the scene shut down
- **Self-check (static):** Search for off( calls on scene or system event emitters that pass only an event name, especially SHUTDOWN, DESTROY and update. Then restart the scene three times and measure update or emission rate. Pass when: No broad off call targets a lifecycle event, and the update or emission rate stays the same after repeated restarts.
- **Concrete settings & micro-insights:**
  - Phaser forum, solved, Phaser 3.85 and 3.86: particle emitter frequency doubled with each scene.restart, and sprite animations doubled too. The cause was this.events.off(Phaser.Scenes.Events.SHUTDOWN), which did not let the scene shut down; the author had chained off(SHUTDOWN).once(SHUTDOWN, ...) thinking it re-armed the handler.
  - Same thread: adding this.events.off('update') hid the symptom but the scene still needs to update after restarting, so it was removed again.
  - Same thread: game objects on the scene update list or display list are destroyed automatically when the scene stops or restarts.
  - Phaser events guide, already recorded: removeAllListeners on the scene events removes the scene system's own listeners.
- **Trade-off:** Named off calls are more verbose than off(event), but they cannot remove engine listeners.
- **Sources:** [1](https://phaser.discourse.group/t/increasing-the-speed-of-particle-emitter-after-scene-restarts/14843.json) [2](https://phaser.io/oss/docs/phaser/concepts/events)
- **Linked challenges:** `same_root_cause` `fm_scene_restart_duplicates_long_lived_listeners`: Both make work run multiple times after restart; that node is about listeners added again, this one about the old run never stopping.; `fix_conflicts_with` `fm_scene_restart_duplicates_long_lived_listeners`: Cleaning up listeners with a broad off on SHUTDOWN removes the engine's shutdown handling; remove only named listeners.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.7.

### The game runs faster after every restart because each restart starts another render loop (`fm_render_loop_started_again_on_restart`)
- **Symptom:** After I restart, everything moves faster than before, and faster again after each restart.
- **Failure class:** script_errors
- **Root cause:** A frame loop registered with the browser keeps running until explicitly stopped. Starting it again on each restart adds loops, so updates run once per loop per frame.
- **Fix:** Start the render loop once, outside any init or restart function. When rebuilding a scene, dispose the old scene but do not start a new render loop.
- **Signals:** speed increases every time button restart game is pressed; create a new renderLoop whereas the previous one still exists
- **Self-check (runtime):** Count update calls per animation frame before and after three restarts, or compare a fixed animation's progress over one second. Pass when: Updates per frame and animation speed stay the same after repeated restarts.
- **Concrete settings & micro-insights:**
  - Babylon.js forum, solved: particle animation speed increased every time 'restart game' was pressed. The accepted cause was that a new render loop was created while the previous one still existed; in the Playground the loop is set up once.
  - Same thread: calling engine.stopRenderLoop() did not help the reporter; moving engine.runRenderLoop() outside the init/reinit function fixed it.
  - Same thread: scene.dispose did nothing at first because the scene was not held in a variable the dispose call could reach.
- **Trade-off:** A single loop lives for the page lifetime; if rendering must pause, use stopRenderLoop on that one loop rather than creating a new one.
- **Sources:** [1](https://forum.babylonjs.com/t/particlesystem-faster-animation-after-each-scene-dispose/6920.json)
- **Linked challenges:** `same_root_cause` `fm_cleanup_handler_removed_by_broad_off_call`: Both make the game run faster after each restart, by different mechanisms.; `same_root_cause` `ch_browser_restart_listener_leak`: Per-run registrations that survive a restart accumulate with every retry.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.62.

### A shared value is shown only if it was set once before, because the first assignment fires a different event (`fm_event_name_differs_for_first_assignment`)
- **Symptom:** The name or score I entered shows up only sometimes, depending on whether it was set before.
- **Failure class:** script_errors
- **Root cause:** Some data stores raise one event when a key is created and another when it changes. A listener for only the change event misses the first write.
- **Fix:** Listen for both events, or create the key with a default value before anyone listens, so later writes fire changedata. Do not assume the first write and later writes raise the same event.
- **Signals:** SET_DATA; CHANGE_DATA; changedata
- **Self-check (runtime):** From a fresh start, write the shared key once and check that every listener reacted; then write it again and check again. Pass when: Listeners react to both the first write and later writes.
- **Concrete settings & micro-insights:**
  - Phaser forum, solved: a UI scene wrote this.scene.registry.set('pat', value) and the main scene listened to changedata; the log appeared only when the UI scene had first run this.registry.set('pat', 'boop').
  - Accepted answer: SET_DATA means the item was created; CHANGE_DATA means an existing item's value was set. Set the key to a default first.
- **Trade-off:** Pre-creating keys adds setup, but makes every later write a change.
- **Sources:** [1](https://phaser.discourse.group/t/weird-unexpected-behavior-with-this-registry-set/14537.json)
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.7.

### After dying, UI or tool scripts act on the old character that is already gone (`fm_respawn_script_reads_previous_character`)
- **Symptom:** After I die and come back, a button, tool or health display stops working or uses the old character.
- **Failure class:** script_errors
- **Root cause:** Respawn replaces the character in steps. Scripts that restart early in that sequence can read the previous character, which is no longer in the world.
- **Fix:** In LocalScripts under StarterGui or StarterPack, do not trust Player.Character right away. Check that Character exists and Character.Parent is not nil, or wait for CharacterAdded and then for the character to be parented, and re-bind on each respawn.
- **Signals:** may refer to the old model whose Parent property is nil; CharacterAdded
- **Self-check (runtime):** Kill and respawn the player three times in a playtest. In each StarterGui and StarterPack LocalScript, log whether Player.Character.Parent is nil when it first reads the character, and check for errors after each respawn. Pass when: No respawn leaves a script using a character whose Parent is nil, and no errors appear after respawn.
- **Concrete settings & micro-insights:**
  - Roblox Player docs: LocalScripts cloned from StarterGui or StarterPack into PlayerGui or Backpack are often run before the old character model is replaced, so Player.Character may refer to the old model whose Parent is nil; check that the parent of Character is not nil before using it.
  - Same docs: use CharacterAdded to detect when a character loads, and avoid GetPropertyChangedSignal on the Character property.
  - Player LoadCharacterAsync order: Character is set and the old character removed, CharacterAdded fires, then later the character's Parent is set to the DataModel, the rig builds, and the character moves to the spawn. So CharacterAdded fires before the character is parented to Workspace.
- **Trade-off:** Waiting for the character adds a short delay to UI setup; use it only for code that needs the character.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Player.yaml)
- **Linked challenges:** `same_root_cause` `ch_roblox_starter_script_respawn_lifecycle`: That node covers which client scripts restart on respawn; this one covers reading the old character during respawn.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.64.

### A restart or menu button does nothing because the callback's this is the button, not the scene (`fm_scene_callback_loses_scene_context`)
- **Symptom:** I click the restart button and nothing happens.
- **Failure class:** script_errors
- **Root cause:** A function callback is called with the emitter's context, not the enclosing object. Code that reads this inside it acts on the wrong object.
- **Fix:** Use an arrow function for callbacks that need the scene, or pass the scene as the callback context. From a button, the scene is this.scene.scene.
- **Signals:** this in your callback refers to the button sprite; this.scene.scene
- **Self-check (runtime):** Click every button that changes scenes or restarts, and check the scene actually changes and no error is logged. Statically flag plain function callbacks that use this.scene or this.<scene property>. Pass when: Every scene-changing button performs its change without errors.
- **Concrete settings & micro-insights:**
  - Phaser forum, solved: button.on('pointerup', function() { this.scene.restart() }) did not restart; this in the callback referred to the button sprite. An arrow function fixed it.
  - Same thread: to get the scene from the button, use this.scene.scene.
  - Phaser common errors guide: this is undefined in a callback when a method is passed without its object, for example this.time.delayedCall(500, this.explode); use an arrow function or pass the context.
- **Trade-off:** Arrow functions cannot be removed by reference unless stored; keep a reference if the listener must be removed on shutdown.
- **Sources:** [1](https://phaser.discourse.group/t/the-scene-doesnt-restart/8470.json) [2](https://blog.petehouston.com/posts/phaser-common-errors/)
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.45.

### Saving one setting or slot wipes the other saved settings in the same file (`fm_settings_file_rewritten_without_loading_existing`)
- **Symptom:** My high score is remembered, but the game keeps showing the first-time popup again, or my other saved characters vanish whenever I save a new one.
- **Failure class:** persistence_data_loss
- **Root cause:** A whole-file save writes exactly what the in-memory object holds, so an object that was never loaded from disk replaces the file with only the keys set in this session.
- **Fix:** Before changing one key in a shared settings, config or slot file, load the existing file into the same object, change only that key, then save. Never save a freshly created empty container over a shared file. Keep separate files only when the data really is independent.
- **Signals:** settings reset after saving another setting; config files will not merge on their own; saved entries overwrite each other
  - Variant (godot): Call ConfigFile.load(path) on the object before set_value and save; drop set_section calls that reset a section on a new ConfigFile. Avoid spaces in section and key names.
  - Variant (core): Any key-value or JSON settings store written as a whole file must be read-modify-write: read, merge the change, write.
- **Self-check (runtime):** Save value A through one code path, then save value B through every other code path that writes the same file, restart, and read both. Also scan for save calls on a newly constructed settings object with no preceding load of the same path. Pass when: Every previously saved key is still present after each later save, and every writer of a shared file loads it before saving.
- **Concrete settings & micro-insights:**
  - Godot forum 55869 (Godot 3.5): the high score saved on every launch and deleted the other contents of the config file; the fix was to load the file first (if con.load(path) == OK) before set_value and save, instead of calling set_section on a new ConfigFile.
  - Godot forum 109721 (Godot 4): saved characters kept overwriting each other because each save created a new empty ConfigFile; the reply explained that config files will not merge on their own.
  - Godot ConfigFile docs: save() overwrites the file if it already exists, and set_value, clear and erase_section only change what is loaded in memory.
  - Godot ConfigFile docs: section and property names can't contain spaces; anything after a space is ignored on save and on load.
- **Trade-off:** Loading before every write adds a read and can fail if the file is corrupt; handle a failed load by keeping the old file rather than replacing it with an empty one.
- **Sources:** [1](https://forum.godotengine.org/t/configfile-save-conflict-problems/55869.json) [2](https://forum.godotengine.org/t/cfg-overwriting-sections/109721.json) [3](https://raw.githubusercontent.com/godotengine/godot-docs/master/classes/class_configfile.rst)
- **Linked challenges:** `same_root_cause` `fm_save_written_to_readonly_project_path`: One report also saved to res://, which fails in exports.; `pairs_with` `ch_atomic_save_write_recovery`: A failed load before a merge must not lead to overwriting the file.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.75, novelty 0.7.

### Browser save reads back as unusable text because an object was stored without converting it to JSON (`fm_localstorage_object_stored_without_serialization`)
- **Symptom:** My browser game remembers things during play, but after a refresh the saved level or score is missing or the load button does nothing.
- **Failure class:** persistence_data_loss
- **Root cause:** String-only storage converts non-string values with their default text form, so an object saved directly becomes placeholder text and its fields are gone.
- **Fix:** Always write objects with JSON.stringify and read them with JSON.parse inside try/catch. Store each saved field in a form that survives the string conversion, and treat a loaded value that is not valid JSON as a damaged save, not as a new game.
- **Signals:** [object Object]; LocalStorage only holds string key/value pairs; saved level is empty after refresh
  - Variant (phaser): Keep game state in a plain object, save with localStorage.setItem(key, JSON.stringify(state)) and load with JSON.parse(localStorage.getItem(key)) inside try/catch.
  - Variant (web): Same rule for any browser game or engine bridge that writes to localStorage.
- **Self-check (static):** Scan web save code for localStorage.setItem or sessionStorage.setItem calls whose value is not passed through JSON.stringify, and for getItem results used without JSON.parse. Then save, reload the page and compare the loaded object with the saved one. Pass when: Every stored object is stringified and parsed, and the reloaded object equals the saved object.
- **Concrete settings & micro-insights:**
  - Phaser forum thread 'Cannot load localStorage': the saved playerData.level came back empty on the menu; a reply explained that localStorage only holds string key/value pairs and advised JSON.stringify and JSON.parse.
  - Phaser save tutorial: localStorage only stores strings, so objects must be serialized to JSON, and JSON.parse should be wrapped in try/catch.
  - Signal: a stored object read back as the text [object Object].
- **Trade-off:** JSON loses Map, Set and non-finite numbers, so serialization still needs the conversions in the JSON data-loss node.
- **Sources:** [1](https://phaser.discourse.group/t/cannot-load-localstorage/2931.json) [2](https://generalistprogrammer.com/tutorials/phaser-save-system-tutorial)
- **Linked challenges:** `same_root_cause` `fm_json_drops_maps_sets_and_nonfinite_numbers`: Both lose data because of what the storage format can represent.; `pairs_with` `fm_parallel_browser_tabs_overwrite_save`: Browser storage pitfalls for web saves.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.75, novelty 0.6.

### Playing in two browser tabs makes one tab's progress overwrite the other's (`fm_parallel_browser_tabs_overwrite_save`)
- **Symptom:** I had the game open in two tabs, and when I came back one game's progress had replaced the other.
- **Failure class:** persistence_data_loss
- **Root cause:** Tabs of one origin share storage but not memory, so independent in-memory states race to write the same key and the last writer wins without any error.
- **Fix:** Store a session or game id with the save and only restore a save whose id matches the current session, or listen for the storage event and reload or merge when another tab writes. For engine builds, warn or pause saving when a second tab of the game is open.
- **Signals:** progress overwritten by another tab; later write overwrites the earlier
  - Variant (web): Generate a session id per new game, store it with the save, and check it on read; or handle window storage events to react to other tabs.
- **Self-check (runtime):** Open the web build in two tabs, make different progress in each, save in tab A then tab B, reload both, and compare. Check whether the save carries a session id or the code listens for storage events. Pass when: Neither tab's progress is silently replaced; a conflict is detected, kept separate by session id, or shown to the player.
- **Concrete settings & micro-insights:**
  - Practitioner write-up on localStorage traps: a user opens two tabs and plays two games, and the later write overwrites the earlier; the suggested simpler approach is a game ID generated for every new game, checked on read.
  - Same write-up: the storage event helps detect writes from other tabs; relying on sessionStorage lifecycle is discouraged because tab crash recovery and mobile app switching make it unpredictable.
  - Godot web export docs: user:// maps to IndexedDB in web exports, so the same shared-origin storage is used by every tab.
- **Trade-off:** Per-session ids keep tabs separate but can leave several saves; merging needs a rule for which progress wins.
- **Sources:** [1](https://dev.to/no_momo/a-scoreboard-that-survives-refresh-and-three-real-localstorage-traps-3nii) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/export/exporting_for_web.rst)
- **Linked challenges:** `same_root_cause` `ch_cloud_save_conflict_timestamp_lock`: Two writers of one save without conflict detection.; `pairs_with` `fm_indexeddb_upgrade_blocked_by_other_tab`: Other multi-tab browser storage problem.
- **Evidence prior:** single practitioner report, validity 0.6, novelty 0.7.

### A setting or progress change shows in the game but is gone next launch because the write failed silently (`fm_save_write_failure_ignored_while_memory_updates`)
- **Symptom:** I changed a setting and it worked, but the next time I started the game it was back to the old value.
- **Failure class:** persistence_data_loss
- **Root cause:** A save API that updates memory first and reports disk failure only through a return value lets callers ignore the failure, so the session shows data that was never stored.
- **Fix:** Treat a save as done only when the write reports success. Check the result of every save call, log failures without paths or personal data, keep the previous file, and tell the player when progress could not be saved.
- **Signals:** failed to save; setting reverted after restart; won't persist to the next game session
  - Variant (bevy): Check the Result returned by Persistent::set, update or persist; on error keep or restore the previous value and surface a save failure.
- **Self-check (runtime):** Make the save location unwritable in a test (read-only directory or blocked storage), change a saved value, check that the game detects and reports the failure, restore write access, restart and read the value. Pass when: Every failed write is detected and reported, and no change is presented as saved when its write failed.
- **Concrete settings & micro-insights:**
  - bevy-persistent README: set and update write the resource to disk before returning; if any failure happens (for example no permission to read or write the path), the error is returned, but the underlying object is updated and visible for the rest of the game, and it won't persist to the next session.
  - Same README: frequently updated resources can be changed directly and persisted later with persist().
  - Same README: a revert-to-default-on-deserialization-error option resets unreadable stored data to defaults.
- **Trade-off:** Showing a save error interrupts play, but silent failure loses progress without explanation.
- **Sources:** [1](https://raw.githubusercontent.com/umut-sahin/bevy-persistent/main/README.md)
- **Linked challenges:** `same_root_cause` `fm_load_error_replaced_by_fresh_save`: Reverting unreadable data to defaults can discard recoverable settings.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.65.

### Autosaves that overlap, or a save that deletes the old file first, leave a broken save (`fm_overlapping_autosaves_corrupt_save`)
- **Symptom:** Sometimes after an autosave my save won't load, or the save slot is empty.
- **Failure class:** persistence_data_loss
- **Root cause:** Concurrent or destructive save sequences can remove the last good copy before the new copy is durable, so an interruption leaves no valid save.
- **Fix:** Allow only one save at a time with a lock, queue or by cancelling the old autosave cleanly. Write the new save under a new name with a timestamp, verify it with a checksum, and delete the previous file of that slot only after the new one is good. Keep at least two alternating autosave files.
- **Signals:** save slot empty after autosave; save won't load after autosave
  - Variant (unreal): Serialize autosaves with a semaphore or queue, write timestamped slot files, verify checksums, and keep the previous file until the new one is verified.
- **Self-check (runtime):** Trigger autosaves faster than they complete, including on slow storage, and kill the game during overlapping saves; then load and check that the newest or previous save loads and passes its checksum. Pass when: No interrupted or overlapping save leaves the slot without a loadable, checksum-valid file.
- **Concrete settings & micro-insights:**
  - Meta Horizon Unreal save best practices: do not let an autosave process start while an old one is still running; use a semaphore, queue, or abort the old autosave cleanly.
  - Same page: have at least two files that are alternated between and keep the old one as a backup; limit how many are kept to avoid bloating cloud backup.
  - Same page: name the save with a slot prefix and timestamp and do not delete the previous file of that slot until the new one is correctly written; on load, if the integrity check fails, use the previous good file.
  - Same page: store an integrity check such as a checksum in the save; incomplete JSON usually indicates an interrupted save.
- **Trade-off:** Alternating files use more storage and count toward cloud backup size.
- **Sources:** [1](https://developers.meta.com/horizon/documentation/unreal/ps-save-game-best-practices/)
- **Linked challenges:** `same_root_cause` `ch_atomic_save_write_recovery`: Both protect the previous good save during writing.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### Wave 8 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Load a shared settings or config file before changing one key; saving a fresh object overwrites the other keys.
- Only one save or autosave should run at a time, and the previous file stays until the new one is verified.

### Wave 9 challenge nodes (4)

Merged from the Wave 9 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Changing one copy of an object changes all copies, or the next level, because they share one cached resource, material or asset (`fm_shared_cached_resource_carries_runtime_edits`)
- **Symptom:** When I hit one enemy, all the others lose health too, or the enemies on the next level are already hurt.
- **Failure class:** script_errors
- **Root cause:** A loaded resource, asset or module is cached and shared by every user, so a runtime write meant for one instance changes the shared object that all other instances read.
- **Fix:** Keep changing per-instance state on the instance (node, component or object), not in a shared resource or asset. When each instance must modify the resource itself, give it its own copy: duplicate it when the instance starts, mark it local to the scene, or use the engine's per-object material instance. Test with at least two instances.
- **Signals:** all enemies lose health; shared resource; material (instance); Local to Scene
  - Variant (godot): Keep per-instance values on the node, call duplicate(true) on the resource in _ready, or enable resource_local_to_scene on the resource itself (not the node). CACHE_MODE_IGNORE_DEEP loads a fresh copy.
  - Variant (unity): For a per-object material change use Renderer.material (a clone that must be destroyed later) or a MaterialPropertyBlock; never write to sharedMaterial at runtime. For ScriptableObject assets, keep runtime state in a copy or on the component, because the asset is shared and the editor keeps changes made in Play mode.
  - Variant (roblox): Do not store per-object state in a ModuleScript table; require returns the same table to every script on the same side. Keep per-object state in the object or in a table keyed by instance, and remember client and server each have their own copy.
- **Self-check (runtime):** Spawn two instances that use the same resource, asset or module, change the runtime value on one, and read the other. Reload the scene and check that new instances start from the design defaults. Pass when: The second instance and instances created after a reload keep their original values.
- **Concrete settings & micro-insights:**
  - Godot forum 106393 (Godot 4.4, solved): instantiating a scene repeatedly shares the resources its nodes reference, such as a CircleShape2D in a CollisionShape2D; the replies point to resource_local_to_scene on the resource, or ResourceLoader.load with CACHE_MODE_IGNORE_DEEP.
  - Godot Resource docs: resources are shared by default; if resource_local_to_scene is true, the resource is duplicated for each instance of all scenes using it.
  - Bugnet investigation (worked example; it says the game and reports are made up and the bug and fix are real): all slimes used one EnemyStats resource, so one hit hurt all slimes and the next floor started damaged. Fixes: keep health on the node, duplicate(true) in _ready, or Local to Scene. Materials have the same trap. One instance can never show the bug.
  - Unity Renderer.material docs: reading or assigning material clones the shared material and uses the clone for this object only; the caller must destroy that instance, because destroying the GameObject does not.
  - Unity Renderer.sharedMaterials docs: modifying a material in sharedMaterials changes the appearance of all objects using it, and changes material settings stored in the project too; modifying it is not recommended.
  - Roblox ModuleScript docs: a ModuleScript runs once per Luau environment and returns the exact same value for later require calls, so a table stored in a module is shared by every script on that side.
- **Trade-off:** Copying large resources such as textures or meshes per instance wastes memory; copy only small data resources, or keep state on the instance.
- **Sources:** [1](https://forum.godotengine.org/t/what-is-cached-when-i-load-a-scene/106393.json) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/classes/class_resource.rst) [3](https://bugnet.io/blog/hit-one-enemy-all-of-them-lose-health-godot-investigation) [4](https://docs.unity3d.com/ScriptReference/Renderer-material.html) [5](https://docs.unity.com/en-us/engine/7000.0/script-reference/unityengine/renderer/sharedmaterials) [6](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/ModuleScript.yaml)
- **Linked challenges:** `same_root_cause` `ch_unity_scriptableobject_progress_lost_in_build`: Same shared asset, seen as progress that survives editor play but not a build.; `same_root_cause` `ch_run_state_shared_mutable_default`: A mutable default shared by every instance carries state between runs.; `pairs_with` `ch_procgen_prefab_embedding`: That node notes Godot returns a cached resource when loaded again and advises duplicate() before modifying a placed copy.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.66.

### A feature quietly stops working and nothing is printed because the error was caught by pcall, xpcall or try/catch and the failure result was never checked (`fm_caught_error_result_ignored`)
- **Symptom:** Part of my game just stops working and there is no error message anywhere.
- **Failure class:** script_errors
- **Root cause:** A protected call converts an error into a return value. If that value is discarded, the failure leaves no log and no unhandled-error event, so the feature fails silently.
- **Fix:** After every protected call, check the success value and report a failure with warn or the engine's error log, including the error message and what was being done. Use xpcall with debug.traceback when the line matters. Make automated tests fail when a protected call fails unexpectedly.
- **Signals:** pcall result ignored; no error in Output
  - Variant (roblox): Check the boolean from pcall/xpcall and warn with the error; do not rely on ScriptContext.Error to see caught errors. Collect warn output with LogService.MessageOut in tests.
- **Self-check (static):** Scan scripts for pcall or xpcall calls whose first return value is not stored or checked, and for empty catch blocks. Then run a playthrough while collecting Output errors and warnings, and fail if a protected call returned false without a warning. Pass when: Every protected call checks its success value, and every unexpected failure produces a warning or error in the collected log.
- **Concrete settings & micro-insights:**
  - Luau library reference: pcall returns true followed by the return values on success, and false followed by the error object on error. xpcall calls its error handler with the error object and returns false followed by the handler's first return value.
  - Luau library reference: if the xpcall error handler itself raises an error, xpcall returns false followed by a special error message.
  - Roblox ScriptContext.Error docs: it fires when an unhandled error occurs while running a script, from the error-reporting path when a thread terminates with an error. An error caught by pcall is handled, so a listener on this event does not see it.
  - Roblox LogService.MessageOut docs: it fires whenever a message is logged through the engine's output system, including print and warn, so a failure reported with warn can be collected by a test.
- **Trade-off:** Catching errors keeps one failure from stopping a whole script, but only if every failure is reported or handled on purpose.
- **Sources:** [1](https://luau.org/library) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/ScriptContext.yaml) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/LogService.yaml)
- **Linked challenges:** `pairs_with` `fm_test_passes_while_runtime_errors_logged`: That node fails runs that log errors; caught errors never reach the log unless reported.; `pairs_with` `fm_roblox_server_boot_crash_wrong_spawn_no_hud`: Starting each service in pcall isolates boot failures only if each failure is reported.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### An async load or save stops halfway with no error in the Console because the task was never awaited (`fm_fire_and_forget_async_exception_unobserved`)
- **Symptom:** Loading or saving sometimes stops halfway, and the console shows no error.
- **Failure class:** script_errors
- **Root cause:** An asynchronous operation stores its exception in its task object instead of raising it on the caller, so a task that is neither awaited nor checked fails without any log.
- **Fix:** Await async methods, or when intentionally not awaiting, attach a continuation that logs faults. Avoid async void except for event handlers, and wrap those bodies in try/catch that logs. Optionally install a TaskScheduler.UnobservedTaskException logger at startup. With UniTask, unhandled exceptions go to UniTaskScheduler.UnobservedTaskException, which logs them by default.
- **Signals:** A Task's exception(s) were not observed; async void; UnobservedTaskException
  - Variant (unity): Await the task, or add ContinueWith that logs IsFaulted; wrap async void event handlers in try/catch. UniTask logs unhandled exceptions through UniTaskScheduler.UnobservedTaskException by default; call Forget() on UniTaskVoid.
- **Self-check (static):** Scan C# for async calls whose returned Task or UniTask is discarded without await or Forget, and for async void methods without try/catch. Run a playthrough with a startup handler on TaskScheduler.UnobservedTaskException and fail if it fires. Pass when: Every async call is awaited, returned or has a fault logger, and no unobserved task exception is recorded during the playthrough.
- **Concrete settings & micro-insights:**
  - Bugnet fix guide (practitioner): an async Task method that throws stores the exception in the Task; if nothing observes it, it is invisible until the Task is collected, when TaskScheduler.UnobservedTaskException fires, which Unity doesn't log by default. The guide suggests logging that event and setting it observed.
  - Same guide: reserve async void for event handlers and wrap the body in try/catch; for intentional fire-and-forget use ContinueWith and log when the task IsFaulted.
  - UniTask README: when an exception is not handled in an async method, it is propagated finally to UniTaskScheduler.UnobservedTaskException, whose default is to write the log as an exception. OperationCanceledException is silently ignored there. async UniTaskVoid reports errors immediately to that handler; Forget() is called to dismiss the warning.
  - Jackson Dunstan (2016 article): an exception thrown in a Unity coroutine terminates that coroutine while Unity logs it and carries on, so the starter never learns of it. C# does not allow a yield inside a try block with a catch clause (CS1626); wrap the iterator and catch around each MoveNext call instead.
- **Trade-off:** A global unobserved-exception logger reports failures late, at collection time; awaiting or logging at the call site is clearer.
- **Sources:** [1](https://bugnet.io/blog/fix-unity-async-await-unobserved-task-exception) [2](https://raw.githubusercontent.com/Cysharp/UniTask/master/README.md) [3](https://www.jacksondunstan.com/articles/3718)
- **Linked challenges:** `same_root_cause` `fm_caught_error_result_ignored`: Both hide a failure because the error is held somewhere the caller never reads.; `pairs_with` `fm_web_production_errors_not_captured_or_unnamed`: Unobserved task failures never reach a production error reporter.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.64.

### A Roblox script stops with 'Error occurred, no output from Luau.' and no line number because error() was given nothing or nil (`fm_roblox_error_raised_with_nil_message`)
- **Symptom:** My script stops and the output only says an error occurred, with no message and no line.
- **Failure class:** script_errors
- **Root cause:** An error raised with a nil message carries no text, so the runtime prints a generic line without a location and the failure cannot be traced.
- **Fix:** Always pass a string to error(), naming the system and what went wrong. Before passing a caught error on, check that it is not nil. For a check that is expected to fail sometimes, warn and return instead of raising.
- **Signals:** Error occurred, no output from Luau.; Error occurred, no output from Lua.
- **Self-check (static):** Search scripts for error() with empty parentheses and for error() calls whose argument is a variable that can be nil, such as the second result of pcall. Run a playthrough and collect Output. Pass when: Every error() call passes a non-nil message, and the Output never shows 'Error occurred, no output from Luau'.
- **Concrete settings & micro-insights:**
  - RoCode error page (practitioner guide): 'Error occurred, no output from Luau.' means a script stopped with an error that had no text, because code called error() with nothing, or error(x) while x is nil, for example the second value of a pcall that did not fail. No message means no line number to show.
  - Same guide: older Studio builds print 'Error occurred, no output from Lua.'
- **Trade-off:** Raising an error stops the caller unless it is protected; expected failures may be better reported with warn and a return.
- **Sources:** [1](https://www.rocode.app/errors/error-occurred-no-output-from-luau)
- **Linked challenges:** `pairs_with` `fm_caught_error_result_ignored`: An error raised with a nil message leaves whatever catches it without useful error text.
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.55.

### Wave 9 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Check the success value of every pcall or xpcall and report failures; await async tasks or log their faults.
- Keep per-instance runtime state off shared resources, materials and module tables, or give each instance a copy.

### Wave 10 challenge nodes (4)

Merged from the Wave 10 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Roblox require by asset id fails with 'Unable to find module for asset id' because the uploaded asset is not a ModuleScript named MainModule (`fm_roblox_require_asset_id_not_mainmodule`)
- **Symptom:** My game can't load a library I uploaded, and the output says it can't find the module for that asset id, even though I named it MainModule.
- **Failure class:** script_errors
- **Root cause:** Loading a module by asset id looks the asset up by a fixed contract: it must be a module of the right class with a fixed name, loaded from the right side. A name match alone does not satisfy the contract, so an asset that looks right still fails to load.
- **Fix:** Make sure the uploaded asset is a ModuleScript, not a Script or LocalScript, and that it is named MainModule. Call require on the asset id only from a server Script. If the library is yours, insert it from the Toolbox, place the ModuleScript under the script that needs it, and use require on that instance instead of the asset id.
- **Signals:** Unable to find module for asset id; Does the asset have a ModuleScript named "MainModule"
- **Self-check (static):** Find every require call whose argument is a number or an asset id. For each one, confirm it runs in a server Script, and check in Studio that the referenced asset is a ModuleScript named MainModule. Scan server Output during a playtest for the asset-id module error. Pass when: Every require by asset id is on the server and points at a ModuleScript named MainModule, and no playtest logs 'Unable to find module for asset id'.
- **Concrete settings & micro-insights:**
  - Roblox forum thread (2021): loading a module by asset id failed with 'Unable to find module for asset id' although the item was named MainModule; the accepted reply found the asset was a Script, not a ModuleScript, and the author acknowledged the mistake.
  - Reply in that thread: an alternative is to insert the asset through the Toolbox, put it under the script, and require the ModuleScript instance directly.
  - Roblox require reference: if the ModuleScript has been uploaded to Roblox with the instance named MainModule, it can be loaded by calling require on the asset id, though only on the server.
  - Requiring code by asset id runs code from outside the place. Treat third-party asset ids as untrusted, the same way free-model backdoors load remote modules.
- **Trade-off:** Loading by asset id lets a library update outside the place, but the place then depends on an external asset and its permissions; a copy inside the place is easier to review and version.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/globals/LuaGlobals.yaml)
- **Linked challenges:** `pairs_with` `ch_roblox_free_model_remote_require_backdoor`: require by asset id is also how free-model backdoors load remote code; review any asset id a project requires.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.62.

### Bevy removal observers on children cannot see the parent relationship when the children are despawned through despawn_related (`fm_bevy_despawn_related_hides_relationship_from_removal_observers`)
- **Symptom:** When I delete a parent object, the cleanup that should run for its children acts as if the children never had a parent.
- **Failure class:** script_errors
- **Root cause:** A bulk removal tears down the link between parent and children before the children's own removal callbacks run, so callbacks that inspect that link observe a state that no longer reflects why the child is being removed.
- **Fix:** Upgrade to Bevy 0.17.0 or later, where observers can still see relationship data during despawn_related. On Bevy 0.16, read the related children into a temporary list before despawning them, so cleanup can use that list, or do the cleanup from the parent's own removal instead of relying on the child's relationship inside its observer.
- **Signals:** despawn_related; Entity should have a ChildOf relationship
- **Versions:** Broken in Bevy 0.16.1; fixed in v0.17.0 by PR 20258.
- **Self-check (runtime):** Read the Bevy version from Cargo.lock. In a test, spawn a parent with children, attach an OnReplace or OnRemove observer to the child component that records whether the child still has ChildOf, call despawn_related on the parent, and check the recorded values. Pass when: On Bevy 0.17.0 or later, each child's removal observer still sees ChildOf; on earlier versions, the project does not rely on the relationship inside those observers, or copies the children first.
- **Concrete settings & micro-insights:**
  - Bevy issue 20106 (Bevy 0.16.1): commands.entity(root).despawn_related::<Children>() called take on the RelationshipTarget, and its hooks removed ChildOf from every child before the children despawned, so the children's OnReplace observers could not see the relationship and a check for ChildOf returned false.
  - PR 20258, released in v0.17.0, is titled as fixing observers' access to relationship data during despawn_related.
  - Workaround given for versions before the fix: copy the children with get into a temporary list before despawning them.
  - A maintainer noted the temporary list allocates, but saw no better way to get the correct behavior before the fix.
- **Trade-off:** Copying the children costs a small allocation per despawn; upgrading removes the need for the copy.
- **Sources:** [1](https://github.com/bevyengine/bevy/issues/20106) [2](https://github.com/bevyengine/bevy/pull/20258)
- **Linked challenges:** `same_root_cause` `fm_bevy_removed_components_missed_in_fixed_update`: Both lose removal information because of when removal bookkeeping happens relative to the code that reads it.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.7.

### Bevy on_replace and on_remove hooks ran before their observers, so cleanup hooks removed state that removal observers still needed (`fm_bevy_removal_hook_runs_before_removal_observers`)
- **Symptom:** When an object loses a component or is deleted, my reaction code runs too late and the data it needed has already been cleaned up.
- **Failure class:** script_errors
- **Root cause:** Setup and teardown callbacks have an implicit order. If teardown runs the low-level cleanup before the reactions that depend on the state being cleaned up, those reactions see missing state, even though each callback is correct on its own.
- **Fix:** On Bevy 0.16.0 or later, rely on the fixed order: hooks run first when a component is added, and observers run before hooks when a component is replaced or removed. On Bevy 0.15 or earlier, do not put cleanup in an on_replace or on_remove hook that observers depend on; move that cleanup into an observer that runs after the others, or upgrade.
- **Signals:** on_replace hook; on_remove observers
- **Versions:** Old order in Bevy 0.15.0-rc.3 and earlier; changed in v0.16.0 by PR 16499.
- **Self-check (runtime):** Read the Bevy version from Cargo.lock. Find components that register both an on_remove or on_replace hook and observers for the same event. In a test, remove the component and record the order in which the hook and observers run. Pass when: On Bevy 0.16.0 or later, removal observers run before the matching removal hook; on earlier versions, no removal observer depends on state that a removal hook clears.
- **Concrete settings & micro-insights:**
  - Bevy issue 16498 (Bevy 0.15.0-rc.3 and earlier): on add the order is on_add hook, on_add observers, on_insert hook, on_insert observers; on removal hooks also ran first, as on_replace hook, on_replace observers, on_remove hook, on_remove observers.
  - PR 16499, released in v0.16.0, runs observers before hooks for on_replace and on_remove, so hooks run first on add and last on remove, as last-line setup and cleanup.
  - Maintainer comment: hooks should run first and last, as the last-line cleanup and setup.
  - A contributor noted that Flecs also runs on_remove hooks after OnRemove observers.
- **Trade-off:** Code written against the old removal order can change behavior when upgrading to 0.16, so check removal hooks and observers during the upgrade.
- **Sources:** [1](https://github.com/bevyengine/bevy/issues/16498) [2](https://github.com/bevyengine/bevy/pull/16499)
- **Linked challenges:** `same_root_cause` `fm_bevy_despawn_related_hides_relationship_from_removal_observers`: Both are removal-time ordering problems where observers see state that earlier cleanup already changed.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.66.

### A Bevy app panics at startup because two plugin groups each add the same plugin (`fm_bevy_plugin_added_twice_through_plugin_groups`)
- **Symptom:** My game crashes as soon as it starts after I added a second UI library, even though each library works on its own.
- **Failure class:** script_errors
- **Root cause:** Independently written bundles can each include the same shared component, and a runtime that rejects duplicates turns combining two working bundles into a startup crash.
- **Fix:** Find the plugin that both groups add. Disable it on one group with the plugin group's disable method for that plugin, or upgrade to a version where the shared plugin is part of DefaultPlugins and the groups no longer add it themselves. Do not rely on a group silently skipping a plugin that is already added.
- **Signals:** InputDispatchPlugin
- **Versions:** Reported in 2025; the issue was closed under milestone 0.19, when the shared plugin moved into DefaultPlugins.
- **Self-check (build):** List the plugin groups the app adds. Start the app or run its startup test and watch for a panic about a plugin being added more than once. When two groups are combined, check their source or docs for plugins both of them add. Pass when: The app starts with every plugin group enabled and logs no panic about a plugin added twice.
- **Concrete settings & micro-insights:**
  - Bevy issue 21111 (2025): FeathersPlugins and a text input crate both added InputDispatchPlugin, so using them together panicked at runtime because the plugin was added twice.
  - Workaround in that issue: call disable for InputDispatchPlugin on the FeathersPlugins builder.
  - Maintainer reply: a conditional-add check would break the PluginGroup, and fixing the third-party crate upstream was enough for now.
  - Solution comment: InputDispatchPlugin moves into DefaultPlugins, and the issue was closed under milestone 0.19.
- **Trade-off:** Disabling the plugin on one group works only while the other group still adds it; if that group later stops adding it, the plugin is missing.
- **Sources:** [1](https://github.com/bevyengine/bevy/issues/21111)
- **Linked challenges:** `pairs_with` `fm_bevy_states_never_run_without_states_plugin`: Both are plugin composition failures at startup: one plugin added twice, the other missing or added too late.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.64.

### Wave 10 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- require by asset id only loads a server-side ModuleScript named MainModule.
- A Roblox require that never returns and prints nothing can be a circular require.
- On Bevy before 0.17, do not expect child removal observers to see ChildOf during despawn_related; on Bevy before 0.16, removal hooks ran before removal observers.
- When combining Bevy plugin groups, disable a plugin that both groups add.

### Wave 11 challenge nodes (1)

Merged from the Wave 11 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A spawned node starts moving and processing at its scene-file position because _ready runs as soon as it is added, before the spawner calls its setup function (`fm_godot_spawned_node_runs_before_setup_call`)
- **Symptom:** Enemies flash at the wrong spot or start moving before the game begins, and the player appears before I press Start.
- **Failure class:** script_errors
- **Root cause:** A node becomes live when it enters the tree, not when the code that spawned it finishes configuring it. Any frames between add_child and the setup call run the node's logic with its default scene state.
- **Fix:** Adding a newly instantiated node to the tree runs its _ready immediately, and _process starts on the next frame, before the caller gets to call a setup function such as start(position). Keep the node inactive in _ready (hide it, turn off processing and physics processing, and disable its collision shape with set_deferred), then place it and switch it on inside the setup function, which the spawner calls right after add_child.
- **Signals:** starts the moment the application starts; instantiate(); add_child(); start(pos)
- **Versions:** Reported on Godot 4.7.2.
  - Variant (godot): Disable visibility, processing and collision in _ready, and enable them in the setup function called right after add_child.
- **Self-check (runtime):** Find instantiate() followed by add_child() and a later setup call. Start the game and record the position and visibility of each spawned node on the frame it is added and the next two frames, including before the start button is pressed. Pass when: Spawned nodes are invisible and do not process until their setup call, and they first appear at the position the setup call gives them.
- **Concrete settings & micro-insights:**
  - Godot forum thread (Godot 4.7.2, December 2026, solved): the player node and the mob spawner started as soon as the application started, unlike the documentation tutorial project.
  - Accepted reply: spawnscene.instantiate() followed by add_child() runs the new node's _ready immediately, and process runs on the next frame, before start(pos) is called, so for one or more frames the mob sits at the position stored in the scene file.
  - Accepted reply's fix: in _ready call hide(), set_process(false), set_physics_process(false) and $CollisionShape2D.set_deferred("disabled", true); in start(pos) set the position, show the node and re-enable processing and collision.
  - Same reply, second bug: Mob.gd was copied from Player.gd and still read Input, so every mob moved with the arrow keys and fired when the player shot.
  - Same reply: two consecutive if blocks in the spawner reversed direction in the same frame at the edge; use elif so only one branch runs.
- **Trade-off:** Deferring activation until setup adds a small convention every spawner must follow, but it removes one-frame flashes and early movement.
- **Sources:** [1](https://forum.godotengine.org/t/nodes-functions-for-the-player-and-mob-spawner-start-early/149168)
- **Linked challenges:** `same_root_cause` `fm_child_ready_runs_before_parent_ready`: Both are Godot lifecycle ordering traps around _ready; here the gap is between entering the tree and the spawner's setup call.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.62.

### Wave 12 challenge nodes (6)

Merged from the Wave 12 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Objects marked to despawn on leaving a state stay alive when the game re-enters the same state (`fm_bevy_despawn_on_exit_skips_same_state_transition`)
- **Symptom:** When I restart the same level, old enemies and UI from the previous run stay on screen.
- **Failure class:** script_errors
- **Root cause:** Lifecycle cleanup tied to state exits can treat a transition to the same state as no transition. Restarting a state then skips the cleanup that a normal exit would run.
- **Fix:** Update Bevy to a version where DespawnOnEnter, DespawnOnExit and DespawnWhen also handle transitions to the same state when those are allowed (merged March 2026). Before the fix, these components skipped transitions whose entered and exited states were equal, unlike OnEnter and OnExit. On older versions, despawn the state-scoped entities explicitly when restarting the same state.
- **Signals:** DespawnOnExit; allow_same_state_transitions
- **Versions:** Bevy 0.18; fixed by merged PR 23390 (March 2026).
- **Self-check (runtime):** Restart the current state, for example reload the same level, and count entities tagged for despawn on exit before and after. Pass when: No entities from the previous run remain after re-entering the same state.
- **Concrete settings & micro-insights:**
  - Bevy issue 23071 (Bevy 0.18, fixed by merged PR 23390): DespawnOnExit did not trigger for same-state transitions.
  - Merged PR: adds a check on transition.allow_same_state_transitions whenever entered and exited states are compared, the same comparison already used for OnEnter and OnExit.
  - Contributor comment: state_scoped_events and state_scoped handling had been left out of that same-state treatment.
- **Trade-off:** Allowing same-state transitions makes restarts clean up like real transitions, but code that relied on entities surviving a restart must change.
- **Sources:** [1](https://github.com/bevyengine/bevy/issues/23071)
- **Linked challenges:** `same_root_cause` `fm_restart_keeps_state_outside_restarted_scope`: Both leave old state alive after a restart.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### Updating one PlayCanvas application also updates scripts in other applications on the same page, and destroying one app breaks the others (`fm_playcanvas_multiple_apps_share_global_component_systems`)
- **Symptom:** I run two game instances on one page, and calling update on one makes the other one advance too.
- **Failure class:** script_errors
- **Root cause:** Global registries shared across engine instances couple their lifecycles. Updating or destroying one instance then affects the others.
- **Fix:** Update PlayCanvas to a version where component systems and the default material are scoped to each application (merged October 2021). Before that, component systems were global, so app.update() updated scripts in all apps, and destroying one app destroyed the shared default material used by the others.
- **Signals:** Application.update(); ComponentSystem
- **Versions:** Fixed by merged PR 3557 (October 2021).
- **Self-check (runtime):** Create two applications on one page, update only one, then destroy one and continue the other. Pass when: Only the updated application advances, and the remaining application keeps rendering after the other is destroyed.
- **Concrete settings & micro-insights:**
  - PlayCanvas issue 3461 (fixed by merged PR 3557): Application.update() updated all scripts in all apps even if fired only on one application.
  - Merged PR: ComponentSystem was global, and the default material was global, so destroying one application broke other running applications.
- **Trade-off:** Per-application systems allow independent update rates and server-side use.
- **Sources:** [1](https://github.com/playcanvas/engine/issues/3461)
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### Camera change listeners in Babylon.js never fire when the game renders only on demand (`fm_babylon_view_matrix_observable_silent_without_render_loop`)
- **Symptom:** My game only redraws when the camera moves, and code that reacts to camera changes stops being called.
- **Failure class:** script_errors
- **Root cause:** An event that is raised lazily, only when a value is requested, depends on the normal render loop requesting it. Custom loops that skip rendering also skip the event.
- **Fix:** Update Babylon.js to a version that updates the view and projection matrices in the camera update (merged February 2023). Before that, onViewMatrixChangedObservable fired only during a getViewMatrix call, which a custom loop that renders only when needed may not make.
- **Signals:** onViewMatrixChangedObservable; getViewMatrix
- **Versions:** Fixed by merged PR 13552 (February 2023).
- **Self-check (runtime):** Use an on-demand render loop, move the camera with pointer input, and log the view matrix observable. Pass when: The observable fires for every camera change even when no frame is rendered.
- **Concrete settings & micro-insights:**
  - Babylon.js issue 13551 (fixed by merged PR 13552): onViewMatrixChangedObservable was not fired when the standard render loop was not used, for example when rendering only when the camera moves.
  - Merged PR: a forum user found pointer input did not fire the observable with an on-demand rendering loop; the fix updates view and projection matrices in the camera update function.
- **Trade-off:** Updating matrices eagerly costs a little work per camera update.
- **Sources:** [1](https://github.com/babylonjs/Babylon.js/issues/13551)
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.62.

### Luau reports a type error when writing a property shared by every member of a union through bracket indexing (`fm_luau_bracket_indexing_union_property_type_error`)
- **Symptom:** My Luau script runs fine, but the type checker says the property cannot be set on this union type.
- **Failure class:** build_publish_toolchain
- **Root cause:** Two syntaxes for the same operation can take different paths in a type checker. If only one path handles unions, equivalent code reports errors depending on syntax.
- **Fix:** Update the Luau analysis tooling (luau-lsp or the Studio checker) to a version that handles bracket indexing on intersections and unions the same way as dot indexing (merged July 2023). Before the fix, x.prop worked on an intersection of tables while x["prop"] failed. As a workaround, use dot syntax where the property name allows it.
- **Signals:** Expected type table, got; TypeError
- **Versions:** Fixed by merged PR 971 (July 2023).
- **Self-check (build):** Run the Luau type checker on the project and review errors about union or intersection types. Pass when: No type errors are reported for properties that exist on every member of the union.
- **Concrete settings & micro-insights:**
  - Luau issue 533 (fixed by merged PR 971): assigning a property common to all types in a union, such as Enabled on Beam, BillboardGui, SpotLight or SurfaceLight, failed with a type error.
  - Merged PR: intersections of tables could be indexed with x.prop but not with x["prop"].
  - Error text: "Expected type table, got 'Beam | BillboardGui | SpotLight | SurfaceLight' instead".
- **Trade-off:** Dot syntax is clearer but cannot express dynamic or non-identifier keys.
- **Sources:** [1](https://github.com/luau-lang/luau/issues/533)
- **Linked challenges:** `same_root_cause` `ch_luau_new_solver_strict_optin`: Both are Luau type-checker behaviors that report errors on valid code or change between versions.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.62.

### An Unreal C++ game crashes when spawning actors because the spawn uses the caller's class, or spawning runs in the constructor (`fm_unreal_spawnactor_wrong_class_or_in_constructor`)
- **Symptom:** Unreal crashes with no clear error when my grid of tiles is created.
- **Failure class:** script_errors
- **Root cause:** Templated spawn calls cast the result without checking the class, so a wrong class compiles and fails later. Constructors also run for class default objects that have no world, so world access there can be null.
- **Fix:** Pass the class of the actor to spawn, for example ATile::StaticClass(), not GetClass() of the actor doing the spawning, which compiles but fails at runtime. Do not spawn actors in a constructor: GetWorld() can be null there, including for the class default object. Spawn in BeginPlay or another later callback, and skip spawning if GetWorld() is null.
- **Signals:** SpawnActor; GetClass(); CreateDefaultObject
- **Versions:** Unreal Engine 4 C++.
- **Self-check (build):** Start play in the editor and watch for crashes during actor creation; review SpawnActor calls for GetClass() and spawns inside constructors. Pass when: Actors spawn without crashes, and spawn calls use the intended class outside constructors.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 151827 (Unreal Engine 4 C++, accepted answer): the editor crashed when spawning tile actors, with no error message.
  - Accepted answer: SpawnActor<ATile>(GetClass()) passed the AGrid class while casting the result to ATile, which is legal C++ and compiles but fails at runtime.
  - Accepted answer: CreateGrid was called in the AGrid constructor, where GetWorld() returned null for the class default object; move it to BeginPlay or OnConstruction.
- **Trade-off:** Spawning in BeginPlay delays creation until play starts; OnConstruction also runs in the editor.
- **Sources:** [1](https://gamedev.stackexchange.com/q/151827)
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### The Unreal editor crashes while loading after a custom component is added as a member by value (`fm_unreal_editor_crash_component_stored_by_value`)
- **Symptom:** The Unreal editor crashes partway through loading my project after I added a new C++ class.
- **Failure class:** script_errors
- **Root cause:** Unreal objects are managed by the engine and referenced by pointer. Embedding one by value runs its construction outside the engine's object creation path.
- **Fix:** Store UObject-derived members such as components as pointers, for example UDoor* Door, and mark them with UPROPERTY so they are tracked. Use forward declarations in headers to reduce includes. A by-value member constructs the object in places where its dependencies may not be available.
- **Signals:** UCLASS; UPROPERTY
- **Versions:** Unreal Engine 4.
- **Self-check (build):** Open the project in the editor and scan headers for UObject-derived members stored by value. Pass when: The editor opens, and UObject members are pointers.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 168988 (Unreal Engine 4 C++, accepted answer): the editor crashed at about 75% loading after a custom component class was created.
  - Accepted answer: a member declared by value calls the component constructor, which may lack required includes or variables; make it a pointer, optionally with a forward declaration.
- **Trade-off:** Pointer members must be created explicitly with CreateDefaultSubobject.
- **Sources:** [1](https://gamedev.stackexchange.com/q/168988)
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Wave 13 challenge nodes (3)

Merged from the Wave 13 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A pickup never triggers its effect because the object is freed before it emits its collected signal (`fm_collectible_freed_before_signal_emitted`)
- **Symptom:** Collecting an item removes it, but the flash or score effect that should follow never happens.
- **Failure class:** script_errors
- **Root cause:** Once an object is queued for deletion, later logic on it may not run as expected; a notification sent after removal can be lost. Order side effects before freeing.
- **Fix:** Emit the collected signal before freeing the object, and keep shared pickup behavior in a base class so every pickup emits and then frees in the same order. Subclasses call the base method instead of repeating the emit and free.
- **Signals:** queue_free; Collected.emit
- **Versions:** Reported on Godot 4.8.
- **Self-check (static):** In pickup scripts, check that signal emits and other notifications happen before queue_free(). Pass when: Every pickup emits its collected signal before it is freed, and the effect plays for each pickup type.
- **Concrete settings & micro-insights:**
  - Godot forum thread (Godot 4.8): a yellow flash tied to a collected signal never appeared when collectibles were picked up.
  - A reply asked whether the collectible was deleted before the signal was emitted; the reporter confirmed that was the issue and that emitting before queue_free() fixed it.
  - Accepted reply: move the logic into the Collectible base class and call super() from each collectible subclass, so the emit happens before the free in one place.
- **Trade-off:** A base class removes repetition but requires subclasses to call the base implementation.
- **Sources:** [1](https://forum.godotengine.org/t/signal-emit-connected-to-body-entered-not-working/148491)
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Luau type checking fails on declared classes that refer to each other (`fm_luau_cyclic_class_definitions_fail_typecheck`)
- **Symptom:** Type definitions for classes that reference each other produce errors.
- **Failure class:** script_errors
- **Root cause:** Resolving types in one pass needs every referenced type to be complete already. Mutual references have no such order unless declarations are registered before their members are checked.
- **Fix:** A single pass cannot resolve a class that refers to another class that refers back. Use a Luau version that first creates a prototype for each declared class, so other types can reference it, and then fills in properties and methods.
- **Signals:** cyclically referenced types
- **Versions:** Luau before PR 729, merged November 2022.
- **Self-check (build):** Type-check definition files that contain mutually referencing declared classes. Pass when: Mutually referencing class definitions type-check without errors.
- **Concrete settings & micro-insights:**
  - Luau issue 631: declared classes that referenced each other, such as a channel and a message that point at each other, could not be handled.
  - Fixed by merged PR 729 (November 2022): a two-pass approach prototypes each class first, then checks and fills properties and methods.
- **Trade-off:** None beyond upgrading.
- **Sources:** [1](https://github.com/luau-lang/luau/issues/631)
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### PlayCanvas array equality can report arrays as different or the same incorrectly because it compares a size property that arrays do not have (`fm_playcanvas_array_equals_compares_size_not_length`)
- **Symptom:** An array comparison in the engine utility gives the wrong result.
- **Failure class:** script_errors
- **Root cause:** Reading a property that arrays do not define yields undefined, so a length check based on it does not test the array length.
- **Fix:** JavaScript arrays use length, not size. An equality helper that compares size does not compare the array lengths correctly. Update PlayCanvas to a version that fixes the array equality helper, or compare length directly.
- **Signals:** Array util function is buggy
- **Versions:** PlayCanvas engine before PR 6823, merged July 2024.
- **Self-check (static):** Compare arrays of equal and unequal lengths with the engine helper. Pass when: Equal arrays compare equal and arrays of different lengths compare unequal.
- **Concrete settings & micro-insights:**
  - PlayCanvas issue 6813: the array utility equals function compared size instead of length.
  - Fixed by merged PR 6823 (July 2024).
- **Trade-off:** None.
- **Sources:** [1](https://github.com/playcanvas/engine/issues/6813)
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### Wave 14 challenge nodes (8)

Merged from the Wave 14 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Godot reports "Signal is already connected" because assigning a state runs its setter, which enters the state and connects again (`fm_godot_state_setter_reconnects_signal_already_connected`)
- **Symptom:** The game logs that a signal is already connected to a function, even though I connect it in only one place.
- **Failure class:** script_errors
- **Root cause:** Setters and lifecycle callbacks can run code indirectly, so a connection that looks like it happens once can run twice through a hidden call path.
- **Fix:** Find every path that reaches the connect() call. A property setter runs whenever the property is assigned, so assigning a new state can call the state's enter function, and if the assignment also happens elsewhere the enter function connects the same signal twice. Put a breakpoint or print on the connect line to see how many times it runs and who calls it, then connect once, or guard with is_connected() before connecting.
- **Signals:** already connected to given callable; setter; CONNECT_ONE_SHOT
- **Versions:** Reported on Godot 4.7.2.
- **Self-check (log):** Run the game through every state change and search the log for "already connected". Pass when: No "already connected" errors appear during state changes.
- **Concrete settings & micro-insights:**
  - Godot forum thread (Godot 4.7.2): connecting a named function with CONNECT_ONE_SHOT still produced "Signal is already connected to given callable", while a lambda did not.
  - Suggested check: put a breakpoint on the connect line and see how many times it executes and where the calls come from.
  - Reporter found the cause: assigning the new state also called the enter function because of the setter function.
- **Trade-off:** Guarding with is_connected hides duplicate calls; fixing the double entry fixes the cause.
- **Sources:** [1](https://forum.godotengine.org/t/error-signal-signal-name-is-already-connected-to-given-callable-callable-function-on-a-callable-function-but-not-a-lambda-function/148234)
- **Linked challenges:** `same_root_cause` `ch_godot_retry_duplicate_signal_connections`: Both are duplicate signal connections in Godot.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A signal emitted by one Godot scene instance is not received by its sibling instances, so only the clicked slot changes (`fm_godot_instance_signal_not_heard_by_other_instances`)
- **Symptom:** I click one item in a grid to select it, but the other items do not hear the signal and stay selected.
- **Failure class:** script_errors
- **Root cause:** Signals are per object, not broadcast by name; only objects connected to that specific instance's signal receive it.
- **Fix:** A signal declared in a scene belongs to each instance separately, and connections are not shared between instances. Connect each instance's signal in the parent that creates them, and let the parent update all instances, for example by selecting the clicked one and deselecting the others.
- **Signals:** only one of the instances; signal specific to each instance
- **Versions:** Reported on Godot 4.7.2.
- **Self-check (runtime):** Click each item in the grid and count how many items show the selected state. Pass when: Exactly one item is selected after each click, and clicking an empty slot clears the selection.
- **Concrete settings & micro-insights:**
  - Godot forum thread (Godot 4.7.2): each inventory slot emitted item_selected(self) and connected to its own signal, expecting every slot to react; only one slot ever received it.
  - Solution: the signal is specific to each instantiated scene, and connections are not shared; connect it in the parent node where the slots are instanced and toggle selection of all instances there.
- **Trade-off:** Coordinating in the parent adds a small manager, but keeps instances independent.
- **Sources:** [1](https://forum.godotengine.org/t/having-trouble-getting-an-instance-to-accept-other-signals/148157)
- **Linked challenges:** `pairs_with` `fm_godot_state_setter_reconnects_signal_already_connected`: Both are Godot signal wiring mistakes.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### An else after several separate if statements runs even when an earlier condition was true, so the idle animation overrides the walk animation (`fm_godot_else_after_separate_ifs_runs_for_earlier_branch`)
- **Symptom:** Moving in one direction plays the walk animation, but moving in another direction stays idle.
- **Failure class:** script_errors
- **Root cause:** An else attaches to the nearest if only, and a direction branch that never selects its animation leaves whatever animation played before.
- **Fix:** In GDScript an else belongs only to the last if before it, not to all earlier ifs. When branches must be mutually exclusive, write them as if / elif / elif / else so that only one branch runs. Also make sure every direction branch plays its own animation: if left and right only change a direction variable and never call play(), releasing another direction while still holding left or right leaves the old walk animation playing. The order of elif checks decides which animation plays when two keys are held.
- **Signals:** stays in the idle animation; else applies only to the last; stays on the walking down animation
- **Versions:** Reported on Godot 4.7.
- **Self-check (runtime):** Hold each direction, then switch between directions and release keys in every order, and record the animation playing. Pass when: The animation always matches the current direction, and idle plays only when no direction is held.
- **Concrete settings & micro-insights:**
  - Godot forum thread (Godot 4.7): moving down played the walking animation, but moving up stayed idle; the code used separate if statements and an else that played the idle animation.
  - Solution: else applies only to the last preceding if, so when up was pressed the else block still ran; use elif for cascading mutually exclusive ifs.
  - Follow-up thread: after pressing down and then another movement key, releasing down left the walking-down animation playing.
  - Solution: the left and right branches never played their walk animations, so add those play() calls; the order of checks in the elif block decides which animation plays when two keys are pressed.
- **Trade-off:** elif chains are clear for exclusive directions, but diagonal input needs an explicit priority.
- **Sources:** [1](https://forum.godotengine.org/t/animations-not-working/148256) [2](https://forum.godotengine.org/t/if-i-press-down-then-press-any-movement-key-after-moving-down-and-let-go-of-down-it-stays-on-the-walking-down-animation/148366)
- **Linked challenges:** `same_root_cause` `fm_animation_overwritten_by_state_logic_same_frame`: Both end with the wrong animation because of how movement logic chooses animations.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Changing a Cocos Creator node position in place, such as with clampf, works on web but does nothing on iOS native (`fm_cocos_native_node_position_mutation_ignored`)
- **Symptom:** My character's eyes are clamped correctly in the browser, but on iOS the clamp seems not to run, with no error.
- **Failure class:** script_errors
- **Root cause:** A getter that returns a copy on some platforms makes in-place edits silently modify the copy instead of the node.
- **Fix:** In Cocos Creator, Node.position is read-only. On native platforms it returns a temporary object, so changing that object, for example with position.clampf(), has no effect, while web builds may appear to work. Assign a new value instead: compute the clamped vector and set Node.position = result.
- **Signals:** Node.position; readonly; clampf; native
- **Versions:** Reported on Cocos Creator 3.8.3.
- **Self-check (runtime):** Run the same scene on web and on an iOS native build and compare node positions that are modified in code. Pass when: Node positions match between web and native builds.
- **Concrete settings & micro-insights:**
  - Cocos forum thread (Cocos Creator 3.8.3, iOS simulator 17.5): position.clampf() on a node did not clamp on iOS native, with no errors, but worked on web and web-mobile.
  - Reply: Node.position is a readonly property; on native platforms it returns a temporary JS object, so modifying the temporary object cannot take effect.
  - Solution: use Node.position = value to modify Node.position.
- **Trade-off:** Assigning a new vector each time is slightly more allocation, but it is the supported way to change the position.
- **Sources:** [1](https://forum.cocosengine.org/t/clampf-doesnt-work-in-ios-native-simulator/61061)
- **Linked challenges:** `pairs_with` `fm_cocos_preview_scene_not_included_in_build`: Both are Cocos Creator platform and build pitfalls.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Unreal Possess cannot take an imported mesh actor because only a Pawn can be possessed (`fm_unreal_possess_fails_for_non_pawn_actor`)
- **Symptom:** I cannot connect my imported character model to the Possess node because the reference types are not compatible.
- **Failure class:** script_errors
- **Root cause:** Possession is defined for pawns, so a visual actor that is not a pawn cannot receive player control directly.
- **Fix:** Possess only works on a Pawn. An imported skeletal mesh placed as an actor is not a Pawn. Place a Pawn subclass such as a Character in the level, assign the imported skeletal mesh in that character's properties, and pass the character actor to Possess.
- **Signals:** not compatible with pawn; Possess
- **Versions:** Reported on Unreal Engine 4.
- **Self-check (runtime):** Start play and confirm the player controls the intended character. Pass when: The player possesses and controls the character.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question: a beginner tried to put pawn control on an imported model, and the object reference was not compatible with a pawn object reference.
  - Accepted answer: only a Pawn can be possessed, and the imported actor was probably a skeletal mesh actor; place a pawn subclass such as a Character, assign the skeletal mesh to it, and use that character as the Possess input.
- **Trade-off:** Using a Character adds movement components that may need tuning.
- **Sources:** [1](https://gamedev.stackexchange.com/q/176365)
- **Linked challenges:** `pairs_with` `fm_unreal_spawned_actor_ignores_location_without_scene_root`: Both are Unreal actor setup mistakes.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A spawned Unreal actor does not move when its location is set because it has no SceneComponent as RootComponent, or its components are not attached to the root (`fm_unreal_spawned_actor_ignores_location_without_scene_root`)
- **Symptom:** I spawn an actor and set its location, but it stays where it was, or its parts do not follow.
- **Failure class:** script_errors
- **Root cause:** An actor's transform lives on its root scene component; without one, or with components not attached to it, location changes have nothing to move or do not reach the children.
- **Fix:** In the actor constructor, create a SceneComponent (often a shape component) and assign it to RootComponent. Attach every other SceneComponent to that root. The log warns when natively added scene components exist but none is the RootComponent, or when a component is left unattached from the root. The actor must also be movable.
- **Signals:** none of them were set as the actor; RootComponent; left unattached
- **Versions:** Reported on Unreal Engine 4.
- **Self-check (log):** Spawn each custom actor, set its location, and search the log for root component warnings. Pass when: Spawned actors move to the set location, and no root component warnings appear.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question: a custom actor spawned in C++ did not update when its location or component visibility changed.
  - Warnings quoted: scene components were natively added but none was set as the actor's RootComponent, and a natively added component was left unattached from the actor's root.
  - Accepted answer: assign a RootComponent that is a SceneComponent in the constructor, then attach the other SceneComponents to it.
- **Trade-off:** A root component adds one component per actor but gives the actor a transform.
- **Sources:** [1](https://gamedev.stackexchange.com/q/108384)
- **Linked challenges:** `pairs_with` `fm_unreal_possess_fails_for_non_pawn_actor`: Both are Unreal actor setup mistakes.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### An Unreal Blueprint function reports a variable "is not blueprint visible" because a local variable is wired to an output parameter with the same name (`fm_unreal_blueprint_not_visible_when_local_matches_output_name`)
- **Symptom:** My Blueprint function shows an error that a variable is not blueprint visible, even though I created everything in the editor.
- **Failure class:** script_errors
- **Root cause:** When a local variable and an output share a name, the Blueprint compiler can resolve the output to the local variable, which is not exposed, and report it as not visible.
- **Fix:** Check for a local variable wired to an output parameter of the same name. In the reported case, renaming the output parameter resolved the error. Give local variables and output parameters distinct names.
- **Signals:** is not blueprint visible; output parameter
- **Versions:** Reported on Unreal Engine 5.1.
- **Self-check (build):** Compile all Blueprints and search for "not blueprint visible" warnings. Pass when: No Blueprint reports a variable as not blueprint visible.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question (Unreal 5.1): a Blueprint function library function reported that a value "is not blueprint visible (BlueprintReadOnly or BlueprintReadWrite)".
  - Accepted answer: the issue was caused by a local variable wired to an output parameter of the same name, and changing the output parameter name resolved it.
- **Trade-off:** Renaming is trivial but references to the output must be updated.
- **Sources:** [1](https://gamedev.stackexchange.com/q/205548)
- **Linked challenges:** `pairs_with` `fm_unreal_beginplay_missing_when_class_inherits_uobject`: Both are Unreal class and Blueprint compile errors.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A new Unreal C++ class reports "UObject has no member BeginPlay" because it inherits UObject instead of AActor (`fm_unreal_beginplay_missing_when_class_inherits_uobject`)
- **Symptom:** A freshly created C++ class shows an error that UObject has no member BeginPlay.
- **Failure class:** build_publish_toolchain
- **Root cause:** Lifecycle functions belong to specific base classes; a class created with the wrong base class lacks them.
- **Fix:** BeginPlay comes from AActor, not UObject. If the class should be an actor, make it inherit from AActor (public AActor) and include the actor header if needed. Also note that editor IntelliSense can show false positives in Unreal projects.
- **Signals:** has no member; BeginPlay; UObject
- **Versions:** Reported on Unreal Engine 4.
- **Self-check (build):** Compile the project and search for missing member errors on lifecycle functions. Pass when: The project compiles without missing BeginPlay errors.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question: newly created bullet and cannon classes immediately showed "UObject has no member BeginPlay" before any code was written.
  - Accepted answer: UObject does not have BeginPlay; it comes from AActor, and the class was inheriting UObject directly instead of AActor.
  - Same answer: the error appearing immediately can also be an IntelliSense false positive.
- **Trade-off:** Actors carry more overhead than plain UObjects, so use UObject only for classes that are not placed in the world.
- **Sources:** [1](https://gamedev.stackexchange.com/q/121388)
- **Linked challenges:** `pairs_with` `fm_unreal_blueprint_not_visible_when_local_matches_output_name`: Both are Unreal compile errors.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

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

### Wave 7 Script errors and silent non-execution failures (script_errors)

**Nodes:** `fm_script_silent_wrong_execution_container`, `fm_lifecycle_skipped_while_inactive_or_disabled`, `fm_instance_created_but_not_entered_tree`, `fm_attached_script_replaced_or_missing_on_instance`, `fm_play_runs_different_scene_than_edited`, `fm_bevy_states_never_run_without_states_plugin`, `fm_child_ready_runs_before_parent_ready`, `fm_destroyed_unity_object_compares_unequal_with_csharp_null`, `fm_stored_reference_used_after_node_freed`, `fm_destroyed_actor_still_valid_until_collected`, `fm_scene_restart_duplicates_long_lived_listeners`, `fm_swap_remove_changes_enemy_index`, `fm_previous_state_loop_keeps_running_after_transition`, `fm_await_killed_tween_never_finishes_caller`, `fm_disabling_script_drops_yielded_thread`, `fm_godot_scene_saved_class_object_in_export`, `fm_godot_preload_reports_scene_node_count_zero`, `fm_moved_asset_sidecar_identity_lost`, `fm_unity_yaml_local_fileid_must_stay_consistent`, `fm_unity_batchmode_hides_logs_and_failed_build_exit`, `fm_tower_first_target_by_path_progress`, `fm_flow_field_diagonal_slips_between_towers`

Most script failures in this harvest are silent. A Roblox script in the wrong container, a Unity object that is inactive, a Godot node that was instantiated but never added, or a script that was detached, all do nothing and print nothing. Initialization order is fixed and easy to reverse: Godot children run _ready before parents, while Unity runs every Awake before any Start, and sceneLoaded lands after OnEnable and before Start. Destroyed objects stay reachable: Unity builds report NullReferenceException where the Editor reports MissingReferenceException, and C# is-null checks miss Unity's fake null; Unreal IsValid can stay true after Destroy, so timers must be cleared in EndPlay. State can wedge when an old state's loop is not stopped, when a tween is killed while awaited, or when disabling a Roblox script drops a yielded thread and re-enabling restarts it. Scene corruption has several causes that look alike: a class object saved into an export, preload reporting node count 0 on Godot 4.2, and path references broken by an external move. Headless Unity batch mode hides logs unless -logFile is set, and a failed build can exit 0. Tower targeting ranks by path progress, and diagonal steps must not slip between two blocked corners. Swap-remove changes enemy indices, so shots should keep a stable id.

**Meta-thought:** The checks that catch most of these are static precondition checks: script container and enabled state, tree membership, attached script, main scene, listener cleanup, and validity checks that use the engine's own null semantics. Runtime checks are needed for order, stale callbacks and stuck awaits. Log checks are required for headless runs, because exit code 0 is not success.

### Wave 8 Script errors and silent non-execution failures (script_errors)

**Nodes:** `fm_restart_keeps_state_outside_restarted_scope`, `fm_scene_transition_call_stops_or_restarts_wrong_scene`, `fm_wake_or_resume_data_never_reaches_init`, `fm_cleanup_handler_removed_by_broad_off_call`, `fm_render_loop_started_again_on_restart`, `fm_event_name_differs_for_first_assignment`, `fm_game_level_pause_survives_scene_switch`, `fm_respawn_script_reads_previous_character`, `fm_menu_button_inherits_paused_processing`, `fm_dead_actor_keeps_processing_or_overlapping`, `fm_scene_callback_loses_scene_context`, `fm_scene_starts_before_shared_assets_loaded`, `fm_client_writes_shared_state_locally`, `fm_change_callback_skipped_on_authority_side`, `fm_test_passes_while_runtime_errors_logged`, `fm_automated_action_reports_success_without_effect`, `fm_frame_step_tool_advances_no_game_tick`, `fm_low_frame_rate_only_failures_missed_by_single_speed_run`, `fm_play_mode_scene_changes_discarded_on_exit`

Most solved script failures in this harvest are leftovers: a restart, respawn or scene change re-runs only part of setup, so old values, old objects, extra loops, removed cleanup handlers or a global pause survive. A second group is false success: a button callback, an automated click, a playthrough that reached the goal, or a play-mode edit looks successful while the effect, the log, or the saved scene says otherwise. Client and server placement failures are the third group: a change made on one side is not the change the other side sees.

**Meta-thought:** The checks that catch most of these are restart-twice comparisons against a fresh start, a pause-then-click check on every menu shown while paused, and a playthrough that also fails on console errors, uncaught exceptions, actions with no state change, and frame rates other than the one used while developing.

### Wave 8 Persistence and data loss failures (persistence_data_loss)

**Nodes:** `fm_settings_file_rewritten_without_loading_existing`, `fm_localstorage_object_stored_without_serialization`, `fm_parallel_browser_tabs_overwrite_save`, `fm_bevy_world_snapshot_misses_resources_or_unsaved_components`, `fm_load_without_clearing_current_state_duplicates_entities`, `fm_save_write_failure_ignored_while_memory_updates`, `fm_offline_progress_timestamp_not_persisted_on_claim`, `fm_saved_cooldown_or_reward_trusts_device_clock`, `fm_session_clock_used_for_persistent_cooldown`, `fm_store_pending_purchase_redelivered_grants_twice`, `fm_progress_counter_delta_reapplied_on_retry`, `fm_completion_not_reevaluated_after_requirement_change`, `fm_run_reset_clears_persistent_meta_progress`, `fm_overlapping_autosaves_corrupt_save`, `fm_reward_granted_from_client_trusted_time_or_state`

This wave's persistence failures mostly come from saving the wrong thing, the wrong clock, or a write that was never confirmed. Whole-file settings saves written from a fresh object drop every key that was not loaded first (Godot ConfigFile). Browser storage keeps only strings, so an object stored without JSON.stringify becomes placeholder text, and two tabs of one site race to write the same key. Bevy snapshots skip resources and components without Reflect, and loading into a live world duplicates entities unless current saved and view entities are unloaded first. A save helper can update memory even when the disk write fails, so the change vanishes next launch, and overlapping autosaves can remove the last good copy. Time-based rewards fail when the reference timestamp is advanced only in memory (claimed idle earnings return after restart), when the device clock is trusted, when a session clock that restarts each launch is saved, or when the client decides eligibility. Counters saved as deltas double count or roll back on retry, completion is not re-checked after an update lowers a requirement, and a run reset can clear permanent meta progress. Unity IAP redelivers pending purchases after a crash and can report confirmed orders as pending at startup, so grants must be keyed by transaction id.

**Meta-thought:** Four checks catch most of these: a read-modify-write check that saves two different keys through different code paths and confirms both survive; a save-restart-reload round trip with every field non-default, including resources and counters, repeated after a claim, a death and a requirement change; a clock matrix that restarts the game, moves the device clock forward and back, and opens a second tab; and an idempotent grant test that replays the same transaction, receipt or claim after a crash.

### Wave 9 Script errors and silent non-execution failures (script_errors)

**Nodes:** `fm_shared_cached_resource_carries_runtime_edits`, `fm_caught_error_result_ignored`, `fm_fire_and_forget_async_exception_unobserved`, `fm_roblox_error_raised_with_nil_message`, `fm_visual_check_passes_because_region_masked_or_baseline_replaced`, `fm_redo_stack_not_cleared_after_new_action`, `fm_undo_command_did_not_record_actual_previous_value`

This wave's script failures are mostly silent sharing and silent loss of error information. A cached resource, material or module is one object shared by every instance, so a runtime edit on one copy changes all copies and survives scene reloads (Godot resources, Unity shared materials and ScriptableObject assets, Roblox module tables). Errors disappear when a protected call's failure result is ignored, when an async task is never awaited, or when error() is raised with nil and prints no message or line. Undo and redo break when redo history from an abandoned branch is kept, or when undo restores an assumed value instead of the value recorded at execution. Visual checks pass while content is missing when the region is masked, the threshold is global, or a baseline is replaced without review.

**Meta-thought:** The checks that catch most of these: run with two instances and change one; require every protected call and async task to report failure; compare state after action-then-undo and after undo-new action-redo; and seed a visible defect to prove a visual check can fail.

### Wave 10 Script errors and silent non-execution failures (script_errors)

**Nodes:** `fm_roblox_require_asset_id_not_mainmodule`, `fm_bevy_despawn_related_hides_relationship_from_removal_observers`, `fm_bevy_removal_hook_runs_before_removal_observers`, `fm_bevy_plugin_added_twice_through_plugin_groups`

Script wiring failures in this stream are mostly about when shared code is loaded and in what order callbacks see state. A Roblox module loaded by asset id must be a ModuleScript named MainModule and can only be loaded that way on the server, so an uploaded Script with that name fails. Roblox circular requires can hang forever without the recursive-require error, and a child ModuleScript indexed before it is available fails in the live game even when Studio works. A module runs once per Luau environment, so separate environments such as the Command Bar get separate state. In Bevy, removal-time observers can miss relationship data or run after cleanup hooks on older versions, and two plugin groups that each add the same plugin crash at startup. Godot RefCounted lifetime issues from the captures matched existing lambda and Callable nodes.

**Meta-thought:** The checks that catch most of these: require child and replicated modules with WaitForChild; treat a require that never returns as a possible cycle; load each module from one environment and one launcher; on Bevy, check the version before trusting removal observer order or relationship data, and start the app once with every plugin group enabled.

### Wave 11 Script errors and silent non-execution failures (script_errors)

**Nodes:** `fm_godot_spawned_node_runs_before_setup_call`, `fm_babylon_webgpu_init_resolves_before_internal_clear_ready`

Two startup-order failures: a spawned Godot node runs between entering the tree and its setup call, and a WebGPU initializer resolved before an internal clear effect was ready.

**Meta-thought:** Check what runs between object creation and configuration, and between async initialization resolving and the first frame.

### Wave 12 Script errors and silent non-execution failures (script_errors)

**Nodes:** `fm_bevy_despawn_on_exit_skips_same_state_transition`, `fm_playcanvas_multiple_apps_share_global_component_systems`, `fm_babylon_view_matrix_observable_silent_without_render_loop`

Lifecycle events that treat a transition to the same state as no transition skip cleanup, and lazy camera observables never fire in on-demand render loops. Global registries shared between engine instances couple them.

**Meta-thought:** Restart the same state and check for leftovers; run custom render loops and check camera events.

### Wave 12 Script errors and silent non-execution failures (script_errors)

**Nodes:** `fm_negative_world_coords_modulo_or_division_rounds_wrong`, `fm_unreal_spawnactor_wrong_class_or_in_constructor`, `fm_unreal_editor_crash_component_stored_by_value`

Unreal C++ crashes during spawning or editor load trace to wrong spawn classes, spawning in constructors, and components stored by value; negative coordinate remainder errors return wrong voxel cells.

**Meta-thought:** Start play and open the editor after C++ changes, and query negative chunk coordinates.

### Wave 13 Script errors and silent non-execution failures (script_errors)

**Nodes:** `fm_collectible_freed_before_signal_emitted`

A collectible freed before its signal is emitted never reports the pickup.

**Meta-thought:** Run the self-check on each node: reproduce the failure, apply the fix, and confirm the pass condition.

### Wave 13 Script errors and silent non-execution failures (script_errors)

**Nodes:** `fm_slow_frame_clamped_delta_makes_game_slow_motion`, `fm_destroyed_object_has_no_caller_trace`, `fm_luau_cyclic_class_definitions_fail_typecheck`, `fm_playcanvas_array_equals_compares_size_not_length`

Slow frames clamped to a maximum delta make the game run in slow motion, and array helpers that read the wrong length property compare incorrectly.

**Meta-thought:** Run the self-check on each node: reproduce the failure, apply the fix, and confirm the pass condition.

### Wave 14 Script errors and silent non-execution failures (script_errors)

**Nodes:** `fm_godot_state_setter_reconnects_signal_already_connected`, `fm_godot_instance_signal_not_heard_by_other_instances`, `fm_godot_else_after_separate_ifs_runs_for_earlier_branch`, `fm_cocos_native_node_position_mutation_ignored`, `fm_unreal_possess_fails_for_non_pawn_actor`, `fm_unreal_spawned_actor_ignores_location_without_scene_root`, `fm_unreal_blueprint_not_visible_when_local_matches_output_name`

Silent logic mistakes include else binding only to the last if, setters reconnecting signals, per-instance signals not reaching siblings, and Cocos native code ignoring in-place position edits. Unreal errors come from possessing a non-pawn, missing scene roots, and classes that inherit UObject.

**Meta-thought:** Run the self-check on each node: reproduce the failure, apply the fix, and confirm the pass condition.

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
- `fm_await_killed_tween_never_finishes_caller` (D06) **same_root_cause** `ch_godot_await_after_free` (D05): An await whose completion never arrives, or arrives after the owner is gone.
- `fm_bevy_states_never_run_without_states_plugin` (D05) **same_root_cause** `ch_playcanvas_explicit_component_registration` (D04): A system silently does nothing because its registration step was skipped.
- `fm_canvas_recreated_on_route_change_context_lost` (D08) **pairs_with** `ch_threejs_dispose_gpu_memory` (D05): Disposal is correct when a renderer is intentionally torn down.
- `fm_cross_platform_replay_hash_mismatch` (D12) **same_root_cause** `ch_cross_platform_determinism` (D05): Determinism mechanisms that surface as cross-peer state divergence.
- `fm_cross_site_iframe_storage_not_persisted` (D05) **same_root_cause** `ch_browser_save_safari_seven_day_eviction` (D02): Both lose browser saves through browser storage policy rather than game code.
- `fm_destroyed_unity_object_compares_unequal_with_csharp_null` (D05) **same_root_cause** `ch_unity_agent_version_api_mixup` (D17): The agent review node mentions fake null checks among several version mistakes; this node is the lifetime mechanism itself.
- `fm_destroyed_unity_object_compares_unequal_with_csharp_null` (D05) **same_root_cause** `ch_unity_static_event_stale_listener_next_level` (D02): A static event can keep a destroyed listener and throw when invoked.
- `fm_destructive_restore_paths_untested` (D05) **requires** `ch_save_migration_fixture_testing` (D16): Fixture saves from past releases.
- `fm_disabling_script_drops_yielded_thread` (D06) **same_root_cause** `fm_lifecycle_skipped_while_inactive_or_disabled` (D05): The enabled flag also decides whether the script runs at all.
- `fm_godot_jolt_area_ignores_static_bodies` (D06) **pairs_with** `fm_jolt_samples_fixed_step_per_vsync_frame` (D05): Other Jolt behavior differences.
- `fm_godot_pause_cleared_by_other_script` (D05) **pairs_with** `ch_godot_pause_survives_scene_change_menu_frozen` (D02): Pause left on.
- `fm_load_error_replaced_by_fresh_save` (D12) **pairs_with** `ch_atomic_save_write_recovery` (D05): Backups make recovery possible.
- `fm_migration_result_not_saved_or_future_version_applied` (D12) **pairs_with** `ch_save_schema_versioning` (D05): Apply versioned migrations, then persist the result and refuse newer saves.
- `fm_migration_result_not_saved_or_future_version_applied` (D12) **same_root_cause** `ch_save_schema_versioning` (D05): Schema versioning basics.
- `fm_mobile_webgl_msaa_dpr_context_lost` (D13) **pairs_with** `ch_webgl_context_lost_restore` (D05): Recovery after a context is lost.
- `fm_pooled_physics_body_keeps_velocity` (D06) **pairs_with** `ch_unity_gc_spikes_pooling` (D05): Pool reset discipline.
- `fm_previous_state_loop_keeps_running_after_transition` (D06) **same_root_cause** `fm_scene_restart_duplicates_long_lived_listeners` (D05): Work started by an earlier lifetime is not cancelled when that lifetime ends.
- `fm_queued_input_replayed_after_app_resume` (D11) **pairs_with** `ch_mobile_suspend_save_lifecycle` (D05): Suspend and resume lifecycle.
- `fm_removed_save_serializer_orphans_old_saves` (D12) **same_root_cause** `ch_save_schema_versioning` (D05): Format changes need explicit migration.
- `fm_roblox_default_loading_screen_removed_too_early` (D02) **pairs_with** `ch_roblox_boot_replication_order` (D05): Startup replication order.
- `fm_roblox_server_boot_crash_wrong_spawn_no_hud` (D14) **pairs_with** `ch_roblox_waitforchild_no_timeout` (D05): Clients hang on the missing remotes folder.
- `fm_roblox_server_boot_crash_wrong_spawn_no_hud` (D14) **same_root_cause** `fm_roblox_circular_module_require` (D05): A circular module require stops the boot sequence.
- `fm_save_written_to_readonly_project_path` (D05) **same_root_cause** `ch_unity_scriptableobject_progress_lost_in_build` (D02): Both pass in the editor and lose progress only in the shipped build.
- `fm_saved_runtime_reference_breaks_on_load` (D12) **same_root_cause** `ch_save_schema_versioning` (D05): Stable IDs are also required for safe migrations.
- `fm_scene_restart_duplicates_long_lived_listeners` (D05) **same_root_cause** `fm_unity_domain_reload_off_static_event_duplicates` (D04): Repeated starts accumulate handlers that were never removed.
- `fm_script_silent_wrong_execution_container` (D05) **same_root_cause** `ch_roblox_agent_client_code_wrong_container` (D17): The agent-specific case of client code placed in a server container.
- `fm_stale_previous_action_state_replayed` (D05) **pairs_with** `ch_run_state_shared_mutable_default` (D02): State carried across runs.
- `fm_swap_remove_changes_enemy_index` (D03) **same_root_cause** `fm_stored_reference_used_after_node_freed` (D05): A saved handle no longer names the object it was saved for.
- `fm_ui_container_disabled_or_not_delivered` (D11) **pairs_with** `ch_roblox_starter_script_respawn_lifecycle` (D05): Respawn re-clones UI and restarts client scripts.
- `fm_update_arrives_before_target_exists_on_peer` (D12) **pairs_with** `ch_roblox_boot_replication_order` (D05): Client boot order before objects exist.
- `fm_client_writes_shared_state_locally` (D17) **same_root_cause** `fm_roblox_module_state_not_shared_across_sides` (D05): Both assume state changed on one side is seen on the other.
- `fm_dead_actor_keeps_processing_or_overlapping` (D02) **same_root_cause** `ch_godot_double_death_before_free` (D05): Both cause death to be handled more than once.
- `fm_godot_move_and_collide_sticks_on_angled_contact` (D06) **same_root_cause** `fm_character_velocity_scaled_by_delta_twice` (D05): Both come from mixing up move_and_collide and move_and_slide semantics.
- `fm_handler_registered_repeatedly` (D11) **same_root_cause** `fm_scene_restart_duplicates_long_lived_listeners` (D05): Both multiply handlers by registering again; that node is about scene restarts on long-lived emitters.
- `fm_localstorage_object_stored_without_serialization` (D05) **same_root_cause** `fm_json_drops_maps_sets_and_nonfinite_numbers` (D12): Both lose data because of what the storage format can represent.
- `fm_parallel_browser_tabs_overwrite_save` (D05) **same_root_cause** `ch_cloud_save_conflict_timestamp_lock` (D12): Two writers of one save without conflict detection.
- `fm_render_loop_started_again_on_restart` (D05) **same_root_cause** `ch_browser_restart_listener_leak` (D02): Per-run registrations that survive a restart accumulate with every retry.
- `fm_restart_keeps_state_outside_restarted_scope` (D05) **same_root_cause** `ch_checkpoint_respawn_resets_or_repeats` (D02): Respawn by reload rebuilds the scene but not autoload state.
- `fm_restart_keeps_state_outside_restarted_scope` (D05) **pairs_with** `fm_held_input_stuck_after_focus_loss` (D11): Held input state can also be lost or carried wrongly across a restart.
- `fm_run_reset_clears_persistent_meta_progress` (D02) **pairs_with** `ch_atomic_save_write_recovery` (D05): Banking order matters for crash safety.
- `fm_save_write_failure_ignored_while_memory_updates` (D05) **same_root_cause** `fm_load_error_replaced_by_fresh_save` (D12): Reverting unreadable data to defaults can discard recoverable settings.
- `fm_streaming_sound_cannot_replay_after_page_hidden_safari` (D10) **same_root_cause** `ch_web_audio_interrupted_resume` (D05): Both leave web audio silent after the page is hidden; here the cause is the streamed media element on Safari, not a suspended AudioContext.
- `fm_threejs_shadow_internal_depth_material_not_disposed` (D13) **pairs_with** `ch_threejs_dispose_gpu_memory` (D05): General three.js disposal rules.
- `fm_touch_just_pressed_missed_in_physics_step` (D11) **same_root_cause** `ch_fixed_timestep_input` (D05): Input edges sampled on a different cadence than the simulation.
- `fm_touch_just_pressed_missed_in_physics_step` (D11) **same_root_cause** `fm_unity_input_pressed_checked_in_wrong_update_phase` (D05): Same edge-versus-update-phase mechanism.
- `fm_caught_error_result_ignored` (D05) **pairs_with** `fm_roblox_server_boot_crash_wrong_spawn_no_hud` (D14): Starting each service in pcall isolates boot failures only if each failure is reported.
- `fm_caught_error_result_ignored` (D05) **pairs_with** `fm_test_passes_while_runtime_errors_logged` (D17): That node fails runs that log errors; caught errors never reach the log unless reported.
- `fm_fire_and_forget_async_exception_unobserved` (D05) **pairs_with** `fm_web_production_errors_not_captured_or_unnamed` (D14): Unobserved task failures never reach a production error reporter.
- `fm_roblox_script_timeout_not_raised_by_error_event` (D14) **pairs_with** `fm_caught_error_result_ignored` (D05): Two ways Roblox script failures go unreported: an ignored pcall result and a watchdog timeout that never fires ScriptContext.Error.
- `fm_shared_cached_resource_carries_runtime_edits` (D05) **pairs_with** `ch_procgen_prefab_embedding` (D07): That node notes Godot returns a cached resource when loaded again and advises duplicate() before modifying a placed copy.
- `fm_shared_cached_resource_carries_runtime_edits` (D05) **same_root_cause** `ch_run_state_shared_mutable_default` (D02): A mutable default shared by every instance carries state between runs.
- `fm_shared_cached_resource_carries_runtime_edits` (D05) **same_root_cause** `ch_unity_scriptableobject_progress_lost_in_build` (D02): Same shared asset, seen as progress that survives editor play but not a build.
- `fm_follow_camera_holds_freed_target_after_reload` (D06) **same_root_cause** `fm_restart_keeps_state_outside_restarted_scope` (D05): Both are stale state that survives outside what a restart recreates; this node is the camera-target case.
- `fm_process_global_logger_breaks_later_test_apps` (D14) **same_root_cause** `fm_bevy_states_never_run_without_states_plugin` (D05): Both are headless Bevy App setup failures, but one is a process-wide logger installed twice and the other is a missing StatesPlugin.
- `fm_roblox_require_asset_id_not_mainmodule` (D05) **pairs_with** `ch_roblox_free_model_remote_require_backdoor` (D15): require by asset id is also how free-model backdoors load remote code; review any asset id a project requires.
- `fm_phaser_stopped_scene_stays_in_memory` (D13) **same_root_cause** `fm_scene_restart_duplicates_long_lived_listeners` (D05): Both are Phaser scene lifecycle leftovers; here the leftover is the stopped scene itself rather than its listeners.
- `fm_unity_saveable_entity_id_differs_between_scenes` (D12) **same_root_cause** `fm_save_folder_moves_when_identity_changes` (D05): Both lose saved progress because the key used to find it changed; here the key is the per-object identifier across scenes.
- `fm_phaser_camera_jitter_following_tweened_target` (D06) **same_root_cause** `fm_unity_camera_reads_rigidbody_position_not_transform` (D05): Both are follow-camera jitter from reading the target at the wrong time or source.
- `fm_playcanvas_mesh_collider_not_released_on_destroy` (D13) **same_root_cause** `ch_threejs_dispose_gpu_memory` (D05): Both leak because engine-owned native or GPU resources are not released on destroy.
- `ch_unity_isnull_assertion_fails_for_destroyed_object` (D14) **same_root_cause** `fm_destroyed_unity_object_compares_unequal_with_csharp_null` (D05): Both come from Unity destroyed objects that are not real null.
- `fm_cocos_native_node_position_mutation_ignored` (D05) **pairs_with** `fm_cocos_preview_scene_not_included_in_build` (D04): Both are Cocos Creator platform and build pitfalls.
- `fm_cocos_preview_scene_not_included_in_build` (D04) **pairs_with** `fm_cocos_native_node_position_mutation_ignored` (D05): Both are Cocos Creator pitfalls.
- `fm_godot_else_after_separate_ifs_runs_for_earlier_branch` (D05) **same_root_cause** `fm_animation_overwritten_by_state_logic_same_frame` (D09): Both end with the wrong animation because of how movement logic chooses animations.
- `fm_godot_respawn_loses_authority_because_queued_node_keeps_name` (D12) **same_root_cause** `ch_godot_double_death_before_free` (D05): Both come from queue_free deleting nodes later.
- `fm_godot_saved_scene_bundles_scripts_and_hides_global_class` (D12) **pairs_with** `fm_save_written_to_readonly_project_path` (D05): Both concern where and how Godot writes saved files.
- `fm_godot_state_setter_reconnects_signal_already_connected` (D05) **same_root_cause** `ch_godot_retry_duplicate_signal_connections` (D02): Both are duplicate signal connections in Godot.
- `fm_phaser_camera_postfx_stays_after_overlay_scene_closes` (D08) **pairs_with** `fm_wake_or_resume_data_never_reaches_init` (D05): Both concern state when a paused Phaser scene resumes.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_boot_broken` (Trigger C), `qr_playtest_ready` (Trigger B).
- **Detailed References:** [LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md) · [test_boot_integrity.luau](../../engines/roblox/templates/tests/test_boot_integrity.luau) · [AI_SKILLS_AND_KNOWLEDGE.md](../../engines/roblox/AI_SKILLS_AND_KNOWLEDGE.md)
- **Challenge Nodes:** `ch_fixed_timestep_input`, `ch_interpolation_damping`, `ch_ecs_entity_lifetime`, `ch_atomic_save_write_recovery`, `ch_save_schema_versioning`, `fm_save_path_redirected_by_cloud_sync`, `ch_save_storage_location_traps`, `ch_godot_pause_timer_default`, `ch_unity_gc_spikes_pooling`, `ch_ecs_system_order_commands`, `ch_hot_reload_state_pitfalls`, `ch_threejs_dispose_gpu_memory`, `ch_cross_platform_determinism`, `ch_roblox_native_parallel_luau` (look up with `scripts/qr.py --id` or `--neighbors`).

### Wave 15 challenge nodes (2)

Merged from the Wave 15 research streams (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **A Unity Invoke with a delay never seems to fire, because another object carries the same script with a different delay** (`fm_unity_delayed_invoke_runs_on_unexpected_duplicate_component`; engine unity; platforms web, pc, mobile, console; code type csharp; game types any)
  - Symptom: My delayed scene reload after a crash never happens, even though the delay is set to 2 seconds.
  - Fix: Log the delay value and add a log inside the invoked method to see whether Invoke runs. Invoke delays are in seconds, so a value such as 120 means two minutes. If the logged delay is right but the call still seems missing, check for more than one object with the script: log GetInstanceID() and pass gameObject as the second argument to Debug.Log, so clicking the message highlights the object. Different IDs mean different objects, each with its own delay field. Click the messages, find any object that unexpectedly has the script, remove the component from it, and make sure each intended object has only one copy of the component.
  - Root cause: A serialized field belongs to each component instance, so a duplicate component on another object can run the same code with different settings and make a delay look broken.
  - Self-check (runtime): Log the instance ID and delay of every object running the delayed call during one crash sequence. Pass when: Exactly the intended objects run the call, each with the expected delay, and the delayed action happens on time.
  - Sources: https://community.gamedev.tv/t/invoke-is-not-working/254827
- **A Godot exported variable typed as a custom resource cannot be assigned the script that defines it** (`fm_godot_exported_typed_resource_assigned_script_file`; engine godot; platforms web, pc, mobile; code type gdscript; game types any)
  - Symptom: I made a custom resource class, but when I try to assign my .gd file to the exported variable in the Inspector, it is not accepted.
  - Fix: A .gd file is a script, not a resource instance. Create a resource that uses the script (right-click in the FileSystem dock, New Resource, choose the custom class, save it as .tres), then assign that resource. Also note that assigning a value that does not fit a more specific static type can be discarded silently, so a wrong assignment may look like nothing happened.
  - Root cause: A class definition and an instance of that class are different things; an exported property typed as a resource expects an instance, and static typing can drop mismatched assignments silently.
  - Self-check (static): Inspect every exported property typed as a custom Resource and list what is assigned. Pass when: Each assigned value is a resource instance of the expected class, not a script file.
  - Sources: https://forum.godotengine.org/t/exported-static-typing-with-gdscript-files-that-extend-classes/147691

### Wave 16 challenge nodes (3)

Merged from verified local-triage drafts (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Custom Phaser game object disappears when physics is added** (`fm_phaser_custom_object_needs_both_scene_and_physics_add_existing`; engine phaser; platforms web; code type js_ts; game types any)
  - Symptom: A custom game object vanishes from the screen once physics code is added to it.
  - Fix: In the object's constructor keep scene.add.existing(this) and also call scene.physics.add.existing(this). Check the browser console for errors and a null body.
  - Root cause: Display registration and physics registration are separate steps; replacing one with the other leaves the object without a body or off the display list.
  - Self-check (runtime): Create the custom object and assert it is on the display list and has a physics body. Pass when: The object is visible and its body is not null.
  - Sources: https://phaser.discourse.group/t/phaser-physics-gameobject-disappearing-when-applying-physics/14703
- **Phaser shows a white screen when a scene class is referenced before it is defined** (`fm_phaser_scene_class_used_before_definition_or_methods_in_constructor`; engine phaser; platforms web; code type js_ts; game types any)
  - Symptom: A new Phaser scene shows a blank white screen.
  - Fix: Define the scene class before the game config that references it, extend Phaser.Scene with a capital S, and declare preload, create and update as class methods rather than functions nested inside the constructor.
  - Root cause: JavaScript classes cannot be used before their declaration, and functions nested in a constructor are not methods the engine can call.
  - Self-check (static): Lint scene files so each scene class is declared before new Phaser.Game and lifecycle methods sit directly on the class. Pass when: No scene class is referenced before its declaration.
  - Sources: https://phaser.discourse.group/t/why-isnt-this-scene-working/14394
- **Embedded Cocos game crashes the host iOS app when exiting** (`fm_cocos_embedded_ios_game_exit_crashes_without_director_end`; engine cocos; platforms mobile; code type js_ts; game types any)
  - Symptom: After leaving an embedded Cocos game scene, the host iOS app crashes.
  - Fix: Call cc.director.end() from the Cocos project when exiting the game.
  - Root cause: Pausing the engine loop does not tear down engine state, so the host can later touch objects that are no longer valid.
  - Self-check (runtime): Enter and exit the embedded game several times. Pass when: The host app keeps running.
  - Sources: https://forum.cocos.org/t/ios-cc-ccdirectorcaller-ios-mm/52226

### Wave 17 challenge nodes (1)

Merged from verified local-triage drafts (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Phaser background animation scene stops when other scenes start** (`ch_phaser_persistent_background_scene_runs_behind_other_scenes`; engine phaser; platforms web; code type js_ts; game types puzzle)
  - Symptom: A separate scene meant to show an animated background behind the menu, level select and game scenes does not keep running as scenes change.
  - Fix: Start the background scene once and leave it running behind the others while switching between the other scenes, since scenes run independently.
  - Root cause: Scenes run independently, so a background scene can stay running while other scenes are switched.
  - Self-check (runtime): Switch between menu, level select and game scenes. Pass when: The background animation keeps running throughout.
  - Sources: https://phaser.discourse.group/t/use-a-scene-as-a-fullscreen-background-animation-for-all-other-game-scenes/14483

### Wave 18 challenge nodes (5)

Added by Wave 18 thin-coverage research (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **GameMaker variable declared without var is shared instead of temporary** (`fm_gamemaker_variable_without_var_becomes_instance_variable`; engine gamemaker; platforms pc, mobile, web, console; code type none; game types any)
  - Symptom: A variable meant as a temporary value inside an event or script keeps or leaks its value, because it was declared without the var keyword.
  - Fix: Declare temporary variables with the var keyword. Variables declared with var are local to the event or script, while variables declared without var are instance variables.
  - Root cause: Without var, GameMaker stores the variable on the instance, so it lives beyond the event and is visible to other code on that instance.
  - Self-check (static): Search scripts and events for temporary variables declared without var. Pass when: Every temporary variable is declared with var.
  - Sources: https://gamedev.stackexchange.com/q/111331
- **GameMaker array slot still holds a destroyed instance id** (`fm_gamemaker_destroyed_instance_reference_checked_as_undefined`; engine gamemaker; platforms pc, mobile, web, console; code type none; game types any)
  - Symptom: After destroying an instance stored in an array, checking the array slot for undefined does not show that the instance is gone.
  - Fix: Check with instance_exists(objects[i, j]), which returns false when the instance has been destroyed. Optionally also set the slot to undefined when destroying the instance.
  - Root cause: Destroying an instance does not clear variables that stored its id, so the stored id is not undefined; only instance_exists reports that the instance no longer exists.
  - Self-check (runtime): Destroy an instance referenced from an array and run the existence check. Pass when: The check reports the destroyed instance as missing and live instances as present.
  - Sources: https://gamedev.stackexchange.com/q/144898
- **Armory logic node array loop with remove deletes only half the objects** (`fm_armory_array_loop_remove_skips_every_other_object`; engine armory; platforms pc, mobile, web; code type visual_scripting, haxe; game types any)
  - Symptom: Looping over an array of objects and removing objects inside the loop deletes only about half of them.
  - Fix: Collect the objects to delete in a separate array, then iterate over that array while deleting from the original array, and clear the temporary array afterwards.
  - Root cause: Removing an element shifts the following elements down, so the next object moves into the current index and is skipped when the loop index advances.
  - Self-check (runtime): Run the loop on an array of several objects that should all be removed. Pass when: Every intended object is removed.
  - Sources: https://github.com/armory3d/armory_legacy/issues/2182
- **Armory child object drifts when its fetched location is set back** (`fm_armory_get_location_world_space_set_location_local_space`; engine armory; platforms pc, mobile, web; code type visual_scripting, haxe; game types any)
  - Symptom: Using a location read with Get object location to later set the location moves a child object wrongly, and it drifts as its parent moves.
  - Fix: Convert the world-space location to the parent's local space with the World Vector to Local Space node before setting it, or use the Parent Relative option added to the location nodes.
  - Root cause: Get object location returns the world-space location, while Set object location sets the local position relative to the parent object.
  - Self-check (runtime): Move the parent and copy the child's location back to itself. Pass when: The child stays in place relative to its parent.
  - Sources: https://github.com/armory3d/armory_legacy/issues/2241
- **Luau prints different results at different optimization levels** (`fm_luau_constant_folding_ignores_metamethod_side_effects`; engine luau; platforms roblox; code type luau; game types any)
  - Symptom: A table field read prints one value without optimization and a stale value at optimization levels 1 and 2.
  - Fix: Update to a Luau version that includes the fix that stops constant-folding fields of tables passed to a metamethod.
  - Root cause: Table field constant propagation could fold a read to a stale value when the table was handed to a metamethod on a different value, which could change the field.
  - Self-check (runtime): Run the same script at optimization level 0 and at levels 1 and 2. Pass when: All optimization levels print the same result.
  - Sources: https://github.com/luau-lang/luau/issues/2978

### Wave 19 challenge nodes (16)

Merged from verified local-triage drafts (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Cocos2d-iPhone coin sprites should reappear after a delay once they leave the screen** (`ch_cocos2d_iphone_respawn_sprites_after_delay_with_nstimer`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: Coin CCSprites should show up again a few seconds after they move off the screen.
  - Fix: In updateRunning, move each coin with a CCSequence of CCMoveTo and CCCallBlockN, and call updateRunning on a repeating NSTimer with the wanted interval.
  - Root cause: not stated
  - Self-check (runtime): Let coins leave the screen and wait for the timer interval. Pass when: Coins reappear after the configured delay.
  - Sources: https://gamedev.stackexchange.com/q/59403
- **Unity iOS native plugin calls fail in the Editor** (`ch_unity_ios_native_plugin_only_runs_on_device`; engine unity; platforms mobile; code type csharp; game types any)
  - Symptom: Native functions imported from an iOS plugin do not work when tested in the Unity Editor.
  - Fix: Put the plugin header and implementation under Assets/Plugins/iOS, and build and run on a physical iOS device rather than the Editor or Simulator.
  - Root cause: Native extern calls to an iOS plugin do not run inside the Unity Editor.
  - Self-check (build): Build to an iOS device and call the plugin function. Pass when: The native function runs on the device.
  - Sources: https://gamedev.stackexchange.com/q/44087
- **Cocos2d-iPhone objects need their own class instead of loose sprites and labels** (`ch_cocos2d_iphone_sprite_subclass_owns_its_label`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: A beginner wants to structure game objects in an object-oriented way, for example a sprite that carries a label.
  - Fix: Create an Objective-C class that inherits from CCSprite and override init to add the label as a child.
  - Root cause: not stated
  - Self-check (static): Create the subclass and add it to the scene. Pass when: The label appears as a child of the sprite.
  - Sources: https://gamedev.stackexchange.com/q/37749
- **Unity game needs to know the Android version to enable features** (`ch_unity_read_android_sdk_level_with_androidjni`; engine unity; platforms mobile; code type csharp; game types any)
  - Symptom: Code should run only on Android 4.4 or higher.
  - Fix: Use AndroidJNI to read the static field SDK_INT of android/os/Build$VERSION, which gives the integer SDK level, and compare it. Use slashes in the class name, because dots crash in debuggable builds.
  - Root cause: not stated
  - Self-check (runtime): Run on devices below and above the target SDK level. Pass when: The SDK level is read correctly and the feature is gated.
  - Sources: https://gamedev.stackexchange.com/q/95342
- **Spawning different enemy subclasses needs a cleaner factory** (`ch_java_create_enemy_subclass_by_class_name`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: A Java Android game wants a better way to create enemies of different subclasses.
  - Fix: Create the instance from the class name with Class.forName(className).getConstructor().newInstance().
  - Root cause: not stated
  - Self-check (runtime): Spawn each enemy type by class name. Pass when: The correct subclass is created.
  - Sources: https://gamedev.stackexchange.com/q/37344
- **Native Android code cannot open files in the assets folder by path** (`ch_android_ndk_read_assets_with_assetmanager`; engine android; platforms mobile; code type cpp; game types any)
  - Symptom: Native activity C code needs to read files from the Android assets folder.
  - Fix: Get the AssetManager in Java, pass it to the C code, and use the AssetManager APIs, or a library such as android_fopen that maps fopen-style calls to assets.
  - Root cause: Android assets are packed inside the APK and have no normal filesystem path.
  - Self-check (runtime): Open an asset from native code. Pass when: The asset contents are read.
  - Sources: https://gamedev.stackexchange.com/q/165071
- **LibGDX game needs a start screen and a way to switch screens** (`ch_libgdx_switch_screens_with_game_setscreen`; engine libgdx; platforms pc, mobile, web; code type java_kotlin; game types any)
  - Symptom: A LibGDX Android game needs to choose a starting screen and move between menu and game.
  - Fix: Extend com.badlogic.gdx.Game instead of implementing ApplicationListener, and use setScreen to switch between screens such as the main menu and the game screen.
  - Root cause: LibGDX uses one Activity, and screens are managed inside the game with the Game class.
  - Self-check (runtime): Start at the menu and switch to the game screen. Pass when: The correct screen shows after each switch.
  - Sources: https://gamedev.stackexchange.com/q/75324
- **Game thread runs faster on faster Android processors** (`fm_android_fixed_sleep_gives_hardware_dependent_frame_rate`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: A game loop that sleeps a fixed time each frame runs at different speeds on different devices.
  - Fix: Measure the average time between sleeps over the last several frames and sleep only for the target frame time minus that average, so the loop targets a fixed FPS.
  - Root cause: A fixed sleep does not account for the time the frame itself took, so faster hardware runs more frames per second.
  - Self-check (measure): Run on a slow and a fast device and count frames per second. Pass when: The frame rate is close to the target on both.
  - Sources: https://gamedev.stackexchange.com/q/4494
- **Background timer keeps running after the Android game closes** (`ch_android_background_timer_checks_app_pid_still_running`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: A timer started by the game keeps running after the game is closed.
  - Fix: Pass the app's process ID to the background task, and have the task check with ActivityManager whether that process is still running before it acts.
  - Root cause: The app cannot reliably tell the background task that it has closed.
  - Self-check (runtime): Close the game and wait for the timer. Pass when: The timer stops acting after the game closes.
  - Sources: https://gamedev.stackexchange.com/q/111900
- **Phaser beginner cannot give a scene a key or add a new scene** (`ch_phaser_scene_class_with_key_and_scene_start`; engine phaser; platforms web, mobile; code type js_ts; game types any)
  - Symptom: A scene written as a plain object with preload, create and update, as in the tutorial, has no obvious key, and it is unclear how to add another scene.
  - Fix: Define each scene as a class and pass its key in the constructor, then start another scene with this.scene.start('scene2').
  - Root cause: not stated
  - Self-check (runtime): Start the second scene from the first. Pass when: The second scene loads.
  - Sources: https://phaser.discourse.group/t/how-does-this-scene-work-and-how-to-create-a-new-scene/14384
- **AndEngine game throws IllegalStateException when calling Scoreloop** (`fm_andengine_scoreloop_called_off_ui_thread`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: Scoreloop calls from an AndEngine game fail with 'you are not calling from the main thread context'.
  - Fix: Put the Scoreloop call in a Runnable and run it on the UI thread with Activity.runOnUiThread, or a Handler on the main looper.
  - Root cause: Scoreloop requires calls from the main UI thread, but the game logic runs on another thread.
  - Self-check (runtime): Trigger the Scoreloop update from the game loop. Pass when: No IllegalStateException and the update succeeds.
  - Sources: https://gamedev.stackexchange.com/q/62484
- **Phaser scenes cannot reach a shared Settings object declared as a top-level var** (`fm_phaser_es_module_top_level_var_not_global`; engine phaser; platforms web, mobile; code type js_ts; game types any)
  - Symptom: A Settings object meant to be shared across scenes, such as the level select scene, is not visible from other scenes.
  - Fix: Attach the instance to the global object, for example window.mysettings = new Settings(), or put it in a module that exports the instance and import that module in each scene.
  - Root cause: In ES modules, a top-level var does not become a property of the global object.
  - Self-check (runtime): Read the settings from the level select scene. Pass when: The scene sees the shared settings.
  - Sources: https://phaser.discourse.group/t/how-to-access-a-custom-class-settings-global-variable-from-phaser-scene-game-instance/14445
- **Unity Android permission request has no result callback** (`ch_unity_android_permission_result_via_onapplicationfocus`; engine unity; platforms mobile; code type csharp; game types any)
  - Symptom: After requesting an Android permission at runtime, the game has no callback that says whether it was granted.
  - Fix: Use OnApplicationFocus(bool) to detect when the app regains focus after the native permission dialog closes, then call Permission.HasUserAuthorizedPermission to read the result.
  - Root cause: Unity's permission API does not provide a callback for the permission result.
  - Self-check (runtime): Request a permission, answer the dialog, and log the result on focus. Pass when: The logged result matches the choice.
  - Sources: https://gamedev.stackexchange.com/q/175751
- **Android missile speed changes with frame rate** (`fm_android_missile_moves_fixed_pixels_per_frame`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: Missiles move at different speeds depending on how fast the device runs.
  - Fix: Multiply velocity by the elapsed time since the last frame instead of subtracting a fixed number of pixels per frame.
  - Root cause: Movement subtracted a fixed pixel amount per frame instead of using speed times elapsed time.
  - Self-check (measure): Run at different frame rates and measure missile travel over one second. Pass when: Travel distance is the same.
  - Sources: https://gamedev.stackexchange.com/q/7518
- **Scrolling terrain moves faster when the frame rate is higher** (`fm_android_terrain_scroll_tied_to_draw_rate`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: Procedural 2D terrain scrolls at a speed that depends on the frame rate.
  - Fix: Separate updating from drawing: accumulate elapsed time and run updates at a fixed rate, and scroll smoothly by advancing a pixel offset each update, shifting tiles when it passes one tile.
  - Root cause: Drawing and updating were tied together, so a high frame rate ran updates, and scrolling, too often.
  - Self-check (measure): Run at different frame rates and measure scroll speed. Pass when: Scroll speed is the same.
  - Sources: https://gamedev.stackexchange.com/q/38861
- **Java interface fields do not act as protected instance state** (`fm_java_interface_fields_are_public_static_final`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: An engine abstraction puts protected fields in an interface, and it does not work as intended.
  - Fix: Declare getter methods in the interface instead of fields, and keep the data in private fields of the implementing class, with setters that can stay hidden.
  - Root cause: Fields declared in a Java interface are implicitly public static final.
  - Self-check (static): Compile and inspect the interface members. Pass when: State lives in the class, and the interface exposes getters.
  - Sources: https://gamedev.stackexchange.com/q/46189

### Wave 30 challenge nodes (1)

Added by Wave 30 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **WebGL 2 uniform blocks fail when the block binding and the buffer binding are confused** (`fm_webgl2_uniform_block_binding_is_separate_from_buffer_upload`; engine webgl2; platforms web; code type js_ts; game types any)
  - Symptom: A uniform block does not receive the uploaded buffer data, and there is no single required call order.
  - Fix: At initialization, call uniformBlockBinding to map each program uniform block to a bind point. At render time, bind the buffer to that bind point with bindBufferBase or bindBufferRange, then update the buffer data if needed. WebGL 2 does not support layout(binding = x).
  - Root cause: uniformBlockBinding chooses which bind point a program block reads, and bindBufferBase or bindBufferRange chooses which buffer is attached to that bind point.
  - Self-check (runtime): Draw with a uniform block after setting the block binding and the buffer binding separately. Pass when: The shader reads the intended uniform buffer.
  - Sources: https://stackoverflow.com/questions/56760912, https://stackoverflow.com/a/56784610, Attribution: Stack Overflow question 56760912 by 784519; answer 56784610 by user128511; licensed CC BY-SA 4.0; content paraphrased

## Wave 56: Challenge Playbook & Micro-Insights

Added by Wave 56 thin-coverage research (January 2, 2027). Each entry mirrors its sharded micro-node and links to primary sources.

### libGDX ParticleEffectActor.cancel() restarts a stopped effect instead of cancelling it (`fm_libgdx56_particle_effect_actor_cancel_sets_running_true`)
- **Platforms / Engine / Language:** pc, mobile, web | `libgdx` | java_kotlin
- **Symptom:** Calling cancel() on a Scene2D ParticleEffectActor does not stop the particles, and a stopped effect can start running again.
- **Root cause:** ParticleEffectActor.cancel() assigned isRunning = true instead of false, so it could not cancel the effect and restarted one that had stopped (libgdx/libgdx issue #7869).
- **Fix:** Use a libGDX build that includes pull request #7870 (merged on master after libGDX 1.14.2 (released 2026-06-05), so it is not in any release yet), which sets isRunning = false in cancel(). On 1.14.2 and earlier, stop the effect through the wrapped ParticleEffect instead of ParticleEffectActor.cancel().
- **Trade-off:** None beyond upgrading or avoiding the broken method.
- **Self-check (runtime):** Start a ParticleEffectActor, let it finish or stop it, call cancel(), and step the stage for several frames. Pass when: No new particles are emitted after cancel(), and a stopped effect stays stopped.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-56-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-56-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/issues/7869), [2](https://github.com/libgdx/libgdx/pull/7870)
- **Attribution:** libGDX source, issues and pull requests, licensed Apache-2.0; content paraphrased

### libGDX Android input resets movement deltas for pointer 0 only (`fm_libgdx56_android_pointer_delta_reset_only_first_pointer`)
- **Platforms / Engine / Language:** mobile | `libgdx` | java_kotlin
- **Symptom:** On Android, multi-touch movement deltas for the second and later pointers can carry over from earlier events instead of being reset.
- **Root cause:** The delta reset loop in DefaultAndroidInput iterated over all indices but always wrote deltaX[0] and deltaY[0], a long-standing typo (libgdx/libgdx issue #7837).
- **Fix:** Use a libGDX build that includes pull request #7838 (merged on master after libGDX 1.14.2 (released 2026-06-05), so it is not in any release yet), which replaces the loop with Arrays.fill() so every pointer's delta is reset.
- **Trade-off:** None.
- **Self-check (runtime):** On Android, drag with two fingers, lift them, and read getDeltaX(1) and getDeltaY(1) on the next frame with no new movement. Pass when: Deltas for every pointer index are 0 when that pointer did not move.
- **Playbooks:** [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/issues/7837), [2](https://github.com/libgdx/libgdx/pull/7838)
- **Attribution:** libGDX source, issues and pull requests, licensed Apache-2.0; content paraphrased

### libGDX ActorGestureListener crashes with a NullPointerException during touch up or long press (`fm_libgdx56_actor_gesture_listener_touchup_reentrant_npe`)
- **Platforms / Engine / Language:** pc, mobile, web | `libgdx` | java_kotlin
- **Symptom:** A Scene2D game crashes at random in ActorGestureListener (touchUp or the longPress task) with a NullPointerException on stageToLocalCoordinates, even when game code never uses long press.
- **Root cause:** ActorGestureListener.handle() called GestureDetector.touchUp(), which can re-enter the listener; the reentrant callback cleared the actor or changed the shared tmpCoords before the outer call used them (libgdx/libgdx issue #7660).
- **Fix:** Use a libGDX build that includes pull request #7827 (merged on master after libGDX 1.14.2 (released 2026-06-05), so it is not in any release yet), which saves the converted touch coordinates before calling GestureDetector.touchUp().
- **Trade-off:** None.
- **Self-check (runtime):** Run the reproduction linked from issue #7660: hold one finger on an actor with a gesture detector while a second touch triggers a reentrant callback, then release. Pass when: No NullPointerException is thrown from ActorGestureListener during touch up or long press.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-56-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-56-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/issues/7660), [2](https://github.com/libgdx/libgdx/pull/7827)
- **Attribution:** libGDX source, issues and pull requests, licensed Apache-2.0; content paraphrased

### libGDX LWJGL3 leaks native memory each time an OGG sound is loaded (`fm_libgdx56_lwjgl3_ogg_loader_leaks_native_decode_buffer`)
- **Platforms / Engine / Language:** pc | `libgdx` | java_kotlin
- **Symptom:** Repeatedly loading and unloading an OGG sound on desktop makes process memory grow without bound (10 GB or more within a minute) while the Java heap stays small.
- **Root cause:** Since 1.12.1 the LWJGL3 OGG loader did not free the malloc'ed buffer that stb_vorbis returns from full-file decoding (libgdx/libgdx issue #7712).
- **Fix:** Update to libGDX 1.14.2 or later, which includes pull request #7808 that frees the decoded buffer.
- **Trade-off:** None.
- **Self-check (measure):** Load and unload one OGG Sound in a loop with -Xmx64M and watch process memory and Gdx.app.getNativeHeap(). Pass when: Process memory stays bounded across thousands of load and unload cycles.
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/issues/7712), [2](https://github.com/libgdx/libgdx/pull/7808)
- **Attribution:** libGDX source, issues and pull requests, licensed Apache-2.0; content paraphrased

### libGDX Android games that catch BACK crash at random on the back gesture when targeting Android 36 (`fm_libgdx56_android_predictive_back_callback_runs_immediately`)
- **Platforms / Engine / Language:** mobile | `libgdx` | java_kotlin
- **Symptom:** After updating to target SDK 36, a libGDX game that handles the BACK key crashes at random when the player uses the back gesture or button.
- **Root cause:** PredictiveBackHandler ran the BACK keyDown callback immediately instead of queueing it for processEvents() like older back handling, so game code ran at the wrong point in the lifecycle (libgdx/libgdx issue #7775).
- **Fix:** Update to libGDX 1.14.2 or later, which includes pull request #7777 and runs the predictive back callback through processEvents(). Before upgrading, the reporter's workaround was to keep targeting Android 35 without enabling OnBackInvokedCallback.
- **Trade-off:** None.
- **Self-check (runtime):** On an Android 16 (API 36) device, run a build targeting SDK 36 that calls setCatchKey(Keys.BACK, true), and use the back gesture many times during gameplay and menus. Pass when: No random crash occurs and BACK is handled at the normal input-processing time.
- **Playbooks:** [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/issues/7775), [2](https://github.com/libgdx/libgdx/pull/7777)
- **Attribution:** libGDX source, issues and pull requests, licensed Apache-2.0; content paraphrased

### libGDX Json cannot read back a saved CharArray that contains digits or a closing brace (`fm_libgdx56_json_chararray_round_trip_fails_minimal_output`)
- **Platforms / Engine / Language:** pc, mobile, web | `libgdx` | java_kotlin
- **Symptom:** Loading a save written by libGDX Json throws SerializationException when a stored CharArray contains '0'-'9' or '}'.
- **Root cause:** With the minimal OutputType, such CharArray values were written as bare strings; digits were read back as numbers and converted by code point, and a leading '}' was treated as structure (libgdx/libgdx pull request #7764).
- **Fix:** Update to libGDX 1.14.2 or later, which includes pull request #7764 and quotes these values so CharArray round-trips.
- **Trade-off:** Existing saves written by the broken version may still fail to load and need migration.
- **Self-check (runtime):** Write a CharArray containing digits and '}' with Json using minimal output, then read it back. Pass when: The loaded CharArray equals the original and no SerializationException is thrown.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-56-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-56-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/pull/7764)
- **Attribution:** libGDX source, issues and pull requests, licensed Apache-2.0; content paraphrased

### libGDX XmlReader.Element keeps its old parent after being moved (`fm_libgdx56_xmlreader_parent_not_updated_when_moving_elements`)
- **Platforms / Engine / Language:** pc, mobile, web | `libgdx` | java_kotlin
- **Symptom:** Moving an XML element to another parent leaves getParent() pointing at the old parent, so tree walks disagree with the child lists.
- **Root cause:** The parent field of XmlReader.Element was set only in the constructor and never updated when the element was added to or removed from another element (libgdx/libgdx issue #7734).
- **Fix:** Update to libGDX 1.14.2 or later, which includes pull request #7735 and updates the parent field on add and remove.
- **Trade-off:** None.
- **Self-check (runtime):** Remove a child element from one parent, add it to another, and call getParent() on it. Pass when: getParent() returns the new parent, and null after the element is removed without being re-added.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-56-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-56-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/issues/7734), [2](https://github.com/libgdx/libgdx/pull/7735)
- **Attribution:** libGDX source, issues and pull requests, licensed Apache-2.0; content paraphrased

### libGDX iOS Preferences flush can corrupt the save file (`fm_libgdx56_ios_preferences_flush_not_atomic`)
- **Platforms / Engine / Language:** mobile | `libgdx` | java_kotlin
- **Symptom:** On iOS, saved preferences are sometimes corrupted or lost after the app is killed while saving.
- **Root cause:** IOSPreferences.flush wrote the file in place; unlike the Android backend it was neither atomic nor asynchronous, and it wrote on the main thread (libgdx/libgdx pull request #7833).
- **Fix:** Use a libGDX build that includes pull request #7833 (merged on master after libGDX 1.14.2 (released 2026-06-05), so it is not in any release yet), which makes the flush atomic. The fix still uses a deprecated NSDictionary write method until MobiVM adds the replacement binding.
- **Trade-off:** The write still happens on the main thread.
- **Self-check (runtime):** On iOS, flush preferences repeatedly while killing the app, then relaunch and load them. Pass when: Preferences always load as either the previous or the new complete contents, never a corrupted file.
- **Playbooks:** [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/pull/7833)
- **Attribution:** libGDX source, issues and pull requests, licensed Apache-2.0; content paraphrased

### libGDX I18NBundle.keys() leaves out keys inherited from parent bundles (`ch_libgdx56_i18nbundle_keys_omits_parent_bundle_keys`)
- **Platforms / Engine / Language:** pc, mobile, web | `libgdx` | java_kotlin
- **Symptom:** A tool that lists all translation keys misses keys defined only in a parent bundle.
- **Root cause:** keys() returned only keys defined in the current bundle, and the parent field is private with no accessor (libgdx/libgdx pull request #7910).
- **Fix:** Use a libGDX build that includes pull request #7910 (merged on master after libGDX 1.14.2 (released 2026-06-05), so it is not in any release yet) and call keys(true) to include parent keys without duplicates.
- **Trade-off:** None.
- **Self-check (static):** Load a child bundle with a parent and compare keys(true) with the union of keys in the hierarchy. Pass when: keys(true) returns every key in the hierarchy exactly once.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-56-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-56-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/pull/7910)
- **Attribution:** libGDX source, issues and pull requests, licensed Apache-2.0; content paraphrased

### libGDX 3D model Node with a null id crashes node lookup or comparisons (`fm_libgdx56_model_node_id_null_crashes_lookup`)
- **Platforms / Engine / Language:** pc, mobile, web | `libgdx` | java_kotlin
- **Symptom:** Code that finds a model node or compares node.id.equals(...) crashes with a NullPointerException for nodes whose id was never set.
- **Root cause:** Node.id defaulted to null, and getNode and id comparisons did not expect null (libgdx/libgdx pull request #7758).
- **Fix:** Use a libGDX build that includes pull request #7758 (merged on master after libGDX 1.14.2 (released 2026-06-05), so it is not in any release yet), which defaults Node.id to an empty string. On 1.14.2, give every node an id or null-check before comparing.
- **Trade-off:** None.
- **Self-check (runtime):** Create a model Node without setting id, then call getNode and compare ids. Pass when: No NullPointerException occurs.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-56-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-56-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/pull/7758)
- **Attribution:** libGDX source, issues and pull requests, licensed Apache-2.0; content paraphrased

### libGDX TextField crashes with StringIndexOutOfBoundsException after text changes (`fm_libgdx56_textfield_cursor_selection_invariants_break_on_text_change`)
- **Platforms / Engine / Language:** pc, mobile, web | `libgdx` | java_kotlin
- **Symptom:** Copying or editing a Scene2D TextField crashes with StringIndexOutOfBoundsException when the cursor or selection points past the text.
- **Root cause:** TextField requires cursor and selectionStart to be valid indices, but those invariants were not enforced when the text changed (libgdx/libgdx pull request #7790).
- **Fix:** Update to libGDX 1.14.2 or later, which includes pull request #7790 and enforces the cursor and selection invariants on text change.
- **Trade-off:** None.
- **Self-check (runtime):** Select text in a TextField, replace the text programmatically with a shorter string, then copy or cut. Pass when: No StringIndexOutOfBoundsException occurs and the cursor stays within the text.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-56-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-56-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/pull/7790)
- **Attribution:** libGDX source, issues and pull requests, licensed Apache-2.0; content paraphrased

### Luau reports a type error because a ~= nil check leaves (string?) & ~nil (`fm_luau56_not_nil_refinement_of_blocked_type_not_simplified`)
- **Platforms / Engine / Language:** roblox | `luau` | luau
- **Symptom:** A nil check does not narrow a value, and the type error shows an intersection such as (string?) & ~nil.
- **Root cause:** When refine<T, ~nil> ran while T was still blocked, it returned T & ~nil, which was never simplified after T was solved; this regressed with LuauDontBlockRefinementUnconditionally (luau-lang/luau pull request #3027).
- **Fix:** Use Luau 0.748 or later, which includes pull request #3027; the ~nil case now waits on blocked types and unsolved type functions.
- **Trade-off:** None.
- **Self-check (build):** Run the type checker on the reproduction in pull request #3027. Pass when: No type error is reported for the ~= nil branch.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/luau-lang/luau/pull/3027)
- **Attribution:** Luau source and pull requests, licensed MIT; content paraphrased

### Luau treats (error)(...) or (assert)(false) as not terminating the function (`fm_luau56_grouped_error_call_loses_terminating_behavior`)
- **Platforms / Engine / Language:** roblox | `luau` | luau
- **Symptom:** A function that ends in a parenthesized error call reports FunctionExitsWithoutReturning, and later statements are not seen as unreachable.
- **Root cause:** Control flow analysis recognized builtin error and assert(false) calls as terminating, but not when the callee was wrapped in parentheses (luau-lang/luau pull request #2694, issue #2674).
- **Fix:** Use Luau 0.748 or later, which includes pull request #2694 and unwraps grouping around the callee. Or remove the parentheses around error or assert.
- **Trade-off:** None.
- **Self-check (build):** Type-check a function whose body is (error)("message") and is annotated to return never. Pass when: No FunctionExitsWithoutReturning error is reported.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/luau-lang/luau/pull/2694), [2](https://github.com/luau-lang/luau/issues/2674)
- **Attribution:** Luau source and pull requests, licensed MIT; content paraphrased
