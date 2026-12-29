# D13 — Performance & Platform Optimization

> **Scope:** Smooth frame rates on phones, tablets, and laptops by baking procedural materials, controlling draw calls, and budgeting expensive visual effects.

## 1. Subdomains
- **Frame Budgets:** 60 FPS desktop target; smooth 30–60 FPS on mid-tier mobile devices without thermal throttling.
- **Bake-and-Budget Pipeline:** author 3D assets with editable split parts and procedural wear layers, then **bake procedural materials into textures** and merge/atlas runtime parts to control material count and **draw calls**.
- **Alpha Overdraw & Expensive Effects:** budget planar reflections (double scene render), volumetric fog, and layered alpha particles (rain/smoke/telegraphs).
- **Crowd & Stress Profiling:** test with many simultaneous characters/instances on screen using frame inspection before calling a build done.

## 2. Smart Defaults (Silent)
- Run the **Integration Gate** on multi-repo builds: check frame budget on target device, recoil/hit-stop feel, and unified lighting mood together.
- Disable or downscale planar reflections and heavy DoF on mobile quality tiers.
- **Question Benchmarks (Protocol 16):** distrust FPS or load-time claims from other hardware, empty scenes, or dummy renderers; measure on the target device with a realistic crowd/stress scene.
- Precompile GPU pipelines during loading and test mobile builds after several minutes of play (`ch_pipeline_stutter`, `ch_mobile_thermal_budget`).

