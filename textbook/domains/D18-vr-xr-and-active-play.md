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

## 7. PRN Triggers & Detailed Playbooks
- **Triggers:** A (a creator asks for VR/XR or an active sports game), B (before freezing a VR build, check comfort and frame time), D (a new VR or biomechanics resource appears, such as the Booca release), E (before reporting a VR game ready).
- **Detailed References:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md) · [vr/X_COMMUNITY_INDEX_PHASE3.md](../../engines/vr/X_COMMUNITY_INDEX_PHASE3.md) · [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md) · [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md) · [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md) · [unreal/PLAYBOOK.md](../../engines/unreal/PLAYBOOK.md) · [D11](D11-ui-ux-input-and-accessibility.md) · [D13](D13-performance-and-platform-optimization.md) · [D15](D15-safety-compliance-licensing-and-privacy.md) · [CROSS_ENGINE §6.21](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#621-layered-realistic-snow-breakdown-symptom-to-layer-diagnosis-and-snow-and-water-alternates-compared-vetted-december-28-2026) (SnowVR)
