"""Builds Transcontinental_Triangulation_Map.html: every triangle of Schott (1900) Part III on a map; click a triangle or a
station for the printed values, whether each angle was measured, whether the triangle's observed sum exists and was used,
which sides are measured base lines, and the printed page with the entry highlighted.
Inputs (transcribed and cross-checked earlier): gauss_egregium arcs_parallel/us39n data.json, triangles_full.json,
observations.json, measured_sides.json; theorema-egregium raw_excess/data.js (use flags and areas)."""
import json, math, re, subprocess, sys, pathlib
R = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(R / "build"))
import build as B, content as C

SRC = pathlib.Path.home() / "claude/gauss_egregium/project_sources/arcs_parallel/us39n"
RAW = pathlib.Path.home() / "claude/theorema-egregium/raw_excess/data.js"
data = json.load(open(SRC / "data.json"))
full = json.load(open(SRC / "triangles_full.json"))["triangles"]
obs = json.load(open(SRC / "observations.json"))
based = json.load(open(SRC / "measured_sides.json"))["measured_sides"]
rows = {r["id"]: r for r in json.loads(subprocess.run(
    ["node", "-e", f"global.window={{}};eval(require('fs').readFileSync('{RAW}','utf8'));"
                   "process.stdout.write(JSON.stringify(window.DATA.find(d=>d.id=='us39n').rows))"],
    capture_output=True, text=True, check=True).stdout)}
for k, b in json.load(open(pathlib.Path(__file__).resolve().parents[1] / "build/schott_boxes.json")).items():   # boxes set from the printed rows by build/schott_boxes.py
    if k.startswith("us39n|"):
        rows[k.split("|")[1]]["box"] = b

ALIAS = dict(re.findall(r"'([^']+)' = ([A-Z][\w' .-]+?)(?:,| \(|\. )", data["notes"] if isinstance(data["notes"], str) else ""))
pos = {}
for s in data["stations"]:
    pos.setdefault(s["name"], []).append((s["lat"], s["lon"]))
canon = lambda n: ALIAS.get(n, n)

def place(names):
    """lat/lon for a triangle's vertices; duplicated names take the position closest to the other vertices"""
    out = []
    for n in names:
        c = pos[canon(n)]
        if len(c) > 1:
            others = [pos[canon(m)][0] for m in names if m != n]
            c = [min(c, key=lambda p: sum((p[0] - o[0]) ** 2 + (p[1] - o[1]) ** 2 for o in others))]
        out.append(c[0])
    return out

ST = {s["name"]: s for s in obs["stations"]}
STS = {}
for x in obs["stations"]:
    STS.setdefault(x["name"], []).append(x)

def rec(v, others):
    """station record; duplicated names take the record whose directions reach the triangle's other vertices"""
    c = STS.get(canon(v)) or STS.get(v) or []
    tgt = {canon(o) for o in others}
    return max(c, key=lambda x: sum(canon(d.get("to") or d.get("to_printed") or "") in tgt for d in x.get("directions") or []), default=None)

def dms_s(t):
    m = re.match(r"\s*(\d+)\s+(\d+)\s+([\d.]+)", t or "")
    return int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3]) if m else None

