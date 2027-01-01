#!/usr/bin/env python3
"""Symptom-to-fix lookup for technical failure modes.

Given a log line, an error code or a plain-language complaint, returns ranked
fixes with their root-cause principle and self-check. Exposed as:

  python3 scripts/qr.py --diagnose "<log line or complaint>" [--engine godot] [--platform android] [--json]

The SQLite index lives in .cache/ and is refreshed per changed shard.
Nodes without a "failure" block are still indexed from their challenge text.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sqlite3
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import shard_store as ss  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parent.parent


# Ordered keyword banks used to infer a failure class when none is authored.
CLASS_TERMS = {
    "persistence_data_loss": r"save|saves|saved|saving|datastore|persist|corruption|corrupt|rollback|migrat|schema|session lock|data loss|lost (data|progress|items)|duplicat|idempot|purchase|receipt|entitlement|storage|indexeddb|playerprefs",
    "replication_desync": r"replicat|desync|remote_?event|rpc|netcode|multiplayer|server authori|client predict|reconcil|rubber.?band|lag compens|rollback netcode|lockstep|snapshot|network ownership|matchmak|reconnect|latency|packet|transport|teleport",
    "physics_collision": r"physics|collid|collision|tunnel|rigid|raycast|kinematic|characterbody|charactercontroller|slope|jitter in motion|joint|constraint|timestep|hitbox|grounded|falling through|navmesh|pathfind|navigationagent",
    "audio_vfx": r"audio|sound|sfx|music|mixer|voice|loudness|web audio|audiocontext|particle|vfx|effekseer|emitter|overdraw|crackle",
    "input_platform": r"input|touch|gamepad|controller|keyboard|mouse|pointer|joystick|deadzone|haptic|gyro|hand tracking|xr controller|keybind",
    "ui_scaling": r"\bui\b|\bgui\b|hud|layout|safe area|canvas|font|text|button|menu|scaling|dpi|resolution|aspect|locali[sz]|focus|screen",
    "performance_memory": r"memory|leak|garbage|\bgc\b|hitch|stutter|fps|frame (time|rate|budget|pacing)|draw call|batch|thermal|out.of.memory|\boom\b|allocat|profil|compile stutter|shader compil|pso|pooling|load time",
    "build_publish_toolchain": r"build|export|publish|releas|store|ci\b|pipeline|toolchain|rojo|wally|import|version|sign(ing|ed)|sdk|mcp|package|submission|upload|gradle|xcode|il2cpp|licen",
    "rendering_animation": r"shader|render|texture|material|light|shadow|mesh|sprite|tilemap|animat|rig\b|rigging|skin|skeleton|ik\b|retarget|camera|webgl|gpu|terrain|procedur|level|mip",
    "script_errors": r"script|error|exception|nil|null|none|crash|callback|signal|event|lifecycle|lifetime|scene|autoload|spawn|destroy|race|async|coroutine|ecs|entity|lua|gdscript|type",
}
_CLASS_RE = {k: re.compile(v, re.I) for k, v in CLASS_TERMS.items()}
DOMAIN_CLASS = {"D04": "build_publish_toolchain", "D05": "script_errors", "D06": "physics_collision", "D07": "rendering_animation",
                "D08": "rendering_animation", "D09": "rendering_animation", "D10": "audio_vfx", "D11": "ui_scaling",
                "D12": "replication_desync", "D13": "performance_memory", "D14": "script_errors", "D15": "build_publish_toolchain",
                "D16": "build_publish_toolchain", "D17": "script_errors", "D18": "input_platform"}
DESIGN_DOMAINS = {"D01", "D02"}

# Plain-language complaint phrases -> technical vocabulary used by the nodes.
PLAIN = [
    (r"\b(nothing happens|does ?n[o']?t (work|happen|do anything|show|appear|run|start)|won't (work|start|load|open)|not working|never (shows|appears|fires|runs)|no response|missing|invisible|disappear\w*|gone)\b", "missing silent invisible disabled never appears"),
    (r"\b(freez\w*|frozen|stuck|hang\w*|unresponsive)\b", "stall freeze hang stuck infinite deadlock"),
    (r"\b(lag\w*|choppy|slow\w*|stutter\w*|jerky|jumpy)\b", "stutter hitch latency frame time fps performance"),
    (r"\b(crash\w*|closes|shuts down|kicks? (me|players|people) out)\b", "crash exception killed out of memory disconnect"),
    (r"\b(lost|gone|reset|wiped|deleted|disappeared).{0,30}(progress|save|coins|items|data|stuff)\b|\b(progress|save|coins|items|data).{0,30}(lost|gone|reset|wiped|deleted|disappear\w*)\b", "save data loss persistence datastore corruption migrate"),
    (r"\b(fell|falls?|falling|goes|went|walks?|clips?|clipping|passes?|passed|shoots?) (right )?(through|into)\b|\bunder the (map|floor)\b", "tunneling collision collider physics ccd"),
    (r"\b(shak\w*|wobbl\w*|jitter\w*|twitch\w*|flicker\w*)\b", "jitter flicker interpolation z-fighting"),
    (r"\b(float\w*|hover\w*|sinks?|sinking)\b", "offset alignment floating grounded"),
    (r"\b(no sound|no audio|silent|can't hear|cannot hear|muted|sound (is )?missing|didn't play)\b", "audio sound silent playback muted volume"),
    (r"\b(too (big|small)|cut off|off.?(the )?screen|stretched|squished|overlaps?|covering)\b", "ui layout scaling safe area resolution aspect anchor"),
    (r"\b(button|tap\w*|click\w*|press\w*)\b", "button input pointer touch press"),
    (r"\b(other players?|friends?|multiplayer|online|co-?op)\b.{0,40}(can't see|cannot see|don't see|different|not the same|teleport|snap|lag)", "replication multiplayer sync interpolation ownership client server"),
    (r"\b(teleport\w*|snap\w* back|rubber)\b", "reconciliation prediction rubber-band interpolation"),
    (r"\b(twice|double|duplicates?|two of)\b", "duplicate double twice idempotent race"),
    (r"\b(update|updated|new version|patch|changes)\b.{0,40}(old|not\b|n't|nothing|still|missing)", "publish publishing release rollback rollout deploy live"),
    (r"\b(work(s|ed)? (in|on) (studio|editor|my (pc|computer|machine)))\b", "export build release device"),
    (r"\b(phone|iphone|android|tablet|mobile)\b", "mobile touch android ios"),
    (r"\b(browser|website|web)\b", "web browser webgl"),
    (r"\b(pink|purple|magenta|black|blank|white)\b.{0,15}(screen|texture|model|object|sprite|material)|\b(screen|texture|model|object).{0,15}\b(pink|magenta|black|blank)\b", "shader material texture missing render context"),
    (r"\b(enemy|enemies|npc\w*|bot|monster)\w*.{0,30}(stuck|won't move|don't move|stand|frozen|walk into)", "pathfinding navigation navmesh ai agent"),
    (r"\b(camera)\b.{0,30}(wall|through|inside|clip)", "camera collision occlusion"),
    (r"\b(only|sometimes|random\w*|occasionally)\b", "intermittent race order timing"),
    (r"\b(in (the )?editor|in studio)\b", "editor play mode export build"),
    (r"\b(animation|animate\w*|arms?|legs?|feet|t-?pose)\b", "animation animator rig retarget pose"),
    (r"\b(memory|ram|hot|battery|overheat\w*)\b", "memory leak thermal gpu battery"),
]
_PLAIN = [(re.compile(p, re.I), t) for p, t in PLAIN]

STOP = set("""a an and are as at be been but by can could did do does doesn't don't for from had has have he i if in into is
it it's its just me my of on or our she so than that the their them then there they this to too up was we were what when
where which who why will with would you your game player players creator says something things thing get gets getting
doesn't don't can't cannot not no""".split())

