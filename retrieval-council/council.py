#!/usr/bin/env python3
"""Retrieval council harness (RGBH-186): competing retrieval strategies over the ontology.

Needs numpy; the embedding and rerank strategies also need fastembed and model2vec
(local CPU models, nothing listens on the network). Keep them in a local venv, not in CI.
Usage:
  python retrieval-council/council.py run [--strategies bm25,qr_fts5] [--queries retrieval-council/BENCH_v1.json] [--out results/run.json]
  python3 retrieval-council/score.py retrieval-council/BENCH_v1.json results/run.json
"""
import json, re, glob, math, time, sys, hashlib, os, random, argparse, statistics
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
REPO = Path(os.environ.get('GBG_REPO', HERE.parent))
STOP = set('a an the of to in on for and or is are was were be with by at from as it its this that not no but if then when into my i we our you your do does did has have had how why what can cant cannot get got use using used after before while only only all any some so too very'.split())

def load_corpus():
    docs = []
    router = json.loads((REPO/'ontology.json').read_text())
    edges = []
    for n in router['nodes']:
        docs.append(dict(id=n['id'], domain=n.get('domain',''), kind=n.get('kind',''), name=n.get('name', n.get('label', n['id'])), summary=n.get('summary',''), tags=n.get('tags',[]), engine=n.get('engine',''), notes=''))
    edges += router.get('edges', [])
    for f in sorted(glob.glob(str(REPO/'ontology/shards/*.jsonl'))):
        for l in open(f):
            n = json.loads(l)
            if n.get('superseded_by'): continue
            notes = ' '.join(e.get('note','') for e in n.get('edges',[]))
            docs.append(dict(id=n['id'], domain=n.get('domain',''), kind=n.get('kind',''), name=n.get('name',''), summary=n.get('summary',''), tags=n.get('tags',[]) + n.get('genres',[]) + n.get('platforms',[]), engine=n.get('engine',''), notes=notes))
            edges += n.get('edges', [])
    seen=set(); out=[]
    for d in docs:
        if d['id'] in seen: continue
        seen.add(d['id']); out.append(d)
    return out, edges

def doc_text(d, notes=True):
    t = f"{d['name']}. {d['summary']} {' '.join(d['tags'])} {d['engine']}"
    return t + (' ' + d['notes'] if notes else '')

def toks(s):
    s = re.sub(r'([a-z])([A-Z])', r'\1 \2', s)
    out = []
    for w in re.findall(r'[a-z0-9]+', s.lower()):
        if w in STOP or len(w) < 2: continue
        for suf in ('ing','ed','es','s'):
            if w.endswith(suf) and len(w) - len(suf) >= 3:
                w = w[:-len(suf)]; break
        out.append(w)
    return out

class BM25:
    def __init__(self, texts, k1=1.2, b=0.75):
        self.docs = [toks(t) for t in texts]; self.k1=k1; self.b=b
        self.N = len(self.docs); self.avg = sum(map(len,self.docs))/self.N
        self.df = {}
        self.tf = []
        for d in self.docs:
            c = {}
            for w in d: c[w] = c.get(w,0)+1
            self.tf.append(c)
            for w in c: self.df[w] = self.df.get(w,0)+1
        self.inv = {}
        for i,c in enumerate(self.tf):
            for w,f in c.items(): self.inv.setdefault(w, []).append((i,f))
    def scores(self, q, allow=None):
        s = np.zeros(self.N)
        for w in set(toks(q)):
            if w not in self.inv: continue
            idf = math.log(1 + (self.N - self.df[w] + .5)/(self.df[w] + .5))
            for i,f in self.inv[w]:
                dl = len(self.docs[i])
                s[i] += idf * f*(self.k1+1)/(f + self.k1*(1-self.b+self.b*dl/self.avg))
        if allow is not None: s = np.where(allow, s, -1e9)
        return s

def corpus_hash(docs):
    return hashlib.sha256(json.dumps([doc_text(d) for d in docs]).encode()).hexdigest()[:16]

