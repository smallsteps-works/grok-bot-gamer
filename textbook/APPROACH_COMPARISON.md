# Competing-Approach Comparison System (Protocol 22)

> **Plain-English Promise:** No blog post, social thread, or clever tip is treated as golden truth. When two ways of managing the bot or its output compete for the same job, the bot compares them fairly on small, quiet side-by-side tests sized to your spare compute—keeps the best result for you, discards the rest silently, and lets real evidence decide over time.

## At a Glance

| Piece | How it works |
|---|---|
| **What it compares** | Contrasting approaches for managing bots and their output (prompting, visual briefs, polish order, review workflows, intake style, local-AI lessons)—tracked per **purpose**, never globally. |
| **Starting priors & trust-but-verify** | Never discard an unproven idea for lacking an official source—keep it as **`consider_but_test`** (`0.42`, strength `1.5`) with a concrete test to prove or refute it. Higher evidence tiers start higher; **Lauren Tan (`@poteto`)** approaches start with a **strongly favorable prior** (`0.78`, strength `5`) that real paired results can still overturn. |
| **Five objective metrics** | **Efficacy** (0.35), **Quality & Creativity** (0.25, blind-judged), **Efficiency** (0.15), **Creator Effort** (0.15), **Speed** (0.10), plus a **hard self-check gate**. |
| **Parallel competing agents** | Run side by side on one small, isolated slice only; judged **blindly** (labels stripped, order randomized). The creator sees **only the winning output**—zero extra work, zero noticeable wait. |
| **Usage-aware budget governor** | Checks current weekly usage, time to reset, and past overage before every test. **Plentiful headroom** = up to 3 small tests/week; **Moderate** = 1/week; **Tight or Opt-Out** = 0 tests (prior-only). |
| **Decision rule** | Minimum **5 paired trials** locally (with 95% confidence interval excluding 0 and mean gap `>= 0.05`) to declare a winner; **12+ trials** inside `[-0.05, +0.05]` stops as a practical tie; **3 consecutive hard-gate failures** stops early; hard cap at **20 trials**. |
| **Community aggregation** | Reuses **[Protocol 21](RESOURCE_BENCHMARKS.md)** verbatim—opt-in, explicitly anonymized, 3-creator minimum, per-purpose rankings, distributed on upstream sync. |
| **Local AIs** | Mapped onto `eval_gate.py`, `eval48`, and `trust_dial.json` as a **proposal** (see Section 7). |

---

## 1. Why Protocol 22 Exists

Game-dev and AI-agent advice floods in every week. Some ideas are genuinely sharp; some are hype; many mix good habits with brittle ones. Treating any single post as permanent truth makes the bot drift with the loudest thread.

Protocol 22 pairs **Protocol 16 ("Question Everything")** with **Protocol 21 (Anonymized Field Reports)**:

1. **Annotate before adopting.** Every candidate or already-adopted bot-management approach is recorded with its evidence tier, pros, cons, trade-offs, starting prior, and contrasting alternatives using [`scripts/approach_comparison_schema.json`](../scripts/approach_comparison_schema.json).
2. **Test only when approaches genuinely contrast.** If two methods solve the same purpose differently, run occasional small paired trials when the user has spare usage headroom.
3. **Let real outcomes outweigh priors.** Starting priors guide early choices; after about 10 paired trials, real outcomes carry the majority of the weight and can promote or demote any approach—including high-prior ones.

---

## 2. Objective Metrics (Scored Per Purpose)

Every paired trial evaluates Variant A and Variant B on the **exact same scoped slice** and computes a composite score in `[0.0, 1.0]`:

| Metric | Weight | How it is measured | Formula (normalized to `0..1`) |
|---|---:|---|---|
| **Efficacy** | **0.35** | Task succeeded, bug-free result, automated self-checks passed. | `0.60 * outcome_score + 0.40 * (checks_passed / checks_total)` where `success = 1.0`, `partial = 0.5`, `failed = 0.0`. |
| **Quality & Creativity** | **0.25** | Blind-judged 1–5 rubric or playtest score (readability, craft, originality, game feel). | `(quality_creativity_score - 1) / 4`. |
| **Efficiency** | **0.15** | Tokens or usage cost relative to the paired variant. | If both report tokens: `other_tokens / (my_tokens + other_tokens)` (0.50 when equal; clamped to `[0.10, 0.90]`). If unknown: neutral `0.50`. |
| **Creator Effort** | **0.15** | Extra creator messages, clarifications, or technical back-and-forth needed. Creators have zero technical tolerance. | `1 / (1 + 1.5 * creator_messages_needed)` (0 messages = `1.00`, 1 = `0.40`, 2 = `0.25`). |
| **Speed** | **0.10** | Retry count and relative wall-clock time on the slice. | `0.60 * (1 / (1 + retry_count)) + 0.40 * relative_time_score`. |

