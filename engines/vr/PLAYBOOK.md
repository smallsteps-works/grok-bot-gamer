# Phase 3 — VR / XR & Spatial Gaming Playbook

> **Mission:** Give any Game-Building Grok Bot a complete, commercial-safe, zero-overwhelm path to build, test, and ship **VR, Passthrough Mixed Reality (MR), and Active-Play Spatial Games** across **WebXR**, **Meta Quest / Horizon Store**, **SteamVR / PCVR**, **Roblox VR**, and **Apple visionOS**—while keeping comfort, frame rate, physical safety, and license hygiene non-negotiable.

> **STABILITY-BEFORE-POLISH GATE:** Start no finesse or visual polish work until every glitch self-check passes (no script errors in the logs, no multiplayer desync, no save loss or corruption, input that works on every target device, and a frame-time and memory budget that is met). Only after that gate passes, apply the visual target: Roblox-compatible quality comparable to classic top-down action-adventure games, made with original art only and no third-party IP. Rerun the self-checks after each polish pass. Full rule: [Stability-Before-Polish Gate](../../GAMING_BOT_OPERATING_MANUAL.md#stability-before-polish-gate).

> **INDEPENDENT REVIEW (Protocol 27):** Keep the builder's self-checks. When a separate agent reviews or verifies the build, follow [Blinded Independent Verification (Protocol 27)](../../playbooks/blind-independent-verification.md): blind it to the builder's reasoning and self-assessment, use a different verification route where possible, and base any fix on both views. Always apply before publishing, for compliance and for monetization; sample routine changes. For VR, compare desktop emulation with a headset session or recorded tracking data.

---

## 1. Core Principle #0: Silent Smart Defaults (Never Dump an SDK Matrix on a Beginner)

When a creator says *"make a VR game"*, *"Quest 3 boxing"*, *"mixed reality darts in my living room"*, or *"a VR sports game that works my shoulders"*, **do not ask them to pick an XR runtime or SDK**. Pick the best stack silently and reply in **1–2 plain sentences** plus one simple-words card:

| Creator Goal (Detected Silently) | Silent Default Stack | Why It Wins |
|---|---|---|
| **Instant shareable link / fast iteration / zero store review** | **WebXR** (`Three.js` or `@react-three/xr` + `IWER` for desktop testing) | Opens in Quest Browser, desktop, and Vision Pro via one HTTPS URL; live wireless hot-reload inside the headset. |
| **Standalone Meta Quest / Horizon Store or SteamVR indie game ($0 royalties)** | **Godot 4.8 XR + Godot XR Tools + Godot OpenXR Vendors** | 100% MIT, native OpenXR Android APK & PCVR builds, Quest passthrough/hand tracking, and native Vision Pro support in Godot 4.8+. |
| **Kid-safe instant multiplayer VR with friends** | **Roblox VR** (OpenXR backend) | Zero hosting cost, automatic Quest/PCVR support, built-in chat moderation and friend invites. |
| **Photoreal PCVR or large C#/C++ store ecosystem** *(only when explicitly requested)* | **Unity 6 XR Interaction Toolkit** or **Unreal Engine 5.9 OpenXR** | Mature commercial XR pipelines when visual fidelity or specific store plugins outweigh zero-fee simplicity. |

**Non-negotiable defaults turned ON from frame 1:**
- **Comfort:** snap turn (30°/45°), teleportation (or comfort vignette for optional smooth locomotion), stable horizon, **zero forced camera rotation/shake**.
- **Safety:** clear-your-playspace prompt before active play, forward-facing target arcs, seated + standing height calibration.
- **UI:** diegetic world-space, wrist, or palm UI—**never face-locked HUDs**.

---

## 2. Target Platforms & Publishing Pipelines (Trade-Offs)

| Platform | Runtime & Packaging | Best For | Key Requirements & Gotchas | Trade-Offs |
|---|---|---|---|---|
| **WebXR** | Browser WebXR Device API (`immersive-vr` / `immersive-ar`) over **HTTPS** | Instant testing, share-by-link demos, wireless hot-reload on Quest 3, jam games | Requires HTTPS (except `localhost`); lower CPU/GPU headroom than native APKs; browser memory caps (~1–2 GB on standalone Quest). | Fastest launch (zero store review) vs. lower raw performance and no offline store discovery. |
| **Meta Quest / Horizon Store** | Standalone Android ARM64 APK via **OpenXR** + `godot_openxr_vendors` | Largest standalone consumer VR/MR audience; wireless active-play & passthrough MR | Must pass **Meta VRCs** (sustained 72/90 Hz, no prolonged stalls, comfort defaults, privacy policy for mic/hand/scene data, App Lab / Horizon Store review). | Huge standalone reach & full passthrough/scene-mesh APIs vs. strict mobile GPU budgets (<150 draw calls) and store review. |
| **SteamVR / PCVR** | Windows/Linux desktop binary via **OpenXR** runtime | Higher visual fidelity, physics-heavy sims, Index / Quest Link / Vive / PSVR2 PC Adapter | Configure **OpenXR action maps** (never hardcode vendor button indices); set accurate Steamworks VR tags (*VR Only* vs *VR Supported*) and play-area metadata. | Much higher GPU/CPU ceiling vs. smaller tethered/PC-owning audience and diverse controller hardware. |
| **Roblox VR** | Roblox OpenXR backend (Quest + PCVR) | Kids, social games, instant multiplayer without running servers | Limited low-level shader, passthrough, and custom OpenXR extension access; Roblox platform rev share. | Instant multiplayer & moderation vs. platform lock-in and no MR passthrough. |
| **Apple visionOS** | WebXR in Safari (instant) OR native **Godot 4.8+** / Unity PolySpatial | Spatial computing, tabletop MR, hand-pinch + eye-gaze apps | Native builds require macOS + Xcode + Apple Developer Program ($99/yr). Default input is gaze + pinch (no tracked controllers unless paired with PSVR2 Sense / gamepads). | Defer native visionOS until the Quest/WebXR core loop is proven unless the creator owns a Vision Pro. |
| **PlayStation VR2 (PSVR2)** | Sony PS5 SDK (console) or SteamVR via PSVR2 PC Adapter | High-end console VR | Native PS5 publishing requires Sony partner approval and devkit hardware—**defer for indie/beginner bots**; target PCVR users via SteamVR OpenXR instead. | Console storefront reach vs. high partner/devkit barrier. |

---

## 3. Core VR Systems & Craft

### 3.1 6DoF Controllers & Hand-Tracking Interaction
- **Direct Grab vs. Distance Ray-Grab:** Support both. Direct palm grab feels natural up close; distance ray-grab prevents uncomfortable bending and makes seated play effortless.
- **Static Grab Poses:** Snap fingers to a clean authored pose when holding a racket, bow, or cup so fingers never clip awkwardly through props.
- **Throwing Physics (Velocity Averaging):** Never use single-frame release velocity (controller tracking jitter causes wild throws). Compute a weighted rolling average of linear and angular velocity over the last **4–6 frames** before release, plus gentle aim-assist toward obvious targets (hoops, dartboards) for arcade feel.
- **Physics Hands vs. Kinematic Hands (`trades_off_against`):**
  - *Kinematic hands:* zero lag, simple, reliable UI clicking—but hands pass through tables and walls.
  - *Physics hands (spring/PD-driven rigidbodies):* tactile weight and table/wall collisions—but requires careful mass/damping tuning to avoid jitter or stuck hands. Use kinematic hands by default for UI/arcade games; use physics hands for melee, climbing, or tactile sims.
- **Two-Handed Tools & Weapons:** Primary hand drives root position and roll; secondary hand drives the aim vector with subtle exponential smoothing to filter micro-tremor.
- **Diegetic Wrist, Palm & World-Space UI:**
  - **Never lock HUD text to the player's face**—it causes eye strain and nausea.
  - Put quick controls on a **left-palm menu** (appears only when looking at the palm) or a physical wrist gauge.
  - For hand-tracking floating panels, add **magnetic auto-aim / generous hit padding** so pinching small buttons feels effortless (validated in `@moxous1`'s Quest 3 90 FPS WebXR hand-tracking workflow).

### 3.2 Locomotion, Comfort & Frame-Time Engineering
- **Hard Frame-Time Budgets (Per Frame, Both Eyes Combined):**
  - **72 Hz:** `<= 13.8 ms` (minimum standalone Quest floor)
  - **90 Hz:** `<= 11.1 ms` (recommended Quest 3 / PCVR target)
  - **120 Hz:** `<= 8.3 ms` (fast rhythm/racket sports)
- **Rendering Rules for Standalone VR:**
  - Always enable **Single-Pass Stereo / Multiview** and **Fixed Foveated Rendering (FFR)** where supported (measure the gain; see 3.7).
  - Keep standalone Quest scenes under **100–150 draw calls** and **~150k–300k visible triangles** using GPU instancing, baked lightmaps, and texture atlases.
  - Prefer **MSAA 4x** over heavy post-processing; avoid TAA ghosting, aggressive screen-space bloom, and full-screen motion blur in VR.
  - Optimization pattern: for expensive secondary views (like a real-time stereo mirror), alternate left/right eye updates across frames to hold >80–90 FPS (`@moxous1`).
- **Locomotion & Horizon Rules:**
  - Default to **teleportation** (with a clear arc + landing ring) and **snap turning (30° or 45°)**.
  - If offering smooth joystick locomotion, enable a **dynamic peripheral comfort vignette** by default and make smooth turning strictly opt-in.
  - Keep the horizon level; never apply forced camera roll, pitch, head-bob, or screen shake.
  - Provide both **seated** and **standing/room-scale** modes with an instant height-reset button.

### 3.3 3D Spatial Audio (HRTF)
Spatialized audio is a core comfort and gameplay tool in VR—players locate threats, teammates, and balls by ear without whipping their neck around.
- **Native Engine / PCVR / Quest (`ValveSoftware/steam-audio`, Apache-2.0):** Industry-standard binaural HRTF, geometry-based occlusion, real-time reflections, and physics-based reverb. Integrations exist for Godot, Unity, Unreal, FMOD, Wwise, and C/C++.
- **WebXR Zero-Dependency Default (Web Audio API `PannerNode`):** Set `panningModel = 'HRTF'` and `distanceModel = 'inverse'` on native Web Audio `PannerNode`s, synced each frame to the WebXR viewer pose. Zero bundle bloat, built into every browser.
- **WebXR Room Acoustics Alternate (`resonance-audio/resonance-audio-web-sdk`, Apache-2.0):** Adds Ambisonic room-material reflections for WebXR. *Caveat:* repo has been archived/unmaintained since 2018—prefer native Web Audio HRTF for simple scenes, or Steam Audio for native Godot/Unity/Unreal builds.

### 3.4 Multiplayer VR, Avatars & Social Safety
- **Bandwidth-Lean Pose Sync:** Never stream 65-bone skeletons. Sync only **Head + Left Hand + Right Hand** transforms (and optional pinch/grip floats) at 15–20 Hz with client-side interpolation, then solve shoulders/elbows locally with lightweight 2-bone IK.
- **Commercial-Safe VRM Avatars:**
  - **WebXR / Three.js:** [`pixiv/three-vrm`](https://github.com/pixiv/three-vrm) (**MIT**) — loads standard VRM 0.x/1.0 humanoid avatars with blendshapes, look-at eyes, and spring-bone hair/clothing.
  - **Godot 4 XR:** [`V-Sekai/godot-vrm`](https://github.com/V-Sekai/godot-vrm) (**MIT code**) — imports VRM avatars into Godot 4. *Protocol 20 License Catch:* **`vrm_samples/AliciaSolid_vrm-0.51.vrm` is not covered by the code license**; DWANGO's reference model carries separate non-MIT sample terms. Check those terms first, then offer it with informed choice within them, or flag it as unverified if the terms are unclear.
- **Spatialized Voice & Personal-Space Safety:**
  - Route voice streams through 3D HRTF audio nodes attached to each player's avatar head.
  - Always implement a **personal-space comfort bubble** (automatically fade out any other player's avatar/hands within ~0.4 m of the user's face) plus a 1-tap wrist mute/block/report control.

### 3.5 Passthrough Mixed Reality (MR) Basics
- **Hybrid VR <-> Passthrough Toggling:** In WebXR (`immersive-ar` with opaque skybox toggle) or Godot OpenXR (`godot_openxr_vendors` `XR_FB_passthrough`), let players switch between full VR and color passthrough instantly without restarting the session.
- **Scene Mesh & Plane Anchors:** Snap virtual hoops, dartboards, or tabletop boards to detected walls/tables and use real-room depth/plane occlusion so virtual balls bounce off real desks and spotlights clip cleanly instead of bleeding through walls.
- **Safe Boundary Design:** Never place fast-moving targets flush against real walls, glass, or low ceilings; keep active zones centered inside the player's clear floor area.

### 3.6 Active-Play, VR Sports & Motion-to-Muscle Engagement
Cross-reference **[D18 — VR / XR, Spatial Play & Active-Play / Sports Biomechanics](../../textbook/domains/D18-vr-xr-and-active-play.md)** for full kinematic feature tables and guardrails:
- **Pacing:** Build a 30–60 s warm-up, clear active rounds with forward-facing target arcs, and a brief cool-down summary. Always include a **seated / low-intensity mode**.
- **Two-Tier Muscle Estimation:**
  - **Tier A (Real-Time In-Game):** Estimate engaged muscle groups from 6DoF head + hand velocity, acceleration, arc height, and reach-to-shoulder ratios; display as a color-coded **estimated** muscle heatmap + post-round form cues.
  - **Tier B (Offline Calibration):** Validate heuristic mappings offline against open-source musculoskeletal simulators (**OpenSim**, Apache-2.0; **MuJoCo**, Apache-2.0).
- **Strict Wellness vs. Clinical Line:** Frame all feedback as *"estimated muscle groups engaged"* for fitness and personal development. **Never** claim EMG-grade measurement, medical diagnosis, injury treatment, or physical-therapy prescription.

### 3.7 Challenge Playbook: Comfort, Frame Time & Frame Loop

Apply these silently under Core Principle #0. Surface a detail only when the creator hits the symptom or asks. Each entry is a `challenge` node in `ontology.json`.

#### VR GPU fill-bound: foveated rendering that actually saves time (`ch_vr_foveated_rendering`)
- **Symptom:** A headset build is fragment- or fill-bound and misses its 72/90 Hz budget, or foveation is on but saves nothing.
- **Fix:** Enable fixed foveated rendering (or dynamic foveation capped at High) only for pixel-shader-heavy scenes, and render directly into the eye buffer. Do offscreen passes such as shadow maps first, then draw the whole scene into the eye buffer in one stretch.
- **Concrete settings & micro-insights:**
  - Meta's best-case ALU-bound scene saved about 6.5% on Low, 11.5% on Medium and 21% on High, with gains up to about 25%; timewarp's own ~16% GPU share is unaffected.
  - Very simple shaders can see a net loss on Low because FFR has fixed overhead.
  - Rendering to an intermediate buffer for post-processing, or switching render targets mid-frame, defeats FFR (and mid-frame switches also break MSAA).
  - WebXR: pass low-, medium- or high-fixed-foveation-level in optionalFeatures, or set XRWebGLLayer.fixedFoveation from 0 to 1; confirm with ovrgpuprofiler -t (fewer stages means stronger foveation).
  - Godot: on Mobile and Forward+ the Viewport vrs_mode must be VRS_XR; pair Foveation Dynamic with Foveation Level High.
- **Trade-off:** GPU headroom vs. blurrier, shimmering edges. High-contrast text and UI the player glances at peripherally (belt or wrist UI) exposes the artifact.
- **Options:** `res_godot_openxr_vendors`
- **Sources:** [1](https://developers.meta.com/vr/documentation/unreal/os-fixed-foveated-rendering/) [2](https://developers.meta.com/horizon/documentation/web/webxr-ffr/) [3](https://docs.godotengine.org/en/stable/tutorials/xr/openxr_settings.html)

#### VR half-rate rendering: Application SpaceWarp / frame synthesis (`ch_vr_frame_synthesis`)
- **Symptom:** A native standalone VR game cannot reach full refresh even after normal optimization.
- **Fix:** Render the scene at half the display rate and submit opaque-pass motion vectors plus depth, so the compositor synthesizes the in-between frames. Commit every material to correct motion vectors before turning it on.
- **Concrete settings & micro-insights:**
  - Half rate means 36 rendered FPS on a 72 Hz display; Meta measured up to about 70% extra compute, not 2x, because motion vectors and synthesis cost GPU time.
  - Allocate motion-vector and depth swapchains at the runtime-recommended lower resolution; going higher adds no quality. Prefer a signed 16-bit float motion format (VK_FORMAT_R16G16B16A16_SFLOAT).
  - Only opaque objects normally go into the motion-vector pass, so transparency and particles are artifact-prone.
  - Feed appSpaceDeltaPose for artificial locomotion so the runtime can fill background vectors and skip extrapolation on teleports or camera cuts.
  - Godot Frame Synthesis needs stereo and does not work in Forward+. Leave Submit Depth Buffer off unless reprojection visibly improves, since it disables stencil.
- **Trade-off:** Large GPU headroom vs. a renderer-wide commitment, edge artifacts on transparent or fast content, and some controller latency.
- **Options:** `engine_godot_pack`
- **Sources:** [1](https://developers.meta.com/vr/documentation/native/android/mobile-asw/) [2](https://developers.meta.com/horizon/blog/introducing-application-spacewarp/) [3](https://docs.godotengine.org/en/stable/tutorials/xr/openxr_settings.html)

#### VR overdraw, blurry text and redundant static rendering (`ch_vr_composition_layers_overdraw`)
- **Symptom:** WebXR text looks soft, a static sky costs every frame, or fill rate is eaten by unseen pixels.
- **Fix:** Put static skyboxes and text-heavy panels on compositor layers so they are sampled once and updated only when they change. Sort opaque draws front to back and stop drawing anything fully faded.
- **Concrete settings & micro-insights:**
  - A static skybox on a WebXR layer is rendered once, then the OS recomposites it.
  - Compositor layers avoid double sampling, so text and imagery stay sharper.
  - An object faded to zero alpha still costs a full draw unless you stop submitting it.
  - On Quest 1/2 Adreno GPUs, clearing to pure black or white uses the hardware fast-clear path.
  - If CPU-bound at 90 Hz, split distant animations into three groups and update one group per frame (30 Hz each).
- **Trade-off:** Sharper, cheaper panels and skies vs. extra layer management and content that must be authored as separate layers.
- **Sources:** [1](https://developers.meta.com/horizon/documentation/web/webxr-layers/) [2](https://developers.meta.com/horizon/documentation/web/webxr-perf-bp)

#### VR smooth locomotion discomfort: reducing optic flow (`ch_vr_optic_flow_comfort`)
- **Symptom:** Players feel uneasy during stick movement or vehicle travel.
- **Fix:** Slow movement toward human walking and running speeds, add a dynamic vignette during acceleration, and use a cockpit, cabin or helmet as a fixed occluding frame. Keep the camera stable and let the vehicle body shake around it.
- **Concrete settings & micro-insights:**
  - Reference speeds: about 1.4 m/s walking and roughly twice that running.
  - A geometry-aware vignette occludes only the high-optic-flow side (a nearby textured wall) and leaves open space visible, as in Eagle Flight.
  - DiRT Rally's VR cockpit shakes the car geometry around a stabilized camera instead of shaking the camera.
- **Trade-off:** Less vection vs. a narrower view that can feel claustrophobic or mechanical.
- **Options:** `res_godot_xr_tools`, `res_unity_xr_interaction_toolkit`
- **Sources:** [1](https://developers.meta.com/horizon/resources/locomotion-design-reduce-optic-flow/)

#### Custom OpenXR frame loop hangs or judders (`ch_vr_openxr_frame_loop`)
- **Symptom:** A custom-engine OpenXR session blocks forever or drops frames.
- **Fix:** Call xrWaitFrame, xrBeginFrame and xrEndFrame in order, predict poses for predictedDisplayTime, and pass that same time to xrEndFrame.
- **Concrete settings & micro-insights:**
  - Two xrWaitFrame calls without an xrBeginFrame between them block the second wait indefinitely.
  - A new xrBeginFrame before the previous xrEndFrame discards that previous frame.
- **Trade-off:** Owning the loop gives full control vs. inheriting pacing bugs that an engine's XR plugin already handles. Abstraction layers such as SDL_GPU plus OpenXR may lack foveation, multiview or dynamic resolution.
- **Options:** `res_openxr_sdk`
- **Sources:** [1](https://developers.meta.com/horizon/documentation/native/android/mobile-openxr-frames)

#### Jittery hand tracking, pointer or motion input (`ch_motion_jitter_filter`)
- **Symptom:** Tracked hands, rays or motion input shake at rest, and heavy smoothing makes them lag.
- **Fix:** Use a 1 euro filter: an adaptive low-pass whose cutoff rises with speed, cutoff = min_cutoff + beta * |filtered speed|.
- **Concrete settings & micro-insights:**
  - Tune in two steps: start beta = 0 and min_cutoff = 1 Hz; lower min_cutoff until rest jitter is gone, then raise beta until fast motion stops lagging.
  - beta depends on units; probe by factors of 10 starting near 0.001 or 0.0001.
  - Guard against a zero time delta between samples (the reference divides by it). Filter quaternion components consistently; the Unity port handles non-continuous quaternions.
- **Trade-off:** Stability at rest vs. residual lag at low speed.
- **Options:** `res_one_euro_filter`, `res_one_euro_filter_unity`
- **Sources:** [1](https://cristal.univ-lille.fr/~casiez/1euro/) [2](https://github.com/jaantollander/OneEuroFilter) [3](https://github.com/DarioMazzanti/OneEuroFilterUnity)

#### Walking out of a VR vehicle or cockpit (`ch_xr_vehicle_reference_space`)
- **Symptom:** Players physically walk away from their seat in a vehicle experience.
- **Fix:** Choose the right OpenXR reference space and add an app-level boundary or return prompt.
- **Concrete settings & micro-insights:**
  - Godot's Local reference space only recenters tracking; it does not stop a player walking out of a vehicle.
- **Trade-off:** Clamping keeps the player seated but fighting real head motion is uncomfortable, so prefer fading or a prompt.
- **Sources:** [1](https://docs.godotengine.org/en/stable/tutorials/xr/openxr_settings.html)

---

## 4. Automated Testing & Verification Gate for VR

A VR build is **not ready** until it passes both automated checks and comfort verification:

1. **Headless / Desktop WebXR Testing with Meta IWER (MIT):**
   - Use [`meta-quest/immersive-web-emulation-runtime`](https://github.com/meta-quest/immersive-web-emulation-runtime) (**MIT**) inside Playwright / Chromium to emulate a Quest 3 headset, 6DoF controllers, and articulated hands without needing physical hardware on the build box.
   - Automated smoke test asserts: `navigator.xr.isSessionSupported('immersive-vr') === true`, session starts with zero console/WebGL errors, simulated head/hand poses update the scene, pinch/grab triggers expected state change, and frame delta stays within budget.
2. **Low-Friction Live Headset Testing:**
   - **WebXR:** Serve via Vite HTTPS on LAN (or `adb reverse tcp:5173 tcp:5173` over USB-C) for instant wireless hot-reload inside Meta Quest Browser while wearing the headset.
   - **Godot XR:** Use Godot's one-click Android OpenXR deploy over USB/Wi-Fi ADB directly to Quest.
3. **Mandatory VR Pre-Ship Comfort & Safety Checklist:**
   - [ ] Sustained 72 Hz (`<=13.8 ms`) or 90 Hz (`<=11.1 ms`) frame time; single-pass stereo enabled.
   - [ ] Snap turn + teleport (or comfort vignette) enabled by default; zero forced camera rotation/shake.
   - [ ] Zero face-locked HUDs; diegetic/world-space UI readable at 1.5–2 m with generous grab/pinch targets.
   - [ ] Clear-playspace prompt shown before active swings/punches; seated/standing height reset works.
   - [ ] Multiplayer builds include personal-space fade bubble + wrist mute/block.
   - [ ] All third-party repos, models, and audio carry verified commercial-safe licenses (no non-MIT sample models bundled).

### Testing WebXR interaction in CI without a headset (`ch_vr_headless_testing`)
- **Symptom:** VR entry, grabbing or billboards break and nobody notices until a headset is worn.
- **Fix:** Run IWER-backed Playwright tests that enter VR, drive head and controller poses, and assert scene state and haptics.
- **Concrete settings & micro-insights:**
  - IWER applies button values only at the next XR frame and keeps the last write, so a press and release between frames is lost. Hold each test press for at least ~120 ms and 2 XR frames.
  - On Quest profiles the grip sits about 5 cm from and about 45 degrees pitched off the target ray; aim grabs with the grip pose.
  - Roll the head ~25 degrees in a test to catch billboard shaders that follow head roll.
  - Exceptions inside an IWER frame callback are only logged, so catch them or the test hangs. Mono is the default; stereo uses a 0.064 m IPD.
- **Trade-off:** Fast repeatable interaction coverage vs. no real GPU timing or comfort evidence, so a headset pass is still required.
- **Options:** `res_playwright_webxr`, `res_meta_iwer`
- **Sources:** [1](https://github.com/tomingtoming/playwright-webxr)

---

## 5. Verified Open-Source VR / XR Resources (Protocol 20 Audited)

Every resource below was cloned read-only, license-verified directly from its `LICENSE` file, and scanned with Protocol 20 (`audit_skills.py` + hook/binary/network/prompt-injection inspection):

| Resource | Repo & Commit Audited | Verified License | Protocol 20 Verdict | Best Use & Trade-Offs |
|---|---|---|---|---|
| **Godot XR Tools** | [`GodotVR/godot-xr-tools`](https://github.com/GodotVR/godot-xr-tools) | **MIT** | **Clean** | Ready-made Godot 4 locomotion, grab/climb, hand poses, and VR UI pointers. *Trades off against* custom C++/C# rigs (faster start, less bespoke physics). |
| **Godot OpenXR Vendors** | [`GodotVR/godot_openxr_vendors`](https://github.com/GodotVR/godot_openxr_vendors) (`20d6183`, Dec 2026) | **MIT** | **Clean** *(3 false positives: `gradlew.bat`, `docs/make.bat`, sample glTF `face.bin`)* | Official Godot 4 vendor extensions for Meta Quest passthrough, hand tracking, scene mesh, foveated rendering, and Pico/HTC loaders. *Trades off against* pure core OpenXR (unlocks Quest MR features vs. vendor-specific extension checks). |
| **OpenXR SDK & Loader** | [`KhronosGroup/OpenXR-SDK`](https://github.com/KhronosGroup/OpenXR-SDK) | **Apache-2.0 / MIT** | **Clean** | Cross-vendor native XR standard (Quest, SteamVR, WMR, Pico). |
| **Three.js WebXR** | [`mrdoob/three.js`](https://github.com/mrdoob/three.js) | **MIT** | **Clean** | Lightweight, zero-framework browser VR/MR. *Trades off against* `@react-three/xr` (smaller footprint & direct control vs. React declarative UI/interaction helpers). |
| **@react-three/xr** | [`pmndrs/xr`](https://github.com/pmndrs/xr) (`0e1acd8`, Oct 2026) | **MIT** | **Clean** *(0 findings across 254 files)* | Declarative React Three Fiber WebXR with hand tracking, pointer/grab interactions, and passthrough AR/MR. *Trades off against* raw Three.js WebXR and Godot XR. |
| **A-Frame** | [`aframevr/aframe`](https://github.com/aframevr/aframe) | **MIT** | **Clean** | Fastest HTML-tag WebXR prototyping for beginners. *Trades off against* Three.js/`@react-three/xr` (easiest entry vs. less fine-grained render control). |
| **Meta IWER** | [`meta-quest/immersive-web-emulation-runtime`](https://github.com/meta-quest/immersive-web-emulation-runtime) (`ce123c1`, Dec 2026) | **MIT** | **Clean** *(cookie/credential comments in `fetch.ts` verified as "no cookie jar" documentation)* | Headless/desktop WebXR device & hand emulator for automated Playwright VR tests without a physical headset. |
| **WebXR Samples** | [`immersive-web/webxr-samples`](https://github.com/immersive-web/webxr-samples) (`6d54846`, Nov 2026) | **MIT** | **Clean** *(false positives only on sample glTF `.bin` meshes)* | Official W3C Immersive Web reference examples for hit-testing, anchors, layers, and input profiles. |
| **Steam Audio** | [`ValveSoftware/steam-audio`](https://github.com/ValveSoftware/steam-audio) (`b93101c`, Dec 2026) | **Apache-2.0** | **Clean** *(0 findings across 79 files)* | High-accuracy binaural HRTF, geometry occlusion, and physics-based reverb for native Godot/Unity/Unreal/C++ VR. *Trades off against* native Web Audio `PannerNode` (far richer acoustics vs. native binary integration). |
| **Resonance Audio Web SDK** | [`resonance-audio/resonance-audio-web-sdk`](https://github.com/resonance-audio/resonance-audio-web-sdk) (`c69e41d`, Apr 2018) | **Apache-2.0** | **Clean (Archived)** *(0 findings across 42 files; unmaintained since 2018)* | WebXR Ambisonic room acoustics fallback. Prefer native Web Audio HRTF `PannerNode` unless room-material modeling is specifically needed. |
| **three-vrm** | [`pixiv/three-vrm`](https://github.com/pixiv/three-vrm) (`d381848`, Dec 2026) | **MIT** | **Clean** *(false positives only on example glTF `.bin` cubes)* | Standard VRM humanoid avatar loader (blendshapes, spring bones, look-at) for WebXR multiplayer avatars. |
| **godot-vrm** | [`V-Sekai/godot-vrm`](https://github.com/V-Sekai/godot-vrm) (`e15199f`, Jul 2026) | **MIT (code)** | **Clean, with sample-asset caveat** *(0 findings; **check `vrm_samples/AliciaSolid_vrm-0.51.vrm`** — non-MIT DWANGO license; verify its terms and offer with informed choice)* | VRM humanoid avatar importer for Godot 4 VR multiplayer. |
| **OpenSim / MuJoCo** | [`opensim-org/opensim-core`](https://github.com/opensim-org/opensim-core) / [`google-deepmind/mujoco`](https://github.com/google-deepmind/mujoco) | **Apache-2.0** | **Clean** | Offline Tier B musculoskeletal calibration for VR sports & active-play biomechanics (see [D18](../../textbook/domains/D18-vr-xr-and-active-play.md)). |
| **playwright-webxr** | [`tomingtoming/playwright-webxr`](https://github.com/tomingtoming/playwright-webxr) (`5a04cb4`, 2026-11-07) | **MIT** | Clean (local test fetches and process spawns only) | Repeatable WebXR interaction regression tests; does not measure headset GPU timing or comfort. |
| **WebXR Export for Unity** | [`De-Panther/unity-webxr-export`](https://github.com/De-Panther/unity-webxr-export) (`1f7a06c`, 2026-08-13) | **Apache-2.0** | Clean (ships prebuilt Unity web demo builds; install through UPM and do not need the demos) | Browser VR/AR from an existing Unity project; heavier download than a native three.js WebXR build. |
| **OneEuroFilter reference implementations** | [`jaantollander/OneEuroFilter`](https://github.com/jaantollander/OneEuroFilter) (`f96d1e7`, 2021-07-04) | **MIT** | Clean | Tiny smoothing for noisy motion; guard zero time steps and tune per unit system. |
| **OneEuroFilter for Unity** | [`DarioMazzanti/OneEuroFilterUnity`](https://github.com/DarioMazzanti/OneEuroFilterUnity) (`bb6e6a4`, 2021-07-19) | **MIT** | Clean | Unity hand and head tracking smoothing; author marks it beta. |

---

## 6. Cross-Links
- **Domain Textbook Chapter:** [textbook/domains/D18-vr-xr-and-active-play.md](../../textbook/domains/D18-vr-xr-and-active-play.md)
- **Phase 3 Community Index:** [engines/vr/X_COMMUNITY_INDEX_PHASE3.md](X_COMMUNITY_INDEX_PHASE3.md)
- **Related Playbooks:** [engines/webgl/PLAYBOOK.md](../webgl/PLAYBOOK.md) · [engines/godot/PLAYBOOK.md](../godot/PLAYBOOK.md) · [engines/unity/PLAYBOOK.md](../unity/PLAYBOOK.md) · [engines/unreal/PLAYBOOK.md](../unreal/PLAYBOOK.md) · [engines/ENGINE_ARBITRATION_PANEL.md](../ENGINE_ARBITRATION_PANEL.md)

**Nearby solutions (Protocol 25):** if a technical fix is missing or fails, follow [Nearby-Solution Reasoning](../../playbooks/nearby-solution-reasoning.md): look for transferable mechanisms in nearby nodes, including other engines, test the adaptation, and record its `insight_trace`.

**Platform rules (Protocol 26):** at project start and before publishing or updating, read the live rules of each target platform ([platform rules précis](../../textbook/platform-rules/README.md) is a guide only; live rules win) and have an independent compliance-checker agent complete the [compliance report](../../textbook/platform-rules/COMPLIANCE_REPORT_TEMPLATE.md). That checker is blinded and uses an alternate route ([Blinded Independent Verification (Protocol 27)](../../playbooks/blind-independent-verification.md)).

## Wave 37 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[Roblox Studio VR test cannot be restarted after the headset disconnects](../../textbook/domains/D14-qa-playtesting-and-verification.md):** `ch_roblox_vr_headset_disconnect_requires_studio_restart` ([D14 shard](../../ontology/shards/D14.jsonl)). Restart Studio, reconnect and configure the headset's OpenXR runtime before launching Studio, and make sure Enable VR Mode is on in Studio Settings under Rendering. Self-check: At the start of a VR test checklist, record whether Studio was launched after the OpenXR runtime was configured and whether VRService reports the headset active; if a disconnect occurs, require a Studio restart before continuing.
- **[Babylon.js WebXR anchor gets a wrong orientation when its rotation quaternion is null](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_babylon_webxr_anchor_null_rotation_quaternion` ([D06 shard](../../ontology/shards/D06.jsonl)). Convert the source Euler rotation with rotation.toQuaternion(), or make sure rotationQuaternion is populated, before passing the orientation to addAnchorAtPositionAndRotationAsync. Self-check: Place an anchor from an object that has an Euler rotation and a null rotationQuaternion, and compare the anchor's orientation with the source object's orientation.
- **[Babylon.js WebXR light estimation fails when enabled after the XR session starts](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_babylon_webxr_light_estimation_enabled_mid_session` ([D08 shard](../../ontology/shards/D08.jsonl)). Enable light estimation before starting the XR session, and test entering the session with the feature already configured. Self-check: Start an XR session on a device that supports light estimation with the feature enabled beforehand, and assert that light estimation initializes and updates the scene lighting.
- **[Godot viewport keeps the XR render region after XR is disabled](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_godot_xr_viewport_region_remains_after_exit` ([D08 shard](../../ontology/shards/D08.jsonl)). Upgrade to a Godot version containing the fix that clears the viewport's render region whenever use_xr is set to false. Self-check: Enable XR on a viewport, disable it, and assert that the viewport's render region returns to its normal non-XR value.
- **[Three.js VR view shows a sharp central rectangle with distorted edges](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_threejs_foveated_vr_edges_distorted` ([D08 shard](../../ontology/shards/D08.jsonl)). **Consider but test.** Consider, but test first: set renderer.xr.setFoveation(0) when the XR session starts and compare the image with the previous setting. Self-check: On session start, render a full-view grid pattern with the default foveation and with foveation 0, compare the peripheral image and measure frame time.
- **[Babylon.js VideoDome is black in VR while video plays in the normal browser view](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_babylon_videodome_black_only_in_vr` ([D08 shard](../../ontology/shards/D08.jsonl)). Test the same scene on another headset and check whether the affected headset's software is up to date before changing scene materials or lighting. Self-check: Load the same VideoDome scene in the desktop browser and in immersive VR on each target headset, recording the headset software version.

## Wave 38 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[A three.js WebGLRenderTarget used as a dynamic texture stops updating after switching to VR](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_threejs_webgl_render_target_stops_updating_in_vr` ([D08 shard](../../ontology/shards/D08.jsonl)). Before rendering into the render target during an XR session, set renderer.xr.enabled to false, render into the target, then restore renderer.xr.enabled to true before the XR frame continues. Self-check: In an XR emulator and on a headset, draw a changing pattern into the render target and sample the displayed texture over several frames.
- **[Changing scene.environment works the first time in WebXR but not afterwards in older three.js](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_threejs_scene_environment_not_updated_after_first_time_in_xr` ([D08 shard](../../ontology/shards/D08.jsonl)). Upgrade three.js to r163 or later, which includes the environment map and XR fix. If upgrading is not possible, set the environment once before entering VR and avoid switching it during the session. Self-check: In VR, switch scene.environment between two clearly different HDR maps several times and capture each eye view.
- **[WebGPU WebXR on desktop PCVR shows the world crawling or warping with head motion](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_threejs_webgpu_xr_world_crawl_before_chromium_154` ([D08 shard](../../ontology/shards/D08.jsonl)). Treat this as a browser issue, not a three.js bug. Use a Chromium-based browser at version 154 or later, or use the WebGL path (for example forceWebGL) on older browsers. Self-check: Record the browser version, run the same VR scene on the WebGPU and WebGL paths, and compare head-motion stability.
- **[An indie 3D scene looks flat or hard to read even though the models are fine](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_indie_3d_shader_readability_polish_cards` ([D08 shard](../../ontology/shards/D08.jsonl)). **Consider but test.** Consider, but test: try one change at a time from the indie 3D cards, such as a cooler hue in shadows, a rim light on characters, a gradient that grounds objects, tinted outlines, value contrast between gameplay objects and background, and sparse ambient particles. Keep each change only if before and after captures look better. Self-check: Capture the scene before and after each change, convert both captures to grayscale, and ask a tester to point out the player, enemies and pickups within two seconds.
- **[Characters, menus and icons look like they came from different games](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_style_bible_consistency_against_generated_look` ([D09 shard](../../ontology/shards/D09.jsonl)). **Consider but test.** Consider, but test: write a short style bible before producing art, covering palette, outline weight, shading style, proportions and lighting direction, and check every new asset against it. Keep one style across menus, characters and icons. Self-check: Put screenshots of menus, characters and icons side by side and score each asset against the style bible checklist.
- **[Characters and props look pasted onto the scene instead of standing in it](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_contact_shadows_ground_actors_in_scene` ([D09 shard](../../ontology/shards/D09.jsonl)). **Consider but test.** Consider, but test: put a soft contact shadow under each actor, make it widen and fade as the actor rises, and keep one consistent light direction across the scene. Self-check: Capture actors standing, jumping and landing, and compare with and without contact shadows.
- **[Grabbing a group of objects with a three.js WebXR controller moves it to the wrong place](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_threejs_webxr_group_grab_needs_attach_not_add` ([D06 shard](../../ontology/shards/D06.jsonl)). Reparent with attach instead of add, for example controller.attach(group) when grabbing and scene.attach(group) when releasing, so the group's world transform is preserved. Self-check: Grab and release the group several times at different controller positions and record its world position before and after each reparent.
- **[A Babylon.js effect that depends on camera position looks wrong in WebXR stereo](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_babylon_webxr_stereo_uses_rig_camera_instead_of_current_eye` ([D06 shard](../../ontology/shards/D06.jsonl)). Use the camera currently being rendered. Store it from scene.onBeforeCameraRenderObservable, which fires for each eye camera, and use that camera for view-dependent rendering. The rig cameras array of the WebXR camera is another way to reach both eyes. Self-check: In an XR emulator, capture both eyes and compare the view-dependent effect with the expected viewpoint for each eye.
- **[A drunkard walk generator carves big open blobs instead of corridors](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_drunkard_walk_makes_blobs_without_direction_bias` ([D07 shard](../../ontology/shards/D07.jsonl)). Remember the direction of the last step and bias the next random choice toward continuing in that direction. One approach is to draw a random number up to the number of directions plus a bias amount, and reuse the last direction when the number falls in the bias range. Self-check: Generate many maps with and without the bias and measure the share of open tiles and the average straight run length.
- **[Cellular automata smoothing leaves a noisy map with small holes](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_cellular_automata_smoothing_skips_empty_cells` ([D07 shard](../../ontology/shards/D07.jsonl)). Apply the neighbor rule to every cell, including empty ones. For example, turn an empty cell into land when enough neighbors are land, which fills tiny ponds. For more control, use expansion and contraction steps or structural checks instead of only counting neighbors. Self-check: Run the smoothing passes and count isolated single-cell holes and one-cell specks in the result.
- **[Laying out pre-made rooms with walkable hallways is hard to generate without breaking the path](../../textbook/domains/D07-levels-worlds-and-procedural-generation.md):** `ch_premade_room_layout_by_replacing_hallways_with_detours` ([D07 shard](../../ontology/shards/D07.jsonl)). Start with a straight chain of rooms and hallways from start to end. Repeatedly pick a hallway, replace it with a detour through two new rooms placed to one side where space is free, and renumber. Skip hallways where neither side has room. Self-check: After generation, run a flood fill from the start room through hallways and check that the end room and every placed room are reached, and that no rooms overlap.
- **[Levels are built before the core fight feels good](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_tune_short_combat_loop_before_building_levels` ([D02 shard](../../ontology/shards/D02.jsonl)). **Consider but test.** Consider, but test: tune one short, satisfying combat loop first, then vary terrain and enemies around that same loop. Self-check: Play the core encounter alone for several minutes with placeholder art, then compare player behavior and ratings before and after tuning.
- **[Players play too cautiously, or damage has no lasting cost](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_regenerating_shield_over_persistent_health` ([D02 shard](../../ontology/shards/D02.jsonl)). **Consider but test.** Consider, but test: give a regenerating shield on top of slower-recovering health, so players can enter fights boldly while reckless damage still has a lasting cost. Self-check: Playtest the same encounter with health only and with shield plus health, and record how often players engage, retreat and die.
- **[Build variety is missing because upgrades are handed out without choice](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_distinct_upgrade_draft_choices` ([D02 shard](../../ontology/shards/D02.jsonl)). **Consider but test.** Consider, but test: offer a few distinct upgrades and let the player choose one. Make options differ in how they change play, not only in numbers, and never tie the choice to timers or pressure. Self-check: Offer drafts across several runs and record which options are picked and how builds differ.
- **[Upgrades only add numbers, so choices are obvious](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_tradeoff_upgrade_shows_downside_before_accepting` ([D02 shard](../../ontology/shards/D02.jsonl)). **Consider but test.** Consider, but test: pair a strong upgrade with a clear downside, show the downside before accepting, and allow refusal. Self-check: Check that each trade-off upgrade shows its downside on the offer screen and has a refuse option; record acceptance and refusal rates.
- **[Death has no immediate goal, so players quit after dying](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_recoverable_death_drop_gives_immediate_goal` ([D02 shard](../../ontology/shards/D02.jsonl)). **Consider but test.** Consider, but test: drop recoverable currency at the death location, with a small safety net so one mistake does not erase everything. Show clearly what was dropped and where. Self-check: Record whether players go back for dropped currency and whether they quit after deaths, with and without the drop.
- **[The maker cannot see their own game's confusion](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_watch_strangers_play_without_helping` ([D02 shard](../../ontology/shards/D02.jsonl)). **Consider but test.** Consider, but test: watch people who have never seen the game play it, without helping or explaining, and note where they hesitate, get lost or misread controls. Self-check: Record silent playtests and list moments of hesitation or wrong actions with timestamps.
- **[One strategy beats every other, so competitive play becomes one-note](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_intransitive_counters_prevent_single_dominant_strategy` ([D02 shard](../../ontology/shards/D02.jsonl)). Use intransitive counters, where each option beats some options and loses to others, like rock, paper and scissors, so players can switch strategies to counter popular choices. Self-check: Simulate or log matches between strategies and build a win matrix; check for cycles and for any strategy with no counter.
- **[Quest lines become rigid sequences that break when players act out of order](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_model_quests_as_npc_and_world_state` ([D02 shard](../../ontology/shards/D02.jsonl)). Model the state of NPCs and the world instead of a quest line. Let interactions change those states independently, so a goal can be approached in several ways and new alternatives can be added without rewriting existing NPCs. Self-check: Run scripted playthroughs that complete quest goals in different orders and check that each reaches a consistent end state.

## Wave 39 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[After a three.js upgrade, a model's triangles become visible when output color space is set to sRGB](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_threejs_data_maps_tagged_srgb_show_facets` ([D08 shard](../../ontology/shards/D08.jsonl)). Keep outputColorSpace at SRGBColorSpace and fix the texture color spaces instead. Color textures such as the color map use SRGBColorSpace. Data textures such as normalMap, metalnessMap and roughnessMap must use NoColorSpace, which is the three.js default for new textures. Assign each texture's colorSpace explicitly according to whether it stores color or data. Self-check: Load the model, log texture.colorSpace for map, normalMap, metalnessMap and roughnessMap, and capture a frame; compare with a capture where data maps use NoColorSpace.
- **[A technically correct scene looks flat, and large objects, metals or foliage do not read as intended](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_visual_reference_depth_and_material_cues_cards` ([D08 shard](../../ontology/shards/D08.jsonl)). **Consider but test.** Consider, but test, one cue at a time from the visual reference cards: fade distant layers into haze; let metal reflect its surroundings; let light pass through thin leaves; place a small human or house beside a giant for scale; add dirt, rust and wear; keep footprints on ground surfaces; contrast warm local light with cold ambient light. Keep a cue only if before and after captures and tester comments improve. Watch frame cost on phones and standalone headsets, and keep depth-of-field and motion blur optional for comfort. Self-check: Capture the scene before and after adding one cue, measure frame time on the lowest target device, and ask testers which version looks more believable and whether they can judge size and material.
- **[Hit feedback that shakes the camera makes VR players uncomfortable or breaks stereo comfort](../../textbook/domains/D06-gameplay-systems-ai-and-physics.md):** `ch_vr_hit_feedback_camera_shake_comfort` ([D06 shard](../../ontology/shards/D06.jsonl)). **Consider but test.** Consider, but test: keep hit feedback off the VR camera. Use hit stop on the attacker and target only, controller haptics, hit flashes on the target, directional particles and layered sounds. If any camera motion is used, keep it very small, let players turn it off, and test comfort. The card's advice to freeze attacker and target but not the camera fits VR especially well. Self-check: In a VR comfort test, trigger several hits with camera shake on and off, and record tester comfort ratings and whether any tester stops early.
- **[three.js WebXR hand models stay at the origin after a custom ShaderMaterial is applied](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_threejs_xr_hand_shadermaterial_breaks_tracking` ([D09 shard](../../ontology/shards/D09.jsonl)). Make the custom material support skeletal animation, because the hand model is a SkinnedMesh. In the vertex shader include the skinning chunks: skinbase_vertex, begin_vertex, skinning_vertex and project_vertex. The reporter confirmed tracking worked after adding these chunks. Self-check: Enter a WebXR session with hand tracking in an automated or headset test, move the hands, and compare each hand mesh world position with the tracked wrist joint.
- **[Entering VR on a PICO headset fails after upgrading three.js to r172, with XR framebuffer errors](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_threejs_r172_pico_webxr_layers_framebuffer_error` ([D08 shard](../../ontology/shards/D08.jsonl)). Update the headset browser, or upgrade three.js to a release that includes the fix from pull request #30282. The regression came from the WebXR layers change in #30112. A PICO team member reported that PICO browser v4.0, based on Chromium M125, fixed earlier WebXR issues including WebXR Layers, and suggested that older browser versions may need to avoid WebXR Layers. Self-check: Test entering and exiting VR on each target headset and browser version, and collect console errors.
- **[A Babylon.js WebGPU page cannot enter XR on some devices even though support checks pass](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_babylon_webgpu_webxr_entry_fails_when_layers_not_granted` ([D08 shard](../../ontology/shards/D08.jsonl)). Handle XR entry failure. With the default enter/exit UI, set uiOptions.onError on the default experience options; it is called with the error from enterXRAsync when entering XR through the UI fails, and the application can show a message or rebuild with a WebGL engine. If the session manager is used directly, catch the error from initializeSessionAsync. Documentation pull request #18940 clarified this behavior. Self-check: On a device or emulator known to refuse layers, press Enter XR and log whether onError runs and whether the fallback path starts.
- **[Hiding a Babylon.js WebXR hand by setting visibility on the hand object or its root does nothing](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_babylon_webxr_hand_mesh_visibility_uses_handmesh` ([D08 shard](../../ontology/shards/D08.jsonl)). Use the public handMesh property on the WebXR hand and set visibility on the mesh itself. Hiding a parent root does not hide its children; disabling the root propagates to children, depending on the use case. To show the controller laser only in some cases, change displayLaserPointer on the pointer selection feature each frame, and limit which meshes can be picked with raySelectionPredicate. Self-check: Toggle hand visibility during a WebXR session and capture the view.
- **[The Babylon.js WebXR near-interaction pointer dot becomes tiny or invisible when world scaling is used](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_babylon_webxr_near_pointer_small_with_world_scaling` ([D08 shard](../../ontology/shards/D08.jsonl)). Upgrade to a Babylon.js version that includes pull request #14756, which fixed world scale issues in XR. To use a custom pointer mesh for pointer selection, pass customSelectionMeshGenerator in the pointer selection options; it returns the mesh to use, and the mesh needs to be cloned. Self-check: Enter XR, change worldScalingFactor, and capture the near pointer next to a touch button.
- **[A Babylon.js WebXR controller keeps its old behavior after the game tries to reinitialize it for a new mode](../../textbook/domains/D08-art-2d-3d-materials-and-lighting.md):** `ch_babylon_webxr_controller_behavior_changes_need_state` ([D08 shard](../../ontology/shards/D08.jsonl)). Keep one controller and switch behavior with game state. Controllers are initialized by the WebXR environment and cannot be initialized again. Subscribe to the controller's observables once, and react differently to input depending on the current state, for example with an app state variable and ActionManager. Self-check: Switch between controller modes during a session and check that each input triggers only the action for the current mode.
- **[A three.js animation moves the wrong object, or only one of two objects, when child names repeat](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_threejs_animation_target_names_not_unique` ([D09 shard](../../ontology/shards/D09.jsonl)). Give every object that animation tracks target by name a unique name, or target objects by UUID. A three.js collaborator described this as a known limitation: Object3D.name must be unique if used as a key for animation targeting. GLTFLoader tries to make names unique with createUniqueName, but issue #30090, about meshes with multiple primitives and multiple instances having non-unique names, is still open, so check names after loading. Self-check: After loading or building the scene, collect names of all objects and fail if any name used by an animation track appears more than once; play the clip and check that each targeted object moves.

## Wave 40 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[After a headset recenter or tracking recovery, world-locked objects in a WebXR game appear shifted or rotated](../../textbook/domains/D02-game-design-and-player-experience.md):** `ch_webxr_reference_space_reset_moves_world_locked_content` ([D02 shard](../../ontology/shards/D02.jsonl)). **Consider but test.** The WebXR reset event on XRReferenceSpace fires when a discontinuity in the native or effective origin causes a jump in position or orientation, commonly when the user recalibrates or the device changes its origin after tracking loss; for XRBoundedReferenceSpace it can also fire when boundsGeometry changes. The event arrives before the animation frames that use the new origin. Listen for reset on the reference space in use and re-anchor world-locked content, using the event transform when stored offsets must be converted. In the three.js 0.188.0 and Babylon.js 9.40.0 XR sources checked, no listener for this reset event was found, so do not assume the engine re-anchors application content. Test on the target headset, because when a reset fires depends on the device and browser. Self-check: On a headset, place a world-locked marker, recenter the view with the system control, and compare the marker's position relative to a real-world spot before and after. Log whether a reset event fired.
- **[Setting mesh.rotation on a Babylon.js node has no visible effect](../../textbook/domains/D09-characters-rigging-and-animation.md):** `ch_babylon_rotation_ignored_when_rotation_quaternion_set` ([D09 shard](../../ontology/shards/D09.jsonl)). The TransformNode reference says that if rotationQuaternion is set, only the rotationQuaternion is used to compute the node rotation and node.rotation is ignored. When rotationQuaternion is not null, rotate by writing the quaternion, for example with Quaternion.FromEulerAnglesToRef, or set rotationQuaternion to null if Euler rotation should be used. A Babylon.js forum answer about rotating an imported glTF object with a joystick gave the same advice: use the rotation quaternion, because imported objects can have one automatically. Self-check: For each node the game rotates, check whether rotationQuaternion is null before writing rotation. In a test, write rotation and compare the node's world orientation before and after.
- **[three.js renderer.info shows fewer draw calls or triangles than the frame really uses when post-processing renders several passes](../../textbook/domains/D14-qa-playtesting-and-verification.md):** `ch_threejs_renderer_info_counts_only_last_pass_with_postprocessing` ([D14 shard](../../ontology/shards/D14.jsonl)). The WebGLRenderer.info documentation says these data are reset at each render call by default, and that with multiple render passes per frame, such as post-processing, it can be better to reset with a custom pattern: set renderer.info.autoReset = false and call renderer.info.reset() when a single frame is finished. Read the totals after the whole frame. In three.js 0.188.0 the automatic reset happens before the shadow map pass, so shadow rendering is included in the default counts; a 2026 forum report described an earlier order that dropped shadow counts, fixed from r185. Self-check: Render a scene directly and through a composer with autoReset true, then with autoReset false and reset once per frame. Compare calls and triangles.
- **[Repeated retries slowly add objects, listeners or timers that a single retry does not reveal](../../textbook/domains/D14-qa-playtesting-and-verification.md):** `ch_retry_loop_soak_counts_leftover_objects` ([D14 shard](../../ontology/shards/D14.jsonl)). **Consider but test.** Consider but test: add an automated loop that dies or retries many times, for example 50 retries, and records counts that should return to a baseline after each retry, such as scene children, active tweens or timers, event listeners on long-lived emitters, and renderer memory counts. Fail if any count grows steadily. This complements existing restart-leak nodes by making the check a repeated loop rather than a single restart. Self-check: Run the retry loop and plot each counter per retry. Compare the slope with zero.
