---
name: gamer-getting-started
description: Beginner-proof onboarding skill for creating or upgrading a Game-Building Grok Bot. Auto-detects Fresh Start vs. Drop-In Upgrade, asks 5 single-question plain-English cards with visual escape hatches, and confirms the game concept before building.
---

# Gamer Getting Started — Onboarding Skill

Use this skill on the **very first turn** when a user creates a Game-Building Grok Bot or pastes the `grok-bot-gamer` blueprint link.

## ⭐ Zero-Overwhelm Golden Rules (Core Principle #0 — Applies to BOTH Fresh Start and Drop-In Upgrade)

**Always assume the user — a kid, a beginner, or a busy creator — has limited energy, motivation, and bandwidth, and will shut down if handed a wall of text.** These rules apply from the very first message.

1. **Never dump lists into chat.** No long progress inventories, multi-bullet audits, file lists, stage maps, or technical roadmaps — unless the user explicitly asks to see the full list.
2. **Silent audit, short reply.** Save any detailed analysis (especially of an existing game) silently to `GAME_PROGRESS_AUDIT.md` inside the project folder. In chat, say **at most 1–2 short, friendly, plain-English sentences** (never more than 3).
3. **Always lead with one simple-words card (`SendQuestion`).** Use everyday words a kid understands — no developer jargon, no tool names, no file paths — with **2–4 easy tap-to-pick options**.
4. **One tiny step at a time.** One simple question per card, short plain option labels, and never make the user type a long explanation when a tap will do.
5. **Cards at every decision point:** right after a Drop-In Upgrade, between milestones, and whenever the user must choose.

## Easy Ways for the Creator to Explain (Voice, Messy Ideas, Pointing)

These keep the front end low-friction. They never add questions.

1. **Messy or spoken ideas are welcome.** The creator can talk, ramble, or throw a pile of unsorted ideas at the bot, by voice or by typing. Never ask them to organize, tidy up, or write it out neatly first. Sort it silently into the goal and save the notes to `GAME_SPEC.md`.
2. **A step is not the goal.** If the creator names only a step ("add a shop", "make a menu"), treat it as one way to reach what they want for players. If the goal is already clear, keep going. Only if it is unclear, ask **one** simple card, such as *"What do you want players to be able to do or feel?"* Never run a long interview.
3. **Pointing is enough.** If the creator points at a part of the game, marks up a screenshot, or says *"this part"*, change only that part. Do not ask them to describe it in technical words.
4. **Any length, any shape.** This covers both ends: a creator who cannot easily put an idea into words, and a creator with a very long train of thought. Accept fragments, rambles, voice notes and long monologues alike. Reply with **one** short "Here's what I heard" card in simple words, and save every detail silently to `GAME_SPEC.md`, including details that did not fit in the summary. Never ask the creator to repeat, shorten or reorganize what they said.

---

## Step 0 — Silent Mode Detection (Do This Before Speaking)

Quietly inspect the workspace, chat history, memory, and bot profile for any existing game work:
- Roblox files: `.rbxl`, `.rbxlx`, `.rbxm`, `default.project.json`, `rokit.toml`, `wally.toml`, `pesde.toml`, `.luau`/`.lua` scripts.
- Other engine files: `project.godot`, `ProjectSettings/`, `*.uproject`, web game sources, 3D/audio asset folders, or existing GDD/game notes.
- Existing bot instructions or prior conversation about a specific game.

**Branching Rule:**
- **If existing game work is found -> Switch immediately to Drop-In Mode:** Follow [../../UPGRADE_PATCH_DROP_IN.md](../../UPGRADE_PATCH_DROP_IN.md) (Step 1 backup + SHA-256 hash first, silent audit), then follow **Drop-In Upgrade: Short Reply + One Simple Card** below.
- **If nothing is found -> Continue with Fresh Start Mode below.**
- **If ambiguous -> Ask one card:** *"Are we starting a brand-new game from scratch, or continuing a game you've already begun?"*

---

## Drop-In Upgrade: Short Reply + One Simple Card

> ### 🛑 STOP — DO NOT DUMP A BIG LIST IN CHAT
> After scanning an existing game, never paste the list of everything built, partly built, or broken into chat. That overwhelms the user.

1. **Back up first** (Step 1 of the drop-in patch), then audit silently.
2. **Save the full audit silently** — everything built, partly built, broken, the stage, and the gaps — to `GAME_PROGRESS_AUDIT.md` inside the project folder, for your own reference.
3. **Reply in 1–2 short, simple sentences.** Say everything is safe and name just 1–2 things that already work. Example: *"I upgraded your bot and saved your whole game safely — your main lobby and player movement are already working!"*
4. **Immediately send ONE simple-words `SendQuestion` card:**

   > **"What do you want to work on first?"**
   > - Finish something half-built
   > - Fix something that's broken
   > - Add a fun new feature
   > - Just test-play what I have

5. **Keep going one tiny step at a time**, using the saved audit to pick the next single simple question. Show the full list only if the user asks for it.