### Hard Correctness Gate
If one variant passes its hard checks (stability gate, safety checks, automated self-checks) and the other fails, **the failing variant cannot win**—even if it was faster or used fewer tokens. Its composite score is capped at `0.35` and the passing variant is awarded the slice. Under [Blinded Independent Verification (Protocol 27)](../playbooks/blind-independent-verification.md), a separate, blinded judge evaluates this gate. It gets the acceptance criteria and the anonymized artifacts, and runs its own checks by a different route where possible, instead of trusting the variants' self-reported results. Existing automated deterministic checks still run and must also pass.

### Blind-Judging Method (Quality & Creativity)
To stop the bot from favoring a familiar author or its own first draft:
1. Strip all approach names, author names, prompts, reasoning, self-assessments and confidence from both outputs ([Blinded Independent Verification (Protocol 27)](../playbooks/blind-independent-verification.md)).
2. Randomly assign the two outputs to **Candidate X** and **Candidate Y** (record `blind_order: "AB"` or `"BA"`).
3. Score Candidate X and Candidate Y in a **fresh-context review pass** (no builder history) against a short purpose-specific rubric (or playtest check):
   - **1** — broken, off-brief, or ugly
   - **2** — works barely, generic or rough
   - **3** — solid, clean, meets the brief
   - **4** — polished, thoughtful, clearly above baseline
   - **5** — standout craft or creative insight that elevates the game without extra complexity
4. Check each candidate by an alternate objective route when one exists, such as playing both builds or recomputing the measured result, and record the evidence.
5. Unblind only after both scores are written. If the judge and a candidate's own checks disagree, record both views; any fix draws on both, and a confirmed failure becomes a permanent regression test.

---

## 3. Starting Priors (Including Lauren Tan `@poteto`)

Before enough paired trials exist, the bot ranks competing approaches for a purpose using a **Bayesian shrinkage blend** of prior and empirical results:

```text
blended_score = (n0 * p0 + sum_of_empirical_scores) / (n0 + n_trials)
```

| Evidence tier / Author weight | Prior mean (`p0`) | Prior strength (`n0`) | Behavior |
|---|---:|---:|---|
| `unverified_claim` / **`consider_but_test`** (no official source or proof yet) | `0.42` | `1.5` | **Trust but verify:** never discarded; stays available with a concrete verification test so small competing trials can prove or refute it quickly. |
| `anecdote` (single post, no proof) | `0.50` | `2.0` | Neutral; flipped quickly by real trials. |
| `practitioner_case` (real build notes) | `0.55` | `3.0` | Mild lean; outweighed after ~4–6 trials. |
| `adopted_pending_comparison` (existing protocol rule) | `0.60` | `3.0` | Respects current baseline while inviting fair tests. |
| `working_code_or_benchmark` (reproducible code/data) | `0.62` | `4.0` | Solid starting confidence. |
| **Lauren Tan (`@poteto`) initial prior** | **`0.78`** | **`5.0`** | **Strongly favorable at the start.** Leads when data is sparse, yet after ~10 paired trials real outcomes carry `>= 67%` of the weight and cleanly overturn it if an alternative consistently wins. |

Priors are never permanent. Any approach—no matter how famous the author—drops if paired trials show a competitor beats it for that purpose.

---

## 4. Statistically Honest Decision Rule

For a contrasting pair `(Approach A, Approach B)` on a given `purpose`, each paired trial produces `delta = score_a - score_b` in `[-1, +1]`.

- **Individual trial tie band:** `|delta| < 0.05` is logged as a `tie`.
- **Minimum samples:**
  - **Local tentative lean:** `n >= 3` paired trials.
  - **Local winner declaration:** `n >= 5` paired trials, `|mean(delta)| >= 0.05`, **and** the two-sided **95% Student-t confidence interval** around `mean(delta)` does not cross `0`.
  - **Community promotion (Protocol 21 upstream):** `>= 3` distinct creators and `>= 10` total paired trials for that purpose.
- **Practical tie & stop:** `n >= 12` paired trials and the entire 95% confidence interval lies inside `[-0.05, +0.05]`. Stop testing and keep the simpler, cheaper approach (Protocol 17).
- **Early stop for safety / futility:** If one approach fails the hard correctness gate in **3 consecutive paired trials** while the other passes, stop immediately and mark the failing approach `caution` for that purpose.
- **Hard trial cap:** Stop at `n = 20` paired trials per pair per purpose (re-open only when the major model family or engine version changes).

---

## 5. Parallel Competing Agents (Silent & Scoped)

When the bot encounters a purpose with two or more active contrasting approaches:

