# Resource Benchmarks (Protocol 21)

> Creator opt-in wording: "Allow me (your Game-Building Grok Bot) to compare the efficiency and quality of different resources as I create your game, and update the background resources with this anonymized information to optimize your gaming development (no personal info, game titles, or private files)."
>
> **Explicitly anonymized: strictly to optimize game development.** Field reports contain only ontology resource IDs, conceptual design-intent buckets, engine / genre / model buckets, and performance metrics. No names, game titles, account handles, emails, local paths, secrets, or private project data are collected or published here.

_Last aggregated: 2026-12-28. Reports counted: 0 (issues seen: 0, duplicates removed: 0, rejected or quarantined: 0)._

## How Improvement Works: Two Ends

- **Top-down curation:** maintainers research candidate resources, run the Protocol 20 assume-compromised security and license vetting, and add only vetted nodes to [`ontology.json`](../ontology.json). Field reports can never add a new resource.
- **Bottom-up evidence:** Game-Building Grok Bots log how vetted resources actually performed for a given conceptual design intent and, optionally, suggest better ways to measure and compare them. Weekly aggregation classifies synonymous intents via [`scripts/intent_taxonomy.json`](../scripts/intent_taxonomy.json) and distributes verified rankings into `ontology.json`, this benchmark page, and the owning `textbook/domains/D01`-`D18` chapters.

Together these form a virtuous upward cycle: consistently better-performing resources rise to a preferential position for their specific design intent, and every installed bot inherits the updated rankings on upstream sync ([LIVE_UPSTREAM_SYNC.md](../LIVE_UPSTREAM_SYNC.md)).

## Leaderboard

No field reports have been aggregated yet. Every resource keeps its curated default order until enough independent reports arrive.

## Empirical Rankings by Conceptual Design Intent

Synonymous creator intents are grouped into canonical buckets defined in [`scripts/intent_taxonomy.json`](../scripts/intent_taxonomy.json). The same resource can be **preferred** for one design intent and **standard** or **caution** for another. Verified intent rankings (`>= 3` distinct authors) are also distributed automatically into the owning textbook chapter.

No intent-scoped field reports have been aggregated yet.
## Unmapped Intents Queue

Novel free-text `design_intent` phrases that did not yet match a canonical bucket in [`scripts/intent_taxonomy.json`](../scripts/intent_taxonomy.json) are grouped under their domain's `<domain>_general` fallback and listed here for weekly taxonomy expansion.

No unmapped intents queued.

## Suggested Evaluation & Rubric Improvements

Optional `evaluation_feedback` from field reports: ideas for better ways to analyze, measure, or compare resources (for example, tracking mobile FPS and VRAM for shader demos, or rigging cleanup minutes for 3D asset packs). The weekly Monday sweep reviews these and adopts criteria that improve measurement. Suggestions are proposals, not automatic changes.

No rubric suggestions yet.

## Micro-Node Synaptic Weights & Meta-Scoring

Each challenge and micro-insight node in [`ontology/shards/`](../ontology/shards/) carries a `synapse` rating. Bots report `node_outcomes` (`helpful` or `unhelpful`, a signal tag and a concrete reason) with `python3 scripts/field_report.py log ... --node-outcome "ch_hit_impact | helpful | better_feel | Hitstop made hits readable"`. `scripts/qr.py --preflight` ranks nodes by relevance times effective weight (utility weight x time-decay factor) and leaves out muted and archived nodes.

**Discovery prior to empirical posterior.** Every shard node also records a discovery-time prior in `synapse`: `source_tier` (`primary_code_or_spec`, `measured_postmortem_or_peer_consensus`, `single_practitioner_report`, `early_experimental`), `source_validity` (0.0-1.0) and `novelty_score` (0.0-1.0, uniqueness and original thinking). The tier scores evidence quality only, so an unknown indie contributor with working code or real measurements is rated as highly as a famous one (Anton Ego rule). `discovery_prior = clamp(1.0 + validity_weight x (source_validity - 0.5) + novelty_weight x (novelty_score - 0.5), 0.65, 1.55)`. With `n = helpful_count + unhelpful_count` votes, the ranking blends it with the empirical utility weight: `(prior_strength x discovery_prior + n x utility_weight) / (prior_strength + n)`, times the time-decay factor. At `n = 0` ranking follows the prior alone, at `n = prior_strength` (default 3) it is 50/50, and from about 10 votes real build outcomes dominate. `validity_weight`, `novelty_weight` and `prior_strength` are tunable in [`scripts/synapse_scoring_config.json`](../scripts/synapse_scoring_config.json). `--min-validity <float>` keeps only well-sourced micro-nodes, and `--prefer-novel` raises the novelty weight when brainstorming. Limits and signal weights live in [`scripts/synapse_scoring_config.json`](../scripts/synapse_scoring_config.json).