ENGINE_ALIASES = {
    "roblox": "roblox", "luau": "roblox", "rojo": "roblox", "datastore": "roblox", "remoteevent": "roblox",
    "godot": "godot", "gdscript": "godot", "unity": "unity", "monobehaviour": "unity", "unreal": "unreal", "ue5": "unreal",
    "ue4": "unreal", "bevy": "bevy", "three.js": "threejs", "threejs": "threejs", "babylon": "babylon", "babylon.js": "babylon",
    "phaser": "phaser", "pygame": "pygame", "gamemaker": "gamemaker", "defold": "defold", "playcanvas": "playcanvas",
    "webgl": "web", "webgpu": "web",
}
WEB_ENGINES = {"web", "threejs", "babylon", "phaser", "playcanvas", "pixijs", "colyseus", "webrtc", "geckos.io", "rapier_js"}
# Library or platform labels authored in failure.engines -> the host engine a --engine query uses.
HOST_ENGINES = {"unity_ngo": "unity", "unity_netcode_entities": "unity", "fishnet": "unity", "mirror": "unity",
                "photon_fusion": "unity", "bevy_replicon": "bevy", "avian": "bevy", "babylonjs": "babylon",
                "pixijs": "web", "colyseus": "web", "webrtc": "web", "geckos.io": "web", "rapier_js": "web"}