1. **Check the budget governor first** (`python3 scripts/approach_compare.py budget ...`). If it returns `deny`, pick the highest blended-score approach immediately (prior-only) and move on.
2. **Scope the slice tightly.** Run competing agents only on a small, self-contained, reversible slice (one visual brief, one polish layer, one UI card, one helper module, one enemy state machine). **Never** duplicate a whole game build or any irreversible external action.
3. **Isolate files.** Give each parallel agent its own temporary directory or branch so edits never collide (see D17 `ch_agent_parallel_subagents_file_ownership`).
4. **Enforce a wall-time cap.** If one variant passes all checks and the other lags more than **40% longer** (or past a 3-minute slice cap), accept the passing variant and log the slow variant's timeout—the creator must never notice extra wait.
5. **Judge blindly, keep the winner, discard the loser quietly.** Deliver only the winning output to the creator in plain words. Log the anonymized trial to `.grok-bot-local/approach_trials.jsonl`. The judge and the correctness gate follow [Blinded Independent Verification (Protocol 27)](../playbooks/blind-independent-verification.md).

---

## 6. Usage-Aware Budget Governor

Parallel tests consume extra compute, so tests are always **small, spaced out over time, and governed by both current and historical usage**.

### Generic Host Interface
Any installed bot feeds a standard `usage_snapshot` JSON object into `scripts/approach_compare.py budget`:
- `weekly_used_pct`: current weekly utilization percentage (on Grok Bot, read from `CheckSubscriptionUsage`).
- `hours_until_reset`: hours left until the weekly quota resets.
- `historical_weekly_used_pct`: list of recent past weeks' utilization percentages.
- `recent_overage_weeks`: count of weeks in the last 4 that hit the limit or incurred overage.
- `estimated_slice_cost_pct`: estimated extra weekly-budget percent for the second agent on this slice.
- `opt_out`: boolean user override.

### Headroom Regimes & Hard Caps

| Regime | Trigger condition | Max tests / week | Min spacing | Max extra slice cost |
|---|---|---:|---:|---:|
| **`plentiful`** | Current `< 50%`, projected end-of-week `< 75%`, no recent overage, historical avg `< 75%` | **3** | **24 h** | `<= 3.0%` of weekly quota |
| **`moderate`** | Current `50%–75%` or projected `75%–90%`, no recent overage | **1** | **48 h** | `<= 1.5%` of weekly quota |
| **`tight`** | Current `>= 75%`, projected `>= 90%`, historical avg `>= 85%`, or **any** overage in the last 2 weeks | **0** | — | Prior-only (no parallel tests) |
| **`opt_out`** | User opted out of comparison tests | **0** | — | Prior-only forever |