_emb = {}
def embedder(name):
    if name in _emb: return _emb[name]
    if name == 'bge':
        from fastembed import TextEmbedding
        m = TextEmbedding('BAAI/bge-small-en-v1.5')
        f = lambda xs, q=False: np.array(list(m.embed([('query: '+x) if False else x for x in xs])))
    elif name == 'potion':
        from model2vec import StaticModel
        m = StaticModel.from_pretrained('minishlab/potion-base-8M')
        f = lambda xs, q=False: m.encode(list(xs))
    _emb[name] = f; return f

def doc_matrix(name, docs):
    cache = REPO/'.cache'/'retrieval-council'/f"{name}-{corpus_hash(docs)}.npy"
    if cache.exists(): M = np.load(cache)
    else:
        cache.parent.mkdir(parents=True, exist_ok=True)
        M = embedder(name)([doc_text(d, notes=False) for d in docs]); np.save(cache, M)
    return M / (np.linalg.norm(M, axis=1, keepdims=True) + 1e-9)

def qvec(name, q):
    v = embedder(name)([q])[0]; return v/(np.linalg.norm(v)+1e-9)

_ce = None
def rerank(q, cands, docs):
    global _ce
    if _ce is None:
        from fastembed.rerank.cross_encoder import TextCrossEncoder
        _ce = TextCrossEncoder('Xenova/ms-marco-MiniLM-L-6-v2')
    sc = list(_ce.rerank(q, [doc_text(docs[i], notes=False) for i in cands]))
    return [cands[j] for j in np.argsort(-np.array(sc))]

def rrf(*rankings, k=60):
    s = {}
    for r in rankings:
        for pos,i in enumerate(r): s[i] = s.get(i,0) + 1/(k+pos+1)
    return sorted(s, key=lambda i: -s[i])

class Council:
    def __init__(self):
        self.docs, self.edges = load_corpus()
        self.idx = {d['id']:i for i,d in enumerate(self.docs)}
        self.bm = BM25([doc_text(d) for d in self.docs])
        self.adj = {}
        for e in self.edges:
            a,b = self.idx.get(e.get('from')), self.idx.get(e.get('to'))
            if a is None or b is None or a==b: continue
            self.adj.setdefault(a,set()).add(b); self.adj.setdefault(b,set()).add(a)
        self.doms = sorted({d['domain'] for d in self.docs if re.match(r'D\d\d$', d['domain'] or '')})
        self.domarr = np.array([d['domain'] for d in self.docs])
        self._M = {}
    def M(self, name):
        if name not in self._M: self._M[name] = doc_matrix(name, self.docs)
        return self._M[name]
    def top(self, s, k): return list(np.argsort(-s)[:k])
    def s_bm25(self, q, k=10): return self.top(self.bm.scores(q), k)
    def s_bge(self, q, k=10): return self.top(self.M('bge') @ qvec('bge', q), k)
    def s_potion(self, q, k=10): return self.top(self.M('potion') @ qvec('potion', q), k)
    def s_graph(self, q, k=10):
        s = self.bm.scores(q); seeds = self.top(s, 10)
        mx = s[seeds[0]] or 1.0
        score = {i: s[i]/mx for i in seeds}
        for i in seeds:
            for j in self.adj.get(i, ()):
                score[j] = score.get(j,0) + 0.5*s[i]/mx/ max(1, len(self.adj[i])**0.5)
        return sorted(score, key=lambda i:-score[i])[:k]
    def s_taxonomy(self, q, k=10):
        M = self.M('bge'); v = qvec('bge', q)
        if not hasattr(self, '_cent'):
            self._cent = {dm: M[self.domarr==dm].mean(0) for dm in self.doms}
        ds = sorted(self.doms, key=lambda dm: -float(self._cent[dm] @ v))[:3]
        allow = np.isin(self.domarr, ds) | ~np.isin(self.domarr, self.doms)
        return self.top(self.bm.scores(q, allow), k)
    ENG = ['phaser','cocos','monogame','xna','unity','godot','roblox','opengl','playcanvas','gdevelop','libgdx','unreal','pygame','love2d','three','babylon','directx','vulkan','sdl','sfml','construct','gamemaker','defold','bevy','webgl']
    def engine_allow(self, q):
        head = q.split(':',1)[0].lower() if ':' in q[:60] else q.lower()
        es = [e for e in self.ENG if e in head]
        if not es: return None
        if not hasattr(self, '_dengine'):
            self._dengine = [(d['engine']+' '+d['name']).lower() for d in self.docs]
        return np.array([any(e in de for e in es) or self.docs[i]['engine'] in ('core','','any','multi') for i,de in enumerate(self._dengine)])
    def s_engine_bm25(self, q, k=10):
        return self.top(self.bm.scores(q, self.engine_allow(q)), k)
    def s_engine_hybrid(self, q, k=10):
        al = self.engine_allow(q)
        b = self.top(self.bm.scores(q, al), 50)
        e = self.M('bge') @ qvec('bge', q)
        if al is not None: e = np.where(al, e, -1e9)
        return rrf(b, self.top(e, 50))[:k]
    def s_qr_fts5(self, q, k=10):
        """Current production lexical path: scripts/qr.py PreflightIndex.search (SQLite FTS5 bm25)."""
        if not hasattr(self, '_qr'):
            sys.path.insert(0, str(REPO/'scripts'))
            import qr as _qrmod
            self._qrmod = _qrmod; self._qr = _qrmod.open_index(REPO)
        rows = self._qr.search(self._qrmod._toks(q), k * 3)
        out = []
        for rid, _s in rows:
            r = self._qr.db.execute("SELECT id FROM nodes WHERE rid=?", (rid,)).fetchone()
            if r and r[0] in self.idx and self.idx[r[0]] not in out: out.append(self.idx[r[0]])
        return out[:k]
    def s_fts5_bge_rrf(self, q, k=10):
        return rrf(self.s_qr_fts5(q, 50), self.s_bge(q, 50))[:k]
    def s_fts5_rerank(self, q, k=10):
        return rerank(q, rrf(self.s_qr_fts5(q, 30), self.s_bge(q, 30))[:30], self.docs)[:k]
    def s_hybrid_rrf(self, q, k=10):
        return rrf(self.s_bm25(q,50), self.s_bge(q,50))[:k]
    def s_hybrid_rerank(self, q, k=10):
        return rerank(q, rrf(self.s_bm25(q,30), self.s_bge(q,30))[:30], self.docs)[:k]
    def s_graph_hybrid(self, q, k=10):
        return rrf(self.s_hybrid_rrf(q,30), self.s_graph(q,30))[:k]