AGNOSTIC = {"core", "all", "any", "android", "ios", "steam"}

SIGNAL_HINT = re.compile(r"error|exception|fail|invalid|cannot|can't|unable|not found|expected|missing|nil|null|warning|"
                         r"denied|refused|timeout|timed out|exceed|unsupported|deprecated|attempt to|is not|was not|unknown|"
                         r"out of|already|requires|lost|blocked|overflow|undefined", re.I)
QUOTED = re.compile(r"[\"“\x60]([^\"”\x60]{12,180})[\"”\x60]")
ERR_TOKEN = re.compile(r"\b(?:[A-Z][a-z0-9]+(?:[A-Z][a-z0-9]+)*(?:Exception|Error)|ERR_[A-Z0-9_]{3,}|"
                       r"(?:CS|ITMS-|MSB)[0-9]{4,5}|0x8[0-9a-fA-F]{7}|SIG(?:SEGV|ABRT|BUS|KILL)|ANR|"
                       r"[Ee]rror [0-9]{3,5}|exit (?:code )?[0-9]{2,3}|status (?:code )?[45][0-9]{2})\b")
SELF_CHECK = re.compile(r"^\s*(?:automated\s+)?self[- ]?check\s*[:\-]\s*(.+)$", re.I | re.S)
ROOT_CAUSE = re.compile(r"^\s*root[- ]cause(?:\s+principle)?\s*[:\-]\s*(.+)$", re.I | re.S)


SCHEMA = hashlib.sha1(Path(__file__).read_bytes()).hexdigest()[:12]  # any code change rebuilds the cache


def normalize_signal(text: str) -> str:
    t = text.lower()
    t = re.sub(r"\b(itms|error|err|code|status)[\s#:-]*(\d{3,6})\b", lambda m: f"{m.group(1)}_{m.group(2)}", t)
    t = re.sub(r"(?:[a-z]:)?(?:[\\/][\w.\-]+){2,}(?::\d+)*", " <path> ", t)
    t = re.sub(r"\bres://\S+|\buser://\S+|\b[\w\-]+\.(?:lua|luau|gd|cs|cpp|h|c|js|ts|py|rs)(?::\d+)*", " <file> ", t)
    t = re.sub(r"\bline \d+\b", " ", t)
    t = re.sub(r"0x[0-9a-f]{9,}", " <addr> ", t)
    t = re.sub(r"(?<![\w#])\d{5,}(?![\w])", " <n> ", t)
    return " ".join(re.findall(r"<[a-z]+>|[a-z0-9_]+(?:[.\-][a-z0-9_]+)*", t))


def extract_signals(text: str) -> list[str]:
    out = []
    for m in QUOTED.finditer(text):
        s = m.group(1).strip()
        if SIGNAL_HINT.search(s) and len(s.split()) >= 2:
            out.append(s)
    for m in ERR_TOKEN.finditer(text):
        out.append(m.group(0))
    return list(dict.fromkeys(out))


def infer_class(text: str, domain: str = "") -> str:
    best, score = DOMAIN_CLASS.get(domain, ""), 0.0
    for k, rx in _CLASS_RE.items():
        hits = len(rx.findall(text))
        v = hits + (1.5 if DOMAIN_CLASS.get(domain) == k else 0)
        if hits and v > score:
            best, score = k, v
    return best


