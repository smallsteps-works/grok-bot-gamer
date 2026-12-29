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

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_vfx_sfx`, `qr_performance` (Triggers A & B).
- **Detailed References:** [ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md) · [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md)
- **Challenge Nodes:** `ch_platformer_forgiveness`, `ch_hit_impact`, `ch_stacking_feel_effects`, `ch_adaptive_music`, `ch_sfx_mix_control`, `ch_gapless_audio_loop`, `ch_particle_alpha_overdraw`, `ch_mobile_audio_latency`, `ch_web_audio_autoplay_unlock`, `ch_sfx_repetition_variation`, `ch_sfx_voice_budget`, `ch_rhythm_latency_calibration` (look up with `scripts/qr.py --id` or `--neighbors`).