## 3. Verified AI / Superintelligence Integrations
- **Automated Frame & Draw-Call Checks:** engine profiler captures + Playwright FPS smoke tests for WebGL.
- **Texture Baking, glTF Compression & LOD Automation:** Blender agent skills for baking procedural nodes to PBR maps before export + `donmccurdy/glTF-Transform` (MIT) for Draco/Meshopt/KTX2/WebP asset compression and pruning.
- **Hybrid Sparse Distance Fields (VR/URP Research Pattern):** baking dense repeated static geometry into shared sparse distance fields, ray-marching distant instances, and restoring near meshes (e.g., Reef Strata v0.7 cutting desktop test tris 5.5M → 300K for Quest 3 URP) — **always profile on the actual target mobile/VR GPU**, because lower vertex/mesh counts trade off against extra fragment/compute tracing cost.
- **Blender Scene-Health Metrics (§6.17):** before scaling a Blender world, record polygon count, shared mesh datablocks (instancing), orphan datablocks, largest texture, missing images, and uncached simulation modifiers, and keep measured numbers separate from estimates ([CROSS_ENGINE §6.17](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#617-physika-offline-cloth-and-soft-body-bakes-and-the-3dworldbuilding-staged-blender-world-workflow-vetted-december-28-2026)).

## 4. Failure Modes & Trade-Offs
- **Draw-call explosion (`fm_draw_call_explosion`):** importing unmerged multi-part assets with separate materials per part.
- **Alpha-overdraw frame drop (`fm_alpha_overdraw_drop`):** overlapping transparent VFX layers choking mobile fill-rate.
- **Mesh Reduction ↔ SDF Shader/Compute Cost (`fm_sdf_shader_cost_shift`):** distance-field ray-marching cuts triangle counts dramatically but adds GPU fragment/compute work; never ship without on-device GPU profiling.
- **Visual Fidelity ↔ Mobile Frame Budget:** every added post-process or reflection must justify its ms cost.

## 4.5 Challenge Playbook & Micro-Insights

Apply these silently under Core Principle #0. Surface a detail only when the creator hits the symptom or asks. Each entry is a `challenge` node in `ontology.json`.

### Choosing Vulkan or GLES per Android device (`ch_android_vulkan_fallback`)
- **Symptom:** One graphics API for every Android phone either wastes headroom or crashes on bad drivers.
- **Fix:** Ship both renderers with Vulkan first and GLES 3 as fallback, and pick at launch from a device/GPU/driver allow-list or deny-list.
- **Concrete settings & micro-insights:**
  - VkQuality keeps Android 9 or lower and devices without Vulkan 1.1 on GLES; v1.2.4 recommends Vulkan on unknown devices that pass dEQP 3/2024 or later.
  - Dragon Quest Walk reported battery use falling from 24% to 21% per hour and frames missing 60 fps falling from 59% to 4% after moving to Vulkan, with a remotely updatable deny-list.
  - Some OEM drivers crashed when probing the driver version, which is why VkQuality added a startup mitigation.
  - A legacy GLES engine can opt into ANGLE with the com.android.graphics.driver.prefer_angle manifest metadata.
- **Trade-off:** More performance and lower power on capable devices vs. maintaining two shader paths and a device list.
- **Options:** `res_vkquality`
- **Sources:** [1](https://developer.android.com/blog/posts/vulkan-high-performance-android-gaming) [2](https://github.com/android/vkquality)

### Mobile feels uneven or laggy even at a steady FPS (`ch_mobile_frame_pacing_touch_latency`)
- **Symptom:** The FPS counter looks fine but motion stutters or taps feel late.
- **Fix:** Turn on frame pacing (Swappy), simulate on a fixed tick with interpolation, and react on finger-down.
- **Concrete settings & micro-insights:**
  - In Godot, Swappy frame pacing is wired into the Vulkan (Mobile) renderer, not Compatibility GL; keep fallback_to_opengl3 on.
  - The default swappy_mode auto_fps_auto_pipeline held 120 Hz 100% of the time on a test phone; the pipeline_forced_on setting held it only about 44%.
  - A 120 Hz physics tick caps tick latency at 8.3 ms; raise max_physics_steps_per_frame from 8 to 16 so a hitch up to about 133 ms does not slow the game.
  - Android agile_event_flushing delivers touches before each physics tick.
  - Act on finger-down; a tap lasts about 50–100 ms, which release-triggered input adds as lag.
  - Ignore taps on a game-over screen for about 0.4 s so the last in-game tap cannot hit Retry.
  - Put per-frame squash tweens on a child with physics_interpolation_mode OFF so they are not interpolated twice.
  - Template haptic pulses are 15 ms for light feedback and 60 ms for strong, with a 15 ms audio output latency target.
  - Measure with adb shell dumpsys SurfaceFlinger --timestats -enable and -dump and read the present-to-present histogram.
- **Trade-off:** Higher tick rate and Vulkan pacing cost CPU and a longer first launch, and uncapped 120 Hz drains battery faster on heavier games.
- **Options:** `res_godot_mobile_template`
- **Sources:** [1](https://github.com/AlparslanSemiz/godot-mobile-template/blob/main/FEEL.md) [2](https://developer.android.com/topic/performance/issues/slow-session)

### Mobile performance collapses after several minutes (`ch_mobile_thermal_budget`)
- **Symptom:** The game runs well at first, then throttles or locks to a lower FPS as the phone heats up.
- **Fix:** Watch thermal headroom and reduce resolution, effects or frame rate gradually before the OS throttles.
- **Concrete settings & micro-insights:**
  - Android getThermalHeadroom runs from 0.0 to 1.0, where 1.0 is SEVERE; it forecasts a chosen number of seconds ahead.
  - NaN usually means it was polled more than once every 10 seconds or the device lacks support. Some devices always report THERMAL_STATUS_NONE.
  - Unity 6.5+ on iOS caps at 30 FPS in Serious and 15 FPS in Critical thermal state by default; in Unity 6.3 an unexplained iOS 30 FPS lock can come from Classes/UnityAppController+Thermal.mm.
  - Android vitals treats a session as slow when over 25% of frames miss the target frame time (50 ms for 20 FPS, 34 ms for 30 FPS).
- **Trade-off:** Sustained smoothness and battery vs. lower peak fidelity.
- **Sources:** [1](https://developer.android.com/games/optimize/adpf/thermal) [2](https://developer.android.com/topic/performance/issues/slow-session) [3](https://docs.unity.com/engine/6000.5/script-reference/unityeditor/playersettings/adjustiosfpsusingthermalstate) [4](https://discussions.unity.com/t/solution-workaround-ios-locked-at-30-fps-after-upgrading-from-unity-2022-3-lts-to-unity-6-3-lts/1731379)

### First-encounter hitching from shader / pipeline compilation (`ch_pipeline_stutter`)
- **Symptom:** The game hitches the first time an effect, material or level appears.
- **Fix:** Create pipelines before gameplay: precompile or warm up at load, and persist any driver cache between runs.
- **Concrete settings & micro-insights:**
  - Godot 4.4+ precompiles through ubershaders. Attach a hidden invisible instance of dynamic effects so they are registered at load.
  - Godot's Canvas (2D) pipelines are not precompiled. Watch the Draw monitor for gameplay-time hitches.
  - Godot Compatibility needs content shown in the view frustum for one frame during loading.
  - The Godot 4.5 shader baker stores an intermediate format that helps startup on D3D12/Metal but does not remove runtime pipeline compilation.
  - Vulkan: use one VkPipelineCache and save it to disk; Khronos measured re-creation at 24.4 ms with a cache vs 50.4 ms without.
  - On tilers use LOAD_OP_CLEAR instead of vkCmdClear*Image and cache descriptor sets.
  - Metal 3: build GPU binaries offline from a JSON pipeline script into an MTLBinaryArchive; Metal -Os reduces size.
- **Trade-off:** Longer load or build time and larger caches vs. smooth first encounters.
- **Sources:** [1](https://docs.godotengine.org/en/stable/tutorials/performance/pipeline_compilations.html) [2](https://developer.samsung.com/galaxy-gamedev/resources/articles/usage.html) [3](https://github.khronos.org/Khronos-Site/samples/latest/samples/performance/pipeline_cache/README.html) [4](https://developer.apple.com/videos/play/wwdc2022/10102/)

### PC input lag or stutter around V-Sync (`ch_pc_vsync_input_lag`)
- **Symptom:** Controls feel delayed on a PC display or the game stutters with V-Sync.
- **Fix:** Offer a V-Sync toggle. On variable-refresh displays keep V-Sync on and cap FPS slightly below refresh.
- **Concrete settings & micro-insights:**
  - Godot's suggested VRR caps: 58 at 60 Hz, 115 at 120 Hz, 138 at 144 Hz, 224 at 240 Hz.
  - Godot 4.3+ Forward+/Mobile: a swapchain image count of 2 lowers latency, but a dip that would be 55 FPS on a 60 Hz display drops momentarily to 30.
  - Input.set_use_accumulated_input(false) removes per-frame input accumulation for lower latency.
  - Physics interpolation adds up to one tick of latency. Do not let players change physics FPS in competitive multiplayer, since outcomes differ.
- **Trade-off:** Latency vs. tearing and frame stability.
- **Sources:** [1](https://docs.godotengine.org/en/stable/tutorials/rendering/jitter_stutter.html)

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

### StreamingEnabled client scripts that index nil or hang on WaitForChild (`ch_roblox_streaming_waitforchild`)
- **Symptom:** Client errors such as attempt to index nil, or a loading screen that never dismisses, especially away from spawn.
- **Fix:** Use WaitForChild with a timeout when the instance is required, FindFirstChild when it is optional, Atomic models when descendants must arrive together, and PersistentLoaded before touching Persistent models. Do not block the loading screen on a spatial instance before the character exists.
- **Concrete settings & micro-insights:**
  - StreamingEnabled is on by default for new places and cannot be changed from a script. Only Workspace descendants stream; ReplicatedStorage and ReplicatedFirst do not.
  - WaitForChild without a timeout prints an infinite-yield warning after 5 seconds and can yield forever if the instance never streams in. Pass a timeout and handle nil.
  - CharacterAdded can fire before the character's descendants have replicated under streaming, so character.Humanoid can be nil.
  - A RemoteEvent and the instance it refers to travel independently. The event can arrive before the part exists, or the part may never stream to that client. RequestStreamAroundAsync before the teleport makes the minimum radius likely, not guaranteed.
  - Atomic models deliver their initial descendants with the model, but descendants added later still need WaitForChild. Persistent models arrive before Workspace.PersistentLoaded; wait for that event.
  - PersistentPerPlayer is Persistent only for players added with AddPersistentPlayer, and Atomic for everyone else. A Persistent child inside an Atomic or PersistentPerPlayer model makes the ancestor stay persistent. Staff confirmed this is by design.
  - Persistent models never stream out and permanently occupy memory. Use them rarely.
  - A streamed-out instance is parented to nil, not destroyed. Reading Position afterwards succeeds but returns the last replicated value, which can be arbitrarily stale. Test FindFirstAncestorWhichIsA("Workspace") before trusting client-side distance.
  - ChildAdded, ChildRemoved, and CollectionService added/removed signals also fire on stream in and stream out, so they are not proof of a real spawn or removal.
  - Cloning a map from ReplicatedStorage into Workspace and waiting for it on the client can hang the loading screen: before the character spawns there is no replication focus, so the spatial instance never streams in. AddReplicationFocus at the spawn, or dismiss loading after the character and nearby area are ready.
  - Recommended defaults: StreamingMinRadius 64, StreamingTargetRadius 1024, StreamingIntegrityMode PauseOutsideLoadedArea, StreamOutBehavior Opportunistic to reduce OOM risk. Target must stay larger than minimum or there is no buffer and network pauses increase.
  - Test with StreamingTargetRadius at its minimum of 64, and test edges and transitions, not only spawn.
- **Trade-off:** Atomic and Persistent models simplify client scripts but send more instances together and hold memory. Opportunistic stream-out saves memory but makes stale client references more common.
- **Sources:** [1](https://create.roblox.com/docs/workspac%65/streaming) [2](https://create.roblox.com/docs/workspac%65/streaming/techniques) [3](https://create.roblox.com/docs/reference/engine/classes/Instance/WaitForChild) [4](https://devforum.roblox.com/t/persistentperplayer-mode-will-always-stream-if-1-child-is-set-to-persistent/2689249)

### Cleanup tied to Destroying never runs when streaming parents an instance to nil (`ch_roblox_streamout_cleanup_leak`)
- **Symptom:** Client memory grows as the player moves through a streamed world, or effects stay bound to parts that streamed out.
- **Fix:** Treat stream-out as Parent becoming nil. Use Streamable, which observes Parent, or clean up from ancestry changes. Keep Destroying links for actual destruction only.
- **Concrete settings & micro-insights:**
  - When an instance streams out it is parented to nil so existing Luau references reconnect if it streams back. ChildRemoved fires on the parent, but the instance is not destroyed the way Destroy() destroys it.
  - Instance.Destroying fires when the instance or an ancestor is destroyed via Destroy(). It is not the stream-out signal.
  - Trove.AttachToInstance connects instance.Destroying and also errors if the instance is not currently a descendant of game, so it cannot be attached while the instance is streamed out.
  - Janitor.LinkToInstance likewise connects Destroying.
  - Streamable watches GetPropertyChangedSignal("Parent") and cleans the shown trove when Parent is nil, which matches stream-out.
  - Local-only property changes are lost if the instance streams out and back in. Client Destroy() on a server-owned object removes it locally, and it can stream in again with the server state.
  - A client-side clone from ReplicatedStorage into Workspace is not in the server replication pipeline and will not receive later server property updates.
- **Trade-off:** Parent-nil cleanup also runs if gameplay temporarily unparents an object, so temporary unparenting needs an explicit exception. Destroying-only cleanup is simpler but misses streaming.
- **Sources:** [1](https://create.roblox.com/docs/workspac%65/streaming) [2](https://github.com/Sleitnick/RbxUtil) [3](https://github.com/howmanysmall/Janitor)

### Roblox mobile out-of-memory crashes and draw-call overload (`ch_roblox_mobile_memory_oom`)
- **Symptom:** The game runs in Studio but low-end phones crash or hitch after joining, especially in cluttered areas.
- **Fix:** Test on a real baseline phone, watch Developer Console memory and Shift+F2 draw stats, enable streaming with opportunistic stream-out, reuse meshes and built-in materials, and keep heavy content out of ReplicatedStorage.
- **Concrete settings & micro-insights:**
  - Roblox's low-end example: if frame rate drops in a cluttered area, inspect Draw (scene) and consider staying below 1,000 draw calls and 1,000,000 triangles on that baseline device. Treat those as an example measurement, not a universal engine cap.
  - Studio's device emulator is useful for aspect ratio and controls, but Studio runs server and client together, so its memory use is significantly higher than a real client.
  - Roblox cannot use all device memory; the OS and other apps reserve some.
  - At the lowest graphics quality, draw distance is still at least 500 studs. Do not script visual changes from SavedQualityLevel; that fights automatic scaling.
  - At 60 FPS the frame budget is 16.67 ms. A 100 ms job every frame caps the game at 10 FPS. Running it once per second causes one 100 ms stutter. Split it into about 5 ms per frame so the result arrives over about 20 frames.
  - Do not store everything in ReplicatedStorage; the client loads that container. Use ServerStorage for server-only content.
  - Built-in materials use far less memory than custom textures. Texture memory depends on pixel count, not file size on disk. The importer does not deduplicate meshes.
  - The Performance dashboard needs at least 100 daily active users before client and server charts appear. Unexpected out-of-memory exits include low-memory warnings and are directionally accurate, not complete.
  - Server OOM snapshots are captured as JSON before shutdown. A crash within minutes of startup suggests an acute initialization spike, such as assets cloned into memory and never destroyed.
- **Trade-off:** Smaller streaming radii and opportunistic stream-out reduce OOM risk but increase pop-in and stale client references. Lower draw distance helps weak devices but hides distant detail.
- **Sources:** [1](https://create.roblox.com/docs/performance-optimization/design) [2](https://create.roblox.com/docs/studio/optimization/memory-usage) [3](https://create.roblox.com/docs/production/analytics/performance) [4](https://create.roblox.com/docs/production/analytics/crashes)

### Audited Resources

| Resource | Repo & Commit Audited | License | Protocol 20 Verdict | Best Fit & Trade-Offs |
| --- | --- | --- | --- | --- |
| **VkQuality** | [`android/vkquality`](https://github.com/android/vkquality) (`2642a0d`, 2026-05-27) | **Apache-2.0** | Clean (Gradle wrapper finding is expected) | Native or Unity Android titles with both renderers; little value for single-API or very simple games. |
| **Godot Mobile Template** | [`AlparslanSemiz/godot-mobile-template`](https://github.com/AlparslanSemiz/godot-mobile-template) (`b50eb91`, 2026-11-16) | **MIT (bundled add-ons MIT)** | Caveated: bundles prebuilt AdMob and billing binaries and a patched AdMob downloader; keep ads off or strip addons/admob | One-tap 2D mobile games that need measured pacing settings; not a fit for heavy 3D titles. |

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_performance`, `qr_playtest_ready` (Triggers B & C).
- **Detailed References:** [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [ROBLOX_LIFECYCLE_OUTLINE.md](../../lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md) · [GENERAL_GAMING_LIFECYCLE.md](../../lifecycle/GENERAL_GAMING_LIFECYCLE.md)
- **Challenge Nodes:** `ch_android_vulkan_fallback`, `ch_mobile_frame_pacing_touch_latency`, `ch_mobile_thermal_budget`, `ch_pipeline_stutter`, `ch_pc_vsync_input_lag`, `ch_unity_gc_spikes_pooling`, `ch_roblox_streaming_waitforchild`, `ch_roblox_streamout_cleanup_leak`, `ch_roblox_mobile_memory_oom` (look up with `scripts/qr.py --id` or `--neighbors`).
