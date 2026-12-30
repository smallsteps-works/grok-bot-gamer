#!/usr/bin/env python3
"""Protocol 22: Objective Competing-Approach Comparison & Usage-Aware Budget Governor.

Pure Python standard library. Reuses Protocol 21 (scripts/field_report.py) privacy
scrubbing and field-report export so comparison outcomes flow through the existing
opt-in, anonymized, 3-creator-minimum aggregation pipeline.

Subcommands:
  prior               Compute starting prior (p0, n0) from evidence tier and author tag.
  budget              Run the usage-aware budget governor on a usage snapshot + trial log.
  load-annotations    Validate and summarize approach-annotations.jsonl and contrasting pairs.
  record              Score and append a blind-judged paired trial to the local JSONL log.
  decide              Apply the statistically honest decision rule to logged paired trials.
  export-field-report Convert local trials into scrubbed Protocol 21 field-report entries.
  self-test           Run the deterministic built-in verification suite.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import statistics
import sys
import uuid
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
import field_report  # noqa: E402

SCHEMA_VERSION = "approach-compare-1"
DEFAULT_TRIAL_LOG = Path(".grok-bot-local") / "approach_trials.jsonl"
DEFAULT_EXPORT_LOG = Path(".grok-bot-local") / "approach_field_export.jsonl"
PROTO22_FALLBACK_RESOURCE_ID = "proto_22_approach_comparison"

# Metric weights (sum to 1.00)
WEIGHTS = {
    "efficacy": 0.35,
    "quality_creativity": 0.25,
    "efficiency": 0.15,
    "creator_effort": 0.15,
    "speed": 0.10,
}
HARD_GATE_FAIL_CAP = 0.35
TIE_BAND = 0.05

# Decision rule constants
MIN_LOCAL_LEAN = 3
MIN_LOCAL_WINNER = 5
MIN_TIE_STOP = 12
CONSECUTIVE_GATE_FAIL_STOP = 3
MAX_TRIALS_PER_PAIR = 20

# Evidence-tier priors: (p0, n0)
EVIDENCE_PRIORS: dict[str, tuple[float, float]] = {
    "unverified_claim": (0.42, 1.5),
    "anecdote": (0.50, 2.0),
    "practitioner_case": (0.55, 3.0),
    "adopted_pending_comparison": (0.60, 3.0),
    "working_code_or_benchmark": (0.62, 4.0),
    "empirical_verified": (0.70, 6.0),
}

# Author initial priors (can always be overturned by real paired trials)
AUTHOR_PRIORS: dict[str, tuple[float, float]] = {
    "lauren_tan_poteto": (0.78, 5.0),
    "verified_maintainer": (0.64, 4.0),
}

# Budget governor regimes
BUDGET_REGIMES: dict[str, dict[str, float | int]] = {
    "plentiful": {"max_per_week": 3, "min_spacing_hours": 24.0, "max_slice_cost_pct": 3.0},
    "moderate": {"max_per_week": 1, "min_spacing_hours": 48.0, "max_slice_cost_pct": 1.5},
    "tight": {"max_per_week": 0, "min_spacing_hours": 168.0, "max_slice_cost_pct": 0.0},
    "opt_out": {"max_per_week": 0, "min_spacing_hours": 168.0, "max_slice_cost_pct": 0.0},
}

# Two-sided 95% Student-t critical values by degrees of freedom (df = n - 1)
_T_CRIT_95: dict[int, float] = {
    1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571,
    6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228,
    11: 2.201, 12: 2.179, 13: 2.160, 14: 2.145, 15: 2.131,
    16: 2.120, 17: 2.110, 18: 2.101, 19: 2.093, 20: 2.086,
    25: 2.060, 30: 2.042, 40: 2.021, 60: 2.000, 120: 1.980,
}

_ID_RE = re.compile(r"^[a-z0-9][a-z0-9_-]{1,79}$")
_OUTCOME_SCORE = {"success": 1.0, "partial": 0.5, "failed": 0.0}


def t_crit_95(df: int) -> float:
    if df <= 0:
        return float("inf")
    if df in _T_CRIT_95:
        return _T_CRIT_95[df]
    for k in sorted(_T_CRIT_95):
        if df < k:
            return _T_CRIT_95[k]
    return 1.960


# ---------------------------------------------------------------------------
# Priors & Bayesian blending
# ---------------------------------------------------------------------------
def compute_prior(
    evidence_tier: str,
    author_tag: str = "default",
    source_handle: str = "",
) -> dict[str, Any]:
    """Compute starting prior (score, strength) from evidence tier and author tag."""
    if evidence_tier not in EVIDENCE_PRIORS:
        raise ValueError(f"Unknown evidence_tier: {evidence_tier!r}")
    p0, n0 = EVIDENCE_PRIORS[evidence_tier]
    tag = (author_tag or "default").strip().lower()
    handle = (source_handle or "").strip().lower().lstrip("@")
    if handle == "poteto":
        tag = "lauren_tan_poteto"
    if tag in AUTHOR_PRIORS:
        ap, an = AUTHOR_PRIORS[tag]
        if ap > p0:
            p0 = ap
        n0 = max(n0, an)
    return {
        "score": round(p0, 4),
        "strength": round(n0, 2),
        "author_weight_tag": tag,
        "evidence_tier": evidence_tier,
    }


def blend_with_prior(p0: float, n0: float, empirical_scores: list[float]) -> float:
    """Bayesian shrinkage blend: prior guides early choices; real trials outweigh it."""
    n = len(empirical_scores)
    if n == 0:
        return round(p0, 4)
    return round((n0 * p0 + sum(empirical_scores)) / (n0 + n), 4)


# ---------------------------------------------------------------------------
# Metric scoring for a paired trial
# ---------------------------------------------------------------------------
def _validate_variant(v: dict[str, Any], label: str) -> list[str]:
    errs: list[str] = []
    aid = str(v.get("approach_id") or "")
    if not _ID_RE.match(aid):
        errs.append(f"{label}.approach_id must match {_ID_RE.pattern}")
    if v.get("outcome") not in _OUTCOME_SCORE:
        errs.append(f"{label}.outcome must be one of {list(_OUTCOME_SCORE)}")
    cp = v.get("checks_passed")
    ct = v.get("checks_total")
    if not isinstance(cp, int) or not isinstance(ct, int) or ct < 1 or cp < 0 or cp > ct:
        errs.append(f"{label}.checks_passed/checks_total invalid")
    q = v.get("quality_creativity_score")
    if not isinstance(q, (int, float)) or not (1.0 <= float(q) <= 5.0):
        errs.append(f"{label}.quality_creativity_score must be in [1, 5]")
    w = v.get("wall_clock_minutes")
    if not isinstance(w, (int, float)) or float(w) < 0:
        errs.append(f"{label}.wall_clock_minutes must be >= 0")
    r = v.get("retry_count")
    if not isinstance(r, int) or r < 0:
        errs.append(f"{label}.retry_count must be integer >= 0")
    cm = v.get("creator_messages_needed")
    if not isinstance(cm, int) or cm < 0:
        errs.append(f"{label}.creator_messages_needed must be integer >= 0")
    tok = v.get("tokens_used")
    if tok is not None and (not isinstance(tok, int) or tok < 0):
        errs.append(f"{label}.tokens_used must be null or integer >= 0")
    return errs


def score_variant(v: dict[str, Any], other: dict[str, Any]) -> dict[str, float]:
    """Compute per-metric normalized scores and composite score in [0, 1]."""
    outcome_s = _OUTCOME_SCORE[v["outcome"]]
    check_ratio = v["checks_passed"] / max(1, v["checks_total"])
    efficacy = 0.60 * outcome_s + 0.40 * check_ratio

    quality = (float(v["quality_creativity_score"]) - 1.0) / 4.0

    my_tok = v.get("tokens_used")
    ot_tok = other.get("tokens_used")
    if my_tok is not None and ot_tok is not None and (my_tok + ot_tok) > 0:
        raw_eff = ot_tok / (my_tok + ot_tok)
        efficiency = max(0.10, min(0.90, raw_eff))
    else:
        efficiency = 0.50

    creator_effort = 1.0 / (1.0 + 1.5 * int(v["creator_messages_needed"]))

    retry_s = 1.0 / (1.0 + int(v["retry_count"]))
    my_t = float(v["wall_clock_minutes"])
    ot_t = float(other["wall_clock_minutes"])
    if (my_t + ot_t) > 0:
        rel_time = max(0.10, min(0.90, ot_t / (my_t + ot_t)))
    else:
        rel_time = 0.50
    speed = 0.60 * retry_s + 0.40 * rel_time

    composite = (
        WEIGHTS["efficacy"] * efficacy
        + WEIGHTS["quality_creativity"] * quality
        + WEIGHTS["efficiency"] * efficiency
        + WEIGHTS["creator_effort"] * creator_effort
        + WEIGHTS["speed"] * speed
    )

    hard_ok = bool(v.get("hard_gate_passed", True))
    if not hard_ok:
        composite = min(composite, HARD_GATE_FAIL_CAP)

    return {
        "efficacy": round(efficacy, 4),
        "quality_creativity": round(quality, 4),
        "efficiency": round(efficiency, 4),
        "creator_effort": round(creator_effort, 4),
        "speed": round(speed, 4),
        "composite": round(composite, 4),
    }


def score_paired_trial(raw: dict[str, Any]) -> tuple[dict[str, Any] | None, list[str]]:
    """Validate, scrub, and score a paired comparison trial."""
    errs: list[str] = []
    va = raw.get("variant_a")
    vb = raw.get("variant_b")
    if not isinstance(va, dict) or not isinstance(vb, dict):
        return None, ["variant_a and variant_b must be objects"]
    errs.extend(_validate_variant(va, "variant_a"))
    errs.extend(_validate_variant(vb, "variant_b"))
    if va.get("approach_id") == vb.get("approach_id"):
        errs.append("variant_a and variant_b must have different approach_id values")

    purpose = str(raw.get("purpose") or "").strip()
    if len(purpose) < 2 or len(purpose) > 80:
        errs.append("purpose must be 2..80 chars")
    domain_id = str(raw.get("domain_id") or "D17")
    if domain_id not in field_report.DOMAINS:
        errs.append(f"domain_id must be one of D01..D18, got {domain_id!r}")
    engine = str(raw.get("engine") or "cross_engine")
    if engine not in field_report.ENGINES:
        errs.append(f"engine must be one of {field_report.ENGINES}")
    game_type = str(raw.get("game_type") or "other")
    if game_type not in field_report.GAME_TYPES:
        errs.append(f"game_type must be one of {field_report.GAME_TYPES}")
    model_family = str(raw.get("model_family") or "other/unknown")
    if model_family not in field_report.MODEL_FAMILIES:
        errs.append(f"model_family must be one of {field_report.MODEL_FAMILIES}")

    if errs:
        return None, errs

    sa = score_variant(va, vb)
    sb = score_variant(vb, va)

    # Hard gate enforcement: a failing variant can never beat a passing variant.
    a_ok = bool(va.get("hard_gate_passed", True))
    b_ok = bool(vb.get("hard_gate_passed", True))
    score_a = sa["composite"]
    score_b = sb["composite"]
    if a_ok and not b_ok and score_a <= score_b:
        score_a = round(min(1.0, score_b + 0.10), 4)
    elif b_ok and not a_ok and score_b <= score_a:
        score_b = round(min(1.0, score_a + 0.10), 4)

    delta = round(score_a - score_b, 4)
    if abs(delta) < TIE_BAND:
        winner = "tie"
    elif delta > 0:
        winner = va["approach_id"]
    else:
        winner = vb["approach_id"]

    slice_scope = field_report.scrub_text(str(raw.get("slice_scope") or "scoped slice"))["text"][:140]
    notes = field_report.scrub_text(str(raw.get("notes") or ""))["text"][:400]

    rec = {
        "schema_version": SCHEMA_VERSION,
        "trial_id": str(raw.get("trial_id") or f"tr_{uuid.uuid4().hex[:12]}"),
        "timestamp": str(raw.get("timestamp") or datetime.now(timezone.utc).isoformat()),
        "purpose": purpose,
        "domain_id": domain_id,
        "engine": engine,
        "game_type": game_type,
        "model_family": model_family,
        "slice_scope": slice_scope,
        "blind_judged": bool(raw.get("blind_judged", True)),
        "blind_order": str(raw.get("blind_order") or "AB"),
        "variant_a": va,
        "variant_b": vb,
        "score_a": score_a,
        "score_b": score_b,
        "delta_a_minus_b": delta,
        "winner": winner,
        "notes": notes,
    }
    return rec, []


# ---------------------------------------------------------------------------
# Usage-Aware Budget Governor
# ---------------------------------------------------------------------------
def _parse_iso(ts: str) -> datetime | None:
    try:
        dt = datetime.fromisoformat(ts.replace("Z", "+00:00"))
        return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
    except Exception:
        return None


def evaluate_budget(
    snapshot: dict[str, Any],
    trial_history: list[dict[str, Any]] | None = None,
    now: datetime | None = None,
) -> dict[str, Any]:
    """Decide whether a parallel competing-agent test is allowed right now."""
    now = now or datetime.now(timezone.utc)
    trial_history = trial_history or []

    if bool(snapshot.get("opt_out", False)):
        return {
            "allow": False,
            "regime": "opt_out",
            "reason": "User opted out of comparison tests (prior-only mode).",
            "tests_last_7d": 0,
            "max_per_week": 0,
            "max_slice_cost_pct": 0.0,
        }

    used = float(snapshot.get("weekly_used_pct", 100.0))
    hours_left = max(0.0, min(168.0, float(snapshot.get("hours_until_reset", 0.0))))
    hist = [float(x) for x in (snapshot.get("historical_weekly_used_pct") or [])]
    overage_weeks = int(snapshot.get("recent_overage_weeks", 0))
    slice_cost = float(snapshot.get("estimated_slice_cost_pct", 1.0))

    elapsed_hours = max(12.0, 168.0 - hours_left)
    current_projected = used * (168.0 / elapsed_hours)
    hist_avg = statistics.mean(hist) if hist else current_projected
    projected = 0.65 * current_projected + 0.35 * hist_avg

    if overage_weeks > 0 or used >= 75.0 or projected >= 90.0 or hist_avg >= 85.0:
        regime = "tight"
    elif used < 50.0 and projected < 75.0 and hist_avg < 75.0:
        regime = "plentiful"
    else:
        regime = "moderate"

    cfg = BUDGET_REGIMES[regime]
    max_week = int(cfg["max_per_week"])
    min_spacing = float(cfg["min_spacing_hours"])
    max_slice = float(cfg["max_slice_cost_pct"])

    week_ago = now - timedelta(days=7)
    recent_times = sorted(
        dt for t in trial_history
        if (dt := _parse_iso(str(t.get("timestamp", "")))) is not None and dt >= week_ago
    )
    tests_7d = len(recent_times)
    hours_since_last = (
        (now - recent_times[-1]).total_seconds() / 3600.0 if recent_times else 9999.0
    )

    allow = True
    reason = f"Allowed under {regime} headroom ({tests_7d}/{max_week} used this week)."
    if regime == "tight":
        allow = False
        reason = (
            f"Tight headroom (used={used:.1f}%, projected={projected:.1f}%, "
            f"overage_weeks={overage_weeks}); using prior-only selection."
        )
    elif tests_7d >= max_week:
        allow = False
        reason = f"Weekly cap reached ({tests_7d}/{max_week} in {regime} regime); using prior-only."
    elif hours_since_last < min_spacing:
        allow = False
        reason = (
            f"Cooldown active ({hours_since_last:.1f}h < {min_spacing:.0f}h spacing "
            f"for {regime} regime); using prior-only."
        )
    elif slice_cost > max_slice:
        allow = False
        reason = (
            f"Slice cost ({slice_cost:.2f}%) exceeds {regime} cap ({max_slice:.2f}%); "
            f"shrink slice or use prior-only."
        )

    return {
        "allow": allow,
        "regime": regime,
        "reason": reason,
        "weekly_used_pct": round(used, 2),
        "projected_weekly_pct": round(projected, 2),
        "historical_avg_pct": round(hist_avg, 2),
        "tests_last_7d": tests_7d,
        "max_per_week": max_week,
        "hours_since_last": round(hours_since_last, 2) if recent_times else None,
        "min_spacing_hours": min_spacing,
        "max_slice_cost_pct": max_slice,
    }


# ---------------------------------------------------------------------------
# Statistically Honest Decision Rule
# ---------------------------------------------------------------------------
def evaluate_pair(
    trials: list[dict[str, Any]],
    approach_a: str,
    approach_b: str,
    purpose: str,
    prior_a: tuple[float, float] = (0.55, 3.0),
    prior_b: tuple[float, float] = (0.55, 3.0),
) -> dict[str, Any]:
    """Apply the Protocol 22 decision rule to all paired trials for (purpose, A, B)."""
    ordered_deltas: list[float] = []
    scores_a: list[float] = []
    scores_b: list[float] = []
    wins_a = wins_b = ties = 0
    consec_fail_a = consec_fail_b = 0
    max_consec_fail_a = max_consec_fail_b = 0

    for t in trials:
        if t.get("purpose") != purpose:
            continue
        va, vb = t.get("variant_a", {}), t.get("variant_b", {})
        ida, idb = va.get("approach_id"), vb.get("approach_id")
        if ida == approach_a and idb == approach_b:
            sa, sb = float(t["score_a"]), float(t["score_b"])
            a_ok = bool(va.get("hard_gate_passed", True))
            b_ok = bool(vb.get("hard_gate_passed", True))
        elif ida == approach_b and idb == approach_a:
            sa, sb = float(t["score_b"]), float(t["score_a"])
            a_ok = bool(vb.get("hard_gate_passed", True))
            b_ok = bool(va.get("hard_gate_passed", True))
        else:
            continue

        d = round(sa - sb, 4)
        ordered_deltas.append(d)
        scores_a.append(sa)
        scores_b.append(sb)
        if abs(d) < TIE_BAND:
            ties += 1
        elif d > 0:
            wins_a += 1
        else:
            wins_b += 1

        if not a_ok and b_ok:
            consec_fail_a += 1
            consec_fail_b = 0
        elif not b_ok and a_ok:
            consec_fail_b += 1
            consec_fail_a = 0
        else:
            consec_fail_a = consec_fail_b = 0
        max_consec_fail_a = max(max_consec_fail_a, consec_fail_a)
        max_consec_fail_b = max(max_consec_fail_b, consec_fail_b)

    n = len(ordered_deltas)
    blended_a = blend_with_prior(prior_a[0], prior_a[1], scores_a)
    blended_b = blend_with_prior(prior_b[0], prior_b[1], scores_b)

    if n == 0:
        prior_leader = approach_a if blended_a >= blended_b else approach_b
        return {
            "purpose": purpose,
            "approach_a": approach_a,
            "approach_b": approach_b,
            "n": 0,
            "decision": "prior_only",
            "leader": prior_leader,
            "stop_testing": False,
            "blended_a": blended_a,
            "blended_b": blended_b,
            "reason": "No paired trials yet; following starting prior.",
        }

    mean_d = statistics.mean(ordered_deltas)
    sd = statistics.stdev(ordered_deltas) if n >= 2 else 0.0
    se = sd / math.sqrt(n) if n >= 2 else float("inf")
    margin = t_crit_95(n - 1) * se if n >= 2 else float("inf")
    ci_low = mean_d - margin
    ci_high = mean_d + margin

    decision = "continue_testing"
    leader = approach_a if blended_a >= blended_b else approach_b
    stop_testing = False
    reason = f"Need more samples ({n}/{MIN_LOCAL_WINNER} minimum for winner)."

    if max_consec_fail_a >= CONSECUTIVE_GATE_FAIL_STOP:
        decision = "early_stop_safety"
        leader = approach_b
        stop_testing = True
        reason = f"{approach_a} failed hard gate {max_consec_fail_a} consecutive times."
    elif max_consec_fail_b >= CONSECUTIVE_GATE_FAIL_STOP:
        decision = "early_stop_safety"
        leader = approach_a
        stop_testing = True
        reason = f"{approach_b} failed hard gate {max_consec_fail_b} consecutive times."
    elif n >= MIN_LOCAL_WINNER and abs(mean_d) >= TIE_BAND and (ci_low > 0 or ci_high < 0):
        decision = "winner_declared"
        leader = approach_a if mean_d > 0 else approach_b
        stop_testing = True
        reason = (
            f"{leader} wins with mean delta {mean_d:+.3f} "
            f"(95% CI [{ci_low:+.3f}, {ci_high:+.3f}], n={n})."
        )
    elif n >= MIN_TIE_STOP and ci_low >= -TIE_BAND and ci_high <= TIE_BAND:
        decision = "practical_tie_stop"
        leader = "tie_keep_simpler"
        stop_testing = True
        reason = (
            f"95% CI [{ci_low:+.3f}, {ci_high:+.3f}] lies within tie band "
            f"[-{TIE_BAND}, +{TIE_BAND}] at n={n}; keep simpler/cheaper approach."
        )
    elif n >= MAX_TRIALS_PER_PAIR:
        decision = "max_cap_reached"
        leader = approach_a if blended_a >= blended_b else approach_b
        stop_testing = True
        reason = f"Reached max cap ({MAX_TRIALS_PER_PAIR} trials); keeping highest blended score."
    elif n >= MIN_LOCAL_LEAN:
        decision = "tentative_lean"
        leader = approach_a if blended_a >= blended_b else approach_b
        reason = (
            f"Tentative lean toward {leader} (mean delta {mean_d:+.3f}, n={n}); "
            f"continue until 95% CI settles."
        )

    return {
        "purpose": purpose,
        "approach_a": approach_a,
        "approach_b": approach_b,
        "n": n,
        "wins_a": wins_a,
        "wins_b": wins_b,
        "ties": ties,
        "mean_delta": round(mean_d, 4),
        "ci_95": [round(ci_low, 4), round(ci_high, 4)] if math.isfinite(margin) else None,
        "blended_a": blended_a,
        "blended_b": blended_b,
        "decision": decision,
        "leader": leader,
        "stop_testing": stop_testing,
        "reason": reason,
    }


# ---------------------------------------------------------------------------
# Annotations loader (consumes approach-annotations.jsonl)
# ---------------------------------------------------------------------------
def load_annotations(path: Path) -> tuple[list[dict[str, Any]], list[str]]:
    """Load and validate an approach-annotations.jsonl file."""
    entries: list[dict[str, Any]] = []
    errors: list[str] = []
    if not path.is_file():
        return entries, [f"Annotations file not found: {path}"]
    for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        s = line.strip()
        if not s:
            continue
        try:
            obj = json.loads(s)
        except json.JSONDecodeError as exc:
            errors.append(f"Line {lineno}: invalid JSON ({exc})")
            continue
        for req in ("approach_id", "title", "purpose", "evidence_tier", "status"):
            if not obj.get(req):
                errors.append(f"Line {lineno}: missing required field {req!r}")
        aid = str(obj.get("approach_id") or "")
        if aid and not _ID_RE.match(aid):
            errors.append(f"Line {lineno}: invalid approach_id {aid!r}")
        et = str(obj.get("evidence_tier") or "")
        if et and et not in EVIDENCE_PRIORS:
            errors.append(f"Line {lineno}: unknown evidence_tier {et!r}")
        # Fill default prior if absent
        if "prior" not in obj and et in EVIDENCE_PRIORS:
            obj["prior"] = compute_prior(
                et,
                author_tag=str(obj.get("author_weight_tag") or "default"),
                source_handle=str(obj.get("source_handle") or ""),
            )
        entries.append(obj)
    return entries, errors


def find_contrasting_pairs(annotations: list[dict[str, Any]]) -> list[dict[str, str]]:
    """Extract unique contrasting approach pairs sharing a purpose."""
    by_id = {a["approach_id"]: a for a in annotations if "approach_id" in a}
    seen: set[tuple[str, str, str]] = set()
    pairs: list[dict[str, str]] = []
    for a in annotations:
        aid = a.get("approach_id", "")
        purpose = a.get("purpose", "")
        for other_id in a.get("contrasting_with") or []:
            pair_key = (purpose, min(aid, other_id), max(aid, other_id))
            if pair_key in seen or aid == other_id:
                continue
            seen.add(pair_key)
            pairs.append({
                "purpose": purpose,
                "approach_a": pair_key[1],
                "approach_b": pair_key[2],
                "both_annotated": str(other_id in by_id).lower(),
            })
    return pairs


# ---------------------------------------------------------------------------
# Protocol 21 Field-Report Export (explicitly anonymized, local only)
# ---------------------------------------------------------------------------
def trial_to_field_report(
    trial: dict[str, Any],
    ontology_ids: set[str] | None = None,
) -> dict[str, Any]:
    """Convert one paired trial into a Protocol 21 field_report.py-compatible entry."""
    va = trial["variant_a"]
    vb = trial["variant_b"]
    winner = trial["winner"]
    if winner == vb["approach_id"]:
        win_v, lose_v = vb, va
        win_delta = -float(trial["delta_a_minus_b"])
    else:
        win_v, lose_v = va, vb
        win_delta = float(trial["delta_a_minus_b"])

    rid = win_v["approach_id"]
    alt = lose_v["approach_id"]
    if ontology_ids is not None:
        if rid not in ontology_ids:
            rid = PROTO22_FALLBACK_RESOURCE_ID if PROTO22_FALLBACK_RESOURCE_ID in ontology_ids else "proto_21_anonymized_field_reports"
        if alt not in ontology_ids:
            alt = ""

    tok = win_v.get("tokens_used")
    if tok is None:
        effort_tier = "medium"
        tokens_out: int | str = "unknown"
    else:
        tokens_out = int(tok)
        effort_tier = "light" if tok < 15000 else ("medium" if tok < 60000 else "heavy")

    note_raw = (
        f"Protocol 22 paired trial ({trial['purpose']}): "
        f"{win_v['approach_id']} vs {lose_v['approach_id']}, "
        f"winner={winner}, delta={win_delta:+.3f}, "
        f"creator_msgs={win_v['creator_messages_needed']} vs {lose_v['creator_messages_needed']}."
    )
    note = field_report.scrub_text(note_raw)["text"][:400]
    intent = field_report.scrub_text(f"approach_{trial['purpose']}")["text"][:120]

    return {
        "schema_version": field_report.SCHEMA_VERSION,
        "timestamp": trial["timestamp"],
        "resource_id": rid,
        "alternate_compared_against": alt,
        "design_intent": intent,
        "domain_id": trial["domain_id"],
        "engine": trial["engine"],
        "game_type": trial["game_type"],
        "model_family": trial["model_family"],
        "outcome": win_v["outcome"],
        "wall_clock_minutes": float(win_v["wall_clock_minutes"]),
        "retry_count": int(win_v["retry_count"]),
        "effort_tier": effort_tier,
        "tokens_used": tokens_out,
        "quality_score": max(1, min(5, int(round(float(win_v["quality_creativity_score"]))))),
        "would_pick_again": "yes" if winner != "tie" else "yes",
        "gotcha_note": note,
        "evaluation_feedback": "",
        "node_outcomes": [],
    }


def _read_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.is_file():
        return []
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            out.append(json.loads(line))
    return out


# ---------------------------------------------------------------------------
# Built-in Deterministic Self-Test
# ---------------------------------------------------------------------------
def run_self_test() -> int:
    # 0. Trust-but-verify: unproven consider_but_test idea stays available with low prior and can rise on real wins
    cbt = compute_prior("unverified_claim")
    assert cbt["score"] == 0.42 and cbt["strength"] == 1.5, f"Unexpected CBT prior: {cbt}"
    cbt_after = blend_with_prior(cbt["score"], cbt["strength"], [0.88] * 6)
    assert cbt_after > 0.75, f"Expected consider_but_test to rise on strong trials: {cbt_after}"

    # 1. Lauren Tan prior starts strongly favorable, and real trials overturn it
    lt = compute_prior("practitioner_case", source_handle="@poteto")
    assert lt["score"] == 0.78 and lt["strength"] == 5.0, f"Unexpected LT prior: {lt}"
    other = compute_prior("practitioner_case")
    assert lt["score"] > other["score"]
    # After 10 real trials where LT scores 0.45 and competitor scores 0.85, competitor wins
    lt_blend = blend_with_prior(lt["score"], lt["strength"], [0.45] * 10)
    ot_blend = blend_with_prior(other["score"], other["strength"], [0.85] * 10)
    assert ot_blend > lt_blend, f"Expected overturn after 10 trials: {ot_blend} vs {lt_blend}"

    # 2. Budget governor regimes, caps, cooldown, opt-out
    now = datetime(2026, 12, 30, 12, 0, tzinfo=timezone.utc)
    b_plent = evaluate_budget({"weekly_used_pct": 20, "hours_until_reset": 100, "historical_weekly_used_pct": [40, 45]}, [], now)
    assert b_plent["allow"] and b_plent["regime"] == "plentiful"
    b_tight = evaluate_budget({"weekly_used_pct": 80, "hours_until_reset": 40}, [], now)
    assert not b_tight["allow"] and b_tight["regime"] == "tight"
    b_over = evaluate_budget({"weekly_used_pct": 20, "hours_until_reset": 100, "recent_overage_weeks": 1}, [], now)
    assert not b_over["allow"] and b_over["regime"] == "tight"
    b_opt = evaluate_budget({"weekly_used_pct": 10, "hours_until_reset": 120, "opt_out": True}, [], now)
    assert not b_opt["allow"] and b_opt["regime"] == "opt_out"
    recent_1 = [{"timestamp": (now - timedelta(hours=5)).isoformat()}]
    b_cool = evaluate_budget({"weekly_used_pct": 20, "hours_until_reset": 100}, recent_1, now)
    assert not b_cool["allow"] and "Cooldown" in b_cool["reason"]
    recent_3 = [
        {"timestamp": (now - timedelta(days=5)).isoformat()},
        {"timestamp": (now - timedelta(days=3)).isoformat()},
        {"timestamp": (now - timedelta(days=2)).isoformat()},
    ]
    b_cap = evaluate_budget({"weekly_used_pct": 20, "hours_until_reset": 100}, recent_3, now)
    assert not b_cap["allow"] and "Weekly cap" in b_cap["reason"]

    # 3. Hard gate prevents failing variant from winning on speed/tokens
    raw_gate = {
        "purpose": "visual_polish",
        "domain_id": "D08",
        "engine": "roblox",
        "game_type": "rpg_adventure",
        "model_family": "grok-4.x",
        "slice_scope": "one lighting layer",
        "variant_a": {
            "approach_id": "layered_polish",
            "outcome": "success",
            "checks_passed": 4,
            "checks_total": 4,
            "hard_gate_passed": True,
            "quality_creativity_score": 4.0,
            "tokens_used": 25000,
            "wall_clock_minutes": 3.0,
            "retry_count": 0,
            "creator_messages_needed": 0,
        },
        "variant_b": {
            "approach_id": "one_shot_polish",
            "outcome": "success",
            "checks_passed": 3,
            "checks_total": 4,
            "hard_gate_passed": False,
            "quality_creativity_score": 5.0,
            "tokens_used": 5000,
            "wall_clock_minutes": 1.0,
            "retry_count": 0,
            "creator_messages_needed": 0,
        },
    }
    rec, errs = score_paired_trial(raw_gate)
    assert not errs and rec is not None
    assert rec["winner"] == "layered_polish", f"Hard gate violated: {rec}"

    # 4. Decision rule: winner after 5 consistent trials; practical tie stop after 12 ties
    win_trials = [rec] * 5
    dec_win = evaluate_pair(win_trials, "layered_polish", "one_shot_polish", "visual_polish")
    assert dec_win["decision"] in ("winner_declared", "early_stop_safety") and dec_win["leader"] == "layered_polish"

    tie_rec = dict(rec)
    tie_rec["variant_b"] = dict(rec["variant_b"], hard_gate_passed=True)
    tie_rec["score_a"] = 0.72
    tie_rec["score_b"] = 0.71
    tie_rec["delta_a_minus_b"] = 0.01
    tie_rec["winner"] = "tie"
    dec_tie = evaluate_pair([tie_rec] * 12, "layered_polish", "one_shot_polish", "visual_polish")
    assert dec_tie["decision"] == "practical_tie_stop" and dec_tie["stop_testing"]

    # 5. Protocol 21 export scrubs and maps cleanly
    exp = trial_to_field_report(rec)
    assert exp["schema_version"] == field_report.SCHEMA_VERSION
    assert exp["design_intent"] == "approach_visual_polish"
    assert exp["outcome"] == "success"

    print("approach_compare.py self-test: ALL CHECKS PASSED")
    return 0


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Protocol 22 competing-approach comparison tool.")
    sub = p.add_subparsers(dest="cmd", required=True)

    pr = sub.add_parser("prior", help="Compute starting prior from evidence tier and author tag")
    pr.add_argument("--evidence-tier", required=True, choices=list(EVIDENCE_PRIORS))
    pr.add_argument("--author-tag", default="default")
    pr.add_argument("--source-handle", default="")

    bg = sub.add_parser("budget", help="Run the usage-aware budget governor")
    bg.add_argument("--snapshot", required=True, help="Path to usage_snapshot JSON file")
    bg.add_argument("--log", default=str(DEFAULT_TRIAL_LOG))

    la = sub.add_parser("load-annotations", help="Validate and summarize approach-annotations.jsonl")
    la.add_argument("--file", required=True, help="Path to approach-annotations.jsonl")

    rc = sub.add_parser("record", help="Score and append a paired trial to the local JSONL log")
    rc.add_argument("--trial", required=True, help="Path to raw trial JSON file")
    rc.add_argument("--log", default=str(DEFAULT_TRIAL_LOG))

    dc = sub.add_parser("decide", help="Apply the decision rule to logged paired trials")
    dc.add_argument("--log", default=str(DEFAULT_TRIAL_LOG))
    dc.add_argument("--purpose", help="Optional filter by purpose")

    ex = sub.add_parser("export-field-report", help="Export anonymized trials to Protocol 21 JSONL")
    ex.add_argument("--log", default=str(DEFAULT_TRIAL_LOG))
    ex.add_argument("--out", default=str(DEFAULT_EXPORT_LOG))
    ex.add_argument("--ontology", help="Optional ontology.json path for node ID mapping")

    sub.add_parser("self-test", help="Run built-in deterministic tests")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.cmd == "self-test":
        return run_self_test()
    if args.cmd == "prior":
        print(json.dumps(compute_prior(args.evidence_tier, args.author_tag, args.source_handle), indent=2))
        return 0
    if args.cmd == "budget":
        snap = json.loads(Path(args.snapshot).read_text(encoding="utf-8"))
        hist = _read_jsonl(Path(args.log))
        res = evaluate_budget(snap, hist)
        print(json.dumps(res, indent=2))
        return 0 if res["allow"] else 2
    if args.cmd == "load-annotations":
        entries, errs = load_annotations(Path(args.file))
        pairs = find_contrasting_pairs(entries)
        print(json.dumps({"count": len(entries), "errors": errs, "contrasting_pairs": pairs}, indent=2))
        return 1 if errs else 0
    if args.cmd == "record":
        raw = json.loads(Path(args.trial).read_text(encoding="utf-8"))
        rec, errs = score_paired_trial(raw)
        if errs or rec is None:
            print(json.dumps({"errors": errs}, indent=2), file=sys.stderr)
            return 1
        out_path = Path(args.log)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        with out_path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(rec, sort_keys=True) + "\n")
        print(json.dumps(rec, indent=2))
        return 0
    if args.cmd == "decide":
        trials = _read_jsonl(Path(args.log))
        pairs: set[tuple[str, str, str]] = set()
        for t in trials:
            if args.purpose and t.get("purpose") != args.purpose:
                continue
            a = t["variant_a"]["approach_id"]
            b = t["variant_b"]["approach_id"]
            pairs.add((t["purpose"], min(a, b), max(a, b)))
        results = [evaluate_pair(trials, a, b, purp) for purp, a, b in sorted(pairs)]
        print(json.dumps(results, indent=2))
        return 0
    if args.cmd == "export-field-report":
        trials = _read_jsonl(Path(args.log))
        ont_ids: set[str] | None = None
        if args.ontology:
            ont = json.loads(Path(args.ontology).read_text(encoding="utf-8"))
            ont_ids = {n["id"] for n in ont.get("nodes", []) if "id" in n}
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        exported = [trial_to_field_report(t, ont_ids) for t in trials]
        with out_path.open("w", encoding="utf-8") as fh:
            for e in exported:
                fh.write(json.dumps(e, sort_keys=True) + "\n")
        print(json.dumps({"exported": len(exported), "out": str(out_path)}, indent=2))
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
