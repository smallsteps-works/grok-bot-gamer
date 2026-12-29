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
- **Sources:** [1](https://web.archive.org/web/20260501085728/https://devforum.roblox.com/t/active-property-does-not-sink-input-on-some-devices/3384140/) [2](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/GuiObject.yaml)
- **Linked challenges:** `fails_via` `fm_swallowed_taps_overlay`: Overlay hit-testing mistakes either leak clicks through or swallow them.; `pairs_with` `ch_roblox_touch_mouse_sink_difference`: Sinking differs between mouse and touch.
- **Evidence prior:** measured postmortem or peer consensus, validity 0.86, novelty 0.78.

### Roblox GUI behaves differently for mouse and touch (`ch_roblox_touch_mouse_sink_difference`)
- **Symptom:** A menu works with a mouse in Studio but blocks touches or camera drags on phones.
- **Fix:** Test GUI hit-testing with the Device Emulator and on real phones, not only with a mouse; check ancestor containers for unexpected sinking on touch.
- **Concrete settings & micro-insights:**
  - DevForum (Nov 2025): a Frame with Active true sinks input and prevents its parent GuiButton's activation when input is Touch, but not when input is Mouse; setting the child differently made both fire.
  - Reply: on mobile (Android and iOS) a CanvasGroup with Active false sank touch input over a large part of the right side of the screen, leaving less room to move the camera, even though child frames and buttons behaved as expected.
- **Trade-off:** Mouse testing is fast but misses touch-only sinking; device testing costs time.
- **Sources:** [1](https://web.archive.org/web/20260904141746/https://devforum.roblox.com/t/inconsistent-guiobject-input-mouse-vs-touch/4044311)
- **Linked challenges:** `pairs_with` `ch_roblox_gui_active_sink`: Active/InputSink behaviour is platform dependent.; `pairs_with` `ch_mobile_agent_emulator_feedback_loop`: Device emulator checks catch touch-only UI bugs (D17).
- **Evidence prior:** single practitioner report, validity 0.68, novelty 0.74.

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

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_hud_mobile`, `qr_genre_defaults` (Triggers B & C).
- **Detailed References:** [GENRE_UX_CONVENTIONS.md](../../engines/roblox/GENRE_UX_CONVENTIONS.md) · [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [AI_SKILLS_AND_KNOWLEDGE.md](../../engines/roblox/AI_SKILLS_AND_KNOWLEDGE.md)
- **Challenge Nodes:** `ch_gamepad_menu_focus`, `ch_subtitle_caption_readability`, `ch_ui_contrast_color_cues`, `ch_input_accessibility_options`, `ch_mobile_cutout_safe_area` (look up with `scripts/qr.py --id` or `--neighbors`).
