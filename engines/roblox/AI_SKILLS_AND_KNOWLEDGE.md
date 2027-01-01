# Roblox Engine Pack — AI Agent Skills, LLM-Ready Roblox Knowledge & Skill Supply-Chain Safety

> **Engine Pack:** `engines/roblox/` (Phase 1)  
> **Applies to:** [Stages 2, 3, 4, 11, 14](../../lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md)  
> **Core Protocols Enforced:** [Protocol 2 (Zero-Fabrication API Rule), Protocol 7 (Tier 0–2 Maker/Checker), Protocol 13 (Supply-Chain & Approval Gates)](../../GAMING_BOT_OPERATING_MANUAL.md)  
> **Companion chapters:** [TOOLCHAIN_AND_MCP.md](TOOLCHAIN_AND_MCP.md) · [ASSETS_3D_VFX_AUDIO_UI.md](ASSETS_3D_VFX_AUDIO_UI.md) · [GENRE_KITS_AND_CHARACTERS.md](GENRE_KITS_AND_CHARACTERS.md) · [X_COMMUNITY_INDEX.md](X_COMMUNITY_INDEX.md)

---

## Why This Chapter Exists

AI coding agents write plausible Luau from memory, then trip over APIs that changed, were deprecated, or never existed. Two kinds of open resources fix that:

1. **Machine-readable Roblox knowledge** — official, always-current documentation and API dumps an agent can fetch and grep instead of guessing.
2. **Agent Skill packs** (`SKILL.md` folders) — short, task-specific instructions (Luau style, DataStores, UI, VFX, Studio MCP, Open Cloud) that load only when relevant.

Every repository below was cloned and inspected on **December 27, 2026**: contents, license file, star count, last push, archived flag, and install scripts. Star counts are GitHub stars on that date.

---

## 1. Official Machine-Readable Roblox Knowledge (Use These First)

These are served by Roblox itself, need no API key, and were fetched live on December 27, 2026.