STRATS = ['bm25','bge','potion','graph','taxonomy','hybrid_rrf','hybrid_rerank','graph_hybrid','engine_bm25','engine_hybrid','qr_fts5','fts5_bge_rrf','fts5_rerank']

def run(strats, qfile):
    C = Council(); qs = json.load(open(qfile))
    if isinstance(qs, dict): qs = qs['queries']
    res = {}
    for st in strats:
        fn = getattr(C, 's_'+st); fn(qs[0]['query'])  # warm (model load / cache)
        rows=[]; lat=[]
        for q in qs:
            t=time.perf_counter(); r = fn(q['query'], 10); lat.append((time.perf_counter()-t)*1000)
            rows.append({'qid': q['qid'], 'top': [C.docs[i]['id'] for i in r]})
        res[st] = {'rankings': rows, 'latency_ms_median': round(statistics.median(lat),2), 'latency_ms_p95': round(sorted(lat)[int(.95*len(lat))-1],2)}
        print(st, 'median ms', res[st]['latency_ms_median'], flush=True)
    meta = {'corpus_nodes': len(C.docs), 'edges': len(C.edges), 'corpus_hash': corpus_hash(C.docs)}
    return res, meta, C

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('cmd'); ap.add_argument('--strategies', default=','.join(STRATS)); ap.add_argument('--queries', default=str(HERE/'BENCH_v1.json')); ap.add_argument('--out', default=str(HERE/'results/run.json'))
    a = ap.parse_args()
    if a.cmd == 'run':
        res, meta, C = run(a.strategies.split(','), a.queries)
        Path(a.out).parent.mkdir(exist_ok=True)
        json.dump({'meta': meta, 'results': res}, open(a.out,'w'))
        print(json.dumps(meta))
