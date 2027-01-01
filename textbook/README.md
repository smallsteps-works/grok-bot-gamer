# Whole-Domain Game-Development Textbook (Agent-Only Reference)

> **Two-Surface Rule:** Creators see only **Core Principle #0** (1–2 plain sentences + one simple tap-to-pick card) and the **Smart-Defaults Doctrine** ([GAMING_BOT_OPERATING_MANUAL.md](../GAMING_BOT_OPERATING_MANUAL.md)). This textbook is the **agent-side engineering backbone** — never dump textbook prose or jargon into beginner chat unless the creator explicitly asks for technical depth.

---

## 1. How to Use Without Bloating Context

1. **Start at the router, not the corpus:** open [GRAPH.md](GRAPH.md) or run `python3 scripts/qr.py --symptom "<issue>"` to find the exact **Quick-Reference Node** and **2–4 chapters** for the active task.
2. **Load only what can change a decision:** follow [PRN_REVIEW_ROUTING.md](PRN_REVIEW_ROUTING.md) (Triggers A–E). Never do blind full-repo re-reads.
3. **Domain chapters are maps, not copies:** each file in `textbook/domains/` summarizes subdomains, smart defaults, AI/superintelligence integrations, and failure modes, then points straight to the detailed engine playbooks and lifecycle docs.
4. **Facilitate before routing:** for a new or returning creator — especially one who doesn't know whether they want Roblox, browser, mobile, or Steam, or who signals they want more (or less) technical depth — use [CREATOR_FACILITATION_FRAMEWORK.md](CREATOR_FACILITATION_FRAMEWORK.md). It bridges the creator-facing surface (Core Principle #0 + the bidirectional L0–L3 progressive-disclosure depth dial) and this agent-side 18-domain ontology: simple goal clarification through at most 3 plain-English signals, silent background platform/engine inference, and full technical depth on demand.
5. **Keep project folders lean:** never paste textbook chapters into a creator's game repo. Reference paths or record only the resulting decision/check.

---

## 2. Authority Order

1. **Creator's explicit goal & active skills** beat smart defaults and ontology recommendations (challenge only with a clear first-principles reason such as child safety, licensing, or a hard platform limit).
2. **Deterministic checks & real playtest evidence** beat LLM self-grading or assumptions.
3. **Machine-readable `ontology.json` (schema 2.1)** together with the per-domain micro-node shards in [`ontology/shards/`](../ontology/shards/) is the single source of truth for nodes, edges, and lookups via `scripts/qr.py`. Start each assignment with `scripts/qr.py --preflight "<assignment>"`.

---

## 3. Core Engineering Philosophy (Adapted for Unskilled Creators)

- **Outcome-First Intake:** when a creator says *"make it like X"*, extract the fun feeling they actually want, confirm it in plain words, and protect their 1–2 unique ideas while smart defaults handle the rest.
- **Junior Curiosity → Senior Rigor:** diverge briefly on core-loop variants in greybox, then converge with measurable kill criteria (fun in 60 seconds, clear goal, playable on target device).
- **Deterministic Proof-of-Reality Gate:** prefer scripted checks, frozen test cases, and real screenshots over self-praise. Split internal verification records into **(a) machine-verified facts**, **(b) playtest checks still needed**, and **(c) open risks**.
- **Scar Tissue:** every real build or playtest failure becomes a permanent deterministic check (Protocol 9) and, when recurring, a `failure_mode` node in `ontology/shards/` (or `ontology.json` for core structural failures).
- **"Question Everything" (Protocol 16):** treat forum/Reddit/YouTube/X tips, AI-tool demos, unverified benchmarks, "best practice" habits, and the bot's own earlier assumptions as ideas to test — confirm against official engine docs, deterministic checks, measured FPS, and real playtests.
- **5-Step Simplification & Complexity Check (Protocol 17):** question requirements → delete unneeded features/menus/systems → simplify what remains → speed up the playable loop → automate last. Flag custom systems when a vetted CC0/MIT kit, engine built-in, or ~30-line script gives the same fun. Every extra player tap or menu is a flaw to remove.
- **Milestone Red-Team Pass (Protocol 18):** at greybox→art, pre-playtest, and pre-publish, a fresh-context reviewer attacks fun, mobile UX, FPS, netcode/saves, player safety, and scope; findings become fixes or permanent checks.
- **Inherent Player & Child Safety (Protocol 19):** design out dark patterns, predatory random purchases, FOMO pressure, chat/UGC griefing, flashing/motion discomfort, and accidental purchases by default — before any platform checklist.
- **Anti-Bloat & Quiet Maintenance:** add a node or resource only when it brings unique value: prefer commercial-safe resources, and record the conditions of any other verified license. Record rejected resources with reasons. Stay quiet on weekly discovery sweeps when nothing is better.

---

## 4. Navigation

