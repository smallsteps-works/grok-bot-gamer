# Phase 3 — VR / XR & Spatial Gaming Playbook

> **Mission:** Give any Game-Building Grok Bot a complete, commercial-safe, zero-overwhelm path to build, test, and ship **VR, Passthrough Mixed Reality (MR), and Active-Play Spatial Games** across **WebXR**, **Meta Quest / Horizon Store**, **SteamVR / PCVR**, **Roblox VR**, and **Apple visionOS**—while keeping comfort, frame rate, physical safety, and license hygiene non-negotiable.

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
  - Always enable **Single-Pass Stereo / Multiview** and **Fixed Foveated Rendering (FFR)** where supported.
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
  - **Godot 4 XR:** [`V-Sekai/godot-vrm`](https://github.com/V-Sekai/godot-vrm) (**MIT code**) — imports VRM avatars into Godot 4. *Protocol 20 License Catch:* **never ship `vrm_samples/AliciaSolid_vrm-0.51.vrm`** in a commercial game; DWANGO's reference model carries separate non-MIT sample terms.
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
| **godot-vrm** | [`V-Sekai/godot-vrm`](https://github.com/V-Sekai/godot-vrm) (`e15199f`, Jul 2026) | **MIT (code)** | **Clean, with sample-asset caveat** *(0 findings; **do not bundle `vrm_samples/AliciaSolid_vrm-0.51.vrm`** — non-MIT DWANGO license)* | VRM humanoid avatar importer for Godot 4 VR multiplayer. |
| **OpenSim / MuJoCo** | [`opensim-org/opensim-core`](https://github.com/opensim-org/opensim-core) / [`google-deepmind/mujoco`](https://github.com/google-deepmind/mujoco) | **Apache-2.0** | **Clean** | Offline Tier B musculoskeletal calibration for VR sports & active-play biomechanics (see [D18](../../textbook/domains/D18-vr-xr-and-active-play.md)). |

---

## 6. Cross-Links
- **Domain Textbook Chapter:** [textbook/domains/D18-vr-xr-and-active-play.md](../../textbook/domains/D18-vr-xr-and-active-play.md)
- **Phase 3 Community Index:** [engines/vr/X_COMMUNITY_INDEX_PHASE3.md](X_COMMUNITY_INDEX_PHASE3.md)
- **Related Playbooks:** [engines/webgl/PLAYBOOK.md](../webgl/PLAYBOOK.md) · [engines/godot/PLAYBOOK.md](../godot/PLAYBOOK.md) · [engines/unity/PLAYBOOK.md](../unity/PLAYBOOK.md) · [engines/unreal/PLAYBOOK.md](../unreal/PLAYBOOK.md) · [engines/ENGINE_ARBITRATION_PANEL.md](../ENGINE_ARBITRATION_PANEL.md)
