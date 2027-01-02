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
- **Multiplayer VR Avatars:** Sync head + 2 hands at 15–20 Hz with local 2-bone IK + personal-space fade bubble (<0.4 m). Verified VRM loaders: `pixiv/three-vrm` (**MIT**) for WebXR and `V-Sekai/godot-vrm` (**MIT code**; separate non-MIT DWANGO terms on the `AliciaSolid` sample model — check those terms and offer with informed choice).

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

### Wave 3 challenge nodes (20)

Merged from the Wave 3 parallel research streams (December 28, 2026). Each entry mirrors one shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### OpenXR app quits or loses its session when the runtime pauses it (`ch_openxr_session_stop_resume`)
- **Symptom:** After the player removes the headset, opens the Quest system menu or switches apps, the game exits, never comes back, or crashes when it tries to restart.
- **Fix:** Drive the lifecycle only from XrEventDataSessionStateChanged. On READY call xrBeginSession and start the frame loop. On STOPPING stop the frame loop and call xrEndSession; the session goes to IDLE and may return to READY, so treat STOPPING as a pause, not an exit. Release session resources and call xrDestroySession only on EXITING. On LOSS_PENDING destroy the session and poll xrGetSystem for a new system. Keep polling events even when frames are not being rendered.
- **Concrete settings & micro-insights:**
  - Spec lifecycle: after xrEndSession the runtime moves the session to IDLE; if the session is only paused in the background it stays IDLE and later returns to READY, and only a concluded session goes from IDLE to EXITING.
  - xrBeginSession is valid only in READY (otherwise XR_ERROR_SESSION_NOT_READY); xrEndSession is valid only in STOPPING (otherwise XR_ERROR_SESSION_NOT_STOPPING).
  - VISIBLE means frames are shown but the app has no XR input focus: keep rendering and submitting at full rate, and change the visuals to show that input is suspended. FOCUSED is when action input arrives.
  - Chromium's OpenXR wrapper used to end the WebXR session as soon as the OpenXR session reached STOPPING, although the runtime can resume it. Change 8685345 ('[WebXR] Keep the session when the OpenXR runtime stops it', merged 2026-11-03) now only ends the OpenXR session on STOPPING and ends the WebXR session on EXITING; if a frame is pending it defers xrEndSession (stop_pending_) until that frame ends.
  - Chromium maps OpenXR SYNCHRONIZED to WebXR visibility hidden, VISIBLE to visible-blurred and FOCUSED to visible, so a WebXR page sees 'visible-blurred' while the system UI has focus.
  - While WebXR visibility is hidden, Chromium polls OpenXR events on a timer every 1 s, because polling normally happens at the start of a frame.
  - Quest Horizon OS v77 bug report (June 2025, one reporter, no replies): about 80% of pause/resume cycles dropped the session-state event, leaving the app VISIBLE but not FOCUSED with all input ignored; the reporter notes an app cannot query session state, xrPollEvent is the only path. Treat a long VISIBLE-without-FOCUSED stretch after resume as suspicious and offer a recenter/resume prompt.
  - hello_xr ignores XR_TYPE_EVENT_DATA_REFERENCE_SPACE_CHANGE_PENDING, so copying it as a template silently drops recenter handling.
- **Trade-off:** Keeping the session alive across STOPPING preserves game state and avoids reload hitches, but needs explicit pause/resume handling of audio, timers and input; tearing down on STOPPING is simpler but loses the session whenever the runtime pauses it.
- **Sources:** [1](https://raw.githubusercontent.com/KhronosGroup/OpenXR-Docs/main/specification/sources/chapters/session.adoc) [2](https://github.com/KhronosGroup/OpenXR-Docs/issues/21) [3](https://chromium.googlesource.com/chromium/src/+/main/device/vr/openxr/openxr_api_wrapper.cc?format=TEXT) [4](https://chromium-review.googlesource.com/changes/?q=WebXR+STOPPING&n=10) [5](https://communityforums.atmeta.com/quest-development-128/bug-openxr-session-state-flow-pausing-resuming-broken-on-v77-170184) [6](https://raw.githubusercontent.com/KhronosGroup/OpenXR-SDK-Source/master/src/tests/hello_xr/openxr_program.cpp)
- **Linked challenges:** `pairs_with` `ch_vr_openxr_frame_loop`: The frame loop must stop on STOPPING and restart on READY.; `pairs_with` `ch_webxr_visibility_pause`: WebXR exposes the same pause as visibility changes.; `pairs_with` `ch_godot_pause_timer_default`: Hypothesis: timers that keep running while paused can desync VR round timers across headset removal; untested.
- **Evidence prior:** primary code or spec, validity 0.95, novelty 0.72.

### Holding the Meta button does not recenter, or recenter teleports the player (`ch_openxr_recenter_reference_space`)
- **Symptom:** A Godot/OpenXR game fails a Meta usability test because holding the home button does not reset the view, or handling recenter moves the player to the XR origin.
- **Fix:** Choose the reference space deliberately: STAGE for room-scale VR (you must handle recenter), LOCAL for seated games (runtime recenters the camera to the origin), LOCAL_FLOOR for AR-style or standing games that respect player height. In STAGE connect OpenXRInterface.pose_recentered; to rotate without teleporting, store the player's position, call XRServer.center_on_hmd, move XROrigin3D back to the stored position and reset its orientation.
- **Concrete settings & micro-insights:**
  - Meta VRC.Quest.Functional.9: in experiences using a Local tracking space, the user must be able to reset their forward orientation; the Godot forum report says the check is to rotate 180 degrees, hold the home button and see the world recenter.
  - Godot issue #99157 (fixed in 4.4 via #99159): recenter handling was broken because the contents of XR_TYPE_EVENT_DATA_REFERENCE_SPACE_CHANGE_PENDING changed with LOCAL_FLOOR and the new STAGE interpretation.
  - Runtimes differ: Quest sends a single reference-space-change event, SteamVR sends multiple.
  - The event is a 'pending' notice that arrives before the new tracking data is read; the fix ignores the event's poseValid flag, sets a pose_is_recentered flag, and emits pose_recentered only after new tracking data is obtained.
  - LOCAL startup differs by runtime: some auto-recenter, some remember the last centered position.
  - XRServer.center_on_hmd puts the player on top of XROrigin3D, which is an unwanted teleport for games where the player has walked away from the origin.
- **Trade-off:** STAGE keeps a stable room-scale volume but puts recenter responsibility on the app; LOCAL/LOCAL_FLOOR recenter automatically but their startup orientation is runtime-dependent.
- **Sources:** [1](https://forum.godotengine.org/t/app-lab-denied-view-not-resetting-while-holding-the-meta-home-button/66692.json) [2](https://github.com/godotengine/godot/issues/99157)
- **Linked challenges:** `pairs_with` `ch_xr_vehicle_reference_space`: Both depend on choosing the right OpenXR reference space.; `solves` `res_godot_xr_tools` (incoming): Godot XR stack exposes pose_recentered and reference space settings.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.86, novelty 0.7.

### Quest 2/3 app only offers 60/72 Hz refresh rates (`ch_quest_compat_mode_refresh_rate`)
- **Symptom:** xrEnumerateDisplayRefreshRatesFB returns only 60 and 72 Hz on Quest 2/3 even though the device supports 90/120 Hz.
- **Fix:** Set minSdkVersion and targetSdkVersion to 32 in build.gradle and AndroidManifest.xml, and add inside <application>: com.oculus.intent.category.VR = vr_only and com.oculus.supportedDevices = quest2|questpro|quest3 (adjust if Quest 1 must still be supported).
- **Concrete settings & micro-insights:**
  - Root cause reported by the developer: the app ran in compatibility mode by default and was treated as a Quest 1 app.
  - Another developer saw a Quest 3 report only 72 Hz with the same symptom.
  - Manifest details are documented in Meta's native Android manifest guide.
  - Quest Browser WebXR runs at 72 fps by default; session.supportedFrameRates lists available rates and session.updateTargetFrameRate(rate) requests one.
- **Trade-off:** Raising minSdk and listing devices unlocks higher refresh rates and newer features but drops Quest 1 support.
- **Sources:** [1](https://communityforums.atmeta.com/discussions/dev-quest/openxrs-xr-fb-display-refresh-rate-extension-only-returns-60hz-and-72hz-for-ques/1237082) [2](https://graspable.dev/blog/webxr-performance-budget-quest-3)
- **Linked challenges:** `constrains` `ch_vr_frame_synthesis`: Available refresh rates bound half-rate synthesis choices.; `pairs_with` `fm_vr_comfort_frame_drop`: Wrong device mode silently caps the frame rate.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.78.

### WebXR game keeps running, or freezes timers, when the headset is removed (`ch_webxr_visibility_pause`)
- **Symptom:** Music, enemies or round timers keep advancing while the player is in the system menu, or the game jumps ahead when the player returns.
- **Fix:** Listen to the session's visibilitychange event. On visible-blurred or hidden, pause gameplay, audio and timers; on visible, resume and reset the previous-frame timestamp so delta time does not spike. Always release resources in the session end event, which fires whether the page, the user or an error ended the session.
- **Concrete settings & micro-insights:**
  - MDN: in hidden, the session's requestAnimationFrame callbacks are not executed until visibility changes; in visible-blurred the user agent may run them at a throttled rate.
  - visible-blurred means the scene may still be visible but is not the user's primary focus, for example when system UI is open.
  - On visionOS, leaving with the Digital Crown goes visibilityState visible-blurred and then fires end (WebKit bug 327687 log).
  - Do not rely on window.requestAnimationFrame or wall-clock timers for gameplay while in an XR session; drive simulation from the XR frame callback.
- **Trade-off:** Pausing on blur avoids unfair progress and audio surprises but adds state handling for menus that overlay the session.
- **Sources:** [1](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/visibilityState) [2](https://developer.mozilla.org/en-US/docs/Web/API/WebXR_Device_API/Startup_and_shutdown) [3](https://bugs.webkit.org/show_bug.cgi?id=327687)
- **Linked challenges:** `pairs_with` `ch_openxr_session_stop_resume`: Browser visibility reflects native session focus and stop states.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.5.

### WebXR hands never appear, or the session request fails on devices without hands (`ch_webxr_hand_tracking_feature_request`)
- **Symptom:** A WebXR page shows controllers only, shows nothing when the player puts controllers down, or fails to start on a device without hand tracking.
- **Fix:** Request optionalFeatures: ['hand-tracking'] (not requiredFeatures). Listen for inputsourceschange to learn when hands or controllers are added or removed, and identify sources by handedness and the presence of .hand rather than by index.
- **Concrete settings & micro-insights:**
  - three.js VRButton adds local-floor, bounded-floor and layers, but not hand-tracking.
  - A required feature the device lacks makes the whole session request fail; optional features are granted if available.
  - Each tracked hand is an XRInputSource with a .hand of 25 joints (wrist, 4 thumb joints, 5 per finger), each with position, orientation and radius.
  - frame.fillPoses and fillJointRadii read many joints in one call, cheaper than per-joint getJointPose when running gesture detection every frame.
  - Quest switches between hands and controllers automatically when controllers are put down or picked up; both can be present in one session.
  - The default skinned hand mesh loads from the WebXR input profiles CDN; call XRHandModelFactory.setPath to self-host for store or offline builds.
  - requestSession must be called from a user gesture, in a secure and focused document with the xr-spatial-tracking permission policy; navigator.xr does not exist on insecure origins.
- **Trade-off:** Optional hand tracking keeps the session working everywhere but requires code paths for controllers, hands and mid-session swaps.
- **Sources:** [1](https://threejsresources.com/webxr/hand-tracking) [2](https://developer.mozilla.org/en-US/docs/Web/API/WebXR_Device_API/Startup_and_shutdown)
- **Linked challenges:** `pairs_with` `ch_motion_jitter_filter`: Joint poses still need smoothing.; `solves` `res_pmndrs_xr` (incoming): @react-three/xr requests hand tracking by default.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.45.

### WebXR scene built for controllers does nothing on Apple Vision Pro (`ch_visionos_transient_pointer_input`)
- **Symptom:** A Quest WebXR game loads on Vision Pro but cannot be interacted with, shows no pointer, or breaks because inputSources[0] is undefined.
- **Fix:** Support targetRayMode 'transient-pointer'. Handle inputsourceschange add followed by selectstart when the pinch begins; use targetRaySpace (gaze direction at pinch start, then moved by the hand) to pick the target and gripSpace (current pinch position) to position or manipulate objects near the hand. Handle an empty input list, and make every control reachable by look and pinch.
- **Concrete settings & micro-insights:**
  - Event order for transient input: optional pointerdown, inputsourceschange add, selectstart, optional pointermove, select, optional click, selectend, inputsourceschange remove, optional pointerup.
  - The transient pointer exists only for the duration of the pinch, which limits how much motion data the page sees (privacy).
  - If hand-tracking is requested and granted, the first two input sources are tracked-pointers with joints, supplied for pose only and firing no events; transient-pointer inputs appear further down the list.
  - Hand tracking needs a second permission that some people decline, so keep it in optionalFeatures and make the scene work without it.
  - Safari on Vision Pro supports immersive-vr (on by default since visionOS 2) but not immersive-ar, so passthrough WebXR scenes need another plan; WebGPU in-session works since Safari 26.2 (secondary source, not device-tested by its author).
  - There is no hover from the eyes because the page is not told where the user looks; buttons must look clickable without hover.
  - Native visionOS: without a manually configured SpatialTrackingSession, AnchorEntity hand anchors are privacy-preserving and the app cannot read their transforms, so it cannot fire collisions or physics from them.
  - Native hand AnchorEntity trackingMode .continuous is very accurate but can lag slightly; .predicted feels faster but can overshoot on very fast motion.
- **Trade-off:** Designing for transient pointers makes one build work on Vision Pro and controllers, but removes hover previews and continuous ray interactions.
- **Sources:** [1](https://webkit.org/blog/15162/introducing-natural-input-for-webxr-in-apple-vision-pro/) [2](https://immersive-web.github.io/webxr/input-explainer.html) [3](https://threejsresources.com/blog/webxr-vision-pro) [4](https://stepinto.vision/example-code/how-to-create-hand-anchors-with-anchor-entity/)
- **Linked challenges:** `pairs_with` `ch_webxr_hand_tracking_feature_request`: Hand tracking is optional and separate from transient pointers.; `constrains` `ch_vr_headless_testing`: Headset-free tests must also cover an empty input list and transient pointers.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.7.

### visionOS Safari requestSession stalls after a hand-tracked session (`fm_visionos_hand_tracking_session_stall`)
- **Failure mode:** On Apple Vision Pro (visionOS 27, Safari 27.0), after a WebXR session in which hand tracking was granted, the next navigator.xr.requestSession() can stay pending: the head-tracking prompt is accepted but the hand-tracking prompt never appears (still pending after more than two minutes in one trace). Switching tabs away and back settles it about 100 ms after the page is visible again, but the session then starts without hand tracking (only transient-pointer input). The stall is not per page: reloads and new tabs stall too. Declining hand tracking in the first session avoids it. Ending with the Digital Crown reproduced it on every following request (sessions alternated working and stalling); ending with session.end() was less regular. Reloading while the request is pending crashed Safari ('WebXR experience failed to respond'). Mitigation until fixed: race session start against a timeout, show a retry message, keep gameplay working with look-and-pinch only, and test entering VR twice in a row. Source: [https://bugs.webkit.org/show_bug.cgi?id=327687](https://bugs.webkit.org/show_bug.cgi?id=327687) (reported 2026-10-15).
- **Linked challenges:** `fails_via` `ch_visionos_transient_pointer_input` (incoming): Re-entering VR with hands can hang on visionOS Safari 27.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.8.

### Hand-tracking pinch or grab flickers, drops, or fires by accident (`ch_hand_pinch_grab_hysteresis`)
- **Symptom:** A hand-tracked grab releases mid-motion, flickers between grabbed and released, or triggers when the hand merely passes near an object.
- **Fix:** Detect pinch with hysteresis: start only when the thumb-index distance falls below the start threshold, release only above a larger stop threshold. Smooth the measured distance. Give hover separate enter and exit distances. On tracking loss, keep a held object where it is instead of dropping it, unless using a detector that always releases on loss.
- **Concrete settings & micro-insights:**
  - Meta grab specs pinch: start distance 0.016 m; pinch always releases above 0.03 m (stop max distance); stop offset 0.02 m releases at 2 cm above the minimum detected distance.
  - Meta pinch hover: enter distance 0.05 m, exit distance 0.08 m, so hover does not flicker at the boundary.
  - Meta palm grab: start at 0.9 grab strength, release below 0.85; the tight 5% gap is intentional for responsive release. Palm hover enter 0.08 m, exit 0.1 m.
  - Palm grab is excluded from Meta's default hit-test set; apps that rely on palm grab must add it explicitly.
  - Meta ISDK pinch accepts any fingertip touching the thumb tip or the thumb touching the side of the index finger, and sliding the fingertip along the thumb does not release; the ML-based pinch does not support thumb-base lateral pinches, can release accidentally, and always releases when hand tracking is lost.
  - Meta pinch detection uses a 0.05 m sphere between the strongest pinching fingers, never too far from the thumb.
  - Wolvic's OpenXR gesture manager (browser code, commit 6121cbc) uses a 0.019 m pinch threshold, a 0.055 m pinch-start distance for a 0-1 pinch factor, and exponential smoothing of the thumb-index distance with factor 0.5; it can alternatively use XR_FB_hand_tracking_aim INDEX_PINCHING bit and pinchStrengthIndex.
  - Three.js dispatches pinchstart/pinchend on the hand group from the index-tip to thumb-tip distance; a sample hand grab picks the closest grabbable within 0.06 m of the pinch point (midpoint of the tips).
  - Hybrid hover uses enter 0.01 m and exit 0.08 m; pinch and palm grabs can switch into each other without dropping the object.
- **Trade-off:** Wider hysteresis and hover gaps prevent flicker but make release feel slightly delayed; tight gaps feel responsive but flicker with noisy tracking.
- **Sources:** [1](https://developers.meta.com/horizon/design/grab_specs/) [2](https://raw.githubusercontent.com/bittin/wolvic/6121cbc4f8c1ce702818bcba0b9f2c8b98cd06af/app/src/openxr/cpp/OpenXRGestureManager.cpp) [3](https://threejsresources.com/webxr/hand-tracking)
- **Linked challenges:** `pairs_with` `ch_motion_jitter_filter`: Smoothing joint noise complements threshold hysteresis.; `pairs_with` `ch_vr_throw_release_velocity`: Release detection timing affects throw velocity.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.62.

### Hand-tracked UI buttons are missed or pressed by accident (`ch_hand_ui_target_sizing`)
- **Symptom:** Players miss hand-poke or hand-ray buttons, hit neighbouring buttons, complain of arm fatigue, or cannot tell whether a press registered.
- **Fix:** Make the hit target at least 48dp at panel scale (about 22 mm at the recommended touch distance) and at least about 2.5-3 degrees angular size; keep at least 12 mm between interactables. Put touch panels 42-46 cm from the user with frequent controls in the lower half; put ray/gaze panels about 0.8-3 m away; avoid the 0.5-0.8 m middle distance. Show hover, pressed and a short sound on every selection.
- **Concrete settings & micro-insights:**
  - 48dp is the hit target, not the visual button: keep the visible button smaller with roughly 4-6dp padding so the collider is forgiving.
  - Default poke button travel depth is 7 mm.
  - Direct touch suits UI within arm's reach with few buttons; ray or gaze suits distant or dense panels and is more comfortable because it needs less arm motion; hybrid switches from ray to touch when the hand comes close.
  - Do not combine gaze and ray casting as simultaneous targeting modes; they compete for intent.
  - For panels that move in depth, keep angular size constant rather than physical size.
  - Hands give no haptic feedback, so visual and audio feedback do the work vibration does on controllers.
  - Meta recommends supporting the in-game options gesture: palm-up index pinch with the non-dominant hand.
  - Indirect distance grab uses a cone: start length 0.05 m, max length 5 m, 10 degree targeting aperture with 100 ms dwell, 20 degree untargeting aperture; the ray visual is a 0.003 m radius cylinder bent as a quadratic bezier toward the target.
  - Avoid traditional scroll bars; let users scroll while targeting anywhere on the panel and show clipped content at the edge as the scroll affordance.
- **Trade-off:** Larger targets and spacing reduce errors but fit fewer controls per panel; ray UI is less tiring but less direct than touch.
- **Sources:** [1](https://developers.meta.com/vr/design/hands-ui-best-practices/) [2](https://developers.meta.com/horizon/design/grab_specs/)
- **Linked challenges:** `pairs_with` `ch_hand_pinch_grab_hysteresis`: Target sizing and pinch thresholds together decide selection reliability.; `pairs_with` `sub_d11_a11y`: Target size and spacing are accessibility concerns shared with flat UI.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.6.

### Controller-free menus need low-effort input without arm movement (`ch_hand_microgestures_menu_input`)
- **Symptom:** Hand-only players must raise their arm for every menu step, or microgesture input works in native builds but not in the browser, or presses are missed.
- **Fix:** Use microgestures for simple non-targeted actions such as scrolling, paging or confirming. Bind boolean actions to /user/hand/<left|right>/input/{swipe_left,swipe_right,swipe_forward,swipe_backward,tap_thumb}_meta/click on the XR_EXT_hand_interaction profile. Latch the pulse when it is read, and keep pinch/ray as the fallback.
- **Concrete settings & micro-insights:**
  - Gesture start pose: thumb raised above the index finger (not touching), other fingers slightly curled; a tap touches the middle segment of the index finger and lifts.
  - Detection happens at the end of the motion; motions should be one smooth movement at moderate to quick speed.
  - Left/right swipes are mirrored: left swipe goes toward the index fingertip on the right hand and away from it on the left hand.
  - The OpenXR click paths become true for a very short duration once the gesture completes, so read them every sync and latch.
  - Supported on Quest 2, Quest Pro, the Quest 3 family and Meta VR Glasses, Integration SDK v74+.
  - In the browser, microgestures are supported only in Quest Browser; Babylon.js exposes them as motion controller components (swipe-left etc.) and the left hand also exposes a menu gesture activated by a pinch.
  - Unity XR Hands 7.0 needs OpenXR Plugin 7.0.0-pre.1+, Hand Tracking Subsystem, Hand Interaction Profile and Hand Interaction Profile Microgestures; the Meta Hand Tracking Aim feature does not provide microgestures, and results change only on dynamic updates.
  - Reserved system gesture: the palm pinch (pinch while looking at the open palm) on the left hand acts as the menu button and exits a WebXR session; do not design an app gesture that looks like it.
- **Trade-off:** Microgestures cut arm fatigue and work with hands resting low, but are undiscoverable without a tutorial and unavailable on some runtimes.
- **Sources:** [1](https://developers.meta.com/vr/documentation/native/android/mobile-openxr-hand-tracking-microgestures/) [2](https://docs.unity3d.com/Packages/com.unity.xr.hands@7.0/manual/hand-data/xr-hand-microgestures.html) [3](https://doc.babylonjs.com/features/featuresDeepDive/webXR/WebXRSelectedFeatures/WebXRHandTracking) [4](https://reactylon.com/docs/extended-reality/microgestures) [5](https://threejsresources.com/webxr/hand-tracking)
- **Linked challenges:** `pairs_with` `ch_hand_ui_target_sizing`: Microgestures avoid precise targeting for simple actions.; `pairs_with` `ch_input_accessibility_options`: Low-effort input helps players who cannot hold arms up.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.68.

### Thrown objects drop straight down, fly too slowly, or veer off (`ch_vr_throw_release_velocity`)
- **Symptom:** Released objects fall to the floor, throws feel weak or inconsistent, or the object flies fast but in the wrong direction.
- **Fix:** Keep a ring buffer of the last few hand/object positions with timestamps (about 4-6 samples). At release, fit a line or quadratic curve with times centered on the release frame and use the velocity term. Add omega x r when the object is held away from the tracked point. Set linear and angular velocity directly on the rigidbody. Disable the hand collider for a few hundred milliseconds after release.
- **Concrete settings & micro-insights:**
  - Parenting a grabbed object to the hand, or relying on the physics engine to transfer momentum from a fixed joint, makes thrown objects drop straight down (Osso VR prototype, Unity/PhysX).
  - Compute kinematic hand velocity manually from transform deltas in FixedUpdate rather than reading it from the physics system.
  - Rescuties postmortem: averaging controller velocity gives reliable but too-slow throws; using the peak recent velocity gives enough speed but the wrong direction because the last direction is noisy; linear regression through the last few measurements gave a significantly more reliable result.
  - Measure throwing velocity from the point where the user feels the center of mass (the controller), and detect the throw at the precise moment the user intends, i.e. fractional release of a trigger.
  - Web VR throwing devlog: exponential smoothing with factor 0.8 made throws more consistent but adds lag because the throw happens very rapidly; the final approach kept the last 6 positions and frame times and fitted a quadratic trendline, centering times on release so theta[1] is the release velocity.
  - If the object is offset from the controller, add w x r (controller angular velocity crossed with the offset) to linear velocity; small angular-velocity errors are magnified by this term.
  - Trigger hysteresis for grab/release: grab when the trigger is increasing and crosses about 20%, release when it is decreasing and crosses about 80%.
  - Turn the palm collider off while holding and keep it off for a few hundred milliseconds after release so the thrown object does not hit the hand.
  - Gravity at about 80% of normal made toss-and-catch easier; respawn objects that fall to the floor, because floor-level tracking is poor and bending down is awkward.
- **Trade-off:** Regression over more samples is smoother but lags fast direction changes; fewer samples respond faster but keep noise. Aim assist can hide remaining error in arcade games.
- **Sources:** [1](https://blog.mattnewport.com/hand-tracked-controls-in-vr-throwing) [2](https://www.gamedeveloper.com/design/why-throwing-in-vr-sucks-and-how-to-make-it-better) [3](https://dev.to/wilcoschoneveld/challenges-of-a-web-vr-throwing-game-1c66)
- **Linked challenges:** `pairs_with` `ch_motion_jitter_filter`: Velocity estimation and smoothing trade noise against lag.; `pairs_with` `ch_vr_network_grab_authority`: Thrown objects must carry their release velocity to other players.; `pairs_with` `ch_interpolation_damping`: Hypothesis: frame-rate-dependent smoothing would change throw estimates across 72/90/120 Hz; regression on timestamps avoids it; untested.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.85, novelty 0.66.

### VR controller haptics feel muddy, identical, or missing on some controllers (`ch_vr_haptic_effect_design`)
- **Symptom:** Every interaction buzzes the same way, frequency changes do nothing, effects differ between Touch and Touch Plus controllers, or hand-tracked players get no confirmation.
- **Fix:** For UI and object events use short, distinct patterns (Meta system haptics Essential Pack). For designed effects use XR_EXT_haptic_parametric amplitude points, optional frequency points and transients; fall back to simple haptics. Query device capabilities instead of assuming frequency control. For hands, replace haptics with visual and audio confirmation.
- **Concrete settings & micro-insights:**
  - Simple haptics: XrHapticVibration::frequency is ignored on Quest controllers.
  - Frequency variation needs a voice coil motor (VCM): Touch Pro, Touch Plus and later. Older Touch controllers use a linear resonant actuator (LRA) driven by stepped amplitude changes, so frequency points are ignored.
  - Parametric haptics: values 0.0-1.0, times in nanoseconds from the start, first amplitude point at 0 ns; not supported before Quest 2 (check supportsParametricHaptics).
  - Streaming parametric frames: the first frame needs at least two amplitude points, later frames at least one; query minimumFirstFrameDuration and idealFrameSubmissionRate.
  - PCM haptics example uses a 2000 Hz sample rate; xrGetDeviceSampleRateFB returns the controller's rate, or 0 if PCM is unsupported, and changes when the connected controller changes.
  - Touch Pro has three haptic elements: one VCM plus two LRAs for thumb and trigger; the thumb/trigger LRAs take simple haptics only and vibrate at fixed frequency (paths /user/hand/left/output/haptic_thumb_fb).
  - System haptics Success: two distinct events over 175 ms with amplitude and frequency ramping up; Warning: two events over 150 ms ramping down; Error: four abrupt events.
  - Select is two distinct transients; Deselect plays the same two in reverse order; object hover is a short sharp transient rather than continuous; Release mirrors Grab at lower amplitude and frequency.
  - Hand input has no haptics, so hover, press depth and sound must confirm selection.
- **Trade-off:** Parametric/PCM effects are richer but need capability checks and fallbacks; simple amplitude pulses work everywhere but cannot vary frequency.
- **Sources:** [1](https://developers.meta.com/vr/documentation/native/android/mobile-openxr-haptic/) [2](https://developers.meta.com/horizon/design/haptics-system/) [3](https://developers.meta.com/vr/design/hands-ui-best-practices/)
- **Linked challenges:** `pairs_with` `ch_hit_impact`: Haptic transients reinforce impact feel.; `pairs_with` `ch_haptic_touch_feedback`: Same principle as touch haptics: short distinct confirmation.
- **Evidence prior:** primary code or spec, validity 0.95, novelty 0.64.

### Snap turn angle feels disorienting or players cannot choose it (`ch_vr_snap_turn_angle_options`)
- **Symptom:** Players get disoriented after snap turns, lose track of where they face, or complain that the only turning option is uncomfortable.
- **Fix:** Default to snap turning and expose 30, 45 and 90 degree options changeable without restarting. Consider 22.5-30 degrees where orientation matters. Debounce repeated snaps and optionally fade briefly during the snap. Leave physical head rotation untouched.
- **Concrete settings & micro-insights:**
  - Meta guidelines: users have strong preferences about how much they turn; recommend 30, 45 or 90 degree options that can be changed without restarting.
  - Farmani and Teather (2018) tried 45 degrees in pilot testing, found it disorienting, tested 30, and settled on 22.5 degrees; with 28 participants snapping cut SSQ cybersickness by about 40% versus the control, with no significant presence or error-rate difference.
  - Sargunam and Ragan (2018) chose 30 degrees because part of the scene stays in view before and after the turn, which made users feel less disoriented.
  - Jurassic World Aftermath on Quest 2 used 22.5 degree snaps with the screen briefly turning black between views (Kelly et al.).
  - Unity XR Interaction Toolkit Snap Turn Provider exposes Turn Amount, Debounce Time, Delay Time before the first turn, and a separate 180-degree snap option.
  - Road to VR comfort checklist (2024): snap turn 'comfortable for most', quick turn 'comfortable for some', smooth turn 'comfortable for least'.
  - Evidence that snap turning reduces cybersickness was described by Kelly et al. as 'limited and equivocal', so keep it a user option rather than a guarantee.
  - aframe-locomotion (MIT) provides snap-turn with a fade primitive, smooth-turn, smooth-locomotion, a vignette primitive and head-occlusion fade.
- **Trade-off:** Smaller angles preserve orientation but need more inputs to turn around; larger angles turn faster but disorient more.
- **Sources:** [1](https://vrarwiki.com/wiki/Snap_Turn) [2](https://raw.githubusercontent.com/mrxz/aframe-locomotion/master/README.md)
- **Linked challenges:** `pairs_with` `ch_vr_optic_flow_comfort`: Turning and translation comfort options are set together.; `pairs_with` `ch_input_accessibility_options`: Turn mode and angle are accessibility settings.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.5.

### Passthrough is hidden, flickers, or shows through transparent effects (`ch_passthrough_alpha_compositing`)
- **Symptom:** Enabling Quest passthrough shows the skybox instead of the room; smoke, shadows or glass let the real room shine through; particles visible in VR disappear over passthrough; scene changes flicker.
- **Fix:** Set the camera clear to solid color with alpha 0 and place the passthrough layer as an underlay. For transparent materials use separate blend factors for alpha (e.g. Blend SrcAlpha OneMinusSrcAlpha, One OneMinusSrcAlpha). Make sure shaders write alpha (remove ColorMask RGB). Mark the passthrough layer DontDestroyOnLoad and disable/enable it instead of recreating it.
- **Concrete settings & micro-insights:**
  - Passthrough renders behind the camera color buffer; a skybox or opaque clear covers it.
  - Using the same blend factors for color and alpha (Blend SrcAlpha OneMinusSrcAlpha) squares the source alpha and lowers framebuffer alpha, so passthrough shines through transparent objects or effects against an opaque background.
  - The XR compositor discards fragments with alpha 0; shaders that do not write alpha (ColorMask RGB) can appear over opaque VR objects but not over passthrough.
  - Passthrough flickering on scene switch happens because the layer is recreated with each scene load; persist it with DontDestroyOnLoad and toggle it.
  - Unity needs Passthrough capability enabled, the OpenXR backend and 64-bit builds; the manifest feature is com.oculus.feature.PASSTHROUGH.
  - In mixed reality many apps hide the virtual hand model and show only a fingertip cursor, since the user sees their real hands.
- **Trade-off:** Correct alpha handling needs shader audits across all transparent materials; skipping it produces subtle see-through artifacts that only show on device.
- **Sources:** [1](https://developers.meta.com/horizon/documentation/unity/unity-pt-troubleshooting) [2](https://bugnet.io/blog/fix-unity-meta-quest-passthrough-not-rendering-on-camera) [3](https://threejsresources.com/webxr/hand-tracking)
- **Linked challenges:** `pairs_with` `ch_vr_composition_layers_overdraw`: Both depend on compositor layer ordering and alpha.; `pairs_with` `ch_mr_scene_anchor_placement`: Visible passthrough is the base for room-anchored MR content.; `pairs_with` `ch_particle_alpha_overdraw`: Hypothesis: D10 transparent particle shaders that skip alpha writes may also vanish over passthrough; untested.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.66.

### Mixed-reality content drifts, sits in walls, or breaks in rooms without a scan (`ch_mr_scene_anchor_placement`)
- **Symptom:** Virtual objects move when the player recenters or changes rooms, players walk into walls to reach a fixed object, or the game fails for players who never ran room setup.
- **Fix:** Attach gameplay objects to semantic anchors (floor, desk, wall) or spatial anchors and re-derive positions from the current room scan on resume. Create spatial anchors within 3 m of the anchored object. Let players grab and reposition key stations. Add a fallback floor and wall planes from player height when scene data is missing.
- **Concrete settings & micro-insights:**
  - Meta: create a spatial anchor within 3 m of the object you want to anchor; farther away, attached content appears to drift more as the user moves away, even though the anchor itself stays put.
  - Persist anchors by enabling XR_SPACE_COMPONENT_TYPE_STORABLE_FB then xrSaveSpacesMETA; map each anchor UUID to its content. Erase removes from storage but not loaded instances; destroy removes the runtime instance but not storage.
  - Discovered anchors can be localized by enabling XR_SPACE_COMPONENT_TYPE_LOCATABLE_FB before xrLocateSpace.
  - Anchors can be shared for local colocation (SHARABLE component, xrShareSpacesMETA), which enables same-room multiplayer MR.
  - Spirit Sling (Quest 3 MR): a slingshot at a fixed world position made players in small rooms walk into walls; anchoring it to the starting position and letting players grab and reposition it removed the most-reported friction.
  - In MR a dotted projectile arc is a safety cue: players reach toward the arc; coloring the impact point when the arc hits a detected real surface tells them it will land on their table.
  - Fallback for unscanned rooms or outdoor play: floor and wall planes derived from player height.
  - Design interactions within about a 60 cm standing reach radius; anything needing footsteps needs explicit boundary design.
  - Scene mesh decimation at room setup cut mesh complexity by 82% with no visible difference, lowering GPU time from 9.8 ms to 7.1 ms; replacing dynamic shadows with contact-shadow decals saved a further 0.9 ms (single practitioner).
  - visionOS progressive and full immersion define a boundary about 1.5 m from the initial head position; near it the experience fades to passthrough, so avoid designs that need players to move beyond it.
- **Trade-off:** Semantic anchors and persistence need scene permission and room setup; fallback planes keep the game playable but less precise.
- **Sources:** [1](https://developers.meta.com/horizon/documentation/native/android/openxr-spatial-anchors-features-lifecycle/) [2](https://exoa.dev/blog/mixed-reality-meta-quest-3-game-design-lessons) [3](https://developer.apple.com/tutorials/data/design/human-interface-guidelines/immersive-experiences.json)
- **Linked challenges:** `pairs_with` `ch_openxr_recenter_reference_space`: Recenter changes world coordinates, so anchor to the room instead.; `pairs_with` `ch_passthrough_alpha_compositing`: Anchored content must composite correctly over passthrough.; `constrains` `ch_mobile_thermal_budget`: Hypothesis: scene mesh and depth occlusion add sustained GPU load that can trigger thermal throttling on standalone headsets; untested.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.62.

### Roblox VR avatar head is offset, cannot crouch, or gestures fail on the server (`ch_roblox_vr_avatar_tracking_limits`)
- **Symptom:** A Roblox VR player sees from their avatar's chest, cannot crouch physically, VR hands appear at the wrong distance, or avatar gestures stop working when server authority is enabled.
- **Fix:** Read VRService:GetUserCFrame and multiply the position by workspace.CurrentCamera.HeadScale before composing with the camera CFrame. Set VRService.AvatarGestures on the server; set it false for custom rigs or weapon systems that conflict with IK gestures, and under Workspace.AuthorityMode Server, where it is unsupported; send head and hand tracking to the server yourself in that case.
- **Concrete settings & micro-insights:**
  - Official sample: handOffset = rotation + position * workspace.CurrentCamera.HeadScale; part.CFrame = camera.CFrame * handOffset.
  - AvatarGestures must be set on the server and is not supported when Workspace.AuthorityMode is Server, because it relies on the VR player's client owning the head and hand parts.
  - DevForum reports: AvatarGestures does not support crouching; with non-blocky or scaled avatars the avatar head can sit above the real head, giving a view from the chest.
  - A workaround offered on the forum tweens Humanoid.CameraOffset about -1.75 studs on Y with a crouch animation, but it only moves the camera and does not move the body.
  - VRService.FadeOutViewOnCollision defaults to true and fades the view to black when the head hits an object, preventing seeing through walls.
  - VRService.AutomaticScaling = VRScaling.World adjusts Camera.HeadScale so small avatars perceive the world as larger.
  - ThirdPersonFollowCamEnabled is read-only and mirrors the user's comfort setting.
  - Roblox VR performance tips: enable instance streaming, avoid heavy raycasting, prefer RunService frame updates over task.wait(), minimize semi-transparent objects, and avoid platform-dependent keyboard actions by using InputAction bindings.
- **Trade-off:** Built-in AvatarGestures is maintained and compatible but limits vertical body motion; custom tracking gives full crouch and body control but must handle replication and comfort itself.
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/VRService.md) [2](https://devforum.roblox.com/t/vrserviceavatargestures-to-allow-for-vr-crouching/3266565.json) [3](https://create.roblox.com/docs/production/publishing/vr-guidelines)
- **Linked challenges:** `solves` `res_roblox_vr` (incoming): Roblox VRService provides tracking and comfort options.; `pairs_with` `ch_roblox_streaming_waitforchild`: Roblox VR guidelines recommend streaming for Quest performance.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.
- **Evidence status:** consider_but_test (low confidence) for the detail drawn only from the DevForum report; the provenance link is kept as a reference. Test: In Roblox VR, physically crouch with AvatarGestures on and check whether the avatar and camera follow the crouch, then repeat with a custom tracking setup.

### Networked VR grabs and physics objects jitter, fight over ownership, or lag in the hand (`ch_vr_network_grab_authority`)
- **Symptom:** Grabbed objects lag behind the hand for remote players, two players fight over one object, stacks jitter only in the remote view, or avatars jitter.
- **Fix:** Use a distributed simulation where the player interacting with an object takes authority, with a host/master as arbiter. Track per-object authority and ownership sequence numbers; ownership (grab) beats authority (push). Keep local grabs simulated locally. Send held objects as id plus relative pose inside avatar state. Quantize physics state on both sides and force rest after a stability window.
- **Concrete settings & micro-insights:**
  - Deterministic lockstep was rejected for VR physics: at 90 Hz with up to 250 ms latency to hide, it needs about 25 physics steps per rendered frame.
  - Avatar jitter came from sampling Touch poses at render rate in Update but applying them at FixedUpdate remotely; the fix stores the physics-vs-render time offset in each avatar state and uses a 100 ms jitter buffer for interpolation.
  - Held cubes get priority -1 so they are not sent as physics state; their id and relative pose ride in avatar state, and they detach remotely when regular physics updates resume.
  - Ownership sequence increments on each grab; authority sequence increments when a player takes authority and when an owned object comes to rest. A guest keeps authority until the host confirms, so the final resting state arrives even with packet loss.
  - Host-relay topology lets the host reject stale updates from a lagging guest.
  - Quantizing on both sides before each physics step makes remote extrapolation match the authority simulation.
  - Quantization made PhysX pop cubes out of penetration; disabling PhysX sleep and forcing rest if a cube has not moved or rotated significantly in the last 16 frames gave stable stacks.
  - Lowering send priority for resting cubes caused divergence; boosting priority for recent high-energy collisions and thrown cubes helped.
  - Result: four players fit within 1 Mbps. The model suits cooperative play only; it lacks dedicated-server security.
  - Photon Fusion shared authority: one owner per object; dynamic ownership claims are optimistic and a default cooldown of about 333 ms (1/3 s) prevents ownership bouncing.
- **Trade-off:** Distributed authority gives lag-free local interaction but is weaker against cheating; server authority is safer but adds grab latency unless grabs are predicted locally.
- **Sources:** [1](https://gafferongames.com/post/networked_physics_in_virtual_reality/) [2](https://doc.photonengine.com/fusion-core/v3/manual/ownership)
- **Linked challenges:** `pairs_with` `ch_snapshot_interpolation_buffer`: Remote avatar and object smoothing uses interpolation buffers.; `requires` `sub_d12_authority`: Ownership rules come from the multiplayer authority model.; `pairs_with` `ch_vr_throw_release_velocity`: Released objects need consistent throw velocity across peers.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.87, novelty 0.72.

### Godot XR Tools held object freezes the hand in place (`ch_vr_godot_xr_tools_pickable_freeze`)
- **Symptom:** In Godot XR Tools, picking up an object makes the hand stop following the controller while held; releasing works.
- **Fix:** Put XR Tools hand/function nodes under the controller node, not under the hand mesh. Inherit pickable.tscn rather than only attaching pickable.gd, and make sure imported meshes are not also imported as static physics bodies.
- **Concrete settings & micro-insights:**
  - XR Tools tries to place the hand mesh on the held object; if the functions live on the mesh node, that overrides the tracked position and creates a feedback loop.
  - Collision hands use a double-layer setup under the controller to stop hands passing through tables.
  - Assigning pickable.gd directly to a RigidBody requires copying physics layers from pickable.tscn manually.
  - An imported asset set to static physics adds a static collider on top of the rigidbody.
- **Trade-off:** Following the XR Tools scene hierarchy is less flexible than custom nodes but avoids hidden feedback loops.
- **Sources:** [1](https://forum.godotengine.org/t/pickable-object-is-freezing-while-holding-solved/91992.json)
- **Linked challenges:** `solves` `res_godot_xr_tools` (incoming): Correct XR Tools node hierarchy.; `pairs_with` `ch_vr_throw_release_velocity`: Held-object handling precedes throwing.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.64.

### VR fitness calorie or intensity readouts disagree with reality (`ch_vr_active_play_energy_estimates`)
- **Symptom:** A VR fitness game shows calorie or intensity numbers that differ a lot from other devices or from players' expectations.
- **Fix:** Treat calorie and intensity values as estimates and label them so. Prefer relative, session-to-session comparisons from headset and controller motion over absolute calorie claims. Do not infer muscle activation from calories.
- **Concrete settings & micro-insights:**
  - Short report, 8 participants, 30 min active VR session, compared with indirect calorimetry: waist-worn accelerometer underestimated energy expenditure by 157.3 +/- 55.9 kcal; heart-rate equations overestimated by 114.8 +/- 39.0 and 141.0 +/- 81.6 kcal; wrist-worn accelerometer was closest at +23.9 +/- 45.4 kcal.
  - Energy expenditure differs by VR game, difficulty and equipment.
  - Older female adults punching in VR for one minute: biceps EMG rose from 39.1% to 44.8% to 49.6% of maximal voluntary contraction across the first, middle and last 10 s windows, showing effort accumulates within short bouts; relevant to pacing warm-up and rest, not to measurement claims.
  - Headset and controller tracking cannot measure muscle activation directly; keep the chapter's 'estimated muscle groups engaged' wording.
- **Trade-off:** Showing calorie numbers motivates some players but invites overclaiming; relative effort scores are safer but less familiar.
- **Sources:** [1](https://www.mdpi.com/1660-4601/20/2/1548) [2](https://www.mdpi.com/2411-5142/9/3/143)
- **Linked challenges:** `constrains` `sub_d18_wellness_guardrails`: Estimates must not be presented as measurements or clinical output.; `pairs_with` `sub_d18_biomechanics`: Motion-based estimates feed the muscle heatmap.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.58.

### VR camera motion makes players sick even with comfort options on (`ch_vr_camera_rotation_comfort_axes`)
- **Symptom:** Players report nausea or disorientation during vehicle, flight or scripted camera sequences.
- **Fix:** Never apply forced roll; minimize pitch rotation. Let the player control movement where possible. Keep uncontrollable camera sequences short. Combine with snap turn, vignette and stable horizon defaults.
- **Concrete settings & micro-insights:**
  - CYRE study (154 participants, 52 scenes): camera movement including rotation, translation, speed and acceleration was the dominant factor in cybersickness severity.
  - Drastic roll rotation induced extreme cybersickness compared with other single-axis rotations and should be avoided.
  - Earlier work cited there found roll and pitch rotations cause relatively higher motion sickness than yaw.
  - Longer scenes and path lengths increased cybersickness; controllable scenes were less sickening than otherwise identical uncontrollable scenes.
  - Individual motion-sickness susceptibility was a major personal factor.
- **Trade-off:** Removing roll and scripted motion limits cinematic camera work; comfort options reduce but do not remove sickness for susceptible players.
- **Sources:** [1](https://www.mdpi.com/1424-8220/22/4/1314)
- **Linked challenges:** `pairs_with` `ch_vr_optic_flow_comfort`: Optic-flow reduction and rotation limits work together.; `pairs_with` `ch_xr_vehicle_reference_space`: Vehicle experiences combine camera motion and reference-space choices.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.85, novelty 0.55.

### Wave 3 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- OpenXR lifecycle: on STOPPING stop the frame loop and call xrEndSession; the session returns to IDLE and may become READY again, so treat STOPPING as a pause. Destroy the session only on EXITING. VISIBLE means render at full rate without input; FOCUSED delivers input.
- Chromium kept ending WebXR sessions on OpenXR STOPPING until change 8685345 (merged 2026-11-03); browsers now map SYNCHRONIZED/VISIBLE/FOCUSED to hidden/visible-blurred/visible.
- WebXR: pause gameplay on visibilitychange; hidden stops XR animation callbacks and visible-blurred may throttle them.
- Recenter: STAGE requires the app to handle pose_recentered (Quest usability check: rotate 180 degrees and hold the Meta button); LOCAL suits seated play; apply recenter after new tracking data because the pending event arrives early; Quest sends one event, SteamVR several.
- Quest native: missing supportedDevices/SDK 32 manifest entries can leave the app in Quest 1 compatibility mode, limiting refresh rates to 60/72 Hz.
- WebXR hands: request hand-tracking as optionalFeatures; three.js VRButton does not add it; watch inputsourceschange for hand/controller swaps.
- visionOS WebXR: default input is transient-pointer look-and-pinch; inputSources is empty until a pinch; hand joints need a second permission and fire no events; Safari supports immersive-vr but not immersive-ar. Safari 27 stall bug after hand-tracked sessions.
- Pinch hysteresis (Meta grab specs): start 1.6 cm, release above 3 cm or 2 cm above the minimum; pinch hover enter 5 cm / exit 8 cm; palm grab start 0.9 / release 0.85 strength.
- Hand UI: hit target >= 48dp (~22 mm) and ~2.5-3 degrees angular size, >= 12 mm spacing, touch panels 42-46 cm away, ray panels ~0.8-3 m, avoid 0.5-0.8 m middle distance, 7 mm poke travel.
- Microgestures: thumb tap plus four thumb swipes, detected at end of motion, exposed as very short boolean pulses; Quest Browser only on the web.
- Throwing: regression over the last ~6 poses beats averaging (too slow) and peak velocity (wrong direction); add omega x r for offsets; trigger grab ~20% rising / release ~80% falling; keep hand collider off for a few hundred ms after release.
- Haptics: simple OpenXR frequency is ignored; frequency control needs VCM controllers (Touch Pro, Touch Plus+); system haptics Success 175 ms rising, Warning 150 ms falling, Error four pulses.
- Snap turn: offer 30/45/90 degrees; studies found 45 degrees disorienting and used 22.5-30 degrees.
- Passthrough: clear to alpha 0; separate alpha blend factors (Blend SrcAlpha OneMinusSrcAlpha, One OneMinusSrcAlpha); shaders must write alpha; persist the passthrough layer across scenes.
- MR anchors: create spatial anchors within 3 m of content; anchor to semantic room elements; allow repositioning; provide fallback planes when no room scan exists; visionOS immersive boundary ~1.5 m.
- Roblox VR: multiply UserCFrame positions by Camera.HeadScale; AvatarGestures is server-set, lacks crouch, and is unsupported under server authority.
- VR multiplayer physics: distributed authority with ownership/authority sequences, held objects sent in avatar state, 100 ms avatar jitter buffer, quantize on both sides, force rest after 16 stable frames.
- Active play: calorie estimates vary by method (waist accelerometer -157 kcal, heart-rate equations +115 to +141 kcal, wrist accelerometer +24 kcal vs indirect calorimetry in n=8); label as estimates.

### Wave 5 challenge nodes (31)

Merged from the Wave 5 parallel research streams (December 28, 2026). Each entry mirrors one shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### VR sword or tool swings do nothing, or light touches count as hits (`ch_vr_swing_speed_threshold`)
- **Symptom:** A VR melee weapon deals damage when it merely touches an enemy, or real swings fail to register because the speed gate is wrong.
- **Fix:** Gate hits on the speed of the weapon tip, measured in room coordinates and averaged over a short window, and scale damage with speed above the gate. Tune the gate from logged swing speeds rather than guessing.
- **Concrete settings & micro-insights:**
  - Vivecraft SwingTracker (LGPL-3.0, reference only) sets SPEED_THRESH = 2.5 m/s and comments that at a 0.3 m tip offset on Index controllers 2.5 m/s is an intended smack, while 7 m/s is about as high as an arm can go (tuning tuple: 2.5 m/s, tip offset 0.3 m, Vivecraft/Minecraft VR).
  - Vivecraft averages tip speed over 0.33 s and computes it in room coordinates, so player locomotion does not add to swing speed.
  - Vivecraft multiplies the threshold by 1.5 in creative mode, and a swing cannot act while the weapon was solid on the previous tick (lastWeaponSolid), which stops resting contact from counting.
  - Vivecraft damage adds min(speed - threshold, 4.0) so faster swings help but cap out.
  - VRMod melee (Garry's Mod VR) defaults vrmod_melee_velthreshold to 1.5, multiplied by 50 before comparing with hand velocity in Source units, uses a 0.45 s melee delay, and scales damage by min(5.0, 1.0 + relativeSpeed * 0.05).
  - Store swing tuning as (value, unit, averaging window, engine) tuples: (2.5, m/s, 0.33 s, Vivecraft) and (0.45, s, cooldown, VRMod).
- **Trade-off:** A higher gate stops accidental hits but frustrates children and seated players; expose it as a difficulty or accessibility setting.
- **Sources:** [1](https://raw.githubusercontent.com/Vivecraft/VivecraftMod/Multiloader-26.1/common/src/main/java/org/vivecraft/client_vr/gameplay/trackers/SwingTracker.java) [2](https://raw.githubusercontent.com/Abyss-c0re/vrmod-x64/main/lua/vrmod/combat/sh_combat.lua)
- **Linked challenges:** `pairs_with` `ch_vr_swing_ramp_deadband`: Speed gates must not trap the ramp-up of a swing.; `pairs_with` `ch_vr_throw_release_velocity`: Both estimate controller velocity from recent samples.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.7.

### Flat slaps with the side of a VR blade count the same as clean edge cuts (`ch_vr_swing_blade_alignment`)
- **Symptom:** Players hit with the flat of the sword or wave it in circles, and the game scores those the same as a clean edge-aligned slash.
- **Fix:** Sample the weapon base and tip over a short history, measure how planar the motion is and how well the swing plane aligns with the blade edge, and multiply speed by that quality.
- **Concrete settings & micro-insights:**
  - Ilysia developer reply (Unity Discussions, May 2020, archived copy): sample the base and tip of the weapon every 0.05 s and keep the last 5 samples, a 0.25 s window (tuning tuple: 0.05 s sample interval, 5 samples, Unity).
  - The same reply computes how planar those samples are and, for an edged weapon, how aligned the swing is with the plane of the blade.
  - Swing quality there is the tip velocity, computed as the distance between the current tip position and the oldest sampled tip position, times the planarity; it triggers the trail and sets damage.
  - Beat Saber scoring (community ranking guide) splits a cut into up to 70 points for a 100 degree approach swing, 30 points for a 60 degree follow-through and 15 points for cutting through the center, which rewards swing arc rather than contact alone.
- **Trade-off:** Alignment checks punish unusual grips and left-handed or mirrored play unless the blade plane is defined per weapon and hand.
- **Sources:** [1](https://web.archive.org/web/2025/https://discussions.unity.com/t/vr-swing-detection/791844) [2](https://raw.githubusercontent.com/bsmg/wiki/master/wiki/ranking-guide.md)
- **Linked challenges:** `pairs_with` `ch_vr_swing_speed_threshold`: Quality multiplies the speed gate.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.72.

### Fast VR swings pass through targets or blocks without registering (`ch_vr_swing_fast_sweep_sampling`)
- **Symptom:** A quick slash moves the blade farther between frames than the target is thick, so the hit test at the current pose misses it.
- **Fix:** Sweep between the previous and current blade poses, adding intermediate samples as the blade rotates, and trace from the last known free position.
- **Concrete settings & micro-insights:**
  - Vivecraft interpolates block hits between the previous and current mining point and subdivides by rotation: subdivisions = floor(angle / PI * 8), described in code as at most 22.5 degree sample steps, adding up to 8 points.
  - Intermediate samples slerp the hand rotation and lerp the hand position, then re-apply the weapon length along the interpolated direction.
  - Vivecraft traces from the last known air position to the current position when checking blocks along the path.
  - BC2VR v0.1.199 release notes: point-blank stealth knife misses when crouched or standing still (|velocity| <= 1.0 m/s) happened because the native melee retry returned nothing; bounded fallback searches (head gaze, downward knee-cone pitch, short forward/backward steps) were added.
  - A BC2VR v0.1.198 note moved the melee acquisition ray origin back to the knife handle/wrist instead of 17 cm ahead of the fist, fixing close-range stabs.
- **Trade-off:** More subdivisions cost raycasts per frame; cap the count (Vivecraft caps at 8) and skip interpolation when the weapon cannot act.
- **Sources:** [1](https://raw.githubusercontent.com/Vivecraft/VivecraftMod/Multiloader-26.1/common/src/main/java/org/vivecraft/client_vr/gameplay/trackers/SwingTracker.java) [2](https://newreleases.io/project/github/justiceofrip/BC2VR/release/v0.1.199)
- **Linked challenges:** `pairs_with` `ch_melee_swept_hit_detection`: Same swept-hit problem in non-VR melee.; `pairs_with` `ch_vr_swing_speed_threshold`: Sweep only while the speed gate passes.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.66.

### Natural VR slashes are silently swallowed while the swing speeds up (`ch_vr_swing_ramp_deadband`)
- **Symptom:** Sideways, diagonal or downward slashes that accelerate smoothly sometimes never fire, and rapid follow-up slashes are missed.
- **Fix:** Use one entry speed for starting and tracking a swing, track cumulative arc travel along curved swings, and re-arm quickly after the hand pulls back.
- **Concrete settings & micro-insights:**
  - BC2VR v0.1.202 release notes (Dec 22, 2026): MeleeStroke accepted swings starting at 0.42 m/s but required 0.85 m/s to enter slash tracking, and any frame in the 0.42-0.85 m/s ramp-up band reset the state to Settling, swallowing natural slashes.
  - The fix enters tracking directly at minimumSpeed 0.38 m/s with no deadband between start and tracking thresholds.
  - The same release tracks cumulative arc travel along curved forearm/wrist swings instead of rejecting arcs against the frame-1 tangent, and lets a reversal out of a backswing wind-up start the forward swing immediately.
  - Pulling the hand back after rearmNs (90 ms) re-arms MeleeStroke so rapid double-slashes register without freezing the hand between swings (tuning tuple: 90 ms, re-arm, BC2VR).
- **Trade-off:** A single low entry speed admits more accidental motion; pair it with arc-length and direction checks.
- **Sources:** [1](https://newreleases.io/project/github/justiceofrip/BC2VR/release/v0.1.202)
- **Linked challenges:** `pairs_with` `ch_vr_swing_speed_threshold`: Entry speed and hit speed gates interact.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.8.

### One VR swing hits the same target many times, or hits feel weak (`ch_vr_melee_repeat_hits_and_feedback`)
- **Symptom:** A single swing registers several hits across frames, gentle contact damages enemies, or hits land without the player feeling them.
- **Fix:** Count one hit per target per swing, keep the damage collider on the blade or head only, and confirm hits with a short haptic pulse scaled by swing speed plus layered sounds.
- **Concrete settings & micro-insights:**
  - Deep Matrix melee guide (Oct 2026): check swing speed, direction and one hit per swing; track which targets were hit during the current swing and ignore repeats.
  - The same guide says to keep the handle out of the damage collider, log speed at contact during testing, and use continuous collision detection for fast weapons against thin geometry.
  - It recommends a short haptic pulse scaled with swing speed, because a long buzz blurs into noise and makes the next hit feel weaker.
  - VRChat Weapon Slash (MIT) triggers slash effects from arm motion through a polar-limited PhysBone and Contact receivers, with separate light and heavy slash containers; its PhysBone force and receiver radius tune how hard a slash must be.
- **Trade-off:** Per-swing hit sets need a clear swing end condition; reuse the speed gate falling below threshold or a direction reversal.
- **Sources:** [1](https://deep-matrix.com/blog/designing-vr-melee-combat/) [2](https://raw.githubusercontent.com/VRLabs/Weapon-Slash/main/README.md)
- **Linked challenges:** `pairs_with` `ch_vr_haptic_effect_design`: Short impact haptics.; `pairs_with` `ch_vr_swing_speed_threshold`: Speed gate defines a swing.
- **Evidence prior:** single practitioner report, validity 0.62, novelty 0.5.

### VR boxing punches feel weak, or slow punches do surprising damage (`ch_vr_punch_velocity_damage`)
- **Symptom:** Punch damage in a VR boxing game does not match how hard the player punched, or players find slow aligned punches score too well.
- **Fix:** Base impact on relative fist velocity and a mass term, cap the computed force, and cap alignment credit so slow but well-aligned punches cannot reach stun damage.
- **Concrete settings & micro-insights:**
  - Community posts about Thrill of the Fight describe damage based on relative impact velocity, a punch angle modifier, a calibration modifier and a mass credit, with the force term capped; these posts were seen only as search excerpts, so the exact formula is left out.
  - A developer reply quoted in a search excerpt describes capping alignment credit so slow, well-aligned punches cannot reach stun damage; the thread was not opened, so no threshold from it is recorded here.
  - VR & AR Wiki on Thrill of the Fight 2: the original game determined punch impact mainly from controller velocity with a force adjustment approach; the sequel uses a physics system that also accounts for how a player angles and times hits and how they guard.
  - The same wiki notes a Dec 2025 review criticized the sequel's damage detection, writing that punches felt like pillows, so physics-based punches still need tuning feedback.
- **Trade-off:** Velocity-only damage is predictable and easy to calibrate per player; physics-based damage rewards angle and timing but is harder to make feel consistent.
- **Sources:** [1](https://vrarwiki.com/wiki/The_Thrill_of_the_Fight_2)
- **Linked challenges:** `pairs_with` `ch_vr_punch_flailing_and_classification`: Damage model depends on punch classification.; `pairs_with` `ch_vr_active_play_energy_estimates`: Effort readouts in fitness boxing.
- **Evidence prior:** single practitioner report, validity 0.6, novelty 0.62.

### Flailing or accidental hand motion counts as punches, and hooks are misread (`ch_vr_punch_flailing_and_classification`)
- **Symptom:** Players wave their arms and score hits, open-hand motions register as punches, or hooks and uppercuts are classified worse than jabs.
- **Fix:** Require a closed fist or controller pose, gate on a speed band, classify punch type from trajectory, and reject accidental motions with a staged filter.
- **Concrete settings & micro-insights:**
  - Vision Pro hand-tracked boxing study (Sensors 2025, 12 participants): a fist is detected when all five fingertips are within a threshold of the wrist center; 1.0, 1.5 and 2.0 cm were tested and 1.5 cm balanced false positives and negatives.
  - The same study found best movement detection for punch speeds between 2.8 m/s and 8.4 m/s; below 1.2 m/s accuracy fell to 83.3% because slow motion resembles natural hand drift, and above 12 m/s it was 87.2%.
  - Punch type identification reached 93.8% over 8750 samples: jabs 98.9% and crosses 98.1%, versus hooks 87.8% and uppercuts 89.1%; classification averaged 156 ms from movement initiation.
  - Intentional punches were separated from incidental hand gestures with 95.4% accuracy across 2340 mixed-movement scenarios using geometric filtering, biomechanical validation and technique assessment.
  - Pipeline cost on Vision Pro: gesture recognition 2.8 ms per frame for both hands, movement tracking 1.4 ms, collision and validation 4.1 ms during active collisions.
  - VRMod melee checks head speed against half the hand threshold for headbutts; its code comment calls this a higher threshold, but the multiplier lowers it, so verify comment and code agree.
- **Trade-off:** Strict fist and speed gates reject flailing but can reject players with limited grip strength; offer a controller mode.
- **Sources:** [1](https://www.mdpi.com/1424-8220/25/16/4943) [2](https://raw.githubusercontent.com/Abyss-c0re/vrmod-x64/main/lua/vrmod/combat/sh_combat.lua)
- **Linked challenges:** `pairs_with` `ch_hand_punch_fist_gate_visionos`: Hand-tracking lane: fist gate details.; `pairs_with` `ch_vr_punch_velocity_damage`: Damage after a punch is accepted.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.74.

### Hand-tracked punches fire while the hand is open or relaxed (`ch_hand_punch_fist_gate_visionos`)
- **Symptom:** On a hand-tracked headset, open-hand gestures or relaxed hands trigger punch collisions.
- **Fix:** Gate punch collision on a fist flag computed from fingertip-to-wrist distances, with a threshold tuned for hand size.
- **Concrete settings & micro-insights:**
  - Vision Pro boxing study: fist detection compares five fingertip joints with the wrist anchor and raises a binary flag only when all distances are below the threshold; that flag enables or suppresses punch collision detection.
  - Threshold 1.5 cm was chosen after testing 1.0, 1.5 and 2.0 cm; the authors note it may need calibration for different hand sizes.
  - The study reports the Vision Pro hand tracking system operates at 60 Hz, and the pipeline ran at 60 FPS with 18.3 ms latency.
  - Lane: hand tracking steward (separate from grabbing, throwing and VR UI).
- **Trade-off:** A conservative fist threshold reduces false punches but rejects loose fists.
- **Sources:** [1](https://www.mdpi.com/1424-8220/25/16/4943)
- **Linked challenges:** `pairs_with` `ch_hand_pinch_grab_hysteresis`: Same need for tuned distance thresholds with hysteresis.; `pairs_with` `ch_vr_punch_flailing_and_classification`: Active-play use of the fist gate.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.7.

### Godot Meta hand gestures fire for one frame or trigger system menus (`ch_godot_meta_hand_tracking_aim_gestures`)
- **Symptom:** In Godot with the OpenXR vendors plugin, pinch or menu gestures from XR_FB_hand_tracking_aim are missed, or palm gestures collide with system gestures.
- **Fix:** Read XR_FB_hand_tracking_aim through an XRController3D on /user/fbhandaim/left or right, latch one-frame gestures, and avoid gestures reserved by the system.
- **Concrete settings & micro-insights:**
  - Godot OpenXR Vendors docs: XR_FB_hand_tracking_aim signals arrive on an XRController3D whose tracker is /user/fbhandaim/left or /user/fbhandaim/right; input_float_changed reports pinch strength 0.0 to 1.0.
  - A pinch is considered pressed when it is at full strength.
  - System and menu gestures are detected when the user turns the palms to face the HMD; the menu gesture belongs exclusively to the left hand and the system gesture to the right.
  - menu_pressed fires when pinching the index with the menu gesture active, is pressed for one frame only and releases immediately, so latch it; no system equivalent to menu_pressed exists.
  - All Meta hand extensions also need the OpenXR hand tracking setting enabled, and their own settings under Meta in Extensions, visible with Advanced Settings.
  - Hand capsules from XR_FB_hand_tracking_capsules are relative to XROrigin3D; build them once and drive them from the hand skeleton rather than rebuilding every frame, and align with bone_transform.inverse() * capsule_transform.
- **Trade-off:** Meta-specific aim gestures do not exist on every runtime; fall back to joint-distance pinch detection.
- **Sources:** [1](https://godotvr.github.io/godot_openxr_vendors/manual/meta/hand_tracking.html)
- **Linked challenges:** `pairs_with` `ch_hand_microgestures_menu_input`: Other low-effort hand menu inputs.; `pairs_with` `ch_webxr_hand_tracking_feature_request`: Hand tracking feature availability.; `pairs_with` `res_godot_openxr_vendors`: Plugin providing the Meta extensions.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.68.

### Quest games translated to Vision Pro lose hand speed or controller buttons (`ch_avp_play_hand_input_mapping`)
- **Symptom:** A translated Quest game on Vision Pro reports moving bare hands as still, or controller buttons stop working after another window takes over.
- **Fix:** Use the translation layer's hand-velocity fix and controller mapping, and document which inputs map to PS VR2 Sense, gamepads and pinch.
- **Concrete settings & micro-insights:**
  - AVP Play release notes quoted in search results (1.10.37): games now get the speed of a hand tracked without a controller; before, a moving hand was reported as standing still, which in Half-Life: Alyx broke gravity-glove pulls and throws. Seen as a snippet only.
  - AVP Play Controls wiki: a pinch (thumb and index together) works like the trigger, but most games cannot be fully played hands-only.
  - Elixir plays with hands only; Angry Birds VR: Isle of Pigs uses controllers while held and switches to hands when they are put down (fist grabs the slingshot, pinch pulls it).
  - An ordinary game controller (DualSense, Xbox) works together with hands: hands show position and grab with a pinch, the controller adds sticks and buttons; L2/R2 are triggers and L1/R1 are grips.
  - The FAQ says controller buttons stopped working after another window took over (Mac Virtual Display or a system window); fixed since AVP Play 1.10.7, and looking at the game and tapping once with the fingers is the workaround.
  - Lane: hand tracking steward for the hands-only and pinch mappings.
- **Trade-off:** Hands-only play is accessible but incomplete for most controller games.
- **Sources:** [1](https://raw.githubusercontent.com/wiki/myMartek/avp-play/Controls.md) [2](https://raw.githubusercontent.com/wiki/myMartek/avp-play/Help-and-FAQ.md)
- **Linked challenges:** `pairs_with` `ch_visionos_transient_pointer_input`: Vision Pro pinch input model.; `pairs_with` `ch_avp_play_psvr2_sense_menu`: Controller mapping counterpart.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.66.

### Godot OpenXR fails to start, or a vendor feature silently does nothing on another runtime (`ch_godot_openxr_optional_extension_fallback`)
- **Symptom:** A Godot OpenXR game fails to initialize on one runtime, or a vendor feature works on Quest but not on SteamVR or a streaming runtime.
- **Fix:** Treat vendor extensions as optional: Godot disables an unsupported optional extension instead of failing, so check the enabled flag before using a feature and provide a fallback.
- **Concrete settings & micro-insights:**
  - Godot openxr_api.cpp: when a requested extension is not supported and its enabled pointer is null, it is mandatory and initialization fails with 'OpenXR Runtime does not support <name> extension!'; otherwise the extension is marked not supported by setting the flag to false.
  - Godot OpenXR Vendors README: the plugin adds vendor-specific OpenXR extensions that cannot be part of Godot itself; sources are MIT except some vendor components under separate licenses listed in their folders.
  - Enable verbose output in Project Settings > Debug to list the extensions the active runtime supports, as the vendors plugin maintainer suggested in issue #333.
- **Trade-off:** Optional extensions keep one build portable, but every feature needs a runtime capability check and a fallback path.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot/master/modules/openxr/openxr_api.cpp) [2](https://raw.githubusercontent.com/GodotVR/godot_openxr_vendors/master/README.md) [3](https://www.gitmemories.com/GodotVR/godot_openxr_vendors/issues/333)
- **Linked challenges:** `pairs_with` `ch_godot_openxr_link_scene_runtime_gap`: Streaming runtimes expose different extensions.; `pairs_with` `res_godot_openxr_vendors`: Vendor plugin.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.6.

### Godot OpenXR fails to start on older Pico headsets after a vendors plugin upgrade (`ch_godot_openxr_pico_loader_runtime`)
- **Symptom:** On Pico Neo 3 Pro or some Pico 4 firmware, Godot logs 'Failed to find default runtime' and 'Failed to enumerate number of extension properties', and OpenXR falls back to normal mode.
- **Fix:** Check the vendors plugin version: older Pico system software needed the older Pico loader that plugin 3.x replaced with the Khronos loader; version 2.0.4 was reported working.
- **Concrete settings & micro-insights:**
  - godot_openxr_vendors issue #201: Pico Neo 3 Pro on PUI 5.9.9.0 failed with 'RuntimeInterface::LoadRuntimes - failed to load a runtime' and Godot started in normal mode.
  - A reporter said vendors plugin 2.x runs on Pico Neo 3 with Godot 4.3, while 3.x fails to enter the program; another saw the same on Pico 4 (5.3.3) with vendors 3.0.1 and said 2.0.4 works fine.
  - The maintainer noted PR #180 removed the old Pico loader and asked whether it should be added back.
- **Trade-off:** Pinning an older plugin keeps old devices working but misses newer vendor features.
- **Sources:** [1](https://www.gitmemories.com/GodotVR/godot_openxr_vendors/issues/201)
- **Linked challenges:** `pairs_with` `ch_godot_openxr_optional_extension_fallback`: Runtime startup differences.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.7.

### Godot Meta scene manager works on the headset but not over Meta Link (`ch_godot_openxr_link_scene_runtime_gap`)
- **Symptom:** OpenXRFbSceneManager places room elements at the scene origin and repeats 'Unknown OpenXR component type: 8' when run over Meta Link, while it works on the headset.
- **Fix:** Remember that PC streaming is a different OpenXR runtime with different extensions; test scene features on the headset or in Meta XR Simulator, and check the runtime version.
- **Concrete settings & micro-insights:**
  - godot_openxr_vendors issue #333: scene nodes were stuck at the origin over Meta Link, with the unknown component type error repeated.
  - The maintainer explained that OpenXRFbSceneManager needs XR_FB_spatial_entity, XR_FB_scene, XR_FB_spatial_entity_query and XR_FB_spatial_entity_storage, and that Meta Link did not support them at the time; Steam Link and Virtual Desktop are different runtimes too.
  - The reporter later said that in Meta Link v78 those extensions, passthrough and hand tracking were supported, some behind Settings > Beta in the Meta Link desktop app.
- **Trade-off:** Testing MR scene features over Link is convenient but can hide or create runtime-specific bugs.
- **Sources:** [1](https://www.gitmemories.com/GodotVR/godot_openxr_vendors/issues/333)
- **Linked challenges:** `pairs_with` `ch_mr_scene_anchor_placement`: Scene anchors depend on runtime support.; `pairs_with` `ch_godot_openxr_optional_extension_fallback`: Extension availability checks.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.66.

### Godot OpenXR Vendors plugin throws duplicate registration errors (`ch_godot_openxr_vendors_install_path`)
- **Symptom:** After installing or removing the vendors plugin, the editor reports extension classes, editor plugins or singletons already registered.
- **Fix:** Install the plugin only into the addons folder for the vendors plugin; the zip's asset root folder can leave a second copy that keeps throwing errors after deletion.
- **Concrete settings & micro-insights:**
  - Godot forum thread 64084 (May 2024): errors such as 'Attempt to register extension class OpenXREditorExportPlugin, which appears to be already registered' and 'Singleton already registered: OpenXRFbSpatialEntityExtensionWrapper'.
  - The reporter found an extra folder named asset caused the errors after deleting the plugin; deleting the plugin and the asset folder stopped them.
  - Maintainer reply: the asset root folder exists only to make the asset library happy, and the plugin must be installed into its addons folder; otherwise two versions can coexist.
- **Trade-off:** None significant; this is an install hygiene issue.
- **Sources:** [1](https://forum.godotengine.org/t/godot-openxr-vendors-plugin-has-cursed-my-project/64084.json)
- **Linked challenges:** `pairs_with` `ch_godot_openxr_optional_extension_fallback`: Plugin setup.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.55.

### WebXR Enter VR button does nothing or requestSession is rejected (`ch_webxr_session_user_activation`)
- **Symptom:** Calling requestSession('immersive-vr') fails with a security error, or nothing happens when the page tries to enter VR automatically.
- **Fix:** Call requestSession directly inside a click or other user-activation handler, in a focused secure document, and handle each rejection name separately.
- **Concrete settings & micro-insights:**
  - WebXR spec: an immersive session request is allowed only if made while the global object has transient activation or while launching a web application, and user intent is understood.
  - The spec notes the requesting browsing context must be an ancestor or same origin-domain descendant of the context containing the UI control, and must recently have been the active document.
  - MDN requestSession rejections: InvalidStateError if an immersive-vr session is already active or being set up (only one at a time); NotSupportedError if no compatible device exists, the mode is unsupported, or a required option is unsupported; SecurityError if permission is denied.
  - MDN permissions guide: immersive-vr requests are rejected if the domain lacks the xr-spatial-tracking permissions policy; the document must be trustworthy, responsible, active and focused.
  - three.js VRButton requests local-floor, bounded-floor and layers as optional features, and uses navigator.xr.offerSession when available so the browser can offer VR entry; it shows 'WEBXR NEEDS HTTPS' when window.isSecureContext is false.
- **Trade-off:** Requiring a gesture prevents surprise VR entry but blocks auto-start flows; offerSession is the browser-mediated alternative where supported.
- **Sources:** [1](https://raw.githubusercontent.com/immersive-web/webxr/main/index.bs) [2](https://developer.mozilla.org/en-US/docs/Web/API/XRSystem/requestSession) [3](https://developer.mozilla.org/en-US/docs/Web/API/WebXR_Device_API/Permissions_and_security) [4](https://raw.githubusercontent.com/mrdoob/three.js/dev/examples/jsm/webxr/VRButton.js)
- **Linked challenges:** `pairs_with` `ch_webxr_support_detection_and_iframes`: Embedded pages add policy checks.; `pairs_with` `ch_webxr_hand_tracking_feature_request`: Required features can fail the session request.
- **Evidence prior:** primary code or spec, validity 0.95, novelty 0.55.

### WebXR game embedded in an iframe or portal never shows the VR button (`ch_webxr_support_detection_and_iframes`)
- **Symptom:** isSessionSupported('immersive-vr') resolves false or rejects when the game is embedded, or the VR button shows 'VR NOT ALLOWED'.
- **Fix:** Allow xr-spatial-tracking on the iframe, distinguish a rejected support check (policy) from a false result (no device), and keep a non-VR fallback.
- **Concrete settings & micro-insights:**
  - WebXR spec isSessionSupported: for inline it resolves true; for an immersive mode, if the requesting document's origin is not allowed to use the xr-spatial-tracking permissions policy, the promise is rejected with SecurityError.
  - WebKit bug 271363: 'WebXR should not work from an iFrame unless it is allowed to use the xr-spatial-tracking permissions policy', fixed in commit 277301@main.
  - three.js VRButton maps a rejected isSessionSupported promise to 'VR NOT ALLOWED' and a false result to 'VR NOT SUPPORTED', and hides the button until the check resolves.
  - The spec's application flow: query isSessionSupported, advertise XR content, wait for transient activation, then request the session inside the activation event.
- **Trade-off:** Embedding helps distribution on portals but adds permission-policy requirements outside the game's control.
- **Sources:** [1](https://raw.githubusercontent.com/immersive-web/webxr/main/index.bs) [2](https://bugs.webkit.org/show_bug.cgi?id=271363) [3](https://raw.githubusercontent.com/mrdoob/three.js/dev/examples/jsm/webxr/VRButton.js)
- **Linked challenges:** `pairs_with` `ch_webxr_session_user_activation`: Session start requirements.; `pairs_with` `ch_vr_headless_testing`: Automated checks of VR entry.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.62.

### Unity OpenXR build shows the world but controllers are not tracked or have no input (`ch_unity_openxr_interaction_profile_missing`)
- **Symptom:** A Unity Quest build renders and tracks the head, but controllers do not appear, hand models are missing, or no input is registered.
- **Fix:** Enable the interaction profile feature for each controller the game binds to, bind to the OpenXR device layouts, and make sure actions are enabled at runtime.
- **Concrete settings & micro-insights:**
  - Unity OpenXR input docs: to receive input from OpenXR, the enabled Interaction Features must contain the devices used in bindings; for example a binding to <WMRSpatialController>{leftHand}/trigger needs the Microsoft Motion Controller feature enabled.
  - The runtime decides which bindings to use based on the set of interaction profiles sent to it; Unity recommends selecting only profiles the developer can test with.
  - Unity recommends binding to OpenXR layouts (suffix '(OpenXR)'), using specific control bindings over usages, and avoiding generic <XRController> bindings.
  - OpenXR requires all bindings to be attached only once at application startup, so Unity recommends Input Action Assets and Input Action References.
  - Input System V1.0.0 to V1.1.0 route XR input to the editor only while in Game view; enable 'Lock Input to the Game Window' in the Input Debugger.
  - Unity Discussions thread (Jan 2024, archived copy): Quest 2 controllers not tracking in OpenXR; one user's workaround toggled the Meta XR feature group off and accepted the runtime prompt to enable it, but another user said it fixed Play mode only and the Quest 2 Windows build did not work, so treat it as an unreliable hack.
- **Trade-off:** Enabling many profiles widens device support but makes untested bindings harder to debug.
- **Sources:** [1](https://docs.unity3d.com/Packages/com.unity.xr.openxr@1.16/manual/input.html) [2](https://web.archive.org/web/2026/https://discussions.unity.com/t/fix-for-oculus-quest-2-controllers-not-tracking-in-open-xr/938232) [3](https://bugnet.io/blog/fix-unity-android-quest-vr-controllers-not-detected)
- **Linked challenges:** `pairs_with` `ch_unity_openxr_touch_plus_profile`: Quest 3 controller profile specifics.; `pairs_with` `res_unity_xr_interaction_toolkit`: Unity XR stack.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### Quest 3 or Quest 3S controllers behave differently from Quest 2 Touch controllers in Unity (`ch_unity_openxr_touch_plus_profile`)
- **Symptom:** Bindings written for the Quest Touch controller profile miss inputs on Touch Plus controllers, or profile-specific features such as trigger curl are unavailable.
- **Fix:** Enable the Meta Quest Touch Plus Controller Profile for Quest 3 family controllers and bind to its layout; treat it as a separate profile from older Touch controllers.
- **Concrete settings & micro-insights:**
  - Unity OpenXR 1.16 docs: the Meta Quest Touch Plus Controller Profile enables the OpenXR interaction profile for Touch Plus controllers and exposes the <QuestTouchPlusController> device layout.
  - In that layout primaryButton, secondaryButton and their touched states are right hand only for A/B and left hand only for X/Y; trigger and thumb proximity use /input/trigger/proximity_meta and /input/thumb_meta/proximity_meta.
  - Meta docs: the Touch Plus interaction profile is unique from other Meta Quest controller interaction profiles, and Touch Plus supports the index trigger curl and slide inputs available on Touch Pro.
- **Trade-off:** Supporting both Touch and Touch Plus profiles covers Quest 2 and Quest 3 but doubles binding checks.
- **Sources:** [1](https://docs.unity3d.com/Packages/com.unity.xr.openxr@1.16/manual/features/metaquesttouchpluscontrollerprofile.html) [2](https://developers.meta.com/vr/documentation/unity/unity-touch-plus-controllers/)
- **Linked challenges:** `pairs_with` `ch_unity_openxr_interaction_profile_missing`: Profile setup.; `pairs_with` `ch_vr_haptic_effect_design`: Touch Plus haptics hardware differs.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.58.

### Creator wants owned Quest or Steam VR games on a standalone Vision Pro (`ch_avp_play_owned_game_translation`)
- **Symptom:** A player owns Quest or Steam VR games and wants to run them natively on Apple Vision Pro without streaming from a PC.
- **Fix:** Treat AVP Play plus the Klepton translation toolchain as a compatibility route for owned games, not a build path; check the per-game compatibility label and expect per-game adjustments.
- **Concrete settings & micro-insights:**
  - AVP Play README: a Mac app that downloads purchased Quest games from Meta with the user's own account, translates them on the Mac with the Klepton toolchain, signs them with the user's own Apple developer account and copies them to the headset; Steam purchases with Android builds are also supported.
  - Compatibility labels: Verified (tested by the project, with a recipe), Community Verified (players report it runs), Works Partly, Untested and Incompatible.
  - FAQ: every verified game needed its own adjustments, so untested games often do not work; 32-bit games such as Republique VR cannot run because the Vision Pro chip cannot run 32-bit code.
  - VR.org (Oct 10, 2026): Klepton is a JIT-less relinker and compatibility layer turning Android ARM64 libraries into Apple libraries, with prebuilt ANGLE (OpenGL ES) and MoltenVK (Vulkan on Metal); each recipe pins one build with checksums, so a game update breaks the match.
  - The first start translates graphics ('Preparing graphics'), which can take a few minutes; later starts take seconds.
- **Trade-off:** Translation widens Vision Pro game reach but depends on one maintainer, per-game recipes and Apple developer signing.
- **Sources:** [1](https://raw.githubusercontent.com/myMartek/avp-play/main/README.md) [2](https://raw.githubusercontent.com/wiki/myMartek/avp-play/Help-and-FAQ.md) [3](https://vr.org/articles/avp-play-quest-games-apple-vision-pro-klepton-2026)
- **Linked challenges:** `pairs_with` `ch_avp_play_signing_requirements`: Signing limits.; `pairs_with` `ch_avp_play_policy_license_boundaries`: Policy and license boundaries.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.78.

### Translated Vision Pro games stop opening or installation is refused (`ch_avp_play_signing_requirements`)
- **Symptom:** A game installed by AVP Play stops opening after a week, or Apple refuses installation because of app count or weekly limits.
- **Fix:** Know the free Apple account limits and renewal flow, or use a paid developer membership; trust the developer certificate once on the headset.
- **Concrete settings & micro-insights:**
  - AVP Play FAQ: with a free Apple account a game opens for 7 days and then must be signed again; reinstalling renews it, or Settings > Renew signatures does it automatically while the headset is on and on the same Wi-Fi.
  - Free account limits: at most 3 apps from the account on the Vision Pro at once, and at most 10 new games per week; a very large game may fail on memory with a free account.
  - Installed game won't open with 'untrusted developer': on the Vision Pro go to Settings > General > VPN & Device Management, choose the account and tap Trust, once per account.
  - README requirements: Apple silicon Mac on macOS 14 or later with Xcode and the visionOS platform, Vision Pro paired with Xcode and Developer Mode on.
  - VR.org reported at the first release (Oct 10, 2026) that free teams did not work because needed entitlements were missing; the current README and FAQ say a free account works with limits, so the requirement changed between versions.
- **Trade-off:** Free signing costs nothing but adds weekly renewal and app-count friction.
- **Sources:** [1](https://raw.githubusercontent.com/wiki/myMartek/avp-play/Help-and-FAQ.md) [2](https://raw.githubusercontent.com/myMartek/avp-play/main/README.md) [3](https://vr.org/articles/avp-play-quest-games-apple-vision-pro-klepton-2026)
- **Linked challenges:** `pairs_with` `ch_avp_play_owned_game_translation`: Install flow.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### Translated games on Vision Pro need tracked controllers and an in-game menu (`ch_avp_play_psvr2_sense_menu`)
- **Symptom:** Quest games expect room-tracked controllers, and Vision Pro has no Quest controllers or Quest menu button.
- **Fix:** Pair PlayStation VR2 Sense controllers over Bluetooth; use the translated layer's menu chord and Digital Crown for quit and recenter.
- **Concrete settings & micro-insights:**
  - AVP Play Controls wiki: most Quest games expect tracked controllers; on Vision Pro these are the PlayStation VR2 Sense controllers, paired under Settings > Bluetooth, and games pick them up by themselves.
  - Sense mapping: left Create and right Options become Menu; face buttons become A/B/X/Y as on Quest; the PS button belongs to the Vision Pro (Home) and the game doesn't get it.
  - Holding Create and Options together for one second opens a menu over the game, which waits while it is open; either stick moves, Cross or a trigger selects, Circle goes back.
  - The menu shows a performance panel (fps, GPU, CPU, memory, heat); a red bar at a frame-rate drop means a graphic was translated for the first time.
  - Digital Crown press quits the game shortly after, and there is no pausing in the background; press and hold the Digital Crown to recenter.
  - Surreal Touch controllers are an option chosen in the start window; if hands drift, squeezing both grips five times within three seconds recalibrates.
- **Trade-off:** Sense controllers add cost and pairing steps; gamepads plus hands cover only some games.
- **Sources:** [1](https://raw.githubusercontent.com/wiki/myMartek/avp-play/Controls.md) [2](https://raw.githubusercontent.com/wiki/myMartek/avp-play/On-the-Vision-Pro.md)
- **Linked challenges:** `pairs_with` `ch_avp_play_hand_input_mapping`: Hand and gamepad mappings.; `pairs_with` `ch_openxr_recenter_reference_space`: Recenter behavior.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.72.

### Running translated store games on another headset raises policy and license questions (`ch_avp_play_policy_license_boundaries`)
- **Symptom:** A creator or player asks whether translating owned Quest or Steam games to Vision Pro is allowed, and whether the toolchain can be reused.
- **Fix:** Report the project's own position and license facts without giving legal conclusions: it checks ownership, ships no game content, and leaves store and game terms to the user; check bundled component licenses before reuse.
- **Concrete settings & micro-insights:**
  - AVP Play README legal section: not affiliated with, endorsed by or supported by Apple, Meta or publishers; contains no game content and does not remove or bypass purchase checks; whether using purchases this way is permitted by store and game terms is for the user to check.
  - AVP Play LICENSE is MIT (Copyright (c) 2026 myMartek); upstream Klepton LICENSE is MIT (Copyright (c) 2026 Max Thomas).
  - Sign-ins go to Meta's ovr-platform-util and Valve's SteamCMD, downloaded from their makers and run only after signatures check out; the Meta token stays in the macOS keychain.
  - The catalogue service receives searches, opened game pages, chosen reports and daily-use telemetry without identifiers, and can be turned off.
  - THIRD-PARTY.md: the Vice City recipe uses reVC, whose original repository has no license; some bundled Beat Saber mods are GPL-3.0 or state no license; the Skyrim VR port builds on xrizer (GPL-3.0). Do not vendor these into an MIT knowledge base.
  - VR.org labels it a fan-made compatibility app and advises using only the official link and only owned games.
- **Trade-off:** The MIT license of the tool does not settle platform terms or the licenses of bundled third-party engines and mods.
- **Sources:** [1](https://raw.githubusercontent.com/myMartek/avp-play/main/README.md) [2](https://raw.githubusercontent.com/myMartek/avp-play/main/LICENSE) [3](https://raw.githubusercontent.com/myMartek/avp-play/main/THIRD-PARTY.md) [4](https://raw.githubusercontent.com/shinyquagsire23/Klepton/master/LICENSE)
- **Linked challenges:** `pairs_with` `ch_reference_game_ip_boundaries`: IP and license boundaries.; `pairs_with` `ch_avp_play_owned_game_translation`: Ownership checks.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### Teleport arc lands on walls, steep slopes or flickers between valid and invalid (`ch_vr_teleport_arc_targeting`)
- **Symptom:** The teleport arc lets players land on walls or steep slopes, the target marker jitters, or a forbidden long-distance target briefly turns valid.
- **Fix:** Trace the arc in steps against a player-sized shape, accept only surfaces within a slope limit and on allowed layers, stabilize the marker, and re-check range at release.
- **Concrete settings & micro-insights:**
  - Godot XR Tools function_teleport.gd defaults: strength 5.0, player_height 1.8 m, player_radius 0.4 m, max_slope 20 degrees; arc colors green for valid, red for invalid, blue when nothing is hit.
  - It steps along the arc up to 25 segments using collide_shape with the player shape, and on a hit halves the step repeatedly (fine_tune doubles up to 16) before deciding.
  - A downward ray from 0.5 player heights above to 1.1 player heights below checks the floor; the surface counts as floor only if up dot normal exceeds cos(max_slope).
  - The collision point updates only if it moved more than 0.1 m, which the code says solves a little jittering.
  - godot-xr-tools issue #721 (Godot 4.4.1, XR Tools 4.4.0): pulling the trigger for a long distance marks the line as out of range, but slightly decreasing distance or tilting forward made it valid for a split second, letting a release teleport too far; still open and labeled needs investigation.
  - Meta teleport curves article: a static Bezier curve can end above the controller as pitch changes; a parabolic curve always ends below the controller and is the most expensive; tall ray casting uses one ray from above and is cheapest.
- **Trade-off:** Finer arc steps and shape casts are more accurate but cost physics queries each frame while aiming.
- **Sources:** [1](https://raw.githubusercontent.com/GodotVR/godot-xr-tools/master/addons/godot-xr-tools/functions/function_teleport.gd) [2](https://gitmemories.com/GodotVR/godot-xr-tools/issues/721) [3](https://developers.meta.com/vr/blog/teleport-curves-with-the-gear-vr-controller/)
- **Linked challenges:** `pairs_with` `ch_vr_teleport_orientation_after`: Target marker also shows arrival facing.; `pairs_with` `ch_vr_teleport_fade_duration`: Comfort transition after release.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.66.

### Players face the wrong way after teleporting, or get turned unexpectedly (`ch_vr_teleport_orientation_after`)
- **Symptom:** After a teleport the player faces away from the point of interest, or the view rotates unexpectedly and disorients them.
- **Fix:** Choose the arrival orientation explicitly: keep current facing, match a target's forward, or let the player pick facing with the stick while aiming.
- **Concrete settings & micro-insights:**
  - Unity XR Interaction Toolkit teleportation docs: Match Orientation options are WorldSpaceUp, TargetUp (match the target's up vector, for walls or ceilings used as floors), TargetUpAndForward (match the exact rotation of the target transform) and None (keep orientation).
  - Match Directional Input rotates the rig to match the forward direction of the selecting interactor's attach transform, only when Match Orientation is World Space Up or Target Up.
  - Godot XR Tools lets the player rotate the target with the stick while aiming: teleport_rotation += delta * stick x * -4.0; on release the basis y is reset to the player's up vector before teleporting.
  - Godot XR Tools resets teleport_rotation to 0 when aiming starts, so each aim begins facing the aim direction.
- **Trade-off:** Forced arrival facing helps authored scenes but removes player control; stick-chosen facing adds a control to learn.
- **Sources:** [1](https://docs.unity3d.com/Packages/com.unity.xr.interaction.toolkit@3.0/manual/teleportation.html) [2](https://docs.unity3d.com/Packages/com.unity.xr.interaction.toolkit@3.0/manual/teleportation-anchor.html) [3](https://raw.githubusercontent.com/GodotVR/godot-xr-tools/master/addons/godot-xr-tools/functions/function_teleport.gd)
- **Linked challenges:** `pairs_with` `ch_vr_teleport_arc_targeting`: Aiming stage.; `pairs_with` `ch_vr_snap_turn_angle_options`: Turning comfort.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.6.

### Teleport transitions feel jarring or too slow (`ch_vr_teleport_fade_duration`)
- **Symptom:** Instant teleports disorient some players, while long fades feel sluggish during frequent teleporting.
- **Fix:** Use a short fade-to-black or blink around the teleport, default near 0.3 s total, and let players adjust or disable it; use the provider delay to time comfort effects.
- **Concrete settings & micro-insights:**
  - Teleport distance-perception study (arXiv 2406.19895) pre-study with 9 participants aged 25-67: preferred fade-to-black duration mean 0.31 s, SD 0.13 s, median 0.30 s, min 0.10 s, max 0.70 s; the initial value 0.4 s was split evenly into fade-out and fade-in, adjustable in 0.1 s steps.
  - Three of those participants preferred 0 s if possible; one found too-fast animation bothersome during frequent teleportation and a long wait also bothersome.
  - The same paper cites earlier constant fade durations of 1.6 s (Lindal et al.), 1.0 s (Drogemuller et al.) and 1.5 s (Rahimi et al.), much longer than the preferred value.
  - Delaying teleport by walking-speed travel reduced distance underestimation from 27% to 16.8% in that study.
  - Unity XR Interaction Toolkit Teleportation Provider Delay Time delays teleportation once activated, for example as time to set a tunneling vignette effect.
  - Meta locomotion comfort page lists blinks and warps, plus spatial sound, as ways to reduce disorientation from teleportation.
- **Trade-off:** Fades hide the jump but add waiting time; instant teleports are faster but more disorienting for some players.
- **Sources:** [1](https://arxiv.org/html/2406.19895) [2](https://docs.unity3d.com/Packages/com.unity.xr.interaction.toolkit@3.2/manual/teleportation-provider.html) [3](https://developers.meta.com/vr/design/locomotion-comfort-usability/)
- **Linked challenges:** `pairs_with` `ch_vr_comfort_vignette_tuning`: Vignette alternative to fades.; `pairs_with` `ch_vr_teleport_arc_targeting`: Teleport targeting.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.7.

### Comfort vignette is too strong, too weak, or pops in and out (`ch_vr_comfort_vignette_tuning`)
- **Symptom:** The tunneling vignette during artificial movement blocks too much view, does not reduce discomfort, or appears and disappears abruptly.
- **Fix:** Drive vignette strength from movement and rotation speed, close quickly, hold briefly, reopen slowly, and ease transitions; expose strength as a comfort option.
- **Concrete settings & micro-insights:**
  - Godot XR Tools vignette.gd defaults: radius 1.0 (fully open), fade ring 0.05, steps 32, auto_inner_radius 0.35 (smallest inner radius when moving), auto_fade_out_factor 1.5 s (time to reopen from fully closed), auto_fade_delay 1.0 s.
  - It closes fully at auto_rotation_limit 20 degrees per second of origin rotation, or at auto_velocity_limit 10 m/s; below those rates it closes proportionally, and it takes the smaller of the two radii.
  - Rotation is measured from the origin point, not head movement, so physical head turns do not close the vignette; the code notes velocity includes the player's physical speed.
  - Unity XR Interaction Toolkit Tunneling Vignette: aperture size ranges [0, 1] where 1 means no vignette; when several providers trigger it, the smallest aperture wins; Ease In Time Lock keeps the ease-in going for instant changes such as snap turn and teleport; Ease Out Delay Time holds it before reopening.
  - Meta comfort page: vignettes darken or occlude screen edges during movement to limit optic flow; advanced vignettes can selectively block areas with the most motion cues.
- **Trade-off:** Stronger vignettes reduce optic flow but reduce visibility and can annoy players who are not sensitive.
- **Sources:** [1](https://raw.githubusercontent.com/GodotVR/godot-xr-tools/master/addons/godot-xr-tools/effects/vignette.gd) [2](https://docs.unity3d.com/Packages/com.unity.xr.interaction.toolkit@3.0/manual/tunneling-vignette-controller.html) [3](https://developers.meta.com/vr/design/locomotion-comfort-usability/)
- **Linked challenges:** `pairs_with` `ch_vr_optic_flow_comfort`: Other optic-flow reductions.; `pairs_with` `ch_vr_snap_turn_angle_options`: Snap turns can trigger the vignette.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.72.

### Godot XR Tools turning defaults feel too small or repeat too fast (`ch_godot_xr_tools_snap_turn_defaults`)
- **Symptom:** Default snap turning in Godot XR Tools turns 20 degrees per step, and holding the stick repeats snaps.
- **Fix:** Know the defaults and adjust step angle and repeat delay; keep snap turning as the default user setting with smooth turning optional.
- **Concrete settings & micro-insights:**
  - Godot XR Tools movement_turn.gd defaults: step_turn_angle 20.0 degrees, step_turn_delay 0.2 s, smooth_turn_speed 2.0 rad/s (about 115 degrees per second), turn_mode DEFAULT which follows the user setting.
  - Repeat snap turning is disabled if the delay is zero.
  - Godot XR Tools user_settings.gd defaults snap_turning to true.
  - 20 degrees sits below the 22.5, 30 and 45 degree options discussed in the existing snap-turn node, so offer it as one more choice rather than a fixed value.
- **Trade-off:** Smaller steps are gentler but need more snaps to turn around.
- **Sources:** [1](https://raw.githubusercontent.com/GodotVR/godot-xr-tools/master/addons/godot-xr-tools/functions/movement_turn.gd) [2](https://raw.githubusercontent.com/GodotVR/godot-xr-tools/master/addons/godot-xr-tools/user_settings/user_settings.gd)
- **Linked challenges:** `pairs_with` `ch_vr_snap_turn_angle_options`: Snap angle evidence and options.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.55.

### Quest game misses frame deadlines and shows judder or black edges (`ch_quest_frame_budget_stale_frames`)
- **Symptom:** A Quest app drops to half rate, shows judder or flickering black bars at the periphery, yet GPU utilization looks low.
- **Fix:** Budget CPU and GPU work inside the refresh interval, watch stale frames rather than FPS alone, and remember GPU% falls when the app runs at half rate.
- **Concrete settings & micro-insights:**
  - Meta missed-frames docs: per-frame budgets are 13.9 ms at 72 Hz, 11.1 ms at 90 Hz and 8.3 ms at 120 Hz.
  - On a missed deadline the compositor re-displays the previous frame (Stale in VrApi logs) and applies rotational TimeWarp; TimeWarp does not correct head translation, so positional drift can show.
  - Sustained drops cause judder, flickering black bars at the periphery when the head rotates beyond rendered areas, and increased latency.
  - At 72 Hz, GPU work of 18 ms drops the app to 36 FPS with a 27.8 ms interval; GPU utilization can read 65% while GPU-bound. To recover full rate, GPU utilization at half rate must drop below about 50%.
  - Meta refresh-rate docs: Quest 3 supports 72, 80, 90, 96, 100 and 120 Hz; 60 Hz is for media apps only and non-media apps that set 60 Hz fail Store review.
  - VRC.Quest.Performance.1: rendering rate at least 60 fps; apps are exempt during loading screens or full-screen fades, and AppSW apps may render at half the refresh rate with motion vectors.
- **Trade-off:** Higher refresh rates feel smoother but shrink the budget from 13.9 ms to 8.3 ms.
- **Sources:** [1](https://developers.meta.com/horizon/documentation/unity/os-missed-frames/) [2](https://developers.meta.com/horizon/documentation/unity/unity-set-disp-freq/) [3](https://developers.meta.com/horizon/resources/vrc-quest-performance-1)
- **Linked challenges:** `pairs_with` `ch_quest_compat_mode_refresh_rate`: Refresh-rate availability.; `pairs_with` `ch_vr_stale_frame_latency_modes`: Latency side of missed frames.; `pairs_with` `ch_quest_functional_vrc_failures`: Store review checks.
- **Evidence prior:** primary code or spec, validity 0.95, novelty 0.5.

### Vision Pro app drops frames or halves its frame rate under load or heat (`ch_visionos_frame_rate_budget`)
- **Symptom:** A visionOS immersive app shows dropped frames, or the frame rate halves during long sessions.
- **Fix:** Target the system's 90 FPS cadence (about 11.1 ms per frame), profile with the RealityKit Trace template on device, and reduce power to avoid thermal halving.
- **Concrete settings & micro-insights:**
  - Apple visionOS performance docs: the system tries to render new frames for Apple Vision Pro at 90 FPS, and at other rates depending on content and surroundings; each frame has a deadline and missing it drops the frame.
  - If the render server can't maintain 90 FPS due to thermal pressure, it might reduce its frame rate in half; then all frames show as missing deadlines. Use the Thermal State instrument to tell thermal limiting from content cost.
  - RealityKit Frames colors frames green before the deadline, orange close to it and red when dropped; frames close to the deadline also indicate problems.
  - Profile on a real device; simulator timing is not reliable.
  - AVP Play wiki: frame-rate choices are 'Up to 100' (default) or 'Up to 120' on M5 Vision Pro, and 90 or 100 on M2; when a game can't keep up, the Vision Pro halves the rate for a while, and the FAQ mentions drops to 50 (or 60).
- **Trade-off:** Higher frame-rate caps look smoother but raise power and thermal risk.
- **Sources:** [1](https://developer.apple.com/tutorials/data/documentation/visionos/analyzing-the-performance-of-your-visionos-app.json) [2](https://raw.githubusercontent.com/wiki/myMartek/avp-play/On-the-Vision-Pro.md) [3](https://raw.githubusercontent.com/wiki/myMartek/avp-play/Help-and-FAQ.md)
- **Linked challenges:** `pairs_with` `ch_quest_frame_budget_stale_frames`: Quest budgets for comparison.; `pairs_with` `ch_ios_compat_mode_review_devices`: Vision Pro review devices.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.66.

### VR hands and view lag behind real motion even at full frame rate (`ch_vr_late_latching_latency`)
- **Symptom:** Motion-to-photon latency feels high although the app holds its frame rate, especially for held controllers.
- **Fix:** Enable late latching where available so head and controller poses are sampled at the end of the render thread, and measure the saving with the runtime prediction latency.
- **Concrete settings & micro-insights:**
  - Meta late latching docs: removes up to 1 additional frame of latency in head and controller poses; poses are sampled at the end of the render thread and every uniform derived from a head or controller pose is rewritten.
  - Requires Multi-View and the Vulkan API on Quest.
  - With Phase Sync, a simple app taking 1 ms on the main thread and 3 ms on the render thread gains only 4 ms from late latching; the docs still recommend using both.
  - Meta's example compares the VrApi Prd (Prediction Latency) value: 35 ms with late latching versus 45 ms without saves 10 ms.
  - Late-latched rendering can use poses gameplay has not processed, so a head or hand can pass through a wall for a frame even though gameplay collision stops it.
  - OptoFidelity measured angular motion-to-photon latency and reported HTC at about 4 ms, with Quest Pro, Quest 3 and Vision Pro performing well; per-device medians are only in a chart image, so they are not quoted.
- **Trade-off:** Late latching lowers visual latency but decouples rendered poses from gameplay poses for a frame.
- **Sources:** [1](https://developers.meta.com/vr/documentation/unity/enable-late-latching/) [2](https://www.optofidelity.com/insights/blogs/apple-vision-pro-bencmark-test-2.-angular-motion-to-photon-latency-in-vr)
- **Linked challenges:** `pairs_with` `ch_vr_stale_frame_latency_modes`: Pipeline latency modes.; `pairs_with` `ch_vr_openxr_frame_loop`: Frame loop timing.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.66.

### VR gameplay latency grows from threading or extra latency modes (`ch_vr_stale_frame_latency_modes`)
- **Symptom:** A VR game runs at full frame rate but controls and world feel delayed, or latency spikes for several frames after a GPU overrun.
- **Fix:** Count pipeline stages between gameplay pose sampling and display, avoid extra render threads unless needed, and keep GPU time within budget to avoid multi-frame latency spikes.
- **Concrete settings & micro-insights:**
  - Meta gameplay latency article (2019): the lowest-latency single-thread loop needs CPU + GPU within one frame, 13.89 ms at 72 Hz or 16.67 ms at 60 Hz.
  - Extra Latency Mode always uses the frame submitted for the previous frame, trading one frame of latency for full-frame CPU and GPU use; Unity and UE4 force it on by default.
  - Multithreaded rendering adds one frame of latency between gameplay logic and the rendered frame.
  - UE4 RHIThread adds one more frame that late latching does not mitigate, because late latching stays on the render thread; total latency can be well over 50 ms.
  - If the GPU runs past the next virtual VSync, at least 3 high-latency frames are presented before recovery; the number of stale frames matters more than frame rate, because stale frames can occur at full frame rate.
  - Meta 2015 late-latching post: on a modern Windows machine the graphics pipeline can add up to three frames of latency; in its 100 Hz example, pose sampled at 0 ms and displayed at 30 ms is 30 ms of latency.
- **Trade-off:** Extra latency and threads raise throughput and stability but add frames of delay that players feel in VR.
- **Sources:** [1](https://developers.meta.com/horizon/blog/understanding-gameplay-latency-for-oculus-quest-oculus-go-and-gear-vr/) [2](https://developers.meta.com/horizon/blog/optimizing-vr-graphics-with-late-latching/)
- **Linked challenges:** `pairs_with` `ch_vr_late_latching_latency`: Late latching mitigation.; `pairs_with` `ch_quest_frame_budget_stale_frames`: Frame budget.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.64.

### Wave 5 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Swing gates from shipped or widely used VR melee: Vivecraft 2.5 m/s at a 0.3 m tip offset, averaged over 0.33 s in room coordinates; BC2VR enters slash tracking at 0.38 m/s and re-arms after 90 ms.
- Judge swing quality by planarity and blade alignment (Ilysia: base and tip sampled every 0.05 s, last 5 samples).
- Sweep fast swings: Vivecraft subdivides by rotation in steps of at most 22.5 degrees, up to 8 points.
- Hand-tracked punches: fist gate at 1.5 cm fingertip-to-wrist distance; best detection 2.8-8.4 m/s; hooks and uppercuts classify worse than jabs and crosses.
- Godot XR Tools defaults: teleport max_slope 20 degrees, vignette inner radius 0.35 at 20 deg/s or 10 m/s, snap turn 20 degrees with 0.2 s repeat delay.
- Preferred teleport fade about 0.3 s in a 9-person pre-study.
- Quest frame budgets 13.9/11.1/8.3 ms at 72/90/120 Hz; Vision Pro targets 90 FPS and may halve under thermal pressure.
- Late latching saves up to one frame (Meta example 45 ms to 35 ms); Extra Latency Mode, multithreaded rendering and RHIThread each add latency.
- WebXR immersive sessions need transient user activation and the xr-spatial-tracking permissions policy, including in iframes.
- AVP Play: MIT tool that translates owned Quest/Steam Android builds for Vision Pro; free Apple signing lasts 7 days; PS VR2 Sense Create+Options held one second opens its menu; store-terms permission is left to the user.

### Wave 8 challenge nodes (9)

Merged from the Wave 8 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### VR controllers stop tracking after the action map is edited because the controller node still points at a pose action that no longer exists (`fm_xr_pose_action_name_mismatch`)
- **Symptom:** My VR controllers disappeared or froze after I changed the controls.
- **Failure class:** input_platform
- **Root cause:** Tracking poses are looked up by action name; a node that references a pose name missing from the action map receives no pose and silently stops tracking.
- **Fix:** Make each controller node's pose selection match an existing pose action name in the XR action map, and check it after editing the map.
- **Signals:** You no longer have a pose called default_pose
- **Versions:** not version-specific in the source
- **Self-check (static):** For each XR controller node, read its pose selection and resolve default to default_pose; confirm a pose action with that name exists in the XR action map. Pass when: Every controller node references an existing pose action.
- **Concrete settings & micro-insights:**
  - Godot forum, controller stopped working after setting up an action map (Godot 4.3, Quest 2 over Linux): the accepted answer says there was no longer a pose called default_pose, so the default selection no longer worked; the pose action was named pose, and setting the XRController3D Pose to pose fixed it.
- **Trade-off:** Default names are convenient until the map is customized.
- **Sources:** [1](https://forum.godotengine.org/t/my-controller-stopped-working-after-setting-up-an-action-map/93329.json)
- **Evidence prior:** single practitioner report, validity 0.74, novelty 0.75.

### VR controller buttons do nothing because the game reads them through the normal input map instead of the XR action map (`fm_xr_input_read_through_flat_input_api`)
- **Symptom:** I can see my VR controllers move, but pressing their buttons does nothing.
- **Failure class:** input_platform
- **Root cause:** XR runtimes deliver controller input through an action system separate from keyboard, mouse and gamepad input, so polling the flat input API never sees VR buttons.
- **Fix:** Define VR actions in the OpenXR action map with bindings for each interaction profile, and read them with the XR controller node's action methods instead of the standard Input API.
- **Signals:** cant seem to detect any input from any of the buttons; XR input system is separate from Godots traditional input system
- **Versions:** not version-specific in the source
- **Self-check (static):** Find VR button reads that use Input.is_action_* or _input for controller buttons; check the OpenXR action map defines those actions and controller nodes read them. Pass when: VR button actions are defined in the XR action map and read through XR controller nodes.
- **Concrete settings & micro-insights:**
  - Godot forum, not detecting Index controller input (Godot 4.5.1, SteamVR): controllers tracked but no button input arrived via _input or the Input detector; the reply explains the XR input system is separate from Godot's traditional input system because of OpenXR action map requirements, and actions are read on the XRController3D node.
  - Godot forum, SteamVR not tracking controllers: a maintainer noted SteamVR pauses controller tracking when the headset is not worn and while the Valve menu is open, and that the game must have focus; useful to rule out before debugging bindings.
- **Trade-off:** Separate XR actions need per-profile bindings but work across runtimes.
- **Sources:** [1](https://forum.godotengine.org/t/godot-not-detecting-index-controller-input/128663.json) [2](https://forum.godotengine.org/t/godot-xr-steamvr-not-tracking-controllers/140071.json)
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.7.

### VR controllers or hands seem missing or unresponsive because the input source is a different kind than the code expects, or its visuals were never added (`fm_xr_input_source_kind_lacks_expected_pose_or_axis`)
- **Symptom:** My VR controllers or hands don't show up, or the thumbstick does nothing.
- **Failure class:** input_platform
- **Root cause:** XR input sources differ in kind: hands, controllers and transient pointers expose different poses and axes, and visuals are the app's responsibility, so code written for one kind fails silently on another.
- **Fix:** Add controller/hand visuals before the session starts and host models locally if the CDN is unreachable; read joint poses for hands instead of grip poses; guard thumbstick reads for input sources without axes.
- **Signals:** getPosition() and getRotation() return null for a hand; Reading a thumbstick gives undefined; XrControllers was added during the session
- **Versions:** not version-specific in the source
- **Self-check (static):** Check the XR rig adds controller visuals before session start; check hand pose reads use joints; check thumbstick reads guard missing axes; check menu interactions disable select-teleport. Pass when: Each input source kind has a valid pose source, guarded axes, and visuals.
- **Concrete settings & micro-insights:**
  - PlayCanvas XR troubleshooting: no controllers or hands are drawn because the engine reports poses but does not draw models; add the XrControllers script, which loads models from a CDN unless basePath hosts them; XrControllers added during the session only draws input sources added after it starts.
  - Same page: getPosition() and getRotation() return null for a hand because tracked hands have no grip pose; use joint poses such as the wrist. Reading a thumbstick gives undefined when the input source is a hand or a controller without a thumbstick; check axes length or use ?? 0.
  - Same page: selecting a button or menu item also teleports the user because XrNavigation teleports at the end of every select on valid ground; turn teleporting off while a menu is open or a ray points at the interface.
- **Trade-off:** Handling hands and controllers separately adds branches but avoids null poses.
- **Sources:** [1](https://developer.playcanvas.com/user-manual/xr/troubleshooting/)
- **Linked challenges:** `same_root_cause` `ch_webxr_hand_tracking_feature_request`: Hand input sources differ from controllers.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### Hand tracking throws an error on one headset browser because that runtime does not expose the session's enabled features list (`fm_webxr_runtime_missing_session_feature_list`)
- **Symptom:** On my Vision Pro the VR scene breaks when hands should appear.
- **Failure class:** input_platform
- **Root cause:** WebXR runtimes differ in which optional session properties they expose; engine code that assumes a property exists throws on runtimes that omit it.
- **Fix:** Upgrade to an engine version that tolerates a missing enabledFeatures list, and feature-detect optional XR capabilities instead of assuming the list exists.
- **Signals:** undefined is not an object (evaluating 'this._xrSessionManager.session.enabledFeatures.indexOf')
- **Versions:** Babylon.js before 6.41.1 on Vision Pro Safari
- **Self-check (static):** Check the Babylon.js version is at least the fixed release, and scan XR setup for direct reads of session.enabledFeatures without a fallback. Pass when: Engine version includes the fix or reads are guarded.
- **Concrete settings & micro-insights:**
  - Babylon forum, WebXR hand tracking error on Safari/Vision Pro: error "undefined is not an object (evaluating 'this._xrSessionManager.session.enabledFeatures.indexOf')"; maintainers linked a fix for Vision OS missing enabledFeatures, and reporters confirmed it worked in Babylon 6.41.1.
  - Same thread: on early visionOS, pinch did not fire selectstart/selectend and the ray came from the centre of the hand; select events were reported working in a visionOS 1.1 beta.
- **Trade-off:** Feature detection adds code paths but avoids runtime-specific crashes.
- **Sources:** [1](https://forum.babylonjs.com/t/webxr-hand-tracking-error-on-safari-vision-pro/47849.json)
- **Linked challenges:** `same_root_cause` `fm_visionos_hand_tracking_session_stall`: visionOS WebXR differences.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.6.

### In WebXR AR on a phone, one tap produces two pointer-up events (`fm_webxr_pointer_release_emitted_twice`)
- **Symptom:** One tap in AR selects or toggles twice.
- **Failure class:** input_platform
- **Root cause:** When release events are synthesized per input source, multiple sources produce multiple releases for one user action.
- **Fix:** Upgrade to a Babylon.js version with the XR pointer-up fix, or ignore a second pointer-up that arrives for the same tap.
- **Signals:** Pointer up Event fire twice in WebXR(ar) mode
- **Versions:** Babylon.js 5.0 WebXR AR
- **Self-check (runtime):** In an XR AR session test, send one tap and count pointer-up callbacks. Pass when: One tap produces one pointer-up.
- **Concrete settings & micro-insights:**
  - Babylon forum, WebXR pointer up event trigger twice on one single touch: a maintainer explained it happens because pointer up is emulated both when a controller is detached and in AR there are two of them; the first PR stopped the double event but broke mesh selection in XR, and the accepted follow-up PR returns the pick when it exists.
- **Trade-off:** Deduplicating releases can drop legitimate picks if done too broadly.
- **Sources:** [1](https://forum.babylonjs.com/t/webxr-pointer-up-event-trigger-twice-on-one-single-touch/29370.json)
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.6.

### A PC VR game cannot start its OpenXR session because no OpenXR runtime is active, the wrong runtime is active, or an environment variable overrides the chosen runtime (`fm_openxr_runtime_selection_missing_or_overridden`)
- **Symptom:** I put on the VR headset and start the game, but VR never starts, or it tries to use the wrong VR software.
- **Failure class:** build_publish_toolchain
- **Root cause:** The OpenXR loader finds its runtime through system configuration that an environment variable can override, so a missing, wrong or stale runtime selection fails before a session exists, and the error names the loader rather than the setting.
- **Fix:** Check which OpenXR runtime is active and set the runtime that matches the headset. Look for an XR_RUNTIME_JSON environment variable, which takes precedence over the system setting and can point to a missing or wrong runtime; clear it if it is stale. If the headset is supported but temporarily unavailable, retry briefly instead of failing at once.
- **Signals:** failed to determine active runtime file path; failed to load a runtime; Failed to find default runtime; XR_ERROR_FORM_FACTOR_UNAVAILABLE; XR_RUNTIME_JSON
  - Variant (godot, Godot 4.0 beta 13): Set the active OpenXR runtime in the headset software (for example SteamVR) before launching.
  - Variant (unreal): Delete a stale XR_RUNTIME_JSON environment variable and restart, then select the runtime that matches the headset connection.
- **Self-check (log):** Read the XR_RUNTIME_JSON environment variable and the active runtime setting, confirm the referenced runtime manifest file exists, and scan the startup log for runtime loader failures and XR_ERROR_FORM_FACTOR_UNAVAILABLE. Pass when: No stale runtime override is set, the active runtime manifest exists, and the startup log shows no runtime loader failure.
- **Concrete settings & micro-insights:**
  - Godot issue 71712 (Godot 4.0 beta 13, Linux): the log showed 'RuntimeManifestFile::FindManifestFiles - failed to determine active runtime file path for this environment', 'failed to load a runtime' and 'OpenXR: Failed to enumerate number of extension properties'; setting the current XR runtime in SteamVR made it work on desktop through ALVR.
  - VREX OpenXR troubleshooting: causes include the active runtime not set or the wrong runtime selected, runtime software not installed, and multiple VR systems installed with the wrong one active; on Windows the active runtime is the ActiveRuntime value under the Khronos OpenXR registry key.
  - UEVR issue 78 (gitmemories mirror): 'Could not create openxr system: XR_ERROR_FORM_FACTOR_UNAVAILABLE' was resolved when the reporter deleted a stale XR_RUNTIME_JSON environment variable and rebooted; a comment notes this variable takes precedence over the registry and can fool tools that display the selected runtime.
  - Same thread: a reporter quotes the OpenXR reference that XR_ERROR_FORM_FACTOR_UNAVAILABLE means the form factor is supported but temporarily unavailable and the application may retry xrGetSystem.
- **Trade-off:** Changing the system runtime affects other VR apps, so prefer clearing a stale override first.
- **Sources:** [1](https://gitmemories.com/godotengine/godot/issues/71712) [2](https://www.vrex.academy/v2/troubleshooting/openxr/) [3](https://gitmemories.com/praydog/UEVR/issues/78)
- **Linked challenges:** `same_root_cause` `ch_godot_openxr_pico_loader_runtime`: Both are OpenXR startup failures caused by runtime or loader selection.; `same_root_cause` `ch_godot_openxr_optional_extension_fallback`: Both fail during OpenXR initialization.; `pairs_with` `fm_webxr_runtime_missing_session_feature_list`: XR behaviour depends on the runtime in use.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.7.

### A standalone VR headset build installs but shows a black screen or never enters VR because the Android manifest lacks the headset's required entries or the export is not in XR mode (`fm_standalone_xr_export_manifest_missing_device_or_mode`)
- **Symptom:** My VR game installs on the headset, but I only see a black screen with a loading symbol.
- **Failure class:** build_publish_toolchain
- **Root cause:** A standalone headset decides how to launch an app from manifest metadata written at export; if the export path omits the XR mode or the headset entries, the package installs as a flat or unsupported app and never starts the VR session.
- **Fix:** Export standalone headset builds with the XR mode and vendor plugin or loader that writes the headset manifest entries, keep those entries when editing the manifest, and check the merged manifest of the built package for the headset's supported-devices entry and VR intent categories.
- **Signals:** com.oculus.supportedDevices; black screen
  - Variant (godot, Godot 4.0 beta; later handled by loader and vendors plugins): Use the OpenXR loaders or vendors plugin for Quest export and make sure the manifest lists the target headset.
- **Self-check (build):** Unpack the built headset package manifest and check for the vendor supported-devices metadata and VR launch category, and check the export preset for XR mode OpenXR. Pass when: The built manifest contains the headset metadata and VR category, and the export preset uses OpenXR mode.
- **Concrete settings & micro-insights:**
  - Godot issue 71712 (Godot 4.0 beta 13, Quest 2): the standalone APK showed an entirely black screen with a three-point loading animation.
  - Same thread: the reporter changed the Meta plugin manifest so the supportedDevices value included the newer headset, and the app then worked; a maintainer confirmed exporting to Quest was the manifest issue and that manually editing the manifest was the way to approach it for now.
  - Android XR for Godot setup docs: configure the XR mode to OpenXR in the export and install the Godot OpenXR Vendors plugin (version 5.1 or higher in that guide).
- **Trade-off:** Hand-edited manifests can be overwritten when the export plugin updates, so recheck after plugin upgrades.
- **Sources:** [1](https://gitmemories.com/godotengine/godot/issues/71712) [2](https://developer.android.com/develop/xr/godot/setup)
- **Linked challenges:** `same_root_cause` `ch_godot_openxr_vendors_install_path`: Both involve the Godot OpenXR vendor plugin setup.; `pairs_with` `fm_xr_input_read_through_flat_input_api`: XR export and input both depend on XR-specific configuration.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.76, novelty 0.62.

### Quest headset-camera capture fails to start or breaks after an OS update because camera permission or camera resolution handling is wrong (`fm_quest_passthrough_camera_permission_resolution_change`)
- **Symptom:** Starting the headset camera throws an exception, no camera texture arrives, or capture-to-world mapping is offset after an OS update.
- **Failure class:** rendering_animation
- **Root cause:** Headset camera access is gated by permission and passthrough state, and the set of camera resolutions grows with OS updates. Code that assumes a granted permission or a fixed image size fails when either changes.
- **Fix:** Request the camera permission before starting any camera session and declare the headset camera feature and permission in the manifest. Do not auto-select the highest resolution: pick a tested resolution or aspect ratio from GetSupportedResolutions and read CurrentResolution after start, because the delivered resolution can differ from the request. Use the camera intrinsics and extrinsics from the API instead of assuming the camera image matches the passthrough view.
- **Signals:** Exception; CurrentResolution; RequestedResolution; horizonos.permission.HEADSET_CAMERA
- **Versions:** Horizon OS v74+ for the API; 1280x1280 from v83; 1728x1728 and GetFrameMetadata from v209.
- **Self-check (static):** Grep the capture code for camera start calls and confirm a permission request and grant callback run first; grep the manifest for the headset camera feature and permission; flag any code that selects max(supported resolutions) or hard-codes width and height; confirm CurrentResolution (or the delivered size) drives intrinsics scaling. Pass when: Permission is requested before the camera starts, the manifest declares headset camera access, and no code assumes the highest or a hard-coded resolution.
- **Concrete settings & micro-insights:**
  - Meta PCA overview: Horizon OS v74 or later on Quest 3, Quest 3S and Meta VR Glasses; needs android.permission.CAMERA or horizonos.permission.HEADSET_CAMERA, and passthrough must be enabled.
  - Resolution history: 1280x960 originally; 1280x1280 added in v83 (wider vertical field of view, still not the whole passthrough view); 1728x1728 added in v209 on Quest 3 and 3S.
  - Meta pitfall: apps that automatically select the highest available resolution may break when new resolutions arrive; pick a concrete tested resolution such as 1280x960, or filter by aspect ratio.
  - Unity MRUK PassthroughCameraAccess: if RequestedResolution is unsupported it picks the first smaller resolution with the same aspect ratio, then the first smaller resolution, then the smallest; CurrentResolution may differ from RequestedResolution.
  - Intrinsics exposed: FocalLength, PrincipalPoint, SensorResolution, LensOffset. From v209, GetFrameMetadata(image Timestamp) can return null because metadata may arrive after the image; retry later with the same saved timestamp.
  - Spatial Scanner CameraController sample (repository marked deprecated): starting a session before permission is granted throws an exception; manifest needs horizonos.feature.HEADSET_CAMERA and horizonos.permission.HEADSET_CAMERA.
  - Known issue: RGB channels may be flipped after the first install following an OS flash; a reboot fixes it.
  - Quest 3/3S performance figures from Meta: 20-40 ms latency, about 1-2% GPU per streamed camera, about 45 MB memory, 60 Hz, YUV420.
  - Depth API (Quest 3/3S/VR Glasses) gives unreliable depth closer than about 0.2 m, so close-range scans cannot lean on headset depth.
- **Trade-off:** A fixed tested resolution is robust but may be lower than the newest option; dynamic selection gets more detail but must handle aspect-ratio changes.
- **Sources:** [1](https://developers.meta.com/vr/documentation/unity/unity-pca-overview/) [2](https://developers.meta.com/vr/documentation/unity/unity-pca-documentation/) [3](https://developers.meta.com/vr/documentation/android-apps/spatial-sdk/spatial-sdk-scanner-api/) [4](https://developers.meta.com/horizon/documentation/unity/unity-depthapi-overview/)
- **Linked challenges:** `pairs_with` `fm_xr_camera_fov_latency_black_frame`: Android XR camera access has its own permission and projection pitfalls.; `pairs_with` `fm_standalone_xr_export_manifest_missing_device_or_mode`: Standalone headset builds need the right manifest declarations.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.8.

### Android XR camera capture is misaligned, laggy or black because camera field of view, processing delay or passthrough recording limits are ignored (`fm_xr_camera_fov_latency_black_frame`)
- **Symptom:** Captured camera imagery does not line up with what the user sees, passthrough feels delayed, or camera frames are black.
- **Failure class:** rendering_animation
- **Root cause:** XR camera frames live in the camera's own projection and timing, not the display's. Treating them as ordinary 2D camera images, or adding processing delay, misaligns or delays the view.
- **Fix:** Use the spatial SDK projection matrices and the head pose for the current camera frame instead of computing aspect ratios by hand. Keep camera processing off the main thread and under about 20 ms of added viewfinder delay; share frames with the GPU through hardware buffers. Check whether recording the passthrough layer is supported before relying on captured frames, and handle a black frame.
- **Signals:** black frame; Session.isRecordingSupported
- **Versions:** Android XR camera guidance as published on developer.android.com; glasses guidance targets intelligent eyewear.
- **Self-check (runtime):** Log the camera frame timestamp against the rendered pose time and measure added viewfinder delay; compare projected feature points from the SDK projection matrix with the displayed passthrough; count black frames after starting capture. Pass when: Added viewfinder delay stays at or under 20 ms, projected points land on the matching real features, and no captured frame is entirely black.
- **Concrete settings & micro-insights:**
  - Android XR camera skill: on XR devices standard CameraX implementations are often restricted or insufficient; use spatial SDKs (ARCore, OpenXR, OEM SDKs).
  - Same page: the camera FOV possibly does not match the display FOV; use the SDK projection matrices instead of calculating aspect ratios manually.
  - Same page: any processing that delays the viewfinder by more than 20 ms causes user sickness; do not process images on the main thread.
  - Same page: some XR devices return a black frame if you attempt to record the passthrough layer; check Session.isRecordingSupported.
  - Android XR glasses camera docs (intelligent eyewear, not headsets): use a per-device LifecycleCameraProvider rather than the ProcessCameraProvider singleton, which breaks across reconnects; the camera can disappear during thermal mitigation; the glasses pipeline allows a single active stream.
  - Android XR permissions docs: glasses permissions must be requested at runtime through ProjectedActivityCompat.requestPermissions even when the phone already holds CAMERA.
- **Trade-off:** Hardware buffers and SDK projections add platform-specific code but avoid copies and alignment errors.
- **Sources:** [1](https://developer.android.com/agents/skills/camera/camerax/references/xr) [2](https://developer.android.com/develop/xr/jetpack-xr-sdk/glasses/camera) [3](https://developer.android.com/develop/xr/jetpack-xr-sdk/request-hardware-permissions)
- **Linked challenges:** `pairs_with` `fm_quest_passthrough_camera_permission_resolution_change`: Quest passthrough camera access has parallel permission and resolution pitfalls.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.78.

### Wave 8 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Godot XR input is separate from the InputMap; read actions on XRController3D.
- PlayCanvas tracked hands have no grip pose; getPosition() returns null.
- XR_RUNTIME_JSON overrides the active OpenXR runtime and can be stale.
- Quest Passthrough Camera API: request permission first; do not auto-pick the highest resolution (1280x960, 1280x1280 from v83, 1728x1728 from v209); read CurrentResolution.
- Android XR: camera FOV may differ from display FOV; viewfinder delay over 20 ms causes sickness.

### Wave 9 challenge nodes (3)

Merged from the Wave 9 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A Quest build is rejected by the store because the manifest lost the focus-aware metadata entry (`fm_quest_build_missing_focus_aware_manifest_entry`)
- **Symptom:** My VR game was rejected by the store even though it runs on the headset.
- **Failure class:** build_publish_toolchain
- **Root cause:** Store acceptance can depend on a manifest metadata flag written by the engine's build step, so replacing or editing the manifest can silently remove a required entry.
- **Fix:** Keep the focus-aware metadata entry that the Quest build adds to the manifest activity. If the project uses a custom Android manifest, make sure the entry is still present, and check the merged manifest of the built APK before submission.
- **Signals:** com.oculus.vr.focusaware; Focus Aware (Required)
  - Variant (unity): Keep the generated com.oculus.vr.focusaware metadata in the activity; if using a custom manifest, merge it back and verify the built APK.
- **Self-check (build):** Unpack or inspect the built Quest APK's merged AndroidManifest.xml and check the activity contains com.oculus.vr.focusaware with value true. Pass when: The merged manifest activity contains the focus-aware metadata entry set to true.
- **Concrete settings & micro-insights:**
  - Meta focus awareness docs (Unity, updated November 2026): all apps must be focus aware for Meta Horizon Store to accept them; Horizon OS treats the app as focus aware, so it does not need to be enabled.
  - Same docs: when targeting Meta Quest, the build adds <meta-data android:name="com.oculus.vr.focusaware" android:value="true"/> to the activity element of the Android manifest; do not add it yourself, but keep it, because the store rejects app builds without it.
  - Meta lifecycle docs: apps are required to handle lifecycle events to release on the Horizon Store because of VRC.Quest.Functional.2 and VRC.Quest.Input.4.
- **Trade-off:** Custom manifests are useful for permissions, but every manual edit risks dropping entries the store checks.
- **Sources:** [1](https://developers.meta.com/vr/documentation/unity/unity-focus-awareness/) [2](https://developers.meta.com/vr/documentation/unity/unity-lifecycle/)
- **Linked challenges:** `same_root_cause` `fm_standalone_xr_export_manifest_missing_device_or_mode`: Both are standalone headset failures caused by missing entries in the Android manifest.; `pairs_with` `ch_quest_functional_vrc_failures`: Focus handling also has runtime requirements when system UI overlays the app.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.72.

### A grabbed VR object will not drop when the player opens their hand or releases the pinch (`fm_sticky_grab_blocks_normal_release`)
- **Symptom:** In VR I open my hand to drop or throw something, but it stays stuck to my hand.
- **Failure class:** input_platform
- **Root cause:** A hold mode that keeps an object attached until code releases it overrides the gesture release path, so the normal release gesture no longer ends the grab.
- **Fix:** Use grab stickiness only for objects meant to stay in the hand until a game action releases them. For normal objects, leave stickiness off so releasing the grab gesture drops the object. To release a sticky object, call ReleaseStickyGrabbable() on the grabber holding it from the intended game action.
- **Signals:** Opening the hand or releasing the pinch gesture does not drop the object; grab stickiness
  - Variant (unreal): Disable grab stickiness for droppable objects; for sticky tools, call ReleaseStickyGrabbable() on the holding IsdkGrabber from the release action.
- **Self-check (runtime):** List grabbable objects and whether grab stickiness is enabled. For each non-sticky object, simulate grab then release gesture and check it detaches. For sticky objects, check that a release action calls the sticky release. Pass when: Every object meant to be dropped detaches on the release gesture, and every sticky object has a reachable release action.
- **Concrete settings & micro-insights:**
  - Meta Unreal grab interactions docs: by default a grabbed object is released when the user opens their hand or releases the grab gesture; grab stickiness overrides this so the object remains attached until explicitly released through code, useful for tools or weapons.
  - Same docs: with stickiness, opening the hand or releasing the pinch gesture does not drop the object; call ReleaseStickyGrabbable() on the IsdkGrabber holding it.
  - Same docs: throwing takes the momentum at release into account and enables physical simulation after release; enable it with Is Throwable on the grab transformer or an IsdkThrowable component whose TrackedComponent points to the tracked scene component.
- **Trade-off:** Stickiness prevents accidental drops of tools but removes the natural release, so it needs an explicit release action.
- **Sources:** [1](https://developers.meta.com/horizon/documentation/unreal/unreal-isdk-grab-interactions/)
- **Linked challenges:** `same_root_cause` `ch_vr_grab_interactable_setup_requirements`: Both leave a VR object not behaving as the player expects when grabbing or releasing.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.76.

### VR grab or hand grab stops detecting objects when physics is simulated manually (`fm_manual_physics_simulation_skips_grab_overlap_update`)
- **Symptom:** In VR my hand goes into an object but grabbing does nothing, even though the object is right there.
- **Failure class:** input_platform
- **Root cause:** Interaction detection that relies on physics trigger overlaps is refreshed by the automatic physics step; when physics is stepped manually, the overlap map goes stale unless it is refreshed explicitly.
- **Fix:** If the project simulates physics manually (Physics.autoSimulation false), call InteractableTriggerBroadcaster.ForceGlobalUpdateTriggers after each manual physics step so the trigger overlap mapping used by grabs is updated.
- **Signals:** Physics.autoSimulation is set to false; ForceGlobalUpdateTriggers
  - Variant (unity): After each Physics.Simulate call, call InteractableTriggerBroadcaster.ForceGlobalUpdateTriggers.
- **Self-check (static):** Check whether the project sets Physics.autoSimulation to false or calls Physics.Simulate. If so, check that InteractableTriggerBroadcaster.ForceGlobalUpdateTriggers is called after each manual simulation when Meta Interaction SDK grabs are used. Pass when: Either physics auto-simulation is on, or every manual physics step is followed by a trigger overlap refresh.
- **Concrete settings & micro-insights:**
  - Meta Interaction SDK physics components docs: if Physics.autoSimulation is set to false, you may need to manually trigger Physics updates for some interactions like Grab and HandGrab that utilize CollisionInteractionRegistry; after each manual physics step, call InteractableTriggerBroadcaster.ForceGlobalUpdateTriggers to update the trigger overlap mapping.
  - Same docs: PhysicsGrabbable makes the object kinematic during a grab and can apply a velocity when released; the associated interactable must reference the Physics Grabbable.
- **Trade-off:** Forcing trigger updates after every manual step adds a small cost but keeps grab detection in sync with physics.
- **Sources:** [1](https://developers.meta.com/vr/documentation/unity/unity-isdk-using-with-physics/)
- **Linked challenges:** `same_root_cause` `ch_vr_grab_interactable_setup_requirements`: Both make a VR object impossible to grab, for different reasons.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.8.

### Wave 9 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Check the built Quest APK manifest keeps the focus-aware metadata entry.
- Check grab stickiness when VR objects will not drop, and refresh interaction triggers after manual physics steps.
- Passthrough needs alpha preserved through HDR and post-processing, not only a transparent clear.

### Wave 12 challenge nodes (8)

Merged from the Wave 12 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### VR left and right controllers get swapped or mixed up because the game picks them by their position in the tracked-device list (`fm_vr_controller_hand_assumed_from_device_index`)
- **Symptom:** My VR game sometimes treats the left controller as the right one, or loses track of which hand holds which controller.
- **Failure class:** input_platform
- **Root cause:** Tracked-device indices are allocation slots, not identities. Only a role reported by the runtime says which hand a controller belongs to, so code that maps a fixed index to a hand breaks whenever the runtime assigns slots differently.
- **Fix:** Do not identify controllers by their index in the device list, because only the headset has a fixed slot and controller indices can be assigned in any order. Ask the runtime for each device's hand role, for example the OpenVR controller role property (left hand or right hand), or use the engine's left and right hand device lookup, and re-check the role when devices connect or are swapped.
- **Signals:** controllerRole; Prop_ControllerRoleHint_Int32; SteamVR_Controller.DeviceRelation.Rightmost
- **Versions:** Reported with the SteamVR Unity plugin and OpenVR on a Vive devkit (2016); the role-property approach is the general OpenVR mechanism.
- **Self-check (runtime):** Log each tracked device index with its reported hand role at startup and after every controller connect or disconnect, and compare with which hand holds it. Swap the controllers between hands and reconnect them. Pass when: Each controller's input is attributed to the hand the runtime reports for it, across reconnects and restarts.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 125580 (2016, Unity with a Vive devkit, accepted answer): the headset always took the first slot in the tracked-device list, while the controllers were assigned to the remaining slots in no fixed order.
  - Accepted answer, OpenVR route: loop over tracked devices and read the controller role hint property, then branch on the right-hand and left-hand role values.
  - Accepted answer, Unity SteamVR route: for hands relative to the headset, look up the rightmost and leftmost device indices through the SteamVR controller helper and read input from those devices.
- **Trade-off:** Role hints follow the runtime's idea of each hand, which can lag briefly after a controller reconnects; relative leftmost/rightmost lookups follow where the controllers are, which can flip if the player crosses their hands.
- **Sources:** [1](https://gamedev.stackexchange.com/q/125580)
- **Linked challenges:** `same_root_cause` `fm_xr_input_read_through_flat_input_api`: Both come from reading VR controller state through the wrong identity or API.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A VR game misses the player putting on or taking off the headset because the SteamVR dashboard swallows the proximity sensor events (`fm_steamvr_proximity_events_swallowed_by_dashboard`)
- **Symptom:** The game should pause when I take the headset off, but sometimes it never notices, especially if the SteamVR menu was open.
- **Failure class:** input_platform
- **Root cause:** Edge-triggered input events are delivered to whichever layer currently owns input. When a system overlay is open, it consumes the event, so game logic that depends on the event never runs; level-triggered polling reads the state regardless of who received the event.
- **Fix:** Read the headset proximity sensor by polling its current state every frame instead of waiting for press and release events. If the SteamVR dashboard is open when the headset is put on or taken off, the one-off events are consumed by the dashboard and never reach the game, while the polled state stays correct. Read the sensor from the Any input source, because the headset sensors are reported there.
- **Signals:** Proximity_Sensor; SteamVR_Input_Sources.Any; dashboard
- **Versions:** SteamVR input actions API in Unity.
- **Self-check (runtime):** Open the SteamVR dashboard, take the headset off and put it back on, then close the dashboard. Repeat without the dashboard. Pass when: The game's headset-worn state matches the sensor after every change, including changes made while the dashboard was open.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 141414 (Unity, SteamVR input actions, accepted answer): the proximity sensor can drive pause or restart when the headset is worn or removed.
  - Accepted answer: it polls the proximity action state each Update instead of using OnDown and OnUp events, because those events are eaten by the dashboard when it is open and never reach Unity code (linked to ValveSoftware/openvr issue 628).
  - Accepted answer: the input source must be Any, since there is no headset entry and the headset sensors are reported under the Any hand.
- **Trade-off:** Polling costs a cheap state read every frame, but it cannot miss a change that happened while another overlay owned the events.
- **Sources:** [1](https://gamedev.stackexchange.com/q/141414)
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A camera created at runtime in a SteamVR scene ignores its own position and follows the headset, because SteamVR tracks every camera by default (`fm_steamvr_tracks_every_camera_by_default`)
- **Symptom:** I added a second camera, like a mirror, security monitor or spectator view, but it moves with my head instead of staying where I placed it.
- **Failure class:** rendering_animation
- **Root cause:** A VR integration that takes over every camera by default will also take over cameras meant for other views. Secondary cameras need an explicit opt-out from head tracking.
- **Fix:** SteamVR starts tracking all cameras automatically. For any camera that should not follow the headset, set its Target Eye (stereoTargetEye) to None, both on cameras created from code and on cameras placed in the editor.
- **Signals:** stereoTargetEye; StereoTargetEyeMask.None; Target Eye
- **Versions:** Unity SteamVR plugin.
- **Self-check (runtime):** List every Camera in VR scenes and record its stereoTargetEye. Move the headset and check that cameras meant for mirrors, monitors or spectators keep their placed transform. Pass when: Only the player eye camera follows the headset; every secondary camera keeps its own position and rotation.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 160706 (Unity, SteamVR package, accepted answer): cameras created dynamically appeared locked in position.
  - Accepted answer: SteamVR tracks all cameras by default; the controlling property is stereoTargetEye on the Camera, shown as Target Eye in the Inspector, and setting it to StereoTargetEyeMask.None stops tracking.
  - Accepted answer: the same Inspector setting must be changed for cameras added through the editor if they should not be tracked.
- **Trade-off:** Setting Target Eye to None also stops stereo rendering for that camera, which is what a monitor or mirror view wants.
- **Sources:** [1](https://gamedev.stackexchange.com/q/160706)
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Effects that rebuild world positions from the depth buffer land in the wrong place in VR because each eye uses a skewed frustum (`fm_vr_depth_reconstruction_assumes_symmetric_frustum`)
- **Symptom:** My depth-based effect, like a decal or fog, looks right on a monitor but is shifted or skewed when I wear the headset.
- **Failure class:** rendering_animation
- **Root cause:** Depth reconstruction from screen coordinates assumes the projection is centered and symmetric. Stereo VR projections are off-axis per eye, so the same screen coordinate maps to a different ray, and positions rebuilt with the flat-screen formula shift.
- **Fix:** Do not rebuild positions from screen UVs with formulas that assume a symmetric frustum. For an object in the world, pass the direction from the camera to the shaded point from the vertex shader and scale it by depth. For screen-space passes, correct the stereo UVs, for example with UnityStereoTransformScreenSpaceTex, before sampling depth, and test in both eyes.
- **Signals:** UnityStereoTransformScreenSpaceTex; _CameraDepthTexture; skewed frustum
- **Versions:** Unity built-in render pipeline VR (2016-2017 reports).
- **Self-check (runtime):** In a VR build, render a debug view of reconstructed world positions and compare it with known object positions in the left and right eyes. Pass when: Reconstructed positions match object positions in both eyes, with no per-eye shift.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 131978 (Unity shaders, VR, accepted answer): positions rebuilt from the depth buffer, near and far planes, camera-to-world matrix and field of view were wrong in VR because a VR frustum is slightly skewed.
  - Accepted answer: for an object rendered in the world, compute a ray from the camera to the vertex in the vertex shader and use it with the sampled depth, instead of deriving the ray from screen coordinates.
  - Comment on the accepted answer: the in-world method worked after transforming the screen UVs with UnityStereoTransformScreenSpaceTex and flipping y, with no extra eye-distance adjustment.
- **Trade-off:** Passing the camera ray from the vertex shader costs one interpolator, but it stays correct for asymmetric projections.
- **Sources:** [1](https://gamedev.stackexchange.com/q/131978)
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Terrain grass and tree billboards bend and swing as the player moves their head in VR (`fm_vr_billboard_foliage_turns_with_headset`)
- **Symptom:** The grass and trees around me tilt and twist whenever I turn my head, which feels wrong and makes me queasy.
- **Failure class:** rendering_animation
- **Root cause:** A billboard rotates to face the camera. In stereo VR the view direction changes with every head movement and differs slightly per eye, so flat sprites visibly swing and reveal that they have no depth.
- **Fix:** Do not use camera-facing 2D billboards for nearby foliage in VR. Replace billboard grass and trees with 3D geometry, such as simple grass meshes or crossed planes with real depth, and keep billboards only for distant scenery if they are still needed. Budget for the extra geometry.
- **Signals:** billboard; grass; terrain
- **Versions:** Unity terrain billboards with Oculus.
- **Self-check (runtime):** In the headset, turn and tilt the head while looking at nearby grass and trees, and compare screenshots from several head angles. Pass when: Nearby foliage keeps its shape and orientation in the world as the head moves.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 140064 (Unity VR, Oculus, accepted answer): terrain trees and grass bent oddly as the headset moved, described as nauseating; the question notes it as a known VR billboard issue.
  - Accepted answer: use 3D grass, which costs more resources; even with the billboard bug fixed, flat 2D grass looks wrong in VR because it has no depth while VR shows depth.
  - Accepted answer suggests simple cone-shaped meshes scattered as grass as a cheap 3D substitute; it names asset packages but says it had not tested them.
- **Trade-off:** 3D foliage costs more vertices and overdraw than billboards, which matters on standalone headsets.
- **Sources:** [1](https://gamedev.stackexchange.com/q/140064)
- **Linked challenges:** `same_root_cause` `fm_tree_lod_or_billboard_pop_and_wind_lod_jump`: Both are billboard foliage artifacts; in VR the trigger is head motion rather than LOD switching.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Physics joints attached to VR controllers break after the player opens the SteamVR dashboard, because the controllers are deactivated while it is open (`fm_steamvr_dashboard_deactivates_tracked_controllers`)
- **Symptom:** After I press the system button and come back, the objects attached to my hands, like a bow string or rope, behave strangely or break.
- **Failure class:** physics_collision
- **Root cause:** A plugin may deactivate the objects it manages while a system overlay is shown. Joints, constraints or cached references tied to those objects lose their target when the object is deactivated, and do not recover cleanly.
- **Fix:** SteamVR deactivates the tracked controller objects while the dashboard is open. Do not attach joints or other state directly to those objects. Keep the joint anchors on separate objects that follow the controllers, and when a controller object is disabled, detach the joints and reattach them when it is enabled again; or avoid parenting gameplay objects under the tracked objects.
- **Signals:** SteamVR_ControllerManager; OnDisable; dashboard
- **Versions:** Unity SteamVR plugin controller manager.
- **Self-check (runtime):** In a VR session, open and close the SteamVR dashboard several times while holding or pulling objects jointed to the controllers. Pass when: Jointed objects keep their expected behavior after the dashboard closes, and no joint references a disabled object.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 146306 (Unity, SteamVR, accepted answer): joints attached to tracked controllers broke the physics when the user pressed the system button and returned.
  - Accepted answer: the controllers are disabled by SteamVR_ControllerManager while the dashboard is shown; commenting out its hide and show helpers was tried but the plugin code was left unchanged.
  - Accepted answer's fix: a script on the rig anchors detached the joints in OnDisable and reattached them in OnEnable, leaving the plugin code untouched.
- **Trade-off:** Detaching and reattaching joints can cause a small snap if the anchors moved while disabled; editing plugin code would be overwritten by plugin updates.
- **Sources:** [1](https://gamedev.stackexchange.com/q/146306)
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### A game that supports both VR and flat play starts the VR runtime even in non-VR mode (`fm_unity_vr_support_starts_even_in_non_vr_mode`)
- **Symptom:** My game can be played with or without VR, but SteamVR launches even when I choose the normal mode.
- **Failure class:** build_publish_toolchain
- **Root cause:** When VR support is enabled in project settings, the VR runtime is initialized at startup regardless of whether the scene uses it. Hybrid games must set the runtime state explicitly for each mode.
- **Fix:** Turn VR support off in code when the game runs in flat mode, for example by setting VRSettings.enabled to false at startup or when loading the non-VR scene, and turn it on for the VR scene. Choose the VR device explicitly when needed.
- **Signals:** VRSettings.enabled; SteamVR starts
- **Versions:** Unity 5.x VRSettings; later Unity versions use XR Management loader controls for the same purpose.
- **Self-check (runtime):** Launch the game in non-VR mode and in VR mode, and check whether the VR runtime process starts. Pass when: The VR runtime starts only in VR mode.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 131147 (Unity, SteamVR plugin in the project but no rig in the scene, accepted answer): SteamVR started with the game even though VR was not wanted.
  - Accepted answer: disable VR support through VRSettings.enabled, set true in the VR scene and false in the non-VR scene; the VR platform can be switched with VRSettings.LoadDeviceByName.
  - Game Dev Stack Exchange question 157728 (accepted answer): switching between VR and normal mode at runtime uses the same VRSettings.enabled flag, reported for Unity 5.6 and later.
- **Trade-off:** Toggling VR at runtime can require reloading cameras or scenes, so switch at scene boundaries.
- **Sources:** [1](https://gamedev.stackexchange.com/q/131147) [2](https://gamedev.stackexchange.com/q/157728)
- **Linked challenges:** `same_root_cause` `fm_openxr_runtime_selection_missing_or_overridden`: Both concern which VR runtime is active when the game starts.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.62.

### A Babylon.js stereoscopic camera (side-by-side or over-under) renders the scene incorrectly (`fm_babylon_stereoscopic_rig_renders_wrong_views`)
- **Symptom:** When I switch the web game to side-by-side or over-under stereo for a headset, the two views are wrong or distorted.
- **Failure class:** rendering_animation
- **Root cause:** Stereo rig modes split the output into per-eye views. If the split is done in a post-process that does not match the rig mode, each eye receives the wrong part of the image.
- **Fix:** Update Babylon.js to a version that includes the fix where stereoscopic cameras render through viewports instead of a post-process (merged April 2020). After upgrading, also test the interlaced stereoscopic rig mode, because a later report said that mode lost its handling in the same change.
- **Signals:** RIG_MODE_STEREOSCOPIC_INTERLACED; side by side; over-under
- **Versions:** Fixed by merged PR 8001 (April 2020).
- **Self-check (runtime):** Render a test scene with side-by-side, over-under and interlaced stereo rigs and compare each eye view with a mono render from the same eye position. Pass when: Each eye view matches the mono render for that eye position in every rig mode.
- **Concrete settings & micro-insights:**
  - Babylon.js issue 8000 (2020, fixed by merged PR 8001): scenes rendered with a stereoscopic camera in side-by-side or over-under mode rendered incorrectly.
  - Merged PR 8001 changed stereoscopic cameras to use viewports instead of a post process.
  - Later contributor comment (December 2020): the interlaced stereoscopic rig mode added earlier may have lost its checks in that change.
- **Trade-off:** Viewport-based stereo avoids a post-process pass, but rig modes need separate checks after engine upgrades.
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/issues/8000)
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.62.

### Wave 12 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Identify VR controllers by the runtime hand role, not by device index.
- Poll headset proximity state; dashboard overlays can swallow the events.
- Set stereoTargetEye to None on secondary cameras in SteamVR scenes.

### Wave 13 challenge nodes (1)

Merged from the Wave 13 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A VR scene turns the player's view for them, which can cause discomfort or simulation sickness (`fm_vr_forced_view_rotation_causes_discomfort`)
- **Symptom:** When a character leads the player, turning the view to follow feels wrong or makes players sick.
- **Failure class:** input_platform
- **Root cause:** In VR the camera is the player's head. Rotating it without the player's motion creates a mismatch between vision and the inner ear.
- **Fix:** Do not rotate the player's view without their input. Separate body direction from head direction: let the player look around freely, and if guidance is needed, prompt the player to face the guide before the interaction starts rather than turning the camera for them.
- **Signals:** limit and direct player
- **Versions:** VR comfort guidance from a 2016 discussion.
- **Self-check (runtime):** Play the guided sequence in a headset and confirm the view never rotates unless the player turns their head or deliberately turns. Pass when: The view direction changes only from the player's own head or turn input.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 120049 (accepted answer): separate body rotation from head rotation, and prompt the player to look at the guide before being led, so head movement stays under player control.
  - Comment on the same question: changing the viewpoint without the player's deliberate input tends to cause discomfort or simulation sickness, and a stated VR rule is not to change the user's view direction.
- **Trade-off:** Leaving view control with the player can look less realistic when a character leads them.
- **Sources:** [1](https://gamedev.stackexchange.com/q/120049)
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Wave 14 challenge nodes (2)

Merged from the Wave 14 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A MonoGame Android game in immersive fullscreen still does not cover the whole screen around the display cutout (`fm_monogame_android_fullscreen_leaves_cutout_gap`)
- **Symptom:** My Android game leaves a black band near the camera cutout even in fullscreen.
- **Failure class:** ui_scaling
- **Root cause:** By default Android keeps app content out of the display cutout area, so a fullscreen game still leaves a gap unless it opts into drawing there.
- **Fix:** Android fullscreen is controlled by several APIs for system bars, view size and display cutouts. To let the game draw into the cutout area on Android 9 (API 28) and later, set Window.Attributes.LayoutInDisplayCutoutMode to LayoutInDisplayCutoutMode.ShortEdges in OnCreate(). Keep interactive HUD inside the safe area.
- **Signals:** LayoutInDisplayCutoutMode; camera cutoff; immersive
- **Versions:** Reported for MonoGame Android.
- **Self-check (runtime):** Run the Android build on a device or emulator with a display cutout and capture the screen. Pass when: The game fills the screen, and HUD elements stay outside the cutout.
- **Concrete settings & micro-insights:**
  - MonoGame community thread: immersive mode was set up but the game still did not cover the whole screen on a phone with a camera cutout.
  - Reply: fullscreen on Android is messy, with several APIs and properties controlling the status bar, keyboard and view size.
  - A later reply confirmed that adding Window.Attributes.LayoutInDisplayCutoutMode set to ShortEdges fixed the camera cutoff.
- **Trade-off:** Drawing into the cutout area fills the screen, but UI placed there can be hidden by the cutout.
- **Sources:** [1](https://community.monogame.net/t/full-screen-on-android/19136)
- **Linked challenges:** `same_root_cause` `ch_mobile_cutout_safe_area`: Both concern display cutouts on mobile.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### People watching a VR game on a screen see distorted headset eye views, or a streamed copy is slow and low resolution (`ch_vr_spectator_view_uses_mirror_output_not_frame_streaming`)
- **Symptom:** The audience sees two distorted circles instead of a normal view of the VR game.
- **Failure class:** rendering_animation
- **Root cause:** Headset rendering uses per-eye lens distortion, so the headset output is not suitable for a flat screen without a separate undistorted view.
- **Fix:** Show spectators a separate undistorted view. Use the VR runtime's mirror output on the external display, either from one eye view or, for better performance, from a separate camera. Sending each frame as pixels to another program is slow, low resolution and complex; replicating the scene as a networked spectator is possible but adds multiplayer complexity. A side-by-side wide window is possible but depends on resolution and monitor placement.
- **Signals:** distorted circles; mirror; spectator
- **Versions:** General VR practice.
- **Self-check (runtime):** Run the VR build with an external display connected and view the spectator output. Pass when: The external display shows an undistorted spectator view.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question: a VR game shown to a group output two distorted circles, which did not display well without the headset.
  - Accepted answer: run a mirror output on the projector or monitor, from one eye or from a new camera for better performance.
  - Same answer: sending frames as pixel arrays to a remote client brings delays, low resolution and complexity; a networked spectator works but is hard to add to single-player games.
- **Trade-off:** A separate spectator camera costs extra rendering.
- **Sources:** [1](https://gamedev.stackexchange.com/q/88473)
- **Linked challenges:** `pairs_with` `ch_vr_composition_layers_overdraw`: Both concern VR rendering output.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

## Subdomain Synopses & Meta-Thoughts

Category-level synthesis written by the subdomain leads and domain stewards over the Wave 3 worker findings. Each synopsis explains the recurring mechanism behind a group of challenges; each meta-thought records the design principle or process lesson that follows. Hypotheses are labelled and remain untested until a playtest or field report confirms them.

### OpenXR session and lifecycle

Most lifecycle bugs come from treating runtime-driven state changes as app decisions. STOPPING is a pause that returns to IDLE and can resume at READY; only EXITING ends the session, and even Chromium got this wrong until November 2026. VISIBLE vs FOCUSED separates rendering from input. Recenter is similarly indirect: apps learn about it through a pending reference-space-change event whose meaning shifted with LOCAL_FLOOR, and runtimes differ (Quest one event, SteamVR several). Design principle: model the session as a state machine driven only by events, keep polling when not rendering, and test pause/resume, headset removal and recenter on each target runtime.

**Meta-thought (steward synthesis at merge):** Model XR sessions as event-driven state machines: the runtime decides pauses, stops and recenters, and the app reacts. Test pause, resume, headset removal and recenter on each target runtime, because runtimes differ.

### WebXR

WebXR mirrors native lifecycle through visibility and input-source changes, and most breakage comes from assumptions: hands not requested, required features missing, persistent pointers assumed, or timers running while hidden. Design principle: request features as optional, react to inputsourceschange and visibilitychange, and drive simulation from the XR frame callback.

**Meta-thought (steward synthesis at merge):** WebXR code breaks on assumptions about available features and input. Request features as optional, react to input-source and visibility changes, and drive simulation from the XR frame callback.

### Hand tracking and gesture interaction

Hand input is noisy, has no haptics, and drops when hands leave view or occlude each other. Proven patterns recur: hysteresis on every threshold (pinch 1.6/3 cm, palm 0.9/0.85, trigger 20/80%), separate hover enter/exit distances, regression rather than averaging for release velocity, generous angular target sizes and spacing, and audio/visual confirmation instead of vibration. Microgestures reduce arm fatigue for non-targeted actions. Design principle: design for loss and imprecision first, then add precision.

**Meta-thought (steward synthesis at merge):** Hand tracking is noisy and lossy, so design for loss and imprecision first: hysteresis on every threshold, separate enter and exit distances, regression for release velocity, generous targets, and audio or visual confirmation instead of vibration.

### Haptics

Haptic capability depends on actuator hardware: simple OpenXR frequency is ignored, frequency control needs VCM controllers, and Touch Pro adds fixed-frequency thumb/trigger actuators. Short distinct transients communicate events better than long buzzes, and platform system patterns give consistent meanings. Design principle: author device-agnostic patterns, query capabilities, and provide non-haptic confirmation for hands.

**Meta-thought (steward synthesis at merge):** Haptics vary by actuator hardware, so author device-agnostic patterns, query capabilities, prefer short distinct transients, and always provide non-haptic confirmation for hand-tracked play.

### Locomotion and comfort

Comfort problems trace to visual motion not matched by the body, with rotation (especially roll and pitch) and uncontrolled camera motion among the strongest factors. Snap turn removes rotational vection, but angle matters: 45 degrees was disorienting in one pilot, and 22.5-30 degrees kept orientation. Evidence is mixed, so expose options. Design principle: comfort defaults on, player choice of angle and mode, no forced roll.

**Meta-thought (steward synthesis at merge):** Comfort problems come from visual motion the body does not feel, especially rotation. Default comfort options on, let players choose snap angle and mode, avoid forced roll, and expose options where evidence is mixed.

### Passthrough / mixed reality

MR bugs split into compositing (alpha clears, blend factors, shaders not writing alpha, layer recreation flicker) and placement (world coordinates break after recenter or room changes). Anchors work best near content (within 3 m) and tied to semantic room elements; players need fallback planes and repositionable objects. Design principle: treat the real room as the level and alpha as part of the rendering contract.

**Meta-thought (steward synthesis at merge):** Mixed reality has two contracts: alpha is part of rendering (clears, blend factors, shaders writing alpha), and placement must survive recenter and room changes through anchors. Treat the real room as the level and give players fallbacks.

### Platform differences

The same WebXR or OpenXR code meets different input and lifecycle contracts per platform: Quest controllers and hands, visionOS transient look-and-pinch with privacy limits and no immersive-ar in Safari, Roblox VR with engine-level avatar gestures and comfort settings, PCVR depending on which OpenXR runtime is active. Packaging details (Quest manifest) silently change capabilities. Design principle: feature-detect, keep fallbacks for missing input, and test each platform's permission and lifecycle quirks.

**Meta-thought (steward synthesis at merge):** The same XR code meets different input, permission and lifecycle contracts per platform. Feature-detect, keep fallbacks for missing input, and test each platform's quirks, including packaging settings that silently change capabilities.

### VR multiplayer

VR players manipulate objects directly, so latency in the hand is unacceptable; distributed authority lets the interacting player simulate locally, with sequence numbers resolving conflicts. Sampling mismatches (render vs physics time) cause avatar jitter, and quantization can destabilize stacks unless applied on both sides with forced rest. Design principle: local immediacy for interaction, host arbitration for consistency, and accept weaker anti-cheat for cooperative play.

**Meta-thought (steward synthesis at merge):** VR interaction needs local immediacy in the hand, while consistency needs host arbitration. Give the interacting player local authority with sequence numbers for conflicts, align sampling times, and apply quantization consistently.

### Physical activity / muscle feedback

Consumer estimates of effort and calories vary strongly by sensor and method, and effort accumulates even within one-minute bouts. Design principle: present relative, estimated feedback, pace sessions with warm-up and rest, and keep wellness wording away from measurement or clinical claims.

**Meta-thought (steward synthesis at merge):** Consumer effort and calorie estimates vary by sensor and method, so present them as relative estimates, pace sessions with warm-up and rest, and keep wellness wording away from measurement or clinical claims.

### D18.4 VR Sports & Active Play (swing and punch detection)

**Nodes:** `ch_vr_swing_speed_threshold`, `ch_vr_swing_blade_alignment`, `ch_vr_swing_fast_sweep_sampling`, `ch_vr_swing_ramp_deadband`, `ch_vr_melee_repeat_hits_and_feedback`, `ch_vr_punch_velocity_damage`, `ch_vr_punch_flailing_and_classification`

Swing and punch detection share one pattern: gate on speed, then judge quality. Vivecraft gates swings at 2.5 m/s measured at a 0.3 m tip offset, averages tip speed over 0.33 s in room coordinates, raises the gate 1.5x in creative mode and caps bonus damage at min(speed - threshold, 4.0). Ilysia samples base and tip every 0.05 s over 5 samples and scores swing quality as tip velocity times planarity and blade alignment. Fast swings need swept tests: Vivecraft subdivides by rotation in steps of at most 22.5 degrees, up to 8 points. BC2VR v0.1.202 shows a state-machine trap: swings were accepted from 0.42 m/s but needed 0.85 m/s to enter tracking, so slashes accelerating through that band were reset; the fix enters tracking at 0.38 m/s and re-arms 90 ms after the hand pulls back. For punches, a Vision Pro hand-tracked boxing study found best detection between 2.8 and 8.4 m/s, weaker accuracy below 1.2 m/s (83.3%) and above 12 m/s (87.2%), and better classification for jabs (98.9%) and crosses (98.1%) than hooks (87.8%) and uppercuts (89.1%). Thrill of the Fight 2 moved from controller-velocity damage to physics that includes angle, timing and guard.

**Meta-thought:** Treat a swing or punch as a short state machine, not a single threshold: entry speed, tracking, swept contact, one hit per target, and re-arm. Most missed hits in the sources came from gaps between states or from sampling too coarsely, not from the headline speed value.

### D18.3 Spatial interaction, hand tracking lane

**Nodes:** `ch_hand_punch_fist_gate_visionos`, `ch_godot_meta_hand_tracking_aim_gestures`, `ch_avp_play_hand_input_mapping`

Hand tracking lane (own steward per the director note). Hand input needs explicit gates because hands have no buttons: the Vision Pro boxing study flags a fist only when all five fingertips are within 1.5 cm of the wrist center, chosen over 1.0 and 2.0 cm, and uses that flag to enable punch collisions. Godot's Meta hand tracking aim reports pinch strength 0.0 to 1.0, treats a pinch as pressed only at full strength, and fires menu_pressed for one frame only, so it must be latched; palm-facing-HMD gestures are reserved, menu on the left hand and system on the right. On translated Vision Pro games, a pinch acts as the trigger, some games support real hand tracking (Elixir hands-only; Angry Birds switches to hands when controllers are put down), and a release note reports bare-hand velocity was previously reported as zero.

**Meta-thought:** Hand tracking failures are usually missing gates or missed one-frame events. Give the hand tracking steward the thresholds, hysteresis and latching rules, and link them to active-play nodes that consume hand input.

### D18.1 VR / XR Engine & Stack Alternates (Godot OpenXR vendors, WebXR session start, Unity OpenXR profiles, AVP Play)

**Nodes:** `ch_godot_openxr_optional_extension_fallback`, `ch_godot_openxr_pico_loader_runtime`, `ch_godot_openxr_link_scene_runtime_gap`, `ch_godot_openxr_vendors_install_path`, `ch_webxr_session_user_activation`, `ch_webxr_support_detection_and_iframes`, `ch_unity_openxr_interaction_profile_missing`, `ch_unity_openxr_touch_plus_profile`, `ch_avp_play_owned_game_translation`, `ch_avp_play_signing_requirements`, `ch_avp_play_psvr2_sense_menu`, `ch_avp_play_policy_license_boundaries`

Stack issues are mostly capability mismatches. Godot treats an unsupported optional OpenXR extension as disabled rather than failing, while a missing mandatory extension fails initialization. Older Pico system software failed to find a runtime after vendors plugin 3.x moved to the Khronos loader, and 2.0.4 was reported working. Meta scene features worked on the headset but not over older Meta Link, which lacked FB spatial entity and scene extensions until later versions such as v78. WebXR immersive sessions need transient user activation, a focused trustworthy document and the xr-spatial-tracking policy; isSessionSupported rejects with SecurityError when the policy disallows it, including iframes without allow permission (WebKit bug 271363). Unity OpenXR only delivers input for enabled interaction profiles that match the bindings, and Touch Plus is its own profile. AVP Play translates owned Quest or Steam Android builds to visionOS with Klepton, signs with the user's Apple account (free accounts: 7 days per signature, 3 apps, 10 new games per week), maps PS VR2 Sense Create and Options to Menu, and opens a menu when both are held for one second.

**Meta-thought:** Portable XR code should ask the runtime what it supports and degrade gracefully, and platform reach tools such as AVP Play should be recorded with their compatibility labels, signing limits and license boundaries rather than treated as build paths.

### D18.2 VR Comfort, Safety & Frame-Time Engineering (teleport, vignette, snap turn, frame budgets, latency)

**Nodes:** `ch_vr_teleport_arc_targeting`, `ch_vr_teleport_orientation_after`, `ch_vr_teleport_fade_duration`, `ch_vr_comfort_vignette_tuning`, `ch_godot_xr_tools_snap_turn_defaults`, `ch_quest_frame_budget_stale_frames`, `ch_visionos_frame_rate_budget`, `ch_vr_late_latching_latency`, `ch_vr_stale_frame_latency_modes`

Comfort and frame time have concrete defaults. Godot XR Tools teleport defaults to max_slope 20 degrees, player radius 0.4 m and strength 5.0, stabilizes the marker within 0.1 m, and lets the stick rotate arrival facing; issue #721 reports a brief valid state that allows out-of-range teleports. Unity XRI offers WorldSpaceUp, TargetUp, TargetUpAndForward and None for arrival orientation. A 9-person pre-study found a preferred teleport fade of about 0.3 s (mean 0.31 s, range 0.10-0.70 s), while older studies used 1.0-1.6 s. Godot XR Tools vignette closes to an inner radius of 0.35 at 20 degrees per second of origin rotation or 10 m/s, waits 1.0 s and reopens over 1.5 s; Unity XRI aperture runs 0 to 1 where 1 is no vignette. Godot snap turn defaults to 20 degrees with a 0.2 s repeat delay. Quest budgets are 13.9, 11.1 and 8.3 ms at 72, 90 and 120 Hz, and GPU% can read 65% while GPU-bound at half rate. Vision Pro targets 90 FPS and may halve the rate under thermal pressure. Late latching saves up to one frame, 10 ms in Meta's 45 to 35 ms example, and Extra Latency Mode, multithreaded rendering and UE4 RHIThread each add frames of latency.

**Meta-thought:** Comfort settings are tuning tuples, not booleans: record value, unit, trigger and engine. Frame-time comfort depends on stale frames and pipeline latency as much as on average FPS, so measure stale frames and prediction latency on device.

### Wave 9 Rendering and animation failures (rendering_animation)

**Nodes:** `ch_passthrough_alpha_compositing`

Passthrough findings this wave repeated the existing alpha-compositing mechanism: opaque camera background, HDR formats without alpha, URP post-processing discarding alpha, Unreal Link post-processing alpha support, and the passthrough subsystem not being created when Passthrough Enabled is off. They were added to the existing passthrough node.

**Meta-thought:** A static passthrough configuration check: transparent camera background, alpha-preserving HDR and post-processing settings, passthrough capability enabled, and shaders that write alpha.

### Wave 12 Input and platform controls failures (input_platform)

**Nodes:** `fm_vr_controller_hand_assumed_from_device_index`, `fm_steamvr_proximity_events_swallowed_by_dashboard`

VR input failures often come from identity and delivery rather than missing bindings: controller slots are not hands, and one-off sensor events can be consumed by the SteamVR dashboard. Ask the runtime for hand roles and poll state that must not be missed.

**Meta-thought:** Log device roles and sensor state across reconnects and while the dashboard is open.

### Wave 12 Rendering and animation failures (rendering_animation)

**Nodes:** `fm_steamvr_tracks_every_camera_by_default`, `fm_vr_depth_reconstruction_assumes_symmetric_frustum`, `fm_vr_billboard_foliage_turns_with_headset`, `fm_babylon_stereoscopic_rig_renders_wrong_views`

VR rendering assumes a different camera model: every camera may be head-tracked, each eye has an off-axis frustum, and camera-facing billboards turn with the head. Opt secondary cameras out, reconstruct depth with camera rays, and use 3D foliage near the player. Babylon stereo rigs needed a viewport-based split.

**Meta-thought:** Compare VR output per eye against a mono reference and move the head while watching nearby billboards and secondary cameras.

### Wave 12 Physics and collision failures (physics_collision)

**Nodes:** `fm_steamvr_dashboard_deactivates_tracked_controllers`

Plugin-managed VR controller objects can be deactivated while a system overlay is open, breaking joints attached to them.

**Meta-thought:** Open and close the dashboard while using jointed held objects.

### Wave 12 Build, publish and toolchain failures (build_publish_toolchain)

**Nodes:** `fm_unity_vr_support_starts_even_in_non_vr_mode`

Hybrid VR and flat games must set the VR runtime state explicitly per mode, because project-level VR support starts the runtime regardless of the scene.

**Meta-thought:** Launch both modes and check whether the VR runtime starts.

### Wave 13 Input and platform controls failures (input_platform)

**Nodes:** `fm_vr_forced_view_rotation_causes_discomfort`

Turning a VR view without the player input can cause discomfort.

**Meta-thought:** Run the self-check on each node: reproduce the failure, apply the fix, and confirm the pass condition.

### Wave 14 UI layout and scaling failures (ui_scaling)

**Nodes:** `fm_monogame_android_fullscreen_leaves_cutout_gap`

Android fullscreen can leave the display cutout uncovered.

**Meta-thought:** Run the self-check on each node: reproduce the failure, apply the fix, and confirm the pass condition.

### Wave 45 domain synopsis: D18

D18: WebXR helpers can apply settings only at session start, expose values only inside a session, or ignore axes, controllers, scaling or unsupported layers.

**Domain meta-thought (steward-D18):** Configure XR before entering a session, and check which inputs a VR helper actually uses.

### Wave 45: XR session settings and session-only values (syn_D18_1_w45)

*D18.1 XR Engine Stacks & OpenXR Session Lifecycle; synthesized for lead-D18-1 and steward-D18.*

Several WebXR settings are fixed when the session starts or are only readable inside it. three.js WebXRManager.setReferenceSpaceType() stores a new type but only warns while presenting, and the type is requested when the session starts. Babylon.js WebXRSessionManager.supportedFrameRates reads session.supportedFrameRates, so it is undefined outside a session. Babylon.js walking locomotion is compatible only with immersive-vr; enabling it as a required feature in immersive-ar throws.

**Setup conditions:** babylon (9.40.0), threejs (r188).

**Nodes:** `ch_threejs_xr_reference_space_type_change_while_presenting_only_warns`, `ch_babylon_webxr_supported_framerates_undefined_outside_session`, `ch_babylon_webxr_walking_locomotion_only_immersive_vr`.

**Backlog assignments:** `D18.1-015`.

**Meta-thought:** Configure XR session options before entering XR, and read session-only values only after the session starts and in a compatible session mode.

**Hypotheses:** 

### Wave 45: VR camera orientation and controller pointers (syn_D18_3_w45)

*D18.3 Spatial Interaction: Grabbing, Throwing, Hands & UI; synthesized for lead-D18-3 and steward-D18.*

VR camera and pointer helpers do less than their desktop names suggest. Babylon.js WebXRCamera.setTarget() turns only around the Y axis. scene.meshUnderPointer reports one controller's mesh, while getMeshUnderPointer(controllerId) selects a controller. Roblox VRService:GetRenderCFrame() accounts for the head only when Camera.HeadLocked is true.

**Setup conditions:** babylon (9.40.0), roblox (creator docs, January 1, 2027).

**Nodes:** `ch_babylon_webxr_camera_settarget_rotates_only_around_y`, `ch_babylon_webxr_scene_meshunderpointer_reports_one_controller`, `ch_roblox_vr_render_cframe_omits_head_when_headlocked_false`.

**Backlog assignments:** `D18.3-013`.

**Meta-thought:** Check which axes, controllers and head offsets a VR helper actually includes before using it for aiming or placement.

**Hypotheses:** 

### Wave 45: WebXR composition layers that ignore scale or are unavailable (syn_D18_7_w45)

*D18.7 Spatial Audio, Mixed Reality & XR Testing; synthesized for lead-D18-7 and steward-D18.*

Babylon.js WebXRSpatialLayerWrapper copies only the transform node's position and rotation, so scaling the node does not resize the layer. WebXRLayers.createQuadLayer() returns null when the active binding cannot create quad layers, unless fallbackMode is 'mesh'.

**Setup conditions:** babylon (9.40.0).

**Nodes:** `ch_babylon_webxr_spatial_layer_ignores_transform_node_scaling`, `ch_babylon_webxr_quad_layer_returns_null_when_binding_lacks_support`.

**Backlog assignments:** `D18.7-010`.

**Meta-thought:** Size XR layers through layer options, and handle a missing native layer instead of assuming creation succeeded.

**Hypotheses:** 

### Wave 45 cross-domain links

- `ch_threejs_xr_reference_space_type_change_while_presenting_only_warns` (D18) **pairs_with** `ch_threejs_xr_custom_reference_space_cleared_on_session_start` (D02): Both concern which reference space a three.js XR session uses.
- `ch_babylon_webxr_scene_meshunderpointer_reports_one_controller` (D18) **pairs_with** `ch_babylon_webxr_near_pointer_small_with_world_scaling` (D08): Both concern Babylon.js WebXR pointer selection.
- `ch_babylon_webxr_scene_meshunderpointer_reports_one_controller` (D18) **pairs_with** `fm_aframe_cursor_click_uses_other_controllers_hovered_entity` (D03): Both mix up which controller a pointer result belongs to.
- `ch_roblox_vr_render_cframe_omits_head_when_headlocked_false` (D18) **pairs_with** `ch_roblox_server_script_reads_stationary_workspace_camera` (D06): Both concern reading the Roblox camera or VR head pose from the wrong place.
- `ch_babylon_webxr_spatial_layer_ignores_transform_node_scaling` (D18) **pairs_with** `ch_babylon_webxr_cube_layer_ignores_translation` (D08): Both concern transform components that WebXR layers do not copy.
- `ch_babylon_webxr_spatial_layer_ignores_transform_node_scaling` (D18) **pairs_with** `ch_babylon_physics_shape_does_not_follow_mesh_scaling` (D06): Scaling can fail to reach a related object.
- `ch_babylon_webxr_quad_layer_returns_null_when_binding_lacks_support` (D18) **pairs_with** `fm_babylon_mono_webxr_layer_treated_as_multiview` (D08): Both concern WebXR layer creation and support.

### Wave 49 domain synopsis: D18

D18: WebXR sessions can start with wrong poses, render eyes wrongly on WebGPU, misread hand tracking, or place menus and teleports wrongly.

**Domain meta-thought (steward-D18):** Test the first frames of each XR session, both eyes on WebGPU, hand tracking loss, and menu and teleport interactions on the target headset.

### Wave 49: WebXR session start, resolution and rendering on WebGL and WebGPU (syn_D18_1_w49)

*D18.1 XR Engine Stacks & OpenXR Session Lifecycle; synthesized for lead-D18-1 and steward-D18.*

Several XR bugs come from the gap between a session starting and its first XR frame, or from how WebGPU handles XR render targets. PlayCanvas could start a session with the head up to 1.5 m from the start point, because Quest Browser does not put the reference space origin where the user stands, and it could run one window-frame update with the desktop camera pose before the first XR frame. Wide lines were half as thick vertically in side-by-side XR views because the shader used the whole framebuffer size. On WebGPU, Babylon.js XR could clear a shared side-by-side texture twice, skip the depth clear when scene.autoClear was false (WebGPU depth starts at 0), or fail MSAA validation on the second array layer. three.js WebGPU XR ignored the framebuffer scale factor, and PlayCanvas can now change it during a session.

**Setup conditions:** babylon (Babylon.js master 5ea8ffc, after 9.40.0), playcanvas (PlayCanvas Engine 2.25.0 source ef8f7b4), threejs (three.js source 631b2cb, after r188).

**Nodes:** `ch_playcanvas_xr_session_starts_with_head_away_from_start_point`, `ch_playcanvas_xr_window_frame_updates_before_first_session_frame`, `ch_playcanvas_xr_resolution_change_needed_session_restart`, `ch_playcanvas_wide_lines_half_width_in_xr_or_split_viewport`, `ch_babylon_webgpu_xr_right_eye_clear_erases_left_eye`, `ch_babylon_webgpu_xr_autoclear_false_renders_black`, `ch_babylon_webgpu_xr_msaa_fails_on_right_eye_array_layer`, `ch_threejs_webgpu_xr_framebuffer_scale_ignored`.

**Backlog assignments:** `D18.1-016`.

**Meta-thought:** Test the first frames of each XR session and both eyes on WebGPU separately from WebGL, and check engine versions for XR rendering fixes.

**Hypotheses:** 

### Wave 49: WebXR hands, menus and teleport landing (syn_D18_3_w49)

*D18.3 Spatial Interaction: Grabbing, Throwing, Hands & UI; synthesized for lead-D18-3 and steward-D18.*

Hand and pointer interaction in WebXR depends on browser-specific behavior. Quest Browser keeps posing a lost hand with all joints at one point, so PlayCanvas treated it as tracked until it began treating a collapsed hand as lost. Bare-hand aiming now uses the browser's target ray. XrMenu fingertip presses only worked near a button's center, controller menus appeared below the grip facing the floor, and menu clicks also teleported the player. Teleports with castRay landed on walls, railings or under tables, and physics raycasts could miss a wall a segment started close to. Babylon.js pointer selection threw on -Infinity screen coordinates from Android XR hand tracking and stopped rendering.

**Setup conditions:** babylon (Babylon.js master 5ea8ffc, after 9.40.0), playcanvas (PlayCanvas Engine 2.25.0 source ef8f7b4).

**Nodes:** `ch_playcanvas_quest_lost_hand_collapsed_to_point_stays_tracked`, `ch_playcanvas_bare_hand_ray_differs_from_system_pointer`, `ch_playcanvas_xrmenu_fingertip_press_misses_wide_buttons`, `ch_playcanvas_xrmenu_on_controller_appears_below_and_faces_floor`, `ch_playcanvas_xrmenu_click_also_teleports_player`, `ch_playcanvas_xr_castray_teleport_lands_on_wall_railing_or_under_table`, `ch_playcanvas_xr_teleport_arc_passes_through_wall_ammo_raycast`, `ch_babylon_webxr_pointer_selection_throws_on_negative_infinity`.

**Backlog assignments:** `D18.3-014`.

**Disagreements and trade-offs:** PlayCanvas now prefers the browser's bare-hand target ray, but other browsers such as Android XR, Pico and visionOS were not tested by the fix.

**Meta-thought:** Test hand tracking loss, fingertip presses, menu clicks and teleport aims on the target headset, and treat browser-provided poses as the source of truth where available.

**Hypotheses:** 

### Wave 49: Mixed reality mesh detection support checks (syn_D18_7_w49)

*D18.7 Spatial Audio, Mixed Reality & XR Testing; synthesized for lead-D18-7 and steward-D18.*

Feature detection for WebXR mixed reality can be wrong when it checks for the wrong object. PlayCanvas reported mesh detection as unsupported on Quest Browser because it looked for a global XRMesh, although the browser grants mesh-detection and provides XRFrame.detectedMeshes.

**Setup conditions:** playcanvas (PlayCanvas Engine 2.25.0 source ef8f7b4).

**Nodes:** `ch_playcanvas_quest_mesh_detection_reported_unsupported`.

**Backlog assignments:** `D18.7-011`.

**Meta-thought:** Check XR feature support by the members the code actually reads, and test on the target headset browser.

**Hypotheses:** 

### Wave 49 cross-domain links


### Wave 54 domain synopsis: D18

**Godot 4.8-stable fixes major OpenXR, WebXR, visionOS, and Android XR bugs, while composition-layer double registration is fixed on master (4.9) (syn_D18_godot_xr_w54):** Hand-joint flags, velocity flag bitmasks, eye-tracked foveation struct chaining, frame-loop log spam, spatial container teardown, desktop mirror resize, WebXR Layers detection, visionOS texture wrapping, and Android XR transitions are fixed in Godot 4.8-stable; idempotent composition layer registration (#125548) is on master targeting 4.9.

**Nodes:** `ch_godot54_openxr_double_composition_layer_dangling_ptr`, `ch_godot54_xr_hand_tracker_uninitialized_joint_flags`, `ch_godot54_openxr_eye_tracked_foveation_chained_without_ext`, `ch_godot54_openxr_frame_loop_errors_log_spam`, `ch_godot54_openxr_spatial_container_partial_destroy_leak`, `ch_godot54_openxr_hand_joint_velocity_checks_location_flags`, `ch_godot54_android_xr_fsm_to_hsm_transition_issue`, `ch_godot54_visionos_compositor_textures_not_reused_in_frame`, `ch_godot54_xr_desktop_window_resize_reconfigure`, `ch_godot54_webxr_layers_detection_mismatch_desktop_chrome`

**Three.js r188 closes WebXR UI resizing, hand-model caching, and WebGPU XR gaps (syn_D18_threejs_xr_w54):** HTMLMesh dynamic resizing, XRHandModelFactory caching, WebGPURenderer per-eye transmission copies, and automatic WebGLXRFallback are all present in Three.js r188.

**Nodes:** `ch_threejs54_htmlmesh_does_not_resize_on_dom_change`, `ch_threejs54_xr_hand_model_factory_redundant_downloads`, `ch_threejs54_webgpu_xr_transmission_wrong_eye_copy`, `ch_threejs54_webgpu_renderer_needs_webgl_xr_fallback`

**Babylon.js WebXR fixes span 9.40.0 and post-9.40.0 master (syn_D18_babylon_xr_w54):** Deferred composition-layer destruction (#19244) is in Babylon.js 9.40.0; detached pointer mesh cleanup on session end (#19254) and single-pass MULTIVIEW support for particles and GlowLayer (#19392) are merged on master after 9.40.0.

**Nodes:** `ch_babylon54_webxr_detached_pointer_meshes_leak_on_session_end`, `ch_babylon54_multiview_particles_and_glowlayer_collapse_one_eye`, `ch_babylon54_xr_removed_layer_destroyed_before_next_frame`

**PlayCanvas v2.25.0 restores WebGL AR camera access and CPU depth parity with WebGPU (syn_D18_playcanvas_xr_w54):** WebGL first-frame AR camera copies, 4x4 CPU depth texture reallocation, and restricting the fixed-foveation MSAA warning to WebGL are all shipped in PlayCanvas v2.25.0.

**Nodes:** `ch_playcanvas54_webgl_xr_camera_image_missing_first_frame`, `ch_playcanvas54_webgpu_fixed_foveation_false_msaa_warning`, `ch_playcanvas54_webgl_xr_cpu_depth_texture_upload_fails_4x4`

### Cross-domain links

Typed edges that connect this domain to other domains after the Wave 3 merge. Hypothesis links are untested.

- `ch_camera_comfort_motion` (D06) **pairs_with** `ch_vr_camera_rotation_comfort_axes` (D18): Camera comfort and VR rotation comfort axes share rotation-induced discomfort guidance (D18).
- `ch_camera_comfort_motion` (D06) **pairs_with** `ch_vr_optic_flow_comfort` (D18): Optic-flow comfort in VR (D18).
- `ch_hand_microgestures_menu_input` (D18) **pairs_with** `ch_input_accessibility_options` (D11): Low-effort input helps players who cannot hold arms up.
- `ch_hand_ui_target_sizing` (D18) **pairs_with** `sub_d11_a11y` (router): Target size and spacing are accessibility concerns shared with flat UI.
- `ch_mr_scene_anchor_placement` (D18) **constrains** `ch_mobile_thermal_budget` (D13): Hypothesis: scene mesh and depth occlusion add sustained GPU load that can trigger thermal throttling on standalone headsets; untested.
- `ch_openxr_session_stop_resume` (D18) **pairs_with** `ch_godot_pause_timer_default` (D05): Hypothesis: timers that keep running while paused can desync VR round timers across headset removal; untested.
- `ch_passthrough_alpha_compositing` (D18) **pairs_with** `ch_particle_alpha_overdraw` (D10): Hypothesis: D10 transparent particle shaders that skip alpha writes may also vanish over passthrough; untested.
- `ch_quest_compat_mode_refresh_rate` (D18) **pairs_with** `fm_vr_comfort_frame_drop` (router): Wrong device mode silently caps the frame rate.
- `ch_quest_functional_vrc_failures` (D14) **pairs_with** `ch_openxr_session_stop_resume` (D18): OpenXR pause/stop session handling (D18, staged).
- `ch_quest_functional_vrc_failures` (D14) **pairs_with** `ch_vr_openxr_frame_loop` (D18): D18 session lifecycle.
- `ch_quest_functional_vrc_failures` (D14) **pairs_with** `ch_webxr_visibility_pause` (D18): Headset removal pause behavior (D18, staged).
- `ch_roblox_vr_avatar_tracking_limits` (D18) **pairs_with** `ch_roblox_streaming_waitforchild` (D13): Roblox VR guidelines recommend streaming for Quest performance.
- `ch_vr_active_play_energy_estimates` (D18) **constrains** `sub_d18_wellness_guardrails` (router): Estimates must not be presented as measurements or clinical output.
- `ch_vr_active_play_energy_estimates` (D18) **pairs_with** `sub_d18_biomechanics` (router): Motion-based estimates feed the muscle heatmap.
- `ch_vr_haptic_effect_design` (D18) **pairs_with** `ch_haptic_touch_feedback` (D11): Same principle as touch haptics: short distinct confirmation.
- `ch_vr_haptic_effect_design` (D18) **pairs_with** `ch_hit_impact` (D10): Haptic transients reinforce impact feel.
- `ch_vr_network_grab_authority` (D18) **pairs_with** `ch_snapshot_interpolation_buffer` (D12): Remote avatar and object smoothing uses interpolation buffers.
- `ch_vr_network_grab_authority` (D18) **requires** `sub_d12_authority` (router): Ownership rules come from the multiplayer authority model.
- `ch_vr_snap_turn_angle_options` (D18) **pairs_with** `ch_input_accessibility_options` (D11): Turn mode and angle are accessibility settings.
- `ch_vr_throw_release_velocity` (D18) **pairs_with** `ch_interpolation_damping` (D05): Hypothesis: frame-rate-dependent smoothing would change throw estimates across 72/90/120 Hz; regression on timestamps avoids it; untested.
- `res_godot_xr_tools` (router) **solves** `ch_openxr_recenter_reference_space` (D18): Godot XR stack exposes pose_recentered and reference space settings.
- `res_godot_xr_tools` (router) **solves** `ch_vr_godot_xr_tools_pickable_freeze` (D18): Correct XR Tools node hierarchy.
- `res_pmndrs_xr` (router) **solves** `ch_webxr_hand_tracking_feature_request` (D18): @react-three/xr requests hand tracking by default.
- `res_roblox_vr` (router) **solves** `ch_roblox_vr_avatar_tracking_limits` (D18): Roblox VRService provides tracking and comfort options.
- `ch_avp_play_policy_license_boundaries` (D18) **pairs_with** `ch_reference_game_ip_boundaries` (D01): IP and license boundaries.
- `ch_quest_frame_budget_stale_frames` (D18) **pairs_with** `ch_quest_functional_vrc_failures` (D14): Store review checks.
- `ch_visionos_frame_rate_budget` (D18) **pairs_with** `ch_ios_compat_mode_review_devices` (D14): Vision Pro review devices.
- `ch_vr_swing_fast_sweep_sampling` (D18) **pairs_with** `ch_melee_swept_hit_detection` (D06): Same swept-hit problem in non-VR melee.
- `fm_android_manifest_merger_adds_unexpected_permissions` (D15) **same_root_cause** `fm_standalone_xr_export_manifest_missing_device_or_mode` (D18): Both are decided by the merged Android manifest rather than by the project's own settings.
- `fm_manual_physics_simulation_skips_grab_overlap_update` (D18) **same_root_cause** `ch_vr_grab_interactable_setup_requirements` (D02): Both make a VR object impossible to grab, for different reasons.
- `fm_quest_build_missing_focus_aware_manifest_entry` (D18) **pairs_with** `ch_quest_functional_vrc_failures` (D14): Focus handling also has runtime requirements when system UI overlays the app.
- `fm_sticky_grab_blocks_normal_release` (D18) **same_root_cause** `ch_vr_grab_interactable_setup_requirements` (D02): Both leave a VR object not behaving as the player expects when grabbing or releasing.
- `fm_vr_billboard_foliage_turns_with_headset` (D18) **same_root_cause** `fm_tree_lod_or_billboard_pop_and_wind_lod_jump` (D08): Both are billboard foliage artifacts; in VR the trigger is head motion rather than LOD switching.
- `fm_monogame_android_fullscreen_leaves_cutout_gap` (D18) **same_root_cause** `ch_mobile_cutout_safe_area` (D11): Both concern display cutouts on mobile.

## 7. PRN Triggers & Detailed Playbooks
- **Triggers:** A (a creator asks for VR/XR or an active sports game), B (before freezing a VR build, check comfort and frame time), D (a new VR or biomechanics resource appears, such as the Booca release), E (before reporting a VR game ready).
- **Detailed References:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md) · [vr/X_COMMUNITY_INDEX_PHASE3.md](../../engines/vr/X_COMMUNITY_INDEX_PHASE3.md) · [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md) · [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md) · [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md) · [unreal/PLAYBOOK.md](../../engines/unreal/PLAYBOOK.md) · [D11](D11-ui-ux-input-and-accessibility.md) · [D13](D13-performance-and-platform-optimization.md) · [D15](D15-safety-compliance-licensing-and-privacy.md) · [CROSS_ENGINE §6.21](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#621-layered-realistic-snow-breakdown-symptom-to-layer-diagnosis-and-snow-and-water-alternates-compared-vetted-december-28-2026) (SnowVR)
- **Challenge Nodes:** `ch_vr_foveated_rendering`, `ch_vr_frame_synthesis`, `ch_vr_composition_layers_overdraw`, `ch_vr_optic_flow_comfort`, `ch_vr_headless_testing`, `ch_motion_jitter_filter`, `ch_openxr_session_stop_resume`, `ch_openxr_recenter_reference_space`, `ch_quest_compat_mode_refresh_rate`, `ch_webxr_visibility_pause`, `ch_webxr_hand_tracking_feature_request`, `ch_visionos_transient_pointer_input`, `fm_visionos_hand_tracking_session_stall`, `ch_hand_pinch_grab_hysteresis`, `ch_hand_ui_target_sizing`, `ch_hand_microgestures_menu_input`, `ch_vr_throw_release_velocity`, `ch_vr_haptic_effect_design`, `ch_vr_snap_turn_angle_options`, `ch_passthrough_alpha_compositing`, `ch_mr_scene_anchor_placement`, `ch_roblox_vr_avatar_tracking_limits`, `ch_vr_network_grab_authority`, `ch_vr_godot_xr_tools_pickable_freeze`, `ch_vr_active_play_energy_estimates`, `ch_vr_camera_rotation_comfort_axes` (look up with `scripts/qr.py --id` or `--neighbors`).

### Wave 18 challenge nodes (1)

Added by Wave 18 thin-coverage research (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Roblox VR players feel discomfort or the game drops frames on standalone headsets** (`ch_roblox_vr_comfort_settings_and_performance_practices`; engine roblox; platforms vr, roblox; code type luau; game types any)
  - Symptom: VR players feel discomfort from camera motion, or the game struggles to keep a smooth frame rate on standalone headsets.
  - Fix: Rely on the built-in comfort settings: vignette during motion, stepped rotation, and a fixed third-person camera. For performance on standalone headsets, enable instance streaming, limit CPU-heavy work such as raycasting, use RunService frame updates instead of task.wait for precise timing, keep draw calls and geometry low, minimize semi-transparent objects, limit complex SurfaceGuis, and use InputAction instead of keyboard-only input.
  - Root cause: Camera motion that the body does not feel can cause discomfort, and standalone headsets render two images on a low-power chipset.
  - Self-check (measure): Play on a standalone headset with comfort settings on and profile frame rate. Pass when: Frame rate stays near the headset target and comfort options work.
  - Sources: https://create.roblox.com/docs/production/publishing/vr-guidelines

### Wave 19 challenge nodes (1)

Merged from verified local-triage drafts (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **ARKit camera up vector is not exposed as its own property** (`ch_arkit_camera_up_vector_from_transform_second_row`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: An ARKit app needs the camera's up vector.
  - Fix: Read the second row of the camera's 4x4 transform: SCNVector3(cameraTransform.m21, cameraTransform.m22, cameraTransform.m23).
  - Root cause: The up vector is stored in the second row of the camera transform matrix.
  - Self-check (runtime): Tilt the device and log the extracted vector. Pass when: The vector points up relative to the camera.
  - Sources: https://gamedev.stackexchange.com/q/151928

### Wave 22 challenge nodes (12)

Added by Wave 22 thin-coverage research (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Rendering to a WebGLRenderTarget of a different size breaks in WebXR** (`fm_threejs_webxr_render_target_camera_overridden`; engine threejs; platforms web, vr; code type js_ts; game types vr_interaction)
  - Symptom: In a WebXR session (reported in AR on a Pixel phone), rendering the scene into a WebGLRenderTarget whose size differs from the screen shows wrong UVs or viewport. The camera passed to render is replaced by the XR camera on every render call.
  - Fix: Turn XR off for the offscreen pass and restore it afterwards: save renderer.xr.enabled and the current render target, set renderer.xr.enabled = false, render to the target, then restore the target and the saved xr.enabled. Reflector uses this pattern.
  - Root cause: While XR is enabled the renderer substitutes the XR camera and its layer viewport, so passes that need another camera or a differently sized target must opt out of XR.
  - Self-check (runtime): In an XR session, render to a target smaller than the screen and read it back. Pass when: The offscreen image matches the non-XR result and the headset view is unchanged.
  - Sources: https://github.com/mrdoob/three.js/issues/25662

- **Global clipping planes are projected with the wrong camera in XR** (`fm_threejs_xr_global_clipping_planes_use_parent_camera`; engine threejs; platforms web, vr; code type js_ts; game types vr_interaction)
  - Symptom: Renderer-level clipping planes cut the scene incorrectly during an XR session or when the camera is an ArrayCamera, because the planes are projected with the main camera instead of each sub camera.
  - Fix: Update to the release with pull request 25272, which projects the planes per sub camera. Until then, use local material clipping planes, which are evaluated later and already use the sub cameras.
  - Root cause: Global clipping planes are projected once early in render, before the per-eye cameras are known, while local planes are projected per camera.
  - Self-check (runtime): Enter XR with one global clipping plane and compare each eye with the desktop view. Pass when: Both eyes clip along the same world plane as the desktop view.
  - Sources: https://github.com/mrdoob/three.js/issues/25267, https://github.com/mrdoob/three.js/pull/25272

- **lookAt on the camera does not aim the view in WebXR** (`ch_threejs_webxr_lookat_moves_reference_space`; engine threejs; platforms web, vr; code type js_ts; game types vr_interaction)
  - Symptom: Calling lookAt on the camera in WebXR does not turn the player toward a target, and after the headset moves the result changes. Rotating a camera rig around its origin also shifts the player sideways.
  - Fix: Treat the camera rig, the parent of the XR camera, as the reference space. To face a target, both rotate and translate the rig so the camera, which sits wherever the user stands inside the reference space, ends up at the desired position and orientation. Do not set the XR camera transform directly.
  - Root cause: In WebXR the headset pose sets the camera; code can only move the reference space, and rotating a reference space moves any user who is not standing at its origin.
  - Self-check (runtime): Stand away from the rig origin in XR and run the aim routine toward a marker. Pass when: The view faces the marker without the player being displaced.
  - Sources: https://github.com/mrdoob/three.js/issues/30029

- **camera.getWorldPosition returns the wrong result in XR** (`fm_threejs_xr_camera_world_position_counted_twice`; engine threejs; platforms web, vr; code type js_ts; game types vr_interaction)
  - Symptom: After a three.js upgrade, camera.getWorldPosition and similar world getters return wrong values in XR when the camera has a parent, which also breaks features that rely on camera world coordinates such as PositionalAudio.
  - Fix: Update to the release containing pull request 22362. As a check, compare the camera world position with the XR camera world matrix rather than trusting a parented camera local transform.
  - Root cause: A change copied the XR camera global matrix into the camera local position, rotation and scale, so a parent transform was applied a second time.
  - Self-check (runtime): Parent the XR camera to a moved rig and log getWorldPosition. Pass when: The logged position matches the headset position in world space.
  - Sources: https://github.com/mrdoob/three.js/issues/23597, https://github.com/mrdoob/three.js/pull/22362

- **Controller ray alternates valid and invalid values after re-entering XR** (`fm_babylon_webxr_observers_survive_session_reentry`; engine babylon; platforms web, vr; code type js_ts; game types vr_interaction)
  - Symptom: In Babylon.js WebXR, controller.getWorldPointerRayToRef returns correct grip ray values at first, but after exiting and re-entering immersive mode it alternates between valid and invalid values each frame.
  - Fix: This is by design: observers stay registered across sessions. Remove frame observers when the session or controller goes away, for example clear the onXRFrame observer from onControllerRemoved, or track observers so they are removed on detach as WebXRAbstractFeature does.
  - Root cause: Observables fire every time their event fires and are not cleared when a session ends, so re-entering adds duplicate observers that write stale data.
  - Self-check (runtime): Enter XR, exit, re-enter, and log the grip ray origin every frame. Pass when: Every frame reports a valid, smoothly changing origin.
  - Sources: https://github.com/BabylonJS/Babylon.js/issues/9210

- **2D rendering is broken after exiting XR with multiview on Quest 2** (`fm_babylon_multiview_2d_broken_after_exit_xr`; engine babylon; platforms web, vr; code type js_ts; game types vr_interaction)
  - Symptom: On the Quest 2 browser, after leaving a WebXR session with multiview enabled, the normal scene renders with textures and lighting stretched toward a single point.
  - Fix: Update to the Babylon.js version that includes pull request 12126, which restores the non-XR render state after a multiview session.
  - Root cause: Multiview binds array render targets and shader variants for the XR layer; if that state is not undone on exit, the 2D pass keeps sampling as if it were multiview.
  - Self-check (runtime): On Quest 2, enter and exit a multiview XR session and screenshot the 2D scene. Pass when: The 2D scene looks the same as before entering XR.
  - Sources: https://github.com/BabylonJS/Babylon.js/issues/12067, https://github.com/BabylonJS/Babylon.js/pull/12126

- **Scene clearColor is not used in WebXR with multiview on Quest** (`fm_babylon_multiview_ignores_scene_clear_color`; engine babylon; platforms web, vr; code type js_ts; game types vr_interaction)
  - Symptom: With multiview enabled in a Quest WebXR session, the background is not cleared to the scene clearColor.
  - Fix: Update to the version with pull request 13554. Until then, draw a background mesh or skybox instead of relying on the clear color in multiview XR.
  - Root cause: The multiview path renders into an array framebuffer and skipped the scene clear, so the configured clear color never reached the XR layer.
  - Self-check (runtime): Set a distinctive clearColor, enter multiview XR on Quest, and sample empty background pixels. Pass when: Background pixels match the clearColor.
  - Sources: https://github.com/BabylonJS/Babylon.js/issues/13546, https://github.com/BabylonJS/Babylon.js/pull/13554

- **Node parented to the XR camera is positioned incorrectly** (`fm_babylon_child_of_xr_camera_shakes`; engine babylon; platforms web, vr; code type js_ts; game types vr_interaction)
  - Symptom: An object parented to the Babylon.js XR camera shakes or sits in the wrong place in some cases, for example a HUD or held item attached to the head.
  - Fix: Update to the version with pull request 14037. If stuck on an older version, attach the object to the scene and copy the XR camera world transform each frame instead of parenting.
  - Root cause: The XR camera transform is driven by the headset pose each frame, and children computed from a stale or differently composed camera matrix drift relative to the head.
  - Self-check (runtime): Parent a marker to the XR camera and move the head while recording its screen position. Pass when: The marker stays fixed relative to the view with no shaking.
  - Sources: https://github.com/BabylonJS/Babylon.js/issues/14016, https://github.com/BabylonJS/Babylon.js/pull/14037

- **PBR reflections are broken when rendering multiview in WebXR** (`fm_babylon_multiview_pbr_reflections_broken`; engine babylon; platforms web, vr; code type js_ts; game types vr_interaction)
  - Symptom: On Quest 2 with the WebXR layers feature and multiview, reflections on PBR materials render incorrectly, along with skybox and environment problems.
  - Fix: Update to the version with pull request 11948. Test PBR reflections in the headset with multiview on and off before shipping.
  - Root cause: Reflection lookups depend on the view direction and eye, and the multiview shader path did not compute them per eye.
  - Self-check (runtime): View a reflective PBR sphere in multiview XR and compare with multiview off. Pass when: Reflections match between the two modes for each eye.
  - Sources: https://github.com/BabylonJS/Babylon.js/issues/11947, https://github.com/BabylonJS/Babylon.js/pull/11948

- **Model disappears when WebXR starts in the new Babylon Viewer** (`fm_babylon_viewer_suspends_render_loop_in_webxr`; engine babylon; platforms web, vr; code type js_ts; game types vr_interaction)
  - Symptom: Starting WebXR from custom code in the new Babylon Viewer switches the device into XR, but the 3D model is no longer shown. Seen on Android Chrome.
  - Fix: Add the render-when-idle attribute to the babylon-viewer element so the Viewer does not suspend its render loop. The Viewer pauses rendering when nothing it watches, such as the main camera pose, changes, and it does not know about an XR camera added by custom code.
  - Root cause: A power-saving idle detector only watches state it owns, so externally driven rendering such as XR looks idle and gets suspended.
  - Self-check (runtime): Start XR in the Viewer and move the headset. Pass when: The model stays visible and updates with head motion.
  - Sources: https://forum.babylonjs.com/t/initialising-webxr-in-new-babylonjs-viewer/60464

- **WebXR cannot render to a second canvas for a spectator view** (`fm_babylon_webxr_second_canvas_not_supported`; engine babylon; platforms web, vr; code type js_ts; game types vr_interaction)
  - Symptom: Trying to show a desktop spectator view of a Babylon.js WebXR session on a second canvas does not work.
  - Fix: Render XR and the spectator camera on the same canvas using the scene activeCameras array with an arc-rotate camera and the XR camera. The engine cannot switch rendering context, so a custom second canvas will not work.
  - Root cause: The engine is tied to one WebGL context, so a second canvas means a second context that the XR session cannot share.
  - Self-check (runtime): Run XR with a spectator camera in activeCameras on one canvas. Pass when: Both the headset view and the spectator view render correctly.
  - Sources: https://github.com/BabylonJS/Babylon.js/issues/10560

- **Quest 3 Air Link shifts the passthrough alpha mask vertically** (`fm_quest_air_link_passthrough_alpha_mask_offset`; engine vr; platforms vr, pc; code type python; game types vr_interaction)
  - Symptom: In Blender VR on a Quest 3 over Meta Air Link, the passthrough alpha mask is offset vertically, and the view can flicker or wobble.
  - Fix: Use a USB-C Link cable instead of Air Link, which avoids the offset, and turn off Asynchronous Spacewarp to reduce flicker and wobble. The tracker closed this as an external Meta Air Link bug.
  - Root cause: The streamed video path can composite the alpha mask with a different vertical alignment than the rendered frame, so the passthrough cutout no longer lines up.
  - Self-check (runtime): View passthrough in VR over Air Link and over USB-C Link. Pass when: The passthrough mask lines up with the rendered content.
  - Sources: https://projects.blender.org/blender/blender/issues/168561

### Wave 24 challenge nodes (12)

Added by Wave 24 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **XRWebGLLayer reports a 1x1 framebuffer at session start on Vision Pro** (`fm_webxr_vision_pro_initial_framebuffer_size_1x1`; engine web; platforms vr; code type js_ts; game types vr_interaction)
  - Symptom: On Apple Vision Pro, framebufferWidth and framebufferHeight of a new XRWebGLLayer read 1x1 right after the layer is created, while Quest Browser reports the real size. Code that sizes render targets from that first reading allocates tiny buffers.
  - Fix: Read the framebuffer size again inside the XR frame loop, or update to a WebKit version with the fix (WebKit bug 297108, not yet in the visionOS 26 RC at the time of the report).
  - Root cause: The layer's framebuffer size is not known until the session has produced frames on that browser.
  - Self-check (runtime): Start an immersive session on Vision Pro and log the framebuffer size at creation and on the first frames. Pass when: Render targets match the size reported during frames.
  - Sources: https://github.com/immersive-web/webxr/issues/1410

- **Controllers connected before the session starts may not raise the first inputsourceschange** (`ch_webxr_initial_inputsourceschange_can_be_missed`; engine web; platforms vr; code type js_ts; game types vr_interaction)
  - Symptom: If controllers are already connected when an XR session starts, the initial inputsourceschange event can fire before user code has attached its listener, so controllers never get set up.
  - Fix: After the session starts, read session.inputSources to pick up already connected inputs, and also listen for inputsourceschange for later changes.
  - Root cause: The session exists and can update its input source list before the promise resolves and user code can subscribe.
  - Self-check (runtime): Start a session with controllers already on and check that controller models appear without moving or reconnecting them. Pass when: Controllers are set up from the start.
  - Sources: https://github.com/immersive-web/webxr/issues/961

- **Requesting a frame on an ended XR session silently returns 0** (`ch_webxr_request_animation_frame_on_ended_session_returns_zero`; engine web; platforms vr; code type js_ts; game types vr_interaction)
  - Symptom: After an XR session ends, calling session.requestAnimationFrame does not throw; Chrome returns a null handle of 0 and the callback never runs, so cleanup code that waits for the next frame hangs.
  - Fix: Check that the session has not ended before requesting frames, and cancel or clean up on the session end event instead of waiting for another frame.
  - Root cause: The spec left the ended-session behavior undefined, and returning a null handle was kept for compatibility.
  - Self-check (runtime): End the session and request a frame, then check the returned handle and whether the callback runs. Pass when: No code waits on a frame from an ended session.
  - Sources: https://github.com/immersive-web/webxr/issues/1168

- **VR controllers move in a staircase pattern in large world coordinates** (`fm_webxr_large_world_coordinates_staircase_controllers`; engine web; platforms vr; code type js_ts; game types vr_interaction)
  - Symptom: When a reference space offset is built from global coordinates in the millions, controllers move in steps instead of smoothly.
  - Fix: Work in a local coordinate system with an origin near the player, and convert to global coordinates only when needed.
  - Root cause: XRRigidTransform and offset reference spaces use 32-bit floats, which cannot represent millimeter detail at global scale.
  - Self-check (runtime): Move a controller slowly in the headset and record its position each frame. Pass when: Positions change smoothly without repeated identical steps.
  - Sources: https://github.com/immersive-web/webxr/issues/1399

- **Mouse raycasts are offset after entering VR mode** (`fm_webxr_mouse_raycast_offset_in_immersive_mode`; engine web; platforms vr, web; code type js_ts; game types vr_interaction)
  - Symptom: A raycast from the mouse cursor works in the browser, but after entering VR mode the ray is offset from the cursor, and the offset is different and bigger on mobile WebXR.
  - Fix: In an immersive session, build the ray from XR input events and the input source pose instead of setFromCamera with the mouse position.
  - Root cause: setFromCamera uses the 2D canvas camera, which does not match the XR view or input pose.
  - Self-check (runtime): Enter VR and point at known targets with the interaction ray. Pass when: The ray hits the target being pointed at.
  - Sources: https://github.com/immersive-web/webxr/issues/1300

- **Submitting empty XR frames can make the headset show an error or exit** (`ch_webxr_empty_frames_treated_as_unresponsive`; engine web; platforms vr; code type js_ts; game types vr_interaction)
  - Symptom: A page that requests XR animation frames but draws nothing can make Chrome show its immersive error page, and on Quest the OS may forcibly exit the experience.
  - Fix: Draw something on every XR frame callback, such as a simple loading graphic during expensive startup or transitions.
  - Root cause: Platforms treat frames with no drawn content as an unresponsive experience.
  - Self-check (runtime): Record whether each XR frame callback draws to the base layer during loading and transitions. Pass when: Every XR frame draws content.
  - Sources: https://github.com/immersive-web/webxr/issues/1401

- **Objects meant for one eye render in both eyes in three.js after r169** (`fm_threejs_eye_layers_inherited_by_both_eyes`; engine threejs; platforms vr, web; code type js_ts; game types vr_interaction)
  - Symptom: Stereo setups that put left-eye objects on layer 1 and right-eye objects on layer 2 worked in three.js r169, but from r170 each eye renders layers 0, 1 and 2, so both eyes see both objects.
  - Fix: Put each object on layer 1 or 2, but do not enable those layers on the main camera; WebXRManager enables the right layer on each eye camera.
  - Root cause: Since r170, layers explicitly enabled on the main camera are inherited by the XR sub cameras, so both eye cameras get mask layers 1 and 2.
  - Self-check (runtime): Render a scene with per-eye layers in a headset or emulator and capture each eye. Pass when: Each eye shows only its own layer plus layer 0.
  - Sources: https://github.com/mrdoob/three.js/issues/31434

- **Node materials render with the same camera for both eyes in WebXR** (`fm_threejs_node_materials_same_camera_both_eyes`; engine threejs; platforms vr, web; code type js_ts; game types vr_interaction)
  - Symptom: With WebGLRenderer and WebGLNodesHandler, node materials have no stereo disparity in immersive VR: both eyes draw them from the same camera, while classic materials in the same scene are correct. Since r187 the right eye shows the left eye's view.
  - Fix: Update to a version with a fix, or use the reported workaround that sets the node frame camera per eye in the handler's before-render callback.
  - Root cause: render() calls the nodes handler's renderStart before it replaces the camera with the XR camera, so node materials use a non-stereo camera.
  - Self-check (runtime): View a node-material object and a classic-material object in a headset and compare the two eyes. Pass when: Node materials show stereo disparity like classic materials.
  - Sources: https://github.com/mrdoob/three.js/issues/35403

- **Repeated controller profile swaps crash the three.js XR render loop** (`fm_threejs_controller_profile_hot_swap_crashes_render_loop`; engine threejs; platforms vr, web; code type js_ts; game types vr_interaction)
  - Symptom: When an XR input source's interaction profile swaps repeatedly in one session (A to B to A to B), XRControllerModelFactory throws "Cannot read properties of undefined (reading 'quaternion')" and the XR animation loop stops. The second re-add of an already loaded profile crashes.
  - Fix: Update three.js if a fix is released; until then, guard model updates so a stale visual-response node does not stop rendering, and test controller disconnect and reconnect.
  - Root cause: On the second re-add, the motion controller's visual-response node references point at scene nodes that were disposed.
  - Self-check (runtime): In a runtime that can hot-swap profiles, swap profiles four times and keep rendering. Pass when: Rendering continues after repeated swaps.
  - Sources: https://github.com/mrdoob/three.js/issues/34264

- **Controller haptics do not work if the XR session started with hand tracking** (`fm_threejs_haptics_missing_when_session_starts_with_hands`; engine threejs; platforms vr, web; code type js_ts; game types vr_interaction)
  - Symptom: In three.js r170, if an immersive session starts with hand tracking and the player later picks up controllers, the controllers' hapticActuators do not work.
  - Fix: Update to a three.js version that includes the fix referenced from issue 29860.
  - Root cause: Controller input state created for hand tracking was not refreshed when controllers were picked up later.
  - Self-check (runtime): Start a session with hands only, pick up controllers, and trigger a haptic pulse. Pass when: The controller vibrates.
  - Sources: https://github.com/mrdoob/three.js/issues/29861, https://github.com/mrdoob/three.js/issues/29860

- **Custom controller models duplicate when system UI is shown** (`ch_webxr_duplicate_controllers_behind_system_ui`; engine web; platforms vr; code type js_ts; game types vr_interaction)
  - Symptom: When a system or trusted UI appears over a WebXR experience, the system's controllers are drawn on top of the experience's custom controller models, so players see two pairs of controllers.
  - Fix: Hide custom controller models when the session reports that visibility changed to hidden or visible-blurred, and show them again when it returns to visible.
  - Root cause: Many experiences do not react to visibility changes when system UI takes over input.
  - Self-check (runtime): Open the system menu during a session and capture the view. Pass when: Only one pair of controllers is visible.
  - Sources: https://github.com/immersive-web/webxr/issues/1311

- **Buttons inside a BillboardGui do not respond to clicks** (`fm_roblox_billboardgui_buttons_not_clickable`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: A TextButton or ImageButton inside a BillboardGui created by script cannot be clicked. BillboardGuis made in Studio work because they default Active to true, while script-created ones default to false.
  - Fix: Set BillboardGui.Active to true, and keep Active true on the button. Parent the BillboardGui to PlayerGui (for example through StarterGui) and use Adornee to attach it to a part in the world.
  - Root cause: Descendants of a BillboardGui receive input only if Active is true on both the BillboardGui and the button, and interactive elements must be under PlayerGui.
  - Self-check (runtime): Click each button inside every script-created BillboardGui in a play test. Pass when: Every button receives the click.
  - Sources: https://github.com/elttob/Fusion/issues/213, https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/BillboardGui.yaml

### Wave 26 challenge nodes (12)

Added by Wave 26 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Godot VR view flashes black over Meta Link or has wrong perspective on SteamVR** (`fm_godot_xr_meta_link_black_flashes_steamvr_projection`; engine godot; platforms vr, pc; code type gdscript; game types any)
  - Symptom: In Godot 4.6.1 with a wired Quest 2, the headset intermittently flashed black, although the desktop preview looked normal. Another setup had wrong perspective under SteamVR.
  - Fix: For Meta Link, select an earlier OpenXR version in Godot's OpenXR settings; the maintainer suggested 1.0.47 as a workaround. For the SteamVR perspective bug, update SteamVR, or turn off dynamic resolution in the OpenXR project settings, or switch from the Compatibility renderer to the Mobile renderer.
  - Root cause: The Meta Link flashing was attributed to Meta's behavior with OpenXR 1.1.54 or later; the separate perspective error was a SteamVR bug.
  - Self-check (runtime): Run the VR scene on each supported runtime, capture stereo frames through the headset rather than relying on the desktop mirror, and check frame validity and projection. Pass when: No black frames appear between rendered frames, and both eyes show a correctly projected scene under Meta Link and SteamVR.
  - Sources: https://github.com/GodotVR/godot-xr-tools/issues/790

- **Godot VR comfort vignette flickers across the whole view after upgrading to 4.3** (`fm_godot_xr_comfort_vignette_reverse_z`; engine godot; platforms vr; code type gdscript, glsl_hlsl_wgsl; game types any)
  - Symptom: After moving from Godot 4.2.2 to 4.3, the comfort vignette flickered over the entire viewport even when the player stood still.
  - Fix: Change the vignette shader so the offset divides by the w component, v.xy += eye.xy / eye.w, and set POSITION = vec4(v.xy, 1.0, 1.0). Both shader edits are required.
  - Root cause: The vignette shader's depth and coordinate calculation did not match the newer Godot rendering; the maintainer changed it for reverse-Z with Godot 4.3 as the minimum version.
  - Self-check (runtime): Render the vignette while the player is stationary and while moving, and compare the center and edge pixels in each eye. Pass when: The center stays clear in both states, and the darkened area covers the edges only as configured.
  - Sources: https://github.com/GodotVR/godot-xr-tools/issues/668

- **Godot VR climbing stops working on static walls after switching to Jolt** (`fm_godot_xr_jolt_static_climbing_walls`; engine godot; platforms vr, pc; code type gdscript; game types vr_interaction)
  - Symptom: With Jolt physics enabled, other VR movement still worked, but the player could not climb. Climbing worked with the default physics.
  - Fix: Enable advanced settings in Project Settings and turn on the Jolt collision option that lets areas detect static bodies, then retest climbing.
  - Root cause: XRToolsFunctionPickup looks for a pick_up method on colliding bodies. With Jolt, areas did not detect StaticBody3D by default, although they still detected rigid bodies and character bodies.
  - Self-check (runtime): In a test scene with a static climbable wall, a rigid climbable body and other movement zones, simulate a grab on each climbable object. Pass when: The player grabs and climbs both the static wall and the rigid body.
  - Sources: https://github.com/GodotVR/godot-xr-tools/issues/632

- **Godot VR pointer motion events reach 2D panels without pressure** (`fm_godot_xr_viewport_pointer_missing_pressure`; engine godot; platforms vr; code type gdscript; game types vr_interaction)
  - Symptom: A 2D drawing tool placed on a VR panel uses pointer pressure to set line darkness, but the viewport's emulated mouse motion did not set that value.
  - Fix: In the viewport pointer's _on_pointer_moved() function, set the emulated event pressure with event.set_pressure(mouse_mask), or update to a toolkit version containing the change.
  - Root cause: The viewport synthesized mouse motion events but copied only part of a normal mouse event, leaving out pressure.
  - Self-check (runtime): Send pointer-moved events through the VR panel with the select button held and released, and record event.pressure in the 2D control. Pass when: Pressure is 1 while the button is held and 0 when it is released.
  - Sources: https://github.com/GodotVR/godot-xr-tools/issues/199

- **Godot VR poke finger trails the tracked controller by a physics frame** (`fm_godot_xr_poke_lags_controller_update_order`; engine godot; platforms vr; code type gdscript; game types vr_interaction)
  - Symptom: In Godot 3, the VR poke object visibly lagged behind the fingertip. Joining it to the hand with a PinJoint behaved like a loose rubber band.
  - Fix: Update to Godot 4, where the maintainer reported the behavior fixed. Avoid driving the visual poke through a PinJoint.
  - Root cause: The order of updates read stale controller data: _physics_process ran before _process, and the controller itself was repositioned during its own _process.
  - Self-check (runtime): Move the tracked controller in a test and record the controller position and the poke position at the end of each rendered frame. Pass when: When nothing blocks the finger, the poke position matches the current controller position in the same frame.
  - Sources: https://github.com/GodotVR/godot-xr-tools/issues/328

- **VR player cannot reach the menu used to calibrate height** (`fm_godot_xr_height_calibration_unreachable_menu`; engine godot; platforms vr; code type gdscript; game types any)
  - Symptom: Players often could not adjust their height because the height-setting menu itself was out of reach.
  - Fix: Use Godot XR Tools with automatic height calibration from PR #475, which captures height when the main scene loads.
  - Root cause: Calibration depended on the player already being at a height where the calibration controls were reachable.
  - Self-check (runtime): Start the game at several simulated headset heights and record the calibrated height and the reachability of the first menu. Pass when: Every tested height is calibrated without requiring the player to reach a fixed menu first.
  - Sources: https://github.com/GodotVR/godot-xr-tools/issues/375

- **A-Frame scene is empty after leaving VR on Quest 2** (`fm_aframe_exit_vr_empty_scene_render_target`; engine web; platforms vr, web; code type js_ts; game types any)
  - Symptom: In A-Frame 1.7.0, exiting VR on the Quest 2 browser left an empty scene showing only the VR button, with no console errors. Entering VR again showed the scene.
  - Fix: Update to an A-Frame build containing the fix, which sets isPresent = false before calling setRenderTarget when leaving VR.
  - Root cause: A change in A-Frame's super three.js fork, introduced when moving to THREE r173, restored rendering incorrectly on session exit. Testing only in the emulator missed it.
  - Self-check (runtime): On a real headset, enter and exit VR several times and capture the page after each exit. Pass when: The non-VR scene is visible after every exit without re-entering VR.
  - Sources: https://github.com/aframevr/aframe/issues/5678

- **A-Frame spatial anchor resets the anchored object's scale to one** (`fm_aframe_spatial_anchor_resets_object_scale`; engine web; platforms vr, web; code type js_ts; game types vr_interaction)
  - Symptom: In A-Frame 1.6.0, attaching the anchored component to a scaled object and creating an anchor reset that object's scale to 1.
  - Fix: Put the scaled object inside a parent a-entity and attach anchored to the parent, or set the object's dimensions instead of scale. Later builds include the fix proposed in PR #5633.
  - Root cause: Each tick, the anchored component copied the anchor pose matrix onto the whole object and decomposed it into position, rotation and scale, and the anchor pose has unit scale.
  - Self-check (runtime): Anchor an entity with a non-unit scale, advance several XR frames, and read its resulting world scale. Pass when: The visible object keeps its original scale while following the anchor's position and rotation.
  - Sources: https://github.com/aframevr/aframe/issues/5630

- **A-Frame objects draw in the wrong order in Vision Pro VR** (`fm_aframe_vision_pro_depth_order_antialias`; engine web; platforms vr, web; code type js_ts; game types any)
  - Symptom: A-Frame 1.6.0 on Apple Vision Pro rendered immersive scenes with broken occlusion, and objects disappeared when looking up. The same scene worked in the flat browser view.
  - Fix: Explicitly enable antialiasing with renderer="antialias: true" on a-scene, and retest on the current visionOS release.
  - Root cause: A change made A-Frame classify Vision Pro as a mobile device, and A-Frame disables antialiasing by default on mobile devices. Enabling antialiasing removed the depth problem; the deeper reason was not stated.
  - Self-check (runtime): Enter an immersive VR session on Vision Pro, render overlapping objects, then look up and back down while comparing captured frames. Pass when: Nearer objects occlude farther ones, and the scene remains visible when the view tilts up.
  - Sources: https://github.com/aframevr/aframe/issues/5530

- **Web audio goes silent in immersive VR on Apple Vision Pro** (`fm_webxr_vision_pro_audio_context_suspended`; engine babylon; platforms vr, web; code type js_ts; game types any)
  - Symptom: In a Babylon.js WebXR scene on Vision Pro, sounds played in the normal view but not in immersive mode, and sounds triggered in VR all played together after exiting.
  - Fix: Resume the audio context when entering immersive VR, and check that the audio engine resumes it.
  - Root cause: Safari on Vision Pro suspended the Web Audio context when entering immersive mode; this affected Web Audio generally, not only Babylon.js.
  - Self-check (runtime): Play and interact with sounds before, during and after an immersive session, logging AudioContext state each time. Pass when: The context is running during the immersive session and sounds play immediately instead of piling up until exit.
  - Sources: https://github.com/BabylonJS/Babylon.js/issues/14927

- **Roblox VR head and hand gestures fail with server authority or client-only settings** (`fm_roblox_vr_avatar_gestures_server_authority`; engine roblox; platforms roblox, vr; code type luau; game types vr_interaction)
  - Symptom: VR players' head and hand gestures do not replicate, or custom VR rigs and weapons conflict with the default tracked animation.
  - Fix: Set VRService.AvatarGestures on the server. Set it to false for custom rigs or weapon systems incompatible with IK-driven gestures, and also when Workspace.AuthorityMode is Server; in that case send head and hand tracking to the server yourself if needed.
  - Root cause: AvatarGestures relies on the VR player's client owning the physics of the parts that track the head and hands, which conflicts with server authority.
  - Self-check (runtime): Run a server and a VR client, inspect AvatarGestures on the server, and record replicated head and hand transforms. Pass when: AvatarGestures has the intended server value, and head and hand motion matches the chosen authority mode.
  - Sources: https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/VRService.yaml

- **Roblox Studio does not start a VR test on a connected headset** (`fm_roblox_studio_vr_openxr_runtime_after_launch`; engine roblox; platforms roblox, vr, pc; code type luau; game types any)
  - Symptom: Roblox Studio fails to use a VR headset for testing when the headset or OpenXR runtime was configured after Studio launched, or when several headsets are installed.
  - Fix: Connect the headset and set exactly one active OpenXR runtime before launching Studio. If Studio is already open, quit and repeat the setup in that order.
  - Root cause: Studio needs the OpenXR runtime to be configured before it starts. With multiple headsets, only the runtime for the headset being tested should be configured.
  - Self-check (runtime): Start a Studio VR test as a preflight check and verify that the headset session begins; use Device Simulator only for separate checks without a headset. Pass when: The test session runs on the intended headset.
  - Sources: https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/studio/testing-modes.md

### Wave 30 challenge nodes (8)

Added by Wave 30 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **A Roblox game with a custom camera does not work properly in VR** (`fm_roblox_vr_custom_camera_missing_vr_support`; engine roblox; platforms roblox, vr; code type luau; game types any)
  - Symptom: In a VR headset the camera does not follow the headset or behaves incorrectly, while desktop play is fine.
  - Fix: Merge the current default VR camera scripts into the custom camera, or switch back to the default camera scripts. Custom cameras opt out of future default script updates and must be merged manually. Avoid keyboard-only actions and use InputAction bindings that support multiple input sources.
  - Root cause: Older custom PlayerScripts may not include the current camera scripts that support VR.
  - Self-check (runtime): Enter VR with the custom camera and with the default camera scripts and compare headset tracking. Pass when: The VR camera follows the headset correctly.
  - Sources: https://create.roblox.com/docs/production/publishing/vr-guidelines

- **A Godot XR Tools player falls through a floor that is a RigidBody3D** (`fm_godot_xr_player_falls_through_rigidbody_floor`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: After adding direct movement, the VR player falls through the floor even when collision layers match.
  - Fix: Make the ground a StaticBody3D, and place it so the player does not start embedded in it. A 1 meter thick ground centered at the origin puts the feet half a meter inside the ground.
  - Root cause: A RigidBody3D floor is affected by gravity and falls away under the player, and starting inside the floor can also break the collision.
  - Self-check (runtime): Start the VR player on the floor and check whether the player stays on it. Pass when: The player stands on the floor.
  - Sources: https://github.com/GodotVR/godot-xr-tools/issues/413

- **Godot XR Tools editor scripts change snap-zone objects before the game runs** (`fm_godot_xr_tool_scripts_change_snap_zone_in_editor`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: An object placed in a snap zone gets stuck at the last held position when released, and cannot be picked up again.
  - Fix: Update to a Godot XR Tools version that stops editor execution from changing snap-zone physics. Scenes already opened in the editor may have saved the changed physics layers and freeze state, so restore those scenes.
  - Root cause: The @tool annotation made pickup functions run in the editor, which changed physics layers and freeze state on the initial snap-zone object.
  - Self-check (runtime): Open a scene with an initial snap-zone object, play, pick it up and release it. Pass when: The released object is not frozen and can be picked up again.
  - Sources: https://github.com/GodotVR/godot-xr-tools/issues/434

- **Godot XR Tools grab points fail when a pickable object is the parent of another pickable** (`fm_godot_xr_grab_points_fail_when_pickable_parent_is_pickable`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: Holding a child pickable behaves as if it has no grab points, while the same child works in its own scene.
  - Fix: In an overridden pickup function on Godot 4, call super() so the base pickable behavior still runs.
  - Root cause: An override that does not call the parent implementation skips grab-point handling.
  - Self-check (runtime): Grab the child pickable while it is parented to another pickable. Pass when: The hand snaps to the grab point.
  - Sources: https://github.com/GodotVR/godot-xr-tools/issues/617

- **WebXR rejects the local-floor reference space unless it was requested as a session feature** (`fm_webxr_local_floor_must_be_requested_as_feature`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: requestReferenceSpace fails for local-floor, bounded-floor or unbounded, while viewer and local work.
  - Fix: Request local-floor as a required or optional feature in requestSession. It is not enabled by default, so requestReferenceSpace rejects it unless the session asked for it.
  - Root cause: Only viewer and local reference spaces are enabled by default.
  - Self-check (runtime): Request a session with and without the local-floor feature, then request the local-floor reference space. Pass when: local-floor succeeds when it was requested as a feature and the device supports it.
  - Sources: https://github.com/immersive-web/webxr/issues/955

- **An A-Frame mouse cursor can fire mouseenter after entering VR** (`fm_aframe_cursor_mouseenter_fires_in_vr`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: Desktop hover effects appear in VR even though the player is using controllers or hands.
  - Fix: Ignore mouse cursor intersections while in a headset VR session, but do not treat every vr-mode as headset VR, because desktop fullscreen also reports vr-mode while the mouse is still valid. One proposed approach tracks whether the mouse has moved since entering VR.
  - Root cause: The cursor raycaster stays in the scene in VR, pointing where the mouse last was, and can still emit intersections.
  - Self-check (runtime): Enter VR on a headset with the mouse last pointing at a hover target, and check for mouseenter. Pass when: Headset VR does not fire mouse hover events from the leftover cursor ray.
  - Sources: https://github.com/aframevr/aframe/issues/5411

- **A-Frame screenshot flipping shifts the image by one pixel and can throw an ImageData error** (`fm_aframe_screenshot_vertical_flip_off_by_one`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: A screenshot is flipped vertically but shifted by one row, and sometimes ImageData fails because the data length is not a multiple of 4.
  - Fix: Flip rows with height - 1 - y instead of height - y, so row 0 maps to the last row and the last row maps to row 0.
  - Root cause: The flip read from height - y, which is out of bounds for y = 0 and starts at row 1 for the last row.
  - Self-check (runtime): Take a screenshot and compare the top and bottom rows with the rendered frame. Pass when: The screenshot is flipped without a one-pixel shift, and ImageData accepts the buffer.
  - Sources: https://github.com/aframevr/aframe/issues/5789

- **The WebXR emulator fails to compile Godot shaders that require multiview** (`fm_godot_webxr_emulator_fails_on_multiview`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: A Godot WebXR export works in a real headset, but entering VR in the browser emulator fails with a shader error about GL_OVR_multiview2.
  - Fix: Use Godot 4.8 or later, which has a WebXR mode that renders without multiview, when testing with the emulator. Godot 4.7.2 did not have that mode.
  - Root cause: The emulator does not support the multiview shader extension that the WebXR path used.
  - Self-check (runtime): Enter VR in the emulator on the Godot version used for the export. Pass when: The emulator enters VR without the multiview shader compile error.
  - Sources: https://github.com/GodotVR/godot-xr-tools/issues/904

### Wave 32 challenge nodes (5)

Added by Wave 32 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **PlayCanvas AR sessions render at a higher resolution than expected** (`fm_playcanvas_ar_session_resolution_follows_framebuffer_scale`; engine playcanvas; platforms web, mobile; code type js_ts; game types any)
  - Symptom: When an AR session starts, the rendered resolution is higher than the resolution used outside XR, which costs performance.
  - Fix: Tune graphicsDevice.maxPixelRatio, which the XR manager uses when it sets the device resolution from the XR framebuffer size. The maintainers also discussed a scale option on xrManager.start, or using the default scale WebXR provides.
  - Root cause: On session start, the XR manager changes the graphics device resolution to the XR layer's framebuffer width and height, and the WebXR layer can use a framebuffer scale factor.
  - Self-check (runtime): Start an AR session on a phone and compare the drawing buffer size with the size before the session. Pass when: The AR drawing buffer size matches the intended resolution scale.
  - Sources: https://github.com/playcanvas/engine/issues/4775

- **three.js TSL cameraPosition fails on the first render with an ArrayCamera, as used by WebXR** (`fm_threejs_tsl_camera_position_fails_first_arraycamera_render`; engine threejs; platforms vr; code type js_ts; game types any)
  - Symptom: With WebGPURenderer r185, a material whose node graph uses the TSL cameraPosition node fails on the first render with an ArrayCamera. The console shows "THREE.TSL: TypeError: Cannot destructure property 'camera' of 'undefined' as it is undefined", and the material does not render correctly. In VR this happens when materials are first compiled during an XR session.
  - Fix: Update to a three.js version that fixes the frameless update call. Until then, compile the materials once with a normal camera before entering XR, or avoid the TSL cameraPosition node in materials first built during an XR session. The suggested fix initializes the uniform array buffer through the class implementation instead of the possibly replaced instance update method.
  - Root cause: For an ArrayCamera, cameraPosition registers a render-update callback that destructures the frame. Node.onUpdate replaces the node's update method with that callback. UniformArrayNode.setup then initializes its buffer by calling update without a NodeFrame, so the callback receives frame undefined and throws during the shader build.
  - Self-check (runtime): Create a WebGPURenderer, use a material that references TSL cameraPosition, and render with an ArrayCamera of two sub-cameras. Check the console on the first render. No XR device is needed. Pass when: The first render with an ArrayCamera builds the shader without the destructuring error, and the material renders.
  - Sources: https://github.com/mrdoob/three.js/issues/33957

- **three.js Line2 and LineSegments2 fail to compile their shader when rendered with an ArrayCamera** (`fm_threejs_line2_shader_fails_with_arraycamera_in_webxr`; engine threejs; platforms vr; code type js_ts; game types any)
  - Symptom: A WebXR controller line drawn with Line2 or LineSegments2 works with a normal perspective camera, but fails with a shader compile error when the XR session starts.
  - Fix: Test Line2 materials with an ArrayCamera, not only with a perspective camera, and update to a three.js version that fixes the ArrayCamera shader path.
  - Root cause: The generated shader referenced cameraProjectionMatrix before it was set in trimSegment. The WebXR manager renders with an ArrayCamera, so the bug appeared only when XR started, although it is a general ArrayCamera bug.
  - Self-check (runtime): Render a Line2 with an ArrayCamera outside XR and check the shader compile log. Pass when: The Line2 shader compiles and the line renders with an ArrayCamera.
  - Sources: https://github.com/mrdoob/three.js/issues/31084

- **Babylon.js multipoint 6DoF scaling and moving behave wrongly in XR** (`fm_babylon_multipoint_6dof_wrong_in_xr`; engine babylon; platforms vr; code type js_ts; game types any)
  - Symptom: In XR, scaling an object with two hands using the multipoint 6DoF behavior scales it incorrectly, or the mesh jumps to a different position when one hand releases.
  - Fix: Use Babylon.js 7.0 or later, where multipoint behavior is disabled in XR, and use single-pointer manipulation in XR. Do not rely on two-hand scaling in XR unless it has been tested on the target version.
  - Root cause: In XR, the transform nodes used during drag, scale and move are parented to the origin mesh, usually the controllers. The reset function does not account for that parenting, and pointer down changes state that the reset does not restore.
  - Self-check (runtime): In an XR session, grab an object with two hands, scale it, release one hand, and check the scale and position. Pass when: The object keeps the expected scale and position after one hand releases.
  - Sources: https://github.com/BabylonJS/Babylon.js/issues/14914

- **A-Frame 1.4.0 changes the controller forward direction, so teleport rays no longer match** (`fm_aframe_controller_forward_direction_changed_in_1_4`; engine vr; platforms vr; code type js_ts; game types any)
  - Symptom: After upgrading to A-Frame 1.4.0, the controller or teleport ray points in a different direction than before, and custom teleport controls no longer line up with the laser.
  - Fix: Adjust the teleport controls to the orientation reported by WebXR, which A-Frame 1.4.0 uses instead of a hardcoded orientation. The laser controls ray should already be correct. One reporter hid the blue ray while teleporting instead of reconfiguring it.
  - Root cause: A-Frame 1.4.0 switched from a hardcoded controller orientation to the orientation reported by the WebXR API, so setups tuned to the old direction point differently.
  - Self-check (runtime): In A-Frame 1.4.0, enter VR and compare the teleport ray direction with the controller model and the laser controls ray. Pass when: The teleport ray points along the controller's forward direction as shown by the native UI.
  - Sources: https://github.com/aframevr/aframe/issues/5296

### Wave 35 Thin-Coverage Challenge Playbook & Micro-Insights

#### Babylon.js WebXR snap turning stops working after teleport when floorMeshes is an empty array (`fm_babylon_snap_turn_breaks_after_teleport_with_empty_floormeshes`)
- **Symptom:** In WebXR, after trying to teleport with no floor mesh (an empty floorMeshes array), snap turning no longer works.
- **Fix:** Update Babylon.js to a version where floorMeshes is optional: if it is not provided, or is an empty array, rotation still works but teleportation does not. Do not pass an empty array on older versions.
- **Core insight:** An empty floorMeshes array broke Babylon snap turning after a teleport attempt; later versions treat floorMeshes as optional.
- **Micro-insights:**
  - Supplying an empty array was carried over from the WebVR implementation.
  - An error thrown when no floor mesh was provided broke snap turning.
- **Self-check (runtime):** Enter VR, attempt teleport with no floor meshes, then snap turn and assert rotation still happens. Pass when: Snap turning keeps working after a teleport attempt with no floor meshes.
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/issues/7443)

#### Babylon.js HighlightLayer leaves only the highlight visible in WebXR (`fm_babylon_highlight_layer_only_thing_rendered_in_webxr`)
- **Symptom:** When entering XR (not emulated), only the highlight layer is rendered and the rest of the scene disappears.
- **Fix:** Update Babylon.js to a version that takes the stencil setting from the engine instead of defaulting stencil to false on the XR context.
- **Core insight:** HighlightLayer rendered alone in WebXR because the XR context defaulted stencil to false.
- **Micro-insights:**
  - The issue was that stencil was set to false per default on the xr context.
  - The fix takes the value from the engine instead of setting defaults.
- **Self-check (runtime):** Enter XR with a HighlightLayer active and assert the scene geometry is still rendered. Pass when: The scene renders normally in XR with highlight layers.
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/issues/8720)

#### Babylon.js WebXR hand joints use different axes than Oculus hand joints (`fm_babylon_webxr_hand_joint_axes_differ_from_oculus`)
- **Symptom:** Hand mesh deformation or actions that depend on joint orientation work on one hand-tracking source but not the other.
- **Fix:** Account for the axis difference: Oculus used X toward the base of the hand, while WebXR uses Z toward the hand's base. Orient rig joints to the tracked joints, keep the skeleton root aligned to the DCC tool's default orientation, and re-orient joints after mirroring, because mirroring does not preserve joint orientation.
- **Core insight:** WebXR hand joints point Z toward the hand base while older Oculus joints pointed X, so joint-based hand rigs need per-source orientation.
- **Micro-insights:**
  - Actions dependent on joint orientations only worked in one scenario or the other.
  - The root joint remains at the world origin so does not follow the same orientation.
  - Mirroring the skeleton in a DCC tool will not retain the same joint orientation; reorient each joint to keep +Z toward the expected direction.
  - Oculus later changed their mapping in a Quest browser update.
- **Self-check (runtime):** Drive the hand mesh from WebXR and from the other hand source and compare joint orientations and deformation. Pass when: Hand deformation matches for each supported hand-tracking source.
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/issues/10139)

#### three.js WebXR AR models render inside out because of the depth buffer (`fm_threejs_webxr_ar_depth_inside_out`)
- **Symptom:** In a WebXR AR app, 3D models randomly render inside out, the same as when depthWrite or depthTest is disabled.
- **Fix:** Use the known workaround from the linked Chromium issue: clear the depth buffer each frame (with depth writes enabled) so stale depth does not invert visibility. The underlying browser bug needed a browser-level fix.
- **Core insight:** Inside-out WebXR AR models came from a depth buffer problem; clearing depth each frame was the workaround.
- **Micro-insights:**
  - The rendering matched depthWrite or depthTest set to false.
  - Maintainers considered it a browser-level bug.
- **Self-check (runtime):** Run the AR session and compare rendered frames with a reference; assert front faces are visible. Pass when: AR models render with correct face visibility.
- **Sources:** [1](https://github.com/mrdoob/three.js/issues/21298)

#### three.js textures show the camera feed when WebXR camera-access is enabled (`fm_threejs_webxr_camera_access_replaces_textures`)
- **Symptom:** With WebXR camera-access enabled, a VideoTexture or even a plain texture shows the live camera feed instead of its own image.
- **Fix:** Update three.js to a version that includes PR #31487. The cause was cached gl.bindTexture calls in WebGLState that skipped binding the intended texture.
- **Core insight:** WebXR camera access bound the camera texture behind three.js, and the bindTexture cache then reused it for other textures.
- **Micro-insights:**
  - Simply requesting camera-access was enough to break the renderer.
  - Forcing the bindTexture path to always bind made the bug disappear.
- **Self-check (runtime):** Enable camera-access in an XR session and assert each mesh texture shows its own image, not the camera feed. Pass when: Textures display their own content with camera-access enabled.
- **Sources:** [1](https://github.com/mrdoob/three.js/issues/26452)

#### three.js positional audio stutters near the source in WebXR (`fm_threejs_positional_audio_stutters_near_origin_in_webxr`)
- **Symptom:** In VR mode, positional audio stutters when the user is very close to the audio source's origin.
- **Fix:** Update three.js to a release containing the positional audio fix (#19085). Keep in mind the stutter appears only when really close to the audio origin.
- **Core insight:** WebXR positional audio stuttered only very close to the source, where listener position changes are largest relative to distance.
- **Micro-insights:**
  - The reporter suspected the listener switching between left and right eye positions.
  - The stutter only appears if you are really close to the positional audio's origin.
- **Self-check (runtime):** Move the VR camera close to a positional audio source and record audio output; assert no stutter. Pass when: Positional audio plays smoothly near its origin in VR.
- **Sources:** [1](https://github.com/mrdoob/three.js/issues/20920)

#### three.js positional audio crackles in WebXR when the user container moves (`fm_threejs_positional_audio_crackles_when_xr_container_moves`)
- **Symptom:** Positional audio works until the group holding the WebXR user and the audio is moved, then it crackles.
- **Fix:** Use three.js r129 or a version containing fix #22362. The regression was introduced in r130 by WebXRManager changes (#21964).
- **Core insight:** An r130 WebXRManager change made positional audio crackle when the XR user container moved; #22362 fixed it.
- **Micro-insights:**
  - Everything is fine on r129; crackling appeared from r130.
  - Applying #22362 to r135 fixed it for the reporter.
- **Self-check (runtime):** Move the XR user container while positional audio plays and assert no crackle. Pass when: Audio stays clean while the container moves.
- **Sources:** [1](https://github.com/mrdoob/three.js/issues/22884)

#### A-Frame transparent cursor draws in the wrong order because sortObjects is false (`fm_aframe_transparent_cursor_wrong_draw_order_sortobjects_false`)
- **Symptom:** A transparent cursor image attached to the camera appears behind other transparent images, and renderOrder changes do not help.
- **Fix:** Set the scene renderer's sortObjects to true: document.querySelector('a-scene').renderer.sortObjects = true.
- **Core insight:** A-Frame turns off three.js object sorting, which breaks transparent draw order until sortObjects is re-enabled.
- **Micro-insights:**
  - sortObjects is explicitly changed to false by A-Frame, even though in three.js it's true by default.
  - material depthTest false made the cursor appear behind other transparent images.
- **Attribution:** paraphrased from the cited Stack Overflow question and answer, licensed CC BY-SA.
- **Self-check (runtime):** Render the transparent cursor over other transparent objects and assert it draws on top. Pass when: The cursor renders above other transparent objects.
- **Sources:** [1](https://stackoverflow.com/questions/41983908)

#### A-Frame render target pass makes the VR view flicker (`fm_aframe_rendertarget_flicker_in_vr_disable_xr_during_offscreen_pass`)
- **Symptom:** A shader that renders to render targets works on desktop and in the Quest browser window, but in VR mode the screen flickers between the scene and black.
- **Fix:** Disable XR (and shadow map auto-update) before the offscreen render target passes, then re-enable them afterwards.
- **Core insight:** Offscreen render target passes in VR should run with XR disabled, then re-enable XR.
- **Micro-insights:**
  - Set renderer.xr.enabled = false and renderer.shadowMap.autoUpdate = false before the computation.
  - Reactivate with xr.enabled = true and shadowMap.autoUpdate = true if in VR.
- **Attribution:** paraphrased from the cited Stack Overflow question and answer, licensed CC BY-SA.
- **Self-check (runtime):** Enter VR with the render target pass active and assert no black frames. Pass when: VR frames show the scene without flicker.
- **Sources:** [1](https://stackoverflow.com/questions/71491372)

#### WebXR polyfill output flickers unless preserveDrawingBuffer is true (`fm_webxr_polyfill_flicker_without_preserve_drawing_buffer`)
- **Symptom:** On Android Chrome with the WebXR polyfill, VR content flickers and objects cannot be hit, while native WebXR works.
- **Fix:** Create the renderer with preserveDrawingBuffer set to true when using the polyfill.
- **Core insight:** The WebXR polyfill needs preserveDrawingBuffer so it can read the frame after rendering.
- **Micro-insights:**
  - The flicker happened with the WebXR device API flag disabled, where the polyfill provides VR output.
  - Setting preserveDrawingBuffer true while creating the renderer fixed it.
- **Attribution:** paraphrased from the cited Stack Overflow question and answer, licensed CC BY-SA.
- **Self-check (runtime):** Run with the polyfill and assert consecutive presented frames contain the scene. Pass when: Polyfill VR output shows stable frames.
- **Sources:** [1](https://stackoverflow.com/questions/61129794)

#### A-Frame double-sided materials show striped shadow artifacts (`fm_aframe_double_sided_materials_striped_shadow_artifacts`)
- **Symptom:** Spot or directional lights show striped artifacts that change with distance; raising shadow map size to 4096 removes them but costs too much.
- **Fix:** For double-sided materials, set material.shadowSide = THREE.BackSide so the back side casts shadow onto the front side. Check normals, because inverted normals bring the artifact back.
- **Core insight:** Striped shadows on double-sided materials come from both sides casting onto each other; set shadowSide to BackSide.
- **Micro-insights:**
  - Double-sided models cast shadow from the front face onto the back face and from the back face onto the front face.
  - If a model has wrong or inverted normals, that face will have the glitch again.
- **Nearby-solution trace:** ch_shadow_acne_peter_panning
- **Attribution:** paraphrased from the cited Stack Overflow question and answer, licensed CC BY-SA.
- **Self-check (runtime):** Render shadowed double-sided models and assert no stripe artifacts on lit faces. Pass when: Lit double-sided surfaces show no shadow stripes.
- **Sources:** [1](https://stackoverflow.com/questions/62048075)

#### VR view looks blurry and shaky when the app misses its frame rate (`fm_vr_blurry_shaky_view_from_timewarp_low_fps`)
- **Symptom:** A VR game looks blurrier than the headset menu, and UI raycasts and tooltips look blurry and shaky.
- **Fix:** Treat it as a performance problem: the headset interpolates frames (timewarp) when the app does not deliver enough frames. Profile and reduce frame time until the app meets the target frame rate.
- **Core insight:** Blurry, shaky VR is often timewarp covering missed frames, so fix frame time rather than display settings.
- **Micro-insights:**
  - Timewarp interpolates intermediate frames to achieve target frame rate when the application is not pushing out enough frames.
  - The comparison with the headset menu shows the blur is not inherent to the headset.
- **Attribution:** paraphrased from the cited Stack Overflow question and answer, licensed CC BY-SA.
- **Self-check (measure):** Measure frame time in the headset and count dropped frames; assert the app meets the target frame rate. Pass when: The app sustains the headset frame rate with no reprojection judder.
- **Sources:** [1](https://stackoverflow.com/questions/74182686)

## Wave 45: Challenge Playbook & Micro-Insights

### Changing the three.js XR reference space type during a VR session does not switch the space (`ch_threejs_xr_reference_space_type_change_while_presenting_only_warns`)
- **Platforms / Engine / Language:** web, vr | `threejs` | js_ts
- **Symptom:** A WebXR game switches from local-floor to local while presenting, but the player's height and origin stay as before.
- **Root cause:** WebXRManager.setReferenceSpaceType() stores the requested type, but while presenting it only warns 'Cannot change reference space type while presenting.' The type is passed to session.requestReferenceSpace() when the session starts.
- **Fix:** Set the reference space type with renderer.xr.setReferenceSpaceType() before the session starts. To use another type, exit VR and enter again.
- **Self-check (runtime):** Enter VR, call renderer.xr.setReferenceSpaceType('local'), and compare renderer.xr.getReferenceSpace() before and after; then re-enter VR and check again. Pass when: The reference space does not change during the session, and the requested type is used after the next session start.
- **Micro-insights:** Synopsis: XR session settings and session-only values (syn_D18_1_w45). API names were checked against three.js r188.
- **Linked challenges:** `pairs_with` `ch_threejs_xr_custom_reference_space_cleared_on_session_start`: Both concern which reference space a three.js XR session uses.; `pairs_with` `fm_webxr_local_floor_must_be_requested_as_feature`: The reference space type must be available when the session starts.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-45-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-45-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/renderers/webxr/WebXRManager.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

### Babylon.js WebXRCamera.setTarget() turns only around the Y axis (`ch_babylon_webxr_camera_settarget_rotates_only_around_y`)
- **Platforms / Engine / Language:** web, vr | `babylon` | js_ts
- **Symptom:** A VR scene calls camera.setTarget() on the WebXR camera to look up or down at a target, but the view only turns left or right.
- **Root cause:** WebXRCamera.setTarget() zeroes the Y component of the direction to the target before computing the yaw, and keeps the camera's existing pitch and roll. Unlike other Babylon.js cameras, it only rotates around the Y axis.
- **Fix:** Do not rely on WebXRCamera.setTarget() for pitch. In VR the headset controls pitch, so use setTarget() only to set the horizontal facing, for example when placing the player at the start of a level.
- **Self-check (runtime):** In a WebXR session, call the WebXR camera's setTarget() with a point above the camera and read the camera rotation before and after. Pass when: The yaw changes toward the target while pitch and roll stay unchanged.
- **Micro-insights:** Synopsis: VR camera orientation and controller pointers (syn_D18_3_w45). API names were checked against Babylon.js 9.40.0.
- **Linked challenges:** `pairs_with` `ch_threejs_webxr_lookat_moves_reference_space`: Both concern orienting the view in WebXR.; `pairs_with` `ch_vr_camera_rotation_comfort_axes`: Camera rotation in VR affects comfort.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-45-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-45-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/9.40.0/packages/dev/core/src/XR/webXRCamera.ts)
- **Attribution:** Babylon.js 9.40.0 source and documentation comments, licensed Apache-2.0; content paraphrased

### Babylon.js WebXR walking locomotion is not enabled in an immersive-ar session (`ch_babylon_webxr_walking_locomotion_only_immersive_vr`)
- **Platforms / Engine / Language:** web, vr | `babylon` | js_ts
- **Symptom:** Walking locomotion works in VR, but enabling it for an AR session throws 'required feature not compatible' or leaves the feature disabled.
- **Root cause:** WebXRWalkingLocomotion.isCompatible() returns true only when the session mode is undefined or 'immersive-vr'. When the feature is not compatible, WebXRFeaturesManager.enableFeature() throws if the feature is required (the default) or warns and does not enable it if required is false.
- **Fix:** Use walking locomotion only in immersive-vr sessions. For immersive-ar, use another locomotion method, and if the feature is optional pass required as false so enabling it does not throw.
- **Self-check (runtime):** Start an immersive-ar session and enable the walking locomotion feature with default options, then repeat with required set to false. Pass when: The default call throws 'required feature not compatible' in immersive-ar, the optional call leaves the feature disabled, and the same feature enables in immersive-vr.
- **Micro-insights:** Synopsis: XR session settings and session-only values (syn_D18_1_w45). API names were checked against Babylon.js 9.40.0.
- **Linked challenges:** `pairs_with` `ch_vr_teleport_arc_targeting`: Teleport locomotion is an alternative when walking locomotion is unavailable.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-45-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-45-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/9.40.0/packages/dev/core/src/XR/features/WebXRWalkingLocomotion.pure.ts), [2](https://github.com/BabylonJS/Babylon.js/blob/9.40.0/packages/dev/core/src/XR/webXRFeaturesManager.ts)
- **Attribution:** Babylon.js 9.40.0 source and documentation comments, licensed Apache-2.0; content paraphrased

### Babylon.js scene.meshUnderPointer reports only one XR controller's hovered mesh (`ch_babylon_webxr_scene_meshunderpointer_reports_one_controller`)
- **Platforms / Engine / Language:** web, vr | `babylon` | js_ts
- **Symptom:** A two-handed VR menu checks scene.meshUnderPointer, but hovering with the other controller is not detected.
- **Root cause:** The pointer selection feature notes that scene.meshUnderPointer returns only one mesh, from either the left or right controller. Each controller keeps its own meshUnderPointer, which WebXRControllerPointerSelection.getMeshUnderPointer(controllerId) returns.
- **Fix:** When both controllers can point, query each controller with getMeshUnderPointer(controllerId) from the pointer selection feature instead of reading scene.meshUnderPointer.
- **Self-check (runtime):** In a WebXR session with two controllers, point the left controller at one mesh and the right at another, then log scene.meshUnderPointer and getMeshUnderPointer() for each controller id. Pass when: Each controller's getMeshUnderPointer() returns the mesh that controller points at, even when scene.meshUnderPointer shows only one of them.
- **Micro-insights:** Synopsis: VR camera orientation and controller pointers (syn_D18_3_w45). API names were checked against Babylon.js 9.40.0.
- **Linked challenges:** `pairs_with` `ch_babylon_webxr_near_pointer_small_with_world_scaling`: Both concern Babylon.js WebXR pointer selection.; `pairs_with` `fm_aframe_cursor_click_uses_other_controllers_hovered_entity`: Both mix up which controller a pointer result belongs to.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-45-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-45-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/9.40.0/packages/dev/core/src/XR/features/WebXRControllerPointerSelection.pure.ts)
- **Attribution:** Babylon.js 9.40.0 source and documentation comments, licensed Apache-2.0; content paraphrased

### Babylon.js WebXR supportedFrameRates is undefined before the session starts (`ch_babylon_webxr_supported_framerates_undefined_outside_session`)
- **Platforms / Engine / Language:** web, vr | `babylon` | js_ts
- **Symptom:** A VR settings menu built before entering VR lists no supported refresh rates.
- **Root cause:** WebXRSessionManager.supportedFrameRates returns this.session?.supportedFrameRates, and the documentation says the list is only available in-session. Before a session exists, the session is undefined, so the getter returns undefined.
- **Fix:** Read supportedFrameRates after the XR session starts, for example from the session manager's session-init or state-change flow, and build the refresh-rate choices then.
- **Self-check (runtime):** Read sessionManager.supportedFrameRates before entering VR and again after the session starts, on a headset that reports supported frame rates. Pass when: The value is undefined before the session and is a list of frame rates after the session starts.
- **Micro-insights:** Synopsis: XR session settings and session-only values (syn_D18_1_w45). API names were checked against Babylon.js 9.40.0.
- **Linked challenges:** `pairs_with` `ch_quest_compat_mode_refresh_rate`: Both concern VR refresh or frame rates reported by the device.; `pairs_with` `ch_babylon_webxr_walking_locomotion_only_immersive_vr`: Both depend on an active and compatible XR session.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-45-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-45-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/9.40.0/packages/dev/core/src/XR/webXRSessionManager.ts)
- **Attribution:** Babylon.js 9.40.0 source and documentation comments, licensed Apache-2.0; content paraphrased

### Scaling a Babylon.js transform node does not resize a WebXR composition layer (`ch_babylon_webxr_spatial_layer_ignores_transform_node_scaling`)
- **Platforms / Engine / Language:** web, vr | `babylon` | js_ts
- **Symptom:** A VR panel shown as a quad or cylinder layer keeps the same physical size after its transform node is scaled.
- **Root cause:** WebXRSpatialLayerWrapper copies only the node's world position and rotation to the native layer. Its documentation states that the node's scaling does not affect the physical dimensions of the layer.
- **Fix:** Set the layer's size through the layer creation options or the layer's size properties instead of scaling the transform node. Use the node only to position and rotate the layer.
- **Self-check (runtime):** Create a quad layer attached to a transform node, scale the node by 2, and compare the layer's physical width and height before and after. Pass when: The layer keeps its physical size when the node is scaled, and changes size only when its own size is changed.
- **Micro-insights:** Synopsis: WebXR composition layers that ignore scale or are unavailable (syn_D18_7_w45). API names were checked against Babylon.js 9.40.0.
- **Linked challenges:** `pairs_with` `ch_babylon_webxr_cube_layer_ignores_translation`: Both concern transform components that WebXR layers do not copy.; `pairs_with` `ch_babylon_physics_shape_does_not_follow_mesh_scaling`: Scaling can fail to reach a related object.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-45-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-45-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/9.40.0/packages/dev/core/src/XR/features/Layers/WebXRCompositionLayer.ts)
- **Attribution:** Babylon.js 9.40.0 source and documentation comments, licensed Apache-2.0; content paraphrased

### Roblox Camera:GetRenderCFrame() leaves out the VR head pose when HeadLocked is false (`ch_roblox_vr_render_cframe_omits_head_when_headlocked_false`)
- **Platforms / Engine / Language:** roblox, vr | `roblox` | luau
- **Symptom:** A VR script reads Camera:GetRenderCFrame() to find where the player is looking, but after HeadLocked is set to false the result no longer follows the headset.
- **Root cause:** Camera:GetRenderCFrame() returns the rendered camera CFrame including VR head movement, but the render CFrame accounts for the head only while Camera.HeadLocked is true (its default). With HeadLocked false, the head pose is not combined.
- **Fix:** Keep HeadLocked true unless a custom head-tracking solution is provided; Roblox advises against disabling it because of motion sickness and latency optimizations. If it is disabled, read the head pose with VRService:GetUserCFrame(Enum.UserCFrame.Head) in a LocalScript and combine it yourself.
- **Self-check (runtime):** In a VR play test, read GetRenderCFrame() while turning the headset with HeadLocked true, then set HeadLocked false and repeat. Pass when: With HeadLocked true the returned CFrame follows the headset; with HeadLocked false it does not, and the combined custom pose matches the headset.
- **Micro-insights:** Synopsis: VR camera orientation and controller pointers (syn_D18_3_w45). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_server_script_reads_stationary_workspace_camera`: Both concern reading the Roblox camera or VR head pose from the wrong place.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-45-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-45-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Camera), [2](https://create.roblox.com/docs/reference/engine/classes/VRService)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Babylon.js WebXRLayers.createQuadLayer() returns null when the XR binding cannot create quad layers (`ch_babylon_webxr_quad_layer_returns_null_when_binding_lacks_support`)
- **Platforms / Engine / Language:** web, vr | `babylon` | js_ts
- **Symptom:** A VR UI panel or video quad created as a WebXR quad layer never appears, and the code later fails when it uses the returned layer.
- **Root cause:** createQuadLayer() returns null when the active graphics binding does not support quad layers, or when a WebGPU binding lacks getSubImage(). Unless fallbackMode is 'mesh', Babylon.js logs a warning that the layer was skipped and projection rendering remains active. With fallbackMode 'mesh', a mesh fallback is created instead only when '@babylonjs/core/XR/features/WebXRLayersFallback' has been imported (without that side-effect import, Babylon.js logs a warning and still returns null), and fallbackTexture is required for that mode. Creating a layer outside a WebXR session throws.
- **Fix:** Check the result of createQuadLayer() for null before using it. If the layer must appear on devices without native quad layers, import '@babylonjs/core/XR/features/WebXRLayersFallback', pass fallbackMode: 'mesh' and a fallbackTexture, and create layers only after the XR session has started.
- **Self-check (runtime):** In a WebXR session on a runtime or binding without quad layer support, call createQuadLayer() with default options, again with fallbackMode 'mesh' and a fallbackTexture after importing '@babylonjs/core/XR/features/WebXRLayersFallback', and inspect the return values. Pass when: The default call returns null and logs the skipped-layer warning, the mesh fallback returns a wrapper, and code that uses the layer handles a null result.
- **Micro-insights:** Synopsis: WebXR composition layers that ignore scale or are unavailable (syn_D18_7_w45). API names were checked against Babylon.js 9.40.0.
- **Linked challenges:** `pairs_with` `fm_babylon_mono_webxr_layer_treated_as_multiview`: Both concern WebXR layer creation and support.; `pairs_with` `ch_babylon_webxr_spatial_layer_ignores_transform_node_scaling`: Both concern Babylon.js WebXR composition layers.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-45-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-45-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/9.40.0/packages/dev/core/src/XR/features/WebXRLayers.pure.ts)
- **Attribution:** Babylon.js 9.40.0 source and documentation comments, licensed Apache-2.0; content paraphrased

## Wave 49: Challenge Playbook & Micro-Insights

### A PlayCanvas hand model crumples into a ball near the head when hand tracking is lost on Quest Browser (`ch_playcanvas_quest_lost_hand_collapsed_to_point_stays_tracked`)
- **Platforms / Engine / Language:** web, mobile | `playcanvas` | js_ts
- **Symptom:** In a PlayCanvas WebXR game on Quest Browser, a hand that leaves the tracking area does not disappear. Its skinned model crumples to a point about 1.6 m up, near head height, and XrHand.tracking stays true.
- **Root cause:** Quest Browser never drops the pose of a lost hand's wrist, which is how the engine expected to learn that tracking was lost. It keeps posing the hand with all 25 joints at one point, so the engine kept treating the hand as tracked and kept posing the hand model from those joints.
- **Fix:** Update PlayCanvas Engine to 2.25.0 or later, which includes the fix (PR #10318). XrHand then treats a hand whose fingertips are all within 1 cm of its wrist as not tracked and fires trackinglost. A collapsed hand keeps its joints, last target ray and squeeze at their last real pose. If you cannot update, hide the hand model yourself when every fingertip is within about 1 cm of the wrist.
- **Self-check (runtime):** On a Quest headset in Quest Browser, move each hand out of view and back several times while logging XrHand.tracking and watching the hand model. Also make a fist in view. Pass when: A lost hand is reported as not tracked and its model is hidden, the model shows again when the hand returns, and a fist stays tracked.
- **Micro-insights:** Synopsis: WebXR hands, menus and teleport landing (syn_D18_3_w49). The collapse threshold is 1 cm from wrist to fingertips; even a fist keeps the fingertips about 4 cm from the wrist. At the edge of tracking, Quest Browser can switch a hand between tracked and collapsed several times a second (8 times in 1.5 s in one recorded run), so the hand can blink off for those frames. API names were checked against PlayCanvas Engine 2.25.0 source (ef8f7b4).
- **Linked challenges:** `pairs_with` `ch_playcanvas_bare_hand_ray_differs_from_system_pointer`: Both depend on how Quest Browser reports tracked hands.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/playcanvas/engine/blob/ef8f7b4442b921b5dcb1a94cf230ddcb0b950bec/src/framework/xr/xr-hand.js), [2](https://github.com/playcanvas/engine/blob/ef8f7b4442b921b5dcb1a94cf230ddcb0b950bec/src/framework/xr/xr-joint.js), [3](https://github.com/playcanvas/engine/pull/10318)
- **Attribution:** PlayCanvas Engine source, licensed MIT; content paraphrased

### A PlayCanvas XrNavigation teleport with castRay lands on a wall, on a railing, or under a table (`ch_playcanvas_xr_castray_teleport_lands_on_wall_railing_or_under_table`)
- **Platforms / Engine / Language:** web, mobile | `playcanvas` | js_ts
- **Symptom:** With castRay set on XrNavigation, a teleport lands wherever the arc first hits: aimed at a wall it puts the rig on the wall face about 1.5 m up, aimed over a railing it can land on top of the railing, and aimed under a table it lands on the floor under the table.
- **Root cause:** The teleport used the first arc hit as the landing point, without checking whether a person could stand there: clear of walls and drops, and with room above the head.
- **Fix:** Update PlayCanvas Engine to 2.25.0 or later (PR #10334). The landing then looks back along the arc, first 2 cm back and then in 10 cm steps up to half a meter, and accepts a spot only if nothing higher than maxStepHeight and no drop deeper than maxStepHeight is within 0.2 m of the feet, and nothing overhead is lower than the head. Aimed at a wall, the teleport lands 0.2 m in front of it; aimed under a table, it does not teleport.
- **Self-check (runtime):** In the headset, aim teleports at walls, railings, the edges of platforms, and under tables and low slabs, and record where the rig ends up. Pass when: Every teleport lands on standable ground at least 0.2 m from walls and drop edges, and no teleport lands under an object lower than head height.
- **Micro-insights:** Synopsis: WebXR hands, menus and teleport landing (syn_D18_3_w49). An aim with castRay takes about 35 raycasts on average and up to about 300 where many spots are ruled out. Without castRay, the flat-plane teleport path is unchanged. API names were checked against PlayCanvas Engine 2.25.0 source (ef8f7b4).
- **Linked challenges:** `pairs_with` `ch_playcanvas_xr_teleport_arc_passes_through_wall_ammo_raycast`: Both are PlayCanvas teleport arc problems fixed together in XrNavigation.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/playcanvas/engine/blob/ef8f7b4442b921b5dcb1a94cf230ddcb0b950bec/scripts/esm/xr/xr-navigation.mjs), [2](https://github.com/playcanvas/engine/pull/10334)
- **Attribution:** PlayCanvas Engine source, licensed MIT; content paraphrased

### A PlayCanvas teleport arc passes through a wall and lands behind it when physics raycasts are used (`ch_playcanvas_xr_teleport_arc_passes_through_wall_ammo_raycast`)
- **Platforms / Engine / Language:** web, mobile | `playcanvas` | js_ts
- **Symptom:** With castRay set to a physics raycast such as ammo.js, some teleport arcs go through a wall, and the teleport lands behind the wall, inside an object, or nowhere.
- **Root cause:** The arc is tested segment by segment. A physics raycast such as Bullet's default ray test misses a surface it starts within a centimeter or two of, so when a segment started just in front of a wall the arc continued through it. On a box model of a test terrace, 2.3% of aims did this.
- **Fix:** Update PlayCanvas Engine to 2.25.0 or later (PR #10335, a follow-up to #10334). Each arc segment after the first is now cast from 0.1 m before its start, overlapping the previous segment. In the same sweep, arcs passing through a surface fell from 2.3% to 0.03%, and landings inside an object fell from 16 to 0.
- **Self-check (runtime):** Sweep many teleport aims toward walls and thin obstacles with the physics raycast your game uses, and compare where each arc stops with the first wall along that aim. Pass when: No teleport arc passes through a wall, and no landing is behind a wall or inside an object.
- **Micro-insights:** Synopsis: WebXR hands, menus and teleport landing (syn_D18_3_w49). A related Bullet quirk: a ray starting a few centimeters from a box edge can report a hit when it passes the edge by up to about 4 cm, so an arc can stop slightly early. API names were checked against PlayCanvas Engine 2.25.0 source (ef8f7b4).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/playcanvas/engine/blob/ef8f7b4442b921b5dcb1a94cf230ddcb0b950bec/scripts/esm/xr/xr-navigation.mjs), [2](https://github.com/playcanvas/engine/pull/10335)
- **Attribution:** PlayCanvas Engine source, licensed MIT; content paraphrased

### Clicking a PlayCanvas XrMenu button also teleports the player a short way (`ch_playcanvas_xrmenu_click_also_teleports_player`)
- **Platforms / Engine / Language:** web, mobile | `playcanvas` | js_ts
- **Symptom:** When XrMenu and XrNavigation are both used, selecting a menu button with a controller trigger or a hand pinch also teleports the player a short distance.
- **Root cause:** Outside alwaysVisible mode, XrMenu left pointer rays to ElementInput, which clicks a button when the select ends. XrNavigation aims on every select and teleports when the select ends, before that click, so a menu click was also a teleport.
- **Fix:** Update PlayCanvas Engine to 2.25.0 or later (PR #10336). XrMenu now picks its buttons with pointer rays in every mode and fires the app event 'xr:menu:select' when a select starts on one of its buttons; XrNavigation listens and drops that select. Other scripts can ignore menu clicks the same way. The menu no longer needs ElementInput.
- **Self-check (runtime):** With XrMenu and XrNavigation in one scene, click each menu button with a controller trigger and with a hand pinch, and record the rig position before and after. Pass when: Clicking a menu button presses the button once and the rig stays where it was.
- **Micro-insights:** Synopsis: WebXR hands, menus and teleport landing (syn_D18_3_w49). On Quest 3 the gamepad shows a pinch 30 to 65 ms before its select starts, and a hand's ray can turn off the button while pinching, so the menu also takes the select of a press that already clicked a button. The same fix makes the menu move with the rig instead of swooping after a teleport, and shrinks labels that are too long for their buttons. API names were checked against PlayCanvas Engine 2.25.0 source (ef8f7b4).
- **Linked challenges:** `pairs_with` `ch_playcanvas_xr_castray_teleport_lands_on_wall_railing_or_under_table`: Both involve XrNavigation reacting to selects.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/playcanvas/engine/blob/ef8f7b4442b921b5dcb1a94cf230ddcb0b950bec/scripts/esm/xr/xr-menu.mjs), [2](https://github.com/playcanvas/engine/blob/ef8f7b4442b921b5dcb1a94cf230ddcb0b950bec/scripts/esm/xr/xr-navigation.mjs), [3](https://github.com/playcanvas/engine/pull/10336)
- **Attribution:** PlayCanvas Engine source, licensed MIT; content paraphrased

### Pressing PlayCanvas XrMenu buttons with a fingertip misses near the ends of wide buttons or presses a neighbor (`ch_playcanvas_xrmenu_fingertip_press_misses_wide_buttons`)
- **Platforms / Engine / Language:** web, mobile | `playcanvas` | js_ts
- **Symptom:** With hand tracking, touching an XrMenu button with a fingertip often does nothing near the ends of a wide button, or presses the button next to the one being touched.
- **Root cause:** A fingertip pressed a button only within 3 cm of the button's center (60% of touchDistance), wherever the button's surface was. On 11 cm buttons the ends never pressed, and with rows 1.75 cm apart a fingertip could press a neighbor.
- **Fix:** Update PlayCanvas Engine to 2.25.0 or later (PR #10338). A fingertip now presses when its skin reaches the button's surface from the front, anywhere on it or up to 5 mm past its edges. It presses again only after coming 1 cm back out and after pressCooldown, and ignores presses coming out from behind the buttons. Any tracked hand except the one holding the menu can press.
- **Self-check (runtime):** With hand tracking on a Quest headset, press each menu button with a fingertip at its center, near both ends, and near the gaps between buttons, and count registered presses. Pass when: Fingertip presses register anywhere on the intended button, and no press activates a neighboring button.
- **Micro-insights:** Synopsis: WebXR hands, menus and teleport landing (syn_D18_3_w49). In a Quest 3 test over three sessions, all 19 fingertip presses registered after the fix; 11 of the 15 measured landed more than 3 cm from the middle of an 11 cm button. API names were checked against PlayCanvas Engine 2.25.0 source (ef8f7b4).
- **Linked challenges:** `pairs_with` `ch_playcanvas_xrmenu_on_controller_appears_below_and_faces_floor`: Both are XrMenu placement or press problems.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/playcanvas/engine/blob/ef8f7b4442b921b5dcb1a94cf230ddcb0b950bec/scripts/esm/xr/xr-menu.mjs), [2](https://github.com/playcanvas/engine/pull/10338)
- **Attribution:** PlayCanvas Engine source, licensed MIT; content paraphrased

### A PlayCanvas XR session starts with the player's head away from the intended start point (`ch_playcanvas_xr_session_starts_with_head_away_from_start_point`)
- **Platforms / Engine / Language:** web, mobile | `playcanvas` | js_ts
- **Symptom:** When a WebXR session starts, the player appears somewhere other than the start point set by XrSession, for example 1.2 m away and inside a table, or turned away from the scene.
- **Root cause:** XrSession put the rig at the start point, but the head starts wherever the user stands relative to the origin of the XR reference space, and Quest Browser does not put that origin where the user stands.
- **Fix:** Update PlayCanvas Engine to 2.25.0 or later (PR #10360). On the first frame of each session, XrSession moves and turns the rig so the head is above where the rig was put, facing the way the rig faces. The new recenter attribute, on by default, turns this off for content that must line up with the real room, such as room-scale VR built around the play area.
- **Self-check (runtime):** Start several VR sessions while standing and facing differently before each one, and measure the head's distance and heading from the intended start point on the first frames. Pass when: On the first frame of each session the head is at the start point and faces the start heading, unless recenter is turned off on purpose.
- **Micro-insights:** Synopsis: WebXR session start, resolution and rendering on WebGL and WebGPU (syn_D18_1_w49). In four Quest 3 sessions the head started 0.55 to 1.52 m from the start point before the fix, and within 0 mm and 0 degrees on the first frame after it. The correction also applies in AR; content that follows hit tests, planes or anchors should be parented to the rig, or recenter turned off with the rig at the origin. API names were checked against PlayCanvas Engine 2.25.0 source (ef8f7b4).
- **Linked challenges:** `pairs_with` `ch_playcanvas_xr_window_frame_updates_before_first_session_frame`: Both are wrong poses in the first moments of a PlayCanvas XR session.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/playcanvas/engine/blob/ef8f7b4442b921b5dcb1a94cf230ddcb0b950bec/scripts/esm/xr/xr-session.mjs), [2](https://github.com/playcanvas/engine/pull/10360)
- **Attribution:** PlayCanvas Engine source, licensed MIT; content paraphrased

### PlayCanvas runs one update with the desktop camera pose right after an XR session starts (`ch_playcanvas_xr_window_frame_updates_before_first_session_frame`)
- **Platforms / Engine / Language:** web, mobile | `playcanvas` | js_ts
- **Symptom:** Just after an XR session starts, something that follows the camera, such as the feet tracked by XrNavigation, is placed at the desktop camera position, far from the head.
- **Root cause:** The last window frame before the session requested another window frame, which could arrive after the session started. app.xr.active was already true, but the XR camera was still at its desktop pose, and that frame ran as a normal update and rendered to the canvas.
- **Fix:** Update PlayCanvas Engine to 2.25.0 or later (PR #10362). While a session runs, a tick without an XRFrame now skips the update and the render, and the first script update of a session always comes after its first XR update.
- **Self-check (runtime):** Start XR sessions several times and log the camera position used by the first update after the session starts, and the position of anything placed relative to the camera. Pass when: No update runs between the session start and its first XR frame, and camera-relative objects start under the head.
- **Micro-insights:** Synopsis: WebXR session start, resolution and rendering on WebGL and WebGPU (syn_D18_1_w49). On a Quest 3, XrNavigation placed its feet 1.67 m and 0.40 m from the head in that stray update in two sessions. API names were checked against PlayCanvas Engine 2.25.0 source (ef8f7b4).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/playcanvas/engine/blob/ef8f7b4442b921b5dcb1a94cf230ddcb0b950bec/src/framework/app-base.js), [2](https://github.com/playcanvas/engine/pull/10362)
- **Attribution:** PlayCanvas Engine source, licensed MIT; content paraphrased

### The PlayCanvas XrMenu on a controller appears below the controller and faces the floor (`ch_playcanvas_xrmenu_on_controller_appears_below_and_faces_floor`)
- **Platforms / Engine / Language:** web, mobile | `playcanvas` | js_ts
- **Symptom:** On a controller, the XrMenu opened with the X button appears at the base of the controller, facing down, instead of above it facing the player.
- **Root cause:** The controller anchor added menuOffset (0, 0, 0.06) in the grip's own space and gave the menu the grip's rotation. In WebXR grip space, Z runs down the handle, so the menu sat at the bottom of the handle and faced down.
- **Fix:** Update PlayCanvas Engine to 2.25.0 or later (PR #10361). On a controller the menu now appears above the grip and a little toward the camera, facing the camera upright. menuOffset now defaults to (0, 0.1, 0.06): 10 cm above the grip and 6 cm toward the camera. Behavior change: on a controller, a custom menuOffset now means right, up and toward the camera instead of offsets in grip space. Hand menus are unaffected.
- **Self-check (runtime):** Open the menu on a controller held level, tilted, on its side and pointing down, and check where it appears and which way it faces. If the game sets a custom menuOffset, check the menu position again after updating. Pass when: The menu stays above the controller and faces the player upright for every controller pose, and a custom offset still places it where intended.
- **Micro-insights:** Synopsis: WebXR hands, menus and teleport landing (syn_D18_3_w49). On Quest 3 the fixed menu stayed 9.5 to 10.3 cm above the grip and faced the head within 1.2 degrees over 25 samples; the old code put it 3.3 to 5.5 cm below the grip. API names were checked against PlayCanvas Engine 2.25.0 source (ef8f7b4).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/playcanvas/engine/blob/ef8f7b4442b921b5dcb1a94cf230ddcb0b950bec/scripts/esm/xr/xr-menu.mjs), [2](https://github.com/playcanvas/engine/pull/10361)
- **Attribution:** PlayCanvas Engine source, licensed MIT; content paraphrased

### PlayCanvas wide lines that run up and down are half as thick in VR or in a split viewport (`ch_playcanvas_wide_lines_half_width_in_xr_or_split_viewport`)
- **Platforms / Engine / Language:** web, mobile | `playcanvas` | js_ts
- **Symptom:** In a headset, WideLineRenderer draws vertical lines at half the width of horizontal lines in each eye. A camera that draws into part of the canvas, such as one half of a split screen, shows the same problem.
- **Root cause:** The wide-line vertex shader converted between clip space and pixels with screen_size, the size of the whole framebuffer. In XR on WebGL both eyes share one side-by-side framebuffer, so each eye's viewport is half its width.
- **Fix:** Update PlayCanvas Engine to 2.25.0 or later (PR #10319). The shader now takes the viewport width from the aspect ratio of the camera's projection, which is set for each eye.
- **Self-check (runtime):** Draw a ring or circle of wide lines in VR and on a camera with a half-width viewport, and compare the line thickness at the top and at the side. Pass when: Wide lines have the same thickness in every direction in each eye and in partial viewports.
- **Micro-insights:** Synopsis: WebXR session start, resolution and rendering on WebGL and WebGPU (syn_D18_1_w49). Widths in screen pixels are still measured against the framebuffer height, so in a viewport shorter than the canvas they come out thinner by the same ratio; this does not affect XR, where each eye is as tall as the framebuffer. API names were checked against PlayCanvas Engine 2.25.0 source (ef8f7b4).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/playcanvas/engine/blob/ef8f7b4442b921b5dcb1a94cf230ddcb0b950bec/src/extras/renderers/wide-line-renderer.js), [2](https://github.com/playcanvas/engine/pull/10319)
- **Attribution:** PlayCanvas Engine source, licensed MIT; content paraphrased

### PlayCanvas mesh detection never works on Quest Browser although the headset provides room meshes (`ch_playcanvas_quest_mesh_detection_reported_unsupported`)
- **Platforms / Engine / Language:** web, mobile | `playcanvas` | js_ts
- **Symptom:** In a PlayCanvas AR session on Quest Browser, XrMeshDetection.supported is false and no room or furniture meshes appear, while plane detection works.
- **Root cause:** The support check looked for a global XRMesh, which Quest Browser does not expose, even though it grants mesh-detection, provides XRFrame.detectedMeshes, and hands over XRMesh objects.
- **Fix:** Update PlayCanvas Engine to 2.25.0 or later (PR #10313). The support check now looks for detectedMeshes on XRFrame, which is what the update reads every frame.
- **Self-check (runtime):** Start an AR session with mesh detection on a Quest headset in Quest Browser, and check XrMeshDetection.supported and whether detected meshes reach the scene. Pass when: Mesh detection is reported as supported on Quest Browser and the headset's meshes appear in the scene.
- **Micro-insights:** Synopsis: Mixed reality mesh detection support checks (syn_D18_7_w49). On a Quest 3, frame.detectedMeshes held 11 meshes every frame before the fix, but none reached the engine. API names were checked against PlayCanvas Engine 2.25.0 source (ef8f7b4).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/playcanvas/engine/blob/ef8f7b4442b921b5dcb1a94cf230ddcb0b950bec/src/framework/xr/xr-mesh-detection.js), [2](https://github.com/playcanvas/engine/pull/10313)
- **Attribution:** PlayCanvas Engine source, licensed MIT; content paraphrased

### A PlayCanvas bare-hand pointing ray aims differently from the headset's own hand pointer (`ch_playcanvas_bare_hand_ray_differs_from_system_pointer`)
- **Platforms / Engine / Language:** web, mobile | `playcanvas` | js_ts
- **Symptom:** With hand tracking, the ray PlayCanvas uses to point with a bare hand does not match the pointer direction the headset's system UI uses, so aiming feels off.
- **Root cause:** For bare hands the engine built the target ray from hand joints instead of reading the target ray pose the browser provides for the hand.
- **Fix:** Update PlayCanvas Engine to 2.25.0 or later (PR #10365). XrInputSource now reads the browser's target ray pose for a tracked bare hand, and falls back to the joint ray only where the browser poses none. Re-tune any aiming that was adjusted to the old direction.
- **Self-check (runtime):** On a Quest headset with hand tracking, point at targets with each bare hand and compare the ray with the system pointer direction, and check that a lost hand keeps its last ray. Pass when: The bare-hand ray matches the browser's hand pointer while the hand is tracked, and a lost hand does not jump to a stale browser ray.
- **Micro-insights:** Synopsis: WebXR hands, menus and teleport landing (syn_D18_3_w49). The browser's ray pointed a median 19 degrees (left) and 29 degrees (right) away from the engine's joint ray, further inwards, and trailed it by about one frame (8 to 16 ms). Other browsers such as Android XR, Pico and visionOS were not tested; a browser that gives hands a poor target ray would now have it used. API names were checked against PlayCanvas Engine 2.25.0 source (ef8f7b4).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/playcanvas/engine/blob/ef8f7b4442b921b5dcb1a94cf230ddcb0b950bec/src/framework/xr/xr-input-source.js), [2](https://github.com/playcanvas/engine/pull/10365)
- **Attribution:** PlayCanvas Engine source, licensed MIT; content paraphrased

### Changing PlayCanvas VR resolution meant ending and restarting the XR session (`ch_playcanvas_xr_resolution_change_needed_session_restart`)
- **Platforms / Engine / Language:** web, mobile | `playcanvas` | js_ts
- **Symptom:** A PlayCanvas VR game wants to offer a resolution setting or lower resolution when the scene gets heavier, but framebufferScaleFactor could only be chosen when the session started.
- **Root cause:** XrManager#framebufferScaleFactor was read-only during a session, and WebXR fixes a layer's scale when the layer is made.
- **Fix:** Update PlayCanvas Engine to 2.25.0 or later (PR #10379). Setting app.xr.framebufferScaleFactor during a session now makes a new layer at that scale and presents it from the next frame, keeping the fixed foveation. Avoid changing it every frame, such as while a slider is dragged, because each change allocates a new layer and, with MSAA, new multisampled buffers.
- **Self-check (runtime):** During a VR session, change app.xr.framebufferScaleFactor and check the rendered size from the next frame, the frame rate, and that fixed foveation is kept. Pass when: The session renders at the new scale from the next frame without restarting, and repeated changes do not leak layers.
- **Micro-insights:** Synopsis: WebXR session start, resolution and rendering on WebGL and WebGPU (syn_D18_1_w49). On Quest 3, a GPU-limited test scene on WebGL ran at 76 fps at full resolution and at 90 fps, the display's rate, at a scale of 0.7. API names were checked against PlayCanvas Engine 2.25.0 source (ef8f7b4).
- **Linked challenges:** `pairs_with` `ch_threejs_webgpu_xr_framebuffer_scale_ignored`: Both concern the XR framebuffer scale factor.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/playcanvas/engine/blob/ef8f7b4442b921b5dcb1a94cf230ddcb0b950bec/src/framework/xr/xr-manager.js), [2](https://github.com/playcanvas/engine/pull/10379)
- **Attribution:** PlayCanvas Engine source, licensed MIT; content paraphrased

### A Babylon.js WebXR scene stops rendering on an Android XR headset with hand tracking (`ch_babylon_webxr_pointer_selection_throws_on_negative_infinity`)
- **Platforms / Engine / Language:** web, vr | `babylon` | js_ts
- **Symptom:** On an Android XR headset with hand tracking, the scene stops rendering and the browser reports the page as unresponsive, with: TypeError: Failed to construct 'PointerEvent' ... The provided double value is non-finite.
- **Root cause:** WebXRControllerPointerSelection projected the controller position to screen space and rejected only NaN and +Infinity. With hand tracking the projection can be -Infinity, which was copied into the simulated PointerEvent's screenX/Y. The throw happened inside the XR frame observer, so the render loop stopped.
- **Fix:** Use a Babylon.js build that includes the fix (PR #19386, merged after 9.40.0), which accepts the projected coordinates only when both are finite. On older builds, avoid WebXRControllerPointerSelection with hand tracking, or guard the feature.
- **Self-check (runtime):** On an Android XR headset with hand tracking, move the hands in and out of view and point at UI while watching the console and checking that rendering continues. Pass when: No non-finite PointerEvent error appears and the XR render loop keeps running through hand tracking loss and recovery.
- **Micro-insights:** Synopsis: WebXR hands, menus and teleport landing (syn_D18_3_w49). API names were checked against Babylon.js master source at 5ea8ffc (after the 9.40.0 release).
- **Linked challenges:** `pairs_with` `ch_playcanvas_quest_lost_hand_collapsed_to_point_stays_tracked`: Both are WebXR hand tracking edge cases.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/5ea8ffcd4f4dedbffd2ddadb8a4717a171aba718/packages/dev/core/src/XR/features/WebXRControllerPointerSelection.pure.ts), [2](https://github.com/BabylonJS/Babylon.js/pull/19386)
- **Attribution:** Babylon.js source, licensed Apache-2.0; content paraphrased

### In Babylon.js WebXR on WebGPU, the left eye loses its image when both eyes share one side-by-side texture (`ch_babylon_webgpu_xr_right_eye_clear_erases_left_eye`)
- **Platforms / Engine / Language:** web, vr | `babylon` | js_ts
- **Symptom:** In a Babylon.js WebXR session using WebGPU, the left eye's view is blank or shows only the clear color when the runtime supplies one side-by-side texture for both eyes.
- **Root cause:** The per-eye clear tracked its frame in a closure local to each eye's render target. When both eyes shared one color texture at the same layer index, clearing the right eye issued a second full clear of the shared texture and wiped the left eye's rendered output.
- **Fix:** Use a Babylon.js build that includes the fix (PR #19437, merged after 9.40.0), which tracks cleared attachments per frame on the provider and clears a shared attachment only once per frame. Texture-array stereo with separate layers still clears each slice.
- **Self-check (runtime):** Run the WebXR scene on WebGPU in a runtime that uses side-by-side stereo, and capture both eyes. Pass when: Both eyes show their own rendered view, and neither eye is erased by the other eye's clear.
- **Micro-insights:** Synopsis: WebXR session start, resolution and rendering on WebGL and WebGPU (syn_D18_1_w49). API names were checked against Babylon.js master source at 5ea8ffc (after the 9.40.0 release).
- **Linked challenges:** `pairs_with` `ch_babylon_webgpu_xr_autoclear_false_renders_black`: Both are Babylon.js WebGPU XR clear problems that affect the eyes.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/5ea8ffcd4f4dedbffd2ddadb8a4717a171aba718/packages/dev/core/src/XR/webXRWebGPURenderTargetTextureProvider.ts), [2](https://github.com/BabylonJS/Babylon.js/pull/19437)
- **Attribution:** Babylon.js source, licensed Apache-2.0; content paraphrased

### A Babylon.js WebXR scene on WebGPU renders solid black in both eyes when scene.autoClear is false (`ch_babylon_webgpu_xr_autoclear_false_renders_black`)
- **Platforms / Engine / Language:** web, vr | `babylon` | js_ts
- **Symptom:** A Babylon.js WebXR scene that turns off color clearing, for example as a skybox optimization, renders solid black in both eyes on WebGPU, while the same scene works on WebGL.
- **Root cause:** The per-eye clear returned early whenever scene.autoClear was false, so depth was not cleared either. Unlike WebGL XR, where the browser clears projection layer depth to 1.0, WebGPU depth textures start at 0.0, so the default LESS depth test rejected every draw.
- **Fix:** Use a Babylon.js build that includes the fix (PR #19422, merged after 9.40.0), which decides color clearing and depth/stencil clearing separately, matching Scene._clear(). On older builds, keep scene.autoClear true for WebGPU XR, or clear depth yourself.
- **Self-check (runtime):** Run the WebXR scene on WebGPU with scene.autoClear = false and scene.autoClearDepthAndStencil left at its default, and check both eyes. Pass when: Both eyes render the scene normally with color clearing turned off.
- **Micro-insights:** Synopsis: WebXR session start, resolution and rendering on WebGL and WebGPU (syn_D18_1_w49). API names were checked against Babylon.js master source at 5ea8ffc (after the 9.40.0 release).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/5ea8ffcd4f4dedbffd2ddadb8a4717a171aba718/packages/dev/core/src/XR/webXRWebGPURenderTargetTextureProvider.ts), [2](https://github.com/BabylonJS/Babylon.js/pull/19422)
- **Attribution:** Babylon.js source, licensed Apache-2.0; content paraphrased

### Babylon.js WebGPU XR with MSAA fails validation when rendering the second eye of a stereo array texture (`ch_babylon_webgpu_xr_msaa_fails_on_right_eye_array_layer`)
- **Platforms / Engine / Language:** web, vr | `babylon` | js_ts
- **Symptom:** With WebGPU and MSAA in WebXR, rendering the right eye of a two-layer stereo array texture raises a WebGPU validation error.
- **Root cause:** The MSAA texture for each layer index is a one-layer multisampled texture, but the attachment view carried baseArrayLayer = layerIndex. Passing baseArrayLayer above 0 to createView on a one-layer texture fails validation.
- **Fix:** Use a Babylon.js build that includes the fix (PR #19377, merged after 9.40.0), which keeps baseArrayLayer at 0 on the MSAA attachment views while the resolve target keeps its layer. The same PR sizes GeometryBufferRenderer from a camera's outputRenderTarget, which fixes screen-space effects in XR when the XR target differs from the canvas.
- **Self-check (runtime):** Start a WebXR session on WebGPU with MSAA enabled, and check the console for validation errors and both eyes for correct output. Pass when: No WebGPU validation error appears and both eyes render with MSAA.
- **Micro-insights:** Synopsis: WebXR session start, resolution and rendering on WebGL and WebGPU (syn_D18_1_w49). API names were checked against Babylon.js master source at 5ea8ffc (after the 9.40.0 release).
- **Linked challenges:** `pairs_with` `ch_babylon_webgpu_xr_right_eye_clear_erases_left_eye`: Both are Babylon.js WebGPU XR problems with the right eye.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/5ea8ffcd4f4dedbffd2ddadb8a4717a171aba718/packages/dev/core/src/Engines/webgpuEngine.pure.ts), [2](https://github.com/BabylonJS/Babylon.js/blob/5ea8ffcd4f4dedbffd2ddadb8a4717a171aba718/packages/dev/core/src/Rendering/geometryBufferRenderer.pure.ts), [3](https://github.com/BabylonJS/Babylon.js/pull/19377)
- **Attribution:** Babylon.js source, licensed Apache-2.0; content paraphrased

### three.js WebGPURenderer ignores the XR framebuffer scale factor (`ch_threejs_webgpu_xr_framebuffer_scale_ignored`)
- **Platforms / Engine / Language:** web, vr | `threejs` | js_ts
- **Symptom:** Calling renderer.xr.setFramebufferScaleFactor() before starting a WebXR session has no effect with WebGPURenderer, so VR renders at full resolution even when a lower scale was requested.
- **Root cause:** The WebGPU path of XRManager stored the requested scale but did not pass scaleFactor when creating the projection layer with XRGPUBinding.createProjectionLayer().
- **Fix:** Update three.js to a build that includes the fix (PR #36115, merged after r188), which passes scaleFactor to the WebGPU projection layer as the WebGL backend already did.
- **Self-check (runtime):** With WebGPURenderer, call renderer.xr.setFramebufferScaleFactor(0.8) before starting the session, and compare the per-eye viewport size with the WebGL2 result. Pass when: The WebGPU XR viewport per eye matches the requested scale, as it does on WebGL2.
- **Micro-insights:** Synopsis: WebXR session start, resolution and rendering on WebGL and WebGPU (syn_D18_1_w49). On Quest 3, a scale of 0.8 gave a 1344 x 1408 viewport per eye after the fix, instead of 1680 x 1760. API names were checked against three.js source at 631b2cb (after r188).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-49-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-49-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/631b2cbac5456bc34d128fdb139f682f29c2da7b/src/renderers/common/XRManager.js), [2](https://github.com/mrdoob/three.js/pull/36115)
- **Attribution:** three.js source, licensed MIT; content paraphrased

## Wave 54: Challenge Playbook & Micro-Insights

### Registering a Godot OpenXR composition layer twice leaves a dangling pointer on free (`ch_godot54_openxr_double_composition_layer_dangling_ptr`)
- **Platforms / Engine / Language:** vr, pc, mobile | `godot` | gdscript, cpp
- **Symptom:** An OpenXR scene crashes or corrupts memory when a composition layer node is freed after being registered more than once.
- **Root cause:** OpenXRCompositionLayerExtension::registered_composition_layers stored raw CompositionLayer pointers with push_back() and no duplicate check, while unregister removed only the first match and free unregistered once, leaving a dangling pointer in the list.
- **Fix:** Ensure each OpenXRCompositionLayer is registered only once on Godot 4.8-stable and earlier. Pull request #125548 (merged 2026-12-11 on master, targeting 4.9, not in 4.8-stable) makes composition layer registration idempotent.
- **Trade-off:** Idempotent registration avoids dangling pointers with a small duplicate check during registration, which runs rarely.
- **Self-check (runtime):** Register an OpenXRCompositionLayer twice, unregister and free it, then advance several XR frames under AddressSanitizer or a debug build. Pass when: No duplicate entry remains in registered_composition_layers and no use-after-free occurs.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-54-troubleshooting), [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-54-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/125548), [2](https://github.com/godotengine/godot/commit/0182d0a2)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### Godot XRHandTracker.get_hand_joint_flags() returns garbage bits before first hand track (`ch_godot54_xr_hand_tracker_uninitialized_joint_flags`)
- **Platforms / Engine / Language:** vr, mobile, pc | `godot` | gdscript, cpp
- **Symptom:** Before a player's hand is tracked for the first time (observed on Quest 3), get_hand_joint_flags() reports valid orientation or position bits and triggers phantom hand poses or grabs.
- **Root cause:** XRHandTracker::hand_joint_flags had no member initializer and BitField's default constructor left its storage uninitialized until the first tracking update wrote to it.
- **Fix:** Update to Godot 4.8-stable or later, which includes pull request #125564 zero-initializing hand_joint_flags. On older builds, gate joint reads on has_tracking_data before inspecting joint flags.
- **Trade-off:** Gating on has_tracking_data adds one branch per hand per frame but prevents acting on stale or uninitialized joint flags.
- **Self-check (runtime):** Query XRHandTracker.get_hand_joint_flags() on startup before either hand enters the headset cameras. Pass when: All joint flags read as 0 until tracking data arrives.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-54-troubleshooting), [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-54-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/125564), [2](https://github.com/godotengine/godot/commit/d721624a)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### Godot OpenXR chains eye-tracked foveation struct on Vulkan even when the extension is disabled (`ch_godot54_openxr_eye_tracked_foveation_chained_without_ext`)
- **Platforms / Engine / Language:** vr, pc, mobile | `godot` | cpp, gdscript
- **Symptom:** OpenXR validation layers report an unrecognized struct or initialization fails on Vulkan runtimes when eye-tracked foveation is not requested or not supported.
- **Root cause:** OpenXRFbFoveationExtension chained XrSystemFoveationEyeTrackedPropertiesMETA into XrSystemProperties.next on Vulkan even when XR_META_foveation_eye_tracked was never enabled or was refused by the runtime.
- **Fix:** Update to Godot 4.8-stable or later, which includes pull request #125556 so the properties struct is chained only when XR_META_foveation_eye_tracked is enabled.
- **Trade-off:** Requires upgrading to 4.8-stable or patching the OpenXR module; no runtime overhead.
- **Self-check (runtime):** Launch a Vulkan OpenXR project with xr/openxr/foveation_eye_tracked disabled and OpenXR validation layers enabled. Pass when: xrGetSystemProperties succeeds with zero validation errors about XrSystemFoveationEyeTrackedPropertiesMETA.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-54-troubleshooting), [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-54-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/125556), [2](https://github.com/godotengine/godot/commit/eb7f8b33)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### Failing OpenXR frame-loop calls flood Godot logs at 72 to 120 lines per second (`ch_godot54_openxr_frame_loop_errors_log_spam`)
- **Platforms / Engine / Language:** vr, mobile, pc | `godot` | cpp, gdscript
- **Symptom:** When an OpenXR runtime enters an error state during xrWaitFrame, xrBeginFrame, or xrEndFrame, stdout and logcat are flooded at headset refresh rate (72-120 Hz), burying the original root cause and hurting frame pacing.
- **Root cause:** All four frame-loop failure sites in openxr_api.cpp emitted an error unconditionally on every frame instead of deduplicating consecutive identical errors.
- **Fix:** Update to Godot 4.8-stable or later, which includes pull request #125557 to stop repeating identical frame-loop errors every frame.
- **Trade-off:** Deduplicating repeated errors keeps logs readable while still reporting state transitions.
- **Self-check (runtime):** Force an OpenXR session interruption or runtime error and capture logcat/stdout for 5 seconds. Pass when: Each frame-loop error logs once per failure transition rather than 72-120 times per second.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-54-troubleshooting), [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-54-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/125557), [2](https://github.com/godotengine/godot/commit/d26c4868)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### Godot OpenXR spatial container teardown aborts partway through on an intermediate error (`ch_godot54_openxr_spatial_container_partial_destroy_leak`)
- **Platforms / Engine / Language:** vr, mobile, pc | `godot` | cpp
- **Symptom:** Destroying an OpenXR spatial container after a runtime error leaves remaining OpenXR handles or resources unreleased.
- **Root cause:** The spatial container destruction path returned early when an intermediate OpenXR call failed instead of continuing to clean up the rest of the container state.
- **Fix:** Update to Godot 4.8-stable or later, which includes pull request #125615 so spatial container teardown logs errors and continues destroying remaining resources.
- **Trade-off:** Continuing teardown on error guarantees cleanup even during runtime loss, at the cost of checking each step independently.
- **Self-check (static):** Inspect OpenXRSpatialContainerExtension destruction paths or simulate an intermediate teardown error during XR session shutdown. Pass when: Subsequent cleanup steps still execute and release handles after an earlier error.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-54-troubleshooting), [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-54-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/125615), [2](https://github.com/godotengine/godot/commit/ed77c952)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### Godot OpenXR hand tracking checks velocity validity bits against locationFlags (`ch_godot54_openxr_hand_joint_velocity_checks_location_flags`)
- **Platforms / Engine / Language:** vr, mobile, pc | `godot` | gdscript, cpp
- **Symptom:** Hand joint linear and angular velocity flags report valid even when the OpenXR runtime did not supply velocities, causing bad throw physics or gesture detection.
- **Root cause:** OpenXRHandTrackingExtension::on_process() tested XR_SPACE_VELOCITY_LINEAR_VALID_BIT and XR_SPACE_VELOCITY_ANGULAR_VALID_BIT against location.locationFlags, whose bit values coincide with orientation/position valid bits, so it compiled silently and reported false positives.
- **Fix:** Update to Godot 4.8-stable or later, which includes pull request #125563 checking velocity.velocityFlags instead of location.locationFlags.
- **Trade-off:** Games relying on velocity flags must handle joints where velocity is genuinely unavailable by falling back to finite-difference position deltas.
- **Self-check (runtime):** Run on a runtime or mock where locationFlags are valid but velocityFlags are 0, and read XRHandTracker joint velocity validity flags. Pass when: Linear and angular velocity valid flags remain false whenever velocityFlags are unset.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-54-troubleshooting), [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-54-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/125563), [2](https://github.com/godotengine/godot/commit/5e433d56)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### Godot Android XR editor or app breaks when transitioning from Full Space to Home Space (`ch_godot54_android_xr_fsm_to_hsm_transition_issue`)
- **Platforms / Engine / Language:** vr, mobile | `godot` | gdscript
- **Symptom:** Switching an Android XR session from Full Space Mode (FSM) back to Home Space Mode (HSM) leaves the activity or XR surface in a broken state.
- **Root cause:** GodotEditor.kt did not handle the Android XR Full Space to Home Space transition lifecycle cleanly.
- **Fix:** Update to Godot 4.8-stable or later, which includes pull request #125274 fixing the FSM-to-HSM transition on Android XR.
- **Trade-off:** Requires testing both Full Space and Home Space entry/exit transitions on Android XR hardware or emulator.
- **Self-check (runtime):** Launch on Android XR in Full Space Mode, switch to Home Space Mode, then switch back to Full Space Mode. Pass when: The app remains responsive and renders cleanly across both transitions.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-54-troubleshooting), [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-54-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/125274), [2](https://github.com/godotengine/godot/commit/203bf0a2)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### Godot visionOS XR creates redundant wrapped Compositor Services textures within a single frame (`ch_godot54_visionos_compositor_textures_not_reused_in_frame`)
- **Platforms / Engine / Language:** vr | `godot` | cpp
- **Symptom:** On visionOS, repeated texture wrapping of Compositor Services drawables within the same frame adds per-frame allocation overhead and risks lifetime mismatches.
- **Root cause:** VisionOSXRInterface wrapped Compositor Services color and depth textures fresh on each lookup within a frame instead of reusing the wrapped texture for the frame.
- **Fix:** Update to Godot 4.8-stable or later, which includes pull request #125167 reusing wrapped Compositor Services textures within each frame.
- **Trade-off:** Reusing wrapped textures per frame requires clearing or invalidating the cache cleanly at frame end.
- **Self-check (runtime):** Profile VisionOSXRInterface texture wrapping across 100 XR frames on visionOS simulator or device. Pass when: Each drawable texture is wrapped once per frame and reused for subsequent passes in that frame.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-54-troubleshooting), [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/125167), [2](https://github.com/godotengine/godot/commit/960f4db5)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### Resizing the desktop mirror window in a Godot XR session breaks or misconfigures XR render buffers (`ch_godot54_xr_desktop_window_resize_reconfigure`)
- **Platforms / Engine / Language:** vr, pc | `godot` | gdscript, cpp
- **Symptom:** Resizing the desktop companion window while XR is active triggers broken buffer reconfiguration or distorted desktop/headset rendering.
- **Root cause:** Window resize handling in scene/main/window.cpp did not properly account for active XR viewports when reconfiguring render scene buffers.
- **Fix:** Update to Godot 4.8-stable or later, which includes pull request #125270 fixing XR desktop window resizing.
- **Trade-off:** None beyond keeping the desktop mirror window responsive without disturbing headset swapchain dimensions.
- **Self-check (runtime):** Start a desktop PCVR OpenXR session and drag-resize the desktop mirror window several times. Pass when: Both the headset view and desktop mirror remain crisp with no render buffer errors.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-54-troubleshooting), [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/125270), [2](https://github.com/godotengine/godot/commit/101bc51c)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### Godot WebXR misdetects WebXR Layers support on desktop Chrome (`ch_godot54_webxr_layers_detection_mismatch_desktop_chrome`)
- **Platforms / Engine / Language:** vr, web | `godot` | js_ts, gdscript
- **Symptom:** A Godot WebXR build fails or takes the wrong rendering path on desktop Chrome because it thinks WebXR Layers are supported when desktop Chrome's implementation is incomplete.
- **Root cause:** library_godot_webxr.js used a different feature check for WebXR Layers than the WebXR Layers polyfill, producing false positives on desktop Chrome.
- **Fix:** Update to Godot 4.8-stable or later, which includes pull request #125215 aligning Godot's WebXR Layers detection with the polyfill check.
- **Trade-off:** Falls back cleanly to standard WebGL layer rendering on browsers with partial Layers API support.
- **Self-check (runtime):** Launch a Godot WebXR export in desktop Chrome (with WebXR emulator or PCVR) and verify session startup and frame presentation. Pass when: WebXR session starts without XRWebGLBinding layer errors.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-54-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting), [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/125215), [2](https://github.com/godotengine/godot/commit/b04cda2f)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### Three.js HTMLMesh stays clipped or stretched when its DOM element changes size in VR (`ch_threejs54_htmlmesh_does_not_resize_on_dom_change`)
- **Platforms / Engine / Language:** vr, web | `threejs` | js_ts
- **Symptom:** Expanding a collapsible UI panel (such as lil-gui) rendered via Three.js HTMLMesh in VR clips the bottom controls or distorts aspect ratio.
- **Root cause:** HTMLMesh created its PlaneGeometry and canvas texture once at construction and did not resize either when the backing DOM element's dimensions changed.
- **Fix:** Update to Three.js r188 or later, which includes pull request #35842 resizing both the texture and plane geometry when the DOM element changes size.
- **Trade-off:** Dynamic resizing recreates or updates the canvas backing store when dimensions change, so avoid animating DOM sizes every frame.
- **Self-check (runtime):** Create an HTMLMesh wrapping a collapsible panel, toggle it open and closed in WebXR, and inspect the mesh bounds and texture. Pass when: The plane aspect ratio and rendered UI update cleanly with no clipping.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-54-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/pull/35842), [2](https://github.com/mrdoob/three.js/commit/f359be80)
- **Attribution:** Three.js source and pull requests, licensed MIT; content paraphrased

### Three.js XRHandModelFactory re-downloads hand GLTF models on every controller reconnect (`ch_threejs54_xr_hand_model_factory_redundant_downloads`)
- **Platforms / Engine / Language:** vr, web | `threejs` | js_ts
- **Symptom:** Hands pop in with a noticeable network delay or stall whenever WebXR hand controllers reconnect or sessions restart.
- **Root cause:** XRHandMeshModel fetched and parsed the hand mesh asset from the network each time a hand model was created instead of caching loaded models in XRHandModelFactory.
- **Fix:** Update to Three.js r184 or later (verified present in r188), which includes pull request #33252 adding model caching to XRHandModelFactory.
- **Trade-off:** Cached hand models stay in memory across reconnects, trading a small static memory footprint for instant hand reappearance.
- **Self-check (runtime):** Enter WebXR hand tracking, toggle hands out and back or restart the XR session, and inspect the browser Network tab. Pass when: Each hand GLTF model is fetched only once per session lifetime.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-54-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/pull/33252), [2](https://github.com/mrdoob/three.js/commit/e584798c)
- **Attribution:** Three.js source and pull requests, licensed MIT; content paraphrased

### Three.js WebGPURenderer glass or transmissive materials sample the wrong eye in WebXR (`ch_threejs54_webgpu_xr_transmission_wrong_eye_copy`)
- **Platforms / Engine / Language:** vr, web | `threejs` | js_ts
- **Symptom:** Transmissive (glass/water) materials rendered with Three.js WebGPURenderer in WebXR show broken refraction, wrong eye parallax, or missing opaque background.
- **Root cause:** Layered array-camera rendering did not preserve framebuffer-copy boundaries per eye or map eye-local transmission coordinates into shared camera view space.
- **Fix:** Update to Three.js r186 or later (verified present in r188), which includes pull request #34114 replaying transmission framebuffer copies per eye with eye-local coordinate mapping.
- **Trade-off:** Per-eye opaque copies add bandwidth cost in WebXR, so keep transmissive objects sparse on standalone headsets.
- **Self-check (runtime):** Render a transmissive MeshPhysicalMaterial object in WebXR using WebGPURenderer and inspect both eyes. Pass when: Both eyes refract the correct per-eye opaque scene with proper stereo depth.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-54-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/pull/34114), [2](https://github.com/mrdoob/three.js/commit/d4b5a81d)
- **Attribution:** Three.js source and pull requests, licensed MIT; content paraphrased

### Three.js WebGPURenderer fails to enter WebXR on headsets without the webgpu XR session feature (`ch_threejs54_webgpu_renderer_needs_webgl_xr_fallback`)
- **Platforms / Engine / Language:** vr, web | `threejs` | js_ts
- **Symptom:** A Three.js app using WebGPURenderer renders on the flat page but fails to present in WebXR on browsers/headsets that do not yet expose WebGPU WebXR sessions.
- **Root cause:** Not all WebXR runtimes support the 'webgpu' XR session feature, so a WebGPU-only renderer cannot bind to a WebGL-backed XRSession without an explicit fallback.
- **Fix:** Use Three.js r188 (contains pull request #33497) and configure WebGLXRFallback from addons so the page renders with WebGPU normally and automatically falls back to WebGL when an XR session lacks the 'webgpu' feature.
- **Trade-off:** Materials and custom nodes must remain compatible with the WebGL backend fallback path.
- **Self-check (runtime):** Open a WebGPURenderer WebXR scene on a browser whose XRSession lacks the 'webgpu' feature and click Enter VR. Pass when: The app seamlessly switches to WebGL for the XR session and resumes WebGPU after exiting VR.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-54-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/pull/33497), [2](https://github.com/mrdoob/three.js/commit/e3e988a1)
- **Attribution:** Three.js source and pull requests, licensed MIT; content paraphrased

### Babylon.js WebXR leaks detached controller pointer meshes when the XR session ends first (`ch_babylon54_webxr_detached_pointer_meshes_leak_on_session_end`)
- **Platforms / Engine / Language:** vr, web | `babylon` | js_ts
- **Symptom:** Repeatedly entering and exiting WebXR leaks laser pointer meshes and their materials in the scene when the session ends before controller detachment cleanup runs.
- **Root cause:** Pointer selection only disposed a detached controller's pointer meshes and materials on the normal detach path, missing meshes when the XR session ended first.
- **Fix:** On Babylon.js 9.40.0 and earlier, explicitly dispose leftover XR pointer meshes in onSessionEndedObservable. Pull request #19254 (merged 2026-12-19 on master, after 9.40.0, unreleased) releases detached pointer meshes when the session ends first.
- **Trade-off:** Explicit session-end disposal ensures zero scene mesh growth across repeated VR entries.
- **Self-check (runtime):** Enter and exit a Babylon.js WebXR session 5 times with controllers active and log scene.meshes.length and scene.materials.length. Pass when: Mesh and material counts return to baseline after every XR session exit.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-54-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/pull/19254), [2](https://github.com/BabylonJS/Babylon.js/commit/a6bf2aab)
- **Attribution:** Babylon.js source and pull requests, licensed Apache-2.0; content paraphrased

### Babylon.js particles and GlowLayer collapse onto eye 0 under single-pass MULTIVIEW VR (`ch_babylon54_multiview_particles_and_glowlayer_collapse_one_eye`)
- **Platforms / Engine / Language:** vr, web | `babylon` | js_ts
- **Symptom:** On Quest Browser and other MULTIVIEW WebXR runtimes, ThinParticleSystem, GPUParticleSystem, and GlowLayer render only in one eye or with broken stereo parallax.
- **Root cause:** Particle and GlowLayer shaders lacked single-pass MULTIVIEW stereo projection, projecting both eyes using eye 0's transform.
- **Fix:** On Babylon.js 9.40.0 and earlier, disable multiview for scenes relying on GlowLayer/GPUParticleSystem or test against a post-9.40.0 build. Pull request #19392 (merged 2026-12-17 on master, after 9.40.0, unreleased) adds single-pass MULTIVIEW support to ThinParticleSystem, GPUParticleSystem, and GlowLayer.
- **Trade-off:** Disabling multiview doubles scene draw calls on standalone headsets until the post-9.40.0 fix ships.
- **Self-check (runtime):** Enable WebXR multiview on Quest Browser with active GPUParticleSystem and GlowLayer and check both eyes individually. Pass when: Particles and emissive glow appear in both eyes with matching stereo depth.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-54-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/pull/19392), [2](https://github.com/BabylonJS/Babylon.js/commit/03db7ebf)
- **Attribution:** Babylon.js source and pull requests, licensed Apache-2.0; content paraphrased

### Babylon.js WebXR removeLayer() destroys a composition layer while the runtime still reads it (`ch_babylon54_xr_removed_layer_destroyed_before_next_frame`)
- **Platforms / Engine / Language:** vr, web | `babylon` | js_ts
- **Symptom:** Removing a WebXR composition layer or detaching the WebXRLayers feature triggers WebXR runtime errors or black/corrupt frames on the transition tick.
- **Root cause:** removeLayer() updated XR render state and immediately destroyed the composition layer in the same tick, even though the XR runtime can keep referencing that layer until the next XR frame applies the new render state.
- **Fix:** Update to Babylon.js 9.40.0 or later, which includes pull request #19244 deferring layer destruction until the render state without the layer is in effect.
- **Trade-off:** Deferring destruction by one frame keeps the layer's GPU memory alive for one extra frame to guarantee runtime safety.
- **Self-check (runtime):** Add and remove a WebXRCompositionLayer dynamically mid-session and watch the console for XR layer invalidation errors. Pass when: Layer removal completes with zero WebGL/WebXR errors and no dropped frames.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-54-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/pull/19244), [2](https://github.com/BabylonJS/Babylon.js/commit/68652757)
- **Attribution:** Babylon.js source and pull requests, licensed Apache-2.0; content paraphrased

### PlayCanvas WebGL AR camera access (XrView.textureColor) is blank on the first frame or leaks into other draws (`ch_playcanvas54_webgl_xr_camera_image_missing_first_frame`)
- **Platforms / Engine / Language:** web, mobile | `playcanvas` | js_ts
- **Symptom:** In WebGL AR camera-access mode (observed on Pixel 7a Chrome), XrView.textureColor is empty until something else samples it, or camera image state leaks into unrelated draws.
- **Root cause:** WebGLXrBridge did not copy the WebXR camera image on the first frame before sampling and left GL texture binding state affecting subsequent draws; WebGPU did not have either bug.
- **Fix:** Update to PlayCanvas v2.25.0 or later, which includes pull request #10386 copying the camera image from the first frame and restoring WebGL state cleanly.
- **Trade-off:** None; restores parity between WebGL and WebGPU AR camera access.
- **Self-check (runtime):** Start an AR camera-access session on WebGL (Android Chrome) and inspect frame 1 and subsequent scene draws. Pass when: XrView.textureColor contains the live camera feed from frame 1 without corrupting other draws.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-54-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/playcanvas/engine/pull/10386), [2](https://github.com/playcanvas/engine/commit/1b668481)
- **Attribution:** PlayCanvas Engine source and pull requests, licensed MIT; content paraphrased

### PlayCanvas XrManager.fixedFoveation logs a false MSAA warning on WebGPU (`ch_playcanvas54_webgpu_fixed_foveation_false_msaa_warning`)
- **Platforms / Engine / Language:** web | `playcanvas` | js_ts
- **Symptom:** Setting XrManager.fixedFoveation with MSAA enabled on WebGPU warns that fixed foveation is ignored, misleading developers into disabling MSAA or foveation unnecessarily.
- **Root cause:** XrManager emitted the MSAA warning unconditionally across backends, even though fixed foveation is only ignored with MSAA on WebGL and works with MSAA on WebGPU.
- **Fix:** Update to PlayCanvas v2.25.0 or later, which includes pull request #10382 restricting the warning to WebGL.
- **Trade-off:** On WebGL, developers must still choose between MSAA and fixed foveation.
- **Self-check (runtime):** Enable MSAA and set xr.fixedFoveation > 0 on both WebGPU and WebGL devices and inspect console warnings. Pass when: WebGPU logs no warning and applies foveation; WebGL still warns accurately.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-54-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/playcanvas/engine/pull/10382), [2](https://github.com/playcanvas/engine/commit/0f98de7f)
- **Attribution:** PlayCanvas Engine source and pull requests, licensed MIT; content paraphrased

### PlayCanvas WebGL XrView.textureDepth stays blank because CPU depth uploads fail against its 4x4 texture (`ch_playcanvas54_webgl_xr_cpu_depth_texture_upload_fails_4x4`)
- **Platforms / Engine / Language:** web, mobile | `playcanvas` | js_ts
- **Symptom:** On WebGL AR devices that provide CPU-based WebXR depth (such as phones), XrView.textureDepth remains empty and depth occlusion never works.
- **Root cause:** XrView initialized its depth texture at 4x4 and never reallocated it when CPU depth data arrived at a different resolution, causing every WebGL texture upload to fail.
- **Fix:** Update to PlayCanvas v2.25.0 or later, which includes pull request #10376 reallocating XrView's depth texture whenever CPU depth dimensions change.
- **Trade-off:** Reallocation occurs only when the reported depth resolution changes, avoiding per-frame allocations.
- **Self-check (runtime):** Run a WebXR depth-sensing session on a WebGL phone providing CPU depth and verify XrView.textureDepth dimensions and non-zero depth values. Pass when: textureDepth matches the incoming CPU depth resolution and uploads with zero WebGL errors.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-54-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-54-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-54-troubleshooting)
- **Sources:** [1](https://github.com/playcanvas/engine/pull/10376), [2](https://github.com/playcanvas/engine/commit/09aa1f6c)
- **Attribution:** PlayCanvas Engine source and pull requests, licensed MIT; content paraphrased

## Wave 56: Challenge Playbook & Micro-Insights

Added by Wave 56 thin-coverage research (January 2, 2027). Each entry mirrors its sharded micro-node and links to primary sources.

### A-Frame text fails under a strict Content Security Policy without unsafe-eval (`fm_aframe56_text_component_unsafe_eval_strict_csp`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** Loading an A-Frame scene with text throws EvalError: refused to evaluate a string as JavaScript because 'unsafe-eval' is not allowed.
- **Root cause:** The text stack (layout-bmfont-text / three-bmfont-text) used new Function(), which strict CSP blocks (aframevr/aframe issue #5028).
- **Fix:** Update to A-Frame v1.8.0 or later, which includes pull request #5821 updating three-bmfont-text to a version that does not use new Function().
- **Trade-off:** None.
- **Self-check (runtime):** Serve an A-Frame scene that uses the text component with a CSP that omits 'unsafe-eval' and check the console. Pass when: No unsafe-eval EvalError appears and the text renders.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-56-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/aframevr/aframe/issues/5028), [2](https://github.com/aframevr/aframe/pull/5821)
- **Attribution:** A-Frame source, issues and pull requests, licensed MIT; content paraphrased

### A-Frame raycaster errors when it hits a sprite because raycaster.camera is not set (`fm_aframe56_raycaster_missing_camera_breaks_sprite_hits`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** Hovering or pointing at a sprite logs a three.js Sprite raycast error because the raycaster has no camera.
- **Root cause:** Sprite raycasting needs raycaster.camera, and the A-Frame raycaster did not set it to the active camera (aframevr/aframe pull request #5801).
- **Fix:** Update to A-Frame v1.8.0 or later, which includes pull request #5801: it sets raycaster.camera to the active camera before intersectObjects and clears it afterwards so a removed camera is not kept.
- **Trade-off:** None.
- **Self-check (runtime):** Point the cursor or controller ray at a THREE.Sprite in an A-Frame scene and watch the console. Pass when: The sprite is hit without a raycast error.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-56-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/aframevr/aframe/pull/5801)
- **Attribution:** A-Frame source, issues and pull requests, licensed MIT; content paraphrased

### A-Frame obb-collider with centerModel does not center on text-geometry (`fm_aframe56_obb_collider_text_geometry_not_centered`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** An oriented bounding box collider on text-geometry is offset from the text when centerModel: true is set.
- **Root cause:** obb-collider assumed the mesh came from a glTF model and centered only on the model-loaded event, which text-geometry never fires (aframevr/aframe pull request #5833).
- **Fix:** Update to A-Frame v1.8.0 or later, which includes pull request #5833: it uses the generic mesh object and centers during init.
- **Trade-off:** None.
- **Self-check (runtime):** Attach obb-collider="centerModel: true" to a text-geometry entity and show the collider. Pass when: The collider is centered on the text.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-56-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/aframevr/aframe/pull/5833)
- **Attribution:** A-Frame source, issues and pull requests, licensed MIT; content paraphrased

### OpenXR returns XR_ERROR_VALIDATION_FAILURE for an out-of-range swapchain imageArrayIndex (`ch_openxr56_invalid_image_array_index_returns_validation_failure`)
- **Platforms / Engine / Language:** vr | `vr` | cpp
- **Symptom:** xrEndFrame fails when a composition layer names an imageArrayIndex equal to or greater than the swapchain's arraySize, and the error is not one of the swapchain-specific errors.
- **Root cause:** Runtimes must validate usage, and when no specific error is named the fallback is XR_ERROR_VALIDATION_FAILURE; the spec now states this for imageArrayIndex (KhronosGroup/OpenXR-Docs issue #34).
- **Fix:** Keep imageArrayIndex below the arraySize given when the swapchain was created, and treat XR_ERROR_VALIDATION_FAILURE from xrEndFrame as a sign of an invalid layer field.
- **Trade-off:** None.
- **Self-check (runtime):** Submit a projection layer with imageArrayIndex equal to the swapchain arraySize under the validation layer. Pass when: The runtime returns XR_ERROR_VALIDATION_FAILURE, and valid indices succeed.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/issues/34)
- **Attribution:** Khronos OpenXR specification repository issues and pull requests, specification text CC BY 4.0; content paraphrased

### OpenXR XR_KHR_locate_spaces sample initializes XrSpaceLocationsKHR with the wrong type token (`fm_openxr56_locate_spaces_sample_wrong_struct_type`)
- **Platforms / Engine / Language:** vr | `vr` | cpp
- **Symptom:** Copying the extension's sample code makes a conformant runtime reject the xrLocateSpacesKHR call.
- **Root cause:** The sample initialized XrSpaceLocationsKHR with XR_TYPE_SPACES_LOCATE_INFO_KHR, the type of the input struct, instead of XR_TYPE_SPACE_LOCATIONS_KHR (KhronosGroup/OpenXR-Docs pull request #200).
- **Fix:** Set type to XR_TYPE_SPACE_LOCATIONS_KHR on XrSpaceLocationsKHR, as fixed in pull request #200 and as the core-spec sample already did.
- **Trade-off:** None.
- **Self-check (static):** Check every XrSpaceLocationsKHR initializer in the project for its type field. Pass when: Each XrSpaceLocationsKHR uses XR_TYPE_SPACE_LOCATIONS_KHR and the runtime accepts the call.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/pull/200)
- **Attribution:** Khronos OpenXR specification repository issues and pull requests, specification text CC BY 4.0; content paraphrased

### OpenXR reports a valid but untracked pose between two static entities during tracking loss (`ch_openxr56_tracking_loss_static_entities_valid_not_tracked`)
- **Platforms / Engine / Language:** vr | `vr` | cpp
- **Symptom:** During tracking loss, xrLocateSpace between two static entities returns VALID bits set and TRACKED bits unset, which code that requires TRACKED discards.
- **Root cause:** During tracking loss, the runtime should return POSITION and ORIENTATION VALID set and TRACKED unset for spaces of two static entities when their relative pose is known, so apps can use the latest known relationship (KhronosGroup/OpenXR-Docs issue #119).
- **Fix:** Accept poses with VALID set even when TRACKED is unset for static relationships, and only require TRACKED when live tracking matters.
- **Trade-off:** An untracked pose may be older than a tracked one.
- **Self-check (runtime):** Locate one static space relative to another while tracking is lost and inspect locationFlags. Pass when: The app keeps using the pose when VALID is set, even if TRACKED is unset.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/issues/119)
- **Attribution:** Khronos OpenXR specification repository issues and pull requests, specification text CC BY 4.0; content paraphrased

### OpenXR has no core event when the recommended view image size changes (`ch_openxr56_recommended_view_size_change_needs_extension`)
- **Platforms / Engine / Language:** vr | `vr` | cpp
- **Symptom:** Changing a runtime resolution or supersampling setting does not notify the app, so the new size applies only after restart or polling.
- **Root cause:** Core OpenXR lacked an event for recommended view size changes; the XR_EXT_view_configuration_views_change extension provides it, and XR_META_recommended_layer_resolution is related (KhronosGroup/OpenXR-Docs issue #19).
- **Fix:** Enable XR_EXT_view_configuration_views_change when the runtime supports it and recreate swapchains when the event arrives; otherwise query xrEnumerateViewConfigurationViews at session start.
- **Trade-off:** Recreating swapchains mid-session needs care to avoid dropped frames.
- **Self-check (runtime):** Change the runtime's resolution setting while the app runs with the extension enabled. Pass when: The app receives the change event and renders at the new recommended size without restarting.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/issues/19)
- **Attribution:** Khronos OpenXR specification repository issues and pull requests, specification text CC BY 4.0; content paraphrased
