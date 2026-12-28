# D16 — Publishing, Marketing, Monetization & LiveOps

> **Scope:** Frictionless private playtest pushes, safe public launches, deterministic trailers & thumbnails, ethical monetization, and zero-breakage live updates.

## 1. Subdomains
- **Private Staging vs. Public Live (Roblox):** keep one permanent **Private Test/Staging** place for auto-pushed builds and a separate **Public Live** place updated only on explicit owner approval. Auto-resolve `universeId` via `GET https://apis.roblox.com/universes/v1/places/{placeId}/universe`.
- **One-Click Rejoin Prompt:** after every private staging push, give the creator the plain-English prompt: *"Leave the game and then [click here to open the improved version](https://play.roblox.com/games/start?placeId=<PLACE_ID>)!"*
- **Deterministic Trailers & Thumbnails (§6.7):** code-rendered `render(t)` scenes stepped by headless Chrome/Playwright into `ffmpeg` (seeded randomness, zero CSS transitions, contact sheet reviewed before full render, main cut synced to music drop, **frame 1 already shows the picture**).
- **Micro-Niche Discovery & Evidence-Grounded Outreach:** never market generically to "gamers" and **never invent game details or fake player quotes**. Ground outreach in the last 3 real strangers who liked the game (or honest friend comparisons if none exist), rank 3 candidate micro-niches by **solo reachability**, and for the winner list 5 exact communities, their native vocabulary, a non-spam first message, and a 1-week checklist. For Steam, treat a **playable demo** (measured by median playtime and wishlist conversion) as essential.
- **Storefronts, Monetization & LiveOps:** itch.io (`butler`), Steam capsules, Roblox Passes (`/monetization/passes`), ethical non-predatory passes, immutable release logs (Protocol 8).

## 2. Smart Defaults (Silent)
- Never start a trailer on a black frame; keep the hook understandable on mute; frame vertical edits separately rather than center-cropping widescreen.
- Never push to Public Live or create paid items without explicit owner approval.
- **Ethical by Default (Protocol 19):** monetization is optional, clearly priced, and never pressured; no dark patterns, fake countdowns, or pay-to-win surprises. Question growth hacks and ad-spend advice against real retention data (Protocol 16).

## 3. Verified AI / Superintelligence Integrations
- **Deterministic `render(t)` Motion Pipeline:** Playwright + `ffmpeg` (x264 crf 17) + beat-sync loudness jump detection + keyframe contact sheets.
- **Agent HTML-to-Video Editor (Optional):** `heygen-com/hyperframes` (Apache-2.0) — agent-driven HTML-to-video trailer/clip editor that complements deterministic `render(t)` pipelines.
- **Open Cloud Auto-Push:** one-pass 3-scope key pushes passing `.rbxl` builds straight to private staging.

## 4. Failure Modes & Trade-Offs
- **Nondeterministic render (`fm_nondeterministic_render`):** CSS transitions or `Math.random()` causing jittery, irreproducible trailer frames.
- **Black first frame (`fm_black_first_frame`):** ruins autoplay thumbnails and store click-through.

## 5. PRN Triggers & Detailed Playbooks
- **QR Nodes:** `qr_roblox_publish_test`, `qr_trailer_thumbnail`, `qr_micro_niche_outreach`, `qr_monetization`, `qr_liveops_update` (Triggers A & B).
- **Detailed References:** [TOOLCHAIN_AND_MCP.md](../../engines/roblox/TOOLCHAIN_AND_MCP.md) · [CROSS_ENGINE_ASSETS_AND_PUBLISHING.md](../../engines/CROSS_ENGINE_ASSETS_AND_PUBLISHING.md) · [PC Gaming Playbook](../../engines/pc/PLAYBOOK.md) · [Mobile (iOS & Android) Playbook](../../engines/mobile/PLAYBOOK.md) · [DESIGN_NETCODE_MONETIZATION_LIVEOPS.md](../../engines/roblox/DESIGN_NETCODE_MONETIZATION_LIVEOPS.md)