def infer_engines(node: dict) -> list[str]:
    f = node.get("failure") or {}
    raw = list(f.get("engines") or [])
    raw += [v.get("engine") for v in f.get("variants") or [] if v.get("engine")]
    found = []
    for e in raw:
        e = ENGINE_ALIASES.get(e.lower(), e.lower())
        found.append(HOST_ENGINES.get(e, e) if e == "babylonjs" else e)
    eng = node.get("engine") or "core"
    if eng not in ("core", "all", ""):
        found.append(ENGINE_ALIASES.get(eng.lower(), eng.lower()))
    found += [HOST_ENGINES[e] for e in found if e in HOST_ENGINES]
    if not found:
        hay = (node.get("name", "") + " " + node.get("id", "").replace("_", " ") + " " + " ".join(node.get("tags") or [])).lower()
        for alias, canon in ENGINE_ALIASES.items():
            if re.search(r"(?<![a-z0-9])" + re.escape(alias) + r"(?![a-z0-9])", hay):
                found.append(canon)
        if "roblox" in (node.get("platforms") or []) and len(node.get("platforms") or []) == 1:
            found.append("roblox")
    return list(dict.fromkeys(found))


def view(node: dict) -> dict:
    """Normalise any knowledge node into the failure-mode fields."""
    c = node.get("challenge") or {}
    f = node.get("failure") or {}
    micro = list(c.get("micro_insights") or [])
    symptom = f.get("symptom_plain") or c.get("symptom") or node.get("summary", "")
    fix = c.get("fix", "")
    root = f.get("root_cause_principle", "")
    checks = []
    if f.get("self_check"):
        checks.append(f["self_check"])
    rest = []
    for m in micro:
        sm, rm = SELF_CHECK.match(m), ROOT_CAUSE.match(m)
        if sm and not f.get("self_check"):
            checks.append({"method": "recipe", "recipe": sm.group(1).strip()})
        elif rm and not root:
            root = rm.group(1).strip()
        else:
            rest.append(m)
    tags = node.get("tags") or []
    body = " ".join([node.get("name", ""), symptom, fix] + rest)
    signals = list(f.get("symptom_signals") or [])
    for v in f.get("variants") or []:
        signals += v.get("symptom_signals") or []
    signals = list(dict.fromkeys(signals + extract_signals(body)))
    tagged = bool(f) or "failure_mode" in tags or bool(checks) or node.get("kind") == "failure_mode"
    cls = f.get("class") or ("" if node.get("domain") in DESIGN_DOMAINS and not tagged else
                             infer_class(node.get("name", "") + " " + symptom + " " + " ".join(tags).replace("_", " "), node.get("domain", "")))
    conflicts, same = [], []
    for e in node.get("edges") or []:
        other = e["to"] if e["from"] == node["id"] else e["from"]
        if e["rel"] == "fix_conflicts_with":
            conflicts.append(other)
        elif e["rel"] == "same_root_cause":
            same.append(other)
    sources = c.get("sources") or node.get("sources") or []
    return {
        "id": node["id"], "name": node.get("name", ""), "domain": node.get("domain", ""), "class": cls,
        "tagged": tagged, "symptom_plain": symptom, "symptom_signals": signals, "root_cause_principle": root,
        "fix": fix, "self_check": checks, "engines": infer_engines(node), "platforms": node.get("platforms") or [],
        "versions": f.get("versions", ""), "confirmations": int(f.get("confirmations") or 1),
        "variants": f.get("variants") or [], "evidence": sources[:4], "conflicts_with": conflicts, "same_root_cause": same,
        "_micro": rest, "_tags": tags, "_edges": [(e["rel"], e["from"], e["to"]) for e in node.get("edges") or []
                                                    if e["rel"] in ("fix_conflicts_with", "same_root_cause")],
    }


