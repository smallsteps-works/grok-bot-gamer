# D18 — VR / XR, Spatial Play & Active-Play / Sports Biomechanics

> **Scope:** Building VR, AR, and mixed-reality games, including active sports and fitness play, on stacks with verified commercial-safe licenses. Covers comfort and frame-time limits, what consumer headset tracking can and cannot tell you about the body, a two-tier muscle-feedback pipeline, and a clear line between wellness feedback and medical claims.

## 1. Subdomains
- **VR / XR Engine & Stack Choice:** WebXR (Three.js / A-Frame), Godot XR + Godot XR Tools on OpenXR, Roblox VR, and Unity XR Interaction Toolkit / Unreal OpenXR, picked silently from the creator's device and audience.
- **Comfort, Safety & Frame-Time Engineering:** 72/90/120 Hz budgets, snap turn, teleport and vignette defaults, a stable horizon, and playspace prompts for active sports.
- **Spatial Interaction:** 6DoF head and hand tracking, grabbing, throwing, two-handed holds, hand tracking, and seated, standing, and room-scale modes.
- **VR Sports & Active Play:** swing, punch, throw, squat, and rhythm loops that reward real movement, with warm-up and cool-down pacing.
- **Motion-to-Muscle Estimation:** kinematic features from the headset and controllers, a real-time heuristic muscle heatmap, and offline musculoskeletal calibration.
- **Wellness vs. Clinical Guardrails:** fitness and personal-development feedback is fine for indie games; diagnosis, rehab prescriptions, and clinical claims are not.

