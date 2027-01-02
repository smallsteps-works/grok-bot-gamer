# Roblox Engine Pack — Toolchain, Studio MCP, Luau Frameworks & CI/CD

> **Engine Pack:** `engines/roblox/` (Phase 1)  
> **Applies to:** [Stages 2, 3, 4, 8, 9, 11, 13](../../lifecycle/ROBLOX_LIFECYCLE_OUTLINE.md)  
> **Core Protocols Enforced:** [Protocol 2 (Zero-Fabrication API Rule), Protocol 4 (Immutable Builds), Protocol 7 (Tier 0–2 Maker/Checker), Protocol 13 (Supply-Chain & Approval Gates)](../../GAMING_BOT_OPERATING_MANUAL.md)  
> **Starter Templates:** [rokit.toml](templates/rokit.toml) | [default.project.json](templates/default.project.json) | [selene.toml](templates/selene.toml) | [stylua.toml](templates/stylua.toml) | [scripts/build.sh](templates/scripts/build.sh) | [tests/test_boot_integrity.luau](templates/tests/test_boot_integrity.luau) | [tests/run.luau](templates/tests/run.luau)

---

## Executive Summary & Recommended Default Stack for Grok Bot Gaming

The Roblox open-source engineering ecosystem underwent a massive inflection point in 2025–2026. Legacy tools (**Aftman**, **Foreman**, **TestEZ**, **Knit**, **ProfileService**, **Red**, **Tarmac**, and standalone MCP wrappers like **studio-rust-mcp-server** and **boshyxd/robloxstudio-mcp**) have either been formally archived or superseded by faster, strictly typed, AI-friendly successors. Simultaneously, Roblox shipped three game-changing platform capabilities in 2026:

1. **Built-in Roblox Studio MCP Server** (`create.roblox.com/docs/studio/mcp`) — native stdio MCP server inside Studio supporting script editing, Luau execution, instance inspection, automated playtesting with screenshots/video, and keyless Open Cloud calls.
2. **Headless Roblox Studio MCP (Early Access, Dec 2026)** — allows AI agents to run Studio without a GUI to edit and playtest places with lower resource overhead.
3. **350+ New Open Cloud API Endpoints (Dec 2026)** — across 20+ categories (assets, groups, localization, analytics, matchmaking, Studio, ads), directly accessible from Studio MCP and CI/CD pipelines.

### Recommended Beginner-Friendly Default Stack (Grok Bot Gaming)
To prevent choice paralysis for beginners with zero prior coding experience, a Grok Bot building Roblox games should default to the following battle-tested, MIT/MPL-2.0/Apache-2.0 open-source stack (closely aligned with late-2026 community consensus):

| Layer | Recommended Default | Why This Default for AI + Beginners |
| --- | --- | --- |
| **Toolchain Manager** | **Rokit** (`rojo-rbx/rokit`) | Fast, active successor to archived Aftman; single `rokit.toml` pins all CLI tools. |
| **File Sync / Build** | **Rojo** (`rojo-rbx/rojo`) | Industry standard; lets Grok Bot edit real `.luau` files on disk, build `.rbxl`/`.rbxlx`, and live-sync into Studio. |
| **Package Manager** | **Wally** (or **Pesde** for Lune + Roblox) | Wally has the largest Roblox package ecosystem; Pesde is rapidly rising for multi-runtime (Roblox + Lune) projects. |
| **Studio AI Bridge** | **Built-in Roblox Studio MCP** | Zero external server install; safe by design (`save_place` never publishes live). |
| **Local Runtime / Tests** | **Lune** (`lune-org/lune`) | Runs Luau + manipulates `.rbxl`/`.rbxm` files headlessly on Linux without Studio. |
| **Lint / Format / Types** | **Luau-LSP** + **Selene** + **StyLua** | Catches AI-generated Luau type/API mistakes before Playtest. |
| **Architecture** | **Plain Modular Luau** (single-script bootstrapper) | Avoids archived Knit boilerplate and `roblox-ts` translation friction; LLMs write native strict Luau (`--!strict`) far better than `roblox-ts`. |
| **UI & State** | **Vide** + **Charm** (or **Fusion**) | Lightweight, reactive, strictly typed; Vide + Charm is the top late-2026 community favorite. |
| **Data Persistence** | **ProfileStore** (or **Accord** for trading) | Official successor to ProfileService with session locking; Accord adds crash-safe cross-server transactions. |
| **Networking** | **Blink** or **ByteNet** (or **Zap**) | Buffer-backed, strictly typed, prevents remote-event bloat and exploiters. |
| **Core Utilities** | **Trove** (or **Janitor**), **LemonSignal** / **RbxUtil Signal**, **Iris** (debug UI), **Cmdr** (admin console) | Prevents memory leaks, standardizes events, and gives beginners instant in-game debug menus. |
| **Assets & CI/CD** | **Asphalt** + **Mantle** / **rbxcloud** + **GitHub Actions** | Declarative asset uploads and automated build/lint/test/publish pipelines. |

---

## 1. Sync & Toolchain Managers

Modern Roblox development keeps source code as plain `.luau` files on disk (version-controlled with Git) and syncs or compiles them into Roblox place files (`.rbxl` binary / `.rbxlx` XML) or live Studio sessions.

| Tool | Repository | License | Stars | Status (Dec 2026) | Last Push | Role & Notes |
| --- | --- | --- | ---: | --- | --- | --- |
| **Rojo** | https://github.com/rojo-rbx/rojo | MPL-2.0 | 2,019 | Active | 2026-12-19 | Gold-standard sync & build tool (`rojo serve`, `rojo build -o game.rbxl`). Maps filesystem folders to Roblox DataModel via `default.project.json`. |
| **Argon** | https://github.com/argon-rbx/argon | Apache-2.0 | 158 | Active | 2026-07-01 | Two-way sync alternative to Rojo (supports syncing changes *back* from Studio to disk, built-in Wally/project management). Good for builders who edit heavily inside Studio UI. |
| **Lune** | https://github.com/lune-org/lune | MPL-2.0 | 1,038 | Active | 2026-11-30 | Standalone Luau runtime (written in Rust). Runs Luau scripts on Linux/macOS/Windows, reads/writes `.rbxl`/`.rbxm` files natively via `@lune/roblox`, and powers build scripts & headless unit tests. |
| **Rokit** | https://github.com/rojo-rbx/rokit | MIT | 570 | Active | 2026-09-27 | **Modern toolchain manager** (`rokit.toml`). Installs and pins Rojo, Wally, Selene, StyLua, Lune, Asphalt, etc. **Recommended successor to Aftman and Foreman.** |
| **Foreman** | https://github.com/Roblox/foreman | MIT | 274 | Active (Legacy) | 2026-12-08 | Roblox's original toolchain manager (`foreman.toml`). Still maintained for Roblox internal/legacy repos, but most community projects migrated to Rokit. |
| **Aftman** | https://github.com/LPGhatguy/aftman | MIT | 195 | **Archived** | 2025-07-09 | Former successor to Foreman. **Archived in July 2025 — migrate to Rokit.** |
| **Wally** | https://github.com/UpliftGames/wally | MPL-2.0 | 542 | Active | 2026-10-12 | Cargo-inspired package manager (`wally.toml`) with the largest Roblox Luau package registry (`wally.run`). |
| **Pesde** | https://github.com/pesde-pkg/pesde | MIT | 143 | Active | 2026-12-25 | Next-gen Luau package manager (`pesde.toml`) supporting **multiple runtimes** (Roblox, Lune, pure Luau) and native binary tool management. Very actively developed in late 2026. |
| **Darklua** | https://github.com/seaofvoices/darklua | MIT | 261 | Active | 2026-07-13 | Luau/Lua code transformer & bundler (resolves string `require` paths, bundles modules, strips debug code, minifies). Essential when sharing Luau code across Lune + Roblox or using string requires. |
| **rbx-dom** | https://github.com/rojo-rbx/rbx-dom | MIT | 216 | Active | 2026-12-22 | Core Rust library for parsing, mutating, and serializing Roblox binary (`.rbxl`, `.rbxm`) and XML (`.rbxlx`, `.rbxmx`) DOM files. Powers Rojo, Lune, and custom CLI place generators. |

### Migration Cheat Sheet (Legacy -> Modern)
- **Toolchain manager**: Foreman / Aftman (archived) -> **Rokit** (`rokit.toml`)
- **Package manager**: Manual Studio Toolbox / Git submodules -> **Wally** (broadest Roblox registry) or **Pesde** (multi-runtime Luau + Lune)
- **Binary/XML Place Manipulation**: Manual Studio XML hacking -> **Lune** (`@lune/roblox`) or **rbx-dom** (Rust)

---

## 2. AI & MCP Bridges for Roblox Studio

