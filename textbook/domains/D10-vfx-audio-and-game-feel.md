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
- **Sources:** [1](https://web.archive.org/web/2026/https://devforum.roblox.com/t/sound-playing-delay/4623477) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Sound.yaml) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/ContentProvider.yaml)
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
- **Sources:** [1](https://web.archive.org/web/2026/https://devforum.roblox.com/t/sound-objects-should-be-inversetapered-by-default/2443115) [2](https://create.roblox.com/docs/sound/objects) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Sound.yaml) [4](https://web.archive.org/web/2026/https://devforum.roblox.com/t/soundrolloffmode-is-kinda-iffy/3132005) [5](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/AudioEmitter.yaml)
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

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_vfx_sfx`, `qr_performance` (Triggers A & B).
- **Detailed References:** [ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md) · [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md)
- **Challenge Nodes:** `ch_platformer_forgiveness`, `ch_hit_impact`, `ch_stacking_feel_effects`, `ch_adaptive_music`, `ch_sfx_mix_control`, `ch_gapless_audio_loop`, `ch_particle_alpha_overdraw`, `ch_mobile_audio_latency`, `ch_web_audio_autoplay_unlock`, `ch_sfx_repetition_variation`, `ch_sfx_voice_budget`, `ch_rhythm_latency_calibration` (look up with `scripts/qr.py --id` or `--neighbors`).
