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
- **UI Reference Library (§6.13):** [OpenGame Game UI Database](https://opengame.io/gui) — 15,112 original interface screens in 1,574 complete sets with gameplay clips, searchable by screen type, style, or the game that inspired a set (remote MCP, no key). Custom license allows reference and in-product use but not selling the pictures; named games keep their own rights, so use screens as reference and build an original UI.
- **Console-Game Feel for Menus (§6.13):** make loading screens, onboarding, menus, and HUD interactions look, feel, and sound like a console game rather than a website — tasteful hover/click sounds, tactile buttons with depth instead of flat SaaS-style buttons, and cinematic in-game backgrounds behind menus instead of flat gradients.
- **Optional webcam steering (§6.16):** body movement can be a second way to play (lean to steer, crouch to speed up, stand to brake). Show a short calibration first, process video on the device only and never record or send it, ask before turning the camera on, and always keep keyboard, touch, or controller controls with a fallback when no camera is available ([CROSS_ENGINE §6.16](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#616-godot-road-generator-protonscatter-gdevelop-a-frame-and-renpy-plus-webcam-steering-and-push--kill--leave-alone-notes-vetted-december-28-2026)).

## 4. Failure Modes & Trade-Offs
- **Swallowed taps by invisible overlay (`fm_swallowed_taps_overlay`):** full-screen movement or fade frame steals input from HUD buttons.
- **Information density vs. Mobile clarity:** show at most 3–4 core HUD indicators during active gameplay.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_hud_mobile`, `qr_genre_defaults` (Triggers B & C).
- **Detailed References:** [GENRE_UX_CONVENTIONS.md](../../engines/roblox/GENRE_UX_CONVENTIONS.md) · [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [AI_SKILLS_AND_KNOWLEDGE.md](../../engines/roblox/AI_SKILLS_AND_KNOWLEDGE.md)
