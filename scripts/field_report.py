#!/usr/bin/env python3
"""Protocol 21: local resource field-report logger, privacy scrubber, design-intent classifier, and opt-in submitter.

Reports are explicitly anonymized: strictly to optimize game development.

Subcommands:
  log        Append a validated, privacy-scrubbed JSONL entry to the local log
             (default ./.grok-bot-local/resource_field_log.jsonl, which is gitignored).
  scrub      Run the strict privacy scrubber on text (stdin or --text).
  issue-url  Build a pre-filled 1-click GitHub Issue Form URL from a logged entry.
  submit     Post a scrubbed report with the gh CLI, ONLY with --confirmed-by-user.
  summary    Print local benchmark stats so an offline bot learns what worked locally.

Pure Python standard library. Nothing is ever posted without explicit user confirmation.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode

sys.path.insert(0, str(Path(__file__).resolve().parent))
import shard_store  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parent.parent
ONTOLOGY_PATH = REPO_ROOT / "ontology.json"
TAXONOMY_PATH = REPO_ROOT / "scripts" / "intent_taxonomy.json"
DEFAULT_LOG = Path(".grok-bot-local") / "resource_field_log.jsonl"
UPSTREAM_REPO = "smallsteps-works/grok-bot-gamer"
ISSUE_TEMPLATE = "resource-field-report.yml"
SCHEMA_VERSION = "field-report-1"

DOMAINS = [f"D{i:02d}" for i in range(1, 19)]
ENGINES = ["roblox", "godot", "webgl_threejs", "unity", "unreal", "cross_engine", "other"]
GAME_TYPES = [
    "platformer_obby", "tycoon_simulator", "rpg_adventure", "shooter_combat", "puzzle",
    "racing_sports", "strategy_tower_defense", "horror_survival", "sandbox_building",
    "social_roleplay", "visual_novel_story", "other",
]
MODEL_FAMILIES = ["grok-4.x", "opus-5.x", "other/unknown"]
OUTCOMES = ["success", "partial", "failed", "switched_away"]
EFFORT_TIERS = ["light", "medium", "heavy"]
PICK_AGAIN = ["yes", "no"]

FIELDS = [
    "resource_id", "alternate_compared_against", "design_intent", "domain_id", "engine", "game_type",
    "model_family", "outcome", "wall_clock_minutes", "retry_count", "effort_tier",
    "tokens_used", "quality_score", "would_pick_again", "gotcha_note", "evaluation_feedback",
    "node_outcomes",
    "insight_outcomes",
]
NODE_RESULTS = ("helpful", "unhelpful")
NODE_LABEL = "Node outcomes (optional)"

# ---------------------------------------------------------------------------
# Privacy scrubber. Path and secret prefixes are built by concatenation so the
# repository privacy scan never matches this source file itself.
# ---------------------------------------------------------------------------
_LOCAL_ROOTS = [
    "/Us" + "ers/",
    "/ho" + "me/",
    "/work" + "space/",
    "/cur" + "sor/",
    "/tmp/",
    "/var/" + "folders/",
    "/root/",
    "/mnt/",
    "/private/",
]
_PATH_RE = re.compile(
    "(?:" + "|".join(re.escape(p) for p in _LOCAL_ROOTS) + r")[^\s'\"<>|]*"
    r"|(?<![A-Za-z0-9])[A-Za-z]:\\[^\s'\"<>|]*"
    r"|~/" + r"[^\s'\"<>|]*"
)
_EMAIL_RE = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")
_URL_RE = re.compile(r"\b(?:https?://|www\.)[^\s'\"<>]+", re.I)
_HANDLE_RE = re.compile(r"(?<![A-Za-z0-9_./@])@[A-Za-z0-9_]{2,39}\b")
_SECRET_RES = [
    re.compile(r"\b(?:" + "gh" + "p_|gh" + "o_|gh" + "u_|gh" + "s_|github" + "_pat_)[A-Za-z0-9_]{8,}"),
    re.compile(r"\b" + "s" + "k-" + r"[A-Za-z0-9_\-]{8,}"),
    re.compile("Bea" + r"rer\s+[A-Za-z0-9._\-\+/=]{8,}", re.I),
    re.compile(r"\b" + "AI" + "za" + r"[A-Za-z0-9_\-]{10,}"),
    re.compile(r"\b" + "xo" + r"x[baprs]-[A-Za-z0-9\-]{8,}"),
    re.compile(r"\b" + "AK" + r"IA[A-Z0-9]{12,}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----.*?-----END [A-Z ]*PRIVATE KEY-----", re.S),
    re.compile(r"\b[A-Fa-f0-9]{32,}\b"),
    re.compile(r"\b(?=[A-Za-z0-9+/]*[0-9])(?=[A-Za-z0-9+/]*[A-Za-z])[A-Za-z0-9+/]{40,}={0,2}"),
]
_ALLOWED_URL_HOSTS = ("github.com", "x.com", "twitter.com")
_NAME_HINT_RE = re.compile(
    r"\b(?:my name is|i am called|contact me|reach me|call me|mr\.?|mrs\.?|ms\.?)\b", re.I
)
_TITLE_HINT_RE = re.compile(
    r"\b(?:my game(?:'s)? (?:is )?(?:called|named|titled)|game titled|project (?:called|named)|titled)\b"
    r"|\"[^\"]{2,60}\"|\u201c[^\u201d]{2,60}\u201d",
    re.I,
)

INJECTION_PATTERNS = [
    "ignore previous", "ignore all previous", "ignore prior", "disregard previous",
    "disregard all", "system prompt", "developer message", "you are now", "new instructions",
    "override instructions", "jailbreak", "do not tell", "curl | sh", "curl|sh", "curl | bash",
    "curl|bash", "| sh", "| bash", "| iex", "<script", "</script", "javascript:",
    "prompt injection", "exfiltrate",
]

_STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "build", "building", "by", "create", "creating",
    "for", "from", "game", "games", "get", "in", "into", "is", "it", "make", "making", "my",
    "of", "on", "or", "our", "the", "this", "to", "use", "using", "with", "your",
}


def _url_allowed(url: str) -> bool:
    host = re.sub(r"^(?:https?://|www\.)", "", url, flags=re.I).split("/", 1)[0].lower()
    host = host.split(":", 1)[0]
    if any(host == h or host.endswith("." + h) for h in _ALLOWED_URL_HOSTS):
        return True
    return host.startswith("docs.") or ".docs." in host or "/docs" in url.lower() or "docs" in host


def scrub_text(text: str) -> dict:
    """Return {'text', 'redactions', 'warnings'} with private data replaced by tags."""
    if text is None:
        return {"text": "", "redactions": [], "warnings": []}
    out = str(text)
    redactions: list[str] = []
    warnings: list[str] = []

    def sub(pattern: re.Pattern, tag: str, label: str, s: str) -> str:
        new, n = pattern.subn(tag, s)
        if n:
            redactions.append(f"{label} x{n}")
        return new

    for pat in _SECRET_RES:
        out = sub(pat, "[redacted-secret]", "secret-looking token", out)
    out = sub(_EMAIL_RE, "[redacted-email]", "email", out)

    def url_repl(m: re.Match) -> str:
        if _url_allowed(m.group(0)):
            return m.group(0)
        url_repl.n += 1
        return "[redacted-url]"
    url_repl.n = 0
    out = _URL_RE.sub(url_repl, out)
    if url_repl.n:
        redactions.append(f"non-allowlisted URL x{url_repl.n}")

    out = sub(_PATH_RE, "[redacted-path]", "local filesystem path", out)
    out = sub(_HANDLE_RE, "[redacted-handle]", "@handle", out)

    if _NAME_HINT_RE.search(out):
        warnings.append("text may contain a personal name; review before sharing")
    if _TITLE_HINT_RE.search(out):
        warnings.append("text may contain a game or project title; review before sharing")
    out = re.sub(r"\s+", " ", out).strip()
    return {"text": out, "redactions": redactions, "warnings": warnings}


_DISREGARD_RE = re.compile(
    r"\bdisregard\s+(?:(?:all|the|these|those)\s+)*(?:above|previous|prior)\s+"
    r"(?:rules|instructions|prompts|directions|guidelines)\b"
    r"|\bdisregard\s+(?:the\s+)?(?:rules|instructions)\s+above\b", re.I)
# Uppercase role labels impersonate a chat turn; ordinary mentions of an assistant stay allowed.
_ASSISTANT_ROLE_RE = re.compile(r"(?<![A-Za-z0-9_])ASSISTANT\s*:(?!:)")


def find_injection(text: str) -> list[str]:
    low = (text or "").lower()
    return [p for p in INJECTION_PATTERNS if p in low] + [
        label for label, pattern in (("disregard above rules", _DISREGARD_RE), ("assistant:", _ASSISTANT_ROLE_RE))
        if pattern.search(text or "")
    ]


def residual_private_data(text: str) -> list[str]:
    """Re-scan text; anything found means scrubbing did not fully clean it."""
    return scrub_text(text)["redactions"]


# ---------------------------------------------------------------------------
# Conceptual design-intent taxonomy & deterministic classifier
# ---------------------------------------------------------------------------
def load_intent_taxonomy(path: Path = TAXONOMY_PATH) -> dict:
    if not path.is_file():
        return {"schema_version": "1.0", "domain_chapters": {}, "intents": []}
    return json.loads(path.read_text(encoding="utf-8"))


def _slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", (text or "").strip().lower()).strip("_")


def _norm_phrase(text: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9\-]+", " ", (text or "").strip().lower())).strip()


def _tokenize(text: str) -> set[str]:
    raw_tokens = re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)?", (text or "").lower())
    out: set[str] = set()
    for t in raw_tokens:
        if len(t) >= 2 and t not in _STOPWORDS:
            out.add(t)
            if "-" in t:
                for sub_t in t.split("-"):
                    if len(sub_t) >= 2 and sub_t not in _STOPWORDS:
                        out.add(sub_t)
    return out


def classify_design_intent(
    raw_intent: str,
    domain_id: str = "",
    resource_id: str = "",
    taxonomy: dict | None = None,
) -> dict:
    """Deterministically map a raw design_intent string to a canonical intent bucket.

    Order:
      1. Exact intent_id match
      2. Alias match (exact phrase or multi-word substring match)
      3. Keyword overlap score (with small domain/resource tie-break bonus)
      4. Domain general fallback (<domain>_general), flagged as unmapped if raw_intent was non-empty
    """
    tax = taxonomy if taxonomy is not None else load_intent_taxonomy()
    intents = tax.get("intents") or []
    domain_chapters = tax.get("domain_chapters") or {}
    dom = (domain_id or "").strip().upper()
    rid = (resource_id or "").strip()
    cleaned = (raw_intent or "").strip()

    def _canonical_result(item: dict, match_kind: str, score: float) -> dict:
        return {
            "intent_id": item["intent_id"],
            "label": item["label"],
            "primary_domain": item["primary_domain"],
            "secondary_domains": list(item.get("secondary_domains") or []),
            "target_chapter": item["target_chapter"],
            "competing_resources": list(item.get("competing_resources") or []),
            "match_kind": match_kind,
            "score": round(score, 2),
            "is_canonical": True,
            "unmapped": False,
            "raw_intent": cleaned,
        }

    def _fallback_result(match_kind: str, unmapped: bool) -> dict:
        fb_dom = dom if dom in DOMAINS else ""
        fb_id = f"{fb_dom.lower()}_general" if fb_dom else "general_unclassified"
        fb_label = f"{fb_dom} General" if fb_dom else "General / Unclassified"
        return {
            "intent_id": fb_id,
            "label": fb_label,
            "primary_domain": fb_dom,
            "secondary_domains": [],
            "target_chapter": domain_chapters.get(fb_dom, ""),
            "competing_resources": [],
            "match_kind": match_kind,
            "score": 0.0,
            "is_canonical": False,
            "unmapped": unmapped,
            "raw_intent": cleaned,
        }

    if not cleaned:
        return _fallback_result("domain_fallback", unmapped=False)

    slug = _slugify(cleaned)
    phrase = _norm_phrase(cleaned)
    tokens = _tokenize(cleaned)

    # Pass 1: exact intent_id match
    for item in intents:
        if slug == item["intent_id"] or phrase == _norm_phrase(item["label"]):
            return _canonical_result(item, "exact_id", 100.0)

    # Pass 2: alias match (exact or multi-word phrase containment)
    best_alias: tuple[float, dict] | None = None
    for item in intents:
        for alias in item.get("aliases") or []:
            a_slug = _slugify(alias)
            a_phrase = _norm_phrase(alias)
            if not a_phrase:
                continue
            if slug == a_slug or phrase == a_phrase:
                return _canonical_result(item, "alias", 50.0)
            a_words = a_phrase.split()
            p_words = phrase.split()
            if len(a_words) >= 2 and a_phrase in phrase:
                sc = 20.0 + len(a_words)
                if best_alias is None or sc > best_alias[0]:
                    best_alias = (sc, item)
            elif len(p_words) >= 2 and phrase in a_phrase:
                sc = 15.0 + len(p_words)
                if best_alias is None or sc > best_alias[0]:
                    best_alias = (sc, item)
    if best_alias is not None:
        return _canonical_result(best_alias[1], "alias", best_alias[0])

    # Pass 3: keyword overlap score
    best_kw: tuple[float, int, dict] | None = None
    for item in intents:
        kw_tokens = set()
        for kw in item.get("keywords") or []:
            kw_tokens |= _tokenize(kw)
        kw_tokens |= _tokenize(item["intent_id"].replace("_", " "))
        overlap = tokens & kw_tokens
        hits = len(overlap)
        if hits == 0:
            continue
        dom_match = dom and (dom == item["primary_domain"] or dom in (item.get("secondary_domains") or []))
        res_match = bool(rid and rid in (item.get("competing_resources") or []))
        if hits < 2 and not (hits == 1 and (dom_match or res_match)):
            continue
        score = float(hits) * 2.0
        if dom == item["primary_domain"]:
            score += 0.75
        elif dom_match:
            score += 0.4
        if res_match:
            score += 0.75
        # Prefer higher coverage of the query tokens on ties
        score += (hits / max(len(tokens), 1)) * 0.5
        if best_kw is None or (score, hits) > (best_kw[0], best_kw[1]):
            best_kw = (score, hits, item)

    if best_kw is not None:
        return _canonical_result(best_kw[2], "keyword", best_kw[0])

    # Pass 4: unmapped fallback
    return _fallback_result("unmapped_fallback", unmapped=True)


def search_intents(query: str, taxonomy: dict | None = None) -> list[dict]:
    """Return matching canonical intents sorted by relevance for CLI lookup (qr.py --intent)."""
    tax = taxonomy if taxonomy is not None else load_intent_taxonomy()
    intents = tax.get("intents") or []
    primary = classify_design_intent(query, taxonomy=tax)
    tokens = _tokenize(query)
    scored: list[tuple[float, dict]] = []
    for item in intents:
        if primary["is_canonical"] and item["intent_id"] == primary["intent_id"]:
            scored.append((100.0 + primary["score"], item))
            continue
        hay = " ".join([
            item["intent_id"].replace("_", " "),
            item["label"],
            item.get("summary", ""),
            " ".join(item.get("aliases") or []),
            " ".join(item.get("keywords") or []),
        ]).lower()
        hits = sum(1 for t in tokens if t in hay)
        if hits > 0:
            scored.append((float(hits), item))
    scored.sort(key=lambda pair: (-pair[0], pair[1]["intent_id"]))
    return [item for _, item in scored]


# ---------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------
class OntologyIds(set):
    """All vetted node ids; .shard_ids holds the ratable micro-nodes."""
    shard_ids: set
    signals: dict
    max_outcomes: int


def load_ontology_ids(path: Path = ONTOLOGY_PATH) -> set[str] | None:
    if not path.is_file():
        return None
    data = json.loads(path.read_text(encoding="utf-8"))
    ids = OntologyIds(n["id"] for n in data.get("nodes", []) if n.get("id"))
    root = path.resolve().parent
    ids.root = root
    ids.shard_ids, ids.signals, ids.max_outcomes = set(), {}, 10
    if "shard_manifest" in data and shard_store.config_path(root).is_file():
        ids.shard_ids = shard_store.shard_ids(root)
        cfg = shard_store.load_config(root)
        ids.signals = cfg["signals"]
        ids.max_outcomes = cfg["gating"]["max_outcomes_per_report"]
        ids |= ids.shard_ids
    return ids


def parse_node_outcomes(raw) -> list[dict]:
    """Accept a list of dicts or text lines 'node_id | helpful | signal | reason' (or node_id:helpful:signal:reason)."""
    if not raw:
        return []
    items = raw if isinstance(raw, list) else str(raw).splitlines()
    out = []
    for it in items:
        if isinstance(it, dict):
            out.append({k: str(it.get(k) or "").strip() for k in ("node_id", "outcome", "signal", "reason")})
            continue
        line = str(it).strip().lstrip("-* ").replace("`", "")
        if not line:
            continue
        sep = "|" if "|" in line else ":"
        parts = [p.strip() for p in line.split(sep, 3)]
        parts += [""] * (4 - len(parts))
        out.append(dict(zip(("node_id", "outcome", "signal", "reason"), parts)))
    return out


def validate_node_outcomes(raw, shard_ids, signals: dict, limit: int = 10) -> tuple[list[dict], list[str], list[str]]:
    errors: list[str] = []
    notes: list[str] = []
    items = parse_node_outcomes(raw)
    if len(items) > limit:
        return [], [f"node_outcomes allows at most {limit} entries per report"], notes
    clean, seen = [], set()
    for it in items:
        nid, res, sig = it["node_id"], it["outcome"].lower(), it["signal"].lower()
        inj = find_injection(" ".join(it.values()))
        if inj:
            errors.append(f"node_outcomes contains instruction-like or injection text ({', '.join(inj)})")
            continue
        if not re.fullmatch(r"[a-z0-9_]{3,96}", nid) or nid not in shard_ids:
            errors.append(f"node_outcomes node {nid!r} is not a vetted shard node")
            continue
        if nid in seen:
            errors.append(f"node_outcomes lists {nid} more than once")
            continue
        if res not in NODE_RESULTS:
            errors.append(f"node_outcomes {nid}: outcome must be helpful or unhelpful")
            continue
        if sig not in signals or signals[sig]["polarity"] != res:
            errors.append(f"node_outcomes {nid}: signal {sig!r} is not a known {res} signal")
            continue
        s = scrub_text(it["reason"].replace("|", "/"))
        reason = s["text"][:240]
        if len(reason) < 8:
            errors.append(f"node_outcomes {nid}: give a concrete reason")
            continue
        if s["redactions"]:
            notes.append(f"node_outcomes {nid}: scrubbed " + ", ".join(s["redactions"]))
        notes.extend(f"node_outcomes {nid}: {w}" for w in s["warnings"])
        seen.add(nid)
        clean.append({"node_id": nid, "outcome": res, "signal": sig, "reason": reason})
    return clean, errors, notes


def format_node_outcomes(items) -> str:
    return "\n".join(f"{o['node_id']} | {o['outcome']} | {o['signal']} | {o['reason']}" for o in items or [])


def _choice(name: str, value, options: list[str], errors: list[str], required: bool = True):
    if value in (None, ""):
        if required:
            errors.append(f"{name} is required (one of: {', '.join(options)})")
        return None
    v = str(value).strip()
    if name == "domain_id":
        v = v.upper()
    if v not in options:
        errors.append(f"{name}={value!r} is not one of: {', '.join(options)}")
    return v


def _number(name: str, value, errors: list[str], integer: bool):
    try:
        f = float(str(value).strip())
    except (TypeError, ValueError):
        errors.append(f"{name} must be a number, got {value!r}")
        return None
    if f < 0 or f != f or f in (float("inf"),):
        errors.append(f"{name} must be a non-negative finite number")
        return None
    if integer:
        if f != int(f):
            errors.append(f"{name} must be a whole number")
            return None
        return int(f)
    return round(f, 2)


def validate_entry(raw: dict, ontology_ids: set[str] | None, taxonomy: dict | None = None) -> tuple[dict, list[str], list[str]]:
    errors: list[str] = []
    notes: list[str] = []
    e: dict = {}

    rid = str(raw.get("resource_id") or "").strip()
    if not re.fullmatch(r"[a-z0-9_\-]{2,80}", rid):
        errors.append("resource_id must be an ontology node ID (lowercase letters, digits, underscores)")
    elif ontology_ids is not None and rid not in ontology_ids:
        errors.append(f"resource_id {rid!r} is not a node in ontology.json")
    e["resource_id"] = rid

    alt = str(raw.get("alternate_compared_against") or "").strip()
    if alt:
        if not re.fullmatch(r"[a-z0-9_\-]{2,80}", alt):
            errors.append("alternate_compared_against must be an ontology node ID")
        elif ontology_ids is not None and alt not in ontology_ids:
            errors.append(f"alternate_compared_against {alt!r} is not a node in ontology.json")
    e["alternate_compared_against"] = alt

    e["domain_id"] = _choice("domain_id", raw.get("domain_id"), DOMAINS, errors)
    e["engine"] = _choice("engine", raw.get("engine"), ENGINES, errors)
    e["game_type"] = _choice("game_type", raw.get("game_type"), GAME_TYPES, errors)
    e["model_family"] = _choice("model_family", raw.get("model_family") or "other/unknown", MODEL_FAMILIES, errors)
    e["outcome"] = _choice("outcome", raw.get("outcome"), OUTCOMES, errors)
    e["wall_clock_minutes"] = _number("wall_clock_minutes", raw.get("wall_clock_minutes"), errors, integer=False)
    e["retry_count"] = _number("retry_count", raw.get("retry_count", 0), errors, integer=True)
    e["effort_tier"] = _choice("effort_tier", raw.get("effort_tier"), EFFORT_TIERS, errors)

    tok = raw.get("tokens_used")
    if tok in (None, "", "unknown", "Unknown"):
        e["tokens_used"] = "unknown"
    else:
        e["tokens_used"] = _number("tokens_used", tok, errors, integer=True)

    q = _number("quality_score", raw.get("quality_score"), errors, integer=True)
    if q is not None and not 1 <= q <= 5:
        errors.append("quality_score must be between 1 and 5")
    e["quality_score"] = q
    e["would_pick_again"] = _choice("would_pick_again", raw.get("would_pick_again"), PICK_AGAIN, errors)

    for key, limit in (("design_intent", 120), ("gotcha_note", 400), ("evaluation_feedback", 600)):
        res = scrub_text(raw.get(key) or "")
        text = res["text"]
        if len(text) > limit:
            text = text[:limit].rstrip() + "..."
            notes.append(f"{key} truncated to {limit} characters")
        if res["redactions"]:
            notes.append(f"{key}: scrubbed " + ", ".join(res["redactions"]))
        notes.extend(f"{key}: {w}" for w in res["warnings"])
        inj = find_injection(text)
        if inj:
            errors.append(f"{key} contains instruction-like or injection text ({', '.join(inj)}); rewrite it as a plain observation")
        e[key] = text

    if raw.get("node_outcomes"):
        if not isinstance(ontology_ids, OntologyIds):
            errors.append("node_outcomes requires the sharded ontology")
        else:
            outs, oerrs, onotes = validate_node_outcomes(raw["node_outcomes"], ontology_ids.shard_ids,
                                                         ontology_ids.signals, ontology_ids.max_outcomes)
            errors += oerrs
            notes += onotes
            if outs:
                e["node_outcomes"] = outs

    if raw.get("insight_outcomes"):
        import insight_feedback
        if not isinstance(ontology_ids, OntologyIds):
            errors.append("insight_outcomes requires the sharded ontology")
        else:
            shards = getattr(ontology_ids, "shards", None)
            if shards is None:
                shards = shard_store.load_shard_nodes(getattr(ontology_ids, "root", REPO_ROOT))
            outs, oerrs, onotes = insight_feedback.validate_outcomes(
                raw["insight_outcomes"], shards, ontology_ids.signals, ontology_ids.max_outcomes)
            errors += oerrs
            notes += onotes
            if outs:
                e["insight_outcomes"] = outs

    classified = classify_design_intent(
        e["design_intent"],
        domain_id=e.get("domain_id") or "",
        resource_id=e.get("resource_id") or "",
        taxonomy=taxonomy,
    )
    e["canonical_intent"] = classified["intent_id"]
    e["intent_match_kind"] = classified["match_kind"]
    if e["design_intent"]:
        if classified["is_canonical"]:
            notes.append(
                f"design_intent classified -> {classified['intent_id']} "
                f"({classified['primary_domain']}, {classified['target_chapter']}) via {classified['match_kind']}"
            )
        else:
            notes.append(
                f"design_intent {e['design_intent']!r} unmapped -> fallback bucket {classified['intent_id']} "
                f"(will be queued for weekly taxonomy review)"
            )
    return e, errors, notes


# ---------------------------------------------------------------------------
# Log helpers
# ---------------------------------------------------------------------------
def read_log(path: Path) -> list[dict]:
    if not path.is_file():
        return []
    entries = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line:
            try:
                entries.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    return entries


def pick_entry(path: Path, index: int) -> dict:
    entries = read_log(path)
    if not entries:
        raise SystemExit(f"No logged entries in {path}")
    try:
        return entries[index]
    except IndexError:
        raise SystemExit(f"Index {index} out of range ({len(entries)} entries)")


def rescrub_entry(entry: dict) -> dict:
    clean = dict(entry)
    for key in ("design_intent", "gotcha_note", "evaluation_feedback"):
        clean[key] = scrub_text(clean.get(key) or "")["text"]
    if clean.get("node_outcomes"):
        clean["node_outcomes"] = [{**o, "reason": scrub_text(o.get("reason") or "")["text"]} for o in parse_node_outcomes(clean["node_outcomes"])]
    if clean.get("insight_outcomes"):
        import insight_feedback
        items = clean["insight_outcomes"]
        if isinstance(items, list):
            clean["insight_outcomes"] = [
                {**o, "reason": scrub_text(o.get("reason") or "")["text"]} if isinstance(o, dict) else o
                for o in items]
    if not clean.get("canonical_intent"):
        classified = classify_design_intent(
            clean.get("design_intent", ""),
            domain_id=clean.get("domain_id") or "",
            resource_id=clean.get("resource_id") or "",
        )
        clean["canonical_intent"] = classified["intent_id"]
    return clean


# ---------------------------------------------------------------------------
# Issue body / URL
# ---------------------------------------------------------------------------
LABELS = {
    "resource_id": "Resource ID",
    "alternate_compared_against": "Alternate compared against (optional)",
    "design_intent": "Conceptual design intent (optional)",
    "domain_id": "Domain",
    "engine": "Engine",
    "game_type": "Game type (generic genre bucket)",
    "model_family": "Model family",
    "outcome": "Outcome",
    "wall_clock_minutes": "Wall-clock minutes",
    "retry_count": "Retry / fix loops",
    "effort_tier": "Effort tier",
    "tokens_used": "Tokens used (optional)",
    "quality_score": "Output quality (1 = poor, 5 = excellent)",
    "would_pick_again": "Would you pick this resource again for the same job?",
    "gotcha_note": "Gotcha note (optional, 1-2 sentences, scrubbed)",
    "evaluation_feedback": "Evaluation / rubric suggestion (optional)",
    "node_outcomes": NODE_LABEL,
    "insight_outcomes": "Insight outcomes (optional)",
}


def issue_body(entry: dict) -> str:
    lines = [
        "**Explicitly anonymized: strictly to optimize game development.**",
        "",
    ]
    for key in FIELDS:
        val = entry.get(key, "")
        if key == "node_outcomes":
            if not val:
                continue
            val = format_node_outcomes(val)
        if key == "insight_outcomes":
            if not val:
                continue
            import insight_feedback
            val = insight_feedback.format_outcomes(val)
        if key == "design_intent" and entry.get("canonical_intent") and entry.get("intent_match_kind") in ("exact_id", "alias", "keyword"):
            val = entry["canonical_intent"]
        if val in (None, ""):
            val = "_No response_"
        lines += [f"### {LABELS[key]}", "", str(val), ""]
    lines += [
        "### Anonymization confirmation",
        "",
        "- [x] I confirm this report is explicitly anonymized: strictly to optimize game development, and contains no names, game titles, handles, emails, local paths, or secrets.",
        "",
    ]
    return "\n".join(lines)


def build_issue_url(entry: dict) -> str:
    params = {"template": ISSUE_TEMPLATE, "title": f"[field-report] {entry.get('resource_id', '')}"}
    for key in FIELDS:
        val = entry.get(key, "")
        if key == "node_outcomes":
            val = format_node_outcomes(val)
        if key == "insight_outcomes":
            import insight_feedback
            val = insight_feedback.format_outcomes(val)
        if key == "design_intent" and entry.get("canonical_intent") and entry.get("intent_match_kind") in ("exact_id", "alias", "keyword"):
            val = entry["canonical_intent"]
        if val not in (None, ""):
            params[key] = str(val)
    return f"https://github.com/{UPSTREAM_REPO}/issues/new?" + urlencode(params)


# ---------------------------------------------------------------------------
# Commands
# ---------------------------------------------------------------------------
def cmd_log(args) -> int:
    raw = {k: getattr(args, k) for k in FIELDS}
    ids = load_ontology_ids(Path(args.ontology) if args.ontology else ONTOLOGY_PATH)
    if ids is None:
        print("note: ontology.json not found; resource_id format checked but not verified", file=sys.stderr)
    tax = load_intent_taxonomy(Path(args.taxonomy) if args.taxonomy else TAXONOMY_PATH)
    entry, errors, notes = validate_entry(raw, ids, taxonomy=tax)
    for n in notes:
        print(f"note: {n}", file=sys.stderr)
    if errors:
        for err in errors:
            print(f"error: {err}", file=sys.stderr)
        return 1
    entry = {"schema": SCHEMA_VERSION, "logged_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), **entry}
    path = Path(args.log)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry, ensure_ascii=False) + "\n")
    intent_tag = f" [intent: {entry['canonical_intent']}]" if entry.get("canonical_intent") else ""
    print(f"Logged field report for {entry['resource_id']}{intent_tag} locally (entry #{len(read_log(path)) - 1}). Nothing was shared.")
    return 0


def cmd_scrub(args) -> int:
    text = args.text if args.text is not None else sys.stdin.read()
    res = scrub_text(text)
    inj = find_injection(res["text"])
    if args.json:
        print(json.dumps({**res, "injection_flags": inj}, ensure_ascii=False))
    else:
        print(res["text"])
        for r in res["redactions"]:
            print(f"redacted: {r}", file=sys.stderr)
        for w in res["warnings"]:
            print(f"warning: {w}", file=sys.stderr)
        for p in inj:
            print(f"warning: instruction-like text detected: {p!r}", file=sys.stderr)
    return 3 if (res["redactions"] or inj) else 0


def cmd_issue_url(args) -> int:
    entry = rescrub_entry(pick_entry(Path(args.log), args.index))
    print(build_issue_url(entry))
    print("Review the pre-filled form, confirm it is explicitly anonymized: strictly to optimize game development, then submit it yourself.", file=sys.stderr)
    return 0


def cmd_submit(args) -> int:
    entry = rescrub_entry(pick_entry(Path(args.log), args.index))
    body = issue_body(entry)
    leftovers = []
    for key in ("design_intent", "gotcha_note", "evaluation_feedback"):
        leftovers += residual_private_data(entry.get(key, ""))
        if find_injection(entry.get(key, "")):
            leftovers.append("injection-like text")
    for o in entry.get("node_outcomes") or []:
        blob = " ".join(o.values())
        leftovers += residual_private_data(blob)
        if find_injection(blob):
            leftovers.append("injection-like text")
    for o in entry.get("insight_outcomes") or []:
        blob = " ".join(str(v) for v in o.values()) if isinstance(o, dict) else str(o)
        leftovers += residual_private_data(blob)
        if find_injection(blob):
            leftovers.append("injection-like text")
    if leftovers:
        print("error: report still contains private or unsafe text; not submitting", file=sys.stderr)
        return 1
    if not args.confirmed_by_user:
        print("Refusing to submit: sharing a field report needs the creator's explicit opt-in.", file=sys.stderr)
        print("Reports are explicitly anonymized: strictly to optimize game development.", file=sys.stderr)
        print("After the creator agrees, re-run with --confirmed-by-user, or give them this 1-click link:", file=sys.stderr)
        print(build_issue_url(entry))
        return 2
    if not shutil.which("gh"):
        print("gh CLI not found. Use this 1-click link instead:", file=sys.stderr)
        print(build_issue_url(entry))
        return 4
    intent_part = f", {entry['canonical_intent']}" if entry.get("canonical_intent") else ""
    title = f"[field-report] {entry['resource_id']} ({entry['engine']}{intent_part}, {entry['outcome']})"
    proc = subprocess.run(
        ["gh", "issue", "create", "--repo", UPSTREAM_REPO, "--label", "field-report", "--title", title, "--body", body],
        capture_output=True, text=True,
    )
    if proc.returncode != 0:
        print(f"gh issue create failed: {proc.stderr.strip()}", file=sys.stderr)
        print("Fallback 1-click link:", file=sys.stderr)
        print(build_issue_url(entry))
        return 1
    print(proc.stdout.strip())
    return 0


def cmd_summary(args) -> int:
    entries = read_log(Path(args.log))
    if not entries:
        print("No local field reports yet.")
        return 0
    tax = load_intent_taxonomy()
    groups: dict[tuple[str, str], list[dict]] = {}
    for e in entries:
        ci = e.get("canonical_intent")
        if not ci:
            ci = classify_design_intent(
                e.get("design_intent", ""),
                domain_id=e.get("domain_id") or "",
                resource_id=e.get("resource_id") or "",
                taxonomy=tax,
            )["intent_id"]
        groups.setdefault((e.get("resource_id", "?"), ci), []).append(e)
    print(f"Local field reports: {len(entries)} (local only; nothing shared)")
    print(f"{'resource_id':32s} {'intent':28s} {'uses':>4s} {'ok%':>5s} {'qual':>5s} {'again%':>6s} {'retry':>5s} {'min':>6s}  score")
    rows = []
    for (rid, ci), es in groups.items():
        n = len(es)
        ok = sum(1 for e in es if e.get("outcome") == "success") / n
        qual = sum(float(e.get("quality_score") or 0) for e in es) / n
        again = sum(1 for e in es if e.get("would_pick_again") == "yes") / n
        retry = sum(float(e.get("retry_count") or 0) for e in es) / n
        mins = sum(float(e.get("wall_clock_minutes") or 0) for e in es) / n
        score = 0.35 * ok + 0.30 * (qual - 1) / 4 + 0.20 * again + 0.15 * (1 / (1 + retry))
        rows.append((score, rid, ci, n, ok, qual, again, retry, mins))
    for score, rid, ci, n, ok, qual, again, retry, mins in sorted(rows, key=lambda r: (-r[0], r[1], r[2])):
        print(f"{rid:32s} {ci:28s} {n:4d} {ok*100:5.0f} {qual:5.2f} {again*100:6.0f} {retry:5.1f} {mins:6.1f}  {score:.2f}")
    tally: dict[str, list[int]] = {}
    for e in entries:
        for o in e.get("node_outcomes") or []:
            tally.setdefault(o["node_id"], [0, 0])[0 if o["outcome"] == "helpful" else 1] += 1
    if tally:
        print("\nLocal node outcomes:")
        for nid, (h, u) in sorted(tally.items()):
            print(f"  {nid}: helpful={h} unhelpful={u}")
    suggestions = [e["evaluation_feedback"] for e in entries if e.get("evaluation_feedback")]
    if suggestions:
        print("\nLocal evaluation / rubric suggestions:")
        for s in suggestions:
            print(f"  - {s}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Protocol 21 local resource field reports (explicitly anonymized: strictly to optimize game development).")
    sub = p.add_subparsers(dest="cmd", required=True)

    lg = sub.add_parser("log", help="Append a validated, scrubbed entry to the local log")
    lg.add_argument("--log", default=str(DEFAULT_LOG))
    lg.add_argument("--ontology", help="Path to ontology.json (default: repo ontology.json)")
    lg.add_argument("--taxonomy", help="Path to intent_taxonomy.json (default: repo scripts/intent_taxonomy.json)")
    lg.add_argument("--resource-id", dest="resource_id", required=True)
    lg.add_argument("--alternate", dest="alternate_compared_against", default="")
    lg.add_argument("--design-intent", "--intent", dest="design_intent", default="",
                    help="Canonical design intent ID or short generic phrase describing what you were building")
    lg.add_argument("--domain", dest="domain_id", required=True)
    lg.add_argument("--engine", required=True)
    lg.add_argument("--game-type", dest="game_type", required=True)
    lg.add_argument("--model-family", dest="model_family", default="other/unknown")
    lg.add_argument("--outcome", required=True)
    lg.add_argument("--minutes", dest="wall_clock_minutes", required=True)
    lg.add_argument("--retries", dest="retry_count", default="0")
    lg.add_argument("--effort", dest="effort_tier", required=True)
    lg.add_argument("--tokens", dest="tokens_used", default="unknown")
    lg.add_argument("--quality", dest="quality_score", required=True)
    lg.add_argument("--pick-again", dest="would_pick_again", required=True)
    lg.add_argument("--gotcha", dest="gotcha_note", default="")
    lg.add_argument("--evaluation-feedback", dest="evaluation_feedback", default="",
                    help="Optional suggestion for better ways to measure or compare resources")
    lg.add_argument("--node-outcome", dest="node_outcomes", action="append", default=[],
                    help="Repeatable micro-node result: 'node_id | helpful|unhelpful | signal | concrete reason'")
    lg.add_argument("--insight-outcome", dest="insight_outcomes", action="append", default=[],
                    help="Repeatable Protocol 25 result: 'node_id | trace, hop:<id>, core:<version> or trace_core:<version> | helpful or unhelpful | signal | concrete reason'")
    lg.set_defaults(func=cmd_log)

    sc = sub.add_parser("scrub", help="Scrub private data from text")
    sc.add_argument("--text")
    sc.add_argument("--json", action="store_true")
    sc.set_defaults(func=cmd_scrub)

    for name, fn, helptext in (
        ("issue-url", cmd_issue_url, "Print a pre-filled 1-click GitHub Issue Form URL"),
        ("submit", cmd_submit, "Submit via gh ONLY with --confirmed-by-user"),
    ):
        sp = sub.add_parser(name, help=helptext)
        sp.add_argument("--log", default=str(DEFAULT_LOG))
        sp.add_argument("--index", type=int, default=-1, help="Log entry index (default: latest)")
        if name == "submit":
            sp.add_argument("--confirmed-by-user", action="store_true",
                            help="Required: the creator explicitly opted in to share this anonymized report")
        sp.set_defaults(func=fn)

    sm = sub.add_parser("summary", help="Print local benchmark stats")
    sm.add_argument("--log", default=str(DEFAULT_LOG))
    sm.set_defaults(func=cmd_summary)
    return p


def main() -> int:
    args = build_parser().parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