def _cache_path(root: Path) -> Path:
    d = root / ".cache"
    try:
        d.mkdir(exist_ok=True)
        if os.access(d, os.W_OK):
            return d / "failure_index.sqlite"
    except OSError:
        pass
    tag = hashlib.sha1(str(root.resolve()).encode()).hexdigest()[:12]
    return Path(tempfile.gettempdir()) / f"gbg_failure_index_{tag}.sqlite"


def _create(db) -> bool:
    db.executescript("""
    DROP TABLE IF EXISTS meta; DROP TABLE IF EXISTS docs; DROP TABLE IF EXISTS signals; DROP TABLE IF EXISTS sig_tok;
    DROP TABLE IF EXISTS links; DROP TABLE IF EXISTS src; DROP TABLE IF EXISTS fts; DROP TABLE IF EXISTS plain;
    CREATE TABLE meta(k TEXT PRIMARY KEY, v TEXT);
    CREATE TABLE src(path TEXT PRIMARY KEY, mtime INTEGER, size INTEGER);
    CREATE TABLE docs(rid INTEGER PRIMARY KEY, id TEXT UNIQUE, src TEXT, cls TEXT, engines TEXT, plats TEXT,
                      weight REAL, tagged INTEGER, data TEXT);
    CREATE TABLE signals(sid INTEGER PRIMARY KEY, rid INTEGER, norm TEXT, ntok INTEGER);
    CREATE TABLE sig_tok(tok TEXT, sid INTEGER);
    CREATE TABLE links(owner INTEGER, a TEXT, rel TEXT, b TEXT);
    CREATE INDEX sig_tok_i ON sig_tok(tok);
    CREATE INDEX links_b ON links(b);
    """)
    fts = not os.environ.get("QR_NO_FTS5")
    if fts:
        try:
            db.execute("CREATE VIRTUAL TABLE fts USING fts5(head, sig, body, tokenize='porter unicode61')")
        except sqlite3.OperationalError:
            fts = False
    if not fts:
        db.execute("CREATE TABLE plain(rid INTEGER PRIMARY KEY, text TEXT)")
    db.executemany("INSERT INTO meta VALUES(?,?)", [("schema", SCHEMA), ("fts", "1" if fts else "0"),
                                                ("want", "0" if os.environ.get("QR_NO_FTS5") else "1")])
    return fts


def _drop_src(db, rel: str, fts: bool) -> None:
    rids = [r[0] for r in db.execute("SELECT rid FROM docs WHERE src=?", (rel,))]
    for rid in rids:
        db.execute("DELETE FROM fts WHERE rowid=?" if fts else "DELETE FROM plain WHERE rid=?", (rid,))
    db.execute("DELETE FROM sig_tok WHERE sid IN (SELECT s.sid FROM signals s JOIN docs d ON d.rid=s.rid WHERE d.src=?)", (rel,))
    db.execute("DELETE FROM signals WHERE rid IN (SELECT rid FROM docs WHERE src=?)", (rel,))
    db.execute("DELETE FROM links WHERE owner IN (SELECT rid FROM docs WHERE src=?)", (rel,))
    db.execute("DELETE FROM docs WHERE src=?", (rel,))


