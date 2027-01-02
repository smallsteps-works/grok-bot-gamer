# D11 — UI/UX, Input & Accessibility

> **Scope:** Effortless phone, tablet, PC, and console controls, clean thumb-zone HUDs, strict layer hygiene, and the 4-Point Accessibility Gate.

## 1. Subdomains
- **Mobile Touch Ergonomics:** thumb-zone placement, **44–52px minimum tap targets**, `CoreUISafeInsets` safe areas, `PreferredInput` adaptation.
- **Layer & Hit-Test Hygiene:** strict `ZIndex` / `DisplayOrder` separation and `Active = false` on non-interactive overlays so invisible frames never swallow taps on Settings or action buttons.
- **HUD Stress Testing:** test long names, huge scores (`999,999,999`), narrow phone screens, and rapid state transitions.
- **4-Point Accessibility Gate:** readable font contrast/size, colorblind-safe cues (shape/icon + color), captions/visual cues for audio, and reduced-motion option.
- **Text, Localization & Fonts (`sub_d11_text`):** localized text expansion by source length, pseudo-localization tests, autosize shrink floors, CJK glyph metrics and line height, font fallback chains and baselines, dynamic atlas capacity, and font download size.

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

### Wave 4 challenge nodes (31)

Merged from the Wave 4 parallel research streams (December 28, 2026). Each entry mirrors one shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Virtual joystick feels wrong: fixed stick misses the thumb, floating stick appears on stray taps (`ch_virtual_joystick_floating_vs_fixed`)
- **Symptom:** Players complain the stick is hard to find without looking, or the stick pops up when they meant to tap something else.
- **Fix:** Use a floating/dynamic stick for movement in action games (Apple recommends a thumbstick that appears where the thumb lands), keep fixed sticks where layout predictability matters, and restrict the activation region so stray taps elsewhere do not create a stick.
- **Concrete settings & micro-insights:**
  - Mode vocabularies differ: Godot Virtual-Joystick-Godot has FIXED, DYNAMIC (base jumps to the touch) and FOLLOWING (base follows once the finger passes the clamp zone); Unity EnhancedOnScreenStick has Fixed, Floating (moves to the touch and stays) and Dynamic (moves and follows the drag). 'Dynamic' means different things in the two libraries.
  - Unity's built-in OnScreenStick 'Exact Position With Dynamic Origin' places the origin where the first press lands, but only if that press is inside dynamicOriginRange (a radius around the component); presses outside that circle are ignored.
  - Apple HIG (game controls): for movement, show a virtual thumbstick wherever the player lands their thumb instead of a static position; for camera control, prefer direct-touch panning over a virtual stick; movement is expected on the left half, camera on the right.
  - Roblox's classic Thumbstick re-centres its frame on the touch that begins on it (ThumbstickFrame.Position moves to inputObject.Position), and DynamicThumbstick draws the stick at the touch start position.
  - Godot Virtual-Joystick-Godot reads InputEventScreenTouch in _input and calls set_input_as_handled() for the touch it owns, so touches on the stick do not reach gameplay handlers behind it.
