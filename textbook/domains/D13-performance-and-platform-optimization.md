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

### Audited Resources

| Resource | Repo & Commit Audited | License | Protocol 20 Verdict | Best Fit & Trade-Offs |
| --- | --- | --- | --- | --- |
| **VkQuality** | [`android/vkquality`](https://github.com/android/vkquality) (`2642a0d`, 2026-05-27) | **Apache-2.0** | Clean (Gradle wrapper finding is expected) | Native or Unity Android titles with both renderers; little value for single-API or very simple games. |
| **Godot Mobile Template** | [`AlparslanSemiz/godot-mobile-template`](https://github.com/AlparslanSemiz/godot-mobile-template) (`b50eb91`, 2026-11-16) | **MIT (bundled add-ons MIT)** | Caveated: bundles prebuilt AdMob and billing binaries and a patched AdMob downloader; keep ads off or strip addons/admob | One-tap 2D mobile games that need measured pacing settings; not a fit for heavy 3D titles. |

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_performance`, `qr_playtest_ready` (Triggers B & C).
- **Detailed References:** [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [ROBLOX_LIFECYCLE_OUTLINE.md](../../lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md) · [GENERAL_GAMING_LIFECYCLE.md](../../lifecycle/GENERAL_GAMING_LIFECYCLE.md)
- **Challenge Nodes:** `ch_android_vulkan_fallback`, `ch_mobile_frame_pacing_touch_latency`, `ch_mobile_thermal_budget`, `ch_pipeline_stutter`, `ch_pc_vsync_input_lag` (look up with `scripts/qr.py --id` or `--neighbors`).