def _add_src(db, path: Path, rel: str, fts: bool, cfg: dict) -> None:
    floor = float(cfg["decay"]["floor"])
    now = ss.today()
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        n = json.loads(line)
        syn = n.get("synapse") or {}
        if syn.get("status", "active") != "active" or n.get("superseded_by"):
            continue
        v = view(n)
        micro, tags, edges = v.pop("_micro"), v.pop("_tags"), v.pop("_edges")
        w = ss.effective_rank_weight(syn, cfg, now, floor) if syn else 1.0
        if "currency" in n:
            import node_currency
            w *= node_currency.rank_factor(n)
            if isinstance(n["currency"], dict):
                v["currency"] = n["currency"]
        if isinstance(n.get("attempt_notes"), dict):
            v["attempt_notes"] = n["attempt_notes"]
        w *= 1 + 0.05 * min(max(v["confirmations"] - 1, 0), 4)
        if v["tagged"] and v["fix"]:
            w *= 1.25
        if not v["fix"]:
            w *= 0.6
        if v["domain"] in DESIGN_DOMAINS and not v["tagged"]:
            w *= 0.6
        cur = db.execute("INSERT INTO docs(id,src,cls,engines,plats,weight,tagged,data) VALUES(?,?,?,?,?,?,?,?)",
                         (v["id"], rel, v["class"], " ".join(v["engines"]), " ".join(v["platforms"]), w, int(v["tagged"]),
                          json.dumps(v, ensure_ascii=False, separators=(",", ":"))))
        rid = cur.lastrowid
        head = " ".join([v["name"], v["symptom_plain"], v["id"].replace("_", " "), " ".join(tags).replace("_", " "),
                         " ".join(v["engines"]), v["class"].replace("_", " ")])
        sig = " ".join(v["symptom_signals"])
        body = " ".join([v["root_cause_principle"], v["fix"], " ".join(micro),
                         " ".join(x.get("fix", "") for x in v["variants"])])
        if fts:
            db.execute("INSERT INTO fts(rowid,head,sig,body) VALUES(?,?,?,?)", (rid, head, sig, body))
        else:
            db.execute("INSERT INTO plain VALUES(?,?)", (rid, f"{head} {head} {sig} {body}".lower()))
        for s in v["symptom_signals"]:
            norm = normalize_signal(s)
            toks = sorted({t for t in norm.split() if not t.startswith("<")})
            if not toks:
                continue
            sid = db.execute("INSERT INTO signals(rid,norm,ntok) VALUES(?,?,?)", (rid, norm, len(norm.split()))).lastrowid
            anchors = sorted(toks, key=lambda t: (-len(t), t))[:3]
            db.executemany("INSERT INTO sig_tok VALUES(?,?)", [(a, sid) for a in anchors])
        db.executemany("INSERT INTO links VALUES(?,?,?,?)", [(rid, a, r, b) for r, a, b in edges])


