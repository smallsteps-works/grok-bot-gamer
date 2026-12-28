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

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_vfx_sfx`, `qr_performance` (Triggers A & B).
- **Detailed References:** [ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md) · [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md)
