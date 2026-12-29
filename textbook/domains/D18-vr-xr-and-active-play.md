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

## 7. PRN Triggers & Detailed Playbooks
- **Triggers:** A (a creator asks for VR/XR or an active sports game), B (before freezing a VR build, check comfort and frame time), D (a new VR or biomechanics resource appears, such as the Booca release), E (before reporting a VR game ready).
- **Detailed References:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md) · [vr/X_COMMUNITY_INDEX_PHASE3.md](../../engines/vr/X_COMMUNITY_INDEX_PHASE3.md) · [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md) · [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md) · [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md) · [unreal/PLAYBOOK.md](../../engines/unreal/PLAYBOOK.md) · [D11](D11-ui-ux-input-and-accessibility.md) · [D13](D13-performance-and-platform-optimization.md) · [D15](D15-safety-compliance-licensing-and-privacy.md) · [CROSS_ENGINE §6.21](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#621-layered-realistic-snow-breakdown-symptom-to-layer-diagnosis-and-snow-and-water-alternates-compared-vetted-december-28-2026) (SnowVR)
- **Challenge Nodes:** `ch_vr_foveated_rendering`, `ch_vr_frame_synthesis`, `ch_vr_composition_layers_overdraw`, `ch_vr_optic_flow_comfort`, `ch_vr_headless_testing`, `ch_motion_jitter_filter`, `ch_openxr_session_stop_resume`, `ch_openxr_recenter_reference_space`, `ch_quest_compat_mode_refresh_rate`, `ch_webxr_visibility_pause`, `ch_webxr_hand_tracking_feature_request`, `ch_visionos_transient_pointer_input`, `fm_visionos_hand_tracking_session_stall`, `ch_hand_pinch_grab_hysteresis`, `ch_hand_ui_target_sizing`, `ch_hand_microgestures_menu_input`, `ch_vr_throw_release_velocity`, `ch_vr_haptic_effect_design`, `ch_vr_snap_turn_angle_options`, `ch_passthrough_alpha_compositing`, `ch_mr_scene_anchor_placement`, `ch_roblox_vr_avatar_tracking_limits`, `ch_vr_network_grab_authority`, `ch_vr_godot_xr_tools_pickable_freeze`, `ch_vr_active_play_energy_estimates`, `ch_vr_camera_rotation_comfort_axes` (look up with `scripts/qr.py --id` or `--neighbors`).
