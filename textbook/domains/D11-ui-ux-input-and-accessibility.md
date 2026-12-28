# D11 — UI/UX, Input & Accessibility

> **Scope:** Effortless phone, tablet, PC, and console controls, clean thumb-zone HUDs, strict layer hygiene, and the 4-Point Accessibility Gate.

## 1. Subdomains
- **Mobile Touch Ergonomics:** thumb-zone placement, **44–52px minimum tap targets**, `CoreUISafeInsets` safe areas, `PreferredInput` adaptation.
- **Layer & Hit-Test Hygiene:** strict `ZIndex` / `DisplayOrder` separation and `Active = false` on non-interactive overlays so invisible frames never swallow taps on Settings or action buttons.
- **HUD Stress Testing:** test long names, huge scores (`999,999,999`), narrow phone screens, and rapid state transitions.
- **4-Point Accessibility Gate:** readable font contrast/size, colorblind-safe cues (shape/icon + color), captions/visual cues for audio, and reduced-motion option.

## 2. Smart Defaults (Silent)
- Dismissing a welcome card returns players to a roamable lobby — never immediately yanks them into a match.
- Put Settings/Menu in the safe top-right/top-left corner with guaranteed top `DisplayOrder`.
- **Any Player Input Is Friction (Protocol 17):** remove or shrink every extra tap, confirmation, or menu between the player and play; keep purchase buttons away from spam-tap zones (Protocol 19).

## 3. Verified AI / Superintelligence Integrations
- **UI Kits & Skills:** `TemporaryLooker22/Stud-UI-Clean-Roblox` (MIT), `Vide` / `React-Lua` reactive HUDs, Tabler & Nieobie CC0/MIT icon packs.
- **Screenshot-Based Layout Audits:** automated HUD stress screenshots at phone (360–390px) and desktop resolutions.

## 4. Failure Modes & Trade-Offs
- **Swallowed taps by invisible overlay (`fm_swallowed_taps_overlay`):** full-screen movement or fade frame steals input from HUD buttons.
- **Information density vs. Mobile clarity:** show at most 3–4 core HUD indicators during active gameplay.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_hud_mobile`, `qr_genre_defaults` (Triggers B & C).
- **Detailed References:** [GENRE_UX_CONVENTIONS.md](../../engines/roblox/GENRE_UX_CONVENTIONS.md) · [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [AI_SKILLS_AND_KNOWLEDGE.md](../../engines/roblox/AI_SKILLS_AND_KNOWLEDGE.md)
