# Engine Arbitration Panel — Choosing the Right Game Engine

> **Plain-English Rule:** Never pick an engine because it sounds famous. Pick the **lowest-friction engine** that matches where players will play, what computer you own, and how fast your Grok Bot can build, test, and verify your game automatically.

When a beginner answers Onboarding Card 2 with *"Not sure — pick the easiest one for my idea"* (or wants to compare engines), Grok Bot runs this **Engine Arbitration Panel** and records the one-paragraph decision in `GAME_SPEC.md`.

---

## 1. The 3-Question Beginner Engine Router

Ask these three plain-English questions in order:

1. **Where should players play it first?**
   - *"Inside Roblox with instant free multiplayer & phone/console support"* → **Roblox** ([engines/roblox/TOOLCHAIN_AND_MCP.md](roblox/TOOLCHAIN_AND_MCP.md))
   - *"Click one web link on any phone, Chromebook, or laptop — zero download"* → **WebGL / Browser (KAPLAY, Phaser 4, Three.js)** ([engines/webgl/PLAYBOOK.md](webgl/PLAYBOOK.md))
   - *"Downloadable PC/Mac/Steam/itch.io/mobile indie game I 100% own"* → **Godot 4.8** ([engines/godot/PLAYBOOK.md](godot/PLAYBOOK.md))
   - *"Commercial mobile (iOS/Android), VR/XR headset, or C# Asset Store ecosystem"* → **Unity 6** ([engines/unity/PLAYBOOK.md](unity/PLAYBOOK.md))
   - *"Photorealistic / AA-AAA 3D or Fortnite (UEFN) — and I have a gaming PC with a dedicated GPU"* → **Unreal Engine 5.9** ([engines/unreal/PLAYBOOK.md](unreal/PLAYBOOK.md))
   - *"Learn Python while building a fun 2D arcade/RPG game (that also exports to the browser!)"* → **Pygame-CE + Pygbag** ([engines/pygame/PLAYBOOK.md](pygame/PLAYBOOK.md))

2. **What hardware do you have right now?** (Mandatory Hardware Gate — see §3)
   - Chromebook / older laptop / <8 GB RAM / <20 GB free disk → **WebGL**, **Pygame-CE**, **Roblox**, or **Godot 4** (2D). **Never** route to Unreal 5.
   - Mid-range laptop (8–16 GB RAM, 15+ GB free disk) → **Roblox**, **WebGL**, **Pygame-CE**, **Godot 4**, or **Unity 6**.
   - Dedicated GPU (8+ GB VRAM), 16–32 GB RAM, 100–150+ GB free SSD → All engines unlocked, including **Unreal Engine 5.8/5.9**.

3. **Do you want 100% open-source zero-royalty ownership?**
   - Yes (MIT / Apache-2.0 / LGPL, $0 forever, no revenue caps) → **Godot 4.8**, **WebGL (KAPLAY/Phaser/Three.js/Babylon.js/PlayCanvas)**, or **Pygame-CE**.

---

## 2. Plain-English Engine Decision Matrix (Verified December 2026)

| Engine | Best For | Primary Language | Hardware & Disk Floor | Instant Browser / Zero-Install | Commercial Licensing (Dec 2026) | AI / Headless Verification |
| --- | --- | --- | --- | --- | --- | --- |
| **Roblox** *(Phase 1)* | Kid-safe instant multiplayer, tycoons, obbies, roleplay, phone + PC + console reach | Strict Luau (`--!strict`) | Low (Studio on Win/Mac) | Roblox app (free hosting) | Free to build; Roblox marketplace payout / DevEx share | Studio MCP + Rojo + Lune headless sim + Selene/StyLua |
| **WebGL / Browser** *(KAPLAY / Phaser 4 / Three.js)* | Zero-install 2D/3D browser games, game jams, instant friend links, Poki/CrazyGames | TypeScript + Vite | Very low (any laptop/Linux) | **Native** (1 URL) | **MIT** (KAPLAY, Phaser, PixiJS, Three.js, PlayCanvas) / **Apache-2.0** (Babylon.js) — $0 forever | **Best-in-class:** Vitest + Playwright real canvas FPS & screenshot gate |
| **Godot 4.8** | Downloadable indie 2D/3D, Steam, itch.io, mobile, Web; full ownership | Typed GDScript (default) or C# (.NET 10) | Very low (~100 MB binary, any laptop) | **Yes** (Single-Threaded WebGL2 export) | **MIT** — $0 forever, zero royalties or seat thresholds | Plain-text `.gd`/`.tscn`, `godot --headless`, GUT / gdUnit4, Godot MCP |
| **Pygame-CE + Pygbag** | Kids, first-time Python coders, 2D arcade/platformer/RPG prototypes | Python 3.12+ | Very low (<100 MB install) | **Yes** (`pygbag` WASM → itch.io) | **LGPL-2.1** (`pygame-ce`) + **MIT** (`pygbag`) — $0 forever | 100% Linux headless `SDL_VIDEODRIVER=dummy` pytest + PNG screenshots |
| **Unity 6** | Commercial mobile (iOS/Android), VR/XR, cross-platform 2D/3D, huge Asset Store | C# | Medium (8–16 GB RAM, 10–15 GB disk) | WebGL (heavier bundle) | **Free Personal** up to **$200k** rev/funding; Runtime Fee **canceled**; splash screen **optional** | `CoplayDev/unity-mcp` (MIT) / `IvanMurzak/Unity-MCP` (Apache-2.0) + GameCI |
| **Unreal Engine 5.8 / 5.9** | Photorealistic 3D, stylized AA/AAA 3D, Lumen/Nanite, Fortnite/UEFN | Blueprints + Python (C++ when needed) | **High** (8+ GB VRAM GPU, 16–32 GB RAM, **100–150+ GB SSD**) | **New in UE 5.9:** Browser target builds | Free to build; **5% royalty** after **$1M** gross revenue/title; UE 5.9 non-game threshold **$10M** | Official built-in **Unreal MCP** + Fab MCP + `ChiR24/Unreal_mcp` (MIT) |