- **Trade-off:** Floating sticks forgive thumb placement but lose the fixed visual anchor and can be triggered by accidental touches if the activation area is large.
- **Sources:** [1](https://raw.githubusercontent.com/MarcoFazioRandom/Virtual-Joystick-Godot/Main/addons/virtual_joystick/virtual_joystick.gd) [2](https://raw.githubusercontent.com/AnnulusGames/EnhancedOnScreenStick/main/README.md) [3](https://docs.unity3d.com/Packages/com.unity.inputsystem@1.19/api/UnityEngine.InputSystem.OnScreen.OnScreenStick.html) [4](https://developer.apple.com/tutorials/data/design/human-interface-guidelines/game-controls.json) [5](https://raw.githubusercontent.com/Roblox/Core-Scripts/master/PlayerScripts/StarterPlayerScripts/ControlScript/MasterControl/Thumbstick.lua)
- **Linked challenges:** `pairs_with` `ch_virtual_joystick_deadzone_and_radius`: Mode choice and dead-zone/radius tuning are set together.; `pairs_with` `ch_mobile_cutout_safe_area`: Joystick activation areas must stay clear of cutouts and the home indicator.; `solves` `res_virtual_joystick_godot` (incoming): Godot joystick with Fixed, Dynamic and Following modes.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.7.

### Virtual joystick drifts at rest or never reaches full speed (`ch_virtual_joystick_deadzone_and_radius`)
- **Symptom:** The character creeps while the thumb rests, or the stick feels sluggish because full speed needs more travel than the thumb can make.
- **Fix:** Apply a radial dead zone and rescale the remaining travel to 0-1, set the max-speed radius to a comfortable thumb sweep, and scale both with screen size.
- **Concrete settings & micro-insights:**
  - Godot Virtual-Joystick-Godot defaults: deadzone_size 10, clampzone_size 75 (pixels). Outside the dead zone, output = (vector - normalize(vector) * deadzone_size) / (clampzone_size - deadzone_size), so the edge of the dead zone maps to 0 and the clamp edge to 1.
  - Roblox DynamicThumbstick (Core-Scripts): RadiusOfDeadZone 2 and RadiusOfMaxSpeed 50 on small screens; both double when min(screen width, height) > 500. Output magnitude = 1 - max(0, (RadiusOfMaxSpeed - distance) / RadiusOfMaxSpeed) beyond the dead zone.
  - Roblox classic Thumbstick uses a fractional deadZone of 0.05 of the stick radius and rescales with (magnitude - deadZone) / (1 - deadZone).
  - Virtual-Joystick-DX defaults: joystick_radius 80 px, thumb_radius 28 px, deadzone 0.15 as a fraction of radius; the deadzone maximum is thumb_radius / joystick_radius, and clampzone_ratio 1.5 (range 1.0-3.0) sets auto-release distance for Dynamic/Following.
  - Virtual-Joystick-DX warns that Input.get_vector() applies its own internal deadzone on top of the joystick's, truncating analog values; use get_axis() per axis when feeding actions.
- **Trade-off:** A larger dead zone hides thumb tremor but eats travel and makes small movements harder; rescaling keeps full speed reachable.
- **Sources:** [1](https://raw.githubusercontent.com/MarcoFazioRandom/Virtual-Joystick-Godot/Main/addons/virtual_joystick/virtual_joystick.gd) [2](https://raw.githubusercontent.com/Roblox/Core-Scripts/master/PlayerScripts/StarterPlayerScripts/ControlScript/MasterControl/DynamicThumbstick.lua) [3](https://raw.githubusercontent.com/Roblox/Core-Scripts/master/PlayerScripts/StarterPlayerScripts/ControlScript/MasterControl/Thumbstick.lua) [4](https://raw.githubusercontent.com/Repechul/Virtual-Joystick-DX/master/addons/virtual_joystick_DX/README.md)
- **Linked challenges:** `pairs_with` `ch_virtual_joystick_screen_size_scaling`: Dead-zone and radius values scale with screen size.; `pairs_with` `ch_virtual_joystick_floating_vs_fixed`: Tuning depends on stick mode.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.72.

### Touch controls are tiny on tablets or huge on small phones (`ch_virtual_joystick_screen_size_scaling`)
- **Symptom:** On a tablet the joystick and jump button look small and are hard to hit; on a small phone custom controls cover too much of the screen.
- **Fix:** Scale touch controls by the smaller viewport dimension with a phone/tablet breakpoint, and test at both phone and tablet sizes.
- **Concrete settings & micro-insights:**
  - Roblox classic Thumbstick: isSmallScreen = min(parentFrame.AbsoluteSize.x, y) <= 500; thumbstickSize 70 px on small screens, 120 px otherwise.
  - Roblox DynamicThumbstick: isBigScreen = min(screenSize.x, screenSize.y) > 500; ThumbstickSize 45, ring 20, dead-zone radius 2 and max-speed radius 50 all double on big screens.
  - Roblox DynamicThumbstick touch area: in portrait the movement frame is full width and 0.4 of height at the bottom, with a gesture area of 0.6 height; in landscape the movement frame is 0.4 width and 2/3 height.
  - Apple HIG: frequently used virtual controls at least 44x44 pt; less important controls such as menus at least 28x28 pt.
- **Trade-off:** Doubling on tablets is simple and matches Roblox defaults, but a continuous scale curve fits foldables and unusual aspect ratios better.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/Core-Scripts/master/PlayerScripts/StarterPlayerScripts/ControlScript/MasterControl/Thumbstick.lua) [2](https://raw.githubusercontent.com/Roblox/Core-Scripts/master/PlayerScripts/StarterPlayerScripts/ControlScript/MasterControl/DynamicThumbstick.lua) [3](https://developer.apple.com/tutorials/data/design/human-interface-guidelines/game-controls.json)
- **Linked challenges:** `pairs_with` `ch_virtual_joystick_deadzone_and_radius`: Sizes and dead zones scale together.; `pairs_with` `ch_hand_ui_target_sizing`: Same minimum-target idea on touch screens and in VR (D18).
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### Touch controls clutter the screen or feel unresponsive (`ch_touch_control_visibility_feedback`)
- **Symptom:** Players say on-screen buttons feel dead, or the controls cover the play area.
- **Fix:** Show controls when relevant, fade idle sticks, and give each press a visible state that is not hidden by the finger, plus sound or haptics.
- **Concrete settings & micro-insights:**
  - Godot Virtual-Joystick-Godot visibility modes: ALWAYS, TOUCHSCREEN_ONLY (hidden when DisplayServer.is_touchscreen_available() is false) and WHEN_TOUCHED (hidden until a touch starts).
  - EnhancedOnScreenStick 'Show Only When Pressed' makes Background and Handle inactive when not touched.
  - Roblox DynamicThumbstick fades with a 0.15 s Quad InOut tween; its background fade in/out uses half-duration 0.3 s by default and 2 s after an orientation change, and runs once per orientation.
  - Apple HIG: a virtual control feels unresponsive without a visual and physical press state; add a press effect such as a glow visible even when the finger covers the control, and combine it with sound and haptics.
  - Apple HIG: hide controls when an action is not available, e.g. hide movement controls until the player touches the screen.
- **Trade-off:** Hiding idle controls reduces clutter but removes the visual anchor players use to find the stick.
- **Sources:** [1](https://raw.githubusercontent.com/MarcoFazioRandom/Virtual-Joystick-Godot/Main/addons/virtual_joystick/virtual_joystick.gd) [2](https://raw.githubusercontent.com/AnnulusGames/EnhancedOnScreenStick/main/README.md) [3](https://raw.githubusercontent.com/Roblox/Core-Scripts/master/PlayerScripts/StarterPlayerScripts/ControlScript/MasterControl/DynamicThumbstick.lua) [4](https://developer.apple.com/tutorials/data/design/human-interface-guidelines/game-controls.json)
- **Linked challenges:** `pairs_with` `ch_haptic_touch_feedback`: Press feedback combines visuals, sound and haptics.; `pairs_with` `ch_virtual_joystick_floating_vs_fixed`: Visibility modes interact with floating sticks.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.55.

### Joystick and buttons swap or drop when several fingers touch (`ch_multitouch_track_by_id`)
- **Symptom:** Holding the joystick and pressing jump makes the character stop, jump gets stuck, or the stick follows the wrong finger.
- **Fix:** On press, store the touch ID that claimed the control; on move and release, act only on events with that ID; clear it on release or cancel.
- **Concrete settings & micro-insights:**
  - Unity Touch.fingerId: the Input.touches array index is not guaranteed to be the same from one frame to the next, while fingerId consistently refers to the same touch across frames.
  - Web Touch.identifier stays consistent for every event of that finger until it is lifted; iterate changedTouches rather than touches[0].
  - Godot Virtual-Joystick-Godot stores _touch_index from event.index on press, ignores new presses while _touch_index != -1, and only reacts to drags and releases whose index matches.
  - Roblox Core-Scripts sticks store the InputObject itself (MoveTouchObject) and compare inputObject == MoveTouchObject in TouchMoved and TouchEnded, so a second finger cannot steal the stick.
  - Virtual-Joystick-DX: in Static/D-Pad mode the control auto-releases if the finger leaves the active region during a drag; in Dynamic/Following mode the base clamps to the region boundary instead.
- **Trade-off:** ID tracking is required for simultaneous controls; it adds bookkeeping for cancel events and app focus loss.
- **Sources:** [1](https://docs.unity3d.com/ScriptReference/Touch-fingerId.html) [2](https://developer.mozilla.org/en-US/docs/Web/API/Touch/identifier) [3](https://raw.githubusercontent.com/MarcoFazioRandom/Virtual-Joystick-Godot/Main/addons/virtual_joystick/virtual_joystick.gd) [4](https://raw.githubusercontent.com/Roblox/Core-Scripts/master/PlayerScripts/StarterPlayerScripts/ControlScript/MasterControl/Thumbstick.lua) [5](https://raw.githubusercontent.com/Repechul/Virtual-Joystick-DX/master/addons/virtual_joystick_DX/README.md)
- **Linked challenges:** `pairs_with` `ch_godot_button_multitouch_limit`: Simultaneous joystick and button presses need multi-touch-capable buttons.; `pairs_with` `ch_unity_ispointerover_touch_fingerid`: The same touch ID identifies the pointer in Unity UI checks.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.6.

### Roblox joystick or button reacts to a finger that started somewhere else (`ch_roblox_touch_drag_enters_gui`)
- **Symptom:** Dragging the camera across the movement area suddenly grabs the joystick, or a button highlights from a drag that started outside it.
- **Fix:** In GuiObject.InputBegan handlers for touch controls, ignore events whose UserInputState is not Enum.UserInputState.Begin, and claim only one touch.
- **Concrete settings & micro-insights:**
  - Roblox Core-Scripts Thumbstick comment: a touch that starts elsewhere on the screen will be sent to a frame's InputBegan event if it moves over the frame, so it checks inputObject.UserInputState ~= Enum.UserInputState.Begin.
  - Both Roblox Thumbstick and DynamicThumbstick also return early if MoveTouchObject is already set, so a second finger cannot take over an active stick.
  - DynamicThumbstick requires inputObject.UserInputType == Enum.UserInputType.Touch before claiming the touch.
- **Trade-off:** Filtering to Begin avoids stolen touches but means a drag that enters a control never activates it, which is usually what touch controls want.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/Core-Scripts/master/PlayerScripts/StarterPlayerScripts/ControlScript/MasterControl/Thumbstick.lua) [2](https://raw.githubusercontent.com/Roblox/Core-Scripts/master/PlayerScripts/StarterPlayerScripts/ControlScript/MasterControl/DynamicThumbstick.lua)
- **Linked challenges:** `pairs_with` `ch_multitouch_track_by_id`: Claim one touch and track it by identity.; `pairs_with` `ch_roblox_gui_active_sink`: Touch delivery to GUI objects depends on Roblox GUI input rules.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.75.

### Godot Button ignores a second finger while another is held (`ch_godot_button_multitouch_limit`)
- **Symptom:** On mobile, holding left and pressing jump does nothing, or only one of two on-screen buttons shows the pressed state.
- **Fix:** Use TouchScreenButton for simultaneous touch buttons, or handle InputEventScreenTouch by index yourself; for testing in the editor enable emulate_touch_from_mouse and disable emulate_mouse_from_touch as the joystick addon recommends.
- **Concrete settings & micro-insights:**
  - Godot proposal #10958: Button does not support multi-touch because it uses mouse emulation to detect touch, and mouse emulation does not support multiple inputs at once; TouchScreenButton must be used instead, but it inherits Node2D, has no anchors, and needs normal/pressed textures.
  - Workaround in that proposal: layer a TouchScreenButton over a regular Button; the pressed-state textures stay wrong when two buttons are pressed, so the author set all button textures to the normal texture.
  - Virtual-Joystick-Godot README multitouch FAQ: set 'Emulate Touch from Mouse' ON and 'Emulate Mouse from Touch' OFF; if other buttons stop working with that setup, use TouchScreenButton instead of TextureButton.
  - Godot defaults: input_devices/pointing/emulate_mouse_from_touch = true, emulate_touch_from_mouse = false.
- **Trade-off:** TouchScreenButton gives real multi-touch but loses Control layout features; custom touch handling keeps layout but must redraw pressed states.
- **Sources:** [1](https://gitmemories.com/godotengine/godot-proposals/issues/10958) [2](https://raw.githubusercontent.com/MarcoFazioRandom/Virtual-Joystick-Godot/Main/README.md) [3](https://raw.githubusercontent.com/godotengine/godot-docs/master/classes/class_projectsettings.rst)
- **Linked challenges:** `pairs_with` `ch_godot_touch_mouse_emulation`: Mouse emulation is the cause and the testing trap.; `pairs_with` `ch_multitouch_track_by_id`: Custom multi-touch buttons track touches by index.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.7.

### Godot touch produces both touch and mouse events, or desktop clicks do not act like touches (`ch_godot_touch_mouse_emulation`)
- **Symptom:** A tap triggers an action twice, or the virtual joystick cannot be dragged with the mouse in the editor.
- **Fix:** Decide which event family the game handles; disable emulate_mouse_from_touch if touch is handled directly, and enable emulate_touch_from_mouse for desktop testing of touch controls.
- **Concrete settings & micro-insights:**
  - Defaults in ProjectSettings: emulate_mouse_from_touch true (sends mouse events when tapping or swiping), emulate_touch_from_mouse false (sends touch events when clicking or dragging the mouse).
  - Virtual-Joystick-Godot prints an error at _ready if emulate_mouse_from_touch is true or emulate_touch_from_mouse is false.
  - Godot Button relies on mouse emulation for touch, so turning emulate_mouse_from_touch off can stop ordinary Buttons reacting to taps; the joystick README notes TextureButton may stop working and suggests TouchScreenButton.
- **Trade-off:** Disabling mouse emulation avoids double handling but breaks controls that depend on it.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/classes/class_projectsettings.rst) [2](https://raw.githubusercontent.com/MarcoFazioRandom/Virtual-Joystick-Godot/Main/addons/virtual_joystick/virtual_joystick.gd) [3](https://raw.githubusercontent.com/MarcoFazioRandom/Virtual-Joystick-Godot/Main/README.md)
- **Linked challenges:** `pairs_with` `ch_godot_button_multitouch_limit`: Emulation settings decide whether Buttons see touch.; `pairs_with` `ch_controller_glyph_switching`: Device-switch detection must ignore emulated mouse events.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.58.

### Godot Android: two fingers placed together and dragged cancel the touches (`ch_godot_android_two_finger_gesture_cancel`)
- **Symptom:** Pinch-zoom or two-stick drags fail only when both fingers land together.
- **Fix:** Handle canceled touches by releasing the control they owned; consider reading InputEventMagnifyGesture/InputEventPanGesture for pinch and pan, and test simultaneous touch-downs separately from staggered ones.
- **Concrete settings & micro-insights:**
  - Issue #99647 (Godot 4.3 stable, Android): as soon as dragging starts after two simultaneous touches, InputEventScreenTouch fires with event.canceled = true for both finger indices; it does not happen if one finger touches and drags first and the second is added later. The note says 'Enable Pan and Scale Gestures for android' is enabled.
  - A maintainer reply suggested receiving InputEventPanGesture and InputEventMagnifyGesture instead, handled in _input.
  - A later commenter reproduced it with Camera2D and reported InputEventMagnifyGesture was not emitted on iOS devices but was on Android.
- **Trade-off:** Gesture events simplify pinch/pan but are not emitted consistently across platforms, so raw touch tracking with cancel handling stays necessary.
- **Sources:** [1](https://gitmemories.com/godotengine/godot/issues/99647)
- **Linked challenges:** `pairs_with` `ch_multitouch_track_by_id`: Canceled touches must release the ID they owned.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.7.

### On-screen controls stop accepting simultaneous presses after an OS or engine update (`ch_ios_multitouch_backend_regression`)
- **Symptom:** Rhythm or fighting games become unplayable on iOS because only one touch button registers.
- **Fix:** When multi-touch breaks after an update, test each graphics backend and OS version, and include simultaneous-press tests on real devices.
- **Concrete settings & micro-insights:**
  - PPSSPP issue #21349: cannot press more than one on-screen button at once on iPhone 13 Pro Max and iPad Mini 5 with iOS/iPadOS 26.3, using OpenGL/GLES; 1.19.3 worked.
  - Reporter: the problem is the OpenGL case and does not happen after switching to Vulkan. Maintainer said Vulkan is recommended on iOS in nearly all cases and a fix was coming in 1.20.2.
- **Trade-off:** Switching backend avoids the bug but changes performance and compatibility on older devices.
- **Sources:** [1](https://gitmemories.com/hrydgard/ppsspp/issues/21349)
- **Linked challenges:** `pairs_with` `ch_multitouch_track_by_id`: Multi-touch failures can come from the platform layer, not ID tracking.
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.66.

### Unity on-screen stick jumps back to centre while the finger is still down (`ch_unity_onscreen_stick_device_switch`)
- **Symptom:** The character stops mid-move even though the thumb is still on the stick.
- **Fix:** Set useIsolatedInputActions to true so the stick uses local Input Actions that are not cancelled by device switching, and check that mouse, pen, touchscreen or XR devices are not in concurrent control schemes of the simulated device.
- **Concrete settings & micro-insights:**
  - Unity Input System OnScreenStick docs: when a device is switched, currently running inputs from the previously active device are cancelled; for OnScreenStick this can call OnPointerUp and the stick jumps back to centre though the pointer was not released.
  - Fix from the docs: useIsolatedInputActions = true creates local Input Actions to drive the stick that are not cancelled when device switching occurs.
  - Typical setup: a mobile on-screen stick simulates the left stick of a gamepad; moving it makes the Input System switch the active device to gamepad.
- **Trade-off:** Isolated actions avoid cancellation but separate the stick from shared action state used elsewhere.
- **Sources:** [1](https://docs.unity3d.com/Packages/com.unity.inputsystem@1.19/api/UnityEngine.InputSystem.OnScreen.OnScreenStick.html)
- **Linked challenges:** `pairs_with` `ch_controller_glyph_switching`: Automatic device switching also drives prompt changes.; `pairs_with` `ch_virtual_joystick_floating_vs_fixed`: Stick behaviour settings live on the same component.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.74.

### Android back gesture steals edge swipes (`ch_android_back_gesture_edge_conflict`)
- **Symptom:** Swiping a side drawer, slider or edge control triggers Back, or swiping up from the bottom leaves the game.
- **Fix:** Keep edge drags away from the side edges where possible; otherwise exclude only the needed edge regions with setSystemGestureExclusionRects (View or Window), re-apply them in onLayout/onDraw, and use immersive mode if gameplay needs swipes near the bottom.
- **Concrete settings & micro-insights:**
  - Android gesture navigation docs: the back gesture is an inward swipe from either the left or right edge; pass a List<Rect> to View.setSystemGestureExclusionRects() (Android 10+), also in ViewCompat.
  - View reference: the system puts a limit of 200 dp on the vertical extent of the exclusions it takes into account; the limit does not apply while the navigation bar is stickily hidden, nor to the input method and home activity.
  - Games and other non-View apps can use Window.setSystemGestureExclusionRects(), and should exclude areas only when necessary, such as during gameplay.
  - Home and quick-switch gestures are bottom swipes that apps cannot opt out of; WindowInsets.getMandatorySystemGestureInsets() reports the touch recognition thresholds. Immersive mode disables system gestures while the user interacts, and swiping from the bottom re-enables them.
  - Exclusion is not needed for broad regions like a whole ScrollView or simple press-and-release buttons; it is meant for precision gestures in a small area, such as an edge swipe or dragging a SeekBar thumb.
- **Trade-off:** Excluding edges protects game gestures but makes Back harder to reach; the 200 dp cap limits how much edge can be protected.
- **Sources:** [1](https://developer.android.com/develop/ui/views/touch-and-input/gestures/gesturenav) [2](https://developer.android.com/reference/android/view/View#setSystemGestureExclusionRects(java.util.List%3Candroid.graphics.Rect%3E))
- **Linked challenges:** `pairs_with` `ch_mobile_cutout_safe_area`: Edge-to-edge layouts put controls into system gesture zones.; `pairs_with` `ch_android_predictive_back_handling`: Back gesture behaviour and back-event handling change together.
- **Evidence prior:** primary code or spec, validity 0.95, novelty 0.7.

### Android back gesture closes the game instead of opening the pause menu (`ch_android_predictive_back_handling`)
- **Symptom:** After a target SDK or OS update, the back swipe exits to the home screen or shows a preview instead of the game's pause or previous screen.
- **Fix:** Handle back through the predictive-back APIs and route it to pause/close-menu logic; opt out only temporarily.
- **Concrete settings & micro-insights:**
  - Android predictive back docs: intercepting back events from KeyEvent.KEYCODE_BACK is no longer supported (KEYCODE_BACK itself is not deprecated for some use cases).
  - Use OnBackPressedCallback in AndroidX Activity 1.6.0 or higher, or the platform OnBackInvokedCallback.
  - Opt out by setting android:enableOnBackInvokedCallback to false on <application> or per activity.
  - Starting with Android 15, the developer option for predictive back animations is no longer available; system animations appear for apps that opted in.
- **Trade-off:** Opting out preserves old key handling for a while but loses the preview and will not be a long-term path.
- **Sources:** [1](https://developer.android.com/guide/navigation/custom-back/predictive-back-gesture)
- **Linked challenges:** `pairs_with` `ch_android_back_gesture_edge_conflict`: Edge conflicts and back handling are separate problems on the same gesture.; `pairs_with` `ch_play_target_api_billing_deadlines`: Target API upgrades can change back behaviour (D16).
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.62.

### iOS home indicator or Control Center swipe interrupts gameplay swipes (`ch_ios_edge_gesture_deferral`)
- **Symptom:** A swipe up from the bottom to act in the game instead shows the home screen or app switcher on the first try.
- **Fix:** Defer system gestures only on edges the game uses, keep controls away from the home indicator, and on Godot check the hide_home_indicator and suppress_ui_gesture combination.
- **Concrete settings & micro-insights:**
  - UIKit preferredScreenEdgesDeferringSystemGestures (iOS 11+): system screen-edge gestures normally take precedence; immersive apps can override it to let app gestures take precedence on chosen edges, and must call setNeedsUpdateOfScreenEdgesDeferringSystemGestures() when the edges change.
  - Unity PlayerSettings.iOS.deferSystemGesturesMode: the system ignores the first swipe on selected edges; Unity notes the iOS Human Interface Guidelines do not recommend turning this on because it could confuse users.
  - Unity: if PlayerSettings.iOS.hideHomeButton is enabled, deferSystemGesturesMode has no effect.
  - Godot defaults: display/window/ios/hide_home_indicator = true and display/window/ios/suppress_ui_gesture = true; suppress requires two swipes to access gesture-based iOS UI, but has no effect on the home indicator if hide_home_indicator is true.
  - Apple HIG game controls: position buttons where they do not overlap system features like the Home indicator or Dynamic Island.
- **Trade-off:** Deferring protects gameplay swipes but makes leaving the game take two swipes, which Apple discourages.
- **Sources:** [1](https://developer.apple.com/tutorials/data/documentation/uikit/uiviewcontroller/preferredscreenedgesdeferringsystemgestures.json) [2](https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.iOS-deferSystemGesturesMode.html) [3](https://raw.githubusercontent.com/godotengine/godot-docs/master/classes/class_projectsettings.rst) [4](https://developer.apple.com/tutorials/data/design/human-interface-guidelines/game-controls.json)
- **Linked challenges:** `pairs_with` `ch_mobile_cutout_safe_area`: Home-indicator area is also a safe-area inset.; `pairs_with` `ch_android_back_gesture_edge_conflict`: Same edge-gesture conflict on Android.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.72.

### Roblox frame set to Active still lets clicks reach buttons underneath (`ch_roblox_gui_active_sink`)
- **Symptom:** A modal or overlay is open, yet players can still click buttons hidden behind it.
- **Fix:** For blocking overlays, use a transparent GuiButton (ImageButton/TextButton) covering the area, or InputSink.All where available, and test on desktop and mobile.
- **Concrete settings & micro-insights:**
  - DevForum bug report (Jan 2025): Active = true on Frames and CanvasGroups did not stop clicks on UI underneath on an Intel MacBook, while it did sink input to the game world; another user saw buttons 10 ZIndex below an Active, higher-ZIndex Frame still process input.
  - Roblox staff (Apr 2025): many experiences rely on the broken behaviour, so fixing it is hard; since buttons sink clicks, use a fully transparent image or text button filling the frame to stop clicks.
  - GuiObject.Active docs: determines whether the GuiObject sinks input to 3D space such as ClickDetector/DragDetector; for GuiButtons it determines whether Activated fires, while InputBegan/InputChanged/InputEnded fire regardless of Active.
  - GuiObject.InputSink (newer): None, Activate (sinks mouse-button and touch press/release used to activate, lets other input such as mouse movement pass) and All; defaults to None except on GuiButtons, where it defaults to Activate. Docs call it a more granular successor to Active.
  - InputSink rollout (Apr 2026) was rolled back after it broke mobile controls, e.g. a fire button with Active false that previously let players move the camera while shooting.
- **Trade-off:** Transparent button blockers work today but depend on button sinking rules; InputSink is clearer but its rollout showed compatibility risk.
- **Sources:** [1](https://create.roblox.com/docs/reference/engine/classes/GuiObject) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/GuiObject.yaml)
- **Linked challenges:** `fails_via` `fm_swallowed_taps_overlay`: Overlay hit-testing mistakes either leak clicks through or swallow them.; `pairs_with` `ch_roblox_touch_mouse_sink_difference`: Sinking differs between mouse and touch.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.86, novelty 0.78.

### Roblox GUI behaves differently for mouse and touch (`ch_roblox_touch_mouse_sink_difference`)
- **Symptom:** A menu works with a mouse in Studio but blocks touches or camera drags on phones.
- **Fix:** Test GUI hit-testing with the Device Emulator and on real phones, not only with a mouse; check ancestor containers for unexpected sinking on touch.
- **Concrete settings & micro-insights:**
  - DevForum (Nov 2025): a Frame with Active true sinks input and prevents its parent GuiButton's activation when input is Touch, but not when input is Mouse; setting the child differently made both fire.
  - Reply: on mobile (Android and iOS) a CanvasGroup with Active false sank touch input over a large part of the right side of the screen, leaving less room to move the camera, even though child frames and buttons behaved as expected.
  - Evidence status: consider_but_test, low confidence, because no official source confirms this report. Test: Put an Active Frame inside a GuiButton, activate it with a mouse and with touch in the Device Emulator and on a phone, and compare whether the parent button fires; repeat with a CanvasGroup whose Active is false over the camera drag area.
- **Trade-off:** Mouse testing is fast but misses touch-only sinking; device testing costs time.
- **Sources:** [1](https://web.archive.org/web/20260904141746/https://devforum.roblox.com/t/inconsistent-guiobject-input-mouse-vs-touch/4044311)
- **Linked challenges:** `pairs_with` `ch_roblox_gui_active_sink`: Active/InputSink behaviour is platform dependent.; `pairs_with` `ch_mobile_agent_emulator_feedback_loop`: Device emulator checks catch touch-only UI bugs (D17).
- **Evidence prior:** single practitioner report, validity 0.56, novelty 0.74. Evidence status: consider_but_test (low confidence); the DevForum provenance link is kept as a reference.

### Roblox gameplay input fires even when the player tapped a GUI (`ch_roblox_inputbegan_vs_processed`)
- **Symptom:** Tapping a button also swings a weapon or moves the camera.
- **Fix:** Ignore UserInputService events where gameProcessedEvent is true for gameplay actions, or check PlayerGui:GetGuiObjectsAtPosition, remembering its coordinates are relative to the top-left after the GUI inset.
- **Concrete settings & micro-insights:**
  - UserInputService docs: gameProcessedEvent indicates whether the engine internally observed and acted on the input, generally UI processing; to ignore events handled by Roblox like scrolling in a ScrollingFrame, check that it is false.
  - GuiObject docs: InputBegan, InputChanged and InputEnded work as normal no matter the value of Active.
  - BasePlayerGui:GetGuiObjectsAtPosition returns GuiObjects at a screen position sorted top to bottom; x and y are relative to the top-left corner after the GUI inset is applied (GuiService:GetGuiInset()).
  - DevForum reports describe UserInputService.InputBegan detecting clicks through frames, with GetGuiObjectsAtPosition suggested as one way to check what is under the pointer (seen in search excerpts; thread not archived).
- **Trade-off:** Checking gameProcessedEvent is simple but depends on correct sinking by the GUI, which has had platform inconsistencies.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/UserInputService.yaml) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/GuiObject.yaml) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/BasePlayerGui.yaml)
- **Linked challenges:** `pairs_with` `ch_roblox_gui_active_sink`: gameProcessedEvent depends on GUI sinking.; `pairs_with` `ch_unity_ispointerover_touch_fingerid`: Same 'is the pointer over UI' question in Unity.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### Godot gameplay reacts to clicks meant for UI, or UI never sees input (`ch_godot_input_propagation_order`)
- **Symptom:** Clicking a menu button also fires a shot or selects something in the world.
- **Fix:** Handle gameplay clicks and taps in _unhandled_input; use _input only to filter events before the GUI; mark consumed events handled.
- **Concrete settings & micro-insights:**
  - Docs order: (3) Node._input(); (4) GUI via Control._gui_input() and the gui_input signal, consumed with Control.accept_event(); (5) _shortcut_input() for key, shortcut and joypad button events; (6) _unhandled_key_input() for keys; (7) _unhandled_input(); (8) physics object picking if enabled.
  - Docs: for gameplay input, _unhandled_input() is generally a better fit than _input() because it lets the GUI intercept events; _unhandled_input is ideal for full-screen gameplay events so they are not received when a GUI is active.
  - Events propagate to nodes in reverse depth-first order, bottom of the scene tree first. _gui_input is different: GUI mouse events travel up only through direct ancestors of the targeted Control, and GUI keyboard and joypad events do not travel up the tree; otherwise they propagate as non-GUI events through _unhandled_input.
  - Object picking runs last, so a Control that stops the mouse event prevents clicking 3D/2D objects behind it.
- **Trade-off:** _input gives first access but bypasses GUI consumption; _unhandled_input respects UI but runs later.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/inputs/inputevent.rst)
- **Linked challenges:** `pairs_with` `ch_godot_mouse_filter_pass_vs_ignore`: Whether GUI consumes an event depends on mouse_filter.; `pairs_with` `ch_godot_pause_timer_default`: Pause menus combine input handling with pause behaviour (D05).
- **Evidence prior:** primary code or spec, validity 0.95, novelty 0.55.

### Godot Control blocks clicks to the game, or Pass does not reach the node behind (`ch_godot_mouse_filter_pass_vs_ignore`)
- **Symptom:** A full-screen UI root or decorative overlay stops clicks reaching gameplay, or a Pass overlay still blocks _unhandled_input.
- **Fix:** Set decorative or container Controls to Ignore so events continue to controls behind and to _unhandled_input; do not expect Pass to reach nodes underneath; set children individually or use mouse_behavior_recursive.
- **Concrete settings & micro-insights:**
  - Control docs: mouse_filter default is 0 (MOUSE_FILTER_STOP). Stop receives mouse events and they are automatically marked as handled and do not propagate further.
  - Pass: if the control does not handle the event, it propagates up to its parent control until a non-CanvasItem, a Stop control, or a top-level CanvasItem; if no control handled it, it goes to _shortcut_input().
  - Ignore: the control does not receive mouse events through _gui_input nor mouse_entered/mouse_exited, and does not block other controls.
  - Pilvinen (2023): sibling nodes do not react to Pass; Pass only passes to the direct parent. Put the detecting element above the button in the hierarchy so the button can Pass events up to it.
  - Proposal #3320 notes Pass has two caveats: _unhandled_input() does not fire on other nodes even if the input is not accepted, and input propagates up, the opposite of how Ignore propagates down.
  - Godot forum (2025): setting a wrapper Control to Ignore did not affect its children; children must be set individually (multi-select in the Inspector) or by script.
- **Trade-off:** Ignore lets clicks through but also disables hover signals on that control; Pass keeps hover but blocks nodes behind.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/classes/class_control.rst) [2](https://pilvimaa.fi/godot-control-node-mouse-input-handling-order/) [3](https://www.gitmemories.com/godotengine/godot-proposals/issues/3320) [4](https://forum.godotengine.org/t/control-nodes-blocking-touchscreen-mouse/105188.json)
- **Linked challenges:** `fails_via` `fm_swallowed_taps_overlay`: Default Stop on overlays swallows taps.; `pairs_with` `ch_godot_input_propagation_order`: mouse_filter decides whether events reach _unhandled_input.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.68.

### Godot control needs to observe clicks and still let them through to what is behind (`ch_godot_mouse_filter_traverse_gap`)
- **Symptom:** A UI layer wants hover or click notifications while the game world behind still receives the same click.
- **Fix:** Design so only one layer owns each click; if both must react, use the documented workaround carefully or handle the gameplay reaction from the UI layer itself.
- **Concrete settings & micro-insights:**
  - Proposal #13818 (Dec 2025): PASS bubbles up, so it cannot pass to nodes behind; the proposed TRAVERSE would accept the event and let it through as unhandled, and a traverse control could never be focused.
  - Maintainer comment: mouse input always reaches a single control, which is expected in any GUI library; the control then decides based on mouse filter.
  - Proposal #3320 workaround: set the Control visible = false, re-send the event with Input.propagate_event()/parse_input_event, wait one idle frame, then set visible = true.
- **Trade-off:** Re-propagation works but is frame-timed and fragile; routing the reaction through one owner is simpler.
- **Sources:** [1](https://gitmemories.com/godotengine/godot-proposals/issues/13818) [2](https://www.gitmemories.com/godotengine/godot-proposals/issues/3320)
- **Linked challenges:** `pairs_with` `ch_godot_mouse_filter_pass_vs_ignore`: Explains why Pass does not solve pass-through.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.72.

### Unity IsPointerOverGameObject returns false for touches (`ch_unity_ispointerover_touch_fingerid`)
- **Symptom:** Tapping a UI button also moves the camera or fires, because the game thinks the touch was not over UI.
- **Fix:** On touch, call IsPointerOverGameObject with the touch ID; with the Input System, pass Touchscreen.primaryTouch.touchId or a negative value for any pointer; re-test after Unity upgrades.
- **Concrete settings & micro-insights:**
  - uGUI EventSystem.cs: IsPointerOverGameObject() returns IsPointerOverGameObject(PointerInputModule.kMouseLeftId); remarks say without a pointerId it defaults to the left mouse button (pointerId = -1), and for touch to pass a touch ID such as Input.GetTouch(0).fingerId.
  - PointerInputModule.cs: kMouseLeftId = -1; touch pointer data is keyed by input.fingerId.
  - Input System UI module docs: for touch use TouchControl.touchId; any negative value such as -1 means any pointer; a touch pointer stays valid for one frame after Ended/Canceled, so on the release frame it is still considered over the object.
  - InputSystemUIInputModule.cs warns that calling IsPointerOverGameObject() from within event processing, such as InputAction callbacks, queries UI state from the last frame.
  - Unity Discussions (June 2024): after updating to 2022.3.34, IsPointerOverGameObject always returned false when supplied with a touch id; reverting to 2022.3.33 fixed it.
- **Trade-off:** Per-touch checks are correct for multi-touch but need the right ID source for each input backend.
- **Sources:** [1](https://raw.githubusercontent.com/Unity-Technologies/ugui/main/com.unity.ugui/Runtime/UGUI/EventSystem/EventSystem.cs) [2](https://raw.githubusercontent.com/Unity-Technologies/ugui/main/com.unity.ugui/Runtime/UGUI/EventSystem/InputModules/PointerInputModule.cs) [3](https://docs.unity.com/en-us/com.unity.inputsystem/7.1.0/script-reference/unityengine/inputsystem/ui/inputsystemuiinputmodule/ispointerovergameobject) [4](https://raw.githubusercontent.com/Unity-Technologies/InputSystem/stable/Packages/com.unity.inputsystem/InputSystem/Plugins/UI/InputSystemUIInputModule.cs) [5](https://web.archive.org/web/20260124213319/https://discussions.unity.com/t/2022-3-34-breaks-ispointerovergameobject-with-touches/950943)
- **Linked challenges:** `pairs_with` `ch_multitouch_track_by_id`: Uses the same stable fingerId.; `pairs_with` `ch_unity_ui_raycast_blockers`: Blocking UI must be detected correctly on touch.
- **Evidence prior:** primary code or spec, validity 0.94, novelty 0.66.

### Unity UI button ignores clicks because an invisible element is in front (`ch_unity_ui_raycast_blockers`)
- **Symptom:** A button does nothing, or clicking anywhere fires one button.
- **Fix:** Log the UI under the pointer, find the first hit, and disable Raycast Target on non-interactive graphics or Blocks Raycasts on display-only panels.
- **Concrete settings & micro-insights:**
  - Within one Canvas, UI later in the Hierarchy is drawn on top and gets clicks first; a fully transparent full-screen Image still blocks clicks while Raycast Target is checked.
  - Raycast Target is checked on text by default; if the text area is larger than the button, clicking next to the button also fires it.
  - CanvasGroup 'Blocks Raycasts' off makes none of the children block clicks, including buttons inside that panel.
  - With two Canvases, the one with higher Sort Order blocks the other. World Space canvases need an Event Camera, otherwise Unity falls back to the MainCamera-tagged camera and the button cannot be clicked if none exists.
  - An EventSystem without an input module still raycasts but never delivers clicks, with no Console warning.
- **Trade-off:** Disabling raycasts on decorative UI fixes blocking but must not be applied to the button's own Image.
- **Sources:** [1](https://vervecode.dev/en/gamedev/unity-button-not-working/)
- **Linked challenges:** `fails_via` `fm_swallowed_taps_overlay`: Invisible raycast targets swallow clicks.; `pairs_with` `ch_unity_multiple_eventsystems`: EventSystem setup is the other half of click delivery.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.5.

### Unity warns about multiple EventSystems after loading scenes or plugins (`ch_unity_multiple_eventsystems`)
- **Symptom:** Console spam 'There are 2 event systems in the scene', or UI input behaves unpredictably after scene loads.
- **Fix:** Keep a single EventSystem, often on a persistent object, and remove duplicates brought in by copied UI or additive scenes.
- **Concrete settings & micro-insights:**
  - VerveCode: copying UI can bring in an extra EventSystem; the Console keeps printing 'There are 2 event systems in the scene. Please ensure there is always exactly one event system in the scene'. Clicks still work, but keep one and delete the other.
  - A missing EventSystem means UI receives no clicks; Unity creates one with the first UI element from the menu.
- **Trade-off:** A persistent EventSystem avoids duplicates across scenes but must be cleaned up when plugins add their own.
- **Sources:** [1](https://vervecode.dev/en/gamedev/unity-button-not-working/)
- **Linked challenges:** `pairs_with` `ch_unity_ui_raycast_blockers`: Both are common causes of unresponsive Unity UI.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.45.

### Translated HUD labels overflow buttons and tabs (`ch_localization_text_expansion`)
- **Symptom:** German, French or Italian button labels are cut off or overlap icons.
- **Fix:** Reserve expansion by source length, allow wrapping or growth, avoid fixed-width containers, and test with pseudo-localization.
- **Concrete settings & micro-insights:**
  - W3C/IBM average expansion from English into European languages: up to 10 characters 200-300%; 11-20: 180-200%; 21-30: 160-180%; 31-50: 140-160%; 51-70: 151-170%; over 70: 130%.
  - Flickr 'views' example: Korean 0.8x, Chinese 1.2x, Portuguese 2.6x, French 2.6x, German 2.8x, Italian 3x; W3C counts each Chinese or Korean character as two English characters in width.
  - German, Finnish and Dutch compound nouns such as 'Eingabeverarbeitungsfunktionen' may not wrap automatically in narrow tabs or buttons.
  - Microsoft pseudolocalization: for English source, a good heuristic is to lengthen text by 40%; extreme real translations can be 200% or 400% longer; one- or two-word strings grow proportionally more.
  - Abbreviations made to fit may not exist in other languages; 'FAQ' stays 'FAQ' in German and French but becomes 'Perguntas freqüentes' in Portuguese.
- **Trade-off:** Generous space avoids overflow but loosens compact HUD layouts.
- **Sources:** [1](https://www.w3.org/International/articles/article-text-size/) [2](https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization)
- **Linked challenges:** `pairs_with` `ch_pseudolocalization_ui_test`: Pseudo-localization verifies expansion headroom.; `pairs_with` `ch_text_autosize_shrink_floor`: Auto-shrink is one fallback when space runs out.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.6.

### Localization bugs appear only after translation arrives (`ch_pseudolocalization_ui_test`)
- **Symptom:** UI looks fine in English, then breaks when translated strings arrive late in production.
- **Fix:** Generate pseudo-localized strings with about 40% expansion for English, padding with characters from other scripts, and screenshot every screen.
- **Concrete settings & micro-insights:**
  - Microsoft: expand the string to simulate longer translations; pad to the expansion length using characters from other scripts such as Greek, Cyrillic, Asian and Indic, which helps reveal clipping and font-handling issues.
  - Microsoft: English source heuristic is +40%; shrinkage generally causes fewer issues than growth and is hard to simulate.
  - Pseudo-localization also tests font fallback because padded characters may not exist in the base font.
- **Trade-off:** Pseudo-localization finds layout issues early but does not replace review of real translations.
- **Sources:** [1](https://learn.microsoft.com/en-us/globalization/methodology/pseudolocalization)
- **Linked challenges:** `pairs_with` `ch_localization_text_expansion`: Expansion figures set the pseudo-localization amount.; `pairs_with` `ch_cjk_font_fallback_tofu`: Other-script padding reveals missing glyphs.; `verifies` `ch_localization_text_expansion`: Pseudo-localized screenshots verify expansion headroom.
- **Evidence prior:** primary code or spec, validity 0.91, novelty 0.58.

### Long localized text shrinks until unreadable or gets cut (`ch_text_autosize_shrink_floor`)
- **Symptom:** German labels become tiny, or long names are clipped mid-word.
- **Fix:** Set a readable minimum size, prefer wrapping or layout growth before shrinking, and use ellipsis only where truncation is acceptable.
- **Concrete settings & micro-insights:**
  - Unity UI Toolkit Best Fit: set minimum and maximum font size; supports word wrapping and ellipsis truncation. Example USS: -unity-text-auto-size: best-fit 5px 100px.
  - Roblox UITextSizeConstraint: MaxTextSize defaults to 1000 px and must be >= MinTextSize; MinTextSize defaults to 1 px. With TextScaled, text scales with the container until it hits the min or max.
  - Godot Label text_overrun_behavior sets clipping behaviour when text exceeds the bounding rectangle; autowrap_mode wraps inside the node's rectangle when not OFF.
  - Roblox default MinTextSize of 1 means TextScaled text can shrink to unreadable sizes unless a floor is set.
- **Trade-off:** Shrinking keeps layout fixed but hurts readability; growing the container keeps readability but shifts layout.
- **Sources:** [1](https://docs.unity3d.com/6000.6/Documentation/Manual/ui-systems/auto-sizing-text-elements.html) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/UITextSizeConstraint.yaml) [3](https://raw.githubusercontent.com/godotengine/godot-docs/master/classes/class_label.rst)
- **Linked challenges:** `trades_off_against` `ch_localization_text_expansion`: Shrinking trades readability for fixed layout.; `pairs_with` `ch_ui_contrast_color_cues`: Small text also reduces readability for low-vision players.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.55.

### CJK or Thai text fits by character count but overflows or clips vertically (`ch_cjk_glyph_width_and_line_height`)
- **Symptom:** Japanese labels overflow a box sized by character count, or Thai/Arabic text is clipped at the top or bottom.
- **Fix:** Size by rendered width and line height per script, not character count, and leave vertical room for tall scripts.
- **Concrete settings & micro-insights:**
  - W3C: English 'desktop' becomes Japanese katakana with one fewer character but typically takes much more horizontal space.
  - W3C: non-Latin text commonly has taller characters and needs more line spacing; examples include Thai, Arabic (especially Nastaliq), Chinese, Devanagari, Japanese, Korean and Tibetan.
  - W3C counts each Chinese and Korean character as two English characters in width when comparing lengths.
- **Trade-off:** Per-script metrics need font testing per language but prevent clipping.
- **Sources:** [1](https://www.w3.org/International/articles/article-text-size/)
- **Linked challenges:** `pairs_with` `ch_localization_text_expansion`: Width and height growth complement length expansion.; `pairs_with` `ch_cjk_fallback_baseline_mismatch`: Fallback fonts can shift baselines on the same line.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.55.

### Chinese, Japanese or Korean text shows boxes (tofu) (`ch_cjk_font_fallback_tofu`)
- **Symptom:** CJK text is boxes on some devices, or looks fine in the editor and breaks on a phone.
- **Fix:** Ship a licensed CJK fallback font, set it in the engine fallback chain, and disable or test without system fallback to see real coverage.
- **Concrete settings & micro-insights:**
  - Unity TextMeshPro: boxes appear when neither the font asset nor its fallbacks contain the character; add a dynamic font asset (e.g. Noto Sans TC, OFL) to Fallback Font Assets. Windows fonts such as Microsoft JhengHei cannot be shipped.
  - VerveCode: starting with Unity 6.7, the Editor fills missing characters from system fonts, so boxes show only on devices without CJK fonts; turn off the OS font fallback option and reopen the project to check. On Traditional Chinese Windows, Unity picked Microsoft YaHei, a Simplified Chinese font.
  - Godot automatically uses system fonts as fallbacks, which can display CJK and emoji without a custom font; loading system fonts works on Windows, macOS, Linux, Android and iOS, but Android is unreliable because there is no official API and vendors modify configuration files.
  - Godot: a base font with zero Hangul glyphs silently falls through to whatever CJK font the OS has, breaking consistency across platforms (Crob Apps, shipped in seven languages).
- **Trade-off:** System fallback reduces download size but makes appearance and coverage device-dependent.
- **Sources:** [1](https://vervecode.dev/en/gamedev/unity-textmeshpro-chinese/) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/ui/gui_using_fonts.rst) [3](https://crobmaster.github.io/blog/cjk-font-fallback-in-godot-4/)
- **Linked challenges:** `pairs_with` `ch_cjk_font_download_size`: Shipping CJK fallbacks adds download size.; `pairs_with` `ch_tmp_dynamic_atlas_capacity`: TMP boxes can also come from a full atlas.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.85, novelty 0.62.

### Fallback glyphs sit higher or lower than the main font on the same line (`ch_cjk_fallback_baseline_mismatch`)
- **Symptom:** Mixed-script text looks uneven, with one script floating above the baseline.
- **Fix:** Compare fallback and base font metrics; fix at the font level once rather than nudging at runtime per size, and match weight with FontVariation embolden if needed.
- **Concrete settings & micro-insights:**
  - Crob Apps (Godot 4): the shipped BM JUA Korean fallback had its hhea/OS/2 vertical metrics rewritten to match MPLUS Rounded 1c and its glyph outlines shifted vertically; runtime offsets would need reapplying at every font size.
  - Offsets are specific to each font pairing.
  - Weight tiers used variation_embolden 0.5 for titles and 0.2 for body, with each tier's Korean fallback given the same embolden value; the author says these are examples, not recommended values.
  - Godot gotcha: Theme.default_font_size alone does not change sizes because per-control-type font sizes win; set font_size per type and assign the theme to the tree root.
- **Trade-off:** Editing font metrics is a one-time fix but creates a Modified Version, which can trigger OFL Reserved Font Name rules.
- **Sources:** [1](https://crobmaster.github.io/blog/cjk-font-fallback-in-godot-4/)
- **Linked challenges:** `pairs_with` `ch_cjk_font_fallback_tofu`: Fallback chains introduce metric mismatches.; `requires` `ch_ofl_reserved_font_name`: Modifying an OFL font's metrics may require renaming it (D15).
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.76.

### TextMeshPro shows the first CJK characters, then later ones become boxes (`ch_tmp_dynamic_atlas_capacity`)
- **Symptom:** Most Chinese text is fine but some characters turn into boxes after more text is shown.
- **Fix:** Lower sampling point size and padding or enlarge the atlas to fit the character set, and enable Multi Atlas Textures as insurance.
- **Concrete settings & micro-insights:**
  - VerveCode: with default settings a dynamic atlas holds only about 100 Chinese characters; once full, every new character shows as a box.
  - Taiwan's Ministry of Education lists 4,808 common characters; fitting them needs a 4096x4096 atlas, about 16 MB of memory.
  - Multi Atlas Textures creates another atlas when one fills; if it is too small TMP keeps creating textures, so size it roughly big enough first.
  - Each extra font weight packed into a dynamic font asset adds about 5.7 MB.
- **Trade-off:** Large atlases use memory; multi-atlas avoids boxes but can grow texture count.
- **Sources:** [1](https://vervecode.dev/en/gamedev/unity-textmeshpro-chinese/)
- **Linked challenges:** `pairs_with` `ch_cjk_font_fallback_tofu`: Both produce boxes but have different causes.; `pairs_with` `ch_roblox_mobile_memory_oom`: Large font atlases add to mobile memory (D13).
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.7.

### CJK fonts make the download too large (`ch_cjk_font_download_size`)
- **Symptom:** Adding CJK support pushes the app over download size limits or slows first launch.
- **Fix:** Use region-specific subsets or subset to characters actually used in translations and scripts, ship only needed weights, and consider on-demand delivery for language packs.
- **Concrete settings & micro-insights:**
  - Measured via HTTP HEAD content-length on raw.githubusercontent.com (googlefonts/noto-cjk): Variable OTC NotoSansCJK-VF.otf.ttc 32,682,580 bytes; language-specific NotoSansCJKjp-VF.otf 30,766,960 bytes; subset NotoSansJP-VF.otf 8,128,756 bytes; NotoSansKR-VF.otf 8,698,600 bytes; NotoSansSC-VF.otf 15,054,748 bytes.
  - Noto CJK README: there are no region-specific variable OTCs because they would be larger than the language-specific OTC.
  - Crob Apps subsets fonts at build time from translation files, string literals in scripts and scenes (comments excluded) and printable ASCII; the script is rerun manually when text changes, with a dry run first.
  - Godot system fonts are not included in the exported PCK, reducing size and avoiding redistribution licensing, but appearance differs by platform.
- **Trade-off:** Aggressive subsetting saves megabytes but breaks if new text adds characters that were not included.
- **Sources:** [1](https://raw.githubusercontent.com/notofonts/noto-cjk/main/Sans/README.md) [2](https://raw.githubusercontent.com/googlefonts/noto-cjk/main/Sans/Variable/OTF/Subset/NotoSansJP-VF.otf) [3](https://raw.githubusercontent.com/googlefonts/noto-cjk/main/Sans/Variable/OTC/NotoSansCJK-VF.otf.ttc) [4](https://crobmaster.github.io/blog/cjk-font-fallback-in-godot-4/) [5](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/ui/gui_using_fonts.rst)
- **Linked challenges:** `pairs_with` `ch_mobile_asset_delivery`: Language packs can be delivered on demand (D16).; `trades_off_against` `ch_cjk_font_fallback_tofu`: Smaller subsets risk missing glyphs.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.7.

### Wave 4 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Virtual joystick defaults: Godot Virtual-Joystick-Godot deadzone 10 px, clamp zone 75 px, output rescaled between them; Roblox DynamicThumbstick dead-zone radius 2 px and max-speed radius 50 px, doubled when the smaller screen axis exceeds 500; Roblox classic Thumbstick 70 px on screens with min axis <= 500, else 120 px, dead zone 0.05.
- Mode names differ: Godot addon FIXED/DYNAMIC/FOLLOWING vs EnhancedOnScreenStick Fixed/Floating/Dynamic. Apple recommends a thumbstick that appears where the thumb lands; frequent touch controls at least 44x44 pt, secondary at least 28x28 pt.
- Track touches by stable ID (Unity fingerId, Godot index, web identifier, Roblox InputObject), not array position. In Roblox, ignore GuiObject.InputBegan touch events whose UserInputState is not Begin, because drags that started elsewhere are delivered when they move over the object.
- Godot Buttons detect touch through mouse emulation and are not multi-touch; use TouchScreenButton for simultaneous presses. Defaults: emulate_mouse_from_touch true, emulate_touch_from_mouse false.
- Android back gesture exclusions are capped at 200 dp vertically; bottom home gestures cannot be excluded. Predictive back no longer supports intercepting KEYCODE_BACK.
- Godot iOS defaults hide_home_indicator = true and suppress_ui_gesture = true; suppress has no effect on the home indicator while hide_home_indicator is true.
- Roblox Active does not reliably block UI underneath; staff suggested a transparent button overlay. InputSink (None/Activate/All) is the granular successor; its April 2026 rollout was rolled back.
- Godot input order: _input, GUI _gui_input, _shortcut_input, _unhandled_key_input, _unhandled_input, object picking. mouse_filter defaults to Stop; Pass bubbles only to parents; parent Ignore does not change children.
- Unity IsPointerOverGameObject() without arguments checks mouse pointer id -1; pass fingerId/touchId on touch. Input System keeps an ended touch valid for one frame; calls inside InputAction callbacks read the previous frame.
- Text expansion from English (IBM/W3C): <=10 chars 200-300%, 11-20 180-200%, 21-30 160-180%, 31-50 140-160%, 51-70 151-170%, >70 130%. Microsoft pseudo-localization heuristic: +40%.
- CJK fonts: Noto Sans CJK variable pan-CJK OTC ~32.7 MB, JP subset ~8.1 MB, KR subset ~8.7 MB, SC subset ~15.1 MB. TMP default dynamic atlas holds ~100 Chinese characters; 4096x4096 atlas ~16 MB memory.

### Wave 7 challenge nodes (29)

Merged from the Wave 7 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### UI exists in the project but never appears because its screen container is disabled or never reaches the player (`fm_ui_container_disabled_or_not_delivered`)
- **Symptom:** I made the menu, but when I play there is nothing on the screen.
- **Failure class:** ui_scaling
- **Root cause:** A UI tree renders only if its container is enabled and has been delivered to the runtime player context; a disabled or undelivered container hides every descendant silently.
- **Fix:** Check the container before the widgets: confirm the screen container is enabled, that it is actually delivered to the player (Roblox: cloned from StarterGui into PlayerGui), and that the widget and all its ancestors are visible. Re-check after respawn, because some containers are deleted and re-cloned.
- **Signals:** ScreenGui missing from PlayerGui; Enabled = false; UI does not appear
  - Variant (godot): Check CanvasLayer.visible and each Control's visible flag up the ancestor chain; a hidden CanvasLayer hides all its children.
- **Self-check (runtime):** At each state where a screen is expected (join, spawn, respawn, menu open), list the required screen containers and assert each exists in the player's UI root, is enabled, and has its required child visible. Pass when: Every required screen container exists, is enabled and shows its required children in every expected state.
- **Concrete settings & micro-insights:**
  - Roblox LayerCollector.Enabled: when false, the UI contents will not render, process user input, or update in response to changes.
  - Roblox on-screen containers doc: place a ScreenGui in StarterGui to show it to every player; it is cloned into PlayerGui when the player joins and their character first spawns. If Players.CharacterAutoLoads is disabled, StarterGui contents are not cloned until LoadCharacterAsync is called.
  - Roblox ResetOnSpawn defaults to true, and a ScreenGui that is an indirect descendant of StarterGui (for example inside a Folder) always resets, so a runtime Enabled change can be lost on respawn.
  - Godot CanvasLayer: hide() hides any CanvasItem under the layer, equivalent to visible false, so a whole HUD layer can vanish from one parent flag.
- **Trade-off:** Keeping menus as separate containers that are toggled by Enabled is simple, but every toggle must be restored after respawn or scene reloads.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/LayerCollector.yaml) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/ui/on-screen-containers.md) [3](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/CanvasLayer.xml)
- **Linked challenges:** `same_root_cause` `ch_roblox_ui_missing_until_character_loads`: Roblox-specific case where StarterGui is not cloned until the character loads.; `pairs_with` `ch_roblox_starter_script_respawn_lifecycle`: Respawn re-clones UI and restarts client scripts.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.45.

### UI exists and is enabled but is hidden behind another UI piece or drawn in the wrong order (`fm_ui_draw_order_places_content_behind`)
- **Symptom:** The text in my dialogue box disappeared, or parts of the UI are hidden behind other parts, and it looks different in another browser.
- **Failure class:** ui_scaling
- **Root cause:** Within a UI stack the painter's order is decided by hierarchy, layer index or sort settings; when that order is implicit or changes after a visibility toggle, content ends up behind something else without any error.
- **Fix:** Make draw order explicit: keep one component type per UI entity and put text on its own child element after its background; give stacked screens explicit layer or display order; when UI renders differently across browsers, switch layer sorting from automatic to manual and order it by render order.
- **Signals:** text is not visible when re-enabling entity; UI elements not properly visible above other elements; same layer index non-deterministic
  - Variant (godot): Give each CanvasLayer a distinct layer index; equal indices make front-to-back order non-deterministic.
  - Variant (roblox): Set ScreenGui.DisplayOrder higher on the container that must appear in front.
- **Self-check (runtime):** For each required UI element, after showing it (including hide-then-show), capture a frame or query draw order and assert the element's pixels are not covered by a sibling background; assert stacked layers have distinct order values; repeat in a second browser for web builds. Pass when: Each required element is drawn in front of its background after every show, and no two stacked layers share an order value.
- **Concrete settings & micro-insights:**
  - PlayCanvas forum, text not visible when re-enabling entity: a dialogue box used a sprite component and a text element on the same entity; after enable/disable/enable the text mesh rendered behind the sprite mesh. The fix was to use elements only under the UI screen and keep the text on its own entity.
  - PlayCanvas forum, UI elements visibility issue on launch: some UI elements were not visible above others in Chrome and Edge while Firefox matched the editor; the reporter fixed it by switching the UI layers' opaque and transparent sorting from automatic to manual and sorting by render order.
  - Godot CanvasLayer: if multiple CanvasLayers share the same layer index, which one is drawn in front is non-deterministic; give stacked HUD layers distinct indices.
  - Roblox: ScreenGui.DisplayOrder controls draw order between screen containers; a higher value draws on top.
- **Trade-off:** Manual ordering is predictable but must be maintained when screens are added; automatic sorting is convenient but can differ by renderer or browser.
- **Sources:** [1](https://forum.playcanvas.com/t/text-is-not-visible-when-re-enabling-entity/24654.json) [2](https://forum.playcanvas.com/t/ui-elements-visibility-issue-on-launch/22397.json) [3](https://raw.githubusercontent.com/godotengine/godot/master/doc/classes/CanvasLayer.xml) [4](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/ScreenGui.yaml)
- **Linked challenges:** `same_root_cause` `fm_ui_container_disabled_or_not_delivered`: Both leave required UI unseen; this one is draw order rather than container state.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.65.

### A visible button does nothing because an element in front of it, often transparent, takes the pointer (`fm_ui_blocked_by_noninteractive_overlay`)
- **Symptom:** The button is right there, but clicking or tapping it does nothing. Or: the popup is open, but I can still press buttons behind it.
- **Failure class:** ui_scaling
- **Root cause:** Pointer input is delivered to the topmost element that accepts it, so any element drawn in front that accepts input takes the click, even when it is transparent or has no handler.
- **Fix:** Probe what the pointer actually hits at the button centre. Make decorative or container elements ignore input, keep the button's own hit area enabled, and make modal backdrops genuinely block input. Respect each engine's ordering rule for which element is in front.
- **Signals:** button not clickable; nothing receives the click; hidden behind the model-backdrop div; buttons still clickable under other objects
  - Variant (babylonjs): Give the button a higher zIndex than overlapping full-size controls such as a default TextBlock, or reduce the overlapping control's width and height.
  - Variant (playcanvas, Input precedence logic changed in engine 1.47.0.): Put the blocking overlay lower in the hierarchy than the buttons it must cover (later siblings draw and receive input first) and keep useInput on; disable useInput on decorative elements that should not block. Keep overlay and buttons on the same screen type.
  - Variant (phaser): Add an interactive Zone behind the modal covering the canvas so buttons below stop receiving clicks.
  - Variant (godot): Set decorative Controls such as ColorRect overlays to MOUSE_FILTER_IGNORE; use the debugger Misc tab to see the last clicked node.
  - Variant (web): Inspect stacking with browser devtools; remove a leftover backdrop or set its z-index below the button.
- **Self-check (runtime):** For every required button, in its visible state, hit-test the button centre (engine pick, raycast or elementFromPoint for HTML UI) and assert the hit is the button or one of its children; with each modal open, hit-test a button behind it and assert the modal or its blocker receives the hit. Pass when: Every required button is the hit target at its centre, and buttons behind an open modal are not hit.
- **Concrete settings & micro-insights:**
  - PlayCanvas forum, HTML button not clickable: the container div with the button was hidden behind a modal-backdrop div with z-index 1040; the fix was removing the backdrop or lowering its z-index below the button.
  - Babylon GUI forum, TextBlock disables button events: a TextBlock defaults to 100% width and height, so it covered the button, and with equal zIndex 0 and later display order it intercepted the pointer. Fixes: raise the button zIndex above 0 or shrink the text.
  - PlayCanvas forum, input processing from engine 1.47.0: for 2D elements on the same layer, the lower element in the hierarchy is rendered later and takes input priority; an image's colour or transparency does not affect its input, so a transparent element still needs useInput disabled to let input through. Mixing a 2D screen with a 3D screen (Screen Space off) broke the expected blocking.
  - Phaser forum, buttons still clickable under other objects: interactive objects are blocked only by other interactive objects, so a modal must sit over an interactive Zone covering the canvas.
  - Godot forum, buttons won't recognize the mouse: a ColorRect on a CanvasLayer had mouse filter Stop and swallowed input; setting it to Ignore fixed it. The debugger's Misc tab shows the last clicked node.
  - Unity: an EventSystem without an input module still raycasts but never delivers clicks and prints no warning; an invisible full-screen Image with Raycast Target blocks clicks.
- **Trade-off:** Letting decorative layers ignore input fixes blocking but a modal that should block must keep an input-blocking surface.
- **Sources:** [1](https://forum.playcanvas.com/t/solved-html-button-not-clickable/13791.json) [2](https://forum.babylonjs.com/t/gui-textblock-disable-button-events/7977.json) [3](https://forum.playcanvas.com/t/input-processing-from-engine-version-1-47-0/22501.json) [4](https://phaser.discourse.group/t/phaser-buttons-still-clickable-under-other-objects/8606.json) [5](https://forum.godotengine.org/t/buttons-wont-recognize-the-mouse/123099.json) [6](https://vervecode.dev/en/gamedev/unity-button-not-working/)
- **Linked challenges:** `same_root_cause` `ch_unity_ui_raycast_blockers`: Unity instance of invisible blockers.; `same_root_cause` `ch_godot_mouse_filter_pass_vs_ignore`: Godot mouse filter decides blocking.; `same_root_cause` `ch_tutorial_overlay_blocks_target_input`: Tutorial overlays swallow the target click.; `same_root_cause` `ch_roblox_gui_active_sink`: Named failure mode for overlays swallowing taps.; `pairs_with` `ch_unity_multiple_eventsystems`: Check that exactly one EventSystem is present and that it has an input module.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.86, novelty 0.4.

### A UI button is visible but receives clicks only sometimes because it is not under the UI root that routes input (`fm_ui_element_outside_input_root`)
- **Symptom:** The Play button works sometimes, but other times I click it five or six times and nothing happens.
- **Failure class:** ui_scaling
- **Root cause:** UI input is routed by a screen root; an element outside that root is drawn but is not reliably part of the input pass.
- **Fix:** Make every interactive UI element a descendant of a Screen component (2D or 3D), and keep interactive elements on the UI layer.
- **Signals:** sometimes clickable; does not trigger for even 5 to 6 clicks
- **Self-check (static):** Walk every element with a Button component or element input handler and assert it has a Screen component ancestor. Pass when: Every interactive element is under a Screen component.
- **Concrete settings & micro-insights:**
  - PlayCanvas forum, button click issue: staff noted that button and element click events need the elements to be children of a 2D or 3D Screen component; the reporter confirmed the cause was the button setup (its z position) and it then worked.
  - Same thread: elements render in the UI layer by default.
- **Trade-off:** Requiring a Screen root adds one container but makes input routing deterministic.
- **Sources:** [1](https://forum.playcanvas.com/t/button-click-issue/31572.json)
- **Linked challenges:** `pairs_with` `fm_ui_blocked_by_noninteractive_overlay`: Trace the input root as well as overlay blockers.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.6.

### Clicks or taps land away from the visible button because pointer coordinates are measured in a different space than the UI (`fm_pointer_hit_area_offset_by_coordinate_space`)
- **Symptom:** I tap right on the button, but it only reacts when I tap somewhere else, or only on desktop.
- **Failure class:** input_platform
- **Root cause:** Hit testing compares pointer coordinates with UI bounds, so if the two are expressed in different coordinate spaces (screen, page, CSS pixels, canvas pixels) the hit area shifts away from what is drawn.
- **Fix:** Convert every pointer position into the canvas's own rectangle: subtract the canvas bounding rect and divide by its displayed size. Avoid CSS transforms (scale, rotate) on the canvas or its parents, and resize with width and height instead. Recompute after resize, scroll, orientation change and device-pixel-ratio changes.
- **Signals:** interaction area is uncorrect; click detection zone is way off; touch events are reported relative to the screen; mouseenter event fires in the wrong position
  - Variant (babylonjs): Do not scale the page or canvas with CSS transforms; size with width and height, or customise pointer calculations.
  - Variant (bevy, Reported on 0.10.1; a commenter said PR 10702 fixed it. Issue 9116 on 0.11.0 remained open in the mirror.): On web builds, subtract the canvas bounding-rect offset from touch coordinates (or use a fixed engine version); test on a real phone, not only desktop emulation.
  - Variant (playcanvas): Account for CSS margins or letterboxing of the application element when mapping pointer positions to UI elements.
  - Variant (web): Convert with the canvas bounding rectangle: subtract its left and top, then multiply by canvas width divided by displayed width and canvas height divided by displayed height. Read the rectangle at event time and handle letterboxing separately.
- **Self-check (runtime):** In a browser test, place the canvas with a page offset, a CSS margin and a non-1 device pixel ratio; inject a click or tap at the centre of each required button and assert it activates. Repeat after resize and orientation change. Pass when: Each required button activates from a pointer at its drawn centre under offsets, margins and high pixel ratios.
- **Concrete settings & micro-insights:**
  - Three.js forum, raycaster pointer shifted: computing mouse coordinates from clientX/window size was vertically shifted; the accepted fix used the canvas getBoundingClientRect and normalised by the rect's width and height.
  - Babylon forum, body scale: with a CSS scale on the body the GUI drew correctly but the interaction area stayed as before scaling; staff said CSS transformations are not supported for scene picking or GUI input and suggested changing width, height, top and left instead.
  - PlayCanvas forum, mouseenter fires in the wrong position: fixing the aspect ratio and centring the application added margins, so hover boundaries no longer matched; the reporter patched the engine hit test by subtracting the application element's CSS margins.
  - Bevy issue 9071 (0.10.1, wasm): touch events were reported relative to the phone screen rather than the canvas; workaround subtracted the canvas bounding rect offset. A commenter later said it should have been fixed by PR 10702.
  - Bevy issue 9116 (0.11.0, wasm): UI buttons ignored presses on phones or in browser device emulation because the click zone was offset from the visible button; the issue stayed open in the mirror, so treat it as a lead for current versions.
  - An error that grows with distance from an edge indicates a wrong scale; a constant error indicates an offset.
  - Device pixel ratio can add another scale on high-DPI screens.
- **Trade-off:** Normalising by the canvas rect costs a layout read per event or resize, but removes device- and layout-specific offsets.
- **Sources:** [1](https://discourse.threejs.org/t/raycaster-mouse-pointer-shifted-from-intersection-point/77545.json) [2](https://forum.babylonjs.com/t/when-body-of-html-use-scale-gui-shows-correct-but-button-click-uncorrect-with-wrong-interaction-area/32249.json) [3](https://forum.playcanvas.com/t/ui-mouseenter-event-fires-in-the-wrong-position/37005.json) [4](http://gitmemories.com/bevyengine/bevy/issues/9071) [5](http://gitmemories.com/bevyengine/bevy/issues/9116) [6](https://bugnet.io/blog/shots-miss-after-resizing-the-window-investigation)
- **Linked challenges:** `same_root_cause` `fm_ui_blocked_by_noninteractive_overlay`: Both make a visible button fail hit testing; this one is a coordinate-space mismatch.; `pairs_with` `ch_pixel_art_non_integer_window_scale`: Displayed size differs from internal size.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.7.

### A 3D or world-space UI button can be clicked even when a wall or object hides it (`fm_world_space_ui_clickable_when_occluded`)
- **Symptom:** I can press a button through a wall.
- **Failure class:** ui_scaling
- **Root cause:** Screen-space UI hit tests do not consult scene depth, so world-space UI behind geometry still receives pointer events unless occlusion is checked explicitly.
- **Fix:** Before accepting a world-space UI click, raycast from the camera through the pointer and accept the click only if the UI (or its collider) is the first hit; or wrap the UI in a collider and compare the physics pick.
- **Signals:** UI buttons can still be clicked even when they are obscured
- **Self-check (runtime):** Place an occluder between the camera and each world-space button, inject a click at the button's screen position, and assert the button does not fire; remove the occluder and assert it fires. Pass when: Occluded world-space buttons ignore clicks and visible ones accept them.
- **Concrete settings & micro-insights:**
  - PlayCanvas forum, UI button clicks hidden behind mesh: buttons fired even when obscured by a box; the reporter wrapped the button in a rigid body and collision and raycast on click to confirm which body was hit, ignoring obstructed clicks.
  - Same thread: another reply toggled the button element's useInput from a line-of-sight check.
- **Trade-off:** An extra raycast per click is cheap, but collider-based checks need colliders on occluders.
- **Sources:** [1](https://forum.playcanvas.com/t/handling-ui-button-clicks-hidden-behind-mesh-in-playcanvas/38292.json)
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.7.

### A control works with mouse or keyboard but does nothing on touch or gamepad because that device has no binding or handler (`fm_action_missing_binding_for_device`)
- **Symptom:** It works on my computer, but on my phone tapping the button does nothing.
- **Failure class:** input_platform
- **Root cause:** An action fires only for devices that have a binding or handler; a device without one produces no event and no error.
- **Fix:** Drive gameplay from actions, and give every action a binding for each supported device: keyboard/mouse, gamepad and touch (an on-screen button for touch). Where raw events are used, listen to the click-style event that covers mouse and touch, or add the touch event explicitly.
- **Signals:** On mobiles, I touch buttons and nothing happens
  - Variant (roblox): Add InputBindings for keyboard/mouse, gamepad and touch to each InputAction; link the touch binding's UIButton to an on-screen button.
- **Self-check (static):** For every gameplay action, list its bindings and handlers by device class (keyboard/mouse, gamepad, touch) and flag any supported device class with none; then run an injected-input smoke test per device class. Pass when: Every gameplay action has a binding or handler for each supported device class and responds in the per-device smoke test.
- **Concrete settings & micro-insights:**
  - PlayCanvas forum, button component on mobiles: touching buttons did nothing on mobile because only mousedown was handled; adding touchstart fixed it, and staff recommended the button click event, which works for both touch and mouse, plus the button padding property to enlarge the hit area.
  - Roblox Input Action System doc: each InputAction should have an InputBinding for gamepad, keyboard/mouse and touch; a touch binding can link UIButton to an on-screen GuiButton.
  - Roblox: InputAction.PreferredBinding returns the child binding best matching the player's current input device and updates as devices change.
- **Trade-off:** Per-device bindings add setup, but one action path keeps behaviour identical across devices.
- **Sources:** [1](https://forum.playcanvas.com/t/solved-button-component-on-mobiles/30248.json) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/input/input-action-system.md)
- **Linked challenges:** `pairs_with` `ch_roblox_tutorial_actions_mobile_gamepad`: Roblox tutorial actions missing on phone or controller.; `same_root_cause` `ch_godot_touch_mouse_emulation`: Touch and mouse event families differ.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.5.

### On phones the browser scrolls, zooms or cancels touches so game controls stop responding (`fm_browser_gesture_cancels_touch_input`)
- **Symptom:** On my phone, when I drag to move, the page scrolls or zooms instead, or the controls stop working.
- **Failure class:** input_platform
- **Root cause:** Browsers claim touch gestures for scrolling and zooming unless told otherwise, and cancel the app's pointer stream when they do; cancelling default touch behaviour in handlers can also break later touch delivery.
- **Fix:** Opt the game surface out of browser gestures with CSS touch-action: none on the canvas or stage (plus overscroll-behavior: none to stop pull-to-refresh), scoped to the stage rather than the whole page. Avoid calling preventDefault on touch events unless needed, and handle pointercancel by releasing the control.
- **Signals:** pointercancel; stops processing touches but handles mouse input just fine
- **Self-check (runtime):** In mobile browser emulation and on a device, dispatch a drag across the canvas and assert the page scroll position and visual viewport scale do not change and the game receives move events; hide and re-show the canvas and assert touch still works. Pass when: Drags on the canvas reach the game, the page neither scrolls nor zooms, and touch survives hide/show cycles.
- **Concrete settings & micro-insights:**
  - MDN touch-action: by default panning and pinch gestures are handled exclusively by the browser, and an application using Pointer events receives pointercancel when the browser starts handling a touch gesture; touch events can disable browser handling with preventDefault but should also set touch-action so the browser knows the intent before listeners run.
  - JREAM responsive controls guide: touch-action: none on the stage suppresses panning, double-tap zoom and pinch zoom; overscroll-behavior: none blocks pull-to-refresh; scope it to the stage, not body, so an embedding page still scrolls.
  - PlayCanvas forum, mobile input stops working after hiding the canvas: touch input stopped after the game was hidden and shown again in a modal while mouse kept working; the cause was e.event.preventDefault() in the swipe touch handlers, and removing it restored touch.
- **Trade-off:** Disabling gestures on the stage removes browser scrolling there, so any intentional page scroll must live outside the stage.
- **Sources:** [1](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/touch-action) [2](https://jream.com/learn/game-development/packaging-and-publishing-games/responsive-controls-and-touch) [3](https://forum.playcanvas.com/t/mobile-input-stops-working-after-hiding-the-canvas/19033.json)
- **Linked challenges:** `pairs_with` `fm_held_input_stuck_after_focus_loss`: Cancelled or lost pointer input leaves controls in the wrong state.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### Keyboard controls work in the editor but not when the game is embedded in a page (`fm_embedded_game_keyboard_focus_missing`)
- **Symptom:** The game works when I launch it from the editor, but on the website the keyboard does nothing. The mouse is fine.
- **Failure class:** input_platform
- **Root cause:** Keyboard events are delivered to the focused browsing context, so an embedded game that never receives focus silently ignores keys.
- **Fix:** Make sure the game frame gets keyboard focus: focus the window or canvas on start, or show a click-to-start prompt that focuses it. Test the published embedded page, not only the editor launch.
- **Signals:** published app wont accept keyboard input
- **Self-check (runtime):** Load the published build inside an iframe, send a key without clicking, then after the start prompt, and assert the game reacts at least after the prompt. Pass when: Keyboard input reaches the embedded game after startup or the start prompt.
- **Concrete settings & micro-insights:**
  - PlayCanvas forum, published app wont accept keyboard input: keyboard worked from the editor but not when published; clicking the iframe and pressing Tab gave focus, and setTimeout(function(){window.focus();}) also solved it, though the reporter noted a side effect on model scaling in that project.
- **Trade-off:** Auto-focus can disturb other page elements; a click-to-start prompt is safer but adds one tap.
- **Sources:** [1](https://forum.playcanvas.com/t/published-app-wont-accept-keyboard-input/1383.json)
- **Linked challenges:** `pairs_with` `fm_held_input_stuck_after_focus_loss`: Focus determines whether an embedded game receives keyboard input.
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.6.

### A key or button stays held after the window loses focus, so the character keeps moving or jumping (`fm_held_input_stuck_after_focus_loss`)
- **Symptom:** I switched away and came back, and my character keeps running or jumping by itself.
- **Failure class:** input_platform
- **Root cause:** Held-state input depends on receiving the release event; when focus leaves, the release happens elsewhere and is lost, so the state machine stays in the pressed state.
- **Fix:** On focus loss (window blur, app pause, visibility hidden), clear all held-input state: release every key, button and touch the game thinks is down, and stop movement. Where the engine already resets keys on blur, still clear game-side held state such as virtual sticks.
- **Signals:** No key up when focus lost; keeps cursor key as pressed; character keeps moving
  - Variant (phaser): Use a Phaser version that resets active keys when the browser window loses focus, and clear custom held state on the blur event.
- **Self-check (runtime):** Hold a movement key, dispatch a window blur (or pause the app), release the key while unfocused, restore focus, and assert the character velocity is zero and no action remains pressed. Pass when: After focus loss and return, no key, button or touch is reported held and the character is idle.
- **Concrete settings & micro-insights:**
  - PlayCanvas forum, no key up when focus lost: isPressed on WASD, arrows and space stayed true after focus was lost and regained, until another keyup; staff advised detecting window blur and resetting input state.
  - Phaser issue 4134 (3.15.1): losing focus while a cursor key was held left it reported as pressed after focus returned, until pressed again; maintainers replied that a fix was implemented on master for the next release.
  - Godot issues on modifier keys stuck after Alt+Tab and input breaking when focus is lost with a mouse button down were seen only as search results; treat them as leads.
- **Trade-off:** Clearing held input on blur can interrupt a held action when the player alt-tabs, which is preferable to runaway movement.
- **Sources:** [1](https://forum.playcanvas.com/t/no-key-up-when-focus-lost-character-keeps-moving/14125.json) [2](https://gitmemories.com/phaserjs/phaser/issues/4134)
- **Linked challenges:** `same_root_cause` `ch_multitouch_track_by_id`: Touch ownership must be cleared on release or cancel.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.82, novelty 0.6.

### Typing in a text box also moves the character or camera (`fm_typing_in_text_field_triggers_gameplay`)
- **Symptom:** When I type in the chat or a text box, my character or the camera moves too.
- **Failure class:** input_platform
- **Root cause:** Keyboard events are shared by text entry and gameplay; without a focus gate, the same key press drives both.
- **Fix:** Track whether a text field has focus and ignore gameplay key handling while it does; or disable the gameplay input context while typing. For captured browser keys, turn capture off while an HTML input has focus.
- **Signals:** block keyboard controls while using text inputs; A captured key can't be typed into an HTML input
- **Self-check (runtime):** Focus each text field, send gameplay keys, and assert the character and camera do not move and the text is entered; blur the field and assert gameplay keys work again. Pass when: Gameplay ignores keys while a text field is focused and responds again after blur.
- **Concrete settings & micro-insights:**
  - PlayCanvas forum, block keyboard controls while using text inputs: pressing arrow keys in a text input also moved the camera; one suggested fix checks the active DOM element and disables camera movement when it is an input, and the reporter disabled movement on input focus and restored it on blur.
  - Phaser input guide: a captured key can't be typed into an HTML input; while one has focus, disable global capture and disable the keyboard, and restore both when it loses focus.
- **Trade-off:** Suspending gameplay keys while typing is expected, but forgetting to restore them leaves controls dead after the field closes.
- **Sources:** [1](https://forum.playcanvas.com/t/solved-playcanvas-model-viewer-block-keyboard-controls-while-using-text-inputs/41042.json) [2](https://phaser.io/oss/docs/phaser/concepts/input)
- **Linked challenges:** `same_root_cause` `ch_roblox_inputbegan_vs_processed`: Gameplay must ignore input already consumed by UI.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.55.

### HUD or buttons are cut off or misplaced on phones and unusual aspect ratios because they are positioned for one design size (`fm_ui_anchored_to_design_resolution_clips`)
- **Symptom:** On my phone the buttons are cut off at the edge, or the menu is stretched.
- **Failure class:** ui_scaling
- **Root cause:** A layout authored in fixed coordinates assumes one viewport size; when the viewport's size or aspect differs, unanchored elements keep their design-space position and fall outside or drift from the visible area.
- **Fix:** Anchor edge HUD to the matching screen edge or corner, use proportional sizes, and choose a scale mode that keeps the aspect ratio while expanding the visible area (or match the axis that must stay visible). Then test a matrix of aspect ratios.
- **Signals:** UI cut off; not auto-scaling; Constant Pixel Size
  - Variant (godot): Use stretch mode canvas_items with aspect expand and anchor edge Controls to their corners; stretch disabled keeps one unit per pixel.
  - Variant (unity): Use Scale With Screen Size with a reference resolution and a Screen Match Mode suited to the target aspects; anchor elements to edges.
  - Variant (playcanvas): Use element anchors so backgrounds and edge UI stretch to the screen edges across resolutions.
  - Variant (roblox): Prefer Scale over Offset for sizes and positions that must adapt, and add UISizeConstraint or UIAspectRatioConstraint where needed.
  - Variant (roblox): Anchor to edges with offsets that keep elements inside, use scale with aspect or size constraints, and size buttons to their text.
- **Self-check (measure):** Render each screen at 4:3, 16:9, 19.5:9, 21:9 and a tablet ratio, in both orientations where supported; for every interactive element assert its rectangle lies inside the visible viewport (and safe area) and is not clipped by a parent. Pass when: All interactive elements are fully inside the visible area at every tested resolution and orientation.
- **Concrete settings & micro-insights:**
  - Godot multiple resolutions doc: with stretch mode disabled one unit equals one pixel and stretch aspect has no effect; recommended for non-pixel-art games is canvas_items with expand, plus Control anchors snapped to the correct corners; expand suits tall phone ratios such as 18:9 or 19:9.
  - Godot size and anchors doc: anchors set where offsets are relative to, from 0.0 to 1.0 of the parent; by default offsets are relative to the top-left corner.
  - Unity Canvas Scaler: Constant Pixel Size keeps pixel sizes regardless of screen size; Scale With Screen Size uses a reference resolution, and Screen Match Mode offers Match Width or Height, Expand (canvas never smaller than reference) or Shrink (canvas never larger than reference, cropping).
  - Unity UI Toolkit Panel Settings offers the same Scale with Screen Size and Screen Match Mode options; Match 0 matches width and 1 matches height.
  - PlayCanvas forum, UI background not auto scaling: a background looked right only at 720x1280; staff pointed to element anchors so it stretches to the screen edges.
  - Roblox position and size doc: Scale is a percentage of the container and Offset is pixels, so Offset-sized UI keeps pixel size across devices.
  - Check several viewport sizes; a layout that fits desktop can clip on a phone.
- **Trade-off:** Expand shows more area on wide screens, so edge anchors are needed; Shrink avoids cropping content but can letterbox.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/rendering/multiple_resolutions.rst) [2](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/ui/size_and_anchors.rst) [3](https://docs.unity3d.com/2022.3/Documentation/Manual/script-CanvasScaler.html) [4](https://docs.unity.com/en-us/engine/6000.0/manual/uitoolkits/uielements/uie-support-for-runtime-ui/uie-render-runtime-ui/uie-runtime-panel-settings) [5](https://forum.playcanvas.com/t/solved-ui-bg-is-not-auto-scaling/23385.json) [6](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/ui/position-and-size.md) [7](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/UITextSizeConstraint.yaml)
- **Linked challenges:** `pairs_with` `ch_mobile_cutout_safe_area`: Safe-area insets are an additional clipping source.; `pairs_with` `ch_localization_text_expansion`: Translated text adds overflow.; `pairs_with` `ch_text_autosize_shrink_floor`: Text sizing.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.45.

### UI that should be clipped spills outside its frame when the frame or an ancestor is rotated (`fm_clipping_silently_disabled_by_rotation`)
- **Symptom:** The list items show outside the box after I rotated the panel.
- **Failure class:** ui_scaling
- **Root cause:** Clipping is implemented for axis-aligned rectangles; a rotated clip region falls outside that path and is skipped, so overflow becomes visible.
- **Fix:** Avoid rotating clipping containers; if rotation is needed, enable StarterGui.ClipsDescendantsSupportsRotation and verify, and do not rely on clipping by rotated parents or UICorner rounded corners.
- **Signals:** ClipsDescendants; non-zero Rotation; clipping ignored
- **Self-check (static):** Find every GuiObject with ClipsDescendants true and check its Rotation and ancestors' Rotation; flag non-zero rotation unless ClipsDescendantsSupportsRotation is enabled, and flag clipping parents that are rotated or have UICorner. Pass when: No clipping container depends on unsupported rotated or rounded clipping.
- **Concrete settings & micro-insights:**
  - Roblox GuiObject.ClipsDescendants: when StarterGui.ClipsDescendantsSupportsRotation is not enabled and the object or any ancestor has non-zero Rotation, the property is ignored and descendants render regardless.
  - Same reference: with that support enabled, clipping works for rotated shapes, but clipping by rotated shapes or by UICorner rounded corners is not supported.
- **Trade-off:** Enabling rotated clipping support changes behaviour project-wide, so re-check existing clipped UI.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/GuiObject.yaml)
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.7.

### On iPhone the whole game view jumps up when a text field is focused, and HTML inputs no longer line up with the game UI (`fm_mobile_keyboard_shifts_game_layout`)
- **Symptom:** When I tap the name box on my iPhone, the game slides up and the text box moves away from where it should be.
- **Failure class:** ui_scaling
- **Root cause:** Mobile browsers scroll the visual viewport to keep a focused field visible above the keyboard; content positioned relative to the page moves with it, and overlays positioned differently drift apart.
- **Fix:** Prefer placing text inputs near the top of the canvas so iOS does not need to scroll, or avoid HTML inputs on mobile in favour of in-game text entry. Treat window.scrollTo(0,0) on focus as a last resort because it flickers against the keyboard animation.
- **Signals:** HTML Input shifts game canvas up on iOS
- **Self-check (runtime):** On an iOS device or simulator, focus each text field and compare canvas and overlay positions before and during focus; flag any shift. Pass when: Focusing a text field does not move the canvas or misalign overlays.
- **Concrete settings & micro-insights:**
  - PlayCanvas forum, HTML input shifts game canvas up on iOS: preventDefault did not stop the shift; staff found window.scrollTo(0,0) worked but caused flickering during the keyboard opening transition, and recommended moving input fields closer to the top so iOS does not scroll.
  - Same thread: the HTML input and the PlayCanvas UI scrolled by different amounts, so they stopped lining up.
- **Trade-off:** Top-placed inputs constrain layout; custom in-game keyboards avoid the shift but cost more work.
- **Sources:** [1](https://forum.playcanvas.com/t/html-input-shifts-game-canvas-up-on-ios/26113.json)
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.65.

### After a menu, popup or dropdown closes, keyboard and controller navigation stops working or jumps somewhere unexpected (`fm_menu_focus_not_restored_after_close`)
- **Symptom:** I closed the menu and now my controller or arrow keys don't do anything, or the highlight is on the wrong thing.
- **Failure class:** ui_scaling
- **Root cause:** Keyboard and controller navigation acts on whichever control currently owns focus; closing or hiding the focused control leaves focus empty or on a hidden or off-screen control, and engines do not always restore it.
- **Fix:** Treat focus as state that must be restored explicitly. When a menu, popup or dropdown opens, remember the control that had focus; when it closes, give focus back to that control if it is still visible and on screen, otherwise to a default control in the screen underneath. While a popup is open, keep focus inside it, and confine navigation to the open menu. Give focus in code when a menu first appears, because keyboard and controller navigation does nothing until some control is focused.
- **Signals:** SelectedObject reset to nil; focus goes elsewhere; item_selected was not correctly signaled; pressing buttons or keys won't do anything
- **Versions:** Godot OptionButton controller focus issue reported on 4.4-stable and still reproduced on 4.6.3; TabBar focus report on 4.2.1; macOS popup window focus report on 4.3.
  - Variant (godot): Call grab_focus deferred when a menu opens; on popup close restore focus on every close path, including ESC which does not emit item_selected; for TabContainer focus tab_container.get_tab_bar().
  - Variant (roblox): After closing a menu, set GuiService.SelectedObject to a visible on-screen GuiButton; if AutoSelectGuiEnabled is off, set it manually to start navigation; use a selection group to keep navigation inside the open menu.
- **Self-check (runtime):** For every menu, popup and dropdown, open it with keyboard or controller navigation, close it by each available path (confirm, cancel, ESC, click outside), then send a navigation input and a confirm input; assert some visible, on-screen control owns focus and that navigation moves it. Pass when: After every close path, a visible on-screen control owns focus and navigation and confirm inputs act on it.
- **Concrete settings & micro-insights:**
  - Godot GUI navigation doc: for keyboard and controller navigation to work, a node must be focused by code when the scene starts, otherwise pressing buttons or keys won't do anything; a node can lose focus if it becomes hidden.
  - Godot forum, OptionButton focus broken with controller usage (reported on 4.4-stable, still seen on 4.6.3): focusing dropdown options moved focus elsewhere. A 4.6.3 workaround disables focus for the whole options menu while the popup is open by setting focus_behavior_recursive, then re-enables it on item_selected and calls grab_focus on the OptionButton. Closing the popup with ESC does not emit item_selected, so that path also needs restoring.
  - Godot forum, failing to grab focus on child TabBars (4.2.1): calling grab_focus on a TabBar directly never worked; calling tab_container.get_tab_bar().grab_focus() did.
  - Roblox GuiService.SelectedObject: sets the GuiObject focused by the GUI navigator, and may reset to nil if the object is off screen. If AutoSelectGuiEnabled is disabled, navigation still works when GuiNavigationEnabled is enabled, but SelectedObject must be set manually to start it. AddSelectionParent creates a selection group so navigation only considers selectable objects inside the open menu.
  - Godot forum, macOS window loses focus (4.3): after closing an always-on-top popup window, focus returned to the main window on Windows but not on macOS, so no keys worked until the main window was clicked; the reported workaround was making the subwindow unfocusable.
- **Trade-off:** Confining focus to the open popup prevents stray highlights, but every close path (select, cancel, ESC, click outside) must restore focus, not only the confirm path.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/ui/gui_navigation.rst) [2](https://forum.godotengine.org/t/optionbutton-focus-is-broken-with-controller-usage/112055.json) [3](https://forum.godotengine.org/t/failing-to-grab-focus-on-child-tabbars-and-popups/45796.json) [4](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/GuiService.yaml) [5](https://forum.godotengine.org/t/macos-window-loses-focus/79507.json)
- **Linked challenges:** `pairs_with` `ch_gamepad_menu_focus`: Initial menu focus and navigation confinement.; `same_root_cause` `fm_held_input_stuck_after_focus_loss`: Focus changes also drop release events.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.84, novelty 0.6.

### After switching away from the app and back, old taps replay all at once (`fm_queued_input_replayed_after_app_resume`)
- **Symptom:** I switched to another app and came back, and then the game suddenly jumped through several screens by itself.
- **Failure class:** input_platform
- **Root cause:** Input that arrives while an app is not processing is buffered by the platform or engine and delivered later as a burst, so handlers see several presses that the player made while the game was unresponsive.
- **Fix:** Do not assume resume delivers only fresh input. Make one-shot actions idempotent or guard them with a short cooldown or state check, and ignore input for a brief moment after resume. Flushing buffered events delivers them rather than discarding them, and disabling input accumulation only changes when they arrive.
- **Signals:** all queued events are being sent at once; called multiple times
- **Versions:** Reported on Godot 3.5.3, 3.6.1 and 4.4.1 on some iOS versions such as 15.8; no engine fix confirmed in the thread.
- **Self-check (runtime):** Simulate suspend and resume, inject several taps during the suspended interval, resume, and assert one-shot actions such as screen transitions fire at most once. Pass when: Queued taps delivered after resume do not repeat one-shot actions.
- **Concrete settings & micro-insights:**
  - Godot forum, clear input queue after app switching (reported on 3.5.3, 3.6.1 and 4.4.1 with some iOS versions such as 15.8): after returning to the app it could gain focus and immediately lose it while staying visible; touches were queued and later delivered at once, firing a one-time screen transition multiple times, through both _input and _gui_input.
  - Same thread: Input.flush_buffered_events() sends the buffered events instead of discarding them, and Input.use_accumulated_input false only changes timing; the reporter's partial workaround checked for the event flood in the scene navigator and popup close handling.
- **Trade-off:** Cooldowns and state guards protect one-shot actions but can also swallow a deliberate quick double action if set too long.
- **Sources:** [1](https://forum.godotengine.org/t/how-to-clear-input-queue-buffer-after-app-switching-workaround-for-ios-related-bug/121353.json)
- **Linked challenges:** `pairs_with` `ch_mobile_suspend_save_lifecycle`: Suspend and resume lifecycle.
- **Evidence prior:** single practitioner report, validity 0.62, novelty 0.7.

### Outlines around Roblox UI look too thick or too thin when the UI is resized, and outlined text flickers when the outline is animated (`fm_roblox_stroke_thickness_fixed_pixels`)
- **Symptom:** The outline around my buttons looks way too thick on my phone, and the outlined text flickers when it animates.
- **Failure class:** ui_scaling
- **Root cause:** A decoration specified in absolute pixels does not follow the size of the element it decorates, so proportional layouts drift; animating a text outline forces repeated glyph rasterization.
- **Fix:** Decide whether outlines should scale: Thickness is measured in pixels by default, or relative to the parent when StrokeSizingMode says so. Use a UIScale on the parent when the whole element, including its UIStroke and UICorner, should scale proportionally. Do not tween UIStroke.Thickness on text; animate another property or the UIScale instead.
- **Signals:** text flickering; UIStroke.Thickness
- **Self-check (static):** List UIStroke instances and their StrokeSizingMode; flag pixel-thickness strokes on elements that resize across screens unless a UIScale ancestor scales them; flag tweens of UIStroke.Thickness on TextLabel, TextButton or TextBox. Pass when: Every stroke either scales with its parent or is intentionally fixed, and no text stroke thickness is tweened.
- **Concrete settings & micro-insights:**
  - Roblox UIStroke.Thickness: measured in pixels by default, or scaled relative to the parent, depending on StrokeSizingMode.
  - Roblox UIStroke.Thickness: be mindful of tweening this property when applied to text objects, because it renders and stores many glyph sizes each frame, potentially causing performance issues or text flickering.
  - Roblox size modifiers doc: UIScale multiplies the parent GuiObject's AbsoluteSize and proportionally scales the object and all of its children, including appearance modifiers such as UIStroke or UICorner.
- **Trade-off:** Relative stroke thickness keeps proportions but can become sub-pixel and faint on very small UI.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/UIStroke.yaml) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/ui/size-modifiers.md) [3](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/UIScale.yaml)
- **Linked challenges:** `pairs_with` `fm_ui_anchored_to_design_resolution_clips`: Fixed-pixel strokes drift when the layout scales.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.6.

### A Roblox panel that should shrink to fit its contents stays large, or a scrolling list does not grow (`fm_roblox_automaticsize_treated_as_exact_size`)
- **Symptom:** The box around my text is much bigger than the text, or my list doesn't grow when I add items.
- **Failure class:** ui_scaling
- **Root cause:** Automatic sizing computes a content size and clamps it to a minimum; if the authored size is read as an exact size, the minimum silently wins.
- **Fix:** When AutomaticSize is enabled, set Size to the desired minimum (zero on an axis means no minimum) and let content drive the rest. For ScrollingFrame, set AutomaticCanvasSize rather than AutomaticSize. Remember automatic sizing resizes from the AnchorPoint.
- **Signals:** AutomaticSize; minimum size; AutomaticCanvasSize
- **Self-check (runtime):** For each GuiObject with AutomaticSize not None, compare AbsoluteSize with the content bounds; flag objects whose Size minimum is larger than their content when shrink-to-fit is intended, and ScrollingFrames that set AutomaticSize instead of AutomaticCanvasSize. Pass when: Auto-sized objects match their content or an intentional minimum, and scrolling frames grow their canvas.
- **Concrete settings & micro-insights:**
  - Roblox size modifiers doc: when AutomaticSize is enabled, the Size property controls the minimum size, so the GuiObject cannot resize smaller than its core size along any axis; a Size of 0 on both axes means no minimum.
  - Same doc: ScrollingFrame uses AutomaticCanvasSize instead of AutomaticSize; it behaves the same but resizes CanvasSize, not Size.
  - Same doc: AutomaticSize takes AnchorPoint into consideration when resizing.
- **Trade-off:** A minimum size keeps small content readable but surprises authors who expect Size to be the exact size.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/ui/size-modifiers.md)
- **Linked challenges:** `pairs_with` `fm_ui_anchored_to_design_resolution_clips`: Content-driven sizing complements anchored layouts.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.55.

### Phone players cannot walk because custom HUD buttons cover the built-in thumbstick and jump button (`fm_roblox_custom_hud_covers_touch_controls`)
- **Symptom:** On a phone the character will not walk, even though the same build works on a computer.
- **Failure class:** input_platform
- **Root cause:** Custom controls drawn over the built-in touch thumbstick or jump button receive the touches first, so movement input never reaches the default controls.
- **Fix:** Keep custom controls out of the default touch-control zones, or replace the default thumbstick with one custom move pad and leave the native jump button clear.
- **Self-check (runtime):** On phone landscape and portrait sizes, compare rectangles of the default touch thumbstick and jump areas with every custom interactive GuiObject, then simulate a drag in the thumbstick zone. Pass when: No custom interactive control overlaps the default touch controls, and the simulated drag moves the character.
- **Concrete settings & micro-insights:**
  - Default touch controls occupy the lower corners on touch devices.
  - Overlap bugs only show on touch devices, so desktop tests pass.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/UserInputService.yaml) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/ui/on-screen-containers.md)
- **Linked challenges:** `pairs_with` `ch_virtual_joystick_floating_vs_fixed`: Custom move pad design.; `pairs_with` `ch_mobile_cutout_safe_area`: Safe-area placement.; `pairs_with` `fm_ui_blocked_by_noninteractive_overlay`: Probe the default touch-control zones as well as custom buttons.
- **Evidence prior:** single practitioner report, validity 0.66, novelty 0.55.

### A toggle button seems dead on touch because it opens on press and closes on release (`fm_gui_toggle_bound_to_press_and_activated`)
- **Symptom:** Tapping a settings or menu button on a phone does nothing.
- **Failure class:** ui_scaling
- **Root cause:** The same toggle is connected to both a press event and the release-based Activated event, so one tap toggles the panel open and then closed.
- **Fix:** Bind toggles to exactly one event, preferably GuiButton.Activated, which fires on click release on desktop, touch release on mobile and the confirm button on console.
- **Self-check (runtime):** For every toggle button, count handlers that change the same panel's visibility; then simulate a tap as press plus release. Pass when: Each toggle has one handler, and one simulated tap changes the panel state exactly once.
- **Concrete settings & micro-insights:**
  - GuiButton.Activated fires on left-click press-and-release on desktop, touch release on mobile, and the confirm button in UI navigation on console.
  - A press flash helps tell a missed tap from a double toggle.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/GuiButton.yaml)
- **Linked challenges:** `pairs_with` `ch_roblox_inputbegan_vs_processed`: Choosing the right input event.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### A control shows the default text 'Button' in a gray square and does not respond (`fm_client_script_error_leaves_default_gui`)
- **Symptom:** A control appears as a plain gray square with the default word 'Button', and tapping it does nothing.
- **Failure class:** script_errors
- **Root cause:** The client script that styles the control and wires its input hits a runtime error partway through, so styling and input hooks after the error never run.
- **Fix:** Fix the runtime error, style controls when they are created so a later failure cannot leave defaults, and isolate controller startup with pcall.
- **Signals:** Button
- **Self-check (runtime):** After client boot, scan PlayerGui for buttons still showing default 'Button' text, and fail on any client error captured through ScriptContext.Error. Pass when: No visible button keeps default text, and no client script error was reported during boot.
- **Concrete settings & micro-insights:**
  - A default 'Button' label is a strong sign that the setup script stopped before styling.
  - A helper defined inside another function is nil when called from outside it.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/ScriptContext.yaml)
- **Linked challenges:** `same_root_cause` `fm_roblox_server_boot_crash_wrong_spawn_no_hud`: A startup error silently stops later setup.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.62.

### A drag gesture on a custom control works with touch but not with a mouse (`fm_roblox_mouse_drag_not_tracked_by_input_object`)
- **Symptom:** Dragging on an on-screen control works on a phone, but on a computer dragging with the mouse does nothing.
- **Failure class:** input_platform
- **Root cause:** The drag handler only follows the InputObject from InputBegan. Mouse movement while a button is held arrives as separate MouseMovement input, so the tracked object never updates.
- **Fix:** While the control is held, also listen to UserInputService.InputChanged for MouseMovement and update the drag from that position; support keyboard and gamepad equivalents too.
- **Self-check (runtime):** For each drag gesture, simulate a touch drag, a mouse press-and-drag, keyboard and gamepad. Pass when: The same action fires for every input method.
- **Concrete settings & micro-insights:**
  - Touch drags keep the same InputObject; mouse drags do not.
  - Testing only in a touch emulator misses mouse-specific paths.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/UserInputService.yaml) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/GuiObject.yaml)
- **Linked challenges:** `pairs_with` `ch_roblox_touch_mouse_sink_difference`: Mouse versus touch differences.
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.62.

### Keyboard movement stutters because an idle on-screen move pad overwrites it (`fm_custom_move_pad_overrides_keyboard_when_idle`)
- **Symptom:** On a computer using the keyboard, walking is partly normal and partly sliding almost in place.
- **Failure class:** input_platform
- **Root cause:** An idle on-screen movement pad writes zero movement every frame, overriding the keyboard movement applied that frame.
- **Fix:** Drive movement from the custom pad only while it is actively dragged; hide the on-screen pad by default on keyboard and mouse devices.
- **Self-check (runtime):** Hold a movement key for a fixed time with the pad untouched and measure distance moved; repeat with the pad dragged. Pass when: Distance moved with the keyboard is close to speed times time.
- **Concrete settings & micro-insights:**
  - Two input sources writing the same movement each frame fight; the last writer wins.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/UserInputService.yaml)
- **Linked challenges:** `pairs_with` `ch_virtual_joystick_floating_vs_fixed`: On-screen sticks.; `pairs_with` `fm_action_missing_binding_for_device`: Test each input device together and alone.
- **Evidence prior:** single practitioner report, validity 0.62, novelty 0.62.

### A HUD button meant for the top corner sits too low or under the top bar (`fm_roblox_hud_trapped_below_topbar_inset`)
- **Symptom:** A settings button or label is not in the corner where it should be, or sits under the menu button.
- **Failure class:** ui_scaling
- **Root cause:** ScreenGui inset settings place content below the top-bar inset, or fixed offsets ignore the inset, so corner elements are pushed down or hidden.
- **Fix:** Choose ScreenGui inset behavior deliberately and position corner elements relative to the safe area; use the same inset space for hit tests and AbsolutePosition.
- **Self-check (runtime):** On phone, tablet and desktop sizes, check corner HUD elements are within a small margin of the intended corner and outside the top-bar area. Pass when: Corner elements sit in the intended corner and are not covered by the top bar.
- **Concrete settings & micro-insights:**
  - GuiService.GetGuiInset returns the pixel inset of user GUIs from the top-left and bottom-right.
  - Mixing inset and non-inset coordinates makes hit tests miss by the height of the top bar.
  - ScreenGui docs: ScreenGui.ScreenInsets defaults to CoreUISafeInsets; setting None lets content sit under core UI or a notch. ClipToDeviceSafeArea defaults to true and is ignored when ScreenInsets is None. SafeAreaCompatibility defaults to FullscreenExtension; docs recommend ScreenInsets for new work instead of fullscreen extensions.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/ScreenGui.yaml) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/GuiService.yaml)
- **Linked challenges:** `pairs_with` `ch_mobile_cutout_safe_area`: Safe areas.; `same_root_cause` `ch_mobile_cutout_safe_area`: Roblox ScreenGui insets are the engine-specific case of safe-area placement.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.5.

### A 3D avatar preview on an in-world screen shows a blank or white square (`fm_roblox_viewportframe_blank_outside_playergui`)
- **Symptom:** A preview screen that should show a posed 3D avatar shows only an empty white square.
- **Failure class:** ui_scaling
- **Root cause:** The SurfaceGui holding the ViewportFrame was parented to the part in the world instead of the player's GUI container, so the preview does not render for the player.
- **Fix:** Put the SurfaceGui in StarterGui so it lands in PlayerGui, set its Adornee to the display part, then fill the ViewportFrame with the avatar clone and a camera.
- **Self-check (static):** Check every ViewportFrame is a descendant of StarterGui, or of PlayerGui at runtime; in a live test capture the display. Pass when: Every ViewportFrame is under a player GUI container, and the display is not a uniform blank color when content is expected.
- **Concrete settings & micro-insights:**
  - SurfaceGui interactive elements receive input when the SurfaceGui is in PlayerGui with Adornee pointing at the part.
  - The blank-preview behavior was observed in a build; the ViewportFrame reference does not state the parenting rule explicitly.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/SurfaceGui.yaml) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/ViewportFrame.yaml)
- **Linked challenges:** `pairs_with` `fm_roblox_surfacegui_faces_away_from_players`: SurfaceGui placement and facing.
- **Evidence prior:** single practitioner report, validity 0.62, novelty 0.62.

### Releasing on a hold-and-slide menu selects nothing after a UI change (`fm_release_hit_test_after_hiding_menu`)
- **Symptom:** Menu buttons stop responding after an unrelated UI fix; pressing and releasing does nothing.
- **Failure class:** ui_scaling
- **Root cause:** The menu is hidden before the release position is hit-tested, and the hit test requires the menu to be visible, so every release finds no target.
- **Fix:** Hit-test the release position before hiding the menu, or hit-test against stored geometry regardless of visibility.
- **Self-check (runtime):** After every UI change, press, slide to each item, release, and check that item fires; release on empty space and check nothing fires. Pass when: Each release selects exactly the item under the finger, and empty space selects nothing.
- **Concrete settings & micro-insights:**
  - Order of operations between hiding and hit-testing is a common regression source.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/GuiObject.yaml)
- **Linked challenges:** `pairs_with` `fm_guiobject_inputended_fires_when_finger_slides_off`: Hold-and-slide menu input.
- **Evidence prior:** single practitioner report, validity 0.58, novelty 0.6.

### Sliding a finger off a center button closes the menu that should stay open (`fm_guiobject_inputended_fires_when_finger_slides_off`)
- **Symptom:** In a hold-and-slide menu, sliding from the center onto outer options closes the menu before the player can choose.
- **Failure class:** input_platform
- **Root cause:** A GuiObject.InputEnded handler on the center button treats the finger leaving the button as the end of input, even though the finger is still down.
- **Fix:** Close hold-and-slide menus only from UserInputService.InputEnded, when the finger or button is actually released, and track the active touch by its InputObject.
- **Self-check (runtime):** Press the center, slide to each outer item without lifting, and check the menu stays open; lift and check selection. Pass when: The menu stays open while the finger slides, and selection happens on lift.
- **Concrete settings & micro-insights:**
  - GuiObject input events are tied to one UI element; UserInputService events are not restricted to one element.
  - The slide-off behavior was observed in a build.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/GuiObject.yaml) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/UserInputService.yaml)
- **Linked challenges:** `pairs_with` `ch_multitouch_track_by_id`: Tracking touches.
- **Evidence prior:** single practitioner report, validity 0.64, novelty 0.6.

### An interaction prompt works by tapping on a phone but cannot be clicked on a computer (`fm_roblox_proximityprompt_not_clickable_on_desktop`)
- **Symptom:** On a phone the player taps the prompt and it works, but on a computer clicking the prompt does nothing.
- **Failure class:** input_platform
- **Root cause:** When ClickablePrompt is false, the prompt cannot be activated by click or tap except on mobile.
- **Fix:** Leave ClickablePrompt enabled when players should be able to click or tap the prompt UI, and keep the keyboard and gamepad activation keys working.
- **Self-check (static):** Check every ProximityPrompt that players are expected to click has ClickablePrompt enabled, and test activation by click, tap, keyboard and gamepad. Pass when: Each prompt can be activated on every supported input method.
- **Concrete settings & micro-insights:**
  - When ClickablePrompt is false, the prompt cannot be activated by click or tap except on mobile.
  - RequiresLineOfSight hides a prompt when the path from the camera to the object is obstructed.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/ProximityPrompt.yaml)
- **Linked challenges:** `pairs_with` `ch_roblox_tutorial_actions_mobile_gamepad`: Prompt actions across devices.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.55.

### The game looks too small or too large when the phone is rotated (`fm_godot_portrait_landscape_stretch_scale_mismatch`)
- **Symptom:** Turning the phone from landscape to portrait makes the game view or UI shrink or grow a lot.
- **Failure class:** ui_scaling
- **Root cause:** The stretch scale is derived from the base resolution. A wide base resolution scales very differently when the window becomes tall.
- **Fix:** To support both orientations with a similar scale, use a square base resolution, and choose stretch mode and aspect deliberately.
- **Self-check (runtime):** Render the UI in landscape and portrait window sizes and compare the scale of UI elements. Pass when: UI scale stays similar between orientations.
- **Concrete settings & micro-insights:**
  - The base window size is a design size; the engine does not switch the monitor to it.
  - Stretch aspect only takes effect when stretch mode is not disabled.
- **Trade-off:** Stricter checks catch more silent failures but add a small amount of test time to each build.
- **Sources:** [1](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/rendering/multiple_resolutions.rst)
- **Linked challenges:** `pairs_with` `ch_pixel_art_non_integer_window_scale`: Stretch scaling.; `pairs_with` `ch_mobile_cutout_safe_area`: Mobile layout.; `pairs_with` `fm_ui_anchored_to_design_resolution_clips`: Stretch settings decide scale after rotation; anchors decide placement.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.5.

### Wave 7 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Roblox LayerCollector.Enabled false: contents do not render, process input, or update.
- Roblox GetLastInputType thrashes between MouseMovement and Keyboard and between Touch and Gamepad; use PreferredInput. TouchEnabled is true on touchscreen laptops.
- Roblox GuiService.SelectedObject may reset to nil if the object is off screen.
- Roblox ClipsDescendants is ignored when the object or an ancestor has non-zero Rotation unless rotated clipping support is enabled.
- Roblox UIStroke.Thickness is pixels by default; tweening it on text can flicker. UITextSizeConstraint.MinTextSize should not be below 9.
- When Roblox AutomaticSize is enabled, Size is the minimum size; ScrollingFrame uses AutomaticCanvasSize.
- Godot keyboard and controller navigation does nothing until a control is focused in code.
- Browser touch-action: none on the game stage stops the browser from claiming pan and pinch gestures.

### Wave 8 challenge nodes (12)

Merged from the Wave 8 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### One click runs the button action several times because its handler was registered more than once (`fm_handler_registered_repeatedly`)
- **Symptom:** I pressed the button once, but it crafted or bought the item twice.
- **Failure class:** ui_scaling
- **Root cause:** Each registration adds another copy of the handler, so a handler registered in code that runs more than once is invoked once per copy for a single event.
- **Fix:** Register button handlers once, in setup code that runs a single time, and guard repeated connections with an is-connected check or by disconnecting before reconnecting. For one-shot buttons use a once-listener or a debounce flag reset when the action finishes.
- **Signals:** event firing more than once; fire more than once on one click; placed the code in the update function instead of the initialize function
- **Versions:** not version-specific in the source
  - Variant (playcanvas): Move handler registration from update into initialize; use .once for one-shot buttons.
  - Variant (godot): When two scripts react to the same press, have the first consumer call get_viewport().set_input_as_handled(), and prefer _unhandled_input for gameplay so GUI gets first chance.
- **Self-check (static):** Scan scripts for .on(, .connect(, addEventListener or AddListener calls inside per-frame callbacks (update, _process, Update) or inside functions that run on every show; then click each button once in a runtime test and count handler calls. Pass when: No handler is registered from a repeating callback, and one click produces exactly one handler call.
- **Concrete settings & micro-insights:**
  - PlayCanvas forum, event firing more than once: a button that crafts an item fired more than once per click because the handler code sat in the update function instead of initialize; moving it to initialize fixed it.
  - PlayCanvas forum, button clicked event firing multiple times: suggested remedies were using mouseup, using .once instead of .on for one-shot actions such as changing scene, or a boolean guard reset when the button should work again.
  - Godot forum, odd issue with input duplication: one key press was consumed by two scripts; the accepted fix was Viewport.set_input_as_handled() in the consumer, and using _unhandled_input instead of _input, which always runs first.
- **Trade-off:** A debounce flag prevents repeats but must be reset, or the button stays dead after the first use.
- **Sources:** [1](https://forum.playcanvas.com/t/solved-event-firing-more-than-once/35250.json) [2](https://forum.playcanvas.com/t/button-clicked-event-firing-multiple-times/34488.json) [3](https://forum.godotengine.org/t/odd-issue-with-input-duplication/119013.json)
- **Linked challenges:** `same_root_cause` `fm_scene_restart_duplicates_long_lived_listeners`: Both multiply handlers by registering again; that node is about scene restarts on long-lived emitters.; `same_root_cause` `ch_godot_retry_duplicate_signal_connections`: Repeated registration runs one handler several times per event.; `pairs_with` `fm_same_sound_triggered_by_multiple_instances_doubles`: One event producing repeated reactions from duplicate handlers or instances.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.6.

### A visible button never reacts because the button itself, or its input plumbing, is set not to receive pointer input (`fm_control_itself_ignores_pointer`)
- **Symptom:** The button looks normal, but clicking or tapping it does nothing at all.
- **Failure class:** ui_scaling
- **Root cause:** A control receives pointer events only if it opts in to input and the input router exists; a disabled flag on the control fails silently, with no error.
- **Fix:** Check the control's own input settings before looking for overlays: the mouse filter must be Stop or Pass, Use Input must be on, and the button must be active. In engine-only web projects, create the UI input manager under the option name the engine reads.
- **Signals:** mouse filter set to Ignore; pc.app.elementInput returns null; A button with active off fires no button events; No ElementInput
- **Versions:** not version-specific in the source
  - Variant (godot): Set the button's mouse_filter to MOUSE_FILTER_STOP or MOUSE_FILTER_PASS; set blocking backgrounds to IGNORE.
  - Variant (playcanvas): Pass elementInput (not input) in Application options, enable Use Input on the element, and keep the Button active.
- **Self-check (static):** For every interactive control, read its input flags (mouse_filter, useInput, active/interactable) and confirm the UI input manager exists (for PlayCanvas engine-only apps, app.elementInput is not null). Pass when: Every required control accepts pointer input and the UI input manager is present.
- **Concrete settings & micro-insights:**
  - Godot forum, button is not capturing mouse input: the Play button itself had mouse filter Ignore; setting it to Stop (or Pass) fixed it, and the background ColorRect was set to Ignore because it was also blocking.
  - PlayCanvas UI troubleshooting: clicks are ignored when the Engine application has no ElementInput, when Use Input is off on the element, when the button's active is off, or in the Editor viewport, where UI does not respond until the scene is launched.
  - PlayCanvas forum, screen/buttons not responding in engine-only project: the app option was written as input: new pc.ElementInput(canvas), so pc.app.elementInput was null; the option name must be elementInput.
- **Trade-off:** Turning input on for a control also lets it block whatever is behind it, so decorative siblings still need input off.
- **Sources:** [1](https://forum.godotengine.org/t/button-is-not-capturing-mouse-input/106861.json) [2](https://developer.playcanvas.com/user-manual/user-interface/troubleshooting/) [3](https://forum.playcanvas.com/t/solved-screen-buttons-are-not-responding-in-engine-only-project/32751.json)
- **Linked challenges:** `same_root_cause` `fm_ui_blocked_by_noninteractive_overlay`: Opposite side of hit testing: here the target itself refuses input rather than something in front taking it.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### Visible UI ignores clicks because hit testing is limited by a mask, by which camera renders its layer, or by pointer lock (`fm_ui_hit_test_gated_by_render_or_pointer_state`)
- **Symptom:** The menu is on screen, but clicking it does nothing.
- **Failure class:** ui_scaling
- **Root cause:** Hit testing follows rendering and pointer state: an element that no active camera renders for input, that lies outside its mask, or that is shown while the pointer is captured, is not a hit target even though it is visible.
- **Fix:** Make sure a camera renders the UI element's layer, keep interactive parts inside the mask rectangle, and release pointer lock before showing clickable UI.
- **Signals:** Elements are tested only through the cameras that render their layers; only the part within the mask's rectangle receives input; Mouse presses are ignored while the pointer is locked
- **Versions:** not version-specific in the source
- **Self-check (runtime):** For each visible interactive element, confirm at least one enabled camera renders its layer, its centre lies inside any ancestor mask rectangle, and the pointer is not locked while the menu is open; then hit-test the centre. Pass when: Every visible interactive element is the hit target at its centre.
- **Concrete settings & micro-insights:**
  - PlayCanvas UI troubleshooting, clicks are ignored: elements are tested only through the cameras that render their layers.
  - Same page: inside a mask, only the part within the mask's rectangle receives input.
  - Same page: mouse presses are ignored while the pointer is locked.
- **Trade-off:** Pointer lock is needed for mouse-look gameplay, so menus must release it on open and re-lock on close.
- **Sources:** [1](https://developer.playcanvas.com/user-manual/user-interface/troubleshooting/)
- **Linked challenges:** `same_root_cause` `fm_ui_element_outside_input_root`: Both are cases where a visible element is outside the input pass.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### On phones, tapping a button also presses whatever appears or sits behind it (`fm_touch_compat_mouse_click_hits_revealed_control`)
- **Symptom:** I tapped a button and the thing that appeared in its place got pressed too.
- **Failure class:** ui_scaling
- **Root cause:** Touch is followed by synthesized mouse events; if the UI changes between the touch and those mouse events, the mouse event hits a different target.
- **Fix:** Cancel the canvas touchend events so the browser does not send compatibility mouse events, or ignore mouse events that follow a touch on touch devices.
- **Signals:** A Tap Clicks What Is Behind a Button; emulated mouse events
- **Versions:** not version-specific in the source
- **Self-check (runtime):** In a touch-emulated browser session, tap a button that hides itself and reveals another control at the same spot; count activations of the revealed control. Pass when: The revealed control is not activated by the tap that revealed it.
- **Concrete settings & micro-insights:**
  - PlayCanvas UI troubleshooting: after a tap, the browser sends emulated mouse events, which reach what is behind a button that hid itself when it was tapped; the documented fix is to cancel the canvas's touchend events.
  - Godot emulates mouse events from touch by default (emulate_mouse_from_touch), so handlers that listen to both touch and mouse can see one tap twice; this is recorded in the Godot touch/mouse emulation node.
- **Trade-off:** Cancelling touchend can suppress other mouse-based behaviour that relied on compatibility events.
- **Sources:** [1](https://developer.playcanvas.com/user-manual/user-interface/troubleshooting/)
- **Linked challenges:** `same_root_cause` `ch_godot_touch_mouse_emulation`: Both come from touch being mirrored as mouse events.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.7.

### On-screen buttons drawn by the engine GUI cannot be pressed on phones because a separate HTML canvas, such as a virtual joystick layer, sits on top (`fm_html_overlay_canvas_covers_engine_gui`)
- **Symptom:** On my phone the action buttons next to the joystick do nothing.
- **Failure class:** input_platform
- **Root cause:** Separate DOM layers stacked over the game canvas receive touches before anything drawn inside the canvas, and in-canvas controls cannot change their DOM stacking.
- **Fix:** Keep engine GUI buttons out from under any separate input canvas, make the overlay canvas ignore pointer events where buttons are, or build the touch buttons as HTML elements placed above that canvas.
- **Signals:** This won't work with the current architecture of both the GUI and the virtual joystick; VirtualJoystick.Canvas.style.pointerEvents
- **Versions:** not version-specific in the source
- **Self-check (runtime):** In mobile emulation, list canvas and overlay elements with pointer-events not none at each touch-button centre using document.elementsFromPoint; assert the top element is the game canvas or the button's own element. Pass when: No separate overlay canvas sits above any touch button.
- **Concrete settings & micro-insights:**
  - Babylon forum, z-index not updating on buttons: staff explained the GUI and virtual joystick architecture cannot stack GUI buttons above the joystick canvas; suggested setting VirtualJoystick.Canvas.style.pointerEvents = "none" when the touch is in the button area, noting mobile has no hover to know position before a tap.
  - Same thread: the reporter solved it by replacing GUI buttons with HTML buttons, which can be stacked above the joystick canvas with CSS z-index; staff noted HTML does not carry over to WebXR or native compilation.
- **Trade-off:** HTML buttons stack easily but are unavailable in WebXR and native targets; pointer-events toggling needs touch-position logic.
- **Sources:** [1](https://forum.babylonjs.com/t/sort-of-resolved-z-index-not-updating-on-buttons/51192.json)
- **Linked challenges:** `same_root_cause` `fm_roblox_custom_hud_covers_touch_controls`: Both are touch controls blocked by another control layer drawn over them.
- **Evidence prior:** single practitioner report, validity 0.74, novelty 0.7.

### Text looks blurry on phones or when the game is scaled up because it was rasterized at a lower resolution and then stretched (`fm_canvas_text_rasterized_then_scaled_blurs`)
- **Symptom:** The writing on screen looks fuzzy.
- **Failure class:** ui_scaling
- **Root cause:** Rasterized text keeps the resolution it was drawn at; any later upscale, or a canvas below device resolution, stretches those pixels.
- **Fix:** Render text at the resolution it will be displayed: raise the text resolution or draw larger and scale down, use bitmap fonts sized for the display, and let the engine adapt to the device pixel ratio.
- **Signals:** blurry; it looses it's vectorial nature and become a bitmap; adaptiveScaling
- **Versions:** not version-specific in the source
- **Self-check (measure):** Compare the canvas backing-store size with CSS size times devicePixelRatio, and compare each text texture resolution with its displayed scale. Pass when: Canvas backing store matches device pixels and no text is displayed larger than its rasterized size.
- **Concrete settings & micro-insights:**
  - Phaser forum, text becomes blurry on scaling: Phaser Text is canvas text drawn via an intermediate texture and cannot appear sharper than the texture or canvas resolution; text with origin 0.5 can be a little blurry in WebGL when roundPixels is off. A later reply suggests resolution matching the container scale.
  - Phaser forum, fixing blurriness on mobile: creating text at twice the pixel size and scaling to half kept it crisp on desktop and mobile, because scaled text is a bitmap and is not re-rasterized.
  - Babylon forum, GUI mobile is all blurry: staff suggested adaptToDeviceRatio true in engine options plus adaptiveScaling true in CreateFullscreenUI; the reporter instead removed the viewport meta tag, which another reply discouraged.
- **Trade-off:** Higher text resolution costs texture memory.
- **Sources:** [1](https://phaser.discourse.group/t/text-becomes-blurry-on-scaling/1367.json) [2](https://phaser.discourse.group/t/fixing-blurriness-issue-on-mobile/15522.json) [3](https://forum.babylonjs.com/t/babylon-gui-mobile-is-all-blurry/34783.json)
- **Linked challenges:** `pairs_with` `ch_cjk_font_fallback_tofu`: Font asset and rasterization issues affect text rendering.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.78, novelty 0.6.

### Wrapped text is cut off until the window is resized because its container size was changed during the layout pass (`fm_layout_changed_during_layout_pass_stale`)
- **Symptom:** The second line of text is cut off until I resize the window.
- **Failure class:** ui_scaling
- **Root cause:** Layout computed in one pass does not see size changes made while that pass is running, so the displayed size stays stale until something else triggers layout.
- **Fix:** Do not change control sizes inside layout callbacks; defer the change to the next tick so the layout recomputes.
- **Signals:** cuts off text; onLinesReadyObservable
- **Versions:** not version-specific in the source
- **Self-check (runtime):** Change text so it wraps to more lines without resizing the window, wait two frames, and compare the text block's rendered height with its measured content height. Pass when: Container height matches wrapped content without a window resize.
- **Concrete settings & micro-insights:**
  - Babylon forum, GUI StackPanel resizing cuts off text: the accepted answer says updating text block heights in onLinesReadyObservable happens during the control update, so the change does not trigger recomputation; postponing with setTimeout(..., 0) fixed it, with a brief blink as the text is first drawn with the old size.
  - Babylon forum, resizeToFit after lineSpacing: a reporter found resizeToFit did not account for lineSpacing and truncated text at the bottom; no fix was confirmed in the thread.
- **Trade-off:** Deferring causes a one-frame flash with the wrong size.
- **Sources:** [1](https://forum.babylonjs.com/t/gui-stackpanel-resizing-cuts-off-text/11039.json)
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.7.

### Part of a scrolling list is out of view from the start because the content is placed by a centred pivot (`fm_scroll_content_pivot_offsets_content`)
- **Symptom:** The list starts halfway off to the side or above the box.
- **Failure class:** ui_scaling
- **Root cause:** A scroll container positions content relative to the content's pivot, so a pivot other than the expected corner shifts the content out of the viewport.
- **Fix:** Set the scroll content pivot to the top-left corner.
- **Signals:** Part of the Scrolled Content Is Out of View
- **Versions:** not version-specific in the source
- **Self-check (static):** For each scroll view, read the content element's pivot. Pass when: Every scroll content pivot is [0, 1].
- **Concrete settings & micro-insights:**
  - PlayCanvas UI troubleshooting: the scroll view places the content by its pivot, which must be the content's top-left corner, [0, 1]; with a centered pivot, half of the content starts off the viewport's left or top edge.
- **Trade-off:** None significant.
- **Sources:** [1](https://developer.playcanvas.com/user-manual/user-interface/troubleshooting/)
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.65.

### On-screen touch buttons never register a just-pressed check inside the physics step (`fm_touch_just_pressed_missed_in_physics_step`)
- **Symptom:** The on-screen button does nothing when the game checks for a fresh press.
- **Failure class:** input_platform
- **Root cause:** Edge-triggered input state is valid only within the update phase that processes it; a touch-generated press processed in a different phase can be cleared before the physics step reads it.
- **Fix:** Read just-pressed edges in the frame update rather than the physics step, or use the held check, and upgrade past the affected beta.
- **Signals:** TouchScreenButton never triggers Input.is_action_just_pressed() within _physics_process
- **Versions:** Godot 4.3 beta 3 regression
- **Self-check (runtime):** Simulate a TouchScreenButton press and record is_action_just_pressed for its action in both _process and _physics_process. Pass when: The just-pressed edge is seen exactly once in the phase the gameplay code reads it.
- **Concrete settings & micro-insights:**
  - Godot forum, TouchScreenButton never triggers is_action_just_pressed within _physics_process (Godot 4.3 beta 3): keyboard and gamepad triggered it, TouchScreenButton did not; is_action_pressed worked, and _process worked. The accepted reply links the regression, reproducible in 4.3 beta 3 and not in 4.3 beta 2 or 4.2.2 stable, fixed shortly after.
- **Trade-off:** Moving checks to _process changes timing relative to physics.
- **Sources:** [1](https://forum.godotengine.org/t/touchscreenbutton-never-triggers-input-is-action-just-pressed-within-physics-process/74651.json)
- **Linked challenges:** `same_root_cause` `fm_unity_input_pressed_checked_in_wrong_update_phase`: Same edge-versus-update-phase mechanism.; `same_root_cause` `ch_fixed_timestep_input`: Input edges sampled on a different cadence than the simulation.
- **Evidence prior:** single practitioner report, validity 0.72, novelty 0.6.

### A gamepad does nothing in a browser game because gamepad support is off, or the browser has not exposed the pad until a button is pressed (`fm_gamepad_support_disabled_or_undetected_until_press`)
- **Symptom:** My controller works in other games, but this one ignores it.
- **Failure class:** input_platform
- **Root cause:** Browser gamepad access is opt-in per engine and gated by user activation, and pad slots can be empty, so code that assumes detection or non-null slots sees nothing or throws.
- **Fix:** Enable gamepad support in the engine or project settings, prompt the player to press a button, poll pads each frame and skip null slots, and allow rebinding when the browser mapping is wrong.
- **Signals:** Cannot read properties of null (reading 'buttons'); Gamepads will not be detected until one of their button is pressed; input.gamepad undefined
- **Versions:** not version-specific in the source
- **Self-check (static):** For web targets, check gamepad support is enabled in config or project settings, gamepad reads skip null slots, and the UI tells players to press a button to connect. Pass when: Gamepad support enabled, null slots guarded, connect prompt present.
- **Concrete settings & micro-insights:**
  - Phaser forum, gamepad can't add: this.input.gamepad was undefined; the accepted answer was to set input: { gamepad: true } in the game config.
  - PlayCanvas forum, gamepad input: staff asked whether gamepads were enabled in project settings; the reporter had forgotten to turn them on. Reading navigator.getGamepads() slots can give null, producing "Cannot read properties of null (reading 'buttons')".
  - Godot web export docs: gamepads will not be detected until one of their buttons is pressed, and may have the wrong mapping depending on browser/OS/gamepad because the Gamepad API does not reliably expose model information; requires a secure context.
- **Trade-off:** Rebinding covers bad mappings but adds a settings screen.
- **Sources:** [1](https://phaser.discourse.group/t/gamepad-cant-add-unable-to-use-any-logic-referring-to-gamepads/14206.json) [2](https://forum.playcanvas.com/t/solved-gamepad-input/35489.json) [3](https://raw.githubusercontent.com/godotengine/godot-docs/master/tutorials/export/exporting_for_web.rst)
- **Linked challenges:** `same_root_cause` `fm_action_missing_binding_for_device`: Missing device support versus missing binding.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.6.

### Nintendo controller A/B and X/Y act swapped after an engine upgrade (`fm_controller_face_button_labels_swapped`)
- **Symptom:** On my Nintendo controller the confirm and cancel buttons are swapped.
- **Failure class:** input_platform
- **Root cause:** Engines normalize controller buttons by physical position, while vendors print different labels at those positions; a mapping change swaps which label maps to which position.
- **Fix:** Map controller buttons by position rather than by printed label, and test with a Nintendo-layout pad. The thread was not marked solved and no fixed version is stated, so a swap option in settings is the reliable creator-side remedy.
- **Signals:** Nintendo Button Mapping Reversed; ABXY button mapping incorrect
- **Versions:** Godot 4.3; fix version unknown
- **Self-check (runtime):** With a Nintendo-layout virtual or physical pad, press the bottom face button and assert the confirm action fires; repeat for the right face button and cancel. Pass when: Bottom face button confirms and right face button cancels on Nintendo-layout pads.
- **Concrete settings & micro-insights:**
  - Godot forum, Nintendo button mapping reversed in 4.3: reporter saw mappings from [A, B, X, Y] to [B, A, Y, X] on macOS 14.6.1 and iOS 17.5.1; replies pointed to the SDL game controller database and to a regression issue about Switch Pro Controller ABXY mapping after a controller-driver change.
- **Trade-off:** Position-based mapping keeps layouts consistent but labels differ by vendor.
- **Sources:** [1](https://forum.godotengine.org/t/nintendo-button-mapping-reversed-in-4-3/79329.json)
- **Evidence prior:** single practitioner report, validity 0.65, novelty 0.7.

### Gamepad menu navigation seems broken because the focused button has no visible focus style (`fm_focus_moves_without_visible_focus_style`)
- **Symptom:** I press the controller in the menu and nothing seems to happen.
- **Failure class:** input_platform
- **Root cause:** Focus navigation changes internal focus state; without a visual focus style the change is invisible and looks like missing input.
- **Fix:** Give every focusable control a distinct focus style, set an initial focused control, and confirm the accept action activates the focused control.
- **Signals:** I had to set a separate focus texture
- **Versions:** not version-specific in the source
- **Self-check (static):** For each focusable control, compare its focus style or texture with its normal style. Pass when: Every focusable control has a focus style different from normal.
- **Concrete settings & micro-insights:**
  - Godot forum, controlling main menu buttons with a gamepad (Godot 4.2.2): the reporter had focus modes All and neighbours set; the accepted reply noted Godot moves focus but the reporter had to handle pressing; the reporter concluded they assumed hover texture would be used and had to set a separate focus texture.
- **Trade-off:** Extra focus art costs a little work but is required for non-pointer play.
- **Sources:** [1](https://forum.godotengine.org/t/need-help-with-controlling-main-menu-buttons-with-a-gamepad/114433.json)
- **Linked challenges:** `same_root_cause` `ch_gamepad_menu_focus`: Focus prerequisites for gamepad menus.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.6.

### Wave 8 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- PlayCanvas: characters missing from a font are drawn as spaces with a console warning; text draws nothing without a loaded font.
- PlayCanvas: mouse presses are ignored while the pointer is locked; elements are hit-tested only through cameras that render their layer.
- Web safe-area insets are 0 unless the page sets viewport-fit=cover.
- Godot web exports have no system font fallback.
- Browser gamepads are not detected until a button is pressed.

### Wave 9 challenge nodes (5)

Merged from the Wave 9 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Localized label shows its internal key, or a missing-translation message, instead of text (`fm_localized_key_without_message_shows_key`)
- **Symptom:** The menu says things like 'menu_title' or 'No translation found for ...' instead of real words, sometimes only in one language.
- **Failure class:** script_errors
- **Root cause:** A localization lookup that finds no message for a key returns a stand-in (the key, a diagnostic message, or an error) instead of text, and any later write to the element's text can detach the key.
- **Fix:** Treat a displayed key or missing-translation message as a missing entry, not a font problem. Make sure every key used by UI or scripts exists in the source locale, give each locale a fallback, and run a locale sweep that flags any label whose text equals a known key or contains the engine's missing-translation message. Subscribe to the engine's missing-translation event during automated playthroughs.
- **Signals:** A key without a message shows the key itself; No translation found for; setting text removes the key
  - Variant (playcanvas): Ensure each key has a message in the locale data or a fallback locale; do not set text (or a React text prop) on an element that should stay localized; set app.i18n.locale explicitly.
  - Variant (unity): Set locale fallbacks in Localization settings; subscribe to LocalizedStringDatabase.TranslationNotFound in tests; decide MissingTranslationBehavior deliberately so missing entries are logged.
  - Variant (roblox): Wrap FormatByKey in pcall with a fallback string, and make sure the key exists in the tables available to the translator; keep AutoLocalize on for text that should be captured.
- **Self-check (runtime):** Collect every localization key referenced by UI elements and scripts. For each shipped locale, switch the locale, visit every screen, and compare each localized label's text with the key set and with the engine's missing-translation message. Subscribe to the missing-translation event where the engine has one. Also scan for code that sets text on an element that has a localization key. Pass when: No visible label equals a localization key or contains a missing-translation message in any shipped locale, no missing-translation event fired, and no localized element has its key cleared by a text assignment.
- **Concrete settings & micro-insights:**
  - PlayCanvas localization docs: a text element with a key shows the message for that key in the current locale; a key without a message shows the key itself. getText returns the message, or the key itself when there is no message.
  - PlayCanvas localization docs: setting text removes the key, and setting key replaces the text; in React, giving the Element a text prop applies it again whenever it renders, which removes the key.
  - PlayCanvas localization docs: a locale without its own data falls back to another locale of the same language and then to en-US; nothing sets the locale from the browser, so an app starts in en-US until the game sets app.i18n.locale.
  - Unity MissingTranslationBehavior: PrintWarning logs the missing translation message; ShowMissingTranslationMessage includes the missing translation message in the translated string.
  - Unity LocalizedStringDatabase.TranslationNotFound fires with the key, table, locale and the no-translation-found message, so a test can fail on any missing entry.
  - Unity locales docs: when an entry has no value for the selected locale, the lookup retries with the locale's fallback locale; a locale discovered from data files at runtime falls back to the project locale.
  - Roblox Translator:FormatByKey throws an error if none of the LocalizationTables available to the translator include a value for the given key, so a missing key breaks the calling script instead of showing the key.
  - Roblox automatic translation docs: automatic translation only fills blank entries and does not override existing translations, including a translation a developer cleared; automatic text capture only captures text objects with AutoLocalize enabled.
- **Trade-off:** Showing the key makes missing entries obvious in testing but exposes internal ids to players; falling back to the source language hides the gap, so log missing entries either way.
- **Sources:** [1](https://developer.playcanvas.com/user-manual/user-interface/localization/) [2](https://docs.unity3d.com/Packages/com.unity.localization@1.5/api/UnityEngine.Localization.Settings.LocalizedStringDatabase.TranslationNotFound.html) [3](https://docs.unity3d.com/Packages/com.unity.localization@1.5/api/UnityEngine.Localization.Settings.MissingTranslationBehavior.html) [4](https://docs.unity3d.com/6000.7/Documentation/Manual/localization/locales.html) [5](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Translator.yaml) [6](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/localization/automatic-translations.md)
- **Linked challenges:** `same_root_cause` `fm_localized_placeholder_left_unfilled`: Both show template text to players, but one is a missing entry and the other is a formatting path that never substitutes values.; `pairs_with` `ch_pseudolocalization_ui_test`: A locale sweep can run alongside pseudo-localization screenshots.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.8.

### Localized text shows {number} or a named placeholder instead of the value (`fm_localized_placeholder_left_unfilled`)
- **Symptom:** The counter says 'You have {number} coins' or 'Score: {score}' instead of the real number.
- **Failure class:** script_errors
- **Root cause:** Placeholder substitution happens only on the formatting path that knows the arguments; text bound or formatted through a path that skips substitution, or a formatting failure configured to keep tokens, leaves the raw placeholder visible.
- **Fix:** Route every dynamic localized string through the formatting call that fills its placeholders, and replace remaining placeholders explicitly where the API leaves them. Mark entries that use named placeholders as smart strings. Keep the parser and formatter error actions at throw while developing, and subscribe to formatting-failure events. Check that each plural message has the number of forms its language expects.
- **Signals:** with {number} left in; leaves {number} in the text; MaintainTokens; FormattingException
  - Variant (playcanvas): Do not bind a plural message key to a text element; set its text from script with app.i18n.getPluralText(key, n).replace('{number}', n).
  - Variant (unity): Mark entries with named placeholders as Smart Strings; pass arguments or bind local variables; keep error actions at ThrowError in development and listen to OnFormattingFailure; give plural formatters the forms the locale's CLDR rules expect and pass a number, not a numeric string.
  - Variant (roblox): Pass args matching the format string (array for numbered parameters, key-value table for named ones) with every used parameter present, and wrap FormatByKey in pcall.
- **Self-check (runtime):** For each shipped locale, drive every counter, score and plural label through values 0, 1, 2, 5 and a large number, and scan all visible text for '{', '}' or the engine's formatting error text. Subscribe to Smart String formatting-failure events where available. Statically list localized entries containing named placeholders that are not marked smart, and plural keys bound directly to text elements. Pass when: No visible localized string contains an unfilled placeholder or formatting error text for any tested value and locale, and no formatting-failure event fired.
- **Concrete settings & micro-insights:**
  - PlayCanvas localization docs: a text element with the key of a plural message shows its first form, with {number} left in; set the text of such elements from a script instead.
  - PlayCanvas localization docs: getPluralText picks the plural form for a number, but leaves {number} in the text for the caller to replace.
  - PlayCanvas localization docs: a plural message is an array with one string for each plural form, listed in the order of the Unicode plural categories the language uses: zero, one, two, few, many, other.
  - Unity Smart Strings docs: to mark a localized string as smart, use the entry menu and select Smart Format; a Smart String is identified by the {S} icon.
  - Unity manual example: enable the key's Smart string toggle, then give each locale a value with a named placeholder such as Score: {score}.
  - Unity Smart Strings error docs: parser and formatter error actions default to ThrowError; MaintainTokens leaves the offending token unchanged in the output, so the original placeholder text is preserved; OutputErrorInResult writes the error message into the result.
  - Unity Smart Strings error docs: SmartFormatter.OnFormattingFailure reports the placeholder text and error index and fires whether or not an exception is thrown.
  - Unity plural formatter docs: provide one format per form the culture uses, in CLDR order; a mismatch raises a formatting error; the formatter does not accept a string such as '5', and a named call then throws a FormattingException.
  - Roblox Translator:FormatByKey throws if numbered parameters are used and args is not an array, if named parameters are used and args is not a table of key-value pairs, or if args is missing values for parameters used in the format string.
  - Roblox dynamic content docs: when using multiple parameters on a single entry, use either all strings or all numbers for parameter specifiers.
- **Trade-off:** Throwing on formatting errors catches mistakes in development but can break a screen in production; logging failures and keeping a readable fallback is safer for shipped builds.
- **Sources:** [1](https://developer.playcanvas.com/user-manual/user-interface/localization/) [2](https://raw.githubusercontent.com/needle-mirror/com.unity.localization/master/Documentation~/Smart/SmartStrings.md) [3](https://docs.unity3d.com/6000.7/Documentation/Manual/localization/example-string-local-variables.html) [4](https://docs.unity3d.com/6000.7/Documentation/Manual/smart-strings/handle-formatting-errors.html) [5](https://docs.unity3d.com/7000.0/Documentation/Manual/smart-strings/plural-formatter.html) [6](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Translator.yaml) [7](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/localization/translate-dynamic-content.md)
- **Linked challenges:** `same_root_cause` `fm_localized_key_without_message_shows_key`: Both surface template or identifier text; this one is about substitution, the other about missing entries.
- **Evidence prior:** primary code or spec, validity 0.93, novelty 0.82.

### Dragging inside a scroll list moves the list instead of the item, or gets stuck on the wrong scroll direction (`fm_nested_scroll_or_parent_drag_swallows_drag`)
- **Symptom:** When I try to drag an item out of a list on my phone, the list just scrolls; or swiping sideways in a paged menu does nothing because the page scrolls up and down.
- **Failure class:** input_platform
- **Root cause:** A drag is claimed by whichever handler in the parent chain acts on it first; without an ownership rule based on the gesture's initial direction or explicit pointer capture, a scroll container takes drags meant for its children or for a parent on another axis.
- **Fix:** Decide drag ownership once, from the first movement: if the drag starts mostly along the parent's axis, pass it to the parent; otherwise let the child handle it, and keep that choice until release. Where an element must own its drag, capture the pointer so other elements stop receiving it until release.
- **Signals:** a child ScrollRect only scrolls along its own axis and swallows the drag; stuck on the wrong ScrollRect
  - Variant (unity): Add the UI Extensions Scroll Conflict Manager to the child ScrollRect pointing at the parent, or forward drag events to the parent when the initial drag is along the parent's axis. In UI Toolkit, capture the pointer on the drag owner.
- **Self-check (runtime):** For every draggable item inside a scroll container and every nested scroll pair, synthesize a drag along the child's intended axis and a drag along the parent's axis, with mouse and with touch. Record which object moved. Pass when: A drag along the child's axis moves the child item or child scroll, a drag along the parent's axis scrolls the parent, and the owner does not change mid-gesture.
- **Concrete settings & micro-insights:**
  - Unity UI Extensions Scroll Rect Conflict Manager: natively, a child ScrollRect only scrolls along its own axis and swallows the drag; the component lets the gesture flow to the correct ScrollRect based on the initial drag direction.
  - Same page: the direction is locked to the initial drag, so a single gesture no longer gets stuck on the wrong ScrollRect the way nested ScrollRects behave by default.
  - Unity UI Toolkit capture events docs: when an element captures the mouse or pointer, it is the only element that receives events from the pointing device until the device releases or loses the capture.
  - Same docs: there can never be two elements that capture the mouse at the same time; if another element takes the capture, the original element loses it and receives MouseCaptureOutEvent.
- **Trade-off:** Locking direction on the first movement can misread a diagonal start; use a small movement threshold before locking, and keep taps working as taps.
- **Sources:** [1](https://unity-ui-extensions.github.io/ugui/examples/scroll-conflict-manager/) [2](https://docs.unity3d.com/6000.6/Documentation/Manual/UIE-Capture-Events.html)
- **Linked challenges:** `same_root_cause` `fm_roblox_mouse_drag_not_tracked_by_input_object`: Both are drag gestures that fail on one path; this one is about which container owns the drag.
- **Evidence prior:** single practitioner report, validity 0.7, novelty 0.72.

### A touch or drag stays active after the system cancels it, so a control or dragged item is left held (`fm_pointer_cancel_not_treated_as_release`)
- **Symptom:** After a call, notification, or putting too many fingers down, a joystick, hold button or dragged item stays stuck as if my finger were still on it.
- **Failure class:** input_platform
- **Root cause:** A pointer gesture can end with a cancel instead of a release; state that is cleared only by the release path stays set when the cancel path is ignored.
- **Fix:** Handle cancel the same way as release for every drag, hold and owned pointer: reset the control, drop or return the dragged item, and clear the stored pointer or touch id. Do not run release actions that should only happen on a deliberate lift, such as dropping an item into a slot, unless that is intended.
- **Signals:** TouchPhase.Canceled; The system cancelled tracking for the touch; PointerCancelEvent
  - Variant (unity): In touch loops, treat TouchPhase.Canceled like TouchPhase.Ended for cleanup; in UI Toolkit register for PointerCancelEvent and PointerCaptureOutEvent and release drag or hold state there.
- **Self-check (runtime):** Start a drag, hold or joystick press with a simulated touch, then send a canceled touch (legacy TouchPhase.Canceled or an Input System touch with canceled phase) or a UI Toolkit PointerCancelEvent instead of a release. Inspect the control state and any dragged item. Pass when: After a cancel, no control remains held, no dragged item stays attached to the pointer, and the next press is accepted.
- **Concrete settings & micro-insights:**
  - Unity TouchPhase.Canceled docs: the system cancelled tracking for the touch; this might happen if the user puts the device to their face or simultaneously applies more touches than the system can track (the exact number varies between platforms). It is the final phase of a touch.
  - Unity UI Toolkit pointer events docs: PointerCancelEvent is sent when a pointer action is cancelled by the operating system; its target is the element that captures the pointer, or the topmost selectable element under the pointer.
  - AncoachStudio dev.to write-up (Unity Input System UI module): ResetPointers on module enable or disable sends exit events, not up events, and when mouse or pen input arrives, touch pointers are exited and removed.
- **Trade-off:** Treating cancel as release can trigger drop or confirm actions; split cleanup (always) from commit actions (only on a real release).
- **Sources:** [1](https://docs.unity3d.com/ScriptReference/TouchPhase.Canceled.html) [2](https://docs.unity3d.com/6000.3/Documentation/Manual/UIE-Pointer-Events.html) [3](https://dev.to/ancoachstudio/when-onpointerup-never-comes-fixing-a-virtual-joystick-that-got-stuck-in-unity-58lm)
- **Linked challenges:** `same_root_cause` `fm_browser_gesture_cancels_touch_input`: The web node already says to handle pointercancel by releasing the control; this node covers native Unity cancel phases.; `same_root_cause` `fm_held_input_stuck_after_focus_loss`: Focus loss can remove a press without an up event, which leaves the same stuck held state.; `same_root_cause` `ch_godot_android_two_finger_gesture_cancel`: Godot Android reports canceled touches when two fingers touch together and drag; canceled touches must release the control they owned.
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.68.

### The player's larger text size setting does not enlarge some labels, or larger text is cut off (`fm_preferred_text_size_ignored_or_capped_by_text_settings`)
- **Symptom:** I turned on bigger text in settings, but some buttons stayed small, and other labels got bigger and were cut off.
- **Failure class:** ui_scaling
- **Root cause:** A user text-size preference is applied by the text renderer only when the element lets the renderer choose the size; per-element scaling modes and size constraints override it, and fixed containers clip the enlarged text.
- **Fix:** For labels that should follow the player's text size, avoid TextScaled and set UITextSizeConstraint limits that allow the larger sizes, or scale them deliberately. Give text room to grow with AutomaticSize or wrapping inside a container that can expand, and test every screen at each PreferredTextSize level.
- **Signals:** will not be scaled by the PreferredTextSize value; regardless of the player's text size setting
  - Variant (roblox): Turn off TextScaled on labels that should honor PreferredTextSize, widen UITextSizeConstraint MaxTextSize, and use AutomaticSize or TextWrapped in expandable containers; measure with TextService methods that honor PreferredTextSize.
- **Self-check (runtime):** For each PreferredTextSize level, open every screen and record each text element's rendered TextBounds and whether text exceeds its container. Compare sizes between Medium and Largest for labels meant to scale. Pass when: Labels meant to follow the preference are larger at Largest than at Medium, and no text is clipped or overflows its container at any level.
- **Concrete settings & micro-insights:**
  - Roblox accessibility guidelines: the Text Size setting maps to GuiService.PreferredTextSize, default Medium; players can increase it to Large, Larger or Largest.
  - Same page: text constrained by UITextSizeConstraint will not shrink below or expand above MinTextSize/MaxTextSize, regardless of the player's text size setting.
  - Same page: when TextScaled is enabled on a TextLabel or TextButton, the element's text will not be scaled by PreferredTextSize.
  - Same page: elements with AutomaticSize enabled shrink or grow as PreferredTextSize changes; with TextWrapped enabled, text wraps to more lines within the element's absolute size.
  - Same page: TextService:GetTextSize() and GetTextBoundsAsync() honor PreferredTextSize changes.
  - Roblox accessibility guidelines: PreferredTransparency scales tagged UI backgrounds from their default BackgroundTransparency toward fully opaque, updated on GetPropertyChangedSignal for PreferredTransparency.
- **Trade-off:** TextScaled keeps labels fitting their box but opts out of the player's preference; prefer wrapping and growing containers for accessible text.
- **Sources:** [1](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/production/publishing/accessibility.md)
- **Linked challenges:** `same_root_cause` `ch_text_autosize_shrink_floor`: Both concern text size limits fighting readability.; `pairs_with` `ch_localization_text_expansion`: Larger text and longer translations stress the same containers.; `pairs_with` `ch_reduced_motion_flash_options`: Roblox GuiService exposes the text size, reduced motion and transparency preferences together.
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.78.

### Wave 9 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Sweep every shipped locale for labels that equal a key, show a missing-translation message, or contain an unfilled placeholder.
- End drags and holds on cancel as well as release, and decide nested scroll drag ownership from the initial direction.
- Check that accessibility text-size settings are not overridden by TextScaled or size constraints.

### Wave 11 challenge nodes (1)

Merged from the Wave 11 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### Android touch controls stop responding after the app resumes because the code expects fingerId 0 (`fm_unity_touch_fingerid_assumed_zero_after_resume`)
- **Symptom:** On my Android phone the touch buttons work until I press Home or the screen sleeps; when I come back, touching them does nothing.
- **Failure class:** input_platform
- **Root cause:** A touch identifier is an opaque id for one finger contact, not a slot number. Code that compares it with a fixed value such as 0 works only while ids happen to start at 0, and an app sleep can leave earlier ids locked so later touches get different ids.
- **Fix:** Never assume a touch has fingerId 0 or that finger ids start at 0. Record the fingerId of the touch when its phase is Began, match later Moved, Ended and Canceled events by that stored id, clear the stored id to -1 when that touch ends or is canceled, and clear every stored id when touchCount is 0. On resume, treat any stored id as stale and reset it.
- **Signals:** Input.GetTouch(0).fingerId == 0; touch controls no longer work after returning; fingerId
- **Versions:** Reported with legacy input on Android; the fingerId contract is unchanged in current Unity docs.
  - Variant (unity): Store fingerId at TouchPhase.Began, match by that id, clear to -1 on Ended or Canceled, and reset stored ids when Input.touchCount == 0.
- **Self-check (runtime):** Scan touch code for comparisons of fingerId with 0 or with a touch index. On an Android device or emulator, start the game, press Home, return to the game, and tap every touch control; repeat after letting the screen sleep. Pass when: Every touch control responds to the first touch after resume, and no control logic requires fingerId to equal 0.
- **Concrete settings & micro-insights:**
  - Unity Discussions thread (2013, legacy input, Android, marked solved and confirmed by the poster): after leaving with the hardware Home button and returning, touch controls stopped working because the code checked Input.GetTouch(0).fingerId == 0.
  - Accepted reply: finger ids are not guaranteed to start at 0, and ids that were in use before the application slept stay locked afterwards, so the first touch after resume can carry a non-zero id.
  - Accepted reply's pattern: store the fingerId at Began, set it back to -1 on Ended or Canceled, and reset all saved ids when touchCount == 0.
  - Unity Touch.fingerId docs: the index passed to Input.GetTouch is not guaranteed to be the same from one frame to the next, while fingerId consistently refers to the same touch across frames; fingerId is not the same as first touch or second touch, and virtual touches mean no assumption can be made from the number of fingers on screen.
- **Trade-off:** Tracking touches by id costs a little bookkeeping per control, but it survives resume, multitouch and reordered touch arrays.
- **Sources:** [1](https://discussions.unity.com/t/when-backing-out-of-game-on-android-h-w-home-button-and-returns-to-play-touch-controls-no-longer-work-solved/70145) [2](https://docs.unity3d.com/ScriptReference/Touch-fingerId.html)
- **Linked challenges:** `same_root_cause` `ch_multitouch_track_by_id`: Both fail when touch code treats array position or a fixed id as the finger identity; here the trigger is resume on Android.; `same_root_cause` `fm_held_input_stuck_after_focus_loss`: Both are input state left wrong by leaving and returning to a mobile app; here touches are ignored rather than stuck.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.8, novelty 0.66.

### Wave 11 practitioner notes

Condensed rules distilled by the researching stream from practitioner threads, code-change comments and measured reports. The matching challenge nodes carry the sources.

- Track touches by stored fingerId, never by fingerId 0.

### Wave 12 challenge nodes (3)

Merged from the Wave 12 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A loading screen or UI panel never appears once Cinemachine drives the camera, because the canvas renders only for one camera (`fm_unity_canvas_camera_mode_hidden_by_cinemachine`)
- **Symptom:** My loading screen shows up normally, but after adding Cinemachine it never appears, even though the panel is enabled.
- **Failure class:** ui_scaling
- **Root cause:** A Screen Space - Camera canvas is drawn only by its assigned camera. When a camera system changes which camera renders or how, a canvas tied to a camera that no longer draws the final view is never shown.
- **Fix:** Set the UI canvas Render Mode to Screen Space - Overlay so it draws over the final image no matter which camera is active. If the canvas must be in camera space, assign the camera that actually renders, and remember that Cinemachine drives the brain camera rather than the virtual cameras.
- **Signals:** loadingPanel; Screen Space - Overlay; Render Mode
- **Versions:** Unity with Cinemachine (2019 report).
- **Self-check (runtime):** Enable every UI panel in scenes that use Cinemachine or multiple cameras, and capture the screen. Pass when: Every enabled panel is visible on screen.
- **Concrete settings & micro-insights:**
  - Game Dev Stack Exchange question 173296 (Unity 2D, Cinemachine, accepted answer): a loading panel was enabled but not visible once Cinemachine was set up, while it showed with the main camera alone.
  - Accepted answer: switching the canvas panel back to Overlay mode made it visible.
  - Comment: the canvas was set to display only on the main camera; the suggestion was to target the active camera, or to use Overlay mode so the UI draws above everything no matter which camera renders.
- **Trade-off:** Overlay canvases ignore camera effects and perspective, which is usually fine for loading screens and HUD.
- **Sources:** [1](https://gamedev.stackexchange.com/q/173296)
- **Linked challenges:** `same_root_cause` `fm_ui_draw_order_places_content_behind`: Both hide UI because of how it is attached to the rendering camera or order.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Disabling the right-click menu in Phaser does not work when input uses a custom target, or blocks right-click on the whole page (`fm_phaser_disable_context_menu_ignores_input_target`)
- **Symptom:** Right-clicking in my web game still opens the browser menu, or right-click stops working everywhere on the page.
- **Failure class:** input_platform
- **Root cause:** A browser event handler only affects the element it is attached to. If the game listens on the page body while input comes from another element, the setting has no effect there.
- **Fix:** Update Phaser 3 to a version that disables the context menu on the input target instead of document.body (merged April 2022). On older versions, attach the contextmenu prevention to the same element used as the input target.
- **Signals:** disableContextMenu; input.mouse.target; contextmenu
- **Versions:** Phaser 3; fixed by merged PR 6070 (April 2022).
- **Self-check (runtime):** Right-click inside the game canvas and outside it on the page. Pass when: The browser menu does not open over the game, and still opens outside it.
- **Concrete settings & micro-insights:**
  - Phaser issue 6064 (fixed by merged PR 6070): disableContextMenu did not respect input.mouse.target.
  - Merged PR 6070: disable the context menu on the input target instead of document.body.
- **Trade-off:** Scoping the block to the input target keeps right-click available on the rest of the page.
- **Sources:** [1](https://github.com/phaserjs/phaser/issues/6064)
- **Evidence prior:** primary code or spec, validity 0.9, novelty 0.62.

### A PlayCanvas UI element added from code does not render until the entity or component is toggled (`fm_playcanvas_element_not_rendered_when_type_set_after_add`)
- **Symptom:** I create a UI image from code, but it doesn't show up until I turn the object off and on.
- **Failure class:** ui_scaling
- **Root cause:** Setup that runs when a component is enabled assumes its final configuration is already set. Changing the type afterwards skips that setup unless the change re-runs it.
- **Fix:** Update PlayCanvas to a version that initializes the element when its type changes after the component is enabled (merged December 2025). On older versions, set the element type before adding the entity to the hierarchy, or disable and re-enable the component after setting the type.
- **Signals:** Element Component not rendering; onEnable
- **Versions:** Fixed by merged PR 8290 (December 2025).
- **Self-check (runtime):** Create UI elements from code in the order used by the game and capture the screen. Pass when: Every created element renders without toggling it.
- **Concrete settings & micro-insights:**
  - PlayCanvas issue 1989 (fixed by merged PR 8290): an Element component set to Image did not render straight away; re-enabling the entity or component made it render.
  - Merged PR: when an entity is already in the hierarchy and an element is added and then set to image or text, onEnable runs during initialization while the type is still group, and is not called again when the type changes.
- **Trade-off:** Toggling the component works around the bug but can reset element state.
- **Sources:** [1](https://github.com/playcanvas/engine/issues/1989)
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### Wave 13 challenge nodes (5)

Merged from the Wave 13 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A full-screen overlay shader such as a CRT effect never affects the mouse cursor, because the operating system draws the cursor above everything the game renders (`fm_screen_overlay_shader_cannot_cover_os_cursor`)
- **Symptom:** My screen effect covers the whole game, but the mouse pointer stays sharp and unaffected.
- **Failure class:** ui_scaling
- **Root cause:** The operating system composites the hardware cursor after the application window, so in-game render order cannot place anything above it.
- **Fix:** No game layer can draw above the operating system cursor, even a CanvasLayer at the highest layer value. To apply the effect to the pointer, hide the system cursor without disabling it, draw a custom cursor sprite at the mouse position inside the game, and let the overlay shader process it. Ask the UI which cursor shape applies under the mouse (Godot Control.get_cursor_shape) so the drawn cursor still changes shape. A drawn cursor can feel slightly floaty; higher frame rates reduce that, and it can be a settings option.
- **Signals:** Rendering shader over cursor; get_cursor_shape
- **Versions:** Reported on Godot 4.8.
- **Self-check (runtime):** Capture the screen with the overlay shader enabled and the pointer over the game. Pass when: The visible cursor shows the overlay effect, and cursor shapes still change over interactive controls.
- **Concrete settings & micro-insights:**
  - Godot forum thread (Godot 4.8): a CRT shader on a CanvasLayer at layer 2147483647 rendered over everything except the OS cursor.
  - Accepted reply: nothing can render above the OS cursor, so the only option is to draw a custom cursor; query Control.get_cursor_shape at the mouse position and render that shape.
  - Another reply hid the cursor instead of disabling it and rendered its own at the same spot, keeping OS cursor behavior; the drawn cursor felt more floaty, less so at higher frame rates.
- **Trade-off:** A software cursor can receive the effect but adds a little perceived latency compared with the hardware cursor.
- **Sources:** [1](https://forum.godotengine.org/t/rendering-shader-over-cursor/148813)
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

### Bevy UI images that use a texture atlas with an offset show the wrong part of the atlas (`fm_bevy_ui_atlas_offset_scaled_by_layout_size`)
- **Symptom:** An icon in my UI shows the wrong slice of the sprite sheet.
- **Failure class:** ui_scaling
- **Root cause:** Atlas offsets are in texture pixels. Scaling them by the laid-out node size instead of the texture size shifts the sampled rectangle.
- **Fix:** When a UI image uses a texture atlas with an offset, the atlas rectangle must be scaled using the texture dimensions, not the layout size of the UI node. Update Bevy to a version that includes the fix, or avoid offsets in UI atlas images on affected versions.
- **Signals:** Texture atlases with offset
- **Versions:** Bevy 0.12.1; fixed by PR 13620, merged July 2024.
- **Self-check (runtime):** Render UI images that use atlas entries with offsets at several node sizes and compare with the expected atlas slices. Pass when: Each UI image shows its intended atlas slice at every node size.
- **Concrete settings & micro-insights:**
  - Bevy issue 11219 (Bevy 0.12.1): texture atlases with offset did not work properly in UI.
  - Fixed by merged PR 13620 (July 2024): scaling calculations use texture dimensions instead of layout dimensions.
- **Trade-off:** None beyond upgrading.
- **Sources:** [1](https://github.com/bevyengine/bevy/issues/11219)
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### Thin gaps appear between adjacent Bevy UI grid cells because UI coordinates are rounded before display scaling (`fm_bevy_ui_grid_pixel_gaps_from_early_rounding`)
- **Symptom:** Thin lines show between tiles or panels that should touch.
- **Failure class:** ui_scaling
- **Root cause:** Rounding in logical units and then scaling magnifies rounding differences between neighbours, so edges that should meet land on different pixels.
- **Fix:** Round UI coordinates only after they have been multiplied by the inverse scale factor. Rounding earlier leaves fractional differences that become gaps between neighbouring cells. Update Bevy to a version with the fix.
- **Signals:** Pixel gap between adjacent UI grid cells
- **Versions:** Bevy 0.11.2; fixed by PR 9784, merged September 2023.
- **Self-check (runtime):** Render a grid of adjacent UI cells at several window scale factors and scan for background-colored lines between cells. Pass when: No gaps appear between adjacent cells at any scale factor.
- **Concrete settings & micro-insights:**
  - Bevy issue 9754 (Bevy 11.2): a pixel gap appeared between adjacent UI grid cells.
  - Fixed by merged PR 9784 (September 2023): do not round UI coordinates until they have been multiplied by the inverse scale factor.
- **Trade-off:** None beyond upgrading.
- **Sources:** [1](https://github.com/bevyengine/bevy/issues/9754)
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### Bevy directional UI navigation moves focus to buttons hidden by a parent, because only each node's own visibility was checked (`fm_bevy_directional_navigation_includes_parent_hidden_nodes`)
- **Symptom:** Using a controller or arrow keys, the selection jumps to something I cannot see.
- **Failure class:** ui_scaling
- **Root cause:** Local visibility does not say whether an entity is actually drawn; inherited visibility does. Navigation that checks only local visibility includes invisible nodes.
- **Fix:** A node can be hidden because a parent is hidden while its own Visibility stays Inherited. Filter navigation candidates by InheritedVisibility, not only by Visibility, so nodes hidden through their parents are left out of the navigation graph. Update Bevy to a version with the fix.
- **Signals:** InheritedVisibility; auto_rebuild_ui_navigation_graph
- **Versions:** Fixed by PR 22123, merged December 2025.
- **Self-check (runtime):** Hide a menu panel through its parent and move focus with directional navigation through every reachable node. Pass when: Focus never lands on a node hidden by itself or by a parent.
- **Concrete settings & micro-insights:**
  - Bevy issue 21950: auto_rebuild_ui_navigation_graph filtered nodes by Visibility, so nodes hidden through parents stayed in the graph.
  - Fixed by merged PR 22123 (December 2025): also check InheritedVisibility, and ignore entities with Visibility::Inherited and InheritedVisibility::Hidden.
- **Trade-off:** None beyond upgrading.
- **Sources:** [1](https://github.com/bevyengine/bevy/issues/21950)
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### Bevy UI attached to a camera is positioned wrong after its target camera changes in a multi-camera scene (`fm_bevy_ui_target_camera_change_leaves_stale_layout`)
- **Symptom:** UI that follows the cursor jumps to the wrong place when it moves between camera views.
- **Failure class:** ui_scaling
- **Root cause:** UI layout is built under the camera that owns it. Changing the owner without removing the old layout leaves the node measured in the wrong camera tree.
- **Fix:** When the target camera of UI changes, the previous camera layout children must be cleaned up before layout is calculated again. Update Bevy to a version that clears those children and removes layout nodes for cameras that are removed.
- **Signals:** TargetCamera
- **Versions:** Bevy 0.13; fixed by PR 12268, merged March 2024.
- **Self-check (runtime):** Move UI from one camera viewport to another by changing its target camera and compare its position with the cursor. Pass when: UI stays positioned correctly after the target camera changes.
- **Concrete settings & micro-insights:**
  - Bevy issue 12255 (Bevy 0.13): updating TargetCamera while the cursor moved between viewports positioned UI incorrectly.
  - Fixed by merged PR 12268 (March 2024): cleans up children previously set whenever TargetCamera is updated, and cleans up camera layout nodes when cameras are removed.
- **Trade-off:** None beyond upgrading.
- **Sources:** [1](https://github.com/bevyengine/bevy/issues/12255)
- **Evidence prior:** primary code or spec, validity 0.92, novelty 0.62.

### Wave 14 challenge nodes (1)

Merged from the Wave 14 failure-class research streams (December 29, 2026). Each entry mirrors one failure-mode shard node; linked challenges include cross-domain edges, and links marked as hypotheses are untested.

### A Godot collision object never emits mouse_entered because input_pickable is off (`fm_godot_mouse_entered_silent_when_not_pickable`)
- **Symptom:** The mouse_entered signal is connected, but its handler never runs when the mouse moves over the object.
- **Failure class:** input_platform
- **Root cause:** Mouse hover signals on physics bodies depend on an opt-in picking flag; without it the body is skipped by mouse hit testing even though the signal exists and is connected.
- **Fix:** Collision objects only receive mouse events when picking is enabled. Turn on input_pickable on the CollisionObject2D or CollisionObject3D (for example the StaticBody2D) that owns the collision shape, then connect mouse_entered. Also make sure no Control node above it stops the mouse.
- **Signals:** mouse_entered; input_pickable; never running
- **Versions:** Reported on Godot 4.
- **Self-check (runtime):** Move the mouse over each object that should react to hover and log whether mouse_entered fires. Pass when: Every hover-enabled object emits mouse_entered when the mouse enters it.
- **Concrete settings & micro-insights:**
  - Godot forum thread: a StaticBody2D with an AnimatedSprite2D and a CollisionShape2D had mouse_entered connected, _process ran, but the mouse_entered handler never ran.
  - Solution reply: asked whether input_pickable was enabled for the static body.
- **Trade-off:** Enabling picking adds the object to mouse hit testing, which is usually cheap but matters for very large numbers of objects.
- **Sources:** [1](https://forum.godotengine.org/t/trouble-with-mouse-signals/148482)
- **Linked challenges:** `pairs_with` `fm_ui_blocked_by_noninteractive_overlay`: Both are cases where pointer events never reach the intended node.
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.66.

## Subdomain Synopses & Meta-Thoughts

Category-level synthesis written by the subdomain leads and domain stewards over the Wave 4 worker findings. Each synopsis explains the recurring mechanism behind a group of challenges; each meta-thought records the design principle or process lesson that follows. Hypotheses are labelled and remain untested until a playtest or field report confirms them.

### D11.1 Mobile touch ergonomics: virtual joysticks, multi-touch, OS edge gestures

**Nodes:** `ch_virtual_joystick_floating_vs_fixed`, `ch_virtual_joystick_deadzone_and_radius`, `ch_virtual_joystick_screen_size_scaling`, `ch_touch_control_visibility_feedback`, `ch_multitouch_track_by_id`, `ch_roblox_touch_drag_enters_gui`, `ch_godot_button_multitouch_limit`, `ch_godot_touch_mouse_emulation`, `ch_godot_android_two_finger_gesture_cancel`, `ch_ios_multitouch_backend_regression`, `ch_unity_onscreen_stick_device_switch`, `ch_android_back_gesture_edge_conflict`, `ch_android_predictive_back_handling`, `ch_ios_edge_gesture_deferral`

Touch-control bugs cluster into three mechanisms. (1) Stick geometry: shipped sticks separate a dead zone from a max-travel radius and rescale between them, but defaults differ by an order of magnitude in absolute terms: Godot Virtual-Joystick-Godot uses deadzone 10 px and clamp 75 px (about 13% of travel), Roblox DynamicThumbstick uses a 2 px dead zone and 50 px max-speed radius (4 px and 100 px when the smaller screen axis exceeds 500), Roblox classic Thumbstick uses 5% of radius, and Virtual-Joystick-DX uses 0.15 of radius. Mode names are not portable: 'Dynamic' in the Godot addon means the base jumps to the touch, while EnhancedOnScreenStick separates Floating (moves and stays) from Dynamic (moves and follows). Apple recommends a thumbstick that appears where the thumb lands, 44x44 pt minimum for frequent controls and 28x28 pt for secondary ones. (2) Touch identity: array indices and positions are unstable, so each control stores the ID of the touch that claimed it (Unity fingerId, Godot index, web identifier, Roblox InputObject identity). Roblox adds a trap: a touch that began elsewhere is sent to a GuiObject's InputBegan when dragged over it, so the Core-Scripts sticks ignore events whose UserInputState is not Begin. Godot Buttons see touch through single-pointer mouse emulation, so simultaneous button presses need TouchScreenButton; platform layers can also cancel touches (Godot 4.3 Android two-finger drags with pan/scale gestures; PPSSPP OpenGL on iOS 26.3). (3) OS edge gestures: Android back is an inward swipe from either side edge; exclusions are capped at 200 dp vertically and cannot cover bottom home gestures, while predictive back no longer supports intercepting KEYCODE_BACK. On iOS, deferral makes the first edge swipe go to the app, but Godot ships hide_home_indicator = true and suppress_ui_gesture = true, and the former disables the latter for the home indicator.

**Setup conditions:** Godot 4.2+ addon defaults; Roblox Core-Scripts master branch; Android 10+ gesture navigation; predictive back; iOS 11+ edge deferral; Godot iOS defaults; Unity Input System OnScreenStick with PlayerInput auto-switch.

**Disagreements:** Joystick dead zones: absolute 2 px (Roblox DynamicThumbstick) versus ~13-15% of radius (Godot addon, DX). Both are shipped defaults; choose per stick size rather than copying one value. Apple discourages deferring system gestures, while game engines expose it as a default-on option (Godot suppress_ui_gesture true).

**Open hypotheses:** Untested: expressing all joystick dead zones as a fraction of max radius plus a dp minimum would make defaults comparable across engines and screen densities.

**Meta-thought:** Most touch bugs are ownership bugs: which finger owns which control, which layer (app or OS) owns an edge swipe, and which event family (touch or emulated mouse) a control listens to. The reliable process was reading engine and platform source (Core-Scripts, addon .gd files, ProjectSettings defaults) for exact values, then issue threads for setup-specific failures. Defaults deserve suspicion: Godot's two iOS defaults conflict, and mouse-from-touch emulation is on by default. Test matrices should include simultaneous versus staggered multi-touch, both orientations, phone and tablet sizes around the 500 px breakpoint, and OS gesture navigation.

### D11.2 Layer and hit-test hygiene: GUI input swallowing and propagation

**Nodes:** `ch_roblox_gui_active_sink`, `ch_roblox_touch_mouse_sink_difference`, `ch_roblox_inputbegan_vs_processed`, `ch_godot_input_propagation_order`, `ch_godot_mouse_filter_pass_vs_ignore`, `ch_godot_mouse_filter_traverse_gap`, `ch_unity_ispointerover_touch_fingerid`, `ch_unity_ui_raycast_blockers`, `ch_unity_multiple_eventsystems`

Across Roblox, Godot and Unity the same question recurs: did the UI consume this pointer event, and which element got it? Each engine answers with a different default and a different notion of 'through'. Roblox Active sinks input to the 3D world, but an Active Frame or CanvasGroup did not block UI underneath on some desktop setups; staff recommended a fully transparent button overlay because buttons sink clicks, and later introduced InputSink (None, Activate, All), whose April 2026 rollout was rolled back after breaking mobile controls. Touch and mouse also differ: an Active child Frame blocked its parent button on touch but not on mouse. Godot's order is _input, GUI _gui_input, _shortcut_input, _unhandled_key_input, _unhandled_input, then object picking; Control.mouse_filter defaults to Stop, Pass bubbles only to parent controls, and Ignore skips the control. Parent Ignore does not affect children. Maintainers state mouse input always reaches a single control, so observing and passing through needs workarounds. Unity raycasts topmost first: later siblings and higher Sort Order win, and transparent images block while Raycast Target is on. IsPointerOverGameObject() without arguments checks the left mouse pointer (id -1), so touch needs fingerId or touchId; the Input System keeps a released touch valid for one frame and warns that calls inside InputAction callbacks read last frame's state; 2022.3.34 regressed the touch-id form.

**Setup conditions:** Roblox Active vs InputSink transition 2025-2026; Godot 4 Control mouse_filter; Unity legacy Input vs Input System UI module; Unity 2022.3.34.

**Disagreements:** Roblox staff acknowledged Active behaviour is broken but left it for compatibility; developers should not rely on Active to block underlying UI. Unity multiple EventSystems logs a warning while clicks still work, so the warning is diagnostic rather than fatal.

**Open hypotheses:** Untested: a cross-engine 'pointer ownership' debug overlay that prints the topmost hit and whether gameplay saw the event would catch most swallowing bugs before release.

**Meta-thought:** Input-swallowing bugs are usually default-ownership problems: a container that looks passive (default Stop, transparent Image with Raycast Target, Active frame) still owns the pointer, or a check written for the mouse pointer is reused for touch. The strongest evidence came from engine source (uGUI EventSystem.cs, InputSystemUIInputModule.cs, Control class docs) plus bug threads with staff replies. Test every overlay with mouse and touch separately, and log the topmost hit under the pointer before changing properties.

### D11.3 Text, localization and fonts: expansion, fallback and CJK size

**Nodes:** `ch_localization_text_expansion`, `ch_pseudolocalization_ui_test`, `ch_text_autosize_shrink_floor`, `ch_cjk_glyph_width_and_line_height`, `ch_cjk_font_fallback_tofu`, `ch_cjk_fallback_baseline_mismatch`, `ch_tmp_dynamic_atlas_capacity`, `ch_cjk_font_download_size`

The '~30% expansion' rule of thumb understates short strings. IBM figures republished by W3C give average expansion from English of 200-300% for up to 10 characters, 180-200% for 11-20, and 130% above 70; Microsoft's pseudo-localization heuristic for English is +40%, with extreme cases of 200-400%. German, Dutch and Finnish compounds may not wrap in narrow buttons. CJK text can be shorter in characters yet wider, and Thai, Arabic, Devanagari and CJK often need taller lines. Auto-shrink helps only with a readable floor: Roblox UITextSizeConstraint defaults MinTextSize to 1 px. For fonts, tofu appears when no fallback has the glyph, but editors can hide it: Unity 6.7+ fills missing characters from OS fonts, and Godot uses system fonts as fallbacks, unreliably on Android. TMP dynamic atlases hold about 100 Chinese characters at default settings, and a 4096x4096 atlas for 4,808 common characters costs about 16 MB of memory. Download size: measured Noto Sans CJK variable files are about 32.7 MB (pan-CJK OTC) and 30.8 MB (Japanese language-specific) versus 8.1 MB (JP subset), 8.7 MB (KR subset) and 15.1 MB (SC subset); build-time subsetting to used characters goes further. Fallback fonts can also mismatch baselines, fixed in one shipped game by rewriting font metrics.

**Setup conditions:** English source strings; Unity TextMeshPro dynamic atlas; Unity 6.7 OS font fallback; Godot 4 font fallbacks and system fonts.

**Disagreements:** 30% (common rule of thumb) vs 40% (Microsoft pseudo-localization) vs length-dependent 130-300% (IBM/W3C). The length-dependent table is the stronger guide for short HUD labels.

**Open hypotheses:** Untested: combining pseudo-localization (+40% with CJK padding) with automated screenshot diffs at phone width would catch both overflow and tofu in one pass.

**Meta-thought:** Text bugs come from measuring the wrong thing: character counts instead of rendered width and line height, a single expansion percentage instead of one by source length, and editor rendering instead of device rendering. The best evidence was standards guidance (W3C, Microsoft) for expansion and direct byte measurements plus practitioner write-ups for fonts. Pseudo-localization with other-script padding tests expansion and glyph coverage together.

### D11 domain synopsis

D11 Wave 4 findings share one theme: input and text are routed by defaults that are easy to misread. Touch controls must claim touches by stable ID and reject drags that began elsewhere; OS edge gestures own screen edges unless excluded or deferred within platform limits (Android 200 dp exclusion cap, iOS two-swipe deferral that Godot's hide_home_indicator default disables); UI containers own pointers unless explicitly set to ignore (Godot Stop default, Unity Raycast Target, Roblox Active/InputSink quirks); and localized text grows most when the source is short (200-300% under 10 characters), while CJK support trades tofu risk against multi-megabyte font files.

**Meta-thought:** Treat UI/input as an ownership graph across OS, engine GUI, and gameplay layers, and verify ownership on each platform and input medium. Source code and default values settled most disputes; bug threads supplied setup-specific triggers (device, backend, version).

### Wave 7 UI layout and scaling failures (ui_scaling)

**Nodes:** `fm_ui_container_disabled_or_not_delivered`, `fm_ui_draw_order_places_content_behind`, `fm_ui_blocked_by_noninteractive_overlay`, `fm_ui_element_outside_input_root`, `fm_world_space_ui_clickable_when_occluded`, `fm_ui_anchored_to_design_resolution_clips`, `fm_clipping_silently_disabled_by_rotation`, `fm_mobile_keyboard_shifts_game_layout`, `fm_menu_focus_not_restored_after_close`, `fm_roblox_stroke_thickness_fixed_pixels`, `fm_roblox_automaticsize_treated_as_exact_size`

Invisible, unclickable, clipped and unfocused UI usually fails silently. Recurring principles: a container that is disabled, undelivered or drawn behind something hides its children; hit testing follows draw order and coordinate space, so an overlay, a missing input root or a CSS transform moves or swallows clicks; layouts authored for one design size clip unless anchored; focus is state that must be assigned and restored.

**Meta-thought:** The checks that catch most of these: a runtime visibility and draw-order audit after each show, a hit-test probe at each interactive element's centre across resolutions, an aspect-ratio screenshot matrix, and a focus check after every menu close path.

### Wave 7 Input and platform controls failures (input_platform)

**Nodes:** `fm_pointer_hit_area_offset_by_coordinate_space`, `fm_action_missing_binding_for_device`, `fm_browser_gesture_cancels_touch_input`, `fm_embedded_game_keyboard_focus_missing`, `fm_held_input_stuck_after_focus_loss`, `fm_typing_in_text_field_triggers_gameplay`, `fm_queued_input_replayed_after_app_resume`

Platform input failures come from events that never arrive or arrive late: a device with no binding, a browser that claims the gesture, an embedded frame without keyboard focus, a key release lost on blur, and queued touches replayed on resume. Device-switch flicker is the same noisy-inference problem already recorded for glyph switching, now extended with Roblox PreferredInput and the Unity unactuated-control rule.

**Meta-thought:** The checks that catch most of these: per-device input smoke tests, a blur-and-return held-state check, and a mobile browser drag that asserts the page does not scroll.

### Wave 8 UI layout and scaling failures (ui_scaling)

**Nodes:** `fm_handler_registered_repeatedly`, `fm_control_itself_ignores_pointer`, `fm_ui_hit_test_gated_by_render_or_pointer_state`, `fm_touch_compat_mouse_click_hits_revealed_control`, `fm_canvas_text_rasterized_then_scaled_blurs`, `fm_layout_changed_during_layout_pass_stale`, `fm_scroll_content_pivot_offsets_content`

Beyond overlays and anchors, silent UI failures come from the control's own input flags, from hit testing that depends on cameras, masks and pointer lock, from handlers registered repeatedly, from touch being mirrored as mouse events, from safe-area insets that are zero or stale, and from fonts or raster resolution that differ by platform. Roblox InputSink is now a rollout-gated successor to Active.

**Meta-thought:** A static audit of each control's input flags, handler registration sites, font coverage and safe-area setup, followed by a one-click count and a touch-then-mouse replay, catches most of these without asking the creator.

### Wave 8 Input and platform controls failures (input_platform)

**Nodes:** `fm_html_overlay_canvas_covers_engine_gui`, `fm_touch_just_pressed_missed_in_physics_step`, `fm_xr_pose_action_name_mismatch`, `fm_xr_input_read_through_flat_input_api`, `fm_xr_input_source_kind_lacks_expected_pose_or_axis`, `fm_webxr_runtime_missing_session_feature_list`, `fm_webxr_pointer_release_emitted_twice`, `fm_gamepad_support_disabled_or_undetected_until_press`, `fm_controller_face_button_labels_swapped`, `fm_focus_moves_without_visible_focus_style`, `fm_mobile_orientation_locked_to_one_direction`, `fm_web_canvas_not_resized_after_orientation_change`

Platform input fails when the device or input source is a different kind than the code expects: XR actions live outside the flat input map, pose actions are matched by name, hands lack grip poses, browser gamepads are opt-in and hidden until a button press, and separate DOM canvases take touches meant for engine GUI. Orientation settings and stale resize reports break mobile targets.

**Meta-thought:** Per-platform readiness checks (gamepad enabled, XR action map and pose names, input source kind, orientation setting, rotation resize) plus a mobile emulation pass catch most of these.

### Wave 9 Input and platform controls failures (input_platform)

**Nodes:** `fm_nested_scroll_or_parent_drag_swallows_drag`, `fm_pointer_cancel_not_treated_as_release`, `fm_camera_mode_changes_mouse_look_behavior`, `fm_sticky_grab_blocks_normal_release`, `fm_manual_physics_simulation_skips_grab_overlap_update`

New input failures this wave come from ownership and lifecycle gaps rather than missing bindings. A drag is taken by whichever scroll container acts first unless ownership is decided from the initial direction or the pointer is captured. A touch can end with a cancel instead of a release, and Unity UI can drop the up event after focus loss, so held or owned controls stay stuck; the Unity fix reads the real device state while held. Roblox CameraMode couples perspective with mouse-look, so a wrong perspective also changes controls. VR grabs fail when a sticky hold overrides the release gesture, or when manual physics simulation leaves the grab overlap map stale.

**Meta-thought:** Three checks catch most of these: a gesture matrix that drives drags on both axes with mouse and touch inside nested scroll containers; a release-path matrix that ends every hold, drag and grab by release, cancel, focus loss and resume and asserts nothing stays held and the next press works; and a settings check that compares camera mode, grab stickiness and physics auto-simulation with the intended behaviour.

### Wave 9 Script errors and silent non-execution failures (script_errors)

**Nodes:** `fm_localized_key_without_message_shows_key`, `fm_localized_placeholder_left_unfilled`

Localized text shows its key when a lookup finds no message and the engine returns the key or a diagnostic string; in Roblox the same miss throws. Placeholders stay visible when text goes through a path that does not substitute values, such as a plural key bound to a PlayCanvas text element, getPluralText without replacement, or a Unity formatting error action that keeps tokens. Plural form counts that do not match the language's rules also raise formatting errors.

**Meta-thought:** A locale sweep that switches every shipped locale, visits every screen, drives counters through 0, 1, 2 and many, and flags labels equal to a key, containing 'No translation found', or containing braces, plus subscriptions to missing-translation and formatting-failure events.

### Wave 10 Input and platform controls failures (input_platform)

**Nodes:** 

No new resume-input node was added. The browser job for input after mobile resume found no exact match. The lead list names cancel and focus-loss cases, but the lead text does not describe a confirmed fix for queued input replayed after resume on Unity, Unreal or Roblox.

**Meta-thought:** A resume-cycle test that backgrounds the app while a touch is held, releases or cancels it while away, and checks that nothing stays held and no burst of old presses fires after return.

### Wave 11 Input and platform controls failures (input_platform)

**Nodes:** `fm_unity_touch_fingerid_assumed_zero_after_resume`

Touch code that treats fingerId as a slot number breaks when ids do not start at 0, and Android can keep ids from before an app sleep locked, so the first touch after resume carries a different id.

**Meta-thought:** Resume tests on a device catch this: background the app, return, and tap every touch control.

### Wave 12 UI layout and scaling failures (ui_scaling)

**Nodes:** `fm_unity_canvas_camera_mode_hidden_by_cinemachine`

A camera-space canvas is drawn only by its assigned camera, so Cinemachine or multi-camera setups can hide loading screens; Overlay mode draws above any camera.

**Meta-thought:** Enable every panel in Cinemachine scenes and capture the screen.

### Wave 12 UI layout and scaling failures (ui_scaling)

**Nodes:** `fm_playcanvas_element_not_rendered_when_type_set_after_add`

UI created from code can skip setup when its type is set after enabling.

**Meta-thought:** Create UI elements from code in game order and capture the screen.

### Wave 12 Input and platform controls failures (input_platform)

**Nodes:** `fm_phaser_disable_context_menu_ignores_input_target`

Browser input settings only affect the element they are attached to.

**Meta-thought:** Right-click inside and outside the game canvas.

### Wave 13 UI layout and scaling failures (ui_scaling)

**Nodes:** `fm_screen_overlay_shader_cannot_cover_os_cursor`

A screen overlay shader cannot cover the operating-system cursor.

**Meta-thought:** Run the self-check on each node: reproduce the failure, apply the fix, and confirm the pass condition.

### Wave 13 UI layout and scaling failures (ui_scaling)

**Nodes:** `fm_bevy_ui_atlas_offset_scaled_by_layout_size`, `fm_bevy_ui_grid_pixel_gaps_from_early_rounding`, `fm_bevy_directional_navigation_includes_parent_hidden_nodes`

Bevy UI bugs come from scaling atlas offsets by layout size, rounding before display scale, and treating parent-hidden nodes as visible.

**Meta-thought:** Run the self-check on each node: reproduce the failure, apply the fix, and confirm the pass condition.

### Wave 13 UI layout and scaling failures (ui_scaling)

**Nodes:** `fm_bevy_ui_target_camera_change_leaves_stale_layout`

Changing a UI target camera without clearing the old layout places UI in the wrong view.

**Meta-thought:** Run the self-check on each node: reproduce the failure, apply the fix, and confirm the pass condition.

### Wave 14 Input and platform controls failures (input_platform)

**Nodes:** `fm_godot_mouse_entered_silent_when_not_pickable`

Mouse hover signals on Godot collision objects need input_pickable.

**Meta-thought:** Run the self-check on each node: reproduce the failure, apply the fix, and confirm the pass condition.

### Wave 46 domain synopsis: D11

D11: UI and input can ignore focus, layout, same-frame scrolling, text signals, distance steps, disconnected devices, missing event cameras or unstable joypad order.

**Domain meta-thought (steward-D11):** Set initial focus, let containers own layout, wait a frame before scrolling to new children, and check device validity and event cameras before reading input.

### Wave 46: Focus, containers, scrolling and spectator UI (syn_D11_2_w46)

*D11.2 UI Layers, Focus, Hit-Test & Navigation Hygiene; synthesized for lead-D11-2 and steward-D11.*

UI layout and focus can ignore commands that arrive at the wrong time or target. Godot keyboard and controller navigation needs a control focused by code at scene start. Container children give up their own positioning. ScrollContainer.ensure_control_visible() does not work on a node added in the same frame. A Godot OpenXR composition layer is presented by the runtime, so its UI is visible in the headset but not in a desktop spectator view.

**Setup conditions:** godot (4.8 docs).

**Nodes:** `ch_godot_keyboard_navigation_needs_initial_focus`, `ch_godot_container_child_manual_position_ignored`, `ch_godot_scrollcontainer_ensure_control_visible_same_frame`, `ch_godot_openxr_composition_layer_ui_missing_from_spectator_view`.

**Backlog assignments:** `D11.2-014`.

**Meta-thought:** Set initial focus, let containers own child positions, wait a frame before scrolling to a new child, and decide whether spectator viewers must see headset UI.

**Hypotheses:** 

### Wave 46: Text and billboard updates that do not notify listeners (syn_D11_3_w46)

*D11.3 HUD Stress, Layout, Text & Localization; synthesized for lead-D11-3 and steward-D11.*

Some UI text and distance properties change without the signal a script expects. Assigning Godot LineEdit.text does not emit text_changed. RichTextLabel.append_text() cannot close a tag opened in a previous append_text() call. Roblox BillboardGui.CurrentDistance does not fire a changed event unless DistanceStep is greater than 0.

**Setup conditions:** godot (4.8 docs), roblox (creator-docs 5ed90bf).

**Nodes:** `ch_godot_lineedit_text_assignment_does_not_emit_text_changed`, `ch_godot_richtextlabel_append_text_cannot_close_previous_tag`, `ch_roblox_billboardgui_currentdistance_changed_needs_distancestep`.

**Backlog assignments:** `D11.3-014`.

**Meta-thought:** Invoke the dependent update after setting text from code, close BBCode tags in the same append or through the text property, and set DistanceStep before listening for CurrentDistance changes.

**Hypotheses:** 

### Wave 46: Controller validity, event cameras and joypad order (syn_D11_5_w46)

*D11.5 Controller, Glyphs, Device Switching & Haptics; synthesized for lead-D11-5 and steward-D11.*

Input devices and pointer routing can become invalid or unavailable. A retained Unity XR InputDevice can disconnect, so isValid should be checked each frame. Unity world-space UI Toolkit disables screen-based events when no event camera is available. Godot does not keep joypad connection order across restarts, so device indexes are not stable player slots.

**Setup conditions:** godot (4.8 docs), unity (6000.7 manual).

**Nodes:** `ch_unity_xr_inputdevice_used_after_disconnect`, `ch_unity_world_space_ui_screen_events_disabled_without_event_camera`, `ch_godot_joypad_device_order_not_stable_across_restarts`.

**Backlog assignments:** `D11.5-011`.

**Meta-thought:** Check device validity, keep an event camera for world-space UI, and assign players without relying on joypad index order.

**Hypotheses:** 

### Wave 46 cross-domain links

- `ch_godot_openxr_composition_layer_ui_missing_from_spectator_view` (D11) **pairs_with** `fm_webxr_spectator_mirror_needs_antialias_false_for_different_resolutions` (D08): Both concern what a desktop spectator sees of a VR view.
- `ch_godot_openxr_composition_layer_ui_missing_from_spectator_view` (D11) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_unity_xr_inputdevice_used_after_disconnect` (D11) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.
- `ch_unity_world_space_ui_screen_events_disabled_without_event_camera` (D11) **pairs_with** `engine_vr_xr_pack` (D18): VR guidance for this challenge.

### Wave 51 domain synopsis: D11

**Roblox interface layout and player preferences (syn_D11_roblox_w51):** Roblox interface problems arise when code values differ from editor values or when layout ignores player preferences and camera conditions. Test irregular sizes, player-entered text, and both hands in VR.

**Nodes:** `ch_roblox51_nine_slice_editor_offsets_copied_as_coordinates`, `ch_roblox51_scrollbar_covers_list_controls`, `ch_roblox51_rich_text_player_input_interpreted_as_markup`, `ch_roblox51_text_stroke_tween_flicker`, `ch_roblox51_preferred_transparency_compounds`, `ch_roblox51_proximity_prompt_hidden_by_camera_obstruction`, `ch_roblox51_vr_laser_pointer_hidden_or_single_handed`, `ch_roblox51_vr_navigation_request_not_handled`

**VR and WebXR input depends on device and tracking state (syn_D11_vr_w51):** Hand, controller, and haptic input change with the active device and runtime. Check capabilities, distinguish cancelled actions from completed ones, and test switching or disconnecting devices.

**Nodes:** `ch_openxr_menu_action_set_priority_resets`, `ch_openxr_hand_and_controller_simultaneous_tracking_paused`, `ch_openxr_controller_hand_fist_gesture`, `ch_openxr_dpad_binding_diagonal_double_actions`, `ch_openxr_pcm_haptics_cut_off`, `ch_webxr51_cancelled_selection_fires_charged_action`, `ch_webxr51_angular_velocity_null_when_position_emulated`

**Browser gamepads and pointer lock (syn_D11_web_w51):** Browser input changes when controllers disconnect or the browser captures the pointer. Read current input and respond to changes in pointer-lock state.

**Nodes:** `ch_web51_gamepad_snapshot_null_slots`, `ch_web51_pointer_lock_hover_events_stop`

**Wave 51 cross-domain links:**

- `ch_web51_pointer_lock_hover_events_stop` (D11) **pairs_with** `ch_web_pointer_lock_rejected_after_escape_cooldown` (D06): Both concern pointer lock changing which mouse events the game receives.

### Wave 55 domain synopsis: D11

**Roblox UIDragDetector enum parity, Godot XR Tools 2D-in-3D multitouch deduplication, and A-Frame keyboard shortcut setup fix subtle cross-platform input regressions. (syn_D11_roblox_xr_ui_w55)**

**Nodes:** `ch_roblox55_uidragdetector_dragrelativity_vs_dragspace_enum`, `ch_godotxr55_2d_viewport_in_3d_double_button_press_godot47`, `ch_aframe55_screenshot_component_keyboard_shortcuts_unbound`

**Babylon.js GUI, Three.js OrbitControls, Phaser MouseManager, and PixiJS v8.24.0 resolve percentage/grid rounding, listener leaks, touch lockups, and overlay hit-testing traps. (syn_D11_web_gui_input_w55)**

**Nodes:** `ch_babylon55_gui_percentage_readback_float_noise`, `ch_babylon55_gui_grid_rounded_rows_overflow_container`, `ch_babylon55_adt_dispose_leaks_window_clipboard_listeners`, `ch_babylon55_gui_slider_step_snapping_drifts_from_minimum`, `ch_threejs55_orbitcontrols_touch_state_stuck_when_one_finger_disabled`, `ch_threejs55_orbitcontrols_disconnect_leaks_keyup_listener`, `ch_phaser55_mousemanager_stop_listeners_leaks_wheel_handler`, `ch_pixijs55_passive_overlay_blocks_hit_testing_under_interactive_parent`

**Godot 4.8-stable+ fixes AccessKit SplitContainer dragging, Windows/X11 IME popup focus, and SpinBox Tab navigation; Bevy clarifies InteractionDisabled focus and hover semantics. (syn_D11_godot_bevy_a11y_w55)**

**Nodes:** `ch_godot55_spinbox_breaks_tab_keyboard_focus_navigation`, `ch_godot55_splitcontainer_dragger_broken_when_accessibility_active`, `ch_godot55_windows_ime_fails_on_non_focusable_popups`, `ch_godot55_x11_nested_popup_ime_blocks_parent_popup_clicks`, `ch_bevy55_interaction_disabled_still_allows_hover_and_focus`

### Cross-domain links

Typed edges that connect this domain to other domains after the Wave 4 merge. Hypothesis links are untested.

- `ch_android_predictive_back_handling` (D11) **pairs_with** `ch_play_target_api_billing_deadlines` (D16): Target API upgrades can change back behaviour (D16).
- `ch_cjk_fallback_baseline_mismatch` (D11) **requires** `ch_ofl_reserved_font_name` (D15): Modifying an OFL font's metrics may require renaming it (D15).
- `ch_cjk_font_download_size` (D11) **pairs_with** `ch_mobile_asset_delivery` (D16): Language packs can be delivered on demand (D16).
- `ch_controller_aim_assist_mechanisms` (D03) **pairs_with** `ch_input_accessibility_options` (D11): Assist strength is also an accessibility option.
- `ch_godot_android_back_quit_notification` (D05) **pairs_with** `ch_android_predictive_back_handling` (D11): Hypothesis, untested (D11): Android back handling.
- `ch_godot_input_propagation_order` (D11) **pairs_with** `ch_godot_pause_timer_default` (D05): Pause menus combine input handling with pause behaviour (D05).
- `ch_godot_mouse_filter_pass_vs_ignore` (D11) **fails_via** `fm_swallowed_taps_overlay` (router): Default Stop on overlays swallows taps.
- `ch_levelup_choice_pause_semantics` (D03) **pairs_with** `ch_gamepad_menu_focus` (D11): Choice screens need an initial gamepad focus.
- `ch_reduced_motion_flash_options` (D10) **pairs_with** `ch_input_accessibility_options` (D11): Accessibility settings belong in one menu.
- `ch_roblox_gui_active_sink` (D11) **fails_via** `fm_swallowed_taps_overlay` (router): Overlay hit-testing mistakes either leak clicks through or swallow them.
- `ch_roblox_touch_mouse_sink_difference` (D11) **pairs_with** `ch_mobile_agent_emulator_feedback_loop` (D17): Device emulator checks catch touch-only UI bugs (D17).
- `ch_tmp_dynamic_atlas_capacity` (D11) **pairs_with** `ch_roblox_mobile_memory_oom` (D13): Large font atlases add to mobile memory (D13).
- `ch_unity_ui_raycast_blockers` (D11) **fails_via** `fm_swallowed_taps_overlay` (router): Invisible raycast targets swallow clicks.
- `ch_virtual_joystick_screen_size_scaling` (D11) **pairs_with** `ch_hand_ui_target_sizing` (D18): Same minimum-target idea on touch screens and in VR (D18).
- `res_virtual_joystick_godot` (router) **solves** `ch_virtual_joystick_floating_vs_fixed` (D11): Godot joystick with Fixed, Dynamic and Following modes.
- `fm_action_missing_binding_for_device` (D11) **pairs_with** `ch_roblox_tutorial_actions_mobile_gamepad` (D02): Roblox tutorial actions missing on phone or controller.
- `fm_client_script_error_leaves_default_gui` (D11) **same_root_cause** `fm_roblox_server_boot_crash_wrong_spawn_no_hud` (D14): A startup error silently stops later setup.
- `fm_godot_portrait_landscape_stretch_scale_mismatch` (D11) **pairs_with** `ch_pixel_art_non_integer_window_scale` (D08): Stretch scaling.
- `fm_pointer_hit_area_offset_by_coordinate_space` (D11) **pairs_with** `ch_pixel_art_non_integer_window_scale` (D08): Displayed size differs from internal size.
- `fm_queued_input_replayed_after_app_resume` (D11) **pairs_with** `ch_mobile_suspend_save_lifecycle` (D05): Suspend and resume lifecycle.
- `fm_roblox_proximityprompt_not_clickable_on_desktop` (D11) **pairs_with** `ch_roblox_tutorial_actions_mobile_gamepad` (D02): Prompt actions across devices.
- `fm_roblox_viewportframe_blank_outside_playergui` (D11) **pairs_with** `fm_roblox_surfacegui_faces_away_from_players` (D07): SurfaceGui placement and facing.
- `fm_ui_blocked_by_noninteractive_overlay` (D11) **same_root_cause** `ch_tutorial_overlay_blocks_target_input` (D02): Tutorial overlays swallow the target click.
- `fm_ui_container_disabled_or_not_delivered` (D11) **pairs_with** `ch_roblox_starter_script_respawn_lifecycle` (D05): Respawn re-clones UI and restarts client scripts.
- `fm_ui_container_disabled_or_not_delivered` (D11) **same_root_cause** `ch_roblox_ui_missing_until_character_loads` (D02): Roblox-specific case where StarterGui is not cloned until the character loads.
- `fm_automated_action_reports_success_without_effect` (D17) **same_root_cause** `fm_ui_blocked_by_noninteractive_overlay` (D11): A covered button is the underlying UI cause.
- `fm_handler_registered_repeatedly` (D11) **same_root_cause** `ch_godot_retry_duplicate_signal_connections` (D02): Repeated registration runs one handler several times per event.
- `fm_handler_registered_repeatedly` (D11) **pairs_with** `fm_same_sound_triggered_by_multiple_instances_doubles` (D10): One event producing repeated reactions from duplicate handlers or instances.
- `fm_handler_registered_repeatedly` (D11) **same_root_cause** `fm_scene_restart_duplicates_long_lived_listeners` (D05): Both multiply handlers by registering again; that node is about scene restarts on long-lived emitters.
- `fm_menu_button_inherits_paused_processing` (D02) **pairs_with** `fm_control_itself_ignores_pointer` (D11): A dead button may be paused rather than ignoring pointer input.
- `fm_menu_button_inherits_paused_processing` (D02) **same_root_cause** `fm_ui_blocked_by_noninteractive_overlay` (D11): The other reason a shown button does nothing: another Control takes the click.
- `fm_menu_button_inherits_paused_processing` (D02) **pairs_with** `fm_ui_hit_test_gated_by_render_or_pointer_state` (D11): Check pause state when a visible control receives no input.
- `fm_overlap_callback_repeats_while_touching` (D06) **pairs_with** `fm_handler_registered_repeatedly` (D11): Repeated actions need a once or guard flag.
- `fm_restart_keeps_state_outside_restarted_scope` (D05) **pairs_with** `fm_held_input_stuck_after_focus_loss` (D11): Held input state can also be lost or carried wrongly across a restart.
- `fm_touch_just_pressed_missed_in_physics_step` (D11) **same_root_cause** `ch_fixed_timestep_input` (D05): Input edges sampled on a different cadence than the simulation.
- `fm_touch_just_pressed_missed_in_physics_step` (D11) **same_root_cause** `fm_unity_input_pressed_checked_in_wrong_update_phase` (D05): Same edge-versus-update-phase mechanism.
- `fm_web_canvas_not_resized_after_orientation_change` (D01) **same_root_cause** `fm_godot_portrait_landscape_stretch_scale_mismatch` (D11): Orientation changes that leave scaling wrong.
- `fm_preferred_text_size_ignored_or_capped_by_text_settings` (D11) **pairs_with** `ch_reduced_motion_flash_options` (D10): Roblox GuiService exposes the text size, reduced motion and transparency preferences together.
- `fm_monogame_android_fullscreen_leaves_cutout_gap` (D18) **same_root_cause** `ch_mobile_cutout_safe_area` (D11): Both concern display cutouts on mobile.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_hud_mobile`, `qr_genre_defaults` (Triggers B & C).
- **Detailed References:** [GENRE_UX_CONVENTIONS.md](../../engines/roblox/GENRE_UX_CONVENTIONS.md) · [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [AI_SKILLS_AND_KNOWLEDGE.md](../../engines/roblox/AI_SKILLS_AND_KNOWLEDGE.md)
- **Challenge Nodes:** `ch_gamepad_menu_focus`, `ch_subtitle_caption_readability`, `ch_ui_contrast_color_cues`, `ch_input_accessibility_options`, `ch_mobile_cutout_safe_area` (look up with `scripts/qr.py --id` or `--neighbors`).

### Wave 15 challenge nodes (2)

Merged from the Wave 15 research streams (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Babylon.js GPU picking returns the wrong object on some mobile devices** (`fm_babylon_gpupicker_mediump_int_bitshift_wrong_id`; engine babylon; platforms web, mobile; code type js_ts; game types any)
  - Symptom: Tapping or clicking to pick an object selects the wrong object or nothing on some phones, while desktop picking works.
  - Fix: The WebGL2 GLSL picking shader encoded the 24-bit picking ID with integer bit shifts without requesting high-precision integers. On devices whose fragment mediump int has lower precision, the encoded ID is wrong. Upgrade to a Babylon.js version that adds "precision highp int;" to the GPUPicker GLSL fragment shader, or add that precision qualifier to a custom picking shader. Test picking on a real mobile device, not only desktop.
  - Root cause: Default integer precision in fragment shaders is device-dependent, so packing IDs with bit shifts can silently produce wrong values on devices with lower mediump precision.
  - Self-check (runtime): On a mobile browser, pick several known objects with GPU picking and compare the returned IDs with the expected objects. Pass when: Every pick returns the object under the pointer.
  - Sources: https://forum.babylonjs.com/t/bitshift-in-glsl-picker-fragment-shader-assumes-32-bit-of-mediump-int-on-device/63503
- **A triangular or irregular Godot button reacts to clicks in its whole rectangular area** (`ch_godot_control_non_rectangular_click_area_has_point`; engine godot; platforms web, pc, mobile; code type gdscript; game types any)
  - Symptom: My triangular buttons are Controls, and clicking the empty corner of the rectangle still presses the button.
  - Fix: Override Control._has_point(point) and return whether the point is inside the real shape, for example with Geometry2D.is_point_in_polygon(point, triangle_points). Alternatives: use a TextureButton with a click mask bitmap, or use an Area2D with a polygon collision shape for input.
  - Root cause: Controls hit-test their bounding rectangle by default, so non-rectangular visuals need a custom hit test.
  - Self-check (runtime): Send clicks to the corners of the control outside the visible shape and to points inside it. Pass when: Only points inside the visible shape activate the control.
  - Sources: https://forum.godotengine.org/t/handle-gui-input-for-only-part-of-a-controls-area/147700

### Wave 16 challenge nodes (9)

Merged from verified local-triage drafts (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Cocos Creator node position read in start() is the pre-alignment value** (`fm_cocos_widget_position_read_before_alignment`; engine cocos; platforms web, pc, mobile; code type js_ts; game types any)
  - Symptom: Reading a node's position in start() returns the position from before its Widget alignment.
  - Fix: Call updateAlignment on the Widget before reading the node's position.
  - Root cause: Layout components apply their alignment at their own point in the frame, so reading transforms earlier returns stale values.
  - Self-check (runtime): Read the node position at startup on two screen sizes and compare it with the position one frame later. Pass when: Both readings match.
  - Sources: https://forum.cocos.org/t/creator-widget/75928
- **Cocos Creator 3.7 Android crashes in SystemWindow::getViewSize during touch input** (`fm_cocos_getviewsize_crash_on_queued_touch_after_surface_destroyed`; engine cocos; platforms mobile; code type js_ts; game types any)
  - Symptom: Live Android builds report frequent crashes in cc::SystemWindow::getViewSize after upgrading to Cocos Creator 3.7.
  - Fix: The reporter changed touch-input.ts and mouse-input.ts to read screenAdapter.windowSize, as 3.5.2 did, and the crashes stopped in production.
  - Root cause: Querying a native window handle on every input event can hit a dangling handle when the surface was destroyed while input events were still queued.
  - Self-check (runtime): Bind a long-running callback to a button, tap repeatedly, and destroy the surface before the queued events finish. Pass when: The app does not crash.
  - Sources: https://forum.cocos.org/t/topic/153368
- **Cocos Creator WeChat mini game shows a black gap between the first screen and the game** (`fm_cocos_minigame_black_gap_after_first_screen`; engine cocos; platforms mobile; code type js_ts; game types any)
  - Symptom: A WeChat mini game goes black briefly between the launch image and the start of the game.
  - Fix: In the startup scripts, replace firstScreen.end().then(() => application.start()) with firstScreen.end().then(application.start()), disable SCISSOR_TEST, CULL_FACE and DEPTH_TEST at the start of draw(), and enable them again at the start of end().
  - Root cause: The engine clears the launch image during initialization, before built-in assets and the launch scene have finished loading.
  - Self-check (runtime): Record the launch of the mini game and inspect the frames between the splash and the first scene. Pass when: No black frames appear.
  - Sources: https://forum.cocos.org/t/topic/148820
- **Accelerometer-controlled movement is choppy on Android** (`fm_android_accelerometer_choppy_with_normal_sensor_delay`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: Tilt-controlled movement stays choppy even with a smoothing filter.
  - Fix: Register the accelerometer listener with SensorManager.SENSOR_DELAY_GAME and apply a low-pass filter to the readings.
  - Root cause: A sensor sampled at a slow default rate delivers too few updates for smooth game input.
  - Self-check (measure): Log the interval between sensor events during play. Pass when: Events arrive at the game sampling rate and movement looks smooth.
  - Sources: https://gamedev.stackexchange.com/q/73087
- **Android view animation is clipped by its parent layout** (`fm_android_view_animation_clipped_by_parent_layout`; engine android; platforms mobile; code type none; game types puzzle)
  - Symptom: A translate animation on a board tile is cut off at the tile's bounds.
  - Fix: Set android:clipChildren="false" on every parent layout that contains the animated view.
  - Root cause: Parent layouts clip children to their own bounds by default, so animated movement outside those bounds is hidden.
  - Self-check (runtime): Play the animation and capture a mid-animation frame. Pass when: The whole animated view is visible.
  - Sources: https://gamedev.stackexchange.com/q/81364
- **Touch areas in a custom-rendered Android UI are the wrong size on other devices** (`fm_android_touch_areas_not_scaled_by_density`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: Touch regions designed in pixels do not fit devices with different screen densities.
  - Fix: Design touch areas at 160 dpi and scale them by DisplayMetrics.density on the target device.
  - Root cause: Touch events arrive in raw pixels, so fixed pixel regions change physical size with screen density.
  - Self-check (runtime): Run on emulators with different densities and check each touch target's physical size. Pass when: Targets keep the same physical size.
  - Sources: https://gamedev.stackexchange.com/q/59987
- **2D HUD drawn over a 3D OpenGL scene is missing or moves with the camera** (`fm_opengl_hud_over_3d_should_skip_view_matrix`; engine android; platforms mobile; code type cpp; game types any)
  - Symptom: A 2D HUD drawn after the 3D scene is invisible with the orthographic and view matrices combined, or sits in the 3D world with the perspective matrix.
  - Fix: Draw the HUD with only the orthographic projection and leave out the view matrix.
  - Root cause: The view matrix transforms objects relative to the camera, which a screen-space overlay must not use.
  - Self-check (runtime): Move the 3D camera and check the HUD's screen position. Pass when: The HUD stays in place.
  - Sources: https://gamedev.stackexchange.com/q/87918
- **libGDX swipe handling moves the wrong way on vertical or weak swipes** (`fm_libgdx_fling_swipe_misreads_zero_or_vertical_velocity`; engine libgdx; platforms mobile; code type java_kotlin; game types any)
  - Symptom: Some swipes move an object left even when the user did not swipe left.
  - Fix: In fling(), act only when the absolute horizontal velocity exceeds the vertical one, and handle positive, negative and zero velocity separately.
  - Root cause: Treating every non-positive velocity as one direction maps zero and vertical gestures onto that direction.
  - Self-check (runtime): Feed fling() left, right, vertical and zero velocities. Pass when: Only horizontal swipes move the object, in the matching direction.
  - Sources: https://gamedev.stackexchange.com/q/50303
- **Taps and drags on the same object are confused** (`fm_tap_and_drag_confused_without_distance_threshold`; engine cocos; platforms mobile; code type swift_objc; game types any)
  - Symptom: Dragging an object sometimes triggers its tap action.
  - Fix: Store the touch start position, treat the gesture as a drag once it moves beyond a distance threshold, and treat a release before that as a tap.
  - Root cause: Without tracking movement from the touch start, small motions and drags cannot be told apart.
  - Self-check (runtime): Simulate a tap and a drag on the object. Pass when: Only the tap fires the tap action and only the drag moves the object.
  - Sources: https://gamedev.stackexchange.com/q/22106

### Wave 17 challenge nodes (8)

Merged from verified local-triage drafts (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **SpriteKit node size does not include its child nodes** (`ch_spritekit_node_size_excludes_children_use_accumulated_frame`; engine ios; platforms mobile; code type swift_objc; game types any)
  - Symptom: Reading a node's own size or frame gives the wrong total width when the node holds several child sprites laid out side by side, or returns zero for a plain SKNode layer.
  - Fix: Call calculateAccumulatedFrame on the SKNode to get the bounding rectangle of the node and all its children, then read width and height from that CGRect.
  - Root cause: A node's own size covers only the node itself, not the bounding box of its children.
  - Self-check (runtime): Lay out child sprites in a row and compare calculateAccumulatedFrame width with the span from the first to the last child. Pass when: The widths match.
  - Sources: https://gamedev.stackexchange.com/q/77782
- **Cocos2d touch selection hits non-rectangular sprites outside their real shape** (`fm_cocos2d_touch_hit_uses_bounding_box_for_shaped_sprites`; engine cocos; platforms mobile; code type swift_objc; game types puzzle)
  - Symptom: In a jigsaw-style game, touching near a oddly shaped sprite selects it even when the touch is outside the sprite's actual outline.
  - Fix: Store a CGPath for each sprite's shape and test the touch with CGPathContainsPoint instead of CGRectContainsPoint on the bounding box.
  - Root cause: CGRectContainsPoint on the sprite bounding box treats the whole rectangle as the sprite.
  - Self-check (runtime): Tap inside the bounding box but outside the shaped outline. Pass when: The sprite is not selected.
  - Sources: https://gamedev.stackexchange.com/q/37342
- **Cocos2d CCScrollView page indicator does not change while scrolling** (`fm_cocos2d_scrollview_page_indicator_not_updating_without_delegate`; engine cocos; platforms mobile; code type swift_objc; game types any)
  - Symptom: A paged CCScrollView scrolls, but the page indicator dots or label do not update.
  - Fix: Make the scene conform to CCScrollViewDelegate, set the scroll view's delegate to self (for example in didLoadFromCCB), and update the indicator in scrollViewDidScroll using the scroll view's horizontalPage.
  - Root cause: Without a delegate, the scene never receives scroll events to update the indicator.
  - Self-check (runtime): Swipe through each page and read the indicator. Pass when: The indicator matches the current page after every swipe.
  - Sources: https://gamedev.stackexchange.com/q/73487
- **libGDX touch coordinates are in screen space, not world space** (`ch_libgdx_touch_screen_to_world_coordinates_unproject`; engine libgdx; platforms mobile; code type java_kotlin; game types any)
  - Symptom: Touch positions from the input handler do not match object positions in the game world when a camera is used.
  - Fix: Put screenX, screenY and 0 into a Vector3 and call camera.unproject on it to convert to world coordinates.
  - Root cause: The input handler returns coordinates relative to the screen.
  - Self-check (runtime): Touch a known world object with the camera moved and zoomed. Pass when: The converted point falls on the object.
  - Sources: https://gamedev.stackexchange.com/q/73051
- **libGDX Table ends up in the wrong position after setBounds** (`fm_libgdx_table_setbounds_does_not_size_layout`; engine libgdx; platforms mobile; code type java_kotlin; game types any)
  - Symptom: A menu Table laid out with setBounds does not fill or sit where expected.
  - Fix: Call table.setFillParent(true) to fill the parent, or use setSize and setPosition to place the table explicitly.
  - Root cause: setBounds comes from Actor and is not the way to set the layout size of a Table.
  - Self-check (runtime): Open the menu on several screen sizes. Pass when: The table fills or sits in the intended area.
  - Sources: https://gamedev.stackexchange.com/q/92136
- **AndEngine pause menu buttons do not receive touches after stopping the engine** (`fm_andengine_engine_stop_blocks_pause_menu_touch`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: After pausing with the engine stop call, the pause menu options do not respond to touch.
  - Fix: Do not stop the engine; call scene.setIgnoreUpdate(true) so the scene and its children stop updating while touch events still work, or call it only on the entities to pause.
  - Root cause: Stopping the engine also stops the processing that delivers touch events.
  - Self-check (runtime): Pause the game and tap each pause menu option. Pass when: Every option responds while gameplay stays frozen.
  - Sources: https://gamedev.stackexchange.com/q/60956
- **libGDX Image actor click fires on transparent parts of the image** (`fm_libgdx_image_click_triggers_on_transparent_pixels`; engine libgdx; platforms mobile; code type java_kotlin; game types any)
  - Symptom: Touching the transparent area around a diagonal brush image still triggers the image's click listener.
  - Fix: Keep the source Pixmap, convert the click coordinates to image pixels (flipping y), read the pixel with getPixel, and treat it as a hit only when the alpha byte is not zero.
  - Root cause: Default actor hit testing uses the rectangular bounds, not the image alpha.
  - Self-check (runtime): Click transparent and opaque pixels of the image. Pass when: Only opaque pixels trigger the click.
  - Sources: https://gamedev.stackexchange.com/q/43943
- **OpenGL ES progress bar stretches its rounded ends as it fills** (`fm_opengl_progress_bar_stretching_distorts_rounded_ends`; engine android; platforms mobile; code type cpp; game types any)
  - Symptom: A progress bar drawn by stretching a texture squashes or stretches its rounded corners as the value changes.
  - Fix: Map only the needed part of the texture to the vertices, for example texture region 0,0 to 200,80 of a 300 by 80 texture for two thirds, and shrink the vertices by the same amount.
  - Root cause: Stretching the whole texture scales the end caps along with the bar.
  - Self-check (runtime): Draw the bar at 0, 50 and 100 percent. Pass when: The end caps keep their shape at every value.
  - Sources: https://gamedev.stackexchange.com/q/110086

### Wave 18 challenge nodes (5)

Added by Wave 18 thin-coverage research (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **GameMaker menu buttons stop responding to clicks in fullscreen** (`fm_gamemaker_fullscreen_click_test_uses_window_mouse_coordinates`; engine gamemaker; platforms pc, web; code type none; game types any)
  - Symptom: After switching a GameMaker game to fullscreen, mouse clicks on menu buttons do nothing, while keyboard shortcuts still work; clicks seem to land as if on a shifted copy of the room.
  - Fix: Test the click against room coordinates with mouse_x and mouse_y instead of window_mouse_get_x() and window_mouse_get_y(). In the reported case the button test used point_in_rectangle with the window mouse functions, and switching to mouse_x and mouse_y made the buttons respond in fullscreen.
  - Root cause: Window mouse coordinates are measured in window pixels, while mouse_x and mouse_y are in room coordinates; when fullscreen scales or offsets the room, the two coordinate spaces no longer match.
  - Self-check (runtime): Toggle fullscreen and click every menu button at several window sizes. Pass when: Each button responds to clicks in both windowed and fullscreen modes.
  - Sources: https://gamedev.stackexchange.com/q/166088
- **GameMaker drawing follows the mouse correctly only at the origin and drifts as the view scrolls** (`fm_gamemaker_draw_gui_event_ignores_view_scrolling`; engine gamemaker; platforms pc, mobile, web; code type none; game types any)
  - Symptom: Drawing at mouse_x and mouse_y puts the drawing at the mouse only near 0,0; farther right or down the offset grows, as if the coordinates were scaled, and enemy health bars drawn at enemy positions appear far off while the view scrolls.
  - Fix: Put world drawing code in the Draw event, not the Draw GUI event. Draw uses room coordinates, while Draw GUI uses positions relative to the window, so drawing tied to objects in a scrolling view belongs in Draw.
  - Root cause: The Draw GUI event draws in window-relative coordinates, so positions taken from the room or the mouse drift once a view scrolls away from the room origin.
  - Self-check (runtime): Scroll the view and draw a marker at mouse_x, mouse_y and health bars at enemy positions. Pass when: Markers and bars stay attached to their room positions while the view scrolls.
  - Sources: https://gamedev.stackexchange.com/q/84568
- **GameMaker cannot tell a click that missed every object from one that hit** (`fm_gamemaker_click_outside_object_needs_begin_end_step_flags`; engine gamemaker; platforms pc, mobile, web; code type none; game types any)
  - Symptom: A click-the-target game needs to detect clicks that land off the target, but the target's own click event only fires when the target is hit.
  - Fix: Use the event order: mouse click events run between Begin Step and End Step. Clear clicked and hit flags in Begin Step, set clicked in the Global Mouse Left Pressed event, set hit in the target's Left Pressed event, then in End Step treat clicked true with hit false as a miss.
  - Root cause: A miss is the absence of a hit, so it can only be decided after all object click events for the frame have run, which is at End Step.
  - Self-check (runtime): Click on targets and on empty space repeatedly. Pass when: Hits score and misses are counted only for clicks that hit no target.
  - Sources: https://gamedev.stackexchange.com/q/55866
- **Roblox UICorner circles turn into arches after building with Rojo** (`fm_rojo_build_distorts_uicorner_circles_after_publish`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: UI elements using UICorner to make circular images look right in Studio while syncing, but after building with Rojo and publishing, they are distorted and look like arches.
  - Fix: Update to Rojo v7.7.0 or later, which includes the fix.
  - Root cause: Not stated in the source; the problem appeared only after building and publishing through Rojo, not when publishing from Studio.
  - Self-check (build): Build with Rojo, publish, and view UICorner elements in the published game. Pass when: Circular UI elements keep their circular shape.
  - Sources: https://github.com/rojo-rbx/rojo/issues/1258
- **Roblox UI style transitions do not reach Studio through Rojo** (`fm_rojo_style_rule_transitions_dropped_on_sync`; engine roblox; platforms roblox; code type luau; game types any)
  - Symptom: With Rojo 7.7.0, transitions authored on StyleRule instances in style guides do not sync to Studio.
  - Fix: Update to Rojo 7.7.1 or later for both the command-line tool and the Studio plugin.
  - Root cause: Rojo 7.7.0 dropped the serialized property transitions data, so transitions did not reach Studio.
  - Self-check (runtime): Sync a style rule with a transition and inspect it in the Style Editor. Pass when: The transitions appear on the synced rule.
  - Sources: https://github.com/rojo-rbx/rojo/issues/1328

### Wave 19 challenge nodes (21)

Merged from verified local-triage drafts (December 29, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Phaser status images or health bars cannot be attached to units placed as tilemap tiles** (`ch_phaser_tilemap_status_images_need_sprites_not_tiles`; engine phaser; platforms web, mobile; code type js_ts; game types any)
  - Symptom: A tilemap keeps terrain, buildings and units on separate layers, and there is no clear way to add a status image such as a health bar or text on top of a unit or building tile.
  - Fix: Spawn armies and towers as sprites with this.add.sprite, or this.physics.add.sprite when they need physics, instead of putTileAt on a tile layer. Keep them in arrays, and place the status bar image or text at an offset from each sprite.
  - Root cause: not stated
  - Self-check (runtime): Spawn units as sprites, attach a status image at an offset, and move a unit. Pass when: The status image follows its unit and stays aligned.
  - Sources: https://phaser.discourse.group/t/add-additional-status-images-to-tiles-in-a-tilemap-with-multiple-layers/15523
- **LibGDX Table does not lay out its children at the intended size** (`ch_libgdx_table_layout_constrain_with_container`; engine libgdx; platforms pc, mobile, web; code type java_kotlin; game types any)
  - Symptom: A Table ends up smaller than expected or its children are misaligned.
  - Fix: Wrap the Table in a Container and set the Container's size and position to constrain the layout, and use fillX, expandX and colspan on cells to control how space is shared.
  - Root cause: The Table was not constrained in size and its cells lacked expansion and fill settings.
  - Self-check (runtime): Lay out the Table inside the Container at several screen sizes. Pass when: Children fill and align as intended.
  - Sources: https://gamedev.stackexchange.com/q/151188
- **Mouse look in a browser game stops at the window edge** (`ch_webgl_mouselook_with_pointer_lock`; engine webgl; platforms web, mobile; code type js_ts; game types any)
  - Symptom: A browser game needs mouse look that keeps turning when the pointer reaches the edge of the window.
  - Fix: Use the Pointer Lock API: call requestPointerLock on the canvas and read movementX and movementY from mousemove events.
  - Root cause: not stated
  - Self-check (runtime): Lock the pointer and move the mouse past the window edge. Pass when: The view keeps rotating from movementX and movementY.
  - Sources: https://gamedev.stackexchange.com/q/9105
- **LibGDX viewport does not fit a wide background to the screen height** (`ch_libgdx_scaling_viewport_fill_height_wide_background`; engine libgdx; platforms pc, mobile, web; code type java_kotlin; game types any)
  - Symptom: A 2560x720 background on a 1280x720 screen is not shown with its full height while keeping the aspect behavior wanted.
  - Fix: Use a ScalingViewport with Scaling.fillY and pass the camera to its constructor, set the sprite height to the game screen height, and in resize call viewport.setWorldSize and viewport.update with the new size.
  - Root cause: The previous viewport setup did not scale the world to fit the screen height.
  - Self-check (runtime): Run at several screen sizes. Pass when: The background fills the screen height.
  - Sources: https://gamedev.stackexchange.com/q/105624
- **Creating a SurfaceView makes the Android screen blink** (`fm_android_surfaceview_creation_causes_screen_blink`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: The screen blinks briefly when a SurfaceView is created.
  - Fix: At app startup, create a hidden dummy SurfaceView inside a RelativeLayout of width and height 0dp, and hide it in surfaceCreated. The one-time blink happens at launch where it is not noticed, and later SurfaceViews do not blink.
  - Root cause: not stated
  - Self-check (runtime): Start the app and then create the real SurfaceView. Pass when: No visible blink when the real SurfaceView appears.
  - Sources: https://gamedev.stackexchange.com/q/124634
- **On-screen joystick input does not reach the game SurfaceView** (`ch_android_joystick_view_to_surfaceview_through_listener_interface`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: A custom joystick view needs to pass its input to the game's SurfaceView.
  - Fix: Define a JoystickListener interface, have the joystick view keep a listener and call it from onTouchEvent, and have the game view implement the interface and register itself with setListener in the Activity.
  - Root cause: not stated
  - Self-check (runtime): Move the joystick. Pass when: The game view receives the joystick movement.
  - Sources: https://gamedev.stackexchange.com/q/115297
- **Sprite width should shrink over time as a life bar** (`ch_andengine_shrink_sprite_width_over_time_for_life_bar`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: A life bar sprite should get narrower as life goes down.
  - Fix: Compute a step as the sprite width divided by the life value, and use a Timer that subtracts the step each second and calls setWidth while the width is above zero.
  - Root cause: not stated
  - Self-check (runtime): Let the timer run. Pass when: The bar shrinks in even steps until empty.
  - Sources: https://gamedev.stackexchange.com/q/53222
- **Cocos2d-x game needs to support many screen resolutions** (`ch_cocos2dx_multi_resolution_design_resolution_policy`; engine cocos; platforms pc, mobile; code type cpp; game types any)
  - Symptom: A Cocos2d-x game should look right on devices with different resolutions and densities.
  - Fix: Set a design resolution and choose a resolution policy such as Exact Fit, Show All or No Border. Use one asset size for consistency, or pick asset folders by device frame size to save memory.
  - Root cause: Cocos2d-x uses a design resolution and scaling policies rather than native density-independent pixels.
  - Self-check (runtime): Run on devices with different aspect ratios. Pass when: The layout fits as the chosen policy intends.
  - Sources: https://gamedev.stackexchange.com/q/90405
- **Android game only sees the first finger** (`fm_android_multitouch_only_single_touch_actions_handled`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: With several fingers on the screen, the game only gets the first finger, and lifting it makes the input jump to another finger.
  - Fix: Mask the action with MotionEvent.ACTION_MASK so ACTION_POINTER_DOWN and ACTION_POINTER_UP are handled, and track fingers by event.getPointerId(pointerIndex) instead of assuming index 0.
  - Root cause: The code only handled the single-touch actions ACTION_DOWN and ACTION_UP.
  - Self-check (runtime): Touch with two fingers and lift the first. Pass when: The second finger keeps control without jumping.
  - Sources: https://gamedev.stackexchange.com/q/35586
- **AndEngine font looks poor when scaled** (`fm_andengine_font_blurry_without_bilinear_filtering`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: Text drawn with an AndEngine font looks low quality.
  - Fix: Scale the font size by the display density and create the font on a BitmapTextureAtlas with TextureOptions.BILINEAR.
  - Root cause: The font texture was created without bilinear filtering.
  - Self-check (runtime): Draw the text on a high-density device. Pass when: The text looks smooth.
  - Sources: https://gamedev.stackexchange.com/q/68179
- **AndEngine shows black bars above the background on some devices** (`fm_andengine_letterbox_black_bars_fixed_aspect_ratio`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: On devices with a different aspect ratio, AndEngine letterboxes the background.
  - Fix: Compute the camera width from the device aspect ratio times a fixed camera height, and create the camera with those dimensions, or choose another scaling approach that fits the design.
  - Root cause: AndEngine assumes a fixed aspect ratio and letterboxes other ratios.
  - Self-check (runtime): Run on devices with different aspect ratios. Pass when: No black bars and the background fills the screen.
  - Sources: https://gamedev.stackexchange.com/q/50165
- **LibGDX text appears at different relative sizes on different screens** (`ch_libgdx_scale_font_size_by_screen_width_ratio`; engine libgdx; platforms pc, mobile, web; code type java_kotlin; game types any)
  - Symptom: Text should keep the same size relative to the screen on different resolutions.
  - Fix: Design at one resolution as scale 1.0, then set the font size to the design font size times the current screen width divided by the design width, using floating-point division.
  - Root cause: The font size was not scaled by the ratio of screen width to design width.
  - Self-check (runtime): Render the text at several resolutions. Pass when: The text keeps the same proportion of the screen.
  - Sources: https://gamedev.stackexchange.com/q/79487
- **Android game cannot detect movement of a non-primary finger** (`ch_android_read_all_pointers_in_action_move`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: Movement of a second finger is not detected.
  - Fix: In ACTION_MOVE, call event.getPointerCount() and loop over pointer indices, reading each finger with event.getX(i) and event.getY(i).
  - Root cause: ACTION_MOVE carries data for all active pointers, not only the primary one.
  - Self-check (runtime): Move a second finger while the first stays down. Pass when: Both fingers' positions are reported.
  - Sources: https://gamedev.stackexchange.com/q/56271
- **Mapping a touch position to the near plane in OpenGL ES** (`ch_opengl_es_touch_to_world_with_unproject`; engine android; platforms mobile; code type unknown; game types any)
  - Symptom: Touch locations need to be converted to positions on the near plane of an ortho or frustum projection.
  - Fix: Use gluUnProject to map window coordinates to object coordinates with the model, projection and view matrices.
  - Root cause: not stated
  - Self-check (runtime): Touch known points and compare unprojected positions. Pass when: The positions match the touched spots.
  - Sources: https://gamedev.stackexchange.com/q/33834
- **LibGDX BitmapFont text runs off the screen on one line** (`ch_libgdx_wrap_long_text_with_bitmapfont_drawwrapped`; engine libgdx; platforms pc, mobile, web; code type java_kotlin; game types any)
  - Symptom: Long text drawn with BitmapFont stays on one line and only the start is visible.
  - Fix: Use BitmapFont.drawWrapped and set wrapWidth to the maximum line width. Unlike drawMultiLine, it wraps automatically instead of only at newline characters.
  - Root cause: The default draw does not wrap text to the available width.
  - Self-check (runtime): Draw a long string with drawWrapped. Pass when: The text wraps within the given width.
  - Sources: https://gamedev.stackexchange.com/q/82303
- **EditText cannot be placed over a GLSurfaceView** (`ch_android_overlay_edittext_on_glsurfaceview_addcontentview`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: A player name text box should appear over an OpenGL menu background, but layouts tried did not show it on top.
  - Fix: Add the EditText on top of the GLSurfaceView with the Activity's addContentView.
  - Root cause: not stated
  - Self-check (runtime): Open the menu. Pass when: The text box appears over the GL view and accepts input.
  - Sources: https://gamedev.stackexchange.com/q/11143
- **OpenGL ES objects change relative size or stretch across Android resolutions** (`ch_android_opengl_scale_objects_by_viewport_ratio`; engine android; platforms mobile; code type java_kotlin; game types any)
  - Symptom: Objects should keep the same relative size and not stretch on devices with different resolutions.
  - Fix: Choose the object's size on the development device, express it as a ratio of that device's width and height, and multiply those ratios by the current viewport size to set vertex positions.
  - Root cause: not stated
  - Self-check (runtime): Render on devices with different resolutions. Pass when: Objects keep the same relative size without stretching.
  - Sources: https://gamedev.stackexchange.com/q/59985
- **LibGDX does not render Hindi text correctly** (`ch_libgdx_render_hindi_text_with_chanakya_font_encoding`; engine libgdx; platforms pc, mobile, web; code type java_kotlin; game types any)
  - Symptom: Hindi text such as a Devanagari word renders incorrectly.
  - Fix: Use the Chanakya font and convert the Hindi text to the Chanakya encoding with a converter before rendering. A font and shaping path that supports Unicode Devanagari avoids the conversion.
  - Root cause: The font and rendering path did not shape or encode the Hindi script correctly.
  - Self-check (runtime): Render the Hindi word. Pass when: The glyphs appear correctly.
  - Sources: https://gamedev.stackexchange.com/q/139810
- **LibGDX game needs pinch zoom and scrolling** (`ch_libgdx_pinch_zoom_and_pan_camera_with_gestures`; engine libgdx; platforms pc, mobile, web; code type java_kotlin; game types strategy)
  - Symptom: The game scene should zoom with a pinch and move by scrolling.
  - Fix: Size the camera from the screen aspect ratio, and handle pinch and pan gestures, for example with a GestureDetector, by changing the camera zoom and position.
  - Root cause: not stated
  - Self-check (runtime): Pinch and drag on the scene. Pass when: The view zooms and pans smoothly.
  - Sources: https://gamedev.stackexchange.com/q/100781
- **LibGDX beginner cannot drag an image with touchDragged** (`ch_libgdx_touchdragged_with_inputprocessor_or_actor_listener`; engine libgdx; platforms pc, mobile, web; code type java_kotlin; game types any)
  - Symptom: Dragging an image with touch does not work.
  - Fix: Implement InputProcessor, including touchDragged(int x, int y, int pointer), and register it with Gdx.input.setInputProcessor in create; or add an EventListener to the actor on a Stage.
  - Root cause: not stated
  - Self-check (runtime): Drag the image. Pass when: The image follows the finger.
  - Sources: https://gamedev.stackexchange.com/q/55821
- **LibGDX background does not fill the screen** (`fm_libgdx_background_wrong_size_image_viewport_mismatch`; engine libgdx; platforms pc, mobile, web; code type java_kotlin; game types any)
  - Symptom: The background image does not fill the whole screen.
  - Fix: Make the image the same size as the viewport, here 800x480 instead of 800x420, and set the sprite size to match.
  - Root cause: The viewport was 800x480 but the image was 800x420.
  - Self-check (runtime): Run the game. Pass when: The background fills the screen.
  - Sources: https://gamedev.stackexchange.com/q/71198

### Wave 30 challenge nodes (6)

Added by Wave 30 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **Unity Netcode for GameObjects drops ClientRPCs sent while a slow client is still synchronizing** (`fm_unity_ngo_client_rpc_dropped_during_slow_startup`; engine unity_ngo; platforms pc, mobile, console; code type csharp; game types any)
  - Symptom: A ClientRPC sent from spawn callbacks on an in-scene object never arrives on a remote client. It happens on slower console loads and not on PC.
  - Fix: Raise SpawnTimeout so deferred messages are kept until the client finishes synchronizing. Older 1.x projects can still have SpawnTimeout serialized as 1 second. In NGO 2.x the value is clamped between 10 and 3600 seconds. Sending after LoadEventCompleted also worked.
  - Root cause: RPCs are deferred until the NetworkObject exists on the client, and deferred messages are dropped if synchronization takes longer than SpawnTimeout.
  - Self-check (runtime): Send a ClientRPC from OnNetworkSpawn on a slow-loading client and check that it arrives. Pass when: The ClientRPC is received after the client finishes synchronizing.
  - Sources: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/3334

- **ClientNetworkTransform in local space syncs the wrong position until the player first moves** (`fm_unity_ngo_client_network_transform_local_space_before_first_move`; engine unity_ngo; platforms pc, mobile, vr; code type csharp; game types any)
  - Symptom: A newly joined player parented under another NetworkObject, with local space enabled, is kept at world origin on the server until that player moves.
  - Fix: Update to NGO 2.0.0 or later, or a version that includes pull request 3361. The bug was present from 1.8.1 through 1.12.2 and not in 1.7.1 or earlier.
  - Root cause: Before the first move, the server treated the local position as if it were a world position and canceled the parent motion.
  - Self-check (runtime): Join as a client, parent the player, enable local space, and compare positions before any movement. Pass when: The player stays at the local origin of the parent before moving.
  - Sources: https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/issues/3349

- **Bevy replicon server events can be missed by client systems that run in FixedUpdate** (`fm_bevy_replicon_server_events_missed_in_fixed_update`; engine bevy_replicon; platforms pc; code type rust; game types any)
  - Symptom: A client system in FixedUpdate does not see every server event, even though replicon received them.
  - Fix: Update to Bevy 0.12.1 or later. On older versions, clear the event queues manually at the end of FixedUpdate instead of relying on the default two-tick event lifetime.
  - Root cause: Bevy keeps events for two ticks, and FixedUpdate may not run before those events are cleared.
  - Self-check (runtime): Send server events while the client reads them only in FixedUpdate, and count received events. Pass when: The FixedUpdate reader receives every server event.
  - Sources: https://github.com/simgine/bevy_replicon/issues/86

- **Bevy replicon can skip client OnInsert when a component is removed and inserted again** (`fm_bevy_replicon_component_reinsert_skips_client_lifecycle`; engine bevy_replicon; platforms pc; code type rust; game types any)
  - Symptom: The server sees OnInsert when a component is removed and added again, but the client does not, and the component looks mutated in place.
  - Fix: Update to a replicon patch release that includes pull request 462. Do not assume client lifecycle observers match the server on older versions.
  - Root cause: An optimization from before observers existed replaced the component in place, so the remove-and-insert semantics were lost on the client.
  - Self-check (runtime): Remove and reinsert a replicated component, and compare OnInsert observers on the server and the client. Pass when: The client fires the same insert lifecycle as the server.
  - Sources: https://github.com/simgine/bevy_replicon/issues/458

- **Bevy replicon can lose a priority-delayed mutation when the same entity also has an insertion or removal** (`fm_bevy_replicon_priority_delayed_mutation_lost_on_insert_or_remove`; engine bevy_replicon; platforms pc; code type rust; game types any)
  - Symptom: A component change delayed by priority never reaches a client if that entity also inserts or removes a component on the same tick.
  - Fix: Update to a replicon version that includes the fix for delayed mutations. The fix keeps the previous system tick when a mutation was delayed, so the delayed change stays pending.
  - Root cause: Updating entity ticks moved the system tick past the delayed change when an insertion or removal was also present.
  - Self-check (runtime): Delay a mutation with priority, insert or remove another component on the same tick, and check that the delayed mutation arrives. Pass when: The delayed mutation is eventually sent.
  - Sources: https://github.com/simgine/bevy_replicon/issues/792

- **Bevy replicon last_tick does not mean every mutate message for that tick arrived** (`fm_bevy_replicon_last_tick_is_not_all_mutate_messages`; engine bevy_replicon; platforms pc; code type rust; game types any)
  - Symptom: Client logic treats the latest mutate tick as complete, but some messages for that tick are still missing.
  - Fix: Do not treat ServerMutateTicks.last_tick as proof that all mutate messages for that tick were received. It means at least one mutate message for that tick arrived. Use MutateTickReceived if you need to compute the latest fully received tick. A last_tick of 0 means no replication messages have been received.
  - Root cause: Mutate messages for one tick can arrive separately, so the latest tick can be partial.
  - Self-check (runtime): Receive only part of a tick and check last_tick against the messages that actually arrived. Pass when: Completion checks do not assume last_tick means the tick is complete.
  - Sources: https://github.com/simgine/bevy_replicon/issues/693

### Wave 32 challenge nodes (3)

Added by Wave 32 thin-coverage research (December 30, 2026). Each entry mirrors one shard node: symptom, fix, root-cause principle and self-check.

- **libGDX Actor.removeListener stops working after a listener throws an exception** (`fm_libgdx_actor_removelistener_stops_after_listener_throws`; engine libgdx; platforms pc, mobile; code type java_kotlin; game types any)
  - Symptom: After an event listener on an Actor throws, later calls to removeListener have no effect, and the listener keeps receiving events.
  - Fix: Update to a libGDX version that ends listener notification in a finally block, the way InputMultiplexer does. Until then, catch exceptions inside listeners so they do not escape.
  - Root cause: When a listener threw, the notification loop exited without calling listeners.end(), so the listener array stayed in its notifying state and later removals were deferred or ignored.
  - Self-check (runtime): Add a listener that throws on one event, fire that event, then remove the listener and fire the event again. Pass when: The removed listener no longer receives events after the exception.
  - Sources: https://github.com/libgdx/libgdx/issues/7903

- **GameMaker nine-slice sprites are drawn away from their origin depending on stretch** (`fm_gamemaker_nine_slice_drawn_away_from_origin`; engine gamemaker; platforms pc, mobile; code type unknown; game types any)
  - Symptom: A nine-slice sprite is drawn offset from its origin, and the offset depends on how much the sprite is stretched.
  - Fix: Update to a GameMaker build with the fix, then turn off the Deprecated Behaviours option "Legacy nine-slice origin behaviour" for the project. Existing projects have that option on by default, and new projects have it off.
  - Root cause: The nine-slice drawing code positioned slices relative to the origin in a way that shifted with stretch.
  - Self-check (runtime): Draw a nine-slice sprite at a known position with several stretch sizes and compare the drawn position with the origin. Pass when: The nine-slice stays aligned to its origin at every stretch size.
  - Sources: https://github.com/YoYoGames/GameMaker-Bugs/issues/16465

- **GameMaker UI layer text is positioned differently at runtime than in the IDE** (`fm_gamemaker_ui_layer_text_position_differs_runtime_vs_ide`; engine gamemaker; platforms pc, mobile; code type unknown; game types any)
  - Symptom: Text objects on a UI layer with flexpanel layout appear in a different position when the game runs than in the IDE preview.
  - Fix: Update to GameMaker 2024.14 or later, which calculates an instance's size in a UI layer from the full size of the current sprite, or 0 by 0 if no sprite is assigned.
  - Root cause: The runtime calculated the size of an object for flexpanel layout from its bounding box, while the IDE used the object's default assigned sprite.
  - Self-check (runtime): Place a text object on a UI layer, compare its position in the IDE with the running game, on a version before and after 2024.14. Pass when: The runtime position matches the IDE.
  - Sources: https://github.com/YoYoGames/GameMaker-Bugs/issues/11253

## Wave 46: Challenge Playbook & Micro-Insights

### Godot OpenXR composition layer UI is visible in the headset but missing from the desktop spectator view (`ch_godot_openxr_composition_layer_ui_missing_from_spectator_view`)
- **Platforms / Engine / Language:** vr, pc | `godot` | gdscript
- **Symptom:** A VR menu drawn through an OpenXR composition layer looks sharp in the headset, but people watching the desktop mirror do not see it.
- **Root cause:** When the composition layer is supported, the XR runtime presents the SubViewport. The UI is then only visible in the headset, is not accessible by Godot, and is not shown in a spectator view on the desktop.
- **Fix:** If the desktop spectator view must show the UI, draw that UI in the normal scene instead of a composition layer, or accept that the composition-layer UI is headset-only. Do not rely on SubViewport update mode When Visible for a composition layer; Godot adjusts it when the viewport is assigned to the layer.
- **Self-check (runtime):** Show a composition-layer menu in the headset and capture the desktop spectator view at the same time. Pass when: The spectator view either shows the UI because it is drawn in the scene, or the missing UI is an accepted headset-only limitation.
- **Micro-insights:** Synopsis: Focus, containers, scrolling and spectator UI (syn_D11_2_w46). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Linked challenges:** `pairs_with` `fm_webxr_spectator_mirror_needs_antialias_false_for_different_resolutions`: Both concern what a desktop spectator sees of a VR view.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/tutorials/xr/openxr_composition_layers.rst)
- **Attribution:** Godot Engine documentation, licensed CC BY 3.0; content paraphrased

### Godot keyboard or controller menu navigation does nothing because no control starts focused (`ch_godot_keyboard_navigation_needs_initial_focus`)
- **Platforms / Engine / Language:** pc | `godot` | gdscript
- **Symptom:** A menu opens and pressing arrow keys, Tab or controller directions does not move or activate anything.
- **Root cause:** For keyboard and controller navigation to work correctly, a node must be focused by code when the scene starts. Without that, pressing buttons or keys does nothing.
- **Fix:** Call grab_focus() on the first control from _ready(), using call_deferred() so the control is ready, for example $StartButton.grab_focus.call_deferred().
- **Self-check (runtime):** Open the menu without setting focus and press a navigation key, then set initial focus in _ready() and repeat. Pass when: Navigation keys move focus only after a control has been focused by code.
- **Micro-insights:** Synopsis: Focus, containers, scrolling and spectator UI (syn_D11_2_w46). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Linked challenges:** `pairs_with` `ch_gamepad_menu_focus`: Both concern menus that cannot be navigated until focus is set.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/tutorials/ui/gui_navigation.rst)
- **Attribution:** Godot Engine documentation, licensed CC BY 3.0; content paraphrased

### Manually moving a control inside a Godot Container is ignored or undone on resize (`ch_godot_container_child_manual_position_ignored`)
- **Platforms / Engine / Language:** pc | `godot` | gdscript
- **Symptom:** A button inside a VBoxContainer or other Container is moved in code, but it snaps back or stays where the container placed it.
- **Root cause:** Children of a Container give up their own positioning. The Container controls their position, and any attempt to manually alter those nodes is ignored or invalidated the next time the parent is resized.
- **Fix:** Do not set position on a Container child. Use container layout, size flags, margins, or move the control out of the Container if it must be positioned manually.
- **Self-check (runtime):** Set position on a child of a VBoxContainer, then resize the window, and read the child's position. Pass when: Layout is controlled by the Container, and code does not depend on a manual position of a Container child.
- **Micro-insights:** Synopsis: Focus, containers, scrolling and spectator UI (syn_D11_2_w46). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Linked challenges:** `pairs_with` `ch_godot_scrollcontainer_ensure_control_visible_same_frame`: Both are Godot UI layout operations that do not apply at the moment or on the node the code expects.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/tutorials/ui/gui_containers.rst)
- **Attribution:** Godot Engine documentation, licensed CC BY 3.0; content paraphrased

### Setting Godot LineEdit.text from code does not emit text_changed (`ch_godot_lineedit_text_assignment_does_not_emit_text_changed`)
- **Platforms / Engine / Language:** pc | `godot` | gdscript
- **Symptom:** A form fills a LineEdit from code, but validation or a dependent label connected to text_changed does not update.
- **Root cause:** Changing LineEdit.text through the property does not emit the text_changed signal.
- **Fix:** After assigning LineEdit.text from code, call the handler that text_changed would have called, or emit text_changed explicitly if listeners must run.
- **Self-check (runtime):** Connect text_changed, assign text from code, and record whether the signal fires; then type into the field and compare. Pass when: Code that depends on the new text runs after a programmatic assignment, and typing still emits text_changed.
- **Micro-insights:** Synopsis: Text and billboard updates that do not notify listeners (syn_D11_3_w46). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Linked challenges:** `pairs_with` `ch_godot_richtextlabel_append_text_cannot_close_previous_tag`: Both are Godot text controls whose programmatic updates do not behave like typed or full-text updates.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/classes/class_lineedit.rst)
- **Attribution:** Godot Engine documentation, licensed CC BY 3.0; content paraphrased

### Godot ScrollContainer.ensure_control_visible() does not scroll to a control added in the same frame (`ch_godot_scrollcontainer_ensure_control_visible_same_frame`)
- **Platforms / Engine / Language:** pc | `godot` | gdscript
- **Symptom:** A list adds an item and immediately asks the ScrollContainer to show it, but the list does not scroll.
- **Root cause:** ensure_control_visible() does not work on a node that was just added during the same frame. Scrolling to a newly added child requires waiting until the next frame, for example with await get_tree().process_frame.
- **Fix:** Add the child, await the next process frame, then call ensure_control_visible() on it.
- **Self-check (runtime):** Add a control to a ScrollContainer and call ensure_control_visible() in the same frame, then again after awaiting process_frame, and compare the scroll position. Pass when: The new control is scrolled into view when ensure_control_visible() runs on a later frame.
- **Micro-insights:** Synopsis: Focus, containers, scrolling and spectator UI (syn_D11_2_w46). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/classes/class_scrollcontainer.rst)
- **Attribution:** Godot Engine documentation, licensed CC BY 3.0; content paraphrased

### Godot RichTextLabel.append_text() cross-call BBCode closing is version-dependent and resets local style flags (`ch_godot_richtextlabel_append_text_cannot_close_previous_tag`)
- **Platforms / Engine / Language:** pc | `godot` | gdscript
- **Symptom:** A log appends colored text in pieces, and a closing tag in a later append does not end the earlier color.
- **Root cause:** Godot's RichTextLabel.append_text() documentation warns that append_text() cannot close a BBCode tag opened in a previous append_text() call (which was true in earlier Godot 4.x releases). In Godot 4.8-stable source (scene/gui/rich_text_label.cpp), RichTextLabel::tag_stack is a class member persisted across append_text() calls until clear(), so standard stack tags like [color] can close across calls, but per-call local parser flags such as in_bold, in_italics, and list-newline state reset on every append_text() call. Consider but test cross-call BBCode closing on your target Godot version.
- **Fix:** Keep each tagged span inside one append_text() call so behavior stays consistent across Godot 4.x versions and with [b]/[i] and list tags, or append to RichTextLabel.text (which re-parses the full BBCode) when a later piece must close an earlier tag.
- **Self-check (runtime):** On the target Godot version, call append_text() with opening [color] and [b][i] tags, then call append_text() with the matching closing tags, and compare with keeping each tagged span in one append_text() call or appending via RichTextLabel.text. Pass when: Cross-call tag behavior is verified on the target Godot version, and spans that must work identically across versions or use nested [b]/[i] stay within one append_text() call or use RichTextLabel.text.
- **Micro-insights:** Synopsis: Text and billboard updates that do not notify listeners (syn_D11_3_w46). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/classes/class_richtextlabel.rst), [2](https://github.com/godotengine/godot/blob/6b1d9928daae3867beddb1110a99468b4b09cf34/scene/gui/rich_text_label.cpp)
- **Attribution:** Godot Engine documentation, licensed CC BY 3.0; Godot Engine source, licensed MIT; content paraphrased

### Roblox BillboardGui.CurrentDistance changed events never fire while DistanceStep is 0 (`ch_roblox_billboardgui_currentdistance_changed_needs_distancestep`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A nameplate script listens for changes to BillboardGui.CurrentDistance to resize or fade with distance, but the handler never runs.
- **Root cause:** BillboardGui.CurrentDistance is the distance in studs from the player's camera. A changed event does not fire for this property unless DistanceStep is more than 0. DistanceStep sets the stud increment of CurrentDistance and defaults to 0.
- **Fix:** Set BillboardGui.DistanceStep above 0 before listening for CurrentDistance changes, or poll CurrentDistance if stepped updates are not wanted.
- **Self-check (runtime):** Listen to CurrentDistance changes with DistanceStep at 0, move the camera, then set DistanceStep above 0 and move again. Pass when: CurrentDistance change handlers fire only when DistanceStep is greater than 0.
- **Micro-insights:** Synopsis: Text and billboard updates that do not notify listeners (syn_D11_3_w46). API names were checked against Roblox creator-docs 5ed90bf, current on 2027-01-02.
- **Linked challenges:** `pairs_with` `ch_godot_lineedit_text_assignment_does_not_emit_text_changed`: Both are UI properties that change without notifying listeners unless another setting is enabled.
- **Playbooks:** [roblox/ASSETS_3D_VFX_AUDIO_UI.md](../../engines/roblox/ASSETS_3D_VFX_AUDIO_UI.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/reference/engine/classes/BillboardGui.yaml)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### A retained Unity XR InputDevice is used after the controller disconnects (`ch_unity_xr_inputdevice_used_after_disconnect`)
- **Platforms / Engine / Language:** vr, pc | `unity` | csharp
- **Symptom:** A VR controller is turned off or loses tracking, and later input reads from a stored InputDevice fail or return stale values.
- **Root cause:** An InputDevice remains valid across frames until the XR system disconnects it. A retained device might disconnect or otherwise become unavailable. InputDevice.isValid reports whether the device still represents an active controller.
- **Fix:** Check InputDevice.isValid at the start of each frame before using a retained device, and refresh the device from InputDevices when it is invalid. deviceConnected and deviceDisconnected can track connection changes.
- **Self-check (runtime):** Store a controller InputDevice, disconnect the controller, and read input with and without checking isValid. Pass when: Input is read only while isValid is true, and a disconnected device is not used.
- **Micro-insights:** Synopsis: Controller validity, event cameras and joypad order (syn_D11_5_w46). API names were checked against Unity 6000.7 manual, current LTS docs on 2027-01-02.
- **Linked challenges:** `pairs_with` `ch_godot_joypad_device_order_not_stable_across_restarts`: Both concern controller identity or availability changing after connection changes.
- **Playbooks:** [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://docs.unity.com/en-us/engine/6000.7/manual/input/xr_input.md)
- **Attribution:** Unity Manual 6000.7, copyright Unity Technologies; content paraphrased

### Unity world-space UI Toolkit stops receiving screen pointer events when no event camera is available (`ch_unity_world_space_ui_screen_events_disabled_without_event_camera`)
- **Platforms / Engine / Language:** pc, vr | `unity` | csharp
- **Symptom:** Clicks on a world-space UI panel do nothing after the main camera is disabled or replaced, or when no event camera is assigned.
- **Root cause:** Panel Input Configuration can use the main camera as the event camera that turns screen positions into world-space rays. If that option is enabled and no main camera is active, Unity disables screen-based events until a main camera becomes active. If event cameras are specified instead and none are assigned, Unity disables screen-based events.
- **Fix:** Keep an active main camera when Default Event Camera Is Main Camera is enabled, or assign one or more Event Cameras. If several cameras are listed, Unity tries them in order until one ray hits a Collider.
- **Self-check (runtime):** Click a world-space UI panel with the main camera active, then disable the main camera with no event camera assigned, and record whether the click is received. Pass when: Screen pointer events reach the world-space panel whenever an event camera is available.
- **Micro-insights:** Synopsis: Controller validity, event cameras and joypad order (syn_D11_5_w46). API names were checked against Unity 6000.7 manual, current LTS docs on 2027-01-02.
- **Linked challenges:** `pairs_with` `fm_world_space_ui_clickable_when_occluded`: Both concern pointer hits on world-space UI.
- **Playbooks:** [unity/PLAYBOOK.md](../../engines/unity/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://docs.unity.com/en-us/engine/6000.7/manual/uitoolkits/uielements/uie-support-for-runtime-ui/world-space-ui/panel-input-configuration.md)
- **Attribution:** Unity Manual 6000.7, copyright Unity Technologies; content paraphrased

### Godot joypad device IDs can change order after a restart (`ch_godot_joypad_device_order_not_stable_across_restarts`)
- **Platforms / Engine / Language:** pc | `godot` | gdscript
- **Symptom:** A local multiplayer game assigns player 1 to joypad device 0, and after restarting the game the controllers are swapped.
- **Root cause:** The order of connected joypads cannot be guaranteed to be the same after a project or the editor is restarted, because Godot does not save the order of joypad connections. Joypads are registered in the order they are discovered.
- **Fix:** Do not treat a joypad device index as a permanent player slot. Identify controllers by a stable choice such as the player pressing a button to join, and map that device to the player.
- **Self-check (runtime):** Connect two controllers, note their device IDs, restart the project, and compare the IDs. Pass when: Player assignment does not depend on the device index staying the same across restarts.
- **Micro-insights:** Synopsis: Controller validity, event cameras and joypad order (syn_D11_5_w46). API names were checked against Godot 4.8 docs (godot-docs d9f779c) and Godot 4.8-stable source.
- **Linked challenges:** `pairs_with` `ch_godot_keyboard_navigation_needs_initial_focus`: Both concern controller or keyboard input that does not reach the intended player or control.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-46-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-46-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot-docs/blob/d9f779cf200bef3c865a76aa9b2e61cd90e85ed3/classes/class_input.rst)
- **Attribution:** Godot Engine documentation, licensed CC BY 3.0; content paraphrased

## Wave 51: Challenge Playbook & Micro-Insights

### VR menu input reverts to gameplay controls after the first frame (`ch_openxr_menu_action_set_priority_resets`)
- **Platforms / Engine / Language:** vr | `vr` | c, cpp
- **Symptom:** A VR game raises the priority of its menu controls once, but on the next frame the same button triggers gameplay again.
- **Root cause:** XrActionSet priority is immutable after attachment, and an XR_EXT_active_action_set_priority override lasts only until the next xrSyncActions call.
- **Fix:** If XR_EXT_active_action_set_priority is available, pass one XrActiveActionSetPriorityEXT entry per active action set through XrActiveActionSetPrioritiesEXT on every xrSyncActions call while the menu is open. Otherwise deactivate the gameplay action set while the menu is open or preconfigure the action sets' priorities.
- **Self-check (runtime):** Open a menu, synchronize actions for several frames, then close the menu and synchronize again without an override. Pass when: The menu has priority on every frame it is open, and the original XrActionSetCreateInfo priority applies after closing.
- **Micro-insights:** Synopsis: VR and WebXR input depends on device and tracking state (syn_D11_vr_w51). Specifying the same action set more than once may return XR_ERROR_VALIDATION_FAILURE. API names were checked against Khronos OpenXR specification 1.1.67 (release-1.1.67).
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/ext/ext_active_action_set_priority.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### VR free hand is not tracked while the other hand holds a controller (`ch_openxr_hand_and_controller_simultaneous_tracking_paused`)
- **Platforms / Engine / Language:** vr | `vr` | c, cpp
- **Symptom:** A player holds a controller in one hand, and the other bare hand never appears, even though the headset supports tracking both.
- **Root cause:** Runtimes must initialize XR_META_simultaneous_hands_and_controllers in the paused state; enabling the extension alone does not start simultaneous tracking.
- **Fix:** Check XrSystemSimultaneousHandsAndControllersPropertiesMETA.supportsSimultaneousHandsAndControllers, then call xrResumeSimultaneousHandsAndControllersTrackingMETA when the mixed mode is needed. Call xrPauseSimultaneousHandsAndControllersTrackingMETA afterward, and handle per-hand interaction profile changes.
- **Self-check (runtime):** Start a supported session, enable simultaneous tracking, put down one controller, and record each hand's xrGetCurrentInteractionProfile. Pass when: The bare hand and the controller hand are tracked together only while the mode is resumed, and each hand uses its own interaction profile.
- **Micro-insights:** Synopsis: VR and WebXR input depends on device and tracking state (syn_D11_vr_w51). API names were checked against Khronos OpenXR specification 1.1.67 (release-1.1.67).
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/meta/meta_simultaneous_hands_and_controllers.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### VR fist gesture never triggers while holding a controller (`ch_openxr_controller_hand_fist_gesture`)
- **Platforms / Engine / Language:** vr | `vr` | c, cpp
- **Symptom:** A gesture detector that measures finger curl works with bare hands but never recognizes a closed fist when the player holds a controller.
- **Root cause:** Hand joints that conform to a controller follow the physical limits of that controller and may not form a closed fist.
- **Fix:** Enable XR_EXT_hand_tracking and XR_EXT_hand_joints_motion_range. For gesture detection, chain XrHandJointsMotionRangeInfoEXT to XrHandJointsLocateInfoEXT with XR_HAND_JOINTS_MOTION_RANGE_UNOBSTRUCTED_EXT; use XR_HAND_JOINTS_MOTION_RANGE_CONFORMING_TO_CONTROLLER_EXT when rendering the hand around the controller.
- **Self-check (runtime):** Retrieve both motion ranges while a controller is held and the trigger and grip are fully pressed, then repeat with bare hands. Pass when: The visual hand fits the controller, and the gesture input uses the full emulated range without requiring separate behavior for bare hands.
- **Micro-insights:** Synopsis: VR and WebXR input depends on device and tracking state (syn_D11_vr_w51). API names were checked against Khronos OpenXR specification 1.1.67 (release-1.1.67).
- **Linked challenges:** `pairs_with` `ch_openxr_hand_and_controller_simultaneous_tracking_paused`: Both concern gestures and tracking when the player switches between hands and controllers.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/ext/ext_hand_joints_motion_range.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### VR thumbstick menu moves in two directions at once (`ch_openxr_dpad_binding_diagonal_double_actions`)
- **Platforms / Engine / Language:** vr | `vr` | c, cpp
- **Symptom:** Tilting a VR thumbstick diagonally moves a menu selection both up and sideways, or with another configuration some diagonal tilts do nothing.
- **Root cause:** XR_EXT_dpad_binding divides thumbstick and trackpad input into angular wedges. Wedges larger than 90 degrees overlap, and wedges smaller than 90 degrees leave gaps.
- **Fix:** Enable XR_KHR_binding_modification together with XR_EXT_dpad_binding, and set XrInteractionProfileDpadBindingEXT.wedgeAngle in radians (valid range [0, pi)): use pi/2 radians (90 degrees) for menus that need one direction at a time, or 3*pi/4 radians (135 degrees) only when diagonal input is intended, and tune centerRegion for the neutral area.
- **Self-check (runtime):** Sweep a simulated thumbstick through 360 degrees at full and partial deflection and count active directional actions. Pass when: Each noncentral position activates exactly one direction for a 90-degree menu, and positions inside centerRegion activate no direction.
- **Micro-insights:** Synopsis: VR and WebXR input depends on device and tracking state (syn_D11_vr_w51). Default values are forceThreshold 0.5, forceThresholdReleased 0.4, centerRegion 0.5, wedgeAngle pi/2 radians (90 degrees), and isSticky false. API names were checked against Khronos OpenXR specification 1.1.67 (release-1.1.67).
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/ext/ext_dpad_binding.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### Streamed VR haptic effect stutters or starts over (`ch_openxr_pcm_haptics_cut_off`)
- **Platforms / Engine / Language:** vr | `vr` | c, cpp
- **Symptom:** A long vibration sent in several chunks restarts at every chunk, or parts of the vibration are missing.
- **Root cause:** XrHapticPcmVibrationFB clears existing samples when append is XR_FALSE, and the runtime reports through samplesConsumed how much of each buffer it accepted.
- **Fix:** With XR_FB_haptic_pcm, submit the first chunk with append false and following chunks with append true. Keep only the remaining samples after samplesConsumed and resend them later; keep sample values within -1.0 to 1.0.
- **Self-check (runtime):** Stream a multi-chunk vibration through a test runtime that accepts only part of a buffer, and record every consumed and remaining sample. Pass when: Every sample is submitted successfully exactly once and in order, and the vibration plays continuously.
- **Micro-insights:** Synopsis: VR and WebXR input depends on device and tracking state (syn_D11_vr_w51). API names were checked against Khronos OpenXR specification 1.1.67 (release-1.1.67).
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/KhronosGroup/OpenXR-Docs/blob/ef3d049528b86fcab49f6ac19e8e136f5fa39ef8/specification/sources/chapters/extensions/fb/fb_haptic_pcm.adoc)
- **Attribution:** Khronos OpenXR specification 1.1.67, licensed CC BY 4.0; content paraphrased

### Roblox 9-slice panel borders stretch after setting SliceCenter in code (`ch_roblox51_nine_slice_editor_offsets_copied_as_coordinates`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A resizable Roblox panel looks correct when adjusted in the 9-Slice Editor, but the same values written into SliceCenter by a script cut or stretch its borders and corners.
- **Root cause:** The 9-Slice Editor shows offsets measured inward from each edge of the source image. ImageLabel.SliceCenter is a Rect describing the center area, so those edge offsets are not all coordinates measured from the top-left corner.
- **Fix:** Set ScaleType to Enum.ScaleType.Slice and set SliceCenter through the 9-Slice Editor, then read the resulting Rect. If computing it from edge offsets, consider but test Rect.new(L, T, W-R, H-B), where W and H are the source image size and L, T, R, B are the left, top, right, and bottom offsets. Use SliceScale to scale the border thickness.
- **Self-check (runtime):** Configure one image in the editor and another with the computed rectangle, then resize both to wide and tall panels. Pass when: Both images have the same SliceCenter, and their corners remain undistorted at every tested size.
- **Micro-insights:** Synopsis: Roblox interface layout and player preferences (syn_D11_roblox_w51). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/ui/9-slice.md), [2](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/reference/engine/classes/ImageLabel.yaml)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox scrollbar covers buttons on the right edge of a scrolling list (`ch_roblox51_scrollbar_covers_list_controls`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** In a Roblox inventory or settings list, the vertical scrollbar overlaps the right side of rows or hides controls there.
- **Root cause:** The default ScrollingFrame.VerticalScrollBarInset is Enum.ScrollBarInset.None, which lets the canvas extend across the full width underneath the scrollbar.
- **Fix:** Set ScrollingFrame.VerticalScrollBarInset to Enum.ScrollBarInset.ScrollBar or Enum.ScrollBarInset.Always. For a horizontal scrollbar, set HorizontalScrollBarInset similarly. Keep CanvasSize larger than the frame or use AutomaticCanvasSize so the list can scroll.
- **Self-check (runtime):** Fill a scrolling list with full-width rows until a scrollbar appears, then remove rows until it disappears. Pass when: No row content lies underneath a visible scrollbar, and the rows use the intended width when the scrollbar is absent.
- **Micro-insights:** Synopsis: Roblox interface layout and player preferences (syn_D11_roblox_w51). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/ui/scrolling-frames.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox rich text hides or changes player-entered characters (`ch_roblox51_rich_text_player_input_interpreted_as_markup`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A Roblox label with RichText enabled drops part of a player's name or message, or changes its formatting, when the text contains angle brackets or ampersands.
- **Root cause:** Rich text interprets markup characters as formatting rather than literal characters.
- **Fix:** Escape untrusted text before inserting it into a rich text string: replace ampersands first, then <, >, and other supported special characters, or leave RichText disabled for plain player text. Filter player text on the server before displaying it to others.
- **Self-check (runtime):** Display the literal strings 10 < 100, 20 > 5, A & B, and &lt; through the label. Pass when: Each string appears exactly as entered, and only markup added by the game changes formatting.
- **Micro-insights:** Synopsis: Roblox interface layout and player preferences (syn_D11_roblox_w51). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/ui/rich-text.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox animated text outline flickers or slows the UI (`ch_roblox51_text_stroke_tween_flicker`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** Roblox text flickers while its outline pulses, and animating many such labels lowers performance.
- **Root cause:** Tweening UIStroke.Thickness on text objects renders and stores many glyph sizes each frame.
- **Fix:** Keep the UIStroke.Thickness of text constant. If the text still needs emphasis, animate another property that does not change glyph size, such as the text color, and use thickness animation only on non-text shapes after testing.
- **Self-check (runtime):** Animate several outlined text labels and record frame times while watching for flicker. Pass when: The text remains stable, and frame time does not show repeated spikes from changing text outlines.
- **Micro-insights:** Synopsis: Roblox interface layout and player preferences (syn_D11_roblox_w51). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/ui/appearance-modifiers.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox menu backgrounds ignore the player's transparency setting or become fully opaque over time (`ch_roblox51_preferred_transparency_compounds`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A Roblox menu stays hard to read after the player asks for less transparent backgrounds, or repeated setting changes make every background more opaque.
- **Root cause:** Background transparency is not automatically adjusted to GuiService.PreferredTransparency. The recommended value is the original default transparency multiplied by GuiService.PreferredTransparency, so multiplying the already adjusted value compounds the change.
- **Fix:** Store each UI element's original BackgroundTransparency, set BackgroundTransparency to that stored value times GuiService.PreferredTransparency, and listen to changes with GuiService:GetPropertyChangedSignal("PreferredTransparency"). Apply the same rule to UI created later.
- **Self-check (runtime):** Change the Background Transparency setting repeatedly between fully opaque, an intermediate value, and the default, including for a newly created menu. Pass when: Each element matches its original transparency multiplied by the current preference, and returning to the default restores the original appearance.
- **Micro-insights:** Synopsis: Roblox interface layout and player preferences (syn_D11_roblox_w51). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/production/publishing/accessibility.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox interaction prompt disappears when the camera view is blocked (`ch_roblox51_proximity_prompt_hidden_by_camera_obstruction`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A player stands next to a Roblox object but cannot see its ProximityPrompt, especially with a third-person camera or an object behind decorative geometry.
- **Root cause:** ProximityPrompt.RequiresLineOfSight defaults to true and checks for a clear path from the camera, not from the player's character, to the prompt.
- **Fix:** Move the prompt to an Attachment with a clear camera path, or adjust the obstructing decoration. Set ProximityPrompt.RequiresLineOfSight to false only when seeing the prompt through obstacles is acceptable, and still validate distance and interaction rules on the server.
- **Self-check (runtime):** Check prompt visibility from several camera angles with and without an obstacle between the camera and the prompt. Pass when: The prompt appears whenever the player should be able to use it and remains hidden when an obstacle should block it.
- **Micro-insights:** Synopsis: Roblox interface layout and player preferences (syn_D11_roblox_w51). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/ui/proximity-prompts.md)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox VR player cannot point at menus with the left hand (`ch_roblox51_vr_laser_pointer_hidden_or_single_handed`)
- **Platforms / Engine / Language:** roblox, vr | `roblox` | luau
- **Symptom:** A Roblox VR player sees no laser pointer, or only one hand has a pointer even though the other hand should also operate menus.
- **Root cause:** VRService.LaserPointer defaults to Enum.VRLaserPointerMode.Pointer, a single pointer, and the disabled mode hides the laser entirely.
- **Fix:** Set VRService.LaserPointer to Enum.VRLaserPointerMode.Pointer for one pointer or Enum.VRLaserPointerMode.DualPointer for a pointer on each hand. Use Enum.VRLaserPointerMode.Disabled only when another working way to operate the UI exists.
- **Self-check (runtime):** Start a VR play test with each laser pointer mode and activate the same menu button. Pass when: The expected number of pointers is visible, and every menu remains usable in each mode the game offers.
- **Micro-insights:** Synopsis: Roblox interface layout and player preferences (syn_D11_roblox_w51). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Linked challenges:** `pairs_with` `ch_roblox51_vr_navigation_request_not_handled`: Both concern Roblox VR interaction events handled on the client.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-51-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/reference/engine/classes/VRService.yaml)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### Roblox VR navigation request is not detected by a server script (`ch_roblox51_vr_navigation_request_not_handled`)
- **Platforms / Engine / Language:** roblox, vr | `roblox` | luau
- **Symptom:** A Roblox VR game shows a navigation path, but a server Script listening for the navigation request never receives it.
- **Root cause:** VRService.NavigationRequested fires locally and can only be used in a LocalScript. It provides the requested coordinate and the VR device that requested navigation.
- **Fix:** Connect VRService.NavigationRequested in a LocalScript, read the requested CFrame and the requesting UserCFrame, and connect that handler to the game's movement logic.
- **Self-check (runtime):** Choose a destination in a VR play test and record the event in a LocalScript. Pass when: The LocalScript receives one navigation event with the selected destination and the requesting VR device.
- **Micro-insights:** Synopsis: Roblox interface layout and player preferences (syn_D11_roblox_w51). API names were checked against Roblox Creator Documentation (creator-docs 5ed90bf, current on 2027-01-02).
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-51-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/blob/5ed90bf4acbcb49909df8471e15f7bb12870fe37/content/en-us/reference/engine/classes/VRService.yaml)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0 (code samples MIT); content paraphrased

### WebXR charged action fires when a controller disconnects (`ch_webxr51_cancelled_selection_fires_charged_action`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** A browser VR game charges a shot or grab while the trigger is held, and then fires or throws the object when the controller disconnects or the system interrupts the input.
- **Root cause:** When a WebXR primary action or squeeze is cancelled, the session fires selectend or squeezeend without first firing select or squeeze. A normal release fires select or squeeze and then the end event.
- **Fix:** Track each input source's active action on selectstart or squeezestart. Perform the completed action on select or squeeze, and use selectend or squeezeend to clear the state. If an end event arrives without the corresponding completion event, cancel the action without firing.
- **Self-check (runtime):** Simulate a normal press and release, then start another press and remove the input source before release. Pass when: The normal release performs the action once, and the interrupted press releases the action state without performing it.
- **Micro-insights:** Synopsis: VR and WebXR input depends on device and tracking state (syn_D11_vr_w51). API names were checked against the specification sources named in this node.
- **Linked challenges:** `pairs_with` `ch_web51_gamepad_snapshot_null_slots`: Both require clearing or preserving input state when a device disconnects.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-51-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/immersive-web/webxr/blob/0662ded8f98c60b8fb518e9650d9220ad2a3bfaf/index.bs)
- **Attribution:** immersive-web/webxr specification, licensed under the W3C Software and Document License; content paraphrased

### WebXR throw uses invalid velocity after controller tracking is lost (`ch_webxr51_angular_velocity_null_when_position_emulated`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** Throwing an object in a browser VR game produces an error or a wild throw after the controller loses positional tracking.
- **Root cause:** When WebXR returns an emulated position, XRPose.emulatedPosition is true and the linear and angular velocities are null.
- **Fix:** Before using controller velocity for a throw or gesture, check that the pose exists and is not emulated and that the velocity is available. If tracking is lost, cancel the velocity-based throw or use a safe fallback, and clear cached velocity when tracking resumes.
- **Self-check (runtime):** Perform throws with tracked poses, emulated poses, and null poses. Pass when: Only valid tracked velocities produce velocity-based throws, and no null velocity is read.
- **Micro-insights:** Synopsis: VR and WebXR input depends on device and tracking state (syn_D11_vr_w51). API names were checked against the specification sources named in this node.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-51-troubleshooting), [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/immersive-web/webxr/blob/0662ded8f98c60b8fb518e9650d9220ad2a3bfaf/index.bs)
- **Attribution:** immersive-web/webxr specification, licensed under the W3C Software and Document License; content paraphrased

### Web game controller input freezes or throws when player one disconnects (`ch_web51_gamepad_snapshot_null_slots`)
- **Platforms / Engine / Language:** web | `web` | js_ts
- **Symptom:** A browser game stores the gamepad object once and stops seeing input changes, or throws an error when the first controller is disconnected while another remains connected.
- **Root cause:** navigator.getGamepads returns a snapshot. Disconnected entries can be null while other controllers keep their original indices.
- **Fix:** Call navigator.getGamepads on every input update, skip null entries, and identify players by Gamepad.index rather than by position in a compacted list.
- **Self-check (runtime):** Connect two simulated gamepads, disconnect the first, and change input on the second. Pass when: The second controller keeps controlling the same player with current input, and no exception occurs.
- **Micro-insights:** Synopsis: Browser gamepads and pointer lock (syn_D11_web_w51). API names were checked against the specification sources named in this node.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/w3c/gamepad/blob/ee8c1dd960618d4f2c18e53d8e0854bc45fa2817/index.html)
- **Attribution:** w3c/gamepad specification, licensed under the W3C Software and Document License; content paraphrased

### Web game hover interface stops updating during pointer lock (`ch_web51_pointer_lock_hover_events_stop`)
- **Platforms / Engine / Language:** web | `web` | js_ts
- **Symptom:** While a browser game captures the mouse, interface elements relying on mouse enter, leave, or drag events stop responding.
- **Root cause:** During pointer lock, the browser does not dispatch events that depend on a cursor position, including mouseenter, mouseleave, mouseover, mouseout, drag, and drop.
- **Fix:** Drive aiming and any in-game reticle from movementX and movementY or a centered reticle while locked. Release pointer lock with document.exitPointerLock() when opening a menu that needs cursor interaction, and update state on pointerlockchange.
- **Self-check (runtime):** Lock the pointer, move the mouse, open the menu, and hover over a menu button. Pass when: The reticle follows mouse movement while locked, and menu hover works after the pointer is released.
- **Micro-insights:** Synopsis: Browser gamepads and pointer lock (syn_D11_web_w51). API names were checked against the specification sources named in this node.
- **Linked challenges:** `pairs_with` `ch_web_pointer_lock_rejected_after_escape_cooldown`: Both concern pointer lock changing which mouse events the game receives.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-51-troubleshooting)
- **Sources:** [1](https://github.com/w3c/pointerlock/blob/c2692a6b6016d67dd6b1e311e130f17a384826e8/index.html)
- **Attribution:** w3c/pointerlock specification, licensed under the W3C Software and Document License; content paraphrased

## Wave 55: Challenge Playbook & Micro-Insights

Added by Wave 55 thin-coverage research (January 2, 2027). Each entry mirrors its sharded micro-node and links to primary sources.

### Roblox UIDragDetector scripted drag handlers fail when referencing nonexistent Enum.UIDragDetectorDragSpace.Relative instead of DragRelativity (`ch_roblox55_uidragdetector_dragrelativity_vs_dragspace_enum`)
- **Platforms / Engine / Language:** roblox | `roblox` | luau
- **Symptom:** A scripted UIDragDetector following older docs throws an enum lookup error on Enum.UIDragDetectorDragSpace.Relative or jumps to absolute coordinates instead of applying relative offsets.
- **Root cause:** Enum.UIDragDetectorDragSpace only has Parent, LayerCollector, and Reference; relative offset behavior is controlled by DragRelativity = Enum.UIDragDetectorDragRelativity.Relative (corrected in Roblox/creator-docs#1580).
- **Fix:** Set detector.DragStyle = Enum.UIDragDetectorDragStyle.Scriptable and detector.DragRelativity = Enum.UIDragDetectorDragRelativity.Relative when a custom drag callback returns offsets relative to drag start.
- **Trade-off:** Setting DragRelativity explicitly avoids ambiguity between absolute target UDim2 positions and start-relative offsets.
- **Self-check (runtime):** Attach a Scriptable UIDragDetector with DragRelativity = Enum.UIDragDetectorDragRelativity.Relative to a Frame and drag it across the viewport. Pass when: The Frame tracks smoothly from its initial position with zero enum errors.
- **Playbooks:** [roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md](../../engines/roblox/LUAU_ARCHITECTURE_AND_PATTERNS.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/Roblox/creator-docs/pull/1580), [2](https://github.com/Roblox/creator-docs/commit/26fbd1d8fd42)
- **Attribution:** Roblox Creator Documentation, licensed CC BY 4.0; content paraphrased

### Godot XR Tools 2D Viewport-in-3D triggers double button presses in Godot 4.7+ and cancels toggle buttons (`ch_godotxr55_2d_viewport_in_3d_double_button_press_godot47`)
- **Platforms / Engine / Language:** vr | `godot` | gdscript
- **Symptom:** Clicking a UI Button inside a VR 2D-in-3D SubViewport fires pressed twice per click in Godot 4.7+, causing CheckButton and toggle buttons to immediately flip back to their original state.
- **Root cause:** Godot 4.7-dev5 added multitouch support to Buttons (godot#110893), and viewport_2d_in_3d_body.gd pushed both synthetic touch and mouse events without marking the touch event with InputEvent.DEVICE_ID_EMULATION.
- **Fix:** Update to Godot XR Tools 4.6.0-dev2 or later (pull request #795), which sets event.device = InputEvent.DEVICE_ID_EMULATION on synthetic touch events so Godot deduplicates mouse/touch emulation.
- **Trade-off:** None; restores single-activation clicks on 2D diegetic VR panels in Godot 4.7 and 4.8.
- **Self-check (runtime):** Point a VR controller at a toggle CheckButton inside a Viewport2Din3D on Godot 4.7+ and pull the trigger once. Pass when: The toggle button changes state once and pressed fires exactly once.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-55-troubleshooting), [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/GodotVR/godot-xr-tools/pull/795), [2](https://github.com/GodotVR/godot-xr-tools/commit/dc78c40876c2)
- **Attribution:** Godot XR Tools source and pull requests, licensed MIT; content paraphrased

### A-Frame screenshot component keyboard shortcuts fail because deferred setup binds onKeyDown after play() (`ch_aframe55_screenshot_component_keyboard_shortcuts_unbound`)
- **Platforms / Engine / Language:** vr, web | `web` | js_ts
- **Symptom:** Pressing A-Frame's built-in equirectangular or perspective screenshot hotkeys does nothing in scenes using the default screenshot component.
- **Root cause:** In src/components/scene/screenshot.js, deferred setup ran after play() had already registered the window keydown listener with an undefined/unbound onKeyDown handler.
- **Fix:** On A-Frame v1.8.0 and earlier, trigger screenshots programmatically via scene.components.screenshot.capture('perspective'). Pull request #5849 (merged on master after v1.8.0, unreleased) fixes listener binding order before play().
- **Trade-off:** None; restores built-in keyboard capture for VR marketing and debugging workflows.
- **Self-check (runtime):** Load an A-Frame scene and press Ctrl+Alt+S (perspective) or Ctrl+Alt+Shift+S (equirectangular). Pass when: The browser downloads a rendered PNG capture of the scene with no console errors.
- **Playbooks:** [vr/PLAYBOOK.md](../../engines/vr/PLAYBOOK.md#wave-55-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/aframevr/aframe/pull/5849), [2](https://github.com/aframevr/aframe/commit/0da7f61437ad)
- **Attribution:** A-Frame source and pull requests, licensed MIT; content paraphrased

### Babylon.js GUI percentage properties read back with IEEE-754 float noise ('7%' becomes '7.000000000000001%') (`ch_babylon55_gui_percentage_readback_float_noise`)
- **Platforms / Engine / Language:** web, mobile, vr | `babylon` | js_ts
- **Symptom:** Setting rectangle.width = '7%' or height = '57%' and reading it back returns '7.000000000000001%' or '56.99999999999999%', breaking equality checks, serialization diffs, and UI inspector bindings.
- **Root cause:** ValueAndUnit converted percentage strings by dividing by 100 and multiplying by 100 on readback without rounding IEEE-754 representation drift.
- **Fix:** On Babylon.js 9.40.0 and earlier, compare numeric values with an epsilon or format with toFixed(). Pull request #19427 (merged on master after 9.40.0, unreleased) eliminates float noise when reading percentages back in ValueAndUnit.
- **Trade-off:** Serialized GUI layouts stay deterministic and human-readable.
- **Self-check (runtime):** Assign rect.width = '7%' and rect.height = '57%' on a Babylon GUI Rectangle and read both properties back. Pass when: rect.width === '7%' and rect.height === '57%' exactly.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/pull/19427), [2](https://github.com/BabylonJS/Babylon.js/commit/37f90a5a2551)
- **Attribution:** Babylon.js source and pull requests, licensed Apache-2.0; content paraphrased

### Babylon.js GUI Grid percentage rows and columns round independently and overflow or underflow the container (`ch_babylon55_gui_grid_rounded_rows_overflow_container`)
- **Platforms / Engine / Language:** web, mobile, vr | `babylon` | js_ts
- **Symptom:** A 200px tall Babylon.js GUI Grid with 3 equal 1/3 rows allocates 67px each (201px total), causing the final row to clip or overflow 1px past the container edge.
- **Root cause:** grid.pure.ts rounded each percentage row height and column width independently instead of rounding cumulative track endpoints.
- **Fix:** On Babylon.js 9.40.0 and earlier, use explicit pixel tracks or add 1px padding for exact-fit borders. Pull request #19428 (merged on master after 9.40.0, unreleased) rounds cumulative row/column endpoints so rounded track sizes sum tightly to the grid.
- **Trade-off:** Adjacent tracks may differ by 1px to absorb fractional remainders, eliminating cumulative overflow.
- **Self-check (runtime):** Create a 200px Babylon GUI Grid with three 1/3 rows and sum the computed pixel heights of all three rows. Pass when: The summed row heights equal exactly 200px with zero overflow.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/pull/19428), [2](https://github.com/BabylonJS/Babylon.js/commit/f8db3bf139aa)
- **Attribution:** Babylon.js source and pull requests, licensed Apache-2.0; content paraphrased

### Babylon.js AdvancedDynamicTexture.dispose() leaks global window clipboard listeners if disposed while InputText has focus (`ch_babylon55_adt_dispose_leaks_window_clipboard_listeners`)
- **Platforms / Engine / Language:** web, mobile, vr | `babylon` | js_ts
- **Symptom:** Disposing a GUI AdvancedDynamicTexture while an InputText control is focused leaves copy/cut/paste event listeners attached to window, leaking the disposed texture and firing stale handlers on later keystrokes.
- **Root cause:** InputText registered clipboard listeners on window when focused and only removed them on blur; AdvancedDynamicTexture.dispose() never called unRegisterClipboardEvents().
- **Fix:** On Babylon.js 9.40.0 and earlier, call adt.unRegisterClipboardEvents() explicitly before adt.dispose(). Pull request #19408 (merged on master after 9.40.0, unreleased) invokes this.unRegisterClipboardEvents() inside dispose().
- **Trade-off:** None; guarantees clean teardown when switching HUD scenes or menus.
- **Self-check (runtime):** Focus an InputText inside an AdvancedDynamicTexture, call adt.dispose() without blurring first, and trigger a Ctrl+C / copy event on window. Pass when: No clipboard handler from the disposed ADT fires and the ADT can be garbage-collected.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/pull/19408), [2](https://github.com/BabylonJS/Babylon.js/commit/95a5a7306e56)
- **Attribution:** Babylon.js source and pull requests, licensed Apache-2.0; content paraphrased

### Babylon.js GUI Slider snaps steps relative to 0 instead of minimum and emits floating-point noise (`ch_babylon55_gui_slider_step_snapping_drifts_from_minimum`)
- **Platforms / Engine / Language:** web, mobile, vr | `babylon` | js_ts
- **Symptom:** A settings Slider with a non-zero minimum (e.g., minimum = 0.5, step = 0.2) snaps to off-grid values like 0.6000000000000001 instead of 0.5, 0.7, 0.9.
- **Root cause:** BaseSlider._updateValueFromPointer snapped pointer positions using Math.round(value / step) * step anchored at 0 rather than minimum, without stripping float precision noise.
- **Fix:** On Babylon.js 9.40.0 and earlier, quantize slider values relative to slider.minimum in onValueChangedObservable. Pull request #19361 (merged on master after 9.40.0, unreleased) snaps steps from minimum and drops floating-point noise.
- **Trade-off:** Prevents ugly decimal readouts in volume, sensitivity, and FOV settings sliders.
- **Self-check (runtime):** Create a Slider with minimum = 0.5, maximum = 1.5, step = 0.2, drag across its range, and inspect emitted values. Pass when: Every emitted value lies cleanly on minimum + k * step with no trailing floating-point digits.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/BabylonJS/Babylon.js/pull/19361), [2](https://github.com/BabylonJS/Babylon.js/commit/88508cb9c98a)
- **Attribution:** Babylon.js source and pull requests, licensed Apache-2.0; content paraphrased

### Three.js OrbitControls leaves touch interaction state stuck after a pinch gesture when touches.ONE is null (`ch_threejs55_orbitcontrols_touch_state_stuck_when_one_finger_disabled`)
- **Platforms / Engine / Language:** web, mobile | `threejs` | js_ts
- **Symptom:** On touch devices where one-finger orbit is disabled (controls.touches.ONE = null) so two-finger gestures control the camera, lifting one finger from a pinch leaves OrbitControls stuck in a stale touch state.
- **Root cause:** onPointerUp() re-invoked onTouchStart() for the remaining finger, which failed to reset internal state to STATE.NONE when touches.ONE was disabled.
- **Fix:** Update to Three.js r188 or later (pull request #34651), which resets OrbitControls state cleanly when the one-finger touch action is disabled.
- **Trade-off:** None; prevents mobile touch lockups in maps and dual-gesture web games.
- **Self-check (runtime):** Set controls.touches.ONE = null on a touch device, perform a two-finger pinch, lift one finger, then drag the remaining finger. Pass when: OrbitControls resets to STATE.NONE and does not pan/dolly spuriously on the remaining single finger.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-55-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/pull/34651), [2](https://github.com/mrdoob/three.js/commit/f23d64ca1179)
- **Attribution:** Three.js source and pull requests, licensed MIT; content paraphrased

### Three.js OrbitControls.disconnect() fails to remove its window keyup listener (`ch_threejs55_orbitcontrols_disconnect_leaks_keyup_listener`)
- **Platforms / Engine / Language:** web | `threejs` | js_ts
- **Symptom:** Temporarily detaching or disposing OrbitControls via disconnect() leaves a dangling keyup event listener on window, causing leaked references and stray state mutations.
- **Root cause:** OrbitControls.disconnect() unregistered pointer, wheel, and keydown listeners but omitted removing the keyup listener.
- **Fix:** Update to Three.js r188 or later (pull request #34504), which removes the keyup listener and resets control state consistently inside disconnect().
- **Trade-off:** None; ensures clean camera-controller swapping between gameplay and UI modes.
- **Self-check (runtime):** Call controls.listenToKeyEvents(window), then controls.disconnect(), and inspect active window keyup listeners in DevTools. Pass when: Zero OrbitControls keyup listeners remain attached after disconnect().
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/mrdoob/three.js/pull/34504), [2](https://github.com/mrdoob/three.js/commit/93a6ec199058)
- **Attribution:** Three.js source and pull requests, licensed MIT; content paraphrased

### Phaser MouseManager.stopListeners() leaves the canvas wheel listener attached after game teardown (`ch_phaser55_mousemanager_stop_listeners_leaks_wheel_handler`)
- **Platforms / Engine / Language:** web | `phaser` | js_ts
- **Symptom:** Destroying and recreating a Phaser.Game inside a single-page web app accumulates duplicate canvas wheel listeners, causing doubled zoom/scroll inputs and leaking the old game instance.
- **Root cause:** MouseManager.stopListeners() removed mouse event listeners on the canvas but never removed the wheel listener registered with onMouseWheel.
- **Fix:** Update to Phaser v4.3.0 or later (pull request #7344), which removes the canvas wheel listener with the matching onMouseWheel callback during MouseManager.stopListeners().
- **Trade-off:** None; prevents input duplication in SPA-embedded web games.
- **Self-check (runtime):** Mount and destroy a Phaser.Game instance twice on the same page, then dispatch a wheel event on the canvas. Pass when: Only the active MouseManager receives the wheel event and zero listeners from destroyed instances fire.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/phaserjs/phaser/pull/7344), [2](https://github.com/phaserjs/phaser/commit/1d7b14a26a56)
- **Attribution:** Phaser source and pull requests, licensed MIT; content paraphrased

### PixiJS decorative overlay with eventMode 'passive' still blocks clicks on objects behind it when nested under an interactive parent (`ch_pixijs55_passive_overlay_blocks_hit_testing_under_interactive_parent`)
- **Platforms / Engine / Language:** web, mobile | `pixijs` | js_ts
- **Symptom:** A HUD vignette, badge, or decorative overlay set to eventMode = 'passive' swallows pointer clicks meant for buttons behind it.
- **Root cause:** In PixiJS v8, eventMode: 'passive' suppresses emitting events on the node itself but still allows hit testing to traverse it and its children when an ancestor is interactive (clarified in v8.24.0 via pull request #12542).
- **Fix:** Set eventMode = 'none' (not 'passive') on purely decorative overlays that must never intercept or block pointer hit testing.
- **Trade-off:** Setting eventMode = 'none' also skips hit testing for all descendants of that container, improving pointer-move performance.
- **Self-check (runtime):** Place a decorative Sprite overlay on top of a clickable Button inside an interactive Container, set overlay.eventMode = 'none', and click through it. Pass when: The underlying Button receives pointerdown/pointertap cleanly.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/pixijs/pixijs/pull/12542), [2](https://github.com/pixijs/pixijs/commit/06516aa3be49)
- **Attribution:** PixiJS source and pull requests, licensed MIT; content paraphrased

### Godot SpinBox breaks Tab keyboard focus navigation in forms and settings menus (`ch_godot55_spinbox_breaks_tab_keyboard_focus_navigation`)
- **Platforms / Engine / Language:** pc, web, mobile | `godot` | cpp, gdscript
- **Symptom:** Pressing Tab to navigate through a settings panel or form gets stuck on or skips past SpinBox controls instead of cycling smoothly to the next focusable Control.
- **Root cause:** SpinBox wraps an internal LineEdit whose focus neighbors and focus forwarding did not propagate Tab navigation cleanly with the parent SpinBox control.
- **Fix:** On Godot 4.8-stable and earlier, wire focus_next/focus_previous explicitly on spin_box.get_line_edit(). Pull request #125779 (merged on master after 4.8-stable, unreleased) fixes Tab focusing on SpinBox natively.
- **Trade-off:** Restores WCAG-friendly keyboard-only navigation across numeric settings UIs.
- **Self-check (runtime):** Build a settings VBoxContainer with a Button, SpinBox, and second Button, then press Tab and Shift+Tab repeatedly. Pass when: Focus moves cleanly Button -> SpinBox -> Button and back without trapping or skipping.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/125779), [2](https://github.com/godotengine/godot/commit/60330438fd05)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### Godot SplitContainerDragger breaks mouse dragging when OS accessibility (AccessKit) is active (`ch_godot55_splitcontainer_dragger_broken_when_accessibility_active`)
- **Platforms / Engine / Language:** pc | `godot` | cpp
- **Symptom:** Players or creators running a screen reader or OS accessibility service cannot drag SplitContainer dividers with the mouse.
- **Root cause:** SplitContainerDragger only acquires keyboard focus when accessibility is active, and the focus-gain interaction interfered with pointer drag event handling in scene/gui/split_container.cpp.
- **Fix:** Update to Godot 4.8-stable or later (pull request #125772), which fixes SplitContainerDragger mouse dragging while accessibility is active.
- **Trade-off:** Preserves both keyboard-accessible divider adjustment and standard mouse dragging simultaneously.
- **Self-check (runtime):** Enable OS accessibility/screen reader, launch a Godot scene with an HSplitContainer, and drag the divider with the mouse. Pass when: The SplitContainer divider tracks the mouse smoothly without losing capture.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-55-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/125772), [2](https://github.com/godotengine/godot/commit/e02e28e3296b)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### Godot on Windows fails to activate IME text composition inside non-focusable popups (search/filter overlays) (`ch_godot55_windows_ime_fails_on_non_focusable_popups`)
- **Platforms / Engine / Language:** pc | `godot` | cpp
- **Symptom:** Players using CJK (Chinese, Japanese, Korean) IMEs on Windows cannot type composed characters into text fields hosted inside non-focusable popup windows.
- **Root cause:** Windows IME requires an OS-focused HWND to activate, and display_server_windows.cpp attempted to attach IME state to the non-focusable popup HWND instead of its focusable parent window.
- **Fix:** Update to Godot 4.8-stable or later (pull request #121033), which attaches IME activation and processing to the focusable parent window when the target popup is non-focusable.
- **Trade-off:** None; unlocks CJK search, chat, and naming popups on Windows.
- **Self-check (runtime):** On Windows with Japanese/Chinese IME enabled, open a non-focusable PopupPanel containing a LineEdit and type composed characters. Pass when: The IME candidate window appears and committed text is inserted into the LineEdit.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-55-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/121033), [2](https://github.com/godotengine/godot/commit/f46e001ec575)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### Godot on Linux X11 stops parent PopupMenu from reacting to clicks after closing a nested popup with active IME (`ch_godot55_x11_nested_popup_ime_blocks_parent_popup_clicks`)
- **Platforms / Engine / Language:** pc | `godot` | cpp
- **Symptom:** On Linux X11 with embed_subwindows disabled, closing a submenu whose search bar was focused leaves the parent PopupMenu unresponsive to mouse clicks.
- **Root cause:** display_server_x11.cpp failed to restore X11 input focus to the parent popup window when tearing down a nested popup that had an active IME context.
- **Fix:** Update to Godot 4.8-stable or later (pull request #124841), which returns X11 focus to the parent popup on nested popup close.
- **Trade-off:** None; prevents dead menus on multi-window Linux desktop builds.
- **Self-check (runtime):** On Linux X11 with embed_subwindows = false, open a PopupMenu -> nested submenu with a focused LineEdit -> close submenu -> click an item in the parent PopupMenu. Pass when: The parent PopupMenu immediately responds to mouse clicks.
- **Playbooks:** [godot/PLAYBOOK.md](../../engines/godot/PLAYBOOK.md#wave-55-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/godotengine/godot/pull/124841), [2](https://github.com/godotengine/godot/commit/0750efa94087)
- **Attribution:** Godot Engine source and pull requests, licensed MIT; content paraphrased

### Bevy InteractionDisabled blocks widget activation but still allows hover, tooltips, text selection, and keyboard focus (`ch_bevy55_interaction_disabled_still_allows_hover_and_focus`)
- **Platforms / Engine / Language:** pc, web, mobile | `bevy` | rust
- **Symptom:** Developers assume adding InteractionDisabled to a Bevy UI widget removes it from keyboard Tab focus and hover/tooltip queries, leading to unexpected focus stops or missing disabled-reason tooltips.
- **Root cause:** By design (mirroring HTML aria-disabled and clarified in crates/bevy_ui/src/interaction_states.rs via pull request #27171, merged on main after v0.20.1), InteractionDisabled prevents activation and external value changes while still allowing hover, tooltips, cursor/text selection, and keyboard focus managed by bevy_input_focus.
- **Fix:** Keep InteractionDisabled on widgets when players should still read disabled-reason tooltips or copy text via screen readers; explicitly exclude the entity from bevy_input_focus if you want Tab navigation to skip it.
- **Trade-off:** Preserves accessibility discoverability (explaining why a button is disabled) instead of silently hiding controls from keyboard/screen-reader users.
- **Self-check (runtime):** Attach InteractionDisabled to a Bevy UI button with a tooltip, Tab to it, hover it, and press Enter/Click. Pass when: Hover tooltip and focus work for accessibility, while the button's activation handler does NOT fire.
- **Playbooks:** [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-55-troubleshooting), [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-55-troubleshooting)
- **Sources:** [1](https://github.com/bevyengine/bevy/pull/27171), [2](https://github.com/bevyengine/bevy/commit/a0bf1e7780dd)
- **Attribution:** Bevy Engine source and pull requests, dual-licensed MIT or Apache-2.0; content paraphrased

## Wave 56: Challenge Playbook & Micro-Insights

Added by Wave 56 thin-coverage research (January 2, 2027). Each entry mirrors its sharded micro-node and links to primary sources.

### libGDX password TextField shows a missing-glyph box instead of a bullet (`fm_libgdx56_textfield_default_password_bullet_is_windows_1252`)
- **Platforms / Engine / Language:** pc, mobile, web | `libgdx` | java_kotlin
- **Symptom:** A password field masks input with a missing-character box or nothing, especially with fonts rendered from glyphs.
- **Root cause:** The default password character was code point 149 (0x0095), a bullet in Windows-1252 but a control character in Unicode (libgdx/libgdx issue #7809).
- **Fix:** Update to libGDX 1.14.2 or later, which includes pull request #7810 and defaults to U+2022. On older versions call setPasswordCharacter('\u2022'). The default BitmapFont cannot show U+2022 unless that glyph is added to the font.
- **Trade-off:** Fonts without a bullet glyph still need the glyph added.
- **Self-check (runtime):** Type into a password TextField using the default settings and inspect the masking characters. Pass when: Each masked character is drawn as a bullet, not a missing-glyph box.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-56-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-56-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/issues/7809), [2](https://github.com/libgdx/libgdx/pull/7810)
- **Attribution:** libGDX source, issues and pull requests, licensed Apache-2.0; content paraphrased

### libGDX Android reports a keyboard height change on the first layout before the keyboard moves (`fm_libgdx56_android_keyboard_height_first_change_is_relayout`)
- **Platforms / Engine / Language:** mobile | `libgdx` | java_kotlin
- **Symptom:** UI that moves above the on-screen keyboard jumps or misreports height when the keyboard observer starts.
- **Root cause:** KeyboardHeightObserver had no cached orientation at startup, so the first internal relayout looked like a real keyboard change (libgdx/libgdx pull request #7743).
- **Fix:** Update to libGDX 1.14.2 or later, which includes pull request #7743 and initializes the cached orientation at startup.
- **Trade-off:** None.
- **Self-check (runtime):** Start a screen with the keyboard observer, then open and close the keyboard and log reported heights. Pass when: The first reported change matches a real keyboard show or hide, not the initial relayout.
- **Playbooks:** [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/pull/7743)
- **Attribution:** libGDX source, issues and pull requests, licensed Apache-2.0; content paraphrased

### libGDX TextField cursor drifts when a ChangeListener cancels cut, paste or delete (`fm_libgdx56_textfield_cursor_moves_before_change_accepted`)
- **Platforms / Engine / Language:** pc, mobile, web | `libgdx` | java_kotlin
- **Symptom:** If a ChangeListener cancels a text change, the text stays the same but the cursor or selection moves to where the edit would have left it.
- **Root cause:** cut(), paste() and delete() updated cursor and selection before checking that changeText() accepted the change (libgdx/libgdx pull request #7747).
- **Fix:** Update to libGDX 1.14.2 or later, which includes pull request #7747 and updates cursor and selection only when changeText() returns true.
- **Trade-off:** None.
- **Self-check (runtime):** Add a ChangeListener that cancels the event, then cut, paste and delete in the TextField. Pass when: The cursor and selection stay where they were when the change is cancelled.
- **Playbooks:** [webgl/PLAYBOOK.md](../../engines/webgl/PLAYBOOK.md#wave-56-troubleshooting), [mobile/PLAYBOOK.md](../../engines/mobile/PLAYBOOK.md#wave-56-troubleshooting), [pc/PLAYBOOK.md](../../engines/pc/PLAYBOOK.md#wave-56-troubleshooting)
- **Sources:** [1](https://github.com/libgdx/libgdx/pull/7747)
- **Attribution:** libGDX source, issues and pull requests, licensed Apache-2.0; content paraphrased