class FailureIndex:
    def __init__(self, root: Path = REPO_ROOT):
        self.root = Path(root)
        cache = _cache_path(self.root)
        try:
            self.db = sqlite3.connect(str(cache))
            meta = dict(self.db.execute("SELECT k,v FROM meta")) if self._has_meta() else {}
        except sqlite3.DatabaseError:
            try:
                self.db.close()
            except Exception:
                pass
            cache.unlink(missing_ok=True)
            self.db, meta = sqlite3.connect(str(cache)), {}
        want = "0" if os.environ.get("QR_NO_FTS5") else "1"
        if meta.get("schema") != SCHEMA or (meta.get("want") or "1") != want:
            self.fts = _create(self.db)
        else:
            self.fts = meta.get("fts") == "1"
        self._refresh()

    def _has_meta(self) -> bool:
        return bool(self.db.execute("SELECT 1 FROM sqlite_master WHERE name='meta'").fetchone())

    def _refresh(self) -> None:
        db = self.db
        known = {p: (m, s) for p, m, s in db.execute("SELECT path,mtime,size FROM src")}
        cfgp = ss.config_path(self.root)
        st = cfgp.stat()
        if known.get("@cfg") != (st.st_mtime_ns, st.st_size) or known.keys() - {"@cfg"} - {
                p.relative_to(self.root).as_posix() for p in ss.shard_paths(self.root)}:
            if known:
                self.fts = _create(db)
                known = {}
        cfg = None
        changed = False
        for p in ss.shard_paths(self.root):
            rel = p.relative_to(self.root).as_posix()
            s = p.stat()
            key = (s.st_mtime_ns, s.st_size)
            if known.get(rel) == key:
                continue
            cfg = cfg or ss.load_config(self.root)
            if rel in known:
                _drop_src(db, rel, self.fts)
            _add_src(db, p, rel, self.fts, cfg)
            db.execute("INSERT OR REPLACE INTO src VALUES(?,?,?)", (rel, *key))
            changed = True
        if changed or not known:
            db.execute("INSERT OR REPLACE INTO src VALUES('@cfg',?,?)", (st.st_mtime_ns, st.st_size))
            db.commit()

    def close(self) -> None:
        self.db.close()

    def _signal_hits(self, query: str) -> dict[int, float]:
        q = normalize_signal(query)
        qtoks = list(dict.fromkeys(q.split()))[:400]
        if not qtoks:
            return {}
        padded = f" {q} "
        qs = set(qtoks)
        out: dict[int, float] = defaultdict(float)
        rows = self.db.execute(
            f"SELECT s.rid, s.norm, s.ntok FROM signals s WHERE s.sid IN "
            f"(SELECT sid FROM sig_tok WHERE tok IN ({','.join('?' * len(qtoks))}))", qtoks)
        for rid, norm, ntok in rows:
            if f" {norm} " in padded:
                hit = 1.0 + 0.25 * min(ntok, 8)
            else:
                st_ = [t for t in norm.split() if not t.startswith("<")]
                if len(st_) < 4:
                    continue
                cover = sum(t in qs for t in st_) / len(st_)
                if cover < 0.7:
                    continue
                hit = cover
            out[rid] = max(out[rid], hit)
        return out

    def _text_hits(self, toks: list[str], limit: int = 80) -> dict[int, float]:
        if not toks:
            return {}
        if self.fts:
            expr = " OR ".join(f'"{t}"' for t in toks)
            rows = self.db.execute("SELECT rowid, bm25(fts, 3.0, 4.0, 1.0) FROM fts WHERE fts MATCH ? ORDER BY 2 LIMIT ?",
                                   (expr, limit)).fetchall()
            return {r: -s for r, s in rows}
        res = []
        for rid, text in self.db.execute("SELECT rid, text FROM plain"):
            sc = sum(1 + min(text.count(t), 4) * 0.25 for t in toks if t in text)
            if sc:
                res.append((sc, rid))
        res.sort(reverse=True)
        return {r: s for s, r in res[:limit]}

    def diagnose(self, query: str, engine: str | None = None, platform: str | None = None,
                 failure_class: str | None = None, limit: int = 5) -> list[dict]:
        low = query.lower()
        toks = [t for t in dict.fromkeys(re.findall(r"[a-z0-9]+", low)) if len(t) > 1 and t not in STOP][:24]
        extra: list[str] = []
        for rx, ex in _PLAIN:
            if rx.search(low):
                extra += [t for t in re.findall(r"[a-z0-9]+", ex) if t not in STOP and t not in toks and t not in extra]
        sig = self._signal_hits(query)
        main = self._text_hits(toks)
        syn = self._text_hits(extra[:24], 60) if extra else {}
        mmax = max(main.values(), default=0) or 1
        smax = max(syn.values(), default=0) or 1
        cands = set(main) | set(syn) | set(sig)
        if not cands:
            return []
        eng = ENGINE_ALIASES.get((engine or "").lower(), (engine or "").lower())
        plat = (platform or "").lower().replace("-", "_").replace(" ", "_")
        fam = {"ios": {"ios", "mobile"}, "android": {"android", "mobile"}, "mobile": {"mobile", "ios", "android"},
               "pc": {"pc", "steam", "steam_deck"}, "steam": {"steam", "pc", "steam_deck"},
               "steam_deck": {"steam_deck", "steam", "pc"}}.get(plat, {plat})
        ids = list(cands)
        rows = self.db.execute(f"SELECT rid,id,cls,engines,plats,weight FROM docs WHERE rid IN ({','.join('?' * len(ids))})", ids).fetchall()
        scored = []
        for rid, nid, cls, engines, plats, w in rows:
            if failure_class and cls != failure_class:
                continue
            rel = main.get(rid, 0) / mmax + 0.6 * syn.get(rid, 0) / smax
            s = (rel + 2.0 * sig.get(rid, 0)) * (0.5 + 0.5 * w)
            es = engines.split()
            if eng:
                if eng in es:
                    s *= 1.5
                elif es and not (AGNOSTIC & set(es)) and not (eng in WEB_ENGINES and WEB_ENGINES & set(es)):
                    s *= 0.35
            ps = plats.split()
            if plat:
                if fam & set(ps):
                    s *= 1.25
                elif ps:
                    s *= 0.45
            scored.append((s, nid, rid))
        scored.sort(key=lambda x: (-x[0], x[1]))
        out = []
        for s, nid, rid in scored[:limit]:
            d = json.loads(self.db.execute("SELECT data FROM docs WHERE rid=?", (rid,)).fetchone()[0])
            for a, r in self.db.execute("SELECT a, rel FROM links WHERE b=?", (nid,)):
                key = "conflicts_with" if r == "fix_conflicts_with" else "same_root_cause"
                if a not in d[key]:
                    d[key].append(a)
            if eng and d["variants"]:
                d["variants"] = [v for v in d["variants"]
                                 if eng in (v.get("engine"), ENGINE_ALIASES.get(v.get("engine")), HOST_ENGINES.get(v.get("engine")))] or d["variants"]
            words = set(re.findall(r"[a-z0-9]+", " ".join([d["name"], d["symptom_plain"], d["fix"], d["root_cause_principle"],
                                                            " ".join(d["symptom_signals"]), d["id"].replace("_", " ")]).lower()))
            stems = {w[:5] for w in words}
            hits_ = sum(t[:5] in stems for t in toks) + sum(t[:5] in stems for t in extra[:24])
            d["low_confidence"] = rid not in sig and hits_ < 2 and len(toks) > 1
            d["score"] = round(s, 4)
            d["signal_match"] = rid in sig
            out.append(d)
        return out