---

## 3. Mandatory Hardware & Disk Gates (Run Before Installing Anything)

Before installing an engine or scaffolding a repo, Grok Bot must check the owner's computer:

| Gate | Threshold | If User's Machine Falls Short |
| --- | --- | --- |
| **Unreal Engine 5 Gate** | Dedicated DX12/Vulkan GPU with **8+ GB VRAM**, **16 GB RAM minimum (32 GB recommended)**, **100–150+ GB free SSD** | Stop and explain kindly in plain English. Route to **Godot 4.8**, **Three.js / Babylon.js**, or **Roblox** instead so the user isn't stuck waiting hours on shader compiles or crashes. |
| **Unity 6 Gate** | **8+ GB RAM** (16 GB recommended) and **15+ GB free disk** | If on a Chromebook or low-disk laptop, route to **WebGL (KAPLAY/Phaser)** or **Pygame-CE + Pygbag**. |
| **iOS Publishing Gate** | Requires **macOS + Xcode** (or a macOS CI runner) + **$99/yr Apple Developer Program** | Start with **itch.io WebGL** or **Android** first; add iOS later when ready to invest in Apple signing. |

---

## 4. Licensing Reality Check (Common Myths Cleared Up)

- **Unity Runtime Fee (Myth):** Permanently **canceled** in September 2024. Unity 6 Personal is free up to **$200,000/yr** revenue/funding, and the *"Made with Unity"* splash screen is optional.
- **GPL Art Tools (Myth):** Authoring tools like LibreSprite, Krita, Inkscape, LMMS, and Audacity are GPL, which applies to the *editor code*, **not** to the PNG/SVG/WAV assets you export. Your exported art/audio is 100% yours.
- **Unreal Engine 5.9 EULA (Dec 2026):** Still **5% royalty after $1M gross revenue per game**, while UE 5.9 added public engine source redistribution and raised the non-game seat threshold to $10M.
- **Asset & Shader License Traps:** Always check asset packs before shipping! **Kenney.nl** is CC0 (zero restrictions), **Shadertoy** defaults to **CC BY-NC-SA 3.0 (Non-Commercial)**, **Liberated Pixel Cup (LPC)** is **GPL-3.0 / CC-BY-SA** (copyleft), and **Mana Seed** is a **proprietary commercial license** (not CC0). Full rules in [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](CROSS_ENGINE_ASSETS_AND_PUBLISHING.md).

---

## 5. When to Switch Engines (and When NOT To)

**Do NOT switch engines** just because of a bug, a slow frame rate, or a shiny demo video — 95% of prototypes fail from scope creep, not engine limits.

**DO switch engines cleanly** (keeping your `GAME_SPEC.md`, art/audio assets, and pure math/economy specs intact) when:
1. **Your platform goal fundamentally changed:** e.g., you prototyped a 2D game in Pygame-CE or KAPLAY and now want a full Steam + console + controller release with lighting and shaders → graduate to **Godot 4.8** or **Unity 6**.
2. **You outgrew Roblox's platform boundaries:** e.g., you want to sell a standalone $9.99 game on Steam/itch.io without Roblox's marketplace or age-gated chat rules → move to **Godot 4.8** or **Unity 6**.
3. **Web export size/friction is blocking playtesters:** e.g., your heavy 3D build takes 45 seconds to load in a browser → build a lightweight **KAPLAY / Phaser 4 / Three.js** web vertical slice for rapid playtesting.

---

## 6. Direct Links to All Engine Packs

- **Phase 1 — Roblox:** [engines/roblox/TOOLCHAIN_AND_MCP.md](roblox/TOOLCHAIN_AND_MCP.md)
- **Phase 2 — Godot 4.8:** [engines/godot/PLAYBOOK.md](godot/PLAYBOOK.md)
- **Phase 2 — WebGL / Browser:** [engines/webgl/PLAYBOOK.md](webgl/PLAYBOOK.md)
- **Phase 2 — Unity 6:** [engines/unity/PLAYBOOK.md](unity/PLAYBOOK.md)
- **Phase 2 — Unreal Engine 5.9:** [engines/unreal/PLAYBOOK.md](unreal/PLAYBOOK.md)
- **Phase 2 — Pygame-CE (Python 2D):** [engines/pygame/PLAYBOOK.md](pygame/PLAYBOOK.md)
- **Cross-Engine Assets, Audio, Narrative, Multiplayer & Publishing:** [engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](CROSS_ENGINE_ASSETS_AND_PUBLISHING.md)