### 2.1 Official Built-in Roblox Studio MCP Server (2026 Standard)
- **Docs**: https://create.roblox.com/docs/studio/mcp
- **Open Cloud via MCP Docs**: https://create.roblox.com/docs/studio/mcp-open-cloud
- **Status**: **Built directly into Roblox Studio** (replaces `Roblox/studio-rust-mcp-server`, which was officially **archived on April 3, 2026** with a warning directing users to the built-in server).
- **macOS status bar (verified Dec 27, 2026):** the bottom-right status bar shows an **`MCP off`** toggle for Roblox Studio's built-in local Studio MCP server. If it reads **`MCP off`**, the local server is not running yet — turn it on there, or use the Assistant menu path below.
- **How to enable**: Studio -> **Assistant** -> `…` -> **Manage MCP Servers** -> toggle **Enable Studio as MCP server** -> **Quick connect** (supports Claude Code, Codex CLI, Cursor, VS Code, Claude Desktop, Gemini CLI, Antigravity, or any stdio MCP client).

**Verified Built-in MCP Tool Surface**:
- **Scripts**: `script_read`, `multi_edit` (creates/edits scripts), `script_search`, `script_grep`
- **DataModel Exploration**: `search_game_tree`, `inspect_instance`, `subagent` (`explore` and `playtest` autonomous subagents)
- **Luau Execution**: `execute_luau` (runs Luau in `Edit`, `Client`, or `Server` DataModel)
- **Playtesting & Visual Verification**: `get_studio_state`, `start_stop_play`, `get_console_output`, `screen_capture` (supports both still screenshots and **playtest video recording** to catch animation stutter/flicker, plus cross-place teleport playtesting without publishing)
- **Simulated Player Input**: `character_navigation`, `user_keyboard_input`, `user_mouse_input`
- **Built-in AI Generation & Assets**: `generate_mesh`, `generate_material`, `generate_animation`, `generate_avatar`, `generate_procedural_model`, `wait_job_finished`, `search_asset`, `insert_asset`, `upload_image`, `store_image`
- **Place & Session Management**: `list_roblox_studios`, `list_place`, `open_place`, `save_place`, `close_place`, `submit_feedback`, `http_get`, `skill`

> **Critical Safety Guardrails for Grok Bot**:
> 1. **`save_place` never publishes**: Players never see AI edits until the human owner manually hits Publish (or authorizes a CI/CD publish).
> 2. **Asset uploads are permanent & moderated**: Community reports on X (e.g., `@AndyImpLabs`, Dec 3, 2026) highlight that agent-uploaded images/assets via Studio MCP are permanent and subject to Roblox moderation ("you're responsible for what's uploaded"). Grok Bot should always require human visual approval before calling `upload_image` or publishing assets.
> 3. **Scope awareness**: Connected MCP clients can open and modify *any* place the Studio user can open, not just the currently open place.

### 2.2 Headless Roblox Studio MCP (Early Access, Dec 2026)
- **Announcement**: https://create.roblox.com/docs/studio/mcp
- Allows AI agents to spin up Roblox Studio without a desktop GUI to edit and playtest places with dramatically lower RAM/CPU overhead, pairing with the 350+ new Open Cloud endpoints.

### 2.2.1 Official Roblox Studio Plugin for AI Assistants (MIT, vetted December 28, 2026)