| File | Purpose |
|---|---|
| [GRAPH.md](GRAPH.md) | **Symptom / Task Router** — maps creator goals, bugs, and bottlenecks to 1 QR node + 2–4 chapters + PRN trigger. |
| [DOMAIN_MAP.md](DOMAIN_MAP.md) | **Exhaustive 18-Domain Outline** (`D01`–`D18`) with subdomains, verified resources, and AI/superintelligence integrations. |
| [CREATOR_FACILITATION_FRAMEWORK.md](CREATOR_FACILITATION_FRAMEWORK.md) | **Creator Facilitation & Silent Background-Inference Framework** — silent creator modes, bidirectional L0–L3 depth dial, 3 human-native goal signals, platform/engine inference matrix, full creator lifecycle loop, and drop-in/multi-session continuity. |
| [QUICK_REFERENCE.md](QUICK_REFERENCE.md) | **32 Quick-Reference Nodes** (`qr_*`) with lookup commands, chapters, resources, PRN triggers, and done-when checks. |
| [PRN_REVIEW_ROUTING.md](PRN_REVIEW_ROUTING.md) | **Trigger-Gated Required Review** (Triggers A–E), file-based subagent handoff contract, and periodic retroactive ontology + weekly sweep cadence. |
| [APPROACH_COMPARISON.md](APPROACH_COMPARISON.md) | **Protocol 22: Competing-Approach Comparison** — objective metrics, blind parallel trials, usage-aware budget governor, priors, and Protocol 21 aggregation. |
| [Nearby-Solution Reasoning](../playbooks/nearby-solution-reasoning.md) | **Protocol 25** — nearby-solution reasoning, rated insight traces and versioned core insights. |
| [GAME_ETHOS.md](GAME_ETHOS.md) | **Game Ethos** — principles that guide a game's ethos, tagged by genre and mood with evidence and confidence, the honest-engagement hard gate, and the likelihood-first genre-mood prior system ([scripts/genre_mood_priors.json](../scripts/genre_mood_priors.json)). |
| [OUTCOME_FEEDBACK.md](OUTCOME_FEEDBACK.md) | **Anonymous Game-Outcome Feedback** — played / spread / replay signals as real-world evidence for Protocol 22 and genre-mood priors, per-platform analytics and privacy rules, and a disclosure template. |
| [platform-rules/](platform-rules/README.md) | **Protocol 26: Platform Rules Précis** — own-words summaries per platform with sources, fingerprints and last-verified dates, the compliance report template, and the live-rules compliance protocol. |
| [Blinded Independent Verification](../playbooks/blind-independent-verification.md) | **Protocol 27** — blinded checks by an alternate route, reconciliation and feedback. |
| [../ontology.json](../ontology.json) | Schema 2.1 typed knowledge graph (domains, subdomains, resources, quick-reference nodes, failure modes, and X sources). |
| [../scripts/qr.py](../scripts/qr.py) | Zero-dependency CLI lookup (`--list`, `--id`, `--domain`, `--symptom`, `--trigger`, `--failures`, `--neighbors`, `--check`). |

---

## 5. Domain Chapters (`D01`–`D18`)

- [D01 — Creator Intent & Onboarding](domains/D01-creator-intent-and-onboarding.md)
- [D02 — Game Design & Player Experience](domains/D02-game-design-and-player-experience.md)
- [D03 — Genre Design & Smart Defaults](domains/D03-genre-design-and-smart-defaults.md)
- [D04 — Engine Selection & Toolchains](domains/D04-engine-selection-and-toolchains.md)
- [D05 — Programming, Architecture & Scripting](domains/D05-programming-architecture-and-scripting.md)
- [D06 — Gameplay Systems, AI & Physics](domains/D06-gameplay-systems-ai-and-physics.md)
- [D07 — Levels, Worlds & Procedural Generation](domains/D07-levels-worlds-and-procedural-generation.md)
- [D08 — Art: 2D, 3D, Materials & Lighting](domains/D08-art-2d-3d-materials-and-lighting.md)
- [D09 — Characters, Rigging & Animation](domains/D09-characters-rigging-and-animation.md)
- [D10 — VFX, Audio & Game Feel](domains/D10-vfx-audio-and-game-feel.md)
- [D11 — UI/UX, Input & Accessibility](domains/D11-ui-ux-input-and-accessibility.md)
- [D12 — Multiplayer, Netcode & Persistence](domains/D12-multiplayer-netcode-and-persistence.md)
- [D13 — Performance & Platform Optimization](domains/D13-performance-and-platform-optimization.md)
- [D14 — QA, Playtesting & Verification](domains/D14-qa-playtesting-and-verification.md)
- [D15 — Safety, Compliance, Licensing & Privacy](domains/D15-safety-compliance-licensing-and-privacy.md)
- [D16 — Publishing, Marketing, Monetization & LiveOps](domains/D16-publishing-marketing-monetization-and-liveops.md)
- [D17 — AI Agents & Production Workflow](domains/D17-ai-agents-and-production-workflow.md)
- [D18 — VR / XR, Spatial Play & Active-Play / Sports Biomechanics](domains/D18-vr-xr-and-active-play.md)
