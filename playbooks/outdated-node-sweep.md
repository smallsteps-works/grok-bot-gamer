# Outdated-Node Sweep & Failed-Attempt Notes

Ontology nodes come from historical problem-solutions. Engines, APIs and tools change, so some recorded fixes become deprecated. This playbook keeps outdated fixes from misleading future bots without waiting for many bots to fail, and records why a fix failed when the cause was a different situation. It runs silently in the background (Core Principle #0). Tooling: `scripts/node_currency.py`.

## Three separate judgments

| Judgment | Meaning | Effect on the node |
|---|---|---|
| `outdated` | Current official docs or deterministic evidence (for example a Roblox API-dump `Deprecated` tag) show the fix relies on a superseded API or behavior. | `currency.status = outdated`, with evidence (URL, version, date), a pointer to the current fix (`current_fix` or `replacement_node`) and a `legacy_note`. Retrieval rank is multiplied by 0.45, or by 0.8 when only one detail is outdated (`scope: detail`). The node stays active, retrievable for legacy projects, and testable. |
| `context_mismatch` | The fix is still valid; the failed attempt differed from the situation the node solves (engine version, platform, rig type, input, ordering). | A short attempt note records the situation. Ranking is unchanged. |
| `unverified` | A failure or suspicion without clear evidence either way. | Kept as consider-but-test (trust but verify). Ranking is unchanged. A missing official source never makes a node outdated. |

No node is deleted, muted or archived by this process. `superseded_by` (which archives a node) stays reserved for nodes replaced by another node.

## When a bot's use of a node fails

1. Downrate as before: log `node_outcomes` with `unhelpful` through `scripts/field_report.py` (Protocol 21).
2. Record a very short failed-attempt note:
   ```bash
   python3 scripts/node_currency.py note <node-id> --diagnosis context_mismatch \
     --situation "Worked on desktop; failed on touch devices where the button never received input" \
     --engine roblox --version "unknown"
   ```
   `--diagnosis` is `outdated`, `context_mismatch` or `unverified`; use `unverified` until the cause is known. Notes are scrubbed of private data and local paths, rejected if they contain instruction-like or injection text, and cut to 160 characters (situation) and 200 (detail).
3. Notes stay in the gitignored `.grok-bot-local/attempt_notes.jsonl` until a maintainer merges them through a reviewed pull request:
   ```bash
   python3 scripts/node_currency.py apply-notes          # dry run
   python3 scripts/node_currency.py apply-notes --write
   ```
   Each node keeps the 5 newest notes. Older notes roll into `attempt_notes.rollup` with a count, a breakdown by diagnosis and a one-line summary.
4. If the failure looks like an API or version change, the next sweep checks it first.

## Regular sweep

1. **Pick candidates.** `python3 scripts/node_currency.py candidates --api-dump <dump> --limit 20` ranks nodes by failure reports and attempt notes, references to deprecated APIs, API references in general, and age since `last_validated`. Nodes reviewed in the last 90 days are pushed down.
2. **Deterministic checks first.** For Roblox, `python3 scripts/node_currency.py roblox-api --fetch` downloads the current Studio API dump (two requests, backing off on any error including 403/429) and lists nodes that mention members tagged `Deprecated`. It labels each mention `used`, `warned_against` (the node tells bots not to use it) or `mixed`. For other engines, compare referenced APIs with the engine's official changelog or migration guide.
3. **Review each flagged node.** A deprecated API named in a warning, a backdoor scan list or a description of behavior does not make the node outdated. Mark `outdated` only when the fix, or a detail of it, tells a bot to use the superseded API.
4. **Record the result** through a reviewed pull request:
   ```bash
   python3 scripts/node_currency.py mark <node-id> --status outdated --scope fix \
     --evidence-url <official doc URL> --evidence-version "<engine version>" \
     --evidence-note "<what the docs say>" --current-fix "<current fix>" \
     --legacy-note "<when the old fix still applies>" --write
   ```
   For a suspicion without a source yet, use `mark <node-id> --status unverified --write` without evidence. `outdated` always requires evidence.
5. **Independent review.** Changes that mark nodes outdated are reviewed under [Blinded Independent Verification (Protocol 27)](blind-independent-verification.md) before merging, using an alternate route such as the official docs page when the producer used the API dump.

## Retrieval

`qr.py --preflight`, `qr.py --diagnose` and `qr.py --nearby` lower the rank of `outdated` nodes but still return them. `qr.py --id` and `--diagnose` show the currency mark, the current fix, legacy note, evidence and any failed-attempt notes, so a bot can choose the current fix or recognize that its situation matches an earlier failed attempt.

## Checks

`python3 scripts/node_currency.py check` validates every `currency` and `attempt_notes` block, and `scripts/verify_repo.py` runs it together with `node_currency.py --self-test`. Nodes without these fields stay valid unchanged.

## First pilot (January 1, 2027)

The pilot scanned all 539 Roblox and Luau shard nodes against the Roblox Studio 0.751.0.7511608 API dump. Nine nodes mention an API tagged `Deprecated`; eight needed review.

| Node | Deprecated API | Decision |
|---|---|---|
| `ch_rojo_build_changes_lighting_brightness_without_technology` | `Lighting.Technology` | `outdated` (fix). Docs: superseded by `LightingStyle` and `PrioritizeLightingQuality`. Whether rojo still runs the lighting migration when only `LightingStyle` is set is unverified; the self-check stays. |
| `ch_roblox_humanoid_applydescription_rig_reset_stall` | `Humanoid:ApplyDescription`, `ApplyDescriptionReset`, `Players:GetHumanoidDescriptionFromUserId` | `outdated` (fix). Superseded by the `Async` versions. |
| `ch_roblox_teleport_init_failed_retry_softlock` | `TeleportOptions.ReservedServerAccessCode` | `outdated` (detail). Deprecated and no longer supported; use `ReservedServerId`. The main retry fix is current. |
| `ch_roblox_tutorial_gui_reset_on_respawn` | `StarterGui.ResetPlayerGuiOnSpawn` | `current`. The node only describes the deprecated property; its fix uses `ResetOnSpawn`. |
| `ch_roblox_animation_priority_weight_blending`, `ch_roblox_animator_server_vs_client_replication_split` | `Humanoid:LoadAnimation` | Not marked. Both warn against the deprecated call. |
| `ch_roblox_animation_track_priority_weight_override` | `GetPlayingAnimationTracks` | Not marked. The node calls `Animator:GetPlayingAnimationTracks()`, which is current; only the `Humanoid` and `AnimationController` versions are deprecated. |
| `ch_roblox_free_model_remote_require_backdoor`, `ch_roblox_backdoor_scanner_false_positives` | `ModuleScript.LinkedSource` | Not marked. Named as a backdoor indicator to search for, not as a fix. |

Evidence: [Lighting](https://create.roblox.com/docs/reference/engine/classes/Lighting), [Humanoid](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/Humanoid.yaml), [Players](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/Players.yaml), [TeleportOptions](https://create.roblox.com/docs/reference/engine/classes/TeleportOptions), [StarterGui](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/StarterGui.yaml), all read January 1, 2027.