## 2. Smart Defaults (Silent)
- If a creator says "VR", "Quest", "headset", or "sports game I can move in", the bot picks the stack itself. It does not show a menu of engines. The creator-facing reply stays one or two plain sentences (Core Principle #0, Smart-Defaults Doctrine).
- **Default stack by goal:** a link anyone can open goes to **WebXR**. A standalone Quest or PCVR game with no engine fees goes to **Godot XR + Godot XR Tools (OpenXR)**. Kids, friends, and instant multiplayer go to **Roblox VR**. High-fidelity commercial VR goes to **Unity XR** or **Unreal OpenXR**, and only when the creator asks for that level.
- **Comfort defaults are on:** snap turn, teleport or a comfort vignette for artificial movement, a stable horizon, and no forced camera rotation. Smooth turning is an opt-in setting.
- **Active-play default:** show a "clear your play space" prompt before the first swing, keep targets in front of the player, and never require blind backward lunges.
- **Muscle feedback default:** label it "estimated muscle groups engaged". Use the Tier A heuristic in real time. Never call it a measurement.
- Measure foveation gains on device and keep text on central compositor layers (`ch_vr_foveated_rendering`, `ch_vr_composition_layers_overdraw`).

## 3. Core VR / XR Engine & Stack Alternates (Licenses Verified December 28, 2026)

| Stack | License (verified) | Pros | Cons | Choose when |
| --- | --- | --- | --- | --- |
| **WebXR: Three.js WebXR** ([mrdoob/three.js](https://github.com/mrdoob/three.js), `3d66caa`) and **A-Frame** ([aframevr/aframe](https://github.com/aframevr/aframe), `022bcc5`) | MIT (both LICENSE files read directly) | Opens from a link, with no store review or install. Works on Quest Browser and desktop browsers. Easy to share and iterate. `boxwrench/SnowVR` (MIT, already vetted) shows a full WebXR sports game with player-reshaped snow. | Lower visual ceiling and tighter CPU/GPU budget on standalone headsets. Fewer built-in locomotion and interaction pieces than native toolkits. Headset features arrive through browser support. | The creator wants instant browser play, sharing by link, or a lightweight sports or demo experience. |
| **Godot XR: Godot** ([godotengine/godot](https://github.com/godotengine/godot), `b729a56`) + **Godot XR Tools** ([godotvr/godot-xr-tools](https://github.com/godotvr/godot-xr-tools), `6c6189b`) | MIT (both LICENSE files read directly) | Fully open source with no royalties. Native OpenXR performance on standalone Quest and PCVR. XR Tools ships ready player rigs, locomotion (including snap turn and teleport), grabbing, climbing, and pointers. | Smaller VR asset and tutorial ecosystem than Unity. XR Tools 4.5.x needs Godot 4.4+, and 4.6.0 fixes behavior on Godot 4.7, so versions must be matched. Exporting to Quest needs the Android toolchain. | The creator wants a native standalone or PCVR game they fully own. |
| **OpenXR** ([KhronosGroup/OpenXR-SDK](https://github.com/KhronosGroup/OpenXR-SDK), `955db16`) | Loader source: Apache-2.0 OR MIT (SPDX headers in `src/loader`). The repo mixes licenses by file (Apache-2.0, MIT, BSL-1.0, CC-BY-4.0 docs), so check each file you copy. | One standard API across Quest, PC VR, and other runtimes. Godot, Unity, Unreal, and Roblox VR all sit on OpenXR or expose it. | It is a hardware abstraction layer, not a game engine. You still need an engine or renderer on top. | Always, as the portability layer under a native engine. Rarely used directly by indie bots. |
| **Roblox VR** (platform; [VR guidelines](https://create.roblox.com/docs/production/publishing/vr-guidelines)) | Roblox platform terms (proprietary engine, free to use) | Instant multiplayer distribution. Roblox VR uses OpenXR for Quest and PC VR. Built-in comfort settings: vignette, stepped rotation, and a fixed third-person camera. Default first-person, third-person comfort, and vehicle cameras. Auto Quality Mode on Quest aims to hold 72 FPS. | Platform rules and content limits apply. Less control over rendering and tracking data than native engines. Raw per-frame body kinematics are harder to reach for biomechanics. | Social or multiplayer VR, younger audiences, or creators already on Roblox. |
| **Unity XR Interaction Toolkit** ([XR-Interaction-Toolkit-Examples](https://github.com/Unity-Technologies/XR-Interaction-Toolkit-Examples)) | Unity Companion License (examples repo LICENSE.md read directly); Unity engine under Unity Personal/Pro terms | Mature interaction, locomotion, and hand systems. Large asset store. Strong Quest support. | Engine license terms: Personal is free under $200k annual revenue and funding, Pro above that (see [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md)). Heavier editor and builds. | High-fidelity commercial VR, or a team already on Unity. |
| **Unreal OpenXR** (engine) | Unreal Engine EULA: 5% royalty on gross revenue over $1M per title (see [unreal/PLAYBOOK.md](../../engines/unreal/PLAYBOOK.md)) | Highest visual fidelity, strong PCVR rendering. | Heaviest builds and hardware needs. Hard to hold standalone frame rates without aggressive optimization. | Premium PCVR visuals requested by the creator. |

**Trade-offs in one line:** WebXR gives reach and zero install but a lower visual ceiling. Godot XR gives native performance and full ownership but a smaller ecosystem. Roblox VR gives instant multiplayer but platform limits. Unity and Unreal give fidelity but heavier builds and license thresholds.

## 4. VR Comfort, Safety & Frame-Time Engineering (Hard Constraints)
- **Frame-time budgets:** 72 Hz = **13.9 ms** per frame, 90 Hz = **11.1 ms**, 120 Hz = **8.3 ms**. Meta's default app refresh rate is 72 Hz, and apps that cannot sustain their chosen rate can fail Horizon Store review. Dropped frames in VR cause judder and nausea fast, so treat the budget as a hard limit, not a target. Render two eyes, so budget draw calls and overdraw for stereo.
- **Comfort defaults:** snap (stepped) turning by default, teleport or a comfort vignette for artificial locomotion, a stable horizon, and acceleration kept short. **Never forcibly rotate or move the player's camera** outside their own head motion.
- **Physical playspace safety for active sports:** show a boundary/Guardian and "clear the area" prompt before play. Keep the action in front of the player. Avoid designs that need blind backward lunges, full-speed overhead swings near walls or ceilings, or diving to the floor. Offer a seated or low-intensity mode. Pause when the headset is removed.
- **Session pacing:** suggest breaks for long active sessions, and keep warm-up and cool-down segments in fitness loops.

## 5. VR Sports, Active-Play & Motion-to-Muscle Engagement

### 5.1 What consumer VR tracking can and cannot infer
Standard consumer VR is **3-point tracking**: the headset plus two 6DoF controllers. Each gives position and orientation over time, so velocity, angular velocity, and acceleration can be derived. A short reach-and-height calibration helps scale estimates to the player.

| Can reasonably estimate | Cannot directly measure (needs more sensors) |
| --- | --- |
| Swing arcs, speed, and timing (bat, racket, club, sword) | Exact isometric muscle tension or force |
| Punch, racket, and throw planes and follow-through | Lower-body foot placement and knee tracking without hip/foot trackers or body tracking |
| Squat and lunge depth from headset height change | True muscle-fiber recruitment (needs EMG) |
| Shoulder elevation and arm abduction from hand height relative to the head | Joint loads and internal forces |
| Torso rotation estimated from head and hand paths (approximate) | Heart rate or calories burned, except as rough estimates |
| Cadence, repetition counts, range of motion, and estimated active intensity | Clinical form assessment |

Optional extra trackers (hip, foot, or wrist bands), headset body tracking, or hand tracking improve lower-body and finger estimates. Treat them as optional upgrades, not requirements.

### 5.2 Two-tier biomechanics & muscle-heatmap pipeline

| Tier | How it works | Pros | Cons | Use |
| --- | --- | --- | --- | --- |
| **Tier A: real-time game heuristic** | Upper-body or full-body IK from head and hands, then joint angles and angular velocities, then a lookup table from motion pattern to anatomical muscle groups, then a glowing muscle-heatmap overlay on an avatar or mirror, then post-round balanced-workout coaching (for example, "estimated: left shoulder 32%, core rotation 45%; try backhand drills next!"). | Fast and cheap enough for standalone headsets at 90 Hz. Easy to author and tune. Good visual motivation. | An estimate, not a measurement. Lookup tables are only as good as their calibration. Lower body is weakly observed with 3-point tracking. | Default for indie VR sports and fitness games. |
| **Tier B: offline musculoskeletal simulation** | **OpenSim** ([opensim-org/opensim-core](https://github.com/opensim-org/opensim-core), `7e60ab5`, **Apache-2.0**, NOTICE read directly) for musculoskeletal modeling, inverse kinematics, and inverse dynamics. **MuJoCo** ([google-deepmind/mujoco](https://github.com/google-deepmind/mujoco), `2831bfb`, **Apache-2.0**, LICENSE read directly) for fast physics simulation of articulated bodies, with muscle-style actuators. | Research-grade reference for checking which muscles a motion loads. Useful to calibrate and sanity-check Tier A tables offline. | Not meant to run inside a 90 Hz headset loop. Needs biomechanics expertise and good motion data. Results still depend on model assumptions. | Offline calibration and validation by the developer, never presented to players as clinical output. |

**Trade-off:** Tier A is real-time and motivating but approximate. Tier B is more principled but offline and expert-heavy. The practical pattern is to calibrate Tier A tables against a few Tier B runs, then ship only Tier A.

### 5.3 Reference concept: study-labeled sports muscle animations (watch item, not adopted)
- **Source:** [`@menrva33` post 2137139331361816813](https://x.com/menrva33/status/2137139331361816813) (December 27, 2026), quoting the author's earlier "SportTech is solved" demo. The video shows a browser viewer, "Booca All Sports", running inside Claude. A 3D figure performs sports motions (football/soccer, handball, basketball, karate, swimming, sprinting, rowing, and more), with **Haut / Muskeln / Skelett / Trikot** views (skin, muscles, skeleton, kit), front/back/left/right camera buttons, phase timelines (for example Anlauf, Übersteigen, Hacke), muscle labels with activation bars (for example oblique abdominals, rectus abdominis, gluteus maximus, quadriceps, calf), two-person duels, and a **Quellen** (sources) button.
- **Author's own numbers (December 28, 2026, unverified):** 151 sports and 1,351 motions; 25 muscle groups per side; about 170 of 1,351 motions use real motion capture; 577 motions have muscle values backed by published studies; traffic-light labels of 90 Verified, 487 Partly backed, and 774 Calculated. The author states **"No clinical accuracy"** and says a disclaimer is inside.
- **Status:** the repo was **not released** as of December 28, 2026 (about 4:50 PM ET). The author says Apache-2.0 is the plan, but legal checks are still running, and promises two releases: downloadable finished animations, and the repo with an MCP server and skill. No code, license file, or download was available, so **no security or license audit was possible**. Do not adopt, download, or vendor it until it is published and passes the Protocol 20 gate. Also check rights in the study-derived values and any bundled mocap.
- **What to borrow now (idea only):** the presentation pattern of phase-by-phase muscle labels, a per-motion evidence label (verified / partly backed / calculated), and a visible sources list. That pattern suits a Tier A heatmap and keeps claims honest.

### 5.4 Wellness & personal-development loops vs. clinical / physical-therapy guardrails
- **Fine for indie games (wellness / active play / personal development):** "estimated muscle groups engaged", form tips framed as game coaching, balanced left/right drills, warm-up and cool-down pacing, streaks, intensity estimates, and personal progress over time.
- **Not allowed without licensed clinical validation and regulatory review:** diagnosing injuries or conditions, prescribing rehabilitation or physical-therapy programs, claiming treatment or recovery outcomes, or making FDA / medical-device claims. Keep player motion data on the device unless the player clearly agrees to share it, and never sell it.
- **Wording rule:** always say "estimated". Link general exercise-safety advice (stop if you feel pain, ask a professional about injuries) rather than giving medical instructions.

## 6. Failure Modes & Trade-Offs
- **Frame drops and nausea:** exceeding the 11.1 ms budget at 90 Hz, stereo overdraw, or smooth artificial turning without comfort options.
- **Unsafe active play:** targets behind the player or overhead swings without a playspace prompt.
- **Overclaiming biomechanics:** presenting heuristic estimates as measured muscle activity, or drifting into therapy claims.
- **Unreleased or unlicensed references:** adopting a demo whose repo and license are not published yet.
- **Stack mismatch:** choosing a heavy native engine for a share-by-link demo, or WebXR for a fidelity-first PCVR title.

## 6.5 Phase 3 Audited VR / XR Extension Stack (Spatial Audio, Hand Tracking, MR & Testing)
- **Full End-to-End Playbook & Community Index:** See [engines/vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md) and [engines/vr/X_COMMUNITY_INDEX_PHASE3.md](../../engines/vr/X_COMMUNITY_INDEX_PHASE3.md) for platform publishing pipelines (WebXR, Meta Quest / Horizon Store, SteamVR / PCVR, Roblox VR, visionOS, PSVR2), 6DoF throwing velocity averaging, diegetic palm/wrist UI, and automated VR gates.
- **Godot OpenXR Vendor Extensions:** `GodotVR/godot_openxr_vendors` (**MIT**, audited Clean) unlocks Meta Quest passthrough (`XR_FB_passthrough`), hand tracking, scene mesh, and fixed foveated rendering.
- **React WebXR & Automated VR CI:** `pmndrs/xr` (`@react-three/xr`, **MIT**, 0 findings) for declarative WebXR hand tracking & passthrough, paired with `meta-quest/immersive-web-emulation-runtime` (**MIT**, IWER) for headless Playwright WebXR verification without a physical headset, and `immersive-web/webxr-samples` (**MIT**) for W3C reference patterns.
- **3D Spatial Audio (HRTF):** `ValveSoftware/steam-audio` (**Apache-2.0**, 0 findings) for native HRTF, geometry occlusion, and reverb; native Web Audio `PannerNode` (`panningModel = 'HRTF'`) as zero-dependency WebXR default (`resonance-audio/resonance-audio-web-sdk`, **Apache-2.0**, archived 2018, as room-acoustics fallback only).
- **Multiplayer VR Avatars:** Sync head + 2 hands at 15–20 Hz with local 2-bone IK + personal-space fade bubble (<0.4 m). Verified VRM loaders: `pixiv/three-vrm` (**MIT**) for WebXR and `V-Sekai/godot-vrm` (**MIT code**; never bundle the non-MIT `AliciaSolid` sample model).

## 6.6 Challenge Playbook & Micro-Insights

Apply these silently under Core Principle #0. Surface a detail only when the creator hits the symptom or asks. Each entry is a `challenge` node in `ontology.json`.

### VR GPU fill-bound: foveated rendering that actually saves time (`ch_vr_foveated_rendering`)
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

### VR half-rate rendering: Application SpaceWarp / frame synthesis (`ch_vr_frame_synthesis`)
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

### VR overdraw, blurry text and redundant static rendering (`ch_vr_composition_layers_overdraw`)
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

### VR smooth locomotion discomfort: reducing optic flow (`ch_vr_optic_flow_comfort`)
- **Symptom:** Players feel uneasy during stick movement or vehicle travel.
- **Fix:** Slow movement toward human walking and running speeds, add a dynamic vignette during acceleration, and use a cockpit, cabin or helmet as a fixed occluding frame. Keep the camera stable and let the vehicle body shake around it.
- **Concrete settings & micro-insights:**
  - Reference speeds: about 1.4 m/s walking and roughly twice that running.
  - A geometry-aware vignette occludes only the high-optic-flow side (a nearby textured wall) and leaves open space visible, as in Eagle Flight.
  - DiRT Rally's VR cockpit shakes the car geometry around a stabilized camera instead of shaking the camera.
- **Trade-off:** Less vection vs. a narrower view that can feel claustrophobic or mechanical.
- **Options:** `res_godot_xr_tools`, `res_unity_xr_interaction_toolkit`
- **Sources:** [1](https://developers.meta.com/horizon/resources/locomotion-design-reduce-optic-flow/)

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

### Jittery hand tracking, pointer or motion input (`ch_motion_jitter_filter`)
- **Symptom:** Tracked hands, rays or motion input shake at rest, and heavy smoothing makes them lag.
- **Fix:** Use a 1 euro filter: an adaptive low-pass whose cutoff rises with speed, cutoff = min_cutoff + beta * |filtered speed|.
- **Concrete settings & micro-insights:**
  - Tune in two steps: start beta = 0 and min_cutoff = 1 Hz; lower min_cutoff until rest jitter is gone, then raise beta until fast motion stops lagging.
  - beta depends on units; probe by factors of 10 starting near 0.001 or 0.0001.
  - Guard against a zero time delta between samples (the reference divides by it). Filter quaternion components consistently; the Unity port handles non-continuous quaternions.
- **Trade-off:** Stability at rest vs. residual lag at low speed.
- **Options:** `res_one_euro_filter`, `res_one_euro_filter_unity`
- **Sources:** [1](https://cristal.univ-lille.fr/~casiez/1euro/) [2](https://github.com/jaantollander/OneEuroFilter) [3](https://github.com/DarioMazzanti/OneEuroFilterUnity)

### Audited Resources

| Resource | Repo & Commit Audited | License | Protocol 20 Verdict | Best Fit & Trade-Offs |
| --- | --- | --- | --- | --- |
| **playwright-webxr** | [`tomingtoming/playwright-webxr`](https://github.com/tomingtoming/playwright-webxr) (`5a04cb4`, 2026-11-07) | **MIT** | Clean (local test fetches and process spawns only) | Repeatable WebXR interaction regression tests; does not measure headset GPU timing or comfort. |

## 7. PRN Triggers & Detailed Playbooks
- **Triggers:** A (a creator asks for VR/XR or an active sports game), B (before freezing a VR build, check comfort and frame time), D (a new VR or biomechanics resource appears, such as the Booca release), E (before reporting a VR game ready).
- **Detailed References:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md) · [vr/X_COMMUNITY_INDEX_PHASE3.md](../../engines/vr/X_COMMUNITY_INDEX_PHASE3.md) · [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md) · [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md) · [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md) · [unreal/PLAYBOOK.md](../../engines/unreal/PLAYBOOK.md) · [D11](D11-ui-ux-input-and-accessibility.md) · [D13](D13-performance-and-platform-optimization.md) · [D15](D15-safety-compliance-licensing-and-privacy.md) · [CROSS_ENGINE §6.21](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#621-layered-realistic-snow-breakdown-symptom-to-layer-diagnosis-and-snow-and-water-alternates-compared-vetted-december-28-2026) (SnowVR)
- **Challenge Nodes:** `ch_vr_foveated_rendering`, `ch_vr_frame_synthesis`, `ch_vr_composition_layers_overdraw`, `ch_vr_optic_flow_comfort`, `ch_vr_headless_testing`, `ch_motion_jitter_filter` (look up with `scripts/qr.py --id` or `--neighbors`).