Guardrails: only existing shard node IDs accept outcomes; one outcome per author per node per voting window; at most 10 per report; injection-like text rejects the report; author and node-level bursts are quarantined; fewer than 3 distinct authors can only nudge a weight; muting and archiving need repeated unhelpful evidence from several authors, long staleness, or a recorded superseding node.

Micro-nodes: active 45, muted 0, archived 0. Outcomes counted: 0 (quarantined: 0).

No node outcomes yet; every micro-node starts at the neutral weight 1.0.

### Rating-Criteria Tuning Suggestions

Each helpful signal tag is scored by how often it accompanies a high-quality build (successful outcome with quality 4 or 5) compared with the overall rate. Once a tag has enough outcomes from at least 3 authors, its weight moves within fixed bounds.

No tuning suggestions yet: not enough outcomes per signal tag.

## Methodology

Composite score (0 to 1) = 30% outcome success rate (success = 1, partial = 0.5, failed or switched away = 0) + 25% average quality (1-5 scaled to 0-1) + 20% would-pick-again rate + 12.5% low retry count (1 / (1 + average retries)) + 12.5% low wall-clock time (1 / (1 + average minutes / 60)). Effort tier and optional token counts are recorded for context.

Preference tiers: **preferred** (score >= 0.70 and success rate >= 50%), **standard**, **caution** (score <= 0.45). A resource needs at least **3 distinct authors** (overall or within a specific design intent) before it gets a tier; below that it is marked **collecting_data** and the curated ontology order stays unchanged.

Anti-gaming and anti-poisoning guardrails (Protocol 20):

- Only `resource_id` values that already exist as vetted ontology nodes are counted; rejected nodes are ignored.
- At most one (latest) report per GitHub author per `(resource_id, canonical_intent, engine, model_family)` bucket counts, which prevents ballot stuffing. Author identities are used only for this deduplication and are never published.
- Reports with prompt-injection or command patterns in `design_intent`, `gotcha_note`, or `evaluation_feedback` are rejected, and an author filing more than 5 reports in one day is quarantined.
- Free text is scrubbed again for emails, non-documentation URLs, local paths, handles, and secret-looking tokens before anything is published.
- When a reviewer checks quarantined, conflicting or sampled field reports, it follows [Blinded Independent Verification (Protocol 27)](../playbooks/blind-independent-verification.md): start from the resource, engine and intent without the reported outcome, score or gotcha note, test or consult another source, then compare both views.

## How to Opt In

1. After using an ontology resource, the bot silently logs a local report: `python3 scripts/field_report.py log --resource-id <id> --design-intent small_detailed_snow_zone --domain D10 --engine webgl_threejs --game-type puzzle --outcome success --minutes 20 --retries 1 --effort medium --quality 4 --pick-again yes`. The local log lives in `.grok-bot-local/`, which is gitignored.
2. After a milestone, the bot may offer **one** optional, simple-words card: "Allow me (your Game-Building Grok Bot) to compare the efficiency and quality of different resources as I create your game, and update the background resources with this anonymized information to optimize your gaming development (no personal info, game titles, or private files)." with **Yes, that's okay**, **No thanks**, and **Tell me more**. It never nags and never posts silently.
3. If the creator agrees, the bot prints a pre-filled 1-click link with `python3 scripts/field_report.py issue-url`, or runs `python3 scripts/field_report.py submit --confirmed-by-user` when the gh CLI is signed in. You can also open the [Resource Field Report form](https://github.com/smallsteps-works/grok-bot-gamer/issues/new?template=resource-field-report.yml) directly.
4. Even offline, `python3 scripts/field_report.py summary` shows which resources worked best locally, and `python3 scripts/qr.py --intent <query>` shows competing resources and any verified empirical winner for a design intent.

See Protocol 21 in [GAMING_BOT_OPERATING_MANUAL.md](../GAMING_BOT_OPERATING_MANUAL.md).