- **Repository:** [`Roblox/roblox-studio-agent-plugin`](https://github.com/Roblox/roblox-studio-agent-plugin) — **MIT** (LICENSE file: "Copyright (c) 2026 Roblox Corporation"), latest release v0.2.3, 150 stars.
- **What it is:** Roblox's own plugin that connects **Claude** (Claude Code, Cowork) and **ChatGPT / Codex** (desktop app, Codex CLI) to Studio's **built-in** MCP server. It ships configuration and one setup skill (`roblox-get-started`) and **contains no code of its own**; it runs the `StudioMCP` binary installed with Studio.
- **Setup flow:** the creator asks *"Get me set up with Roblox Studio."* The skill checks what is missing and asks once. After one approval it may download the Studio installer from `setup.rbxcdn.com`, verify Roblox's signature, and open Studio. The creator signs in, opens a place, and turns on **Assistant → … → Settings → MCP Servers → Enable Studio as MCP server** themselves (ChatGPT/Codex also enable **Quick Connect → ChatGPT (codex)**). Verify with *"list my open Roblox Studio windows"*.
- **Safety properties (from its SECURITY notes):** never asks for, reads, or stores passwords or sign-in tokens; never edits Studio settings files; never installs third-party MCP servers, proxies, or `npx` packages; never registers a second Studio MCP server. Supply-chain audit of the repo: clean.
- **Undo caveat (official README):** the assistant edits scripts and instances and runs Luau directly, and *not every change can be undone from Studio* — save or publish a version of the place before bigger agent changes.
- **When to use:** only when the creator already works in Claude or ChatGPT/Codex on macOS/Windows. It is an optional convenience wrapper around the same built-in Studio MCP in §2.1, not a new default. Web/mobile chats cannot reach Studio's local MCP server.

### 2.3 Community Open-Source MCPs, Agents & Skill Packs

| Project | Repository / URL | License | Stars | Status (Dec 2026) | Last Push | What It Adds |
| --- | --- | --- | ---: | --- | --- | --- |
| **Roblox Studio Rust MCP** | https://github.com/Roblox/studio-rust-mcp-server | MIT | 514 | **Archived** | 2026-04-03 | Legacy standalone Rust MCP server. Superseded by built-in Studio MCP. |
| **boshyxd/robloxstudio-mcp** | https://github.com/boshyxd/robloxstudio-mcp | MIT | 512 | **Archived** | 2026-06-06 | Popular early community MCP server; archived after Roblox shipped native Studio MCP. |
| **weppy-roblox-mcp** | https://github.com/hope1026/weppy-roblox-mcp | Custom (check repo) | 100 | Active | 2026-12-26 | Active community Studio MCP server + plugin adding terrain, lighting, and bidirectional project sync for Claude Code, Cursor, Codex, and Gemini. |
| **RGblox** | https://github.com/RidTheWann/RGblox | MIT | 28 | Active | 2026-12-23 | AI-powered Roblox dev toolkit for building, syncing, verifying, and playtesting games via Studio MCP. |
| **Roblox AI Skills (SyphoDev)** | https://github.com/SyphoDev-yt/roblox-ai-skills | Custom (check repo) | 519 | Active | 2026-12-10 | 18 reusable agent skills (Luau code, JSON-spec-to-Studio UI workflow, maps, 3D models, VFX, SFX, animation, cutscenes, analytics) for Claude Code / Codex / Cursor / Gemini CLI. |
| **Roblox Game Boilerplate** | https://github.com/frrazer/roblox-game-boilerplate | Unlicense | 145 | Active | 2026-12-22 | Purpose-built AI-agent starter repo: Rojo, Wally, typed Packet networking, Accord data persistence, strict Luau, and a pre-written `AGENTS.md`. |
| **Sloyd Roblox Studio Team** | https://github.com/Sloydai/roblox-studio-team | MIT | 0 | Active | 2026-11-10 | Multi-role agent skill pack turning a coding agent into a miniature Roblox game studio (design doc, Roblox-limit-compliant 3D props, skins, skybox, Rojo-ready Luau). |
| **Adam Does Roblox Vault** | https://github.com/adamdoesroblox/adam-does-roblox-vault | Custom (check repo) | 12 | Active | 2026-12-14 | Obsidian knowledge base (1,480+ notes) teaching AI coding agents Luau, Studio MCP, game systems, UI, monetization, and free CC0 assets. |
| **Roqer** | https://roqer.dev/ | Open-source | — | Active | Dec 2026 | Open-source desktop AI agent + Studio plugin that reads your active Studio selection, edits the live place, and runs automated playtests. |

> **More AI skills & machine-readable Roblox knowledge (Dec 27, 2026 sweep):** official Creator Docs `llms.txt` / `best-practices.json` / `.md` pages, the official Engine API dump, and 10 newly vetted agent skill packs are cataloged in [AI_SKILLS_AND_KNOWLEDGE.md](AI_SKILLS_AND_KNOWLEDGE.md), including skill supply-chain safety rules.

### 2.4 Headless / CLI Luau Execution & Grok Bot Linux-to-Studio Architecture

Because a Grok Bot typically runs on a **Linux container/box** (where Roblox Studio Desktop does not run natively), the winning architecture separates **offline engineering on Linux** from **live engine verification**:

1. **Linux Box (Grok Bot Workspace — 100% Autonomous, Zero GUI)**:
   - Manages dependencies via **Rokit** (`rokit.toml`) and **Wally** / **Pesde**.
   - Writes strictly typed `--!strict` Luau modules under `src/server`, `src/client`, `src/shared`.
   - Runs **StyLua** (format) -> **Selene** (lint) -> **Luau-LSP** (static typecheck against Roblox API types) -> **Lune** (unit tests + headless `.rbxl`/`.rbxm` assembly via `@lune/roblox`).
   - Compiles a complete playable `.rbxl` or `.rbxlx` place file with `rojo build -o build.rbxl`.
2. **Cloud Verification (Headless Roblox Engine — No Local Studio Needed)**:
   - Uses **Open Cloud Luau Execution API** (`create.roblox.com/docs/cloud/reference/features/luau-execution`) to run integration tests and procedural generation scripts inside a real Roblox server with full DataModel & engine APIs (up to 5 min/task, 10 concurrent tasks/place, binary payload support, `SerializationService`, and `SavePlaceAsync`).
   - **Set `Lighting.Technology` explicitly in every generated `.rbxl`** (see [Section 5.5](#55-compatibility-lighting-is-sunset--set-lightingtechnology-in-rojolune-builds-verified-dec-2026)): a Rojo/Lune build that leaves `Lighting` untouched can open in Studio with the *"Migration from Compatibility to Voxel Lighting"* dialog.

> **Plain-English testing split (share this with beginners):**
> - **Open Cloud Luau Execution** runs real headless Roblox server tests straight from the Linux bot (zero Mac/PC setup).
> - **Roblox Studio's built-in MCP** runs locally on the user's Mac/PC when they want live visual playtest screenshots.

#### 2.4.1 Beta Game Server API: Multi-Step Server Tests Without Studio (Open Cloud, announced Dec 17, 2026)

Documented in the official Open Cloud reference [*[Beta] Game Server APIs for Team Test and Team Create*](https://create.roblox.com/docs/cloud) and resurfaced on X on December 28, 2026.

- **What it adds:** start and stop a **Team Test** or **Team Create** server for any place the key's owner can edit, without Studio being open; list running servers; send Luau scripts to a running server and read return values plus prints, warnings, and errors; track each script's state.
- **Difference from Luau Execution:** a Luau Execution task runs one script and ends. A game server **stays up until stopped or idle for three minutes**, so several scripts can run in sequence against the same game state (set something up → act → check what happened).
- **Server types:** `TEAM_TEST` — playtest server on the latest or a chosen place version, up to **five** concurrent per place. `TEAM_CREATE` — joins the place's live editing session, so scripts **can edit the place**; only **one** per place, shared with Studio.
- **Scopes:** the same `universe.place.luau-execution-session:read` / `:write` scopes as Luau Execution (the `luau-execution-sessions` permission in the API-key UI, §5.4). Team Create scripts need a user-owned API key or OAuth app.
- **Limits:** start up to 1 server/second and 12/minute; other requests 45/minute. Errors return message and severity only — **no stack traces yet**. Beta: behavior may change.
- **Scope-forwarding warning:** tasks on Team Create servers authorize cloud-backed calls with the scopes on the API key (at launch, `SavePlaceAsync` with `universe:write` to save and `universe:publish` to publish), and coverage may expand later. Keep the key least-privilege.
- **Smart default:** use `TEAM_TEST` for agent self-checks and pre-release version checks. Do **not** use `TEAM_CREATE` servers, and never publish from them, without the owner's explicit approval. Human visual playtest is still required before "ready to test".

3. **Owner's Desktop (Visual Polish & Playtesting)**:
   - Owner opens Roblox Studio on macOS/Windows, syncs via **Rojo** (`rojo serve`) or **Argon**, and optionally connects **Built-in Roblox Studio MCP** (or **Headless Studio MCP** once out of Early Access) so the agent can inspect visuals via `screen_capture`, simulate player input, and debug live console output.

---

## 3. Luau Static Analysis, Formatting & Testing

AI coding agents dramatically increase Luau output speed, which makes automated static gates mandatory before hitting Play in Studio.

| Tool | Repository | License | Stars | Status (Dec 2026) | Last Push | Purpose & Beginner Guidance |
| --- | --- | --- | ---: | --- | --- | --- |
| **Luau-LSP** | https://github.com/JohnnyMorganz/luau-lsp | MIT | 601 | Active | 2026-12-25 | Language server & CLI type-checker (`luau-lsp analyze`). Downloads official Roblox API definitions so AI mistakes (wrong property names, deprecated methods, nil dereferences) are caught offline in milliseconds. |
| **Selene** | https://github.com/Kampfkarren/selene | MPL-2.0 | 873 | Active | 2026-11-30 | Fast Rust linter for Lua/Luau (`selene.toml` with `std = "roblox"`). Catches unused variables, shadowed globals, deprecated Roblox APIs, and common bug patterns. |
| **StyLua** | https://github.com/JohnnyMorganz/StyLua | MPL-2.0 | 2,397 | Active | 2026-12-24 | Opinionated Luau code formatter (`stylua.toml`). Eliminates style drift across AI-generated files. |
| **Jest-Lua (Roblox)** | https://github.com/Roblox/jest-roblox | MIT | 60 | Active | 2026-12-08 | Official Roblox-maintained Jest port for Luau. **Modern successor to archived TestEZ.** Supports rich matchers, mocks, snapshots, and async testing. (Community fork also exists at https://github.com/jsdotlua/jest-lua, 58★, last pushed 2024-12-23.) |
| **TestEZ** | https://github.com/Roblox/testez | Apache-2.0 | 212 | **Archived** | 2024-03-05 | Legacy BDD testing library. **Archived March 2024 — use Jest-Lua or Lune tests for new projects.** |

### Lune Unit Testing Pattern (Headless on Linux)
Because **Lune** runs Luau outside Roblox Studio in milliseconds, pure game logic (economy math, inventory validation, combat damage formulas, loot tables, state machines) should be decoupled from `Workspace`/`Players` and tested directly on Linux via `lune run tests/run.luau`. Engine-dependent integration tests (physics, DataStores, RemoteEvents) then run via **Jest-Lua** inside Studio MCP playtest or **Open Cloud Luau Execution API**.

---

### Tier 0 Boot-Integrity Gate (Mandatory, Verified live Dec 27, 2026)
Run [templates/tests/test_boot_integrity.luau](templates/tests/test_boot_integrity.luau) before any build is handed to testers or pushed to staging:

```bash
rojo build default.project.json -o build.rbxl
lune run tests/test_boot_integrity.luau -- . build.rbxl
# or run every Tier 0 Lune gate:
lune run tests/run.luau build.rbxl
```

It checks five boot invariants: (a) zero circular `require` loops, (b) every waited-on remote name exists in `Remotes.luau`, (c) `SpawnLocation`s exist only in the Lobby, (d) the `Main` Script / LocalScript are enabled in the built `.rbxl`, and (e) startup is isolated in `pcall` with the HUD initialized first. [templates/scripts/build.sh](templates/scripts/build.sh) runs it automatically before and after the Rojo build. Why it is mandatory and how each invariant works: [LUAU_ARCHITECTURE_AND_PATTERNS.md, Section 7](LUAU_ARCHITECTURE_AND_PATTERNS.md#7-mandatory-tier-0-boot-integrity-gate).

## 4. Open-Source Luau Frameworks & Core Libraries

### 4.1 Architecture & Entity Component Systems (ECS)

| Tool | Repository | License | Stars | Status (Dec 2026) | Last Push | Verdict & Guidance |
| --- | --- | --- | ---: | --- | --- | --- |
| **Knit** | https://github.com/Sleitnick/Knit | MIT | 636 | **Archived** | 2024-07-31 | **Archived by author Stephen Leitnick.** Why devs moved away: Knit hides networking behind untyped dynamic service tables (breaking strict Luau typechecking), encourages monolithic service coupling, and adds unnecessary indirection over standard `ModuleScript`s + typed networking (Blink/ByteNet). *When it's still fine*: maintaining existing legacy games. *For new games*: use a lightweight single-script loader + plain typed `ModuleScript`s + Blink/ByteNet. |
| **roblox-ts** | https://github.com/roblox-ts/roblox-ts | MIT | 1,373 | Active | 2026-12-22 | Compiles TypeScript to Luau. Strong for veteran web/TS engineers, but note the late-2026 AI community discussion (e.g., `@pietrofarenzena`): modern LLMs write native strict Luau cleanly without TS-to-Luau compiler/type-declaration friction, making native Luau simpler for beginners. |
| **Flamework** | https://github.com/rbxts-flamework/core | MIT | 163 | Active | 2025-09-04 | Full-featured dependency-injection & networking framework **exclusively for `roblox-ts`**. Great if committing to TypeScript; not applicable to pure Luau projects. |
| **Jecs** | https://github.com/Ukendio/jecs | MIT | 492 | Active | 2026-12-04 | **Modern Luau ECS leader.** Archetype-based, ultra-fast, portable across Roblox and Lune, inspired by Flecs. Ideal for games with hundreds/thousands of active entities (bullet hells, tycoons, tower defense, RTS, battle royales). |
| **Matter** | https://github.com/matter-ecs/matter | MIT | 122 | Active (Slow) | 2024-12-31 | Pioneering Roblox ECS library with great built-in debugger (Plasma). Still usable, though new 2025–2026 ECS projects overwhelmingly pick **Jecs** for raw performance and active maintenance. |

### 4.2 UI & State Management Frameworks

| Tool | Repository | License | Stars | Status (Dec 2026) | Last Push | Verdict & Guidance |
| --- | --- | --- | ---: | --- | --- | --- |
| **Vide** | https://github.com/centau/vide | MIT | 381 | Active | 2026-10-26 | Fine-grained reactive UI library (SolidJS-inspired). Extremely fast, minimal boilerplate, clean strict Luau typing. Top community pick in late 2026 alongside Charm. |
| **Fusion** | https://github.com/dphfox/Fusion | MIT | 845 | Active | 2026-02-02 | Declarative reactive UI & animation library (`Spring`, `Tween`, `Computed`, `Scope`). Very beginner-friendly documentation and huge community adoption. |
| **React-Lua** | https://github.com/jsdotlua/react-lua | MIT | 591 | Active | 2025-05-23 | Official port of React 17.x to Luau (supersedes legacy Roact). Best for large teams or devs already fluent in React hooks/components; heavier boilerplate for beginners. |
| **Charm** | https://github.com/littensy/charm | MIT | 283 | Active | 2026-11-27 | Atomic state management (Jotai/Nanostores-inspired) with `CharmSync` (server-to-client state replication) and `VideCharm` / React bindings. Replaces heavy Redux/Rodux patterns. |
| **spr** | https://github.com/fraktality/spr | MIT | 152 | Active | 2024-07-31 | Lightweight spring-driven motion library for buttery-smooth UI and property animations. |
| **Iris** | https://github.com/SirMallard/Iris | MIT | 378 | Active | 2026-12-12 | Immediate-Mode GUI library (Dear ImGui for Roblox). Essential for developer debug panels, AI playtest inspection overlays, and live tuning sliders. |

### 4.3 Data Persistence (DataStore Wrappers)

Never let a beginner call raw `DataStoreService:SetAsync()` directly (causes data loss, race conditions, and item-duping exploits on server hops). Always wrap DataStores with session locking:

| Tool | Repository | License | Stars | Status (Dec 2026) | Last Push | Verdict & Guidance |
| --- | --- | --- | ---: | --- | --- | --- |
| **ProfileStore** | https://github.com/MadStudioRoblox/ProfileStore | Apache-2.0 | 388 | Active | 2025-07-31 | **Official successor to ProfileService** by MadStudio. Industry standard for player data with session locking, auto-saving, reconciliation, and `MessageAsync` cross-server messaging. |
| **ProfileService** | https://github.com/MadStudioRoblox/ProfileService | Apache-2.0 | 332 | Maintenance / Legacy | 2024-10-13 | Legendary predecessor to ProfileStore. **Use ProfileStore for all new games.** |
| **Lapis** | https://github.com/nezuo/lapis | MIT | 84 | Active | 2026-12-12 | Clean Promise-based DataStore library with session locking, schema validation, and explicit migrations. Very actively maintained in late 2026. |
| **DocumentService** | https://github.com/anthony0br/DocumentService | MIT | 57 | Active | 2026-09-09 | Strictly typed, schematized DataStore library supporting both session-locked (player data) and non-session-locked (global/clan/house) documents with migrations. |
| **Accord** | https://github.com/frrazer/accord | MIT | 0 (New Dec 2026) | Active | 2026-12-22 | Newly open-sourced server-only DataStore library offering ProfileStore-style session locks **plus recoverable multi-profile atomic transactions** (prevents item duping if a server crashes mid-trade). |

*(Note: Another fast-loading DataStore framework, **Geode 0.8.0** + **Loupe** live data browser plugin, was announced on X by `@quivery_dev` on Dec 18, 2026 — worth watching as it matures.)*

### 4.4 Networking & Serialization

Raw `RemoteEvent`s send bloated tables and lack compile-time type safety. Modern Roblox networking libraries use Luau `buffer`s for tiny packet sizes and strict typing:

| Tool | Repository | License | Stars | Status (Dec 2026) | Last Push | Verdict & Guidance |
| --- | --- | --- | ---: | --- | --- | --- |
| **Blink** | https://github.com/1Axen/blink | MIT | 213 | Active | 2026-12-11 | **IDL compiler written in Luau** generating ultra-fast buffer-based networking code + strict Luau types from a `.blink` schema. Top active choice in late 2026. |
| **Zap** | https://github.com/red-blox/zap | MIT | 194 | Active | 2026-06-23 | IDL-based high-performance networking compiler (written in Rust) generating typed Luau client/server code with automatic validation & batching. Successor to Red. |
| **ByteNet** | https://github.com/ffrostfall/ByteNet | MIT | 192 | Active | 2025-08-01 | Pure-Luau runtime buffer-serialization networking library (no external IDL compiler step needed). Very easy for beginners and AI agents to define packets directly in Luau. |
| **BridgeNet2** | https://github.com/ffrostfall/BridgeNet2 | MIT | 71 | Active (Legacy) | 2025-05-30 | Predecessor to ByteNet by the same author. **Prefer ByteNet, Blink, or Zap for new projects.** |
| **Red** | https://github.com/red-blox/Red | MIT | 55 | **Archived** | 2024-02-18 | **Archived February 2024 — superseded by Zap.** |

### 4.5 Core Utilities (Memory Cleanup, Events, Combat, UI Chrome, Admin)

| Tool | Repository | License | Stars | Status (Dec 2026) | Last Push | Purpose & Notes |
| --- | --- | --- | ---: | --- | --- | --- |
| **RbxUtil** (Trove, Signal, Timer, Comm, Shake, etc.) | https://github.com/Sleitnick/RbxUtil | MIT | 489 | Active | 2026-12-18 | Sleitnick's actively maintained utility suite. **Trove** (cleanup/disposal), **Signal** (fast events), **Timer**, and **Shake** are staples in almost every modern stack. |
| **Janitor** | https://github.com/howmanysmall/Janitor | MIT | 158 | Active | 2026-07-28 | Lightweight, fast garbage-collection/cleanup tracker (alternative to Trove; prevents connection and Instance memory leaks). |
| **Promise** | https://github.com/evaera/roblox-lua-promise | MIT | 363 | Active | 2024-08-06 | Standard Promise/A+ async control flow library for Luau (used by Lapis, Cmdr, and async service orchestration). |
| **LemonSignal** | https://github.com/Data-Oriented-House/LemonSignal | MIT | 51 | Active | 2026-07-13 | Ultra-fast pure-Luau Signal implementation (alternative to Stravant's classic **GoodSignal** and `RbxUtil.Signal`). |
| **Sift** | https://github.com/cxmeel/sift | MIT | 96 | Active | 2026-12-08 | Immutable Array/Dictionary/Set utility library for Luau (modern successor to Llama/Cryo). |
| **Cmdr** | https://github.com/evaera/Cmdr | MIT | 569 | Active | 2026-11-26 | Extensible in-game developer/admin command console with autocomplete, type validation, and permission hooks. |
| **ZonePlus** | https://github.com/1ForeverHD/ZonePlus | MIT | 103 | Active | 2024-07-04 | Accurate player/part boundary detection (safe zones, ambient music regions, shop triggers) using spatial queries instead of flaky `.Touched` events. |
| **TopbarPlus** | https://github.com/1ForeverHD/TopbarPlus | Custom (check repo) | 260 | Active | 2026-11-20 | Native-feeling Roblox topbar icon, menu, badge, and dropdown builder (updated for modern Experience Controls topbar). |
| **ShapecastHitbox** | https://github.com/TeamSwordphin/ShapecastHitbox | MIT | 22 | Active | 2025-08-12 | **Official successor to RaycastHitbox** by TeamSwordphin, using Roblox's newer `Workspace:Shapecast` API for reliable melee hitboxes. |

---

## 5. Open Cloud & Automated CI/CD

### 5.1 December 2026 Open Cloud Expansion
On December 17–18, 2026, Roblox expanded Open Cloud with **350+ new official API endpoints** across 20+ categories (89 asset, 39 group, 34 localization, 29 analytics, 23 matchmaking, 20 Studio, 12 advertising endpoints), with API key support and direct integration into the built-in Studio MCP server (https://create.roblox.com/docs/cloud).

### 5.2 Open-Source Asset, Infrastructure & Deployment Tools

| Tool | Repository | License | Stars | Status (Dec 2026) | Last Push | Role & Notes |
| --- | --- | --- | ---: | --- | --- | --- |
| **Asphalt** | https://github.com/jackTabsCode/asphalt | MIT | 177 | Active | 2026-12-21 | **Modern assets-as-code CLI.** Syncs local images/audio/models to Roblox Open Cloud and generates typed Luau asset-ID maps. **Recommended successor to Tarmac.** |
| **Tarmac** | https://github.com/Roblox/tarmac | MIT | 145 | Maintenance | 2025-07-23 | Older Roblox asset manager; largely superseded in community workflows by Asphalt (which supports modern Open Cloud API keys). |
| **Mantle** | https://github.com/blake-mealey/mantle | MIT | 120 | Active | 2026-05-28 | Terraform-style **Infrastructure-as-Code** for Roblox (`mantle.yml`): declaratively manages experiences, places, badges, game passes, developer products, and staging/prod environments. |
| **rbxcloud** | https://github.com/Sleitnick/rbxcloud | MIT | 144 | Active | 2025-03-23 | Lightweight Rust CLI & library for calling Roblox Open Cloud APIs (publishing places, MessagingService, DataStores, assets) from CI scripts. |
| **place-ci-cd-demo** | https://github.com/Roblox/place-ci-cd-demo | MIT | 44 | **Archived** (Reference) | 2024-09-17 | Official Roblox reference repo demonstrating Rojo + Open Cloud Luau Execution API in GitHub Actions. |

### 5.3 Reference GitHub Actions CI/CD Pipeline (Build + Lint + Test + Publish)
A Grok Bot-generated Roblox repository should include a standard `.github/workflows/ci.yml` that enforces deterministic quality gates on every PR and deploys to Staging on `main`:

```yaml
name: Roblox CI/CD
on:
  pull_request:
  push:
    branches: [main]

jobs:
  verify:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: rojo-rbx/setup-rokit@v0.1.2
      - name: Install packages
        run: wally install
      - name: Check formatting (StyLua)
        run: stylua --check src/
      - name: Lint (Selene)
        run: selene src/
      - name: Typecheck (Luau-LSP)
        run: |
          rojo sourcemap default.project.json --output sourcemap.json
          luau-lsp analyze --sourcemap=sourcemap.json src/
      - name: Unit tests (Lune)
        run: lune run tests/run.luau
      - name: Build place file (Rojo)
        run: rojo build default.project.json --output build.rbxl
      - uses: actions/upload-artifact@v4
        with:
          name: roblox-place
          path: build.rbxl

  deploy-staging:
    needs: verify
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: rojo-rbx/setup-rokit@v0.1.2
      - run: wally install && rojo build default.project.json --output build.rbxl
      - name: Publish to Staging via Open Cloud Assets API (see Section 5.7)
        env:
          ROBLOX_API_KEY: ${{ secrets.ROBLOX_STAGING_API_KEY }}
        run: |
          # Current (Dec 2026) place-publishing endpoint: PATCH /assets/v1/assets/{placeId}
          # Requires a user-owned API key with universe -> publish (universe:publish).
          # The staging place must already exist (see Section 5.6 bootstrap rule).
          curl --fail --silent --show-error --location --request PATCH \
            "https://apis.roblox.com/assets/v1/assets/${{ vars.STAGING_PLACE_ID }}" \
            --header "x-api-key: $ROBLOX_API_KEY" \
            --form 'request={"assetId": ${{ vars.STAGING_PLACE_ID }}, "assetType": "Place", "published": true}' \
            --form 'fileContent=@build.rbxl;type=application/octet-stream'
          # The response is {"path": "operations/{operationId}"}; poll
          # GET https://apis.roblox.com/assets/v1/operations/{operationId} until "done": true.
```

### 5.4 Creating & Editing a Roblox Open Cloud API Key (Verified Dec 27, 2026 UI)

> **Verified live on Roblox Creator Hub, December 26–27, 2026.** Page: [https://create.roblox.com/dashboard/credentials](https://create.roblox.com/dashboard/credentials) — page header **API Extensions** -> **API Keys** (with a blue **Create** button and per-key **Edit**, **Duplicate**, and **Delete** actions).

Use this key when a tool such as **Asphalt**, **rbxcloud**, or the **Roblox Official Blender Plugin** needs to upload audio, models, or meshes through the Open Cloud Assets API, or publish places from CI. The owner (or a parent/guardian) signs in and creates or edits the key; the bot guides them one step at a time.

#### One-Pass 3-Scope Setup (Zero Repeat Visits) — Recommended
When guiding a user to create the key, have them add **all 3 API systems in one shot** so they never have to come back and edit it later:

1. Open [create.roblox.com/dashboard/credentials](https://create.roblox.com/dashboard/credentials) (**API Extensions** -> **API Keys**) and click **Create**.
2. **`assets`** -> **Select Operations to Add** -> **`read`** and **`write`** under **`asset`** (shown as `asset:read`, `asset:write` chips). *Lets the bot upload CC0 audio/3D assets.*
3. **`universe-places`** -> **Select Operations to Add** -> **`write`** (shown as the `universe-places:write` chip). *Lets the bot auto-push builds to the private test place.*
   - The right-hand toggle on `universe-places` is **OFF by default**, which means **all experiences**; saving then shows the **Important Security Warning — Unrestricted Experience Access** modal (see the Edit steps below).
   - Toggle it **ON** to lock the key to one specific experience.
4. **`luau-execution-sessions`** (plural) -> **`universe.place.luau-execution-session:read`** and **`universe.place.luau-execution-session:write`**. *Lets the bot run real headless Roblox server verification tests straight from the Linux bot.*
5. Click **Create**, then copy the key straight into the user's secure vault / environment secret. Never paste it into chat, files, or Git.

> **Hands-Free Creator Hub Option (Bot Browser Sign-In):** If the user is comfortable signing into `create.roblox.com` once on the bot's browser, the bot can click through Creator Hub itself — adding the 3 API key scopes, creating GamePasses and copying their IDs, and grabbing Place/Universe IDs — so the user never has to hunt through Creator Hub menus at all. The guardrails stay the same: the **user authorizes sign-in** (directly or via saved Vault credentials + any 2FA), the key goes **only** into the secure vault (Zero-Secrets, Protocol 13), and uploads, publishing, and anything public still wait for explicit owner approval.
> - **Verified Creator Hub Passes UI (Dec 27, 2026):** Experience Passes live at `/dashboard/creations/experiences/{universeId}/monetization/passes` (`/passes` returns 404). Buttons are labeled **`Create`** and **`Save`** (not "Create a Pass" / "Create Pass" / "Save Changes"), and the Sales toggle is **`Item for sale`**.

#### Creating a new API key
1. **Open the page.** Go to [create.roblox.com/dashboard/credentials](https://create.roblox.com/dashboard/credentials) (**API Extensions** -> **API Keys**) and click **Create**.
2. **Section 1 — General Information.**
   - Enter a unique **Name** (required), e.g. a short label describing the project and purpose.
   - Optionally add a **Description**.
3. **Section 2 — Access Permissions.**
   - Open the searchable **Select API System** dropdown. It contains **four** `asset*` entries: `asset-audio-and-content`, `asset-generation`, `asset-permissions`, and `assets`.
   - **For Open Cloud Assets API audio / model / mesh uploads:** pick plain **`assets`**. **Do NOT** pick `asset-audio-and-content`, `asset-generation`, or `asset-permissions`. Under **Select Operations to Add**, the list splits into `asset.package` (`read`, `write`) and **`asset`** (`read`, `write`) — pick **`read`** and **`write`** under **`asset`** (shown as `asset:read` and `asset:write` chips) and skip `asset.package`.
   - **For place publishing (`universe-places`):** pick **`universe-places`** from **Select API System**. In the **`Select Operations to Add`** dropdown, the option is labeled simply **`write`** (not `universe-places:write`), with helper text: *"\"Write\" will apply to all existing places in the experience."*
   - Leave **Restrict by Creator** toggled **OFF** unless you intentionally want to scope the key to one specific creator.
   - For other jobs, add the matching API system the same way and grant only the operations that job needs.
4. **Section 3 — Security.**
   - **Restrict which IP addresses this API Key can be used from** defaults **OFF** — **there is no need to type `0.0.0.0/0` anymore**. Leave it off for cloud/CI runners with changing IPs, or turn it on and list fixed IPs for tighter security.
   - **Expiration** defaults to **No Expiration**, with the explicit UI note: *"The API Key will expire either on the specified expiration date or after 60 days of inactivity, whichever comes first."*
5. **Create & store.** Click the blue **Create** button, then copy the key **immediately** into the user's secure vault / environment secret (e.g. a CI repository secret). Roblox shows the key only once.
   - **Zero-Secrets Rule (Protocol 13):** never paste the key into chat, project files, logs, or Git commits.

#### Editing an existing API key (adding scopes without rotating the secret)
1. On **API Extensions** -> **API Keys**, click **Edit** on the key row (next to **Duplicate** and **Delete**) to open **Edit API Key**.
2. **Do NOT click `Regenerate`** when you only want to add or change permissions. Editing scopes and saving preserves the existing secret so you do not break stored vault or CI secrets.
3. Under **Access Permissions**, existing API systems show their **Restrict by Creator** toggle and operation chips (e.g., `asset:read`, `asset:write`). Use the searchable **Select API System** dropdown to add another system (e.g., `universe-places` -> **Select Operations to Add** -> **`write`**), or toggle **Enable Key** (`Yes`/`No`) at the top left if temporarily disabling a key.
4. Click **Save Changes To Key** (available at both top-right and bottom-left).
   - Uploading assets is permanent and subject to Roblox moderation — get the owner's approval before the first upload (Protocol 13).
5. **Unrestricted-access warning on `universe-places` and `luau-execution-sessions`.** If you leave the right-hand toggle **OFF**, clicking **Save Changes To Key** shows an **"Important Security Warning — Unrestricted Experience Access"** modal: *"This API Key will have access to all your current and future experiences, including those owned by all Groups you have permissions on. For secure usage of Open Cloud with group resources, we recommend using dedicated alternate accounts."* When `luau-execution-sessions` is also enabled without experience restriction, the modal additionally notes access to all Engine APIs (including DataStores/MemoryStores) and requires checking **`I understand the security risks`** before clicking **`Save Changes To Key`** / **`Confirm`**. To avoid unrestricted access, toggle the switch **ON** instead, which restricts the key to a single experience. Only accept the warning if the owner deliberately wants one key for every experience.

### 5.5 Compatibility Lighting Is Sunset — Set `Lighting.Technology` in Rojo/Lune Builds (Verified Dec 2026)

> **Verified live in Roblox Studio, December 27, 2026.**

**Compatibility Lighting is sunset.** Opening a Rojo/Lune-built `.rbxl` whose `Lighting` service does not explicitly set `Technology` (leaving it at the old default, Compatibility) triggers a Studio modal:

> *"Migration from Compatibility to Voxel Lighting — Compatibility Lighting is sunset, so your experience was migrated from Compatibility Lighting to Voxel Lighting."*

A plain `rojo build` does not write a `Lighting` instance at all unless the project file declares one, so the fix is to declare it explicitly:

- **Rojo — [`templates/default.project.json`](templates/default.project.json)** now includes a `Lighting` node with an explicit `Technology`:

  ```json
  "Lighting": {
    "$properties": {
      "Technology": "ShadowMap"
    }
  }
  ```

  Enum properties are written as the plain enum-item name string (the same form Rojo's own project template uses). Valid non-sunset values are **`"Voxel"`**, **`"ShadowMap"`**, and **`"Future"`** — never `"Compatibility"`. The starter template uses `"ShadowMap"` (good mobile performance with real shadows); switch to `"Future"` for realistic local-light shadows and PBR highlights, or `"Voxel"` for the lightest option (see [Lighting & Atmosphere Presets](ASSETS_3D_VFX_AUDIO_UI.md#32-roblox-native-vfx-pbr--lighting-best-practices)).
- **Lune world-baking scripts** (`@lune/roblox`) that assemble or edit places must also set it explicitly before serializing, e.g.:

  ```luau
  local Lighting = game:GetService("Lighting")
  Lighting.Technology = Enum.Technology.ShadowMap -- or Voxel / Future; never Compatibility
  fs.writeFile("build.rbxl", roblox.serializePlace(game))
  ```

- **Check:** after building, confirm the baked value headlessly (e.g. deserialize the `.rbxl` with Lune and print `Lighting.Technology`), and confirm in Studio that the place opens with no migration dialog.

### 5.6 New Accounts Have No Starter Experience — Bootstrap Once from Studio (Verified Dec 27, 2026)

> **Verified live on the Roblox Creator Dashboard, December 27, 2026.** Page: [https://create.roblox.com/dashboard/creations](https://create.roblox.com/dashboard/creations).

A brand-new Roblox account shows an **empty `My Experiences` list** with a **"Create an experience -> Create in Studio"** prompt. There is no default starter experience, and **you cannot create the initial Universe/Place from Open Cloud or the web dashboard alone**.

- **Bootstrap step:** the owner (or a parent/guardian) opens **Roblox Studio**, creates a new place (e.g. the Baseplate template), and publishes once from Studio to create the first **Private** experience. **macOS File menu (verified Dec 27, 2026):** the labels are now **`Publish`** (`⌥P`), **`Publish As`**, and **`Manage Audience`** (greyed out until the first publish), rather than *"Publish to Roblox..."*. Use **`Publish`** for that first bootstrap publish. This produces the **Universe ID** and **Place ID** that automation needs.
- **Only after that** can Open Cloud automated publishing (Section 5.7) target the place. Store the IDs as CI variables (e.g. `STAGING_PLACE_ID`), never the API key in files.
- Keep the bootstrap experience **Private** until the owner explicitly approves a public release (Protocol 13).

#### Simple Private Staging vs. Public Live Workflow (Verified live Dec 27, 2026)
Keep **two** experiences:

1. **Private Test/Staging** — keep it **permanently private**. The bot auto-pushes every passing `.rbxl` straight to this same link. No Studio download or overwrite, and family/friends keep using the same link.
   - **Playtest Rejoin Prompt (Core Principle #0):** Every time you auto-push a new build to the private test place and the user needs to rejoin to see the fresh version, always send one plain-English, one-click prompt with zero jargon about server instances or version pinning: **"Leave the game and then [click here to open the improved version](https://play.roblox.com/games/start?placeId=<PLACE_ID>)!"**
2. **Public Live** — update it **only on explicit owner approval**. Updating pushes a new version to the **same Place ID**, so links, likes, DataStores, and GamePasses are not broken.

**Private Experience Lookup Tip:** private games do **not** appear in `games.roblox.com/v2/users/{id}/games`. Just ask the user for their experience link (it contains `placeId=...`), then resolve the Universe ID automatically:

```bash
curl --silent "https://apis.roblox.com/universes/v1/places/{placeId}/universe"
# -> {"universeId": ...}
```

### 5.7 Publishing an Existing Place via Open Cloud (Updated Dec 2026 Endpoint)

Per the official [place publishing usage guide](https://create.roblox.com/docs/cloud/guides/usage-place-publishing) (updated December 2026), publishing a new version to an **existing** place uses the **Assets API**, which treats a place as an asset (the **Place ID** is the place's asset ID):

```bash
curl --location --request PATCH 'https://apis.roblox.com/assets/v1/assets/{placeId}' \
  --header "x-api-key: $ROBLOX_API_KEY" \
  --form 'request={"assetId": {placeId}, "assetType": "Place", "published": true}' \
  --form 'fileContent=@build.rbxl;type=application/octet-stream'
```

- **Endpoint:** `PATCH https://apis.roblox.com/assets/v1/assets/{placeId}` (multipart form: `request` JSON + `fileContent`; use `type=application/xml` for `.rbxlx`).
- **`assetType`: `Place`.**
- **`published`: `true`** must be set explicitly to publish; otherwise the upload is saved only as a new, unpublished asset version.
- **API key permissions:** add API system **`universe`** -> operation **`publish`** (`universe:publish`) for the game. For save-only uploads (`published: false`), **`universe-places`** -> **`write`** (`universe-places:write`) is needed instead. Create the key under the **user account, not a group** — group-owned API keys can't be granted the publish permission. Follow the same Section 5.4 page flow.
- **Asynchronous:** a successful request returns `{"path": "operations/{operationId}"}`. Poll `GET https://apis.roblox.com/assets/v1/operations/{operationId}` until `"done": true`; success shows `response.revisionId` (new version number) and `response.isPublished: true`, failure shows an `error` object.
- **Limitations:** places containing `EditableImage`, `EditableMesh`, `PartOperation`, `SurfaceAppearance`, or `BaseWrap` instances that were modified should be published from Studio instead.
- **Older note:** earlier CI examples used the legacy `rbxcloud experience publish` (legacy universes/places publish endpoint). Prefer the Assets API endpoint above for new pipelines.
- **Approval gate:** publishing is a hard human-approval action (Protocol 13) — stage the request, show the owner what will go live, and publish only after explicit approval.

---

## 6. Notable X Threads, Builders & Open-Source Releases Found

Every post below was retrieved and verified live from X on December 26, 2026:

1. **Late-2026 Canonical Roblox Open-Source Stack** — `@SilentHacks0` (2026-12-21, 399 likes, 578 bookmarks)  
   - URL: https://x.com/SilentHacks0/status/2135010056932348236  
   - Takeaway: High-engagement community validation of the exact modern stack: **UI**: Vide, spr; **State**: Charm, CharmSync, VideCharm; **Data**: ProfileStore; **Utilities**: Trove, Signal, Timer, Shake; **Debugging**: Iris; **Testing**: Lune, Jest; **Tooling**: Rojo, Rokit, Wally, StyLua, Selene, Luau LSP.

2. **350+ New Roblox Open Cloud API Endpoints** — `@Lunahzn0v` (2026-12-24, 480 likes, 416 bookmarks) & `@samsom32450` (2026-12-17, 12 likes)  
   - URLs: https://x.com/Lunahzn0v/status/2135990603309863224 | https://x.com/samsom32450/status/2133564528042692716  
   - Takeaway: Breakdown of the Dec 2026 Open Cloud expansion (89 asset, 39 group, 34 localization, 29 analytics, 23 matchmaking, 20 Studio, 12 ad endpoints) and its native Studio MCP integration.

3. **Headless Roblox Studio Early Access** — `@CeloAlze` (2026-12-25, 76 likes, 44 bookmarks)  
   - URL: https://x.com/CeloAlze/status/2136392070940021230  
   - Takeaway: Roblox opened Early Access for Headless Studio so AI agents can edit and playtest places without GUI overhead.

4. **Built-in Studio MCP Replaces Legacy Standalone Server + Safety Rules** — `@AndyImpLabs` (2026-11-26, 2026-11-29, 2026-12-03), `@Saniorz` (2026-11-29), `@OfficialZidiam` (2026-11-27), `@zerolinesdev` (2026-12-06)  
   - URLs:  
     - Built-in setup: https://x.com/AndyImpLabs/status/2125995941274521723  
     - Zero-coding-experience beginner shipping a live game via Claude Code + Studio MCP: https://x.com/AndyImpLabs/status/2127080969219772653  
     - Moderation risk of agent asset uploads: https://x.com/AndyImpLabs/status/2128460322860077461  
     - `save_place` never publishes safety reassurance: https://x.com/Saniorz/status/2127131099872612598  
     - Video capture & `submit_feedback` MCP update: https://x.com/OfficialZidiam/status/2126117807608004756  
     - 3-step beginner quick-connect guide: https://x.com/zerolinesdev/status/2129638801069035768

5. **AI-Agent Roblox Boilerplate & Accord DataStore Library** — `@frrazers` (2026-12-19, 74 likes, 124 bookmarks)  
   - URLs: https://x.com/frrazers/status/2134399908694413603 | https://x.com/frrazers/status/2134113613879415097  
   - Takeaway: Open-sourced **Accord** (DataStore library with crash-safe cross-server transactions to prevent trade duping) and updated `frrazer/roblox-game-boilerplate` (with `AGENTS.md`, Rojo, Wally, typed networking, strict Luau).

6. **AI Coding Agent Stacks, Skills & Desktop Agents for Roblox** — `@0xKense1` (2026-11-28, 350 likes, 588 bookmarks; 2026-12-18, 255 likes, 410 bookmarks), `@cutetoxicguy` (Dec 2026), `@iamappceo` (2026-12-09), `@Kiiiiira777` (2026-12-12, 38 likes, 35 bookmarks)  
   - URLs:  
     - Multi-agent Roblox Studio stack: https://x.com/0xKense1/status/2126782790440030653 & https://x.com/0xKense1/status/2133933065483252076  
     - SyphoDev's 18 Roblox AI Skills (JSON-spec -> UI + Luau): https://x.com/cutetoxicguy/status/2131471581268394168  
     - Roqer open-source desktop agent for Studio: https://x.com/cutetoxicguy/status/2129765340347245022  
     - Sloyd Roblox Studio Team skill pack: https://x.com/cutetoxicguy/status/2126918948700471693  
     - 10-tool AI Roblox coding checklist (Rojo, Luau-LSP, Selene, StyLua): https://x.com/iamappceo/status/2130652697091031120  
     - 64-player Battle Royale AI stack: https://x.com/Kiiiiira777/status/2131831834216419662

7. **Local Models Driving Roblox Studio via MCP** — `@tecknewsreport` (2026-11-28) & `@tejasshaha25` (2026-11-28)  
   - URLs: https://x.com/tecknewsreport/status/2126784206848376988 | https://x.com/tejasshaha25/status/2126685046048178479  
   - Takeaway: Unsloth added local-model MCP driving for Roblox Studio, Blender, Unity, Unreal, and Godot.

8. **Emerging Data Framework** — `@quivery_dev` (2026-12-18)  
   - URL: https://x.com/quivery_dev/status/2133937714550682066  
   - Takeaway: Released **Geode 0.8.0** (targeting sub-second server-hop player data load times) alongside **Loupe**, a free Studio plugin for browsing/editing saved player data live.

---

## Key Implications for the "Grok Bot Gaming" Repository

1. **Enforce Deterministic Offline Gates Before Studio**: Every Grok Bot Gaming template must ship with `rokit.toml`, `selene.toml`, `stylua.toml`, `default.project.json`, and a Lune test runner so the bot verifies syntax, strict Luau types, and pure game logic on Linux before asking the user to open Studio.
2. **Teach the Built-in Studio MCP (Not Legacy Servers)**: Beginner onboarding docs should give the exact 3-step Studio toggle (`Assistant -> ... -> Manage MCP Servers -> Enable Studio as MCP server`) and warn against installing archived standalone servers (`studio-rust-mcp-server`, `boshyxd/robloxstudio-mcp`).
3. **Default to Native Strict Luau (`--!strict`), Not Knit or roblox-ts**: Archived Knit and TypeScript translation layers create unnecessary failure modes for beginners and AI agents alike. Modular Luau + ProfileStore + Blink/ByteNet + Vide/Charm + Trove is cleaner, faster, and better supported by current models.
4. **Bake In Asset-Upload & Publish Guardrails**: Explicitly document that `save_place` is safe (never publishes), whereas `upload_image` / Open Cloud asset uploads are permanent and subject to Roblox account moderation—requiring human review before upload or publish.

## Wave 2 Challenge Playbook & Micro-Insights

Apply these silently under Core Principle #0. Surface a detail only when the creator hits the symptom or asks. Each entry is a `challenge` or `failure_mode` node in `ontology/shards/`.

#### Headless Roblox smoke tests that miss engine behavior or hit execution limits (`ch_roblox_headless_smoke_test`)
- **Symptom:** CI passes in Lune, but the published place fails, or an Open Cloud test times out, returns too much data, or gets HTTP 429.
- **Fix:** Keep economy and rules logic pure so Lune can test it. Use Open Cloud Luau Execution for DataModel checks, and explicitly require the modules under test because place scripts do not auto-run. Stay under the task limits and do not treat a task as a live physics simulation.
- **Concrete settings & micro-insights:**
  - Lune includes a Roblox-like scheduler and place-file APIs, and its README says running full Roblox games outside Roblox has only partial compatibility.
  - In an Open Cloud Luau Execution task, physics simulation does not run, and server and local scripts in the place do not automatically run. DataModel changes stay local to the task and are not persisted.
  - The task script may call DataStore APIs, which can touch live cloud data. Do not point smoke tests at production keys.
  - Scripts can be up to 4 MB and run for up to 5 minutes by default; a longer run terminates with an error. JSON return values must not exceed 4 MB.
  - print logs retain at most 450 KB, and older logs are discarded. Task information is retained for 24 hours.
  - At most ten incomplete tasks are allowed per place. Creating more returns HTTP 429.
  - Binary inputs are limited to 100 MiB and stay valid for 15 minutes. binaryOutputUri is valid for 15 minutes after completion.
  - A Game Server API Team Test server stays up until stopped or idle for 3 minutes, which is the better fit when several scripts must share one game state.
- **Trade-off:** Lune is fast and offline but cannot prove replication, physics, or client streaming. Open Cloud exercises the real DataModel but does not simulate physics or auto-run place scripts, and it can mutate live DataStores.
- **Sources:** [1](https://create.roblox.com/docs/cloud/reference/features/luau-execution) [2](https://github.com/lune-org/lune)

## Wave 37 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[Roblox features gated by device trust are always unavailable during Studio playtests](../../textbook/domains/D14-qa-playtesting-and-verification.md):** `ch_roblox_device_trust_pending_blocks_studio_tests` ([D14 shard](../../ontology/shards/D14.jsonl)). Put the trust policy in a function that takes a trust level as input. In Studio, when RunService:IsStudio() is true, call that policy with each trust level to test it; keep the real server-side trust check outside Studio. Self-check: Run a unit test that calls the policy function with every trust level and compares each result with the intended allow list; also assert that the Studio-only bypass is not reachable in a published server.
- **[Roblox automated tests do nothing when a Studio-only testing service runs in a published game](../../textbook/domains/D14-qa-playtesting-and-verification.md):** `ch_roblox_scripted_studio_tests_noop_in_published_game` ([D14 shard](../../ontology/shards/D14.jsonl)). Run automated tests that use StudioDeviceSimulatorService, StudioTestService, or VirtualInput (obtained via UserInputService:CreateVirtualInput()) from a Studio plugin or Studio build pipeline, and fail the test run if it is not executing in Studio. Self-check: Start the automated test in Studio and in a published test session, and assert that the published run reports an explicit failure while the Studio run creates the requested clients.
- **[Roblox Studio VR test cannot be restarted after the headset disconnects](../../textbook/domains/D14-qa-playtesting-and-verification.md):** `ch_roblox_vr_headset_disconnect_requires_studio_restart` ([D14 shard](../../ontology/shards/D14.jsonl)). Restart Studio, reconnect and configure the headset's OpenXR runtime before launching Studio, and make sure Enable VR Mode is on in Studio Settings under Rendering. Self-check: At the start of a VR test checklist, record whether Studio was launched after the OpenXR runtime was configured and whether VRService reports the headset active; if a disconnect occurs, require a Studio restart before continuing.

## Wave 40 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[A Roblox smoke test needs to run a Luau script in Studio from the command line and capture its output](../../textbook/domains/D14-qa-playtesting-and-verification.md):** `ch_roblox_studio_cli_runscript_smoke_test` ([D14 shard](../../ontology/shards/D14.jsonl)). Roblox Studio command-line options include --task RunScript, which executes a Luau script after a place finishes loading, at the same permission level as the Studio command bar. --runScriptFile is required and takes an absolute path to a .lua or .luau file. Optional --outputFile writes script output to a file, and --quitAfterExecution closes Studio after the script finishes. Combine with --placeId and --universeId for a published place, or --localPlaceFile for a local place; if those are omitted, Studio opens the default empty baseplate and runs the script there. Because the script has command-bar permissions, keep test scripts in version control and review them. Self-check: Run Studio with --task RunScript, --localPlaceFile, --runScriptFile, --outputFile and --quitAfterExecution on a test place. Assert Studio exits and the output file contains the expected pass lines.
- **[A Roblox contact check using BindToCollisionSummaries reports no contacts in cases where parts touch](../../textbook/domains/D14-qa-playtesting-and-verification.md):** `ch_roblox_collision_summaries_missing_on_server_or_for_noncolliding_parts` ([D14 shard](../../ontology/shards/D14.jsonl)). The BindToCollisionSummaries reference lists reporting limits: contacts between multiple sleeping parts do not produce summaries; contacts from parts with CanCollide false do not produce summaries; nothing is replicated, and each client generates summaries for the collisions it owns, so a server script does not see contacts owned by a client. Non-convex geometry can produce several summaries for the same pair in one substep, and physics substeps can deliver several summaries per frame in one callback, with a Time field you can use to order them. Use this API where those limits fit, and use other checks such as spatial queries when contacts with non-colliding parts or server-side views of client-owned contacts are needed. Self-check: Subscribe on the server and on the owning client for the same parts, including a CanCollide false part and sleeping parts. Compare summaries with a spatial query of overlapping parts.

## Wave 41 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[An automated Roblox Studio edit cannot be undone as one step or happens during a playtest](../../textbook/domains/D17-ai-agents-and-production-workflow.md):** `ch_roblox_agent_plugin_edits_without_undo_recording` ([D17 shard](../../ontology/shards/D17.jsonl)). Call ChangeHistoryService:TryBeginRecording() before making changes and stop without editing if it returns nil. Finish with ChangeHistoryService:FinishRecording(), using Enum.FinishRecordingOperation.Commit on success or Enum.FinishRecordingOperation.Cancel to revert a failed edit. ChangeHistoryService has no effect at runtime. Self-check: Run the editing tool in edit mode and then undo once; run it again with a forced error midway, and once during a solo playtest; compare the scene before and after.
- **[Roblox automated tests in a development place change live player data](../../textbook/domains/D17-ai-agents-and-production-workflow.md):** `ch_roblox_dev_place_shares_production_datastores` ([D17 shard](../../ontology/shards/D17.jsonl)). Put each development and testing environment in its own Roblox game. Keep an explicit allowlist of game identifiers where automated tests may write saved data, and refuse destructive test actions when game.GameId is not on that list. Self-check: Run the test launcher against configuration entries for development and production identifiers, with storage mocked, and assert that only development identifiers permit writes.
- **[Fixing one copied Roblox script leaves the same bug in its copies](../../textbook/domains/D17-ai-agents-and-production-workflow.md):** `ch_roblox_copied_scripts_do_not_receive_later_fixes` ([D17 shard](../../ontology/shards/D17.jsonl)). Put shared behavior in a ModuleScript and attach it to instances through CollectionService tags, or maintain one script and link instances with tags. Keep server-only modules in ServerScriptService or ServerStorage. Self-check: Scan scripts for identical or near-identical duplicated source, and run the same behavior test against every instance carrying the tag.
- **[Roblox editable meshes work in Studio but fail in the published game](../../textbook/domains/D17-ai-agents-and-production-workflow.md):** `ch_roblox_editable_mesh_fails_only_in_published_game` ([D17 shard](../../ontology/shards/D17.jsonl)). Enable Allow Mesh / Image APIs in the experience security settings when the game needs it, and use assets owned by or shared with the game owner. Wrap creation in pcall, handle a nil result from AssetService:CreateEditableMeshAsync() with a fallback mesh, keep meshes fixed size when possible, and call EditableMesh:Destroy() when finished. Self-check: Run the system in a published test experience, and in a mocked test simulate an error, a nil result and repeated creation; assert that every created editable mesh is destroyed after use.

## Wave 45 troubleshooting

Before adopting third-party code or assets related to these fixes, verify the license and review the code; no third-party code was copied into these entries.

- **[A read-only Roblox ScriptDocument can still be changed through Script.Source or UpdateSourceAsync](../../textbook/domains/D17-ai-agents-and-production-workflow.md):** `ch_roblox_scriptdocument_readonly_does_not_block_source_writes` ([D17 shard](../../ontology/shards/D17.jsonl)). Do not treat read-only reasons as a lock against script changes. Automated tools should check the document text before and after editing, and coordinate writes through one editing path. Self-check: Add a read-only reason to an open script, then set Script.Source from a plugin and call UpdateSourceAsync(), and read the document text.
- **[Roblox ScriptDocument:ReviewableTextEditsAsync() rejects edits that overlap or touch](../../textbook/domains/D17-ai-agents-and-production-workflow.md):** `ch_roblox_reviewable_text_edits_must_be_separated_by_unchanged_line` ([D17 shard](../../ontology/shards/D17.jsonl)). Merge edits on adjacent or overlapping line ranges into one edit, or leave at least one unchanged line between edits, before calling ReviewableTextEditsAsync(). Self-check: Submit two edits on consecutive lines, then the same change merged into one edit, and record success or error.
- **[Roblox ScriptEditorService:FindScriptDocument() returns nil when the script's editor tab is closed](../../textbook/domains/D17-ai-agents-and-production-workflow.md):** `ch_roblox_findscriptdocument_nil_when_script_tab_closed` ([D17 shard](../../ontology/shards/D17.jsonl)). Handle a nil result by opening the script with ScriptEditorService or by reading Script.Source, remembering that Script.Source does not include uncommitted Drafts mode changes. Self-check: Close a script's editor tab, call FindScriptDocument() on it, then open the tab and call again.
- **[Roblox Plugin:SetSetting() can silently fail when several instances of the plugin write settings](../../textbook/domains/D17-ai-agents-and-production-workflow.md):** `ch_roblox_plugin_setsetting_can_silently_fail` ([D17 shard](../../ontology/shards/D17.jsonl)). Avoid characters that corrupt the settings file, and after writing a setting read it back with GetSetting() and retry if the stored value does not match. Self-check: Open two Studio windows with the same plugin, write settings from both, and read each value back.
- **[Roblox Script.Source does not include Drafts mode changes that ScriptDocument shows](../../textbook/domains/D17-ai-agents-and-production-workflow.md):** `ch_roblox_script_source_misses_drafts_mode_changes` ([D17 shard](../../ontology/shards/D17.jsonl)). When a script is open in Drafts Mode, read its text from the ScriptDocument with GetText() instead of Script.Source, and account for the small replication delay. Self-check: Edit an open script in Drafts Mode without committing, then compare Script.Source with ScriptDocument:GetText().
- **[A fixed-size Roblox EditableMesh cannot add or remove vertices](../../textbook/domains/D17-ai-agents-and-production-workflow.md):** `ch_roblox_editablemesh_fixed_size_rejects_clear_and_added_vertices` ([D17 shard](../../ontology/shards/D17.jsonl)). If the tool must add or remove vertices, create the EditableMesh with the option FixedSize set to false, or create an empty one with AssetService:CreateEditableMesh(), whose FixedSize is always false, and check EditableMesh.FixedSize before topology changes. Self-check: Create an EditableMesh from existing mesh content with default options and call Clear(); repeat with FixedSize false.
