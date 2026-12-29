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
- **Sources:** [1](https://create.roblox.com/docs/workspace/streaming) [2](https://create.roblox.com/docs/workspace/streaming/techniques) [3](https://create.roblox.com/docs/reference/engine/classes/Instance/WaitForChild) [4](https://devforum.roblox.com/t/persistentperplayer-mode-will-always-stream-if-1-child-is-set-to-persistent/2689249)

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
- **Trade-off:** Lower-rate packed replication saves bandwidth and server cost, but adds interpolation delay and moves the bottleneck to client animation.
- **Sources:** [1](https://web.archive.org/web/2025/https://devforum.roblox.com/t/simulating-thousands-of-moving-npcs-with-humanoidsphysics-performantly/4603494)
- **Linked challenges:** `pairs_with` `ch_roblox_skinned_mesh_lod_fastcluster`: Client-side skinned LOD swaps can themselves hitch.; `pairs_with` `ch_roblox_mobile_memory_oom`: Client device limits show up as memory and draw cost, not only bandwidth.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.74.

### Custom skinned-mesh LOD that repositions meshes spikes UpdateInvalidatedFastClusters (`ch_roblox_skinned_mesh_lod_fastcluster`)
- **Symptom:** NPC crowds hitch when a custom LOD swaps skinned meshes, while leaving them in place is fine.
- **Fix:** Do not implement skinned LOD by teleporting meshes. Prefer a Humanoid grouping only for meshes that are expected to move, and account for the memory overhead. Watch MicroProfiler for updateInvalidatedFastClusters over 4 ms.
- **Concrete settings & micro-insights:**
  - DevForum thread 4557992, April 2026: repositioning skinned meshes far away and back for a custom LOD, even one swap per frame, caused severe lag in UpdateInvalidatedFastClusters. No swapping, or normal meshes, was fine.
  - A reply said the behavior is documented, and the workaround is to add a Humanoid into the model containing the skinned mesh. Skinned MeshParts in a model without a Humanoid are grouped spatially.
  - The Humanoid workaround is for meshes expected to move, and it has memory overhead.
  - Improve-performance docs: lengthy updateInvalidatedFastClusters tags, over 4 ms, often signal that avatar instantiation or modification is triggering excessive invalidations.
- **Trade-off:** A Humanoid can group skinned meshes into one cluster, but it adds memory and is not free for static crowds.
- **Sources:** [1](https://web.archive.org/web/2026/https://devforum.roblox.com/t/skinned-mesh-repositioning-causes-lag-due-to-updateinvalidatedfastclusters/4557992) [2](https://create.roblox.com/docs/en-us/performance-optimization/improve)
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
- **Sources:** [1](https://web.archive.org/web/2025/https://devforum.roblox.com/t/too-much-draw-calls-for-actually-no-reason/4271244) [2](https://web.archive.org/web/2025/https://devforum.roblox.com/t/lod-causes-texture-instances-to-not-batch-correctly-rapidly-increasing-draw-counts/4639422)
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

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_performance`, `qr_playtest_ready` (Triggers B & C).
- **Detailed References:** [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [ROBLOX_LIFECYCLE_OUTLINE.md](../../lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md) · [GENERAL_GAMING_LIFECYCLE.md](../../lifecycle/GENERAL_GAMING_LIFECYCLE.md)
- **Challenge Nodes:** `ch_android_vulkan_fallback`, `ch_mobile_frame_pacing_touch_latency`, `ch_mobile_thermal_budget`, `ch_pipeline_stutter`, `ch_pc_vsync_input_lag`, `ch_unity_gc_spikes_pooling`, `ch_roblox_streaming_waitforchild`, `ch_roblox_streamout_cleanup_leak`, `ch_roblox_mobile_memory_oom` (look up with `scripts/qr.py --id` or `--neighbors`).
