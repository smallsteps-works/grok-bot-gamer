# D10 — VFX, Audio & Game Feel

> **Scope:** Punchy impacts, readable telegraphs, responsive recoil/hit-stop, commercial-safe SFX/music, and comfortable motion options.

## 1. Subdomains
- **VFX & Shaders:** explosions, hit sparks, trails, weather/rain, ground telegraphs kept within mobile alpha-overdraw budgets.
- **Game Feel ("Juice"):** AI coding agents default to flat prototypes unless directed to run a dedicated **Game Feel & Juice Pass** (momentum movement, speed-dependent FOV, contextual camera shake, hit-stop, physics-driven particles, reactive audio). **Core rule:** every effect must be **proportional to the underlying gameplay physics** with subtle timing/position/intensity micro-variations to prevent repetition, while preserving readability, real-time FPS, and Protocol 19 comfort toggles.
- **SFX & Music:** CC0 sound packs, procedural retro SFX, clean gain staging, and mute-safe visual feedback.

## 2. Smart Defaults (Silent)
- Every critical audio cue (countdown, damage, coin pickup, win) also has a clear visual cue so the game plays great on mute.
- Keep alpha-blended particles (rain, smoke, telegraphs) strictly budgeted on phones.
- Always provide a reduced-motion / screen-shake toggle in Settings.
- **Impact pauses stay short:** a freeze on every hit can look like stuttering, especially in crowded fights. Keep hit-stop very short, scale it to the hit, and save longer pauses for big or finishing blows (§6.22 in CROSS_ENGINE).
- **Comfort by Default (Protocol 19):** reduced-motion option on by default for sensitive players, no rapid full-screen flashing (photosensitivity), and gentle default camera shake.
- Time feel effects in milliseconds and drive them with unscaled time; use Ogg or WAV for loops (`ch_hit_impact`, `ch_gapless_audio_loop`).

## 3. Verified AI / Superintelligence Integrations
- **Agent-Authored Godot VFX:** `francosae/maneki-vfx` (MIT, JSON compiled to GLSL, 63 example effects, ships as an agent skill; requires Godot 4.7+ with GPU/display).
- **WebGL VFX & Audio Stack (MIT):** `Alchemist0823/three.quarks` (Three.js particle/VFX engine), `goldfire/howler.js` (spatial/SFX playback), `Tonejs/Tone.js` (procedural synth soundtracks & dynamic SFX from code), `tweenjs/tween.js` (smooth easing).
- **Local Open-Weight Voice & Music:** `hexgrad/kokoro` (Apache-2.0, 82M local TTS for NPC voice acting), `ACE-Music/ACE-Step-1.5` (MIT, local open-source music generation).
- **Procedural & CC0 Audio:** `chr15m/jsfxr` (Unlicense), Soundza SoundKit (225 CC0 SFX + 25 CC0 music beds), FMOD/Wwise for larger indies.
- **Offline Browser 3D VFX Editor (Optional):** `HarukiExplorer/TsubuNova` (MIT; bundled sounds CC0) — particles + shaders exported to Unreal 5.8, Unity 6, Godot 4.8 .NET, or PNG flipbooks usable in Roblox `ParticleEmitter` flipbooks ([CROSS_ENGINE §6.12](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md)).
- **Roblox Studio Audio Debugging:** built-in Audio Viewport Visualizations (Visualization Modes → Audio) and Audio Activity Monitor (Window → Audio) show source positions, rolloff ranges, clipping colors, and every playing sound ([ASSETS §4.3](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md)).
- **Pre-Baked Cloth and Destruction Playback (§6.17):** recorded Physika bakes (GLB, VAT, morph targets, or smoke/fire flipbooks) play background motion such as flags, banners, curtains, and pre-broken props, but carry no solver or interactive collisions ([CROSS_ENGINE §6.17](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#617-physika-offline-cloth-and-soft-body-bakes-and-the-3dworldbuilding-staged-blender-world-workflow-vetted-december-28-2026)).
- **Layered Snow and Symptom-to-Layer Diagnosis (§6.21):** the MIT `dxu/wobble-fx` snow lab (Three.js, WebGL 2) builds realistic snow from twelve toggleable layers; when snow looks wrong, name the symptom and fix the matching layer (rock-like: subsurface scattering; gray shadows: blue skylight; odd sparkle: crystal grains and glints that twinkle in place; fake tracks: press/pack/loose memory with about one second of slumping). Alternates: `Noniv/snowflow_demo` (MIT, WebGPU, large player-following snowfields) and `SnowVR` (MIT, WebXR, snow reshaped as gameplay). Sharp detail covers about 14 m, and phone performance is unmeasured ([CROSS_ENGINE §6.21](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#621-layered-realistic-snow-breakdown-symptom-to-layer-diagnosis-and-snow-and-water-alternates-compared-vetted-december-28-2026)).

## 4. Failure Modes & Trade-Offs
- **Alpha-overdraw frame drop (`fm_alpha_overdraw_drop`):** full-screen rain/smoke particles tank mobile FPS even when triangle count is low.
- **Visual spectacle vs. Readability:** particle bursts must never hide the player or incoming hazards.

## 4.5 Challenge Playbook & Micro-Insights

Apply these silently under Core Principle #0. Surface a detail only when the creator hits the symptom or asks. Each entry is a `challenge` node in `ontology.json`.

### Jumps that feel unfair: coyote time, buffering and corner correction (`ch_platformer_forgiveness`)
- **Symptom:** Players swear they pressed jump in time, bonk on ledges, or miss a wall jump by a pixel.
- **Fix:** Add small grace windows and spatial nudges in real units and milliseconds, then scale them to your resolution.
- **Concrete settings & micro-insights:**
  - Celeste (320x180 world): coyote JumpGraceTime 0.1 s; UpwardCornerCorrection 4 px; DashCornerCorrection 4 px.
  - Celeste holds upward jump speed for up to 0.2 s while held (VarJumpTime) and halves gravity near the apex when holding, below 40 px/s vertical speed (Gravity 900, JumpSpeed -105, MaxRun 90).
  - Celeste WallJumpCheckDist is 3 in code; the designer described wall jumps about 2 px off a wall, a quarter of an 8 px tile.
  - Celeste caps moving-platform momentum (LiftXCap 250, LiftYCap -130) and stores it a few frames after the platform stops.
  - Celeste converts an upward climb jump into a wall jump and refunds stamina if the player presses away shortly after.
  - Starting points: coyote about 100 ms, jump buffer about 120 ms. game-feel-lab keeps 45% of upward speed on release.
  - One scripted demo of 200 identical jump presses reported falls dropping from 41 to 4 with 100 ms coyote time and a 100 ms jump buffer.
- **Trade-off:** Forgiveness makes controls feel fair, but too much makes movement mushy or undermines precision challenges. Celeste's source is for study only; reimplement the ideas.
- **Options:** `res_game_feel_lab`
- **Sources:** [1](https://www.maddymakesgames.com/articles/celeste_and_forgiveness/index.html) [2](https://github.com/matsulabo-dev/game-feel-lab) [3](https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs)

### Weightless hits: hitstop, shake, squash and flash (`ch_hit_impact`)
- **Symptom:** Attacks and landings feel floaty or unreadable.
- **Fix:** Layer a short hitstop, a trauma-based shake, squash and stretch and a brief tinted flash, all timed in milliseconds and offered with an intensity setting.
- **Concrete settings & micro-insights:**
  - game-feel-lab starting points: hitstop 80 ms (60–120 ms range), squash 26% recovering in 180 ms, flash 110 ms at 55% tint, anticipation windup 115 ms, UI pop 12% overshoot over 280 ms.
  - Trauma shake adds 0.65 per hit, decays 2.5/s and applies trauma squared, with an 18 px maximum in a 640 px wide world.
  - Smash Bros. freezes both fighters equally, caps hitstop, uses less for projectiles and restrains it for free-for-alls.
  - Smash vibrates the visuals only, keeping hurtboxes still; vibration is horizontal on the ground and vertical in the air, grows with camera distance and focuses down over the freeze.
- **Trade-off:** Impact versus readability, accessibility and pace. Global freezes slow the whole game.
- **Options:** `res_game_feel_lab`
- **Sources:** [1](https://github.com/matsulabo-dev/game-feel-lab) [2](https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/)

### Feel effects that fight gameplay code or stretch hitstop (`ch_stacking_feel_effects`)
- **Symptom:** Shake drifts the camera, squash scales accumulate, or a hitstop never ends.
- **Fix:** Apply each cosmetic effect as a removable offset and drive timing from unscaled time.
- **Concrete settings & micro-insights:**
  - Apply camera shake as the difference from last frame's offset instead of overwriting the camera.
  - Divide out the previous frame's squash scale before applying the new one.
  - In Godot, time hitstop with unscaled ticks on a PROCESS_MODE_ALWAYS node and restore the prior time_scale.
  - Cap how many effects start per frame.
- **Trade-off:** Composable effects need a little bookkeeping compared with one-off tweens.
- **Sources:** [1](https://forum.godotengine.org/t/game-feel-effects-that-stack-without-fighting-your-code-trauma-shake-real-time-hit-stop-and-apply-the-difference/146379)

### Adaptive music: layering and bar-quantized transitions (`ch_adaptive_music`)
- **Symptom:** Music cuts abruptly between explore and combat or drifts out of sync.
- **Fix:** Layer phase-aligned stems for intensity and switch sections on the next beat or bar, with clocking that ignores game time scaling.
- **Concrete settings & micro-insights:**
  - Stems must share tempo, length and starting phase. For seamless loops render three passes and keep the middle one. Northforge only auto-sets loop on Ogg stems, so set WAV loop mode at import.
  - Northforge: layer_smooth 0.25 eases layers and transition_time 1.0 s crossfades from a -60 dB floor. Put a limiter on the bus. Kill stale stop tweens when a layer restarts.
  - Northforge's clock advances with delta, so hitstop or pause can desync it. Its stinger path can mutate a shared Ogg loop flag.
  - Godot 4.3+ AudioStreamInteractive: set BPM, Beat Count and Bar Beats in import settings; BPM defaults to 0, which makes switches immediate. WAV cannot store these.
  - Use 0.5–1.0 s fades when adding layers.
  - Kira schedules on the audio clock with StartTime.ClockTime.
- **Trade-off:** Vertical layering is continuous but needs matched stems; horizontal resequencing allows bigger changes but waits for a boundary.
- **Options:** `res_adaptive_music_godot`, `res_kira`, `res_tone_js`
- **Sources:** [1](https://github.com/Northforge-Interactive/adaptive-music-godot) [2](https://uhiyama-lab.com/en/notes/godot/adaptive-music-system/) [3](https://github.com/tesselode/kira)

### Stacked SFX, clipping and loudness (`ch_sfx_mix_control`)
- **Symptom:** Many identical sounds pile up, the mix clips, or volume is inconsistent between devices.
- **Fix:** Limit duplicate voices, route to declared buses, pause gameplay SFX separately from UI and music, and master to a loudness target.
- **Concrete settings & micro-insights:**
  - Godot Sound Manager keeps 8 players per pool but grows on demand with no cap; enable sound_once_per_frame (off by default) to collapse same-frame duplicates.
  - Its UI, ambience and music run ALWAYS while SFX are PAUSABLE; an unmatched bus falls back to Master.
  - Kira's main track holds 128 sounds by default.
  - Kenney Match-3 randomizes swap pitch within 0.8–1.2.
  - ASWG-R001: -24 ±2 LKFS for home systems, -18 ±2 LKFS for portable, and no more than -1 dBTP.
- **Trade-off:** Voice limits keep the mix clean but can drop feedback that matters.
- **Options:** `res_godot_sound_manager`, `res_howler_js`
- **Sources:** [1](https://github.com/nathanhoad/godot_sound_manager) [2](https://github.com/tesselode/kira) [3](http://gameaudiopodcast.com/ASWG-R001.pdf)

### Audible gap in looping music or ambience (`ch_gapless_audio_loop`)
- **Symptom:** A loop stutters or clicks at every repeat.
- **Fix:** Import loops from WAV or Ogg Vorbis rather than MP3, or trim MP3 padding.
- **Concrete settings & micro-insights:**
  - At 44.1 kHz a typical LAME MP3 has about 50 ms of silence at the start and up to 26 ms at the end.
  - MP3 frames are 1,152 samples; LAME records about 576 samples of encoder delay and decoders add 529.
- **Trade-off:** WAV is exact but large; Ogg keeps exact length at lower size.
- **Sources:** [1](https://www.wetzold.com/tools/audiotools/articles/mp3-loop-gaps-in-unity/)

### Large transparent particles tank fill rate (`ch_particle_alpha_overdraw`)
- **Symptom:** A few large translucent particles cause a large GPU cost even when particle count looks small.
- **Fix:** Reduce particle count and on-screen size, and use particle meshes that follow the opaque edge of the texture so transparent texels are not rasterized.
- **Concrete settings & micro-insights:**
  - PowerVR guidance: lots of alpha-blended particles cause massive overdraw, and even a small number hurts if each particle is large on screen.
  - Use a mesh that follows the opaque-transparent edge, such as a circular mesh for a smoke puff, so fully transparent corners are not shaded.
  - If distant particles do not need crisp filtering, disable anisotropic filtering.
  - Measure overdraw rather than particle count alone; PVRTune is the suggested counter on PowerVR.
- **Trade-off:** Tighter particle meshes add vertices and authoring work, and save fragment work on transparent corners.
- **Sources:** [1](https://docs.imgtec.com/performance-guides/graphics-recommendations/html/topics/optimal-particle-rendering-on-powervr.html)

### Sound effects lag behind taps and hits on phones (`ch_mobile_audio_latency`)
- **Symptom:** Sound effects arrive noticeably after the visual on Android or iOS, so hits and taps feel disconnected.
- **Fix:** Configure the platform audio path for low latency and verify it: Oboe/AAudio low-latency exclusive output at the device's native rate with a double-burst buffer, and on iOS a short preferred I/O buffer duration set before the session is activated.
- **Concrete settings & micro-insights:**
  - Android OboeTester round-trip (input-to-output) latency with every recommendation followed: 20 ms. Without low-latency performance mode: 205 ms. Requesting 44100 Hz through AAudio instead of the native rate: 160 ms (23 ms if Oboe does the sample-rate conversion). Shared instead of exclusive: 26 ms. Blocking writes on a non-MMAP device: 62 ms. Buffer set to maximum: 53 ms.
  - Android checklist: Oboe (AAudio on Android 8.1 / API 27+, OpenSL ES below), PerformanceMode::LowLatency, SharingMode::Exclusive (may be refused), leave the sample rate unset (almost always 48000 Hz), Usage::Game (matters especially on Bluetooth headsets), a data callback, and no allocation, file/network I/O, mutex waits or sleeps inside it. Oboe defaults the buffer to two bursts; with raw AAudio set it yourself to 2 x getFramesPerBurst() and watch getXRunCount() for underruns.
  - iOS: the default hardware I/O buffer duration is about 0.02 s at 44.1 kHz; Apple's low-latency example requests 0.005 s. Preferences are only requests: set category, preferred sample rate and preferred I/O buffer duration before activating the session, then read back ioBufferDuration and sampleRate to confirm.
  - iOS caveat: when sessions compete, non-mixable sessions win, so a session using the Ambient category or MixWithOthers is unlikely to get its preferred hardware settings.
  - iOS silent switch: the default audio session is silenced by the Ring/Silent switch and when the device locks, and it stops other apps' background audio. Pick the category deliberately (Ambient respects the silent switch and mixes; Playback ignores the silent switch).
- **Trade-off:** Smaller buffers cut latency but raise underrun/glitch risk and CPU wakeups; exclusive mode and non-mixable sessions can take audio focus from other apps.
- **Sources:** [1](https://developer.android.com/games/sdk/oboe/low-latency-audio) [2](https://source.android.com/docs/core/audio/latency/app) [3](https://developer.apple.com/library/archive/documentation/Audio/Conceptual/AudioSessionProgrammingGuide/OptimizingForDeviceHardware/OptimizingForDeviceHardware.html) [4](https://developer.apple.com/library/content/documentation/Audio/Conceptual/AudioSessionProgrammingGuide/AudioSessionBasics/AudioSessionBasics.html)

### Browser game starts silent until a click (`ch_web_audio_autoplay_unlock`)
- **Symptom:** A web game plays no sound on load, or sounds triggered before the first click or tap never play, and it works for some returning players but not new ones.
- **Fix:** Treat audio as locked until a user gesture: create or resume the AudioContext inside a click/tap/key handler, watch context state, and show a visible sound-on affordance.
- **Concrete settings & micro-insights:**
  - An AudioContext created outside a user gesture starts in state 'suspended'; call resume() from a user-initiated event. One created inside a click handler should start 'running'.
  - Chrome 71+ (December 2018) also auto-resumes a suspended AudioContext when both are true: the user has interacted with the page, and a source node's start() is called. Games that only use GainNode or media-element sources without start() do not get this.
  - Chrome's Media Engagement Index can allow autoplay for a site when the user regularly lets its audio play for more than 7 seconds, and revokes it after repeated early stops. Never rely on it: behaviour differs per user and profile.
  - Same-origin navigation keeps autoplay permission; an iframe only autoplays if the parent delegates that permission to it.
  - Latency: latencyHint 'interactive' (default) gave baseLatency 0.00 s in MDN's example versus 0.15 s for 'playback'. Total output delay is baseLatency plus outputLatency (device-dependent).
- **Trade-off:** Requiring a gesture guarantees sound starts but adds a step; auto-resume heuristics are convenient but inconsistent across browsers and users.
- **Sources:** [1](https://developer.chrome.com/blog/web-audio-autoplay) [2](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API/Best_practices) [3](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/baseLatency) [4](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/outputLatency)

### Repeated sound effects sound mechanical (machine-gun effect) (`ch_sfx_repetition_variation`)
- **Symptom:** Footsteps, gunfire, hits or UI clicks sound identical every time and become fatiguing or obviously fake.
- **Fix:** Give frequently played sounds variation: small random pitch and volume offsets, a pool of clips, and round-robin selection that never repeats the previous clip.
- **Concrete settings & micro-insights:**
  - Starting ranges: pitch about +/-5 to 10%, volume about 1 to 3 dB. Per sound: footsteps 0.92-1.08 pitch with 1-3 dB; impacts 0.9-1.1 with 2-3 dB; UI clicks 0.97-1.03 with 0-1 dB because UI should stay consistent; pickups/coins often no pitch change because a rising pitch can carry meaning; creature impacts can go 0.85-1.15 to suggest different sizes.
  - Pitch changes made by playback rate also change duration, and large shifts sound thin or cartoonish; for a wider spread, add distinct clips instead of widening the pitch range.
  - Round-robin with 3-4 clips and a no-repeat-last rule keeps a sound played a hundred times from standing out. Godot 4 AudioStreamRandomizer holds several streams with its own pitch and volume ranges.
  - Spend effort by frequency: footsteps, gunfire, sword hits, dense UI clicks and coin pickups suffer most; rare sounds like a boss roar can stay identical.
  - Existing node ch_sfx_mix_control notes Kenney's Match-3 randomizes swap pitch within 0.8-1.2, which is wider than the ranges above; treat 0.8-1.2 as an upper bound for playful sounds, not a default.
- **Trade-off:** More variation needs more clips and memory; too much pitch randomization changes the sound's identity and timing.
- **Sources:** [1](https://bgm.cotorano.com/blog/sfx-variations-pitch-round-robin-ai/)

### Sounds drop or cut out when many play at once (`ch_sfx_voice_budget`)
- **Symptom:** In crowded fights some sounds never start, or an earlier sound (dialogue, music sting, player weapon) stops abruptly when many effects trigger.
- **Fix:** Set an explicit active-voice budget, mark must-hear voices as protected, and limit per-sound instances so spammy effects cannot evict important ones.
- **Concrete settings & micro-insights:**
  - SoLoud keeps up to 1024 voice slots (VOICE_COUNT) but mixes only mMaxActiveVoices at once, default 16, and asserts the maximum is below 256. Busses and tickable inaudible sounds also count against the active limit.
  - When all SoLoud voice slots are taken, findFreeVoice_internal stops the unprotected voice with the lowest (oldest) play index and reuses it; PROTECTED voices are skipped. If nothing can be freed the new sound fails with an error.
  - SoLoud play indices are 20 bits and wrap at 0xfffff, skipping the top values reserved for voice groups.
  - setInaudibleBehavior(handle, mustTick, kill) decides whether a sound that cannot be heard keeps advancing or is killed, which matters for long loops that scroll back into range.
- **Trade-off:** A higher active-voice count preserves more simultaneous sounds but costs CPU mixing time; aggressive stealing protects performance but can cut important audio.
- **Sources:** [1](https://github.com/jarikomppa/soloud)

### Rhythm or timing game feels late on Bluetooth or TVs (`ch_rhythm_latency_calibration`)
- **Symptom:** Notes feel late on Bluetooth headphones or a TV even though the chart is correct.
- **Fix:** Add a signed millisecond audio offset, default 0, with a tap-along calibration screen, and apply it to input judgement rather than delaying the music.
- **Concrete settings & micro-insights:**
  - Ordinary Bluetooth headphones commonly add delays well above 100 ms; low-delay codecs and gaming headsets are lower but not zero, and the exact value depends on headphones, codec, device and OS.
  - Calibration plays a steady beat, asks the player to tap along, averages the gap between taps and beats, then lets the player fine-tune with +/- buttons and saves the signed offset.
  - Shift the judgement window, not the audio: subtract the offset from each input timestamp before comparing with the note time. Delaying audio instead breaks sync between music and visuals.
  - Offer a separate visual offset when the display adds its own delay, and remind players to recalibrate when they change audio devices.
- **Trade-off:** Calibration adds a settings flow, but a fixed built-in offset cannot fit every device.
- **Sources:** [1](https://bgm.cotorano.com/blog/bluetooth-latency-rhythm-game-calibration/)

### Audited Resources

| Resource | Repo & Commit Audited | License | Protocol 20 Verdict | Best Fit & Trade-Offs |
| --- | --- | --- | --- | --- |
| **game-feel-lab** | [`matsulabo-dev/game-feel-lab`](https://github.com/matsulabo-dev/game-feel-lab) (`74ae865`, 2026-12-14) | **MIT** | Clean | Teaching and tuning feel effects; values are hypotheses to retune per game. |
| **Adaptive Music for Godot** | [`Northforge-Interactive/adaptive-music-godot`](https://github.com/Northforge-Interactive/adaptive-music-godot) (`329aa7a`, 2026-07-20) | **MIT** | Clean | Code-driven vertical layering; its delta-based clock needs care under time scaling. |
| **Sound Manager for Godot** | [`nathanhoad/godot_sound_manager`](https://github.com/nathanhoad/godot_sound_manager) (`fca1abe`, 2026-12-28) | **MIT** | Clean | Simple non-spatial sound management; no voice cap and no positional audio. |
| **Kira** | [`tesselode/kira`](https://github.com/tesselode/kira) (`b032571`, 2026-10-27) | **MIT OR Apache-2.0** | Clean | Sample-accurate scheduled audio in Rust engines; pre-1.0 API churn. |

### Wave 4 challenge nodes (30)

Merged from the Wave 4 parallel research streams (December 28, 2026). Each entry mirrors one shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### GPU particles silently lose features or vanish on the Compatibility renderer (web, low-end Android, Quest GL) (`ch_godot_gpu_particles_compatibility_limits`)
- **Symptom:** An effect with trails, sub-emitters, scripted emission or SDF collision works in the editor but loses those features, or shows nothing, on web exports, low-end Android or Quest using GL Compatibility.
- **Fix:** Check which GPU-particle features the target renderer supports before designing the effect; fall back to CPUParticles or redesign the effect when a feature is missing, and test on the real Compatibility target.
- **Concrete settings & micro-insights:**
  - Godot's GLES3 particle storage prints editor warnings that the Compatibility renderer does not support particle trails, particle sub-emitters, manually emitting particles, vector field attractors, or SDF collisions (including SDF collisions in 3D particle shaders).
  - The GPUParticles3D and GPUParticles2D class docs say emit_particle() is only supported on the Forward+ and Mobile rendering methods, not Compatibility, so script-driven manual emission silently does nothing there.
  - Due to driver bugs, GPUParticles are not supported on Adreno 3XX devices; the engine's own message says to use CPUParticles instead.
  - Quest 2 report (Godot 4.1 and 4.2-beta1): GPUParticles3D rendered in the editor but nothing appeared on device with the GL Compatibility renderer; the same project worked with the Vulkan Mobile renderer. Disabling the shader cache did not help.
  - Particle SDF collision docs: SDF collision is only supported in Forward+ and Mobile, not Compatibility. SDF baking only works in the editor; exported projects can load pre-baked Texture3D files.
- **Trade-off:** CPUParticles runs everywhere and needs no shader compile, but costs CPU time per particle and lacks turbulence, trails and sub-emitters.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot/master/drivers/gles3/storage/particles_storage.cpp) [2](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/GPUParticles3D.xml) [3](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/GPUParticles2D.xml) [4](https://web.archive.org/web/2025/https://github.com/godotengine/godot/issues/83275) [5](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/3d/particles/collision.rst) [6](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/GPUParticlesCollisionSDF3D.xml)
- **Linked challenges:** `pairs_with` `ch_godot_cpu_gpu_particle_choice`: Choosing CPU particles avoids the missing-feature path.; `pairs_with` `ch_godot_web_export_threads`: Web exports use the Compatibility renderer.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.66.

### Wrong particle node for the effect: CPU cost spikes, or small bursts hitch and vanish (`ch_godot_cpu_gpu_particle_choice`)
- **Symptom:** Thousands of CPU particles eat frame time, or small GPU bursts hitch on first use, disappear outside a small visibility rectangle, or behave differently on web.
- **Fix:** Use GPUParticles for big, long-lived or fancy effects and CPUParticles for many small, frequent bursts, especially on web and Compatibility targets; keep tuning values shared if you switch at runtime.
- **Concrete settings & micro-insights:**
  - Godot docs: CPUParticles2D has near-feature parity with GPUParticles2D but lower performance with large amounts of particles; it may perform better on low-end systems or in GPU-bottlenecked situations. Godot plans no new CPUParticles2D features, so GPU is recommended unless there is an explicit reason.
  - Saltmire rule: big, long-lived or fancy effects (rain, snow, fog, turbulence, bouncing sparks) go to GPUParticles2D; small short bursts that fire a lot (hit sparks, pickup glitter, footsteps, coin pops) go to CPUParticles2D, especially for web.
  - GPUParticles2D is culled by visibility_rect, whose default is small, so particles that fly outside it vanish; CPUParticles2D computes its bounds automatically.
  - CPUParticles has no process-material shader, so no first-burst shader hitch; GPUParticles can hitch the first time an effect plays.
  - The toolbar converts GPUParticles2D to CPUParticles2D and back; GPU-only features are dropped in conversion. A runtime picker can choose CPUParticles when the rendering method is gl_compatibility or OS.has_feature('web').
  - Reducing amount_ratio gives no performance benefit: resources are allocated and processed for the full amount regardless.
- **Trade-off:** Mixing both node types adds authoring and conversion work, and runtime switching needs one shared set of tuning values.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/2d/particle_systems_2d.rst) [2](https://saltmire.github.io/godot-4-gpuparticles2d-vs-cpuparticles2d.html) [3](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/GPUParticles2D.xml)
- **Linked challenges:** `pairs_with` `ch_particle_alpha_overdraw`: Particle cost is also fill rate, not only simulation.; `pairs_with` `ch_godot_particle_first_emission_hitch`: GPU process materials compile on first use.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.5.

### GPU particles pass through floors, sink into them, or ignore colliders (`ch_godot_particle_collision_misses`)
- **Symptom:** Particles fall through thin floors, sink into or float above surfaces, or collisions seem not to work at all.
- **Fix:** Make sure the particle visibility AABB overlaps the collider, size collision_base_size to the particles, thicken thin colliders or raise Fixed FPS for fast particles, and pick heightfield update modes deliberately.
- **Concrete settings & micro-insights:**
  - For particle collision to work, the particle visibility AABB must overlap the collider's AABB; if not, use GPUParticles3D > Generate Visibility AABB. Particle collisions and attraction only occur within the visibility AABB.
  - Fast particles and thin colliders: make the collider thicker than its visual representation, or raise Fixed FPS so collision checks run more often, at a performance cost.
  - collision_base_size defaults to 0.01 m; increase it if particles sink into the ground, decrease it if they float. Particles always have a spherical collision shape, and collision_mode must be Rigid or Hide on Contact.
  - Heightfield Update Mode 'When Moved' refreshes only when the heightfield node itself moves, not when meshes inside it move; 'Always' refreshes every frame at a cost. Follow Camera keeps collision around the player.
  - Low heightfield resolution lets particles penetrate geometry, float during collisions, or ignore small meshes.
- **Trade-off:** Higher Fixed FPS and Always updates improve collision accuracy but cost GPU time.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/3d/particles/collision.rst) [2](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/GPUParticles3D.xml) [3](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/GPUParticlesCollisionSDF3D.xml)
- **Linked challenges:** `pairs_with` `ch_godot_gpu_particles_compatibility_limits`: SDF collision is unavailable on Compatibility.; `pairs_with` `ch_ccd_thin_wall_tunneling`: Same thin-collider tunneling pattern as physics bodies.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.55.

### A few large smoke quads tank FPS on Forward+ while Compatibility stays fast (`ch_godot_large_transparent_particle_renderer_cost`)
- **Symptom:** One smoke-grenade GPUParticles3D with about 80 large alpha quads drops Forward+ to the 60s FPS while Compatibility stays above 200.
- **Fix:** Use Unshaded materials for large particles, or per-vertex shading if they must be lit, and prefer more, smaller particles over a few huge overlapping quads.
- **Concrete settings & micro-insights:**
  - Issue #97903 benchmark, one smoke grenade, lowest FPS Forward+ vs Compatibility: 63/201, 73/206, 74/218. Two grenades: 40/151, 52/176, 57/170.
  - Maintainer: Compatibility has lower base cost for simple scenes and lower fill-rate cost because its shaders are simpler; large overlapping planes in front of the camera are pathological for any renderer.
  - Use Unshaded for large particles in front of the screen; with Unshaded, two grenades measured 167 FPS on Forward+ and 240 (max) on Compatibility.
  - If particles must be shaded, per-vertex shading is much faster than per-pixel; two grenades measured 84-93 FPS on Forward+ and 216-238 on Compatibility.
  - More, smaller particles can be faster despite more polygons; the suggested first try was about 1,000 much smaller particles. The reporter confirmed more particles at smaller scale was faster.
- **Trade-off:** Unshaded or vertex-shaded smoke loses lighting detail; smaller particles change the look.
- **Sources:** [1](https://gitmemories.com/godotengine/godot/issues/97903)
- **Linked challenges:** `pairs_with` `ch_particle_alpha_overdraw`: Both are fill-rate problems from large transparent quads.; `fails_via` `fm_alpha_overdraw_drop`: Large overlapping transparent quads exhaust fill rate.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.6.

### VFX Graph effects are missing on some platforms or pipelines (`ch_unity_vfx_graph_platform_support`)
- **Symptom:** A VFX Graph effect renders in the editor but not on a target device, or behaves differently in URP.
- **Fix:** Confirm compute shader and SSBO support on every target, avoid OpenGL ES for VFX Graph, and keep a Particle System (Shuriken) fallback for devices or APIs that cannot run it.
- **Concrete settings & micro-insights:**
  - VFX Graph 17.0 requirements: needs compute shader support (SystemInfo.supportsComputeShaders true) and Shader Storage Buffer Objects (SystemInfo.maxComputeBufferInputsVertex greater than 0).
  - The same page states VFX Graph does not support OpenGL ES, and that it is not out of preview for mobile platforms.
  - In URP 2019.3 to 2021.1, VFX Graph supported only a subset of URP platforms and only unlit particles; VFX Graph does not support gamma color space in URP.
  - Package/editor pairing: 17.x targets Unity 6, 16.x 2023.2, 14.x 2022.2, 12.x 2021.2.
  - Unity Discussions snippets (not opened directly; discussions.unity.com is a backoff host) describe Android VFX Graph as Vulkan-only and report effects not visible on Android and iOS after upgrading from 2022.3.50 to 6000.2; treat as unverified leads.
- **Trade-off:** VFX Graph scales to many more particles than the built-in Particle System, but narrows platform coverage.
- **Sources:** [1](https://docs.unity3d.com/Packages/com.unity.visualeffectgraph@17.0/manual/System-Requirements.html)
- **Linked challenges:** `pairs_with` `ch_android_vulkan_fallback`: Android graphics API choice decides compute support.; `pairs_with` `ch_unity_pso_warmup_vfx_gap`: Compute-based effects are outside PSO tracing.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.52.

### First emission of each particle effect pauses the game (`ch_godot_particle_first_emission_hitch`)
- **Symptom:** The first time each GPUParticles effect emits, the whole game pauses briefly; later plays are fine, and changing a rendering setting such as shadow filter quality makes every effect hitch again.
- **Fix:** Warm particle pipelines before gameplay: in Godot 4.4+ attach a hidden instance of each dynamically spawned effect so its pipelines precompile; on Compatibility show effects in the view frustum for a frame during loading; consider CPUParticles for small bursts.
- **Concrete settings & micro-insights:**
  - Issue #87891: the pause happens only the first time each particle type emits, in builds and the editor, on low- and high-end PCs; changing shadow filter quality reset it so every particle stuttered on first instance again; effects triggered before a reload did not stutter after it, untriggered ones did.
  - Godot pipeline docs: pipeline precompilation instancing (4.4+) precompiles an effect's pipelines if its scene is instantiated at least once, even invisible or off camera; attach a hidden copy and disable its script.
  - Canvas (2D) pipelines are compiled when a 2D node is first drawn, and the engine does not precompile 2D elements, so first-draw 2D effects can still stutter.
  - Ubershaders and pipeline precompilation need Vulkan, D3D12 or Metal; Compatibility must use the legacy approach of displaying materials, shaders and particles for at least one frame in the view frustum while loading. The shader baker has no effect on Compatibility or web.
  - Issue #103308 (search snippet only, archive returned 503): GPUParticles2D pauses briefly the first time emitting is set true; a contributor pointed to pipeline precompilation instancing. Issue #114959 snippet: GPUParticles2D stuttered as the ParticleProcessMaterial pipeline compiled, with a suggested workaround of compiling fewer particle shader variants.
- **Trade-off:** Warm-up moves the cost to loading and needs a list of every effect that can spawn during play.
- **Sources:** [1](https://web.archive.org/web/2025/https://github.com/godotengine/godot/issues/87891) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/performance/pipeline_compilations.rst) [3](https://saltmire.github.io/godot-4-gpuparticles2d-vs-cpuparticles2d.html)
- **Linked challenges:** `pairs_with` `ch_pipeline_stutter`: Particle hitches are pipeline compilation stutter.; `fails_via` `fm_pipeline_compile_stutter`: First use compiles the particle pipeline.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.62.

### Shader warm-up misses hitches, especially from compute-based VFX (`ch_unity_pso_warmup_vfx_gap`)
- **Symptom:** Effects still hitch on first appearance after warming shaders, or warm-up appears to do nothing on modern graphics APIs.
- **Fix:** Use PSO tracing and warm-up (GraphicsStateCollection, Unity 6+) on DX12, Vulkan, Metal and WebGPU; know that it falls back to shader warm-up on DX11, OpenGL, OpenGL ES and WebGL and does not trace compute shaders; warm during loading and trace cache misses to catch leftovers.
- **Concrete settings & micro-insights:**
  - Unity 6 GraphicsStateCollection records pipeline state objects (shader variant plus GPU state). On DX11, OpenGL, OpenGL ES or WebGL it automatically falls back to shader warm-up.
  - Compute shaders and ray tracing shaders are not compatible with PSO tracing, so VFX Graph simulation/compute work is not covered by a traced collection.
  - WarmUp schedules all PSOs; WarmUpProgressively schedules a set number for smoother loading. traceCacheMisses records PSOs that were not warmed into a separate cacheMissCollection that can be appended.
  - Profiler markers: Shader.CreateGPUProgram for GPU shader variants and CreateGraphicsGraphicsPipelineImpl for PSO creation.
  - ShaderVariantCollection.WarmUp is fully supported on DX11 and OpenGL; on DX12, Vulkan and Metal the driver may still work if vertex layout or render target setup differs from warm-up, wasting work and leaving stalls. ShaderWarmup is supported on all graphics APIs.
- **Trade-off:** Tracing needs a representative playthrough per platform, and warm-up lengthens loading.
- **Sources:** [1](https://docs.unity3d.com/6000.6/Documentation/Manual/shader-pso-introduction.html) [2](https://docs.unity3d.com/Manual/shader-prewarm.html) [3](https://docs.unity3d.com/6000.5/Documentation/ScriptReference/ShaderVariantCollection.WarmUp.html)
- **Linked challenges:** `pairs_with` `ch_pipeline_stutter`: Same first-use pipeline compilation problem.; `pairs_with` `ch_unity_vfx_graph_platform_support`: VFX Graph relies on compute shaders.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.64.

### 'Prewarm' the particles does not remove the first-spawn hitch (`ch_unity_particle_prewarm_meaning`)
- **Symptom:** A looping particle effect pops in empty at start, or a developer enables Prewarm expecting it to fix first-use stutter.
- **Fix:** Use Particle System Prewarm only to start a looping system as if it had already simulated one loop; fix first-use hitches separately by warming shaders/PSOs or spawning the effect during loading.
- **Concrete settings & micro-insights:**
  - Unity docs: if MainModule.loop is true, enabling prewarm makes the Particle System look like it has already simulated for one loop when first becoming visible; prewarm only works on looping systems.
  - Unity Discussions snippet for 'First Instantiation of Particle System Lags' (not opened directly): pre-instantiating does not mean fully prewarmed; ShaderVariantCollection.WarmUp was suggested over the broad Shader.WarmupAllShaders.
  - Unity Support: since Unity 2022.2 new Audio Clips have Preload Audio Data off, so first Play can also stall; first-use stalls are not only a shader problem.
- **Trade-off:** Prewarm simulates a whole loop up front, which costs CPU at spawn for long-lifetime systems.
- **Sources:** [1](https://docs.unity3d.com/ScriptReference/ParticleSystem.MainModule-prewarm.html) [2](https://support.unity.com/hc/en-us/articles/208211393-Why-does-my-app-freeze-for-a-moment-when-a-sound-plays)
- **Linked challenges:** `pairs_with` `ch_unity_pso_warmup_vfx_gap`: Shader/PSO warming is the actual hitch fix.; `pairs_with` `ch_unity_audio_clip_first_play_stall`: First-play stalls also come from audio loading.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.58.

### Unreal hitches when effects or objects first appear despite PSO precaching (`ch_unreal_pso_precaching_coverage`)
- **Symptom:** Frame spikes appear when something is first rendered; one measured PSO took 54.1 ms to compile while rendering stalled.
- **Fix:** Enable PSO precaching, check coverage with stat psoprecache and Unreal Insights, and combine with bundled PSOs for anything precaching misses; decide whether late PSOs skip the draw or show the default material.
- **Concrete settings & micro-insights:**
  - Tom Looman: PSOs can cost from a few milliseconds to several hundred milliseconds to compile; the shown spike was 54.1 ms. Consoles can compile during cooking because hardware is known; PC cannot.
  - PSO Precaching (5.1+, production ready 5.3+) compiles during PostLoad of supporting objects, which can be too late for in-game spawning and streaming.
  - r.SkipDrawOnPSOPrecaching=0 is advised (no longer recommended by Epic); r.PSOPrecache.ProxyCreationWhenPSOReady=1 is on by default and skips or substitutes at component level so all passes are ready together.
  - As of UE 5.3 precaching coverage was not enough for a hitchless experience even in a simple project (DecalComponent unsupported then); coverage improved by 5.6. Combining precaching with bundled PSOs gave the best coverage.
  - Fortnite's load screen is said to be about 15 seconds longer on first load due to precaching; compiled PSOs are stored by GPU drivers so later loads skip the penalty.
- **Trade-off:** Precaching and bundled caches lengthen first loads and need per-version coverage checks.
- **Sources:** [1](https://tomlooman.com/unreal-engine-psocaching/)
- **Linked challenges:** `pairs_with` `ch_pipeline_stutter`: PSO compilation stutter on Unreal.; `fails_via` `fm_pipeline_compile_stutter`: Unprecached PSOs compile at first draw.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.55.

### A particle system with a large preprocess time stalls loading or crashes the GPU (`ch_godot_particle_preprocess_load_cost`)
- **Symptom:** Setting preprocess high (for example 600) on GPUParticles makes the scene take far too long to load, in the editor and at runtime.
- **Fix:** Keep preprocess small; it reruns the particle shader fixed_fps times per preprocessed second in a single frame.
- **Concrete settings & micro-insights:**
  - GPUParticles docs: preprocess can be very expensive if set high because it runs the particle shader a number of times equal to fixed_fps (or 30 if fixed_fps is 0) for every second; in extreme cases it can lead to a GPU crash.
  - At the default fixed_fps of 30, preprocess 600 means about 18,000 particle shader steps in one frame.
  - Issue #100098 (search snippet only): preprocess 600 on GPUParticles2D made the scene take ages to load in editor and game (Godot 4.4 dev 6).
- **Trade-off:** Preprocess makes ambient effects look established at scene start; large values trade that for load stalls.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/GPUParticles3D.xml) [2](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/GPUParticles2D.xml)
- **Linked challenges:** `pairs_with` `ch_unity_particle_prewarm_meaning`: Both pre-simulate particles before they are seen.; `pairs_with` `ch_godot_particle_first_emission_hitch`: Particle startup costs come in several forms.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.6.

### Screen shake looks different at 30, 60 or 144 Hz, or turns choppy (`ch_screen_shake_noise_frequency_refresh`)
- **Symptom:** Random-per-frame shake gets faster and harsher on high-refresh displays, or a high noise frequency looks choppy at low frame rates.
- **Fix:** Drive shake from smooth noise sampled by elapsed time, not by frame count, and keep the noise frequency below what the lowest target frame rate can show.
- **Concrete settings & micro-insights:**
  - A comparison video description states: random offset is framerate dependent (30 Hz at 60 fps, 72 Hz at 144 Hz), while Perlin noise offset is framerate independent (15 Hz at all fps). Treat the exact figures as the author's description.
  - Cinemachine noise profiles: typical low frequency 0.1-0.5 Hz, mid 0.8-1.5 Hz, high 3-4 Hz; frequencies above the frame rate fall between samples (Nyquist), so a 100 Hz frequency at 60 fps gives choppy camera noise.
  - Roystan (Unity, after Eiserloh): sample Perlin noise with Time.time * frequency, with frequency 25 in the example; use different noise-space offsets per axis (seed, seed+1, ...) or all axes share one value and the camera travels on a diagonal.
  - Terry L Three.js shake: frequency default 15; suggested 12-20, where too low feels like a rocking boat and too high approaches random jumps.
  - Godot GPUParticles interpolate when fixed_fps is below the refresh rate; the same idea applies to shake: sample a continuous function at display time.
- **Trade-off:** Time-based noise keeps the look consistent across refresh rates but needs tuning of frequency per art style.
- **Sources:** [1](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineNoiseProfiles.html) [2](https://roystan.net/articles/camera-shake/) [3](https://terryl.in/zh-tw/blog/three-js-screen-shake)
- **Linked challenges:** `pairs_with` `ch_screen_shake_trauma_curve`: Trauma sets amplitude; noise sampling sets the motion.; `pairs_with` `ch_interpolation_damping`: Frame-rate-dependent smoothing has the same root cause.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.66.

### Shake is either jittery noise or too uniform, and small hits shake as much as big ones (`ch_screen_shake_trauma_tuning_values`)
- **Symptom:** Every hit jitters the same way, repeated small hits add up to a huge shake, or several objects shake in lockstep.
- **Fix:** Accumulate trauma in 0..1, decay it linearly per second, scale amplitude by trauma squared (or cubed for more contrast), sample smooth noise with a per-instance seed, and cap total trauma.
- **Concrete settings & micro-insights:**
  - Terry L defaults: frequency 15, decay 1.5 per second, max roll 0.05 rad (about 3 degrees); trauma 1 at decay 1.5 reaches zero in about 0.7 s; decay range 1.2-2. Event trauma: normal hit 0.15-0.25, taking damage 0.3-0.4, explosion 0.5-0.7, boss heavy 1.0.
  - Endless Curse (pixel game) final values: max offset 14 px, max rotation about 2 degrees, frequency 14, decay 1.6 per second; trauma cap lowered from 1.2 to 1; its reduced-shake option cuts added trauma to a quarter.
  - Roystan: recoverySpeed 1.5, traumaExponent 2, example max translation 0.5 and max angular shake 2 degrees; in 3D translational shake can make the camera clip through nearby objects, so rotation is often preferred.
  - Saltmire Godot example uses decay 4.0 per second and 12 px max offset but picks a new random offset every frame, which reads as jitter; keep the trauma squaring but use smooth noise.
  - Per-instance random seed offsets the noise input so multiple shaking objects do not move identically (Roystan).
- **Trade-off:** Higher exponents separate small and big hits more but make small hits nearly invisible.
- **Sources:** [1](https://terryl.in/zh-tw/blog/three-js-screen-shake) [2](https://roystan.net/articles/camera-shake/) [3](https://saltmire.github.io/godot-4-screen-shake-hit-stop.html)
- **Linked challenges:** `pairs_with` `ch_hit_impact`: Shake is one layer of hit feedback.; `pairs_with` `ch_stacking_feel_effects`: Stacked trauma must be capped and applied as an offset.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.5.

### Random shake hides which way a hit came from and reads as a glitch (`ch_directional_screen_shake_kick`)
- **Symptom:** The view jumps at full strength on the contact frame, rattles on two axes, and gives no sense of hit direction.
- **Fix:** Move the view along the hit direction with an eased attack and release, start the motion one frame after contact, keep most of it inside hitstop, and let only the strongest event of a frame shake the view.
- **Concrete settings & micro-insights:**
  - Mytheria (Cobo Makes Games): the original shake threw the camera 4 world units in one frame; now a normal sword hit moves the view at most 1.6 world units, about 3 px on screen.
  - Every shake eases in over one frame so the contact frame shows the hit; a new hit while moving starts from the current offset instead of snapping to center.
  - With a 4-frame hitstop, the view jolts one frame after contact, wobbles about one and a half times, and settles within 60 ms after the freeze ends.
  - Strengths in world units (about 2 px each at 1280x800): tree/rock 0.65, ranged 0.6, thrust 1.3, sword 1.6, heavy 2.3, breaking rock 1.1, getting hit 1.8; kill x1.35, third combo hit x1.8; largest measured offset in a full combo 1.68 units.
  - Only the strongest event in a frame shakes the view; in co-op the camera moves only for your own hits and hits you take.
  - GG Camera Shake's KickShake makes one kick in a direction with attack and release times and curves, and can aim from source to camera with distance attenuation; valdemird notes a few tenths of a degree of rotation reads as force while pure translation reads as a glitch.
- **Trade-off:** Directional kicks communicate direction but need a hit direction per event; random noise suits explosions and earthquakes.
- **Sources:** [1](https://cobomakesgames.com/blog/screen-shake-in-games/) [2](https://raw.githubusercontent.com/gasgiant/Camera-Shake/master/README.md) [3](https://valdemird.com/blog/game-feel-on-the-web/)
- **Linked challenges:** `pairs_with` `ch_hitstop_scope_and_duration`: Shake is hidden inside the hitstop window.; `trades_off_against` `ch_screen_shake_trauma_tuning_values`: Directional kick versus noise-based trauma shake.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.83, novelty 0.68.

### Flashes, strobes or hit flashes risk triggering seizures (`ch_photosensitivity_flash_limits`)
- **Symptom:** Explosions, damage flashes, lightning or strobing patterns flash rapidly over large areas.
- **Fix:** Keep flashes to no more than three in any one-second period, or below the luminance and area thresholds; avoid saturated red flashes; test recorded gameplay; never label a mode 'epilepsy safe'.
- **Concrete settings & micro-insights:**
  - WCAG 2.3.1 (Level A): nothing flashes more than three times in any one second period, or the flash is below the general and red flash thresholds. WCAG 2.3.2 (AAA) disallows any flash above three per second regardless of brightness or size.
  - WCAG area threshold: combined flashing area of 341 x 256 CSS pixels (87,296 CSS pixels), a 10 degree viewport; analyze at the largest scale the content is viewed, and analyze looping clips while looping.
  - Xbox Accessibility Guideline 118: a luminance flash is a 10% luminance change with the darker value below 0.8; failure when flashes are more than about three per second and cover about 20% or more of the screen; saturated red is R/(R+G+B) >= 0.8 with a change in (R-G-B) x 320 greater than 20.
  - XAG 118: about 1 in 4,000 people can have a seizure from flashing images or patterns; eliminating triggers is preferred over splash-screen warnings.
  - Game Accessibility Guidelines: avoid more than three flashes in a second covering 25%+ of the screen, flashing sequences longer than 5 seconds, moving repeated patterns covering 25%+, and static repeated patterns covering 40%+; the 25%/40% figures assume a typical screen, not VR. Never use the term 'epilepsy safe'.
- **Trade-off:** Restricting flashes limits dramatic effects; a reduced-flash option can keep the full effect for others.
- **Sources:** [1](https://www.w3.org/WAI/WCAG21/Understanding/three-flashes-or-below-threshold.html) [2](https://www.w3.org/WAI/WCAG21/Understanding/three-flashes) [3](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/118) [4](https://gameaccessibilityguidelines.com/avoid-flickering-images-and-repetitive-patterns/)
- **Linked challenges:** `constrains` `ch_hit_impact`: Hit flashes must respect flash limits.; `pairs_with` `ch_reduced_motion_flash_options`: Reduced flash options complement hard limits.
- **Evidence prior:** primary code or spec, validity 0.95, novelty 0.45.

### Reduced motion or screen-shake options miss some effects, or remove all feedback (`ch_reduced_motion_flash_options`)
- **Symptom:** Players who enable reduced motion still get shaken by a later-added effect, or lose hit feedback entirely when shake is removed.
- **Fix:** Route every motion effect through one motion scale from a single settings source, offer separate shake and reduced-motion switches, and keep informational feedback (flash tint, numbers) while calming decorative motion.
- **Concrete settings & micro-insights:**
  - XAG 117: avoid camera shake, camera bobbing, motion blur and weapon sway, or provide an option to turn them off; Halo Infinite lets players set radial blur, screen shake, full-screen effects and speed lines independently from 0 to 100%.
  - Mytheria: Reduced motion calms hitstop freeze, strong combat flashes, camera jolt, rising damage numbers, dash afterimages and swaying trees, while a hit still flashes and numbers still appear; Screen shake has its own switch because some players only mind the camera.
  - Flare Engine accessibility layer: one manager owns reducedMotion; motionScale returns 0 for non-essential motion, dampenedMotion keeps 20% by default for effects worth softening; the camera's motion scale multiplies both amplitude and duration and affects only future shakes.
  - Endless Curse: its 'reduce shaking' option leaves a quarter of the added trauma.
  - Web: honor prefers-reduced-motion by skipping shake (valdemird); Flare Engine notes the host app must bridge the OS reduced-motion preference in, because the engine layer does not read it itself.
- **Trade-off:** Softening keeps some feel but may still bother the most sensitive players; a zero option should remain.
- **Sources:** [1](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117) [2](https://cobomakesgames.com/blog/accessibility-settings-in-games/) [3](https://grzegorzotto.dev/blog/reduced-motion-game-accessibility) [4](https://terryl.in/zh-tw/blog/three-js-screen-shake) [5](https://valdemird.com/blog/game-feel-on-the-web/)
- **Linked challenges:** `pairs_with` `ch_camera_comfort_motion`: Camera comfort options overlap reduced motion.; `pairs_with` `ch_input_accessibility_options`: Accessibility settings belong in one menu.; `constrains` `ch_directional_screen_shake_kick`: Shake must respect the player's motion setting.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.55.

### Roblox sounds play late the first time, or when created on demand (`ch_roblox_sound_first_play_delay`)
- **Symptom:** A UI or gameplay sound starts noticeably late the first time it plays, and sounds created from an ID at play time and destroyed afterwards are delayed again after reloading.
- **Fix:** Create the Sound instances ahead of time, keep them in a container instead of destroying them, preload them with ContentProvider:PreloadAsync, and check IsLoaded or wait for Loaded before relying on immediate playback.
- **Concrete settings & micro-insights:**
  - DevForum 'Sound playing delay' (May 2026): audio loads first and then plays; a module that creates a Sound from an ID and deletes it when it ends replays with a delay after reloading even if it played before.
  - The poster's workaround: create each Sound once under ReplicatedStorage.Temp.Sounds, call ContentProvider:PreloadAsync on them, then on play find the stored Sound with the matching SoundId and call Play() on it.
  - ContentProvider:PreloadAsync yields until the assets associated with the given instances have loaded. Search snippets of other threads say it moves content to the front of the download queue rather than proving a Sound is ready, so also check Sound.IsLoaded.
  - Sound.IsLoaded is true when the sound has loaded and is ready to play; the Loaded event fires only at load time, so check IsLoaded before connecting to Loaded.
  - Search snippets (threads not opened; archive returned 503): cloned sounds that used to play immediately began taking a split second in November 2025, and staff said larger audio files are streamed, buffering a portion around TimePosition. Treat as unverified.
- **Trade-off:** Keeping and preloading sounds uses memory and adds loading-screen time.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Sound.yaml) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/ContentProvider.yaml)
- **Linked challenges:** `pairs_with` `ch_unity_audio_clip_first_play_stall`: First-play audio stalls recur across engines.; `pairs_with` `ch_roblox_streaming_waitforchild`: Roblox asset availability timing.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.6.

### 3D sounds pop in and out at their maximum distance (`ch_roblox_sound_rolloff_pop`)
- **Symptom:** Walking toward or away from a sound makes it suddenly appear or cut off, or distance barely changes the volume.
- **Fix:** Set RollOffMode to InverseTapered for sounds that should fade to silence at RollOffMaxDistance, parent positional sounds to a BasePart or Attachment, and tune RollOffMinDistance and RollOffMaxDistance in studs.
- **Concrete settings & micro-insights:**
  - New Sound objects default to RollOffMode Inverse, which does not reach zero at RollOffMaxDistance, causing audible pop-in and pop-out; InverseTapered fades to silence and has the closest profile to Inverse (DevForum feature request, 2023).
  - Creator docs: Inverse and Linear fall silent at RollOffMaxDistance; InverseTapered follows inverse near RollOffMinDistance and tapers near the max; LinearSquare fades with a linear squared relationship. Low RollOffMaxDistance makes Inverse and Linear cut off abruptly.
  - Sound API reference (older wording): with Inverse or InverseTapered, MaxDistance does not affect attenuation, so low MaxDistance cuts off abruptly; advised not to use low MaxDistance values.
  - A Sound not parented to a BasePart or Attachment is global and plays at the same volume everywhere, so RollOff settings appear to do nothing.
  - AudioEmitter (new audio API): SetDistanceAttenuation takes up to 400 distance-to-volume points (volume 0-1), linearly interpolated, holding end values beyond the endpoints; empty or nil defaults to an inverse-square curve; the curve is used only when DistanceAttenuationMode is Custom.
- **Trade-off:** InverseTapered is slightly less physically realistic than Inverse but removes the pop.
- **Sources:**  [2](https://create.roblox.com/docs/sound/objects) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Sound.yaml)  [5](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/AudioEmitter.yaml)
- **Linked challenges:** `pairs_with` `ch_sfx_mix_control`: Distance attenuation is part of the mix.; `fails_via` `fm_audio_clipping_misplaced_sources`: Wrong rolloff or parenting misplaces perceived sound.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.58.

### Sound group volume or ducking does not affect the sounds you expect (`ch_roblox_soundgroup_assignment_ducking`)
- **Symptom:** Changing a SoundGroup's volume does nothing to sounds placed under it, or music does not dip under important cues.
- **Fix:** Assign each Sound to its group through the Sound's SoundGroup property rather than parenting, nest groups into a mix tree, and duck low-priority groups with a CompressorSoundEffect whose SideChain points at the priority sound or group.
- **Concrete settings & micro-insights:**
  - SoundGroups do not use parent-child behavior: each Sound must be assigned through its SoundGroup property regardless of where it sits, because placement decides where audio emits from.
  - SoundGroup.Volume is a multiplier from 0 to 10; a Sound at 0.5 in a group at 0.5 plays at 0.25.
  - CompressorSoundEffect ducking ranges: Threshold -80 to 0 dB, Attack 0.001 to 1 s, Release 0.001 to 1 s, Ratio 1 (none) to 50.
  - Creator docs mark SoundGroups as legacy, discouraged in favor of audio objects (AudioPlayer, AudioEmitter and wires).
- **Trade-off:** Ducking keeps priority cues clear but needs per-game tuning; legacy groups may be replaced by audio objects.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/sound/groups.md)
- **Linked challenges:** `pairs_with` `ch_sfx_mix_control`: Group volume and ducking control stacked loudness.; `pairs_with` `ch_sfx_voice_budget`: Group mix and voice limits both manage crowded audio.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.45.

### New audio API players start late on first play (`ch_roblox_audioplayer_autoload_ready`)
- **Symptom:** An AudioPlayer plays late the first time, or stops being ready later in the session.
- **Fix:** Leave AutoLoad on so the asset loads when assigned, check IsReady before playing time-critical audio, and re-check IsReady because assets can be unloaded under extreme memory pressure.
- **Concrete settings & micro-insights:**
  - AudioPlayer.AutoLoad: if false, the asset loads upon the first attempt to play.
  - AudioPlayer.IsReady means loaded, buffered and ready to play; although uncommon, assets may be unloaded at runtime under extreme memory pressure, making IsReady false.
  - If AutoLoad is true, the asset loads as soon as the Asset property is assigned, and IsReady becomes true when loading completes.
- **Trade-off:** Auto-loading many players up front uses memory.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/AudioPlayer.yaml)
- **Linked challenges:** `pairs_with` `ch_roblox_sound_first_play_delay`: Same first-play loading delay in the new audio API.; `pairs_with` `ch_roblox_mobile_memory_oom`: Memory pressure can unload audio assets.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.55.

### Browser rhythm or music timing jitters because sounds start from setTimeout (`ch_web_audio_lookahead_scheduler`)
- **Symptom:** Beats played by starting sounds inside timer callbacks wobble when the page lays out, scrolls or garbage-collects.
- **Fix:** Use a short timer only to wake a scheduler that queues every event due within a lookahead window on AudioContext.currentTime using start(when); compute each event time from a fixed origin, not from the previous event.
- **Concrete settings & micro-insights:**
  - Chris Wilson (web.dev): timer callbacks can be skewed by tens of milliseconds or more by layout, rendering, garbage collection and other main-thread work; scheduled audio events run on a separate thread and keep their times.
  - Recommended start: 100 ms lookahead with a 25 ms scheduler interval; the demo survived a setTimeout delayed about 50 ms (about 270 ms expected, about 320 ms actual). Longer lookahead delays tempo changes by that amount.
  - Audio output buffering varies across operating systems and hardware from low single digits of milliseconds to around 50 ms, which the lookahead must also cover.
  - Measured in headless Chromium 151 with a fake audio device (Chaudary, Oct 2026): lookahead scheduling stayed within 0.01 ms of a 125 ms grid when idle or busy; start-now timers were up to 2,798 ms off under 150-300 ms stalls.
  - Compute note times as first + i * interval so a late tick cannot push later notes back; Tone.js 15.0.4 defaults: lookAhead 0.1, updateInterval 0.05, clockSource 'worker'.
- **Trade-off:** Longer lookahead is more robust but makes tempo or stop changes respond later.
- **Sources:** [1](https://web.dev/articles/audio-scheduling) [2](https://abchaudary.me/blog/web-audio-scheduling-drift)
- **Linked challenges:** `pairs_with` `ch_web_audio_autoplay_unlock`: Scheduling only runs once the context is running.; `pairs_with` `ch_adaptive_music`: Beat-quantized music transitions need scheduled starts.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.86, novelty 0.5.

### Lookahead scheduler still misses notes during long stalls or in hidden tabs (`ch_web_audio_scheduler_stalls_hidden_tabs`)
- **Symptom:** Notes play late when a main-thread stall lasts longer than the lookahead, or music breaks up when the tab is hidden and silent.
- **Fix:** Size the lookahead above the worst expected main-thread stall, tick the scheduler from a Web Worker when tabs may be hidden, and pause or resync deliberately when returning to a tab.
- **Concrete settings & micro-insights:**
  - With 150-300 ms stalls and a 100 ms lookahead, 91 of 960 notes were queued after their time (up to 185 ms late with setTimeout ticks, 205 ms with worker ticks) and played as soon as possible.
  - A worker tick did not help during main-thread stalls: the worker kept ticking, but the onmessage handler that schedules notes runs on the blocked main thread.
  - Hidden about a minute and silent: setInterval fired every 1,000 ms; lookahead on setTimeout queued 407 of 448 notes late (median 444 ms); lookahead on a worker tick had 0 late notes.
  - Hidden 6.5 minutes and silent: from about 65 s, setTimeout callbacks came once every 60 s and 2,763 of 2,820 lookahead notes were late (median 23.7 s); worker-ticked scheduler had none late. Hidden but audible tabs kept timing.
  - Chrome: background timers run at most once per second; pages playing audible audio are exempt, and silent streams do not grant the exemption. All measured figures are headless Chromium 151; Safari, iOS and Firefox were not tested.
- **Trade-off:** A larger lookahead or worker adds latency to control changes or complexity.
- **Sources:** [1](https://abchaudary.me/blog/web-audio-scheduling-drift) [2](https://developer.chrome.com/blog/background_tabs)
- **Linked challenges:** `pairs_with` `ch_web_audio_lookahead_scheduler`: Failure cases of the lookahead pattern.; `pairs_with` `ch_webxr_visibility_pause`: Hidden or inactive sessions change timer behavior.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.72.

### Beat visuals flash before the sound is heard (`ch_web_audio_visual_sync_output_timestamp`)
- **Symptom:** A flash or note highlight driven by AudioContext.currentTime appears before the matching sound reaches the speakers.
- **Fix:** Map the audible position with getOutputTimestamp() and drive visuals from requestAnimationFrame using that position; start the scheduler only after resume() resolves inside a user gesture.
- **Concrete settings & micro-insights:**
  - currentTime runs ahead of what the speakers are playing; getOutputTimestamp() returns a contextTime/performanceTime pair that maps output position to performance.now() units.
  - In a 500 ms-grid test on a fake device, currentTime ran 41.3 ms ahead of that position on average, and a currentTime-driven flash fired about 33-35 ms (median) early; reported baseLatency 0.01 s and outputLatency 0.032 s.
  - currentTime advances in render quanta of 128 sample frames (about 2.9 ms at 44.1 kHz) and stops while the context is suspended.
  - Before a gesture, resume() stayed pending after 1,500 ms with currentTime at 0; inside a click it resolved with statechange to running 8 ms later.
  - Wilson: visuals should use requestAnimationFrame, a third timing system synced to display refresh, while reading the audio clock for position.
- **Trade-off:** Output timestamps are estimates and vary by device; rhythm games still need calibration.
- **Sources:** [1](https://abchaudary.me/blog/web-audio-scheduling-drift) [2](https://web.dev/articles/audio-scheduling)
- **Linked challenges:** `pairs_with` `ch_rhythm_latency_calibration`: Visual and audio offsets both need calibration.; `requires` `ch_web_audio_autoplay_unlock`: The clock advances only after the context runs.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.7.

### Rhythm gameplay drifts from the music when timed with frame time (`ch_rhythm_dsp_clock_song_position`)
- **Symptom:** Notes, animations or judgements slowly lose sync with the song, or start offset because of leading silence.
- **Fix:** Track song position from the audio clock (Unity AudioSettings.dspTime), subtract a per-song first-beat offset, and place moving notes by interpolating from song position rather than adding frame deltas.
- **Concrete settings & micro-insights:**
  - Unity Time.time and Time.timeSinceLevelLoad quickly lose sync with audio; dspTime is based on samples processed by the audio system.
  - Conductor: secPerBeat = 60 / BPM; songPosition = dspTime - dspSongTime - firstBeatOffset; songPositionInBeats = songPosition / secPerBeat, counting from 0, so the third musical beat is 2.0.
  - Leading silence makes beat 0 occur at clip start; firstBeatOffset is unique per song file, and songPosition is negative during the offset, which some code cannot handle.
  - Loops must be an exact whole number of beats (120 BPM, 4 beats = exactly 2.0 s per beat, 8.0 s loop); compute loop position from completed loops times beats per loop.
  - Unity's Animator tended to drift from the beat over time; driving the animation's normalized position from loop position kept it aligned.
  - Yu Chao: spawn notes when noteBeat < songPosInBeats + beatsShownInAdvance, and move notes by Lerp between spawn and removal positions using song position, because beats can fall between frames.
- **Trade-off:** Audio-clock timing needs per-song offsets and careful handling of pauses and seeks.
- **Sources:** [1](https://www.gamedeveloper.com/audio/coding-to-the-beat---under-the-hood-of-a-rhythm-game-in-unity) [2](https://www.gamedeveloper.com/programming/music-syncing-in-rhythm-games)
- **Linked challenges:** `pairs_with` `ch_rhythm_latency_calibration`: Song position must be judged against calibrated input.; `solves` `fm_music_desync`: Audio-clock song position avoids frame-time drift.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.48.

### Godot beat sync drifts over long play, or the beat counter jumps (`ch_godot_beat_sync_clock_choice`)
- **Symptom:** Gameplay synced to music drifts after many minutes, or visuals driven by the playback position stutter.
- **Fix:** For songs of a few minutes, use the system clock minus startup delay; for long or continuous playback, read playback position plus time since last mix minus output latency, and discard values that go backwards.
- **Concrete settings & micro-insights:**
  - System clock method: time = (ticks_usec - begin) / 1e6 - (get_time_to_next_mix() + get_output_latency()); the hardware clock is never exactly in sync with the system clock, so it slowly drifts; fine for songs of a few minutes and the recommended approach there.
  - Hardware method: get_playback_position() + AudioServer.get_time_since_last_mix() - AudioServer.get_output_latency(); works for songs of any length but is less precise and can be jittery, so discard values lower than the previous frame.
  - get_playback_position() alone updates once per mix block, so it can sit still for several frames and then jump.
  - Beat = floor(song_time * BPM / 60) with a stored last beat so each beat fires once; reset it when the track loops, and loop on bar lines.
  - Output latency is an engine estimate and can be wrong on some platforms; Bluetooth delay is invisible to it, so keep a calibration setting. Variable-tempo tracks need a list of beat times.
- **Trade-off:** The hardware method avoids drift but is noisier; the system clock is smoother but drifts.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/audio/sync_with_audio.rst) [2](https://bgm.cotorano.com/blog/godot-4-beat-sync-playback-position-latency/)
- **Linked challenges:** `pairs_with` `ch_rhythm_dsp_clock_song_position`: Same song-position problem in Godot.; `pairs_with` `ch_rhythm_latency_calibration`: Latency estimates need player calibration.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### Beat positions drift because one BPM and offset cannot describe the song (`ch_beatmap_timing_points_offset`)
- **Symptom:** Notes line up at the start of a song but drift later, or tempo changes and human performances break a single-BPM formula.
- **Fix:** Time the chart with an offset at the first downbeat and add timing points for tempo, time-signature or metronome changes; for variable tempo use a list of beat times.
- **Concrete settings & micro-insights:**
  - osu! timing: the offset is the time from the start of the audio file to the first downbeat, and the first uninherited timing point starts beat calculation.
  - Multi-BPM songs have clear sections with different BPM and need relatively few timing points; variable-BPM songs change gradually and may need dozens or hundreds (one example: nearly 300 uninherited timing points for 3 minutes of piano and violin).
  - Almost no songs use a BPM with a decimal value; an overly precise BPM after manual adjustment is most likely wrong.
  - Shifted offsets without BPM change usually come from inaccurate quantisation or added/removed beats; time-signature changes and metronome resets need new timing points.
  - Timing reflects properties of the specific audio file and may change if the audio is replaced or modified.
- **Trade-off:** More timing points fit human performances but are slow to author and test.
- **Sources:** [1](https://raw.githubusercontent.com/ppy/osu-wiki/master/wiki/Beatmapping/Timing/en.md) [2](https://bgm.cotorano.com/blog/godot-4-beat-sync-playback-position-latency/)
- **Linked challenges:** `pairs_with` `ch_rhythm_dsp_clock_song_position`: Timing points refine song-position-to-beat conversion.; `pairs_with` `ch_gapless_audio_loop`: Audio file edits change timing and loops.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.55.

### Android game audio takes a high-latency path (`ch_android_audio_backend_low_latency_path`)
- **Symptom:** Sounds lag behind actions on Android even though the engine is configured, or latency differs wildly between devices.
- **Fix:** Use Oboe (AAudio on Android 8.1 / API 27+, OpenSL ES below), request LowLatency and Exclusive, leave the sample rate at the device native rate, set Usage::Game, and use a data callback.
- **Concrete settings & micro-insights:**
  - OboeTester round trip: all recommendations 20 ms; performance mode not low latency 205 ms; shared instead of exclusive 26 ms; 44100 Hz through AAudio 160 ms; 44100 Hz with Oboe sample-rate conversion 23 ms; no output callback on non-MMAP 62 ms; buffer at maximum 53 ms. Results vary greatly between devices.
  - Exclusive mode (API 26+) bypasses the mixer for lowest latency but is more likely to disconnect and may be refused; not all devices provide exclusive endpoints.
  - Usage::Game matters especially with Bluetooth headsets. Opening a low-latency output without a callback, intending to use writes, may give a non-low-latency stream.
  - Oboe has a QuirksManager that corrects problems on specific devices. deviceId is respected on AAudio (API 28+) but not on OpenSL ES; getFramesRead, getFramesWritten and getTimestamp return ErrorUnimplemented on OpenSL ES streams.
  - Unity: on Android 8.1+ Unity 2023.1+ uses AAudio; older devices or Unity versions use OpenSL ES or AudioTrack, and the DSP Buffer Size setting cannot change which path is used.
- **Trade-off:** Low-latency exclusive streams are less tolerant of glitches and disconnects.
- **Sources:** [1](https://developer.android.com/games/sdk/oboe/low-latency-audio) [2](https://raw.githubusercontent.com/google/oboe/main/docs/FullGuide.md) [3](https://support.unity.com/hc/en-us/articles/206116316-Why-is-there-a-sound-delay-when-I-play-an-AudioClip-on-Android)
- **Linked challenges:** `pairs_with` `ch_mobile_audio_latency`: Extends the mobile latency node with backend details.; `trades_off_against` `ch_android_audio_crackling_glitches`: Lowest latency raises glitch risk.
- **Evidence prior:** primary code or spec, validity 0.95, novelty 0.45.

### Android audio crackles, or buffer settings do nothing (`ch_android_audio_buffer_double_burst`)
- **Symptom:** Audio pops or crackles, or changing buffer size has no effect on some devices or backends.
- **Fix:** After opening the stream, set the buffer size to twice the burst size, read back the actual size, and raise it when getXRunCount() increases; know that buffer sizing differs on OpenSL ES callbacks.
- **Concrete settings & micro-insights:**
  - Oboe sets the buffer to two bursts automatically; with raw AAudio set it yourself: frames = getFramesPerBurst() * 2, then increase if xruns grow.
  - Buffer capacity is allocated at stream creation and fixed; buffer size is the used portion, can be changed at runtime with setBufferSizeInFrames, and determines latency.
  - Buffer size can only be set on an already open stream; the actual size may differ and may be limited further to reduce glitching on particular devices; it is not supported with a callback on OpenSL ES.
  - Java AudioTrack naming is confusing: PROPERTY_OUTPUT_FRAMES_PER_BUFFER is actually the burst size, and AudioTrack.Builder.setBufferSizeInBytes sets capacity.
  - Unity Android: set DSP Buffer Size to Best latency, switch to Good latency if crackling; the OS can override the requested size, shown in Audio settings, and AudioSettings.GetDSPBufferSize() returns the size in use.
- **Trade-off:** Larger buffers reduce crackle but add latency.
- **Sources:** [1](https://raw.githubusercontent.com/wiki/google/oboe/TechNote_BufferTerminology.md) [2](https://developer.android.com/games/sdk/oboe/low-latency-audio) [3](https://raw.githubusercontent.com/google/oboe/main/docs/FullGuide.md) [4](https://support.unity.com/hc/en-us/articles/206116316-Why-is-there-a-sound-delay-when-I-play-an-AudioClip-on-Android)
- **Linked challenges:** `pairs_with` `ch_android_audio_backend_low_latency_path`: Buffer tuning follows backend selection.; `pairs_with` `ch_android_audio_crackling_glitches`: Underruns show up as crackle.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.55.

### Android audio glitches randomly, under load spikes, or only on some devices (`ch_android_audio_crackling_glitches`)
- **Symptom:** Pops and crackle appear at random, when many sounds start at once, or on low-end devices only.
- **Fix:** Diagnose the cause from symptoms: remove blocking work from the callback, increase buffer size when preempted, and use larger buffers or stabilized callbacks when CPU frequency ramps slowly after workload changes.
- **Concrete settings & micro-insights:**
  - Glitches are normally buffer underruns; more buffered data reduces glitches but adds latency.
  - Callback rules: no allocation, file or network I/O, mutex waits, sleeps, stopping or closing the stream inside onAudioReady.
  - Scheduler: raising CPU clock after workload increases can take about 100 ms; a 4 ms buffer will underflow. Core migration can lose scheduler state; CPU affinity to one core can prevent it but constrains the scheduler.
  - Preemption symptoms: random glitches, fewer glitches in airplane mode, larger buffers help, getXRunCount() increasing. If xrun count stays zero while glitching, suspect wrong DSP position reporting in MMAP; larger buffers still help.
  - Workload spikes: glitches when suddenly playing many notes, then stop while holding them; Oboe suggests the StabilizedCallback class.
  - A disconnected stream can only be closed and reopened, and the new device may have different stream properties.
- **Trade-off:** Adaptive buffer growth avoids crackle at the cost of latency.
- **Sources:** [1](https://raw.githubusercontent.com/wiki/google/oboe/TechNote_Glitches.md) [2](https://raw.githubusercontent.com/wiki/google/oboe/TechNote_WhyGlitches.md) [3](https://raw.githubusercontent.com/google/oboe/main/docs/FullGuide.md)
- **Linked challenges:** `pairs_with` `ch_android_audio_buffer_double_burst`: Buffer size is the main glitch lever.; `pairs_with` `ch_mobile_thermal_budget`: Thermal and scheduler behavior affect real-time audio.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.64.

### Unity freezes or starts a sound late the first time it plays (`ch_unity_audio_clip_first_play_stall`)
- **Symptom:** The first play of a long music or ambient clip freezes the app briefly, or the sound starts late.
- **Fix:** Preload clips before they are needed (Preload Audio Data or LoadAudioData during loading), or use Load In Background, and choose Streaming or Compressed In Memory for long clips.
- **Concrete settings & micro-insights:**
  - Since Unity 2022.2 imported Audio Clips have Preload Audio Data off by default (it was on in 2022.1 and earlier), and Load In Background is off, with Decompress On Load; the first Play reads and decodes the whole clip on the main thread.
  - Load In Background makes Play return immediately, but the first playback starts late instead of freezing.
  - LoadAudioData does the same work as first Play and blocks unless Load In Background is on; check loadState == Loaded.
  - Profiler: the long frame contains a SoundManager.LoadFMODSound sample under the call that played the sound.
  - Load types: Decompress On Load for short frequent sounds; Compressed In Memory decodes per playing instance, so avoid it for overlapping instances; Streaming suits long clips played one at a time. ADPCM is 3.5 times smaller than PCM; Vorbis quality around 70 is a starting point.
- **Trade-off:** Preloading moves cost to loading and can raise memory use.
- **Sources:** [1](https://support.unity.com/hc/en-us/articles/208211393-Why-does-my-app-freeze-for-a-moment-when-a-sound-plays) [2](https://docs.unity3d.com/6000.7/Documentation/Manual/audio-optimization-load-types.html)
- **Linked challenges:** `pairs_with` `ch_roblox_sound_first_play_delay`: First-play audio loading delay across engines.; `pairs_with` `ch_unity_particle_prewarm_meaning`: First-use stalls during gameplay.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.58.

### Action sounds feel detached, and measured latency varies by input device and OS settings (`ch_input_to_sound_latency_measurement`)
- **Symptom:** A key press plays its sound about 110-160 ms later, and the cause is unclear.
- **Fix:** Measure input-to-sound latency with a recording, keep background audio playing so outputs do not sleep, trigger sounds outside the physics tick when possible, and check OS audio effects before blaming the engine.
- **Concrete settings & micro-insights:**
  - Godot issue #95528: about 110 ms on two Macs and 160 ms on a Windows PC from key press to sound; the sprite appeared after 4 frames at 60 fps (within 67 ms).
  - Triggering play() in _physics_process binds to the 60 Hz physics tick, adding 0 to about 16.67 ms; rhythm games favor high frame rates partly for this reason.
  - Headphones or USB outputs can sleep; play background audio during tests so wake-up time is not counted.
  - Author follow-up: disabling Windows '3D Spatial Sound' improved latency by about 50 ms; lowering Godot Output Latency from 15 ms to 5 ms saved about 10 ms; mouse click measured 70 ms versus 110 ms for key press on Windows; other games measured 100-200 ms.
  - Godot default Output Latency is 15 ms; the audio buffer length is hardcoded at 512 audio frames.
- **Trade-off:** Lower output latency can increase crackle risk.
- **Sources:** [1](https://web.archive.org/web/2025/https://github.com/godotengine/godot/issues/95528)
- **Linked challenges:** `pairs_with` `ch_mobile_audio_latency`: Latency budgets across platforms.; `pairs_with` `ch_fixed_timestep_input`: Physics-tick input adds up to one tick of delay.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.62.

### Wave 4 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Compatibility renderer drops GPU particle trails, sub-emitters, manual emission, vector-field attractors and SDF collision; Adreno 3XX should use CPUParticles.
- First GPU particle emission can hitch while its pipeline compiles; Godot 4.4+ can precompile a hidden instance, but 2D canvas pipelines are not precompiled and Compatibility needs one visible frame.
- Unity ParticleSystem prewarm simulates one loop of a looping system; it is not shader or PSO warm-up. PSO tracing does not cover compute shaders and falls back to shader warm-up on DX11, OpenGL, GLES and WebGL.
- Sample shake noise by elapsed time. Cinemachine: noise faster than the frame rate aliases, for example 100 Hz at 60 fps.
- Trauma defaults seen in practice: decay about 1.5 per second, frequency about 12-20, amplitude by trauma squared; directional kicks ease in over one frame and stay inside hitstop.
- Keep flashes at or under three per second, or below WCAG thresholds; area threshold 341 x 256 CSS pixels. Never label a mode epilepsy safe.
- Roblox first play waits for load; keep and preload Sound instances. InverseTapered avoids audible pops at RollOffMaxDistance. Assign SoundGroup through the SoundGroup property.
- Web Audio: 25 ms scheduler tick and 100 ms lookahead on currentTime; compute note times from a fixed origin. Lookahead fails when a stall exceeds the window or a hidden tab is silent.
- Rhythm position comes from the audio clock (dspTime, or Godot playback position plus time since last mix minus output latency), minus the first-beat offset.
- Android: Oboe uses AAudio from API 27; buffer size is typically two bursts and is set after open. Unity DSP Buffer Size Best latency, Good if crackling.
- Unity since 2022.2 leaves Preload Audio Data off, so first Play can decode a clip on the main thread.

### Wave 6 challenge nodes (30)

Merged from the Wave 6 parallel research streams (December 29, 2026). Each entry mirrors one shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Effekseer plugin fails to load after an engine update: native classes not found, extension load errors, editor crashes (`ch_effekseer_plugin_engine_version_mismatch`)
- **Symptom:** The creator says: I added the effects plugin and now the editor shows errors, effects do not appear, or the editor closes by itself.
- **Fix:** Match the plugin release to the engine version before enabling it. In Godot 4, read the EffekseerForGodot4 release notes: 1.70e.3 needs Godot 4.2, 1.70e.6 needs 4.3, 1.70e.10 needs 4.4, and 1.80.2 moved to godot-cpp 4.6 and no longer works before Godot 4.6. Use the plugin release made for the project's Godot minor version, or pin the engine. After enabling, restart the editor once.
- **Concrete settings & micro-insights:**
  - Cause: the plugin ships compiled native libraries tied to the engine ABI of the godot-cpp version it was built with; a newer engine or a plugin for a newer engine cannot load them.
  - Godot 4.1 beta 2 and later with plugin 170e_1: 'Error loading extension on Godot 4.1 (effekseer.gdextension)'; the maintainer said the plugin did not yet support 4.1 and released 1.70e.2 for it.
  - Godot 4.2.1: enabling the addon printed 'Native class "EffekseerEmitter2D" not found' and compile errors in EffekseerEditorMenu.gd; the maintainer said errors appear the first time and asked the user to enable the plugin and restart Godot.
  - Release notes: 1.70e.8 fixed a shader resource leak that crashed on exit; 1.70e.7 changed macOS libraries from .dylib to .framework for notarization.
  - Unity on macOS: the native plugin EffekseerUnity.dylib is notarized by the maintainers; only self-built native plugins need notarization.
  - Self-check: before enabling, compare the plugin release notes' minimum engine version with the project engine version; after enabling and one restart, scan the editor log for 'Native class', 'Error loading extension' or 'Compile Error' from addons/effekseer, and fail if any remain.
- **Trade-off:** Pinning the engine keeps a working plugin but delays engine fixes; upgrading the plugin may require a newer engine than the project targets.
- **Sources:** [1](https://gitmemories.com/effekseer/EffekseerForGodot4/issues/2) [2](https://gitmemories.com/effekseer/EffekseerForGodot4/issues/5) [3](https://effekseer.github.io/Help_Godot/v4/en/history.html) [4](https://raw.githubusercontent.com/effekseer/EffekseerForUnity/HEAD/docs/MacOS_En.md)
- **Linked challenges:** `pairs_with` `ch_godot_gpu_particles_compatibility_limits`: Both are cases where effects vanish only on some engine or renderer setups.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.6.

### Effekseer effect plays its visuals but its built-in sounds never play in Godot (`ch_effekseer_godot_effect_sounds_silent`)
- **Symptom:** The creator says: the effect looks right, but the sound that plays in the effects editor is missing in the game.
- **Fix:** Update EffekseerForGodot4 to 1.70e.9 or later, keep the sound files at the relative location the effect expects inside res://, and check the Effekseer Sound Script project setting if a custom sound script replaced the default.
- **Concrete settings & micro-insights:**
  - Cause: a bug in the plugin's sound playback path; EffekseerSound.gd was not being called correctly, and print statements added to its methods never printed.
  - Reporter setup: Godot 4.3 stable with EffekseerForGodot 4 v1.70e.8; sounds worked in the Effekseer Tool and were imported at the relative location in the Godot project.
  - Maintainer confirmed the bug and fixed it in release 1.70e.9.
  - Godot plugin project settings expose Instance Max Count, Square Max Count, Draw Max Count and Sound Script, which can be replaced.
  - Self-check: play one effect that has an embedded sound in a headless or windowed test, and assert that an AudioStreamPlayer started within the effect's first second; if not, read the plugin version from the addon metadata and flag versions before 1.70e.9.
- **Trade-off:** Updating the plugin can raise its minimum Godot version; triggering the sound from game code avoids the plugin path but duplicates timing.
- **Sources:** [1](https://gitmemories.com/effekseer/EffekseerForGodot4/issues/7) [2](https://effekseer.github.io/Help_Godot/v4/en/history.html) [3](https://effekseer.github.io/Help_Godot/v4/en/how-to-use.html)
- **Linked challenges:** `pairs_with` `ch_effekseer_plugin_engine_version_mismatch`: Plugin release choice decides both loading and sound fixes.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.62.

### Imported Effekseer effect looks wrong, tiny, or loses textures because dependent files or import scale were missed (`ch_effekseer_import_dependencies_scale_reimport`)
- **Symptom:** The creator says: my effect shows up as plain squares, looks tiny, or looks different from the effects editor.
- **Fix:** Copy the .efkefc file together with its textures, models, materials and sounds into the project, keeping relative paths. If subresources are not linked or the look is strange, reimport. If the effect is too small, change the Scale on the import settings and reimport rather than only scaling the emitter.
- **Concrete settings & micro-insights:**
  - Godot 4 help: if the subresource is not linked, try re-importing; the effect size can be changed with the scale parameter on the Import tab, while changing the EffekseerEmitter scale may not be magnified depending on the effect settings.
  - Unity help: if textures, effects and materials are imported at the same time, resources may not be assigned and the appearance may become strange; in that case reimport. The loaded effect scale may be small; change Scale on the EffectAsset.
  - Unity help: effects played with EffekseerSystem.PlayEffect() do not follow position or rotation automatically; set them manually. PlayEffect suits hit and explosion effects, emitters suit effects that follow characters.
  - Unity issue request: copying only the files an .efk depends on is tedious for many effects; a community importer script copied the .efk plus its dependency list.
  - Godot 1.70e.1 fixed a loading failure when placing resources directly earlier than res://.
  - Self-check: after import, list each effect's referenced resource paths and assert every one exists next to the effect; render the effect in a preview scene and fail if it draws untextured quads or its bounds are far smaller than in the source preview.
- **Trade-off:** Import-time scaling bakes one size for all uses; emitter scaling is per instance but is ignored by some effect settings.
- **Sources:** [1](https://effekseer.github.io/Help_Godot/v4/en/how-to-use.html) [2](https://effekseer.github.io/Help_Unity/en/how-to-use.html) [3](https://gitmemories.com/effekseer/EffekseerForUnity/issues/105) [4](https://effekseer.github.io/Help_Godot/v4/en/history.html)
- **Linked challenges:** `pairs_with` `ch_effekseer_plugin_engine_version_mismatch`: Check plugin load first, then import.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.5.

### Effekseer effects play but nothing is drawn in Unity URP or HDRP because the renderer feature or custom pass is missing (`ch_effekseer_unity_render_pipeline_hookup_missing`)
- **Symptom:** The creator says: the effect is playing, I can see it in the preview, but nothing shows in the game view on my render pipeline.
- **Fix:** URP: add Effekseer URP Renderer Pass Feature to the Renderer Features list of the Forward Renderer used by the pipeline. HDRP: add a CustomPassVolume to the camera, add EffekseerRendererHDRP to CustomPasses, and set Injection Point to Before Post Process. On mobile, disable distortion and depth in EffekseerSettings to speed up.
- **Concrete settings & micro-insights:**
  - Unity help: URP needs EffekseerRenderPassFeature added to Render Features of the ForwardRenderer asset selected by the pipeline.
  - Unity help: HDRP needs a CustomPassVolume on the camera with EffekseerRendererHDRP, injection point Before Post Process.
  - Unity help: disabling distortion and depth from EffekseerSettings speeds up mobile.
  - Unity help: if Effekseer Settings does not load, check that Project Settings preload assets contains it; creating settings from the menu registers them in preload assets.
  - Self-check: detect the active render pipeline asset; for URP assert the renderer data lists the Effekseer renderer feature, for HDRP assert a CustomPassVolume with EffekseerRendererHDRP exists; then capture a frame while an effect plays and fail if no effect pixels appear.
- **Trade-off:** Keeping distortion gives refractive effects but costs fill rate on mobile.
- **Sources:** [1](https://effekseer.github.io/Help_Unity/en/how-to-use.html)
- **Linked challenges:** `pairs_with` `ch_unity_vfx_graph_platform_support`: Both are Unity effects that vanish because of pipeline or platform setup.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.55.

### In VR single pass instanced rendering, Effekseer effects show only in one eye or are drawn twice in one eye (`ch_effekseer_unity_vr_single_pass_instanced`)
- **Symptom:** The player says: in VR the effect only shows in one eye, or looks doubled.
- **Fix:** Use an EffekseerForUnity release that includes the single pass instanced fix (reported resolved by PR 113), or test multi-pass stereo rendering as a fallback, and check both eyes in the headset or a stereo capture.
- **Concrete settings & micro-insights:**
  - Reporter setup: new Unity 6 URP project, SteamVR OpenVR, Effekseer URP Renderer Pass Feature added; the bug happened with Renderer Type Native and Unity, and with Compatibility Mode on or off.
  - Earlier report: right eye screen did not render effects under Single Pass Instanced.
  - Resolution note from the reporter: resolved by #113 (Dec 2025).
  - Self-check: in a stereo test, render one effect and compare left-eye and right-eye captures; fail if one eye has no effect pixels or one eye shows duplicated effect pixels.
- **Trade-off:** Multi-pass stereo avoids the bug but renders the scene twice and costs frame time in VR.
- **Sources:** [1](https://gitmemories.com/effekseer/EffekseerForUnity/issues/112)
- **Linked challenges:** `pairs_with` `ch_effekseer_unity_render_pipeline_hookup_missing`: Both are Effekseer draw-path setup failures in Unity.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Effekseer web effects fail to load from a local file, or the rest of the Three.js scene renders wrong after effects draw (`ch_effekseer_web_runtime_loading_and_state`)
- **Symptom:** The creator says: the web build shows no effects, or other objects in the scene flicker or lose textures after an effect plays.
- **Fix:** Serve the page from an HTTP server even for local testing. Load effekseer.js plus the backend .js and .wasm. If drawing breaks with fast render mode (setRestorationOfStatesFlag(false)), call renderer.resetState() after context.draw(), or turn fast render mode off.
- **Concrete settings & micro-insights:**
  - EffekseerForWeb README: opening HTML files directly through file:// can fail when loading .wasm and effect resources; use an HTTP server even for local testing.
  - EffekseerForWeb offers WebGL or WebGPU backends; the smallest WebGPU path initializes the backend, loads Laser01.efkefc and draws with drawToCanvas().
  - EffekseerForWebGL sample: update uses clock.getDelta() * 60.0, so the runtime expects frames in 1/60 s units.
  - EffekseerForWebGL sample: fast rendering skips state fetching; if there is a problem with the drawing, set the flag to false; otherwise reset three.js states after draw because Effekseer dirties them.
  - Self-check: load the web build over HTTP in a headless browser, fail on any 404 or wasm load error in the console, and compare a screenshot of a non-effect object before and after an effect plays to catch state leakage.
- **Trade-off:** Fast render mode saves state queries but requires the host to restore state itself.
- **Sources:** [1](https://raw.githubusercontent.com/effekseer/EffekseerForWeb/HEAD/README.md) [2](https://raw.githubusercontent.com/effekseer/EffekseerForWebGL/HEAD/README.md)
- **Linked challenges:** `pairs_with` `ch_web_audio_autoplay_unlock`: Web builds have their own loading and gesture constraints.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.58.

### Effekseer code is MIT but sample effects and bundled textures need their own license check (`ch_effekseer_license_and_sample_effect_provenance`)
- **Symptom:** The creator asks: can I ship these free effects in my commercial game?
- **Fix:** Adopt the Effekseer editor and runtimes under MIT and keep the copyright notice. Use official or CC-0 marked sample effects, record the source page and license for each effect, and do not assume every contributed sample is CC-0 because the page says 'almost all'.
- **Concrete settings & micro-insights:**
  - LICENSE files: Effekseer, EffekseerForUnity, EffekseerForUE and EffekseerForWebGL carry the MIT License, copyright Effekseer Project; EffekseerForGodot3, EffekseerForGodot4 and EffekseerForWeb carry MIT License, copyright Effekseer.
  - Tool help overview: the runtime license is the MIT license; DirectX builds depend on DirectX Tool Kit and Vulkan builds on glslang; the data for textures and effects is CC-0.
  - Sample effects page: almost all effects are distributed under CC-0 License; credit to Effekseer and a contributor is appreciated.
  - Roadmap: planned material libraries are to be distributed license-free with editable source data, to solve unknown-source licensing.
  - Self-check: for each imported sample effect, store source URL and license text; fail the asset check if the license is missing or not CC0, MIT or Apache-compatible.
- **Trade-off:** CC-0 samples are safe to ship but crediting contributors is still appreciated.
- **Sources:** [1](https://raw.githubusercontent.com/effekseer/Effekseer/HEAD/LICENSE) [2](https://effekseer.github.io/Help_Tool/en/overview.html) [3](https://effekseer.github.io/en/contribute.html) [4](https://raw.githubusercontent.com/effekseer/Effekseer/HEAD/docs/Roadmap_En.md)
- **Linked challenges:** `pairs_with` `ch_royalty_free_music_attribution`: Asset license provenance checks apply to effects as well as music.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.45.

### A browser particle or fluid effect runs well on a high-end GPU but drops frames on integrated GPUs and phones (`ch_webgpu_particle_quality_tiers_budget`)
- **Symptom:** The player says: the fancy water or particle effect is smooth on my PC but choppy on my laptop or phone.
- **Fix:** Define explicit quality tiers that scale simulation resolution, step rate and particle caps together, start phones on the cheapest tier, and measure GPU time per step and per picture before choosing a tier.
- **Concrete settings & micro-insights:**
  - Intertidal tiers (sim.ts QUALITY): Lite cell 0.02 m, step 1/60 s, up to 0.45 M liquid and 0.4 M whitewater particles, 18 sweeps; Low 0.016 m, 1/120 s, 0.8 M and 0.7 M, 22 sweeps; Medium 0.012 m, 1/120 s, 1.9 M and 1.4 M, 28 sweeps; High 0.0095 m, 1/240 s, 3.7 M and 2.0 M, 36 sweeps; Ultra 0.008 m, 1/240 s, 6.0 M and 2.6 M, 44 sweeps.
  - Web README: the page starts with Detail Lite on iPhones and Android phones, or Medium elsewhere; an address option such as ?detail=high overrides the device default.
  - Author reply on X: built on a 5090; on Mac M1, 120 fps by setting details to low and the canvas to something like 800x600; performance work was still in progress.
  - README GPU times on RTX 5090: High step/surface 2.36/0.96 ms for PIC/APIC and 1.73/0.74 ms for the adaptive variant; Medium 1.39/0.55 ms and 1.11/0.48 ms.
  - Adaptive solver: about 80% of Medium particles are more than three cells below the surface; deep light particles merge in groups of four, cutting Medium liquid particles from 1.5 M to 0.8 M, at a larger pressure-solve speed error (3.2 mm/s vs 0.6 mm/s).
  - Self-check: run each tier in headless Chrome with WebGPU on the target class of device, record GPU step and picture times, and pick the highest tier whose step plus picture time stays under the frame budget (about 8.3 ms for 120 fps, 16.7 ms for 60 fps).
- **Trade-off:** Lower tiers keep frame rate but lose fine ripples and foam detail; adaptive merging saves particles but slows deep water.
- **Sources:** [1](https://raw.githubusercontent.com/jeantimex/Intertidal/HEAD/README.md) [2](https://raw.githubusercontent.com/jeantimex/Intertidal/HEAD/web/src/sim/sim.ts) [3](https://raw.githubusercontent.com/jeantimex/Intertidal/HEAD/web/README.md) [4](https://x.com/jeantimex/status/2137586650129858852)
- **Linked challenges:** `pairs_with` `ch_particle_alpha_overdraw`: Particle budgets and fill rate both limit effects on weak GPUs.; `pairs_with` `ch_godot_web_no_webgpu_or_csharp`: Engine web exports may not expose WebGPU.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.7.

### A GPU-heavy web effect stutters because slow frames make the simulation catch up with more steps (`ch_webgpu_adaptive_pacing_resolution_first`)
- **Symptom:** The player says: after a few seconds the effect gets slower and slower and stutters.
- **Fix:** Add an automatic pacing controller that first lowers render resolution, then lowers picture rate to 30, and only then slows simulation time. Decide on averaged timings every few hundred milliseconds, and do not react to battery saver or idle-GPU clock drops.
- **Concrete settings & micro-insights:**
  - pace.ts order: a smaller picture scaled up to the screen, fewer pictures per second down to 30, slow motion.
  - AUTO_SCALES relative picture sizes: 0.75, 0.65, 0.55, 0.47, 0.4, 0.34.
  - GPU busy limit 0.88 of the frame; a larger picture is retried only below 0.7 to avoid oscillation; pictures keep at least a 0.25 share even when steps alone are too heavy.
  - Decisions every 700 ms; without GPU timings, wait 8000 ms of good frames before trying a larger picture; slowest motion 0.2.
  - Late means interval above 1.15 times the 60 Hz frame time and GPU busy above 0.6 of the interval, so battery saver or idle clocks do not trigger downscaling.
  - README: if the simulation alone is too much, a blurred picture would not help, so it stays sharp; pacing was tested with artificial load, not yet on many real devices.
  - Self-check: replay a recorded frame-time trace with injected slow frames through the pacing logic and assert resolution drops before frame rate, frame rate never goes below 30 before slow motion, and the scale does not oscillate within 8 s.
- **Trade-off:** Lower resolution blurs the image; slow motion keeps sharpness but changes game timing.
- **Sources:** [1](https://raw.githubusercontent.com/jeantimex/Intertidal/HEAD/web/src/core/pace.ts) [2](https://raw.githubusercontent.com/jeantimex/Intertidal/HEAD/README.md)
- **Linked challenges:** `pairs_with` `ch_webgpu_particle_quality_tiers_budget`: Tiers set the starting load; pacing adapts at runtime.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.72.

### GPU particle-to-grid scattering is slow or gives slightly different results between runs (`ch_webgpu_particle_grid_scatter_determinism`)
- **Symptom:** The developer says: the simulation flickers or diverges between runs, or the particle scatter pass is the bottleneck.
- **Fix:** Use fixed-point integer atomics for scatter sums when results must be repeatable, sort particles into spatial blocks periodically, and accumulate in workgroup memory before writing to the global grid.
- **Concrete settings & micro-insights:**
  - p2g.wgsl: workgroup size 256; window edges 8 cells (a 4-cell sorting block plus 2 cells on each side); window holds 6 sums per cell, 8 x 8 x 8 x 6 = 3,072 atomic i32 values, 12,288 bytes.
  - FIXED_POINT = 65536.0; integer sums do not depend on order, so results are the same however the GPU schedules work.
  - Every 12 steps a counting sort puts particles in memory by 4 x 4 x 4 cell block; particles that drifted out of the window write to the global grid directly.
  - Particle layout: position record is separate from Motion; Motion is 48 bytes with an odd grouping that avoids padding.
  - SPH neighbour search uses a two-level counting sort; only one in ten particles of the 27 neighbour cells is a neighbour, and cells out of reach are skipped.
  - Self-check: run the same seeded simulation twice on the same device and compare a hash of particle positions; fail if hashes differ when deterministic scatter is expected.
- **Trade-off:** Fixed-point atomics and sorting add passes and memory, but remove order-dependent drift.
- **Sources:** [1](https://raw.githubusercontent.com/jeantimex/Intertidal/HEAD/README.md) [2](https://raw.githubusercontent.com/jeantimex/Intertidal/HEAD/web/src/shaders/solver/p2g.wgsl) [3](https://raw.githubusercontent.com/jeantimex/Intertidal/HEAD/web/src/shaders/shared/records.wgsl)
- **Linked challenges:** `pairs_with` `ch_webgpu_particle_quality_tiers_budget`: Scatter cost scales with particle caps per tier.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.74.

### A trail draws a long streak across the screen when its object teleports, respawns or is pooled (`ch_trail_connects_across_teleport`)
- **Symptom:** The player says: when I dash or respawn, a line flashes across the whole screen behind me.
- **Fix:** After any teleport, respawn, or reuse from a pool, clear the trail: Unity TrailRenderer.Clear(), Godot Trail3D.clear(), or Roblox Trail:Clear(). In Unity, disabling and re-enabling the component or destroying and recreating it were reported workarounds when Clear did not behave as expected. In Godot, setting emitting to true clears the existing trail mesh, but only on the change.
- **Concrete settings & micro-insights:**
  - Unity TrailRenderer.Clear: removes all points from the TrailRenderer; useful for restarting a trail from a new position.
  - Unity discussion reports: one user never got the usual approach to work and destroyed the TrailRenderer before teleporting, then recreated it at the new position; another disabled the trail renderer, teleported, then re-enabled it.
  - Roblox Trail:Clear immediately clears all segments; it only affects existing segments, so to also stop new segments toggle Enabled to false at the same time. Setting Enabled to false alone lets existing segments expire over Lifetime.
  - Godot Trail3D: re-enabling Emitting after disabling it resets the trail and clears all existing segments; setting emitting to true clears the existing trail mesh.
  - Related: Godot interpolation streaks after teleport or spawn come from a missing or out-of-order interpolation reset.
  - Self-check: in an automated playthrough, teleport every trail-bearing object a long distance, capture the next frame, and fail if any trail segment is longer than the object's maximum normal per-frame movement times a margin.
- **Trade-off:** Clearing removes the streak but also removes the trail history that shows recent motion.
- **Sources:** [1](https://docs.unity3d.com/ScriptReference/TrailRenderer.Clear.html) [2](https://discussions.unity.com/t/trail-renderer-leaves-trail-after-teleport/1576238) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Trail.yaml) [4](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/Trail3D.xml) [5](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/3d/using_trail_3d.rst)
- **Linked challenges:** `pairs_with` `ch_godot_interpolation_reset_order`: Teleport streaks also come from interpolation resets.; `pairs_with` `ch_threadfit_unity_fixed_step_and_teleport`: Cloth also jumps after teleports unless reset.; `same_root_cause` `ch_raycast_vehicle_suspension_teleport_damper_kick`: Systems that keep motion history must reset it on teleport or respawn.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.55.

### Trail textures stretch as the trail grows, or the trail looks jagged, gapped or broken (`ch_trail_texture_stretch_and_segment_detail`)
- **Symptom:** The player says: the sword trail looks smeared or blocky, or there is a gap between the sword and its trail.
- **Fix:** Use a length-based tiling mode for textured trails that change length: Godot Trail3D Tiling Mode Length keeps UV aspect independent of length, while Unit spans the whole trail and can stretch. Lower Min Section Length for smoother curves and a smaller gap at the head. On Roblox, TextureMode Wrap or Static tiles by TextureLength, while Stretch repeats the texture across the trail.
- **Concrete settings & micro-insights:**
  - Godot Trail3D docs: Unit tiling spans the trail's entire length and its aspect ratio changes with length, which can stretch the texture; Length tiling has a fixed length in world space and keeps aspect.
  - Godot Trail3D defaults: lifetime 0.2, min_section_length 0.2, width 0.3.
  - Godot: lower Min Section Length gives more segments, smoother curves and less visible gap between the object and the start of the trail, at higher CPU and GPU cost.
  - Godot: hard limit of 65,536 vertices per trail; beyond it a warning is printed and the trail looks incorrect; increase Min Section Length or reduce lifetime or max length.
  - Godot: width curve and color gradient apply per vertex; if applied incorrectly, decrease Min Section Length.
  - Roblox Trail MinLength: if neither attachment moved at least this distance, no new segments are created and the endpoints of the current segment move to the attachments; changes affect only new segments.
  - Roblox docs: trail visual quality can change with graphics settings; review at the lowest and highest Editor Quality Level.
  - Self-check: move the trail emitter at slow and fast speeds, measure texture aspect along the trail, and fail if texel aspect changes by more than a set tolerance with length; count trail vertices and warn above half the vertex limit.
- **Trade-off:** More segments look smoother but cost CPU, GPU and vertices.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/3d/using_trail_3d.rst) [2](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/Trail3D.xml) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Trail.yaml) [4](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/effects/trails.md)
- **Linked challenges:** `pairs_with` `ch_trail_connects_across_teleport`: Trail correctness covers both teleport resets and UV/segment settings.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.55.

### A Roblox trail never appears because an attachment is missing or unassigned (`ch_roblox_trail_missing_attachment`)
- **Symptom:** The player says: the sword has no trail when I swing.
- **Fix:** Insert two Attachments and a Trail in the part, assign Attachment0 and Attachment1 to two different attachments, space them for the wanted width, and keep Enabled true.
- **Concrete settings & micro-insights:**
  - Roblox trails docs warning: trails require attachments to function properly; if you remove either Attachment object, the trail stops rendering its texture.
  - Attachments closer to each other create a trail with a smaller width.
  - Trail is a 2D projection in 3D space and may not be visible from every angle; FaceCamera makes it always face the current camera.
  - Self-check: scan all Trail instances and fail if Attachment0 or Attachment1 is nil, points to a destroyed instance, or both point to the same attachment.
- **Trade-off:** FaceCamera keeps trails visible from any angle but changes their apparent shape.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/effects/trails.md) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Trail.yaml)
- **Linked challenges:** `pairs_with` `ch_trail_connects_across_teleport`: Roblox trail setup and clearing.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.45.

### Ground telegraphs or markers made with decals disappear, flicker, or never show on web and low-end devices (`ch_godot_decal_telegraph_renderer_limits`)
- **Symptom:** The player says: the red warning circle on the ground is missing on my phone or in the browser, or warning circles blink in and out.
- **Fix:** Check the renderer used by each export. For Compatibility (web, low-end Android), keep at most 8 decals per mesh resource and at most 64 per view, or raise rendering/limits/opengl/max_decals. For critical telegraphs on Compatibility, use a flat mesh or projected quad instead of relying on decals. Pool and remove expired decals.
- **Concrete settings & micro-insights:**
  - Godot Decal class: decals are only supported in the Forward+ and Mobile rendering methods, not Compatibility. With Mobile, only 8 decals can be displayed on each mesh resource; more makes decals flicker in and out as the camera moves.
  - Godot decals docs: with Mobile and Compatibility, only 8 decals per individual mesh resource; Compatibility renders at most 64 decals in a single view by default, adjustable with Max Decals.
  - Forward+ uses clustering with a default limit of 512 clustered elements (lights, decals, reflection probes) in the camera view.
  - Decal cost is mostly screen coverage and number; a few large decals covering most of the screen cost more than many small scattered ones.
  - Distance fade culls far decals; defaults distance_fade_begin 40 and distance_fade_length 10.
  - Self-check: export for each target renderer, spawn the maximum expected simultaneous telegraphs on one large ground mesh, and count visible decals from a captured frame; fail if fewer are visible than spawned.
- **Trade-off:** Mesh telegraphs work everywhere but need geometry and can clip into uneven ground.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/Decal.xml) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/3d/using_decals.rst)
- **Linked challenges:** `pairs_with` `ch_godot_gpu_particles_compatibility_limits`: Compatibility renderer silently drops several VFX features.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.62.

### A projected telegraph or decal stretches up walls, appears mirrored, paints characters standing on it, or draws under another decal (`ch_decal_projection_angle_and_layer_bleed`)
- **Symptom:** The player says: the warning circle climbs up the wall and looks stretched, or it shows on my character.
- **Fix:** Project downward onto ground. Raise Normal Fade so the decal fades on surfaces at steep angles to the projection. If the decal looks mirrored, rotate it by 180 degrees. Use Cull Mask so ground telegraphs do not affect characters. Use Sorting Offset to keep a telegraph above overlapping decals.
- **Concrete settings & micro-insights:**
  - Godot decals docs: if the decal appears mirrored, rotate it by 180 degrees; increasing Normal Fade to 0.5 prevents projection on surfaces not facing the decal.
  - Godot Decal normal_fade default 0.0 projects regardless of angle; 1 limits to nearly perpendicular surfaces; above 0 has a small performance cost.
  - Godot decals docs: Cull Mask can stop dynamic objects from receiving a decal intended for the terrain under them.
  - Godot decals docs: rendering order depends on AABB size and camera distance and can change with camera position; to always draw on top, set Sorting Offset greater than the AABB length of the largest overlapping decal.
  - Godot Decal: decals cannot affect an underlying material's transparency, so translucent surfaces stay translucent.
  - Unity issue tracker title reports URP Decal Projector renders a stretched decal material; the tracker page was not readable, so details are not used.
  - Self-check: place the telegraph on flat ground next to a wall and a character, capture frames, and fail if telegraph pixels appear on vertical faces or on the character; orbit the camera and fail if overlap order flips.
- **Trade-off:** Normal Fade avoids wall stretching but softens telegraph edges on slopes.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/3d/using_decals.rst) [2](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/Decal.xml)
- **Linked challenges:** `pairs_with` `ch_godot_decal_telegraph_renderer_limits`: Decal telegraphs fail by renderer limits or by projection setup.; `pairs_with` `ch_boss_telegraph_fairness`: A distorted telegraph misleads players about the danger area.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.58.

### Players say they were hit by an attack they could not see coming, or after the warning effect had ended (`ch_telegraph_shape_timing_damage_window_mismatch`)
- **Symptom:** The player says: I dodged but still got hit, or I couldn't tell what attack was coming.
- **Fix:** Give each attack family its own warning shape, show timing progress inside the telegraph, keep lethal windups long enough for touch players, and end the damage hitbox exactly when the visual ends.
- **Concrete settings & micro-insights:**
  - harb.fun devlog (Swarmwave, Deep Current): dashed lines for charges, circles for area slams, cones for sweeps; when two attacks share the same circular warning, players stop reading telegraphs.
  - Same devlog: minimum 450-700 ms windup window on lethal attacks for mobile touch players; mobile players need an extra 100 to 150 ms over desktop to perceive, react and clear a hitbox.
  - Same devlog: a 600 ms windup with a fill-progress animation felt snappy on desktop and fair on mobile, tested on 390x844 touchscreens.
  - Same devlog: cut active damage frames cleanly once the visual explosion fades; lingering invisible hitboxes are the fastest way to make a player quit.
  - Self-check: for each attack, compare the damage hitbox active interval with the telegraph visual interval in a recorded bot fight; fail if damage is active outside the visual, if lethal windup is under the mobile minimum, or if two attack families share shape and color.
- **Trade-off:** Longer windups are fairer on touch but make attacks easier to dodge on desktop.
- **Sources:** [1](https://harb.fun/guides/devlog-designing-readable-boss-attack-telegraphs)
- **Linked challenges:** `pairs_with` `ch_boss_telegraph_fairness`: Same fairness rules, with hitbox-vs-visual timing checks.; `pairs_with` `ch_hitbox_hurtbox_separation`: Hitboxes must match what the player sees.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.5.

### Hit sparks are invisible on fast displays, linger into the next hit, or blink off at the end (`ch_hit_spark_timing_overlap_and_flash_frames`)
- **Symptom:** The player says: I can't tell if my hits landed, or the hits turn into a mess of sparks.
- **Fix:** Time the flash in milliseconds and give it enough frames at the export rate; keep a small hit effect around 0.2 to 0.5 s; make sure the effect is shorter than the gap between consecutive hits; end one-shot effects fully empty.
- **Concrete settings & micro-insights:**
  - ParticleFX Studio timing guide: impact flash 0.03 to 0.1 s, which is 1 frame at 12 fps, 1 to 2 at 24 fps, 1 to 3 at 30 fps; hold or hit-stop 0.05 to 0.15 s.
  - Same guide: at 12 fps a one-frame flash lasts 83 ms and reads well; at 30 fps the same flash is only 33 ms, so give it two or three frames.
  - Same guide: a small hit or pickup spark lasts 0.2 to 0.5 s; a heavy hit or spell impact 0.5 to 1 s; if a hit effect lasts longer than the gap between two hits, the next lands on top and both turn to noise.
  - Same guide: a one-shot must end completely empty, or its last frame blinks off in the game.
  - Self-check: in an automated combat run at the fastest attack rate, record active hit-effect instances and fail if more than a set number overlap, if the flash lasts under about 60 ms at the target frame rate, or if a one-shot ends with visible pixels.
- **Trade-off:** Longer flashes read better but can trip flash-rate limits if bright and frequent.
- **Sources:** [1](https://particlefx.studio/guides/2d-vfx-timing)
- **Linked challenges:** `pairs_with` `ch_hit_impact`: Sparks are one layer of hit feedback.; `constrains` `ch_photosensitivity_flash_limits`: Frequent bright impact flashes must stay within flash limits.
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.5.

### An iPhone game plays no sound when the Ring/Silent switch is on (`ch_ios_silent_switch_mutes_game_audio`)
- **Symptom:** The player says: the game has no sound on my iPhone, but other apps play sound.
- **Fix:** If the game's sound should play regardless of the silent switch, set the iOS audio session category to Playback. In Godot set audio/general/ios/session_category to Playback. If the game should respect silent mode and mix with the user's music, keep Ambient.
- **Concrete settings & micro-insights:**
  - Apple Audio Session Programming Guide: the default audio session supports playback but not recording; in iOS the Ring/Silent switch in silent mode silences the app's audio; locking the device silences it; playing audio silences other background audio.
  - Godot ProjectSettings: audio/general/ios/session_category default 0; enum order Ambient, Multi Route, Play and Record, Playback, Record, Solo Ambient; use Playback to get sound output even if the phone is in silent mode.
  - SDL3 coreaudio source: default category is Playback with MixWithOthers; SDL_HINT_AUDIO_CATEGORY can choose ambient, soloambient, playback or playandrecord.
  - Self-check: on an iOS device or simulator test pass, read the active AVAudioSession category at runtime and compare it with the intended policy; flag Ambient when the game is meant to be heard in silent mode.
- **Trade-off:** Playback ignores the silent switch, which some players use to keep games quiet; Ambient respects it but mutes game audio.
- **Sources:** [1](https://developer.apple.com/library/content/documentation/Audio/Conceptual/AudioSessionProgrammingGuide/AudioSessionBasics/AudioSessionBasics.html) [2](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/ProjectSettings.xml) [3](https://raw.githubusercontent.com/godotengine/godot/master/core/config/project_settings.cpp) [4](https://raw.githubusercontent.com/libsdl-org/SDL/main/src/audio/coreaudio/SDL_coreaudio.m)
- **Linked challenges:** `pairs_with` `ch_mobile_audio_latency`: iOS audio path setup covers both silence and latency.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.55.

### Game audio goes silent after an alarm, timer banner or phone call on iOS and only returns after switching apps (`ch_ios_audio_silent_after_interruption`)
- **Symptom:** The player says: my alarm went off and now the game is silent until I leave and come back.
- **Fix:** Listen for AVAudioSession interruption notifications natively, and when the interruption ends, reactivate the session and resume the audio engine or mixer. Also retry resume when the app becomes active. Do not rely only on engine pause or focus callbacks.
- **Concrete settings & micro-insights:**
  - FMOD forum thread (Unity 2019.2.3, FMOD 1.10.15): after a timer or alarm the game muted and did not unmute until tabbing in and out; neither OnApplicationPause nor OnApplicationFocus triggered on interruptions.
  - Same thread: dismissing the notification banner by swiping it away stopped audio; FMOD staff reproduced it and said the OS muted the game and did not unmute it when the notification stopped.
  - Same thread: a native plugin listening for AVAudioSessionInterruption fixed it; only minimizing and unminimizing restored audio otherwise.
  - SDL3 coreaudio source: on interruption began it pauses the audio queue; on interruption end it restarts the queue; it also ends the interruption when the application becomes active.
  - Apple docs (search excerpt): the shouldResume interruption option hints that the app can resume its audio session; reactivate the session, then resume playback.
  - Self-check: in an iOS test, trigger an interruption (Siri, alarm or audio session interruption simulation), dismiss it, and assert audio output resumes within a few seconds without backgrounding the app.
- **Trade-off:** Native interruption handling adds platform code; relying on app switching leaves players in silence.
- **Sources:** [1](https://qa.fmod.com/t/ios-audio-session-interruption/15014) [2](https://raw.githubusercontent.com/libsdl-org/SDL/main/src/audio/coreaudio/SDL_coreaudio.m)
- **Linked challenges:** `pairs_with` `ch_web_audio_interrupted_resume`: Interruptions leave audio silent on web too.; `pairs_with` `ch_ios_silent_switch_mutes_game_audio`: Both are iOS audio session failures.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.62.

### A mobile game stops the player's music, or Bluetooth audio stays in a low-quality call mode (`ch_ios_audio_session_mixing_and_bluetooth_route`)
- **Symptom:** The player says: opening the game stops my music, or my Bluetooth headset sounds like a phone call.
- **Fix:** Choose the category deliberately: Ambient or Playback with MixWithOthers to let other audio continue; Playback without mixing to take over. If the game used PlayAndRecord for microphone input, deactivate and restart the session when leaving it so Bluetooth returns to the high-quality route.
- **Concrete settings & micro-insights:**
  - Apple guide: Playback interrupts other system audio when activated; MixWithOthers lets audio mix with other system audio.
  - SDL3 coreaudio: default Playback with MixWithOthers; SoloAmbient and Playback hints remove MixWithOthers; PlayAndRecord adds DefaultToSpeaker, AllowBluetoothA2DP and AllowAirPlay.
  - SDL3 coreaudio comment: moving out of PlayAndRecord while the session is active fails with InsufficientPriority, which would leave Bluetooth headsets on the hands-free profile, so the session is restarted around the change.
  - Apple guide (cached): mixable sessions are unlikely to have their preferred hardware sample rate or buffer settings honored.
  - Self-check: at startup log the session category and options; if the design says background music should continue, fail when the category is SoloAmbient or Playback without MixWithOthers; after microphone use ends, check the output route is not the Bluetooth hands-free port.
- **Trade-off:** Mixing with other audio is friendlier but can reduce control over hardware latency settings.
- **Sources:** [1](https://raw.githubusercontent.com/libsdl-org/SDL/main/src/audio/coreaudio/SDL_coreaudio.m) [2](https://developer.apple.com/library/content/documentation/Audio/Conceptual/AudioSessionProgrammingGuide/AudioSessionBasics/AudioSessionBasics.html) [3](https://developer.apple.com/library/archive/documentation/Audio/Conceptual/AudioSessionProgrammingGuide/OptimizingForDeviceHardware/OptimizingForDeviceHardware.html)
- **Linked challenges:** `pairs_with` `ch_ios_silent_switch_mutes_game_audio`: Category choice controls both silent-switch and mixing behavior.; `pairs_with` `ch_rhythm_latency_calibration`: Bluetooth routes add output latency.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.64.

### On Linux or Steam Deck the game's sound suddenly disappears after minutes of play and never comes back (`ch_steam_deck_pipewire_audio_cuts_out_silent`)
- **Symptom:** The player says: the music stopped in the middle of the game and never came back.
- **Fix:** Update SDL3 to a release containing the PipeWire fix (reported cherry-picked to release-3.4.x for 3.4.6), or as a user workaround switch the SDL backend to ALSA. Log audio device state so a silent dropout is detected.
- **Concrete settings & micro-insights:**
  - SDL issue 14916 (Terraria reports): sound lost after a few minutes on Linux; users found switching the SDL backend resolved it.
  - Reproduction on Steam Deck with Chasm: spamming the Steam overlay button led to 'GetDeviceBuf failed'; FAudio kept pushing buffers but SDL stopped sending audio to PipeWire, resulting in silence.
  - Cause: returning NULL from the PipeWire GetDeviceBuf marked the device disconnected; behavior changed during SDL3 development, and setting *buffer_size = 0 now means temporarily unavailable, try again later.
  - Self-check: during a long soak test on Linux, periodically check that the audio device is still active and that output buffers are being queued; fail if mixing continues but device writes stop.
- **Trade-off:** ALSA bypasses the PipeWire path but can change device sharing behavior.
- **Sources:** [1](https://gitmemories.com/libsdl-org/SDL/issues/14916)
- **Linked challenges:** `pairs_with` `ch_steam_deck_proton_compat_test_matrix`: Deck compatibility testing should include long audio soaks.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.7.

### Steam Deck audio crackles, pops or stutters after sleep, long uptime, or in demanding games (`ch_steam_deck_audio_crackle_after_suspend_or_load`)
- **Symptom:** The player says: the sound crackles on my Steam Deck, especially after it wakes up.
- **Fix:** Diagnose by trigger. If crackle starts after suspend and resume, a full restart cleared it for some users. If it appears after hours of uptime, restarting PipeWire cleared it temporarily. Try the listed per-game workarounds one at a time: another Proton version, or the launch option PULSE_LATENCY_MSEC=30 %command%.
- **Concrete settings & micro-insights:**
  - SteamOS issue 1974: crackling in demanding games after a SteamOS update; one user confirmed it reproduced by letting the handheld sleep and wake, and a full power down or restart resolved it.
  - Same thread: lowering the microphone volume to off fixed crackle for some users; one user heard crackle start as mic volume was raised.
  - Same thread list of workarounds: turn off Steam Recording, mute mic, turn off overlay, disable WiFi power management, try Proton Experimental or GE-Proton, add PULSE_LATENCY_MSEC=30 %command% (value 0 to 100).
  - SteamOS issue 926: intermittent crackle after long uptime, especially desktop mode; restarting pipewire and pipewire-pulse resolved it temporarily; several users said disabling WiFi power management in developer settings fixed it, others still heard it.
  - Self-check: run a Deck soak that suspends and resumes during gameplay while recording output audio or PipeWire xrun counters; fail if crackle or xruns appear after resume, and record which trigger preceded it.
- **Trade-off:** Larger pulse latency buffers can reduce crackle but add audio delay.
- **Sources:** [1](https://gitmemories.com/ValveSoftware/SteamOS/issues/1974) [2](https://gitmemories.com/ValveSoftware/SteamOS/issues/926)
- **Linked challenges:** `pairs_with` `ch_steam_deck_pipewire_audio_cuts_out_silent`: Deck PipeWire failures include silence and crackle.; `pairs_with` `ch_android_audio_crackling_glitches`: Crackle diagnosis by symptom applies across platforms.; `pairs_with` `ch_steam_deck_default_config_30fps_verified`: Steam Deck compatibility checks should include audio after suspend and under load.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.62.

### Proton games on Steam Deck play garbled or distorted audio on speakers and the headphone jack (`ch_steam_deck_proton_garbled_audio_pipewire_config`)
- **Symptom:** The player says: the game sounds garbled and robotic on the Deck speakers.
- **Fix:** Check wpctl status for the expected PipeWire filter chains. If they are missing, look for custom PipeWire config files and remove them, or restart wireplumber; a factory reset was mentioned as a last resort.
- **Concrete settings & micro-insights:**
  - SteamOS issue 1550: garbled audio in Proton games on SteamOS 3.6.x and 3.7.x; not present through USB headset or Bluetooth, present on built-in speakers and 3.5 mm headphones.
  - Valve staff: the reporter's PipeWire config had been edited somewhere and filter chains were missing compared with a healthy system.
  - Workaround from the reporter: systemctl restart --user wireplumber.service.
  - Self-check: on a Linux test device, capture wpctl status and fail if expected filter-chain nodes are absent while output is garbled; this separates system configuration from game bugs.
- **Trade-off:** System-level fixes are outside the game, so the bot should report them rather than change game audio code.
- **Sources:** [1](https://gitmemories.com/ValveSoftware/SteamOS/issues/1550)
- **Linked challenges:** `pairs_with` `ch_steam_deck_audio_crackle_after_suspend_or_load`: Deck audio problems can be system configuration rather than game code.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.6.

### Changing Godot's output latency setting does nothing, or the real latency differs from the value set (`ch_godot_output_latency_power_of_two_rounding`)
- **Symptom:** The creator says: I changed the audio latency setting and nothing changed.
- **Fix:** Read the effective latency with AudioServer.get_output_latency() instead of trusting the setting, and change the setting in steps large enough to cross a power-of-two boundary. Use the --audio-output-latency command line argument to test values without editing the project.
- **Concrete settings & micro-insights:**
  - ProjectSettings: audio/driver/output_latency default 15 ms; lower values lower latency at the cost of CPU and may crackle on slower hardware; the host may not provide the requested latency, so use AudioServer.get_output_latency() for the actual value.
  - PulseAudio, web and CoreAudio drivers compute buffer frames as closest_power_of_2(latency * mix_rate / 1000).
  - Math::closest_power_of_2 returns the nearer of the next and previous powers of two.
  - Computed buffer sizes at 44100 Hz: 10 ms and 15 ms both give 512 frames (11.61 ms); 20 ms and 30 ms both give 1024 frames (23.22 ms); 50 ms gives 2048 frames (46.44 ms).
  - AudioServer.get_output_latency can be expensive; do not call it every frame.
  - Self-check: log requested output_latency and AudioServer.get_output_latency() at startup; if a latency change does not change the effective value, compute the power-of-two mapping and choose the next distinct step.
- **Trade-off:** Larger buffers reduce crackle but add delay for action and rhythm sounds.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/ProjectSettings.xml) [2](https://raw.githubusercontent.com/godotengine/godot/master/drivers/pulseaudio/audio_driver_pulseaudio.cpp) [3](https://raw.githubusercontent.com/godotengine/godot/master/core/math/math_funcs_binary.h) [4](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/AudioServer.xml)
- **Linked challenges:** `pairs_with` `ch_input_to_sound_latency_measurement`: Measure actual latency rather than trusting settings.; `trades_off_against` `ch_godot_web_audio_crackle_output_latency`: Lower latency risks crackle.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.68.

### Godot audio latency settings behave differently on Android, web, iOS and macOS (`ch_godot_output_latency_platform_overrides`)
- **Symptom:** The creator says: the latency setting works on PC but does nothing on Android, or the web build sounds different.
- **Fix:** Check platform-specific overrides before tuning. On Android tune through the platform audio path instead. For web set audio/driver/output_latency.web. On iOS and macOS leave mix_rate alone and read AudioServer.get_mix_rate().
- **Concrete settings & micro-insights:**
  - ProjectSettings note: output_latency is ignored on Android.
  - ProjectSettings: audio/driver/output_latency.web default 50, a safer override for web to avoid audio issues especially on mobile devices.
  - ProjectSettings: mix_rate default 44100; on iOS and macOS mixing rate is determined by the audio driver and this value is ignored.
  - ProjectSettings: mix_rate.web default 0 means let the browser choose, since some browsers do not like forcing the mix rate.
  - Self-check: for each export preset, list audio driver settings that the target platform ignores, and verify effective latency and mix rate at runtime on that platform.
- **Trade-off:** Platform defaults favor stability over the lowest latency.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/ProjectSettings.xml)
- **Linked challenges:** `pairs_with` `ch_godot_output_latency_power_of_two_rounding`: Latency setting semantics differ by rounding and by platform.; `pairs_with` `ch_android_audio_backend_low_latency_path`: Android latency is governed by the backend path.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.6.

### A Godot game sounds fine in the editor but crackles or pops in the browser (`ch_godot_web_audio_crackle_output_latency`)
- **Symptom:** The player says: the browser version of the game pops and crackles.
- **Fix:** Raise audio/driver/output_latency.web in steps until crackle stops, test the exported build in the browser on the device that crackles, consider sample playback for plain sounds, and enable thread support only if the host sends cross-origin isolation headers.
- **Concrete settings & micro-insights:**
  - Godot default web output latency is 50 ms, versus 15 ms for other platforms.
  - Cotorano guide: crackle only when the screen is busy points to load; constant crackle even in an empty scene points to a setting such as mismatched sample rate or very low latency.
  - Cotorano guide: raise the web value in steps, for example by 20 to 30 ms, and stop at the lowest value that sounds clean.
  - Cotorano guide: sample playback in Godot 4.3 and later lets the browser mix plain sounds; it does not suit sounds that rely on bus effects or generated audio.
  - Cotorano guide: lower the master bus volume to rule out clipping, which sounds like crackle on loud moments.
  - Self-check: run the web export in headless Chrome and Firefox, record frame times during busy scenes, and flag crackle risk when frame time spikes exceed the effective audio buffer duration; compare against an audio-only scene.
- **Trade-off:** Higher web latency reduces crackle but delays sounds, which matters for rhythm games.
- **Sources:** [1](https://bgm.cotorano.com/blog/godot-4-web-export-audio-crackle-threads/) [2](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/ProjectSettings.xml) [3](https://raw.githubusercontent.com/godotengine/godot/master/platform/web/audio_driver_web.cpp)
- **Linked challenges:** `pairs_with` `ch_godot_web_export_threads`: Thread support changes web audio mixing behavior.; `pairs_with` `ch_sfx_mix_control`: Clipping can sound like crackle.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.52.

### Godot audio sync on Linux is off because the reported output latency does not match the buffer (`ch_godot_linux_pulseaudio_latency_reporting`)
- **Symptom:** The developer says: rhythm or beat visuals are slightly off on Linux.
- **Fix:** Use the latency Godot reports at runtime for sync compensation, and verify with a recording on Linux rather than assuming the requested output latency.
- **Concrete settings & micro-insights:**
  - PulseAudio driver comment: PulseAudio defaults to 4 fragments, which means the actual latency is tlength / fragments; PulseAudio has no way to get the fragments number so it is hardcoded to the default of 4.
  - PulseAudio driver sets tlength = pa_buffer_size * sizeof(int16_t) * fragments, with PA_STREAM_ADJUST_LATENCY.
  - PulseAudio get_latency returns pa_stream_get_latency in microseconds, treating negative latency as 0.
  - Godot sync docs: compensate playback position with get_time_since_last_mix() minus get_output_latency().
  - Self-check: on Linux, compare requested output latency, the verbose driver log 'calculated output latency', and AudioServer.get_output_latency(); flag large differences for beat-sync calibration.
- **Trade-off:** Latency compensation improves sync but depends on driver reporting accuracy.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot/master/drivers/pulseaudio/audio_driver_pulseaudio.cpp) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/audio/sync_with_audio.rst)
- **Linked challenges:** `pairs_with` `ch_godot_beat_sync_clock_choice`: Beat sync depends on correct output latency compensation.; `pairs_with` `ch_godot_output_latency_power_of_two_rounding`: Both concern the difference between requested and effective latency.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.66.

### Godot on Linux uses the PulseAudio path through PipeWire, and a native PipeWire driver may not be selected automatically (`ch_godot_pipewire_driver_selection`)
- **Symptom:** The developer says: I enabled the new audio driver but the game still uses the old one.
- **Fix:** To test the native PipeWire driver, set audio/driver/driver to PipeWire or pass --audio-driver PipeWire, and confirm the driver in logs. Keep PulseAudio as fallback on systems without PipeWire 1.0 or later.
- **Concrete settings & micro-insights:**
  - PR description: expects PipeWire 1.0.0 or higher; minimum distros include Debian 13, Fedora 38, Ubuntu 24.04 LTS.
  - PR description: the new PipeWire audio driver does not take precedence over the existing PulseAudio driver; change audio/driver/driver to PipeWire or use --audio-driver PipeWire.
  - PR comment: failed pw_context_connect falls back with print_verbose instead of an error when the socket is not accessible.
  - Proposal motivation cited in comments: lacking audio input in ALSA, and too much latency in PulseAudio.
  - Self-check: at startup log the active audio driver name and fail a latency-sensitive Linux build if it differs from the intended driver.
- **Trade-off:** A native driver may reduce latency but adds a version requirement and fallback path.
- **Sources:** [1](https://gitmemories.com/godotengine/godot/issues/111056)
- **Linked challenges:** `pairs_with` `ch_godot_linux_pulseaudio_latency_reporting`: Driver choice affects latency reporting on Linux.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.64.

### Godot audio crackled on Windows because the driver computed free space from the wrong buffer size (`ch_godot_windows_crackling_wasapi_buffer_size`)
- **Symptom:** The player says: the sound crackles and pops on Windows.
- **Fix:** Use a Godot version that includes the WASAPI buffer size fix, and if crackle persists, raise output latency and check for CPU spikes.
- **Concrete settings & micro-insights:**
  - PR 89283 patch: reads buffer_size with GetBufferSize and computes write_frames = MIN(buffer_size - cur_frames, avail_frames) instead of MIN(buffer_frames - cur_frames, avail_frames).
  - PR comment (search excerpt): described as a fix for crackling that plagued Godot users and players for months.
  - Self-check: record game audio output on Windows for a few minutes under load and detect clicks by sample discontinuities; if crackle appears only on older engine versions, check whether the WASAPI fix is included.
- **Trade-off:** Engine upgrades fix driver bugs but can introduce other changes.
- **Sources:** [1](https://patch-diff.githubusercontent.com/raw/godotengine/godot/pull/89283.patch)
- **Linked challenges:** `pairs_with` `ch_godot_output_latency_power_of_two_rounding`: Buffer sizing affects crackle and latency.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.6.

### Game audio stops or changes after plugging in headphones, a USB headset or an HDMI display (`ch_unity_audio_stops_after_output_device_change`)
- **Symptom:** The player says: I plugged in my headphones and the game went silent.
- **Fix:** Subscribe to AudioSettings.OnAudioConfigurationChanged, and when deviceWasChanged is true, call AudioSettings.Reset with the current configuration and restart looping music and ambience that stopped.
- **Concrete settings & micro-insights:**
  - Unity docs: settings change when AudioSettings.Reset is used, but external factors can also change them, such as the OS control panel changing sample rate or the user changing the default output device by plugging in an HDMI monitor or USB headset.
  - Unity example: if deviceWasChanged, get the configuration, set dspBufferSize to 512, call AudioSettings.Reset(config), log failure, and play the AudioSource again.
  - Self-check: simulate or trigger an output device change during play, and assert that looping music is playing again within a short time after OnAudioConfigurationChanged fires.
- **Trade-off:** Resetting audio can cause a brief gap while playback restarts.
- **Sources:** [1](https://docs.unity3d.com/ScriptReference/AudioSettings.OnAudioConfigurationChanged.html)
- **Linked challenges:** `pairs_with` `ch_unity_audio_clip_first_play_stall`: Unity audio lifecycle issues include loading and device changes.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.55.

### Wave 6 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Effekseer is MIT; its texture and effect data is CC-0 and almost all contributed samples are CC-0, so record provenance per sample.
- EffekseerForGodot4 releases are tied to Godot minor versions (1.80.2 needs Godot 4.6); mismatches show as native class not found or extension load errors. Effect sounds were silent in 1.70e.8 and fixed in 1.70e.9.
- Unity URP needs the Effekseer renderer feature and HDRP a CustomPassVolume with EffekseerRendererHDRP; web runtimes fail from file://.
- Intertidal tiers: Lite 0.45 M liquid particles at 1/60 s steps, Low 0.8 M, Medium 1.9 M, High 3.7 M, Ultra 6.0 M; phones start on Lite. Pacing shrinks the picture first (0.75 to 0.34), then drops to 30 pictures per second, then slows motion.
- Clear trails after teleports: Unity TrailRenderer.Clear, Godot Trail3D.clear, Roblox Trail:Clear. Godot Trail3D Unit tiling stretches with length; Length tiling does not.
- Godot decals: Mobile and Compatibility allow 8 decals per mesh resource; Compatibility renders at most 64 decals per view by default.
- Godot rounds output latency to the closest power-of-two frame count; output_latency is ignored on Android; web default is 50 ms.
- Godot iOS session category defaults to Ambient, which the Ring/Silent switch silences; use Playback to be heard in silent mode.
- Steam Deck audio loss through SDL3 PipeWire came from treating a temporary buffer failure as disconnect; crackle after suspend often clears on full restart.

### Wave 7 challenge nodes (31)

Merged from the Wave 7 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A sound that is started again every frame never gets past its first instant, so it is silent or only a click (`fm_sound_restarted_every_frame_inaudible`)
- **Symptom:** I press the button or start walking and there is no sound, even though the sound works when I test it on its own.
- **Failure class:** audio_vfx
- **Root cause:** Starting playback resets the playhead to the beginning, so a start call repeated every frame keeps the sound inside its first few milliseconds and nothing audible comes out.
- **Fix:** Trigger playback once when the state changes, not every frame: only call play when the sound is not already playing, or control a looping sound with pause/resume (Godot stream_paused) instead of repeated play calls.
- **Signals:** THREE.Audio: Audio is Already Playing; sound restarts from the beginning every frame; Calling Play repeatedly will cause the clip to constantly restart
  - Variant (godot): Call play() only on the transition into the state, or set stream_paused true/false to pause and resume a loop.
  - Variant (unity): Do not call AudioSource.Play() from Update while the source is playing; check isPlaying first or use Pause/UnPause for loops.
  - Variant (threejs): Check audio.isPlaying before calling play().
- **Self-check (runtime):** Instrument or wrap play calls and log the playback position just before each start; run a playthrough that triggers each looping or held sound. Pass when: No sound is started again while it is already playing and its position is still near zero, and no 'Audio is Already Playing' message appears.
- **Concrete settings & micro-insights:**
  - Godot 4.4 solved thread: a walking loop 'receives start every process tick, so it starts playing from the beginning continuously, resulting in no sound at all', while it kept playing after movement stopped; fix was to drive RunSound.stream_paused from the movement state.
  - Godot 4.6 solved thread: one sound was 'being played every frame causing it to never be heard' in a Windows export, while the editor and Linux build happened to still be audible.
  - Unity troubleshooting page: 'Calling Play repeatedly will cause the clip to constantly restart. This may appear as silence.'
  - Three.js solved thread: calling play on a sound that is already playing logs 'THREE.Audio: Audio is Already Playing'; guard with the isPlaying property.
- **Trade-off:** Guarding with is-playing keeps loops continuous, but one-shot sounds that must retrigger (rapid fire) need a fresh voice or a polyphony slot instead of a guard.
- **Sources:** [1](https://forum.godotengine.org/t/how-do-i-add-sound-to-walking/137598.json) [2](https://forum.godotengine.org/t/sound-plays-on-linux-export-but-silent-on-windows-export/139237.json) [3](https://unity.huh.how/audio/silence) [4](https://discourse.threejs.org/t/three-js-error-audio-is-already-playing/70761.json)
- **Linked challenges:** `same_root_cause` `fm_looping_music_restarted_by_stream_reassign`: Both restart playback from the beginning unintentionally.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### A sound never plays because the object or scene that owns its player is destroyed right after starting it (`fm_sound_cut_off_when_owner_or_scene_freed`)
- **Symptom:** When the enemy dies, the coin is collected, or I press the button that goes to the next level, the sound that should play is missing.
- **Failure class:** audio_vfx
- **Root cause:** A sound player is owned by the node tree it sits in, so freeing that object or unloading its scene destroys the player and stops the sound it just started.
- **Fix:** Play short sounds that outlive their source from a persistent audio manager outside the object or scene being freed, or wait for the sound to finish before freeing or changing scene.
- **Signals:** sound stops when queue_free is called; sound does not play before scene change
  - Variant (godot): Move one-shot sounds to an autoload SoundManager; register the manager scene under Project Settings > Autoload.
  - Variant (unity): Play the clip from a persistent object (for example AudioSource.PlayClipAtPoint or a DontDestroyOnLoad manager) instead of a source on the object being destroyed.
- **Self-check (static):** Find every play call followed in the same function or frame by freeing the player, its owner, or changing scene; check that the player is under a persistent node. Pass when: Every sound started just before its owner is freed or the scene changes is played by a player that survives that free.
- **Concrete settings & micro-insights:**
  - Godot 4 solved thread: the death sound did not play because queue_free() on the mob also removed its child AudioStreamPlayer2D; accepted fix was a global autoload SoundManager scene registered in Project Settings > Autoload.
  - Godot 4 solved thread: a button played a sound and then changed scene, and change_scene_to_file 'clears everything in the scene tree root node', destroying the player as it started; accepted answer was an autoload AudioManager or keeping a persistent parent scene.
  - Unity troubleshooting page: 'Check that the source isn't being destroyed, as this will also stop the audio being played.'
- **Trade-off:** A persistent manager keeps sounds alive but must itself route to the right buses and clean up finished one-shot players.
- **Sources:** [1](https://forum.godotengine.org/t/no-sound-is-being-played-when-a-mob-dies/58267.json) [2](https://forum.godotengine.org/t/why-is-the-sound-not-playing/68607.json) [3](https://unity.huh.how/audio/silence)
- **Linked challenges:** `pairs_with` `fm_global_sounds_stack_on_scene_restart`: Decide which sounds belong to a scene and which outlive it.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.65.

### A sound plays on a player that is not in the scene or has no audio assigned, so nothing is heard and often no error appears (`fm_audio_player_not_in_tree_or_stream_unassigned`)
- **Symptom:** The code says it played the sound, the log shows the action happened, but nothing is heard.
- **Failure class:** audio_vfx
- **Root cause:** Playback needs a player that is part of the running scene and has audio data assigned; a detached player or an empty stream accepts play without producing sound.
- **Fix:** Use the player node that is in the scene instead of creating a detached one, add any player created in code to the tree, and make sure its stream or clip is assigned before play.
- **Signals:** AudioStreamPlayer does not work; audio clip not assigned
  - Variant (godot): Reference the child player with @onready and assign stream in _ready(); do not create a second player in _init().
- **Self-check (static):** Scan scenes and scripts for audio players with no stream or clip, and for players created in code that are never added to the tree or that overwrite a scene reference. Pass when: Every player that is played is in the scene tree and has audio assigned.
- **Concrete settings & micro-insights:**
  - Godot 4.5.1 solved thread: _init() created a new AudioStreamPlayer2D and set its stream, then @onready reassigned the variable to the child player whose stream was never set, so play() ran on a player with no stream; fix was to remove the extra creation and set the stream in _ready().
  - Godot AudioStreamPlayer docs: 'If left empty, the AudioStreamPlayer does not work.'
  - Unity troubleshooting page: 'Make sure that the Audio Clip is actually assigned to the Audio Source.'
- **Trade-off:** Creating players in code is fine for pooled one-shots, but each must be added to the tree and given its clip.
- **Sources:** [1](https://forum.godotengine.org/t/audiostreamplayer2d-stop-playing-sound-after-moving-it/126024.json) [2](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/AudioStreamPlayer.xml) [3](https://unity.huh.how/audio/silence)
- **Linked challenges:** `pairs_with` `fm_audio_output_path_not_connected`: Trace silent audio from the player through to the output.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### A positional sound plays but is silent because the listener is missing, duplicated, not current, or outside the audible range (`fm_positional_sound_inaudible_listener_or_range`)
- **Symptom:** The sound effect works in the editor preview, but in the game I cannot hear it unless I stand somewhere, or I never hear it.
- **Failure class:** audio_vfx
- **Root cause:** A positional sound's loudness is computed from the listener's position and the attenuation curve, so a missing, inactive or distant listener drives the computed volume to zero without any error.
- **Fix:** Ensure exactly one listener is active and current, place it where the player hears from (usually the camera), and set min/max distances so gameplay positions fall inside the audible range; switch to a non-positional player for sounds that must always be heard.
- **Signals:** There are no audio listeners in this scene; Multiple SpatialListeners found.; Spatial AudioPlayer with no GlobalTransform component. Using zero.
  - Variant (unity): Keep one AudioListener (usually on the main camera); test by setting Spatial Blend to 2D; raise Min Distance or change rolloff if the listener sits outside the audible sphere.
  - Variant (godot): Call make_current() on the AudioListener3D or AudioListener2D that should hear; keep max_distance at 0 for unlimited range or large enough for the level.
  - Variant (bevy): Spawn exactly one SpatialListener with a Transform; give spatial AudioPlayers a Transform/GlobalTransform.
  - Variant (roblox): Set AudioListener Location to Camera or Character (or create and wire a listener yourself) and wire the listener to an AudioDeviceOutput.
- **Self-check (runtime):** Count active listeners in the running scene; for each positional sound, compare listener distance with its max distance during a playthrough and log sounds whose computed volume is zero while playing. Pass when: Exactly one listener is active, and every positional sound that should be heard is within its audible range of it.
- **Concrete settings & micro-insights:**
  - Unity troubleshooting page: there must be an AudioListener and Play Mode should show a single t:AudioListener result; multiple listeners cause other issues. Setting Spatial Blend to 2D shows whether the listener is outside the source's Min/Max Distance spheres; default 3D falloff is Logarithmic, and increasing Min Distance can help.
  - Godot AudioStreamPlayer3D docs: audio is heard from the camera by default, or from an AudioListener3D after calling make_current() on it; max_distance only has an effect when greater than 0.0. AudioStreamPlayer2D is heard from the screen center unless an AudioListener2D is made current.
  - Bevy audio source: 'Only one entity with a SpatialListener should be present at any given time'; with several it warns 'Multiple SpatialListeners found.' and uses the first; a spatial player without GlobalTransform warns 'Spatial AudioPlayer with no GlobalTransform component. Using zero.'
  - Roblox audio objects docs: 3D audio needs an AudioListener wired to an AudioDeviceOutput; ListenerLocation None does not create a listener, while Character or Camera creates one and an AudioDeviceOutput under SoundService at runtime.
- **Trade-off:** Wider ranges make sounds audible further away but weaken positional cues.
- **Sources:** [1](https://unity.huh.how/audio/silence) [2](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/AudioStreamPlayer3D.xml) [3](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/AudioStreamPlayer2D.xml) [4](https://raw.githubusercontent.com/bevyengine/bevy/main/crates/bevy_audio/src/audio_output.rs) [5](https://raw.githubusercontent.com/bevyengine/bevy/main/crates/bevy_audio/src/audio.rs) [6](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/audio/objects.md)
- **Linked challenges:** `pairs_with` `ch_roblox_sound_rolloff_pop`: Rolloff settings decide where positional sounds fade out.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### A sound is playing inside the engine but never reaches the speakers because its path to the output is broken (`fm_audio_output_path_not_connected`)
- **Symptom:** The sound looks like it is playing, but nothing comes out of the speakers.
- **Failure class:** audio_vfx
- **Root cause:** Audio only reaches the speakers through a complete chain from source to output; a missing link or missing device leaves playback running internally with no audible result.
- **Fix:** Trace each sound from its source to the output: connect every required link (wires, output device) and treat a missing-output-device warning as the cause of silence.
- **Signals:** No audio device found.
  - Variant (roblox): Wire AudioPlayer to AudioDeviceOutput for 2D, or AudioPlayer to AudioEmitter and AudioListener to AudioDeviceOutput for 3D.
  - Variant (bevy): Check the log for 'No audio device found.' on headless or device-less machines before debugging game code.
- **Self-check (static):** For graph-based audio, walk wires from every AudioPlayer and check it reaches an AudioDeviceOutput (directly or through emitter and listener); scan startup logs for missing-device warnings. Pass when: Every playing source has a complete path to an output device, and no missing-device warning is logged.
- **Concrete settings & micro-insights:**
  - Roblox audio objects docs: 2D audio needs an AudioPlayer, a Wire and an AudioDeviceOutput; the Wire's SourceInstance points at the player and TargetInstance at the output. 3D audio needs two wires: player to emitter, and listener to output device.
  - Bevy audio output source: the output stream is opened once at startup with open_default_sink, and failure logs 'No audio device found.' and leaves the stream empty.
- **Trade-off:** Explicit graphs are flexible for effects and mixing but add links that can be left unconnected.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/audio/objects.md) [2](https://raw.githubusercontent.com/bevyengine/bevy/main/crates/bevy_audio/src/audio_output.rs)
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### A positional sound does not follow its object or loses its spatial settings after cloning, so it is heard at the wrong volume or place (`fm_spatial_sound_follow_or_clone_loses_spatial_settings`)
- **Symptom:** The sound stays loud wherever I go, or a copied sound plays the same everywhere instead of coming from its object.
- **Failure class:** audio_vfx
- **Root cause:** Positional audio depends on per-instance spatial state and on tracking the attached node's transform; if the engine skips non-mesh nodes or does not copy spatial state into clones, the sound stops following its source.
- **Fix:** Update to an engine version containing the fix; otherwise attach positional sounds to meshes rather than plain transform nodes, and enable spatial sound on the source before cloning it.
- **Signals:** cloned sound ignores spatialSound; sound does not follow TransformNode
- **Self-check (runtime):** Move each positional sound's attached node away from the listener and check the sound gets quieter; repeat for cloned sounds. Pass when: Every positional sound, including clones, changes volume as its attached node moves relative to the listener.
- **Concrete settings & micro-insights:**
  - Babylon.js solved thread (May 2020): moving a TransformNode attached to a Sound did not change attenuation, while a Mesh worked; the update handler returned early when the node had no getBoundingInfo; fixed by a pull request allowing TransformNode sources.
  - Babylon.js solved thread (2022): after cloning, settings such as spatialSound and maxRange were not initialized; workaround was to set the source sound spatial before cloning; fixed by pull request 12062 'fix an issue after cloning a sound'.
- **Trade-off:** Cloning shares audio data cheaply, but cloned instances must be checked for copied spatial settings.
- **Sources:** [1](https://forum.babylonjs.com/t/spatial-sound-sound-does-not-follow-a-transformnode-but-a-mesh/10717.json) [2](https://forum.babylonjs.com/t/cloned-sounds-dont-respect-any-sound-settings/28012.json)
- **Linked challenges:** `pairs_with` `fm_positional_sound_inaudible_listener_or_range`: Check positional sound placement and range together.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.55.

### Background music starts over every time a scene loads because the persistent player is given its stream again (`fm_looping_music_restarted_by_stream_reassign`)
- **Symptom:** The music jumps back to the beginning every time I go to a new area or restart.
- **Failure class:** audio_vfx
- **Root cause:** Assigning a new stream to a player stops current playback, so re-assigning the same track on each scene entry restarts the music from the beginning.
- **Fix:** Keep one persistent music player and make its play function idempotent: if the requested track is already playing, return without assigning the stream or calling play.
- **Signals:** music restarts after scene change; music starts from the beginning after reloading the scene
  - Variant (godot): Guard stream assignment: if stream == requested: return; otherwise assign and play.
- **Self-check (runtime):** Start the music, record its playback position, change scenes twice, and compare the position after each change. Pass when: The playback position keeps advancing across scene changes when the same track should continue.
- **Concrete settings & micro-insights:**
  - Godot AudioStreamPlayer docs: 'Setting this property stops all currently playing sounds.'
  - Godot 4.3 solved thread: music restarted from the beginning after reloading the scene because the level called stream_music() which reloaded the stream each time; accepted fix: only load and assign the stream if the music is not playing.
  - Godot 4.7 solved thread: a global MusicControl skipped reassignment with 'if stream == music: return' before setting the stream and playing.
- **Trade-off:** Skipping reassignment keeps playback continuous, but intentional track changes must still compare the requested track.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/AudioStreamPlayer.xml) [2](https://forum.godotengine.org/t/need-help-with-singleton/92427.json) [3](https://forum.godotengine.org/t/changing-global-music-volume/141760.json)
- **Linked challenges:** `same_root_cause` `fm_global_sounds_stack_on_scene_restart`: Both come from scene entry re-running music start logic.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.65.

### Background music plays over itself after a scene restart or when returning to a menu, because sounds outlive the scene and are added again (`fm_global_sounds_stack_on_scene_restart`)
- **Symptom:** After I die and restart, or go back to the menu, the music plays twice on top of itself and gets louder.
- **Failure class:** audio_vfx
- **Root cause:** When the sound manager keeps sounds alive beyond the scene that started them, re-running the scene's start code creates additional playing instances of the same track.
- **Fix:** Treat music as a single global instance: before starting it, look up the existing sound by key and only play it if it is not already playing; remove scene-owned sounds before restarting a scene.
- **Signals:** music duplicates every time scene.restart() is called; background music playing over itself
  - Variant (phaser): Keep a reference to the music sound, or use sound.get() to find it; play only if not already playing; call sound.removeAll() or remove the sound before scene.restart().
- **Self-check (runtime):** Restart the gameplay scene and revisit the menu three times, then count playing instances of the music key in the sound manager. Pass when: At most one instance of each music track is playing after repeated restarts and revisits.
- **Concrete settings & micro-insights:**
  - Phaser forum thread: with scene.restart() the music duplicated on every restart; answer: 'Sounds are global so not affected by scene shutdown. Remove the sound before restarting or do this.sound.removeAll().'
  - Phaser solved thread: background music triggered in the start menu's create replayed over itself after leaving and revisiting menus, because each visit added a new instance.
  - Unity: a DontDestroyOnLoad music manager placed in a scene is duplicated when that scene reloads (existing node on duplicate persistent managers).
- **Trade-off:** A single global music instance needs explicit crossfades when tracks change.
- **Sources:** [1](https://phaser.discourse.group/t/sound-duplicates-in-one-scene-when-using-scene-restart/8720.json) [2](https://phaser.discourse.group/t/audio-background-music-playing-over-itself/3386.json)
- **Linked challenges:** `same_root_cause` `ch_unity_dontdestroyonload_duplicate_managers`: Unity duplicate persistent music managers are the same stacking mechanism.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.6.

### A volume slider or mute button changes some sounds but not others, because those sounds are not routed to the bus or group it controls (`fm_volume_control_misses_unrouted_sounds`)
- **Symptom:** The music slider does nothing, or muting sound effects still leaves some sounds playing.
- **Failure class:** audio_vfx
- **Root cause:** A category volume control only scales sounds routed through that category, so any sound left on the default output ignores the control without any error.
- **Fix:** Route every sound to its intended bus or group explicitly, check that each named bus exists, and make volume controls act on the bus the sounds actually use.
- **Signals:** volume slider does nothing for music; sound falls back to Master
  - Variant (godot): Autoload the music scene (.tscn) rather than the script; set each player's bus; after renaming a bus update players; set GUI Theme Bus for UI sounds.
  - Variant (roblox): Assign each Sound's SoundGroup property to its group instead of parenting it under the group.
- **Self-check (static):** List every audio player and its bus or group; compare each bus name with the loaded bus layout; for each volume control, mute its bus and measure whether every sound of that category goes silent. Pass when: Every sound is routed to the bus or group its category control changes, and muting a category silences all of its sounds.
- **Concrete settings & micro-insights:**
  - Godot 4.7 solved thread: the sound slider worked but the music slider did nothing; the music was autoloaded as a script, which 'will not include any of your scene information, instead creating a default AudioStreamPlayer which targets the Master bus'; fix was to autoload the scene instead.
  - Godot audio bus docs: stream players identify buses by name; 'if a bus is renamed, the reference will be lost and the Stream Player will output to Master'. Sounds from Control theme items go through Master by default unless Audio > Buses > GUI Theme Bus is set.
  - Godot AudioStreamPlayer docs: no validation is performed when setting the bus, because bus layouts might load later; at runtime an unresolved bus name falls back to Master.
  - Roblox sound groups docs: SoundGroups do not use parent-child behavior; each Sound must be assigned through its SoundGroup property regardless of where it sits.
- **Trade-off:** Falling back to Master keeps sound audible when routing is wrong, which hides the mistake until a volume control is used.
- **Sources:** [1](https://forum.godotengine.org/t/changing-global-music-volume/141760.json) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/audio/audio_buses.rst) [3](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/AudioStreamPlayer.xml) [4](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/sound/groups.md)
- **Linked challenges:** `same_root_cause` `ch_roblox_soundgroup_assignment_ducking`: Existing Roblox node covers the SoundGroup property rule; this node generalizes routing misses across engines.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.65.

### A volume slider barely changes loudness or jumps, because a linear 0-1 or 0-100 slider value is written straight into a decibel volume (`fm_linear_slider_written_directly_to_decibel_volume`)
- **Symptom:** I drag the volume slider down and the sound hardly gets quieter until the very end.
- **Failure class:** audio_vfx
- **Root cause:** Decibel volume is logarithmic while slider input is linear, so passing the slider value straight through compresses most audible change into a small part of the slider.
- **Fix:** Convert slider values from linear amplitude to decibels before setting bus volume, and treat slider zero as mute (about -80 dB).
- **Signals:** volume slider barely changes volume; sliders do nothing
  - Variant (godot): AudioServer.set_bus_volume_db(idx, linear_to_db(value)) with slider value in 0..1; return -80 dB when value is 0.
  - Variant (unity): AudioMixer exposed volume parameters are in dB (documented slider range -80 to 20 dB); convert the linear slider with Mathf.Log10(value) * 20 before SetFloat.
- **Self-check (runtime):** Set each volume slider to 100%, 50% and 0%, and read back the bus volume in dB after each change. Pass when: 50% gives about -6 dB, 0% gives mute (about -80 dB or bus mute), and the bus volume changes monotonically.
- **Concrete settings & micro-insights:**
  - Godot solved thread (4.3): a slider 'barely' changed the music at first; the conversion '(value / 100.0) * 60 - 60' was not a decibel conversion; accepted fix used linear_to_db on a 0.0 to 1.0 value and returned -80.0 dB at zero.
  - Godot audio bus docs: the decibel scale is logarithmic; every 6 dB halves or doubles amplitude; sound is considered inaudible between -60 dB and -80 dB.
  - Godot thread on music sliders: sliders that passed the raw slider value to set_bus_volume_db did nothing useful while mute worked; the suggested fix converted with linear_to_db.
- **Trade-off:** A logarithmic mapping matches perception but needs care at zero, where linear_to_db is undefined or negative infinity.
- **Sources:** [1](https://forum.godotengine.org/t/volume-slider-acting-buggy-working-after-clicking-play-and-going-back/87865.json) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/audio/audio_buses.rst) [3](https://forum.godotengine.org/t/need-help-with-music-sliders-solved/99452.json)
- **Linked challenges:** `pairs_with` `fm_volume_control_misses_unrouted_sounds`: Verify both the routing and the value mapping of each volume control.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.6.

### A saved volume setting is not applied at startup, or mixer snapshots stop changing volume, because of when and how the exposed mixer parameter is set (`fm_mixer_exposed_parameter_set_too_early_or_locks_snapshots`)
- **Symptom:** The game starts loud even though I turned the volume down last time, or the pause menu no longer muffles the music.
- **Failure class:** audio_vfx
- **Root cause:** An exposed mixer parameter is owned either by snapshots or by script; setting it from script takes ownership, and setting it before the mixer is ready can silently fail.
- **Fix:** Call SetFloat in Start or later, verify it returns true, and keep snapshot-controlled parameters separate from script-controlled ones.
- **Signals:** SetFloat returns false; Snapshots don't work for exposed parameters after using SetFloat
- **Self-check (runtime):** Save a non-default volume, restart play, and read back the exposed parameter with GetFloat; trigger each snapshot transition and check snapshot-controlled groups change. Pass when: Saved volumes are applied after startup, SetFloat returns true, and snapshot transitions still change the groups they control.
- **Concrete settings & micro-insights:**
  - Unity AudioMixer.SetFloat docs: do not call it in Awake, OnEnable or RuntimeInitializeLoadType.AfterSceneLoad because it can result in unexpected behavior; call it in Start or later. It returns false if the exposed parameter was not found or snapshots are currently being edited.
  - Unity AudioMixer docs: once SetFloat is called, mixer snapshots no longer control the exposed parameter, and it can only be modified using SetFloat.
  - Unity issue tracker: 'Snapshots don't work for exposed parameters after using SetFloat', listed as reproducible in 6000.2.0a10, 6000.1.2f1, 6000.0.46f1 and 2022.3.62f1.
- **Trade-off:** Script control gives exact saved settings but takes the parameter away from snapshot transitions.
- **Sources:** [1](https://docs.unity3d.com/6000.7/Documentation/ScriptReference/Audio.AudioMixer.SetFloat.html) [2](https://docs.unity3d.com/6000.7/Documentation/ScriptReference/Audio.AudioMixer.html) [3](https://issuetracker.unity3d.com/issues/snapshots-dont-work-for-exposed-parameters-after-using-setfloat)
- **Linked challenges:** `pairs_with` `fm_volume_control_misses_unrouted_sounds`: Unity mixer parameters have their own timing and snapshot rules.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### Game audio stops, stays on the old device, or the game crashes when headphones are plugged in or unplugged or a Bluetooth or HDMI device changes (`fm_audio_output_device_lost_or_changed_no_recovery`)
- **Symptom:** I plugged in my headphones or they disconnected, and the game went silent, kept playing from the old device, or closed.
- **Failure class:** audio_vfx
- **Root cause:** An audio output stream is bound to one device; when that device disappears or the default changes, playback must be reopened on the new device, and engines that do not do this go silent or fail.
- **Fix:** Handle device changes explicitly: listen for the engine's device-change event and reset or restart audio, and test unplug and replug during play.
- **Signals:** Failed to reset AudioConfiguration after device change.; No audio device found.
  - Variant (unity): Subscribe to AudioSettings.OnAudioConfigurationChanged; if deviceWasChanged, reset with the current configuration and restart looping sources.
  - Variant (godot): Keep output_device at 'Default' so the driver follows the system default.
  - Variant (bevy): Treat device changes as unsupported at runtime unless tested; check logs for 'No audio device found.'
- **Self-check (runtime):** During an automated play session with music looping, switch or disable the default output device (where the platform allows), then check the game is still running and music is audible or advancing on the new device. Pass when: After each device change the game keeps running and looping audio resumes on the current output device.
- **Concrete settings & micro-insights:**
  - Unity AudioSettings.OnAudioConfigurationChanged docs: settings change when AudioSettings.Reset is used, but also from external factors such as the OS changing sample rate or the user changing the default output device by plugging in an HDMI monitor or USB headset; the example, when deviceWasChanged is true, sets dspBufferSize to 512, calls AudioSettings.Reset(config), logs 'Failed to reset AudioConfiguration after device change.' on failure, and plays the source again.
  - Godot Windows WASAPI driver source: it registers for default device change notifications (OnDefaultDeviceChanged sets default_output_device_changed) and keeps output_reinit_countdown and input_reinit_countdown to reinitialize devices.
- **Trade-off:** Resetting audio after a device change can cause a short gap, but avoids permanent silence.
- **Sources:** [1](https://docs.unity3d.com/ScriptReference/AudioSettings.OnAudioConfigurationChanged.html) [2](https://raw.githubusercontent.com/godotengine/godot/master/drivers/wasapi/audio_driver_wasapi.cpp) [3](https://raw.githubusercontent.com/bevyengine/bevy/main/crates/bevy_audio/src/audio_output.rs)
- **Linked challenges:** `same_root_cause` `ch_unity_audio_stops_after_output_device_change`: Existing Unity node covers the Unity recovery path; this node generalizes device-change recovery across engines.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.5.

### A 3D particle system simulates but draws nothing because no draw pass mesh is set (`fm_particle_draw_pass_mesh_missing`)
- **Symptom:** The effect is set to emit, but I cannot see any particles.
- **Failure class:** audio_vfx
- **Root cause:** Particle simulation and particle rendering are separate: simulation can run while there is no mesh to draw, so the effect is invisible without an error.
- **Fix:** Give every 3D particle system at least one draw pass mesh with a visible material.
- **Signals:** particles simulate but nothing renders; draw pass missing
- **Self-check (static):** For every GPUParticles3D, check that at least one draw pass has a mesh assigned. Pass when: Every 3D particle system has at least one draw pass mesh.
- **Concrete settings & micro-insights:**
  - Godot 3D particle tutorial: 'In order to render any particles, at least one draw pass needs to be defined'; set Draw Passes > Pass 1 to New QuadMesh. Up to 4 draw passes per system share the data computed by the process material.
  - Godot GPUParticles3D class docs describe draw passes as the meshes drawn at each pass index.
- **Trade-off:** More draw passes add visual layers at extra draw cost.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/3d/particles/creating_a_3d_particle_system.rst) [2](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/GPUParticles3D.xml)
- **Linked challenges:** `pairs_with` `fm_particle_texture_missing_or_without_alpha_draws_squares`: An effect needs both draw geometry and a transparent texture.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.6.

### Particles vanish or pop in and out when the emitter is near the edge of the screen, because the visibility bounds are too small (`fm_particle_visibility_bounds_cull_effect`)
- **Symptom:** The effect disappears suddenly when I move, or only shows when the emitter is in the middle of the screen.
- **Failure class:** audio_vfx
- **Root cause:** Culling tests a fixed box around the emitter, not the actual particles, so particles that travel beyond the box are hidden together with the system.
- **Fix:** Enlarge the particle visibility bounds to enclose all particle positions over their lifetime.
- **Signals:** particles suddenly appear/disappear when the node enters/exits the screen
- **Self-check (runtime):** Move the camera so each emitter is just off-screen while its particles still reach the screen, and capture frames to check the particles remain visible. Pass when: Particles stay visible whenever any of them should be on screen.
- **Concrete settings & micro-insights:**
  - Godot GPUParticles2D docs: visibility_rect defaults to Rect2(-100, -100, 200, 200) and decides the region that must be visible for the system to be active; 'Grow the rect if particles suddenly appear/disappear when the node enters/exits the screen.'
  - Godot GPUParticles3D docs: visibility_aabb can be grown via code or with the Particles > Generate AABB editor tool, and is overridden by custom_aabb if set.
- **Trade-off:** Larger bounds reduce culling savings slightly.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/GPUParticles2D.xml) [2](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/GPUParticles3D.xml)
- **Linked challenges:** `pairs_with` `ch_godot_cpu_gpu_particle_choice`: Existing node notes GPU bursts disappear outside a small visibility rectangle.; `pairs_with` `fm_skinned_mesh_disappears_stale_bounds`: Bounds that are smaller than the visible content cull it.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.55.

### A burst effect never shows on repeated triggers, or vanishes, because a one-shot emitter is restarted or re-enabled at the wrong time (`fm_one_shot_particles_restart_clears_or_fails_to_retrigger`)
- **Symptom:** The muzzle flash or hit spark shows the first time, then sometimes not at all, or disappears instantly.
- **Failure class:** audio_vfx
- **Root cause:** A one-shot emitter runs one emission cycle and will not start another until the cycle ends, while restarting it discards the particles already emitted.
- **Fix:** Retrigger one-shot bursts with restart(), do not call restart() while the burst should still be visible, and spawn a new instance for overlapping bursts.
- **Signals:** one_shot emitter does not restart; restart removes all spawned particles
- **Self-check (runtime):** Trigger each one-shot effect several times in a row at gameplay speed and capture frames after each trigger. Pass when: Every trigger produces visible particles.
- **Concrete settings & micro-insights:**
  - Godot GPUParticles3D docs: for one_shot emitters, setting emitting to true does not restart the emission cycle unless all active particles have finished; there may be a short period after the finished signal during which it still will not restart, so call restart() instead. restart() clears existing particles; the finished signal is only emitted by one_shot emitters.
  - Godot forum thread on gun sparks (unsolved): a reply noted that rays.restart() 'removes all spawned particles' and suggested emitting = true or spawning a particle scene per shot.
- **Trade-off:** restart() is immediate but cuts off any particles still visible from the previous burst.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/GPUParticles3D.xml) [2](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/GPUParticles2D.xml) [3](https://forum.godotengine.org/t/hello-i-made-some-particles-but-they-dont-appear-when-the-gun-shoots/105624.json)
- **Linked challenges:** `pairs_with` `fm_disabled_emitter_leaves_live_particles_or_never_stops`: Restarting and stopping an emitter are separate operations from enabling emission.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### Turning an effect off does not remove the particles already on screen, so it looks like the effect never stops (`fm_disabled_emitter_leaves_live_particles_or_never_stops`)
- **Symptom:** I turned the smoke off, but it keeps floating around for a long time.
- **Failure class:** audio_vfx
- **Root cause:** Emission state controls only the creation of new particles, so particles already alive continue until their own lifetime ends unless explicitly cleared.
- **Fix:** When an effect must stop immediately, clear existing particles as well as disabling emission; otherwise let them expire and keep lifetimes short.
- **Signals:** particles remain after emitter disabled
- **Self-check (runtime):** Disable each effect that should stop instantly, then check the particle count after the expected stop time. Pass when: Effects that must stop instantly have no live particles after being turned off.
- **Concrete settings & micro-insights:**
  - Roblox ParticleEmitter reference: setting Enabled to false stops further particles from spawning, but existing particles remain active until they expire; to clear all particles from a disabled emitter call Clear(), then optionally Emit().
  - Roblox particle emitters guide: particles have a maximum lifetime of 20 seconds and higher Lifetime values are capped at 20.
- **Trade-off:** Clearing removes particles instantly, which can look abrupt compared with letting them fade.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/ParticleEmitter.yaml) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/effects/particle-emitters.md)
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.55.

### A spawned hit or impact effect appears in the wrong place, moves with the weapon, or disappears with the object that spawned it (`fm_particle_effect_spawned_under_moving_or_freed_parent`)
- **Symptom:** The sparks appear somewhere else, follow the gun, or never show where the shot hit.
- **Failure class:** audio_vfx
- **Root cause:** A child node inherits its parent's transform and is freed with it, so an effect parented to a moving or soon-freed object is displaced or removed.
- **Fix:** Parent spawned effects to the scene root or an effects container, position them in world space after parenting, and free them on the finished signal or a timer.
- **Signals:** effect moves with weapon; impact particles not showing
- **Self-check (static):** Find instantiate/add_child pairs for effects and check the parent is not a moving weapon, projectile or object freed soon after; check global position is set after add_child. Pass when: Spawned effects are parented to a stable world node and positioned after entering the tree.
- **Concrete settings & micro-insights:**
  - Godot forum thread on gun sparks (unsolved): replies pointed out that add_child(spark) on the weapon makes the spark move relative to the weapon, and suggested adding it to the world or root; another reply noted restart() removes spawned particles.
  - Godot GPUParticles docs: the finished signal is emitted when all active particles finish processing, for one_shot emitters.
- **Trade-off:** World-parented effects need their own cleanup so they do not accumulate.
- **Sources:** [1](https://forum.godotengine.org/t/hello-i-made-some-particles-but-they-dont-appear-when-the-gun-shoots/105624.json) [2](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/GPUParticles3D.xml)
- **Linked challenges:** `pairs_with` `fm_effect_attached_to_posed_part_points_wrong_way`: Place and aim effects in world space when the parent moves or poses.
- **Evidence prior:** single practitioner report, validity 0.62, novelty 0.5.

### A particle system used as another system's sub-emitter stops emitting by itself (`fm_sub_emitter_target_no_longer_emits_on_its_own`)
- **Symptom:** One of my effects stopped appearing after I linked it to another effect.
- **Failure class:** audio_vfx
- **Root cause:** A sub-emitter is driven by its parent system's events, so the engine disables its own emission.
- **Fix:** Do not reuse a standalone emitter as a sub-emitter target; duplicate it for the sub-emitter role.
- **Signals:** sub emitter target stops emitting
- **Self-check (static):** List particle nodes referenced as a sub_emitter and check none of them is also expected to emit independently. Pass when: No standalone emitter is also a sub-emitter target.
- **Concrete settings & micro-insights:**
  - Godot GPUParticles2D docs: 'When sub_emitter is set, the target GPUParticles2D node will no longer emit particles on its own.'
- **Trade-off:** Sharing one system saves setup but couples its emission to the parent effect.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/GPUParticles2D.xml)
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.55.

### Particles appear as squares or black squares because the particle texture is missing or has no transparency (`fm_particle_texture_missing_or_without_alpha_draws_squares`)
- **Symptom:** My sparks and smoke look like little squares or black boxes instead of soft shapes.
- **Failure class:** audio_vfx
- **Root cause:** Each particle is drawn as a quad, and only the texture's alpha (or additive blending) hides the quad's corners, so a missing or opaque texture reveals squares.
- **Fix:** Assign a particle texture with an alpha channel; if the texture is grayscale on black, use additive blending or the engine's light-emission setting so the dark background disappears.
- **Signals:** particles render as squares; black squares around particles
- **Self-check (static):** For every particle emitter, check a texture is assigned and that the texture has an alpha channel or the material uses additive blending. Pass when: Every particle emitter has a texture whose transparent areas hide the quad.
- **Concrete settings & micro-insights:**
  - Godot GPUParticles2D docs: 'Particle texture. If null, particles will be squares with a size of 1x1 pixels.'
  - Babylon.js solved thread: particles became black squares because the particle texture had no transparency; with a transparent texture and multiply blend mode the shapes rendered correctly.
  - Roblox particle emitters guide: use .png with a transparent background; if the texture is grayscale with no alpha channel, try setting LightEmission to 1 to hide the darker regions.
- **Trade-off:** Additive blending hides black backgrounds but brightens overlapping particles.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/GPUParticles2D.xml) [2](https://forum.babylonjs.com/t/black-particles-particles-system/41581.json) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/effects/particle-emitters.md)
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.65.

### Transparent particles show dark or square edges and hide particles behind them because they write to the depth buffer (`fm_transparent_particles_write_depth_and_occlude`)
- **Symptom:** The particles have dark squares around them, and particles behind others disappear.
- **Failure class:** audio_vfx
- **Root cause:** Depth writes from the transparent parts of a quad mark those pixels as occupied, so particles drawn later behind them fail the depth test and the quad outline shows.
- **Fix:** Disable depth writing on transparent particle materials (keep depth testing on), and use alpha test if hard edges are acceptable.
- **Signals:** black squares around the particles; particles behind not rendered
- **Self-check (runtime):** Render a scene with overlapping transparent particles and capture a frame; check for rectangular outlines or missing particles behind others. Pass when: Overlapping transparent particles blend without rectangular outlines.
- **Concrete settings & micro-insights:**
  - Three.js solved thread: particles with a transparent texture showed black squares on a black background; accepted fix was setting depthWrite to false on the particle material; alphaTest 0.5 was also suggested. The reporter later confirmed depthWrite worked and explained that farther particles were not rendered where a particle was in front.
- **Trade-off:** Without depth writes, transparent particles rely on sorting, which can cause ordering artifacts.
- **Sources:** [1](https://discourse.threejs.org/t/very-weird-glitch-possibly-a-bug/44445.json)
- **Linked challenges:** `same_root_cause` `fm_particle_texture_missing_or_without_alpha_draws_squares`: Both show square particle quads, from different causes.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.65.

### Effects or materials turn pink or magenta because the shader they need is not available at runtime (`fm_material_shader_unavailable_renders_pink_error`)
- **Symptom:** The effects or objects turned bright pink.
- **Failure class:** audio_vfx
- **Root cause:** A material renders with a fallback error shader when its shader or compiled variant is missing for the running platform or graphics API.
- **Fix:** Make sure every material's shader and needed variants are included in the build or bundle for the target platform and graphics API.
- **Signals:** pink material; magenta shader
- **Versions:** Unity 6 and later; same causes apply to earlier versions
- **Self-check (build):** Build the player and any bundles for each target, run scenes with effects, and scan captured frames and logs for error-shader materials. Pass when: No material uses the error shader in any target build.
- **Concrete settings & micro-insights:**
  - Unity Support article (checked against Unity 6.0, 6.3 LTS and 6.6): shaders loaded from an AssetBundle render pink when the bundle was built with graphics settings different from the player; build for the same target platform and keep Always Included Shaders and Graphics APIs identical. Pink is Unity's error shader used when it cannot find a usable shader.
  - Existing node on shader stripping: a stripped variant may be replaced by a similar available variant, so the error shows as wrong rendering rather than pink.
- **Trade-off:** Including more shaders avoids pink materials but increases build size.
- **Sources:** [1](https://support.unity.com/hc/en-us/articles/208380753-Why-are-my-shaders-pink-or-magenta-when-loaded-from-an-AssetBundle)
- **Linked challenges:** `pairs_with` `ch_unity_shader_stripping_substitutes_similar_variant`: Stripping can substitute a similar variant instead of showing the error shader.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.45.

### Flat particles disappear or turn into thin lines when viewed from the side because they do not face the camera (`fm_flat_particles_edge_on_to_camera_invisible`)
- **Symptom:** The effect looks fine from the front, but from the side the particles vanish.
- **Failure class:** audio_vfx
- **Root cause:** A flat quad has no thickness, so when its plane is parallel to the view direction its projected area approaches zero.
- **Fix:** Make flat particles face the camera with a billboard orientation mode.
- **Signals:** particles invisible from the side
- **Self-check (runtime):** Orbit the camera around each flat particle effect and capture frames from several angles. Pass when: The effect stays visible from every viewing angle.
- **Concrete settings & micro-insights:**
  - bevy_hanabi issue 'Particles not visible from all angles' (opened Feb 2025): particles fully visible head-on became thin or invisible from the side; maintainer answer: use OrientModifier with OrientMode ParallelCameraDepthPlane or FaceCameraPosition, see the billboard example; reporter confirmed it worked.
- **Trade-off:** Billboarding costs a little per-particle work and changes how stretched particles look.
- **Sources:** [1](https://gitmemories.com/djeedai/bevy_hanabi/issues/422)
- **Linked challenges:** `pairs_with` `fm_particle_visibility_bounds_cull_effect`: View-dependent disappearance of particles.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.6.

### A particle effect shows on one graphics card but not another after its generated particle shader was edited (`fm_edited_generated_particle_shader_fails_on_some_gpus`)
- **Symptom:** The fire effect shows on my computer but not on my friend's.
- **Failure class:** audio_vfx
- **Root cause:** Generated particle shaders rely on code that some drivers need even when it looks unused, so trimming it can fail silently on those GPUs.
- **Fix:** Do not delete generated code from converted particle shaders; if an effect is missing only on some GPUs, restore the generated shader and compare.
- **Signals:** particles not showing on one pc
- **Versions:** Godot 4.4 to 4.6
- **Self-check (runtime):** Run effects on at least two GPU vendors or in a compatibility test pass and compare captured frames for missing effects. Pass when: Every effect renders on all tested GPUs.
- **Concrete settings & micro-insights:**
  - Godot forum solved thread (4.6, issue seen since 4.4): only the fire particle system was invisible on NVIDIA hardware while AMD rendered it, with no error in the editor; the cause found was removed parts of the generated particle shader (radial velocity and orbit velocity); adding them back fixed it on all tested machines.
- **Trade-off:** Keeping generated code is less tidy but portable across GPU drivers.
- **Sources:** [1](https://forum.godotengine.org/t/particles-not-showing-on-one-pc-but-are-another/132215.json)
- **Linked challenges:** `pairs_with` `fm_material_shader_unavailable_renders_pink_error`: Shader failures across GPUs and renderers.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.7.

### Third-party effect emitters ignore camera layer masks or follow their object one frame late (`fm_third_party_vfx_ignores_layer_or_lags_transform`)
- **Symptom:** The effect shows even when its layer is hidden, or it trails one frame behind the character holding it.
- **Failure class:** audio_vfx
- **Root cause:** A plugin renderer that is not integrated as a normal visual instance bypasses engine visibility rules such as layer masks, and updating its transform at the wrong time makes it lag behind its parent.
- **Fix:** Use an Effekseer plugin release that respects layer masks (1.70e.9 or later) and includes the transform timing fix (1.70e.4 or later), while matching the plugin to the engine version.
- **Signals:** effect ignores layer mask; effect lags one frame behind
- **Versions:** EffekseerForGodot4 before 1.70e.9 (layer mask); before 1.70e.4 (one-frame delay)
- **Self-check (static):** Read the installed Effekseer plugin version and compare it with 1.70e.9; hide the emitter's layer in the camera cull mask and capture a frame. Pass when: Effects disappear when their layer is hidden, and effects stay attached to moving parents without a visible lag.
- **Concrete settings & micro-insights:**
  - EffekseerForGodot4 release notes: 1.70e.9 changed the parent class of EffekseerEmitter3D from Node3D to VisualInstance3D, EffekseerEmitter3D now respects the Layer Mask, and EffekseerEmitter2D now respects the Visibility Layer.
  - EffekseerForGodot4 release notes: 1.70e.4 fixed a bug with a 1 frame delay in transform updates and a 3D reverse rotation bug; 1.70e.5 and 1.70e.10 fixed rendering or material shader errors involving custom data.
  - Existing node: plugin releases are tied to engine minor versions (1.80.2 needs Godot 4.6).
- **Trade-off:** Updating the plugin can require a newer engine version.
- **Sources:** [1](https://effekseer.github.io/Help_Godot/v4/en/history.html)
- **Linked challenges:** `pairs_with` `ch_effekseer_plugin_engine_version_mismatch`: Plugin release choice also decides engine compatibility.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### Slow motion leaves sounds at normal speed, or changes their pitch unexpectedly, because engines differ in whether time scale affects audio (`fm_time_scale_audio_pitch_coupling_differs_by_engine`)
- **Symptom:** In slow motion the music and sounds keep normal speed, or they slow down when they should not.
- **Failure class:** audio_vfx
- **Root cause:** Simulation time scale and audio playback rate are separate clocks in some engines, so changing one does not change the other unless the game links them.
- **Fix:** Decide whether audio should follow slow motion; set the engine's audio speed control explicitly together with the time scale, and restore both afterwards.
- **Signals:** slow motion audio not slowed; audio pitch changes in slow motion
- **Self-check (runtime):** Enter slow motion in an automated run and measure audio playback rate or pitch for music and effects against the intended behavior, then exit and check both return to normal. Pass when: Audio speed during slow motion matches the intended behavior, and both time scale and audio speed are restored afterwards.
- **Concrete settings & micro-insights:**
  - Godot Engine docs: time_scale 'does not affect audio playback speed. Use AudioServer.playback_speed_scale to adjust audio playback speed independently of Engine.time_scale.'
  - Godot AudioServer docs: playback_speed_scale scales the rate at which audio is played; 0.5 plays at half speed.
  - Godot forum tip: a slow-motion helper sets Engine.time_scale and AudioServer.playback_speed_scale together and restores both to 1.0.
- **Trade-off:** Slowing audio pitch sells slow motion but can make music unpleasant; keeping pitch normal keeps music pleasant but weakens the effect.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/Engine.xml) [2](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/AudioServer.xml) [3](https://forum.godotengine.org/t/create-a-slow-motion-effect-with-only-a-few-lines-of-code/36098.json)
- **Linked challenges:** `pairs_with` `fm_music_desync`: Music timing under time scaling is a related desync failure.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### During slow motion or pause, effects freeze or crawl when they should keep moving, or timers that restore normal speed never finish (`fm_particles_and_waits_follow_scaled_time`)
- **Symptom:** When the game goes into slow motion or pauses, the menu effects or hit sparks freeze too.
- **Failure class:** audio_vfx
- **Root cause:** Most effect simulation advances by scaled delta time, so a global time scale slows or stops effects unless they opt into unscaled time.
- **Fix:** Mark effects and restore timers that must run independently of slow motion or pause as unscaled, and restore time scale from an unscaled timer.
- **Signals:** particles frozen while paused
- **Self-check (runtime):** Set slow motion and pause in an automated run and capture frames of effects that should keep animating. Pass when: Effects meant to ignore slow motion keep animating, and time scale returns to 1 afterwards.
- **Concrete settings & micro-insights:**
  - Unity ParticleSystem.MainModule.useUnscaledTime docs: when true, the particle system uses unscaled delta time; 'useful for playing effects whilst the game is paused and Time.timeScale is set to zero.'
  - Existing node on Unity death-screen time scale: at scale 0, Invoke, FixedUpdate, normal animators and particles stop, and a restore using WaitForSeconds never fires.
- **Trade-off:** Unscaled effects ignore slow motion, which can look inconsistent if the effect belongs to the slowed action.
- **Sources:** [1](https://docs.unity3d.com/6000.5/Documentation/ScriptReference/ParticleSystem.MainModule-useUnscaledTime.html)
- **Linked challenges:** `pairs_with` `ch_unity_death_screen_timescale_softlock`: Timers that restore time scale must use unscaled time.; `pairs_with` `fm_time_scale_speedup_stretches_physics_step`: Time scale affects particle pacing and physics step size together.; `pairs_with` `fm_time_scale_audio_pitch_coupling_differs_by_engine`: Check particles and audio together under slow motion.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.5.

### Speeding the game up with time scale makes physics less precise, because each physics tick covers more simulated time (`fm_time_scale_speedup_stretches_physics_step`)
- **Symptom:** When the game is sped up, characters clip through things or physics gets jittery.
- **Failure class:** audio_vfx
- **Root cause:** Time scale changes how much simulated time each fixed physics step advances; without raising the tick rate, fast-forward makes each step larger and less accurate.
- **Fix:** When raising time scale well above 1, raise the physics tick rate as well, and restore both afterwards.
- **Signals:** physics unstable at high time_scale
- **Self-check (runtime):** Run a fast-forward scenario with physics interactions and check for tunneling or jitter compared with normal speed. Pass when: Physics behavior at high time scale matches normal-speed behavior within tolerance.
- **Concrete settings & micro-insights:**
  - Godot Engine docs: time_scale does not automatically adjust physics_ticks_per_second; with values above 1.0 physics simulation may become less precise, as each physics tick stretches over a larger period of engine time; consider increasing physics_ticks_per_second when speeding up by a large factor.
  - Godot Engine docs: do not set time_scale to 0.0, as the game may behave unexpectedly otherwise.
- **Trade-off:** More physics ticks per second cost CPU.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/Engine.xml)
- **Linked challenges:** `same_root_cause` `ch_ccd_thin_wall_tunneling`: Raising time scale lengthens each physics step, so swept or continuous detection matters more.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.5.

### Sounds or banners from the match area keep playing or showing in the lobby (`fm_zone_audio_and_banners_leak_between_areas`)
- **Symptom:** In the lobby a warning sound repeats every several seconds, and match banners appear.
- **Failure class:** audio_vfx
- **Root cause:** A match event cycle broadcasts to all players without checking whether each player is in the match or in the lobby.
- **Fix:** Scope event sounds, music layers and banners to players in the relevant zone or round, and stop match layers when a player returns to the lobby.
- **Self-check (runtime):** While a test player stands in the lobby during an active round, watch for match-only sounds playing or match-only banners visible for that player. Pass when: No match-only sound or banner reaches the lobby player.
- **Concrete settings & micro-insights:**
  - A sound repeating at a fixed interval points to a looping cycle; log which sound starts each time.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Workspace.yaml)
- **Linked challenges:** `pairs_with` `ch_roblox_soundgroup_assignment_ducking`: Sound groups.
- **Evidence prior:** single practitioner report, validity 0.58, novelty 0.5.

### A directional effect is invisible or points the wrong way while the character is posed (`fm_effect_attached_to_posed_part_points_wrong_way`)
- **Symptom:** An effect such as a spray does not appear or shoots up or down instead of forward.
- **Failure class:** audio_vfx
- **Root cause:** The effect is aimed along a local axis of a body part that the pose rotates, so the world direction changes with the pose.
- **Fix:** Aim directional effects in world space, along the character's facing or travel direction, independent of the posed part's rotation.
- **Self-check (runtime):** During each pose, compute the effect's world-space emission direction. Pass when: The emission direction stays within a set angle of the intended direction in every pose.
- **Concrete settings & micro-insights:**
  - Test effects while the pose is active, not only in the idle pose.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/ParticleEmitter.yaml)
- **Linked challenges:** `pairs_with` `fm_roblox_particleemitter_parented_to_folder`: Particle setup failures.
- **Evidence prior:** single practitioner report, validity 0.58, novelty 0.55.

### A particle effect never appears even though the ability works (`fm_roblox_particleemitter_parented_to_folder`)
- **Symptom:** An ability's particles never show, while the gameplay effect still happens.
- **Failure class:** audio_vfx
- **Root cause:** A ParticleEmitter only emits when it is parented to a BasePart or an Attachment within one; under a Folder or other container it has nowhere to emit from.
- **Fix:** Parent ParticleEmitters to a BasePart, or to an Attachment inside a BasePart.
- **Self-check (static):** Check every ParticleEmitter is a child of a BasePart or of an Attachment whose parent is a BasePart. Pass when: Every ParticleEmitter has a valid emitting parent.
- **Concrete settings & micro-insights:**
  - ParticleEmitter docs: to emit and render particles, it must be parented to a BasePart or an Attachment within such a part.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/ParticleEmitter.yaml)
- **Linked challenges:** `same_root_cause` `ch_roblox_trail_missing_attachment`: Trails and beams also need attachments.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.5.

### A beam effect between two points never appears (`fm_roblox_beam_missing_attachments`)
- **Symptom:** A laser, rope or guide line that should connect two points is invisible.
- **Failure class:** audio_vfx
- **Root cause:** Beams are drawn between attachments; without attachments they have no endpoints and do not render.
- **Fix:** Give the Beam two Attachments through Attachment0 and Attachment1, placed on parts in the world.
- **Self-check (static):** Check every Beam has Attachment0 and Attachment1 set to attachments that are descendants of parts. Pass when: Every Beam has both attachments.
- **Concrete settings & micro-insights:**
  - Beams require attachments to function properly.
  - A beam is a 2D projection in 3D space, so it may not be visible from every angle.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/effects/beams.md)
- **Linked challenges:** `same_root_cause` `ch_roblox_trail_missing_attachment`: Trails also require attachments.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.45.

### Wave 7 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- A sound started again every frame restarts from the beginning, so it can be silent; Unity notes repeated Play may appear as silence.
- Godot setting an AudioStreamPlayer stream stops currently playing sounds, so reassigning music on scene entry restarts it.
- Godot Engine.time_scale does not affect audio playback speed; AudioServer.playback_speed_scale does.
- Godot GPUParticles2D visibility_rect defaults to Rect2(-100, -100, 200, 200); a null texture draws 1x1 pixel squares.
- Roblox disabling a ParticleEmitter stops new particles but existing ones remain until they expire; Clear() removes them. Lifetime is capped at 20 seconds.

### Wave 8 challenge nodes (26)

Merged from the Wave 8 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A Godot 4.3 web game slowly uses up the browser's memory as sound effects play, until the tab crashes (`fm_godot_web_sample_playback_memory_leak`)
- **Symptom:** The browser version of my game crashes after a while, and it gets worse the more sound effects play. The desktop version is fine.
- **Failure class:** audio_vfx
- **Root cause:** When the engine hands each played sound to browser audio objects and does not release them afterwards, every playback keeps memory alive, so memory grows with the number of sounds played rather than with the number of live objects.
- **Fix:** Export with Godot 4.4 or later, which fixes the audio sample leak. If the project must stay on 4.3, set the web playback type to Stream (Audio > General > Default Playback Type.web, or Playback Type on each player) so sounds do not use the leaking sample path, accepting higher latency on single-threaded exports.
- **Signals:** web export memory keeps increasing; memory usage immediately shot up; Fix leak when using audio samples instead of streams
- **Versions:** Godot 4.3 web exports (sample playback default on web); fixed in Godot 4.4 (GH-96572).
- **Self-check (measure):** Run the web export in a browser, record JS heap or tab memory, then play sound effects repeatedly for a few minutes and record again; note the Godot version and the web playback type. Pass when: Memory returns to a stable level after repeated sound playback, or the export uses Godot 4.4 or later, or web playback is set to Stream.
- **Concrete settings & micro-insights:**
  - Godot forum (4.3): the web export used up to the limit of memory available (around 2.4 GB) and kept crashing, while the Windows executable used around 170 MB; the profiler showed no orphaned nodes.
  - Same thread: the poster tied the growth to AudioStreamPlayer playback of mp3 effects; playing the effects every frame made browser memory immediately shoot up to 1 GB, and disabling SFX on web kept memory around 400 MB. The thread has no accepted root cause.
  - Godot web export docs: since Godot 4.3, audio playback on web uses the Web Audio API Sample playback mode, and Default uses Sample on web.
  - Godot 4.4 changelog: 'Fix leak when using audio samples instead of streams (GH-96572)'.
- **Trade-off:** Stream playback avoids the sample path but raises latency on single-threaded web exports; upgrading to 4.4 or later keeps sample playback without the leak.
- **Sources:** [1](https://forum.godotengine.org/t/my-web-export-has-a-memory-leak/112958.json) [2](https://raw.githubusercontent.com/godotengine/godot/4.4-stable/CHANGELOG.md) [3](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/export/exporting_for_web.rst)
- **Linked challenges:** `same_root_cause` `fm_godot_ios_web_silent_reload_audio_or_streaming`: Both are Godot web audio regressions that end in a crashed or reloaded browser tab; this one is the 4.3 sample leak, the other the 4.4.1 iOS WebKit leak.; `pairs_with` `fm_wasm_heap_growth_contiguous_block_mobile`: Web export memory growth can exhaust the browser tab.; `pairs_with` `ch_soak_test_memory_leaks`: Soak tests catch audio playback memory growth.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.8.

### In a Godot web build, reverb, pitch shift and other bus effects do nothing, and some 3D sounds start and end muffled (`fm_godot_web_sample_playback_bypasses_bus_effects`)
- **Symptom:** In the browser my sound effects lose their echo and filters, and the voice speed trick sounds chipmunk-like, but the desktop build sounds right.
- **Failure class:** audio_vfx
- **Root cause:** A platform playback path that hands mixing to the browser bypasses the engine's own mixing stage, so features implemented in that stage (bus effects, reverb, doppler) silently do nothing.
- **Fix:** If the game relies on bus effects, pitch shifting or positional details, set Playback Type to Stream on those players or set Audio > General > Default Playback Type.web to Stream. Stream playback raises latency, especially without thread support.
- **Signals:** AudioEffects are not supported; the driver doesn't support sample playback; bus effects take no effect on web
- **Versions:** Godot 4.3 and later web exports (Sample is the web default).
- **Self-check (static):** For web export presets, read Audio > General > Default Playback Type.web and each AudioStreamPlayer's Playback Type; list audio buses that have effects and players that use pitch shift or procedural streams. Pass when: Every player that depends on bus effects, reverb, doppler or procedural audio uses Stream playback in the web export, or the project accepts the missing effects.
- **Concrete settings & micro-insights:**
  - Godot web export docs: Sample playback 'allows for low latency even when the project is exported without thread support, but it has several limitations': AudioEffects are not supported; reverberation and doppler effects are not supported; procedural audio generation is not supported; positional audio may not always work correctly depending on the node's properties.
  - Godot 4.3/4.6.3 solved thread: pitch compensation with a PitchShift bus effect worked in the editor but not in the web build; accepted answer: change playback type to Stream, because the web default Sample does not support AudioEffects; the poster confirmed each AudioStreamPlayer2D needed Stream.
  - Godot 4.7 solved thread: phaser and distortion bus effects worked on Windows but not on web; answer pointed to playback type Stream and the web export docs.
  - Godot 4.3 solved thread: after upgrading from 4.2.2, 3D audio nodes on web produced strange muffled sounds at the beginning and end of each sound; changing Default Playback type.web to Stream fixed it.
  - Godot 4.6 solved thread: a web export had no audio; a later reply on 4.6.3 says web builds needed Playback Type Stream, and polyphonic playback needed AudioServer.PLAYBACK_TYPE_STREAM passed to play_stream because setting it in the editor was not enough.
- **Trade-off:** Stream restores effects but adds latency, especially in single-threaded exports; Sample keeps latency low for plain sounds.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/export/exporting_for_web.rst) [2](https://forum.godotengine.org/t/x/139949.json) [3](https://forum.godotengine.org/t/x/142269.json) [4](https://forum.godotengine.org/t/x/79287.json) [5](https://forum.godotengine.org/t/x/136174.json)
- **Linked challenges:** `same_root_cause` `fm_volume_control_misses_unrouted_sounds`: Both make audio processing silently skip some sounds; here the web sample path skips the bus effect stage.; `pairs_with` `fm_godot_web_sample_playback_memory_leak`: Both come from Godot web sample playback.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### A sound hosted on a CDN does not play when its web address has extra settings after the file name (`fm_audio_url_query_string_breaks_format_detection`)
- **Symptom:** The music link works when I open it in the browser, but the game stays silent.
- **Failure class:** audio_vfx
- **Root cause:** When a loader infers the audio format from the end of the URL, anything appended after the file name hides the extension, so the loader cannot choose a decoder and the sound stays silent.
- **Fix:** Use sound URLs that end in the file extension. If the host requires query parameters, pass skipCodecCheck: true in the Sound options, or download the file yourself and pass the data instead of the URL.
- **Signals:** Sound url doesn't work with query parameter; skipCodecCheck
- **Self-check (static):** Scan sound URLs in web builds for a '?' or '#' after the file name and check whether the loader is told to skip its codec or extension check. Pass when: Every sound URL either ends with its audio extension or is loaded with the codec check skipped or from downloaded data.
- **Concrete settings & micro-insights:**
  - Babylon.js solved thread: a sound URL with a ?v= cache parameter did not play even after clicking the unmute icon; accepted answer: the Sound object does not like the ?v= parameter, and removing it made it work.
  - Babylon.js solved thread: a CDN required query parameters and the sound only played without them; the accepted workaround loaded the data, and a later reply: set skipCodecCheck: true in the Sound constructor so the sound can also be streamed.
  - Same thread: the streaming option only applies when the Sound is constructed and does nothing when an ArrayBuffer is passed.
- **Trade-off:** Skipping the codec check lets unusual URLs load, but a truly unsupported format then fails later instead of being rejected early.
- **Sources:** [1](https://forum.babylonjs.com/t/x/14081.json) [2](https://forum.babylonjs.com/t/sound-url-doesnt-work-with-query-parameter-there-is-a-work-around/39901.json)
- **Linked challenges:** `same_root_cause` `fm_audio_player_not_in_tree_or_stream_unassigned`: Both leave a sound silent because no playable audio data reaches the player.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.7.

### On iPad and Safari, a streamed background track plays once but will not play again after switching tabs (`fm_streaming_sound_cannot_replay_after_page_hidden_safari`)
- **Symptom:** On my iPad the music plays the first time, but after I switch to another tab and come back it never plays again.
- **Failure class:** audio_vfx
- **Root cause:** Streamed playback depends on a browser media element whose pause and resume behaviour differs between browsers; when that element silently fails to resume, the engine still believes the sound is playing.
- **Fix:** Do not use streaming sounds that must pause and resume on Safari or iPadOS. Decode them normally, or store the sound's currentTime, dispose it, recreate it and play it from that offset (streaming sounds accept the play offset since Babylon.js PR 15526).
- **Signals:** sound element won't play a second time; streaming: true; sound is playing when it's clearly not playing
- **Versions:** Babylon.js before and around PR 15526; Safari and iPadOS.
- **Self-check (runtime):** In Safari and on an iPad, play each streaming sound, hide the page or switch tabs, return, pause and play again, and compare the reported playing state with audible output. Pass when: Every sound that should resume after the page was hidden is audible again, and no streamed sound is paused and resumed on Safari.
- **Concrete settings & micro-insights:**
  - Babylon.js solved thread (iPad Pro, iPadOS 17.5.1): a streamed sound would not play a second time after opening another tab and returning; it only happened with streaming turned on; also reproduced on desktop Safari.
  - Same thread, Babylon.js maintainer: 'Safari is broken in this case. It tells me everything is fine and the sound is playing when it's clearly not playing'; pause/resume of streamed sounds can replay the current stream buffer twice in rapid succession.
  - Same thread, accepted answer: PR 15526 makes streaming sounds work with the Sound.play offset parameter, so pause can store currentTime, dispose and recreate the sound, and play from the stored offset; the poster confirmed on the device.
- **Trade-off:** Decoding sounds fully uses more memory than streaming long files; recreating streamed sounds on pause keeps streaming but adds code.
- **Sources:** [1](https://forum.babylonjs.com/t/sound-element-not-playing-after-window-blur-on-ipados/52802.json)
- **Linked challenges:** `same_root_cause` `ch_web_audio_interrupted_resume`: Both leave web audio silent after the page is hidden; here the cause is the streamed media element on Safari, not a suspended AudioContext.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.7.

### A sound effect or music that starts before the first click never plays, even after the player clicks to unmute (`fm_oneshot_sound_before_unlock_never_starts`)
- **Symptom:** The game asks me to click to turn sound on, I click, and the music or the intro sound still never plays.
- **Failure class:** audio_vfx
- **Root cause:** A play request made while browser audio is locked is dropped for sounds the engine does not treat as auto-starting, and unlocking only starts the sounds that were marked to autoplay or loop, so other sounds need a fresh play call after unlocking.
- **Fix:** Check whether audio is unlocked before playing (Babylon.js Engine.audioEngine.unlocked), and start title music from the unlock event, or set looping or autoplay on sounds that should begin as soon as audio unlocks. Queue one-shots that must still be heard and replay them when unlocked.
- **Currency:** outdated detail (Babylon.js 9.40.0). [Engine.audioEngine](https://github.com/BabylonJS/Babylon.js/blob/9.40.0/packages/dev/core/src/Engines/abstractEngine.pure.ts) is deprecated in favor of AudioEngineV2. For new Babylon.js audio, create an AudioEngineV2 with CreateAudioEngineAsync() and await unlockAsync() before starting sounds. The legacy check remains valid for projects on the old audio engine.
- **Signals:** The unmute button will not auto-start one-shot sounds; music.play() is called, the audio has not been unlocked
  - Variant (babylon): Check Engine.audioEngine.unlocked before playing; start title music from the unlock event, or set loop or autoplay on sounds that should begin once unlocked; replay queued one-shots on unlock.
  - Variant (phaser): If sound.locked, start title music from the UNLOCKED event; otherwise play it directly.
- **Self-check (runtime):** Load the web build with autoplay blocked, trigger each sound that should be heard at start, then perform the first click or tap and check which sounds are audible. Pass when: Every sound meant to start at the beginning is audible after the first user gesture, including one-shot sounds.
- **Concrete settings & micro-insights:**
  - Babylon.js solved thread: clicking the unmute icon did not start the sound; staff reply: 'this is the intended behavior for sounds that do not loop and are not set to autoplay. The unmute button will not auto-start one-shot sounds. They must have their play function called after the audio engine is unlocked.'
  - Same thread: background music or ambience that starts before unlocking gets ignored even after the unlock; a community reply queued such play commands and replayed them at the right index once unlocked.
  - Same thread: a sound that fails to play because audio is locked must be played again after unlocking; listen for the audio unlocked event or set autoplay.
  - Phaser audio docs: use the UNLOCKED event to start title-screen music, checking sound.locked first.
- **Trade-off:** Replaying queued one-shots after unlock can play sounds late; skipping them avoids late sounds but loses the feedback.
- **Sources:** [1](https://forum.babylonjs.com/t/issue-with-unmuting-and-playing-sound-in-browser/49601.json) [2](https://docs.phaser.io/phaser/concepts/audio)
- **Linked challenges:** `same_root_cause` `ch_web_audio_autoplay_unlock`: Same browser autoplay lock; this node covers sounds that stay silent after unlocking because they were not autoplay or looping.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### On phones, a Phaser game using HTML5 audio plays nothing, or sounds loaded in later scenes stay silent until another tap (`fm_phaser_html5_audio_touch_unlock_misses_later_audio`)
- **Symptom:** On my phone the game has no sound, or sounds from later levels only start after I tap again.
- **Failure class:** audio_vfx
- **Root cause:** Mobile browsers only allow audio to be loaded or started inside a user gesture, so audio that is loaded after the gesture that unlocked earlier audio stays locked until another gesture.
- **Fix:** Prefer Web Audio. If HTML5 Audio is required, load all audio before the first tap in a preloader scene, and use Phaser 4.3 or later when targeting touch devices.
- **Signals:** HTML5 Audio never played on a touch device; Audio loaded by a later Scene stays locked until the next tap
- **Versions:** Phaser 4.0 to 4.2 affected; fixed in Phaser 4.3.
- **Self-check (build):** Read the Phaser version and audio configuration of the web build; list audio loaded outside the preloader scene. Pass when: If HTML5 Audio is used on touch devices, the Phaser version is 4.3 or later and all audio is loaded before the first tap, or Web Audio is used.
- **Concrete settings & micro-insights:**
  - Phaser audio docs: with HTML5 Audio on a touch device, the audio isn't loaded until a tap; each tap loads the audio still locked and runs waiting actions such as play.
  - Same docs: audio loaded by a later Scene stays locked until the next tap, so load all audio before the first tap, in a preloader Scene.
  - Same docs: this was fixed in Phaser 4.3; in Phaser 4.0 to 4.2, HTML5 Audio never played on a touch device.
- **Trade-off:** Loading all audio up front delays the first load; Web Audio avoids the touch lock but is not available everywhere HTML5 Audio is used.
- **Sources:** [1](https://docs.phaser.io/phaser/concepts/audio)
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### A sound effect is heard a moment after the jump, shot or hit that should make it (`fm_sound_effect_late_from_decode_cost_or_leading_silence`)
- **Symptom:** When I jump or shoot, the sound comes a split second after I see it happen.
- **Failure class:** audio_vfx
- **Root cause:** The audible part of a sound starts only after the clip is decoded and after any silent samples at its start have played, so decode cost and leading silence both delay the moment the player hears it.
- **Fix:** Use uncompressed WAV for short, time-critical sound effects, and trim leading silence from effect clips so the sound starts at the first sample. Keep compressed formats for music and long ambience.
- **Signals:** half second pause before OGG sound effects; Silence still takes up time in audio clip; add latency to the moment they are played back
  - Variant (godot): Use WAV for short time-critical effects; enable Edit > Trim on import to remove leading and trailing silence below -50 dB.
  - Variant (unity): Trim leading silence from shot and impact clips before importing.
- **Self-check (measure):** For each short sound effect, detect the format and measure leading silence below about -50 dB at the start of the clip; in a runtime test, log the time from the trigger to the first audible sample. Pass when: Time-critical effects are uncompressed or preloaded, have no leading silence, and start within one or two frames of their trigger.
- **Concrete settings & micro-insights:**
  - Godot 4.7 solved thread: about a half second pause before OGG sound effects played, on both web and Linux desktop; accepted answer: OGG files need extra CPU work to decompress, so use .wav for audio that needs little or no delay and keep OGG for long background sounds.
  - Godot audio import docs: WAV is lightweight to play back and recommended for short and repetitive sound effects; Ogg Vorbis requires significantly more processing power to play back; source files may contain long silences at the beginning or end that add latency to the moment they are played back; Trim removes audio below -50 dB after normalization with a 500-sample fade.
  - Unity troubleshooting page: silence still takes up time in an audio clip; effects like shots or impacts should start immediately with no silence preceding them; trim leading silence.
- **Trade-off:** WAV effects load faster and start sooner but take more download size and memory than compressed formats.
- **Sources:** [1](https://forum.godotengine.org/t/x/140670.json) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/assets_pipeline/importing_audio_samples.rst) [3](https://unity.huh.how/audio/delays/trimming-audio.html)
- **Linked challenges:** `same_root_cause` `ch_unity_audio_clip_first_play_stall`: Both delay the first playback of a sound; that node is about loading clip data, this one about decode cost and silence inside the clip.; `same_root_cause` `ch_gapless_audio_loop`: Encoder padding silence also causes loop gaps.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### Layered looping tracks that start together slowly drift apart and overlap after a few minutes (`fm_parallel_loops_drift_apart_without_gapless_looping`)
- **Symptom:** The layered music starts in sync, but after a few minutes the layers slide apart and sound messy.
- **Failure class:** audio_vfx
- **Root cause:** Independent loops stay in phase only if each loop restart is sample-exact; if the audio layer inserts even a tiny gap or delay at each restart, the error accumulates every loop until the layers audibly drift.
- **Fix:** Do not rely on independent loop restarts to stay in phase. Schedule each repeat from the audio clock as one-shots at exact times, or play one combined loop and move voices spatially, and check that loops are gapless on the target platform.
- **Signals:** WebAudio doesn't do gapless looping; starts playing faster than the other
- **Self-check (measure):** Play the layered loops together for several minutes in the target browser or platform and compare their playback positions or record the output to detect drift. Pass when: Layered loops stay in phase for the longest expected play session.
- **Concrete settings & micro-insights:**
  - Babylon.js solved thread: after looping for 3-4 minutes some sounds started playing faster than others; each clip was exactly 389092 samples at 44100 Hz (8.8229 s).
  - Same thread, accepted answer: 'WebAudio doesn't do gapless looping'; layered loops must be gapless to restart together; alternatives are playing each sound as a one-shot with your own logic, or one loop containing all voices moved to spatial locations.
- **Trade-off:** Scheduling repeats manually needs an audio-clock scheduler; one combined loop is simpler but less flexible for changing layers.
- **Sources:** [1](https://forum.babylonjs.com/t/desynchronization-of-sounds-after-they-are-playing-in-loop-for-a-long-time/14018.json)
- **Linked challenges:** `same_root_cause` `ch_gapless_audio_loop`: Both come from gaps at loop points; that node covers a single loop's audible gap, this one covers drift between parallel loops.; `same_root_cause` `ch_adaptive_music`: Layered stems must stay phase-aligned.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.7.

### A footstep or landing sound is cut off abruptly when the next sound starts on the same player (`fm_assigning_stream_cuts_off_playing_sound`)
- **Symptom:** Sounds get chopped off when another sound starts right after, like a landing sound cut by the next footstep.
- **Failure class:** audio_vfx
- **Root cause:** A single player voice holds one stream, so replacing its stream ends the current sound; overlapping sounds need separate voices, either extra players or a polyphonic stream.
- **Fix:** Use a polyphonic stream on the player and start each sound with play_stream, or use separate players or a pool so a new sound does not replace a playing one.
- **Signals:** abruptly cuts off whatever sound it was playing; Setting this property stops all currently playing sounds
- **Self-check (static):** Find players whose stream is reassigned while they may still be playing, such as shared footstep or effect players. Pass when: No player replaces its stream while a sound that should finish is still playing, or it uses a polyphonic stream or a pool.
- **Concrete settings & micro-insights:**
  - Godot 4.6 solved thread: changing the Stream of an AudioStreamPlayer3D abruptly cut off the sound being played, noticeable on longer landing sounds; accepted answer: use an AudioStreamPolyphonic and call PlayStream() on its playback.
  - Same thread: call Play() at least once before GetStreamPlayback(), or an error is raised; polyphony max channels is 32.
  - Godot AudioStreamPlayer docs: setting the stream property stops all currently playing sounds.
- **Trade-off:** Polyphonic playback shares one position and bus, and has a maximum number of simultaneous streams per player.
- **Sources:** [1](https://forum.godotengine.org/t/x/141208.json) [2](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/AudioStreamPlayer.xml)
- **Linked challenges:** `same_root_cause` `fm_looping_music_restarted_by_stream_reassign`: Same mechanism: assigning a stream stops current playback; there it restarts music, here it cuts off overlapping effects.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### A sound plays twice at once and sounds twice as loud, because two copies of the object both trigger it (`fm_same_sound_triggered_by_multiple_instances_doubles`)
- **Symptom:** Sometimes a sound plays twice at the same moment and is much louder than usual.
- **Failure class:** audio_vfx
- **Root cause:** A trigger condition that is not scoped to one instance fires for every instance that meets it, so one event starts the same sound several times and the copies add up in loudness.
- **Fix:** Make sure only the instance that owns the event plays the sound: test the specific instance or zone (for example a local rectangle around that instance) instead of a global condition, and collapse duplicate plays of the same sound in the same frame.
- **Signals:** the sound plays twice; 2X louder
- **Self-check (runtime):** Log each sound start with its source instance and frame; run a playthrough that triggers shared events with several instances present. Pass when: No sound is started more than once in the same frame by different instances of the same object unless layering is intended.
- **Concrete settings & micro-insights:**
  - Godot 4.4 thread: an elevator sound sometimes played twice (2X louder); the poster found two elevators in the level both started from the same y position and both passed the same playerPosition.y check, so both moved and both played the sound; fixed by checking a Rect2 around each elevator.
  - Godot Sound Manager keeps a sound_once_per_frame option, off by default, to collapse same-frame duplicates.
- **Trade-off:** Collapsing same-frame duplicates can also suppress intentional layering of the same sound.
- **Sources:** [1](https://forum.godotengine.org/t/elevator-sound-playing-twice-position-problem/112263.json)
- **Linked challenges:** `same_root_cause` `fm_global_sounds_stack_on_scene_restart`: Both make one sound play over itself; there repeated scene starts add instances, here several object instances fire the same trigger.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.7.

### Rapid repeated sounds like gunshots or footsteps cut each other off instead of overlapping (`fm_slot_without_overlap_restarts_repeated_sound`)
- **Symptom:** When I shoot fast, each shot cuts off the one before, so it sounds choppy.
- **Failure class:** audio_vfx
- **Root cause:** A playback slot that owns a single voice restarts that voice when played again, so repeated triggers cut the previous sound unless the slot is allowed to spawn overlapping voices.
- **Fix:** Turn Overlap on for slots that should let repeats overlap, and change a playing overlapped sound through its sound instance rather than the slot or component.
- **Signals:** Sounds Cut Each Other Off; A slot plays one sound at a time
- **Self-check (static):** List sound slots played repeatedly in quick succession, such as weapons and footsteps, and read their Overlap setting. Pass when: Every slot that should overlap repeats has Overlap on, and overlapping slots are stopped before their entity is destroyed.
- **Concrete settings & micro-insights:**
  - PlayCanvas audio troubleshooting: 'A slot plays one sound at a time, so playing it again restarts it. Turn Overlap on for sounds that should pile up, such as gunshots and footsteps.'
  - Same page: sounds on an overlapping slot play to their end even when the entity is destroyed or disabled; stop the slot before destroying the entity, or turn Overlap off.
  - Same page: on an overlapping slot, changes to volume, pitch, startTime and duration apply to the next play; set the property on the sound instance to change a sound that is playing.
- **Trade-off:** Overlap lets repeats pile up but overlapped sounds continue after the entity is destroyed unless stopped explicitly.
- **Sources:** [1](https://developer.playcanvas.com/user-manual/audio/troubleshooting/)
- **Linked challenges:** `same_root_cause` `fm_assigning_stream_cuts_off_playing_sound`: Both cut off a playing sound when the same player or slot starts another sound.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### When many sound effects play together the mix turns harsh, crunchy or distorted (`fm_summed_overlapping_sounds_clip_and_distort`)
- **Symptom:** When lots of enemies get hit at once, the sound gets crunchy and harsh.
- **Failure class:** audio_vfx
- **Root cause:** Mixing adds the waveforms of simultaneous sounds, so overlapping loud sounds can exceed the maximum level and clip, which is heard as crackle or distortion even though each sound alone is clean.
- **Fix:** Leave headroom on the effects bus and master, lower per-sound volume when many can overlap, limit simultaneous instances of the same sound, and add a limiter on the master bus.
- **Signals:** sounds crusty when multiple AudioStreamPlayers are running; amps the volume gain to the point it starts crackling
- **Self-check (measure):** Record the master output during the busiest combat moment and measure peak level and clipped samples. Pass when: Master peaks stay below full scale (about -1 dBTP) during the busiest overlap.
- **Concrete settings & micro-insights:**
  - Godot 4.2.1 solved thread: multiple AudioStreamPlayers playing together sounded crusty and irritating; the poster found lowering the bus volume in dB helped, noting overlapping effects amp the gain until it crackles.
  - Godot web crackle guidance recorded earlier: lower the master bus volume to rule out clipping, which sounds like crackle on loud moments.
- **Trade-off:** Lowering bus volume or limiting voices prevents clipping but can make busy moments quieter or drop sounds.
- **Sources:** [1](https://forum.godotengine.org/t/x/54920.json)
- **Linked challenges:** `same_root_cause` `ch_sfx_mix_control`: Voice limits and loudness targets prevent summed clipping.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.7.

### Stopping a long or loud sound in the middle makes an audible pop or click (`fm_stop_cuts_waveform_causing_pop`)
- **Symptom:** When a sound stops suddenly, I hear a click or pop.
- **Failure class:** audio_vfx
- **Root cause:** An instant stop cuts the waveform at a non-zero amplitude, and the discontinuity is heard as a click; a short fade brings the amplitude to zero before playback ends.
- **Fix:** Fade the sound out over a few tens of milliseconds before stopping it, or give clips short fade-in and fade-out ramps; if a fade itself crackles on web, test on the target browser and engine version.
- **Signals:** Audiostreamplayer.stop() causes popping noise; audible pop
- **Self-check (measure):** Stop each looping or long sound mid-playback in the target build and inspect the recorded waveform for a discontinuity at the stop point. Pass when: Stopping a sound produces no click; stops fade out or occur at a zero crossing.
- **Concrete settings & micro-insights:**
  - Godot 4.4 thread (web build): stopping a long loud sound caused an audible pop because the sound goes from loud to instantly stopping; fading volume_db to -80 over 0.1 s with a tween, bus fades and seeking to the end also crackled for this poster.
  - A reply pointed to a known engine issue and a pull request described as a partial fix; the linked issue pages were not opened, so no fixed version is claimed.
- **Trade-off:** A short fade avoids the pop but delays the stop slightly.
- **Sources:** [1](https://forum.godotengine.org/t/x/104413.json)
- **Evidence prior:** single practitioner report, validity 0.62, novelty 0.6.

### After switching away from the browser tab and back, two music tracks play over each other (`fm_focus_handler_starts_music_that_overlaps_current_track`)
- **Symptom:** When I come back to the game tab, two songs play at the same time.
- **Failure class:** audio_vfx
- **Root cause:** When several event handlers each start music, a track started by one handler can survive if the handler that runs later stops a different track, so music changes must go through one owner that knows the current track.
- **Fix:** Route music changes through one music controller that stops the current track before starting another, and do not start tracks from focus-lost handlers that the focus-gained handler will not undo.
- **Signals:** Looping Sound Not Stopping; overlapping both Pause and Menu BG Music
- **Self-check (runtime):** During a browser test, switch away from the tab and back several times in menus and gameplay, and count playing music tracks. Pass when: At most one music track is playing after focus changes.
- **Concrete settings & micro-insights:**
  - PlayCanvas solved thread: stopping looping background music with entity.sound.stop('SoundName') did not prevent overlap; the poster traced it to the sequence of losing focus (pause music played, menu music stopped) and regaining focus (menu music played, pause music stopped), and stopped playing the pause music while the tab went out of focus.
- **Trade-off:** A single music controller adds structure but prevents independent systems from starting music directly.
- **Sources:** [1](https://forum.playcanvas.com/t/x/26262.json)
- **Linked challenges:** `same_root_cause` `fm_global_sounds_stack_on_scene_restart`: Both leave two music tracks playing; there scene restarts add instances, here focus handlers start tracks they do not stop.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.7.

### Music or sounds from one scene keep playing after moving to another scene (`fm_sounds_keep_playing_after_scene_switch_shared_audio_engine`)
- **Symptom:** When I go to the next screen, the music from the previous screen keeps playing.
- **Failure class:** audio_vfx
- **Root cause:** When audio playback is owned by a global audio system rather than by the scene, unloading or switching scenes does not stop its sounds, so scene-scoped sounds must be stopped explicitly.
- **Fix:** Keep a list of sounds owned by each scene and stop or dispose them when leaving that scene; do not assume that changing scenes stops their sounds.
- **Signals:** the sound is played on all the scenes; only one audio subsystem
  - Variant (babylon): Stop or dispose sounds owned by a scene when switching away from it; scenes share one audio engine.
  - Variant (playcanvas): Stop overlapping slots before destroying or disabling their entity, because overlapped sounds otherwise play to their end.
- **Self-check (runtime):** Switch between scenes that start music or ambience and list sounds still playing after each switch. Pass when: No sound owned by a previous scene is still playing after the switch, unless it is meant to continue.
- **Concrete settings & micro-insights:**
  - Babylon.js solved thread: with several scenes, a sound played on all the scenes; accepted answer: there are multiple scenes but only one audio subsystem, so it is up to the developer to stop the sounds to stop.
  - PlayCanvas audio troubleshooting: sounds on an overlapping slot play to their end even when the entity is destroyed or disabled.
- **Trade-off:** Stopping scene sounds on exit prevents leaks between scenes but stops music that was meant to continue.
- **Sources:** [1](https://forum.babylonjs.com/t/sound-and-multiscene-played-on-all-the-scenes/10224.json) [2](https://developer.playcanvas.com/user-manual/audio/troubleshooting/)
- **Linked challenges:** `same_root_cause` `fm_global_sounds_stack_on_scene_restart`: Both come from sounds outliving the scene that started them.; `same_root_cause` `fm_zone_audio_and_banners_leak_between_areas`: Both let audio from one area continue in another.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.7.

### A trail behind a moving character or ball is drawn away from it or flies off to the side (`fm_trail_points_added_in_moving_parent_space`)
- **Symptom:** The trail behind my character doesn't start at the character; it floats somewhere else.
- **Failure class:** audio_vfx
- **Root cause:** Points recorded in world space are drawn in the coordinate space of the node that holds them, so a trail node that moves with its target transforms those points again and draws them in the wrong place.
- **Fix:** Keep world-space trails independent of the moving object: enable Top Level on the Line2D, or put it in the level and add global positions. If the line stays a child, add new points at local zero and shift existing points by the opposite of the movement.
- **Signals:** trail appears offset; trails are always drawn from some offset; Line2D uses local coordinates
- **Self-check (static):** Find Line2D or trail nodes parented to moving objects that add global or parent positions as points, and check Top Level or the point conversion. Pass when: Every world-space trail is top level or outside the moving object, or converts points into its own local space and compensates for its movement.
- **Concrete settings & micro-insights:**
  - Godot 4.3 solved thread: a trail child of a moving player was drawn from an offset; Line2D uses local coordinates; accepted fix: set Top Level on the trail node so it stops moving with the parent and can use the parent's global position.
  - Godot solved thread: a Line2D trail instantiated way off the ball; answer: Line2D position is relative to its parent; either offset existing points by pos - old_pos and add Vector2.ZERO, or move the Line2D into the level and use global positions.
  - Godot 4.4.1 solved thread: a water trail behind a boat was always offset; accepted fix: move the Line2D out of the SubViewport to be a direct child and draw as if the boat were at the origin.
- **Trade-off:** Top Level detaches the trail from parent transforms, so parent visibility or transforms no longer apply to it.
- **Sources:** [1](https://forum.godotengine.org/t/x/82315.json) [2](https://forum.godotengine.org/t/x/129221.json) [3](https://forum.godotengine.org/t/x/114420.json)
- **Linked challenges:** `same_root_cause` `fm_particle_effect_spawned_under_moving_or_freed_parent`: Both misplace an effect because of the coordinate space or lifetime of its parent.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.7.

### Particles that should come from a vehicle's wheels appear somewhere else in the world (`fm_effect_follows_target_but_top_level_uses_global_transform`)
- **Symptom:** The dust or smoke from my car's wheels shows up in the wrong place instead of behind the wheels.
- **Failure class:** audio_vfx
- **Root cause:** A node flagged as top level ignores its parent's transform, so an effect attached to a moving part is placed by its local numbers as if they were world coordinates.
- **Fix:** Keep Top Level disabled on emitters that should follow their parent, and check local versus global coordinate settings when an attached effect appears at the wrong place.
- **Signals:** particles aren't following the wheels; top_level flag is disabled
- **Self-check (static):** List particle, trail and effect nodes parented to moving objects and read their top_level flag. Pass when: Effects that should follow a parent do not have Top Level enabled.
- **Concrete settings & micro-insights:**
  - Godot 4.7.2 solved thread: GPUParticle3D emitters attached to the rear wheels did not follow the wheels; accepted answer: make sure the top_level flag is disabled for the particle nodes; when enabled, the numbers in the node's local transforms are interpreted as global.
- **Trade-off:** Top Level is useful for world-space trails but wrong for effects that must follow a moving parent.
- **Sources:** [1](https://forum.godotengine.org/t/x/145736.json)
- **Linked challenges:** `same_root_cause` `fm_trail_points_added_in_moving_parent_space`: Top Level is the fix for world-space trails but breaks effects that must follow a parent.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.7.

### After turning an effect off, particles made with a custom shader keep flying and live longer than their lifetime (`fm_custom_particle_shader_never_deactivates_expired_particles`)
- **Symptom:** I turn the speed lines off, but the streaks keep flying across the screen.
- **Failure class:** audio_vfx
- **Root cause:** Built-in particle materials retire particles at the end of their lifetime, but a custom shader replaces that logic, so particles stay active forever unless the shader deactivates them.
- **Fix:** In a custom particles shader, advance the lifetime counter and set ACTIVE = false when it passes the end, following the code Godot generates when a ParticleProcessMaterial is converted to a shader.
- **Signals:** particles live longer than the Lifetime property; ACTIVE = false
- **Self-check (static):** Find custom shader_type particles shaders and check that process() sets ACTIVE = false when the particle's age exceeds its lifetime. Pass when: Every custom particle shader deactivates particles at the end of their lifetime.
- **Concrete settings & micro-insights:**
  - Godot 4.5.1 solved thread: after switching off Emitting in GPUParticles3D, particles lived longer than the Lifetime property and flew on; accepted answer: when using a custom shader you are responsible for deactivating the particle when its lifetime is up; the generated process code sets ACTIVE = false when CUSTOM.y > CUSTOM.w.
- **Trade-off:** Custom shaders give full control but take over lifetime handling that built-in materials do automatically.
- **Sources:** [1](https://forum.godotengine.org/t/x/130470.json)
- **Linked challenges:** `same_root_cause` `fm_disabled_emitter_leaves_live_particles_or_never_stops`: Both leave particles visible after emitting is turned off; here the custom shader never retires them.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.7.

### A particle effect looks right while still, but changes completely when the object carrying it moves (`fm_particle_acceleration_relative_to_moving_emitter_changes_effect`)
- **Symptom:** My fire effect looks right when standing still, but when I move it the flames stop going up and down.
- **Failure class:** audio_vfx
- **Root cause:** An acceleration defined relative to the emitter's position is recomputed as the emitter moves, so the forces on existing particles change with emitter motion and the effect looks different while moving.
- **Fix:** For effects that move, drive particle motion with spawn velocity and gravity rather than radial acceleration, or test the effect while moving before shipping.
- **Signals:** effect changes completely when moving; RadialAccel
- **Self-check (runtime):** Play each particle effect both stationary and while its parent moves, and compare particle directions. Pass when: Moving effects keep the same spread and direction as when stationary, unless the change is intended.
- **Concrete settings & micro-insights:**
  - Godot 4.4 solved thread: a fire effect emitted in all directions while still, but when the node moved the Y component was almost completely missing; accepted fix: the problem was Accelerations/RadialAccel; setting RadialAccel back to 0 and using Spawn/Velocity fixed it.
- **Trade-off:** Spawn velocity keeps motion stable while moving but may not reproduce the exact look of radial acceleration.
- **Sources:** [1](https://forum.godotengine.org/t/x/105082.json)
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.7.

### A pooled muzzle flash or burst starts late when it is reused (`fm_pooled_gpu_particles_restart_delayed_until_slots_recycle`)
- **Symptom:** My gun's muzzle flash sometimes shows up a moment late when I shoot again.
- **Failure class:** audio_vfx
- **Root cause:** A GPU particle pool keeps a fixed set of particles that keep ageing even when dead, so restarting emission can wait until particles become available again instead of starting at once.
- **Fix:** Use CPU particles for short, frequently restarted bursts that are pooled, or reset GPU systems in a way that does not wait for old particles to recycle, and test repeated triggers.
- **Signals:** GPU particle system start delay; Particle never really disappear
- **Self-check (runtime):** Trigger each pooled burst effect repeatedly with pauses between triggers and measure the delay from the trigger to the first visible particle. Pass when: Every repeated burst appears on the trigger frame or the next frame.
- **Concrete settings & micro-insights:**
  - Babylon.js solved thread: a pooled muzzle GPU particle system started with a small delay after being stopped and reactivated; accepted answer: GPU particles do not work like CPU particles, particles never really disappear, they keep being simulated but do not write pixels when dead, so CPU particles are the better choice here.
- **Trade-off:** CPU particles restart promptly but cost more CPU for large effects than GPU particles.
- **Sources:** [1](https://forum.babylonjs.com/t/x/60561.json)
- **Linked challenges:** `same_root_cause` `fm_one_shot_particles_restart_clears_or_fails_to_retrigger`: Both concern restarting burst effects; here the GPU pool delays the restart.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.7.

### Particles appear with the wrong rotation for a moment before turning to align with their direction (`fm_particle_alignment_applied_one_frame_after_spawn`)
- **Symptom:** My sparks pop in pointing the wrong way for a split second.
- **Failure class:** audio_vfx
- **Root cause:** If particles are drawn in the frame they are created but orientation is computed in the next update, the first visible frame shows the default orientation.
- **Fix:** Spawn particles invisible and let the update loop make them visible after alignment is applied, or accept the one-frame difference for tiny particles.
- **Signals:** AlignAngle block lags 1 frame behind
- **Self-check (runtime):** Capture the first frames after each aligned particle effect starts and compare the particle orientation on the spawn frame with later frames. Pass when: Aligned particles show their aligned orientation from their first visible frame.
- **Concrete settings & micro-insights:**
  - Babylon.js solved thread: particles spawned with the default rotation and took the aligned angle only after about 1 frame; delay start did not help; accepted answer: the system spawns on frame 1 and starts updating on frame 2; create the particle as an invisible entity and let the update loop flag it as visible.
- **Trade-off:** Hiding particles for the first frame avoids the wrong rotation but delays their first visible frame.
- **Sources:** [1](https://forum.babylonjs.com/t/x/60709.json)
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.7.

### Particle trails look choppy, cropped, or connect to other particles (`fm_particle_trails_broken_by_view_depth_draw_order`)
- **Symptom:** The trails behind my particles look broken and messy.
- **Failure class:** audio_vfx
- **Root cause:** Trail geometry is built from particles in their stored order, so a draw order that reorders particles by view depth breaks which trail segments belong together.
- **Fix:** Do not use View Depth draw order on particle systems with trails; choose another draw order, and do not rely on particle trails on the Compatibility renderer used by web exports.
- **Signals:** Trails do not render correctly when is set to View Depth; trails are choppy, cropped
- **Self-check (static):** Find GPUParticles3D nodes with trails enabled and read Drawing > Draw Order and the renderer used by each export. Pass when: No trail-enabled particle system uses View Depth draw order, and trail effects are not required on the Compatibility renderer.
- **Concrete settings & micro-insights:**
  - Godot 4.4 solved thread: GPUParticles3D trails were choppy, cropped and connecting to other particles, on Forward+ and Mobile; accepted answer: the problem was Drawing > draw_order, because trails do not render correctly when set to View Depth; the poster noted Compatibility does not support particle trails at all.
- **Trade-off:** Other draw orders fix trails but change how overlapping transparent particles are sorted.
- **Sources:** [1](https://forum.godotengine.org/t/x/105199.json)
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.7.

### Soft particles become barely visible after an engine update (`fm_soft_particles_fade_without_requested_depth_map`)
- **Symptom:** Some of my particles became faint and hard to see after an update, while others look normal.
- **Failure class:** audio_vfx
- **Root cause:** Soft particles compute their fade from a depth texture that is only rendered when something requests it; if the camera does not request it, the fade uses missing or stale depth and the particles become too faint.
- **Fix:** When using soft particles, request the scene depth map on the camera (requestSceneDepthMap(true) in PlayCanvas), and recheck soft particles after engine upgrades.
- **Signals:** particles change opacity drastically; requestSceneDepthMap
- **Versions:** PlayCanvas engine 1.54.1 and later.
- **Self-check (static):** Find particle systems using soft particles and check that each camera rendering them requests the scene depth map; compare engine versions across upgrades. Pass when: Every camera that renders soft particles requests the scene depth map.
- **Concrete settings & micro-insights:**
  - PlayCanvas thread: after updating from engine 1.53.4 to 1.54.1, one set of particles changed opacity drastically and was barely visible; a maintainer linked the change to soft particles needing the camera to request the scene color or depth map.
  - Same thread: the fix was adding a camera script calling requestSceneDepthMap(true).
- **Trade-off:** Requesting the scene depth map adds a depth render pass cost.
- **Sources:** [1](https://forum.playcanvas.com/t/x/26264.json)
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.7.

### The muzzle flash or shot effect appears in the right place when facing right but in the wrong place when facing left (`fm_facing_flip_mirrors_sprite_but_not_effect_offset`)
- **Symptom:** When I shoot to the left, the flash and bullet come out of the wrong spot.
- **Failure class:** audio_vfx
- **Root cause:** A sprite flip only mirrors pixels around the sprite's own origin; positions of child nodes and spawn offsets are separate data, so facing changes must mirror those positions explicitly.
- **Fix:** When the character changes facing, mirror the position or offset of attached effects and spawn points (negate the x offset or set side-specific positions), not only the sprite flip.
- **Signals:** Gun Flash is in the wrong position only when shooting to the left
- **Self-check (static):** Find characters that flip sprites when changing direction and list child effect, muzzle or spawn nodes with a non-zero x offset; check that the facing code mirrors those offsets. Pass when: Every side-offset effect or spawn point is mirrored when the character faces the other way.
- **Concrete settings & micro-insights:**
  - Godot 4.3 solved thread: the gun flash and bullet were correct shooting right but wrong shooting left; the code toggled flip_h of the FireFlash but did not flip the Muzzle or FireFlash position; accepted fix sets muzzle.position.x to the mirrored offset when facing left and restores it when facing right.
- **Trade-off:** Side-specific offsets are simple but must be kept in sync if the art or muzzle position changes.
- **Sources:** [1](https://forum.godotengine.org/t/x/109855.json)
- **Linked challenges:** `same_root_cause` `fm_effect_attached_to_posed_part_points_wrong_way`: Both put a directional effect in the wrong place or direction because the attachment transform does not match the visual orientation.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.7.

### Hitting an enemy again quickly does not flash it again; the flash only restarts after the first one ends (`fm_feedback_animation_replay_ignored_while_already_playing`)
- **Symptom:** When I hit an enemy several times fast, it only flashes the first time.
- **Failure class:** audio_vfx
- **Root cause:** A play request for the animation that is already current is treated as no change, so retriggering feedback during playback does nothing unless playback is reset first.
- **Fix:** To retrigger a feedback animation, stop it first and then play it, or seek to the start, so repeated hits restart the flash.
- **Signals:** play() while this node is already playing; flash doesn't reset instantly
- **Self-check (runtime):** Trigger each hit or damage feedback twice within its duration and record whether the animation restarted from the beginning. Pass when: Repeated triggers restart the feedback animation each time.
- **Concrete settings & micro-insights:**
  - Godot 4.3 solved thread: a hit flash animation reset only when it ended instead of instantly when hit again; accepted answer: if you use AnimationPlayer.play while this node is already playing that animation the call is simply ignored; stop the animation first to reset the animation position and then play it again.
  - Same thread: the poster later found a separate delay from awaiting a 0.3 second explosion animation and replaced it with a timer.
- **Trade-off:** Restarting the flash on every hit keeps feedback responsive but can look flickery during very rapid hits.
- **Sources:** [1](https://forum.godotengine.org/t/x/95957.json)
- **Linked challenges:** `same_root_cause` `fm_one_shot_particles_restart_clears_or_fails_to_retrigger`: Both fail to show repeated feedback because a restart request is ignored or clears the effect.; `pairs_with` `fm_dead_actor_keeps_processing_or_overlapping`: Hit feedback and actor processing continue while states overlap.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.7.

### Changing the game volume does nothing to music or sounds that are already playing (`fm_global_volume_change_does_not_affect_playing_sounds`)
- **Symptom:** I move the volume slider, but the music that is playing stays just as loud.
- **Failure class:** audio_vfx
- **Root cause:** When default playback settings are copied into a sound at the moment it starts, changing the defaults later does not reach sounds that already started; those need their own live controls changed.
- **Fix:** Apply volume changes to the AudioSink or SpatialAudioSink of sounds that are already playing (set_volume), in addition to updating GlobalVolume for sounds started later.
- **Signals:** changing GlobalVolume does not affect audio that is already playing
  - Variant (bevy): Call set_volume on the AudioSink or SpatialAudioSink of playing sounds when the volume setting changes; GlobalVolume only applies to sinks created afterwards.
  - Variant (playcanvas): On overlapping slots, set volume or pitch on the playing sound instance, because slot and component changes apply to the next play.
- **Self-check (runtime):** Start music, change the global or default volume, and measure the output level of the playing music; then start a new sound and measure it. Pass when: Volume changes affect sounds already playing as well as sounds started afterwards.
- **Concrete settings & micro-insights:**
  - Bevy audio guide (Bevy 0.20): changing GlobalVolume does not affect audio that is already playing; the new value is only applied when a sink is created, and the same is true for changing PlaybackSettings on a playing entity.
  - PlayCanvas audio troubleshooting: on an overlapping slot, changes to volume and pitch apply to the next play, not to sounds already playing; set the property on the sound instance.
- **Trade-off:** Updating live sinks keeps volume responsive but requires tracking every playing sound.
- **Sources:** [1](https://taintedcoders.com/bevy/audio) [2](https://developer.playcanvas.com/user-manual/audio/troubleshooting/)
- **Linked challenges:** `same_root_cause` `fm_volume_control_misses_unrouted_sounds`: Both make a volume control seem not to work for some sounds.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.7.

### Wave 8 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Godot 4.4 changelog: fixed a leak when using audio samples instead of streams; web exports default to Sample playback since 4.3.
- Godot web Sample playback does not support AudioEffects, reverb or doppler, or procedural audio; set Playback Type to Stream to restore them, at higher latency.
- Babylon.js does not auto-start one-shot sounds that were requested before audio unlock; play them after unlocking.
- Phaser 4.0 to 4.2 HTML5 Audio never played on touch devices; fixed in 4.3.
- Unity Web: Decompress On Load clips are silent on iOS devices in Silent Mode; Compressed In Memory clips are audible.
- Godot AnimationPlayer.play ignores a call for the animation that is already playing; stop it first to restart a hit flash.
- Bevy changing GlobalVolume does not affect audio that is already playing.

## Subdomain Synopses & Meta-Thoughts

Category-level synthesis written by the subdomain leads and domain stewards over the Wave 4 worker findings. Each synopsis explains the recurring mechanism behind a group of challenges; each meta-thought records the design principle or process lesson that follows. Hypotheses are labelled and remain untested until a playtest or field report confirms them.

### D10.1 Particles and VFX backends

**Nodes:** `ch_godot_gpu_particles_compatibility_limits`, `ch_godot_cpu_gpu_particle_choice`, `ch_godot_particle_collision_misses`, `ch_godot_large_transparent_particle_renderer_cost`, `ch_unity_vfx_graph_platform_support`, `ch_godot_particle_first_emission_hitch`, `ch_unity_pso_warmup_vfx_gap`, `ch_unity_particle_prewarm_meaning`, `ch_unreal_pso_precaching_coverage`, `ch_godot_particle_preprocess_load_cost`

Particle bugs split into backend feature gaps, fill-rate cost, and first-use compilation. Godot's GLES3 particle storage warns that Compatibility drops trails, sub-emitters, manual emission, vector-field attractors and SDF collisions, and GPUParticles are unsupported on Adreno 3XX, where the engine says to use CPUParticles. emit_particle() is Forward+ and Mobile only. A Quest 2 report (Godot 4.1.1 and 4.2-beta1) had GPUParticles3D visible in the editor and absent on device under GL Compatibility, while Vulkan Mobile worked and disabling the shader cache did not help. CPUParticles2D is near feature parity but slower at large counts, and may be better on low-end or GPU-bound devices; small frequent bursts suit CPU particles, especially on web, and GPUParticles2D culls against a small default visibility_rect. Collision fails when the visibility AABB misses the collider, when fast particles meet thin colliders, or when collision_base_size (default 0.01 m) is wrong. Large smoke quads are a fill-rate problem: issue #97903 measured one grenade at 63/201, 73/206 and 74/218 lowest FPS on Forward+ versus Compatibility, and Unshaded two-grenade smoke at 167 versus 240. First emission hitch #87891 pauses the game the first time each particle type emits; changing shadow filter quality resets the cache. Godot 4.4+ can precompile by instantiating a hidden copy, but Canvas 2D is not precompiled, and Compatibility still needs one frame in the view frustum. Unity PSO tracing falls back to shader warm-up on DX11, OpenGL, OpenGL ES and WebGL, and compute shaders are not traced, so VFX Graph compute work is outside a traced collection. ParticleSystem prewarm only makes a looping system look already simulated for one loop. Unreal PSO compiles ranged from a few ms to hundreds of ms, with one shown spike of 54.1 ms; precaching coverage was incomplete in 5.3 and improved by 5.6. Godot preprocess runs the particle shader fixed_fps times per preprocessed second, so 600 at 30 fps is about 18,000 steps in one frame.

**Meta-thought:** The useful distinction is not GPU versus CPU, but which cost appears on which backend: missing features, overdraw, or a pipeline compile. Practitioners keep rediscovering that a setting named prewarm or preprocess is a simulation shortcut, not a shader warm-up, and that a renderer change or quality toggle can throw away a warmed cache. A VFX steward should ask three questions before tuning counts: does this renderer implement the feature, is the cost fill rate from large transparent quads, and has this exact pipeline state been compiled on this device.

### D10.2 Screen shake, high refresh, and reduced motion

**Nodes:** `ch_screen_shake_noise_frequency_refresh`, `ch_screen_shake_trauma_tuning_values`, `ch_directional_screen_shake_kick`, `ch_photosensitivity_flash_limits`, `ch_reduced_motion_flash_options`

Shake quality depends on how the offset is sampled and how trauma is shaped. Cinemachine notes typical noise bands of 0.1-0.5 Hz, 0.8-1.5 Hz and 3-4 Hz, and that a frequency above the frame rate aliases: 100 Hz noise at 60 fps looks choppy. Time-sampled Perlin or simplex noise stays consistent across refresh rates, while a new random offset every frame changes character with frame rate; one tutorial still recommends random offsets while squaring trauma, which is the jitter antipattern. Terry L defaults are frequency 15 (range 12-20), decay 1.5 per second (range 1.2-2), and max roll 0.05 rad, about 3 degrees; trauma 1 at decay 1.5 reaches zero in about 0.7 s. Event trauma is about 0.15-0.25 for a normal hit, 0.3-0.4 when taking damage, 0.5-0.7 for an explosion, and 1.0 for a boss hit. Endless Curse settled on 14 px, about 2 degrees, frequency 14 and decay 1.6, and lowered the trauma cap from 1.2 to 1; its reduced-shake option keeps a quarter of added trauma. Roystan uses frequency 25, recoverySpeed 1.5, traumaExponent 2, and maximumAngularShake of 2, with per-instance seeds and separate noise offsets per axis so the camera does not travel a diagonal. Mytheria replaced a 4-world-unit one-frame jump with a directional kick: a sword hit moves at most 1.6 world units, about 3 px; the kick eases in over one frame, sits inside a 4-frame hitstop, and settles within 60 ms after the freeze. Strengths include 0.65 for tree or rock, 1.6 for sword, 2.3 for heavy, and 1.8 for getting hit; kill multiplies by 1.35 and the third combo hit by 1.8; the largest measured combo offset was 1.68. Only the strongest event in a frame shakes. Photosensitivity limits: WCAG 2.3.1 allows no more than three flashes in any one second unless below thresholds; 2.3.2 disallows more than three per second regardless of size or brightness. The area threshold is 341 x 256 CSS pixels (87,296). XAG 118 defines a flash as a 10% luminance change with the darker value below 0.8, failing above about three per second over about 20% of the screen, and cites about 1 in 4,000 people. Game Accessibility Guidelines use 25% for flashes and moving patterns, 40% for static patterns, sequences longer than 5 seconds, a VR caveat, and forbid the phrase epilepsy safe. Reduced motion should be one scale: Flare Engine motionScale returns 0 and dampenedMotion defaults to 20%, scaling both amplitude and duration of later shakes. Mytheria keeps a separate screen-shake switch. Web code can skip shake when prefers-reduced-motion matches.

**Meta-thought:** High-refresh shake problems and accessibility problems share a cause: shake is often authored as a per-frame random jump. Sampling a continuous noise function by time, shaping it with trauma squared, and routing amplitude through one motion scale fixes refresh dependence and gives reduced-motion a single control. Directional kicks are a different effect from noise shake: they communicate hit direction and belong inside hitstop, so stacking both without a strongest-event rule recreates the conflict already recorded in fm_feel_effect_conflict. Comfort options should keep informational feedback and offer zero, not only a softened default.

### D10.3 Roblox sound instances, rolloff and groups

**Nodes:** `ch_roblox_sound_first_play_delay`, `ch_roblox_sound_rolloff_pop`, `ch_roblox_soundgroup_assignment_ducking`, `ch_roblox_audioplayer_autoload_ready`

Roblox first-play delay is a loading problem that returns when Sound instances are created and destroyed. The May 2026 DevForum thread says audio loads and then plays; a module that creates a Sound from an ID and deletes it when finished plays with a delay again after reload. The poster's fix stores Sound instances under ReplicatedStorage.Temp.Sounds, preloads them with ContentProvider:PreloadAsync, and plays the stored instance with the matching SoundId. Sound.IsLoaded is true when the asset is ready; Loaded fires only at load time, so IsLoaded should be checked first. AudioPlayer.AutoLoad false loads on the first play attempt, and IsReady can become false if assets are unloaded under extreme memory pressure. RollOffMode defaults to Inverse. A feature request says Inverse never reaches zero at RollOffMaxDistance, which causes pop-in and pop-out, and that InverseTapered fades to silence with the closest profile to Inverse. Creator docs also say Inverse and Linear fall silent at RollOffMaxDistance, while low RollOffMaxDistance makes Inverse and Linear cut off abruptly; the Sound API still says MaxDistance does not affect attenuation for Inverse or InverseTapered and that low MaxDistance cuts off abruptly. A Sound not parented to a BasePart or Attachment is global. SoundGroups are assigned through Sound.SoundGroup, not by parenting; Volume is a 0 to 10 multiplier. Ducking uses CompressorSoundEffect SideChain, with Threshold -80 to 0 dB, Attack and Release 0.001 to 1 s, and Ratio 1 to 50. Groups are marked legacy in favor of audio objects. AudioEmitter custom distance curves accept up to 400 distance-volume pairs.

**Meta-thought:** The practitioner workaround and the API docs agree on the mechanism: playback waits for the asset, and destroying the instance throws away the loaded state. The rolloff disagreement is worth keeping rather than smoothing: forum users hear a pop at the max distance under Inverse, while current docs describe silence at that distance. The safe product rule is InverseTapered when a hard edge is audible, plus checking parenting before tuning distances. Group bugs are usually assignment bugs, because placement controls emission and the SoundGroup property controls the mix.

### D10.4 Web Audio lookahead and beat sync

**Nodes:** `ch_web_audio_lookahead_scheduler`, `ch_web_audio_scheduler_stalls_hidden_tabs`, `ch_web_audio_visual_sync_output_timestamp`, `ch_rhythm_dsp_clock_song_position`, `ch_godot_beat_sync_clock_choice`, `ch_beatmap_timing_points_offset`

Sample-accurate timing means scheduling on the audio clock, not starting sounds when a timer fires. Chris Wilson's web.dev article says timer callbacks can be skewed by tens of milliseconds, and recommends a 25 ms scheduler interval with a 100 ms lookahead; a delayed callback around 270 ms that fired near 320 ms still did not miss scheduled notes. Output buffering ranges from low single digits of milliseconds to around 50 ms. A headless Chromium 151 measurement found start-now timers up to 2,798 ms off under 150-300 ms stalls, while lookahead stayed within 0.01 ms when idle or busy. The same 100 ms lookahead still queued 91 of 960 notes late when stalls exceeded the window, up to 185 ms with setTimeout ticks and 205 ms with worker ticks, because scheduling still ran on the blocked main thread. Hidden silent tabs are worse: after about a minute, setTimeout lookahead queued 407 of 448 notes late (median 444 ms), and after about 65 s of a longer hidden period timers ran once per 60 s, leaving 2,763 of 2,820 notes late. A worker tick avoided those hidden-tab misses. Chrome throttles background timers to at most once per second; audible audio is exempt, silent streams are not. Visuals driven by currentTime can lead the speakers: currentTime ran 41.3 ms ahead on average, and a flash fired about 33-35 ms early; getOutputTimestamp maps output position to performance.now(). Render quanta are 128 frames, about 2.9 ms at 44.1 kHz. Beat sync in Unity uses AudioSettings.dspTime, subtracts a per-song firstBeatOffset, and places notes from song position; loops must be an exact length, and the Animator can drift. Godot recommends the system clock for songs of a few minutes and playback position plus time since last mix minus output latency for longer playback, discarding values that go backwards. osu! timing uses an offset at the first downbeat and extra timing points for tempo changes; variable-BPM songs can need dozens or hundreds of points, and almost no songs use decimal BPM.

**Meta-thought:** Lookahead is a budget, not a guarantee. It absorbs ordinary timer jitter and the output buffer, but a stall longer than the window, or a hidden silent tab, still misses notes. Beat position is a second clock problem: frame time, the system clock and the audio clock drift apart, and a single BPM plus offset fails when the performance is not metronomic. The durable pattern is one audio-clock song position, note times computed from a fixed origin, visuals mapped to the audible output time, and timing points when one tempo cannot describe the file.

### D10.5 Audio latency, Android buffers, and first-play stalls

**Nodes:** `ch_android_audio_backend_low_latency_path`, `ch_android_audio_buffer_double_burst`, `ch_android_audio_crackling_glitches`, `ch_unity_audio_clip_first_play_stall`, `ch_input_to_sound_latency_measurement`

Android low latency is a path choice plus a buffer choice. Oboe uses AAudio on Android 8.1 (API 27) or higher and OpenSL ES earlier, and has a QuirksManager for device problems. The checklist is low-latency performance mode, exclusive sharing, the native rate (almost certainly 48000 Hz), Usage::Game, a data callback, no blocking in the callback, and a double buffer. OboeTester round-trip figures: all recommendations 20 ms; not low latency 205 ms; shared 26 ms; 44100 Hz through AAudio 160 ms; Oboe sample-rate conversion 23 ms; no callback on MMAP 21 ms; no callback without MMAP 62 ms; maximum buffer 53 ms. Exclusive mode is API 26+ and more likely to disconnect. Buffer size can be set only after open, the actual size may differ, and it is not supported with a callback on OpenSL ES. Buffer size is typically twice the burst; Java PROPERTY_OUTPUT_FRAMES_PER_BUFFER is the burst size. Unity Android: DSP Buffer Size Best latency, then Good if crackling; Unity 2023.1+ on Android 8.1+ uses AAudio, while older paths use OpenSL ES or AudioTrack, which that setting cannot change. Crackling is usually an underrun. CPU clock ramp after a workload increase can take about 100 ms, so a 4 ms buffer underflows; core migration can lose scheduler state. Preemption shows random glitches, fewer in airplane mode, and rising getXRunCount(); bad DSP position reporting can glitch while xrun count stays zero. Workload spikes suggest StabilizedCallback. Unity first-play freezes are separate: since 2022.2, Preload Audio Data is off by default, so the first Play decodes the clip on the main thread; Load In Background starts late instead of freezing. ADPCM is 3.5 times smaller than PCM, and Vorbis quality around 70 is a starting point. Godot issue #95528 measured about 110 ms from key press to sound on two Macs and 160 ms on a Windows PC; physics-process playback adds 0 to about 16.67 ms; disabling Windows 3D Spatial Sound saved about 50 ms; Output Latency 15 to 5 ms saved about 10 ms; mouse click was 70 ms versus 110 ms for a key on Windows.

**Meta-thought:** Latency and crackle are the same buffer seen from two sides, and the backend decides whether a buffer setting can work at all. Device measurements vary, so the OboeTester table is a ranking of mistakes, not a promise of 20 ms. First-play stalls are often asset decode, not output latency, and input-to-sound measurements mix input device, physics tick, OS effects and sleeping outputs. A latency steward should separate those causes before changing buffer size.

### D10.1 Particles, VFX Shaders & Alpha Overdraw: Effekseer integration failures, WebGPU particle budgets, trails, decal telegraphs, hit spark timing

**Nodes:** `ch_effekseer_plugin_engine_version_mismatch`, `ch_effekseer_godot_effect_sounds_silent`, `ch_effekseer_import_dependencies_scale_reimport`, `ch_effekseer_unity_render_pipeline_hookup_missing`, `ch_effekseer_unity_vr_single_pass_instanced`, `ch_effekseer_web_runtime_loading_and_state`, `ch_effekseer_license_and_sample_effect_provenance`, `ch_webgpu_particle_quality_tiers_budget`, `ch_webgpu_adaptive_pacing_resolution_first`, `ch_webgpu_particle_grid_scatter_determinism`, `ch_trail_connects_across_teleport`, `ch_trail_texture_stretch_and_segment_detail`, `ch_roblox_trail_missing_attachment`, `ch_godot_decal_telegraph_renderer_limits`, `ch_decal_projection_angle_and_layer_bleed`, `ch_telegraph_shape_timing_damage_window_mismatch`, `ch_hit_spark_timing_overlap_and_flash_frames`

Most VFX failures in this pass are integration and platform failures, not art problems. Effekseer (MIT editor, runtimes and plugins; texture and effect data CC-0, almost all contributed samples CC-0) fails by version: Godot 4 plugin releases are tied to godot-cpp lines (1.70e.3 needs Godot 4.2, 1.70e.6 needs 4.3, 1.70e.10 needs 4.4, 1.80.2 needs 4.6), and mismatches show as 'Native class EffekseerEmitter3D not found' or extension load errors. EffekseerForGodot4 1.70e.8 did not call its sound script, fixed in 1.70e.9. Imports lose textures when dependencies are missing and need a reimport; effect size is changed on the import Scale, because emitter scale may not enlarge every effect. Unity URP needs the Effekseer renderer feature and HDRP a CustomPass before anything draws; Single Pass Instanced VR drew effects in one eye or twice until PR 113. Web runtimes fail from file:// and need state reset after drawing. Intertidal (MIT) shows how to budget millions of WebGPU particles: five tiers from Lite (0.02 m cells, 1/60 s step, 0.45 M liquid particles) to Ultra (6.0 M), phones start on Lite, and pacing shrinks the picture (scales 0.75 down to 0.34) before dropping to 30 pictures per second and then slow motion. Trails streak across teleports unless cleared (Unity Clear, Godot Trail3D.clear, Roblox Trail:Clear), stretch when Unit tiling spans a changing length, and Roblox trails vanish without both attachments. Godot decal telegraphs are limited to 8 per mesh resource on Mobile and Compatibility and 64 per view on Compatibility, and stretch on walls unless Normal Fade is raised.

**Meta-thought:** Treat effects as assets with a runtime contract: plugin version, import dependencies, render-pipeline hookup, renderer feature support and clear-on-teleport. A bot should run a visibility check per export target (did effect pixels appear, in both VR eyes, after a teleport) rather than trust that an effect that plays in the editor plays everywhere.

### D10.5 Audio Latency & Platform Audio Paths, split by director lanes: output latency, underruns and dropouts, session and device lifecycle (decode stalls and beat-clock drift cross-linked)

**Nodes:** `ch_ios_silent_switch_mutes_game_audio`, `ch_ios_audio_silent_after_interruption`, `ch_ios_audio_session_mixing_and_bluetooth_route`, `ch_steam_deck_pipewire_audio_cuts_out_silent`, `ch_steam_deck_audio_crackle_after_suspend_or_load`, `ch_steam_deck_proton_garbled_audio_pipewire_config`, `ch_godot_output_latency_power_of_two_rounding`, `ch_godot_output_latency_platform_overrides`, `ch_godot_web_audio_crackle_output_latency`, `ch_godot_linux_pulseaudio_latency_reporting`, `ch_godot_pipewire_driver_selection`, `ch_godot_windows_crackling_wasapi_buffer_size`, `ch_unity_audio_stops_after_output_device_change`

Output latency lane: Godot rounds the requested output latency to the closest power-of-two frame count, so at 44100 Hz both 10 ms and 15 ms give 512 frames (11.61 ms) and both 20 ms and 30 ms give 1024 frames (23.22 ms); output_latency is ignored on Android, web defaults to 50 ms, and mix_rate is ignored on iOS and macOS. The PulseAudio driver multiplies tlength by 4 fragments because latency is tlength divided by fragments. Underrun and dropout lane: on Steam Deck, SDL3 lost all audio through PipeWire or PulseAudio when a buffer dequeue failed and marked the device disconnected, fixed by treating it as temporary; crackle threads list suspend/resume, long uptime, microphone level and WiFi power management as separate triggers, with workarounds such as restart, mic mute and PULSE_LATENCY_MSEC=30; garbled Proton audio came from missing PipeWire filter chains. Godot web crackle is handled by raising the web output latency, and a Windows WASAPI crackle came from using the wrong buffer size. Session lane: Godot iOS defaults to the Ambient category, which the Ring/Silent switch silences; iOS alarm interruptions can leave audio muted without pause or focus callbacks; Unity needs OnAudioConfigurationChanged handling to restart audio after output device changes.

**Meta-thought:** Classify 'no sound' and 'bad sound' by lane before changing settings: first play only (decode stall), every play late (output latency), crackle or silence mid-session (underrun, dropout, system audio state), or silence after an OS event (session, interruption, device change). Each lane has a different check: play twice, read effective latency, soak and suspend, and trigger the OS event.

### Wave 7 Audio and visual effects failures (audio_vfx)

**Nodes:** `fm_sound_restarted_every_frame_inaudible`, `fm_sound_cut_off_when_owner_or_scene_freed`, `fm_audio_player_not_in_tree_or_stream_unassigned`, `fm_positional_sound_inaudible_listener_or_range`, `fm_audio_output_path_not_connected`, `fm_spatial_sound_follow_or_clone_loses_spatial_settings`, `fm_looping_music_restarted_by_stream_reassign`, `fm_global_sounds_stack_on_scene_restart`, `fm_volume_control_misses_unrouted_sounds`, `fm_linear_slider_written_directly_to_decibel_volume`, `fm_mixer_exposed_parameter_set_too_early_or_locks_snapshots`, `fm_audio_output_device_lost_or_changed_no_recovery`, `fm_particle_draw_pass_mesh_missing`, `fm_particle_visibility_bounds_cull_effect`, `fm_one_shot_particles_restart_clears_or_fails_to_retrigger`, `fm_disabled_emitter_leaves_live_particles_or_never_stops`, `fm_particle_effect_spawned_under_moving_or_freed_parent`, `fm_sub_emitter_target_no_longer_emits_on_its_own`, `fm_particle_texture_missing_or_without_alpha_draws_squares`, `fm_transparent_particles_write_depth_and_occlude`, `fm_material_shader_unavailable_renders_pink_error`, `fm_flat_particles_edge_on_to_camera_invisible`, `fm_edited_generated_particle_shader_fails_on_some_gpus`, `fm_third_party_vfx_ignores_layer_or_lags_transform`, `fm_time_scale_audio_pitch_coupling_differs_by_engine`, `fm_particles_and_waits_follow_scaled_time`, `fm_time_scale_speedup_stretches_physics_step`

Silent audio is usually not a missing file: the sound is restarted every frame so only its first instant plays, the player is freed with its owner or scene, the player is detached or has no stream, the listener is missing or out of range, or a graph link to the output is missing. Music restarts or stacks when scene entry reassigns the stream or adds another global instance. Volume controls miss sounds left on the default bus or group, linear sliders written as decibels barely change loudness, and Unity mixer parameters set from script stop following snapshots. Particles vanish when there is no draw pass, the visibility box is too small, a one-shot is retriggered wrongly, or flat quads are edge-on; they look like squares when the texture is missing, lacks alpha, or writes depth. Slow motion does not change Godot audio speed unless AudioServer.playback_speed_scale is set, and scaled time freezes particles unless they use unscaled time.

**Meta-thought:** Most of these fail silently, so the checks that catch them are structural: count listeners, trace routing from source to output and to the bus a control changes, check players are in the tree with audio assigned, and check particle draw passes and textures. Runtime checks are needed for restarts, stacking, one-shot retriggers and device changes, where the bug only appears across frames or scene changes.

### Wave 8 Audio and visual effects failures (audio_vfx)

**Nodes:** `fm_godot_web_sample_playback_memory_leak`, `fm_godot_web_sample_playback_bypasses_bus_effects`, `fm_audio_url_query_string_breaks_format_detection`, `fm_streaming_sound_cannot_replay_after_page_hidden_safari`, `fm_oneshot_sound_before_unlock_never_starts`, `fm_phaser_html5_audio_touch_unlock_misses_later_audio`, `fm_sound_effect_late_from_decode_cost_or_leading_silence`, `fm_parallel_loops_drift_apart_without_gapless_looping`, `fm_assigning_stream_cuts_off_playing_sound`, `fm_same_sound_triggered_by_multiple_instances_doubles`, `fm_slot_without_overlap_restarts_repeated_sound`, `fm_summed_overlapping_sounds_clip_and_distort`, `fm_stop_cuts_waveform_causing_pop`, `fm_focus_handler_starts_music_that_overlaps_current_track`, `fm_sounds_keep_playing_after_scene_switch_shared_audio_engine`, `fm_trail_points_added_in_moving_parent_space`, `fm_effect_follows_target_but_top_level_uses_global_transform`, `fm_custom_particle_shader_never_deactivates_expired_particles`, `fm_particle_acceleration_relative_to_moving_emitter_changes_effect`, `fm_pooled_gpu_particles_restart_delayed_until_slots_recycle`, `fm_particle_alignment_applied_one_frame_after_spawn`, `fm_particle_trails_broken_by_view_depth_draw_order`, `fm_soft_particles_fade_without_requested_depth_map`, `fm_facing_flip_mirrors_sprite_but_not_effect_offset`, `fm_feedback_animation_replay_ignored_while_already_playing`, `fm_global_volume_change_does_not_affect_playing_sounds`

Most audio and effect glitches this wave come from a layer between the game and the output that behaves differently from what the game assumes. On the web, browser rules and browser mixing paths decide whether sound is heard: one-shot sounds started before unlock are dropped, HTML5 audio on touch stays locked for later scenes, streamed media elements on Safari fail to resume, query strings hide file extensions, and Godot's web sample playback skips bus effects and leaked memory in 4.3. Latency and drift come from content and looping details: compressed decode cost, leading silence, and loop restarts that are not gapless. Cut-offs and doubling come from one voice being reused (stream reassignment, slots without overlap) or from a trigger that is not scoped to one instance. Effects and trails go missing or land wrong because of coordinate spaces (local versus world trail points, Top Level), draw order, missing depth maps, custom shaders that never retire particles, and GPU pools that recycle late. Feedback animations ignore a replay of the animation already playing.

**Meta-thought:** The checks that catch most of these are structural and can run without the creator: list web playback types, unlock handling and sound URLs; inspect clip formats and leading silence; find players or slots that restart or replace a playing sound; check trail and effect parents for Top Level and coordinate conversion; check particle draw order, depth requests and custom shader lifetime handling; and retrigger each feedback animation during playback. Runtime browser tests on Safari/iPad and Android catch the platform-specific cases.

### Wave 42 domain synopsis: D10

D10: Audio and effects fail silently when placement, execution side or a hidden limit is wrong.

**Domain meta-thought (steward-D10):** Check where an audio or effect object lives, which side runs it, and the engine limits on its settings before replacing assets.

### Wave 42: Spatial audio that is silent because of placement or execution context (syn_D10_3_w42)

*D10.3 SFX Variation, Voices, Mix & Loudness; synthesized for lead-D10-3 and steward-D10.*

Silent or wrong audio often comes from where the audio object lives or runs, not from the sound asset. Roblox AudioEmitter and AudioListener objects need a parent that has a world position, or a valid PositionInstance, and AudioAnalyzer returns zero on the server because audio processing is disabled there. In three.js, max distance only applies to the linear distance model, and in Phaser play() restarts a sound from the start and one instance cannot overlap itself.

**Setup conditions:** phaser (4.3.0), roblox (creator docs, January 1, 2027), threejs (r188).

**Nodes:** `ch_roblox_audioemitter_silent_when_parent_has_no_position`, `ch_roblox_audiolistener_hears_nothing_when_parent_has_no_position`, `ch_roblox_audioanalyzer_zero_on_server`, `ch_threejs_positional_maxdistance_only_linear_model`, `ch_phaser_sound_play_restarts_from_start`.

**Backlog assignments:** `D10.3-001`.

**Meta-thought:** When audio is silent, check the parent, the execution side and the distance model before replacing the sound file.

**Hypotheses:** Consider but test: a startup scan that lists audio objects whose parents lack a position could catch silent emitters before playtests.

### Wave 42: Loop and autoplay settings that apply later or only locally (syn_D10_4_w42)

*D10.4 Adaptive Music, Loops & Transitions; synthesized for lead-D10-4 and steward-D10.*

Loop and autoplay settings are easy to misread. Roblox AudioPlayer.AutoPlay only applies to locally created or deserialized players, and a looped Sound does not wrap a TimePosition past its length, while pausing does not reset TimePosition. three.js loop points apply on the next play, and a loopEnd of 0 loops the whole buffer.

**Setup conditions:** roblox (creator docs, January 1, 2027), threejs (r188).

**Nodes:** `ch_roblox_audioplayer_autoplay_skipped_for_replicated_players`, `ch_roblox_sound_timeposition_past_length_does_not_wrap`, `ch_threejs_audio_loop_points_apply_on_next_play`.

**Backlog assignments:** `D10.4-001`.

**Meta-thought:** Set loop and start conditions before playback begins, and test replicated copies separately from locally created ones.

**Hypotheses:** 

### Wave 42: Particle settings with hidden limits (syn_D10_1_w42)

*D10.1 Particles, VFX Shaders & Alpha Overdraw; synthesized for lead-D10-1 and steward-D10.*

Particle settings can be ignored or capped. Babylon.js GPU particle gradients that depend on duration need targetStopDuration, and remap or ramp gradients are not supported on the GPU path. Roblox caps particle Lifetime at 20 seconds.

**Setup conditions:** babylon (9.40.0), roblox (creator docs, January 1, 2027).

**Nodes:** `ch_babylon_gpu_particle_gradients_need_target_stop_duration`, `ch_roblox_particle_lifetime_capped_at_20_seconds`.

**Backlog assignments:** `D10.1-001`.

**Meta-thought:** Check engine limits and prerequisites for effect settings before tuning art.

**Hypotheses:** 

### Wave 42 cross-domain links

- `ch_roblox_audioemitter_silent_when_parent_has_no_position` (D10) **pairs_with** `ch_roblox_audio_api_missing_wire_silent_emitter` (D08): A silent emitter can come from missing wires or from a parent without a position.
- `ch_roblox_sound_timeposition_past_length_does_not_wrap` (D10) **pairs_with** `ch_roblox_sound_ended_not_fired_for_looped_or_stopped_sounds` (D08): Both concern looped or stopped Roblox Sound playback state.
- `ch_roblox_particle_lifetime_capped_at_20_seconds` (D10) **pairs_with** `domain_d08` (D08): Domain guidance for this challenge.

### Wave 47 domain synopsis: D10

D10: Recording, voice input, point size, instance color and sub-emitters can fail because of a disabled input setting, a missing thread, a client-side assignment, a renderer limit or a circular sub-emitter.

**Domain meta-thought (steward-D10):** Check the audio input setting, web thread mode and which side assigns networked audio, and match effect setup to the renderer.

### Wave 47: Recording and voice input that depend on a setting, thread or server assignment (syn_D10_5_w47)

*D10.5 Audio Latency & Platform Audio Paths; synthesized for lead-D10-5 and steward-D10.*

Audio input fails quietly when a project setting, a thread, or the side that assigns a networked property is wrong. Godot microphone recording produces empty files unless Audio > Driver > Enable Input is on, and iOS also needs a session category that includes recording. Godot 4.8 AudioEffectRecord always starts an IO thread, so it fails in a single-threaded web export; the fix landed after 4.8-stable. Roblox AudioDeviceInput.Player and AccessType should be assigned from the server to replicate, except that a client may set Player to the local player. Phaser before 4.3.0 left Web Audio unlock listeners behind if the game was destroyed before the first gesture.

**Setup conditions:** godot (4.8 docs), phaser (4.3.0 and master b53cd9c), roblox (creator-docs 5ed90bf).

**Nodes:** `ch_godot_microphone_recording_empty_without_enable_input`, `ch_godot_audioeffectrecord_fails_in_single_thread_web_export_4_8`, `ch_roblox_audiodeviceinput_player_set_locally_does_not_replicate`, `ch_phaser_webaudio_destroy_before_unlock_leaves_listeners`.

**Backlog assignments:** `D10.5-015`.

**Meta-thought:** Check the input setting, the web thread mode and which side assigns a networked audio property before debugging the audio content itself.

**Hypotheses:** 

### Wave 47: Point, color and sub-emitter effects that ignore the requested look (syn_D10_1_w47)

*D10.1 Particles, VFX Shaders & Alpha Overdraw; synthesized for lead-D10-1 and steward-D10.*

A visual effect can ignore a size, color or spawn setting because of a renderer limit or a circular setup. WebGPURenderer draws point primitives at one pixel, so larger points need an instanced Sprite. BatchedMesh.setColorAt() called for the first time after the first WebGPURenderer frame needs material.needsUpdate. A Godot particle system that is its own sub-emitter, or part of a recursive sub-emitter setup, does not spawn.

**Setup conditions:** godot (4.8 docs), threejs (r188 and dev 631b2cb).

**Nodes:** `ch_threejs_webgpu_points_always_one_pixel`, `ch_threejs_batchedmesh_setcolorat_after_first_render_needs_material_update`, `ch_godot_particle_that_is_its_own_subemitter_does_not_spawn`.

**Backlog assignments:** `D10.1-016`.

**Meta-thought:** Match the effect setup to the renderer that draws it, and keep sub-emitter links pointing at a different particle system.

**Hypotheses:** 

### Wave 47 cross-domain links

- `ch_godot_audioeffectrecord_fails_in_single_thread_web_export_4_8` (D10) **pairs_with** `ch_godot_web_export_threads` (D04): Both depend on whether a Godot web export uses threads.
- `ch_roblox_audiodeviceinput_player_set_locally_does_not_replicate` (D10) **pairs_with** `ch_roblox_experience_notification_prompt_requires_canprompt_check` (D15): Both are Roblox client and server boundaries where a call works only on the correct side.
- `ch_threejs_webgpu_points_always_one_pixel` (D10) **pairs_with** `fm_webgl_point_sprites_do_not_shrink_with_distance` (D08): Both concern point size not matching the requested appearance.
- `ch_threejs_batchedmesh_setcolorat_after_first_render_needs_material_update` (D10) **pairs_with** `ch_threejs_instancedmesh_updates_need_needsupdate` (D08): Both are three.js instanced color or transform updates that need an update flag.

### Wave 50 domain synopsis: D10

D10: Particle start and stop, default instance alpha, font cache pages, Graphics buffers and Spine toggles can draw the wrong effect or leak GPU memory.

**Domain meta-thought (steward-D10):** Test particle lifetime, default instance alpha, font pages, repeated clears and same-frame animation toggles.

### Wave 50: Particles, fonts, alpha and shader state that draw the wrong effect (syn_D10_1_w50)

*D10.1 Particles, VFX Shaders & Alpha Overdraw; synthesized for lead-D10-1 and steward-D10.*

Visual bugs here come from particle lifetime, draw state, font cache pages, GPU buffers and default VR models. Armory CPU particles restarted when start() was called while already emitting, and stop() removed particles that were already alive. GameMaker particle angles set in Pre-Draw were wrong for non-global systems, and draw_set_alpha did not consistently affect default instance drawing; the fixed rule is that it does not affect default instance drawing. Dynamic font glyphs drawn through font_cache_glyph and font_get_texture could come from the wrong cache page. Cocos Graphics leaked an index buffer on clear, and native Spine could flicker when disabled and enabled in the same frame. OpenGL user shaders in GameMaker saw stale fog and alpha test uniforms. WebGL flat varyings come from the last vertex by default. Roblox VR controller models default to transparent.

**Setup conditions:** armory (armory_legacy de80adb), cocos (Cocos engine v3.8.9 branch 14bdffb, after release 3.8.8), gamemaker (GameMaker bug tracker and manual 1deab73), roblox (creator-docs 5ed90bf), webgl (Khronos WebGL extensions 2b9666b).

**Nodes:** `ch_armory_particle_start_restarts_already_emitting_system`, `ch_armory_particle_stop_removes_particles_immediately`, `ch_gamemaker_particle_system_angle_wrong_in_pre_draw`, `ch_gamemaker_draw_set_alpha_ignored_by_default_instance_draw`, `ch_gamemaker_dynamic_font_glyph_from_wrong_cache_page`, `ch_cocos_graphics_clear_leaks_index_buffer`, `ch_cocos_spine_flickers_when_disabled_and_enabled_same_frame`, `ch_gamemaker_opengl_user_shader_sees_stale_fog_and_alpha_test`, `ch_webgl_flat_varyings_come_from_last_vertex`, `ch_roblox_vr_controller_models_default_to_transparent`.

**Backlog assignments:** `D10.1-017`.

**Meta-thought:** Test particle start and stop, default instance alpha, font cache pages, repeated Graphics clears, and same-frame Spine toggles.

**Hypotheses:** 

### Wave 50 cross-domain links

- `ch_gamemaker_opengl_user_shader_sees_stale_fog_and_alpha_test` (D10) **pairs_with** `ch_gamemaker_opengl_mrt_target_zero_surface_unusable` (D07): Both are GameMaker OpenGL rendering bugs fixed in 2026.2.
- `ch_roblox_vr_controller_models_default_to_transparent` (D10) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.

### Wave 53 domain synopsis: D10

**OpenXR state must be read from the runtime, not assumed (syn_D10_agnostic_w53):** Conformance automation, user presence, visibility masks and eye gaze can be delayed, unavailable or inactive. Check the reported state and handle the missing case.

**Nodes:** `ch_openxr53_visibility_mask_zero_counts_when_unavailable`

**Cocos Creator fixes may be on the v3.8.9 branch but not in 3.8.8 (syn_D10_cocos_w53):** Layout, sliders, tilemaps, particles, meshes and native iOS builds fail in specific cases. Check whether the installed version contains the fix, and treat unmerged workarounds as consider-but-test.

**Nodes:** `ch_cocos53_particle2d_long_lifetime_color_never_changes`, `ch_cocos53_particle_system_does_not_play_at_low_fps`, `ch_cocos53_native_sprite_alpha_does_not_change`

**SpriteKit defaults can silently disable lights, contacts and music use (syn_D10_ios_w53):** Lighting and contact masks default to zero, and playSoundFileNamed is for short sounds. Set the masks and use a music player for background music.

**Nodes:** `ch_ios53_spritekit_light_does_not_light_sprite_by_default`, `ch_ios53_spritekit_playsound_not_for_music`

**PixiJS and @pixi/sound fixes depend on the installed release (syn_D10_pixijs_w53):** Audio state, filters, textures, hit tests and WebGPU paths fail in specific cases. Update to a build that contains the fix, and keep a regression check for the reported case.

**Nodes:** `ch_pixisound53_looping_region_progress_wrong`, `ch_pixisound53_complete_and_loaded_options_not_called_after_play`, `ch_pixisound53_reverb_filter_change_not_heard_while_in_use`, `ch_pixisound53_ios_silent_after_interruption`, `ch_pixisound53_app_pause_while_blurred_lost_on_focus`, `ch_pixisound53_blur_pause_not_undone_after_autopause_off`, `ch_pixisound53_sine_tone_exceeds_full_scale`, `ch_pixisound53_instance_filters_changed_while_paused_throw`, `ch_pixisound53_stop_listener_stopping_again_throws`, `ch_pixisound53_close_leaves_sounds_outside_library_playing`, `ch_pixisound53_play_into_paused_sound_is_heard`, `ch_pixisound53_isplaying_true_while_paused`, `ch_pixisound53_cleared_filters_stay_connected`, `ch_pixisound53_html_audio_plays_after_immediate_stop`, `ch_pixisound53_loop_lost_after_pause_and_resume`, `ch_pixisound53_muted_instance_audible_after_resume`, `ch_pixijs53_graphics_clone_loses_custom_shader`, `ch_pixijs53_blurfilter_destroy_leaves_blur_passes`, `ch_pixijs53_bitmaptext_sdf_shader_leak_on_text_update`, `ch_pixijs53_firefox_webgpu_hdr_cube_fails`, `ch_pixijs53_htmltext_texture_smaller_than_image`, `ch_pixijs53_drop_shadow_copy_visible_at_low_resolution`, `ch_pixijs53_shared_antialiased_texture_loses_earlier_draws`, `ch_pixijs53_blend_filter_backdrop_misaligned_at_other_resolutions`, `ch_pixijs53_particle_undefined_options_override_defaults`, `ch_pixijs53_webgpu_add_and_erase_blend_differ_from_webgl`

**Roblox Studio simulation and sound settings can mislead tests or players (syn_D10_roblox_w53):** Network Simulator presets apply only after Apply, and sound roll-off and volume settings can sound abrupt or overwhelming. Check the setting before trusting the result.

**Nodes:** `ch_roblox53_sound_volume_above_two_overwhelming`

**Unreal tests and audio depend on setup, plugins and collision (syn_D10_unreal_w53):** Automation tests need independent setup, and occlusion, volumes and ambient loops depend on settings. Check the documented requirement before changing the scene.

**Nodes:** `ch_unreal53_occlusion_uses_simple_collision`, `ch_unreal53_audio_gameplay_volumes_plugin_disabled_by_default`, `ch_unreal53_ambient_sound_plays_once_unless_looping`

**Wave 53 cross-domain links:**

- `ch_ios53_spritekit_light_does_not_light_sprite_by_default` (D10) **pairs_with** `ch_ios53_spritekit_contact_callback_missing_default_mask` (D03): Both SpriteKit features do nothing because a category bit mask defaults to zero.

### Cross-domain links

Typed edges that connect this domain to other domains after the Wave 4 merge. Hypothesis links are untested.

- `ch_android_audio_crackling_glitches` (D10) **pairs_with** `ch_mobile_thermal_budget` (D13): Thermal and scheduler behavior affect real-time audio.
- `ch_directional_screen_shake_kick` (D10) **pairs_with** `ch_hitstop_scope_and_duration` (D06): Shake is hidden inside the hitstop window.
- `ch_feel_words_to_tuning_parameters` (D01) **pairs_with** `ch_hit_impact` (D10): 'Juicy' maps to hitstop, shake, squash and flash values.
- `ch_godot_canvas_2d_pipeline_not_precompiled` (D13) **pairs_with** `ch_godot_particle_first_emission_hitch` (D10): First GPU particle emission hitch overlaps 2D canvas pipeline compilation.
- `ch_godot_gpu_particles_compatibility_limits` (D10) **pairs_with** `ch_godot_web_export_threads` (D04): Web exports use the Compatibility renderer.
- `ch_godot_large_transparent_particle_renderer_cost` (D10) **fails_via** `fm_alpha_overdraw_drop` (router): Large overlapping transparent quads exhaust fill rate.
- `ch_godot_particle_collision_misses` (D10) **pairs_with** `ch_ccd_thin_wall_tunneling` (D06): Same thin-collider tunneling pattern as physics bodies.
- `ch_godot_particle_first_emission_hitch` (D10) **fails_via** `fm_pipeline_compile_stutter` (D13): First use compiles the particle pipeline.
- `ch_godot_particle_first_emission_hitch` (D10) **pairs_with** `ch_pipeline_stutter` (D13): Particle hitches are pipeline compilation stutter.
- `ch_greybox_placeholder_feedback_bias` (D02) **pairs_with** `ch_hit_impact` (D10): Impact feedback is part of what testers judge.
- `ch_horror_tension_release_pacing` (D03) **pairs_with** `ch_adaptive_music` (D10): Music and silence shape tension.
- `ch_input_to_sound_latency_measurement` (D10) **pairs_with** `ch_fixed_timestep_input` (D05): Physics-tick input adds up to one tick of delay.
- `ch_match3_cascade_timing` (D03) **pairs_with** `ch_sfx_mix_control` (D10): Cascade combos drive escalating sound feedback.
- `ch_metal_binary_archive_gpu_os_match` (D13) **pairs_with** `ch_unreal_pso_precaching_coverage` (D10): Unreal PSO precaching is the engine-side counterpart to harvested Metal archives.
- `ch_reduced_motion_flash_options` (D10) **pairs_with** `ch_camera_comfort_motion` (D06): Camera comfort options overlap reduced motion.
- `ch_reduced_motion_flash_options` (D10) **pairs_with** `ch_input_accessibility_options` (D11): Accessibility settings belong in one menu.
- `ch_roblox_audioplayer_autoload_ready` (D10) **pairs_with** `ch_roblox_mobile_memory_oom` (D13): Memory pressure can unload audio assets.
- `ch_roblox_microprofiler_gpu_wait_attribution` (D13) **pairs_with** `ch_particle_alpha_overdraw` (D10): Fill rate can raise GPU time without a high draw-call count.
- `ch_roblox_sound_first_play_delay` (D10) **pairs_with** `ch_roblox_streaming_waitforchild` (D13): Roblox asset availability timing.
- `ch_roblox_sound_rolloff_pop` (D10) **fails_via** `fm_audio_clipping_misplaced_sources` (router): Wrong rolloff or parenting misplaces perceived sound.
- `ch_screen_shake_noise_frequency_refresh` (D10) **pairs_with** `ch_interpolation_damping` (D05): Frame-rate-dependent smoothing has the same root cause.
- `ch_screen_shake_noise_frequency_refresh` (D10) **pairs_with** `ch_screen_shake_trauma_curve` (D06): Trauma sets amplitude; noise sampling sets the motion.
- `ch_unity_graphics_state_collection_warmup` (D13) **pairs_with** `ch_unity_pso_warmup_vfx_gap` (D10): Same Unity PSO warm-up gap, written from the VFX side.
- `ch_unity_pso_warmup_vfx_gap` (D10) **pairs_with** `ch_pipeline_stutter` (D13): Same first-use pipeline compilation problem.
- `ch_unity_vfx_graph_platform_support` (D10) **pairs_with** `ch_android_vulkan_fallback` (D13): Android graphics API choice decides compute support.
- `ch_unreal_pso_precaching_coverage` (D10) **fails_via** `fm_pipeline_compile_stutter` (D13): Unprecached PSOs compile at first draw.
- `ch_unreal_pso_precaching_coverage` (D10) **pairs_with** `ch_pipeline_stutter` (D13): PSO compilation stutter on Unreal.
- `ch_web_audio_interrupted_resume` (D05) **pairs_with** `ch_web_audio_autoplay_unlock` (D10): Both depend on audio context state and user gestures.
- `ch_web_audio_scheduler_stalls_hidden_tabs` (D10) **pairs_with** `ch_webxr_visibility_pause` (D18): Hidden or inactive sessions change timer behavior.
- `ch_web_hidden_tab_raf_and_timers` (D05) **pairs_with** `ch_web_audio_scheduler_stalls_hidden_tabs` (D10): Hypothesis, untested (D10): hidden-tab throttling measured for audio schedulers.
- `ch_decal_projection_angle_and_layer_bleed` (D10) **pairs_with** `ch_boss_telegraph_fairness` (D06): A distorted telegraph misleads players about the danger area.
- `ch_effekseer_license_and_sample_effect_provenance` (D10) **pairs_with** `ch_royalty_free_music_attribution` (D15): Asset license provenance checks apply to effects as well as music.
- `ch_godot_web_audio_crackle_output_latency` (D10) **pairs_with** `ch_godot_web_export_threads` (D04): Thread support changes web audio mixing behavior.
- `ch_ios_audio_silent_after_interruption` (D10) **pairs_with** `ch_web_audio_interrupted_resume` (D05): Interruptions leave audio silent on web too.
- `ch_steam_deck_audio_crackle_after_suspend_or_load` (D10) **pairs_with** `ch_steam_deck_default_config_30fps_verified` (D13): Steam Deck compatibility checks should include audio after suspend and under load.
- `ch_steam_deck_pipewire_audio_cuts_out_silent` (D10) **pairs_with** `ch_steam_deck_proton_compat_test_matrix` (D14): Deck compatibility testing should include long audio soaks.
- `ch_telegraph_shape_timing_damage_window_mismatch` (D10) **pairs_with** `ch_boss_telegraph_fairness` (D06): Same fairness rules, with hitbox-vs-visual timing checks.
- `ch_telegraph_shape_timing_damage_window_mismatch` (D10) **pairs_with** `ch_hitbox_hurtbox_separation` (D06): Hitboxes must match what the player sees.
- `ch_trail_connects_across_teleport` (D10) **pairs_with** `ch_godot_interpolation_reset_order` (D05): Teleport streaks also come from interpolation resets.
- `ch_trail_connects_across_teleport` (D10) **same_root_cause** `ch_raycast_vehicle_suspension_teleport_damper_kick` (D03): Systems that keep motion history must reset it on teleport or respawn.
- `ch_trail_connects_across_teleport` (D10) **pairs_with** `ch_threadfit_unity_fixed_step_and_teleport` (D09): Cloth also jumps after teleports unless reset.
- `ch_unity_gsc_warmup_fallback_cache_miss_trace` (D13) **pairs_with** `ch_unity_pso_warmup_vfx_gap` (D10): Cache-miss tracing finds states that GraphicsStateCollection warm-up did not cover.
- `ch_unreal_editor_hardware_gate_shader_compile` (D04) **pairs_with** `ch_unreal_pso_precaching_coverage` (D10): Shader and PSO hitches at runtime.
- `ch_unreal_pso_precaching_incomplete_combine_bundled` (D13) **same_root_cause** `ch_unreal_pso_precaching_coverage` (D10): Same PSO precaching coverage gap from the same guide; this node adds -logPSO, ExcludePrecachePSO and a driver-cache-clear check.
- `ch_webgpu_particle_quality_tiers_budget` (D10) **pairs_with** `ch_godot_web_no_webgpu_or_csharp` (D04): Engine web exports may not expose WebGPU.
- `fm_pygbag_ios_start_prompt_and_audio` (D04) **pairs_with** `ch_ios_silent_switch_mutes_game_audio` (D10): Check the iOS silent switch when a game on iPhone has no sound.
- `fm_pygbag_ios_start_prompt_and_audio` (D04) **pairs_with** `ch_roblox_sound_first_play_delay` (D10): First-play audio delays on other platforms.
- `fm_global_sounds_stack_on_scene_restart` (D10) **same_root_cause** `ch_unity_dontdestroyonload_duplicate_managers` (D13): Unity duplicate persistent music managers are the same stacking mechanism.
- `fm_material_shader_unavailable_renders_pink_error` (D10) **pairs_with** `ch_unity_shader_stripping_substitutes_similar_variant` (D13): Stripping can substitute a similar variant instead of showing the error shader.
- `fm_particle_visibility_bounds_cull_effect` (D10) **pairs_with** `fm_skinned_mesh_disappears_stale_bounds` (D09): Bounds that are smaller than the visible content cull it.
- `fm_particles_and_waits_follow_scaled_time` (D10) **pairs_with** `ch_unity_death_screen_timescale_softlock` (D02): Timers that restore time scale must use unscaled time.
- `fm_pooled_physics_body_keeps_velocity` (D06) **pairs_with** `ch_trail_connects_across_teleport` (D10): Trail reset on reuse.
- `fm_time_scale_speedup_stretches_physics_step` (D10) **same_root_cause** `ch_ccd_thin_wall_tunneling` (D06): Raising time scale lengthens each physics step, so swept or continuous detection matters more.
- `fm_web_export_renderer_not_supported_black_screen` (D08) **pairs_with** `ch_godot_gpu_particles_compatibility_limits` (D10): Compatibility renderer feature limits on web.
- `fm_feedback_animation_replay_ignored_while_already_playing` (D10) **pairs_with** `fm_dead_actor_keeps_processing_or_overlapping` (D02): Hit feedback and actor processing continue while states overlap.
- `fm_foliage_alpha_overdraw_disables_early_z` (D13) **pairs_with** `ch_particle_alpha_overdraw` (D10): Alpha overdraw from large transparent particles.
- `fm_game_level_pause_survives_scene_switch` (D02) **same_root_cause** `fm_sounds_keep_playing_after_scene_switch_shared_audio_engine` (D10): State owned above the scene survives a scene switch unless cleaned up.
- `fm_godot_web_sample_playback_memory_leak` (D10) **pairs_with** `ch_soak_test_memory_leaks` (D14): Soak tests catch audio playback memory growth.
- `fm_godot_web_sample_playback_memory_leak` (D10) **same_root_cause** `fm_godot_ios_web_silent_reload_audio_or_streaming` (D13): Both are Godot web audio regressions that end in a crashed or reloaded browser tab; this one is the 4.3 sample leak, the other the 4.4.1 iOS WebKit leak.
- `fm_godot_web_sample_playback_memory_leak` (D10) **pairs_with** `fm_wasm_heap_growth_contiguous_block_mobile` (D13): Web export memory growth can exhaust the browser tab.
- `fm_handler_registered_repeatedly` (D11) **pairs_with** `fm_same_sound_triggered_by_multiple_instances_doubles` (D10): One event producing repeated reactions from duplicate handlers or instances.
- `fm_streaming_sound_cannot_replay_after_page_hidden_safari` (D10) **same_root_cause** `ch_web_audio_interrupted_resume` (D05): Both leave web audio silent after the page is hidden; here the cause is the streamed media element on Safari, not a suspended AudioContext.
- `fm_preferred_text_size_ignored_or_capped_by_text_settings` (D11) **pairs_with** `ch_reduced_motion_flash_options` (D10): Roblox GuiService exposes the text size, reduced motion and transparency preferences together.
- `fm_godot_alpha_material_joins_transparent_pass_sorted_by_aabb` (D08) **same_root_cause** `fm_transparent_particles_write_depth_and_occlude` (D10): Both are transparent-pass ordering problems where a transparent surface hides something that should be visible.
- `fm_animation_restarted_every_frame_shows_first_frame` (D09) **same_root_cause** `fm_sound_restarted_every_frame_inaudible` (D10): Same mechanism: restarting playback every frame keeps it at the start.
- `fm_phaser_matter_runs_fast_on_high_refresh_displays` (D06) **same_root_cause** `fm_time_scale_speedup_stretches_physics_step` (D10): Both change physics speed through the step size.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_vfx_sfx`, `qr_performance` (Triggers A & B).
- **Detailed References:** [ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md) · [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md)
- **Challenge Nodes:** `ch_platformer_forgiveness`, `ch_hit_impact`, `ch_stacking_feel_effects`, `ch_adaptive_music`, `ch_sfx_mix_control`, `ch_gapless_audio_loop`, `ch_particle_alpha_overdraw`, `ch_mobile_audio_latency`, `ch_web_audio_autoplay_unlock`, `ch_sfx_repetition_variation`, `ch_sfx_voice_budget`, `ch_rhythm_latency_calibration` (look up with `scripts/qr.py --id` or `--neighbors`).

### Wave 15 challenge nodes (1)

Merged from the Wave 15 research streams (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **A Unity explosion effect is instantiated when an enemy is hit, but no particles appear** (`fm_unity_instantiated_particle_effect_not_playing_on_awake`; engine unity; platforms web, pc, mobile, console; code type csharp; game types any)
  - Symptom: When I shoot the enemy it disappears, but the explosion particles never show, and the console shows no errors.
  - Fix: If OnParticleCollision runs (its debug log appears), the hit detection works. Check whether the instantiated effect object appears in the Hierarchy. If it is there but shows no particles, the Particle System may have Play On Awake disabled: enable it, or keep the instantiated ParticleSystem and call Play() on it. If it still shows nothing, drag the prefab into the scene and preview it in the Scene view, and make sure the effect spawns in front of the camera and inside its viewport.
  - Root cause: Instantiating a particle prefab creates the object but does not guarantee playback; without Play On Awake or an explicit Play call, the object exists but emits nothing.
  - Self-check (runtime): Trigger the hit and check the Hierarchy for the effect instance and whether its particle count rises above zero. Pass when: The effect instance appears and emits particles within one frame of the hit.
  - Sources: https://community.gamedev.tv/t/galaxy-strike-problem-instantiation-not-working/254977

### Wave 16 challenge nodes (3)

Merged from verified local-triage drafts (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Cocos Creator 3.8.6 crashes on Android when a particle node is deactivated and reactivated in the same pass** (`fm_cocos_android_particle_node_active_toggled_twice_crashes`; engine cocos; platforms mobile; code type js_ts; game types any)
  - Symptom: Switching particle effects crashes the Android build, while the editor and browser run fine.
  - Fix: Set each particle node's active flag once per switch, true only for the target and false for the rest, instead of deactivating all and then reactivating one.
  - Root cause: Toggling a node's activation off and back on within one frame can leave native render state inconsistent.
  - Self-check (runtime): On an Android device, switch between the particle nodes repeatedly. Pass when: No crash occurs.
  - Sources: https://forum.cocos.org/t/topic/169014
- **Movement along a Bezier curve changes speed** (`fm_bezier_motion_speed_varies_with_parameter`; engine cocos; platforms mobile; code type swift_objc; game types any)
  - Symptom: An object moving along a Bezier curve speeds up and slows down.
  - Fix: Advance the curve parameter by the desired distance divided by the length of the curve's derivative at that point.
  - Root cause: A Bezier curve's parameter is not proportional to distance along the curve.
  - Self-check (measure): Sample positions each frame and compare the distances travelled. Pass when: Distance per frame stays nearly constant.
  - Sources: https://gamedev.stackexchange.com/q/27056
- **OpenGL ES shader effect shows blocky artifacts on Android but not on PC** (`fm_gles_shader_loop_accumulated_offset_drifts_on_mobile`; engine android; platforms mobile; code type glsl_hlsl_wgsl; game types any)
  - Symptom: A god-ray shader looks correct on PC but shows odd squares on Android.
  - Fix: Compute the sampled texture coordinate from scratch in each loop iteration instead of repeatedly subtracting a delta.
  - Root cause: Repeatedly adding a small offset in a low-precision shader loop accumulates rounding error.
  - Self-check (runtime): Run the shader on a mobile device and compare the output with the desktop result. Pass when: No blocky artifacts appear on the device.
  - Sources: https://gamedev.stackexchange.com/q/104537

### Wave 19 challenge nodes (5)

Merged from verified local-triage drafts (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Unity game cannot play music files stored on the phone** (`ch_unity_play_user_music_from_phone_storage`; engine unity; platforms mobile; code type csharp; game types any)
  - Symptom: The game should play music that the user has stored on the phone.
  - Fix: Load the local audio file with the WWW class and a file:// URL, then assign the resulting clip to an AudioSource.
  - Root cause: not stated
  - Self-check (runtime): Load a local music file with a file:// URL and play it. Pass when: The music plays in the game.
  - Sources: https://gamedev.stackexchange.com/q/117559
- **3D particle emitter needs a random angle variance around its emission vector** (`ch_particle_3d_emission_direction_random_spherical_cap`; engine ios; platforms mobile; code type unknown; game types any)
  - Symptom: A particle emitter converted from 2D to 3D needs each particle direction spread randomly within an angle around the emission vector.
  - Fix: Pick a random point on a spherical cap around +Z by choosing z uniformly in [cos(angleVariance), 1] and a random azimuth, then rotate it so +Z lines up with the emission vector, rotating around the normalized cross product of +Z and the emission vector.
  - Root cause: not stated
  - Self-check (runtime): Emit many particles and plot their directions. Pass when: Directions stay within the variance angle and spread evenly.
  - Sources: https://gamedev.stackexchange.com/q/70462
- **Puzzle piece moves between locations with a stiff linear motion** (`ch_libgdx_easing_for_smooth_piece_movement`; engine libgdx; platforms pc, mobile, web; code type java_kotlin; game types puzzle)
  - Symptom: A puzzle piece moves from one place to another at a constant speed and looks mechanical.
  - Fix: Replace the linear interpolation with an easing function, such as expo out, expo in-out or elastic in-out, to compute the position at each step.
  - Root cause: Linear interpolation changes the position by a constant amount per step.
  - Self-check (runtime): Move a piece with the easing function. Pass when: The piece speeds up and slows down smoothly.
  - Sources: https://gamedev.stackexchange.com/q/74498
- **Collision sound plays repeatedly in AndEngine** (`fm_andengine_collision_sound_repeats_when_single_flag_reset_by_other_instances`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: A sound meant to play once per collision keeps playing while objects stay in contact.
  - Fix: Track active contacts in a list or map keyed by the sorted pair of object IDs, record start, maintained and end states, and play the sound only when a contact starts.
  - Root cause: A single boolean flag is reset by other, non-colliding instances in the loop, so the sound triggers again.
  - Self-check (runtime): Hold two objects in contact for several frames. Pass when: The sound plays once at the start of contact.
  - Sources: https://gamedev.stackexchange.com/q/48212
- **OGG sound plays in the emulator but only crackles on the phone** (`ch_android_sound_file_basic_ogg_vorbis_44khz`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: An OGG sound plays correctly in the emulator but is only a faint crackle on the phone speaker.
  - Fix: Start from a file encoded as a basic stereo or mono 44.1 kHz Ogg Vorbis file, and check which audio API, such as SoundPool, plays it.
  - Root cause: not stated
  - Self-check (runtime): Play the re-encoded file on the phone. Pass when: The sound plays clearly.
  - Sources: https://gamedev.stackexchange.com/q/22071

### Wave 32 challenge nodes (1)

Added by Wave 32 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **GameMaker crashes on Windows ARM64 when Scribble dynamic tags run after particle_add** (`fm_gamemaker_particle_add_then_scribble_dynamic_tags_crash_windows_arm64`; engine gamemaker; platforms pc; code type unknown; game types any)
  - Symptom: On Windows ARM64, a project that calls particle_add and then uses Scribble dynamic tags crashes, in both the VM and YYC builds. GX.games is not affected.
  - Fix: Update to a GameMaker nightly or release that includes the fix. Until then, avoid combining particle_add with Scribble dynamic tags on Windows ARM64.
  - Root cause: A platform-specific fault on Windows ARM64 was triggered by the combination of particle_add and Scribble dynamic tags.
  - Self-check (runtime): On Windows ARM64, call particle_add, then draw text with Scribble dynamic tags, in VM and YYC builds. Pass when: The game runs without crashing.
  - Sources: https://github.com/YoYoGames/GameMaker-Bugs/issues/16596

## Wave 42: Challenge Playbook & Micro-Insights

### Roblox AudioEmitter is silent because its parent has no world position (`ch_roblox_audioemitter_silent_when_parent_has_no_position`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** An AudioEmitter is wired correctly to an AudioPlayer and an output, but no AudioListener hears it.
- **Root cause:** An AudioEmitter broadcasts from its parent's world position. If the parent is not an Attachment, Camera or PVInstance, the emitter is effectively silent. With PositionType set to Enum.EmitterPositionType.Instance, a nil PositionInstance or one without a position also makes it unheard.
- **Fix:** Parent the AudioEmitter to a BasePart, Model, Attachment or the Camera, or set AudioEmitter.PositionType to Enum.EmitterPositionType.Instance and point PositionInstance at an instance that has a position.
- **Self-check (runtime):** In a play test, scan AudioEmitter instances and flag any whose parent is not an Attachment, Camera or PVInstance while PositionType is not Enum.EmitterPositionType.Instance, and any with PositionType Instance whose PositionInstance is nil or has no world position. Pass when: Every AudioEmitter has a positioned parent or a valid PositionInstance, and a listener near it receives the stream.
- **Micro-insights:** Synopsis: Spatial audio that is silent because of placement or execution context (syn_D10_3_w42). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Failed attempt (context_mismatch):** Adding more Wires to a silent emitter. Wiring is a separate requirement; an emitter with a parent that has no position stays silent even when fully wired.
- **Linked challenges:** `pairs_with` `ch_roblox_audiolistener_hears_nothing_when_parent_has_no_position`: Emitter and listener both need a parent with a world position.; `pairs_with` `ch_roblox_audio_api_missing_wire_silent_emitter`: A silent emitter can come from missing wires or from a parent without a position.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-42-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/AudioEmitter)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox AudioListener hears nothing because its parent has no world position (`ch_roblox_audiolistener_hears_nothing_when_parent_has_no_position`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Spatial AudioEmitters play, but the AudioListener wired to the output records silence.
- **Root cause:** An AudioListener listens from its parent's world CFrame. If the parent is not an Attachment, Camera or PVInstance, it effectively hears nothing. With PositionType set to Enum.ListenerPositionType.Instance, a nil PositionInstance or one without a position also makes it hear nothing.
- **Fix:** Parent the AudioListener to the Camera, a BasePart or an Attachment, or set AudioListener.PositionType to Enum.ListenerPositionType.Instance with a PositionInstance that has a position.
- **Self-check (runtime):** In a play test, check each AudioListener's parent class and, when PositionType is Enum.ListenerPositionType.Instance, its PositionInstance; move a known emitter close to the listener and read the output level. Pass when: The listener has a positioned parent or PositionInstance, and nearby emitters are heard.
- **Micro-insights:** Synopsis: Spatial audio that is silent because of placement or execution context (syn_D10_3_w42). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `fm_positional_sound_inaudible_listener_or_range`: Both leave positional audio silent because of the listener setup.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-42-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/AudioListener)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox AudioAnalyzer always reads zero in a server script (`ch_roblox_audioanalyzer_zero_on_server`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A server script reads AudioAnalyzer peak or RMS level and always gets 0, so server logic that reacts to loudness never triggers.
- **Root cause:** All audio processing is disabled on the server to conserve resources, so AudioAnalyzer properties and methods return empty or zero results when used from server scripts.
- **Fix:** Read the AudioAnalyzer from a client LocalScript, and if the server needs the result, send only the needed value to the server with a RemoteEvent after validating it there.
- **Self-check (runtime):** Run a test with a playing sound wired to an AudioAnalyzer; log the level from a server Script and from a client LocalScript. Pass when: The client reads a non-zero level while sound plays, and no server script depends on AudioAnalyzer values.
- **Micro-insights:** Synopsis: Spatial audio that is silent because of placement or execution context (syn_D10_3_w42). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-42-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/AudioAnalyzer)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox AudioPlayer with AutoPlay stays silent when it arrives by replication (`ch_roblox_audioplayer_autoplay_skipped_for_replicated_players`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** An AudioPlayer saved in the place with AutoPlay on starts in Studio edit previews, but a copy created on the server and replicated to clients does not start by itself.
- **Root cause:** AudioPlayer.AutoPlay only applies to AudioPlayers that are created or deserialized locally; it does not apply to AudioPlayers generated through replication.
- **Fix:** Call AudioPlayer:Play() explicitly from the script that should start the sound instead of relying on AutoPlay for replicated players.
- **Self-check (runtime):** In a client/server play test, create an AudioPlayer with AutoPlay on the server at runtime and check on the client whether it is playing after it replicates. Pass when: Replicated AudioPlayers that should start are started with Play(), and none depend on AutoPlay alone.
- **Micro-insights:** Synopsis: Loop and autoplay settings that apply later or only locally (syn_D10_4_w42). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-42-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/AudioPlayer)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox looped Sound set past its length does not wrap, and pausing keeps the old position (`ch_roblox_sound_timeposition_past_length_does_not_wrap`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Seeking a looped Sound to a time beyond its length does not continue from the matching point in the loop, and resuming a paused Sound continues from where it stopped instead of the start.
- **Root cause:** Setting Sound.TimePosition to a value greater than the length of a looped track does not wrap it around. Setting Sound.Playing to false does not reset TimePosition, so the next play continues from that position.
- **Fix:** To seek inside a loop, reduce the target modulo Sound.TimeLength before assigning TimePosition. To restart from the beginning, set TimePosition to 0 before setting Playing to true, or use Sound:Play() and Sound:Stop() as the game intends.
- **Self-check (runtime):** In a play test, set a looped Sound's TimePosition past TimeLength and read it back; pause a Sound mid-way, resume it, and check whether it starts at 0 when the design expects a restart. Pass when: Seek targets stay within the sound length, and sounds that should restart begin at TimePosition 0.
- **Micro-insights:** Synopsis: Loop and autoplay settings that apply later or only locally (syn_D10_4_w42). API names were checked against Roblox creator-docs as cached on 2027-01-01.
- **Linked challenges:** `pairs_with` `ch_roblox_sound_ended_not_fired_for_looped_or_stopped_sounds`: Both concern looped or stopped Roblox Sound playback state.; `pairs_with` `ch_gapless_audio_loop`: Loop behavior depends on where playback restarts.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-42-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/Sound)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### three.js PositionalAudio.setMaxDistance has no effect with the default distance model (`ch_threejs_positional_maxdistance_only_linear_model`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** Changing setMaxDistance on a PositionalAudio does not change how far the sound carries.
- **Root cause:** The max distance is used only by the linear distance model. With the inverse or exponential model, setMaxDistance does not change attenuation.
- **Fix:** If the design needs a hard maximum distance, call setDistanceModel('linear') before tuning setMaxDistance; otherwise tune setRefDistance and setRolloffFactor for the inverse or exponential model.
- **Self-check (runtime):** In a browser test, read getDistanceModel() for each PositionalAudio whose max distance was set, and compare loudness at the max distance with the linear model. Pass when: Every PositionalAudio that relies on max distance uses the linear model, or its attenuation is tuned with ref distance and rolloff instead.
- **Micro-insights:** Synopsis: Spatial audio that is silent because of placement or execution context (syn_D10_3_w42). API names were checked against three.js r188.
- **Linked challenges:** `pairs_with` `ch_roblox_sound_rolloff_pop`: Distance attenuation settings only apply under the documented model.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-42-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/audio/PositionalAudio.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

### three.js audio loop points are ignored until the next play, or loopStart is ignored when loopEnd is 0 (`ch_threejs_audio_loop_points_apply_on_next_play`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** Changing the loop region of a playing three.js Audio does nothing right away, and setting only loopStart still loops the whole buffer.
- **Root cause:** setLoopStart and setLoopEnd are applied on the next call of play(). A loopEnd of 0, the default, loops the whole buffer and ignores loopStart. setLoopStart is only used when loop is true and loopEnd is greater than loopStart.
- **Fix:** Set loop, loopStart and a loopEnd greater than loopStart before calling play(); to change the loop region of a playing sound, stop it and play it again. Calling play() while it is already playing only warns and returns.
- **Self-check (runtime):** In a browser test, log loop, loopStart and loopEnd when play() starts, and check that loopEnd is greater than loopStart whenever a partial loop is intended. Pass when: Each looping Audio starts with the intended loop region, and no partial loop has loopEnd 0.
- **Micro-insights:** Synopsis: Loop and autoplay settings that apply later or only locally (syn_D10_4_w42). API names were checked against three.js r188.
- **Linked challenges:** `pairs_with` `ch_gapless_audio_loop`: Loop regions and loop seams both affect looping audio.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-42-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/r188/src/audio/Audio.js)
- **Attribution:** three.js r188 source and documentation comments, licensed MIT; content paraphrased

### Phaser sound.play() restarts from the beginning and cannot overlap itself (`ch_phaser_sound_play_restarts_from_start`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** Calling play() on a Phaser sound that is already playing jumps back to the start, and a rapid repeated effect cuts itself off instead of layering.
- **Root cause:** WebAudioSound.play() always plays the sound from the start unless the seek setting in its config is given. One sound instance cannot play itself simultaneously.
- **Fix:** Pass a config with seek to resume from a chosen time. For overlapping copies of the same effect, add several instances of the sound and play a free one.
- **Self-check (runtime):** In a browser test, trigger the same effect twice within its length and count how many instances are audible; check that resume calls pass seek. Pass when: Repeated effects overlap when intended, and no play() call restarts a sound that should continue.
- **Micro-insights:** Synopsis: Spatial audio that is silent because of placement or execution context (syn_D10_3_w42). API names were checked against Phaser 4.3.0.
- **Linked challenges:** `pairs_with` `fm_sound_restarted_every_frame_inaudible`: Calling play again restarts the sound from the beginning.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-42-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/v4.3.0/src/sound/webaudio/WebAudioSound.js)
- **Attribution:** Phaser 4.3.0 source and documentation comments, licensed MIT; content paraphrased

### Babylon.js GPU particle gradients are ignored or throw without targetStopDuration, and remap or ramp gradients are unsupported (`ch_babylon_gpu_particle_gradients_need_target_stop_duration`)
- **Platforms / Engine / Language:** web | `babylon` | js_ts
- **Symptom:** A Babylon.js GPUParticleSystem ignores start size, emit rate or lifetime gradients, throws when started, or loses color remap, alpha remap or ramp gradients copied from a CPU ParticleSystem.
- **Root cause:** Start size, emit rate and lifetime gradients only work if targetStopDuration is set; starting with such a gradient and no targetStopDuration throws. Color remap, alpha remap and ramp gradients are not supported by GPUParticleSystem and are skipped with a warning when copied from a CPU system.
- **Fix:** Set GPUParticleSystem.targetStopDuration before adding gradients that depend on it. For remap or ramp gradients, keep a CPU ParticleSystem or bake the look into the particle texture.
- **Self-check (runtime):** Before starting a GPUParticleSystem, check that targetStopDuration is set when start size, emit rate or lifetime gradients exist, and listen for console warnings about unsupported ramp or remap gradients. Pass when: No GPUParticleSystem starts with a duration-dependent gradient and no targetStopDuration, and no required remap or ramp gradient is silently skipped.
- **Micro-insights:** Synopsis: Particle settings with hidden limits (syn_D10_1_w42). API names were checked against Babylon.js 9.40.0.
- **Linked challenges:** `pairs_with` `fm_disabled_emitter_leaves_live_particles_or_never_stops`: Particle lifetime settings change how long effects stay visible.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-42-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/blob/9.40.0/packages/dev/core/src/Particles/gpuParticleSystem.ts), [2](https://github.com/BabylonJS/Babylon.js/blob/9.40.0/packages/dev/core/src/Particles/baseParticleSystem.ts)
- **Attribution:** Babylon.js 9.40.0 source and documentation comments, licensed Apache-2.0; content paraphrased

## Wave 47: Challenge Playbook & Micro-Insights

### Godot microphone recording produces empty audio files (`ch_godot_microphone_recording_empty_without_enable_input`)
- **Platforms / Engine / Language:** pc, mobile | `godot` | gdscript
- **Symptom:** A Godot game records from the microphone, but the saved or played-back recording is silent or empty.
- **Root cause:** Audio input is off by default: ProjectSettings audio/driver/enable_input defaults to false, and it must be true for audio input to work. The microphone recording guide says to enable Audio > Driver > Enable Input, or the recording is just empty audio files. On iOS and iPadOS, Audio > General > iOS > Session Category must also include Record or Play and Record.
- **Fix:** Enable Project Settings Audio > Driver > Enable Input. On iOS and iPadOS, also set the audio session category to include Record or Play and Record.
- **Self-check (runtime):** Record a short sound with Enable Input off, then on, and compare the recorded audio length and level. On iOS, repeat with the session category set to include recording. Pass when: The recording contains the sound only when audio input is enabled, and on iOS only when the session category includes recording.
- **Micro-insights:** Synopsis: Recording and voice input that depend on a setting, thread or server assignment (syn_D10_5_w47). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Linked challenges:** `pairs_with` `ch_godot_audioeffectrecord_fails_in_single_thread_web_export_4_8`: Both are Godot recording failures caused by a setting or platform limit rather than the recorded sound.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-47-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-47-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/tutorials/audio/recording_with_microphone.rst), [2](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/classes/class_projectsettings.rst), [3](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/classes/class_audioserver.rst)
- **Attribution:** Godot Engine documentation, licensed CC BY 3.0; content paraphrased

### Godot AudioEffectRecord does not record in a single-threaded web export on 4.8 (`ch_godot_audioeffectrecord_fails_in_single_thread_web_export_4_8`)
- **Platforms / Engine / Language:** web | `godot` | gdscript
- **Symptom:** A Godot 4.8 web export made without Use Threads records nothing with AudioEffectRecord, while the same recording works in a desktop build.
- **Root cause:** In Godot 4.8-stable, starting AudioEffectRecord always starts its IO thread. A web export without threads cannot start that thread, so recording fails. The fix, merged on 2026-12-10 after 4.8-stable, starts the IO thread only when threads are enabled and otherwise processes the recording from an AudioServer update callback. That fix is on master and is not in 4.8-stable.
- **Fix:** On Godot 4.8 and earlier, do not rely on AudioEffectRecord in a web export with Use Threads off. Use a threaded web export if the host can send the required cross-origin isolation headers, or upgrade to a release that includes the fix.
- **Self-check (runtime):** In a 4.8 web export with Use Threads off, start AudioEffectRecord, record a sound, stop, and check whether the returned recording contains audio. Repeat on a build that includes the fix. Pass when: The recording contains audio on the fixed build; on 4.8 single-threaded web the test records the failure.
- **Micro-insights:** Synopsis: Recording and voice input that depend on a setting, thread or server assignment (syn_D10_5_w47). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Linked challenges:** `pairs_with` `fm_godot_web_sample_playback_bypasses_bus_effects`: Both are Godot web audio limits tied to the web export.; `pairs_with` `ch_godot_web_export_threads`: Both depend on whether a Godot web export uses threads.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-47-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/blob/6b1d9928daae3867beddb1110a99468b4b09cf34/servers/audio/effects/audio_effect_record.cpp), [2](https://github.com/godotengine/godot/blob/b729a56c899680fdc5093270d727c5c8f31479a9/servers/audio/effects/audio_effect_record.cpp), [3](https://github.com/godotengine/godot/pull/124673), [4](https://github.com/godotengine/godot/issues/102316)
- **Attribution:** Godot Engine source, licensed MIT; content paraphrased

### A Roblox AudioDeviceInput does not pick up the right player's microphone when Player or AccessType is set on the client (`ch_roblox_audiodeviceinput_player_set_locally_does_not_replicate`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Voice from a microphone device is missing for other players, or a team-only voice setup lets the wrong players hear it, after the client sets AudioDeviceInput.Player or AccessType.
- **Root cause:** AudioDeviceInput.Player determines whose device produces the sound. To replicate properly it should only be assigned from the server; assigning it locally generally does not work, unless Player is Players.LocalPlayer. AccessType decides whether the user IDs given to SetUserIdAccessList are an allow-list or a deny-list. Because player voices are networked, AccessType should only be assigned from the server to replicate properly.
- **Fix:** Assign AudioDeviceInput.Player and AccessType from the server, except that a client may set Player to Players.LocalPlayer. For team-only hearing, set AccessType to Allow on the server and fill the access list with SetUserIdAccessList.
- **Self-check (runtime):** In a two-client test, set AudioDeviceInput.Player from a LocalScript to another player, then from the server, and check which player's microphone is heard. Repeat for AccessType with an allow-list. Pass when: The microphone and access rules replicate when Player and AccessType are assigned on the server.
- **Micro-insights:** Synopsis: Recording and voice input that depend on a setting, thread or server assignment (syn_D10_5_w47). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-02.
- **Linked challenges:** `pairs_with` `ch_roblox_experience_notification_prompt_requires_canprompt_check`: Both are Roblox client and server boundaries where a call works only on the correct side.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-47-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/reference/engine/classes/AudioDeviceInput.yaml)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### three.js Points stay one pixel wide on WebGPURenderer, ignoring point size (`ch_threejs_webgpu_points_always_one_pixel`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** A particle or point cloud drawn with THREE.Points looks like tiny one-pixel dots on WebGPURenderer, even though PointsMaterial.size or a size node is set.
- **Root cause:** WebGPU only supports point primitives with a pixel size of 1, so a size cannot be defined for Points. WebGPURenderer always renders point primitives with a size of 1 pixel on both backends, and PointsNodeMaterial.sizeNode has no effect when the material is used with Points. Larger points are rendered as instanced quads with Sprite.
- **Fix:** For points larger than one pixel on WebGPURenderer, draw them with a Sprite using PointsNodeMaterial, set Sprite.count to the number of points, and control size with sizeNode.
- **Self-check (runtime):** Render the same point set with Points and with an instanced Sprite on WebGPURenderer, change the requested size, and compare the drawn point size. Pass when: The Sprite path changes point size, while Points stays one pixel.
- **Micro-insights:** Synopsis: Point, color and sub-emitter effects that ignore the requested look (syn_D10_1_w47). API names were checked against three.js r188 and dev 631b2cb.
- **Linked challenges:** `pairs_with` `fm_webgl_point_sprites_do_not_shrink_with_distance`: Both concern point size not matching the requested appearance.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-47-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/631b2cbac5456bc34d128fdb139f682f29c2da7b/docs/pages/PointsNodeMaterial.html.md)
- **Attribution:** three.js source and documentation comments, licensed MIT; content paraphrased

### three.js BatchedMesh.setColorAt() has no visible effect on WebGPURenderer when colors are first added after the first render (`ch_threejs_batchedmesh_setcolorat_after_first_render_needs_material_update`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** Calling BatchedMesh.setColorAt() after the mesh has already been rendered does not change instance colors on WebGPURenderer.
- **Root cause:** setColorAt() creates the colors texture if it does not exist and marks that texture for update. On WebGPURenderer, if the colors are added for the first time after the first render, the material must also be marked for update. A three.js maintainer stated that this is intended for WebGPURenderer and that material.needsUpdate must be set to true after adding the colors. WebGLRenderer updated the colors without that step in the maintainer's comparison.
- **Fix:** After the first setColorAt() call that adds colors to a BatchedMesh already rendered by WebGPURenderer, set mesh.material.needsUpdate = true.
- **Self-check (runtime):** Render a BatchedMesh with WebGPURenderer, then call setColorAt() for the first time, once without and once with material.needsUpdate = true, and compare instance colors. Pass when: Instance colors change after the first late setColorAt() only when material.needsUpdate is set.
- **Micro-insights:** Synopsis: Point, color and sub-emitter effects that ignore the requested look (syn_D10_1_w47). API names were checked against three.js r188 and dev 631b2cb.
- **Linked challenges:** `pairs_with` `ch_threejs_instancedmesh_updates_need_needsupdate`: Both are three.js instanced color or transform updates that need an update flag.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-47-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/blob/631b2cbac5456bc34d128fdb139f682f29c2da7b/src/objects/BatchedMesh.js), [2](https://github.com/mrdoob/three.js/blob/631b2cbac5456bc34d128fdb139f682f29c2da7b/docs/pages/BatchedMesh.html.md), [3](https://github.com/mrdoob/three.js/issues/35698)
- **Attribution:** three.js source and documentation comments, licensed MIT; content paraphrased

### A Godot particle system used as its own sub-emitter, or in a recursive sub-emitter setup, does not spawn particles (`ch_godot_particle_that_is_its_own_subemitter_does_not_spawn`)
- **Platforms / Engine / Language:** pc, mobile, web | `godot` | gdscript
- **Symptom:** A GPUParticles node produces no particles after its sub-emitter is pointed at itself or back through a chain of sub-emitters.
- **Root cause:** Godot's sub-emitter guide says that if a particle system is its own sub-emitter, it will simply not spawn. The same is true for any other recursive or self-referential sub-emitter setup. Separately, when sub_emitter is set, the target GPUParticles3D node no longer emits particles on its own.
- **Fix:** Point sub_emitter at a different GPUParticles node, and make sure the sub-emitter chain does not lead back to a node already in the chain.
- **Self-check (runtime):** Set a particle system's sub_emitter to itself, then to a separate particle system, and count spawned particles. Pass when: Particles spawn only when the sub-emitter is a different node and the chain is not recursive.
- **Micro-insights:** Synopsis: Point, color and sub-emitter effects that ignore the requested look (syn_D10_1_w47). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Linked challenges:** `pairs_with` `fm_sub_emitter_target_no_longer_emits_on_its_own`: Both concern Godot sub-emitter links changing whether particles spawn.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-47-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-47-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/tutorials/3d/particles/subemitters.rst), [2](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/classes/class_gpuparticles3d.rst)
- **Attribution:** Godot Engine documentation, licensed CC BY 3.0; content paraphrased

### Destroying a Phaser Web Audio game before the first click leaves unlock listeners behind (`ch_phaser_webaudio_destroy_before_unlock_leaves_listeners`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** A page that creates and destroys Phaser games before the player touches, clicks or presses a key keeps old sound managers alive, and later games can behave oddly.
- **Root cause:** Before 4.3.0, WebAudioSoundManager.destroy left the listeners that unlock adds to the document body to resume the audio context on the first touch, click or key press, because they were removed only after the context resumed. A game destroyed before that first gesture left them behind, holding the sound manager and the game, and each unlock call added more. In 4.3.0 the handler is kept and destroy removes it, along with the game boot listener that calls unlock.
- **Fix:** Upgrade to Phaser 4.3.0 or later when games can be destroyed before the first user gesture. On older versions, avoid destroying a Web Audio game before the audio context has been unlocked.
- **Self-check (runtime):** Create and destroy a Phaser game using Web Audio before any click, then inspect document body listeners, and repeat on 4.3.0 or later. Pass when: No unlock listeners remain after destroy on 4.3.0 or later.
- **Micro-insights:** Synopsis: Recording and voice input that depend on a setting, thread or server assignment (syn_D10_5_w47). API names were checked against Phaser 4.3.0 and master b53cd9c.
- **Linked challenges:** `pairs_with` `ch_web_audio_autoplay_unlock`: Both concern the browser audio unlock after the first gesture.; `pairs_with` `fm_phaser_html5_audio_touch_unlock_misses_later_audio`: Both are Phaser audio unlock problems.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-47-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/blob/b53cd9cd86a1d30d99249bd3f7d4b7025af08d91/src/sound/webaudio/WebAudioSoundManager.js), [2](https://github.com/phaserjs/phaser/commit/148ebb8)
- **Attribution:** Phaser source and documentation comments, licensed MIT; content paraphrased

## Wave 50: Challenge Playbook & Micro-Insights

### Calling start() on an Armory CPU particle system that is already emitting restarts the emission (`ch_armory_particle_start_restarts_already_emitting_system`)
- **Platforms / Engine / Language:** pc, web | `armory` | haxe
- **Symptom:** A CPU particle system is already emitting, and code calls start() again, for example from a repeated trigger. The emission jumps back to the beginning instead of continuing.
- **Root cause:** ParticleSystemCPU.start() reset spawnTime even when the system was already emitting, so the spawn schedule started over.
- **Fix:** Update to Armory 26.12 or later. start() now keeps the emission progress when the system is already emitting, and only resets spawnTime when it was not emitting.
- **Self-check (runtime):** Start a CPU particle system, wait until some particles have spawned, call start() again, and record the spawn times before and after the second call. Pass when: The second start() does not restart the spawn schedule, and a start() on a stopped system still begins emission from the start.
- **Micro-insights:** Synopsis: Particles, fonts, alpha and shader state that draw the wrong effect (syn_D10_1_w50). API names were checked against Armory 3D armory_legacy main source (de80adb).
- **Linked challenges:** `pairs_with` `ch_armory_particle_stop_removes_particles_immediately`: Same CPU particle system start and stop behavior.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-50-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/armory3d/armory_legacy/blob/de80adb52036cf42849579030e4b19100448a11e/armory/Sources/iron/object/ParticleSystemCPU.hx), [2](https://github.com/armory3d/armory_legacy/commit/15d6d35f15280d44ea2103b7a0dca3bab6a4b6dc)
- **Attribution:** Armory 3D source (armory_legacy), licensed zlib; content paraphrased

### Stopping an Armory CPU particle system removes the particles that are already alive (`ch_armory_particle_stop_removes_particles_immediately`)
- **Platforms / Engine / Language:** pc, web | `armory` | haxe
- **Symptom:** Calling stop() on a CPU particle system makes the particles that are already on screen disappear at once, instead of letting them finish their lifetime.
- **Root cause:** ParticleSystemCPU.stop() stopped the emission tween and released the physics of particles that had already spawned.
- **Fix:** Update to Armory 26.12 or later. stop() now only stops spawning new particles, and particles that already spawned keep updating until their lifetime ends.
- **Self-check (runtime):** Start a CPU particle system, wait until particles are visible, call stop(), and count visible particles over the next particle lifetime. Pass when: After stop(), no new particles spawn, and the particles already spawned stay until their lifetime ends.
- **Micro-insights:** Synopsis: Particles, fonts, alpha and shader state that draw the wrong effect (syn_D10_1_w50). API names were checked against Armory 3D armory_legacy main source (de80adb).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-50-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/armory3d/armory_legacy/blob/de80adb52036cf42849579030e4b19100448a11e/armory/Sources/iron/object/ParticleSystemCPU.hx), [2](https://github.com/armory3d/armory_legacy/commit/48c4fac09784082a6642465cfcf7e3d1033d5a6a)
- **Attribution:** Armory 3D source (armory_legacy), licensed zlib; content paraphrased

### GameMaker part_system_angle does not rotate a normal particle system when called in Pre-Draw (`ch_gamemaker_particle_system_angle_wrong_in_pre_draw`)
- **Platforms / Engine / Language:** pc, web, mobile | `gamemaker` | none
- **Symptom:** part_system_angle is called in the Pre-Draw event on a particle system that is not the global one. The particles do not turn to the requested angle, and the error depends on how fast the object is moving.
- **Root cause:** For non-global particle systems, which are the default, the angle set in Pre-Draw was applied at the wrong time relative to the system's update. The reporter said this returned in a recent LTS version and pointed to an earlier similar bug.
- **Fix:** Update to GameMaker LTS 2026.1 or later, where YoYo staff marked the bug fixed. On older runtimes, set the particle system angle outside Pre-Draw, or use the global particle system if that fits the game.
- **Self-check (runtime):** Create a non-global particle system, call part_system_angle in Pre-Draw with a known angle while the object moves, and compare the drawn particle directions with the same call made in the Step event. Pass when: The particle directions match the requested angle in both events, including while the object moves.
- **Micro-insights:** Synopsis: Particles, fonts, alpha and shader state that draw the wrong effect (syn_D10_1_w50). API names were checked against GameMaker bug tracker staff replies and the GameMaker manual source (1deab73).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-50-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/YoYoGames/GameMaker-Bugs/issues/15478), [2](https://github.com/YoYoGames/GameMaker-Manual/blob/1deab7357f3a4aeafa5ef7a83d35eb1a01b23f9b/Manual/contents/GameMaker_Language/GML_Reference/Drawing/Particles/Particle_Systems/part_system_angle.htm)
- **Attribution:** GameMaker bug tracker reports and staff replies, and GameMaker manual (copyright YoYo Games); content paraphrased

### GameMaker draw_set_alpha does not fade an instance that draws itself by default until its scale changes (`ch_gamemaker_draw_set_alpha_ignored_by_default_instance_draw`)
- **Platforms / Engine / Language:** pc, web, mobile | `gamemaker` | none
- **Symptom:** draw_set_alpha(0) is called, but an instance with a sprite and no Draw event stays visible. After its xscale changes, the instance becomes invisible, or a scaled instance ignores the draw alpha.
- **Root cause:** Default instance drawing did not apply the current draw alpha until the instance scale changed, and scaled instances could ignore it. YoYo staff said draw_set_alpha should not affect instance drawing, regardless of scale, and that the older manual text saying default drawing was clamped to the draw alpha was wrong.
- **Fix:** Update to GameMaker LTS 2026.1 or later, where staff marked the bug fixed. The current manual says draw_set_alpha never affects instances doing default drawing. To fade an instance, set image_alpha, or draw the sprite yourself in a Draw event.
- **Self-check (runtime):** Set draw_set_alpha to 0, leave a default-drawn instance at scale 1, then change its xscale. Also set image_alpha to 0 on a default-drawn instance. Pass when: The default-drawn instance ignores draw_set_alpha at every scale, and image_alpha fades it.
- **Micro-insights:** Synopsis: Particles, fonts, alpha and shader state that draw the wrong effect (syn_D10_1_w50). API names were checked against GameMaker bug tracker staff replies and the GameMaker manual source (1deab73).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-50-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/YoYoGames/GameMaker-Bugs/issues/15752), [2](https://github.com/YoYoGames/GameMaker-Bugs/issues/15750), [3](https://github.com/YoYoGames/GameMaker-Manual/blob/1deab7357f3a4aeafa5ef7a83d35eb1a01b23f9b/Manual/contents/GameMaker_Language/GML_Reference/Drawing/Colour_And_Alpha/draw_set_alpha.htm)
- **Attribution:** GameMaker bug tracker reports and staff replies, and GameMaker manual (copyright YoYo Games); content paraphrased

### GameMaker draws the wrong dynamic-font glyph after the font cache grows past one page (`ch_gamemaker_dynamic_font_glyph_from_wrong_cache_page`)
- **Platforms / Engine / Language:** pc | `gamemaker` | none
- **Symptom:** A dynamic font loaded with font_add() shows the wrong characters once many unique glyphs are cached, even if font_texture_page_size is 256 or higher. Setting font_texture_page_size to 128 avoids it. Custom drawing that uses font_cache_glyph and font_get_texture is affected. A separate report said draw_text_color also showed wrong glyphs, and staff marked that report fixed in LTS 2026.2.
- **Root cause:** Since 2026.1 the dynamic font cache is split into texture pages. font_texture_page_size is now the total cache budget, and each page holds at most 8 by 8 glyph slots. font_cache_glyph returns only x and y, and font_get_texture returns only the first page, so a glyph on a later page is read from the same slot on the first page.
- **Fix:** For custom glyph drawing, call font_get_info(font), which lists every page in textures and gives each glyph its own texture with x and y, and sample that page instead of font_get_texture. YoYo staff gave this workaround. Update to LTS 2026.2 or later for the draw_text_color report marked fixed there. Keeping font_texture_page_size at 128 keeps a single page, which avoids the mismatch but limits how many glyphs stay cached.
- **Self-check (runtime):** Load a font with many glyphs, set font_texture_page_size above 128, cache more glyphs than one page holds, and draw them both with draw_text_color and with custom drawing based on font_cache_glyph. Compare each glyph with a reference image. Pass when: Every glyph matches the reference. Custom drawing uses the texture page stored for that glyph in font_get_info.
- **Micro-insights:** Synopsis: Particles, fonts, alpha and shader state that draw the wrong effect (syn_D10_1_w50). Staff reproduced wrong glyphs for font_cache_glyph plus font_get_texture, and said draw_text, draw_text_color and draw_text_transformed drew correctly in that investigation. The later draw_text_color report was still marked fixed in LTS 2026.2, so test both drawing paths. API names were checked against GameMaker bug tracker staff replies and the GameMaker manual source (1deab73).
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/YoYoGames/GameMaker-Bugs/issues/16493), [2](https://github.com/YoYoGames/GameMaker-Bugs/issues/16557)
- **Attribution:** GameMaker bug tracker reports and staff replies, and GameMaker manual (copyright YoYo Games); content paraphrased

### A Cocos Creator Graphics component leaks GPU memory when it clears and redraws (`ch_cocos_graphics_clear_leaks_index_buffer`)
- **Platforms / Engine / Language:** web, mobile, pc | `cocos` | js_ts
- **Symptom:** A Graphics component repeatedly calls clear() and draws again, for example a trail or a debug overlay. GPU memory grows over time, especially on web and mini-game builds.
- **Root cause:** MeshRenderData.clear() destroyed the vertex buffers but left the index buffer allocated, so each clear leaked the previous index buffer.
- **Fix:** Use the Cocos Creator engine v3.8.9 branch, which includes commit 90ad707 (PR #19275, 2026-10-23). The latest published GitHub release is still 3.8.8, so confirm the engine build in use contains this commit. clear() now destroys the index buffer and sets it to null.
- **Self-check (runtime):** In a web build, clear and redraw a Graphics component thousands of times and record GPU buffer memory or the browser's graphics memory. Pass when: Memory stays level across repeated clear and redraw cycles instead of growing.
- **Micro-insights:** Synopsis: Particles, fonts, alpha and shader state that draw the wrong effect (syn_D10_1_w50). API names were checked against Cocos Creator engine v3.8.9 branch source (14bdffb, after the 3.8.8 release).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-50-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/cocos/cocos-engine/blob/14bdffb9c4ae96e1f9d1edf3979c5f26c8d4a856/cocos/2d/renderer/render-data.ts), [2](https://github.com/cocos/cocos-engine/pull/19275), [3](https://github.com/cocos/cocos-engine/commit/90ad7072a332760b4930c15bc78ccec5f908c944)
- **Attribution:** Cocos Creator engine source, licensed MIT; content paraphrased

### A Cocos Creator Spine animation flickers on native platforms when it is disabled and enabled in the same frame (`ch_cocos_spine_flickers_when_disabled_and_enabled_same_frame`)
- **Platforms / Engine / Language:** mobile, pc | `cocos` | js_ts
- **Symptom:** On native platforms, a Spine component is set inactive and active again within the same frame. The animation flickers or disappears for that frame.
- **Root cause:** The native middleware manager applied queued add and remove operations in order, and could render a Spine object after a remove that was followed by an add in the same frame, or skip it inconsistently.
- **Fix:** Use the Cocos Creator engine v3.8.9 branch, which includes commit 5225c322 (2026-08-07). The middleware manager now keeps only the last queued add or remove for each middleware, and skips rendering when that last operation was a remove.
- **Self-check (runtime):** On a native build, disable and re-enable a Spine component in the same frame, and capture that frame. Also disable it and leave it disabled. Pass when: The Spine animation stays visible and does not flicker when it ends the frame enabled, and it stays hidden when it ends the frame disabled.
- **Micro-insights:** Synopsis: Particles, fonts, alpha and shader state that draw the wrong effect (syn_D10_1_w50). API names were checked against Cocos Creator engine v3.8.9 branch source (14bdffb, after the 3.8.8 release).
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/cocos/cocos-engine/blob/14bdffb9c4ae96e1f9d1edf3979c5f26c8d4a856/native/cocos/editor-support/MiddlewareManager.cpp), [2](https://github.com/cocos/cocos-engine/commit/5225c322f5e8d34d2209bfb0a87d0577bcdb4568)
- **Attribution:** Cocos Creator engine source, licensed MIT; content paraphrased

### A GameMaker user shader on OpenGL sees stale fog and alpha test uniforms (`ch_gamemaker_opengl_user_shader_sees_stale_fog_and_alpha_test`)
- **Platforms / Engine / Language:** pc, mobile | `gamemaker` | none
- **Symptom:** On OpenGL targets such as macOS, Linux, iOS and Android, a user shader reads built-in fog uniforms or alpha test uniforms and gets old or zero values. For example gm_FogColour is transparent before fog is first enabled, and gm_PS_FogEnabled stays true after fog is disabled.
- **Root cause:** OpenGL keeps uniform values per program. The runner only updated the built-in fog and alpha test uniforms while fog or alpha testing was enabled, so a user shader saw zeros before the first enable and the old values after a disable.
- **Fix:** Update to GameMaker 2026.2 or later, where YoYo staff marked the bug fixed. On older OpenGL runtimes, pass the fog and alpha test state to the shader yourself as custom uniforms.
- **Self-check (runtime):** On an OpenGL target, draw with a user shader that outputs gm_PS_FogEnabled and gm_FogColour, before fog is enabled, while it is enabled, and after it is disabled. Repeat for alpha testing. Pass when: The shader sees the current fog and alpha test state in all three cases, matching Windows.
- **Micro-insights:** Synopsis: Particles, fonts, alpha and shader state that draw the wrong effect (syn_D10_1_w50). API names were checked against GameMaker bug tracker staff replies and the GameMaker manual source (1deab73).
- **Linked challenges:** `pairs_with` `ch_gamemaker_opengl_mrt_target_zero_surface_unusable`: Both are GameMaker OpenGL rendering bugs fixed in 2026.2.
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/YoYoGames/GameMaker-Bugs/issues/16322)
- **Attribution:** GameMaker bug tracker reports and staff replies, and GameMaker manual (copyright YoYo Games); content paraphrased

### WebGL flat shading takes the value from the last vertex, which surprises code written for the first vertex (`ch_webgl_flat_varyings_come_from_last_vertex`)
- **Platforms / Engine / Language:** web, mobile | `webgl` | js_ts, glsl_hlsl_wgsl
- **Symptom:** A WebGL shader uses a flat varying, such as a per-face color or id. The value shown on a triangle is not the one from the vertex the game treated as the provoking vertex.
- **Root cause:** WebGL uses the last vertex convention by default: the provoking vertex for flat varyings is the last vertex of the primitive. WEBGL_provoking_vertex can select the first vertex, but only where the extension is supported.
- **Fix:** Write flat shading so the value is stored on the last vertex of each primitive, or enable WEBGL_provoking_vertex and call provokingVertexWEBGL(FIRST_VERTEX_CONVENTION_WEBGL) when the extension exists. Keep a fallback for the default last-vertex convention, because the extension is optional.
- **Self-check (runtime):** Draw triangles whose three vertices carry different flat values, with and without WEBGL_provoking_vertex, and read back the face color. Pass when: Each face shows the value of the provoking vertex for the convention in use, and the fallback matches the default last-vertex convention.
- **Micro-insights:** Synopsis: Particles, fonts, alpha and shader state that draw the wrong effect (syn_D10_1_w50). API names were checked against Khronos WebGL extension registry (2b9666b).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/WebGL/blob/2b9666b8a8d14939e0f3133b6b1e74f0e41b8d4b/extensions/WEBGL_provoking_vertex/extension.xml)
- **Attribution:** Khronos WebGL extension registry; content paraphrased

### Roblox VR controller models appear transparent and cover the game's own hand models (`ch_roblox_vr_controller_models_default_to_transparent`)
- **Platforms / Engine / Language:** roblox, vr | `roblox` | luau
- **Symptom:** In a Roblox VR game that draws its own hands or tools, the default controller models are still visible as transparent models on top of them.
- **Root cause:** VRService.ControllerModels defaults to Enum.VRControllerModelMode.Transparent, which shows the controller models with transparency. Disabled stops rendering them.
- **Fix:** If the game draws its own hands, set VRService.ControllerModels to Enum.VRControllerModelMode.Disabled on the client. Leave the default if the built-in transparent controllers are wanted.
- **Self-check (runtime):** Enter VR with the default setting and with ControllerModels set to Disabled, and capture both controller views. Pass when: With Disabled, the built-in controller models are not rendered, and the game's own hand models are visible.
- **Micro-insights:** Synopsis: Particles, fonts, alpha and shader state that draw the wrong effect (syn_D10_1_w50). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-50-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-50-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/reference/engine/classes/VRService.yaml), [2](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/reference/engine/enums/VRControllerModelMode.yaml)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

## Wave 53: Challenge Playbook & Micro-Insights

### PixiJS Sound reports the wrong progress inside a looping region (`ch_pixisound53_looping_region_progress_wrong`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** A sound that loops over part of its length, such as a sprite with a loop region, reports a progress value that jumps outside 0 to 1 or does not match the position inside the region.
- **Root cause:** Progress was computed from the elapsed time without wrapping it back into the looping region, including regions that start at 0 or end past the end of the sound.
- **Fix:** Update @pixi/sound to a build that contains pull request #435 (commit b059b1d, 2026-12-29). That fix is newer than the 6.2.0 release, so check the installed version or commit. Until then, compute progress for a looping region in game code from the instance position and the region bounds.
- **Self-check (runtime):** Play a sound with a loop region, read the instance progress on each frame across several loop wraps, and record the minimum and maximum. Pass when: Every progress reading stays between 0 and 1 and rises steadily inside the region before wrapping.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D10_pixijs_w53). The fix landed after 6.2.0, so 6.2.0 still has the bug. API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/sound/pull/435), [2](https://github.com/pixijs/sound/blob/b059b1d23f0a6fa68591989fbc17f9ed7b9a3523/src/webaudio/WebAudioInstance.ts)
- **Attribution:** @pixi/sound source and pull requests, licensed MIT; content paraphrased

### PixiJS Sound complete and loaded callbacks passed to a sound do not run after play() (`ch_pixisound53_complete_and_loaded_options_not_called_after_play`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** A sound is created with complete or loaded options, but playing it with play() never calls those callbacks, so follow-up logic such as starting the next track never runs.
- **Root cause:** The sound-level complete option only ran for some play paths, and the loaded option did not run when play() itself loaded the sound. If a loaded callback destroyed the sound, other waiting plays threw and never settled.
- **Fix:** Update to @pixi/sound 6.2.0 or later, which contains pull request #433. After updating, expect complete and loaded callbacks that never ran before to start running, and make them safe to run more than once.
- **Self-check (runtime):** Create a sound with complete and loaded options, play it before and after it is loaded, and count callback calls. Pass when: loaded runs when play() loads the sound, complete runs after each play that has no complete option of its own, and no waiting play throws or hangs.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D10_pixijs_w53). The pull request notes that this changes existing behavior: callbacks that never ran before now run. API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/sound/pull/433), [2](https://github.com/pixijs/sound/blob/b059b1d23f0a6fa68591989fbc17f9ed7b9a3523/src/Sound.ts)
- **Attribution:** @pixi/sound source and pull requests, licensed MIT; content paraphrased

### Changing a PixiJS Sound ReverbFilter while it is in use has no audible effect (`ch_pixisound53_reverb_filter_change_not_heard_while_in_use`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** A game changes a reverb setting, such as when the player enters a cave, but the sound keeps the old reverb until playback restarts.
- **Root cause:** Changing a setting on a ReverbFilter that was in use replaced its audio node, so the sound stayed connected to the old node with the old settings.
- **Fix:** Update to @pixi/sound 6.2.0 or later, which contains pull request #431. The fix keeps the same audio node when a setting changes, so the change is heard straight away.
- **Self-check (runtime):** Play a sound through a ReverbFilter, change a reverb setting during playback, and compare the output with the same setting applied before playback. Pass when: The sound changes to the new reverb while it plays, and matches the reference playback.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D10_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/sound/pull/431), [2](https://github.com/pixijs/sound/blob/b059b1d23f0a6fa68591989fbc17f9ed7b9a3523/src/filters/ReverbFilter.ts)
- **Attribution:** @pixi/sound source and pull requests, licensed MIT; content paraphrased

### PixiJS Sound stays silent on iOS after a screen lock or alarm (`ch_pixisound53_ios_silent_after_interruption`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** On iOS Safari or Chrome, game audio stops after the screen locks, an alarm, or a call, and stays silent after the player returns, even though the game keeps running.
- **Root cause:** After an interruption, iOS can leave the audio output closed, and calling resume() alone does not reopen it. The context can report running while its clock stands still.
- **Fix:** Update to @pixi/sound 6.2.0 or later, which contains pull request #423. On the next tap, it suspends and resumes a context that is suspended, or running with its clock standing still. It does not resume while paused or while the page is hidden.
- **Self-check (runtime):** On an iOS device, start music, lock the screen or trigger an interruption, return to the game, tap once, and check that audio plays and the audio clock advances. Pass when: Audio plays again after the tap, and a paused game stays paused.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D10_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Linked challenges:** `pairs_with` `ch_ios_audio_silent_after_interruption`: Both leave iOS game audio silent after an interruption; the @pixi/sound node is the library-specific fix.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/sound/issues/278), [2](https://github.com/pixijs/sound/blob/b059b1d23f0a6fa68591989fbc17f9ed7b9a3523/src/webaudio/WebAudioContext.ts)
- **Attribution:** @pixi/sound source and pull requests, licensed MIT; content paraphrased

### A PixiJS Sound pause made while the window is blurred is undone when focus returns (`ch_pixisound53_app_pause_while_blurred_lost_on_focus`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** The player switches away from the browser tab, and the game pauses audio itself, for example from a pause menu. When the player comes back, the audio starts playing again.
- **Root cause:** The blur auto-pause remembered that it had paused audio, so focus resumed sounds even when the app had paused them while the window was blurred.
- **Fix:** Update to @pixi/sound 6.1.0 or later, which contains pull request #420. A pauseAll() or context.paused = true made while blurred now stays paused on focus. Use resumeAll() to resume, because setting paused = false directly does not resume every sound.
- **Self-check (runtime):** Blur the window, call pauseAll() from the game, focus the window again, and check whether any sound plays. Pass when: All sounds stay paused after focus until the game calls resumeAll().
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D10_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Linked challenges:** `pairs_with` `ch_pixisound53_blur_pause_not_undone_after_autopause_off`: Both involve @pixi/sound auto-pause while the window is blurred.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/sound/pull/420), [2](https://github.com/pixijs/sound/blob/b059b1d23f0a6fa68591989fbc17f9ed7b9a3523/src/webaudio/WebAudioContext.ts)
- **Attribution:** @pixi/sound source and pull requests, licensed MIT; content paraphrased

### PixiJS Sound stays paused after focus when auto-pause is turned off while blurred (`ch_pixisound53_blur_pause_not_undone_after_autopause_off`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** Audio pauses when the window loses focus. The game turns auto-pause off while the window is blurred, and when focus returns the audio stays silent.
- **Root cause:** The focus handler only undid a blur pause while auto-pause was still on, so turning auto-pause off in between left the blur pause in place.
- **Fix:** Update to @pixi/sound 6.1.0 or later, which contains pull request #419. Focus, or a tap that stands in for it, now resumes sounds that a blur paused even if auto-pause was turned off in between.
- **Self-check (runtime):** Blur the window, set autoPause to false, focus the window, and check that sounds paused by the blur play again. Pass when: Sounds paused by the blur resume on focus, and turning auto-pause back on pauses on the next blur.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D10_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/sound/pull/419), [2](https://github.com/pixijs/sound/blob/b059b1d23f0a6fa68591989fbc17f9ed7b9a3523/src/SoundLibrary.ts), [3](https://github.com/pixijs/sound/blob/b059b1d23f0a6fa68591989fbc17f9ed7b9a3523/src/webaudio/WebAudioContext.ts)
- **Attribution:** @pixi/sound source and pull requests, licensed MIT; content paraphrased

### A PixiJS Sound sine tone is twice as loud as full scale and clips (`ch_pixisound53_sine_tone_exceeds_full_scale`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** A generated test tone from utils.sineTone() sounds distorted or much louder than audio files played at the same volume.
- **Root cause:** sineTone() wrote samples from -2 to 2, which is outside the -1 to 1 full-scale range, so the tone clipped.
- **Fix:** Update to @pixi/sound 6.1.0 or later, which contains pull request #416. The tone now peaks at 1 and is about 1 dB quieter at the speakers; use volume to set its level.
- **Self-check (runtime):** Generate a sine tone, read the sample values of its buffer, and check the peak. Pass when: The largest absolute sample is at most 1.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D10_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/sound/pull/416), [2](https://github.com/pixijs/sound/blob/b059b1d23f0a6fa68591989fbc17f9ed7b9a3523/src/utils/sineTone.ts)
- **Attribution:** @pixi/sound source and pull requests, licensed MIT; content paraphrased

### Changing PixiJS Sound instance filters while paused throws an error (`ch_pixisound53_instance_filters_changed_while_paused_throw`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** A game pauses a sound, a channel or all audio, then changes instance.filters, and the game throws an error.
- **Root cause:** Replacing or clearing filters on a paused instance tried to rebuild an audio chain that was paused.
- **Fix:** Update to @pixi/sound 6.1.0 or later, which contains pull request #413. The new filters are kept and applied on resume.
- **Self-check (runtime):** Pause an instance, its sound, its channel and the library in turn, change instance.filters each time, then resume. Pass when: No error is thrown, and the new filters are heard after resume.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D10_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/sound/pull/413), [2](https://github.com/pixijs/sound/blob/b059b1d23f0a6fa68591989fbc17f9ed7b9a3523/src/webaudio/WebAudioInstance.ts)
- **Attribution:** @pixi/sound source and pull requests, licensed MIT; content paraphrased

### A PixiJS Sound stop listener that stops its sound again throws (`ch_pixisound53_stop_listener_stopping_again_throws`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** A stop event handler calls sound.stop(), or destroys the sound, and the game throws an error.
- **Root cause:** Stopping a sound while its own stop listeners were running modified the list of instances being stopped.
- **Fix:** Update to @pixi/sound 6.1.0 or later, which contains pull request #412. sound.stop(), stopAll(), channel.stop() and sound.stop(alias) no longer throw when a stop listener stops or destroys the same sound.
- **Self-check (runtime):** Add a stop listener that calls stop() and one that destroys the sound, stop the sound through each stop method, and watch for errors. Pass when: No error is thrown on either backend.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D10_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/sound/pull/412), [2](https://github.com/pixijs/sound/blob/b059b1d23f0a6fa68591989fbc17f9ed7b9a3523/src/Sound.ts)
- **Attribution:** @pixi/sound source and pull requests, licensed MIT; content paraphrased

### PixiJS Sound close() leaves sounds that are not in the library playing (`ch_pixisound53_close_leaves_sounds_outside_library_playing`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** After sound.close(), a sound created outside the library keeps playing, and stopping or destroying it throws an error.
- **Root cause:** close() only handled sounds registered in the library, so other sounds kept playing and referred to a closed context.
- **Fix:** Update to @pixi/sound 6.1.0 or later, which contains pull request #411. close() now pauses sounds that are not in the library, and stopping or destroying them afterwards does not throw.
- **Self-check (runtime):** Play a sound that is not added to the library, call close(), and check that it stops and that stop() and destroy() do not throw. Pass when: Nothing keeps playing after close(), and later stop or destroy calls do not throw.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D10_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/sound/pull/411), [2](https://github.com/pixijs/sound/blob/b059b1d23f0a6fa68591989fbc17f9ed7b9a3523/src/SoundLibrary.ts)
- **Attribution:** @pixi/sound source and pull requests, licensed MIT; content paraphrased

### PixiJS Sound plays a new sound into a paused sound and reports it as playing (`ch_pixisound53_play_into_paused_sound_is_heard`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** A sound is paused, the game calls play() on it, and the new playback is heard even though the sound is paused. isPlaying can also be wrong.
- **Root cause:** A play into a paused sound started immediately instead of being held, unlike a paused channel.
- **Fix:** Update to @pixi/sound 6.1.0 or later, which contains pull request #410. A play into a sound paused with pause() now starts paused on both backends and is heard after resume.
- **Self-check (runtime):** Pause a sound, call play() on it, check that nothing is heard and isPlaying is false, then resume. Pass when: The new play is silent while paused and plays after resume.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D10_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Linked challenges:** `pairs_with` `ch_pixisound53_isplaying_true_while_paused`: Both are @pixi/sound paused-state bugs where playback state and what is heard disagree.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/sound/pull/410), [2](https://github.com/pixijs/sound/blob/b059b1d23f0a6fa68591989fbc17f9ed7b9a3523/src/Sound.ts)
- **Attribution:** @pixi/sound source and pull requests, licensed MIT; content paraphrased

### PixiJS Sound isPlaying stays true while a sound is paused or after it is destroyed (`ch_pixisound53_isplaying_true_while_paused`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** Game logic that checks sound.isPlaying thinks a paused sound is still playing, or a destroyed sound still reports playing.
- **Root cause:** isPlaying was not updated by the paused setter, and was not cleared when the sound was destroyed.
- **Fix:** Update to @pixi/sound 6.1.0 or later, which contains pull request #409. pause(), resume() and paused now agree with isPlaying, and destroying the sound sets isPlaying to false. Check the isPlaying documentation for which pauses leave it true.
- **Self-check (runtime):** Play a sound, pause and resume it, stop an instance while paused, and destroy the sound, reading isPlaying after each step. Pass when: isPlaying is false while paused and after destroy, and true only while the sound is actually playing.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D10_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/sound/pull/409), [2](https://github.com/pixijs/sound/blob/b059b1d23f0a6fa68591989fbc17f9ed7b9a3523/src/Sound.ts)
- **Attribution:** @pixi/sound source and pull requests, licensed MIT; content paraphrased

### A PixiJS Sound filter moved to another chain still plays the old chain (`ch_pixisound53_cleared_filters_stay_connected`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** After clearing filters on a sound or channel, or moving a filter to another sound, the old effect is still heard.
- **Root cause:** Clearing filters disconnected the filters from each other but left the chain connected to its old first filter.
- **Fix:** Update to @pixi/sound 6.1.0 or later, which contains pull request #407. Clearing filters now also disconnects the chain from its old first filter.
- **Self-check (runtime):** Apply a strong filter to one sound, clear it, move the same filter to another sound, and listen to or measure the first sound. Pass when: The first sound plays without the filter, and the filter affects only its new chain.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D10_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/sound/pull/407), [2](https://github.com/pixijs/sound/blob/b059b1d23f0a6fa68591989fbc17f9ed7b9a3523/src/Filterable.ts), [3](https://github.com/pixijs/sound/blob/b059b1d23f0a6fa68591989fbc17f9ed7b9a3523/src/webaudio/WebAudioInstance.ts)
- **Attribution:** @pixi/sound source and pull requests, licensed MIT; content paraphrased

### PixiJS Sound HTML audio keeps playing after stop() right after play() (`ch_pixisound53_html_audio_plays_after_immediate_stop`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** With the HTML audio backend, calling stop() right after play() leaves the sound playing, and a looping sound never ends.
- **Root cause:** The internal stop only paused the audio element after its asynchronous play event had marked it as playing, so a stop in the same tick as play() did nothing. After a stop the instance was destroyed, so nothing could stop the element later.
- **Fix:** Update to @pixi/sound 6.0.2 or later (also backported to 5.2.4), which contains pull request #299. The element is now always paused, and the AbortError that play() raises when a pause interrupts it is caught.
- **Self-check (runtime):** On the HTML audio backend, call play() and stop() in the same tick, for a normal and a looping sound, and check that nothing is heard. Pass when: Both sounds stay silent after the immediate stop.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D10_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/sound/issues/297), [2](https://github.com/pixijs/sound/blob/b059b1d23f0a6fa68591989fbc17f9ed7b9a3523/src/htmlaudio/HTMLAudioInstance.ts)
- **Attribution:** @pixi/sound source and pull requests, licensed MIT; content paraphrased

### A looping PixiJS Sound stops looping after pause and resume (`ch_pixisound53_loop_lost_after_pause_and_resume`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** A looping sound or sprite is paused and resumed, then plays to the end once and stops, or loops from the wrong point.
- **Root cause:** Resume rebuilt playback without the loop setting or loop region, so looping ended, and a looping sprite could collapse to the tail of the clip.
- **Fix:** Update to @pixi/sound 6.0.3 or later, which contains pull requests #352 and #289. Loops set through play() or on the instance keep looping after pause and resume, and a looping sprite keeps its loop region.
- **Self-check (runtime):** Play a looping sound and a looping sprite, pause and resume each through instance pause and pauseAll/resumeAll, and listen across at least two loop points. Pass when: Both keep looping over the intended region after every resume.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D10_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Linked challenges:** `pairs_with` `ch_pixisound53_muted_instance_audible_after_resume`: Both are @pixi/sound pause and resume bugs that restore the wrong playback state.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/sound/issues/275), [2](https://github.com/pixijs/sound/issues/284), [3](https://github.com/pixijs/sound/blob/b059b1d23f0a6fa68591989fbc17f9ed7b9a3523/src/webaudio/WebAudioInstance.ts), [4](https://github.com/pixijs/sound/blob/b059b1d23f0a6fa68591989fbc17f9ed7b9a3523/src/htmlaudio/HTMLAudioInstance.ts)
- **Attribution:** @pixi/sound source and pull requests, licensed MIT; content paraphrased

### A muted PixiJS Sound instance becomes audible after pause and resume (`ch_pixisound53_muted_instance_audible_after_resume`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** A muted sound is paused and resumed, and it comes back audible even though it is still marked muted.
- **Root cause:** Resuming rebuilt playback through play() without the muted flag, and on Web Audio it also dropped the instance filters.
- **Fix:** Update to @pixi/sound 6.0.2 or later (also backported to 5.2.4), which contains pull request #288. Mute and filters are kept when a paused instance resumes.
- **Self-check (runtime):** Mute an instance with filters, pause and resume it, and measure the output volume. Pass when: The output stays silent while muted, and the filters are still applied.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D10_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/sound/issues/286), [2](https://github.com/pixijs/sound/blob/b059b1d23f0a6fa68591989fbc17f9ed7b9a3523/src/webaudio/WebAudioInstance.ts), [3](https://github.com/pixijs/sound/blob/b059b1d23f0a6fa68591989fbc17f9ed7b9a3523/src/htmlaudio/HTMLAudioInstance.ts)
- **Attribution:** @pixi/sound source and pull requests, licensed MIT; content paraphrased

### Cloning a PixiJS GraphicsContext loses its custom shader (`ch_pixijs53_graphics_clone_loses_custom_shader`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** A dashed or otherwise custom-shaded Graphics is cloned, and the clone draws solid lines or without the custom effect.
- **Root cause:** GraphicsContext.clone() copied the batch mode and drawing state but not the custom shader.
- **Fix:** Update to PixiJS 8.24.0 or later, which contains pull request #12521. The shader reference is now copied with the rest of the context. On older versions, set the custom shader on the clone after cloning.
- **Self-check (runtime):** Clone a GraphicsContext that uses a custom shader, draw both, and compare screenshots. Pass when: The clone draws with the same shader as the original.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D10_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/pull/12521), [2](https://github.com/pixijs/pixijs/blob/faa85b9db4656c4cfcca7ad21a2d0049b18ff85b/src/scene/graphics/shared/GraphicsContext.ts)
- **Attribution:** PixiJS source and pull requests, licensed MIT; content paraphrased

### PixiJS BlurFilter.destroy() leaves its blur passes alive (`ch_pixijs53_blurfilter_destroy_leaves_blur_passes`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** Destroying blur filters does not free their resources, and memory grows as scenes with blur are created and destroyed.
- **Root cause:** The blur passes own their bind groups, uniform groups and destroy listeners, and the base destroy did not destroy them.
- **Fix:** Update to PixiJS 8.24.0 or later, which contains pull request #12562. BlurFilter.destroy() now destroys both blur passes and clears the references.
- **Self-check (measure):** Create and destroy many BlurFilter instances in a loop, and track GPU and listener counts. Pass when: Resource counts return to the baseline after the filters are destroyed.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D10_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/pull/12562), [2](https://github.com/pixijs/pixijs/blob/faa85b9db4656c4cfcca7ad21a2d0049b18ff85b/src/filters/defaults/blur/BlurFilter.ts)
- **Attribution:** PixiJS source and pull requests, licensed MIT; content paraphrased

### PixiJS BitmapText with an SDF or MSDF font leaks a shader on every text update (`ch_pixijs53_bitmaptext_sdf_shader_leak_on_text_update`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** A score or timer drawn with distance-field BitmapText slows down and uses more memory the longer it updates.
- **Root cause:** Each text update created a new distance-field shader instead of reusing the existing one, and listeners piled up on the shared batch.
- **Fix:** Update to PixiJS 8.24.0 or later, which contains pull request #12462. The distance-field shader is reused when the text changes.
- **Self-check (measure):** Update a distance-field BitmapText thousands of times and track shader objects and listener counts. Pass when: Shader and listener counts stay flat while the text updates.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D10_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/issues/12461), [2](https://github.com/pixijs/pixijs/blob/faa85b9db4656c4cfcca7ad21a2d0049b18ff85b/src/scene/text-bitmap/AbstractBitmapTextPipe.ts)
- **Attribution:** PixiJS source and pull requests, licensed MIT; content paraphrased

### PixiJS HDR cube textures fail on Firefox WebGPU and render black (`ch_pixijs53_firefox_webgpu_hdr_cube_fails`)
- **Platforms / Engine / Language:** web | `pixijs` | js_ts
- **Symptom:** On Firefox with WebGPU, an HDR environment cube renders black, and creating the cube texture fails.
- **Root cause:** Firefox offers the rg11b10ufloat-renderable feature but not texture-formats-tier1, which implies it, and PixiJS only asked for tier1. PixiJS makes a cube texture a render attachment, so creating a cube of rg11b10ufloat faces failed.
- **Fix:** Update to PixiJS 8.24.0 or later, which contains pull request #12487. PixiJS now requests rg11b10ufloat-renderable as well.
- **Self-check (runtime):** On Firefox with WebGPU, load an HDR cube made of rg11b10ufloat faces and render it. Pass when: The cube texture is created without an error and the environment is visible.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D10_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/pull/12487), [2](https://github.com/pixijs/pixijs/blob/faa85b9db4656c4cfcca7ad21a2d0049b18ff85b/src/rendering/renderers/gpu/GpuDeviceSystem.ts)
- **Attribution:** PixiJS source and pull requests, licensed MIT; content paraphrased

### PixiJS HTMLText textures come out smaller than their image (`ch_pixijs53_htmltext_texture_smaller_than_image`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** HTMLText looks clipped by a pixel, or the WebGL upload fails with an invalid value error, at some resolutions.
- **Root cause:** The texture size was rounded down before the texture pool scaled it back up, so when the resolution did not divide the image size the texture could be a pixel smaller than the image.
- **Fix:** Update to PixiJS 8.24.0 or later, which contains pull request #12412.
- **Self-check (runtime):** Render HTMLText at several resolutions, including fractional ones, and compare the texture size with the image size. Pass when: The texture is never smaller than the image, and no upload error is logged.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D10_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/issues/11790), [2](https://github.com/pixijs/pixijs/blob/faa85b9db4656c4cfcca7ad21a2d0049b18ff85b/src/scene/text/utils/getPo2TextureFromSource.ts)
- **Attribution:** PixiJS source and pull requests, licensed MIT; content paraphrased

### PixiJS text drop shadows show a second copy of the text at resolution below 1 (`ch_pixijs53_drop_shadow_copy_visible_at_low_resolution`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** When text resolution is below 1, text with a drop shadow shows the hidden copy of the text on the canvas.
- **Root cause:** The hidden copy was moved off the canvas by the canvas pixel height, but the context is scaled by resolution, so at resolutions below 1 the copy stayed visible.
- **Fix:** Update to PixiJS 8.23.0 or later, which contains pull request #12315. The hidden copy is moved by at least the logical canvas height.
- **Self-check (runtime):** Render plain, tagged and SplitText drop shadows at resolutions 0.25 and 0.5 and compare with resolution 1. Pass when: Only the shadow and the main text are visible at every resolution.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D10_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/pull/12315), [2](https://github.com/pixijs/pixijs/blob/faa85b9db4656c4cfcca7ad21a2d0049b18ff85b/src/scene/text/canvas/CanvasTextGenerator.ts)
- **Attribution:** PixiJS source and pull requests, licensed MIT; content paraphrased

### PixiJS render targets that share an antialiased texture lose earlier drawing (`ch_pixijs53_shared_antialiased_texture_loses_earlier_draws`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** Drawing into the same antialiased texture through two render targets loses color or depth from the first target.
- **Root cause:** Each render target kept its own multisample storage, so a second target over the same texture drew into empty samples and resolved them over what the first had drawn. Tile-based GPUs hid the color loss on WebGPU.
- **Fix:** Update to PixiJS 8.23.0 or later, which contains pull request #12372. The samples now live with the texture, so every target over it shares them.
- **Self-check (runtime):** Draw into an antialiased texture with one render target, then draw more with a second target over the same texture, and read back the result on WebGL and WebGPU. Pass when: The earlier drawing is kept and the later drawing is added.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D10_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/pull/12372), [2](https://github.com/pixijs/pixijs/blob/faa85b9db4656c4cfcca7ad21a2d0049b18ff85b/src/rendering/renderers/shared/renderTarget/RenderTargetSystem.ts)
- **Attribution:** PixiJS source and pull requests, licensed MIT; content paraphrased

### PixiJS advanced blend modes and backdrop filters sample the backdrop at the wrong scale (`ch_pixijs53_blend_filter_backdrop_misaligned_at_other_resolutions`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** At some resolutions, an advanced blend mode or a backdrop displacement filter shows the background stretched or shifted from the corner of the filter area.
- **Root cause:** The backdrop is copied at the surface resolution and the input is drawn at the filter resolution, each rounded on its own, so they only cover the same area when the rounding agrees.
- **Fix:** Update to PixiJS 8.23.0 or later, which contains pull request #12368. The backdrop is lined up with the input at any resolution.
- **Self-check (runtime):** Apply an advanced blend filter at several resolutions, including fractional ones, and compare with the same scene at resolution 1. Pass when: The backdrop lines up with the filtered object at every resolution.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D10_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/pull/12368), [2](https://github.com/pixijs/pixijs/blob/faa85b9db4656c4cfcca7ad21a2d0049b18ff85b/src/filters/FilterSystem.ts)
- **Attribution:** PixiJS source and pull requests, licensed MIT; content paraphrased

### PixiJS Particle options set to undefined replace the defaults (`ch_pixijs53_particle_undefined_options_override_defaults`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** Creating a Particle with an option explicitly set to undefined, for example from optional data, gives a particle with missing position, scale or tint.
- **Root cause:** The constructor spread the options over the defaults, so undefined values overwrote default values.
- **Fix:** Update to PixiJS 8.24.0 or later, which contains pull request #12573. Undefined options now fall back to the defaults.
- **Self-check (runtime):** Create particles with some options set to undefined and compare them with particles created with no options. Pass when: Undefined options produce the default values.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D10_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/pull/12573), [2](https://github.com/pixijs/pixijs/blob/faa85b9db4656c4cfcca7ad21a2d0049b18ff85b/src/scene/particle-container/shared/Particle.ts)
- **Attribution:** PixiJS source and pull requests, licensed MIT; content paraphrased

### PixiJS add and erase blend modes look different on WebGPU than on WebGL (`ch_pixijs53_webgpu_add_and_erase_blend_differ_from_webgl`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** Additive glows over transparent areas, or eraser effects, look different or leave color behind when the game runs on WebGPU.
- **Root cause:** On WebGPU, add blended alpha with src-alpha and one-minus-src-alpha, and erase cut the destination color by one-minus-src instead of one-minus-src-alpha.
- **Fix:** Update to PixiJS 8.23.0 or later, which contains pull request #12290. WebGPU now uses the same alpha factors as WebGL.
- **Self-check (runtime):** Draw additive and erase sprites over a transparent render texture on WebGL and WebGPU, and compare the pixels. Pass when: The WebGPU result matches WebGL within rounding.
- **Micro-insights:** Synopsis: PixiJS and @pixi/sound fixes depend on the installed release (syn_D10_pixijs_w53). API names were checked against PixiJS v8.24.0 (source faa85b9) and @pixi/sound 6.2.0 (source b059b1d).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/pull/12290), [2](https://github.com/pixijs/pixijs/blob/faa85b9db4656c4cfcca7ad21a2d0049b18ff85b/src/rendering/renderers/gpu/state/GpuBlendModesToPixi.ts)
- **Attribution:** PixiJS source and pull requests, licensed MIT; content paraphrased

### A Cocos Creator 2D particle with a long lifetime never changes from its start color to its end color (`ch_cocos53_particle2d_long_lifetime_color_never_changes`)
- **Platforms / Engine / Language:** web, mobile, pc | `cocos` | js_ts
- **Symptom:** A ParticleSystem2D with different start and end colors and a lifetime above about 8 seconds keeps the start color for the whole lifetime. A lifetime of about 6 seconds works.
- **Root cause:** The per-frame color change is stored in 8-bit color channels. When the change per frame is smaller than one step, it is rounded away and the color never moves.
- **Fix:** No released fix was found: pull request #19142, which stores the change with more precision, is still open. Until a fix ships, keep lifetimes short enough that the color changes by at least one step per frame, split the effect into shorter particles, or drive the color from game code. Treat these as consider but test.
- **Self-check (runtime):** Run a 2D particle system with white start color, red end color and a 32 second lifetime, and sample particle colors over time. Pass when: Particle colors move from the start color toward the end color during the lifetime.
- **Micro-insights:** Synopsis: Cocos Creator fixes may be on the v3.8.9 branch but not in 3.8.8 (syn_D10_cocos_w53). The 8 second threshold depends on frame rate, because the rounding depends on the change per frame. API names were checked against Cocos Creator engine source on the v3.8.9 branch (14bdffb; latest GitHub release 3.8.8) and cocos4 v4.0.0 (860bdec, latest published tag 4.0.0-beta.5).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-53-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/cocos/cocos-engine/issues/19144), [2](https://github.com/cocos/cocos-engine/pull/19142), [3](https://github.com/cocos/cocos-engine/blob/14bdffb9c4ae96e1f9d1edf3979c5f26c8d4a856/cocos/particle-2d/particle-simulator-2d.ts)
- **Attribution:** Cocos Creator engine source, licensed MIT; content paraphrased

### A Cocos Creator 3D particle system does not play when the frame rate is low (`ch_cocos53_particle_system_does_not_play_at_low_fps`)
- **Platforms / Engine / Language:** web, mobile, pc | `cocos` | js_ts
- **Symptom:** On a slow device, a particle effect emits nothing or misses its bursts, while it plays normally at a high frame rate.
- **Root cause:** The emitter stopped when its time passed the duration plus start delay. At a low frame rate one long frame could pass that point before the emission for that frame ran.
- **Fix:** Use Cocos Creator 3.8.8 or later, which contains commit 8c944a9. The emitter now stops only when the time is more than one frame past the end, and bursts run during the active period or when looping.
- **Self-check (runtime):** Run the effect with the frame rate limited to a low value, such as 10 frames per second, and count emitted particles and bursts. Pass when: The effect emits particles and bursts at low frame rates as it does at high frame rates.
- **Micro-insights:** Synopsis: Cocos Creator fixes may be on the v3.8.9 branch but not in 3.8.8 (syn_D10_cocos_w53). API names were checked against Cocos Creator engine source on the v3.8.9 branch (14bdffb; latest GitHub release 3.8.8) and cocos4 v4.0.0 (860bdec, latest published tag 4.0.0-beta.5).
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-53-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-53-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/cocos/cocos-engine/blob/14bdffb9c4ae96e1f9d1edf3979c5f26c8d4a856/cocos/particle/particle-system.ts)
- **Attribution:** Cocos Creator engine source, licensed MIT; content paraphrased

### A Cocos Creator sprite's alpha does not change on native platforms (`ch_cocos53_native_sprite_alpha_does_not_change`)
- **Platforms / Engine / Language:** mobile, pc | `cocos` | js_ts
- **Symptom:** Fading a sprite works in the web build but the sprite stays opaque in a native build.
- **Root cause:** On native platforms the sprite's alpha change did not mark its color as dirty, so the new alpha was not sent to the renderer.
- **Fix:** Use Cocos Creator 3.8.8 or later, which contains commit 0726f9b.
- **Self-check (runtime):** Fade a sprite in a native build and in the web build, and compare screenshots. Pass when: The sprite fades the same way on native and web.
- **Micro-insights:** Synopsis: Cocos Creator fixes may be on the v3.8.9 branch but not in 3.8.8 (syn_D10_cocos_w53). API names were checked against Cocos Creator engine source on the v3.8.9 branch (14bdffb; latest GitHub release 3.8.8) and cocos4 v4.0.0 (860bdec, latest published tag 4.0.0-beta.5).
- **Playbooks:** [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-53-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/cocos/cocos-engine/blob/14bdffb9c4ae96e1f9d1edf3979c5f26c8d4a856/cocos/2d/components/sprite.ts), [2](https://github.com/cocos/cocos-engine/blob/14bdffb9c4ae96e1f9d1edf3979c5f26c8d4a856/cocos/2d/framework/ui-renderer.ts)
- **Attribution:** Cocos Creator engine source, licensed MIT; content paraphrased

### A SpriteKit light does not light sprites because the sprite lighting mask defaults to zero (`ch_ios53_spritekit_light_does_not_light_sprite_by_default`)
- **Platforms / Engine / Language:** mobile | `ios` | swift_objc
- **Symptom:** A SpriteKit scene adds a light node, but sprites keep their unlit look.
- **Root cause:** A sprite is lit by a light only when the sprite's lightingBitMask and the light's categoryBitMask share a bit. The sprite lightingBitMask defaults to 0, so no light affects it.
- **Fix:** Set lightingBitMask on each sprite that should be lit to a value that shares a bit with the light's categoryBitMask.
- **Self-check (runtime):** Add a light and a sprite, leave the sprite lighting mask at its default, then set it to match the light, and compare screenshots. Pass when: The sprite changes appearance under the light only after its lighting mask shares a bit with the light.
- **Micro-insights:** Synopsis: SpriteKit defaults can silently disable lights, contacts and music use (syn_D10_ios_w53). API names were checked against Apple developer documentation and the engine sources named in this node.
- **Linked challenges:** `pairs_with` `ch_ios53_spritekit_contact_callback_missing_default_mask`: Both SpriteKit features do nothing because a category bit mask defaults to zero.; `pairs_with` `playbook_mobile_ios_android`: Engine guidance for this challenge.
- **Playbooks:** [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://developer.apple.com/documentation/spritekit/skspritenode/lightingbitmask)
- **Attribution:** Apple developer documentation, copyright Apple; content paraphrased

### SpriteKit playSoundFileNamed is not suitable for background music (`ch_ios53_spritekit_playsound_not_for_music`)
- **Platforms / Engine / Language:** mobile | `ios` | swift_objc
- **Symptom:** Background music played with SKAction.playSoundFileNamed cannot be paused, faded or controlled well, and reversing the action does not undo it.
- **Root cause:** Apple documents playSoundFileNamed only for short incidentals and recommends AVAudioPlayer for long-running background music. The action is not reversible.
- **Fix:** Play short sound effects with playSoundFileNamed, and play music with AVAudioPlayer or another audio player that supports pause, volume and looping.
- **Self-check (runtime):** Start music with the chosen music player, pause, change volume and loop it, and check each control works. Pass when: Music can be paused, faded and looped, and sound effects still play.
- **Micro-insights:** Synopsis: SpriteKit defaults can silently disable lights, contacts and music use (syn_D10_ios_w53). API names were checked against Apple developer documentation and the engine sources named in this node.
- **Linked challenges:** `pairs_with` `playbook_mobile_ios_android`: Engine guidance for this challenge.
- **Playbooks:** [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://developer.apple.com/documentation/spritekit/skaction/playsoundfilenamed(_:waitforcompletion:))
- **Attribution:** Apple developer documentation, copyright Apple; content paraphrased

### A Roblox Sound with a high Volume is overwhelming (`ch_roblox53_sound_volume_above_two_overwhelming`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A sound effect or music track is painfully loud even though its Volume is within the allowed range.
- **Root cause:** Sound Volume is multiplicative and ranges from 0 to 10. The creator docs warn that a loud source usually does not need a Volume above 2, because 4 is four times as loud as 1.
- **Fix:** Keep Volume modest for loud sources, and control groups of sounds with a SoundGroup.
- **Self-check (runtime):** Play each sound at its configured Volume on headphones and speakers at a normal device volume, and compare with the other sounds in the game. Pass when: No sound is much louder than the rest of the mix.
- **Micro-insights:** Synopsis: Roblox Studio simulation and sound settings can mislead tests or players (syn_D10_roblox_w53). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-53-troubleshooting)
- **Sources:** [1](https://create.roblox.com/docs/sound/objects), [2](https://create.roblox.com/docs/sound/groups)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Unreal sound occlusion muffles sounds that are not really blocked (`ch_unreal53_occlusion_uses_simple_collision`)
- **Platforms / Engine / Language:** pc, console | `unreal` | cpp, blueprint
- **Symptom:** A sound becomes muffled or quieter even though the listener can see the source, for example near a doorway or an oddly shaped object.
- **Root cause:** Occlusion traces use simple collision by default because it is cheaper, and simple collision can cover openings or extend past the visible shape.
- **Fix:** Enable Use Complex Collision for Occlusion where simple collision gives wrong results, or adjust the simple collision. Objects can be excluded by setting their response to the occlusion trace channel to Ignore.
- **Self-check (runtime):** Move the listener around openings and complex shapes near a sound source, and note where occlusion turns on. Pass when: Occlusion turns on only when the source is actually blocked.
- **Micro-insights:** Synopsis: Unreal tests and audio depend on setup, plugins and collision (syn_D10_unreal_w53). API names were checked against Unreal Engine 5.9 documentation on dev.epicgames.com.
- **Playbooks:** [unreal/PLAYBOOK.md](../../engines/unreal/PLAYBOOK.md#wave-53-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://dev.epicgames.com/documentation/en-us/unreal-engine/sound-attenuation-in-unreal-engine)
- **Attribution:** Unreal Engine documentation, copyright Epic Games; content paraphrased

### Unreal Audio Gameplay Volume components are missing because the plugin is off (`ch_unreal53_audio_gameplay_volumes_plugin_disabled_by_default`)
- **Platforms / Engine / Language:** pc, console | `unreal` | cpp, blueprint
- **Symptom:** A tutorial or design calls for Audio Gameplay Volumes, but the volume or its components cannot be found.
- **Root cause:** The Audio Gameplay Volumes plugin is disabled by default.
- **Fix:** Enable the Audio Gameplay Volumes plugin: open Edit > Plugins, search for the plugin, select its checkbox, and then add the needed behavior components to the volume.
- **Self-check (static):** Open Edit, Plugins, search for Audio Gameplay Volumes, and check whether it is enabled before placing one. Pass when: The plugin is enabled and Audio Gameplay Volume actors and components are available.
- **Micro-insights:** Synopsis: Unreal tests and audio depend on setup, plugins and collision (syn_D10_unreal_w53). API names were checked against Unreal Engine 5.9 documentation on dev.epicgames.com.
- **Playbooks:** [unreal/PLAYBOOK.md](../../engines/unreal/PLAYBOOK.md#wave-53-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://dev.epicgames.com/documentation/en-us/unreal-engine/audio-gameplay-volumes-quick-start), [2](https://dev.epicgames.com/documentation/en-us/unreal-engine/audio-gameplay-volumes-overview)
- **Attribution:** Unreal Engine documentation, copyright Epic Games; content paraphrased

### An Unreal Ambient Sound plays only once (`ch_unreal53_ambient_sound_plays_once_unless_looping`)
- **Platforms / Engine / Language:** pc, console | `unreal` | cpp, blueprint
- **Symptom:** Background ambience placed with an Ambient Sound actor plays once and then stops.
- **Root cause:** The sound asset an Ambient Sound actor points to plays only once per trigger unless it is set to Looping in the Sound Wave or defined as looping in a Sound Cue.
- **Fix:** Enable Looping on the Sound Wave, or use a looping Sound Cue, for ambience that should continue.
- **Self-check (runtime):** Place the Ambient Sound, play the level for longer than the sound's length, and listen. Pass when: The ambience keeps playing.
- **Micro-insights:** Synopsis: Unreal tests and audio depend on setup, plugins and collision (syn_D10_unreal_w53). API names were checked against Unreal Engine 5.9 documentation on dev.epicgames.com.
- **Playbooks:** [unreal/PLAYBOOK.md](../../engines/unreal/PLAYBOOK.md#wave-53-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://dev.epicgames.com/documentation/en-us/unreal-engine/ambient-sound-actor-user-guide-in-unreal-engine)
- **Attribution:** Unreal Engine documentation, copyright Epic Games; content paraphrased

### A VR renderer treats an empty visibility mask as a mask that hides the whole view (`ch_openxr53_visibility_mask_zero_counts_when_unavailable`)
- **Platforms / Engine / Language:** vr | `agnostic` | none
- **Symptom:** In VR, the image goes black or is clipped wrongly on a runtime that does not provide a visibility mask, or after the mask changes.
- **Root cause:** If a view mask is not available, xrGetVisibilityMaskKHR must return vertex and index counts of 0. The mask can also change later, and the runtime then queues one XrEventDataVisibilityMaskChangedKHR event per view.
- **Fix:** Treat zero counts as 'no mask' and render the full view. Poll xrPollEvent for XrEventDataVisibilityMaskChangedKHR and call xrGetVisibilityMaskKHR again for the view named in the event. Use the two-call idiom: if either capacity is 0, the runtime returns the counts.
- **Self-check (runtime):** Run on a runtime without a visibility mask and on one with a mask, and change the headset or lens setting if the runtime allows it. Pass when: The view renders fully when counts are 0, and the mask is refreshed after each mask-changed event.
- **Micro-insights:** Synopsis: OpenXR state must be read from the runtime, not assumed (syn_D10_agnostic_w53). API names were checked against the primary sources named in this node.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-53-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/khr/khr_visibility_mask.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

## Wave 56: Challenge Playbook & Micro-Insights

Added by Wave 56 thin-coverage research (January 2, 2027). Each entry mirrors its sharded micro-node and links to primary sources.

### libGDX default Android audio backend blocks the UI thread when several sounds play at once (`ch_libgdx56_android_default_audio_blocks_ui_thread`)
- **Platforms / Engine / Language:** mobile | `libgdx` | java_kotlin
- **Symptom:** On Android, playing several sound effects concurrently causes hitches or UI stalls.
- **Root cause:** The default Android audio implementation had serious performance problems with concurrent sounds because it blocked the UI thread (libgdx/libgdx pull request #7836).
- **Fix:** Use a libGDX build that includes pull request #7836 (merged on master after libGDX 1.14.2 (released 2026-06-05), so it is not in any release yet), which makes AsynchronousAndroidAudio the default; it runs audio on a separate thread. On 1.14.2, select the asynchronous backend explicitly if the project supports it.
- **Trade-off:** Audio calls become asynchronous, so code that expects a sound to start synchronously should not depend on timing.
- **Self-check (measure):** Play many overlapping sound effects on an Android device and record frame times and UI thread stalls. Pass when: No UI-thread stalls occur while concurrent sounds play.
- **Playbooks:** [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/pull/7836)
- **Attribution:** libGDX source, issues and pull requests, licensed Apache-2.0; content paraphrased
