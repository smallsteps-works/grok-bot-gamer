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

## 4.5 Challenge Playbook & Micro-Insights

Apply these silently under Core Principle #0. Surface a detail only when the creator hits the symptom or asks. Each entry is a `challenge` or `failure_mode` node in `ontology/shards/`.

### Controller or keyboard cannot reach every menu item (`ch_gamepad_menu_focus`)
- **Symptom:** A menu opens with nothing focused, the analog stick races through items, or focus gets stuck and a screen cannot be left without a mouse or touch.
- **Fix:** Set an initial focused control whenever a menu opens, confine directional navigation to the active menu, debounce analog-stick navigation, and verify every interactive element is reachable and every screen exitable using only digital input.
- **Concrete settings & micro-insights:**
  - Game Accessibility Guidelines (Basic, motor): all areas of the UI must be accessible with the same input method as gameplay. XAG 107: menus must support both digital and analog navigation and be operable with single, non-simultaneous presses; avoid requiring a held button while adjusting a slider.
  - Godot issue #54959 (3.4): binding the left stick axis to ui_up/ui_down made menu navigation impossible because focus moved repeatedly while the stick was held; fixed in #55480. Maintainers noted the problem had regressed before (#26853, #31880) and suggested a delayed echo for joypad UI navigation.
  - Godot issue #76696 (4.0.3): grab_focus() on the first button after switching tabs worked after mouse clicks but not when the tab was changed with a gamepad; the reporter's workaround re-grabs focus in _process whenever the viewport has no focus owner.
  - bevy-ui-navigation design: navigation stays within the focused menu; wrapping is opt-in per menu; a cycle of menu connections is treated as an error (panic), so model menus as a tree with a single parent.
  - Test every screen with D-pad only, stick only, keyboard only and mouse only, including opening and closing popups.