def currency_lines(h: dict, indent: str = "") -> list[str]:
    import node_currency
    return [indent + x.strip() for x in node_currency.display_lines(h)]


def render(query: str, hits: list[dict]) -> str:
    if not hits:
        return f"No failure-mode matches for '{query}'. Try scripts/qr.py --symptom."
    lines = [f"Diagnosis candidates for '{query}':"]
    for i, h in enumerate(hits, 1):
        tag = " [log/signal match]" if h["signal_match"] else (" [weak match]" if h.get("low_confidence") else "")
        where = ", ".join(h["engines"] + ([h["versions"]] if h["versions"] else []))
        lines.append(f"\n{i}. ({h['id']}) {h['name']}{tag}")
        lines.append(f"   Class: {h['class'] or 'general'}" + (f" | {where}" if where else "") +
                     (f" | platforms: {', '.join(h['platforms'])}" if h["platforms"] else ""))
        lines.append(f"   Symptom: {h['symptom_plain']}")
        if h["root_cause_principle"]:
            lines.append(f"   Root cause: {h['root_cause_principle']}")
        if h["fix"]:
            lines.append(f"   Fix: {h['fix']}")
        for v in h["variants"][:3]:
            lines.append(f"   Variant [{v.get('engine')}{(' ' + v['versions']) if v.get('versions') else ''}]: {v.get('fix', '')}")
            if v.get("self_check"):
                lines.append(f"     Variant self-check: {v['self_check']}")
        for c in h["self_check"][:2]:
            lines.append(f"   Self-check ({c.get('method', 'recipe')}): {c.get('recipe', '')}" +
                         (f" Pass when: {c['pass_when']}" if c.get("pass_when") else ""))
        if not h["self_check"]:
            lines.append("   Self-check: none recorded; reproduce the symptom before and after applying the fix.")
        if h["conflicts_with"]:
            lines.append(f"   Conflicts with: {', '.join(h['conflicts_with'])}")
        if h["same_root_cause"]:
            lines.append(f"   Same root cause: {', '.join(h['same_root_cause'][:4])}")
        if h["evidence"]:
            lines.append(f"   Evidence: {h['evidence'][0]}")
        lines += currency_lines(h, "   ")
    return "\n".join(lines)


def run(query: str, engine=None, platform=None, failure_class=None, as_json=False, root: Path = REPO_ROOT) -> int:
    if not query.strip():
        print("Error: provide a non-empty --diagnose query", file=sys.stderr)
        return 1
    idx = FailureIndex(root)
    try:
        hits = idx.diagnose(query, engine, platform, failure_class)
    finally:
        idx.close()
    print(json.dumps(hits, ensure_ascii=False, indent=1) if as_json else render(query, hits))
    return 0


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description="Symptom-to-fix lookup.")
    ap.add_argument("query")
    ap.add_argument("--engine")
    ap.add_argument("--platform")
    ap.add_argument("--class", dest="failure_class")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    sys.exit(run(a.query, a.engine, a.platform, a.failure_class, a.json))