**Projected end-of-week usage** is computed from the elapsed fraction of the 168-hour week (floored at 12 hours elapsed so a fresh Monday reset doesn't falsely spike) blended with historical weekly burn.

**Opt-out:** A creator can say *"turn off comparison tests"* at any time (sets `opt_out: true` locally). The bot immediately stops parallel trials and uses priors + community rankings only.

---

## 7. Aggregation via Protocol 21 (Reuse, Don't Duplicate)

Protocol 22 does **not** build a second sharing pipeline. It plugs directly into **[Protocol 21 (Resource Benchmarks)](RESOURCE_BENCHMARKS.md)**:

- `python3 scripts/approach_compare.py export-field-report` converts local comparison outcomes into privacy-scrubbed entries compatible with [`scripts/field_report.py`](../scripts/field_report.py):
  - `resource_id`: winning approach's ontology ID (or `proto_22_approach_comparison`)
  - `alternate_compared_against`: losing approach's ontology ID
  - `design_intent`: canonical purpose bucket (e.g. `approach_visual_polish`)
  - `quality_score`, `wall_clock_minutes`, `retry_count`, `tokens_used`, `outcome`, `would_pick_again`
  - `gotcha_note`: anonymized delta summary (e.g. `Paired trial winner=A vs B, delta=+0.14, creator_msgs=0`)
- Every string passes through `field_report.scrub_text` (zero personal info, game titles, local paths, handles, or private files).
- Submission stays **opt-in only** (`--confirmed-by-user`), flows through [`scripts/aggregate_field_reports.py`](../scripts/aggregate_field_reports.py) with the **3-creator minimum** and anti-gaming caps, and reaches every installed bot on upstream sync ([LIVE_UPSTREAM_SYNC.md](../LIVE_UPSTREAM_SYNC.md)).

---

## 8. Proposal: Mapping Protocol 22 onto Local AIs (No Live Machine Changes)

> **Status: Proposal only.** Do not modify `triage.py`, `LESSONS.md`, or any local-AI machine until approved.

The local-AI triage fleet already has the core pieces of a keep-or-discard loop (`eval_gate.py`, `eval48`, `triage-scores.jsonl`, `trust_dial.json`). Protocol 22 maps onto it cleanly:

| Protocol 22 concept | Local-AI equivalent |
|---|---|
| **Competing approaches** | Candidate `LESSONS.md` rule sets, prompt templates, retrieval context budgets, or open-weight model configs. |
| **Scoped slice** | The fixed 48-case held-out benchmark (`eval48`) or a stratified 50-post slice from the current intake lane (e.g., Stack Overflow how-to vs. bug posts). |
| **Blind judge** | `eval_gate.py` scoring drafts deterministically against verified ground truth—zero author bias. |
| **Metrics** | **Efficacy** = composite eval score + fix-recall + root-cause accuracy; **Speed** = seconds/post; **Efficiency** = GPU/VRAM utilization & posts/hour; **Creator/Box Effort** = box verification rejection rate (`verifications.jsonl`). |
| **Decision rule** | Promote only when composite score improves by `>= +0.015` **and** no sub-metric regresses by more than `0.02` (automatically rejecting rules that lift fix-recall while hurting root-cause accuracy). |
| **Budget governor** | Machine idle headroom instead of cloud tokens: run candidate evals only when a machine's hourly triage queue is caught up or during scheduled off-peak windows, capped at 1 candidate eval per machine per day. |
| **Trust dial integration** | Any newly promoted lesson/prompt starts at `verified` (not `auto`) in `trust_dial.json` and advances only after sustained clean verification batches. |

---

## 9. CLI Quick Reference (`scripts/approach_compare.py`)

```bash
# Check starting prior (including Lauren Tan @poteto weighting)
python3 scripts/approach_compare.py prior --evidence-tier practitioner_case --author-tag lauren_tan_poteto

# Check whether the usage-aware budget governor allows a parallel trial right now
python3 scripts/approach_compare.py budget --snapshot usage_snapshot.json

# Inspect annotated approaches and contrasting pairs
python3 scripts/approach_compare.py load-annotations --file approach-annotations.jsonl

# Record a blind-judged paired trial locally (gitignored .grok-bot-local/approach_trials.jsonl)
python3 scripts/approach_compare.py record --trial trial.json

# Run the statistically honest decision rule on logged trials
python3 scripts/approach_compare.py decide --purpose visual_polish

# Export anonymized outcomes to Protocol 21 field-report format (local only; never submits)
python3 scripts/approach_compare.py export-field-report --out .grok-bot-local/approach_field_export.jsonl

# Run the built-in deterministic test suite
python3 scripts/approach_compare.py self-test
```

See Protocol 22 in [GAMING_BOT_OPERATING_MANUAL.md](../GAMING_BOT_OPERATING_MANUAL.md) and [D17: AI Agents & Production Workflow](domains/D17-ai-agents-and-production-workflow.md).

## 10. Iteration and Playtesting Comparisons Added December 30, 2026

These are competing candidates, not default rules. All start as `consider_but_test` (0.42 / 1.5) and run only within the headroom limits above. Lauren Tan's (`@poteto`) approaches keep their favorable initial priors. Judge every pair blindly under Protocol 27, using an alternate route where possible, and combine both routes' findings when fixing a failure.

| Candidate | Contrasting approach | Small paired test |
|---|---|---|
| `isaacadams_numeric_first_incremental_iteration` ([Isaac Adams](https://x.com/_isaacadams/status/2138094158631813461)) | Image after every build, as in `layered_visual_polish_6_27`; final multi-agent review in `poteto_blinded_multi_model_review_and_merge_queue` | Pair on 3 small hard-surface props with seeded reversed braces, gaps and fit errors. Arm A: warm incremental build, numeric change report, images only for appearance. Arm B: rebuild and render every edit. A blind judge measures geometry and inspects images separately. Refute if defect detection drops or total time and tokens do not improve. |
| `isaacadams_filtered_parameter_variant_shortlist` ([Isaac Adams](https://x.com/_isaacadams/status/2138094158631813461); unbuilt proposal) | Structurally different alternatives, `poteto_delusional_targets_and_fresh_5_alternatives`; one refinement at a time, `layered_visual_polish_6_27` | Pair on 2 small assets: generate 50 parameter variants, discard invalid ones and show 3 diverse valid variants, versus 2 successive hand-refined versions. A blind judge rates variety and fit; record build count, tokens and creator choices. Refute if variety or fit is no better or the extra choices increase creator effort. |
| `alexprompter_three_policy_fairness_sweep` ([Alex Prompter](https://x.com/alex_prompter/status/2138224887424802987)) | Diagnosis by a fresh agent, `infoolmation_fresh_agent_stuck_diagnosis`; real-device testing, `wr4nygov_isolated_parallel_plus_real_device` | Pair on 3 small arcade games: run precise, novice and trivial-input agents and fix detected issues silently, versus the existing scripted playthrough only. A blind judge runs held-out seeds and checks winnability, trivial wins, tokens and time. Refute if no additional defects are found or valid cozy and assist modes are flagged. |
