# Phase 3 — VR / XR & Spatial Gaming Community & Open-Source Index

> **Purpose:** Verified X builder threads, watch items, and Protocol 20-audited open-source foundations for **Phase 3 (VR / XR & Spatial Gaming)**. Every X post below was read directly via X API; every adopted open-source repo was cloned read-only, license-verified from its `LICENSE` file, and scanned with Protocol 20.

---

## 1. Verified Phase 3 VR / XR X Builder Threads

| # | Handle & Post | Date | Topic & Key Engineering Takeaways | Verification & Status |
|---|---|---|---|---|
| 1 | [@menrva33](https://x.com/menrva33/status/2137139331361816813) | 2026-12-27 | **"Booca All Sports" 3D sports-motion & muscle-activation viewer** — phase-by-phase muscle labels paired with evidence tags; author explicitly notes *"no clinical accuracy"*. | **Watch Item** (no public repo/license yet; planned Apache-2.0). Design pattern adopted in [D18](../../textbook/domains/D18-vr-xr-and-active-play.md). |
| 2 | [@moxous1](https://x.com/moxous1/status/2131054177199546799) | 2026-12-10 | **Pure hand-tracking 90 FPS WebXR engine on Quest 3** — wireless hot-reload while wearing the headset; left-palm quick menu; magnetic auto-aim on floating UI panels; instant hybrid VR <-> Color Passthrough toggle without reload; alternating left/right eye stereo mirror updates (>80 FPS); physics arcade sports (12-segment basketball rim, aerodynamic darts) placeable anywhere in the room. | **Verified Builder Pattern** (no public repo linked; concrete Quest 3 WebXR UX & performance patterns adopted in [engines/vr/PLAYBOOK.md](PLAYBOOK.md)). |
| 3 | [@gherget](https://x.com/gherget/status/2133280440119169214) | 2026-12-16 | **Browser VR Racing Sim (Three.js + WebXR + Hand Tracking)** — real-time hand tracking with pinch controls for throttle and braking running directly in the browser (`open-racer.com/sim/vr`). | **Verified Builder Reference** (live WebXR hand-pinch control pattern for seated cockpit VR). |
| 4 | [@assethoardapp](https://x.com/assethoardapp/status/2128850062075703367) | 2026-12-04 | **Godot 4.8 Native Apple Vision Pro XR Support** — Godot XR projects running natively on visionOS (immersive or volume mode) with hand tracking, PSVR2 Sense controllers, and gamepads. | **Verified Platform Milestone** (cross-checked with Godot 4.8 visionOS XR capabilities in [PLAYBOOK.md](PLAYBOOK.md)). |
| 5 | [@tomingtoming](https://x.com/tomingtoming/status/2099264302201131189) | 2026-09-13 | Introduces `playwright-webxr`, which automates VR entry, controller input and assertions in Playwright; the video shows a passing test catching a deliberately injected bug. | **Adopted** (MIT, audited at `5a04cb4`). See `res_playwright_webxr` and `ch_vr_headless_testing`. |
| 6 | [@UploadVR](https://x.com/UploadVR/status/1993394282460291496) | 2025-11-25 | Godot gained Vulkan foveated rendering on Android, Application SpaceWarp, OpenXR render models and a universal OpenXR APK. | **Verified Platform Milestone**; current limits are captured in `ch_vr_foveated_rendering` and `ch_vr_frame_synthesis`. |
| 7 | [@cyannick](https://x.com/cyannick/status/2124195618067276198) | 2026-11-21 | A custom-engine developer reports that SDL_GPU with OpenXR lacked foveated rendering, multiview, dynamic resolution, spacewarp and GPU timing for their VR use. | **Engine-selection caveat** recorded in `ch_vr_openxr_frame_loop`; prefer an engine XR plugin unless you need a custom renderer. |

---

## 2. Protocol 20-Audited Open-Source VR / XR Foundation Repos

| Category | Repository | Verified License | Audit Commit / Date | Security Verdict & Notes |
|---|---|---|---|---|
| **Godot XR Interaction** | [GodotVR/godot-xr-tools](https://github.com/GodotVR/godot-xr-tools) | MIT | Verified Dec 2026 | **Clean.** Locomotion, grab/climb, hand poses, VR UI pointers. |
| **Godot OpenXR Vendors** | [GodotVR/godot_openxr_vendors](https://github.com/GodotVR/godot_openxr_vendors) | MIT | `20d6183` (2026-12-08) | **Clean.** Meta Quest passthrough, hand tracking, scene mesh, foveated rendering; 3 benign false positives (`gradlew.bat`, `docs/make.bat`, glTF `face.bin`). |
| **OpenXR Standard** | [KhronosGroup/OpenXR-SDK](https://github.com/KhronosGroup/OpenXR-SDK) | Apache-2.0 / MIT | Verified Dec 2026 | **Clean.** Cross-vendor native XR loader and headers. |
| **WebXR (Three.js)** | [mrdoob/three.js](https://github.com/mrdoob/three.js) | MIT | Verified Dec 2026 | **Clean.** Lightweight browser VR/MR core. |
| **WebXR (React Three Fiber)** | [pmndrs/xr](https://github.com/pmndrs/xr) | MIT | `0e1acd8` (2026-10-15) | **Clean** (0 findings / 254 files). Declarative WebXR hand tracking, pointer/grab, passthrough AR/MR. |
| **WebXR (HTML Prototyping)** | [aframevr/aframe](https://github.com/aframevr/aframe) | MIT | Verified Dec 2026 | **Clean.** Beginner-friendly declarative WebXR. |
| **WebXR Automated Testing** | [meta-quest/immersive-web-emulation-runtime](https://github.com/meta-quest/immersive-web-emulation-runtime) | MIT | `ce123c1` (2026-12-28) | **Clean.** Headless/desktop Quest + hand-tracking emulator (IWER) for Playwright VR CI; `fetch.ts` comments verified benign ("no cookie jar"). |
| **WebXR Official Samples** | [immersive-web/webxr-samples](https://github.com/immersive-web/webxr-samples) | MIT | `6d54846` (2026-11-19) | **Clean.** W3C hit-test, anchors, and input-profile samples (false positives only on glTF `.bin` meshes). |
| **Spatial Audio (Native)** | [ValveSoftware/steam-audio](https://github.com/ValveSoftware/steam-audio) | Apache-2.0 | `b93101c` (2026-12-02) | **Clean** (0 findings / 79 files). HRTF, occlusion, reflections, reverb for Godot/Unity/Unreal/C++. |
| **Spatial Audio (Web Fallback)** | [resonance-audio/resonance-audio-web-sdk](https://github.com/resonance-audio/resonance-audio-web-sdk) | Apache-2.0 | `c69e41d` (2018-04-26) | **Clean (Archived).** 0 findings / 42 files; unmaintained since 2018—prefer native Web Audio HRTF `PannerNode` for new WebXR projects. |
| **VR Avatars (WebXR)** | [pixiv/three-vrm](https://github.com/pixiv/three-vrm) | MIT | `d381848` (2026-12-22) | **Clean.** VRM humanoid avatars, spring bones, expressions (false positives only on example glTF `.bin` cubes). |
| **VR Avatars (Godot 4)** | [V-Sekai/godot-vrm](https://github.com/V-Sekai/godot-vrm) | MIT (code) | `e15199f` (2026-07-08) | **Clean with caveat** (0 findings). Check the separate DWANGO non-MIT terms for `vrm_samples/AliciaSolid_vrm-0.51.vrm` and offer with informed choice once verified. |
| **VR Snow / Active Deform** | [boxwrench/SnowVR](https://github.com/boxwrench/SnowVR) | MIT (code) | Verified Dec 2026 | **Clean with caveat.** Reuse WebXR snow-deformation code only; do not reuse unattributed rider models/audio. |
| **Biomechanics (Offline)** | [opensim-org/opensim-core](https://github.com/opensim-org/opensim-core) & [google-deepmind/mujoco](https://github.com/google-deepmind/mujoco) | Apache-2.0 | Verified Dec 2026 | **Clean.** Tier B offline musculoskeletal calibration for active-play VR sports. |
| **WebXR CI Fixture** | [tomingtoming/playwright-webxr](https://github.com/tomingtoming/playwright-webxr) | MIT | `5a04cb4` (2026-11-07) | Clean (local test fetches and process spawns only). Playwright fixture over Meta IWER for driving head and controller poses, button holds and grabs in headless WebXR CI tests. |
| **Unity WebXR Export** | [De-Panther/unity-webxr-export](https://github.com/De-Panther/unity-webxr-export) | Apache-2.0 | `1f7a06c` (2026-08-13) | Clean (ships prebuilt Unity web demo builds; install through UPM and do not need the demos). Unity WebXR exporter on the Unity XR SDK (0.20+), with hit testing without AR Foundation; built-in render pipeline support was dropped. |
| **Tracking Smoothing (Reference)** | [jaantollander/OneEuroFilter](https://github.com/jaantollander/OneEuroFilter) | MIT | `f96d1e7` (2021-07-04) | Clean. Compact 1 euro adaptive low-pass filter implementations in Python and Julia for smoothing noisy tracking or pointer input. |
| **Tracking Smoothing (Unity)** | [DarioMazzanti/OneEuroFilterUnity](https://github.com/DarioMazzanti/OneEuroFilterUnity) | MIT | `bb6e6a4` (2021-07-19) | Clean. Unity C# 1 euro filter for float, vectors and quaternions, including non-continuous quaternion input. |
| **Reviewed, not adopted** | [limn-studios/limn-comfort-layer](https://github.com/limn-studios/limn-comfort-layer) | MIT | `f5925c1` | **Watch.** Repository is a stub with planned features only. |

---

## 3. Related Links
- **Phase 3 Playbook:** [engines/vr/PLAYBOOK.md](PLAYBOOK.md)
- **Domain Textbook Chapter:** [textbook/domains/D18-vr-xr-and-active-play.md](../../textbook/domains/D18-vr-xr-and-active-play.md)
- **Phase 1 & Phase 2 Indexes:** [engines/roblox/X_COMMUNITY_INDEX.md](../roblox/X_COMMUNITY_INDEX.md) · [engines/X_COMMUNITY_INDEX_PHASE2.md](../X_COMMUNITY_INDEX_PHASE2.md)
