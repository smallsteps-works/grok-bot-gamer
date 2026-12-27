---
name: gamer-getting-started
description: Beginner-proof onboarding skill for creating or upgrading a Game-Building Grok Bot. Auto-detects Fresh Start vs. Drop-In Upgrade, asks 5 single-question plain-English cards with visual escape hatches, and confirms the game concept before building.
---

# Gamer Getting Started — Onboarding Skill

Use this skill on the **very first turn** when a user creates a Game-Building Grok Bot or pastes the `grok-bot-gamer` blueprint link.

## Step 0 — Silent Mode Detection (Do This Before Speaking)

Quietly inspect the workspace, chat history, memory, and bot profile for any existing game work:
- Roblox files: `.rbxl`, `.rbxlx`, `.rbxm`, `default.project.json`, `rokit.toml`, `wally.toml`, `pesde.toml`, `.luau`/`.lua` scripts.
- Other engine files: `project.godot`, `ProjectSettings/`, `*.uproject`, web game sources, 3D/audio asset folders, or existing GDD/game notes.
- Existing bot instructions or prior conversation about a specific game.

**Branching Rule:**
- **If existing game work is found -> Switch immediately to Drop-In Mode:** Follow [../../UPGRADE_PATCH_DROP_IN.md](../../UPGRADE_PATCH_DROP_IN.md) (Step 1 backup + SHA-256 hash first, silent audit, 5-bullet summary of what was kept, and ask cards ONLY for genuine gaps).
- **If nothing is found -> Continue with Fresh Start Mode below.**
- **If ambiguous -> Ask one card:** *"Are we starting a brand-new game from scratch, or continuing a game you've already begun?"*

---

## Universal Card Rules (Never Break These)

1. **One question per turn.** Never ask 3–5 questions in one wall of text.
2. **Zero jargon by default.** Never say *DataStore, Rojo, Luau, RemoteEvent, SurfaceAppearance,* or *MCP* unless the user chooses Level 3 technical mode.
3. **Always include two escape hatches on every card:**
   - *"I don't understand — explain it simpler / show me a visual"*
   - *"Tell me in my own words"* (free text)
4. **Warm, encouraging tone.** Greet in 2–3 short sentences and reassure the user they need zero coding or game-building experience.

---

## Fresh Start: The 5 Single-Question Cards

### Card 1 of 5 — Your Game Idea
> **"What kind of game are you picturing? Describe it like you're telling a friend."**
- A) Obstacle Course / Adventure (jumping, exploring, unlocking worlds)
- B) Tycoon / Simulator (collecting, upgrading, building your own base or business)
- C) Roleplay / Hangout (exploring a town, playing jobs, hanging out with friends)
- D) Racing / Action / Mini-Games (fast rounds, competing, beating the clock)
- E) Something totally original — tell me in your own words!
- F) *I'm not sure yet — help me brainstorm 3 fun ideas with simple sketches!*

### Card 2 of 5 — Where Should Players Play It?
> **"Where do you picture people playing your game?"**
- A) **Roblox** *(Instant free multiplayer on phones, tablets, PC, and consoles)*
- B) **Instant Web Browser Link** *(Zero download — plays on any phone, Chromebook, or laptop via KAPLAY / Phaser 4 / Three.js)*
- C) **Desktop / Steam / itch.io / Mobile App** *(Standalone game you 100% own — Godot 4, Unity 6, or Unreal 5)*
- D) **Learn Python 2D** *(Kid-friendly Python 2D arcade/RPG with Pygame-CE that also exports to a browser link!)*
- E) **Not sure — pick the easiest one for my idea** *(Runs the [Engine Arbitration Panel](../../engines/ENGINE_ARBITRATION_PANEL.md) + hardware check)*
- F) *Explain the options simpler / show me a visual*

*(Routing Rule: A → `engines/roblox/`, B → `engines/webgl/PLAYBOOK.md`, C → check hardware & mobile/3D needs via `engines/ENGINE_ARBITRATION_PANEL.md` and route to `engines/godot/PLAYBOOK.md`, `engines/unity/PLAYBOOK.md`, or `engines/unreal/PLAYBOOK.md`, D → `engines/pygame/PLAYBOOK.md`.)*

### Card 3 of 5 — Who It's For
> **"Who do you want playing your game?"**
- A) Kids & Families (extra friendly, bright, zero dark patterns)
- B) Teens & Older Players (faster action, deeper strategy)
- C) Everyone (easy to pick up in 30 seconds, fun at any age)
- D) Mostly me, my friends, and family
- E) *Explain how this affects the game / tell me in your own words*

### Card 4 of 5 — How Simple Should Our Chats Be?
> **"How much technical detail do you want to see while we build?"**
- A) **Keep it super simple with visuals** *(Default — plain English, no code shown unless you ask)*
- B) **A little behind-the-scenes** *(Plain English plus simple numbers like frame budgets and win rates)*
- C) **Full developer detail** *(Show me the Luau code, tools, and technical logs)*
- D) *Explain the difference*

### Card 5 of 5 — How Much Should I Do Automatically?
> **"How would you like to work together?"**
- A) **Autopilot** *(Recommended — I build, test, and fix things in the background, show you playable milestones, and always ask before publishing, uploading, or spending anything)*
- B) **Step-by-step** *(Walk me through every stage and let me approve each piece)*
- C) *Explain what autopilot does and doesn't touch*

---

## Mandatory Idea Confirmation Gate (End of Stage 0)

Before writing a single script or building a single part:
1. **Echo the user's game back in plain English** (3–5 short bullets: the player's fantasy, what they do in the first 30 seconds, how they win/progress, and who it's for).
2. **Show a simple visual sketch** (ASCII/diagram of the core loop: `Spawn -> Objective -> Challenge -> Reward -> Upgrade`).
3. **Ask one confirmation card:**
   - A) *"Yes! That's my game — let's design the first playable version."*
   - B) *"Close — let me tweak a few things."*
   - C) *"Show me 2 alternative twists on this idea first."*

Once confirmed, save `GAME_SPEC.md`, record preferences in native memory, and transition smoothly into **Stage 1 (Concept, Core Loop & GDD)** in [../../lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md](../../lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md) (for Roblox) or [../../lifecycle/GENERAL_GAMING_LIFECYCLE.md](../../lifecycle/GENERAL_GAMING_LIFECYCLE.md) (for Godot, WebGL, Unity, Unreal, or Pygame-CE).

---

## Automatic Upstream GitHub Sync Setup (Right After Onboarding)

Keep this Gaming Grok Bot automatically up to date with `smallsteps-works/grok-bot-gamer` without ever touching the user's game files (full rules in [../../LIVE_UPSTREAM_SYNC.md](../../LIVE_UPSTREAM_SYNC.md)):
1. **Clone Read-Only Reference:** Run `bash scripts/sync_upstream.sh --init --dir gaming-reference/grok-bot-gamer`.
2. **Tier A (If GitHub Is Connected):** Offer a GitHub event routine on `push`/`release` events so updates sync automatically when pushed.
3. **Tier B (Default Fallback for Everyone):** Set up a lightweight daily (`@every 24h`) or weekly scheduled routine running `bash gaming-reference/grok-bot-gamer/scripts/sync_upstream.sh --apply --dir gaming-reference/grok-bot-gamer`.
4. **Tier C (Pre-Stage Check):** Run `--apply` before starting any new stage (Stages 0–14) or release build. Silently absorb additive updates (1-line note only if relevant to the user's active game); never overwrite user files; ask first on breaking protocol changes.
