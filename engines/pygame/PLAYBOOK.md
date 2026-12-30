# Pygame-CE (Python 2D) Engine Pack — Playbook

> **Why Pygame-CE + Pygbag Wins for Kids, First-Time Coders & Rapid 2D Prototypes:** Tiny <100 MB install, runs on any laptop or Linux box, compiles in **one command to WebAssembly (`pygbag`)** so friends play instantly in a browser or on **itch.io**, and supports **100% headless `pytest` + PNG screenshot verification** right on Grok Bot's Linux box!

> **STABILITY-BEFORE-POLISH GATE:** Start no finesse or visual polish work until every glitch self-check passes (no script errors in the logs, no multiplayer desync, no save loss or corruption, input that works on every target device, and a frame-time and memory budget that is met). Only after that gate passes, apply the visual target: Roblox-compatible quality comparable to classic top-down action-adventure games, made with original art only and no third-party IP. Rerun the self-checks after each polish pass. Full rule: [Stability-Before-Polish Gate](../../GAMING_BOT_OPERATING_MANUAL.md#stability-before-polish-gate).

> **INDEPENDENT REVIEW (Protocol 27):** Keep the builder's self-checks. When a separate agent reviews or verifies the build, follow [Blinded Independent Verification (Protocol 27)](../../playbooks/blind-independent-verification.md): blind it to the builder's reasoning and self-assessment, use a different verification route where possible, and base any fix on both views. Always apply before publishing, for compliance and for monetization; sample routine changes. For Pygame-CE, compare pytest results with newly captured rendered frames.

---

## 1. Critical Setup Guardrail: `pygame-ce` vs Legacy `pygame`

- **Always use [`pygame-community/pygame-ce`](https://github.com/pygame-community/pygame-ce)** (**LGPL-2.1**) — the active Community Edition fork with faster SDL2/SIMD blitting, float physics rects (`pygame.FRect`), `pygame.Window`, and modern Python 3.12–3.14 wheels.
- **NEVER install both `pygame` and `pygame-ce`** in the same virtual environment (they share the `import pygame` namespace and corrupt each other):
  ```bash
  pip uninstall -y pygame
  pip install pygame-ce pygbag pytest
  ```
- **One-Command WebAssembly Export (`pygbag`):** [`pygame-web/pygbag`](https://github.com/pygame-web/pygbag) (**MIT**) compiles `pygame-ce` to HTML5/WASM. Run `pygbag .` to preview at `http://localhost:8000` and zip `build/web/` directly for itch.io!
- **Desktop-Only OpenGL Alternative (`Python Arcade`):** [`pythonarcade/arcade`](https://github.com/pythonarcade/arcade) (**MIT**) offers GPU sprite lists, shaders, and built-in Tiled support for desktop 2D games with thousands of sprites — **caveat:** it does *not* have `pygbag`'s 1-command browser WASM export.

---

## 2. Mandatory Async Loop & 5-File Beginner Architecture

Write every beginner game with `async def main()` + `await asyncio.sleep(0)` from line 1 so it exports to the browser via `pygbag` with zero rewrite:
- **Copy-Ready Async Starter Loop:** [templates/main_pygbag.py](templates/main_pygbag.py)
- **Clean 5-File Structure:** `main.py` (async `pygbag` loop), `settings.py` (colors/balance constants), `states.py` (Title / Playing / GameOver state machine), `entities.py` (`pygame.FRect` movement + animations), and `assets.py` (safe asset loader with geometric fallbacks before CC0 sprites are added).

---

## 3. Headless `pytest` + Frame-Variance & PNG Screenshot Verification

Grok Bot verifies every Pygame-CE build headlessly on Linux using SDL's dummy drivers before handing it to the user:

```bash
SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy pytest -q
```

- **Copy-Ready Headless Smoke & Legibility Test:** [templates/test_headless_smoke.py](templates/test_headless_smoke.py)

---

## 4. Verified Forkable MIT / BSD Pygame-CE Starter Kits

| Repository | License | Best For |
| --- | --- | --- |
| [`tombackert/ninja-game`](https://github.com/tombackert/ninja-game) | **MIT** | Tight 2D pixel-art platformer (campaign, multiplayer, AI duel). |
| [`SebZanardo/The-Ultimate-Pygame-Structure`](https://github.com/SebZanardo/The-Ultimate-Pygame-Structure) | **MIT** | Clean multi-state Pygame architecture (title → gameplay → pause → game over). |
| [`HubertReX/rpg-dd-game-template`](https://github.com/HubertReX/rpg-dd-game-template) | **MIT** | Built specifically for **`pygame-ce` + `pygbag`** browser deployment. |
| [`dr-hippo/pygame-ce-template`](https://github.com/dr-hippo/pygame-ce-template) | **MIT** | Lightweight game-jam `pygame-ce` boilerplate with build/upload scripts. |
| [`DTNevaeha/Top_Down_RPG_Template`](https://github.com/DTNevaeha/Top_Down_RPG_Template) | **BSD-3-Clause** | Top-down 2D RPG starter (tile movement, camera, collisions). |

*(For 2D art, Tiled/LDtk importers, SFX, itch.io publishing, and the 4-Point Accessibility Gate, see [../CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../CROSS_ENGINE_ASSETS_AND_PUBLISHING.md).)*

**Nearby solutions (Protocol 25):** if a technical fix is missing or fails, follow [Nearby-Solution Reasoning](../../playbooks/nearby-solution-reasoning.md): look for transferable mechanisms in nearby nodes, including other engines, test the adaptation, and record its `insight_trace`.

**Platform rules (Protocol 26):** at project start and before publishing or updating, read the live rules of each target platform ([platform rules précis](../../textbook/platform-rules/README.md) is a guide only; live rules win) and have an independent compliance-checker agent complete the [compliance report](../../textbook/platform-rules/COMPLIANCE_REPORT_TEMPLATE.md). That checker is blinded and uses an alternate route ([Blinded Independent Verification (Protocol 27)](../../playbooks/blind-independent-verification.md)).