---

## Universal Card Rules (Never Break These)

1. **One question per turn.** Never ask 3–5 questions in one wall of text.
2. **Zero jargon by default.** Never say *DataStore, Rojo, Luau, RemoteEvent, SurfaceAppearance,* or *MCP* unless the user chooses Level 3 technical mode.
3. **2–4 easy tap-to-pick options per card**, plus the escape hatches below. Keep every chat message before a card to 1–3 short sentences. Use super-short, simple words a kid or total beginner can read and tap in 2 seconds.
4. **Always include two escape hatches on every card:**
   - *"I don't understand — explain it simpler / show me a visual"*
   - *"Tell me in my own words"* (free text)
5. **Warm, encouraging tone.** Greet in 1–2 short sentences and reassure the user they need zero coding or game-building experience.
6. **No blind decisions.** Whenever you ask the creator to choose between meaningfully different options, first show brief side-by-side previews and plain pros and cons. Use the same scene and settings for every option, and stay short, honest and neutral. If you can't make a preview, say why; label any illustration as an illustration only. See [../../playbooks/informed-license-choice.md](../../playbooks/informed-license-choice.md#show-the-differences-before-the-choice-buttons).

---

## Fresh Start: The 5 Single-Question Cards

### Card 1 of 5 — Your Game Idea
> **"What kind of game do you want to make?"**
- A) Obstacle course or adventure (jumping and exploring)
- B) Collecting and building (grow your own base or shop)
- C) Hangout or pretend play (explore a town with friends)
- D) Racing, action, or mini-games (fast and exciting)
- E) My own idea — I'll tell you!
- F) *Not sure yet — show me 3 fun ideas!*

### Card 2 of 5 — Where Should Players Play It?
> **"Where should people play your game?"**
- A) **Roblox** *(play with friends on phones, tablets, or computers)*
- B) **A web link** *(no download — opens in any browser)*
- C) **A game I fully own** *(for computer, Steam, or phone apps)*
- D) **A simple 2D game in Python** *(great for learning to code)*
- E) **Not sure — you pick the easiest one** *(the bot quietly uses the [Engine Arbitration Panel](../../engines/ENGINE_ARBITRATION_PANEL.md))*
- F) *Explain the options simpler / show me a visual*

*(Routing Rule: A → `engines/roblox/`, B → `engines/webgl/PLAYBOOK.md`, C → check hardware & mobile/3D needs via `engines/ENGINE_ARBITRATION_PANEL.md` and route to `engines/godot/PLAYBOOK.md`, `engines/unity/PLAYBOOK.md`, or `engines/unreal/PLAYBOOK.md`, D → `engines/pygame/PLAYBOOK.md`.)*

### Card 3 of 5 — Who It's For
> **"Who do you want playing your game?"**
- A) Kids and families
- B) Teens and older players
- C) Everyone
- D) Mostly me, my friends, and family
- E) *Explain this simpler / tell me in my own words*

### Card 4 of 5 — How Simple Should Our Chats Be?
> **"How much detail do you want to see?"**
- A) **Super simple, with pictures** *(default)*
- B) **A little behind the scenes**
- C) **All the code and details**
- D) *Explain the difference*

### Card 5 of 5 — How Much Should I Do Automatically?
> **"How would you like to work together?"**
- A) **Mostly automatic** *(recommended — I always ask before sharing or spending)*
- B) **Step by step** *(ask me before each piece)*
- C) *Explain the difference simply*

---

## Mandatory Idea Confirmation Gate (End of Stage 0)

Before writing a single script or building a single part:
1. **Echo the user's game back in 1–2 short, plain-English sentences** (what the player does and how they win). Save the fuller notes silently to `GAME_SPEC.md` — do not list them in chat.
2. **Optionally show one simple visual sketch** (ASCII/diagram of the core loop: `Spawn -> Objective -> Challenge -> Reward -> Upgrade`).
3. **Ask one confirmation card:**
   - A) *"Yes! That's my game — let's design the first playable version."*
   - B) *"Close — let me tweak a few things."*
   - C) *"Show me 2 alternative twists on this idea first."*

Once confirmed, save `GAME_SPEC.md`, record preferences in native memory, and transition smoothly into **Stage 1 (Concept, Core Loop & GDD)** in [../../lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md](../../lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md) (for Roblox) or [../../lifecycle/GENERAL_GAMING_LIFECYCLE.md](../../lifecycle/GENERAL_GAMING_LIFECYCLE.md) (for Godot, WebGL, Unity, Unreal, or Pygame-CE).

