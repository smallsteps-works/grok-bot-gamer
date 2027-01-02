# Roblox Engine Pack — Genre UX Conventions (Smart-Defaults Doctrine)

> **Engine Pack:** `engines/roblox/` (Phase 1)  
> **Applies to:** [Stage 1 (Concept & GDD), Stage 3 (Greybox MVP), Stage 6 (UI / UX, Mobile-First), Stage 11 (Playtesting)](../../lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md)  
> **Core Protocols Enforced:** [Core Principle #0 (Zero-Overwhelm Card-First UX), Protocol 5 (Playtest & Legibility Gate), Protocol 10 (First-Principles Design Loop)](../../GAMING_BOT_OPERATING_MANUAL.md)  
> **Researched:** December 27, 2026 — grounded in official Roblox Creator Hub guidance ([UI position, size, reserved zones & thumb zones](https://create.roblox.com/docs/ui/position-and-size), [screen insets & safe areas](https://create.roblox.com/docs/ui/on-screen-containers), [adaptive design](https://create.roblox.com/docs/production/publishing/adaptive-design), [onboarding techniques](https://create.roblox.com/docs/production/game-design/onboarding-techniques), `UserInputService.PreferredInput`) plus live Roblox phone playtesting of round-based party games and lane runners.

Related chapters:
- [GENRE_KITS_AND_CHARACTERS.md](GENRE_KITS_AND_CHARACTERS.md) — which official template or permissive kit to start each genre from
- [DESIGN_NETCODE_MONETIZATION_LIVEOPS.md](DESIGN_NETCODE_MONETIZATION_LIVEOPS.md) — genre core loops (§1.1), the First-60-Seconds FTUE timeline (§1.2), and cross-platform input (§4.4)
- [ASSETS_3D_VFX_AUDIO_UI.md](ASSETS_3D_VFX_AUDIO_UI.md) — UI kits, icons, and sound effects for HUD and feedback
- [LUAU_ARCHITECTURE_AND_PATTERNS.md](LUAU_ARCHITECTURE_AND_PATTERNS.md) — Tier 0 boot-integrity gate that keeps HUD and remotes alive
- [Cross-Engine §6](../CROSS_ENGINE_ASSETS_AND_PUBLISHING.md#6-ai-creative-review-game-feel--playtest-checks-smart-defaults) — engine-agnostic game-feel, animation, edge-case route, HUD-stress, and independent-review checks

---

## ⭐ The Smart-Defaults Doctrine (Read First)

**Low-bandwidth creators — kids, beginners, or anyone who can feel that a game is "off" but can't easily say why — should automatically get a game that already meets what Roblox players expect, right out of the box.**

1. **The creator brings 1–2 unique creative ideas.** That is all they need to contribute: the fun twist, the theme, the characters, the joke. The bot never asks them to design lobbies, queue pads, camera locks, HUD layouts, or thumb zones from scratch.
2. **The bot silently applies every convention in this guide by default.** Pick the genre, then apply Section 1 (cross-genre ergonomics) plus the matching genre block in Section 2 — without asking permission for standard things players already expect.
3. **Deviate only when the creator explicitly asks for something different.** If they ask for free spinning on a track or no lobby, honor it and note the deviation in `GAME_SPEC.md`. Otherwise the default stands.
4. **Never quiz the creator about conventions.** Do not turn these defaults into decision cards. Cards stay reserved for the creator's own creative choices (Core Principle #0).
5. **Check before saying "ready to test."** Run the Section 3 pre-ship checklist silently, fix any "no", and only then send the playtest link.

**How to use this guide during spec & build:**
- **Spec phase:** identify the genre (or the closest mix), and record in `GAME_SPEC.md`: *"Smart defaults applied: <genre> conventions from GENRE_UX_CONVENTIONS.md"*, plus any explicit creator deviations.
- **Build phase:** implement Section 1 + the genre block as acceptance criteria, alongside the genre starter kit from [GENRE_KITS_AND_CHARACTERS.md](GENRE_KITS_AND_CHARACTERS.md).
- **Playtest phase:** verify on a phone-sized touch layout first, then PC, then gamepad/console.

---

## 1. Cross-Genre Roblox Ergonomics (Mobile, Tablet, PC & Console)

### 1.1 Mobile HUD & Touch Ergonomics (Mandatory)

Most Roblox players play on phones and tablets, so **mobile is the primary layout**, and PC/console adapt from it.

| Rule | Smart Default |
|---|---|
| **Thumb zones** | **Left thumb = movement** (the default virtual thumbstick in the bottom-left). **Right thumb = jump + 1–3 primary action buttons** clustered beside the default jump button in the bottom-right. Roblox's own UI guidance notes the default controls already occupy the bottom-left and bottom-right corners, and that frequently used buttons must stay within easy thumb reach. |
| **Top bar = status only** | Put compact, glanceable status pills (coins, round timer, stage counter) along the top, inside the safe area. Keep them small and non-blocking. |
| **Settings / Shop / Mute placement** | Place secondary buttons (Settings, Shop, Audio mute) along a screen edge or in a small side stack **away from the two thumb-action corners**, so a movement or jump never opens them by accident. They must stay reachable, just not in the path of constant thumb motion. |
| **Tablet reach** | Comfortable reach differs between phones and tablets: a button 40% below the top edge can be reachable on a phone but a stretch on a tablet. Anchor custom action buttons relative to the default jump button rather than to the top of the screen. |
| **Tap target size** | Minimum **44–52px** for any tappable control; **~48–60px** for primary action buttons. Leave clear spacing (about 8–12px) between neighboring buttons so thumbs never fat-finger the wrong one. |
| **Reserved corners** | Never place important information or custom buttons on top of the default movement and jump controls. |
| **Contextual actions** | Don't keep a permanent "Open" button on screen. Use a `ProximityPrompt` that appears only when the character is near the door, chest, or NPC. |

#### Strict `ZIndex` / `DisplayOrder` Separation (Tap-Swallowing Bug Guard)

A common live bug: an invisible full-screen frame (movement pad, swipe detector, modal backdrop, or tutorial overlay) sits above the HUD and **silently swallows taps** on buttons like Settings, Shop, or Mute.

- Set **`Active = false`** on every non-interactive container, overlay, backdrop decoration, and layout frame. Only real buttons and intentional input surfaces should be `Active = true`.
- Put full-screen input surfaces (swipe lanes, drag areas) in a **lower `DisplayOrder` `ScreenGui`** than the HUD controls, or give HUD buttons a higher `ZIndex` than any overlapping frame.
- A modal backdrop may block the game world, but the modal's own close button and other escape routes must stay on top and clickable.
- **Verify on a touch layout:** in Studio's Device Emulator, tap every HUD button (Settings, Shop, Mute, close buttons) while the movement and swipe layers are present. If any tap does nothing, a frame above it is swallowing input.
- Suggested layer order (low to high): world-space billboards, full-screen input surfaces, gameplay HUD, top-bar status, modals/menus, toasts/notifications.

#### Safe Areas & Top Bar

- Keep interactive HUD inside the safe area: leave `ScreenGui.ScreenInsets` at its default **`CoreUISafeInsets`**, which keeps UI clear of the Roblox top-bar buttons and device cutouts (notch / Dynamic Island).
- Use `DeviceSafeInsets` only when UI intentionally sits in the top-bar band but must still avoid cutouts. Use `None` only for non-interactive backgrounds.
- Avoid `IgnoreGuiInset = true` for interactive buttons; it can push controls under the Roblox top bar or a notch.

#### Cross-Device Input Adaptation

- Detect the active input with **`UserInputService.PreferredInput`** (which input the player is currently using: keyboard/mouse, touch, or gamepad) and listen for changes, rather than assuming from `TouchEnabled` / `GamepadEnabled` alone. A tablet with a keyboard, or a PC with a controller, can switch mid-session.
- **Mobile:** show touch action buttons; hide keyboard key hints.
- **PC:** hide touch-only buttons; show short key hints (e.g., `Shift`, `E`) where helpful.
- **Console / gamepad:** hide touch buttons; show gamepad glyphs (e.g., `ButtonA`), and make menus navigable with D-pad / stick focus.
- Build actions on the **Input Action System (IAS)** so one action maps to keyboard, touch, and gamepad (see [DESIGN_NETCODE_MONETIZATION_LIVEOPS.md](DESIGN_NETCODE_MONETIZATION_LIVEOPS.md) §4.4).
- Use `Scale`-based sizing with `UIAspectRatioConstraint` / `UISizeConstraint`, and keep text readable on the smallest phone.

### 1.2 First-30-Seconds Onboarding (All Genres)

- **No text walls.** Players skip or ignore long instructions. Teach by doing.
- **Visual world-space cues over modal tutorials:** bouncing arrows, a glowing trail or floor pad leading to the first action, `Highlight` outlines on the first object to touch, `ProximityPrompt` labels, and an in-world sign placed in the spawn sightline.
- **Instant playability:** the player can move and do the core action within seconds of spawning. A welcome card, if used, is short, dismissible in one tap, and never blocks movement afterward.
- **Contextual, timed hints:** show a hint only when the player hesitates or reaches the relevant moment, and remove it once they succeed.
- **First reward fast:** pair the first action with a concrete reward and feedback (sound, particles, number pop). See the First-60-Seconds timeline in [DESIGN_NETCODE_MONETIZATION_LIVEOPS.md](DESIGN_NETCODE_MONETIZATION_LIVEOPS.md) §1.2.

---

## 2. Genre-by-Genre Player-Expected Conventions

Each genre lists **Lobby / Entry**, **Camera & Movement**, **Core Loop & World Cues**, **HUD Layout**, and **"Don't Do This"** anti-patterns. Apply them by default.

### 2.1 Round-Based / Party / Playground Games
*(Red Light Green Light-style games, survival rounds, minigame rotations, tag)*

- **Lobby / Entry:**
  - Spawning puts the player in a **free-roam lobby**. Dismissing a welcome card lets the player **roam the lobby first**. It never yanks them straight into a match.
  - A **glowing floor Play Zone / queue pad** is the way into a match. Standing on it shows a visible **countdown** and **player count** (e.g., *"Starting in 12… 3/8 players"*), then transports queued players into the match together.
  - Stepping off the pad leaves the queue, with clear feedback.
- **Camera & Movement:** normal 360° free camera and movement in the lobby. In a match, follow that match's genre rules (for example, forward-locked on a track; see §2.2).
- **Core Loop & World Cues:**
  - Round rules are shown visually at match start (a short banner or in-world sign, not a paragraph).
  - Eliminated players switch to **spectator mode** with **Next / Previous player** buttons, or wait in the lobby. Never a frozen camera or a stuck screen.
  - Round end shows a **winner podium / celebration** with results, then **returns everyone to the lobby** automatically.
- **HUD Layout:** **intermission / round timer at top-center**, with round status text under it ("Green Light!", "Hide!"); alive/eliminated count as a small pill; spectator controls near the bottom center, only while spectating.
- **Don't Do This:**
  - Teleporting new players into an in-progress match on join.
  - Starting a match the instant a welcome card is closed.
  - Invisible or unlabeled queue areas.
  - Leaving eliminated players on a static screen with no spectate or return option.

### 2.2 Lane Runners / Track Racers / Driving Games

- **Lobby / Entry:** free-roam lobby or garage; race entry via a queue pad or start gate with a countdown (same pattern as §2.1).
- **Camera & Movement:**
  - **On the track, lock the character facing forward** down the track. When switching lanes, add only a subtle **~5° yaw lean** toward the new lane, then settle back to forward.
  - **In lobbies and hubs, keep 360° free-roam** and a free camera.
  - The chase camera sits **slightly elevated and behind**, with clear forward sightlines; add a subtle **FOV widening** as speed increases.
  - **Generous input buffering** for lane changes and jumps, so a slightly early swipe or key press still registers.
  - **Mobile:** horizontal **swipe** to change lanes, plus optional **left / right buttons**. PC: A/D or arrow keys. Gamepad: stick or D-pad.
- **Core Loop & World Cues:** readable obstacles with clear silhouettes and color coding; coins or pickups placed along lanes as a guide; a visible finish line with a celebration (confetti, sound, results).
- **HUD Layout:** **lap / distance progress bar** at top-center; speed or score pill at the top; lane buttons (if used) low on the left and right edges, clear of the jump button.
- **Don't Do This:**
  - Letting the character spin freely or face sideways while running the track.
  - Locking the camera in the lobby.
  - Camera angles that hide upcoming obstacles.
  - Dropping lane inputs pressed just before a landing or before an animation ends.

### 2.3 Obbies (Obstacle Courses)

- **Lobby / Entry:** spawn at Stage 1 or at the last saved checkpoint; optional stage-select area.
- **Camera & Movement:**
  - Support **Shift Lock on PC** and provide a **mobile Shift Lock toggle** for precise jumps.
  - **Coyote time** (a short grace window to jump just after leaving a platform) and **jump buffering** (a jump pressed just before landing fires on landing).
- **Core Loop & World Cues:**
  - **Instant, zero-latency respawn** at the last checkpoint after falling or touching a hazard.
  - **Checkpoints are unmistakable:** glowing or color-changing pads, an **audio chime**, and a particle pop when reached.
  - Hazards look dangerous (consistent colors and materials) and safe platforms look safe.
- **HUD Layout:** **stage counter** (e.g., *"Stage 7 / 25"*) at top-center; optional **stage selector / skip** menu behind one button; a timer for speedrun modes.
- **Don't Do This:**
  - Respawning at the very start after every fall.
  - Checkpoints that look the same before and after activation.
  - Delayed respawns or long fade-to-black waits.
  - Hidden kill bricks that look like normal floor (unless traps are the explicit theme, and even then give fair tells).

### 2.4 Tycoons

- **Lobby / Entry:** give each player a **clearly owned plot/base** on join, with the owner's name shown; spawn the player at or facing their own plot.
- **Camera & Movement:** free 360° roam; lay out plots so the next purchase is visible from the previous one.
- **Core Loop & World Cues:**
  - **Glowing, color-coded floor purchase buttons** with a floating **billboard showing the item name and cost**. Affordable buttons look active (e.g., green); unaffordable ones look dim or red.
  - **Step on to buy:** the purchase triggers a satisfying **build animation and chime**.
  - A **collector pad** with a floating **cash display** showing uncollected money.
  - A **guide arrow or beam** points to the next affordable upgrade.
  - Clear **rebirth** and **auto-collect** progression, with the rebirth requirement and reward shown before confirming.
- **HUD Layout:** cash total at the top; rebirth count / multiplier pill; shop behind one button placed away from the thumb corners.
- **Don't Do This:**
  - Purchase buttons with no price or name.
  - Long dead time with nothing to do between purchases (add collection runs or small active tasks).
  - Letting players buy on, or grief, another player's plot.
  - A rebirth that wipes progress without clearly showing what is gained.

### 2.5 Simulators / Clickers / Pet Collectors

- **Lobby / Entry:** spawn in the starting zone facing the core activity (the click target, ore, or first egg); later zones are visible ahead behind gates.
- **Camera & Movement:** free 360° roam; optional auto-farm toggles never take away manual control.
- **Core Loop & World Cues:**
  - The **core action is ultra-snappy**, with juicy feedback: pop animation, sound, and floating **number popups**.
  - A visible **backpack / storage fill meter**; when full, a one-tap **"Sell"** button that teleports the player to the sell point (or sells directly, if that is the game's design).
  - **Egg-hatching UI** shows **transparent odds** for every pet, plus **auto-delete** for unwanted pets and **multi-hatch** options. Follow the Paid Random Items and `PolicyService` rules in [DESIGN_NETCODE_MONETIZATION_LIVEOPS.md](DESIGN_NETCODE_MONETIZATION_LIVEOPS.md) §5.2.
  - **World-space zone gates** show the **exact unlock cost**.
  - **Rebirth** shows a clear **multiplier preview** (current vs. after rebirth) before confirming.
- **HUD Layout:** currency totals along the top or left edge; backpack meter near the currency; big core-action feedback in the center without covering controls; Pets / Shop / Rebirth buttons in a side stack away from thumb corners.
- **Don't Do This:**
  - Laggy or silent clicks with no feedback.
  - Hidden egg odds.
  - A full backpack with no obvious way to sell.
  - Zone gates with no price, or rebirth with no preview of the benefit.

### 2.6 Tower Defense

- **Lobby / Entry:** a lobby or map-select with difficulty choice; matches start via a ready pad / vote with countdown when co-op.
- **Camera & Movement:** a top-down or angled overhead camera that shows the whole path; pan/zoom on PC and pinch-zoom on mobile; character movement is optional and secondary.
- **Core Loop & World Cues:**
  - While placing a tower, show a **placement range preview ring** and a **green (valid) / red (invalid) tint** before confirming.
  - **Tap or click a placed tower** to open a compact panel with **Upgrade**, **target priority** (`First` / `Strongest` / `Last` / `Close`), and **Sell** (showing the refund).
  - **Clear enemy path indicators** (path texture, arrows, or spawn/exit markers).
  - Enemies show health bars; leaks reduce base health with clear feedback.
- **HUD Layout:** **wave counter** at top-center; base health and cash pills at the top; **auto-skip wave toggle** and **1x / 2x speed toggle** near the wave controls; tower shop along the bottom or a side edge, clear of placement confirmation.
- **Don't Do This:**
  - Placing towers instantly with no range or validity preview.
  - No way to sell or change targeting.
  - Hidden enemy paths.
  - Forcing players to wait through slow waves with no speed or skip option.

### 2.7 Social / Roleplay (RP) / Hangout

- **Lobby / Entry:** spawn in a welcoming central plaza; new players can immediately walk, chat, and explore with no forced tutorial.
- **Camera & Movement:** free 360° camera and movement; comfortable walk speed; optional first-person is fine but never forced.
- **Core Loop & World Cues:**
  - **Fast avatar / outfit customization** and an **emote wheel** that opens in one tap.
  - **Interactive seating, doors, vehicles, and props** via `ProximityPrompt`.
  - **Clear house / plot claiming signposts** ("Unclaimed", owner name) so ownership is obvious.
  - A **one-tap map / teleport menu** for large worlds.
- **HUD Layout:** **uncluttered center screen** so chat and other players stay visible; small buttons at the edges for avatar, emotes, map, and settings.
- **Don't Do This:**
  - Covering the center of the screen with panels or popups.
  - Long avatar customization flows with many steps.
  - Unclear plot ownership or claim rules.
  - Huge maps with no map or teleport option.

### 2.8 Mixed Genres

When a game mixes genres (for example, a round-based party game played on lanes, or an obby with simulator progression), apply **Section 1 to everything**, then combine the relevant genre blocks. Where two conventions conflict, the one that matches **what the player is doing in that moment** wins: lobby rules apply in the lobby, track rules apply on the track.

---

## 3. Quick Pre-Ship Genre UX Checklist

Run these silently before telling the creator a build is ready to test. Every answer should be **yes**; fix any **no** first.

1. **Mobile touch layout:** Are all buttons at least 44–52px (primary actions ~48–60px), inside the safe area, and placed in comfortable thumb zones without covering the default movement or jump controls?
2. **No swallowed taps:** With movement, swipe, and backdrop layers present, does every HUD button (Settings, Shop, Mute, close) respond to a tap on a phone-sized layout?
3. **Input adaptation:** Do keyboard hints hide on mobile, touch buttons hide on PC/console, and gamepad glyphs appear for controllers?
4. **Lobby freedom:** Can players roam the lobby after joining or dismissing a welcome card, and enter matches only through a visible queue pad / start gate with a countdown?
5. **Genre camera & movement:** Does the genre's camera rule hold (e.g., forward-facing lock with a slight lane lean on tracks, free 360° roam in lobbies, Shift Lock support in obbies)?
6. **World cues & feedback:** Are the genre's key cues present and obvious (checkpoints, purchase buttons with prices, zone gates with costs, placement previews, path indicators), each with clear visual and audio feedback?
7. **Onboarding:** Can a brand-new player understand what to do in the first 30 seconds from visual cues alone, with no text wall?
8. **Round / session endings:** Do rounds, races, and matches end with a clear result or celebration and a clean return to the lobby or next step?

## Wave 44 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[A copied Roblox TerrainRegion cannot be sent between client and server](../../textbook/domains/D03-genre-design-and-smart-defaults.md):** `ch_roblox_terrain_region_snapshots_do_not_replicate` ([D03 shard](../../ontology/shards/D03.jsonl)). Keep the TerrainRegion on the side that created it. Copy and paste shared gameplay terrain in a server Script, and send only identifiers or instructions between client and server. Self-check: Create a server-side terrain snapshot, change the terrain, paste the snapshot back on the server, and compare the resulting terrain on the server and two clients.
- **[Roblox group roles checked by Rank or cached results give the wrong team or permissions](../../textbook/domains/D03-genre-design-and-smart-defaults.md):** `ch_roblox_group_roles_rank_not_hierarchy_and_cached` ([D03 shard](../../ontology/shards/D03.jsonl)). Identify allowed roles by their stable Id and inspect the whole Roles array. Treat a newly joined player's server-side cached result as possibly stale, and do not use client results alone to authorize server actions. Self-check: Check a mock or test response containing several roles whose numeric Rank order differs from the returned order, and compare access decisions by role Id.
- **[Joining a friend through Roblox GetPlayerPlaceInstanceAsync fails for reserved servers](../../textbook/domains/D03-genre-design-and-smart-defaults.md):** `ch_roblox_getplayerplaceinstance_returns_jobid_not_reserved_id` ([D03 shard](../../ontology/shards/D03.jsonl)). On the server, wrap the lookup in pcall and inspect the returned error. For a public server, pass the returned JobId as TeleportOptions.ServerInstanceId to TeleportService:TeleportAsync(). For reserved matches, save the TeleportOptions.ReservedServerId in server-controlled storage when creating the match and use that stored value. Self-check: In a published test experience, locate players in a public server and in a reserved server, join each one, and verify the destination; also test an offline player.
- **[A Roblox round or race misses teleport arrival because its client connects too late](../../textbook/domains/D03-genre-design-and-smart-defaults.md):** `ch_roblox_localplayer_arrived_from_teleport_missed_by_late_connection` ([D03 shard](../../ontology/shards/D03.jsonl)). Read TeleportService:GetLocalPlayerTeleportData() from the client when the destination scene initializes, and connect to the arrival event immediately in ReplicatedFirst only if the event itself is needed. Treat teleport data as untrusted and store important values such as currency on the server. Self-check: Delay the destination script's startup in a published teleport test and compare the event-based reader with a reader that calls GetLocalPlayerTeleportData() during initialization.
- **[Roblox VR recentering or headset-state checks do not work from a server script](../../textbook/domains/D03-genre-design-and-smart-defaults.md):** `ch_roblox_vr_recenter_only_works_in_localscript` ([D03 shard](../../ontology/shards/D03.jsonl)). Have the server notify the intended player through a RemoteEvent when a round or seat change occurs, and call VRService:RecenterUserHeadCFrame() in that player's LocalScript. Check Enum.UserCFrame.Head with VRService:GetUserCFrameEnabled() on the same client. Self-check: Run a VR play test that triggers recentering from the server and then through a client handler, and record the headset availability check on the client.