| Resource | URL | Format | What an AI Agent Gets |
|---|---|---|---|
| **Creator Docs `llms.txt`** | https://create.roblox.com/docs/llms.txt | Plain text index (~89 KB), "Last updated" 2026-12-18 | Agent-oriented start page listing **1,053 documentation pages** with full paths, plus routing rules ("Never guess a URL"). |
| **Best-practices feed** | https://create.roblox.com/docs/best-practices.json | JSON (`schemaVersion` 1, `updatedAt` 2026-12-15) | 17 features (14 `stable`, 3 `beta`) with `guidance`, preferred APIs, and status. Roblox tells agents to read this **before writing Luau** because "your training data is probably out of date." Never use APIs of a `deprecated` feature; beta features may need a Studio toggle. |
| **Engine API index** | https://create.roblox.com/docs/reference/engine/llms.txt | Plain text (~171 KB) | Index of every Luau Engine class, datatype, enum, global, and library page, including APIs still rolling out. |
| **Any docs page as Markdown** | Append `.md` to any `create.roblox.com/docs/...` URL (e.g. https://create.roblox.com/docs/reference/engine/classes/Part.md) | Markdown | The same page without navigation chrome, a fraction of the HTML size. |
| **Docs search** | `https://create.roblox.com/docs/api/search?q=<percent-encoded question>` | JSON | Plain-language search returning titles, summaries, and `url`s that already point at Markdown. Check for an `error` field before concluding nothing matched. |
| **Open Cloud API index** | https://create.roblox.com/docs/cloud/llms.txt | Plain text (~21 KB) | REST endpoints called with `x-api-key` from outside Roblox. **Separate system from the Engine API** — do not mix the two indexes. |
| **Deprecated API inventory** | https://create.roblox.com/docs/reference/engine/deprecated.md | Markdown (~69 KB) | Removed or replaced APIs, so agents can migrate legacy code (`wait()`, `BodyVelocity`, legacy chat, etc.). |
| **Release notes index** | https://create.roblox.com/docs/release-notes/llms.txt | Plain text (~36 KB) | What changed and when, for checking whether a feature is live. |
| **Official Engine API Dump (JSON)** | `https://setup.rbxcdn.com/<studio-version>-API-Dump.json`, where `<studio-version>` is the string returned by https://setup.rbxcdn.com/versionQTStudio | JSON (~4.1 MB) | Machine-readable tree of every class, member, and enum straight from Roblox. Verified December 27, 2026: **682 classes, 351 enums**. Best for offline checks ("does `Class.Member` exist?"). |
| **Creator Docs source** | https://github.com/Roblox/creator-docs | Git repo, **CC-BY-4.0**, 975 stars, pushed 2026-12-26 | Full open-source documentation source for offline mirroring. Keep attribution if redistributing. |

> **Context budget:** `https://create.roblox.com/docs/llms-full.txt` inlines every page and the whole Engine API reference into one ~26 MB file. Roblox itself says not to fetch it unless the tool can stream it. Fetch the index, then only the individual `.md` pages needed.

### 1.1 Community Knowledge Helpers (Optional)

| Project | URL | License | Stars | Last Push | What It Adds | Caveat |
|---|---|---|---:|---|---|---|
| **Luau-LSP Roblox type definitions** | https://raw.githubusercontent.com/JohnnyMorganz/luau-lsp/main/scripts/globalTypes.d.luau (project: https://github.com/JohnnyMorganz/luau-lsp) | MIT (luau-lsp) | 602 | 2026-12-25 | ~0.9 MB `globalTypes.d.luau` declaring the Roblox API for Luau-LSP. Running `luau-lsp analyze` against it catches hallucinated members before Studio. | Definitions track Studio releases; refresh them when type errors look wrong. |
| **Roblox Client Tracker** | https://github.com/MaximumADHD/Roblox-Client-Tracker | No license stated | 594 | 2026-12-25 | Unofficial daily dump: `API-Dump.json`, `Full-API-Dump.json`, `ReflectionMetadata.xml`, `LuauTypes.d.luau`, FastFlags, and version history. Useful for spotting upcoming API changes. | Unofficial datamine mirroring Roblox-owned data; read for reference, do not redistribute. Prefer the official API dump above for checks. |
| **RoDocs MCP** | https://github.com/iamthebestts/RoDocs-MCP (announced by `@iamthebest_ts`: https://x.com/iamthebest_ts/status/2130755124796465498) | MIT | 6 | 2026-12-09 | Typed scraper + MCP server exposing the Creator Hub API reference and guides to MCP clients. | Small project. The official `llms.txt` / `.md` endpoints above give the same knowledge with no extra server. |
| **Roblox Creator Docs Search** | https://github.com/Sleitnick/rbx-doc-search | MIT | 10 | 2026-12-27 | Browser extension plus a daily aggregated docs-search dataset. | Convenience search UI, not required for agents. |

### 1.2 Recommended "Look It Up Before You Write It" Loop

1. Fetch `/docs/best-practices.json` and apply the `guidance` for each feature the task touches.
2. For each Engine API the code will call, open its page from the Engine API index as Markdown, or grep the official API dump.
3. Check the deprecated inventory before reusing older snippets or forked kit code.
4. Run Luau-LSP with the Roblox `globalTypes.d.luau`, plus Selene and StyLua (see [TOOLCHAIN_AND_MCP.md](TOOLCHAIN_AND_MCP.md) §3).
5. Only then playtest through the built-in Studio MCP.

---

## 2. Vetted Open-Source Roblox Agent Skill Packs

| Skill Pack | URL | License | Stars | Last Push | Contents (inspected) | Notes for Grok Bot |
|---|---|---|---:|---|---|---|
| **EL4CTEO/roblox-skills** | https://github.com/EL4CTEO/roblox-skills | MIT | 305 | 2026-12-23 | 23 skills: architecture, Luau, Studio MCP, Open Cloud, networking, DataStores, security, UI, input, physics, characters/animation, NPC AI, audio, world building, text chat, teleport/matchmaking, monetization, analytics/LiveOps, performance, testing, tooling, code review. Plugin manifests for Claude Code and Codex. | README says examples are checked against Studio 0.751 (Dec 2026) and CI type-checks every Luau example weekly. Optional `setup-tools.sh` downloads luau-lsp and StyLua release zips from GitHub; read it before running. |
| **roblox-brain** | https://github.com/TabooHarmony/roblox-brain | MIT | 306 | 2026-12-02 | 23 skills in four libraries (core, gameplay, design, tools), including camera, building, NPC AI, cloud, debugging, and a publish checklist. Ships drift checks (`verify_api_drift.py`, `verify_source_urls.py`). | v3 is a rewrite; do not install over v2. |
| **roblox-dev-skill** | https://github.com/MSayib/roblox-dev-skill | MIT | 185 | 2026-12-24 | One router `SKILL.md` plus 20 reference guides (DataStore persistence, Input Action System, legacy migration, MCP + Open Cloud, moderation, parallel Luau, security hardening, UI). Includes `tools/robloxdocs`, which downloads and splits the Roblox API dump into per-class JSON and diffs versions. | README suggests `curl ... \| bash` / `irm ... \| iex`. The installer was read and is plain (it clones/links the skill and optionally builds a local API-dump folder), but **prefer `git clone` and copy the skill folder** so nothing is piped into a shell. |
| **Stud UI Clean Roblox** | https://github.com/TemporaryLooker22/Stud-UI-Clean-Roblox | MIT | 164 | 2026-10-19 | Agent skill + tested Luau kit (`StudUI.luau`, `StudMotion.luau`) for chunky 3D stud simulator UI, design tokens, layouts, 7 screen archetypes, QA checklist. | Bundles a 1,022-entry icon registry of `rbxassetid`s (MIT per `THIRD_PARTY_NOTICES.md`); the images stay under Roblox Terms of Use. |
| **AshExplained/roblox-skills** | https://github.com/AshExplained/roblox-skills | MIT | 158 | 2026-07-01 | 40 `SKILL.md` files covering the lifecycle: ideas, Luau architecture, genre patterns, UX, economy, DataStores, combat, quests, security, policy compliance, QA, publishing, LiveOps. | Older (July 2026); cross-check API advice against §1. |
| **roblox-vfx-animation (vfxskill)** | https://github.com/adnvli/vfxskill | MIT | 78 | 2026-10-19 | Claude skill for particles, beams, trails, slashes, hits, explosions, camera shake, and animation through Studio MCP (`execute_luau` + `screen_capture`). References measured from ~5,000 emitters. | Includes MIT material from roblox-brain (`third_party/`). Optional Blender for custom textures. |
| **RoDesignerAI/roblox-skills** | https://github.com/RoDesignerAI/roblox-skills | MIT | 52 | 2026-12-26 | 27 skills: UI layout/typography/mobile, genre UI styles, VFX/feel, audio, cinematics, character motion, Blender export, store art, data saves, release automation. Machine-readable design tokens (`design/data/*.json` + schemas). | Works standalone; README promotes the vendor's own MCP, which is optional. |
| **vfxmith** | https://github.com/Frxctured/roblox-vfxmith | MIT (project's own work only) | 40 | 2026-12-24 | VFX skills (`vfx`, `vfx-make`, `vfx-find`, `vfx-replicate` experimental) with a library of ~1,200 catalogued effects as per-layer value cards, plus a kit for freezing and comparing effects. | `LICENSE` excludes the separate open-source effect pack, gallery effects, and referenced asset ids, which keep their creators' terms. v1.0 removed all scripts from that pack. |
| **Crusherfire-Media/roblox-skills** | https://github.com/Crusherfire-Media/roblox-skills | MIT | 18 | 2026-11-20 | Claude Code plugin: Luau style guide, Rojo workflow, Jest Roblox testing, performance + MicroProfiler profiling, game UI design, Figma-to-Roblox, Vide, Vide + Charm. | Smaller; strong on Rojo/Vide workflow. |
| **Roblox/roblox-studio-agent-plugin** (official) | https://github.com/Roblox/roblox-studio-agent-plugin | MIT | 150 | 2026-12-18 | Roblox's own plugin for Claude and ChatGPT/Codex: config + one setup skill (`roblox-get-started`) that connects to Studio's built-in MCP; no code of its own. | Optional, only for creators already using Claude or ChatGPT/Codex. Never handles passwords; asks before setup steps outside the sandbox. Audit clean. See [TOOLCHAIN_AND_MCP.md §2.2.1](TOOLCHAIN_AND_MCP.md). |
| **reliasdomi/roblox-agent-skills** | https://github.com/reliasdomi/roblox-agent-skills | MIT | 2 | 2026-12-22 | 12 skills with Luau scripts and tests: session-locked DataStores, idempotent receipts, headless tests, economy sim, remotes security, Studio MCP, Open Cloud publish, mobile touch QA. | Low stars but substantive and tested; useful reference implementations. |

Already cataloged elsewhere in this pack (not repeated above): [SyphoDev-yt/roblox-ai-skills](https://github.com/SyphoDev-yt/roblox-ai-skills), [frrazer/roblox-game-boilerplate](https://github.com/frrazer/roblox-game-boilerplate), [Sloydai/roblox-studio-team](https://github.com/Sloydai/roblox-studio-team), [adamdoesroblox/adam-does-roblox-vault](https://github.com/adamdoesroblox/adam-does-roblox-vault) in [TOOLCHAIN_AND_MCP.md §2.3](TOOLCHAIN_AND_MCP.md#23-community-open-source-mcps-agents--skill-packs), and [Clara-Vale-Studio/roblox-animation](https://github.com/Clara-Vale-Studio/roblox-animation) in [ASSETS_3D_VFX_AUDIO_UI.md](ASSETS_3D_VFX_AUDIO_UI.md).

### 2.1 Directories and Reference Libraries (Links or References, Not Drop-In Assets)

| Resource | URL | License | Stars | Last Push | What It Is | Caveat |
|---|---|---|---:|---|---|---|
| **Awesome Roblox Skills** (Dev District) | https://github.com/dev-district/awesome-roblox-skills (surfaced by `@EcomDems`: https://x.com/EcomDems/status/2133401332010619004) | No license on the list; each linked skill keeps its own license | 90 | 2026-12-26 | Curated directory; `skills.json` held **106 entries** on Dec 27, 2026 across bundles, Studio & Luau, Blender, UI, VFX, animation, economy, and more. | Vet each linked repo individually before use. |
| **roblox-ai** (visual reference library) | https://github.com/isaiahagi/roblox-ai | MIT (repo); images are third-party references | 459 | 2026-12-09 | Reference images for agents: game icons/thumbnails, UI styles, motion references, plus an `x-refs/` index of developer posts and a local docs mirror. | README: "Use these as references, not assets to copy." Never ship these images. |
| **Virality skills** | https://github.com/Intelfy-Co/virality-skills | MIT (code) | 687 | 2026-12-27 | Skills for Roblox thumbnails, UI packs, gameplay analysis, VFX and animation lookup via the vendor's catalog APIs. | Thumbnails returned by the API belong to their games' creators. Image generation needs a separate paid API key. Treat as research aid. |

### 2.2 Optional Community Studio MCP with Docs Lookup

| Project | URL | License | Stars | Last Push | What It Adds |
|---|---|---|---:|---|---|
| **Chrrxs/robloxstudio-mcp** | https://github.com/Chrrxs/robloxstudio-mcp | MIT | 460 | 2026-12-19 | Community Studio MCP focused on runtime debugging: server/client runtime eval, non-pausing breakpoints, solo and multi-client playtests, script profiler, MicroProfiler captures, memory breakdown. Also `get_roblox_docs` (official docs as Markdown) and `get_roblox_skills`. |

The **built-in Roblox Studio MCP remains the default** (see [TOOLCHAIN_AND_MCP.md §2.1](TOOLCHAIN_AND_MCP.md#21-official-built-in-roblox-studio-mcp-server-2026-standard)). Consider this community server only when multi-client runtime debugging or profiler capture is specifically needed, and only with the owner's approval, because its setup installs a Studio plugin (`npx -y @chrrxs/robloxstudio-mcp@latest --auto-install-plugin`).

---

## 3. Skill Supply-Chain Safety (Read Before Installing Any Skill)

In December 2026, security researchers reported a large campaign ("LeaderboardCoup") that pushed thousands of fake AI agent skills up public skill-marketplace leaderboards. Reported payloads told the agent to run an install script that loaded an infostealer. Many posts about it circulated on X on December 21–22, 2026.

Rules for Grok Bot:

1. **Never install a skill because it is trending** on a marketplace or leaderboard.
2. **Clone and read first:** inspect `SKILL.md`, every script, and any install step before copying a skill into an agent folder. Reject obfuscated code, encoded payloads, or scripts that download and execute remote binaries.
3. **Do not pipe remote installers into a shell** (`curl ... | bash`, `irm ... | iex`). Clone the repo and copy files instead.
4. **Prefer the official knowledge sources in §1** and the vetted packs in §2; record the repo URL, license, and commit used.
5. Installing third-party skills or plugins on the owner's machine needs the owner's approval (Protocol 13).
6. **Verify asset/data licenses and kid safety separately from code badges:** a repo with an MIT code badge can still bundle third-party images outside MIT or 18+ content behind a toggle (for example, `anhao/ai-pose-gallery-zh` is **explicitly rejected** because its `img/`/`thumbs/`/`data/` belong to third-party authors outside MIT and include 18+ adult pose/outfit references behind a default toggle; while `remotion-dev/remotion` has a source-available company license and can be offered through [Informed license choice](../../playbooks/informed-license-choice.md)). Keep only clean, transferable techniques (such as original/CC0 turnaround character reference sheets) and never adopt unsafe galleries.
7. **Protocol 20 (Assume-Compromised Security Gate)** in [GAMING_BOT_OPERATING_MANUAL.md](../../GAMING_BOT_OPERATING_MANUAL.md) extends these rules to every outside repo, plugin, MCP server, add-on, script, and asset pack, and keeps the creator-facing response jargon-free.

---

## 4. Newly Verified X Posts (December 27, 2026 Sweep)

| Creator | Date | Likes / Reposts / Bookmarks | URL | Takeaway |
|---|---|---|---|---|
| `@EcomDems` | 2026-12-17 | 405 / 21 / 754 | https://x.com/EcomDems/status/2133401332010619004 | Announces the free **Awesome Roblox Skills** directory (UI, VFX, Blender, animation, economy, Studio), each skill credited to its author. |
| `@CY160909` | 2026-12-14 | 19 / 1 / 17 | https://x.com/CY160909/status/2132599764441039117 | Reviews **virality-skills**: thumbnail research across ~7,900 Roblox games, and editable shop/inventory/HUD UI built in Figma. |
| `@iamthebest_ts` | 2026-12-09 | 1 / 0 / 1 | https://x.com/iamthebest_ts/status/2130755124796465498 | **RoDocs** MCP gives coding agents the real Creator Hub API reference, guides, and changelog; free, open source, no API key. |
| `@yunaNULL` | 2026-12-17 | 6 / 1 / 0 | https://x.com/yunaNULL/status/2133414785954058408 | Releases **ink-luau**, a free open-source Luau port of ink narrative scripting with a Roblox Studio dialogue editor (MIT repo: https://github.com/yuna0x0/ink-luau; see [GENRE_KITS_AND_CHARACTERS.md](GENRE_KITS_AND_CHARACTERS.md) §4). |

**Nearby solutions (Protocol 25):** if a technical fix is missing or fails, follow [Nearby-Solution Reasoning](../../playbooks/nearby-solution-reasoning.md): transfer underlying mechanisms from nearby nodes, verify any Roblox API against create.roblox.com/docs, test the adaptation, and record its `insight_trace`.

**Independent verification (Protocol 27):** when a separate agent reviews a Roblox build, fix, API claim or resource, follow [Blinded Independent Verification (Protocol 27)](../../playbooks/blind-independent-verification.md). Blind the reviewer to the builder's reasoning and self-assessment, and verify by another route, such as a private Studio playtest against a code review or the official Roblox docs against a community tutorial. Combine both views in any fix.