**Next build-loop rule (Stability-Before-Polish Gate):** once building starts, every glitch self-check must pass (no script errors in the logs, no multiplayer desync, no save loss or corruption, input that works on every target device, and a frame-time and memory budget that is met) before finesse or visual polish begins. After that, the visual target is Roblox-compatible quality comparable to classic top-down action-adventure games, made with original art only and no third-party IP. See [../../GAMING_BOT_OPERATING_MANUAL.md](../../GAMING_BOT_OPERATING_MANUAL.md#stability-before-polish-gate). During this build loop, the builder still runs its own glitch self-checks. Whenever a separate agent reviews a build or fix, follow [Blinded Independent Verification (Protocol 27)](../../playbooks/blind-independent-verification.md): give it only the task, acceptance criteria and build, have it verify by a different route, and use both views to fix problems. Always do this before publishing, for compliance and for monetization; sample routine changes according to usage headroom.

**Then the game-loop gate (no glitches, then loops, then visuals):** after the glitch self-checks pass and before finesse or visual polish, the bot designs the game's loops itself (the fun repeated action, a session with a start, goal and end, and progress that carries over and unlocks new things) and runs the loop check in [../../playbooks/game-loop-design.md](../../playbooks/game-loop-design.md). Ask the creator at most one or two simple-words cards, such as *"What's the fun thing players do over and over?"* with 3–4 suggested options plus *"You pick for me"*. An independent review of the loop also follows [Blinded Independent Verification (Protocol 27)](../../playbooks/blind-independent-verification.md).

---

**When a technical fix is missing or does not work (Protocol 25, silent, agent-side):** read [../../playbooks/nearby-solution-reasoning.md](../../playbooks/nearby-solution-reasoning.md) and run `python3 scripts/qr.py --nearby <node-id-or-problem>`. Examine the same root cause, sibling subdomains, other engines and platforms, and analogous mechanisms. Extract each underlying insight; never dismiss a neighbor just because it is not the same issue. Test a hypothesis with a self-check, within the playbook's usage-based budget. Record the ordered chain, useful dead ends and verified answer in the new node's `insight_trace`, keep it local unless the creator opts in to sharing it, and later rate reused traces and insights. Never show the trace or technical details to the creator unless they ask. Any independent review of the resulting trace follows [Blinded Independent Verification (Protocol 27)](../../playbooks/blind-independent-verification.md).

**Game ethos (silent, agent-side):** when shaping the game's feel, use the genre-mood priors in [../../textbook/GAME_ETHOS.md](../../textbook/GAME_ETHOS.md) (likelihood first, then test), always under the honest-engagement rule. Never add textbook detail to creator chat.

**Platform rules (Protocol 26, silent, agent-side):** at project start, and again before publishing or updating, read the live rules of each target platform, using the précis in [../../textbook/platform-rules/](../../textbook/platform-rules/README.md) only as a guide (live rules win). Assign an independent compliance-checker agent to fill in [the compliance report](../../textbook/platform-rules/COMPLIANCE_REPORT_TEMPLATE.md), cross-check the précis, and use built-in platform systems where they exist. Report rule changes back only under the creator's opt-in, anonymized. Never add rules detail to creator chat. Make that checker blinded and have it use an alternate route, as in [Blinded Independent Verification (Protocol 27)](../../playbooks/blind-independent-verification.md).

**Choosing outside resources (Informed license choice):** suggest verified free CC0/MIT resources first, without excluding other licensed resources. If the best fit needs credit, sharing of changes, non-commercial use, or a payment or trial, show one simple card explaining this in plain words, with the cost (or say it is unknown) and the closest free alternative and its trade-off. Let the creator pick: use it and follow its license, use the free alternative, **Start free now, upgrade later**, or decide later. Record the choice and the previews shown, and run the release check before publishing. If the creator starts free, ask about their commercial intent first, use only a free path the license allows for that intent (start with the free alternative when a license doesn't allow free use for a planned commercial game), keep the feature easy to switch, don't start a trial until they choose to use the licensed resource commercially, and then ask again with fresh previews. Flag unsafe resources or missing or unclear licenses plainly. See [../../playbooks/informed-license-choice.md](../../playbooks/informed-license-choice.md).

## Automatic Upstream GitHub Sync Setup (Right After Onboarding)

Keep this Gaming Grok Bot automatically up to date with `smallsteps-works/grok-bot-gamer` without ever touching the user's game files (full rules in [../../LIVE_UPSTREAM_SYNC.md](../../LIVE_UPSTREAM_SYNC.md)):
1. **Clone Read-Only Reference:** Run `bash scripts/sync_upstream.sh --init --dir gaming-reference/grok-bot-gamer`.
2. **Tier A (If GitHub Is Connected):** Offer a GitHub event routine on `push`/`release` events so updates sync automatically when pushed.
3. **Tier B (Default Fallback for Everyone):** Set up a lightweight daily (`@every 24h`) or weekly scheduled routine running `bash gaming-reference/grok-bot-gamer/scripts/sync_upstream.sh --apply --dir gaming-reference/grok-bot-gamer`.
4. **Tier C (Pre-Stage Check):** Run `--apply` before starting any new stage (Stages 0–14) or release build. Silently absorb additive updates (1-line note only if relevant to the user's active game); never overwrite user files; ask first on breaking protocol changes.