- **Trade-off:** Explicit focus graphs are predictable but need maintenance as layouts change; automatic spatial navigation is cheaper but can pick surprising neighbours.
- **Sources:** [1](https://github.com/godotengine/godot/issues/54959) [2](https://github.com/godotengine/godot/issues/76696) [3](https://github.com/nicopap/rfcs/blob/ui-navigation/rfcs/41-ui-navigation.md) [4](https://gameaccessibilityguidelines.com/full-list/) [5](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/107)

### Subtitles are hard to read over gameplay (`ch_subtitle_caption_readability`)
- **Symptom:** Subtitles vanish over bright scenes, are too small, run across long lines, or do not say who is speaking or where a sound came from.
- **Fix:** Follow caption presentation rules: identify speakers, limit line length and line count, allow large scaling, and offer a configurable solid background with adjustable opacity.
- **Concrete settings & micro-insights:**
  - XAG 104: avoid lines longer than 40 characters, especially for fast dialogue; show at most two subtitle lines at a time (three only in exceptional cases).
  - XAG 104: subtitle size must be scalable to at least 200% of the minimum default text size; defaults should meet the XAG 101 minimum pixel height, and larger defaults are encouraged because subtitles are on screen briefly.
  - XAG 104: players should be able to put a solid background behind subtitles and set its opacity from 0 to 100%. Keep important HUD elements clear of subtitles at the largest size; place subtitles toward the bottom.
  - XAG 104: show the speaker name when a new speaker starts, and again after a change of speaker or a pause longer than 1-2 minutes; add direction cues such as '>' or '<' for off-screen speakers and labels like '(on radio)'. Let dialogue, background dialogue and ambient captions be toggled separately.
  - Reading speed: Ofcom advises subtitles not exceed 160-180 words per minute. BBC R&D found about 175 WPM rated 'about right', 230 WPM 'too fast' and 115 WPM 'too slow', and concluded the best subtitle rate matches the natural speech rate. Game Accessibility Guidelines (Advanced) ask for age-appropriate words per minute.
  - Game Accessibility Guidelines: subtitles for important speech (Basic); customizable presentation, speaker indication, captions for significant background sounds, and subtitles enabled before any sound plays (Intermediate).
- **Trade-off:** Large subtitles with opaque backgrounds are readable but cover more of the scene; configurability solves both.
- **Sources:** [1](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/104) [2](https://www.bbc.co.uk/rd/blog/2015-09-how-fast-should-subtitles-be) [3](https://gameaccessibilityguidelines.com/full-list/)

### UI text or indicators are hard to see or rely on color alone (`ch_ui_contrast_color_cues`)
- **Symptom:** Low-vision or colorblind players cannot read HUD or menu text, or cannot tell states apart because they differ only by color.
- **Fix:** Meet minimum contrast ratios against the least contrasting background, add a high-contrast mode, avoid baking text into images, and encode meaning with shape, icon or label as well as color.
- **Concrete settings & micro-insights:**
  - XAG 102 contrast: 4.5:1 for standard-size text and visual elements; 3:1 for large-scale text and inactive-element text; placeholder/input text 4.5:1 (3:1 if large); high-contrast mode at least 7:1 for all UI elements.
  - Over non-solid backgrounds, measure contrast against the lowest-contrasting area behind the text.
  - Text inside images cannot be restyled or narrated; overlay real text, ideally on a semi-opaque background. Logos have no minimum contrast requirement.
  - If the platform exposes a high-contrast setting, apply it at first launch until the player changes it.
  - Colorblind options: offer presets (deuteranopia, protanopia, tritanopia) plus custom colors, with a preview across shadowy, midtone and bright scenes (Battlefield 2042 example). The repo's 4-point accessibility gate also requires cues beyond color.
- **Trade-off:** High contrast can be harder for some cognitive disabilities, so make contrast configurable rather than forcing one extreme.
- **Sources:** [1](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102) [2](https://gameaccessibilityguidelines.com/full-list/)

### Holds, mashing or simultaneous buttons block some players (`ch_input_accessibility_options`)
- **Symptom:** Players who cannot hold buttons, mash quickly or press several buttons at once get stuck, even if they remap controls.
- **Fix:** Offer in-game remapping of actions, toggle or auto options for held actions, press alternatives for hold and mash prompts, and digital alternatives for analog-only interactions.
- **Concrete settings & micro-insights:**
  - XAG 107 flags holds of 2-3 seconds or more and rapid repeated presses as barriers; remapping alone does not fix them.
  - Remap actions, not just buttons: a 'pick up' action bound to A+B can be remapped to a single button.
  - Toggles and auto-holds for accelerate, sprint, fire or repeated jumping (Minecraft auto-jump is the cited example). The Long Dark's 'accessible interactions' converts press-and-hold into press.
  - In-game remapping should cover analog and digital controls, independent x/y inversion per stick, and Esc on PC, even if the platform offers remapping; update prompts and tutorials to the new mapping.
  - Game Accessibility Guidelines: remapping (Basic); alternatives to held buttons and to repeated inputs/QTEs, and no required simultaneous actions (Intermediate); advanced motor guidance suggests a 0.5 s post-acceptance delay between inputs.
- **Trade-off:** More input options add settings complexity and can affect competitive balance; expose them as opt-in.
- **Sources:** [1](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/107) [2](https://gameaccessibilityguidelines.com/full-list/)

### HUD or buttons hidden by notches, cutouts or system bars (`ch_mobile_cutout_safe_area`)
- **Symptom:** On notched phones, especially in landscape, buttons or HUD elements sit under the cutout or the game is letterboxed, and the behaviour changes after a target SDK upgrade.
- **Fix:** Let backgrounds extend edge to edge, but place interactive HUD inside the safe area from the platform insets, and recompute on rotation, resize and fold.
- **Concrete settings & micro-insights:**
  - Android layoutInDisplayCutoutMode: DEFAULT lets content enter the cutout only when it is inside a system bar, otherwise content may be letterboxed in landscape; SHORT_EDGES renders into the cutout in both orientations; NEVER avoids it.
  - For apps targeting SDK 35, DEFAULT, SHORT_EDGES and NEVER are interpreted as ALWAYS for non-floating windows, and on Android 15 ALWAYS is the only allowed mode for non-floating windows. So after targeting SDK 35, content goes edge to edge and the game must apply insets itself.
  - Existing mobile playbook guidance: use DisplayServer.get_display_safe_area() in Godot, Screen.safeArea in Unity, env(safe-area-inset-*) on Web/Capacitor; keep pause, health and joysticks out of the Dynamic Island and home-indicator areas.
  - Check both orientations: a cutout on the top edge in portrait moves to a side edge in landscape.
- **Trade-off:** Edge-to-edge looks immersive but requires correct inset handling; letterboxing is safe but wastes screen and can look dated.
- **Sources:** [1](https://developer.android.com/guide/topics/display-cutout)

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_hud_mobile`, `qr_genre_defaults` (Triggers B & C).
- **Detailed References:** [GENRE_UX_CONVENTIONS.md](../../engines/roblox/GENRE_UX_CONVENTIONS.md) · [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [AI_SKILLS_AND_KNOWLEDGE.md](../../engines/roblox/AI_SKILLS_AND_KNOWLEDGE.md)
- **Challenge Nodes:** `ch_gamepad_menu_focus`, `ch_subtitle_caption_readability`, `ch_ui_contrast_color_cues`, `ch_input_accessibility_options`, `ch_mobile_cutout_safe_area` (look up with `scripts/qr.py --id` or `--neighbors`).
