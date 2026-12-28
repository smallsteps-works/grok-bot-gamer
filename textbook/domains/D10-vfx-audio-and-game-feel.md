# D10 — VFX, Audio & Game Feel

> **Scope:** Punchy impacts, readable telegraphs, responsive recoil/hit-stop, commercial-safe SFX/music, and comfortable motion options.

## 1. Subdomains
- **VFX & Shaders:** explosions, hit sparks, trails, weather/rain, ground telegraphs kept within mobile alpha-overdraw budgets.
- **Game Feel ("Juice"):** recoil curves, brief hit-stop on heavy hits, smoothed camera follow, subtle lane-change lean (~5°), and a **reduced-motion option**.
- **SFX & Music:** CC0 sound packs, procedural retro SFX, clean gain staging, and mute-safe visual feedback.

## 2. Smart Defaults (Silent)
- Every critical audio cue (countdown, damage, coin pickup, win) also has a clear visual cue so the game plays great on mute.
- Keep alpha-blended particles (rain, smoke, telegraphs) strictly budgeted on phones.
- Always provide a reduced-motion / screen-shake toggle in Settings.
- **Comfort by Default (Protocol 19):** reduced-motion option on by default for sensitive players, no rapid full-screen flashing (photosensitivity), and gentle default camera shake.

## 3. Verified AI / Superintelligence Integrations
- **Agent-Authored Godot VFX:** `francosae/maneki-vfx` (MIT, JSON compiled to GLSL, 63 example effects, ships as an agent skill; requires Godot 4.7+ with GPU/display).
- **Procedural & CC0 Audio:** `chr15m/jsfxr` (Unlicense), Soundza SoundKit (225 CC0 SFX + 25 CC0 music beds), FMOD/Wwise for larger indies.

## 4. Failure Modes & Trade-Offs
- **Alpha-overdraw frame drop (`fm_alpha_overdraw_drop`):** full-screen rain/smoke particles tank mobile FPS even when triangle count is low.
- **Visual spectacle vs. Readability:** particle bursts must never hide the player or incoming hazards.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_vfx_sfx`, `qr_performance` (Triggers A & B).
- **Detailed References:** [ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md) · [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md)