def fmt(x):
    x %= 1296000; d = int(x // 3600); m = int(x % 3600 // 60); return f"{d}° {m:02d}′ {x % 60:06.3f}″"

def lines_of(scan):
    ws = WS.get(scan) or WS.setdefault(scan, B.words(R / SP4["pdf"], scan))
    L = []
    for w in sorted(ws, key=lambda w: ((w[2] + w[4]) / 2, w[1])):
        if L and abs((w[2] + w[4]) / 2 - L[-1][0]) < 0.006:
            L[-1][1].append(w)
        else:
            L.append([(w[2] + w[4]) / 2, [w]])
    return [sorted(l[1], key=lambda w: w[1]) for l in L]

def has(line, name, strict=False):
    toks = [B.norm(t) for t in name.split() if B.norm(t)]
    ln = [w[0] for w in line]
    eq = lambda a, t: a == t if strict and len(t) <= 5 else B._sim(a, t)
    return any(all(i + j < len(ln) and eq(ln[i + j], t) for j, t in enumerate(toks)) for i in range(len(ln)))

def row_boxes(p, station, targets):
    """boxes: the station heading (name ... County) and the full rows of the target directions inside that station's block"""
    scan = B.scan_of(SP4, p)
    L = lines_of(scan)
    heads = [i for i, l in enumerate(L) if any(w[0] == "county" for w in l)]
    h = next((i for i in heads if has(L[i], station)), None)
    if h is None and heads:      # italic station name missing from the text layer: the heading whose block holds the targets
        blk = lambda i: L[i + 1:next((j for j in heads if j > i), len(L))]
        sc = {i: sum(any(has(l, t) for l in blk(i)) for t in targets) for i in heads}
        best = max(sc, key=sc.get)
        before = sum(any(has(l, t) for l in L[:heads[0]]) for t in targets)
        h = best if sc[best] > before else None
    start = h if h is not None else 0
    end = next((i for i in heads if i > start), len(L))
    box = lambda ws: [round(min(w[1] for w in ws), 4), round(min(w[2] for w in ws), 4), round(max(w[3] for w in ws), 4), round(max(w[4] for w in ws), 4)]
    out = []
    if h is not None:
        k = next(j for j, w in enumerate(L[h]) if w[0] == "county")
        out.append(box(L[h][:k + 1]))
    for t in targets:
        r = next((L[i] for i in range(start + 1, end) if has(L[i], t)), None)
        if r:
            out.append(box(r))
    return out

def corner_cite(st, v, a, b):
    """the station abstract pages with the heading and the two direction rows of this angle highlighted"""
    if not st:
        return None
    hp = int(re.search(r"p\. (\d+)", st["source"])[1])
    dirs = []
    for o in (a, b):
        d = next((d for d in st.get("directions") or [] if canon(d.get("to") or d.get("to_printed") or "") == canon(o)), None)
        dirs.append(d)
    want = {hp: []}
    for d in dirs:
        if d:
            dp = int(re.search(r"\d+", d.get("page") or f"p. {hp}")[0])
            want.setdefault(dp, []).append(d.get("to_printed") or d.get("to"))
    pgs = []
    for p_, tg in sorted(want.items()):
        pg_ = page(p_, [])
        bx = row_boxes(p_, st.get("name_printed") or v, tg)
        if any("omputed" in (d.get("note") or "") for d in dirs if d):
            bx += B.find(WS[B.scan_of(SP4, p_)], "Computed value", 0)[0]
        pgs.append(dict(pg_, boxes=bx))
    out = dict(pages=pgs,
               dirs=[dict(to=o, v=d and d.get("value_printed"), fin=d and d.get("final_seconds_printed"), fig=d and d.get("correction_figure_adjustment"),
                          note=d and (d.get("note") or ""), who=d and d.get("observer"), when=d and d.get("dates")) for o, d in zip((a, b), dirs)])
    va, vb = (dms_s(d and d.get("value_printed")) for d in dirs)
    if va is not None and vb is not None and all(d and "omputed" not in (d.get("note") or "") and "only degrees" not in (d.get("note") or "") for d in dirs):
        out["diff"] = fmt(abs(vb - va)) if abs(vb - va) <= 648000 else fmt(1296000 - abs(vb - va))
    return out

LINE = {}
for l in obs["lines"]:
    LINE[(l["a"], l["b"])] = l["observed_from_a"]; LINE[(l["b"], l["a"])] = l["observed_from_b"]
BASE = {frozenset(map(canon, b["side"].split(" - "))): b for b in based}

SP4 = C.SP4
pages, WS = {}, {}
def page(p, finds):
    """page image + highlight boxes (cached per page and phrase set)"""
    key = (p, tuple(finds))
    if key not in pages:
        scan, img = B.page_asset(SP4, p)
        ws = WS.get(scan) or WS.setdefault(scan, B.words(R / SP4["pdf"], scan))
        boxes, at = [], 0
        for ph in finds:
            bx, end = B.find(ws, ph, at)
            if not bx:
                bx, end = B.find(ws, ph, 0)
            boxes += bx; at = end if bx else at
        pages[key] = dict(page=p, scan=scan, img=f"build/pages/{img.name}", boxes=boxes)
    return pages[key]

def row_page(p_, name):
    """page with the first text line naming `name` highlighted across its full width"""
    L = lines_of(B.scan_of(SP4, p_))
    r = next((l for l in L if has(l, name, True)), None)
    bx = [[round(min(w[1] for w in r), 4), round(min(w[2] for w in r), 4), round(max(w[3] for w in r), 4), round(max(w[4] for w in r), 4)]] if r else []
    return dict(page(p_, []), boxes=bx)

BREC = [b for b in json.load(open(SRC.parent / "bases/bases.json"))["records"] if b.get("survey") == "us39n" and b.get("type") == "base"]
bases = []
for b in BREC:
    pr = [int(x) for x in re.findall(r"\d+", " ".join(b.get("pages") or []))]
    first = pr[1] if len(pr) > 1 else (pr[0] if pr else None)
    bases.append(dict(name=b["name"], ll=[[e["lat"], e["lon"]] for e in b["ends"]], m=b["length_m"], printed=b.get("length_printed"),
                      app=b.get("apparatus"), dates=b.get("dates"), who=b.get("observers"), pe=b.get("probable_error_printed"),
                      red=b.get("reductions"),
                      second="; ".join(f"{x.get('apparatus')}: {x.get('length_printed') or 'partial'}" for x in b.get("second_measurements") or []) if isinstance(b.get("second_measurements"), list) else b.get("second_measurements"), pages=", ".join(b.get("pages") or []),
                      net=[[canon(x) for x in l] for l in b.get("net_lines") or []],
                      netll={canon(x["name"]): [x["lat"], x["lon"]] for x in b.get("net_stations") or []},
                      cite=[row_page(54, b["name"].replace(" Base", ""))] + ([row_page(first, b["name"])] if first else [])))
NETLINE = {frozenset(l): b["name"] for b in bases for l in b["net"]}
LON = sorted((sum(e[1] for e in b["ll"]) / 2, b["name"]) for b in bases)
def bracket(lls):
    """the base nets east and west of a triangle along the chain"""
    x = sum(p[1] for p in lls) / 3
    west = [n for lo, n in LON if lo <= x]; east = [n for lo, n in LON if lo > x]
    return (west[-1] if west else None), (east[0] if east else None)
tris, used_area, used_ex = [], [], []
for t in full:
    sec = t["section"].split(".")[0]; tid = f"{sec}-{t['no']}"
    r = rows.get(tid, {})
    ll = place(t["vertices"])
    corners = []
    for i, v in enumerate(t["vertices"]):
        a, b = [w for w in t["vertices"] if w != v]
        st = rec(v, (a, b))
        measured = ".." not in t["angles_printed"][i]
        fa, fb = LINE.get((canon(v), canon(a))), LINE.get((canon(v), canon(b)))
        corners.append(dict(name=v, obs=t["angles_printed"][i], corr=t["corrections_printed"][i], sph=t["spherical_angles_printed"][i],
                            measured=measured, occupied=bool(st and st.get("occupied")),
                            when=(st or {}).get("occupied"), unseen=[x for x, f in ((a, fa), (b, fb)) if f is False or (not measured and f is None)],
                            cite=corner_cite(st, v, a, b)))
    sides = []
    for k, m in t["sides_m"].items():
        p, q = k.split("-", 1) if k.count("-") == 1 else next((k[:i], k[i + 1:]) for i in range(len(k)) if k[i] == "-" and k[:i] in t["vertices"])
        bs = BASE.get(frozenset((canon(p), canon(q))))
        net = NETLINE.get(frozenset((canon(p), canon(q))))
        w_, e_ = bracket(ll)
        how = (f"measured: {bs['base']}, {bs['apparatus'].split(' (')[0]}" if bs else
               f"in the {net} net: computed from the {net} through the net's measured angles" if net else
               f"carried through the measured angles from the base nets at the ends of this section: {e_ or '-'} (east) and {w_ or '-'} (west)")
        sides.append(dict(a=p, b=q, m=m, base=bool(bs), how=how,
                          fa=LINE.get((canon(p), canon(q))), fb=LINE.get((canon(q), canon(p)))))
    use = bool(r.get("use"))
    if use:
        used_area.append(r["area"] / 1e6); used_ex.append(r["raw"])
    pg = int(t["page"])
    tris.append(dict(id=tid, series=t["section"], no=t["no"], ll=ll, corners=corners, sides=sides,
                     sum=t["angle_sum_printed"], se=t["spherical_excess_printed"], raw=r.get("raw"), area=r.get("area", 0) / 1e6,
                     use=use, why=r.get("why"), note=t.get("note") or "",
                     pg=dict(page(pg, []), boxes=[r["box"]] if r.get("box") else [])))

# station records: abstract page with the station's heading highlighted
stations = []
for n, ps in pos.items():
    st = ST.get(n)
    rec = dict(name=n, ll=ps[0], occupied=bool(st and st.get("occupied")))
    if st:
        m = re.search(r"p\. (\d+)", st.get("source") or "")
        rec.update(when=st.get("occupied"), who=st.get("observers"), inst=st.get("instrument"), pe=st.get("probable_error"),
                   series=st.get("series"),
                   dirs=[dict(to=d.get("to") or d.get("to_printed"), v=d.get("value_printed"), note=(d.get("note") or "")[:160])
                         for d in st.get("directions") or []],
                   pg=page(int(m.group(1)), [(st.get("name_printed") or n) + " County"] + (["Computed value"] if any("omputed" in (d.get("note") or "") for d in st.get("directions") or []) else [])) if m else None)
    stations.append(rec)

# least-squares fit through the origin, excess = k * area, R = sqrt(rho / k)
k = sum(a * e for a, e in zip(used_area, used_ex)) / sum(a * a for a in used_area)
res = [e - k * a for a, e in zip(used_area, used_ex)]
sk = math.sqrt(sum(x * x for x in res) / (len(res) - 1) / sum(a * a for a in used_area))
Rkm = math.sqrt(206264.806 / k); sR = Rkm * sk / (2 * k)
fit = dict(n=len(used_area), R=Rkm, sR=sR, rms=math.sqrt(sum(x * x for x in res) / len(res)))
print(f"{len(tris)} triangles, {fit['n']} used: R = {Rkm:,.0f} +- {sR:,.0f} km, rms {fit['rms']:.2f}\"; "
      f"{sum(not c['measured'] for t in tris for c in t['corners'])} unmeasured corners; {len(pages)} page images")

print(len(bases), "base lines")
if __name__ == "__main__":
  states = json.load(open(R / "sim/us_states.json"))
  doc = (R / "sim/map_template.html").read_text()
  doc = doc.replace("%DATA%", json.dumps(dict(tris=tris, stations=stations, bases=bases, fit=fit, states=states,
                                            ref=SP4["harvard"] + " Available at: " + SP4["url"]), separators=(",", ":")))
  (R / "Transcontinental_Triangulation_Map.html").write_text(doc)
