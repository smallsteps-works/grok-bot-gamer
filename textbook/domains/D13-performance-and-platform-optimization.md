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
- **Sources:** [1](https://create.roblox.com/docs/workspace/streaming) [2](https://create.roblox.com/docs/workspace/streaming/techniques) [3](https://create.roblox.com/docs/reference/engine/classes/Instance/WaitForChild) [4](https://create.roblox.com/docs/workspace/streaming/index.md)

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
- **Sources:** [1](https://create.roblox.com/docs/workspace/streaming) [2](https://github.com/Sleitnick/RbxUtil) [3](https://github.com/howmanysmall/Janitor)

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

### Wave 4 challenge nodes (33)

Merged from the Wave 4 parallel research streams (December 28, 2026). Each entry mirrors one shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Metal binary archives miss and pipelines recompile after an OS upgrade or on a different GPU (`ch_metal_binary_archive_gpu_os_match`)
- **Symptom:** First launch is fast on the capture device, then hitches return after an iOS update, a reboot, or on another GPU.
- **Fix:** Harvest archives per GPU and OS build, ship the Metal IR slice so a miss can rebuild, and set failOnBinaryArchiveMiss in tests so silent runtime compiles are visible.
- **Concrete settings & micro-insights:**
  - WWDC20 session 10615: harvested archives are reusable only on devices with the same GPU and the same operating system build; otherwise Metal falls back to runtime compilation.
  - The same talk measured Fortnite, with over 11,000 pipeline state objects: a pre-seeded archive harvested from 1,700 PSOs cut pipeline build time from 1 minute 26 seconds to 3 seconds, over 28 times, on a six-core 3 GHz Mac mini with 32 GB RAM.
  - Archives help the first install and, on iOS, the first launch after a device reboot.
  - Apple docs: a binary archive still contains a Metal IR slice such as air64_v26. Metal may invalidate binaries when the operating system is upgraded, and shaders recompile from that IR.
  - failOnBinaryArchiveMiss makes an expected archive miss fail instead of compiling Metal IR at runtime.
  - Serializing specialized functions in an MTLBinaryArchive on device needs macOS 15.0 or iOS 18.0 or later; earlier OS versions need manual edits to the configuration script. metal-tt builds GPU-specific binaries from that script.
- **Trade-off:** Pre-seeded archives cut first-launch compile time, but they are device- and OS-specific, so a mismatch silently returns to runtime compilation unless misses are forced to fail.
- **Sources:** [1](https://nonstrict.eu/wwdcindex/wwdc2020/10615/) [2](https://developer.apple.com/tutorials/data/documentation/metal/creating-binary-archives-from-device-built-pipeline-state-objects.json) [3](https://developer.apple.com/tutorials/data/documentation/metal/compiling-binary-archives-from-a-custom-configuration-script.json)
- **Linked challenges:** `fails_via` `fm_pipeline_compile_stutter`: A mismatched archive falls back to runtime pipeline compilation.; `pairs_with` `ch_pipeline_stutter`: General first-encounter pipeline hitch guidance.; `pairs_with` `ch_unreal_pso_precaching_coverage`: Unreal PSO precaching is the engine-side counterpart to harvested Metal archives.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.7.

### Unity still hitches on first draw after ShaderVariantCollection.WarmUp on Vulkan, Metal or DX12 (`ch_unity_graphics_state_collection_warmup`)
- **Symptom:** Effects or materials hitch the first time they appear even though shader warm-up ran at load.
- **Fix:** On Vulkan, Metal and DX12, trace PSOs into a GraphicsStateCollection and warm that collection. Recapture after shader or pipeline-state changes. Keep ShaderVariantCollection.WarmUp for DX11 and OpenGL.
- **Concrete settings & micro-insights:**
  - ShaderVariantCollection.WarmUp is fully supported on DX11 and OpenGL. On DX12, Vulkan and Metal the driver may still work if the vertex layout or render target setup differs from the warm-up data, wasting work and GPU memory and still leaving visible stalls.
  - Unity mobile loading guidance: a PSO is the shader variant plus blend, depth/stencil, vertex layout and render target formats. Warming a variant alone does not prevent the hitch.
  - Use GraphicsStateCollection, not ShaderVariantCollection, to warm shaders on those APIs. Collections store runtimePlatform, graphicsDeviceType and qualityLevelName and are not interchangeable.
  - PSO tracing is experimental in the cited docs and records only in development builds, into a .graphicsstate file. Append missing PSOs after shader changes.
  - Unity discussion 1543401, iOS, Unity 6000.0.24f1: GraphicsStateCollection warmup worked, then after several builds the iPhone recompiled at runtime. The reply said to capture again whenever shaders or anything else changed, even slightly.
- **Trade-off:** PSO collections match real draw state, but each platform, API and quality level needs its own capture, and a small shader change invalidates the capture.
- **Sources:** [1](https://docs.unity3d.com/6000.5/Documentation/ScriptReference/ShaderVariantCollection.WarmUp.html) [2](https://docs.unity3d.com/7000.0/Documentation/Manual/mobile-loading-stalls-hitches.html) [3](https://docs.unity3d.com/6000.3/Documentation/Manual/shader-pso-trace.html) [4](https://web.archive.org/web/2026/https://discussions.unity.com/t/graphicsstatecollection-seems-to-not-working-shaders-recompiling-at-runtime-again/1543401)
- **Linked challenges:** `fails_via` `fm_pipeline_compile_stutter`: Variant warm-up can miss the pipeline state used at draw time.; `pairs_with` `ch_pipeline_stutter`: Same first-use hitch, Unity-specific warm-up path.; `pairs_with` `ch_unity_pso_warmup_pacing_thermal`: Warm the right PSOs, then spread creation across frames.; `pairs_with` `ch_unity_pso_warmup_vfx_gap`: Same Unity PSO warm-up gap, written from the VFX side.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.58.

### Creating hundreds of PSOs at once heats the phone or trips a launch watchdog (`ch_unity_pso_warmup_pacing_thermal`)
- **Symptom:** The loading screen freezes, the phone is already hot when play starts, or the OS kills the app during startup.
- **Fix:** Use GraphicsStateCollection.WarmUpProgressively, check SystemInfo.supportsParallelPSOCreation, and calibrate how many PSOs are created per frame on target devices.
- **Concrete settings & micro-insights:**
  - Unity mobile guidance: creating hundreds of PSOs at the same time saturates the CPU and can cause thermal throttling before gameplay starts. Calibrate the number of PSOs created per frame on target devices.
  - WarmUpProgressively warms at most a given count of variant-state permutations per call and returns a JobHandle, so creation can be spread across loading-screen frames.
  - If SystemInfo.supportsParallelPSOCreation is false, Unity falls back to ShaderVariantCollection.WarmUp, and the count then limits shader variants rather than variant-state permutations.
  - A blocked main thread can trigger an Android ANR. Android documents ANR timeouts such as 5 seconds for an input event. iOS terminations for slow launch or unresponsiveness show exception code 0x8badf00d; Apple does not publish exact time limits.
  - Avoid WaitForCompletion outside loading screens.
- **Trade-off:** Finishing warm-up before play removes later hitches, but doing it all at once can throttle the device or get the app killed during launch.
- **Sources:** [1](https://docs.unity3d.com/7000.0/Documentation/Manual/mobile-loading-stalls-hitches.html)
- **Linked challenges:** `trades_off_against` `ch_mobile_thermal_budget`: A burst of PSO creation can spend thermal headroom before gameplay.; `pairs_with` `ch_ios_watchdog_launch_termination`: Long launch work can hit the iOS watchdog.; `pairs_with` `ch_android_vitals_device_crash_anr`: A blocked main thread can become an Android ANR.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.64.

### Godot Vulkan pipeline cache is rejected every launch, so startup recompiles shaders (`ch_godot_vulkan_pipeline_cache_truncated_save`)
- **Symptom:** Startup stays slow on every launch, and logs show an invalid Vulkan pipeline cache header or a startup PSO cache of 0.0 MiB.
- **Fix:** Treat a cache that never survives a restart as a save-timing bug, not a missing cache. Avoid saving while pipelines are still compiling, and confirm the header size matches the written blob. Reproduce on desktop too before blaming the mobile driver.
- **Concrete settings & micro-insights:**
  - Godot issue 125523, reproducible in 4.7.2.stable on Android 17, Vulkan Mobile, Adreno 710: the Vulkan pipeline cache is rejected on every launch, so shaders rebuild every launch. Launch took 23 seconds instead of 14 seconds.
  - Cause stated in the issue: pipeline_cache_serialize() returns a buffer sized from an earlier size query, while the driver writes less, leaving bytes past the header data_size. The size check fails and the cache is discarded.
  - This only happens when a save is made while pipelines are still compiling.
  - The same failure was reproduced on an NVIDIA RTX 3080 on Windows 11, so it is not Android-only.
  - The report links issue 124983 as describing the same problem. The minimum project used 64 material variants.
- **Trade-off:** Persisting the driver cache is the usual startup fix, but a cache saved mid-compile can be discarded forever and look like the cache was never written.
- **Sources:** [1](http://gitmemories.com/godotengine/godot/issues/125523)
- **Linked challenges:** `fails_via` `fm_pipeline_compile_stutter`: A rejected cache forces shader rebuilds at startup.; `pairs_with` `ch_vulkan_pipeline_cache_uuid_driver_update`: Driver UUID mismatch is a different reason a saved cache is ignored.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.78.

### A saved Vulkan pipeline cache crashes or is ignored after a driver update (`ch_vulkan_pipeline_cache_uuid_driver_update`)
- **Symptom:** After a GPU driver update, the next launch crashes while creating the pipeline cache, or shaders recompile even though a cache file exists.
- **Fix:** Validate the cache header, including the UUID, before passing a saved blob to vkCreatePipelineCache, and be ready to discard the blob and rebuild. Do not assume the driver will reject bad data cleanly.
- **Concrete settings & micro-insights:**
  - Arseny Kapoulkine, 17 Jul 2019: pipeline cache data starts with VkPipelineCacheHeaderOne, containing length, version, vendorID, deviceID and a 16-byte UUID.
  - The specification assumes the cache is not compatible across devices, which is why vendorID and deviceID are in the header, and relies on the UUID to identify the pipeline cache format.
  - Some older drivers neglect to verify the UUID. After a driver update, feeding a blob with a stale UUID can make vkCreatePipelineCache crash.
  - vkCreatePipelineCache does not guarantee that it accepts arbitrary data cleanly.
  - Some drivers, including fairly recent ones at the time of the article, may neglect to update the UUID when a driver update breaks pipeline binary compatibility.
- **Trade-off:** Reusing a cache avoids recompilation, but trusting the driver to reject a stale blob can crash instead of falling back.
- **Sources:** [1](https://zeux.io/2019/07/17/serializing-pipeline-cache/)
- **Linked challenges:** `pairs_with` `ch_android_vulkan_fallback`: Driver differences already force per-device graphics API choices.; `fails_via` `fm_pipeline_compile_stutter`: An ignored cache returns to runtime compilation.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.6.

### Godot Forward+ or Mobile hitches when a 3D material or light first appears (`ch_godot_ubershader_pipeline_precompilation`)
- **Symptom:** The first time a mesh, material or light appears, the frame stalls, even if shaders were compiled earlier.
- **Fix:** Use Forward+ or Mobile if ubershaders are required. Precompile ubershaders when surfaces are created, instantiate a hidden copy of dynamically spawned effects, and turn on pipeline-affecting features during loading. Test with the pipeline cache disabled and the driver cache deleted.
- **Concrete settings & micro-insights:**
  - PR 90400 by DarioSamo: the ubershader and pipeline precompilation work affects only Forward+ and Mobile. No changes are expected for Compatibility.
  - Ubershaders read specialization constants from push constants, so a loading-time ubershader can draw while specialized pipelines compile in the background.
  - The old pipeline cache structure was about 160 KB of pointers per material in Forward+.
  - Feature detection cut TPS demo precompilation from 650+ pipelines to about 300, roughly doubling initial load in that demo, still with no pipeline stutters during drawing.
  - To test, disable the pipeline cache and delete the driver cache. On Windows with NVIDIA the driver cache is under %LocalAppData%/NVIDIA/GLCache. A test is not valid without deleting that cache.
  - Pipeline compilation docs: the mesh step cannot compile node material overrides. The surface step compiles when 3D objects first enter the tree, including invisible ones. Draw compilations should not happen when ubershaders are working. Specialization compiles in the background and can reduce FPS if many happen in one frame.
  - Features that change pipelines and should be enabled early include MSAA, reflection probes, separate specular, motion vectors, normal/roughness, lightmaps, VoxelGI, SDFGI and multiview. Mixed viewport MSAA can stutter because one MSAA level is tracked.
- **Trade-off:** Ubershaders remove draw-time hitches on Forward+ and Mobile, but precompilation lengthens load, and Compatibility cannot use this path.
- **Sources:** [1](http://gitmemories.com/godotengine/godot/issues/90400) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/performance/pipeline_compilations.rst)
- **Linked challenges:** `solves` `fm_pipeline_compile_stutter`: Background specialization avoids compiling the pipeline on the draw that first needs it.; `pairs_with` `ch_godot_canvas_2d_pipeline_not_precompiled`: 2D canvas pipelines are outside this precompilation.; `pairs_with` `ch_pipeline_stutter`: General pipeline stutter guidance.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.66.

### Godot shader baker speeds startup but does not remove runtime pipeline compilation (`ch_godot_shader_baker_startup_only`)
- **Symptom:** Startup is slow while shaders are converted, or a project enables the baker expecting first-draw hitches to disappear.
- **Fix:** Use the shader baker to shorten initial startup on D3D12 or Metal. Still precompile pipelines or use ubershaders for draw-time hitches. Delete the user shader_cache before measuring.
- **Concrete settings & micro-insights:**
  - Pipeline compilation docs: since Godot 4.5, baking shaders on export improves initial startup time and generally does not resolve existing stutter from pipeline compilation.
  - The baker stores an intermediate format such as SPIR-V, DXIL or MIL. It is not supported on Compatibility, and the web platform only supports Compatibility. It is also not supported with --headless, because Godot cannot access the GPU.
  - PR 102552: even on a system with 32 threads, a D3D12 project went from over a minute to load to about 2 seconds.
  - The same PR thread: Metal AIR baking took first startup from about 7+ seconds to about 2 to 2.5 seconds. The same app with Vulkan plus MoltenVK and SPIR-V baked started in about 5.1 seconds.
  - To test, delete the user shader_cache. On Windows it is under %AppData%/Godot/app_userdata/<Project Name>/shader_cache.
- **Trade-off:** Baking moves shader conversion to export and shortens startup, but runtime pipeline creation can still hitch.
- **Sources:** [1](http://gitmemories.com/godotengine/godot/issues/102552) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/performance/pipeline_compilations.rst)
- **Linked challenges:** `pairs_with` `ch_godot_ubershader_pipeline_precompilation`: Baking helps startup; ubershaders cover draw-time pipeline compiles.; `trades_off_against` `ch_pipeline_stutter`: Faster startup is not the same as no first-draw hitch.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.68.

### The first visible refraction material stutters, especially on a lower-end phone (`ch_godot_refraction_first_use_pipeline`)
- **Symptom:** A hitch appears the first time a refractive surface enters view, often on a lower-end Android device.
- **Fix:** On fixed versions, pipeline state is set when the material is assigned and screen textures are allocated up front. Before that fix, keep a refraction quad visible to the camera but hidden behind the loading scene so the pipeline is created early.
- **Concrete settings & micro-insights:**
  - Issue 101554: first use of a shader with refraction enabled causes stutter. The reporter used a Galaxy S10e, model SM-G970U1, and noted a high-end CPU can create the resources before the next frame refresh, so the stutter is not noticed.
  - Refraction uses the screen texture and, since 4.4, the depth texture.
  - PR 105175 detects more pipeline settings at load time. The new approach also checks screen textures and allocates them up front to avoid stutter on texture creation. Texture creation is often unnoticeable on desktop but can stutter on mobile.
  - Issue 101554 was closed by PR 105175.
- **Trade-off:** Allocating screen textures and pipeline state at load avoids the first-view hitch, at the cost of creating those resources even if refraction is never shown.
- **Sources:** [1](https://web.archive.org/web/2026/https://github.com/godotengine/godot/issues/101554) [2](https://web.archive.org/web/2026/https://github.com/godotengine/godot/pull/105175)
- **Linked challenges:** `fails_via` `fm_pipeline_compile_stutter`: First visibility compiles the refraction pipeline.; `pairs_with` `ch_godot_ubershader_pipeline_precompilation`: Load-time feature detection is part of precompilation.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.72.

### 2D canvas shaders still hitch on first draw even when 3D ubershaders are enabled (`ch_godot_canvas_2d_pipeline_not_precompiled`)
- **Symptom:** A 2D effect, canvas shader or GPU particle hitches the first time it is drawn, including on web.
- **Fix:** Do not assume 3D ubershader precompilation covers CanvasItem or GPUParticles2D. Show 2D content during loading where that actually compiles the pipeline, and test web separately because web uses Compatibility.
- **Concrete settings & micro-insights:**
  - Pipeline compilation docs: Canvas compilations are counted when drawing a 2D node. The engine does not currently feature precompilation for 2D elements, and stutters show up when the 2D node is drawn.
  - PR 90400 added an ubershader framework for the canvas renderer but left it disabled. About 6 pipelines were precompilable from shader data in one example, versus 24 precompiled and 3 specializations discussed for the disabled path; polygon and mesh vertex formats are not known ahead of time.
  - Proposal 10956: the usual particle workaround is to display the particles for one frame at the start of the scene or game. The reporter could not get that working for web export.
  - Ubershaders rely on Vulkan, Direct3D 12 or Metal, which Compatibility and web do not use.
- **Trade-off:** 3D ubershaders hide pipeline compiles during play, but 2D canvas pipelines can still compile at draw time.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/performance/pipeline_compilations.rst) [2](http://gitmemories.com/godotengine/godot/issues/90400) [3](http://gitmemories.com/godotengine/godot-proposals/issues/10956)
- **Linked challenges:** `fails_via` `fm_pipeline_compile_stutter`: Canvas pipelines compile when the 2D node is first drawn.; `pairs_with` `ch_godot_compatibility_shader_compile_stall`: Web and Compatibility compile on the rendering thread.; `pairs_with` `ch_godot_particle_first_emission_hitch`: First GPU particle emission hitch overlaps 2D canvas pipeline compilation.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.74.

### First CanvasItem shader use is much slower on the Compatibility renderer (`ch_godot_compatibility_shader_compile_stall`)
- **Symptom:** The first time a CanvasItem shader appears, Compatibility pauses much longer than Forward+ or Mobile.
- **Fix:** Prefer Forward+ or Mobile where the platform supports them if first-use shader stalls matter. On Compatibility, expect rendering-thread compiles, warm shaders during loading by drawing them, and retest after engine versions that improved Compatibility compilation.
- **Concrete settings & micro-insights:**
  - Issue 86731: loading CanvasItem shaders for the first time is much slower on Compatibility than on Forward+ or Mobile. It occurred on a 2020 Mac mini M1 and a Google Pixel 4 XL, but not on an iPhone 14 Pro Max, where Compatibility seemed faster.
  - The reporter measured 2 entire seconds to compile the simplest possible shader on an M1 Mac.
  - OpenGL limits shader compilation to the rendering thread, so compiling stalls the renderer. With Vulkan or Metal, shaders compile on multiple threads before draw time.
  - PR 87553 significantly improved Compatibility shader compilation speed, but cached runs still saved the entire cache every time a new specialization was compiled.
  - Moving instancing and ninepatch from default modes to specializations was estimated to cut initial compile time by about 40%.
- **Trade-off:** Compatibility is required for web and some low-end devices, but its OpenGL compile path stalls the rendering thread.
- **Sources:** [1](https://web.archive.org/web/2026/https://github.com/godotengine/godot/issues/86731) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/performance/pipeline_compilations.rst)
- **Linked challenges:** `fails_via` `fm_pipeline_compile_stutter`: Rendering-thread compilation stalls the frame.; `pairs_with` `ch_android_vulkan_fallback`: Choosing GLES versus Vulkan changes whether compilation can leave the rendering thread.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.6.

### A 1% percentile means opposite things for FPS and for frame time (`ch_presentmon_percentile_direction`)
- **Symptom:** A benchmark overlay labels a high '1%' FPS that is actually faster than average, or two tools disagree about which tail is the 1% low.
- **Fix:** Compare slow frames using 1% low FPS or the 99th percentile of frame time. Do not treat a 1st percentile of frame time as the hitch metric. Check the tool version, because PresentMon inverted larger-is-better percentiles before 2.0.
- **Concrete settings & micro-insights:**
  - PresentMon issue 219: before 2.0, the percentile statistic was inverted for metrics where larger was better.
  - From 2.0, the 1st percentile is the value where 1% of samples are less than or equal to that value, regardless of the metric. For FPS that is the slow frames; for frame time that is the fast frames.
  - A comment in the same thread: the 99th percentile of frame times corresponds to the 1st percentile of FPS.
  - CapFrameX: FPS = 1000 / frametime. Percentiles count frames, not time.
- **Trade-off:** A single percentile label is easy to chart, but the slow tail flips depending on whether the series is FPS or frame time.
- **Sources:** [1](http://gitmemories.com/GameTechDev/PresentMon/issues/219) [2](https://www.capframex.com/blog/post/Explanation%20of%20different%20performance%20metrics)
- **Linked challenges:** `pairs_with` `ch_one_percent_low_metric_definitions`: Even among 1% low FPS metrics, tools use different definitions.; `verifies` `ch_mobile_frame_pacing_touch_latency`: A steady average can hide uneven presents; the slow tail is the check.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### 1% low FPS is not one number across benchmark tools (`ch_one_percent_low_metric_definitions`)
- **Symptom:** Two captures look similar on average FPS, but reported 1% lows differ, or a few half-second freezes barely move the 1% low.
- **Fix:** Report which definition was used: 1st percentile, average of the slowest 1%, or time integral. For 0.1% lows, record more than 1000 frames so at least 2 or 3 frames are in the tail. Look at the frame-time graph for outliers the percentile drops.
- **Concrete settings & micro-insights:**
  - CapFrameX: percentiles are about frames, not time. In a 20 second recording with a P1 of 45 fps, four outliers of 500 ms each mean at least 10% of the time was below 45 fps.
  - P0.1 needs more than 1000 frames so that at least 2 or 3 frames are dropped.
  - The average of the lowest 1% of values is not the same as the 1st percentile. CapFrameX 1.7.0 names them x% low average and x% low integral.
  - MSI Afterburner reports x% low figures in FPS, so the low refers to slow frames.
  - Some in-game benchmarks label the 5th percentile as minimum FPS.
  - CapFrameX source sorts frametimes descending and, for the integral low, sums until the sum reaches total time times x%, then returns that frametime.
- **Trade-off:** Percentile lows are stable for hardware comparison, but they can hide rare long freezes that players feel.
- **Sources:** [1](https://www.capframex.com/blog/post/Explanation%20of%20different%20performance%20metrics) [2](https://raw.githubusercontent.com/CXWorld/CapFrameX/master/source/CapFrameX.Statistics.NetStandard/FrametimeStatisticProvider.cs)
- **Linked challenges:** `pairs_with` `ch_android_p90_p99_frame_stability`: Android reports the slow tail as P90 and P99 FPS.; `pairs_with` `ch_roblox_average_fps_hides_hitch`: Average FPS can stay high while one frame is hundreds of milliseconds.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.66.

### Average 60 FPS hides shader or streaming freezes on Android (`ch_android_p90_p99_frame_stability`)
- **Symptom:** The average FPS looks fine, but the game hitches, or a slow session is only visible in the present-interval histogram.
- **Fix:** Measure present-to-present intervals, not only average FPS. Compare average, P90 and P99. Use Android Performance Analyzer SQL on SurfaceFlinger intervals, or adb shell dumpsys SurfaceFlinger --timestats.
- **Concrete settings & micro-insights:**
  - Android frame rate docs: a smooth average 60 FPS can still have intermittent hitches. P90 is the consistent baseline, the slowest 10%. P99 is the stutter indicator, the slowest 1%.
  - Optimal example: average 60 FPS (16.6 ms), P90 58 FPS (17.2 ms), P99 52 FPS (19.2 ms).
  - Load bottleneck example: average 45, P90 40, P99 38. Sluggish, but not stuttery.
  - Unstable example: average 60 FPS (16.6 ms), P90 45 FPS (22.2 ms), P99 15 FPS (66.6 ms), described as shader compilation or asset streaming stutters.
  - A session is slow if over 25% of frames drop below a threshold, for example 20 FPS.
- **Trade-off:** Average FPS is easy to quote, but P99 is what shows rare long frames.
- **Sources:** [1](https://developer.android.com/games/optimize/framerate)
- **Linked challenges:** `pairs_with` `ch_mobile_frame_pacing_touch_latency`: The same present histogram is used to judge pacing.; `fails_via` `fm_pipeline_compile_stutter`: The unstable 60 FPS example is attributed to shader compilation or streaming.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.55.

### Roblox average FPS stays at 60 even when one frame takes 410 ms (`ch_roblox_average_fps_hides_hitch`)
- **Symptom:** The FPS counter says 60, but the player sees a jarring hitch.
- **Fix:** Inspect frame-time bars, not the average. Find the worst frame and read its scopes. On desktop, an FPS cap can hide the difference between a 4 ms frame and a 16 ms frame.
- **Concrete settings & micro-insights:**
  - Roblox MicroProfiler docs: at 60 FPS the total budget for each frame is 16.67 milliseconds.
  - If 59 frames arrive in 10 milliseconds and one frame in 410 milliseconds, players perceive a huge stutter even though the game is running at 60 FPS.
  - Scripting guidance: prefer event-driven code over per-frame work, because small per-frame calculations can use a significant part of the 16.67 ms budget.
- **Trade-off:** Average FPS is a useful health check, but it averages away the single frame that players notice.
- **Sources:** [1](https://create.roblox.com/docs/en-us/performance-optimization/microprofiler)
- **Linked challenges:** `pairs_with` `ch_one_percent_low_metric_definitions`: Slow-tail metrics exist because averages hide hitches.; `pairs_with` `ch_roblox_microprofiler_mobile_capture`: The mobile web UI is how those bars are captured on a phone.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.45.

### Thousands of 2D enemies cost far more as one node setup per enemy than as packed arrays (`ch_godot_2d_horde_packed_arrays`)
- **Symptom:** A survivors-style horde drops frame rate as enemy count grows, and the profiler shows per-node overhead.
- **Fix:** Store enemy state in packed arrays, use a spatial grid for neighbor queries, and draw with MultiMesh. Split MultiMesh batches by area because culling is all-or-none, and use visible_instance_count when not every instance should draw.
- **Concrete settings & micro-insights:**
  - Godot forum thread 146378, Spare Parts Studio, Godot 4.3, whole-frame CPU excluding drawing, 2.1 GHz server CPU: 1,000 enemies 3.2 ms with arrays and grid versus 6.9 ms with one node setup per enemy; 2,000 enemies 6.5 ms versus 25.3 ms; 4,000 enemies 12.5 ms versus 91.3 ms.
  - The same post says thousands of animated, flashing sprites are still one draw call per enemy type when drawn with MultiMeshInstance2D, using custom data for animation frame, tint and hit flash.
  - MultiMesh docs: there is no screen or frustum culling for individual instances, so the whole MultiMesh is drawn or not drawn. Split by area.
  - visible_instance_count controls how many allocated instances are visible.
  - For thousands of instances that need constant processing, the docs recommend servers directly. MultiMesh is aimed at hundreds of thousands or millions of instances.
- **Trade-off:** Packed arrays and MultiMesh scale to thousands of enemies, but they give up per-node convenience and per-instance culling.
- **Sources:** [1](https://forum.godotengine.org/t/thousands-of-2d-enemies-in-plain-gdscript-flat-arrays-a-counting-sort-grid-and-multimesh/146378.json) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/performance/using_multimesh.rst)
- **Linked challenges:** `pairs_with` `ch_crowd_avoidance_sampling_defaults`: Neighbor queries are the other half of crowd cost.; `pairs_with` `fm_draw_call_explosion`: One draw per enemy type avoids a draw per enemy.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.7.

### Unity Animator LOD toggles barely reduce crowd animation cost, and Optimize Game Objects can make skinning worse (`ch_unity_low_level_animation_crowd`)
- **Symptom:** Thousands of animated characters are CPU heavy, and turning Animator off on alternate frames or masking bones does not recover the expected time.
- **Fix:** For Generic rigs and simple clip playback, consider the Low Level Animation API with Burst jobs if the project can give up Animator tooling. Cull offscreen animation with CullCompletely. Do not assume Optimize Game Objects speeds large crowds, and measure frame time, not only the animation section.
- **Concrete settings & micro-insights:**
  - Qiita, UnagiHuman, 21 Dec 2026, Unity 7000.0.0b2, i7-13620H, RTX 4070 Laptop, D3D12, Generic 55-bone rigs: at 8,000 characters with drawing, frame time went from 33.9 ms with Animator to 20.2 ms with parallel Low Level Animation.
  - At 1,000 characters or fewer, the frame-time difference was about 0.5 ms because drawing dominated.
  - Without drawing, 8,000 characters were 21.9 ms Animator versus 6.5 ms Low Level parallel.
  - The Low Level Animation API in 7000.0.0b2 supports Generic rigs only, not Humanoid.
  - About 100 characters, Low Level was roughly even with Animator, and slower if not parallelized.
  - Update-frequency LOD made Animator only 3 to 9% lighter. Bone-reduction via AvatarMask made Animator 1 to 18% slower. Low Level update-frequency LOD was 0.38 to 0.45 times the animation-section time.
  - With drawing, Low Level animation time at 8,000 fell from 7.6 ms to 3.3 ms with LOD, but frame time fell only from 20.7 ms to 19.0 ms.
  - CullCompletely: frame time at 8,000 went from 26.6 ms to 13.3 ms for Animator, and Low Level culling from 12.4 ms to 8.2 ms.
  - Optimize Game Objects did not speed Animator in this beta. In a Development build, rendered frame time went from 11.4 ms to 96.7 ms, with MeshSkinning.UpdateImmediate called once per character.
- **Trade-off:** Low Level Animation can cut crowd animation cost, but it is beta, Generic-only, and drawing or skinning can remain the frame-time limit.
- **Sources:** [1](https://qiita.com/UnagiHuman/items/8e067f8cd350b1cf870e) [2](https://docs.unity3d.com/6000.4/Documentation/ScriptReference/AnimatorCullingMode.html)
- **Linked challenges:** `pairs_with` `ch_skeletal_lod_animation_budget`: Bone LOD and offscreen throttling are the usual animation budget tools.; `trades_off_against` `ch_unity_gc_spikes_pooling`: Crowd updates also allocate if characters are spawned and destroyed instead of pooled.
- **Evidence prior:** early experimental, validity 0.52, novelty 0.8.

### Unreal crowd animation cost splits between game-thread skeletal ticks and worker-thread graph evaluation (`ch_unreal_animation_budget_crowd`)
- **Symptom:** A crowd of skeletal meshes overloads the game thread, or animation updates hitch when many meshes spawn.
- **Fix:** Use the Animation Budget Allocator or update-rate optimizations for distant crowds, reduce bones on distant LODs, avoid Root Motion From Everything if it pulls animation onto the game thread, and avoid merging skeletal meshes on the game thread during play.
- **Concrete settings & micro-insights:**
  - Epic community animation performance tips: Animation Budget Allocator manages update rates against a budget and can disable tick while interpolating skipped updates. It is described as used in Fortnite, and is usually recommended over URO.
  - URO can update every 4 frames, with interpolation. URO does not support skipping or disabling tick.
  - A LOD example keeps 25% of the polygons and removes cosmetic, facial, finger and scarf bones.
  - Root Motion From Everything, with a Character Movement Component, forces the animation update onto the game thread.
  - Fortnite hides the mesh on the first frame when the initial animation update would otherwise run on the game thread because of Tick Animation On Skeletal Mesh Init.
  - Fortnite uses Only Tick Montages When Not Rendered. Skeletal mesh merge runs on the game thread and can hitch.
- **Trade-off:** Skipping animation updates saves CPU, but interpolation and hidden first frames trade pose fidelity and a visible pop for budget.
- **Sources:** [1](https://dev.epicgames.com/community/learning/knowledge-base/xBZp/unreal-engine-performance-tips-tricks-animation)
- **Linked challenges:** `pairs_with` `ch_skeletal_lod_animation_budget`: Bone removal on distant LODs is shared advice.; `pairs_with` `ch_unity_low_level_animation_crowd`: Both engines hit a point where animation LOD does not help if drawing dominates.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.58.

### Default server Humanoid NPCs lag early, while a split server hitbox and client visual can reach hundreds (`ch_roblox_npc_client_render_split`)
- **Symptom:** NPC crowds lag the server, flood client bandwidth, or drop client FPS even after networking is reduced.
- **Fix:** Keep authoritative physics on a minimal server rig that does not replicate, send packed position and orientation at a lower rate, and interpolate on the client. Budget client animation and rendering separately, because that became the limit.
- **Concrete settings & micro-insights:**
  - me7474, 29 Apr 2026: default humanoids on the server caused significant server lag at 30 NPCs. The split design ran 500 NPCs at about 46 kb/s received on the client, or 1,000 NPCs at about 112 kb/s.
  - Anything not high end struggled far before 500 because the NPCs were moving and animated.
  - Server rigs parented under the server camera do not replicate.
  - Updates were sent every tenth of a second. The client lerps to the target over 100 ms, so NPCs are a baseline 100 ms behind the server.
  - Positions were stored at 0.1 stud accuracy by multiplying by 10. Orientation used 8 bits and stayed within 0.7 degrees.
  - Each NPC state used two 32-bit chunks, 8 bytes.
  - Evidence status: consider_but_test, low confidence, because no official source confirms this report. Test: Measure server frame time with 30 default Humanoid NPCs, then run the split server hitbox and client visual design at 500 and 1,000 NPCs and record client receive bandwidth and client frame rate on a low-end device.
- **Trade-off:** Lower-rate packed replication saves bandwidth and server cost, but adds interpolation delay and moves the bottleneck to client animation.
- **Sources:** [1](https://web.archive.org/web/2025/https://devforum.roblox.com/t/simulating-thousands-of-moving-npcs-with-humanoidsphysics-performantly/4603494) [2](https://create.roblox.com/docs/performance-optimization/improve)
- **Linked challenges:** `pairs_with` `ch_roblox_skinned_mesh_lod_fastcluster`: Client-side skinned LOD swaps can themselves hitch.; `pairs_with` `ch_roblox_mobile_memory_oom`: Client device limits show up as memory and draw cost, not only bandwidth.
- **Evidence prior:** single practitioner report, validity 0.56, novelty 0.74. Evidence status: consider_but_test (low confidence); the DevForum provenance link is kept as a reference.

### Custom skinned-mesh LOD that repositions meshes spikes UpdateInvalidatedFastClusters (`ch_roblox_skinned_mesh_lod_fastcluster`)
- **Symptom:** NPC crowds hitch when a custom LOD swaps skinned meshes, while leaving them in place is fine.
- **Fix:** Do not implement skinned LOD by teleporting meshes. Prefer a Humanoid grouping only for meshes that are expected to move, and account for the memory overhead. Watch MicroProfiler for updateInvalidatedFastClusters over 4 ms.
- **Concrete settings & micro-insights:**
  - DevForum thread 4557992, April 2026: repositioning skinned meshes far away and back for a custom LOD, even one swap per frame, caused severe lag in UpdateInvalidatedFastClusters. No swapping, or normal meshes, was fine.
  - A reply said the behavior is documented, and the workaround is to add a Humanoid into the model containing the skinned mesh. Skinned MeshParts in a model without a Humanoid are grouped spatially.
  - The Humanoid workaround is for meshes expected to move, and it has memory overhead.
  - Improve-performance docs: lengthy updateInvalidatedFastClusters tags, over 4 ms, often signal that avatar instantiation or modification is triggering excessive invalidations.
- **Trade-off:** A Humanoid can group skinned meshes into one cluster, but it adds memory and is not free for static crowds.
- **Sources:** [1](https://create.roblox.com/docs/en-us/performance-optimization/improve)
- **Linked challenges:** `pairs_with` `ch_skeletal_lod_animation_budget`: LOD should reduce bones or update rate without rebuilding clusters every swap.; `pairs_with` `ch_roblox_slim_distant_composites`: SLIM is a distant representation, but NPCs are not yet supported.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.76.

### MicroProfiler on a phone is read from a browser on the same network, and network detail is limited (`ch_roblox_microprofiler_mobile_capture`)
- **Symptom:** A mobile hitch cannot be inspected because the desktop MicroProfiler shortcut is unavailable, or network scopes are missing from the phone capture.
- **Fix:** Capture on the device through the mobile web UI, increase the frame window if the spike is older, label script work with debug.profilebegin and debug.profileend, and use a desktop or Studio dump when network receive detail is required.
- **Concrete settings & micro-insights:**
  - MicroProfiler docs: the mobile screenshot shows IP 172.18.56.105 and port 1338, so the browser address is 172.18.56.105:1338. If one address fails, try the next.
  - By default the MicroProfiler web UI shows the 30 most recent frames.
  - Custom labels come from debug.profilebegin and debug.profileend.
  - ProcessPackets is processing for incoming network packets, such as event invocations and property changes.
  - Perform/Present/waitUntilCompleted waits for the GPU to finish the previous frame. If it is generally long, the amount rendered may be GPU limited.
- **Trade-off:** The phone UI makes device captures possible, but it shows a short frame window and less network detail than a desktop dump.
- **Sources:** [1](https://create.roblox.com/docs/en-us/performance-optimization/microprofiler)
- **Linked challenges:** `pairs_with` `ch_roblox_microprofiler_gpu_wait_attribution`: A long GPU wait still needs the surrounding scopes before blaming the GPU.; `pairs_with` `ch_roblox_processpackets_reset_spike`: Incoming packet work shows up as ProcessPackets.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.5.

### A long GPU wait on mobile does not by itself prove the GPU is the bottleneck (`ch_roblox_microprofiler_gpu_wait_attribution`)
- **Symptom:** Mobile FPS is low and the MicroProfiler shows a large GPU wait bar, but the cause may be script time or something else.
- **Fix:** Read the scopes around the wait before changing rendering. Attach a MicroProfiler dump. Compare draw counts, shadows and script scopes on the same device.
- **Concrete settings & micro-insights:**
  - Docs: if Perform/Present/waitUntilCompleted is generally happening a lot, the amount of things rendered might be limited by the GPU.
  - Thread 4312677, 29 Jan 2026: mobile lobby players ranged from 25 to 35 FPS. GPU wait ranged from 10 ms to 14 ms, only on mobile. PC showed 0 GPU wait. Draw counts were 400 to 900, shadows disabled, StreamingEnabled on.
  - Staff reply, 2 Feb 2026: the screenshot spent a lot of time under a Script_ scope, which usually points to long-running experience scripts rather than an engine issue. Attaching a dump helps.
- **Trade-off:** GPU wait is a useful hint, but a wide bar can sit next to script work that is the actual stall.
- **Sources:** [1](https://create.roblox.com/docs/en-us/performance-optimization/microprofiler) [2](https://web.archive.org/web/2026/https://devforum.roblox.com/t/gpu-wait-time-horribly-long-on-mobile-devices-microprofiler/4312677)
- **Linked challenges:** `pairs_with` `ch_roblox_mobile_scene_draw_budget`: Draw counts are one input, not the whole diagnosis.; `pairs_with` `ch_particle_alpha_overdraw`: Fill rate can raise GPU time without a high draw-call count.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.62.
- **Evidence status:** consider_but_test (low confidence) for the detail drawn only from the DevForum report; the provenance link is kept as a reference. Test: On a low-end phone, capture a MicroProfiler dump during the slowdown and check whether the scopes beside the GPU wait are script scopes before changing rendering.

### Player reset can spike ProcessPackets and CoreScripts for several frames (`ch_roblox_processpackets_reset_spike`)
- **Symptom:** Respawn or reset causes a short hitch, and MicroProfiler highlights ProcessPackets and CoreScripts.
- **Fix:** Confirm the spike scopes on a low-end device. Do not treat a physics-step change as a confirmed fix. Reduce replicated work on respawn where the game controls it, and retest after engine updates because staff later said the scripts were under investigation.
- **Concrete settings & micro-insights:**
  - Thread 2938509: spikes on reset involved ProcessPackets and CoreScripts including FaceChatSelfieView, BackpackScript, PlayerBillboards and ToggleMic.
  - The spikes usually subsided after a few frames, and were believed to be significantly worse on low-end devices.
  - One reply suggested setting physics step mode to fixed. A later reply said their physics stepping mode was already fixed.
  - A January 2025 staff reply said investigations were underway for the scripts causing the performance issues.
- **Trade-off:** The hitch is visible in MicroProfiler, but the thread did not establish a reliable game-side fix.
- **Sources:** [1](https://web.archive.org/web/2025/https://devforum.roblox.com/t/replicator-processpackets-and-several-corescripts-taking-large-amounts-of-time-upon-players-resetting/2938509) [2](https://create.roblox.com/docs/en-us/performance-optimization/microprofiler)
- **Linked challenges:** `pairs_with` `ch_roblox_average_fps_hides_hitch`: A few bad frames can leave average FPS looking acceptable.; `pairs_with` `ch_roblox_streaming_waitforchild`: Respawn and replication timing also affect client scripts.
- **Evidence prior:** single practitioner report, validity 0.6, novelty 0.64.
- **Evidence status:** consider_but_test (low confidence) for the detail drawn only from the DevForum report; the provenance link is kept as a reference. Test: Reset a player on a low-end device several times and check whether ProcessPackets and CoreScripts spike for several frames, then retest after an engine update.

### SRP Batcher compatibility depends on constant-buffer layout, not on materials being identical (`ch_unity_srp_batcher_shader_layout`)
- **Symptom:** Many materials cause high CPU render time, or the Frame Debugger shows many small SRP batches.
- **Fix:** Keep shaders SRP Batcher compatible and reduce shader variants rather than merging materials. In the Frame Debugger, inspect RenderLoopNewBatcher and the reason a new batch started, such as different shaders.
- **Concrete settings & micro-insights:**
  - Unity SRP Batcher docs: it reduces the CPU time required to prepare and dispatch draw calls for materials that use the same shader variant. It is not available in the Built-in Render Pipeline.
  - Shader compatibility: built-in engine properties such as unity_ObjectToWorld or unity_SHAr must be in a constant buffer named UnityPerDraw. Material properties must be in UnityPerMaterial.
  - Frame Debugger path: Render Camera, Render Opaques, RenderLoopNewBatcher. An example break reason is: Nodes have different shaders.
  - If several SRP batches have a low number of draw calls, the project often uses too many shader variants.
- **Trade-off:** Many materials are fine if they share a variant, but each extra shader variant can start a new SRP batch.
- **Sources:** [1](https://docs.unity3d.com/6000.3/Documentation/Manual/SRPBatcher.html) [2](https://docs.unity3d.com/6000.3/Documentation/Manual/SRPBatcher-Materials.html) [3](https://docs.unity3d.com/6000.3/Documentation/Manual/SRPBatcher-Profile.html)
- **Linked challenges:** `solves` `fm_draw_call_explosion`: Shared shader variants keep CPU setup cheap even with many materials.; `pairs_with` `ch_unity_materialpropertyblock_srp_batcher`: A property block removes a renderer from the SRP Batcher.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.5.

### MaterialPropertyBlock ejects a renderer from the SRP Batcher, and Clear does not put it back (`ch_unity_materialpropertyblock_srp_batcher`)
- **Symptom:** Per-object colors or hit flashes suddenly split batches, and clearing the property block does not restore batching.
- **Fix:** Avoid MaterialPropertyBlock on SRP Batcher objects. To restore batching, call SetPropertyBlock(null). For per-object data on Unity 6.3+, use SetShaderUserValue and read unity_RendererUserValue. If GPU instancing is required, the renderer must leave the SRP Batcher.
- **Concrete settings & micro-insights:**
  - Unity docs: add a MaterialPropertyBlock to a renderer to make it incompatible with the SRP Batcher, for example to use GPU instancing.
  - ToanLB, practitioner write-up: Frame Debugger reports that a MaterialPropertyBlock is used. block.Clear() clears entries but does not detach the block. HasPropertyBlock stays true until SetPropertyBlock(null).
  - In URP, the SRP Batcher takes precedence over GPU instancing while the SRP Batcher is active and no property block is present.
  - Unity 6.3+ SetShaderUserValue / unity_RendererUserValue can carry per-object data without breaking the SRP Batcher.
- **Trade-off:** Property blocks avoid material copies, but they remove the renderer from the SRP Batcher until the block is detached.
- **Sources:** [1](https://docs.unity3d.com/6000.3/Documentation/Manual/SRPBatcher-Incompatible.html) [2](https://toanlb.dev/en/posts/materialpropertyblock-breaks-srp-batcher-why-and-alternatives/)
- **Linked challenges:** `fails_via` `fm_draw_call_explosion`: Ejected renderers lose SRP Batcher grouping.; `pairs_with` `ch_unity_srp_batcher_shader_layout`: Compatibility rules decide whether the batch can form.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.72.

### Dynamic batching is no longer recommended for most Unity projects (`ch_unity_dynamic_batching_limits`)
- **Symptom:** Small moving meshes are expected to batch dynamically, but CPU time rises or the meshes never share a batch.
- **Fix:** Prefer SRP Batcher or GPU instancing over dynamic batching on most devices. If dynamic batching is kept for lower-end devices, stay under 300 vertices and 900 vertex attributes, and avoid mixed signs of scale.
- **Concrete settings & micro-insights:**
  - Unity batching docs: for most uses, dynamic batching is no longer recommended, because the CPU overhead might be greater than the overhead of a draw call.
  - Dynamic batching is not available in HDRP. Meshes must not exceed 900 vertex attributes or 300 vertices. More vertex attributes means fewer meshes can be batched.
  - Unity cannot dynamically batch GameObjects with negative scale together with GameObjects with positive scale.
  - Static batching combines meshes into buffers of up to 64,000 vertices, and Unity can create multiple batches.
  - Transparent batching is limited because Unity sorts meshes back to front.
- **Trade-off:** Dynamic batching can reduce draw calls on weak CPUs, but the batching work itself can cost more than the draws it saves.
- **Sources:** [1](https://docs.unity3d.com/6000.4/Documentation/Manual/DrawCallBatching.html)
- **Linked challenges:** `trades_off_against` `ch_unity_srp_batcher_shader_layout`: SRP Batcher lowers per-draw CPU cost without combining meshes.; `pairs_with` `fm_draw_call_explosion`: Batching choice changes how many draws the CPU submits.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.48.

### Godot 4.4 canvas batching regressed some low-end Android GPUs until instance data moved to vertex buffers (`ch_godot_rd_canvas_batching_mobile_regression`)
- **Symptom:** A 2D game that was fine before 4.4 drops FPS on a low-end Android GPU after the batching change, or Forward+ 2D draw counts explode when zoomed out.
- **Fix:** Use a Godot version that includes the vertex-buffer canvas path, 4.6 or later, when targeting weak mobile GPUs. Compare Compatibility and Mobile on the actual GPU. Do not assume fewer draw calls means a faster GPU path.
- **Concrete settings & micro-insights:**
  - Forum 44547, January 2024: identical sprites were one draw call each on Forward+ and Mobile in 4.2 / 4.3.dev, while Compatibility batched them. 2D batching was not yet implemented in the Vulkan renderers.
  - PR 92797: a tilemap zoomed to about 9% on an M1 MacBook Pro went from more than 573,440 draw calls to 36, and from about 10 FPS to more than 130 FPS.
  - Same PR, 10,000 1x1 sprites, CPU stress, i9-13900K and RTX 4090: Forward+/RD before 935 FPS (1.07 ms), old implementation after 2145 FPS (0.47 ms), new implementation 1632 FPS (0.62 ms), Compatibility reference 1563 FPS (0.64 ms).
  - llvmpipe at 1152x648: 27 FPS (37.04 ms) before, 183 FPS (5.46 ms) after.
  - Issue 104194: 4.4 Android regression after batching, on Android 13 Go, PowerVR Rogue GE8300, Cortex-A53. Closed by PR 112481.
  - PR 112481 summary improvements: Adreno 530 4-5x, Adreno 640 1.5-2x, Mali G715 1-1.25x, Intel Xe 2-3x, RX 6900 XT 1x, Mali G68 MP5 1.1x.
  - clayjohn figures included 2,000 sprites on Adreno 530: 4.3 at 55 FPS, 4.5.1 at 10 FPS, the PR at 43 FPS.
- **Trade-off:** Batching cuts CPU draw submission, but the way instance data is fetched can become a GPU bottleneck on older mobile GPUs.
- **Sources:** [1](https://forum.godotengine.org/t/vulkan-fails-to-batch-2d-sprites-into-a-single-draw-call/44547.json) [2](https://web.archive.org/web/2025/https://github.com/godotengine/godot/pull/92797) [3](https://web.archive.org/web/2025/https://github.com/godotengine/godot/issues/104194) [4](https://web.archive.org/web/2025/https://github.com/godotengine/godot/pull/112481)
- **Linked challenges:** `pairs_with` `ch_godot_draw_mesh_breaks_2d_batch`: Some canvas draw commands still do not batch.; `fails_via` `fm_draw_call_explosion`: Unbatched 2D content multiplies draw calls.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### CanvasItem.draw_mesh does not batch the way draw_rect does (`ch_godot_draw_mesh_breaks_2d_batch`)
- **Symptom:** A custom 2D mesh drawing path has a high draw-call count even though similar rectangles batch.
- **Fix:** Prefer batchable canvas commands such as draw_rect or sprites when many identical 2D shapes are drawn. Check the draw-call monitor before assuming draw_mesh batches.
- **Concrete settings & micro-insights:**
  - Issue 117312: ten draw_rect calls resulted in only 1 draw call.
  - Ten draw_mesh calls resulted in 10 draw calls.
  - The report covered Godot 4.6.1 and 4.7.dev2, and the same behavior on Compatibility and Mobile.
- **Trade-off:** draw_mesh is flexible for custom geometry, but it does not get the rectangle batching path.
- **Sources:** [1](https://web.archive.org/web/2026/https://github.com/godotengine/godot/issues/117312)
- **Linked challenges:** `fails_via` `fm_draw_call_explosion`: Each draw_mesh becomes its own draw.; `pairs_with` `ch_godot_rd_canvas_batching_mobile_regression`: Batching support differs by renderer version and command.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.7.

### Shadowed 2D lights multiply Compatibility rendering passes (`ch_godot_compatibility_shadowed_light_passes`)
- **Symptom:** A 2D scene with several shadowed lights gets slower on mobile or web Compatibility, even if sprite batching is working.
- **Fix:** Keep only a handful of shadowed lights in the camera frustum, and spread them so each object is touched by one or two shadowed lights.
- **Concrete settings & micro-insights:**
  - Internal rendering architecture: all rendering methods feature 2D batching, especially noticeable with lots of text on screen.
  - Performance does not scale well with many shadow-casting lights. Keep a handful of lights with shadows in the camera frustum, spread apart so each object is touched by only 1 or 2 shadowed lights.
  - Forward+ uses Vulkan instancing for identical opaque or alpha-tested objects. Alpha-blended objects are never instanced.
  - lawnjelly's batching notes describe Godot 3 painter's-order batching: a batch breaks on texture, material or primitive type change, and 2D lights multiply passes.
- **Trade-off:** Shadowed 2D lights add visual depth, but each shadowed light can add passes that batching does not remove.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/engine_details/architecture/internal_rendering_architecture.rst) [2](https://raw.githubusercontent.com/lawnjelly/Misc/master/Batching/batching.md)
- **Linked challenges:** `pairs_with` `ch_godot_rd_canvas_batching_mobile_regression`: Batching reduces sprite draws, not shadowed-light passes.; `pairs_with` `ch_mobile_thermal_budget`: Extra light passes cost GPU time and heat on mobile.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.55.

### A huge spritesheet can exhaust memory on a web Compatibility export (`ch_godot_web_huge_spritesheet_memory`)
- **Symptom:** A web game stutters or fails when large animation sheets are loaded.
- **Fix:** Split large sheets into pages around 2048 pixels, or 4096 at most, and consider VRAM compression if quality allows.
- **Concrete settings & micro-insights:**
  - Forum 111334: a single spritesheet was 13,600 x 12,600, with frames around 2,060 x 2,200.
  - Reply: the 13k by 12k texture uncompressed is about 685 MB, and times 9 is about 6 GB.
  - Split to something like 2048x2048 so it is supported on pretty much any device, especially web, or 4096x4096 at maximum.
- **Trade-off:** One large sheet is convenient to author, but uncompressed size and device texture limits make it a memory problem on web.
- **Sources:** [1](https://forum.godotengine.org/t/whats-the-best-way-to-show-a-massive-spritesheet-using-compatibility-on-the-web-without-a-huge-performance-hit/111334.json)
- **Linked challenges:** `pairs_with` `ch_roblox_mobile_memory_oom`: Memory limits crash or hitch before draw-call tuning helps.; `pairs_with` `ch_godot_compatibility_shader_compile_stall`: Web uses the Compatibility renderer.
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.55.

### Roblox mobile scene budgets are measured per baseline device, not one universal draw-call cap (`ch_roblox_mobile_scene_draw_budget`)
- **Symptom:** A place runs in Studio but drops quality or FPS on phones, and the team does not know which draw or triangle number to target.
- **Fix:** Pick a baseline phone, read Draw (scene) rather than UI draws, and set a budget from that device. Treat published numbers as starting targets, not guarantees. Reuse meshes and materials, and cull small distant detail.
- **Concrete settings & micro-insights:**
  - Design for performance docs: an example says to stay below 1,000 draw calls and 1,000,000 triangles for the game to run well on the baseline device. That is an example, not a universal limit.
  - Even at the lowest quality level, draw distance is at least 500 studs.
  - Real world building and scripting optimization, mid-2024: 500,000 triangle budget for triangles in scene, and 500 draw-call budget in scene, aimed at 60 FPS on most (90%+) phones and tablets without quality dropping off Quality 10.
  - The same article notes an average view around 100 scene draw calls and about 150k triangles in the showcased map.
  - Distance culling removed detail objects more than 300 studs from the camera by parenting them to nil.
- **Trade-off:** A lower scene budget leaves more headroom on weak phones, but it constrains art density.
- **Sources:** [1](https://create.roblox.com/docs/en-us/performance-optimization/design) [2](https://web.archive.org/web/2025/https://devforum.roblox.com/t/real-world-building-and-scripting-optimization-for-roblox/3127146)
- **Linked challenges:** `pairs_with` `ch_roblox_mobile_memory_oom`: Mobile failure can be memory as well as draw calls.; `constrains` `fm_draw_call_explosion`: Scene draw calls are the budget that unmerged content exceeds.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.52.
- **Evidence status:** consider_but_test (low confidence) for the detail drawn only from the DevForum report; the provenance link is kept as a reference. Test: Pick a baseline phone, record Draw (scene) at the point where quality or FPS drops, and check whether culling detail objects more than 300 studs away keeps the scene within that budget.

### Roblox mesh instancing breaks when SurfaceAppearance, TextureContent or material differs (`ch_roblox_mesh_instancing_batch_keys`)
- **Symptom:** Repeated props still cost one draw each, even though they look like the same mesh.
- **Fix:** Reuse the same mesh content and the same appearance. Check SurfaceAppearance and TextureContent before blaming triangle count. Avoid imports that duplicate mesh IDs.
- **Concrete settings & micro-insights:**
  - Improve performance docs: multiple meshes with the same MeshContent are handled in a single draw call when SurfaceAppearances are identical if present, otherwise when TextureContents are identical.
  - Materials must be identical when both SurfaceAppearance and TextureID do not exist.
  - Decals, textures and particles do not batch well.
- **Trade-off:** Instancing saves draw calls, but any appearance difference splits the batch.
- **Sources:** [1](https://create.roblox.com/docs/en-us/performance-optimization/improve)
- **Linked challenges:** `solves` `fm_draw_call_explosion`: Shared mesh and appearance collapse repeated draws.; `pairs_with` `ch_roblox_texture_instance_batch_break`: Texture instances and LOD can stop otherwise identical parts from batching.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.5.

### Texture instances on parts can stop batching, and distance LOD can add draws (`ch_roblox_texture_instance_batch_break`)
- **Symptom:** Scene draw calls climb as the camera pulls back, even though the textures and parts are identical.
- **Fix:** Measure Draw (scene) at near and far distances. Prefer MaterialVariants or shared mesh appearances when Texture instances refuse to batch. Treat the LOD batching report as a possible engine bug, not as expected instancing behavior.
- **Concrete settings & micro-insights:**
  - Thread 4271244, January 2026: parts with custom textures, same repeated textures, draw calls from 500 on a small FOV to 1,500 on a big FOV. A wall pack with 8 textures used 2,446 draw calls. MaterialVariants were suggested.
  - Thread 4639422, LOD causes Texture instances to not batch: moving a cube farther added +6 draw calls. Later counts were 36, 42 and 133, with the same texture, size, rotation and properties.
  - That reporter tries to keep scene draws under 500 and said textures made that impossible.
- **Trade-off:** Texture instances are convenient for part surfaces, but they can defeat batching and multiply draws with distance.
- **Sources:** [1](https://create.roblox.com/docs/performance-optimization/improve) 
- **Linked challenges:** `fails_via` `fm_draw_call_explosion`: Unbatched textured parts multiply scene draws.; `pairs_with` `ch_roblox_mobile_scene_draw_budget`: The extra draws consume the mobile scene budget.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.74.

### SLIM replaces distant models with composite meshes, but not NPCs or runtime-generated models (`ch_roblox_slim_distant_composites`)
- **Symptom:** A crowded distant scene is heavy on mobile, and custom LOD swaps are expensive.
- **Fix:** Enable SLIM for edit-time world models where streaming is available. Do not expect SLIM to cover NPCs or models created at runtime. Group nearby models rather than making thousands of individual SLIM objects.
- **Concrete settings & micro-insights:**
  - SLIM docs: composite meshes reduce draw calls, triangle counts and memory usage.
  - Far audience: SLIM enabled about 170,000 triangles and about 4,000 client instances; SLIM disabled about 2,600,000 triangles and about 60,000 client instances.
  - Near audience: SLIM enabled about 100,000 triangles and about 31,000 client instances; SLIM disabled about 670,000 triangles and about 60,000 client instances.
  - NPCs are not yet supported. Models with a Humanoid are directed to SLIM avatars for animated player characters.
  - Models generated at runtime are excluded, because SLIM only generates LODs for models present at edit time.
  - SLIM requires StreamingEnabled.
- **Trade-off:** SLIM cuts distant rendering cost, but it does not solve NPC crowds and only covers models that exist at edit time.
- **Sources:** [1](https://create.roblox.com/docs/workspace/streaming/slim)
- **Linked challenges:** `pairs_with` `ch_roblox_skinned_mesh_lod_fastcluster`: Custom skinned LOD swaps can hitch, and SLIM does not yet cover NPCs.; `solves` `fm_draw_call_explosion`: Composite distant meshes reduce draw calls and triangles.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.68.

### Wave 4 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- PSO warm-up must match blend, depth/stencil, vertex layout and render target formats. ShaderVariantCollection.WarmUp is fully supported on DX11 and OpenGL, not reliably on DX12, Vulkan or Metal.
- Metal binary archives are valid only for the same GPU and OS build. Fortnite pipeline build time fell from 1 minute 26 seconds to 3 seconds with an archive harvested from 1,700 of over 11,000 PSOs.
- Godot ubershaders cover Forward+ and Mobile, not Compatibility. Shader baking speeds startup and does not remove runtime pipeline compilation. 2D canvas pipelines are not precompiled.
- PresentMon 2.0 1st percentile is the slow tail for FPS and the fast tail for frame time. 1% low FPS may be a percentile, an average of the slowest 1%, or a time integral.
- Android P99 is the stutter indicator. Average 60 FPS with P99 at 15 FPS is about 66.6 ms freezes.
- Godot 4.3 crowd CPU, drawing excluded: 4,000 enemies cost 12.5 ms with packed arrays and a grid, versus 91.3 ms with one node setup per enemy.
- MaterialPropertyBlock.Clear does not restore SRP Batcher compatibility; SetPropertyBlock(null) does.
- Godot 4.4 canvas batching regressed some low-end Android GPUs; PR 112481 moved canvas instance data to vertex buffers for 4.6.
- Roblox staff guidance for broad mobile 60 FPS is about 500 scene draw calls and 500,000 scene triangles; docs also show an example baseline of 1,000 draw calls and 1,000,000 triangles.

### Wave 6 challenge nodes (37)

Merged from the Wave 6 parallel research streams (December 29, 2026). Each entry mirrors one shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A game runs on Steam Deck but gets only a Playable badge because its default settings miss 30 FPS at 800p (`ch_steam_deck_default_config_30fps_verified`)
- **Symptom:** The game launches on the Deck, but it stutters or runs below 30 FPS on the settings it starts with, text is hard to read on the small screen, or the store shows Playable instead of Verified.
- **Fix:** Add a default graphics preset for Steam Deck that holds 30 FPS at 1280x800 (or 1280x720), keep the smallest text at least 9 px tall at 1280x800 (Valve recommends 12 px), and do not hide settings based on detected hardware.
- **Concrete settings & micro-insights:**
  - Steamworks compatibility checklist: for Verified, the default configuration must give a playable frame rate, defined as 30 FPS at 800p on Steam Deck and 30 FPS at 1080p on Steam Machine.
  - Deck display tests require a supported resolution; Valve recommends the native 1280x800 (preferred) or 1280x720. Display tests are not run for Steam Machine.
  - Text legibility is judged at 12 inches (30 cm); the smallest character must not fall below 9 px in height at 1280x800, and Valve recommends aiming for 12 px.
  - Most checklist failures give Playable; Unsupported is reserved for games that do not function because of Proton or hardware incompatibility.
  - Steamworks recommendations: providing default graphics options for specific hardware such as Steam Deck is fine, but restricting access to settings based on hardware is discouraged.
  - Self-check: launch the Deck or a Linux Proton test with default settings, record frame times for a representative 10-minute route, and fail if the median frame rate is under 30 FPS or the 1% low frame time exceeds about 50 ms; capture a 1280x800 screenshot and measure the smallest UI text height.
- **Trade-off:** A lower Deck default preset passes the frame-rate bar but looks worse than the PC default; exposing the preset as a choice keeps both.
- **Sources:** [1](https://partner.steamgames.com/doc/steamdeck/compat) [2](https://partner.steamgames.com/doc/steamhardware/recommendations)
- **Linked challenges:** `pairs_with` `ch_steam_deck_proton_compat_test_matrix`: Adds the default-configuration performance and text criteria to the compatibility matrix.; `pairs_with` `ch_steam_deck_40hz_refresh_frame_limit_match`: After passing 30 FPS, a 40 Hz lock can give smoother pacing and longer battery.
- **Evidence prior:** primary code or spec, validity 0.95, novelty 0.55.

### Steam Deck gameplay feels uneven and drains the battery because the frame rate and refresh rate do not match (`ch_steam_deck_40hz_refresh_frame_limit_match`)
- **Symptom:** The game runs at an uneven 42-47 FPS on the Deck, the picture judders, the device gets warm, and the battery runs down quickly.
- **Fix:** Cap the frame rate to the refresh rate, and when the game cannot hold 60, set both refresh rate and cap to 40 (about 25 ms per frame) instead of letting it swing between 40 and 60.
- **Concrete settings & micro-insights:**
  - Steam Deck HQ settings guide: the LCD Deck refresh rate can be set to any value from 40 to 60, and changing it also changes the frame-rate cap.
  - The same guide: the frame limiter steps are 1/4, 1/2, the full refresh rate, or no cap; matching frame rate and refresh rate is smoother than half or quarter rates.
  - Example from the guide: when a game hovers around 42-47 FPS with a 60 cap or no cap, a 40 refresh rate and 40 cap stabilizes it, saves battery and feels smoother.
  - Valve OLED product page: LCD Steam Deck supports up to 60 Hz with a 40 Wh battery rated 2-8 hours of gameplay; Steam Deck OLED supports up to 90 Hz with a 50 Wh battery rated 3-12 hours, both content dependent.
  - Self-check: in a Deck test run, log frame times and flag any window where more than 5% of frames miss the refresh interval; if the game cannot hold 60 FPS but holds 40 FPS, recommend a 40 FPS cap matched to 40 Hz.
- **Trade-off:** A 40 FPS lock lowers peak smoothness versus 60 but removes judder and saves power when 60 is not sustainable.
- **Sources:** [1](https://steamdeckhq.com/tips-and-guides/the-sdhq-performance-settings-encyclopedia/) [2](https://www.steamdeck.com/oled)
- **Linked challenges:** `pairs_with` `ch_pc_vsync_input_lag`: Frame caps and V-Sync interact with presentation latency on PC and handhelds.; `pairs_with` `ch_steam_deck_tdp_limit_gpu_clock_stability`: TDP and GPU clock limits are the other Deck power levers.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.6.

### A light game uses more Steam Deck power than it needs, or stutters because the GPU clock keeps dropping (`ch_steam_deck_tdp_limit_gpu_clock_stability`)
- **Symptom:** A simple 2D or turn-based game makes the Deck hot and loud and empties the battery fast, or the frame rate stutters even though the GPU is not busy.
- **Fix:** Set a per-game TDP limit for light games, and if stutter comes from the GPU clock bouncing while under-used, try a fixed GPU clock; keep these as player-side SteamOS profile options rather than hard-coding them.
- **Concrete settings & micro-insights:**
  - Steam Deck HQ settings guide: the Thermal Power (TDP) Limit ranges from 3 W to 15 W; the author balances around 9 W for builds that push higher quality.
  - The same guide names Hades and Tactics Ogre: Reborn as games that use more power than they need, which a TDP limit can fix, and notes lower power correlates with lower CPU and GPU temperature.
  - Manual GPU Clock Control: the Deck sets clocks automatically, but a fixed clock can help when the GPU is under-utilized; the guide says it is used more for stabilizing CPU/GPU usage and stutter than for battery.
  - Half-Rate Shading applies variable rate shading that halves shading quality to save power; the guide rarely enables it.
  - SteamOS scaling filters upscale 16:10 resolutions below 1280x800, listed as 1152x720, 1024x648 and 960x600; FSR is the guide's preferred upscaler for 3D games.
  - Self-check: during a Deck soak, log APU power and frame times; if average power is well below the TDP limit while frame rate stays capped, the game is a candidate for a lower default preset or a note suggesting a TDP limit.
- **Trade-off:** Lower TDP saves battery and heat but can drop frame rate in heavier scenes; a fixed GPU clock steadies pacing but can waste power.
- **Sources:** [1](https://steamdeckhq.com/tips-and-guides/the-sdhq-performance-settings-encyclopedia/)
- **Linked challenges:** `pairs_with` `ch_steam_deck_40hz_refresh_frame_limit_match`: Frame and refresh caps are usually combined with TDP limits.; `pairs_with` `ch_mobile_thermal_budget`: Same sustained-power trade-off on phones.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.62.

### Choosing a graphics API for a PC game that should also run well on Steam Deck through Proton (`ch_steam_deck_vulkan_graphics_api_choice`)
- **Symptom:** The Deck version of a game runs slower or uses more battery than expected, or a rushed Vulkan backend performs worse than the DirectX path running through Proton.
- **Fix:** If the engine has a mature Vulkan backend, enable it for all users; otherwise ship the well-tested DirectX path and let Proton translate it, and compare both on Deck before choosing.
- **Concrete settings & micro-insights:**
  - Steamworks recommendations: target Vulkan as the primary graphics API for best performance and battery life; for Unity or Unreal, enabling Vulkan for all users gives the highest performance and longevity.
  - The same page: Proton includes a DirectX-to-Vulkan translation layer, and if a game or engine has high-quality DirectX support but no Vulkan support, that translation will likely exceed the performance of a custom Vulkan implementation.
  - Self-check: build both paths where the engine allows, run the same Deck route on each, and keep the path with the lower median frame time and lower average APU power.
- **Trade-off:** A native Vulkan path can be faster, but only if it is as mature as the DirectX path Proton already translates well.
- **Sources:** [1](https://partner.steamgames.com/doc/steamhardware/recommendations)
- **Linked challenges:** `pairs_with` `ch_steam_deck_default_config_30fps_verified`: API choice affects whether the default preset holds 30 FPS.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.5.

### Cutscenes show a color-bar test pattern, a black box, or only audio on Steam Deck and Linux through Proton (`ch_proton_video_test_pattern_missing_codec`)
- **Symptom:** Instead of the intro movie or an in-game screen video, the player sees colored bars or a black rectangle, sometimes with the sound still playing.
- **Fix:** Encode cutscenes with standalone codecs such as VP9 or AV1 (or Ogg Theora in Godot) instead of Media Foundation or WMV, and test the Windows build under Proton with shader pre-caching both on and off.
- **Concrete settings & micro-insights:**
  - Steamworks Proton page: Media Foundation is a known Proton issue; to save bandwidth and disk use, Valve recommends standalone codecs like VP9 or AV1. The Deck recommendations page likewise prefers VP9 or AV1 over vendor-tied codecs such as WMF.
  - Proton issue 1464 (codec meta-tracker): games using .wmv cutscenes do not play them on a standard Proton install; a Proton developer noted quartz.dll matters mostly for older .wmv games and mfplat.dll for newer ones, and codec licensing had to be decided.
  - A Proton developer quoted in issue 1464: a color bars pattern indicates work on certain codecs; Proton 5.13-1 improved some quartz video but brought no improvements for Media Foundation-based games.
  - Proton issue 6554, Atomic Heart on Steam Deck with Proton 7.0-6: in-game videos were blank or missing while audio played; the files were mp4.
  - GamingOnLinux explainer (updated 2026): the test card appears when a Windows game under Proton uses a codec Proton does not support, for technical or legal reasons; Valve re-encodes some videos, delivered through Shader Pre-Caching, which also carries shaders.
  - Self-check: run the Windows export under Proton in a Linux test, capture frames during each cutscene, and fail if a frame matches a color-bar pattern or stays a flat color while the audio track is playing; also grep the Proton log for Media Foundation or winegstreamer missing-decoder lines.
- **Trade-off:** Open codecs avoid Proton video failures and license issues, but need a re-encode step and may be larger or slower to decode on the CPU.
- **Sources:** [1](https://partner.steamgames.com/doc/steamdeck/proton) [2](https://partner.steamgames.com/doc/steamhardware/recommendations) [3](https://gitmemories.com/ValveSoftware/Proton/issues/1464) [4](https://gitmemories.com/ValveSoftware/Proton/issues/6554) [5](https://www.gamingonlinux.com/guides/view/why-some-games-on-linux-steamos-steam-deck-have-broken-videos-and-what-you-can-do/)
- **Linked challenges:** `fails_via` `ch_steam_deck_proton_compat_test_matrix`: Broken media codecs are listed among causes of Unsupported ratings.; `pairs_with` `ch_godot_theora_video_cpu_decode_limits`: Godot core playback uses Ogg Theora, which avoids proprietary codec gaps.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.66.

### A game shows a black screen on launch under a community Proton build because the H.264 decoder is missing (`ch_proton_h264_missing_decoder_black_screen`)
- **Symptom:** The game starts, then the screen stays black and nothing happens.
- **Fix:** Read the Proton log for winegstreamer missing-decoder lines, make sure the compatibility tool runs inside the Steam runtime, and prefer video formats Proton decodes; do not treat a black screen as a rendering bug before checking video decode.
- **Concrete settings & micro-insights:**
  - GE-Proton issue 356, Marsupilami: Hoobadventure with GE-Proton10-25: the game launched to a black screen; the log showed winegstreamer errors: Missing decoder: H.264 (Constrained Baseline Profile), 1920x1080 at 60 FPS, followed by Failed to play stream.
  - The maintainer said codecs required for playback are included in GE-Proton and work when used with the Steam runtime, and suspected the Flatpak install was not using the runtime.
  - Later in the thread, after videos played, one reporter's game stayed on the loading screen and did not start the first area, while it worked on Steam Deck, so fixing decode did not fix every stall.
  - Self-check: on a black-screen launch under Proton, scan the Proton log for "Missing decoder" or "Failed to play stream" before investigating rendering, and confirm the game advances past the intro within a timeout.
- **Trade-off:** Community Proton builds can fix codec gaps but add a variable outside the developer's control; shipping open-codec video avoids the dependency.
- **Sources:** [1](https://gitmemories.com/GloriousEggroll/proton-ge-custom/issues/356)
- **Linked challenges:** `pairs_with` `ch_proton_video_test_pattern_missing_codec`: Same codec gap, different visible symptom.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.6.

### Godot cutscenes stutter on weak CPUs, or a project expects MP4 or WebM playback from core Godot (`ch_godot_theora_video_cpu_decode_limits`)
- **Symptom:** A cutscene drops frames or plays choppily on a low-end phone or browser, or an imported MP4 or WebM video does not play.
- **Fix:** Convert videos to Ogg Theora (.ogv); for desktop keep them at 1080p at most and preferably 30 FPS, and for mobile or web at 720p at most and preferably 30 FPS or lower.
- **Concrete settings & micro-insights:**
  - Godot docs, Playing videos: the only format supported in core is Ogg Theora with optional Vorbis audio; extensions can add formats.
  - H.264 and H.265 cannot be supported in core Godot because both are encumbered by software patents; AV1 is royalty-free but slow to decode on the CPU.
  - WebM was supported in core in Godot 3.x and removed in 4.0 as too buggy and hard to maintain.
  - Decoding is on the CPU because GPUs lack Theora hardware decoding; modern desktop CPUs decode 1440p at 60 FPS or more, but low-end mobile CPUs struggle with high-resolution videos.
  - Recommended encoding: desktop 1080p at most, preferably 30 FPS; mobile or web 720p at most, preferably 30 FPS or lower.
  - Because Theora is an open codec, Godot cutscenes avoid the proprietary-codec failures seen in Proton video playback.
  - Self-check: list video files in the project and fail on any .mp4, .webm or .wmv referenced by a VideoStreamPlayer; check resolution and frame rate against the platform limits above.
- **Trade-off:** Lower resolution and frame rate keep Theora smooth on weak CPUs but reduce video quality.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/animation/playing_videos.rst)
- **Linked challenges:** `pairs_with` `ch_proton_video_test_pattern_missing_codec`: Open codecs also avoid Proton codec gaps.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.55.

### An online game with anti-cheat will not start or cannot connect on Steam Deck and Linux (`ch_proton_anticheat_linux_enable_steps`)
- **Symptom:** On the Deck the online game closes at launch, shows an anti-cheat error, or refuses to join servers, even though single-player works.
- **Fix:** Enable Linux support with the anti-cheat vendor: for the Kamu version of EAC, enable Linux as a client platform, activate a Unix client module, and ship easyanticheat_x64.so next to EasyAntiCheat_x64.dll; for BattlEye, contact Valve or BattlEye for the per-title step; then request a compatibility re-review.
- **Concrete settings & micro-insights:**
  - Steamworks Proton page: Proton supports Easy Anti-Cheat without recompilation, but the developer must manually enable support for the build.
  - Kamu EAC steps: enable Linux as a client platform in SDK Configuration, activate a Unix module in Client Module Releases, rename the SDK's libeasyanticheat.so to easyanticheat_x64.so and add it to the depot next to EasyAntiCheat_x64.dll, then publish a new build; the executable itself does not change.
  - BattlEye: Proton supports BattlEye-enabled games, but each title needs a manual configuration step through a Valve or BattlEye technical contact.
  - Valve recommends user-space anti-cheat, which can typically run in Wine; kernel-space solutions are not currently supported.
  - After enabling support, a title previously blocked by anti-cheat can be resubmitted for a follow-up Deck/Machine review.
  - Self-check: if the project ships EAC or BattlEye, check the depot for the Linux anti-cheat library beside the Windows one and flag a missing file before a Deck release.
- **Trade-off:** Enabling Proton anti-cheat support adds vendor steps and review time, but without it online play fails on Deck.
- **Sources:** [1](https://partner.steamgames.com/doc/steamdeck/proton)
- **Linked challenges:** `pairs_with` `ch_steam_deck_proton_compat_test_matrix`: Anti-cheat middleware is a listed cause of Unsupported ratings.
- **Evidence prior:** primary code or spec, validity 0.95, novelty 0.6.

### A separate launcher fails under Proton or cannot be used with a controller, so the game never starts (`ch_proton_launcher_dotnet_wpf_blocks_start`)
- **Symptom:** Pressing Play opens a small settings window that shows an error or cannot be clicked with the controller, and the game never starts.
- **Fix:** Put launcher options inside the game itself; if a launcher must stay, avoid .NET/WPF in favor of standalone toolkits, make it controller-navigable, and consider SetGameLauncherMode to translate controller input to mouse and keyboard.
- **Concrete settings & micro-insights:**
  - Steamworks Proton page: .NET / WPF launchers are a known Proton issue; Valve recommends standalone technologies like Qt, or skipping separate launchers and integrating them into the game client UI.
  - Steamworks recommendations: launchers often rely on .NET or WPF and become difficult on a small screen with a controller; native UI launchers can use SetGameLauncherMode to translate controller input to keyboard and mouse events.
  - Proton issue 5383, Sega Rally: the launcher showed "The method or operation is not implemented"; the stack trace ran through SegaRallyLauncher.AudioOptionsControl and Microsoft.DirectX.DirectSound.DevicesCollection, and a Wine Mono contributor noted something needed adding in monoDX.
  - Deck compatibility checklist: launchers must meet the same requirements, including full controller navigation; otherwise the game is typically Playable rather than Verified.
  - Self-check: launch the Windows build under Proton with a virtual gamepad only, and fail if the first interactive window is a separate launcher process or if no input reaches a Start option within a timeout.
- **Trade-off:** Removing the launcher simplifies Deck play but moves its settings into the game UI.
- **Sources:** [1](https://partner.steamgames.com/doc/steamdeck/proton) [2](https://partner.steamgames.com/doc/steamhardware/recommendations) [3](https://gitmemories.com/ValveSoftware/Proton/issues/5383) [4](https://partner.steamgames.com/doc/steamdeck/compat)
- **Linked challenges:** `pairs_with` `ch_steam_deck_proton_compat_test_matrix`: Launcher navigation is part of the Deck compatibility checklist.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.58.

### A Unity game freezes after the Unity logo under Proton when a mouse or keyboard exposes several HID devices (`ch_proton_unity_hid_multidevice_freeze`)
- **Symptom:** The Unity logo appears and then the game freezes or closes, but only on some computers or when a certain mouse or keyboard is plugged in.
- **Fix:** Treat a startup freeze that depends on plugged-in USB devices as a HID enumeration problem: reproduce with the device unplugged, collect a PROTON_LOG=+hid log, and try a newer Proton version.
- **Concrete settings & micro-insights:**
  - Proton issue 7284: in Proton 8.0-4, HID devices that report multiple sub-devices crashed Unity games such as Phasmophobia and Lethal Company; the reporter's Roccat Tyon mouse reports itself as mouse, keyboard and joystick.
  - Launching without the mouse connected started the game and exited normally; removing the /dev/input/event node for the mouse's joystick interface also let it start.
  - GamingOnLinux (March 2022): Unity games crashed under Proton 7 when a Logitech wireless receiver was plugged in, even mid-game; a fix later landed in Proton Experimental.
  - Self-check: in a Proton smoke test, run once with no extra USB input devices and once with a composite HID device if available; a freeze only in the second run points to HID enumeration rather than game code.
- **Trade-off:** Asking players to unplug devices is only a diagnostic; fixes belong in Proton or engine updates.
- **Sources:** [1](https://gitmemories.com/ValveSoftware/Proton/issues/7284) [2](https://www.gamingonlinux.com/2022/03/unity-games-crashing-with-proton-on-linux-or-steam-deck-check-your-usb-devices/)
- **Linked challenges:** `pairs_with` `ch_proton_unity_uia_quit_crash_steam_deck`: Another Unity-under-Proton failure tied to Proton version.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.62.

### A Unity 6 game crashes with an error dialog every time the player quits on Steam Deck (`ch_proton_unity_uia_quit_crash_steam_deck`)
- **Symptom:** When the player exits the game on the Deck, an error or crash reporter window pops up, even though progress was saved.
- **Fix:** Check the Proton log for "unimplemented function UIAutomationCore.DLL.UiaDisconnectAllProviders"; update Proton (one reporter found Proton Hotfix avoided it and a later Deck update fixed it), or ship the reported import workaround that redirects the missing function to a no-op until Proton exports it.
- **Concrete settings & micro-insights:**
  - Proton issue 10137: Reality Drift Demo crashed on shutdown on Steam Deck with Proton 11.0-2; Unity attributed it to a missing implementation of UiaDisconnectAllProviders, starting after the Input System package was updated to 1.20.
  - A second report on an unreleased Unity 6000.6.6f1 Mono title: every quit crashed after OnApplicationQuit on Proton 9.0, 10.0 and Experimental 10.0, while Windows quit cleanly; the stack was CleanupModule_Accessibility to UiaDisconnectAllProviders.
  - The reporter said Proton 9.0, 10.0 and Experimental 10.0 ship uiautomationcore.spec with UiaDisconnectAllProviders commented out, and Wine binds a missing import to a stub that raises when called.
  - Shipped workaround: at startup under Proton, if GetProcAddress(uiautomationcore, "UiaDisconnectAllProviders") returns null, point that import at a do-nothing function; the patch turns itself off once Proton exports it.
  - Later comments: Proton Hotfix avoided the crash for one reporter, and another said a Steam Deck update fixed it.
  - Self-check: in a Proton smoke test, quit the game after reaching the menu and fail if the process exits abnormally or the log contains "unimplemented function"; confirm saves were written before quit.
- **Trade-off:** An import patch hides the crash but adds native code to maintain; waiting for a Proton fix is simpler when players can update.
- **Sources:** [1](https://gitmemories.com/ValveSoftware/Proton/issues/10137)
- **Linked challenges:** `pairs_with` `ch_proton_unity_hid_multidevice_freeze`: Unity-under-Proton failures that depend on Proton version.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.7.

### A single-player game will not start on Steam Deck without internet, or loads PC graphics settings on the Deck (`ch_steam_deck_offline_first_run_and_graphics_sync`)
- **Symptom:** On a train or plane the game refuses to start or blocks single-player, or on the Deck it starts with the high desktop settings and runs badly.
- **Fix:** Make all single-player content work offline, including the first run on a new Steam account, and keep graphics settings out of cloud saves so each device stores its own.
- **Concrete settings & micro-insights:**
  - Steamworks recommendations: strongly recommends all single-player content is accessible without an internet connection, including the first run on a new Steam account; especially valuable for Deck customers with sporadic network access.
  - The same page: do not include graphics settings in clouded save data; graphics settings should be set and saved per device.
  - Cloud saves themselves are recommended so players can move between Deck and PC, but configuration such as display resolution should not sync.
  - Self-check: disable networking in a test environment, start the game with a fresh profile, and fail if single-player cannot be reached; then change graphics settings, sync, and confirm another device keeps its own settings.
- **Trade-off:** Offline support and per-device settings add testing work but prevent blocked starts and bad defaults on handhelds.
- **Sources:** [1](https://partner.steamgames.com/doc/steamhardware/recommendations)
- **Linked challenges:** `pairs_with` `ch_steam_deck_suspend_dynamic_cloud_sync`: Suspend can sync cloud saves mid-session.; `pairs_with` `ch_proton_cloud_save_blank_prefix`: Proton first-launch save path problems.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.5.

### Unity memory grows after leaving and reloading scenes, and it is unclear what stayed alive (`ch_unity_memory_profiler_scene_unload_diff`)
- **Symptom:** Each time the player goes back to the menu and starts again, the game uses more memory, and later it stutters or crashes.
- **Fix:** Snapshot an empty scene, play the scene under test, unload it, fully unload assets (UnloadUnusedAssets or load an empty scene twice), snapshot again, and diff; objects under New are leak candidates.
- **Concrete settings & micro-insights:**
  - Memory Profiler docs: leaks typically come from an object not released manually or an object kept alive by an unintentional reference; both managed and native memory can be tracked.
  - Scene-unload workflow: load an empty scene and snapshot, load and play the scene under test, unload it, snapshot again, then Diff and group by Deleted, New and Same; objects under New are potential leaks.
  - To fully unload assets in the last opened scene, call Resources.UnloadUnusedAssets or load into two new scenes, for example load an empty scene twice.
  - For small continuous allocations, take several snapshots during play and compare the later pairs, grouping by Owned Size and sorting descending, looking for groups present in both Same and New.
  - Self-check: automate a loop of load scene, play a scripted route, return to an empty scene twice, and record memory; fail if memory after each cycle trends upward over at least 10 cycles instead of returning to baseline.
- **Trade-off:** Forcing asset unload makes diffs cleaner but adds hitches, so do it only at test transitions or loading screens.
- **Sources:** [1](https://docs.unity3d.com/Packages/com.unity.memoryprofiler%400.2/manual/workflow-memory-leaks.html) [2](https://docs.unity3d.com/Packages/com.unity.memoryprofiler@1.0/manual/find-memory-leaks.html)
- **Linked challenges:** `pairs_with` `ch_soak_test_memory_leaks`: Soak tests reveal leaks that short sessions hide.; `pairs_with` `ch_addressables_bundle_refcount_soak`: Addressables memory is freed only when its bundle unloads.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.5.

### After returning to the menu and starting again, music plays twice, saves happen twice, or events fire multiple times (`ch_unity_dontdestroyonload_duplicate_managers`)
- **Symptom:** The second time the player starts a game from the menu, sounds overlap, scores count twice, or buttons trigger two actions.
- **Fix:** Guard every DontDestroyOnLoad singleton in Awake: if a static Instance already exists and is not this object, destroy the new object and return; otherwise set Instance and call DontDestroyOnLoad. Alternatively create the manager once with RuntimeInitializeOnLoadMethod before the first scene loads.
- **Concrete settings & micro-insights:**
  - Bugnet fix guide: the scene file contains the manager, so reloading it instantiates a fresh one while the old one survives via DontDestroyOnLoad; each reload adds another copy.
  - DontDestroyOnLoad is one-way; there is no API to undo it, and unloading the original scene does not remove the object.
  - Guard pattern: a static Instance property; in Awake, if Instance is set and is not this, Destroy(gameObject) and return, else set Instance and call DontDestroyOnLoad(gameObject).
  - Alternative: spawn the manager from a static method marked [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.BeforeSceneLoad)], so it is never in a scene file; the downside is no Inspector configuration.
  - A persistent manager that holds references to scene objects such as canvases or cameras must clear them on scene unload and re-acquire them on sceneLoaded.
  - Self-check: in an automated test, load the bootstrap scene, return to the menu and reload it three times, then count objects of each DontDestroyOnLoad manager type with FindObjectsByType; fail if any count exceeds 1.
- **Trade-off:** A runtime-created manager cannot be configured in the Inspector; a guarded scene object can.
- **Sources:** [1](https://bugnet.io/blog/fix-unity-scene-reload-leaves-dontdestroyonload-duplicates)
- **Linked challenges:** `pairs_with` `ch_unity_memory_profiler_scene_unload_diff`: Duplicates also show up as growth in snapshot diffs.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.55.

### In the Unity Editor the second Play run behaves differently: counters, static events or subscribers carry over from the last run (`ch_unity_static_state_persists_domain_reload_off`)
- **Symptom:** The first time Play is pressed everything works, but the next time an event fires twice, a score starts from the old value, or a destroyed object still reacts.
- **Fix:** Reset static fields and clear static event subscribers explicitly, either with [OnExitingPlayMode] or [OnEnteringPlayMode] methods, or with [AutoStaticsCleanup] on static fields; also unsubscribe instance handlers in OnDisable for normal scene reloads.
- **Concrete settings & micro-insights:**
  - Unity 6.6 manual: the Editor does not perform domain reload on entering Play mode by default; static variables keep their values and static events keep their registered subscribers between Play mode sessions.
  - Non-serialized fields also keep values assigned during Play mode when returning to Edit mode.
  - Manual reset uses [OnEnteringPlayMode] or [OnExitingPlayMode] on a static method in a partial class; resetting on exit is often most efficient, but scripts that run in Edit mode must reset on entering.
  - [AutoStaticsCleanup] and [NoAutoStaticsCleanup] use code generation to reset or keep static fields on entering Play mode.
  - With domain reload off, scripts marked ExecuteInEditMode or ExecuteAlways get no extra OnDisable or OnEnable calls.
  - Self-check: run an editor test that enters Play mode twice without domain reload and compares static counters and static event invocation counts; fail if the second run differs from the first.
- **Trade-off:** Skipping domain reload speeds iteration but requires explicit static cleanup.
- **Sources:** [1](https://docs.unity.com/en-us/engine/6000.6/manual/programming-environment/code-reload-serialization/code-reload/code-reloading-editor/domain-reloading)
- **Linked challenges:** `pairs_with` `ch_unity_alc_leak_static_roots_gchandles`: Static roots also keep assemblies alive across code reloads.; `same_root_cause` `fm_unity_domain_reload_off_static_event_duplicates`: Same Domain Reload off static carry-over; the D04 node adds SubsystemRegistration resets, editor-only resets, AutoStaticsCleanup limits and the Project Auditor Domain Reload view.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.6.

### Unity reports that code could not be reloaded, or old script state survives a code reload (`ch_unity_alc_leak_static_roots_gchandles`)
- **Symptom:** After editing a script, changes do not take effect cleanly, memory grows across reloads, or the editor warns about leaked assemblies.
- **Fix:** Read PathToRoot in the leak report: for StaticField clear the named field; for Handle free the GCHandle, using -record-managed-allocation-callstacks 1 to find where it was allocated; for Stack cancel background work. Free handles and cancel tasks in an [OnCodeUnloading] method.
- **Concrete settings & micro-insights:**
  - Unity 7.0 beta manual: the first path item whose assembly is one of yours identifies the leaked object, but the reference keeping it alive is at the root end of the chain.
  - Root.Kind StaticField names the retaining field in Root.FieldName; Handle means a GCHandle retains the object, and Root.Flags contains Pinning for pinned handles.
  - A strong or pinning GCHandle keeps its target alive regardless of other references; GCHandleType.Weak does not prevent unloading.
  - Restart the Editor with -record-managed-allocation-callstacks 1 to record GCHandle allocation stacks, or 2 to also record all managed allocations; level 2 slows the Editor and uses more memory.
  - A thread running a method from your assemblies keeps that code alive; a lambda passed to Task.Run captures the enclosing instance when it reads an instance member. Copy tokens into locals so lambdas do not capture the instance.
  - Self-check: after a script recompile in the Editor, check for assembly load context leak reports and fail the check if any report names a project assembly.
- **Trade-off:** Recording allocation call stacks finds the leak source but slows the Editor while enabled.
- **Sources:** [1](https://docs.unity3d.com/7000.0/Documentation/Manual/programming-alc-leak-fixes.html)
- **Linked challenges:** `pairs_with` `ch_unity_static_state_persists_domain_reload_off`: Static state is a common root for both problems.; `pairs_with` `ch_unity_tempjob_leak_detection_gaps`: Native container leaks are detected differently from managed roots.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.68.

### Godot reports stray nodes even though nothing was removed from the scene, and memory creeps up (`ch_godot_orphan_nodes_never_entered_tree`)
- **Symptom:** The game slowly uses more memory over a session, and the debugger shows stray nodes.
- **Fix:** Track orphan counts during play, find nodes that are instantiated but added later or never, add them when created or free them if unused, and update add-ons that leak nodes.
- **Concrete settings & micro-insights:**
  - rp.wtf, hunting orphan nodes in The Rise of the Golden Idol: after the first scenario the orphan counter showed 36; two appeared as soon as the logos showed.
  - The two startup orphans came from the Controller Icons add-on; updating the add-on removed them.
  - The remaining orphans came from a quick travel panel whose buttons were instantiated when the panel loaded but added to the tree only when the panel was toggled, so they stayed orphaned if the panel never opened.
  - A script that collected nodes through child_entered_tree found zero orphans, showing those nodes were never added to the tree after creation.
  - print_orphan_nodes() printed only "Stray Node: (Type: Node)" for the add-on orphans, but names paths for orphans with children such as packed scenes.
  - Godot 4.5 added Node.get_orphan_node_ids(), which returns orphan node ids.
  - Performance.OBJECT_ORPHAN_NODE_COUNT is available only in debug mode and always returns 0 in release exports; MEMORY_STATIC is also not available in release builds.
  - Self-check: run the game from a debug build through a scripted route, sample Performance.get_monitor(Performance.OBJECT_ORPHAN_NODE_COUNT) after each scene, and fail if the count grows across repeated scene visits; print orphan ids with get_orphan_node_ids() on Godot 4.5 or later.
- **Trade-off:** Pre-instantiating UI makes opening a panel faster but leaks nodes if the panel is never opened and the nodes are never added or freed.
- **Sources:** [1](https://rp.wtf/articles/hunting-orphan-nodes-in-godot/) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/classes/class_performance.rst)
- **Linked challenges:** `pairs_with` `ch_godot_orphan_node_leak`: Extends the orphan-node node with never-added nodes and add-on sources.; `pairs_with` `ch_soak_test_memory_leaks`: Orphan growth shows up in soak tests.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.62.

### Godot 4.8 crashes when the editor or game closes, after a leak warning used to be printed (`ch_godot_refcounted_lambda_cycle_leak_exit_crash`)
- **Symptom:** Closing the editor or the game shows a crash, or the log ends with a leak warning about objects still alive.
- **Fix:** Break reference cycles: avoid connecting an object's own signal to a lambda that captures or uses that object, or disconnect and clear stored Callables before exit; on 4.8 pre-release builds, treat exit crashes after leaks as this known regression.
- **Concrete settings & micro-insights:**
  - Godot issue 126165: an editor plugin stored a lambda using the plugin in a RefCounted that leaked because of a reference cycle (its own signal connected to a lambda that uses it); on exit Godot 4.8 RC2 crashed instead of printing the leak warning.
  - Reproducible in 4.8 beta1 through RC2; not reproducible in 4.7.2 stable, where the same project exits 0 with only the leak warning.
  - Windows exit code -1073741819 (0xC0000005); macOS recursive_mutex lock failed and abort 134; Linux heap corruption messages and abort 134.
  - Counts on RC2: Windows 10 crashed 5/5 and Linux 3/3; removing the line that stored the plugin lambda gave exit 0 with "1 ObjectDB instance was leaked at exit".
  - Bisected to PR 120976; labeled confirmed regression.
  - Self-check: run godot --headless --editor --quit twice in CI and fail on a non-zero exit code or on "ObjectDB instance was leaked"; repeat on the target release build of the game.
- **Trade-off:** Lambdas are convenient for signal handlers but can create cycles that leak and, on some versions, crash at exit.
- **Sources:** [1](http://www.gitmemories.com/godotengine/godot/issues/126165)
- **Linked challenges:** `pairs_with` `ch_godot_orphan_nodes_never_entered_tree`: Both surface as leaks at exit or in monitors.; `pairs_with` `ch_godot_crash_backtrace_needs_symbols`: Exit crashes need symbols for useful backtraces.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.7.

### An Unreal coroutine that is waiting on a timer or async work stays in memory after its object is destroyed (`ch_ue5coro_latent_async_awaiter_leak`)
- **Symptom:** Over a long session memory grows, and destroyed objects seem to leave timers or waiting tasks behind.
- **Fix:** Avoid awaiters that may never resume after the owner is destroyed; make sure suspended coroutines have a path to resume or cancel, and test destruction during waits.
- **Concrete settings & micro-insights:**
  - UE5Coro issue 27: a latent coroutine bound to an object that suspends and then has its object destroyed leaks; in the example it awaited PlatformSeconds(100000.0).
  - Suspending marks the promise detached from the game thread; when the object is garbage collected the latent action manager cancels and resumes it, but FLatentPromise::Resume does nothing while detached.
  - The reporter notes cancellations are processed when the coroutine would resume, and the delegate awaiter workaround does not cover the general case.
  - Self-check: in an automation test, start latent coroutines that wait, destroy their owners, force garbage collection, and compare memory or live coroutine counts before and after repeated cycles.
- **Trade-off:** Long waits are simple to write but can outlive their owners unless cancellation is guaranteed.
- **Sources:** [1](https://www.gitmemories.com/landelare/ue5coro/issues/27)
- **Linked challenges:** `pairs_with` `ch_soak_test_memory_leaks`: Coroutine leaks appear as gradual growth in soak tests.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.66.

### A wgpu or web game that rebuilds pipelines while running loses memory quickly (`ch_wgpu_pipeline_layout_leak_runtime_recreation`)
- **Symptom:** The game starts fine but memory climbs fast during play, and on the web the tab slows down or crashes.
- **Fix:** Create render pipelines and pipeline layouts once at load and reuse them; if pipelines must vary, cache them by key instead of recreating them every frame, and check memory over a soak on the wgpu version in use.
- **Concrete settings & micro-insights:**
  - wgpu issue 2546: creating new render pipelines and pipeline layouts at runtime leaked; destroy_pipeline_layout was never called while running, only at exit.
  - The reporter measured about 1 GB of RAM leaked in about 30 seconds, and separately described about 1 MB per second, on wgpu v0.12 on Linux with proprietary NVIDIA drivers.
  - A maintainer pointed to PR 2565 as a likely fix and later closed the issue believing it fixed, without confirmation from the reporter.
  - Self-check: in a soak run, count pipeline creations per minute; fail if pipelines are created repeatedly during steady gameplay, and record memory slope.
- **Trade-off:** Caching pipelines uses memory up front but avoids repeated creation costs and leak risk.
- **Sources:** [1](http://www.gitmemories.com/gfx-rs/wgpu/issues/2546)
- **Linked challenges:** `pairs_with` `ch_soak_test_memory_leaks`: Runtime resource leaks show up in soak tests.; `pairs_with` `ch_windows_handle_leak_soak`: Handle-type leaks also grow without large memory changes.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.6.

### A long session fails in ways memory size does not explain, or Unity native containers leak without a warning (`ch_leak_soak_handle_and_native_container_checks`)
- **Symptom:** After a long play session the game cannot open files, create windows or play sounds, or memory slowly grows even though no managed leak shows up.
- **Fix:** Run a soak that repeats scene transitions and logs managed memory, native memory, Windows handle count and engine leak warnings; investigate any steadily rising counter.
- **Concrete settings & micro-insights:**
  - Wave 5 D14 node on Windows handles: the Executive caps a process at 16,777,216 handles, and a process with more than ten thousand handles open at any time is likely poorly designed or has a handle leak.
  - Wave 5 D14 node on Unity TempJob allocations: TempJob allocations must be deallocated within 4 frames; native collection types warn when that is exceeded, but Unsafe collection types skip safety checks and log no warning.
  - Persistent Unity allocations can remain indefinitely, so safety checks cannot detect that one outlived its intended lifetime.
  - Self-check: during the soak, sample handle count on Windows every minute and fail if it rises steadily; enable native leak detection and fail on leak reports at exit, and do not rely on TempJob warnings when Unsafe collections are used.
- **Trade-off:** Extra counters add overhead to soak runs but catch leaks that memory snapshots miss.
- **Sources:** [1](https://learn.microsoft.com/en-us/archive/blogs/markrussinovich/pushing-the-limits-of-windows-handles) [2](https://docs.unity3d.com/Packages/com.unity.collections@6.4/manual/allocator-overview.html)
- **Linked challenges:** `pairs_with` `ch_windows_handle_leak_soak`: Carries the handle leak thresholds from D14.; `pairs_with` `ch_unity_tempjob_leak_detection_gaps`: Carries the TempJob detection gaps from D14.; `pairs_with` `ch_unity_memory_profiler_scene_unload_diff`: Snapshot diffs complement counter trends.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.45.

### Unity GraphicsStateCollection warm-up runs but does not shorten loading or stop first-use hitches (`ch_unity_gsc_warmup_fallback_cache_miss_trace`)
- **Symptom:** The loading screen runs the warm-up, but the first time an effect or character appears the game still freezes for a moment.
- **Fix:** Check SystemInfo.supportsParallelPSOCreation, warm up with WarmUp(dependency, traceCacheMisses: true), then play through the content and inspect cacheMissCollection for states that were missed; add them and warm again.
- **Concrete settings & micro-insights:**
  - Unity 6000.7 script reference: except for WebGPU, full graphics state collection warmup is only supported when SystemInfo.supportsParallelPSOCreation is true; otherwise behavior falls back to the legacy ShaderVariantCollection.WarmUp.
  - With traceCacheMisses true, cacheMissCollection is created if needed and stores any shader variant state permutation used after warm-up that is not in the collection; it helps when warm-up does not reduce load times as expected.
  - The returned JobHandle controls synchronous or asynchronous creation; handle.Complete() waits for it.
  - On the Web platform, shader compilation is always synchronous and the returned JobHandle is empty.
  - Self-check: in a development build, warm up with cache-miss tracing, run an automated playthrough of every level, and fail if cacheMissCollection contains any graphics states; log the count.
- **Trade-off:** Tracing misses adds development-build overhead but turns silent warm-up gaps into a list that can be fixed.
- **Sources:** [1](https://docs.unity3d.com/6000.7/Documentation/ScriptReference/Rendering.GraphicsStateCollection.WarmUp.html)
- **Linked challenges:** `pairs_with` `ch_unity_graphics_state_collection_warmup`: Adds fallback and cache-miss tracing details to the Unity warm-up node.; `pairs_with` `ch_unity_pso_warmup_pacing_thermal`: Spread warm-up across frames after choosing the right states.; `pairs_with` `ch_unity_pso_warmup_vfx_gap`: Cache-miss tracing finds states that GraphicsStateCollection warm-up did not cover.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.6.

### After reducing build size, some materials look wrong instead of failing loudly (`ch_unity_shader_stripping_substitutes_similar_variant`)
- **Symptom:** Some objects look different in the built game than in the editor, for example missing fog, lighting or effects, with no error message.
- **Fix:** Before stripping, list the variants and keyword combinations materials need; keep required shaders in Always Included Shaders, and do not use shader_feature keywords to switch code branches at runtime.
- **Concrete settings & micro-insights:**
  - Unity 6000.3 shader variant stripping manual: if a variant a Material needs at runtime is stripped, Unity tries to choose a similar shader variant that is available.
  - Recommended safeguards: check which variants and keyword combinations materials need at runtime, and add shaders to Always Included Shaders in Graphics settings.
  - If a shader_feature keyword is used, do not use it to change which code branch executes at runtime.
  - Variants can also be stripped with IPreprocessShaders.OnProcessShader and IPreprocessComputeShaders.OnProcessComputeShader callbacks in Editor scripts.
  - Self-check: build the player, run an automated screenshot pass over representative scenes, and compare against editor captures with a tolerance; flag scenes whose look changed after stripping.
- **Trade-off:** Aggressive stripping shrinks builds and load time but can silently change rendering.
- **Sources:** [1](https://docs.unity3d.com/6000.3/Documentation/Manual/shader-variant-stripping.html)
- **Linked challenges:** `pairs_with` `ch_unity_gsc_warmup_fallback_cache_miss_trace`: Stripping changes which variants exist to warm up.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.58.

### An Unreal game still hitches the first time some objects appear even with PSO precaching enabled (`ch_unreal_pso_precaching_incomplete_combine_bundled`)
- **Symptom:** The first time a decal, effect or object appears, the game freezes briefly, even though precaching is turned on.
- **Fix:** Enable r.PSOPrecaching=1, confirm remaining hitches are PSOs in Unreal Insights, then record the missing PSOs with -logPSO and bundle them; use r.ShaderPipelineCache.ExcludePrecachePSO=1 to record only PSOs precaching cannot handle.
- **Concrete settings & micro-insights:**
  - Tom Looman guide (updated October 2026): since UE 5.1 Unreal ships PSO Precaching and the older Bundled PSOs (ShaderPipelineCache); Epic intended precaching to replace manual gathering.
  - Without PSO handling, one Insights capture showed a PSO taking 54.1 ms to compile while rendering stalled.
  - On-demand PSO generation can take 100 or more milliseconds, per the docs quoted in the guide; PSOs depend on GPU make, model and driver, so on PC they cannot be precompiled ahead of time as on consoles.
  - Precaching starts at PostLoad of supporting objects, which works for loading screens but can be too late for in-game spawning and streaming.
  - In UE 5.3 even DecalComponent was not covered by precaching; UE 5.6 added coverage including UDecalComponent.
  - "PSOPrecache: Untracked" in stats and Insights is most likely global shaders, which bundled PSOs can catch.
  - Self-check: run the packaged game with -trace=default -clearPSODriverCache through an automated flythrough of each level, and fail if Insights bookmarks show new PSOs encountered during gameplay.
- **Trade-off:** Bundled PSOs close coverage gaps but need recording runs on each scalability setting and maintenance after shader changes.
- **Sources:** [1](https://tomlooman.com/unreal-engine-psocaching/)
- **Linked challenges:** `solves` `fm_pipeline_compile_stutter`: Precaching plus bundled PSOs reduce first-use compilation hitches.; `pairs_with` `ch_unreal_pso_driver_cache_clear_testing`: Testing must clear the driver cache.; `same_root_cause` `ch_unreal_pso_precaching_coverage`: Same PSO precaching coverage gap from the same guide; this node adds -logPSO, ExcludePrecachePSO and a driver-cache-clear check.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.62.

### Unreal PSO stutter seems fixed in testing but players on a fresh install still see it (`ch_unreal_pso_driver_cache_clear_testing`)
- **Symptom:** The developer tests the game and sees no stutter, but new players report freezes the first time they play.
- **Fix:** Always launch PSO tests with -clearPSODriverCache; on NVIDIA drivers, versions before UE 5.6 can have that command broken by a driver change to the PSO file extension.
- **Concrete settings & micro-insights:**
  - Tom Looman guide: run with -clearPSODriverCache so compiled PSOs from an earlier run in the GPU driver cache are not reused.
  - The guide stresses always testing PSOs with -clearPSODriverCache, otherwise the issue looks fixed while cached files from the driver are used.
  - As of 2 September 2025, according to Epic via the guide, an NVIDIA driver update changed the PSO file extension and broke -clearPSODriverCache in Unreal versions before 5.6; a workaround is disabling the shader cache in the NVIDIA Control Panel.
  - Build configuration does not affect generated PSOs, so Debug, Development or Shipping builds can gather them.
  - Self-check: run the packaged build twice, the first time with -clearPSODriverCache, and compare hitch counts; if the cleared run hitches and the second does not, the game relies on the driver cache.
- **Trade-off:** Clearing caches makes tests slower and closer to a new player's first run.
- **Sources:** [1](https://tomlooman.com/unreal-engine-psocaching/)
- **Linked challenges:** `pairs_with` `ch_godot_ubershader_pipeline_precompilation`: Godot testing likewise requires deleting driver caches.; `pairs_with` `ch_vulkan_pipeline_cache_uuid_driver_update`: Driver updates can invalidate saved pipeline caches.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.64.

### Objects pop in late, appear with the wrong material, or show partial artifacts while their PSO compiles (`ch_unreal_pso_late_skip_proxy_vs_skip_draw`)
- **Symptom:** An enemy or prop appears a moment late, flashes as a plain gray material, or shows up partly broken for a frame.
- **Fix:** Prefer component-level skipping with r.PSOPrecache.ProxyCreationWhenPSOReady=1 (on by default) and keep r.SkipDrawOnPSOPrecaching off, as the guide reports Epic no longer recommends it; choose between hiding and default-material fallback by which pops less.
- **Concrete settings & micro-insights:**
  - Tom Looman guide: r.SkipDrawOnPSOPrecaching=0 is advised, described as no longer recommended by Epic; r.PSOPrecache.ProxyCreationWhenPSOReady=1 is on by default.
  - Two modes exist for late PSOs: skip rendering the mesh entirely, or render it with the DefaultMaterial; the developer picks the one with less visual popping.
  - Epic quote in the guide: skipping the draw at command list building can cause artifacts because some passes of a geometry may have compiled PSOs while others have not, so skip proxy creation is handled at component level where all passes are known.
  - stat psoprecache is only available in builds without the WITH_EDITOR compile flag, such as packaged builds.
  - Self-check: in a packaged build with a cleared driver cache, capture frames during first appearances and flag frames where an object is missing or drawn with the default material for longer than a set threshold.
- **Trade-off:** Hiding objects avoids hitches but causes pop-in; drawing early risks hitches.
- **Sources:** [1](https://tomlooman.com/unreal-engine-psocaching/)
- **Linked challenges:** `pairs_with` `ch_unreal_pso_precaching_incomplete_combine_bundled`: Late PSOs happen when precaching has not finished.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.66.

### A bundled PSO cache is included, but the first level still hitches when the game loads straight into gameplay (`ch_unreal_bundled_pso_startup_compile_before_level`)
- **Symptom:** The first level after launch stutters, while later levels are smooth.
- **Fix:** Boot into a main menu so bundled PSOs finish compiling first, confirm start and completion in the log, and show progress with FShaderPipelineCache::NumPrecompilesRemaining(); use fast batch mode for loading screens and background for interactive moments.
- **Concrete settings & micro-insights:**
  - Tom Looman guide: bundled PSOs compile once when the game first boots; loading directly into a level from launch may finish the loading screen before compilation is ready, so booting into the main menu is best.
  - Example log: the cache enqueued 321 tasks for precompile (cache contains 321, 321 eligible, 0 had missing shaders, 0 already compiled), BatchSize 50 and BatchTime 16.000000, and completed 321 tasks in 0.06 s (0.91 s wall time since initial open).
  - Batch modes are pause, fast, background and precompile; the guide suggests fast for loading screens and background for UI and interactive moments.
  - r.ShaderPipelineCache.StartupMode=2 starts background compilation so the main menu can run without hitches.
  - Copying both SM5 and SM6 .shk files crashed conversion for the guide author; shader stable files must be recopied if enabled shader permutations change.
  - Recordings should cover low, medium, high and epic scalability settings because they create different PSOs.
  - Self-check: launch the packaged game with -clearPSODriverCache, parse the log for the pipeline cache completion line, and fail if gameplay starts before completion or if the log reports missing shaders.
- **Trade-off:** A main menu gives compilation time but adds a screen some games want to skip.
- **Sources:** [1](https://tomlooman.com/unreal-engine-psocaching/)
- **Linked challenges:** `pairs_with` `ch_unreal_pso_precaching_incomplete_combine_bundled`: Bundled PSOs complement precaching.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.6.

### In Safari, preparing WebGPU pipelines takes long and the page hitches even when pipelines are created asynchronously (`ch_webkit_webgpu_async_pipeline_stalls_rendering`)
- **Symptom:** In Safari the web game takes a long time before the first frame, and it freezes when new objects appear, even though the code uses async pipeline creation.
- **Fix:** Use async pipeline creation, but do not assume a resolved async pipeline is ready to draw without cost on every browser; test Safari versions, and warm pipelines during loading while checking frame times on first use.
- **Concrete settings & micro-insights:**
  - WebKit bug 324043: Safari's async pipeline creation caused slow first-frame readiness, possibly from limited compilation parallelism, and long rendering hitches because compilation blocked existing rendering.
  - For render pipelines, substantial compilation work remained after the async promises resolved, causing another stall on first use.
  - Observed on Safari 26.6.2 and preview 252, macOS 26.6.2, Apple M3; the report notes modern games can have thousands of shader permutations.
  - Fixed by WebKit commit 321042@main on 2026-09-13; bug 279464 was marked a duplicate.
  - Self-check: in a browser test matrix including Safari, create the game's pipelines asynchronously during loading, then record frame times on first draw of each pipeline; fail on stalls above the frame budget.
- **Trade-off:** Async creation avoids blocking in well-behaved browsers, but browser bugs can still leave work for first use.
- **Sources:** [1](https://bugs.webkit.org/show_bug.cgi?id=324043)
- **Linked challenges:** `solves` `fm_pipeline_compile_stutter`: Async compilation reduces blocking, with browser-specific caveats.; `pairs_with` `ch_three_compileasync_render_state_mismatch`: three.js can still compile blocking pipelines on first draw.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.68.

### A three.js WebGPU scene still freezes on the first draw even though compileAsync was awaited (`ch_three_compileasync_render_state_mismatch`)
- **Symptom:** The loading step finishes, but the first frame of the scene freezes for a noticeable moment.
- **Fix:** Compile with the same state the draw will use: call renderer.compileAsync from inside the DirectRenderPipeline draw, or add a compile path that applies the draw's context node, NoToneMapping and working color space.
- **Concrete settings & micro-insights:**
  - three.js issue 35659: after renderer.compileAsync(), the first DirectRenderPipeline draw still built its pipeline with blocking device.createRenderPipeline(); in Chrome traces that ran on the GPU process main thread.
  - compileAsync compiled for the internal framebuffer target with format rgba16float and 4 samples, while the first render built the same label with bgra8unorm and 4 samples; the pipeline cache key includes the color format.
  - With compileAsync called first, the first draw still built a pipeline with the blocking call in 4 of 4 checks; in two traced checks that build held the GPU process main thread for 112 and 163 ms, and frames stalled for 83-133 ms.
  - Without compileAsync, the first draw after load froze frames for 183-250 ms, with blocking builds holding the GPU process main thread for 238-314 ms.
  - During the first draw after load, the page's own main thread never ran a task over 43 ms, so main-thread profiling can miss the stall.
  - Timings were from r186 on Chrome 157 headless on macOS with an Apple GPU and Metal 3; Firefox, Safari and other backends were not measured, and r187 was not run.
  - Self-check: wrap GPUDevice.prototype.createRenderPipeline before loading three.js, run compileAsync and the first draws, and fail if any blocking createRenderPipeline call happens after warm-up.
- **Trade-off:** Compiling inside the draw path matches state but complicates loading code.
- **Sources:** [1](http://gitmemories.com/mrdoob/three.js/issues/35659)
- **Linked challenges:** `pairs_with` `ch_webkit_webgpu_async_pipeline_stalls_rendering`: Browser pipeline creation behavior affects first draws.; `pairs_with` `ch_three_compileasync_before_mrt_breaks_renderer`: Other compileAsync ordering problems in three.js.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.72.

### A three.js scene lags for the first few seconds when looking around, and compileAsync does not help (`ch_three_first_render_lag_frustum_culled_warmup`)
- **Symptom:** Right after loading, turning the camera causes stutter for a few seconds, then the game runs smoothly.
- **Fix:** After assets load, temporarily set meshes visible and frustumCulled false, render once (renderAsync), then restore visibility and culling; use initTexture and initRenderTarget to upload resources early.
- **Concrete settings & micro-insights:**
  - three.js forum thread 86191: a 16x16 grid of InstancedMeshes with about 10,000 grass tufts each, around 650,000 instances visible, lagged when looking around for the first few seconds; renderer.compileAsync() on each InstancedMesh did not help.
  - A reply suggested rendering once with all meshes frustumCulled=false and visible=true after textures and models load; the original poster confirmed it removed the first-render lag.
  - Another reply noted compileAsync compiles materials in the scene, maybe without geometry, and that textures and geometry compile when renderer.render is used; renderer.initTexture and initRenderTarget can upload them.
  - Self-check: after load, run an automated camera sweep and record frame times; fail if early frames exceed the budget, then compare with the warm-up render enabled.
- **Trade-off:** A warm-up render costs loading time and briefly draws hidden objects.
- **Sources:** [1](https://discourse.threejs.org/t/reduce-first-render-lag-renderer-compileasync-is-not-doing-anything/86191.json)
- **Linked challenges:** `pairs_with` `ch_three_compileasync_render_state_mismatch`: compileAsync can miss pipelines for other reasons too.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.76, novelty 0.62.

### Calling compileAsync before setting up post-processing with multiple render targets breaks three.js rendering (`ch_three_compileasync_before_mrt_breaks_renderer`)
- **Symptom:** After adding a precompile step, the post-processed scene renders black, broken or not at all.
- **Fix:** Set up post-processing render targets before precompiling, and compare rendering with and without the compileAsync call.
- **Concrete settings & micro-insights:**
  - three.js issue 31220: calling the WebGPU renderer compileAsync before setting up a post-processing MRT breaks the renderer in both the WebGL backend and the WebGPU backend; the issue had no comments.
  - Self-check: render a reference frame with post-processing enabled, once with compileAsync before MRT setup and once after, and compare screenshots; fail if the early call changes the output.
- **Trade-off:** Precompiling early can save first-frame time but must not run before render targets are configured.
- **Sources:** [1](https://www.gitmemories.com/mrdoob/three.js/issues/31220)
- **Linked challenges:** `pairs_with` `ch_three_compileasync_render_state_mismatch`: compileAsync depends on renderer state and setup order.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.6.

### Bevy freezes when a new material or mesh appears, and async pipeline compilation does not remove every hitch (`ch_bevy_async_pipeline_compilation_platform_limits`)
- **Symptom:** The first time a new object or effect shows up, the game freezes briefly.
- **Fix:** Enable multithreaded async pipeline compilation on native targets, spawn instances of each material during loading so pipelines are created early, and measure remaining hitches per platform.
- **Concrete settings & micro-insights:**
  - Bevy PR 10812: pipeline compilation is slow and blocks the frame; pipelines compile in a task on the AsyncComputeTaskPool, asynchronously over multiple frames when the multi-threaded feature is enabled and on non-wasm platforms.
  - The change would not help until wgpu 0.19 because of internal locks; Metal async support was blocked on wgpu issue 3794, and macOS support was removed for the time being.
  - While waiting for pipelines the app rendered nothing and logged "No work has been submitted for this frame" at startup.
  - One Linux AMD 6800 XT RADV test compiled synchronously and then randomly did not render; a later fix worked for that tester.
  - Profiling comment: new pipelines still stuttered, but about 50 ms instead of 200+ ms; naga_oil work in ShaderCache::get on first process_pipeline of a queued pipeline could take about 50 ms on that system.
  - Self-check: run a scripted playthrough that reveals every material, record frame times, and fail on frames over the budget that coincide with pipeline creation; repeat on wasm and macOS builds.
- **Trade-off:** Async compilation avoids blocking but objects may be invisible until pipelines are ready.
- **Sources:** [1](https://gitmemories.com/bevyengine/bevy/issues/10812)
- **Linked challenges:** `solves` `fm_pipeline_compile_stutter`: Async compilation reduces blocking on supported platforms.; `pairs_with` `ch_bevy_webgl2_first_spawn_shader_hiccup`: Web builds need warm-up because async compilation is native-only.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.62.

### A Bevy web build hitches when a mesh or material spawns for the first time (`ch_bevy_webgl2_first_spawn_shader_hiccup`)
- **Symptom:** In the browser, new objects appear with a short freeze the first time.
- **Fix:** Spawn an instance of each material ahead of time in a loading screen to cache pipelines, then despawn it; for the Bevy 0.12 regression, try adding ShadowFilteringMethod::Hardware2x2 to the camera.
- **Concrete settings & micro-insights:**
  - Bevy issue 10696: spawning new MaterialMeshBundles took about 3-5x longer in Bevy 0.12 than 0.11.3 with WASM and WebGL2 in Chrome 119.
  - The slow call was WebGl2RenderingContext::get_program_parameter via get_program_link_status from wgpu create_render_pipeline; the reporter suspected larger shaders from the deferred pipeline.
  - Maintainer advice: spawn an instance of each material ahead of time in a loading screen to get pipelines cached, and despawn it afterwards.
  - Adding ShadowFilteringMethod::Hardware2x2 to the camera helped quite a bit for the reporter.
  - Each StandardMaterialKey value is a different pipeline, and mesh and view settings such as SSAO also change the pipeline.
  - Self-check: in a headless browser run, spawn each material once during loading, then spawn gameplay objects and record frame times; fail on first-spawn frames over budget.
- **Trade-off:** Warm-up spawning lengthens loading and needs a list of materials, including ones spawned later.
- **Sources:** [1](http://www.gitmemories.com/bevyengine/bevy/issues/10696)
- **Linked challenges:** `pairs_with` `ch_bevy_async_pipeline_compilation_platform_limits`: Async compilation does not apply on wasm.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.6.

### A Bevy game loses frame time every frame even when nothing changes, and the cost grows with the number of material types (`ch_bevy_material_specialization_par_iter_overhead`)
- **Symptom:** The frame rate is lower than expected even in a still scene, and adding more custom materials makes it worse.
- **Fix:** Reduce the number of registered material types where possible, and if using a Bevy version with this issue, apply the sequential-iteration change from issue 26963 or upgrade once fixed.
- **Concrete settings & micro-insights:**
  - Bevy issue 26963: check_entities_needing_specialization and mark_meshes_as_changed_if_their_materials_changed run unconditionally with par_iter once per registered Material type every frame, even when 0 entities changed.
  - On Apple M4 Max with 8 custom material types in steady state, the two systems consumed about 776 µs per frame.
  - A Windows 11 game with 22 material types measured 3.06 ms per frame summed over threads with trace on, and 0.18 ms with sequential loops.
  - A smaller test with 24 ExtendedMaterial types with one hidden cube each: PostUpdate median 0.66-0.74 ms on main, 0.52-0.59 ms with sequential loops, 0.36-0.41 ms with no extra material types.
  - Self-check: count registered material types and profile the two systems in a steady scene; flag projects with many material types and measurable per-frame cost in those systems.
- **Trade-off:** Parallel iteration helps when many entities change, but costs overhead when few do.
- **Sources:** [1](http://www.gitmemories.com/bevyengine/bevy/issues/26963)
- **Linked challenges:** `pairs_with` `ch_bevy_async_pipeline_compilation_platform_limits`: Material specialization decides which pipelines are compiled.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.7.

### An Android game waits until the phone is already throttling before lowering quality (`ch_android_thermal_headroom_threshold_ladder`)
- **Symptom:** The game runs well for a few minutes, then suddenly slows down and stays slow.
- **Fix:** Poll thermal headroom at the allowed rate and step quality down as headroom rises: the Unreal ADPF plugin uses below 0.75 for highest quality, 0.75-0.85, 0.85-0.95, and above 0.95 for lowest; where available, read device thresholds with getThermalHeadroomThresholds.
- **Concrete settings & micro-insights:**
  - Android thermal API guide: headroom ranges from 0.0 (no throttling, THERMAL_STATUS_NONE) to 1.0 (heavy throttling, THERMAL_STATUS_SEVERE); getThermalHeadroom(30) returning 0.8 means headroom is expected to reach 0.8 in 30 seconds.
  - Heuristic for devices whose thermal status stays NONE: headroom above 0.85 could be light throttling, 0.95 could be moderate or higher, and above 1.0 could be severe or higher.
  - Unreal ADPF plugin: headroom below 0.75 maps to quality level 3, 0.75 to 0.85 to level 2, 0.85 to 0.95 to level 1, and above 0.95 to level 0; thermal status None, Light, Moderate, and Severe or Critical map to levels 3, 2, 1 and 0.
  - The Unreal plugin page notes that 1.0 represents the onset of performance-impacting thermal throttling, and uses headroom by default because it is more precise than thermal status.
  - NDK reference: AThermal_getThermalHeadroomThresholds returns device thresholds per thermal status; if the LIGHT threshold is 0.7 and a 10-second forecast returns 0.75, the device could be lightly throttled in 10 seconds. It is listed as an Android 15 DP1 preview addition on the thermal guide.
  - NDK reference: values may exceed 1.0 with no implied mapping beyond that point; 0.0 does not correspond to any particular thermal status or temperature.
  - Self-check: in a 15-minute device soak, log headroom, thermal status and frame times; fail if frame times degrade before quality is reduced, and record the headroom at which throttling began for that device.
- **Trade-off:** Lowering quality earlier keeps frame rate steadier but reduces visuals sooner.
- **Sources:** [1](https://developer.android.com/games/optimize/adpf/thermal) [2](https://developer.android.com/games/engines/unreal/unreal-adpf) [3](https://developer.android.com/ndk/reference/group/thermal)
- **Linked challenges:** `pairs_with` `ch_mobile_thermal_budget`: Verifies and extends the headroom thresholds in the mobile thermal budget node.; `solves` `fm_mobile_thermal_throttle`: Stepping quality down before severe throttling.; `pairs_with` `ch_android_thermal_headroom_polling_limits`: Polling limits affect how often headroom can be read.
- **Evidence prior:** primary code or spec, validity 0.95, novelty 0.6.

### Thermal headroom reads NaN, or thermal status stays NONE while the phone is clearly throttling (`ch_android_thermal_headroom_polling_limits`)
- **Symptom:** The game's automatic quality setting never reacts to heat, or logs show NaN thermal values.
- **Fix:** Poll headroom from one thread at most once every 10 seconds as the game guide advises, treat an initial NaN as unsupported, do not trust thermal status alone, and use headroom heuristics when status stays NONE.
- **Concrete settings & micro-insights:**
  - Android thermal API guide: do not call GetThermalHeadroom more than once every 10 seconds, or it returns NaN; avoid calling from multiple threads.
  - If the initial GetThermalHeadroom value is NaN, the API is not available on the device; the heuristic also treats an initial 0 as unsupported.
  - Some devices return THERMAL_STATUS_NONE regardless of actual headroom and throttling; if headroom is high (for example 0.85 or more) while status is NONE, the status is likely not updated.
  - The same headroom value may map to different thermal statuses on different device models.
  - NDK reference: there is no benefit to calling more frequently than about once per second, and calling significantly more frequently may return NaN; forecasting starts only after multiple temperature samples, a few seconds after the first call, and until then current headroom is returned regardless of forecastSeconds.
  - The Unreal ADPF plugin checks elapsed time each frame and reads temperature if at least one second has passed; games polling headroom directly should still follow the 10-second guidance.
  - Self-check: on each test device, log the first headroom value and the poll interval; flag NaN or 0 on the first call as unsupported, flag polls closer than 10 seconds apart, and flag status stuck at NONE while headroom exceeds 0.85.
- **Trade-off:** Slower polling respects API limits but reacts later to rapid heating.
- **Sources:** [1](https://developer.android.com/games/optimize/adpf/thermal) [2](https://developer.android.com/ndk/reference/group/thermal) [3](https://developer.android.com/games/engines/unreal/unreal-adpf)
- **Linked challenges:** `pairs_with` `ch_android_thermal_headroom_threshold_ladder`: Thresholds only help if readings are valid.; `pairs_with` `ch_mobile_thermal_budget`: Confirms the NaN and status caveats recorded earlier.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.58.

### When the phone heats up, automatic quality scaling makes the game look broken, such as buildings disappearing (`ch_android_adpf_generic_scaling_breaks_visuals`)
- **Symptom:** After playing a while, distant objects vanish or graphics suddenly drop to a very low level.
- **Fix:** Drive the game's own quality settings from thermal headroom in small steps, change settings such as shadows, resolution and particles independently, transition gradually over a few frames, and offer a setting to disable dynamic adjustment.
- **Concrete settings & micro-insights:**
  - ADPF best practices: default plugin scaling might target generic presets such as Low, Medium and High; if the game uses unique quality options, the assumptions will not match.
  - Unity MegaCity Metro example: because ADPF adjusted view distance based on a general engine range, view distance became excessively low when the device heated up and buildings were no longer visible.
  - Advice: profile which features most affect performance and heat, define small incremental adjustments, decouple settings, and transition gradually over a few frames.
  - Provide a clearly labeled option such as "Enable Dynamic Performance Adjustment"; when disabled, the game uses only manual settings.
  - Test long sessions of 15+ minutes to observe sustained load and thermal stabilization, across high-end, mid-range and low-end devices.
  - Self-check: run a 15-minute soak with dynamic scaling on, capture screenshots at intervals, and fail if view distance or another key setting drops below the game's minimum acceptable value.
- **Trade-off:** Custom scaling takes tuning per game but avoids broken visuals from generic presets.
- **Sources:** [1](https://developer.android.com/games/optimize/adpf/best-practices-adpf)
- **Linked challenges:** `pairs_with` `ch_android_thermal_headroom_threshold_ladder`: Scaling steps are driven by headroom bands.; `pairs_with` `ch_mobile_thermal_budget`: Adaptive quality is the fix for thermal collapse.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.64.

### Wave 6 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Steam Deck Verified needs a default configuration at 30 FPS at 800p (Steam Machine 30 FPS at 1080p), 1280x800 or 1280x720 support, and text at least 9 px tall at 1280x800 (12 px recommended).
- LCD Deck refresh is adjustable from 40 to 60 Hz; match frame cap to refresh, and use 40 Hz with a 40 cap when a game hovers around 42-47 FPS.
- Deck TDP limit ranges from 3 W to 15 W; manual GPU clock helps pacing when the GPU is under-used.
- Proton video: prefer VP9 or AV1 over Media Foundation; color-bar test patterns or blank video signal missing codecs; winegstreamer logs name a missing decoder such as H.264.
- Godot core video is Ogg Theora only, CPU decoded: desktop 1080p at most, mobile/web 720p at most, preferably 30 FPS.
- EAC on Proton needs Linux enabled and easyanticheat_x64.so beside EasyAntiCheat_x64.dll; kernel anti-cheat is unsupported.
- Unity Memory Profiler leak diffs need full asset unload after the last scene: Resources.UnloadUnusedAssets or two empty-scene loads.
- Godot OBJECT_ORPHAN_NODE_COUNT always returns 0 in release exports; run orphan checks in debug builds.
- Unity GraphicsStateCollection.WarmUp falls back to ShaderVariantCollection.WarmUp when parallel PSO creation is unsupported (except WebGPU); traceCacheMisses records missed states.
- Unreal PSO tests must use -clearPSODriverCache; an NVIDIA driver change broke it before UE 5.6.
- three.js compileAsync can compile for a different color format than the draw (rgba16float versus bgra8unorm), leaving a blocking compile on first draw.
- Android thermal headroom: 1.0 is severe throttling; heuristics above 0.85, 0.95 and 1.0; Unreal ADPF plugin bands 0.75, 0.85 and 0.95; poll at most once every 10 seconds per the game guide.

### Wave 7 challenge nodes (10)

Merged from the Wave 7 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Roblox server memory grows as players join and leave because connections on Player objects are never disconnected (`fm_roblox_player_connections_survive_leave`)
- **Symptom:** The server gets slower or crashes after many players have joined and left, even though nobody is playing much.
- **Failure class:** performance_memory
- **Root cause:** A live event connection is a root that keeps its callback and every captured value alive. If the object that owns the event is not destroyed when its owner leaves, the connection outlives the session.
- **Fix:** Disconnect connections on Player objects and character models when the player leaves, or enable Workspace.PlayerCharacterDestroyBehavior so the engine destroys them. Clear per-player table entries on PlayerRemoving. Watch LuaHeap and InstanceCount in the Developer Console.
- **Signals:** LuaHeap growing; InstanceCount growing; Unique References
- **Versions:** Current Roblox creator docs; PlayerCharacterDestroyBehavior is the documented automatic option.
- **Self-check (runtime):** In a server playtest, record LuaHeap and InstanceCount, add and remove a test player (or simulate join and leave) 20 times, then compare. Also read the Luau heap Unique References view for Player or character instances. Pass when: LuaHeap and InstanceCount return to within a small margin of the baseline after the join/leave cycles, and no departed Player or character appears in Unique References.
- **Concrete settings & micro-insights:**
  - Roblox performance docs: the engine never garbage collects an event connection or the values referenced inside its callback while the connection is active.
  - Events are disconnected when the instance they belong to is destroyed, but after a user leaves the engine does not automatically destroy the Player object or the character model, so connections such as CharacterAdded stay in memory.
  - This can cause very significant leaks on servers that stay online for days while hundreds of users join and leave.
  - Mitigations listed: Disconnect manually, Destroy the instance the event belongs to, or destroy the script that owns the connection; enable PlayerCharacterDestroyBehavior, or defer Destroy on the character in CharacterRemoving and on the player in PlayerRemoving.
  - Luau heap view 'Unique References' lists instances with no parent that only scripts still reach, with the paths that pin them.
- **Trade-off:** Automatic destruction is convenient but changes code that still holds references to a departed player's character; manual cleanup is explicit but easy to forget.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/performance-optimization/improve.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/studio/optimization/memory-usage.md)
- **Linked challenges:** `pairs_with` `ch_roblox_streamout_cleanup_leak`: Another Roblox case where cleanup is skipped because the instance is not destroyed.; `pairs_with` `ch_soak_test_memory_leaks`: Soak testing reveals growth over long sessions.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### Unity memory stays high after splitting Addressables into many small bundles because each loaded bundle carries its own metadata (`fm_addressables_bundle_metadata_many_small_bundles`)
- **Symptom:** After reorganising downloads into lots of small bundles, the game uses more memory than before, even though assets unload correctly.
- **Failure class:** performance_memory
- **Root cause:** Splitting content into more load units lowers the cost of what stays resident but adds a fixed per-unit overhead, so past some count the overhead dominates.
- **Fix:** Group assets that always load and unload together, and pack deduplicated dependencies that share the same parent bundles together instead of one bundle per asset. Check SerializedFile under Other in a Memory Profiler capture, and compare bundle counts in the Build Layout Report.
- **Signals:** SerializedFile; Other > SerializedFile
- **Versions:** Addressables 1.x and 2.x documentation; buffer sizes quoted from the Unity optimization blog.
- **Self-check (measure):** Take a Memory Profiler snapshot at peak content load and read Other > SerializedFile size and the number of SerializedFile entries (one per loaded bundle). Compare with the count of loaded bundles in the Addressables profiler. Pass when: SerializedFile memory stays within the project's memory budget, and bundles that are always loaded together are packed together.
- **Concrete settings & micro-insights:**
  - Unity Addressables blog: each loaded AssetBundle has a SerializedFile entry holding two file read buffers, a type tree and a table of contents; the read buffers occupy the most space.
  - Read buffers are 64 KB each on PS4, Switch and Windows RT, and 7 KB on all other platforms. In the example, 1,819 loaded bundles used 263 MB of SerializedFile memory, of which 1,819 x 64 KB x 2 = 227 MB was buffers.
  - Grouping deduplicated assets by shared bundle parents cut bundles from 8,718 to 5,199 (about 40 percent) and SerializedFile memory from 311 MB to 184 MB in one large project.
  - Addressables docs: TypeTrees are loaded with the bundle and held for its lifetime; the table of contents scales with the number of assets, so fewer bundles loaded at once means less table-of-contents memory.
  - Bundle dependencies are computed per bundle: loading an asset also loads every bundle that any asset in its bundle depends on.
- **Trade-off:** Fewer, larger bundles cut metadata but keep unused assets resident; many small bundles unload precisely but multiply metadata.
- **Sources:** [1](https://unity.com/blog/technology/tales-from-the-optimization-trenches-saving-memory-with-addressables) [2](https://docs.unity3d.com/Packages/com.unity.addressables@1.25/manual/memory-assetbundles.html)
- **Linked challenges:** `trades_off_against` `ch_addressables_bundle_refcount_soak`: Pack Separately lets released assets unload, but multiplies per-bundle metadata.; `same_root_cause` `ch_unity_stripping_and_duplicate_assets`: Duplicate dependencies across bundles are the reason deduplication creates many small bundles.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.7.

### Mobile memory stays high after a loading spike because Unity keeps expanded allocator pages instead of returning them (`fm_unity_allocator_retains_peak_memory`)
- **Symptom:** The game crashes on a cheap phone after a heavy loading screen or a big fight, even though memory looked fine afterwards.
- **Failure class:** performance_memory
- **Root cause:** Allocators that cache freed pages make the process footprint follow the highest peak, not the current live set, so a short spike can cause a later kill.
- **Fix:** Prevent peaks instead of cleaning up afterwards: load content on demand with AssetReference instead of hard references, stream large audio instead of decompressing it into memory, clear unused pooled objects at scene transitions, and disable Read/Write on textures that scripts never read. Track peak allocator stats, not only current usage.
- **Signals:** low memory killer; LMK; Reserved Memory
- **Versions:** Applies to current Unity Android builds as described by Android developer documentation.
  - Variant (unreal): Replace hard references with soft references so unused connected assets are not loaded, strip unused mobile lighting permutations, and enable relocation table compression to shrink runtime memory.
- **Self-check (measure):** Run the heaviest loading and gameplay sequence on a low-end Android device or emulator, record peak and post-unload resident memory (adb shell dumpsys meminfo), and print Unity allocator peak stats on quit. Pass when: Peak memory stays under the device budget and resident memory after unloading does not remain near the peak.
- **Concrete settings & micro-insights:**
  - Android developer guide: once native block allocators and the managed heap expand, Unity tends to retain those pages for reuse; reserved virtual address space remains reserved for the lifetime of the process, and RSS is not reclaimed right away until several GC and trimming cycles have occurred.
  - Unity Android memory guide: baseline memory tends to reflect the highest peak reached rather than current usage, so preventing spikes is more effective than cleanup afterwards.
  - Read/Write enabled duplicates texture memory across CPU and GPU RAM; disabling mipmaps for UI textures saves about 33 percent of texture memory.
  - Unreleased instances left inside object pools across scene transitions hold onto reserved memory indefinitely.
  - Allocator stats can be printed with adb logcat -s Unity after Application.Quit(), including Peak Block count and Peak Large allocation bytes.
- **Trade-off:** Keeping pages avoids reallocation cost but makes peak memory the effective footprint on memory-limited devices.
- **Sources:** [1](https://developer.android.com/games/optimize/memory-reduction) [2](https://developer.android.com/games/engines/unity/unity-reduce-memory)
- **Linked challenges:** `pairs_with` `ch_roblox_mobile_memory_oom`: Mobile out-of-memory prevention on another engine.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.66.

### Android 17 can silently kill a game that exceeds its per-app memory limit, especially while backgrounded (`fm_android_memory_limiter_background_kill`)
- **Symptom:** The game restarts from scratch when the player comes back from a notification, or closes without an error on a newer phone.
- **Failure class:** performance_memory
- **Root cause:** The operating system enforces a footprint limit per process that tightens when the app is not visible, and exceeding it ends in a silent kill rather than an error the game can catch.
- **Fix:** Budget memory by Anonymous RSS plus swap, trim assets when the game moves to the background, and keep background services light. Treat a backgrounded game that also runs a perceptible service as subject to the tighter non-foreground limit. The Memory Advice API beta is deprecated.
- **Signals:** Memory Limiter; ApplicationExitInfo; memory.high
- **Versions:** Android 17 (API level 37) and later.
- **Self-check (measure):** On an Android 17 or newer device or emulator, play a peak sequence, send the game to the background and resume it; read RssAnon and VmSwap with dumpsys meminfo, and after a kill read the exit reason with ActivityManager.getHistoricalProcessExitReasons. Pass when: The footprint stays under the limit in foreground and background, the process survives backgrounding, and no Memory Limiter exit reason is recorded.
- **Concrete settings & micro-insights:**
  - Android memory overview: Total Memory Footprint = Anonymous RSS (RssAnon) + Uncompressed Swap (VmSwap); file-backed and GPU-private memory are excluded.
  - Android 17 (API level 37) and higher manage strict per-app memory limits using Linux cgroup v2.
  - memory.high is a soft limit: when exceeded the kernel throttles the process and reclaims memory, which can degrade performance. memory.swap.max caps swap or zRAM.
  - If a process keeps allocating past memory.high and exhausts swap, allocations fail and the OS silently kills it; the exit is logged by ApplicationExitInfo under the Memory Limiter reason, available starting in Android 17.
  - Perceptible services count as not foreground, so a backgrounded game that keeps one running gets the tighter background limit.
  - A large share of players use devices with 4 GB or 6 GB of RAM.
- **Trade-off:** Aggressive background trimming preserves the process but makes resume slower if assets must reload.
- **Sources:** [1](https://developer.android.com/games/optimize/memory-overview) [2](https://developer.android.com/games/optimize/memory-reduction)
- **Linked challenges:** `same_root_cause` `fm_unity_allocator_retains_peak_memory`: Retained peaks push the footprint toward the OS limit.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.72.

### Web game crashes or reloads on mobile browsers when the WebAssembly heap grows and no contiguous block is available (`fm_wasm_heap_growth_contiguous_block_mobile`)
- **Symptom:** On a phone the browser game suddenly reloads in the middle of play, most often on iPhone.
- **Failure class:** performance_memory
- **Root cause:** A WebAssembly heap is one contiguous buffer that can only grow by allocating a bigger contiguous block and copying, so growth can fail even when total free memory looks sufficient, and mobile browsers hit that wall first.
- **Fix:** Measure peak heap use on a real phone, set the initial memory size close to typical usage so the heap rarely grows during play, and set a maximum so a leak fails in testing. Split content into bundles loaded and unloaded per area so memory comes back down.
- **Signals:** out of memory; Aborted(; RuntimeError: index out of bounds; page reloads
- **Versions:** Unity 6 Web memory documentation; Godot 4 WASM exports share the linear-memory model.
  - Variant (godot): Set the web export initial memory for a typical session plus headroom, reuse large PackedByteArray buffers, and avoid repeated load/unload cycles of large zones.
- **Self-check (measure):** Run the web build on a real iPhone and a mid-range Android phone through the heaviest flow, record heap size over time from the browser or engine profiler, and count heap growth events during play. Pass when: The heap does not grow during normal play, peak heap stays under the configured maximum and the mobile budget, and the tab never reloads.
- **Concrete settings & micro-insights:**
  - Unity Web memory docs: the Unity heap is a contiguous block; automatic resizing can crash the application if the browser fails to allocate a contiguous memory block. The heap can expand up to 16 GB depending on Maximum Memory Size.
  - Defaults are configured for desktop use cases; for mobile browsers the docs recommend advanced tuning and setting Initial Memory Size to the typical heap usage.
  - The .data file is unpacked into an in-memory file system and kept uncompressed in browser memory; AssetBundles download directly into the Unity heap and avoid that extra allocation.
  - A Unity 2022.3 web portal crashed on iOS Safari with out-of-memory reloads; setting the initial heap near measured peak, capping the maximum, and loading smaller bundles per section brought average peak memory below 200 MB and stopped the crashes.
  - Godot WASM write-up: every memory.grow copies the whole buffer into a larger one; practical maximum is about 2 GB on desktop Chrome or Firefox, about 1 GB on most mobile browsers, and less on iOS Safari.
- **Trade-off:** A larger initial heap avoids growth failures but reserves memory the game may not need; a low cap exposes leaks but can crash a legitimately heavy scene.
- **Sources:** [1](https://docs.unity3d.com/Manual/webgl-memory.html) [2](https://dev.to/whitecubestudios/how-i-stopped-a-unity-webgl-game-crashing-on-ios-safari-20l2) [3](https://allbyte.studio/devlog/wasm-gotchas-and-web-export/)
- **Linked challenges:** `pairs_with` `ch_godot_web_huge_spritesheet_memory`: Large textures add to web memory pressure.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.68.

### Unity Web build runs out of memory inside one long loop because garbage collection only runs at the end of the frame (`fm_web_gc_end_of_frame_quadratic_allocations`)
- **Symptom:** The browser game freezes or crashes while loading or generating something, although the same code works on desktop.
- **Failure class:** performance_memory
- **Root cause:** When garbage collection is deferred to frame boundaries, garbage created inside a single frame is never reclaimed until the frame ends, so allocation patterns that are harmless elsewhere can exhaust memory.
- **Fix:** Avoid loops that create growing temporary garbage: use StringBuilder for strings, pre-allocate or use List capacity instead of growing arrays each iteration, and use NativeArray with Dispose for temporary buffers. Move heavy work to Burst jobs where possible.
- **Signals:** out of memory; heap
- **Versions:** Unity 6 Web memory documentation.
- **Self-check (static):** Scan web-targeted C# for string concatenation with += inside loops, per-iteration array allocations inside loops, and long synchronous loops; then run the web build through loading and generation steps and watch heap size. Pass when: No loop builds strings with += or allocates growing temporary arrays, and heap size stays flat through those steps in the web build.
- **Concrete settings & micro-insights:**
  - Unity Web memory docs: because of a WebAssembly security limitation, the garbage collector can only run when no managed code is executing, and only at the end of each program frame.
  - Example: concatenating a string 100,000 times produces a final string of 300,000 characters but allocates 3 * (100,000 * 100,001 / 2) = 15 GB of temporary strings.
  - Second example: allocating byte arrays of size 1..100,000 temporarily uses about 5 GB although only the last 100 KB array is kept.
  - Delegates and events such as Action and Func use similar linear growth internally; avoid excessive per-frame registration and unregistration.
  - NativeArray bypasses the garbage collector but must be disposed.
- **Trade-off:** Manual buffers avoid GC pressure but add disposal duties and leaks if forgotten.
- **Sources:** [1](https://docs.unity3d.com/Manual/webgl-memory.html)
- **Linked challenges:** `same_root_cause` `fm_wasm_heap_growth_contiguous_block_mobile`: Both exhaust the single WebAssembly heap.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.7.

### Web game runs for a while and then crashes on a scene change because freed WebAssembly memory is fragmented (`fm_wasm_fragmentation_oom_scene_transition`)
- **Symptom:** The browser game works for about ten minutes, then crashes when the level changes.
- **Failure class:** performance_memory
- **Root cause:** Repeated allocation and release of large blocks leaves free memory split into pieces, so a later large allocation fails even though the total free amount is enough.
- **Fix:** Reuse large buffers such as PackedByteArray instances instead of reallocating them, keep zones resident instead of repeatedly loading and unloading them, and watch the memory monitor for unbounded growth.
- **Signals:** RuntimeError: index out of bounds
- **Versions:** Godot 4 web exports.
- **Self-check (runtime):** Loop scene transitions in the web build (load level, return, reload) at least five times in a desktop browser and on a phone, and record heap size and console errors at each transition. Pass when: No crash, reload or 'index out of bounds' error across the transition loop, and heap size stays bounded.
- **Concrete settings & micro-insights:**
  - Godot WASM write-up: load 300 MB into PackedByteArrays, free them, load another 300 MB, and the browser may not find a contiguous block large enough even though there is free RAM.
  - Symptoms listed: runs fine for ten minutes then crashes on a scene transition; 'RuntimeError: index out of bounds' with no script-level cause; a mobile tab kill.
  - 'index out of bounds' in a Godot web context almost always means a PackedByteArray exceeded its allocated heap; look at asset loads, large JSON parsing and save serialization.
  - Mitigations: reuse PackedByteArray instances, avoid load/unload cycles, watch Monitor > Memory.
- **Trade-off:** Keeping zones resident avoids fragmentation but raises steady memory use.
- **Sources:** [1](https://allbyte.studio/devlog/wasm-gotchas-and-web-export/)
- **Linked challenges:** `same_root_cause` `fm_wasm_heap_growth_contiguous_block_mobile`: Both fail because the heap needs contiguous space.; `pairs_with` `ch_soak_test_memory_leaks`: Transition loops reveal growth and fragmentation.
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.66.

### Godot web game silently reloads on iPhone and iPad while Android and desktop keep running (`fm_godot_ios_web_silent_reload_audio_or_streaming`)
- **Symptom:** On an iPhone the browser game restarts by itself, sometimes over and over until the browser says too many errors occurred.
- **Failure class:** performance_memory
- **Root cause:** A platform-specific browser engine bug can terminate the tab without any script error, so a crash that appears only on one mobile browser points to the engine version or to how much data is streamed, not to game logic.
- **Fix:** Test web exports on a real iPhone. If reloads happen only on iOS, update to a Godot version with the iOS web audio fix (4.5 beta 2 or later), and reduce or split assets streamed during play; compare with audio disabled to isolate the cause.
- **Signals:** too many errors occurred; page reloads
- **Versions:** Reproduced in Godot 4.4.1 and 4.5 dev5; audio-related crash reported fixed in Godot 4.5 beta 2; not reproducible in 4.3.
- **Self-check (runtime):** Run the web export on a real iOS device for several minutes with audio on, then with audio muted, and log page reloads; record the Godot version used for export and the bytes streamed during play. Pass when: No reload on iOS during the session, and the export uses a Godot version at or after the fix when audio is used.
- **Concrete settings & micro-insights:**
  - Godot forum thread (4.4.1): the game ran on desktop, Steam Deck and Android phones but on iOS reloaded, sometimes in a loop until Safari reported too many errors; no console exception.
  - Accepted answer: removing large assets stopped the crash; if the game needed to stream in more than about 100 MB it timed out on iOS only. Audio files were not involved in that case.
  - Another report linked in the thread: in 4.5 dev5 and 4.4.1, playing audio crashed iOS web exports after 1-3 minutes; not reproducible in 4.3 or 3.5.3; disabling audio avoided it.
  - A later reply reports Godot 4.5 beta 2 fixed that crashing, confirmed by another user.
  - A separate 4.4.1 iPhone clicker thread was also fixed by exporting with a 4.5 beta.
- **Trade-off:** Upgrading the engine fixes the known audio regression but can introduce other changes; cutting streamed assets is safe but limits content.
- **Sources:** [1](https://forum.godotengine.org/t/game-crashes-randomly-on-ios-devices-html-export/114043.json) [2](https://forum.godotengine.org/t/html-export-crashing-on-iphones/121585.json)
- **Linked challenges:** `same_root_cause` `fm_wasm_heap_growth_contiguous_block_mobile`: Both appear as silent iOS Safari reloads; separate engine-bug and memory causes.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.74.

### WebGL scene crashes with context lost on older iPads and iPhones because antialiasing and high pixel ratio multiply framebuffer memory (`fm_mobile_webgl_msaa_dpr_context_lost`)
- **Symptom:** The 3D scene disappears or the page crashes on an older iPad, but works on a computer.
- **Failure class:** performance_memory
- **Root cause:** Multisampling and a high pixel ratio multiply the memory of the default framebuffer, and a mobile GPU driver under memory pressure can drop the graphics context instead of degrading.
- **Fix:** On Safari and high-density mobile screens, create the canvas without antialiasing and cap the pixel ratio (for example at 2). Handle context loss separately so a lost context can recover.
- **Signals:** THREE.WebGLRenderer: Context Lost.; gl.getShaderPrecisionFormat
- **Versions:** Reported on iPadOS/iOS 17.5.1 with react-three-fiber 8.16.8.
- **Self-check (runtime):** Open the web build on an older iPad or iPhone (or a device lab), watch the console for context loss, and compare canvas antialias and pixel ratio settings. Pass when: No 'Context Lost' message and the scene keeps rendering on the mobile Safari device with antialiasing off and pixel ratio capped.
- **Concrete settings & micro-insights:**
  - three.js forum: error "TypeError: null is not an object (evaluating 'gl.getShaderPrecisionFormat(gl.VERTEX_SHADER, gl.HIGH_FLOAT).precision')" followed by 'THREE.WebGLRenderer: Context Lost.' on iPadOS 17.5.1.
  - Accepted workaround: <Canvas gl={{ powerPreference: 'default', antialias: false }} />; react-three-fiber defaults are heavier on memory than vanilla three.js on Apple devices.
  - A maintainer noted MSAA increases memory usage and described a driver bug from Apple; another reply said that with antialiasing on, many iOS devices before 2021 stopped working.
  - Power preference has no effect on iOS according to that reply.
- **Trade-off:** Disabling antialiasing saves memory but leaves jagged edges; post-process antialiasing is an alternative with its own cost.
- **Sources:** [1](https://discourse.threejs.org/t/texture-is-causing-loss-of-context-in-ipados-ios-17-5-1-when-using-react-three-fiber/68643.json)
- **Linked challenges:** `pairs_with` `ch_webgl_context_lost_restore`: Recovery after a context is lost.
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.68.

### Map ground and track do not render while the avatar and floating signs are visible (`fm_roblox_streaming_large_parts_missing_near_spawn`)
- **Symptom:** The player sees their avatar and floating labels, but the ground, track or large map pieces are missing.
- **Failure class:** performance_memory
- **Root cause:** With streaming on, very large parts whose centers are far from the player's position may not stream in, while labels attached to them can still show.
- **Fix:** For compact maps turn StreamingEnabled off. For large worlds split huge parts into smaller pieces or keep key ground near spawn persistent, and set streaming radii that cover the play area.
- **Self-check (runtime):** If StreamingEnabled is on, fail when a large walkable part has its center farther from the default spawn than the streaming target radius; in a live test, raycast down from the spawn. Pass when: A floor is hit below the spawn, and large walkable parts near spawn are within streaming range.
- **Concrete settings & micro-insights:**
  - Workspace.StreamingEnabled is not scriptable and must be set in Studio or the project file.
  - Labels showing while geometry is missing points to streaming rather than transparency.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Workspace.yaml)
- **Linked challenges:** `pairs_with` `ch_roblox_streaming_waitforchild`: Streaming-related client errors.; `pairs_with` `fm_roblox_floor_missing_for_client_or_streamed_out`: Streaming can remove both the visible ground and its collision.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.6.

### Wave 7 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Unity Web GC runs only at the end of each frame; string concatenation 100,000 times allocates about 15 GB of temporaries.
- Unity Web heap can expand up to 16 GB depending on Maximum Memory Size; mobile browsers need Initial Memory Size tuned to typical usage.
- AssetBundle read buffers are 64 KB each on PS4, Switch and Windows RT and 7 KB elsewhere, two per loaded bundle.
- Android 17 (API level 37) memory limiter measures Anonymous RSS + uncompressed swap and logs Memory Limiter exits.
- Godot web: streaming more than about 100 MB timed out on iOS in one 4.4.1 report; iOS audio crash fixed by 4.5 beta 2.

### Wave 8 challenge nodes (7)

Merged from the Wave 8 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Forests tank frame rate because alpha-tested leaves disable early depth rejection and shade each pixel many times (`fm_foliage_alpha_overdraw_disables_early_z`)
- **Symptom:** A dense forest drops frame rate even though triangle counts look reasonable, worst on mobile GPUs.
- **Failure class:** performance_memory
- **Root cause:** Masked materials decide visibility in the fragment shader, so the hardware cannot reject hidden fragments early and every overlapping leaf is shaded.
- **Fix:** Render masked foliage with a depth prepass that does only the alpha test, then draw the full material with depth test equal so each visible pixel is shaded once. Prefer alpha test over transparency for leaves. Use fewer, larger-coverage leaf cards where possible, and switch distant trees to impostors.
- **Signals:** overdraw; discard
- **Versions:** Engine-independent GPU behaviour.
  - Variant (web): Use alphaTest instead of transparent for leaf cards, reduce leaf card count, and cap pixel ratio around 1.5 on mobile.
  - Variant (godot): Use render_mode depth_prepass_alpha on the leaf shader.
- **Self-check (measure):** Capture a forest frame in a GPU profiler and read overdraw or fragment counts for leaf materials; compare with the depth prepass enabled. Pass when: Leaf pixels are shaded about once each and forest frame time fits the platform budget.
- **Concrete settings & micro-insights:**
  - Cinevva overdraw article: discard or clip disables early-Z for that draw on most GPUs, and on tile-based GPUs can disable Hi-Z and depth compression for the whole frame; one pixel can run the leaf shader 10 or 15 times.
  - Same article: a depth prepass plus depth-equal reduces the main pass to shading each visible pixel once; the stack takes effective overdraw from 8-15x in a dense forest down to 1-2x.
  - three.js foliage guide: use alphaTest, not transparent, because transparent leaves need sorting and still flicker; halving leaf cards can double phone frame rate; cap pixel ratio at 1.5 on mobile.
  - Godot making trees docs: render_mode depth_prepass_alpha reduces depth artifacts from transparency.
- **Trade-off:** A prepass adds a cheap extra geometry pass; fewer leaf cards save fill but thin the canopy.
- **Sources:** [1](https://app.cinevva.com/blog/2026-05-11-foliage-overdraw) [2](https://threejsresources.com/guides/foliage-trees) [3](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/shaders/making_trees.rst)
- **Linked challenges:** `pairs_with` `ch_particle_alpha_overdraw`: Alpha overdraw from large transparent particles.; `pairs_with` `fm_foliage_distant_leaves_vanish_mipmap_alpha`: Alpha handling also affects distant leaves.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.75.

### Unreal World Partition leaves actors unloaded near the player, or loads a huge area, because of data layers, streaming sources, cell size or hard references (`fm_unreal_world_partition_actors_missing_or_clustered`)
- **Symptom:** Parts of the world or whole categories of actors do not appear near the player, appear late, or memory stays high because large areas stay loaded.
- **Failure class:** performance_memory
- **Root cause:** World Partition loads cells based on streaming sources, data layer state and spatial flags, and groups hard-referenced actors together. Misconfiguration or long hard references change which cells load and when.
- **Fix:** Set runtime data layers' initial state to activated when their actors should appear, make sure at least one streaming source exists, uncheck Is Spatially Loaded for actors that must always exist, keep cell size sensible relative to streaming distance, and build HLODs. Replace long-distance hard actor references with soft references so actors are not clustered into huge cells.
- **Signals:** Initial Runtime State; Is Spatially Loaded; No streaming source
- **Versions:** Unreal World Partition with LH Grid runtime hash as described by the internals article.
- **Self-check (runtime):** Walk or teleport a test pawn across the map and log actors expected nearby that are not loaded; list data layers with initial runtime state unactivated; scan actor references for hard references spanning more than a few cells; compare loaded cell counts with baseline. Pass when: All expected nearby actors are loaded, always-needed actors exist from the start, and no oversized cluster stays loaded across the map.
- **Concrete settings & micro-insights:**
  - bugnet World Partition article: a data layer with Initial Runtime State Unactivated streams none of its actors until code activates it; described as the most common cause when an entire category of actors is missing.
  - Same article: with no streaming source no cells load; a custom player controller can leave zero active sources.
  - Same article: a critical actor with Is Spatially Loaded checked does not exist until the player is near its cell.
  - Same article: if cell size is very large (example 128K units) and streaming distance is smaller, actors at the far edge load late; unbuilt HLODs show nothing at medium distances.
  - xbloom World Partition internals: hard references cluster actors; an actor that hard references another across the map ends up in a massive cell loaded any time the player is between them; soft references do not do this.
  - Same article: actors larger than a cell or spanning cells may be promoted to a higher grid level, so streaming levels overlap.
- **Trade-off:** Soft references allow streaming but need explicit loading when the target is required.
- **Sources:** [1](https://bugnet.io/blog/fix-unreal-world-partition-actor-not-loading) [2](https://xbloom.io/2025/10/24/unreals-world-partition-internals/)
- **Linked challenges:** `pairs_with` `ch_chunk_streaming_hitch_budget`: Streaming hitches and popping.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.8.

### Bevy objects respawn invisible, or systems fail, because the asset was unloaded when its last handle was dropped (`fm_bevy_asset_unloaded_when_last_handle_dropped`)
- **Symptom:** A respawned enemy or prop is invisible for a moment, or a plugin errors because asset data is missing.
- **Failure class:** performance_memory
- **Root cause:** Handle-counted asset lifetimes free assets as soon as nothing references them. Temporary gaps in references unload assets that gameplay will need again.
- **Fix:** Keep a strong handle to assets that will be needed again, for example in a resource loaded at startup, so the asset stays loaded between spawns. Preload assets before gameplay needs them.
- **Signals:** temporarily become invisible; asset is reloading
- **Versions:** Bevy book asset lifetimes page.
- **Self-check (runtime):** Despawn all instances of a reused asset, then spawn one again; log asset load events and check whether the new instance is visible on its first frames. Pass when: Reused assets are not reloaded between uses and respawned instances are visible immediately.
- **Concrete settings & micro-insights:**
  - Bevy book asset lifetimes: assets are unloaded when the last handle drops; dropping handles before they are finished being used causes issues.
  - Same page: after all enemies are despawned, enemy.png is removed as unused; the next spawn reloads it and the enemy may temporarily become invisible while reloading, because rendering avoids drawing missing assets.
  - Same page: less flexible systems such as third-party plugins may panic if asset data is not available, and the asset must be loaded from disk again.
- **Trade-off:** Holding handles keeps memory in use; dropping them saves memory but risks reloads.
- **Sources:** [1](https://bevy.org/learn/book/assets/lifetimes/)
- **Linked challenges:** `pairs_with` `ch_addressables_bundle_refcount_soak`: Reference-counted asset lifetimes in Unity Addressables.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.75.

### Roblox client physics stops for distant objects, even persistent ones, because client simulation only runs in streamed areas (`fm_roblox_client_physics_stops_outside_streamed_areas`)
- **Symptom:** A distant moving platform, vehicle or physics object stops or freezes on the client until the player gets closer.
- **Failure class:** performance_memory
- **Root cause:** Streaming limits client simulation to areas that are streamed in. Distance from every replication focus suspends client physics regardless of persistence.
- **Fix:** Add a replication focus near instances that must keep simulating while far from the character, using AddReplicationFocus. Keep the number of extra foci small, because each focus adds server streaming work and too many foci raise client memory risk.
- **Signals:** only occurs in streamed areas
- **Versions:** Current Roblox creator docs streaming page.
- **Self-check (runtime):** Place a moving physics object far from the player, record its position over several seconds on the client, then add a replication focus nearby and repeat. Pass when: Objects that must simulate at a distance keep moving on the client, and the number of extra foci stays small.
- **Concrete settings & micro-insights:**
  - Roblox streaming docs: client-side physics simulation, including prediction and resimulations with server authority, only occurs in streamed areas, even for locally created instances and Persistent instances.
  - Same docs: to keep instances simulating far from the character, create an additional replication focus near them.
  - Same docs: one player with nine dynamically moving foci could generate server networking and streaming work comparable to ten players; too many foci make clients more likely to be killed by the OS for memory.
  - Same docs: assemblies stream in as complete units, and avoid moving assemblies with unnecessarily large numbers of instances.
- **Trade-off:** Extra foci keep distant physics alive but cost server work and client memory.
- **Sources:** [1](https://create.roblox.com/docs/workspace/streaming)
- **Linked challenges:** `pairs_with` `ch_roblox_streaming_waitforchild`: Roblox streaming basics and radii.; `pairs_with` `fm_roblox_adaptive_stepping_changes_simulation_stability`: Workspace settings change how Roblox physics behaves.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.78.

### Babylon.js memory grows when models are repeatedly loaded and disposed because instantiateModelsToScene duplicates skeletons that are not disposed (`fm_babylon_instantiate_models_duplicates_skeletons_leak`)
- **Symptom:** Memory and skeleton count climb as models are loaded and disposed repeatedly.
- **Failure class:** performance_memory
- **Root cause:** Instancing creates new owned resources such as skeletons. Disposing the source container does not dispose resources created by instancing.
- **Fix:** Avoid combining addAllToScene with instantiateModelsToScene unless clones are needed. Keep references to skeletons returned by instantiateModelsToScene and dispose them explicitly when the instances are removed.
- **Signals:** instantiateModelsToScene; skeletons
- **Versions:** Babylon.js forum report.
- **Self-check (measure):** Repeat load, add, instantiate and dispose of a skinned model many times; record scene.skeletons length and heap size after each cycle. Pass when: Skeleton count and memory return to baseline after each dispose cycle.
- **Concrete settings & micro-insights:**
  - Babylon.js forum thread 'Frequently Dispose AssetContainer Causes Memory Leak': repro loads a glb with LoadAssetContainerAsync every 100 ms, calls addAllToScene, then dispose.
  - A forum answer noted both addAllToScene and instantiateModelsToScene were called, and instantiateModelsToScene duplicates the skeletons as per documentation; properly disposing those skeletons stopped the growth.
- **Trade-off:** Instancing is convenient for clones but creates extra skeletons that need their own disposal.
- **Sources:** [1](https://forum.babylonjs.com/t/28563.json)
- **Linked challenges:** `pairs_with` `ch_soak_test_memory_leaks`: Soak loops reveal growth.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.75.

### three.js GPU memory grows across scene changes because internal shadow depth or distance materials are not disposed with the material (`fm_threejs_shadow_internal_depth_material_not_disposed`)
- **Symptom:** Memory stays high after disposing scenes that used shadows, across repeated scene reloads.
- **Failure class:** performance_memory
- **Root cause:** Resources created internally by the renderer are not owned by the user material, so disposing the material does not free them.
- **Fix:** Dispose geometries, materials and textures as usual, and also account for renderer-internal shadow materials; track renderer.info.memory across reloads to confirm. Treat this as a reported engine behaviour from a forum thread with a proposed fix.
- **Signals:** MeshDepthMaterial; never removed
- **Versions:** three.js forum report from December 2023 era.
- **Self-check (measure):** Load and dispose a shadow-casting scene repeatedly; record renderer.info.memory programs, geometries and textures after each cycle. Pass when: Renderer memory counts return to baseline after each dispose cycle.
- **Concrete settings & micro-insights:**
  - three.js forum thread 'Memory Leak With New Scenes': a reply identified that internal, unique depth or distance materials created for shadow map rendering under certain conditions are never removed, even if dispose is called on the actual material.
  - The existing three.js disposal guidance notes renderer.info.memory can still list internal resources that are reused rather than leaked, so compare against a baseline.
- **Trade-off:** Disabling shadows avoids the internal materials but changes lighting.
- **Sources:** [1](https://discourse.threejs.org/t/29917.json)
- **Linked challenges:** `pairs_with` `ch_threejs_dispose_gpu_memory`: General three.js disposal rules.
- **Evidence prior:** single practitioner report, validity 0.62, novelty 0.72.

### An Android draw loop capped with a millisecond interval runs at half the intended frame rate because callbacks only fire on vsync (`fm_android_choreographer_interval_gate_halves_frame_rate`)
- **Symptom:** A frame-rate cap produces a lower, uneven frame rate than the target, and a lower-power mode makes no difference.
- **Failure class:** performance_memory
- **Root cause:** Vsync callbacks arrive in discrete steps. Comparing elapsed time against a target without tolerance skips the nearest vsync and drops to a divisor of the refresh rate.
- **Fix:** Treat a frame as due when the target interval is less than half a vsync away. Measure the vsync period from the callback timestamps, for example the median of recent gaps, instead of assuming 60 Hz.
- **Signals:** 30 FPS; vsync
- **Versions:** Android Choreographer loops.
- **Self-check (measure):** Record present timestamps for several seconds on 60 Hz and 120 Hz displays and compute the delivered frame rate for each configured cap. Pass when: Delivered frame rate matches the configured cap within a small margin on each refresh rate.
- **Concrete settings & micro-insights:**
  - myandroidsolutions frame pacing post: a gate of elapsed >= 20 ms on a 60 Hz screen skips the 16.7 ms vsync and draws at 33.3 ms, giving 30 FPS; on 120 Hz the same target gives 40 FPS.
  - Same post: the fix is half a vsync of tolerance; the vsync period is measured as the median of the last 8 gaps.
  - Same post: the loop had been close to 50 FPS when driven by a coroutine delay, and moving to Choreographer quietly turned it into 30.
- **Trade-off:** Tolerance lets frames land slightly early but keeps the average at the target.
- **Sources:** [1](https://www.myandroidsolutions.com/2026/11/10/android-frame-pacing-choreographer-vsync/)
- **Linked challenges:** `pairs_with` `ch_mobile_frame_pacing_touch_latency`: Mobile frame pacing and latency.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.78.

### Wave 8 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Bevy unloads assets when the last handle drops.
- Roblox client physics only runs in streamed areas.
- Choreographer interval gates need half a vsync of tolerance.

### Wave 9 challenge nodes (4)

Merged from the Wave 9 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Static objects that should share one draw are drawn separately because their material, lightmap, scale sign or vertex count splits the batch (`fm_static_batch_split_by_material_lightmap_scale_or_limit`)
- **Symptom:** I marked all my scenery as static, but the stats still show almost one draw for every object and the game runs slowly on weaker devices.
- **Failure class:** performance_memory
- **Root cause:** A combined static batch can only hold geometry that shares every piece of render state the batch is keyed on, so any difference in material, lightmap, scale sign or shader batching tag, or passing the per-batch vertex limit, silently splits it back into separate draws.
- **Fix:** Make statically batched objects share one material asset, keep them on as few lightmaps as possible, avoid mixing mirrored (negative) scale with normal scale, keep each batch under the vertex limit, and avoid shaders tagged DisableBatching. For objects created at runtime, combine them after placing them and make sure their meshes are readable. Check the result in the Frame Debugger in Play mode or a development build, because static batching does not happen in Edit mode.
- **Signals:** Draw Static; Combined Mesh; DisableBatching; static batching not working
- **Versions:** Unity 6.0, 6.3 and 6.6, Built-in Render Pipeline and URP.
  - Variant (unity): Share one material asset, reduce lightmap count (larger Max Lightmap Size or lower Lightmap Resolution), avoid mixed scale signs, keep meshes readable for StaticBatchingUtility.Combine on runtime-generated objects, and turn static batching off when the GPU Resident Drawer is enabled.
- **Self-check (runtime):** In Play mode or a development build, enable the Frame Debugger and count draws named Draw Static or Combined Mesh against the number of Batching Static renderers; for objects drawn separately, compare material, lightmap and lossy scale sign, and check shader DisableBatching tags and mesh readability for runtime combines. Pass when: Static renderers that share a material and lightmap appear as Draw Static or Combined Mesh draws, and no batch is split by an unintended material copy, lightmap split or negative scale.
- **Concrete settings & micro-insights:**
  - Unity Support (Unity 6.0, 6.3 and 6.6, Built-in and URP): static batches split when GameObjects use different materials or lightmaps, when a batch reaches 64,000 vertices, and between objects with positive and negative scale; two materials that look identical still count as different materials.
  - Same article: a GameObject is not batched at all if it is not marked Batching Static, its mesh is not readable when using StaticBatchingUtility.Combine, its Mesh Renderer is disabled, its mesh has 0 vertices, or its shader has the "DisableBatching" = "True" tag.
  - Same article: static batching happens when the scene is built or when StaticBatchingUtility.Combine is called, not in Edit mode; batched draws are named Draw Static or Combined Mesh in the Frame Debugger.
  - Unity Support on baked lighting: if the bake spreads objects across several lightmaps, each lightmap needs its own draw call, and with very small lightmaps every object can end up in its own draw call; raising Max Lightmap Size or lowering Lightmap Resolution reduces the count.
  - Unity Support on high batch counts: in URP and HDRP, static batching actively conflicts with the GPU Resident Drawer and inflates GPU memory by duplicating mesh data, so disable static batching when the GPU Resident Drawer is used.
  - Unity manual on runtime batching: static batching uses extra CPU memory to store combined meshes even when the meshes are the same, so marking trees static in a dense forest can have a large impact on memory; after combining readable meshes, Mesh.UploadMeshData with markNoLongerReadable can drop the CPU copy.
  - Unity manual: only the whole batch can be moved, rotated or scaled at runtime, not the individual meshes.
- **Trade-off:** Static batching trades memory for fewer draw calls, and in URP or HDRP it conflicts with the GPU Resident Drawer; larger lightmaps save draw calls but use more memory.
- **Sources:** [1](https://support.unity.com/hc/en-us/articles/213143506-Why-is-my-static-batching-breaking-or-not-working-as-expected) [2](https://support.unity.com/hc/en-us/articles/209686126-I-have-baked-lighting-in-my-scene-but-I-still-have-more-draw-calls-than-predicted) [3](https://support.unity.com/hc/en-us/articles/207061413-Why-are-my-batches-draw-calls-so-high-What-does-that-mean) [4](https://docs.unity3d.com/6000.4/Documentation/Manual/static-batching-enable.html)
- **Linked challenges:** `same_root_cause` `ch_unity_dynamic_batching_limits`: Dynamic batching also refuses to mix negative and positive scale.; `fix_conflicts_with` `fm_gpu_resident_drawer_excludes_incompatible_renderers`: Enabling static batching while the GPU Resident Drawer is on is unsupported and duplicates mesh data in memory; pick one path per pipeline.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.7.

### Draw calls stay high after enabling the GPU Resident Drawer because some renderers are silently excluded from it (`fm_gpu_resident_drawer_excludes_incompatible_renderers`)
- **Symptom:** I turned on the new GPU drawing option that should make lots of objects cheaper, but the draw count barely changed.
- **Failure class:** performance_memory
- **Root cause:** A GPU-driven instancing path accepts only renderers whose state it can store and cull on the GPU; any per-renderer feature outside that contract pushes the renderer back to a per-draw CPU path without an error.
- **Fix:** Find the excluded renderers and the recorded reason in the Rendering Profiler module (GRD coverage row) or the Frame Debugger's GRD Exclusion Cause, fix that reason, then check the renderer again because Unity reports only the first reason that applies. Remove per-renderer property blocks and render callbacks, reset sorting, use DOTS-instancing shaders, and keep BatchRendererGroup shader variants.
- **Signals:** GRD Exclusion Cause; Shader does not support DOTS_INSTANCING_ON; Unsupported MaterialPropertyBlock properties; Renderer uses custom render callback
- **Versions:** GPU Resident Drawer added in Unity 6.0; URP and HDRP.
  - Variant (unity): Inspect GRD exclusion reasons, fix the first reported reason, re-check, keep BatchRendererGroup Variants at Keep All, and disable static batching while the GPU Resident Drawer is on.
- **Self-check (runtime):** With the GPU Resident Drawer enabled, run the scene in Play mode or a development build, read the Rendering Profiler GRD coverage and exclusion reasons (or the Frame Debugger GRD Exclusion Cause), and list renderers excluded for reasons other than inactive or disabled. Pass when: No visible Mesh Renderer is excluded from the GPU Resident Drawer for a fixable reason, and coverage does not drop after scene changes.
- **Concrete settings & micro-insights:**
  - Unity GPU Resident Drawer exclusion reference: when a renderer is not compatible, Unity excludes it and draws it with the SRP Batcher or the standard rendering path instead; excluded renderers can increase the number of draw calls.
  - Same page: Unity records only the first reason that applies to each renderer, so after resolving a reason the renderer must be checked again.
  - Exclusion reasons listed: LODGroup Animate Cross-fading enabled; unsupported MaterialPropertyBlock properties; a MonoBehaviour implementing OnWillRenderObject, OnBecameVisible or OnBecameInvisible; non-default sortingLayerID or sortingOrder; Light Probes set to Use Proxy Volume; Blend Probes with a custom Anchor Override; Enlighten realtime GI vertex streams; shader without a DOTS_INSTANCING_ON variant; more than 128 material slots; a Disallow GPU Driven Rendering component on the object or a parent; renderer visibility controlled by animation; TextMesh renderer.
  - Unity Support on high batch counts: enabling the GPU Resident Drawer requires BatchRendererGroup Variants set to Keep All in Graphics shader stripping, SRP Batcher enabled, and Forward+ on the Universal Renderer; static batching must be disabled because it is incompatible.
  - Unity compatibility page: a compatible object does not move between one camera finishing and another camera starting, does not use MaterialPropertyBlock, and has no per-instance callback such as OnRenderObject.
- **Trade-off:** Making renderers compatible can mean dropping per-object property blocks, cross-fade LOD transitions or custom sorting, which may change visuals.
- **Sources:** [1](https://docs.unity3d.com/7000.0/Documentation/Manual/urp/gpu-resident-drawer-exclusion-reasons-reference.html) [2](https://docs.unity3d.com/6000.4/Documentation/Manual/urp/make-object-compatible-gpu-rendering.html) [3](https://support.unity.com/hc/en-us/articles/207061413-Why-are-my-batches-draw-calls-so-high-What-does-that-mean)
- **Linked challenges:** `same_root_cause` `ch_unity_materialpropertyblock_srp_batcher`: MaterialPropertyBlock also ejects renderers from the SRP Batcher.; `fix_conflicts_with` `ch_unity_dynamic_batching_limits`: Static batching conflicts with the GPU Resident Drawer, so batching choices have to be made together.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.78.

### Frame rate drops more and more as the scene fills up because scripts search the whole scene for objects every frame (`fm_scene_search_by_type_repeated_every_frame`)
- **Symptom:** The game runs fine at the start, but as more enemies and items appear it gets slower and slower, even though each one is simple.
- **Failure class:** performance_memory
- **Root cause:** A lookup that scans every loaded object costs time proportional to the scene size each time it runs, so repeating it every frame turns linear scene growth into a growing per-frame cost.
- **Fix:** Do not search the scene by type every frame. Keep a registry: objects add themselves to a list or manager when they spawn and remove themselves when they are destroyed or pooled, and systems iterate that list. If a search is unavoidable, run it rarely and use the unsorted find mode.
- **Signals:** FindObjectsOfType; FindObjectsByType; This function is very slow
- **Versions:** FindObjectsOfType deprecated in favour of FindObjectsByType in Unity 6.
  - Variant (unity): Replace per-frame FindObjectsOfType or FindObjectsByType calls with a spawn/despawn registry; if a search is needed, use FindObjectsByType with FindObjectsSortMode.None and call it rarely.
- **Self-check (static):** Scan gameplay scripts for FindObjectsOfType, FindObjectsByType, FindObjectsOfTypeAll, FindGameObjectsWithTag or equivalent scene-wide searches inside Update, FixedUpdate, LateUpdate or per-frame callbacks; then run a count ramp (for example 10, 100, 500 spawned objects) and record frame time at each step. Pass when: No scene-wide search runs every frame, and frame time grows roughly in proportion to object count rather than faster.
- **Concrete settings & micro-insights:**
  - Unity Scripting API, FindObjectsOfType (Unity 6.6 docs): this function is very slow and it is not recommended to use it every frame; in most cases the singleton pattern can be used instead.
  - Same page: FindObjectsOfType is deprecated in favour of FindObjectsByType, which lets the caller decide whether results are sorted; FindObjectsOfType sorts results by InstanceID, and FindObjectsSortMode.None is considerably faster.
  - Same page: it does not return assets or objects with HideFlags.DontSave, and objects on inactive GameObjects are included only if includeInactive is true.
- **Trade-off:** A registry must be kept correct when objects are pooled, disabled or destroyed, or it returns stale entries.
- **Sources:** [1](https://docs.unity.com/en-us/engine/6000.6/script-reference/unityengine/object/findobjectsoftype)
- **Linked challenges:** `same_root_cause` `ch_horde_spatial_grid_data_layout`: Both are per-frame costs that grow faster than the object count in crowd scenes.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.62.

### A performance test says the game is slow or fine for the wrong reason because the measurement includes waiting, editor work or profiling overhead (`fm_performance_reading_distorted_by_waits_editor_or_instrumentation`)
- **Symptom:** The performance numbers keep changing depending on where I test, and a fix that looked good in the editor still stutters on the real device.
- **Failure class:** performance_memory
- **Root cause:** A measured frame time is the sum of work, deliberate waits and the cost of the measuring setup, so readings taken with different waits, editor overhead, instrumentation or dynamic resolution are not comparable and can hide or invent problems.
- **Fix:** Measure in a development build on the target device, separate waiting samples (WaitForTargetFPS, Gfx.WaitForPresentOnGfxThread, WaitForLastPresent) from work, and do not compare Deep Profile captures with normal captures. Treat GPU timings as indicators, not exact costs, on OpenGL ES and tile-based GPUs. Record whether dynamic resolution or an upscaler was active and at what render scale.
- **Signals:** WaitForTargetFPS; Gfx.WaitForPresentOnGfxThread; WaitForLastPresent; EditorLoop; Deep Profile
  - Variant (unity): Profile a development build on the target device, read waits as named samples in Timeline view, avoid comparing Deep Profile sessions, and treat FrameTimingManager GPU time cautiously on OpenGL ES and tile-based GPUs.
  - Variant (unreal): Check the upscaler or dynamic resolution state and render scale, and disable VSync and FPS limits while investigating CPU or GPU bottlenecks.
  - Variant (roblox): Treat Studio Scene Analysis triangle and draw-call counts as relative; confirm on the target phone or tablet.
- **Self-check (measure):** Record the test conditions with every performance capture: build type (Editor, development, release), device, VSync and frame cap, Deep Profile state, graphics API, and dynamic resolution or render scale. In the capture, subtract named wait samples from frame time before judging CPU cost, and reject comparisons between captures whose conditions differ. Pass when: Every performance verdict comes from a development or release build on the target device with waits separated from work, profiling instrumentation off, and render scale recorded.
- **Concrete settings & micro-insights:**
  - Unity Support (Unity 6.0, 6.3, 6.6): WaitForTargetFPS is time spent waiting to match Application.targetFrameRate and is not a performance problem; Gfx.WaitForPresentOnGfxThread means the render thread was still waiting for the GPU to present the previous frame; profile a development build on the target device rather than in the Editor, where EditorLoop also takes time.
  - Unity Deep Profiling docs: Instrument Everything disables precompiled code and inlining for all managed code for the rest of the session, even after it is turned off.
  - Unity Frame Timing Manager docs: it might decrease GPU performance when recording on OpenGL ES, so it cannot produce an accurate measurement there; results arrive with a four-frame delay.
  - Same page: on tile-based deferred rendering GPUs such as Metal on Apple devices, the reported GPU time might be larger than the reported frame time when the GPU defers phases.
  - Unreal optimization tools guide (community): dynamic resolution can be silently enabled, so the game runs OK while actually rendering at 50% upscaling and barely holding 30 FPS; disable VSync and FPS limits when investigating bottlenecks.
  - Roblox Scene Analysis docs: triangle and draw-call statistics in Studio do not necessarily match what players see on their devices, because scaling can differ dramatically between a development PC and a mid-range phone.
- **Trade-off:** Deep Profile finds uninstrumented managed calls but changes timings; turning off VSync shows true cost but changes how the game feels.
- **Sources:** [1](https://support.unity.com/hc/en-us/articles/208167236-Why-is-my-Overhead-so-high-What-does-that-mean) [2](https://docs.unity.com/en-us/engine/7000.0/manual/analysis/profiler/deep-profiling) [3](https://docs.unity3d.com/Manual/frame-timing-manager.html) [4](https://raw.githubusercontent.com/GameDevGrzesiek/OptimizationBible/main/UnrealEngineTools.md) [5](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/performance-optimization/scene-analysis.md)
- **Linked challenges:** `same_root_cause` `ch_roblox_average_fps_hides_hitch`: Both are measurement choices that hide the real frame cost.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.68.

### Wave 9 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Static batches split on different materials, different lightmaps, mixed scale signs, the DisableBatching tag or the vertex limit; check in the Frame Debugger in Play mode.
- The GPU Resident Drawer silently excludes incompatible renderers; read its exclusion reasons and re-check after each fix.
- Record build type, device, VSync, profiling instrumentation and render scale with every performance measurement.

### Wave 11 challenge nodes (2)

Merged from the Wave 11 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### An iOS game closes without an error when its memory footprint passes the device limit, and Unity's own counters underreport that footprint (`fm_ios_memory_footprint_exceeds_limit_without_exception`)
- **Symptom:** My game suddenly closes on my iPhone after a while, with no error message.
- **Failure class:** performance_memory
- **Root cause:** The operating system enforces a memory limit on the process footprint, which includes native and driver memory outside the engine's own accounting. Exceeding it ends the process without an engine-level error.
- **Fix:** iOS terminates an app whose memory footprint exceeds a device-dependent limit, without a C# exception or a crash in game code. The footprint includes memory Unity does not track itself, such as native plugins, the graphics driver and system frameworks, so Unity allocation counters read lower than iOS. Track the System Used Memory profiler counter with ProfilerRecorder, which works in release builds and matches the memory Xcode shows, respond to memory warnings by freeing resources, and optionally read remaining headroom with os_proc_available_memory from a native plugin. Test on a device, because the iOS Simulator has no memory limit and os_proc_available_memory returns 0 there.
- **Signals:** memory footprint; System Used Memory; os_proc_available_memory; terminated
- **Versions:** Unity 6.0 and later on iOS.
  - Variant (unity): Track System Used Memory with ProfilerRecorder, free resources on memory warnings, and query os_proc_available_memory on device.
- **Self-check (measure):** Run the game on the lowest-memory supported iOS device through every scene, log the System Used Memory counter, and check device logs for memory terminations. Confirm the test is on a device, not the simulator. Pass when: The game completes every scene on the lowest-memory supported device without termination, and peak footprint stays below the device limit with margin.
- **Concrete settings & micro-insights:**
  - Unity Support article (updated November 2026, Unity 6.0 and later, iOS): iOS terminates an app that uses more memory than the device allows, without a C# exception or a crash in your code, and the limit depends on the device.
  - Same article: iOS measures the app's memory footprint, which includes memory Unity does not track itself, such as native plugins, the graphics driver and system frameworks, so Unity's own allocation counters show less than iOS does.
  - Same article: Unity reports the footprint through the System Used Memory profiler counter, read with ProfilerRecorder, which also works in non-development builds.
  - Same article: a native plugin can call task_info for phys_footprint and os_proc_available_memory for the remaining headroom; in the iOS Simulator os_proc_available_memory returns 0 because the Simulator has no memory limit.
- **Trade-off:** Tracking footprint and freeing resources on warnings adds monitoring code, but prevents silent terminations on lower-memory devices.
- **Sources:** [1](https://support.unity.com/hc/en-us/articles/115000172606-How-can-I-track-my-app-s-memory-use-at-runtime-on-iOS)
- **Linked challenges:** `same_root_cause` `fm_android_memory_limiter_background_kill`: Both are operating-system memory limits that end a mobile game without an engine error.; `pairs_with` `ch_roblox_mobile_memory_oom`: Both concern mobile memory limits that differ from what the editor or Studio shows.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### Memory grows each time Phaser scenes switch because a stopped scene stays in the Scene Manager until it is removed (`fm_phaser_stopped_scene_stays_in_memory`)
- **Symptom:** My browser game uses more and more memory every time I go back and forth between levels.
- **Failure class:** performance_memory
- **Root cause:** A scene lifecycle that stops a scene keeps it registered and alive for reuse. Repeatedly stopping scenes without removing them retains their objects, so memory grows with each switch.
- **Fix:** Stopping a Phaser scene shuts it down but keeps the scene in the Scene Manager so it can be started again. If a stopped scene is not needed again in its current state, remove it with the Scene Manager's remove, and add it again before starting it later. Measure memory after forcing garbage collection, because collection is lazy and snapshots taken before it still show freed objects.
- **Signals:** memory buildup whenever I switch back and forth between two scenes; scene.start; Removing the stopped scene
- **Versions:** Reported October 2025.
  - Variant (phaser): Remove stopped scenes that are not reused, and add them again before starting them later.
- **Self-check (measure):** Switch back and forth between scenes several times in a browser, force garbage collection, and compare heap snapshots after each round trip. Pass when: Heap size returns to a stable level after repeated scene switches once stopped scenes that are not reused are removed.
- **Concrete settings & micro-insights:**
  - Phaser forum thread (October 2025, solved by the poster): switching back and forth between scenes with scene.start, which stops the scene that was running, gained around 8 MB each round trip, while all assets together were around 2.5 MB; properties were already nulled on shutdown.
  - Poster's solution: removing the stopped scene freed the memory; afterwards the scene has to be added again so it can be started.
  - Poster: after removal, forcing garbage collection and taking a snapshot showed a constant 16 MB after each scene switch; the garbage collector is lazy.
- **Trade-off:** Removing scenes frees memory but loses any state kept on the scene object, and the scene must be added again before it can start.
- **Sources:** [1](https://phaser.discourse.group/t/scene-start-stop-memory-leak/15496)
- **Linked challenges:** `same_root_cause` `fm_scene_restart_duplicates_long_lived_listeners`: Both are Phaser scene lifecycle leftovers; here the leftover is the stopped scene itself rather than its listeners.
- **Evidence prior:** single practitioner report, validity 0.62, novelty 0.6.

### Wave 11 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Track the iOS memory footprint, not only engine allocation counters.

### Wave 12 challenge nodes (4)

Merged from the Wave 12 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A Bevy 2D game crashes at startup when two cameras drawing to the same target use different MSAA settings (`fm_bevy_2d_cameras_different_msaa_share_depth_texture`)
- **Symptom:** My game closes right after starting once I add a second 2D camera with anti-aliasing set differently.
- **Failure class:** rendering_animation
- **Root cause:** A render pass and its depth attachment must use the same sample count. A cache keyed without the sample count hands a later camera a depth texture built for a different count.
- **Fix:** Update Bevy to a version that keys the 2D depth texture cache by both render target and MSAA sample count (merged September 2026). Before the fix, the 2D depth texture cache was keyed only by render target, so the second camera reused a depth texture created with the first camera's sample count, and the mismatch raised a render validation error. As a workaround on older versions, give both cameras the same Msaa value.
- **Signals:** Caught rendering error: Validation Error; Msaa; prepare_core_2d_depth_textures
- **Versions:** Bevy 0.19.1; fixed by merged PR 25732 (September 2026).
- **Self-check (build):** Start the game with two Camera2d entities on the same window, one with Msaa::Off and one with Msaa::Sample4, and watch the log. Pass when: The game starts and renders without render validation errors.
- **Concrete settings & micro-insights:**
  - Bevy issue 25501 (Bevy 0.19.1, fixed by merged PR 25732): two cameras with distinct Msaa settings crashed at startup with rendering validation errors.
  - Merged PR: prepare_core_2d_depth_textures cached the depth texture keyed only by render target, so the second camera reused the first camera's depth texture with the first camera's sample count.
  - Merged PR: the fix keys the cache by (camera.target, msaa), mirroring prepare_core_3d_depth_textures, which already did so; a mixed_msaa test scene with Msaa::Off and Msaa::Sample4 reproduced the failure.
- **Trade-off:** Separate depth textures per sample count use a little more memory.
- **Sources:** [1](https://github.com/bevyengine/bevy/issues/25501)
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.62.

### A Bevy web build in Firefox slows from 60 fps toward the low teens after the tab or window loses and regains focus (`fm_bevy_wasm_firefox_slows_after_refocus`)
- **Symptom:** My browser game runs smoothly until I click away and come back; then it gets slower and slower.
- **Failure class:** performance_memory
- **Root cause:** An event loop keeps the scheduling mode last set for it. If returning to continuous updates does not reset that mode, the loop keeps waiting between frames and the frame rate drops.
- **Fix:** Update Bevy to a version that restores the winit control flow when the game returns to continuous updates (merged March 2024). The event loop starts in a wait mode, reactive update modes switch it to wait-until, and switching back to continuous updates left it stuck at the last wait-until. On older versions, keeping continuous updates while unfocused avoids the slowdown.
- **Signals:** ControlFlow::WaitUntil; unfocused_mode; closure invoked recursively or after being dropped
- **Versions:** Bevy 0.13; fixed by merged PR 12239 (March 2024).
- **Self-check (measure):** In Firefox, load the web build, record fps for 30 seconds, switch to another tab and back, and record fps again for 30 seconds. Pass when: Frame rate after refocus stays within a few fps of the starting frame rate.
- **Concrete settings & micro-insights:**
  - Bevy issue 12126 (Bevy 0.13, Firefox on Windows 10 and macOS 13, fixed by merged PR 12239): frame rate started at a stable 60 fps and fell into the lower teens after the window lost and regained focus; it did not happen in Chrome.
  - Merged PR: the winit event loop starts as ControlFlow::Wait; reactive update modes set ControlFlow::WaitUntil, and returning to UpdateMode::Continuous left the loop stuck at the last WaitUntil.
  - Merged PR notes the fix addresses the performance bug, not the console error spam coming from winit.
- **Trade-off:** Continuous updates while unfocused use more CPU in the background.
- **Sources:** [1](https://github.com/bevyengine/bevy/issues/12126)
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### Destroying entities with mesh colliders in PlayCanvas leaks memory (`fm_playcanvas_mesh_collider_not_released_on_destroy`)
- **Symptom:** My web game uses more and more memory as levels with mesh colliders are loaded and unloaded.
- **Failure class:** performance_memory
- **Root cause:** Physics shapes allocated by the physics library are not garbage collected by the browser. If component removal does not free them, each destroyed collider leaks.
- **Fix:** Update PlayCanvas to a version that destroys mesh collision shapes when the collision component is removed (merged May 2023). On older versions, avoid repeatedly creating and destroying mesh colliders, or reuse them.
- **Signals:** mesh collider; memory leak
- **Versions:** Fixed by merged PR 5106 (May 2023).
- **Self-check (measure):** Load and unload a level with mesh colliders several times and record memory after each cycle. Pass when: Memory returns to a stable level after each unload.
- **Concrete settings & micro-insights:**
  - PlayCanvas issue 4267 (fixed by merged PR 5106): memory leak when a mesh collider is used and the entity is destroyed.
  - Merged PR 5106: fix memory leak on mesh collider destroy by adding a destroyShape path in the collision system.
- **Trade-off:** Reusing colliders avoids leaks on old versions but complicates level cleanup.
- **Sources:** [1](https://github.com/playcanvas/engine/issues/4267)
- **Linked challenges:** `same_root_cause` `ch_threejs_dispose_gpu_memory`: Both leak because engine-owned native or GPU resources are not released on destroy.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.62.

### A canvas game gets slower and slower over time because drawing calls keep adding to the same path (`fm_canvas_path_grows_without_beginpath`)
- **Symptom:** My canvas game starts fast but gets slower the longer it runs.
- **Failure class:** performance_memory
- **Root cause:** Canvas path commands append to a current path that persists until it is reset. If it is never reset, the path grows every frame and drawing cost grows with it.
- **Fix:** Call beginPath before building a new path with rect, arc, lineTo and similar commands, unless you intentionally extend the current path. Without it, each frame adds to the existing path, so every stroke or fill redraws all earlier shapes.
- **Signals:** beginPath; rect
- **Versions:** HTML canvas 2D.
- **Self-check (measure):** Record frame time at the start and after several minutes of play, and search drawing code for path commands without beginPath. Pass when: Frame time stays stable over long sessions.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 120224 (JavaScript canvas, accepted answer): performance slowly degraded over time.
  - Accepted answer: rect was used for bar backgrounds without beginPath, so the rectangles piled up and drawing got slower each frame.
  - Accepted answer: path commands build the current path, and without beginPath the next frame resumes building it.
- **Trade-off:** None significant; beginPath is cheap.
- **Sources:** [1](https://gamedev.stackexchange.com/q/120224)
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Wave 12 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Key 2D depth texture caches by target and MSAA sample count.

### Wave 13 challenge nodes (5)

Merged from the Wave 13 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### An Armory3D game slowly runs out of memory when physics objects are set up with Blender rigid body settings instead of Armory rigid body nodes (`fm_armory_blender_rigid_body_setup_leaks_memory`)
- **Symptom:** If I leave my game running, memory keeps climbing until it crashes.
- **Failure class:** performance_memory
- **Root cause:** Physics setup meant for Blender playback is not the runtime physics path Armory uses, and mixing the two can leave resources that grow over time.
- **Fix:** In Armory3D, configure physics with the Armory rigid body logic nodes rather than Blender built-in rigid body settings, which the reporter found caused memory to grow until the game ran out of memory. The Armory rigid body nodes also differ in behavior, for example needing continuous collision detection enabled for correct bouncing.
- **Signals:** out of memory
- **Versions:** Armory3D forum report.
- **Self-check (measure):** Leave the game running idle for an extended period and record memory use over time. Pass when: Memory stays stable over the idle run.
- **Concrete settings & micro-insights:**
  - Armory forum thread: a billiards game showed memory climbing until an out-of-memory crash, even while idle.
  - Solution by the reporter: using the rigid body nodes in Armory3D for setup stopped the leak; Blender built-in rigid body physics caused it.
  - A reply noted Armory rigid body nodes include angular friction but lack interpolation, and need CCD enabled to handle bouncing correctly.
- **Trade-off:** Armory nodes are the supported path but differ slightly from Blender physics settings.
- **Sources:** [1](https://forums.armory3d.org/t/does-armory3d-s-physics-engine-have-a-memory-leak-issue-has-it-been-fixed-now/6022)
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A canvas tile game runs slowly because it redraws every tile of every layer each frame (`fm_canvas_redraws_every_tile_each_frame`)
- **Symptom:** My browser tile game is slow even though the map is not large.
- **Failure class:** performance_memory
- **Root cause:** Per-tile draw calls scale with map area times layers, while the visible area is bounded by the screen.
- **Fix:** Count draw calls: a 100 by 100 map with two layers is 20,000 tile draws per frame if everything is redrawn. Draw only tiles visible to the camera, then combine the visible tiles into fewer draw calls, for example by caching static layers to an offscreen canvas.
- **Signals:** drawImage
- **Versions:** HTML5 canvas.
- **Self-check (measure):** Count tile draw calls per frame and measure frame time with the whole map drawn versus only visible tiles. Pass when: Draw calls per frame stay near the number of visible tiles, and frame time meets the target.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 189394 (canvas tile game, accepted answer): a 100x100 map with two layers still means 20,000 draw calls per frame.
  - Accepted answer: draw only tiles visible to the camera, limiting the view so no more than a few hundred tiles show at once, then group the visible tiles into one big draw call.
- **Trade-off:** Culling needs a visibility query, and cached layers must be redrawn when tiles change.
- **Sources:** [1](https://gamedev.stackexchange.com/q/189394)
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A three.js instanced mesh with 508 or more instances does not render on older iOS when the WebGPU renderer falls back to WebGL2, because the instance uniform buffer was assumed to be 64 KB (`fm_threejs_instanced_mesh_missing_above_ubo_limit`)
- **Symptom:** My instanced centerpiece is missing on an older iPhone, with no error.
- **Failure class:** rendering_animation
- **Root cause:** A fallback threshold based on a larger buffer than the platform guarantees keeps data in a buffer that cannot hold it, so the draw produces nothing.
- **Fix:** The WebGPU renderer tries to store instance data in a uniform buffer and falls back to a matrix attribute when the data exceeds the uniform buffer limit. The guaranteed WebGL2 uniform buffer size is 16 KB, not 64 KB, so the fallback decision was wrong, and a dynamic-usage check could also skip updating instance data. Update three.js to a version that uses the 16 KB limit and the corrected update check.
- **Signals:** Instanced mesh fails
- **Versions:** three.js WebGPURenderer before PR 32615, merged December 2025; reported on iOS 16.2.
- **Self-check (runtime):** Render instanced meshes with 507 and 508 or more instances on a WebGL2 fallback path, including older iOS. Pass when: Both counts render.
- **Concrete settings & micro-insights:**
  - three.js issue 32597: an instanced mesh with more than 507 instances did not render on iOS 16.2 with the WebGPU renderer WebGL2 fallback, and no error was shown.
  - Fixed by merged PR 32615 (December 2025): the guaranteed UBO size in WebGL 2 is 16 KB, not 64 KB, and the dynamic draw usage check prevented an instance data update.
- **Trade-off:** Falling back to attributes earlier uses attribute slots but works within the smaller uniform limit.
- **Sources:** [1](https://github.com/mrdoob/three.js/issues/32597)
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### Repeatedly clearing and redrawing PixiJS Graphics leaks WebGL buffers (`fm_pixi_graphics_redraw_leaks_webgl_buffers`)
- **Symptom:** Memory keeps growing while I redraw shapes every frame.
- **Failure class:** performance_memory
- **Root cause:** Redraw rebuilds GPU buffers. If the previous buffers are not released or pooled, memory grows with each redraw.
- **Fix:** In affected PixiJS 8 versions after 8.9.2, clearing and redrawing a Graphics object allocated new WebGL buffers without releasing the old ones. Update to a version that cleans up renderer systems on destroy, and destroy graphics that are no longer used.
- **Signals:** Memory leak regression in PIXI.Graphics
- **Versions:** PixiJS after 8.9.2, fixed by PR 11581 merged September 2025.
- **Self-check (measure):** Clear and redraw a Graphics object thousands of times and record GPU or heap memory. Pass when: Memory stays stable across repeated redraws.
- **Concrete settings & micro-insights:**
  - PixiJS issue 11550: repeatedly clearing and redrawing Graphics, for example with quadratic curves, allocated new WebGL buffers that were not deallocated; the leak was a regression after 8.9.2.
  - Fixed by merged PR 11581 (September 2025): adds cleanup of pools and caches, a full cleanup option on renderer destroy, and destroy callbacks on instruction pipes.
- **Trade-off:** Full cleanup is more expensive and is meant for teardown.
- **Sources:** [1](https://github.com/pixijs/pixijs/issues/11550)
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### WebGPU rendering creates hundreds of bind group layouts because equivalent layouts are not reused (`fm_threejs_bind_group_layout_cache_misses_equivalent_layouts`)
- **Symptom:** Memory and layout counts grow even after meshes, materials and textures are disposed.
- **Failure class:** performance_memory
- **Root cause:** If equivalent GPU layout objects are created separately, their count grows with materials and passes instead of with distinct layouts.
- **Fix:** Reuse bind group layouts by a key built from the binding layout entries, so equivalent layouts share one object. Update three.js to a version with the improved bind group layout cache.
- **Signals:** Bind Group Layouts
- **Versions:** three.js before PR 32249, merged December 2025.
- **Self-check (measure):** Load a scene with many similar materials and count bind group layouts before and after disposal. Pass when: Equivalent layouts are shared, and the layout count stays small.
- **Concrete settings & micro-insights:**
  - three.js issue 32409: disposing geometry, materials and textures did not release renderer objects created behind the scenes, including render objects from override materials and passes.
  - Merged PR 32249 (December 2025) improved the bind group layout cache by keying layouts from binding entries; a toon materials example went from 440 bind group layouts to 4.
- **Trade-off:** Cache keys must include every layout difference, or unrelated layouts could be reused.
- **Sources:** [1](https://github.com/mrdoob/three.js/issues/32409)
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

## Subdomain Synopses & Meta-Thoughts

Category-level synthesis written by the subdomain leads and domain stewards over the Wave 4 worker findings. Each synopsis explains the recurring mechanism behind a group of challenges; each meta-thought records the design principle or process lesson that follows. Hypotheses are labelled and remain untested until a playtest or field report confirms them.

### D13.3 Mobile PSO and shader compilation hitching

**Nodes:** `ch_metal_binary_archive_gpu_os_match`, `ch_unity_graphics_state_collection_warmup`, `ch_unity_pso_warmup_pacing_thermal`, `ch_godot_vulkan_pipeline_cache_truncated_save`, `ch_vulkan_pipeline_cache_uuid_driver_update`

First-use hitches on Metal and Vulkan are pipeline-state problems, not just shader-variant problems. A PSO includes the shader variant plus blend, depth/stencil, vertex layout and render target formats, so ShaderVariantCollection.WarmUp is fully supported only on DX11 and OpenGL; on DX12, Vulkan and Metal the driver may still stall if layout or render target differs. Unity recommends GraphicsStateCollection, stored per runtime platform, graphics device and quality level, and an iOS report said the collection stopped helping after later builds until it was recaptured after even slight shader changes. Creating hundreds of PSOs at once can thermally throttle a phone before gameplay, and a blocked launch can hit an Android ANR, documented for example as 5 seconds for an input event, or an iOS watchdog termination with exception code 0x8badf00d. Metal binary archives are reusable only on the same GPU and OS build. Fortnite, with over 11,000 PSOs, cut pipeline build time from 1 minute 26 seconds to 3 seconds by pre-seeding an archive harvested from 1,700 PSOs. Apple notes archives keep a Metal IR slice and may invalidate GPU binaries after an OS upgrade. Godot issue 125523 found a Vulkan pipeline cache rejected every launch when it was saved mid-compile, stretching startup from 14 seconds to 23 seconds on Android 17 Adreno 710, and also on an RTX 3080. Zeux documents that a stale pipeline-cache UUID after a driver update can crash vkCreatePipelineCache on some drivers.

**Meta-thought:** Warm-up advice fails when it names the shader but not the pipeline state, the device, or the moment the cache is written. The useful test is whether the exact draw state was created before gameplay, and whether the saved cache is still valid for this GPU, driver and OS. A cache that is present on disk is not evidence that it was accepted.

### D13.3 Godot ubershaders, shader baking and pipeline precompilation

**Nodes:** `ch_godot_ubershader_pipeline_precompilation`, `ch_godot_shader_baker_startup_only`, `ch_godot_refraction_first_use_pipeline`, `ch_godot_canvas_2d_pipeline_not_precompiled`, `ch_godot_compatibility_shader_compile_stall`

Godot ubershaders and pipeline precompilation apply to Forward+ and Mobile only, because they need Vulkan, Direct3D 12 or Metal. PR 90400 lets a loading-time ubershader draw while specialized pipelines compile in the background. Feature detection cut TPS demo precompilation from 650+ pipelines to about 300 and roughly doubled that demo's initial load, still without draw-time pipeline stutters. The old Forward+ cache structure was about 160 KB of pointers per material. Testing requires disabling the pipeline cache and deleting the driver cache, on Windows NVIDIA under %LocalAppData%/NVIDIA/GLCache. The shader baker in 4.5 bakes an intermediate format and shortens startup: a 32-thread D3D12 project went from over a minute to about 2 seconds, and Metal AIR baking went from about 7+ seconds to about 2 to 2.5 seconds. Docs say baking generally does not resolve runtime pipeline stutter, and it is unavailable on Compatibility, web and --headless. Refraction stuttered on first visibility on a Galaxy S10e; PR 105175 sets pipeline state when the material is assigned and allocates screen textures up front. Canvas compilations are still counted at 2D draw time, and canvas ubershaders were left disabled. Compatibility compiles shaders on the rendering thread; one M1 report measured about 2 seconds for the simplest CanvasItem shader, and PR 87553 improved that path.

**Meta-thought:** Godot splits startup conversion, load-time precompilation and draw-time specialization. A fix for one stage is often reported as a fix for stutter in general. Compatibility and 2D canvas draws remain the gaps: web cannot use ubershaders, and 2D pipelines can still compile when first drawn.

### D13.1 Frame time versus FPS, 1% low and 0.1% low

**Nodes:** `ch_presentmon_percentile_direction`, `ch_one_percent_low_metric_definitions`, `ch_android_p90_p99_frame_stability`, `ch_roblox_average_fps_hides_hitch`

Average FPS hides hitches. Roblox MicroProfiler docs use 16.67 ms as the 60 FPS budget and the example of 59 frames at 10 ms plus one frame at 410 ms, which still averages 60 FPS but stutters. PresentMon 2.0 defines the 1st percentile as the value at or below which 1% of samples fall, so 1% FPS is the slow tail while 1% frame time is the fast tail; the slow frame-time tail is the 99th percentile. CapFrameX notes percentiles count frames, not time: in a 20 second recording with P1 at 45 fps, four 500 ms outliers mean at least 10% of the time was below 45 fps. A 0.1% metric needs more than 1000 frames so at least 2 or 3 frames remain in the tail. 1% low is not one definition: the average of the lowest 1% is lower than the 1st percentile, and CapFrameX also offers a time integral low. Android treats P90 as the consistency baseline and P99 as the stutter indicator. Its unstable example keeps average 60 FPS while P99 falls to 15 FPS, about 66.6 ms, attributed to shader compilation or asset streaming.

**Meta-thought:** The measurement mistake is usually the label, not the capture. Before comparing 1% lows, record whether the series is FPS or frame time, which percentile direction the tool uses, and whether the low is a percentile, an average of the tail, or a time integral. Otherwise two honest tools can rank the same hitch differently.

### D13.1 Crowd stress tests

**Nodes:** `ch_godot_2d_horde_packed_arrays`, `ch_unity_low_level_animation_crowd`, `ch_unreal_animation_budget_crowd`, `ch_roblox_npc_client_render_split`, `ch_roblox_skinned_mesh_lod_fastcluster`

Crowd cost scales differently by representation. In Godot 4.3, packed arrays plus a counting-sort grid, CPU frame excluding drawing on a 2.1 GHz server CPU, cost 3.2 ms at 1,000 enemies versus 6.9 ms for CharacterBody2D plus Sprite2D plus CollisionShape2D; at 4,000 enemies the gap was 12.5 ms versus 91.3 ms. MultiMesh can draw one enemy type in one call, but it has no per-instance frustum culling. A Unity 7000.0.0b2 Generic-rig test found parallel Low Level Animation cut 8,000-character rendered frame time from 33.9 ms to 20.2 ms, while Animator update-frequency toggles saved only 3 to 9%, and Optimize Game Objects made a Development build jump from 11.4 ms to 96.7 ms. Offscreen CullCompletely halved Animator frame time from 26.6 ms to 13.3 ms. Unreal separates game-thread skeletal ticks from worker-thread animation graphs; the Animation Budget Allocator can skip and interpolate updates, and Root Motion From Everything forces animation onto the game thread. A Roblox split of server hitbox and client visual went from 30 default server humanoids lagging the server to 500 NPCs at about 46 kb/s, or 1,000 at about 112 kb/s, after which non-high-end clients struggled before 500 because of movement and animation. Custom skinned LOD that repositions meshes spiked UpdateInvalidatedFastClusters.

**Meta-thought:** Crowd benchmarks are only comparable if they say what was counted: CPU simulation, animation evaluation, drawing, or network. Animation LOD can shrink the animation section and barely move frame time when skinning or drawing dominates. The first limit to name is the one that saturates on the target device.

### D13.1 Roblox MicroProfiler

**Nodes:** `ch_roblox_microprofiler_mobile_capture`, `ch_roblox_microprofiler_gpu_wait_attribution`, `ch_roblox_processpackets_reset_spike`

MicroProfiler is the tool for seeing the hitch that average FPS hides. On mobile, enable it in Settings and open the displayed IP and port, such as 172.18.56.105:1338; the web UI shows the 30 most recent frames by default. Label script ranges with debug.profilebegin and debug.profileend. ProcessPackets is incoming packet processing. A long Perform/Present/waitUntilCompleted can mean the GPU is the limit, but a January 2026 mobile lobby report with 25 to 35 FPS and GPU wait of 10 to 14 ms was answered by staff pointing at a Script_ scope. Reset spikes were reported with ProcessPackets and CoreScripts, worse on low-end devices, and a fixed physics step was not confirmed as the fix. Network detail is richer in desktop or Studio dumps than on mobile.

**Meta-thought:** A wide bar is a location, not a cause. GPU wait, ProcessPackets and script scopes can sit in the same spike, so the useful habit is to open the worst frame, read the children, and capture on the device that actually hitches. Mobile captures also have a short default window, so an older spike can fall out of the 30-frame view.

### D13.2 Unity SRP Batcher and dynamic batching

**Nodes:** `ch_unity_srp_batcher_shader_layout`, `ch_unity_materialpropertyblock_srp_batcher`, `ch_unity_dynamic_batching_limits`

The SRP Batcher reduces CPU time to prepare draws that share a shader variant. It does not require identical materials and does not necessarily reduce draw-call count. Custom shaders must declare built-in engine properties in UnityPerDraw and material properties in UnityPerMaterial. Frame Debugger inspection starts at RenderLoopNewBatcher; a break reason can be that nodes have different shaders, and many small SRP batches often mean too many shader variants. A MaterialPropertyBlock makes a renderer incompatible, which is also how a renderer is intentionally moved to GPU instancing. Clearing the block does not detach it; SetPropertyBlock(null) does. Unity 6.3+ can pass per-renderer data through SetShaderUserValue without breaking the SRP Batcher. Dynamic batching is no longer recommended for most uses because CPU overhead might exceed a draw call. Its limits include 300 vertices or 900 vertex attributes, no HDRP, and no batching of negative scale with positive scale. Static batching buffers hold up to 64,000 vertices.

**Meta-thought:** Batching breaks are often state breaks, not mesh-count problems. The practical question is which state the batcher keys on: shader variant for SRP Batcher, property block attachment, or vertex limits for dynamic batching. Reducing materials without reducing variants can leave the CPU cost unchanged.

### D13.2 Godot Compatibility and 2D batching on mobile and web

**Nodes:** `ch_godot_rd_canvas_batching_mobile_regression`, `ch_godot_draw_mesh_breaks_2d_batch`, `ch_godot_compatibility_shadowed_light_passes`, `ch_godot_web_huge_spritesheet_memory`

Compatibility used to batch 2D sprites when Forward+ and Mobile did not. Forum 44547 in January 2024 showed identical sprites as one draw each on the Vulkan renderers and batched on Compatibility. PR 92797 added RenderingDevice canvas batching: a zoomed tilemap on an M1 went from more than 573,440 draw calls to 36, and from about 10 FPS to more than 130. The later 4.4 path regressed some low-end Android GPUs, including PowerVR Rogue GE8300 on Android Go. PR 112481, for 4.6, moved canvas instance data to vertex buffers, with reported improvements of 4-5x on Adreno 530, 1.5-2x on Adreno 640, and about 1x on RX 6900 XT. draw_mesh still does not batch like draw_rect: ten rectangles were 1 draw call, ten meshes were 10, on Compatibility and Mobile in 4.6.1 and 4.7.dev2. Shadowed 2D lights add passes, so only a handful should be in the frustum. A web spritesheet of 13,600 by 12,600 was estimated at about 685 MB uncompressed.

**Meta-thought:** Fewer draw calls is not the same as a faster frame on a weak GPU. The 4.4 batching regression is the counterexample: the CPU submission path improved, then instance-data fetch became a GPU bottleneck on older mobile hardware. Command type, light passes and texture memory can dominate after batching is enabled.

### D13.2 Roblox mobile draw-call and triangle budgets

**Nodes:** `ch_roblox_mobile_scene_draw_budget`, `ch_roblox_mesh_instancing_batch_keys`, `ch_roblox_texture_instance_batch_break`, `ch_roblox_slim_distant_composites`

Roblox docs give an example baseline of staying below 1,000 draw calls and 1,000,000 triangles, and say to measure the baseline device. A staff article recommends 500,000 scene triangles and 500 scene draw calls for 60 FPS on most phones and tablets without dropping off Quality 10. Mesh instancing requires the same MeshContent plus identical SurfaceAppearance if present, otherwise identical TextureContent, or identical materials if neither exists. Texture instances were reported not to batch: one scene went from about 500 draws at a small FOV to 1,500 at a big FOV, and a wall pack used 2,446 draw calls. A later LOD report saw identical textured cubes climb to 36, 42 and 133 draw calls as distance increased. SLIM composite meshes cut a far audience example from about 2,600,000 triangles and 60,000 client instances to about 170,000 triangles and 4,000 instances, but NPCs are not yet supported and runtime-generated models are excluded.

**Meta-thought:** Published Roblox budgets are targets for a chosen baseline, not engine limits. Draw counts also change with camera distance when batching or LOD fails, so a spawn-point measurement can miss the expensive view. Instancing rules are appearance rules: the same mesh is not enough if the surface data differs.

### D13.3 Shader & PSO Compilation Stutter: Unity graphics state warm-up and stripping, Unreal PSO precaching and bundled caches, WebGPU/three.js pipeline creation, Bevy async compilation

**Nodes:** `ch_unity_gsc_warmup_fallback_cache_miss_trace`, `ch_unity_shader_stripping_substitutes_similar_variant`, `ch_unreal_pso_precaching_incomplete_combine_bundled`, `ch_unreal_pso_driver_cache_clear_testing`, `ch_unreal_pso_late_skip_proxy_vs_skip_draw`, `ch_unreal_bundled_pso_startup_compile_before_level`, `ch_webkit_webgpu_async_pipeline_stalls_rendering`, `ch_three_compileasync_render_state_mismatch`, `ch_three_first_render_lag_frustum_culled_warmup`, `ch_three_compileasync_before_mrt_breaks_renderer`, `ch_bevy_async_pipeline_compilation_platform_limits`, `ch_bevy_webgl2_first_spawn_shader_hiccup`, `ch_bevy_material_specialization_par_iter_overhead`

First-use hitches are pipeline-state problems, and every engine has a warm-up path that can silently miss. In Unity 6000.7, GraphicsStateCollection.WarmUp gives full graphics state warm-up only when SystemInfo.supportsParallelPSOCreation is true (except WebGPU) and otherwise falls back to ShaderVariantCollection.WarmUp; WarmUp(dependency, traceCacheMisses: true) records states used after warm-up in cacheMissCollection, which gives an automated miss check. On the Web platform shader compilation is always synchronous and the JobHandle is empty. Stripping a needed variant does not fail loudly: Unity substitutes a similar available variant, so the symptom is wrong rendering; shader_feature keywords should not switch runtime branches. Unreal on-demand PSO generation can take 100 or more milliseconds, and one Insights capture showed a 54.1 ms stall. Precaching (5.1+, production ready from 5.3) did not cover everything: DecalComponent was missing in 5.3 and added by 5.6, so bundled PSOs recorded with -logPSO still close gaps. PSO tests must run with -clearPSODriverCache, which an NVIDIA driver change broke before UE 5.6. For late PSOs, component-level skipping (r.PSOPrecache.ProxyCreationWhenPSOReady=1) is preferred over r.SkipDrawOnPSOPrecaching, which can render only some passes. Bundled PSOs compile at startup, so booting into a main menu avoids first-level hitches; one example enqueued 321 tasks with BatchSize 50 and BatchTime 16. WebKit bug 324043 showed Safari async pipeline creation stalling rendering and leaving work after promises resolved, fixed on 2026-09-13. In three.js r186, compileAsync built an rgba16float pipeline while the DirectRenderPipeline draw needed bgra8unorm, so the first draw blocked for 112-163 ms in traced checks; compileAsync before MRT setup broke rendering; and a warm-up render with frustumCulled false removed first-look lag that compileAsync did not. Bevy async compilation is native and multithreaded only, not wasm, and shader cache work still cost about 50 ms versus 200+ ms; Bevy 0.12 WebGL2 first spawns took about 3-5x longer; and per-material-type parallel iteration cost about 776 µs per frame with 8 material types.

**Meta-thought:** Warm-up is only proven by a check that observes what happens after it: cache-miss collections, blocking createRenderPipeline calls after warm-up, driver caches cleared before tests, and frame-time logs on first appearance. A bot should treat "warm-up was called" as unverified until one of these checks passes, and should run the check per platform because wasm, Metal and Safari each disable or break part of the async path.

### D13.4 Mobile GPU, Thermal, Memory & Frame Pacing: Android thermal headroom thresholds, polling limits and ADPF scaling

**Nodes:** `ch_android_thermal_headroom_threshold_ladder`, `ch_android_thermal_headroom_polling_limits`, `ch_android_adpf_generic_scaling_breaks_visuals`

Android thermal headroom is a 0.0-upward scale where 1.0 means severe throttling, and values can exceed 1.0 without a defined mapping. Google's heuristic treats above 0.85 as possibly light throttling, 0.95 as possibly moderate or higher, and above 1.0 as possibly severe or higher. The Unreal ADPF plugin maps headroom below 0.75 to quality 3, 0.75-0.85 to 2, 0.85-0.95 to 1 and above 0.95 to 0. getThermalHeadroomThresholds lets newer devices report their own per-status thresholds; the NDK example uses a LIGHT threshold of 0.7. Readings fail in predictable ways: the game guide says not to poll more than once every 10 seconds or from multiple threads, an initial NaN means unsupported, some devices always report THERMAL_STATUS_NONE, and forecasts need a few seconds of samples. The NDK reference says there is no benefit to polling faster than about once per second. Generic ADPF scaling can break visuals: in Unity MegaCity Metro, view distance dropped so far that buildings disappeared, so scaling should use the game's own settings in small steps, with a user option to disable it and soaks of 15+ minutes.

**Meta-thought:** The Wave 4 gap was that no thermal threshold had been verified. The official Android pages now verify the headroom scale and the published bands, but they also show that thresholds are device-dependent: the same headroom can map to different statuses on different models. A bot should store the ladder as a starting tuple, validate headroom readings before acting on them, and learn per-device trigger points from soak logs rather than trusting one universal number.

### D13.5 PC Presentation, VSync, VRR & Handhelds: Steam Deck default performance, 40 Hz, TDP and GPU clock, Proton video, anti-cheat, launchers and Unity failures

**Nodes:** `ch_steam_deck_default_config_30fps_verified`, `ch_steam_deck_40hz_refresh_frame_limit_match`, `ch_steam_deck_tdp_limit_gpu_clock_stability`, `ch_steam_deck_vulkan_graphics_api_choice`, `ch_proton_video_test_pattern_missing_codec`, `ch_proton_h264_missing_decoder_black_screen`, `ch_godot_theora_video_cpu_decode_limits`, `ch_proton_anticheat_linux_enable_steps`, `ch_proton_launcher_dotnet_wpf_blocks_start`, `ch_proton_unity_hid_multidevice_freeze`, `ch_proton_unity_uia_quit_crash_steam_deck`, `ch_steam_deck_offline_first_run_and_graphics_sync`

Deck readiness starts with defaults. Verified requires a default configuration that reaches 30 FPS at 800p on Steam Deck (30 FPS at 1080p on Steam Machine), native 1280x800 or 1280x720 support, and text at least 9 px tall at 1280x800, with 12 px recommended. LCD Deck refresh can be set from 40 to 60 Hz; matching the frame cap to refresh is smoother than half or quarter rates, and a 40 Hz lock steadies games hovering around 42-47 FPS. The TDP limit ranges from 3 W to 15 W, and a manual GPU clock can steady pacing when the GPU is under-used. LCD Deck has a 40 Wh battery and up to 60 Hz; OLED has 50 Wh and up to 90 Hz. Valve recommends Vulkan for performance and battery, but says Proton's DirectX translation likely beats a weak custom Vulkan path. Proton failures cluster around media, anti-cheat, launchers and Unity. Media Foundation or WMV videos show a color-bar test pattern or blank frames; Valve recommends VP9 or AV1, and Steam shader pre-caching delivers re-encoded videos for some games. A missing H.264 decoder logged by winegstreamer can leave a black screen. Godot core plays only Ogg Theora, decoded on CPU, with 1080p desktop and 720p mobile/web guidance. EAC needs Linux enabled and easyanticheat_x64.so shipped; kernel anti-cheat is unsupported. .NET/WPF launchers fail or block controllers. Unity games froze under Proton 8.0-4 with composite HID devices, and Unity 6 titles crashed on quit when Proton lacked UiaDisconnectAllProviders. Single-player should work offline, and graphics settings should stay per device.

**Meta-thought:** Most Deck and Proton failures are invisible on the developer's Windows machine and appear only under Proton with particular devices, codecs or middleware. A bot should add a Proton smoke test to PC exports: launch with a gamepad only, play each cutscene and check frames for test patterns or black video, scan logs for missing decoders and unimplemented functions, quit cleanly, and measure default-settings frame rate against the 30 FPS at 800p bar.

### D13.6 Streaming, Loading, Memory Leaks & Roblox Streaming: leak diagnosis in Unity, Godot, Unreal coroutines, wgpu, handles and native containers

**Nodes:** `ch_unity_memory_profiler_scene_unload_diff`, `ch_unity_dontdestroyonload_duplicate_managers`, `ch_unity_static_state_persists_domain_reload_off`, `ch_unity_alc_leak_static_roots_gchandles`, `ch_godot_orphan_nodes_never_entered_tree`, `ch_godot_refcounted_lambda_cycle_leak_exit_crash`, `ch_ue5coro_latent_async_awaiter_leak`, `ch_wgpu_pipeline_layout_leak_runtime_recreation`, `ch_leak_soak_handle_and_native_container_checks`

Leak diagnosis depends on comparing states after the same cycle. Unity Memory Profiler diffs snapshots and groups objects as Deleted, New and Same; after unloading the last scene, assets fully unload only after Resources.UnloadUnusedAssets or loading two new scenes, so early snapshots show false leaks. Common Unity sources include DontDestroyOnLoad managers duplicated on scene reload, fixed by a static Instance guard in Awake, and static state that persists because the Editor skips domain reload by default, including static event subscribers. Unity 7 beta assembly load context leak reports identify roots by kind: StaticField, Handle, Stack, Finalizer or Other, with -record-managed-allocation-callstacks to find handle allocations. Godot orphans include nodes instantiated but never added, such as panel buttons added only when opened, and outdated add-ons; The Rise of the Golden Idol showed 36 orphans after its first scenario. OBJECT_ORPHAN_NODE_COUNT always returns 0 in release exports, so orphan checks need debug builds. A Godot 4.8 regression crashed on exit when a leaked RefCounted held a plugin lambda through a cycle. UE5Coro latent coroutines suspended on async awaiters can leak when their owner is destroyed. wgpu 0.12 leaked pipeline layouts recreated at runtime, about 1 GB in about 30 seconds. Handle counts and Unity native container gaps from Wave 5 D14 complete the soak checklist.

**Meta-thought:** Leaks are cycle problems: the signal is not a high memory value but a value that does not return to baseline after the same scene loop. A bot can automate this without the creator: repeat load, play and unload cycles, force full asset unload, and track managed memory, native memory, orphan counts, handle counts and duplicate persistent managers. Detection tools have blind spots, such as release builds hiding orphan counts and Unsafe containers skipping TempJob warnings, so a zero from one tool is not proof.

### Wave 7 Performance and memory failures (performance_memory)

**Nodes:** `fm_roblox_player_connections_survive_leave`, `fm_addressables_bundle_metadata_many_small_bundles`, `fm_unity_allocator_retains_peak_memory`, `fm_android_memory_limiter_background_kill`, `fm_wasm_heap_growth_contiguous_block_mobile`, `fm_web_gc_end_of_frame_quadratic_allocations`, `fm_wasm_fragmentation_oom_scene_transition`, `fm_godot_ios_web_silent_reload_audio_or_streaming`, `fm_mobile_webgl_msaa_dpr_context_lost`

Memory failures in this harvest split into leaks, retained peaks and platform limits. Leaks come from roots that outlive their owner: Roblox keeps Player objects after a player leaves, so connections on them and their captured values stay alive, and Addressables keep a released asset until its whole bundle is unreferenced. Unity keeps expanded allocator pages, so the footprint follows the highest peak. On the web the heap is one contiguous WebAssembly block: growth can fail without a contiguous block, fragmentation after load/unload cycles causes scene-transition crashes, and Unity Web collects garbage only at the end of a frame, so a loop that concatenates strings 100,000 times allocates about 15 GB of temporaries. Android 17 adds per-app limits measured as anonymous RSS plus swap, tighter in the background, ending in a silent kill. Mobile Safari context loss from antialiasing plus high pixel ratio is a GPU-memory limit in disguise.

**Meta-thought:** Checks that catch most of these: repeated join/leave or scene-transition loops with memory sampled each cycle, peak rather than current memory on a low-end phone, heap growth counts in web builds, and real iPhone runs because iOS reloads silently.

### Wave 8 Performance and memory failures (performance_memory)

**Nodes:** `fm_foliage_alpha_overdraw_disables_early_z`, `fm_unreal_world_partition_actors_missing_or_clustered`, `fm_bevy_asset_unloaded_when_last_handle_dropped`, `fm_roblox_client_physics_stops_outside_streamed_areas`, `fm_babylon_instantiate_models_duplicates_skeletons_leak`, `fm_threejs_shadow_internal_depth_material_not_disposed`, `fm_android_choreographer_interval_gate_halves_frame_rate`

Remaining performance failures in this harvest are ownership and configuration problems rather than raw cost. Streaming hides or freezes content when the loader's rules are not met: World Partition skips actors on unactivated data layers, without a streaming source, or with wrong spatial flags, and long hard references glue distant actors into one huge cell; Bevy unloads an asset once its last handle drops, so a respawn reloads and is briefly invisible; Roblox stops client physics outside streamed areas even for Persistent instances. Memory grows when a resource is owned by something other than the object being disposed: Babylon instantiateModelsToScene creates duplicate skeletons, and three.js shadow rendering creates internal depth materials. Foliage cost is dominated by alpha-tested leaves disabling early-Z, so one pixel can run the leaf shader 10-15 times, cut to about once by a depth prepass. Android frame caps fail by rounding: a 20 ms Choreographer gate lands on every second 16.7 ms vsync and gives 30 FPS.

**Meta-thought:** Checks that catch most of these: walk or teleport across streamed worlds and log expected actors that are missing; despawn and respawn reused assets and check first-frame visibility; repeat load and dispose cycles and compare memory and resource counts with a baseline; profile overdraw in forests; measure delivered frame rate against each configured cap on 60 Hz and 120 Hz.

### Wave 9 Performance and memory failures (performance_memory)

**Nodes:** `fm_static_batch_split_by_material_lightmap_scale_or_limit`, `fm_gpu_resident_drawer_excludes_incompatible_renderers`, `fm_scene_search_by_type_repeated_every_frame`, `fm_performance_reading_distorted_by_waits_editor_or_instrumentation`, `fm_texture_read_write_keeps_cpu_copy`, `fm_texture_streaming_budget_counts_non_streaming_textures`, `fm_occlusion_data_mismatch_with_additive_scenes`, `fm_collision_pairs_explode_when_crowd_overlaps`

The new performance findings are mostly silent eligibility and accounting rules. Unity static batching splits whenever material, lightmap, scale sign or shader batching tag differ, or a batch passes its vertex limit, and it conflicts with the GPU Resident Drawer, which itself drops incompatible renderers back to per-draw paths and records only the first exclusion reason. Scene-wide searches by type repeated every frame scale with loaded object count. Horde crowds create collision pairs that grow with the square of nearby shapes when shape layers are broad. Texture memory doubles when Read/Write keeps a CPU copy, and mipmap streaming budgets are shared with non-streaming textures, so streamed textures drop mips and look blurry. Occlusion culling loads one baked dataset, so additive scenes baked separately stop culling. Measurement itself misleads when frame time includes VSync or GPU waits, EditorLoop work, Deep Profile instrumentation, distorted GPU timings, or dynamic resolution that lowers render scale.

**Meta-thought:** Four checks catch most of these: a Frame Debugger and GPU Resident Drawer exclusion pass over static scenes, a static scan for per-frame scene searches and readable textures, a collision-pair and frame-time ramp at maximum crowd density, and a capture-conditions record (build type, device, VSync, instrumentation, render scale) attached to every performance verdict.

### Wave 11 Performance and memory failures (performance_memory)

**Nodes:** `fm_ios_memory_footprint_exceeds_limit_without_exception`, `fm_phaser_stopped_scene_stays_in_memory`

Memory failures are silent: iOS ends a game whose footprint, including native and driver memory, passes a device limit, and Phaser keeps stopped scenes alive so memory grows with each switch.

**Meta-thought:** Measure footprint on the lowest-memory device and heap size after forced garbage collection across repeated scene switches.

### Wave 12 Performance and memory failures (performance_memory)

**Nodes:** `fm_bevy_wasm_firefox_slows_after_refocus`, `fm_playcanvas_mesh_collider_not_released_on_destroy`

Browser builds can slow after focus changes because the event loop keeps a waiting mode, and physics shapes leak when component removal does not free them.

**Meta-thought:** Measure fps after refocus in Firefox and memory after repeated level unloads.

### Wave 12 Performance and memory failures (performance_memory)

**Nodes:** `fm_canvas_path_grows_without_beginpath`

Canvas paths that are never reset grow every frame and slow the game over time.

**Meta-thought:** Compare frame time at start and after long sessions.

### Wave 13 Performance and memory failures (performance_memory)

**Nodes:** `fm_armory_blender_rigid_body_setup_leaks_memory`

A rigid-body setup leaks memory across scene reloads.

**Meta-thought:** Run the self-check on each node: reproduce the failure, apply the fix, and confirm the pass condition.

### Wave 13 Performance and memory failures (performance_memory)

**Nodes:** `fm_canvas_redraws_every_tile_each_frame`

Redrawing every canvas tile each frame multiplies draw calls by map area.

**Meta-thought:** Run the self-check on each node: reproduce the failure, apply the fix, and confirm the pass condition.

### Wave 13 Performance and memory failures (performance_memory)

**Nodes:** `fm_pixi_graphics_redraw_leaks_webgl_buffers`, `fm_threejs_bind_group_layout_cache_misses_equivalent_layouts`

Repeated graphics redraws and unshared bind group layouts leak or multiply GPU objects.

**Meta-thought:** Run the self-check on each node: reproduce the failure, apply the fix, and confirm the pass condition.

### Wave 44 domain synopsis: D13

D13: Loading, streaming and geometry operations often retain earlier settings or complete later than the calling code expects.

**Domain meta-thought (steward-D13):** Configure resources before creating or queuing them, and measure completion rather than assuming an optimization or removal call freed memory immediately.

### Wave 44: Replication and streaming operations that are asynchronous or server-controlled (syn_D13_6_w44)

*D13.6 Streaming, Loading, Memory Leaks & Roblox Streaming; synthesized for lead-D13-6 and steward-D13.*

Removing a Roblox model's per-player persistence does not immediately remove it if it remains within the streaming radius. Replication focus must be changed on the server. ReplicationFrequency applies only to the alternate replication system and is read when the server starts.

**Setup conditions:** roblox (creator docs, January 1, 2027).

**Nodes:** `ch_roblox_remove_persistent_player_does_not_immediately_unload`, `ch_roblox_replication_focus_calls_from_localscript_do_nothing`, `ch_roblox_replication_frequency_only_read_at_server_start`.

**Backlog assignments:** `D13.6-013`.

**Meta-thought:** Control streaming from the server and measure the resulting state instead of assuming a call takes effect immediately.

**Hypotheses:** Consider but test: A static check that lists streaming calls made from LocalScripts could catch ineffective replication changes. Test: add known server and client calls to a test project and compare the reported list.

### Wave 44: Loading progress, retries and delayed asset data (syn_D13_1_w44)

*D13.1 Frame Budgets, Profiling & Stress Testing; synthesized for lead-D13-1 and steward-D13.*

Roblox RequestQueueSize is not a stable measure of loading progress. A three.js texture allocated before its data is ready needs another update after the data arrives. Phaser copies retry settings into each file when the file is added.

**Setup conditions:** phaser (4.3.0), roblox (creator docs, January 1, 2027), threejs (r188).

**Nodes:** `ch_roblox_contentprovider_requestqueuesize_unreliable_loading_bar`, `ch_threejs_texturesource_dataready_false_needs_another_update`, `ch_phaser_maxretries_applies_only_to_later_files`.

**Backlog assignments:** `D13.1-010`.

**Meta-thought:** Track each asset through configuration, allocation and completed upload, and base loading state on completed work.

**Hypotheses:** Consider but test: Recording asset identifiers together with loading-stage timestamps could distinguish allocation from completed upload. Test: load a delayed texture through both stages and inspect the recorded events.

### Wave 44: Geometry buffer settings and memory that later calls do not change (syn_D13_2_w44)

*D13.2 Draw Calls, Batching, Instancing, LOD & Texture Budgets; synthesized for lead-D13-2 and steward-D13.*

three.js WebGLRenderer applies a buffer's usage only when creating the GPU buffer. Babylon.js optimizeIndices() changes index mappings but keeps the vertex arrays, including unused vertices.

**Setup conditions:** babylon (9.40.0), threejs (r188).

**Nodes:** `ch_threejs_bufferattribute_usage_fixed_after_first_upload`, `ch_babylon_optimizeindices_does_not_remove_unused_vertices`.

**Backlog assignments:** `D13.2-011`.

**Meta-thought:** Measure the actual GPU or memory behavior before and after an optimization call.

**Hypotheses:** Consider but test: Comparing geometry memory before and after optimization across several devices could show which optimization calls matter. Test: measure vertex and index memory on the same mesh using each optimization.

### Wave 44 cross-domain links

- `ch_roblox_replication_focus_calls_from_localscript_do_nothing` (D13) **pairs_with** `ch_roblox_terrain_region_snapshots_do_not_replicate` (D03): Shared world state is controlled on the server.
- `ch_roblox_contentprovider_requestqueuesize_unreliable_loading_bar` (D13) **pairs_with** `ch_roblox_preloadasync_skips_surfaceappearance_and_materialvariant` (D04): Both concern measuring and completing Roblox preloading.
- `ch_roblox_contentprovider_requestqueuesize_unreliable_loading_bar` (D13) **pairs_with** `ch_phaser_video_loader_completes_before_video_downloads` (D16): Loader state can differ from the actual availability of content.
- `ch_roblox_contentprovider_requestqueuesize_unreliable_loading_bar` (D13) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_threejs_texturesource_dataready_false_needs_another_update` (D13) **pairs_with** `ch_threejs_compressed_texture_mipmaps_must_be_embedded` (D08): Both depend on how WebGLRenderer uploads texture data.
- `ch_threejs_texturesource_dataready_false_needs_another_update` (D13) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_phaser_maxretries_applies_only_to_later_files` (D13) **pairs_with** `ch_phaser_setbaseurl_does_not_redirect_queued_files` (D16): Phaser copies both settings when a file is added.
- `ch_threejs_bufferattribute_usage_fixed_after_first_upload` (D13) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_babylon_optimizeindices_does_not_remove_unused_vertices` (D13) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.

### Wave 48 domain synopsis: D13

D13: Mobile GPU uploads, leaked renderbuffers, hidden UI layout, inactive-camera picking, network clock adjustment, session shutdown leaks and time-dependent acknowledgement cleanup can cost performance or lose state.

**Domain meta-thought (steward-D13):** Measure on the target device, repeat session start and stop, and watch memory and synchronization across role changes.

### Wave 48: Mobile GPU uploads, leaks and frame pacing (syn_D13_4_w48)

*D13.4 Mobile GPU, Thermal, Memory & Frame Pacing; synthesized for lead-D13-4 and steward-D13.*

Mobile and VR performance problems come from buffer uploads, leaked render targets and wasted GPU work. PolygonSpriteBatch uploaded indices with glBufferSubData on GL30, which can stall mobile GPUs. GLFrameBuffer.dispose() leaked color renderbuffers used by multisampled targets. OpenXR asks apps to skip heavy GPU work when shouldRender is false, while keeping the frame loop running.

**Setup conditions:** agnostic (OpenXR spec 1.1.67), libgdx (1.14.3 source 57ff8e8).

**Nodes:** `ch_libgdx_polygonspritebatch_gl30_index_upload_stalls_mobile_gpu`, `ch_libgdx_glframebuffer_dispose_leaks_color_renderbuffers`, `ch_openxr_should_render_false_still_needs_frame_loop`.

**Backlog assignments:** `D13.4-011`.

**Meta-thought:** Measure on the target mobile or VR device, and watch GPU memory across resizes and sessions.

**Hypotheses:** None recorded for this synopsis.

### Wave 48: UI layout, picking and network timing costs (syn_D13_1_w48)

*D13.1 Frame Budgets, Profiling & Stress Testing; synthesized for lead-D13-1 and steward-D13.*

Performance and correctness costs can hide in UI layout, picking and network timing. Hidden absolute Bevy UI nodes were not laid out, so text was re-measured every frame. UI picking hit nodes of inactive cameras. The NGO client clock overshot and juddered interpolation. Colyseus can batch a tick's messages into one write per client.

**Setup conditions:** bevy (main 2ff3ec1 (0.20.0-dev)), colyseus (core 0.18.33 source cf24d8b), unity_ngo (NGO 3.3.2 source 76330f0).

**Nodes:** `ch_bevy_hidden_absolute_ui_nodes_never_laid_out_remeasure_text`, `ch_bevy_ui_picking_hits_nodes_of_inactive_camera`, `ch_unity_ngo_network_clock_adjustment_overshoot_judders_interpolation`, `ch_colyseus_auto_batch_messages_reduces_writes_per_tick`.

**Backlog assignments:** `D13.1-011`.

**Meta-thought:** Profile text measurement and picking in multi-camera UI, and measure network clock stability and socket writes.

**Hypotheses:** None recorded for this synopsis.

### Wave 48: Memory and scene state lost or leaked across sessions (syn_D13_6_w48)

*D13.6 Streaming, Loading, Memory Leaks & Roblox Streaming; synthesized for lead-D13-6 and steward-D13.*

Network sessions can leak memory or lose scene state across shutdown and role changes. NGO hybrid sessions leaked send queues and static references on shutdown. A promoted distributed authority session owner did not initialize scenes loaded before the session. Older Bevy Replicon versions tied ack cleanup to dilated game time.

**Setup conditions:** bevy_replicon (0.45.11 source 808a095), unity_ngo (NGO 3.3.2 source 76330f0).

**Nodes:** `ch_unity_ngo_unified_transport_leaks_memory_on_shutdown`, `ch_unity_ngo_promoted_session_owner_misses_loaded_scenes`, `ch_bevy_replicon_ack_cleanup_affected_by_time_dilation`.

**Backlog assignments:** `D13.6-014`.

**Meta-thought:** Repeat session start, stop and owner promotion, and check memory and late-join synchronization.

**Hypotheses:** None recorded for this synopsis.

### Wave 48 cross-domain links

- `ch_openxr_should_render_false_still_needs_frame_loop` (D13) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_bevy_hidden_absolute_ui_nodes_never_laid_out_remeasure_text` (D13) **pairs_with** `ch_bevy_auto_directional_navigation_stuck_when_nothing_focused` (D01): Both are Bevy UI problems involving hidden or unfocused UI nodes.
- `ch_unity_ngo_network_clock_adjustment_overshoot_judders_interpolation` (D13) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_colyseus_auto_batch_messages_reduces_writes_per_tick` (D13) **pairs_with** `ch_colyseus_idle_kick_uses_rate_limit_window_and_kicks_active_clients` (D15): Both concern how Colyseus handles messages sent each tick.
- `ch_unity_ngo_promoted_session_owner_misses_loaded_scenes` (D13) **pairs_with** `fm_unity_ngo_scene_reload_hangs_with_manual_network_object` (D17): Both are NGO scene synchronization problems.
- `ch_unity_ngo_promoted_session_owner_misses_loaded_scenes` (D13) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_bevy_replicon_ack_cleanup_affected_by_time_dilation` (D13) **pairs_with** `ch_bevy_replicon_postcard_derive_feature_missing_breaks_build` (D01): Both are Bevy Replicon dependency or version issues.

### Wave 52 domain synopsis: D13

**Colyseus servers and clients can stall or corrupt messages (syn_D13_colyseus_w52):** Aborted HTTP responses, large binary messages, unfinished responses and latency checks can crash, corrupt or hang. Match the fix to the package version.

**Nodes:** `ch_colyseus52_aborted_express_response_crashes_uwebsockets`, `ch_colyseus52_msgpackr_float64_corrupted_after_large_binary`, `ch_colyseus52_select_by_latency_hangs_on_closed_socket`, `ch_colyseus52_better_call_large_response_never_ends`

**MonoGame graphics and audio stalls depend on backend and release (syn_D13_monogame_w52):** DesktopVK, DX12 and DesktopGL fail in different ways around resize, disposal, shutdown leaks and song streaming. Check which release contains the fix before relying on it.

**Nodes:** `ch_monogame52_desktopvk_swapchain_size_clamped_or_not_resized`, `ch_monogame52_desktopvk_custom_viewport_reset_after_resize`, `ch_monogame52_dx12_shutdown_leaks_command_lists_and_ring_buffer`, `ch_monogame52_ogg_stop_deadlock_and_shared_end_of_stream`, `ch_monogame52_desktopvk_external_rendertarget_disposed_mid_frame`

**Roblox performance depends on Humanoids, shadows and collision detail (syn_D13_roblox_w52):** Unused Humanoid work, shadow casters, overlapping transparency and precise collision geometry cost frame time or memory. Disable what the scene does not need and measure again.

**Nodes:** `ch_roblox52_unused_humanoid_states_and_static_npcs`, `ch_roblox52_shadow_casting_and_transparency_overdraw`, `ch_roblox52_precise_collision_fidelity_memory`

**Netcode for GameObjects timing and buffer growth (syn_D13_unity_ngo_w52):** Interpolation, half-float precision and buffer growth can snap, jitter or hang. Update to the release that contains the fix and test at more than one frame rate.

**Nodes:** `ch_ngo52_message_send_receive_gc_allocations`, `ch_ngo52_interpolation_uses_local_clock`, `ch_ngo52_lerp_smoothing_depends_on_frame_rate`, `ch_ngo52_half_float_stationary_jitter`, `ch_ngo52_fastbufferwriter_zero_size_hangs`

**OpenXR performance hints and thermal queries use short boosts and Celsius headroom (syn_D13_vr_w52):** Boost is for short periods, and thermal headroom is in degrees Celsius. Return to a sustainable level and reduce load before throttling.

**Nodes:** `ch_openxr52_boost_performance_level_not_sustainable`, `ch_openxr52_thermal_query_headroom_units`

**Wave 52 cross-domain links:**

- `ch_monogame52_ogg_stop_deadlock_and_shared_end_of_stream` (D13) **pairs_with** `ch_monogame52_wav_oversized_fmt_chunk_end_of_stream` (D17): Both are MonoGame audio loading or playback failures fixed in recent releases.
- `ch_ngo52_fastbufferwriter_zero_size_hangs` (D13) **pairs_with** `ch_ngo52_bitwriter_growth_loses_earlier_bits` (D17): Both are FastBufferWriter growth bugs that corrupt or stall custom serialization.
- `ch_monogame52_desktopvk_external_rendertarget_disposed_mid_frame` (D13) **pairs_with** `ch_monogame52_vulkan_missing_layout_transition_warning` (D08): Both are DesktopVK resource-state problems in the native Vulkan backend.
- `ch_colyseus52_select_by_latency_hangs_on_closed_socket` (D13) **pairs_with** `ch_colyseus52_vite_matchmaking_before_rooms_registered` (D17): Both stop clients from joining a Colyseus room during connection setup.

### Cross-domain links

Typed edges that connect this domain to other domains after the Wave 4 merge. Hypothesis links are untested.

- `ch_android_audio_crackling_glitches` (D10) **pairs_with** `ch_mobile_thermal_budget` (D13): Thermal and scheduler behavior affect real-time audio.
- `ch_android_gl_context_loss_resume` (D05) **pairs_with** `ch_android_vulkan_fallback` (D13): Renderer choice affects how surface loss is handled.
- `ch_godot_2d_horde_packed_arrays` (D13) **pairs_with** `ch_crowd_avoidance_sampling_defaults` (D06): Neighbor queries are the other half of crowd cost.
- `ch_godot_2d_horde_packed_arrays` (D13) **pairs_with** `fm_draw_call_explosion` (router): One draw per enemy type avoids a draw per enemy.
- `ch_godot_canvas_2d_pipeline_not_precompiled` (D13) **pairs_with** `ch_godot_particle_first_emission_hitch` (D10): First GPU particle emission hitch overlaps 2D canvas pipeline compilation.
- `ch_godot_draw_mesh_breaks_2d_batch` (D13) **fails_via** `fm_draw_call_explosion` (router): Each draw_mesh becomes its own draw.
- `ch_godot_particle_first_emission_hitch` (D10) **fails_via** `fm_pipeline_compile_stutter` (D13): First use compiles the particle pipeline.
- `ch_godot_particle_first_emission_hitch` (D10) **pairs_with** `ch_pipeline_stutter` (D13): Particle hitches are pipeline compilation stutter.
- `ch_godot_rd_canvas_batching_mobile_regression` (D13) **fails_via** `fm_draw_call_explosion` (router): Unbatched 2D content multiplies draw calls.
- `ch_metal_binary_archive_gpu_os_match` (D13) **pairs_with** `ch_unreal_pso_precaching_coverage` (D10): Unreal PSO precaching is the engine-side counterpart to harvested Metal archives.
- `ch_queue_pad_teleport_flush` (D03) **pairs_with** `ch_roblox_streamout_cleanup_leak` (D13): Undisconnected connections are a common leak source.
- `ch_roblox_audioplayer_autoload_ready` (D10) **pairs_with** `ch_roblox_mobile_memory_oom` (D13): Memory pressure can unload audio assets.
- `ch_roblox_mesh_instancing_batch_keys` (D13) **solves** `fm_draw_call_explosion` (router): Shared mesh and appearance collapse repeated draws.
- `ch_roblox_microprofiler_gpu_wait_attribution` (D13) **pairs_with** `ch_particle_alpha_overdraw` (D10): Fill rate can raise GPU time without a high draw-call count.
- `ch_roblox_mobile_scene_draw_budget` (D13) **constrains** `fm_draw_call_explosion` (router): Scene draw calls are the budget that unmerged content exceeds.
- `ch_roblox_skinned_mesh_lod_fastcluster` (D13) **pairs_with** `ch_skeletal_lod_animation_budget` (D09): LOD should reduce bones or update rate without rebuilding clusters every swap.
- `ch_roblox_slim_distant_composites` (D13) **solves** `fm_draw_call_explosion` (router): Composite distant meshes reduce draw calls and triangles.
- `ch_roblox_sound_first_play_delay` (D10) **pairs_with** `ch_roblox_streaming_waitforchild` (D13): Roblox asset availability timing.
- `ch_roblox_starter_script_respawn_lifecycle` (D05) **pairs_with** `ch_roblox_streamout_cleanup_leak` (D13): D13: respawn and stream-out both invalidate held instance references.
- `ch_roblox_texture_instance_batch_break` (D13) **fails_via** `fm_draw_call_explosion` (router): Unbatched textured parts multiply scene draws.
- `ch_roblox_waitforchild_no_timeout` (D05) **pairs_with** `ch_roblox_streaming_waitforchild` (D13): Streaming is one cause of a missing child.
- `ch_tmp_dynamic_atlas_capacity` (D11) **pairs_with** `ch_roblox_mobile_memory_oom` (D13): Large font atlases add to mobile memory (D13).
- `ch_unity_dynamic_batching_limits` (D13) **pairs_with** `fm_draw_call_explosion` (router): Batching choice changes how many draws the CPU submits.
- `ch_unity_graphics_state_collection_warmup` (D13) **pairs_with** `ch_unity_pso_warmup_vfx_gap` (D10): Same Unity PSO warm-up gap, written from the VFX side.
- `ch_unity_low_level_animation_crowd` (D13) **pairs_with** `ch_skeletal_lod_animation_budget` (D09): Bone LOD and offscreen throttling are the usual animation budget tools.
- `ch_unity_low_level_animation_crowd` (D13) **trades_off_against** `ch_unity_gc_spikes_pooling` (D05): Crowd updates also allocate if characters are spawned and destroyed instead of pooled.
- `ch_unity_materialpropertyblock_srp_batcher` (D13) **fails_via** `fm_draw_call_explosion` (router): Ejected renderers lose SRP Batcher grouping.
- `ch_unity_pso_warmup_pacing_thermal` (D13) **pairs_with** `ch_android_vitals_device_crash_anr` (D14): A blocked main thread can become an Android ANR.
- `ch_unity_pso_warmup_pacing_thermal` (D13) **pairs_with** `ch_ios_watchdog_launch_termination` (D14): Long launch work can hit the iOS watchdog.
- `ch_unity_pso_warmup_vfx_gap` (D10) **pairs_with** `ch_pipeline_stutter` (D13): Same first-use pipeline compilation problem.
- `ch_unity_srp_batcher_shader_layout` (D13) **solves** `fm_draw_call_explosion` (router): Shared shader variants keep CPU setup cheap even with many materials.
- `ch_unity_vfx_graph_platform_support` (D10) **pairs_with** `ch_android_vulkan_fallback` (D13): Android graphics API choice decides compute support.
- `ch_unreal_animation_budget_crowd` (D13) **pairs_with** `ch_skeletal_lod_animation_budget` (D09): Bone removal on distant LODs is shared advice.
- `ch_unreal_pso_precaching_coverage` (D10) **fails_via** `fm_pipeline_compile_stutter` (D13): Unprecached PSOs compile at first draw.
- `ch_unreal_pso_precaching_coverage` (D10) **pairs_with** `ch_pipeline_stutter` (D13): PSO compilation stutter on Unreal.
- `ch_godot_orphan_nodes_never_entered_tree` (D13) **pairs_with** `ch_godot_orphan_node_leak` (D14): Extends the orphan-node node with never-added nodes and add-on sources.
- `ch_godot_orphan_nodes_never_entered_tree` (D13) **pairs_with** `ch_soak_test_memory_leaks` (D14): Orphan growth shows up in soak tests.
- `ch_godot_refcounted_lambda_cycle_leak_exit_crash` (D13) **pairs_with** `ch_godot_crash_backtrace_needs_symbols` (D14): Exit crashes need symbols for useful backtraces.
- `ch_leak_soak_handle_and_native_container_checks` (D13) **pairs_with** `ch_unity_tempjob_leak_detection_gaps` (D14): Carries the TempJob detection gaps from D14.
- `ch_leak_soak_handle_and_native_container_checks` (D13) **pairs_with** `ch_windows_handle_leak_soak` (D14): Carries the handle leak thresholds from D14.
- `ch_proton_anticheat_linux_enable_steps` (D13) **pairs_with** `ch_steam_deck_proton_compat_test_matrix` (D14): Anti-cheat middleware is a listed cause of Unsupported ratings.
- `ch_proton_launcher_dotnet_wpf_blocks_start` (D13) **pairs_with** `ch_steam_deck_proton_compat_test_matrix` (D14): Launcher navigation is part of the Deck compatibility checklist.
- `ch_proton_video_test_pattern_missing_codec` (D13) **fails_via** `ch_steam_deck_proton_compat_test_matrix` (D14): Broken media codecs are listed among causes of Unsupported ratings.
- `ch_steam_deck_audio_crackle_after_suspend_or_load` (D10) **pairs_with** `ch_steam_deck_default_config_30fps_verified` (D13): Steam Deck compatibility checks should include audio after suspend and under load.
- `ch_steam_deck_default_config_30fps_verified` (D13) **pairs_with** `ch_steam_deck_proton_compat_test_matrix` (D14): Adds the default-configuration performance and text criteria to the compatibility matrix.
- `ch_steam_deck_offline_first_run_and_graphics_sync` (D13) **pairs_with** `ch_proton_cloud_save_blank_prefix` (D14): Proton first-launch save path problems.
- `ch_steam_deck_offline_first_run_and_graphics_sync` (D13) **pairs_with** `ch_steam_deck_suspend_dynamic_cloud_sync` (D14): Suspend can sync cloud saves mid-session.
- `ch_ue5coro_latent_async_awaiter_leak` (D13) **pairs_with** `ch_soak_test_memory_leaks` (D14): Coroutine leaks appear as gradual growth in soak tests.
- `ch_unity_alc_leak_static_roots_gchandles` (D13) **pairs_with** `ch_unity_tempjob_leak_detection_gaps` (D14): Native container leaks are detected differently from managed roots.
- `ch_unity_gsc_warmup_fallback_cache_miss_trace` (D13) **pairs_with** `ch_unity_pso_warmup_vfx_gap` (D10): Cache-miss tracing finds states that GraphicsStateCollection warm-up did not cover.
- `ch_unity_memory_profiler_scene_unload_diff` (D13) **pairs_with** `ch_addressables_bundle_refcount_soak` (D14): Addressables memory is freed only when its bundle unloads.
- `ch_unity_memory_profiler_scene_unload_diff` (D13) **pairs_with** `ch_soak_test_memory_leaks` (D14): Soak tests reveal leaks that short sessions hide.
- `ch_unity_static_event_stale_listener_next_level` (D02) **same_root_cause** `ch_unity_static_state_persists_domain_reload_off` (D13): Static events that outlive their subscribers, here across levels rather than Play mode sessions.
- `ch_unity_static_state_persists_domain_reload_off` (D13) **same_root_cause** `fm_unity_domain_reload_off_static_event_duplicates` (D04): Same Domain Reload off static carry-over; the D04 node adds SubsystemRegistration resets, editor-only resets, AutoStaticsCleanup limits and the Project Auditor Domain Reload view.
- `ch_unreal_pso_precaching_incomplete_combine_bundled` (D13) **same_root_cause** `ch_unreal_pso_precaching_coverage` (D10): Same PSO precaching coverage gap from the same guide; this node adds -logPSO, ExcludePrecachePSO and a driver-cache-clear check.
- `ch_wgpu_pipeline_layout_leak_runtime_recreation` (D13) **pairs_with** `ch_soak_test_memory_leaks` (D14): Runtime resource leaks show up in soak tests.
- `ch_wgpu_pipeline_layout_leak_runtime_recreation` (D13) **pairs_with** `ch_windows_handle_leak_soak` (D14): Handle-type leaks also grow without large memory changes.
- `fm_godot_audio_playback_leak_on_quit` (D05) **pairs_with** `ch_godot_orphan_nodes_never_entered_tree` (D13): Separate exit leak causes (D13).
- `fm_godot_lambda_captures_self_refcounted_leak` (D05) **same_root_cause** `ch_godot_refcounted_lambda_cycle_leak_exit_crash` (D13): Covers issue 126165; this node adds the signal-connection and Callable lifetime rules (D13).
- `fm_godot_orphan_count_transient_during_scene_change` (D05) **pairs_with** `ch_godot_orphan_nodes_never_entered_tree` (D13): Transient orphans versus real never-added orphans (D13).
- `fm_godot_orphan_reference_overwritten_before_free` (D05) **pairs_with** `ch_godot_orphan_nodes_never_entered_tree` (D13): Another orphan cause (D13).
- `fm_godot_rid_leak_unfreed_server_objects_and_parked_nodes` (D05) **pairs_with** `ch_leak_soak_handle_and_native_container_checks` (D13): Leak soak checks (D13).
- `fm_godot_static_variables_keep_resources_loaded` (D05) **same_root_cause** `ch_unity_static_state_persists_domain_reload_off` (D13): Static lifetime issue in Unity (D13).
- `fm_godot_thread_destroyed_without_wait_to_finish` (D05) **pairs_with** `ch_unity_memory_profiler_scene_unload_diff` (D13): Scene unload checks (D13).
- `fm_unity_gltfast_animation_runtime_limits` (D04) **pairs_with** `ch_unity_low_level_animation_crowd` (D13): Unity animation playback paths.
- `fm_addressables_bundle_metadata_many_small_bundles` (D13) **trades_off_against** `ch_addressables_bundle_refcount_soak` (D14): Pack Separately lets released assets unload, but multiplies per-bundle metadata.
- `fm_addressables_bundle_metadata_many_small_bundles` (D13) **same_root_cause** `ch_unity_stripping_and_duplicate_assets` (D04): Duplicate dependencies across bundles are the reason deduplication creates many small bundles.
- `fm_global_sounds_stack_on_scene_restart` (D10) **same_root_cause** `ch_unity_dontdestroyonload_duplicate_managers` (D13): Unity duplicate persistent music managers are the same stacking mechanism.
- `fm_local_only_change_lost_on_stream_out` (D12) **pairs_with** `ch_roblox_streaming_waitforchild` (D13): Streaming changes which instances exist on a client.
- `fm_material_shader_unavailable_renders_pink_error` (D10) **pairs_with** `ch_unity_shader_stripping_substitutes_similar_variant` (D13): Stripping can substitute a similar variant instead of showing the error shader.
- `fm_mobile_webgl_msaa_dpr_context_lost` (D13) **pairs_with** `ch_webgl_context_lost_restore` (D05): Recovery after a context is lost.
- `fm_roblox_player_connections_survive_leave` (D13) **pairs_with** `ch_soak_test_memory_leaks` (D14): Soak testing reveals growth over long sessions.
- `fm_roblox_streaming_large_parts_missing_near_spawn` (D13) **pairs_with** `fm_roblox_floor_missing_for_client_or_streamed_out` (D06): Streaming can remove both the visible ground and its collision.
- `fm_unity_animator_culled_stops_offscreen_logic` (D09) **trades_off_against** `ch_unity_low_level_animation_crowd` (D13): Culling saves crowd cost but can stop gameplay animation.
- `fm_wasm_fragmentation_oom_scene_transition` (D13) **pairs_with** `ch_soak_test_memory_leaks` (D14): Transition loops reveal growth and fragmentation.
- `ch_soak_test_memory_leaks` (D14) **same_root_cause** `fm_threejs_shadow_internal_depth_material_not_disposed` (D13): Repeated load and dispose loops are the shared detection method for these growth failures.
- `fm_babylon_instantiate_models_duplicates_skeletons_leak` (D13) **pairs_with** `ch_soak_test_memory_leaks` (D14): Soak loops reveal growth.
- `fm_bevy_asset_unloaded_when_last_handle_dropped` (D13) **pairs_with** `ch_addressables_bundle_refcount_soak` (D14): Reference-counted asset lifetimes in Unity Addressables.
- `fm_foliage_alpha_overdraw_disables_early_z` (D13) **pairs_with** `ch_particle_alpha_overdraw` (D10): Alpha overdraw from large transparent particles.
- `fm_foliage_alpha_overdraw_disables_early_z` (D13) **pairs_with** `fm_foliage_distant_leaves_vanish_mipmap_alpha` (D08): Alpha handling also affects distant leaves.
- `fm_foliage_distant_leaves_vanish_mipmap_alpha` (D08) **pairs_with** `fm_foliage_alpha_overdraw_disables_early_z` (D13): Same masked-material path.
- `fm_godot_web_sample_playback_memory_leak` (D10) **same_root_cause** `fm_godot_ios_web_silent_reload_audio_or_streaming` (D13): Both are Godot web audio regressions that end in a crashed or reloaded browser tab; this one is the 4.3 sample leak, the other the 4.4.1 iOS WebKit leak.
- `fm_godot_web_sample_playback_memory_leak` (D10) **pairs_with** `fm_wasm_heap_growth_contiguous_block_mobile` (D13): Web export memory growth can exhaust the browser tab.
- `fm_roblox_client_physics_stops_outside_streamed_areas` (D13) **pairs_with** `fm_roblox_adaptive_stepping_changes_simulation_stability` (D06): Workspace settings change how Roblox physics behaves.
- `fm_threejs_shadow_internal_depth_material_not_disposed` (D13) **pairs_with** `ch_threejs_dispose_gpu_memory` (D05): General three.js disposal rules.
- `fm_unreal_world_partition_actors_missing_or_clustered` (D13) **pairs_with** `ch_chunk_streaming_hitch_budget` (D07): Streaming hitches and popping.
- `fm_runtime_instantiated_prefab_loses_baked_lighting` (D07) **same_root_cause** `ch_unity_shader_stripping_substitutes_similar_variant` (D13): Automatic lightmap and fog mode stripping is a specific case of variants removed because built scenes do not use them.
- `fm_scene_search_by_type_repeated_every_frame` (D13) **same_root_cause** `ch_horde_spatial_grid_data_layout` (D03): Both are per-frame costs that grow faster than the object count in crowd scenes.
- `fm_texture_read_write_keeps_cpu_copy` (D08) **pairs_with** `fm_unity_allocator_retains_peak_memory` (D13): Readable textures keep an extra CPU copy that raises the memory peak.
- `fm_roblox_atomic_container_model_streams_whole_map` (D07) **same_root_cause** `ch_roblox_streaming_waitforchild` (D13): That node recommends Atomic so descendants arrive together; this node covers the opposite failure when the Atomic model is too large.
- `fm_roblox_slim_lod_offset_on_large_partial_model` (D07) **same_root_cause** `ch_roblox_slim_distant_composites` (D13): Same SLIM stand-in system; that node covers what SLIM supports and excludes, this one covers misalignment when a large SLIM model is partly streamed.
- `fm_babylon_webgpu_init_resolves_before_internal_clear_ready` (D08) **same_root_cause** `ch_webkit_webgpu_async_pipeline_stalls_rendering` (D13): Both involve WebGPU pipeline preparation that finishes later than the code that uses it expects.
- `fm_phaser_stopped_scene_stays_in_memory` (D13) **same_root_cause** `fm_scene_restart_duplicates_long_lived_listeners` (D05): Both are Phaser scene lifecycle leftovers; here the leftover is the stopped scene itself rather than its listeners.
- `fm_playcanvas_mesh_collider_not_released_on_destroy` (D13) **same_root_cause** `ch_threejs_dispose_gpu_memory` (D05): Both leak because engine-owned native or GPU resources are not released on destroy.
- `fm_unity_dynamic_batching_breaks_local_space_vertex_animation` (D09) **same_root_cause** `fm_static_batch_split_by_material_lightmap_scale_or_limit` (D13): Both concern Unity batching changing how objects are rendered.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_performance`, `qr_playtest_ready` (Triggers B & C).
- **Detailed References:** [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [ROBLOX_LIFECYCLE_OUTLINE.md](../../lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md) · [GENERAL_GAMING_LIFECYCLE.md](../../lifecycle/GENERAL_GAMING_LIFECYCLE.md)
- **Challenge Nodes:** `ch_android_vulkan_fallback`, `ch_mobile_frame_pacing_touch_latency`, `ch_mobile_thermal_budget`, `ch_pipeline_stutter`, `ch_pc_vsync_input_lag`, `ch_unity_gc_spikes_pooling`, `ch_roblox_streaming_waitforchild`, `ch_roblox_streamout_cleanup_leak`, `ch_roblox_mobile_memory_oom` (look up with `scripts/qr.py --id` or `--neighbors`).

### Wave 15 challenge nodes (3)

Merged from the Wave 15 research streams (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Babylon.js memory grows as PBRCustomMaterial instances are created and disposed** (`fm_babylon_pbrcustommaterial_shader_store_leak_on_dispose`; engine babylon; platforms web; code type js_ts; game types any)
  - Symptom: My app slowly uses more memory as custom PBR materials are created and disposed.
  - Fix: PBRCustomMaterial stored its generated shader source under per-instance custompbr_* keys in Effect.ShadersStore, and those entries were not removed when the material was disposed. Upgrade to a version that removes the generated vertex and pixel shader entries during PBRCustomMaterial.dispose, or remove those keys yourself after disposing such materials. Confirm with a repeated create-and-dispose loop that the shader store size returns to its baseline.
  - Root cause: A per-instance cache entry that is not removed when its owner is disposed accumulates for every create-dispose cycle.
  - Self-check (measure): Create and dispose many PBRCustomMaterial instances in a loop and count entries in Effect.ShadersStore. Pass when: The shader store entry count returns to its baseline after disposal.
  - Sources: https://forum.babylonjs.com/t/pbrcustommaterial-shadersstore-memory-leak-on-dispose/63452
- **A MonoGame Android game slows down after a few minutes** (`fm_monogame_android_slowdown_from_list_churn_and_removeat_zero`; engine monogame; platforms mobile; code type csharp; game types any)
  - Symptom: My Android game runs fine at first but gets slower after a few minutes.
  - Fix: Repeated allocation and removal of short-lived objects causes garbage collection. Pool objects with separate free and in-use lists and reuse them. When taking an object from a list, avoid RemoveAt(0), which copies the remaining elements; use a Queue and Dequeue, or remove the last element.
  - Root cause: Allocation churn triggers garbage collection, and removing from the front of a list shifts every later element, so both costs grow with play time and object count.
  - Self-check (measure): Play for several minutes on an Android device and record frame time and garbage collections. Pass when: Frame time stays stable and garbage collections do not increase over time.
  - Sources: https://community.monogame.net/t/game-slow-problem-on-android/18850
- **MonoGame content pipeline stores textures uncompressed in XNB files** (`fm_monogame_xnb_texture_not_compressed_color_key`; engine monogame; platforms pc, mobile, console; code type csharp; game types any)
  - Symptom: My XNB textures are much larger than expected, as if compression is not applied.
  - Fix: TextureProcessor options such as ColorKeyEnabled (true by default), ResizeToPowerOfTwo, MakeSquare, PremultiplyAlpha and GenerateMipmaps convert the texture to Vector4 data, and it can then be stored uncompressed unless TextureFormat is set to a compressed format or NoChange is used with platform compression. Set TextureFormat explicitly for the target platform, and check the XNB size.
  - Root cause: Processor options that change the pixel format can bypass the intended compression path, so default settings may store textures uncompressed.
  - Self-check (build): Build content and compare XNB texture sizes with the expected compressed size. Pass when: Texture XNB sizes match the chosen compressed format.
  - Sources: https://community.monogame.net/t/monogame-content-pipeline-xnb-compression-not-compressing/19127, https://github.com/MonoGame/MonoGame/blob/b21463b419e55b4c898030fc22bee77dabb11210/MonoGame.Framework.Content.Pipeline/Processors/TextureProcessor.cs#L51

### Wave 16 challenge nodes (2)

Merged from verified local-triage drafts (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Unity static batching makes the built level data huge** (`fm_unity_static_batching_inflates_level_size`; engine unity; platforms mobile; code type none; game types any)
  - Symptom: After building, level data takes most of the build size.
  - Fix: Reduce the geometry of scenery assets before marking them Batching Static, or use GPU instancing for many repeated meshes.
  - Root cause: Static batching copies each instance's geometry into the combined level mesh, so repeated high-poly meshes multiply the stored data.
  - Self-check (build): Inspect the build report's size by category and compare level size with static batching on and off. Pass when: Level data stays within the size budget.
  - Sources: https://gamedev.stackexchange.com/q/162340
- **Android GLSurfaceView in RENDERMODE_WHEN_DIRTY stops drawing** (`fm_android_render_when_dirty_requestrender_inside_ondrawframe`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: A GLSurfaceView set to RENDERMODE_WHEN_DIRTY goes black and stops updating.
  - Fix: Call requestRender() from outside onDrawFrame(), from the thread or event that changes what should be drawn.
  - Root cause: On-demand rendering waits for an external wake-up, so requesting a redraw only from inside the draw callback cannot start it.
  - Self-check (runtime): Trigger a state change from the UI thread and confirm onDrawFrame runs. Pass when: Each state change produces a redraw.
  - Sources: https://gamedev.stackexchange.com/q/47606

### Wave 17 challenge nodes (2)

Merged from verified local-triage drafts (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Cocos2d bullet pool built on NSMutableArray still drops frame rate** (`fm_cocos2d_bullet_pool_with_mutable_array_drops_fps`; engine cocos; platforms mobile; code type swift_objc; game types shooter)
  - Symptom: Firing bullets drops the frame rate by about 10 to 15 FPS even after a bullet pool was added.
  - Fix: Pre-allocate the bullets once into a fixed array of pointers, give each bullet an in-use flag, and find a free bullet by scanning from the last used index instead of allocating and freeing objects.
  - Root cause: Creating and destroying bullets, and managing them through NSMutableArray, causes memory operations and fragmentation during play.
  - Self-check (measure): Fire continuously for a minute and record frame rate and allocations. Pass when: Frame rate stays steady and no bullets are allocated during play.
  - Sources: https://gamedev.stackexchange.com/q/24028
- **Cocos Creator bundle.load still takes time for an already loaded asset** (`fm_cocos_creator_bundle_load_repeats_work_for_cached_asset`; engine cocos; platforms web, mobile; code type js_ts; game types any)
  - Symptom: After preloading, calling bundle.load again on the same asset still logs a delay each time.
  - Fix: Use bundle.get to retrieve an asset that is already loaded in the bundle instead of calling bundle.load again.
  - Root cause: bundle.load goes through the load path even when the asset is cached; bundle.get returns the cached asset directly.
  - Self-check (measure): Time repeated retrievals of a preloaded asset with bundle.load and with bundle.get. Pass when: bundle.get returns without the repeated load delay.
  - Sources: https://forum.cocos.org/t/topic/160469

### Wave 18 challenge nodes (2)

Added by Wave 18 thin-coverage research (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **GDevelop memory grows on every scene change with tile maps** (`fm_gdevelop_tilemap_children_leak_webgl_buffers_on_scene_change`; engine gdevelop; platforms pc, mobile, web; code type visual_scripting, js_ts; game types any)
  - Symptom: Each time a scene containing Tile Map objects is unloaded, memory grows, and in a game with large Tiled maps and menu and level round trips the tab crashed after a few changes.
  - Fix: Update to a GDevelop version that includes the fix that destroys tile map geometries and buffers when tile map objects are destroyed.
  - Root cause: The tile map renderer destroyed its PixiJS container without its children, so each child tilemap kept its vertex geometry and buffers registered in the renderer for the whole session; the collision mask renderer also created a graphics object it never destroyed.
  - Self-check (measure): Switch back and forth between two scenes with tile maps several times and count managed geometries and buffers. Pass when: The counts stay constant after the first round trip.
  - Sources: https://github.com/4ian/GDevelop/issues/9261
- **Armory native builds run too fast on a 120 Hz monitor** (`fm_armory_native_builds_run_fast_on_high_refresh_monitors`; engine armory; platforms pc; code type haxe; game types any)
  - Symptom: Krom and Windows builds play at a higher speed on a 120 Hz monitor, and the Krom build also plays audio at a higher pitch, while the browser build is normal.
  - Fix: Update to an Armory version that reads the monitor refresh rate in Krom Windows builds, or set an FPS limit. A temporary workaround changed Kha's scheduler to use 1.0 / 120.0 for a 120 Hz display.
  - Root cause: The display frequency was hardcoded to 60 for all platforms except html5, so timing assumed 60 Hz on a 120 Hz monitor.
  - Self-check (measure): Run the native build on a 120 Hz monitor and time a known animation. Pass when: The game runs at the same speed as the browser build.
  - Sources: https://github.com/armory3d/armory_legacy/issues/3014

### Wave 19 challenge nodes (11)

Merged from verified local-triage drafts (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **OpenGL ES loading blocks the animation on an iOS loading screen** (`ch_ios_gl_load_resources_on_background_thread_sharegroup`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: Textures, models and other GL assets must load while the game still shows animation, but loading on the rendering context stalls the display.
  - Fix: Create a second EAGLContext on a background thread with the same sharegroup as the main context, and load resources on that context. The main context can then bind and use the loaded objects.
  - Root cause: A single GL context has to do both rendering and resource creation, so loading blocks rendering.
  - Self-check (runtime): Load assets on the sharegroup context while an animation plays on the main context. Pass when: The animation keeps running during loading and the assets render afterwards.
  - Sources: https://gamedev.stackexchange.com/q/53382
- **Texture2D.GetData fails on MonoGame for iOS** (`fm_monogame_ios_texture2d_getdata_not_implemented`; engine monogame; platforms mobile; code type csharp; game types any)
  - Symptom: A game ported from XNA to iOS with MonoGame calls Texture2D.GetData to read pixel data, and the call does not work on iOS.
  - Fix: Save the needed pixel data ahead of time to a binary file, then load that file on iOS instead of calling GetData. The reported port used WinRT StorageFile and DataWriter on Windows to write the file and DataReader to read it.
  - Root cause: GetData is not implemented in the iOS backend of MonoGame.
  - Self-check (runtime): Run the port on iOS and read the pre-saved pixel data file. Pass when: The pixel data loads without calling GetData.
  - Sources: https://gamedev.stackexchange.com/q/66517
- **Updating an OpenGL ES texture keeps copying pixels from an existing memory block** (`ch_ios_gl_update_texture_through_mapped_pixel_buffer`; engine ios; platforms mobile; code type unknown; game types any)
  - Symptom: Pixel data already lives in a memory block, but each texture update goes through glTexImage2D or glTexSubImage2D, which uploads the data again.
  - Fix: glTexImage2D only uploads image data, so instead bind the texture to a pixel buffer and map that buffer with glMapBuffer(GL_PIXEL_UNPACK_BUFFER_ARB, ...) to get a pointer to the pixel data.
  - Root cause: not stated
  - Self-check (runtime): Map the pixel buffer, write pixels through the pointer, and draw the texture. Pass when: The texture shows the written pixels.
  - Sources: https://gamedev.stackexchange.com/q/29353
- **Android game reloads all textures after every pause because surfaceDestroyed is treated as context loss** (`fm_android_surfacedestroyed_mistaken_for_gl_context_loss`; engine android; platforms mobile; code type java_kotlin, cpp; game types any)
  - Symptom: After the app is minimized and restored, the game reloads its GL resources, or sometimes shows a black screen, even though the GL context was kept.
  - Fix: Call GLSurfaceView.setPreserveEGLContextOnPause(true) after creating the view, and do not use GLSurfaceView.surfaceDestroyed as the signal that the context was lost. Reload only when onSurfaceCreated is called again; if it is not called, the old GL resources are still valid.
  - Root cause: surfaceDestroyed runs around onPause and onStop even when the context is not destroyed, so treating it as context loss triggers needless reloads.
  - Self-check (runtime): Minimize and restore the app several times and log onSurfaceCreated. Pass when: Textures are reloaded only when onSurfaceCreated runs, and no black screen appears.
  - Sources: https://gamedev.stackexchange.com/q/171908
- **Large 2048x2048 textures may exceed an Android device's texture size limit** (`ch_android_query_max_texture_size_before_loading_large_textures`; engine android; platforms mobile; code type unknown; game types any)
  - Symptom: A game wants to use 2048x2048 textures, but not every Android device supports that size.
  - Fix: Query GL_MAX_TEXTURE_SIZE at startup; if it is below 2048, warn the user or load lower-resolution assets.
  - Root cause: not stated
  - Self-check (runtime): Run on a device with a lower texture size limit. Pass when: The game detects the limit and uses smaller assets or warns.
  - Sources: https://gamedev.stackexchange.com/q/49963
- **Android device dims and sleeps during play** (`ch_android_keep_screen_awake_with_wake_lock`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: The device dims the screen and suspends while the game is idle between inputs.
  - Fix: Acquire a PowerManager wake lock such as SCREEN_DIM_WAKE_LOCK to keep the screen and CPU awake, and release it when it is no longer needed.
  - Root cause: The OS dims the screen and suspends the CPU after inactivity.
  - Self-check (runtime): Leave the game without input past the screen timeout. Pass when: The screen stays on.
  - Sources: https://gamedev.stackexchange.com/q/105201
- **Android texture compression strategy for textures with alpha** (`ch_android_texture_compression_with_alpha_etc1`; engine android; platforms mobile; code type unknown; game types any)
  - Symptom: Uncompressed textures use too much GPU memory, and ETC1 compression has no alpha channel.
  - Fix: Use ETC1 for textures without alpha. For textures with alpha, reduce PNG size with pngquant on older GL versions, or on OpenGL ES 2.0 and later combine separate ETC1 color and alpha textures in a shader.
  - Root cause: Uncompressed textures use excessive GPU memory, and ETC1 does not store alpha.
  - Self-check (measure): Compare GPU memory before and after compression. Pass when: Memory drops and alpha textures still render correctly.
  - Sources: https://gamedev.stackexchange.com/q/75122
- **Unity URP game drops frames on low-end Android devices** (`fm_unity_urp_android_low_end_fps_drop`; engine unity; platforms mobile; code type csharp; game types any)
  - Symptom: A Unity 2019.4 URP game runs with low FPS on low-end Android phones.
  - Fix: Enable OpenGL ES 2 support, texture streaming and incremental GC, set the C++ compiler configuration to Master, turn off the URP Depth Texture if unused, and disable post-processing and anti-aliasing on cameras that do not need them.
  - Root cause: not stated
  - Self-check (measure): Measure FPS on a low-end Android device before and after. Pass when: FPS improves.
  - Sources: https://gamedev.stackexchange.com/q/186931
- **Android game slows down after bullets are added** (`fm_android_bullets_never_removed_cause_lag`; engine android; platforms mobile; code type java_kotlin; game types platformer)
  - Symptom: The game ran fine until bullets were added, then lagged.
  - Fix: Give each bullet an age or lifetime and remove it from the entity list when it expires or leaves the world; a fade-out can hide the removal.
  - Root cause: Bullets were never removed, so they kept using processor time and memory.
  - Self-check (measure): Fire many bullets and watch frame time and entity count. Pass when: Expired bullets are removed and frame time stays stable.
  - Sources: https://gamedev.stackexchange.com/q/40749
- **Cocos Creator 3.x blur shader is much slower than in 2.x** (`fm_cocos_creator_blur_shader_repeated_division_in_inner_loop`; engine cocos; platforms pc, mobile, web; code type glsl_hlsl_wgsl; game types any)
  - Symptom: A shader in Cocos Creator 3.x runs much slower than the 2.x version.
  - Fix: Move the division by the size and the x-coordinate and x-weight calculations out of the inner loop so they run once, and build sample coordinates directly from x and y to reduce temporary variables. Lowering the downsample render target also raised the frame rate.
  - Root cause: The inner loop repeated the division and coordinate and weight calculations.
  - Self-check (measure): Profile the shader before and after. Pass when: Frame rate improves.
  - Sources: https://forum.cocos.org/t/topic/164829
- **Cocos Creator memory stays high because dependent resources are not released** (`fm_cocos_creator_loader_release_leaves_dependent_resources`; engine cocos; platforms mobile; code type js_ts; game types any)
  - Symptom: On lower-end phones, memory stays high after switching maps and characters, even after releasing unused loaded resources.
  - Fix: Track each loaded resource and its dependencies by reference in a loader owned by each module, screen or scene, and on release free only the resources that no other loader still uses.
  - Root cause: Releasing a resource does not release its dependencies, and releasing dependencies directly can free resources still in use.
  - Self-check (measure): Switch scenes repeatedly and watch memory. Pass when: Memory returns to baseline after release.
  - Sources: https://forum.cocos.org/t/topic/62521

### Wave 20 challenge nodes (1)

Added by Wave 20 thin-coverage research (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Destroying PixiJS geometry leaks WebGL vertex array objects** (`ch_pixijs_geometry_destroy_leaks_webgl_vaos`; engine pixijs; platforms web, mobile; code type js_ts; game types any)
  - Symptom: Geometry.destroy() never deletes the geometry's WebGL vertex array object, so VAOs leak for the lifetime of the page. Present in 8.19.0 and 8.20.1.
  - Fix: Update to PixiJS 8.21.0, where the fix is included. The earlier workaround was to call unload() before destroy().
  - Root cause: destroy() removed all listeners before calling unload(), and the unload event was the only trigger for deleting the VAO.
  - Self-check (measure): Create and destroy geometries repeatedly and count unload listener calls or GPU objects. Pass when: Each destroyed geometry fires its unload listener once.
  - Sources: https://github.com/pixijs/pixijs/issues/12212

### Wave 30 challenge nodes (3)

Added by Wave 30 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **PlayCanvas vector and color class fields without initializers make V8 allocate on every float write** (`fm_playcanvas_math_class_fields_without_initializer_allocate`; engine playcanvas; platforms web, mobile; code type js_ts; game types any)
  - Symptom: A game that updates transforms often shows regular garbage-collection stutters on low-end Android phones.
  - Fix: Update to an engine version that fixes the math classes. On an affected download build, stripping the generated undefined field assignments from the Vec2, Vec3, Vec4, Quat and Color constructors removed the allocations.
  - Root cause: Class fields declared without an initializer are set to undefined before the constructor stores a number, so V8 stores later float writes as heap numbers instead of unboxed doubles.
  - Self-check (runtime): Profile allocations while moving many entities on a low-end Android device. Pass when: Float writes to math objects no longer allocate, and GC stutters drop.
  - Sources: https://github.com/playcanvas/engine/issues/9986

- **MonoGame Vulkan scenes with many draws overflow the 4 MiB uniform ring buffer** (`fm_monogame_vulkan_uniform_ringbuffer_overflow`; engine monogame; platforms pc; code type csharp; game types any)
  - Symptom: A large scene shows visual artifacts in release builds, or hits an assertion and crashes in debug builds. VR makes it worse because draws are doubled.
  - Fix: Update to a MonoGame version that includes pull request 9271, which fixes the uniform ring buffer overflow.
  - Root cause: The native Vulkan backend used a 4 MiB uniform ring buffer, which is too small once many objects are drawn in one frame.
  - Self-check (runtime): Render a scene with many objects on Vulkan, including a VR target, and check for artifacts or the assertion. Pass when: The scene renders without uniform buffer overflow artifacts or assertions.
  - Sources: https://github.com/MonoGame/MonoGame/issues/9269

- **A GLSL loop can cost as much as its maximum iteration count even when most pixels exit early** (`fm_webgl_shader_loop_cost_follows_slowest_thread_and_unroll_bound`; engine webgl; platforms web; code type js_ts; game types any)
  - Symptom: A fragment shader loop, such as a BVH traversal, stays slow even when many rays finish after few iterations.
  - Fix: Split the work into multiple passes with a lower maximum iteration count, and compare compiled shader length for different bounds. Early exit is not always free.
  - Root cause: Threads in a wave run together, so the wave takes as long as the slowest thread, and the compiler may unroll the loop up to its upper bound.
  - Self-check (runtime): Time the shader with a high loop bound and with the work split into smaller passes. Pass when: The split passes reduce the cost caused by the maximum iteration count.
  - Sources: https://stackoverflow.com/questions/56840603, https://stackoverflow.com/a/56840796, Attribution: Stack Overflow question 56840603 by 7379920; answer 56840796 by 135769; licensed CC BY-SA 4.0; content paraphrased

### Wave 32 challenge nodes (1)

Added by Wave 32 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **PlayCanvas omni and spot lights with intensity 0 still cost GPU time** (`fm_playcanvas_zero_intensity_lights_still_fully_evaluated`; engine playcanvas; platforms web; code type js_ts; game types any)
  - Symptom: Omni or spot lights whose intensity is set to 0 still add GPU cost, even though they contribute no light.
  - Fix: Set enabled to false on lights that should not contribute, instead of setting intensity to 0. Expect a one-time shader variant switch when a light is disabled, which cost about 90 ms on the first debug frame in the report. Update to an engine version that skips zero-intensity lights.
  - Root cause: Lights with intensity 0 were still included in lighting evaluation, so the shader did the full light calculation for lights that add nothing.
  - Self-check (runtime): Measure GPU frame time with two omni lights at intensity 0, then with those lights disabled. Pass when: Disabling the lights reduces GPU time; in the report the median fell from about 5.5 ms to about 4.5 ms.
  - Sources: https://github.com/playcanvas/engine/issues/10293

## Wave 36: Challenge Playbook & Micro-Insights

### Querying an auto-disposed Babylon.js PhysicsBody inside a render-loop observable crashes the entire app (`ch_babylon_disposed_physicsbody_renderloop_crash`)
- **Platforms / Engine / Language:** web | `babylon` | js_ts
- **Symptom:** Disposing a mesh while a render-loop observable still queries its PhysicsBody throws an uncaught exception that halts the entire Babylon.js render loop.
- **Fix:** Guard render-loop physics queries with if (!body.isDisposed) and detach any per-body render-loop observers inside mesh.onDisposeObservable.
- **Self-check (runtime):** Dispose an active physics mesh mid-frame while a render-loop observer is attached and assert the next 10 frames execute with zero uncaught exceptions. Pass when: Render loop continues cleanly after mesh disposal with zero PhysicsBody exceptions.
- **Micro-insights:** Babylon maintainers intentionally omit internal disposal guards across physics methods to avoid bundle bloat and per-call performance overhead; callers own disposal checks.
- **Sources:** https://forum.babylonjs.com/t/exception-when-querying-data-from-a-disposed-physicsbody/63553

### Per-frame matrix and vector allocations in WebXR draw loops trigger GC stutters and VR discomfort (`ch_webxr_per_frame_matrix_allocation_gc_stutter`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** WebXR scene hits target frame rate on average but exhibits periodic micro-freezes or reprojection spikes every few seconds.
- **Fix:** Pre-allocate a fixed set of reusable scratch matrices, quaternions, and vectors outside the render loop ('register-style' object pooling) and overwrite them in place each frame.
- **Self-check (measure):** Record a 10-second Performance/Memory allocation timeline during an active WebXR render loop and inspect per-frame heap allocation rate. Pass when: Steady-state WebXR render loop allocates near-zero objects per frame with zero GC-induced frame drops.
- **Micro-insights:** Even small per-object mat4 allocations multiply by object count x 2 eyes x 90-120 Hz, quickly generating tens of thousands of short-lived objects per second.
- **Sources:** https://developer.mozilla.org/en-US/docs/Web/API/WebXR_Device_API/Performance

### Linux Snap Chromium falls back to CPU SwiftShader for WebGPU, collapsing FPS vs WebGL2 (`ch_babylon_webgpu_linux_snap_chromium_swiftshader_fallback`)
- **Platforms / Engine / Language:** web, pc | `babylon` | js_ts
- **Symptom:** A WebGPU scene that runs smoothly on WebGL2 suddenly collapses to single-digit FPS on Linux Chromium.
- **Fix:** Inspect navigator.gpu.requestAdapter() (checking adapter.isFallbackAdapter or adapter info for SwiftShader/software rendering) and automatically fall back to WebGL2 when only a software WebGPU adapter is available.
- **Self-check (runtime):** Request a WebGPU adapter at startup, log adapter.isFallbackAdapter and adapter info, and assert software adapters route to WebGL2. Pass when: Software WebGPU adapters automatically select hardware WebGL2 instead of SwiftShader.
- **Micro-insights:** Preferring WebGPU blindly whenever navigator.gpu exists can downgrade performance by 10x on systems where WebGPU is software-emulated while WebGL2 is hardware-accelerated.
- **Sources:** https://forum.babylonjs.com/t/webgpu-fps-drop-on-linux/63500

### React Three Fiber useLoader/useGLTF suspend-react cache retains memory even after calling .dispose() (`ch_threejs_r3f_useloader_suspend_cache_survives_dispose`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** Memory usage does not decrease after unmounting 3D scenes and calling .dispose() on Three.js resources in a React Three Fiber app.
- **Fix:** Explicitly evict cached assets via useGLTF.clear(url) or useLoader.clear(Loader, url) (from suspend-react) alongside Three.js GPU .dispose() calls when unloading levels or scenes.
- **Self-check (measure):** Mount and unmount a heavy GLTF scene 5 times, calling .dispose() and useGLTF.clear(url), and compare Chrome DevTools Heap Snapshots. Pass when: Retained GLTF buffers and JS heap return to baseline after unmount + GC.
- **Micro-insights:** Every R3F loader hook exposes a .clear(url) method backed by suspend-react to drop the retained asset entry.
- **Sources:** https://discourse.threejs.org/t/r3f-dispose-not-working-memory-is-not-reduced/47924

### Three.js WebGLRenderer.dispose() cannot release a canvas's bound WebGL context attributes for reuse (`ch_threejs_webglrenderer_dispose_canvas_context_locked`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** Disposing a WebGLRenderer and instantiating a new one on the same <canvas> with different antialias/alpha/preserveDrawingBuffer options silently ignores the new settings or leaks context state.
- **Fix:** Remove and replace the <canvas> DOM element whenever recreating a WebGLRenderer with different context attributes (or reuse the single renderer instance instead of disposing/recreating).
- **Self-check (runtime):** Swap renderer context settings (e.g., antialias false -> true) by replacing the canvas DOM node and verify gl.getContextAttributes() reflects the new configuration. Pass when: New WebGLRenderer reports the requested context attributes with no orphaned contexts.
- **Micro-insights:** HTMLCanvasElement permanently locks its context type and creation attributes on the very first getContext() invocation.
- **Sources:** https://discourse.threejs.org/t/webglrenderer-dispose-does-not-release-passed-in-canvas/62160

### Unaligned WebGPU GPUQueue.writeBuffer partial vertex updates overwrite neighboring bytes with zeros (`ch_babylon_webgpu_writebuffer_4byte_alignment_zero_overwrite`)
- **Platforms / Engine / Language:** web | `babylon` | js_ts
- **Symptom:** Partial dynamic updates to a WebGPU vertex buffer corrupt adjacent vertices or zero out bytes immediately before/after the written slice.
- **Fix:** Align all partial buffer update offsets and byte lengths to 4-byte boundaries before calling writeBuffer (or stage sub-4-byte edits into a 4-byte-aligned CPU shadow copy and upload the aligned range).
- **Self-check (runtime):** Write a known sentinel pattern into a WebGPU buffer, perform a partial update at an aligned slice, and read back neighboring bytes to verify none were zeroed. Pass when: Adjacent sentinel bytes remain intact after partial writeBuffer updates.
- **Micro-insights:** WebGPU spec mandates 4-byte alignment on GPUQueue.writeBuffer bufferOffset and size; MDN summaries have historically been imprecise on chunked partial updates.
- **Sources:** https://forum.babylonjs.com/t/webgpu-writebuffer-overwrites-with-zeros-in-special-cases/56159

### Babylon.js onAfterPhysicsObservable fires once per render frame, and 1000/60 fixed substeps stutter on >60 Hz displays (`ch_babylon_onafterphysicsobservable_runs_per_frame_not_substep`)
- **Platforms / Engine / Language:** web, pc, vr | `babylon` | js_ts
- **Symptom:** Physics callbacks run at 120 Hz instead of 60 Hz, or locking setSubTimeStep(1000/60) produces visibly juddery motion on 90/120/144 Hz screens.
- **Fix:** Do not assume onAfterPhysicsObservable equals one fixed physics tick; either use deterministic fixed-step accumulation with render-frame transform interpolation or scale substep budgets cleanly for high-refresh displays.
- **Self-check (measure):** Run on a 120 Hz display (or simulated 120 fps loop) and verify moving physics bodies advance smoothly every frame without alternating 0-delta/2-delta steps. Pass when: Per-frame visual displacement variance stays smooth across 60 Hz and 120 Hz refresh rates.
- **Micro-insights:** Exact threshold: forcing setSubTimeStep(1000/60) (~16.67 ms) introduces visible motion judder on displays exceeding 60 Hz (90/120/144 Hz) unless rendered transforms are interpolated.
- **Sources:** https://forum.babylonjs.com/t/is-onafterphysicsobservable-called-every-frame-or-every-physics-tick/61071

### Roblox Heartbeat waypoint distance checks overshoot at variable FPS and conflict with position Tweens (`ch_roblox_heartbeat_waypoint_distance_overshoot_and_tween_fight`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Tower defense or AI enemies stall at waypoints until a rotation tween finishes, or jitter/overshoot waypoints during frame-rate dips.
- **Fix:** Capture the initial direction vector to the waypoint before the move loop and detect passage when initialDir:Dot(currentDir) <= 0 (sign flip), and never run a Tween that overwrites position while a Heartbeat loop moves the same CFrame/PrimaryPart.
- **Self-check (runtime):** Simulate an AI unit traversing sharp waypoints under both 60 fps and artificial 15 fps dt spikes and assert every waypoint completes in order without stalling. Pass when: Zero missed waypoints and zero tween-induced stalls across 15-120 fps.
- **Micro-insights:** Dot-product sign-flip arrival detection (initialDir:Dot(currentDir) <= 0) is invariant to frame rate and walk speed, eliminating distance-epsilon tunneling.
- **Sources:** https://devforum.roblox.com/t/hearbeatwait-behaving-strangely-after-being-declared/5049481

### Single-sample Roblox Player:GetNetworkPing() readings jitter wildly (30-400 ms) without rolling smoothing (`ch_roblox_getnetworkping_jitter_rolling_average`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Ping HUD flickers erratically between 30 ms and 400 ms or adaptive netcode thresholds flap on transient spikes.
- **Fix:** Smooth Player:GetNetworkPing() * 1000 over a rolling sample window (or EMA) for network-layer latency; use a RemoteFunction round-trip ping only when you explicitly need application-level script + replication latency.
- **Self-check (measure):** Sample both raw and 10-sample rolling-average GetNetworkPing() * 1000 over 60 seconds and verify HUD/threshold jitter stays bounded. Pass when: Smoothed ping display avoids single-tick 30->400 ms UI flapping.
- **Micro-insights:** GetNetworkPing() returns seconds (multiply by 1000 for ms) and reflects transport estimates only, excluding Lua script queue delays. Roblox Creator Documentation: Player:GetNetworkPing() returns isolated round-trip network latency in seconds and excludes data deserialization or processing. The rolling average itself is a smoothing choice; confirm it with the self-check.
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased
- **Sources:** https://create.roblox.com/docs/reference/engine/classes/Player#GetNetworkPing https://create.roblox.com/docs/reference/engine/classes/RemoteFunction#InvokeServer

## Wave 44: Challenge Playbook & Micro-Insights

### Roblox Model:RemovePersistentPlayer() does not necessarily unload the model right away (`ch_roblox_remove_persistent_player_does_not_immediately_unload`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A model remains on a player's client after the game stops making it persistent for that player.
- **Root cause:** Model:RemovePersistentPlayer() only changes behavior when Model.ModelStreamingMode is Enum.ModelStreamingMode.PersistentPerPlayer. After removal, the model is treated as Enum.ModelStreamingMode.Atomic for that player and remains while it is within the target streaming radius.
- **Fix:** Set Model.ModelStreamingMode to PersistentPerPlayer in Studio or a server Script before using AddPersistentPlayer() and RemovePersistentPlayer(). Do not treat the removal call as a signal that memory was freed; wait until the area streams out, and destroy the model only if nobody needs it.
- **Self-check (runtime):** In a streaming-enabled test, make a model persistent for a player, remove persistence once while the player is nearby and once while far away, and record whether the client still has the model. Pass when: Memory or lifecycle tests wait for actual streaming state rather than expecting immediate removal, and every per-player persistent model uses PersistentPerPlayer.
- **Micro-insights:** Synopsis: Replication and streaming operations that are asynchronous or server-controlled (syn_D13_6_w44). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01. Consider but test (consider_but_test, low confidence): Calling RemovePersistentPlayer() before moving a player away may reduce the time a distant model remains on that client. Test: Compare the time until the client loses the model when persistence is removed before and after the player moves away.
- **Linked challenges:** `pairs_with` `ch_roblox_replication_focus_calls_from_localscript_do_nothing`: Both control which world content is streamed to a player.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-44-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Model)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Adding or removing a Roblox player's replication focus from a LocalScript has no effect (`ch_roblox_replication_focus_calls_from_localscript_do_nothing`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A client-side spectator or camera script asks to stream another area, but that area never loads, or an old area keeps streaming after the client tries to remove the focus.
- **Root cause:** Player:AddReplicationFocus() and Player:RemoveReplicationFocus() should only be called on the server and have no effect when called from a LocalScript. Both also have no effect when streaming is disabled.
- **Fix:** Call both methods from a server Script. If a client needs another area, send a request through a RemoteEvent and let the server validate it. Remove the same part that was added when the extra focus is no longer needed.
- **Self-check (runtime):** In a streaming-enabled server test, add and remove a distant replication focus from the server and from a LocalScript, and record which parts arrive and leave on the client. Pass when: All replication-focus changes run on the server, and every added focus is removed when its camera or viewer no longer needs it.
- **Micro-insights:** Synopsis: Replication and streaming operations that are asynchronous or server-controlled (syn_D13_6_w44). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_terrain_region_snapshots_do_not_replicate`: Shared world state is controlled on the server.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-44-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Player)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Changing Roblox Workspace.ReplicationFrequency during a game does not change the current server (`ch_roblox_replication_frequency_only_read_at_server_start`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A script changes Workspace.ReplicationFrequency to reduce network load, but replication in the running server appears unchanged.
- **Root cause:** Workspace.ReplicationFrequency is an Enum.ReplicationMode value. It applies only when Workspace.NextGenerationReplication is enabled. The server reads it once when it starts, and a change takes effect in the next server session. Workspace.NextGenerationReplication is NotScriptable, so a game script cannot read or switch it.
- **Fix:** Enable the alternate replication system in Studio settings before relying on this property, and configure Workspace.ReplicationFrequency before the server starts. Restart the server to apply later changes. For immediate load reduction, change the number of objects or updates the game itself produces.
- **Self-check (runtime):** Start two server sessions with different ReplicationFrequency settings under the alternate replication system, and separately change the setting mid-session; compare replication behavior. Pass when: The setting is configured before server start, and no runtime load-control script depends on changing it mid-session.
- **Micro-insights:** Synopsis: Replication and streaming operations that are asynchronous or server-controlled (syn_D13_6_w44). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_replication_focus_calls_from_localscript_do_nothing`: Replication settings depend on server configuration.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-44-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Workspace)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A Roblox loading bar based on ContentProvider.RequestQueueSize jumps or goes backward (`ch_roblox_contentprovider_requestqueuesize_unreliable_loading_bar`)
- **Platforms / Engine / Language:** roblox, vr | `roblox` | luau
- **Symptom:** The loading progress bar moves backward, stalls, or reports completion too early.
- **Root cause:** ContentProvider.RequestQueueSize counts items still waiting to download. New assets enter the client's queue when first used or when ContentProvider:PreloadAsync() is called, so the count can increase as well as decrease and does not give the total amount of work.
- **Fix:** Preload only essential assets and calculate progress from the number of those assets that have finished loading. The documentation suggests loading assets one at a time to display progress.
- **Self-check (runtime):** Load a fixed list of assets, start additional asset use during loading, and record both RequestQueueSize and the completed-asset ratio. Pass when: The displayed progress never decreases during one loading phase and reaches completion only after the required assets finish.
- **Micro-insights:** Synopsis: Loading progress, retries and delayed asset data (syn_D13_1_w44). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_preloadasync_skips_surfaceappearance_and_materialvariant`: Both concern measuring and completing Roblox preloading.; `pairs_with` `ch_phaser_video_loader_completes_before_video_downloads`: Loader state can differ from the actual availability of content.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-44-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-44-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/ContentProvider)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Changing a three.js BufferAttribute usage after the first render does not change the GPU buffer (`ch_threejs_bufferattribute_usage_fixed_after_first_upload`)
- **Platforms / Engine / Language:** web, vr | `threejs` | js_ts
- **Symptom:** A frequently updated particle or trail buffer was created as static, and switching it to DynamicDrawUsage later does not affect the existing WebGL buffer.
- **Root cause:** WebGLRenderer passes attribute.usage to gl.bufferData() only when it creates the buffer. Later updates write data with gl.bufferSubData() and do not change usage. setUsage() only stores the new value on the attribute.
- **Fix:** Call setUsage(THREE.DynamicDrawUsage) before the first render for buffers that change often. If the usage must change later, create a new buffer attribute with the desired usage before its next render.
- **Self-check (runtime):** Scan geometries for buffer attributes whose data is updated every frame and compare their initial usage; instrument WebGL calls to record the usage passed at buffer creation. Pass when: Every frequently updated buffer has its intended usage before its first upload.
- **Micro-insights:** Synopsis: Geometry buffer settings and memory that later calls do not change (syn_D13_2_w44). API names were checked against three.js r188. Consider but test (consider_but_test, low confidence): Recreating a frequently updated static buffer as a new DynamicDrawUsage buffer may improve frame time on some devices. Test: Measure upload and frame times for the same updates with a static buffer and a newly created DynamicDrawUsage buffer on each target device.
- **Failed attempt (context_mismatch):** Calling BufferAttribute.setUsage(THREE.DynamicDrawUsage) and setting needsUpdate after the buffer was rendered. The attribute stores the new usage and the data is uploaded again, but WebGLRenderer does not recreate the buffer with the new usage.
- **Linked challenges:** `pairs_with` `ch_babylon_optimizeindices_does_not_remove_unused_vertices`: Both concern geometry data and when changes affect storage.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-44-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-44-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/core/BufferAttribute.js), [2](https://github.com/mrdoob/three.js/blob/r188/src/renderers/webgl/WebGLAttributes.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

### A three.js texture preallocated with dataReady false stays blank after the image becomes available (`ch_threejs_texturesource_dataready_false_needs_another_update`)
- **Platforms / Engine / Language:** web, vr | `threejs` | js_ts
- **Symptom:** A game allocates texture memory early, fills in the image later, and the rendered surface still does not show the image.
- **Root cause:** When TextureSource.dataReady is false, WebGLRenderer allocates memory if necessary but skips transferring the data, then records the source version as handled. Setting dataReady back to true does not by itself mark the source for another upload.
- **Fix:** After the image is ready, set texture.source.dataReady to true and set texture.source.needsUpdate to true so the next use uploads the pixels.
- **Self-check (runtime):** Create a test texture with dataReady false, render it, then provide pixel data and set dataReady true; capture the result before and after setting source.needsUpdate. Pass when: The texture shows its actual image after the second upload.
- **Micro-insights:** Synopsis: Loading progress, retries and delayed asset data (syn_D13_1_w44). API names were checked against three.js r188.
- **Linked challenges:** `pairs_with` `ch_threejs_compressed_texture_mipmaps_must_be_embedded`: Both depend on how WebGLRenderer uploads texture data.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-44-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-44-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/textures/TextureSource.js), [2](https://github.com/mrdoob/three.js/blob/r188/src/renderers/webgl/WebGLTextures.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

### Babylon.js Mesh.optimizeIndices does not reduce the stored vertex count (`ch_babylon_optimizeindices_does_not_remove_unused_vertices`)
- **Platforms / Engine / Language:** web, vr | `babylon` | js_ts
- **Symptom:** After calling optimizeIndices() on a complex mesh, its vertex arrays still contain the same number of vertices.
- **Root cause:** Mesh.optimizeIndices() remaps indices that refer to duplicate positions and writes the indices back, keeping the original submeshes. It does not remove unused vertices. The work finishes asynchronously and then calls the optional success callback.
- **Fix:** For meaningful vertex-memory savings, remove unused or duplicate vertices when exporting the asset, or use mesh simplification. Measure the result of optimizeIndices() in its success callback rather than immediately after the call. Check that merged vertices do not incorrectly share different normals or UVs, because this method compares positions.
- **Self-check (runtime):** Run optimizeIndices() on a mesh containing unused vertices and duplicate positions, and compare vertex counts, index counts and rendered appearance in the callback. Pass when: The asset meets its vertex budget, preserves its submeshes, and does not show shading or texture changes.
- **Micro-insights:** Synopsis: Geometry buffer settings and memory that later calls do not change (syn_D13_2_w44). API names were checked against Babylon.js 9.40.0.
- **Linked challenges:** `pairs_with` `ch_roblox_remove_persistent_player_does_not_immediately_unload`: Neither call guarantees that memory is freed.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-44-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-44-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/9.40.0/packages/dev/core/src/Meshes/mesh.pure.ts)
- **Attribution:** Babylon.js 9.40.0 source and documentation comments, licensed Apache-2.0; content paraphrased

### Increasing Phaser loader maxRetries does not change files already queued (`ch_phaser_maxretries_applies_only_to_later_files`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** A game raises the loader's retry count during a weak-network situation, but files already added to the loader still fail after the old number of retries.
- **Root cause:** Each Phaser Loader File copies its retry count when the file is created. It uses the file's maxRetries, then the XHR settings' maxRetries, then LoaderPlugin.maxRetries. Changing LoaderPlugin.maxRetries affects only files added afterward.
- **Fix:** Set loader maxRetries before adding files, or pass maxRetries in the individual file configuration for critical assets.
- **Self-check (runtime):** Queue one file, change the loader's maxRetries, queue a second file, and compare the retryAttempts values stored on both files. Pass when: Every critical file has the intended retry count before loading starts.
- **Micro-insights:** Synopsis: Loading progress, retries and delayed asset data (syn_D13_1_w44). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `pairs_with` `ch_phaser_setbaseurl_does_not_redirect_queued_files`: Phaser copies both settings when a file is added.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-44-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/loader/LoaderPlugin.js), [2](https://github.com/phaserjs/phaser/blob/v4.3.0/src/loader/File.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

## Wave 48: Challenge Playbook & Micro-Insights

### libGDX PolygonSpriteBatch costs extra CPU time on mobile GL30 devices because of index buffer uploads (`ch_libgdx_polygonspritebatch_gl30_index_upload_stalls_mobile_gpu`)
- **Platforms / Engine / Language:** mobile, pc | `libgdx` | java_kotlin
- **Symptom:** A game that draws polygon sprites with PolygonSpriteBatch and flushes several times per frame spends more CPU time per frame on mobile GL30 devices than expected.
- **Root cause:** Unlike SpriteBatch, PolygonSpriteBatch uploads new indices on every flush. On GL30 it used IndexBufferObjectSubData, which uploads with glBufferSubData into the same buffer. If the GPU is still drawing from that buffer for an earlier flush, mobile GPUs copy the buffer or stall.
- **Fix:** Update libGDX to a release with the fix (PR #7871), which uses IndexBufferObject on GL30. The pull request measured CPU time falling from 3.01 ms to 1.64 ms on a Mali-G715 device with 20 flushes per frame, with no slowdown on desktop NVIDIA.
- **Self-check (measure):** Measure CPU frame time on a mobile GL30 device with many PolygonSpriteBatch flushes per frame, before and after the update. Pass when: CPU time per frame with many polygon sprite flushes drops or stays the same, and drawing is unchanged.
- **Micro-insights:** Synopsis: Mobile GPU uploads, leaks and frame pacing (syn_D13_4_w48). API names were checked against libGDX source at 57ff8e8 (1.14.3).
- **Linked challenges:** `pairs_with` `ch_libgdx_glframebuffer_dispose_leaks_color_renderbuffers`: Both are libGDX GPU resource problems on mobile devices.
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/blob/57ff8e8013177e3930955761fc7622784736274a/gdx/src/com/badlogic/gdx/graphics/g2d/PolygonSpriteBatch.java), [2](https://github.com/libgdx/libgdx/blob/57ff8e8013177e3930955761fc7622784736274a/gdx/src/com/badlogic/gdx/graphics/Mesh.java), [3](https://github.com/libgdx/libgdx/pull/7871)
- **Attribution:** libGDX source, licensed Apache-2.0; content paraphrased

### libGDX GLFrameBuffer.dispose() leaks color renderbuffers, often multisampled targets recreated on resize (`ch_libgdx_glframebuffer_dispose_leaks_color_renderbuffers`)
- **Platforms / Engine / Language:** pc, mobile | `libgdx` | java_kotlin
- **Symptom:** GPU memory grows over time in a libGDX game that creates and disposes framebuffers with color renderbuffers, such as multisampled render targets recreated on every resize.
- **Root cause:** build() stores color renderbuffer handles added with GLFrameBufferBuilder.addColorRenderBuffer() in colorBufferHandles, but dispose() only deleted the color textures, depth, stencil and packed depth-stencil renderbuffers, and the framebuffer. The incomplete-framebuffer error path in build() had the same gap.
- **Fix:** Update libGDX to a release with the fix for issue #7900, which deletes the color renderbuffers in dispose() and on the error path. On older versions, avoid recreating color-renderbuffer framebuffers often, and watch GPU memory.
- **Self-check (measure):** Create and dispose a framebuffer with a color renderbuffer many times, for example by resizing, and track GPU memory or renderbuffer counts. Pass when: GPU memory stays stable after repeated creation and disposal of framebuffers with color renderbuffers.
- **Micro-insights:** Synopsis: Mobile GPU uploads, leaks and frame pacing (syn_D13_4_w48). API names were checked against libGDX source at 57ff8e8 (1.14.3).
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/blob/57ff8e8013177e3930955761fc7622784736274a/gdx/src/com/badlogic/gdx/graphics/glutils/GLFrameBuffer.java), [2](https://github.com/libgdx/libgdx/issues/7900)
- **Attribution:** libGDX source, licensed Apache-2.0; content paraphrased

### Hidden absolute Bevy UI nodes are never laid out, so their text is re-measured every frame (`ch_bevy_hidden_absolute_ui_nodes_never_laid_out_remeasure_text`)
- **Platforms / Engine / Language:** pc, web, mobile | `bevy` | rust
- **Symptom:** At a scale factor other than 1, a game with hidden menus made of Display::None absolute UI nodes spends extra time measuring text every frame.
- **Root cause:** A regression made a UI node that is both Display::None and PositionType::Absolute skip rounded layout, so it and its subtree kept the default computed node. Taffy's is_out_of_flow must return false for display: none nodes, and Bevy's did not.
- **Fix:** Update to a Bevy version with the fix (PR #27235). The pull request measured text nodes re-measured per frame dropping from 318 to 34 in one game at 200 percent scale.
- **Self-check (measure):** At a scale factor other than 1, hide an absolute UI subtree with Display::None and count text re-measurements per frame. Pass when: Hidden absolute UI nodes get a layout, and text re-measurements per frame stay low.
- **Micro-insights:** Synopsis: UI layout, picking and network timing costs (syn_D13_1_w48). API names were checked against Bevy main source at 2ff3ec1 (0.20.0-dev).
- **Linked challenges:** `pairs_with` `ch_bevy_auto_directional_navigation_stuck_when_nothing_focused`: Both are Bevy UI problems involving hidden or unfocused UI nodes.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/bevyengine/bevy/blob/2ff3ec1f611bb623080508fa840fd5dfab6f60b0/crates/bevy_ui/src/layout/layout_tree.rs), [2](https://github.com/bevyengine/bevy/pull/27235), [3](https://github.com/bevyengine/bevy/issues/27234)
- **Attribution:** Bevy source, licensed MIT OR Apache-2.0; content paraphrased

### Bevy UI picking hits nodes of an inactive camera that are not rendered (`ch_bevy_ui_picking_hits_nodes_of_inactive_camera`)
- **Platforms / Engine / Language:** pc, web, mobile | `bevy` | rust
- **Symptom:** Clicks or hovers hit UI that is not visible, because the UI belongs to a camera with is_active set to false that renders to the same target.
- **Root cause:** UI picking considered all cameras rendering to the same target, whether or not they were active.
- **Fix:** Update to a Bevy version with the fix (PR #26858), which ignores inactive cameras in UI picking, matching the sprite backend.
- **Self-check (runtime):** Put UI on an inactive camera that shares a render target with an active camera, click where that UI would be, and check which entity receives the hit. Pass when: UI of inactive cameras receives no pointer hits.
- **Micro-insights:** Synopsis: UI layout, picking and network timing costs (syn_D13_1_w48). API names were checked against Bevy main source at 2ff3ec1 (0.20.0-dev).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/bevyengine/bevy/blob/2ff3ec1f611bb623080508fa840fd5dfab6f60b0/crates/bevy_ui/src/picking_backend.rs), [2](https://github.com/bevyengine/bevy/pull/26858), [3](https://github.com/bevyengine/bevy/issues/26842)
- **Attribution:** Bevy source, licensed MIT OR Apache-2.0; content paraphrased

### Unity Netcode for GameObjects interpolated objects judder because the client clock keeps overshooting (`ch_unity_ngo_network_clock_adjustment_overshoot_judders_interpolation`)
- **Platforms / Engine / Language:** pc, mobile, vr | `unity_ngo` | csharp
- **Symptom:** Interpolated networked objects move in uneven steps even after the client has synchronized with the server. It is barely noticeable at the default AdjustmentRatio and clearly visible at higher values.
- **Root cause:** The client's clock adjustment kept alternating between running slightly fast and slightly slow on every frame after synchronization.
- **Fix:** Update to an NGO version with the fix (PR #4195). On older versions, keep AdjustmentRatio near its default of 0.01 and check interpolation smoothness.
- **Self-check (runtime):** After synchronization, record the client clock offset each frame and watch interpolated objects for periodic uneven motion, at the default and a higher AdjustmentRatio. Pass when: The client clock stays steady after synchronization, and interpolated objects move smoothly.
- **Micro-insights:** Synopsis: UI layout, picking and network timing costs (syn_D13_1_w48). API names were checked against Unity Netcode for GameObjects 3.3.2 source at 76330f0.
- **Linked challenges:** `pairs_with` `ch_unity_ngo_unified_transport_leaks_memory_on_shutdown`: Both are NGO session problems fixed in later Netcode for GameObjects releases.
- **Playbooks:** [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/blob/76330f01e5cf442329043fd35a52f380af1b5d58/com.unity.netcode.gameobjects/Runtime/Timing/NetworkTimeSystem.cs), [2](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/pull/4195)
- **Attribution:** Unity Netcode for GameObjects source, under the Unity Companion License (not CC0/MIT; source-available for use with Unity); content paraphrased

### Unity Netcode for GameObjects hybrid sessions leak memory on shutdown, especially with domain reload disabled (`ch_unity_ngo_unified_transport_leaks_memory_on_shutdown`)
- **Platforms / Engine / Language:** pc, mobile | `unity_ngo` | csharp
- **Symptom:** After a hybrid (unified) session ends, memory stays allocated, and with domain reload disabled it builds up between play sessions.
- **Root cause:** UnifiedNetcodeTransport did not dispose each connection's send queue, NetworkManager added another transport component on every start, and UnifiedBootstrap kept static references to the last NetworkManager.
- **Fix:** Update to an NGO version with the fix (PR #4219). The pull request reports leaked persistent allocations at editor exit dropping from 3210 to 6 over the unified PlayMode suite.
- **Self-check (measure):** Start and stop hybrid sessions several times with domain reload disabled, and compare native memory allocations after each shutdown. Pass when: Memory returns to its baseline after each hybrid session shutdown.
- **Micro-insights:** Synopsis: Memory and scene state lost or leaked across sessions (syn_D13_6_w48). API names were checked against Unity Netcode for GameObjects 3.3.2 source at 76330f0.
- **Playbooks:** [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/blob/76330f01e5cf442329043fd35a52f380af1b5d58/com.unity.netcode.gameobjects/Runtime/Transports/Unified/UnifiedNetcodeTransport.cs), [2](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/pull/4219)
- **Attribution:** Unity Netcode for GameObjects source, under the Unity Companion License (not CC0/MIT; source-available for use with Unity); content paraphrased

### After a Unity Netcode for GameObjects session owner promotion, late-joining clients fail to synchronize scenes loaded before the game started (`ch_unity_ngo_promoted_session_owner_misses_loaded_scenes`)
- **Platforms / Engine / Language:** pc, mobile, vr | `unity_ngo` | csharp
- **Symptom:** In a distributed authority session, after a new session owner is promoted, a newly joining client fails to synchronize, and the promoted owner can throw an exception while synchronizing it.
- **Root cause:** A client that starts the session as the session owner initializes its already loaded scenes so it can synchronize incoming clients. A client promoted to session owner mid-session did not initialize its existing loaded scenes.
- **Fix:** Update to an NGO version with the fix (PR #4214 and backport #4217), which initializes the loaded scenes when a client is promoted to session owner.
- **Self-check (runtime):** Load a scene before starting a distributed authority session, promote another client to session owner, then have a new client join and check that its scenes synchronize. Pass when: Late-joining clients synchronize all loaded scenes after a session owner promotion, with no exception.
- **Micro-insights:** Synopsis: Memory and scene state lost or leaked across sessions (syn_D13_6_w48). API names were checked against Unity Netcode for GameObjects 3.3.2 source at 76330f0.
- **Linked challenges:** `pairs_with` `fm_unity_ngo_scene_reload_hangs_with_manual_network_object`: Both are NGO scene synchronization problems.
- **Playbooks:** [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/blob/76330f01e5cf442329043fd35a52f380af1b5d58/com.unity.netcode.gameobjects/Runtime/SceneManagement/NetworkSceneManager.cs), [2](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/pull/4217)
- **Attribution:** Unity Netcode for GameObjects source, under the Unity Companion License (not CC0/MIT; source-available for use with Unity); content paraphrased

### A Colyseus room that sends many messages per tick spends server CPU on one socket write per message (`ch_colyseus_auto_batch_messages_reduces_writes_per_tick`)
- **Platforms / Engine / Language:** web, mobile | `colyseus` | js_ts
- **Symptom:** A room that sends many messages per tick, such as hits, projectiles or effects, uses more server CPU for sending than expected.
- **Root cause:** By default each frame sent to a client is its own socket write. Since core 0.18.28, autoBatchMessages writes everything one tick sends to a client at once, and batchMessages() does the same for a burst.
- **Fix:** On Colyseus core 0.18.28 or later, set this.autoBatchMessages = true in rooms that send many messages per tick, or wrap a burst in batchMessages(). Measure first: the pull request found little change when a tick sends each client exactly one frame, and on uWebSockets.js the first frame has to be held.
- **Self-check (measure):** Count server socket writes per tick with autoBatchMessages off and on, and measure server CPU with many clients. Pass when: With batching on, each client's messages for a tick go out in one write, messages stay in order, and server CPU for sending drops when ticks carry several messages.
- **Micro-insights:** Synopsis: UI layout, picking and network timing costs (syn_D13_1_w48). API names were checked against Colyseus source at cf24d8b (core 0.18.33).
- **Linked challenges:** `pairs_with` `ch_colyseus_idle_kick_uses_rate_limit_window_and_kicks_active_clients`: Both concern how Colyseus handles messages sent each tick.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/colyseus/colyseus/blob/cf24d8be653483915303c8be8f9eca70d04da734/packages/core/src/Room.ts), [2](https://github.com/colyseus/colyseus/pull/995)
- **Attribution:** Colyseus source, licensed MIT; content paraphrased

### An OpenXR app wastes GPU work, or stalls, when the runtime says the frame should not be rendered (`ch_openxr_should_render_false_still_needs_frame_loop`)
- **Platforms / Engine / Language:** vr | `agnostic` | none
- **Symptom:** A custom OpenXR game keeps rendering while system UI covers it or while the session is entering or leaving the running state, or it stops calling the frame functions and stalls.
- **Root cause:** XrFrameState.shouldRender is XR_FALSE when the runtime wants the app to avoid heavy GPU work, typically while transitioning into or out of a running session or while system UI fully covers the app. The app should still call xrBeginFrame but omit rendering work for that frame.
- **Fix:** Keep the frame loop running, and when shouldRender is XR_FALSE, call xrBeginFrame, skip rendering and layer submission work, and call xrEndFrame with no layers or as the runtime expects.
- **Self-check (runtime):** Open system UI over the app or move the session out of the running state, and log shouldRender, frame loop calls and GPU time. Pass when: The frame loop keeps running, and GPU work drops on frames where shouldRender is XR_FALSE.
- **Micro-insights:** Synopsis: Mobile GPU uploads, leaks and frame pacing (syn_D13_4_w48). API names were checked against the OpenXR 1.1 specification source (OpenXR-Docs ef3d049).
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/rendering.adoc)
- **Attribution:** Khronos OpenXR specification, licensed CC BY 4.0; content paraphrased

### Bevy Replicon acknowledgement cleanup and message timestamps change when game time is sped up or slowed down (`ch_bevy_replicon_ack_cleanup_affected_by_time_dilation`)
- **Platforms / Engine / Language:** pc, web | `bevy_replicon` | rust
- **Symptom:** In a Bevy Replicon game that changes the virtual time speed, replication acknowledgements are cleaned up too early or too late, or message timestamps are off.
- **Root cause:** Ack cleanup and message timestamps used game time, which follows time dilation, instead of real time.
- **Fix:** Update bevy_replicon to 0.38.2 or later, where ack cleanup and message timestamps use real time. On older versions, avoid time dilation in networked sessions or test replication under it.
- **Self-check (runtime):** Run a networked session with time dilated faster and slower, and check acknowledgement cleanup and message timing. Pass when: Acknowledgement cleanup and message timestamps behave the same regardless of time dilation.
- **Micro-insights:** Synopsis: Memory and scene state lost or leaked across sessions (syn_D13_6_w48). API names were checked against bevy_replicon 0.45.11 source at 808a095.
- **Linked challenges:** `pairs_with` `ch_bevy_replicon_postcard_derive_feature_missing_breaks_build`: Both are Bevy Replicon dependency or version issues.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-48-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-48-troubleshooting)
- **Sources:** [1](https://github.com/simgine/bevy_replicon/blob/808a09535dc39c33320484230c38d49a2bcb7b17/src/server.rs), [2](https://github.com/simgine/bevy_replicon/blob/808a09535dc39c33320484230c38d49a2bcb7b17/CHANGELOG.md)
- **Attribution:** bevy_replicon source, licensed MIT OR Apache-2.0; content paraphrased

## Wave 52: Challenge Playbook & Micro-Insights

### MonoGame DesktopVK back buffer stays at the default size or does not follow window resizes (`ch_monogame52_desktopvk_swapchain_size_clamped_or_not_resized`)
- **Platforms / Engine / Language:** pc | `monogame` | csharp
- **Symptom:** On DesktopVK, a PreferredBackBufferWidth or PreferredBackBufferHeight larger than the 800x480 default resizes the window, but the rendered image stays limited to 800x480. Separately, resizing the window keeps the old swapchain resolution and scales the image to the window.
- **Root cause:** The Vulkan swapchain was created while the SDL window was still at its default size, and cached size checks stopped it from being recreated. A later fix that avoided repeated swapchain recreation also stopped the swapchain from following window resizes.
- **Fix:** Use MonoGame 3.8.7-preview.1 or a later build that contains the fix from pull request #9631 (merged 2026-12-04). The fix is not in the stable 3.8.6.1 release. After updating, set the preferred back buffer size and resize the window, and check that the back buffer matches the window in pixels.
- **Self-check (runtime):** Start with a back buffer larger than 800x480, then resize the window several times, and read GraphicsDevice.PresentationParameters.BackBufferWidth and BackBufferHeight after each change. Pass when: The back buffer size matches the requested size at startup and the window's pixel size after every resize, with no scaling blur.
- **Micro-insights:** Synopsis: MonoGame graphics and audio stalls depend on backend and release (syn_D13_monogame_w52). The swapchain fix landed after 3.8.6.1 and is included in 3.8.7-preview.1. API names were checked against MonoGame develop source 7ab2d32 (latest stable release 3.8.6.1, latest preview 3.8.7-preview.1).
- **Linked challenges:** `pairs_with` `ch_monogame52_desktopvk_custom_viewport_reset_after_resize`: Both are DesktopVK window-size problems where the rendered area does not match the window or the requested viewport.
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/MonoGame/MonoGame/issues/9629), [2](https://github.com/MonoGame/MonoGame/issues/9607)
- **Attribution:** MonoGame source (Microsoft Public License, Ms-PL) and MonoGame issue reports; content paraphrased

### MonoGame DesktopVK drops a custom viewport after the window is resized (`ch_monogame52_desktopvk_custom_viewport_reset_after_resize`)
- **Platforms / Engine / Language:** pc | `monogame` | csharp
- **Symptom:** A letterboxed or pillarboxed game sets a custom GraphicsDevice.Viewport from GameWindow.ClientSizeChanged, but on DesktopVK the next frame draws over the full back buffer. The same code works on DesktopGL.
- **Root cause:** On DesktopVK, the viewport set during the resize event was replaced with the full back buffer viewport when the next frame began.
- **Fix:** Use MonoGame 3.8.6.1 or later, which contains the fix from pull request #9585 (merged 2026-11-03). If updating is not possible, set the custom viewport again at the start of Draw after a resize, and confirm with a test that it survives the frame.
- **Self-check (runtime):** Resize the window, set a viewport smaller than the back buffer from the resize handler, draw a full-screen quad, and read back the frame. Pass when: The drawn area matches the custom viewport on every frame after the resize.
- **Micro-insights:** Synopsis: MonoGame graphics and audio stalls depend on backend and release (syn_D13_monogame_w52). The report came from MonoGame.Extended issue 1196 about BoxingViewportAdapter resizing on Vulkan. API names were checked against MonoGame develop source 7ab2d32 (latest stable release 3.8.6.1, latest preview 3.8.7-preview.1).
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/MonoGame/MonoGame/issues/9582)
- **Attribution:** MonoGame source (Microsoft Public License, Ms-PL) and MonoGame issue reports; content paraphrased

### MonoGame WindowsDX12 reports leaked native memory when the game closes (`ch_monogame52_dx12_shutdown_leaks_command_lists_and_ring_buffer`)
- **Platforms / Engine / Language:** pc | `monogame` | csharp
- **Symptom:** Closing a WindowsDX12 game with native debug output enabled prints 'Detected memory leaks!' and lists small allocations. In another case, disposing the graphics device triggers a D3D12MA assertion that allocations were not freed.
- **Root cause:** The DX12 CommandListPool destructor freed only the command lists in its free list, so command lists still held by a context stayed allocated. Separately, destroying the graphics device did not free the MGG_RingBuffer memory before the allocator was destroyed.
- **Fix:** Use MonoGame 3.8.6.1 or later, which contains the fixes from pull requests #9447 and #9442 (both merged 2026-07-17). Then run the game with native code debugging enabled and confirm the shutdown output is clean.
- **Self-check (build):** Start and close a WindowsDX12 build several times with native debug output enabled, and capture the debug output at exit. Pass when: No memory leak dump and no allocator assertion appear at shutdown.
- **Micro-insights:** Synopsis: MonoGame graphics and audio stalls depend on backend and release (syn_D13_monogame_w52). API names were checked against MonoGame develop source 7ab2d32 (latest stable release 3.8.6.1, latest preview 3.8.7-preview.1).
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/MonoGame/MonoGame/issues/9443), [2](https://github.com/MonoGame/MonoGame/issues/9441)
- **Attribution:** MonoGame source (Microsoft Public License, Ms-PL) and MonoGame issue reports; content paraphrased

### MonoGame music playback deadlocks on stop, or songs stop early after another song ends (`ch_monogame52_ogg_stop_deadlock_and_shared_end_of_stream`)
- **Platforms / Engine / Language:** pc | `monogame` | csharp
- **Symptom:** Calling MediaPlayer.Stop() while an Ogg Vorbis song plays can freeze the game. On DesktopGL, a song can stop early or fail after seeking, or after another song reached the end of its decoded audio.
- **Root cause:** The Ogg streamer background thread and the stopping thread took the same locks in opposite orders, which can deadlock. On DesktopGL, streamed songs shared an end-of-stream flag, and seeking raced with the streaming thread.
- **Fix:** For the deadlock, use MonoGame 3.8.6.1 or later, which contains the lock-order fix from pull request #9461 (merged 2026-08-13). The DesktopGL streaming fix (pull request #9563, merged 2026-12-21) is newer than 3.8.6.1 and 3.8.7-preview.1, so use a build that contains it, or avoid seeking songs on DesktopGL until then.
- **Self-check (runtime):** Play, seek, stop and replace songs repeatedly on each backend, including stopping while the song streams, and add a watchdog that fails the test if a call does not return within a few seconds. Pass when: No call hangs, and each song plays to its real end after seeking or after another song finishes.
- **Micro-insights:** Synopsis: MonoGame graphics and audio stalls depend on backend and release (syn_D13_monogame_w52). API names were checked against MonoGame develop source 7ab2d32 (latest stable release 3.8.6.1, latest preview 3.8.7-preview.1).
- **Linked challenges:** `pairs_with` `ch_monogame52_wav_oversized_fmt_chunk_end_of_stream`: Both are MonoGame audio loading or playback failures fixed in recent releases.
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/MonoGame/MonoGame/issues/9460), [2](https://github.com/MonoGame/MonoGame/issues/9562)
- **Attribution:** MonoGame source (Microsoft Public License, Ms-PL) and MonoGame issue reports; content paraphrased

### Netcode for GameObjects allocates garbage on every message send and receive (`ch_ngo52_message_send_receive_gc_allocations`)
- **Platforms / Engine / Language:** pc, web, mobile | `unity_ngo` | csharp
- **Symptom:** A multiplayer Unity game shows regular garbage collection spikes while network messages are sent and received, which can cause frame hitches.
- **Root cause:** Some hot paths in message sending and receiving allocated managed memory for each message.
- **Fix:** Update to Netcode for GameObjects 2.13.2 or later, which lists the fix for pull request #4119 ('Resolved GC allocations in some hot paths'). Profile with the Unity Profiler GC allocation view before and after the update.
- **Self-check (runtime):** Run a host and a client exchanging normal traffic for several minutes, and record GC allocated bytes per frame from the network send and receive paths. Pass when: The network send and receive paths allocate no managed memory per message in steady play, or no more than the project's budget.
- **Micro-insights:** Synopsis: Netcode for GameObjects timing and buffer growth (syn_D13_unity_ngo_w52). API names were checked against Netcode for GameObjects changelog and develop-3.x.x source 76330f0 (3.3.1).
- **Playbooks:** [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md#wave-52-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/4091), [2](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/blob/76330f01e5cf442329043fd35a52f380af1b5d58/com.unity.netcode.gameobjects/CHANGELOG.md)
- **Attribution:** Unity Netcode for GameObjects changelog and source (Unity Companion License); content paraphrased

### Remote objects in Netcode for GameObjects snap instead of interpolating (`ch_ngo52_interpolation_uses_local_clock`)
- **Platforms / Engine / Language:** pc, web, mobile | `unity_ngo` | csharp
- **Symptom:** On clients, objects moved by NetworkTransform jump between state updates instead of moving smoothly.
- **Root cause:** NetworkTransform interpolated toward a point in time taken from the local clock, not the server clock that state updates are stamped on. The interpolator on clients ran out of buffered states and fell back to snapping.
- **Fix:** Update to Netcode for GameObjects 2.13.3 or later, which lists the fix for pull request #4133. The same fix corrects NetworkTransform.GetTickLatencyInSeconds, which returned an absolute network timestamp instead of a duration in seconds.
- **Self-check (runtime):** Move an object on the authority while a client watches it over a simulated delay, and record the client's rendered position each frame. Pass when: The client position changes smoothly between updates, without repeated jumps to the latest state.
- **Micro-insights:** Synopsis: Netcode for GameObjects timing and buffer growth (syn_D13_unity_ngo_w52). API names were checked against Netcode for GameObjects changelog and develop-3.x.x source 76330f0 (3.3.1).
- **Linked challenges:** `pairs_with` `ch_ngo52_lerp_smoothing_depends_on_frame_rate`: Both make remote NetworkTransform motion look wrong because interpolation uses the wrong time base.; `pairs_with` `ch_unity_ngo_network_clock_adjustment_overshoot_judders_interpolation`: Both affect how smoothly clients show interpolated NetworkTransform motion.
- **Playbooks:** [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md#wave-52-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/blob/76330f01e5cf442329043fd35a52f380af1b5d58/com.unity.netcode.gameobjects/CHANGELOG.md)
- **Attribution:** Unity Netcode for GameObjects changelog and source (Unity Companion License); content paraphrased

### Netcode for GameObjects interpolation smoothing changes with frame rate (`ch_ngo52_lerp_smoothing_depends_on_frame_rate`)
- **Platforms / Engine / Language:** pc, web, mobile | `unity_ngo` | csharp
- **Symptom:** Objects using the Lerp or SmoothDampening interpolation types look smoother or more delayed on a device with a different frame rate.
- **Root cause:** Lerp smoothing was applied once per frame instead of over elapsed time, so the amount of smoothing depended on the frame rate. Also, a maximum interpolation time of 1.0 stopped those interpolation types from interpolating.
- **Fix:** Update to Netcode for GameObjects 2.13.3 or later, which lists the fix for pull request #4130. Results at 60 fps are unchanged. Avoid a maximum interpolation time of exactly 1.0 on older versions.
- **Self-check (runtime):** Run the same movement on clients capped at 30, 60 and 120 fps, and compare the smoothed positions at the same elapsed times. Pass when: The smoothed positions match across frame rates within tolerance, and interpolation still runs when the maximum interpolation time is 1.0.
- **Micro-insights:** Synopsis: Netcode for GameObjects timing and buffer growth (syn_D13_unity_ngo_w52). API names were checked against Netcode for GameObjects changelog and develop-3.x.x source 76330f0 (3.3.1).
- **Playbooks:** [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md#wave-52-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/blob/76330f01e5cf442329043fd35a52f380af1b5d58/com.unity.netcode.gameobjects/CHANGELOG.md)
- **Attribution:** Unity Netcode for GameObjects changelog and source (Unity Companion License); content paraphrased

### Stationary Netcode for GameObjects objects jitter when half-float precision is on (`ch_ngo52_half_float_stationary_jitter`)
- **Platforms / Engine / Language:** pc, web, mobile | `unity_ngo` | csharp
- **Symptom:** Objects using NetworkTransform.UseHalfFloatPrecision appear to jitter on non-authority instances while they stand still or come to rest, even though the authority is not moving them.
- **Root cause:** Half-float encoded state caused small position changes to be applied on non-authority instances while the object was stationary.
- **Fix:** Update to Netcode for GameObjects 2.13.3 or later, which lists the fix for pull request #4128. If updating is not possible, turn off UseHalfFloatPrecision for objects that must stay perfectly still, and measure bandwidth.
- **Self-check (runtime):** Leave objects with UseHalfFloatPrecision enabled at rest on the authority, and record their rendered positions on a client for several seconds. Pass when: Client positions stay still within a small tolerance while the authority does not move.
- **Micro-insights:** Synopsis: Netcode for GameObjects timing and buffer growth (syn_D13_unity_ngo_w52). API names were checked against Netcode for GameObjects changelog and develop-3.x.x source 76330f0 (3.3.1).
- **Linked challenges:** `pairs_with` `ch_ngo52_lerp_smoothing_depends_on_frame_rate`: Both are NetworkTransform display errors on non-authority instances.
- **Playbooks:** [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md#wave-52-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/blob/76330f01e5cf442329043fd35a52f380af1b5d58/com.unity.netcode.gameobjects/CHANGELOG.md)
- **Attribution:** Unity Netcode for GameObjects changelog and source (Unity Companion License); content paraphrased

### A growable FastBufferWriter created with size 0 hangs on its first write (`ch_ngo52_fastbufferwriter_zero_size_hangs`)
- **Platforms / Engine / Language:** pc, web, mobile | `unity_ngo` | csharp
- **Symptom:** Game code that creates a growable FastBufferWriter with a size of 0 freezes on the first write or TryBeginWrite call that needs the buffer to grow.
- **Root cause:** The grow path for a zero-size growable writer never completed.
- **Fix:** Update to Netcode for GameObjects 3.2.0 or later, which lists the fix for pull request #4224. On older versions, create growable writers with a nonzero initial size.
- **Self-check (runtime):** Create a growable FastBufferWriter with size 0, write more data than it holds, and use a timeout to detect a hang. Pass when: The write returns and the written bytes read back correctly.
- **Micro-insights:** Synopsis: Netcode for GameObjects timing and buffer growth (syn_D13_unity_ngo_w52). API names were checked against Netcode for GameObjects changelog and develop-3.x.x source 76330f0 (3.3.1).
- **Linked challenges:** `pairs_with` `ch_ngo52_bitwriter_growth_loses_earlier_bits`: Both are FastBufferWriter growth bugs that corrupt or stall custom serialization.
- **Playbooks:** [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md#wave-52-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/blob/76330f01e5cf442329043fd35a52f380af1b5d58/com.unity.netcode.gameobjects/CHANGELOG.md)
- **Attribution:** Unity Netcode for GameObjects changelog and source (Unity Companion License); content paraphrased

### MonoGame DesktopVK crashes when an external render target is disposed mid-frame (`ch_monogame52_desktopvk_external_rendertarget_disposed_mid_frame`)
- **Platforms / Engine / Language:** pc | `monogame` | csharp
- **Symptom:** A DesktopVK game crashes during Draw with an access violation when an external image wrapped in a RenderTarget2D is disposed in the middle of a frame.
- **Root cause:** The Vulkan backend kept using a render target that had been disposed mid-frame, and the later draw dereferenced a null native object.
- **Fix:** Use MonoGame 3.8.6.1 or later, which contains the fix from pull request #9580 (merged 2026-10-26). If the game must stay on an older version, unbind the render target before disposing it, as the reporter's workaround did, and test that the crash no longer happens.
- **Self-check (runtime):** In a DesktopVK build, bind an external RenderTarget2D, dispose it before the frame ends, and continue drawing for several frames. Pass when: The game keeps drawing without an access violation or crash.
- **Micro-insights:** Synopsis: MonoGame graphics and audio stalls depend on backend and release (syn_D13_monogame_w52). API names were checked against MonoGame develop source 7ab2d32 (latest stable release 3.8.6.1, latest preview 3.8.7-preview.1).
- **Linked challenges:** `pairs_with` `ch_monogame52_vulkan_missing_layout_transition_warning`: Both are DesktopVK resource-state problems in the native Vulkan backend.
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-52-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/MonoGame/MonoGame/issues/9579)
- **Attribution:** MonoGame source (Microsoft Public License, Ms-PL) and MonoGame issue reports; content paraphrased

### An aborted Express response can crash a Colyseus uWebSockets server (`ch_colyseus52_aborted_express_response_crashes_uwebsockets`)
- **Platforms / Engine / Language:** web | `colyseus` | js_ts
- **Symptom:** When a client disconnects before an Express-handled HTTP response finishes, a Colyseus server using the uWebSockets transport can crash. WebSocket message handling does not hit this path.
- **Root cause:** After an aborted request, the transport assigned to the response's writableEnded property. That property can be read-only when uwebsockets-express 2.x exposes it as a getter, so the assignment threw.
- **Fix:** Use @colyseus/uwebsockets-transport 0.18.6 or later. The fix guards the assignment and only writes writableEnded when it is not already true. Current source keeps that guard.
- **Self-check (runtime):** Send an HTTP request handled by Express through the uWebSockets transport, close the client before the response finishes, and repeat while the server keeps handling other requests. Pass when: The server stays up, and later requests and WebSocket connections still succeed.
- **Micro-insights:** Synopsis: Colyseus servers and clients can stall or corrupt messages (syn_D13_colyseus_w52). API names were checked against Colyseus source cf24d8b (colyseus 0.18.13).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/colyseus/colyseus/issues/1005), [2](https://github.com/colyseus/colyseus/blob/cf24d8be653483915303c8be8f9eca70d04da734/packages/transport/uwebsockets-transport/src/uWebSocketsTransport.ts)
- **Attribution:** Colyseus source, licensed MIT; content paraphrased

### Colyseus messages with decimal numbers are corrupted after a large binary broadcast (`ch_colyseus52_msgpackr_float64_corrupted_after_large_binary`)
- **Platforms / Engine / Language:** web | `colyseus` | js_ts
- **Symptom:** After a room sends a binary message larger than 8 KB, later messages that contain decimal numbers, or large integers such as timestamps, arrive with garbage values. The corruption continues afterward.
- **Root cause:** The Colyseus msgpackr fork's useBuffer switched the internal buffer without updating the DataView used for float64 writes, so later float64 values were written into the old buffer. A fix already existed upstream.
- **Fix:** Use @colyseus/msgpackr 1.11.3 or later, which includes the upstream fix that updates the DataView when the buffer changes.
- **Self-check (runtime):** Broadcast a binary payload larger than 8 KB, then send a message containing decimal numbers and a millisecond timestamp, and compare the values received by the client. Pass when: The client receives the same decimal numbers and timestamp that the server sent.
- **Micro-insights:** Synopsis: Colyseus servers and clients can stall or corrupt messages (syn_D13_colyseus_w52). API names were checked against Colyseus source cf24d8b (colyseus 0.18.13).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/colyseus/colyseus/issues/939)
- **Attribution:** Colyseus source, licensed MIT; content paraphrased

### Colyseus latency-based server selection hangs when one endpoint does not answer (`ch_colyseus52_select_by_latency_hangs_on_closed_socket`)
- **Platforms / Engine / Language:** web | `colyseus` | js_ts
- **Symptom:** Client.selectByLatency or client.getLatency never finishes when one candidate server closes the socket without a pong, or drops packets without responding.
- **Root cause:** getLatency settled only on a pong or an error. A clean close fires only onclose, and an unreachable host could wait for the operating system connection timeout. Because selection waits for every measurement, one stuck endpoint stalled the whole selection.
- **Fix:** Use @colyseus/sdk 0.18.3 or later, or 0.17.43 on the 0.17 line. getLatency now also rejects on close and on a configurable timeout, LatencyOptions.timeout, which defaults to 1500 ms and is also forwarded through selectByLatency.
- **Self-check (runtime):** Offer several endpoints, including one that closes the socket without a pong and one that does not respond, and measure how long selectByLatency takes. Pass when: Selection finishes within the configured timeout plus a small margin and picks a responsive endpoint.
- **Micro-insights:** Synopsis: Colyseus servers and clients can stall or corrupt messages (syn_D13_colyseus_w52). API names were checked against Colyseus source cf24d8b (colyseus 0.18.13).
- **Linked challenges:** `pairs_with` `ch_colyseus52_vite_matchmaking_before_rooms_registered`: Both stop clients from joining a Colyseus room during connection setup.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/colyseus/colyseus/issues/941), [2](https://github.com/colyseus/colyseus/blob/cf24d8be653483915303c8be8f9eca70d04da734/packages/sdk/src/Client.ts)
- **Attribution:** Colyseus source, licensed MIT; content paraphrased

### Large Colyseus HTTP responses never finish (`ch_colyseus52_better_call_large_response_never_ends`)
- **Platforms / Engine / Language:** web | `colyseus` | js_ts
- **Symptom:** An HTTP response from a Colyseus server that uses @colyseus/better-call 1.3.3 stays open and never ends when the response body is large.
- **Root cause:** setResponse placed the response end call incorrectly, so large responses were not closed.
- **Fix:** Use @colyseus/better-call 1.3.4 or later. The maintainer said it brings in the upstream fix, and that reinstalling dependencies picks it up because @colyseus/core depends on ^1.3.1, without upgrading Colyseus itself.
- **Self-check (runtime):** Request an endpoint that returns a large body, and check that the response ends and the full body arrives before a timeout. Pass when: The response ends and the received body matches the full response.
- **Micro-insights:** Synopsis: Colyseus servers and clients can stall or corrupt messages (syn_D13_colyseus_w52). API names were checked against Colyseus source cf24d8b (colyseus 0.18.13).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/colyseus/colyseus/issues/1003)
- **Attribution:** Colyseus source, licensed MIT; content paraphrased

### Roblox NPCs spend performance on Humanoid states and Humanoids they do not need (`ch_roblox52_unused_humanoid_states_and_static_npcs`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A game with many NPCs spends noticeable time in Humanoid control and animation, including NPCs that never move.
- **Root cause:** Humanoids run state and animation work. Static NPCs that do not move generally do not need a Humanoid, and unused Humanoid states still add work unless they are disabled.
- **Fix:** Disable unused states with Humanoid:SetStateEnabled, for example disable Climbing for an NPC that never climbs ladders. For static NPCs, use an AnimationController instead of a Humanoid. For many NPCs, play animations on the client, pool NPC models, and spawn NPCs only when players are nearby.
- **Self-check (runtime):** Profile a scene with many NPCs in the MicroProfiler, then disable unused states and replace static Humanoids with AnimationControllers, and compare the stepHumanoid and stepAnimation scopes. Pass when: Humanoid and animation scopes use less frame time, and NPC behavior that the game needs still works.
- **Micro-insights:** Synopsis: Roblox performance depends on Humanoids, shadows and collision detail (syn_D13_roblox_w52). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Linked challenges:** `pairs_with` `ch_roblox_npc_client_render_split`: Both reduce the cost of many Roblox NPCs.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-52-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/performance-optimization/improve)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox scenes lose frame rate from shadow casting and overlapping transparency (`ch_roblox52_shadow_casting_and_transparency_overdraw`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Frame rate drops in areas with many shadow-casting lights or small parts, or where partially transparent objects overlap.
- **Root cause:** Shadows are expensive when many lights cast them or many small parts are affected by them. Overlapping partial transparency makes the engine render the same pixels more than once.
- **Fix:** Turn off BasePart.CastShadow on small or distant parts where shadows are unlikely to be seen, and turn off Light.Shadows on lights that do not need to cast shadows. Limit light range and angle, and use fewer lights. Reduce layered transparency. Disabling CastShadow can cause shadow artifacts, so check the result visually.
- **Self-check (runtime):** Measure frame time in the heavy area before and after reducing shadow casters and overlapping transparency, on the target device quality level. Pass when: Frame time improves, and shadows and transparency still look acceptable.
- **Micro-insights:** Synopsis: Roblox performance depends on Humanoids, shadows and collision detail (syn_D13_roblox_w52). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-52-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/performance-optimization/improve)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox meshes use extra memory because of precise collision fidelity (`ch_roblox52_precise_collision_fidelity_memory`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A place uses a lot of memory under PhysicsParts, including for meshes that players rarely touch.
- **Root cause:** Precise collision fidelity stores more detailed collision geometry than Box or Hull. Collision geometry is still stored in memory even when collisions are disabled.
- **Fix:** Use Box for small or non-interactive objects, and Box or Hull for small to medium objects depending on shape. For large complex objects, build custom collisions from invisible parts when possible. For objects that do not need collisions, disable collisions and still use Box or Hull. In Studio, show collision geometry with Collision fidelity in the Visualization Options widget, or filter the Explorer with CollisionFidelity=PreciseConvexDecomposition.
- **Self-check (runtime):** Count meshes with precise collision fidelity, switch suitable meshes to Box or Hull, and compare PhysicsParts memory. Pass when: PhysicsParts memory decreases, and collisions that gameplay needs still behave correctly.
- **Micro-insights:** Synopsis: Roblox performance depends on Humanoids, shadows and collision detail (syn_D13_roblox_w52). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-52-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/performance-optimization/improve)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### An OpenXR app keeps the boost performance level on and overheats (`ch_openxr52_boost_performance_level_not_sustainable`)
- **Platforms / Engine / Language:** vr | `vr` | c, cpp
- **Symptom:** A VR app sets a high performance level for the whole session, then frame times get worse as the headset heats up.
- **Root cause:** XR_PERF_SETTINGS_LEVEL_BOOST_EXT lets the runtime go beyond the thermally sustainable range, and it is meant for short durations, under 30 seconds. The default hint, if the app sets none, is XR_PERF_SETTINGS_LEVEL_SUSTAINED_HIGH_EXT. Even sustainable levels can still hit thermal limits.
- **Fix:** Use xrPerfSettingsSetPerformanceLevelEXT from XR_EXT_performance_settings. Set BOOST only for a short complex section, then return to SUSTAINED_HIGH for the CPU and GPU domains. Use POWER_SAVINGS for non-XR screens, and SUSTAINED_LOW when occasional late frames matter less than power. Also handle performance notifications, including thermal warnings.
- **Self-check (runtime):** Run a long session that enters and leaves a short boost section, and record frame time and thermal notifications before, during and after boost. Pass when: Boost lasts only for the short section, and the app returns to a sustainable level and reacts to thermal warnings.
- **Micro-insights:** Synopsis: OpenXR performance hints and thermal queries use short boosts and Celsius headroom (syn_D13_vr_w52). API names were checked against Khronos OpenXR specification 1.1.67 (release-1.1.67).
- **Linked challenges:** `pairs_with` `ch_openxr52_thermal_query_headroom_units`: Both manage VR performance against thermal limits.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/ext/ext_performance_settings.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### An OpenXR app reacts to heat only after throttling starts, or misreads thermal units (`ch_openxr52_thermal_query_headroom_units`)
- **Platforms / Engine / Language:** vr | `vr` | c, cpp
- **Symptom:** A VR app lowers quality only after frames are already late, or it treats thermal headroom as a percentage.
- **Root cause:** XR_EXT_thermal_query reports the current warning level, the remaining temperature headroom until throttling, and the current trend. tempHeadroom is in degrees Celsius, and tempSlope is in degrees Celsius per second.
- **Fix:** If the runtime supports XR_EXT_thermal_query, call xrThermalGetTemperatureTrendEXT for the CPU or GPU domain and reduce workload while headroom is still positive and the slope is rising. Use the notification level to see whether throttling is still in effect.
- **Self-check (runtime):** Play a demanding scene on a headset that supports the extension, log tempHeadroom, tempSlope and notificationLevel, and check that quality drops before the warning level rises. Pass when: The app reduces load before throttling, and it interprets headroom as degrees Celsius.
- **Micro-insights:** Synopsis: OpenXR performance hints and thermal queries use short boosts and Celsius headroom (syn_D13_vr_w52). API names were checked against Khronos OpenXR specification 1.1.67 (release-1.1.67).
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-52-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/ext/ext_thermal_query.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

## Wave 56: Challenge Playbook & Micro-Insights

Added by Wave 56 thin-coverage research (January 2, 2027). Each entry mirrors its sharded micro-node and links to primary sources.

### libGDX IdentityMap and IdentitySet lookups slow to linear time as they fill (`fm_libgdx56_identitymap_hashing_degrades_to_linear`)
- **Platforms / Engine / Language:** pc, mobile, web | `libgdx` | java_kotlin
- **Symptom:** Games that store many objects in IdentityMap or IdentitySet see lookups and inserts slow down sharply once the table is half full.
- **Root cause:** The placement index derived from the identity hash could address only part of the table; on HotSpot the identity hash has 31 bits, and GWT's incrementing hash codes made it always linear (libgdx commit 3879c4e3d5, discussion in pull request #7788).
- **Fix:** Use a libGDX build that includes commit 3879c4e3d5 (merged on master after libGDX 1.14.2 (released 2026-06-05), so it is not in any release yet), which fixes IdentityMap and IdentitySet hashing. On 1.14.2, avoid relying on identity collections for large hot-path sets, or measure and switch to a different collection.
- **Trade-off:** None.
- **Self-check (measure):** Fill an IdentityMap to 70% and time lookups compared with a lightly filled map. Pass when: Lookup time stays roughly constant rather than growing with the number of entries.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-56-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-56-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/commit/3879c4e3d5), [2](https://github.com/libgdx/libgdx/pull/7788)
- **Attribution:** libGDX source, issues and pull requests, licensed Apache-2.0; content paraphrased

### model-viewer keeps models in its cache after src changes cancel their loads (`fm_model_viewer56_src_change_pins_cancelled_model_in_cache`)
- **Platforms / Engine / Language:** web | `web` | js_ts
- **Symptom:** In a carousel or configurator, changing src quickly leaves superseded models pinned in the model cache so modelCacheSize cannot evict them.
- **Root cause:** setSource cancelled the earlier load by rejecting its outer promise, but the inner loader.load() kept running, retained the URL in the cache policy and returned a clone that nothing disposed (google/model-viewer pull request #5239).
- **Fix:** Use a model-viewer build that includes pull request #5239 (merged on master after model-viewer v4.4.0 (released 2026-10-09), so it is not in a release yet), which releases models from loads cancelled by a src change.
- **Trade-off:** None.
- **Self-check (measure):** Set src 20 times in quick succession to different URLs and inspect the cache. Pass when: Cancelled models are released and the cache stays within modelCacheSize.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/google/model-viewer/pull/5239)
- **Attribution:** model-viewer source, issues and pull requests, licensed Apache-2.0; content paraphrased

### SpriteKit runs at a different frame rate than preferredFramesPerSecond (`ch_spritekit56_preferred_frames_per_second_snaps_to_refresh_factor`)
- **Platforms / Engine / Language:** mobile | `ios` | swift_objc
- **Symptom:** Setting preferredFramesPerSecond to a value such as 40 results in a lower actual rate.
- **Root cause:** The view picks a frame rate as close as possible to the preferred one based on the screen, usually a factor of the maximum refresh rate, such as 30, 20 or 15 on a 60 Hz screen; the default is 60.
- **Fix:** Choose a preferred rate the device can sustain and that divides the refresh rate, and base movement on elapsed time rather than assuming the preferred rate.
- **Trade-off:** Lower frame rates save power but look less smooth.
- **Self-check (measure):** Set preferredFramesPerSecond to several values and measure the actual frame rate on the device. Pass when: Gameplay speed stays the same regardless of the actual frame rate chosen.
- **Playbooks:** [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://developer.apple.com/documentation/spritekit/skview/preferredframespersecond)
- **Attribution:** Apple developer documentation, (c) Apple Inc.; content paraphrased

### SpriteKit scene slows down when many SKCropNode masks are used (`ch_spritekit56_crop_nodes_add_offscreen_buffer_cost`)
- **Platforms / Engine / Language:** mobile | `ios` | swift_objc
- **Symptom:** Frame rate drops after adding several crop nodes for masks or reveals.
- **Root cause:** Crop nodes need an additional offscreen memory buffer and add a rendering pass into it, which adds notable overhead.
- **Fix:** Use crop nodes sparingly, reuse one crop node where possible, or replace simple rectangular masks with clipping done in textures.
- **Trade-off:** Avoiding crop nodes can make complex masks harder to author.
- **Self-check (measure):** Compare frame time with the crop nodes enabled and with them replaced. Pass when: Frame time stays within budget on the target device.
- **Playbooks:** [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://developer.apple.com/documentation/spritekit/skcropnode)
- **Attribution:** Apple developer documentation, (c) Apple Inc.; content paraphrased

### Metal game stalls because the CPU and GPU share one buffer (`ch_metal56_single_shared_buffer_stalls_cpu_and_gpu`)
- **Platforms / Engine / Language:** mobile | `ios` | swift_objc
- **Symptom:** Frame rate drops because the CPU waits for the GPU to finish reading a buffer before writing the next frame, or the GPU reads partially written data.
- **Root cause:** A shared resource creates a data dependency: the GPU reads undefined or incorrect data if it reads before or during CPU writes, and each processor waits for the other.
- **Fix:** Create a pool of multiple buffer instances and use a different one each frame, so the CPU writes frame n+1 while the GPU reads frame n; finish CPU writes before committing the command buffer that uses that instance.
- **Trade-off:** Multiple buffers use more memory.
- **Self-check (measure):** Capture a Metal frame trace with one shared buffer and with a pool of buffers. Pass when: CPU and GPU work overlap and frame time drops with the buffer pool.
- **Playbooks:** [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://developer.apple.com/documentation/metal/synchronizing-cpu-and-gpu-work)
- **Attribution:** Apple developer documentation, (c) Apple Inc.; content paraphrased
