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
LINE = {}
for l in obs["lines"]:
    LINE[(l["a"], l["b"])] = l["observed_from_a"]; LINE[(l["b"], l["a"])] = l["observed_from_b"]
BASE = {frozenset(map(canon, b["side"].split(" - "))): b for b in based}

SP4 = C.SP4
pages = {}
def page(p, finds):
    """page image + highlight boxes (cached per page and phrase set)"""
    key = (p, tuple(finds))
    if key not in pages:
        scan, img = B.page_asset(SP4, p)
        ws = B.words(R / SP4["pdf"], scan)
        boxes, at = [], 0
        for ph in finds:
            bx, end = B.find(ws, ph, at)
            if not bx:
                bx, end = B.find(ws, ph, 0)
            boxes += bx; at = end if bx else at
        pages[key] = dict(page=p, scan=scan, img=f"build/pages/{img.name}", boxes=boxes)
    return pages[key]

tris, used_area, used_ex = [], [], []
for t in full:
    sec = t["section"].split(".")[0]; tid = f"{sec}-{t['no']}"
    r = rows.get(tid, {})
    ll = place(t["vertices"])
    corners = []
    for i, v in enumerate(t["vertices"]):
        a, b = [w for w in t["vertices"] if w != v]
        st = ST.get(canon(v)) or ST.get(v)
        measured = ".." not in t["angles_printed"][i]
        fa, fb = LINE.get((canon(v), canon(a))), LINE.get((canon(v), canon(b)))
        corners.append(dict(name=v, obs=t["angles_printed"][i], corr=t["corrections_printed"][i], sph=t["spherical_angles_printed"][i],
                            measured=measured, occupied=bool(st and st.get("occupied")),
                            when=(st or {}).get("occupied"), unseen=[x for x, f in ((a, fa), (b, fb)) if f is False or (not measured and f is None)]))
    sides = []
    for k, m in t["sides_m"].items():
        p, q = k.split("-", 1) if k.count("-") == 1 else next((k[:i], k[i + 1:]) for i in range(len(k)) if k[i] == "-" and k[:i] in t["vertices"])
        bs = BASE.get(frozenset((canon(p), canon(q))))
        sides.append(dict(a=p, b=q, m=m, base=bs and f"{bs['base']}: {bs['apparatus'].split(' (')[0]}",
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

bases = [dict(name=b["name"], ll=[[e["lat"], e["lon"]] for e in b["ends"]], m=b["length_m"], app=b["apparatus"].split(" (")[0])
         for b in json.load(open(SRC.parent / "bases/bases.json"))["records"] if b.get("survey") == "us39n" and len(b.get("ends", [])) == 2]
print(len(bases), "base lines")
states = json.load(open(R / "sim/us_states.json"))
doc = (R / "sim/map_template.html").read_text()
doc = doc.replace("%DATA%", json.dumps(dict(tris=tris, stations=stations, bases=bases, fit=fit, states=states,
                                            ref=SP4["harvard"] + " Available at: " + SP4["url"]), separators=(",", ":")))
(R / "Transcontinental_Triangulation_Map.html").write_text(doc)
