"""Builds World_Triangulation_Map.html: every transcribed survey (gauss_egregium arcs_parallel/<id>/data.json, observations.json,
bases/bases.json; theorema-egregium raw_excess/data.js for the observed sums, areas, use flags and page shots).
The US 39th-parallel arc comes from build_map.py with its page-level highlights; the other surveys use the transcription shots."""
import json, math, re, subprocess, sys, pathlib, shutil
from concurrent.futures import ThreadPoolExecutor
R = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(R / "sim")); sys.path.insert(0, str(R / "build"))
import place as PL
ARCS = pathlib.Path.home() / "claude/gauss_egregium/project_sources/arcs_parallel"
RAWD = pathlib.Path.home() / "claude/theorema-egregium/raw_excess"
IMG = R / "sim/img"; IMG.mkdir(parents=True, exist_ok=True)

DATA = {d["id"]: d for d in json.loads(subprocess.run(
    ["node", "-e", f"global.window={{}};eval(require('fs').readFileSync('{RAWD}/data.js','utf8'));process.stdout.write(JSON.stringify(window.DATA))"],
    capture_output=True, text=True, check=True).stdout)}
BASES = json.load(open(ARCS / "bases/bases.json"))["records"]
EXTRA = {d["id"]: d for d in (json.loads(f.read_text()) for f in sorted((R / "surveys").glob("*.json")))}   # transcribed in this repository
DATA.update(EXTRA)
for k, b in [kb for f in ("schott_boxes", "box_fixes") for kb in json.loads((R / f"build/{f}.json").read_text()).items()]:   # boxes set from the printed rows
    sid, tid = k.split("|")
    next(r for r in DATA[sid]["rows"] if str(r["id"]) == tid)["box"] = b
for k in ("struve_arc", "france_meridian_delambre"):   # replaced by a fuller transcription in surveys/
    DATA.pop(k)
for d in EXTRA.values():
    BASES += d["bases"]
JOBS = []   # (src, dst) image conversions

def asset(src, sid):
    """copy/convert one page shot into sim/img/<survey>/ as webp; returns the path used by the page"""
    src = pathlib.Path(src)
    dst = IMG / sid / (src.stem + ".webp")
    if not dst.exists():
        JOBS.append((src, dst))
    return f"sim/img/{sid}/{dst.name}"

def text(x):
    return x.get("text") if isinstance(x, dict) else x

GEN = r"\b(station|hill|h|p|and|dg|droog|signal|sur|le|la|du|de|clocher|tower|tour|mount|mt|or|s|e|end|of|the|base)\b"
def core(n):
    n = re.sub(r"\(.*?\)", " ", n.lower().replace("*", " "))
    n = re.sub(r"[^a-zà-ÿ ]", " ", n)
    return " ".join(w for w in re.sub(GEN, " ", n).split())

def resolver(pos):
    """station-name lookup that tolerates the spelling of the triangle tables (unique core-name matches only)"""
    by = {}
    for n in pos:
        by.setdefault(core(n), []).append(n)
        if core(n):
            by.setdefault("1:" + core(n).split()[0], []).append(n)
    def get(v):
        if v in pos:
            return pos[v]
        for k in (core(v), "1:" + (core(v).split() or [""])[0]):
            c = by.get(k)
            if c and len(set(c)) == 1:
                return pos[c[0]]
        return None
    return get

def angle_of(t, r, k, v):
    """printed angle at corner k: the excess table's per-corner value, else the transcription in its survey's format"""
    if isinstance(r.get("ang"), list) and len(r["ang"]) == 3 and r.get("v") and v in r["v"]:
        return str(r["ang"][r["v"].index(v)] or "")
    a = t.get("angles_printed")
    if isinstance(a, list):
        return str(a[k] if k < len(a) else "")
    if isinstance(a, dict):
        x = a.get(v)
        if x is None:
            x = next((d.get(v) for d in a.values() if isinstance(d, dict) and v in d), None)
        if isinstance(x, dict):
            x = x.get("observed") or x.get("mean") or next((y for y in x.values() if y), "")
        return str(x or "")
    return ""

def datafile(sid):
    """transcription of one survey (Delambre's stations and triangles are in review.json)"""
    f = ARCS / sid
    return f / "data.json" if (f / "data.json").exists() else f / "review.json"

def survey(sid):
    d = DATA[sid]; f = ARCS / sid
    data = EXTRA[sid]["data"] if sid in EXTRA else json.load(open(datafile(sid)))
    obs = json.load(open(f / "observations.json")) if (f / "observations.json").exists() else {"stations": [], "lines": []}
    pos, CALCPOS = {}, set()
    for s in data["stations"]:
        la, lo = s.get("lat"), s.get("lon")
        if la is None and s.get("lat_calc_for_map") is not None:
            la, lo = s["lat_calc_for_map"], s["lon_calc_for_map"]; CALCPOS.add(s["name"])
        if la is not None and lo is not None:
            pos.setdefault(s["name"], (la, lo))
    alias, placed = PL.place(data["triangles"], pos, resolver(pos))
    pos.update(placed); CALCPOS |= set(placed)
    ST = {}
    for s in obs.get("stations", []):
        ST.setdefault(s["name"], s)
    LINE = {}
    for l in obs.get("lines", []):
        LINE[(l["a"], l["b"])] = l.get("observed_from_a"); LINE[(l["b"], l["a"])] = l.get("observed_from_b")
    rows = list(d["rows"])
    byset = {}
    for r in rows:
        byset.setdefault(frozenset(r["v"]), []).append(r)
    bases = [b for b in BASES if b.get("survey") == sid and b.get("type") == "base" and len(b.get("ends") or []) == 2]
    netline = {frozenset(l): b["name"] for b in bases for l in b.get("net_lines") or []}
    measured = {frozenset(b["name"] for b in []): None}
    endpair = {frozenset(e["name"] for e in b["ends"]): b for b in bases}
    tris, skipped = [], []
    for i, (t, al) in enumerate(zip(data["triangles"], alias)):
        cand = byset.get(frozenset(t["vertices"])) or []
        r = cand.pop(0) if cand else (rows[i] if i < len(rows) else {})
        ll = [pos.get(al[v]) for v in t["vertices"]]
        if any(p_ is None or None in p_ for p_ in ll):
            skipped.append(" / ".join(t["vertices"])); continue
        corners = []
        for k, v in enumerate(t["vertices"]):
            a, b = [w for w in t["vertices"] if w != v]
            st = ST.get(v)
            ang = angle_of(t, r, k, v)
            meas = bool(ang) and ".." not in str(ang) and "register p. *" not in str(ang)   # * marks a computed angle in Delambre's table
            ang = re.sub(r" \(observed, register.*", "", str(ang))
            fa, fb = LINE.get((v, a)), LINE.get((v, b))
            cite = None
            if st:
                dirs = []
                for o in (a, b):
                    dd = next((x for x in st.get("directions") or [] if x.get("to") == o or o in (x.get("between") or [])), None)
                    dirs.append(dict(to=o, v=dd and dd.get("value_printed"), fig=dd and dd.get("correction_figure_adjustment"),
                                     fin=dd and dd.get("final_seconds_printed"), note=dd and ((dd.get("note") or "") + (" " + dd["readings"] if dd.get("readings") else "")).strip(),
                                     who=dd and dd.get("observer")))
                shots = []
                for sh in [st.get("shot")] + [x.get("shot") for x in st.get("directions") or [] if x.get("to") in (a, b)]:
                    if sh and (f / sh).exists() and sh not in shots:
                        shots.append(sh)
                pm = re.search(r"p+\.\s*([\w-]+)", st.get("source") or "")
                cite = dict(pages=[dict(page=st.get("source") or "", scan="", img=asset(f / sh, sid), boxes=[]) for sh in shots[:3]], dirs=dirs)
            corners.append(dict(name=v, obs=str(ang), corr=(t.get("corrections_printed") or ["", "", ""])[k] if t.get("corrections_printed") else "",
                                measured=meas, occupied=bool(st and st.get("occupied")), when=(st or {}).get("occupied"),
                                unseen=[x for x, fl in ((a, fa), (b, fb)) if fl is False], cite=cite))
        sides = []
        V = t["vertices"]
        pairs = [(*sorted(k, key=V.index), m) for k, m in PL.sides(t).items()]
        for p_, q_, m in pairs:
            if m is None:
                continue
            bs = endpair.get(frozenset((p_, q_))); net = netline.get(frozenset((p_, q_)))
            how = (f"measured: {bs['name']}, {(bs.get('apparatus') or '').split(' (')[0]}" if bs else
                   f"in the {net} net: computed from the {net} through the net's measured angles" if net else
                   "computed through the measured angles from the survey's base lines" + (f" ({', '.join(b['name'] for b in bases)})" if bases else ""))
            sides.append(dict(a=p_, b=q_, m=m, base=bool(bs), how=how, fa=LINE.get((p_, q_)), fb=LINE.get((q_, p_))))
        hav = lambda a, b: 2 * 6371000 * math.asin(math.sqrt(math.sin(math.radians(b[0] - a[0]) / 2) ** 2 +
                       math.cos(math.radians(a[0])) * math.cos(math.radians(b[0])) * math.sin(math.radians(b[1] - a[1]) / 2) ** 2))
        bad = [x for x in sides if x["m"] and abs(hav(ll[V.index(x["a"])], ll[V.index(x["b"])]) / float(x["m"]) - 1) > 0.03 and abs(hav(ll[V.index(x["a"])], ll[V.index(x["b"])]) - float(x["m"])) > 500]
        if bad:
            skipped.append(" / ".join(V) + " (placed positions disagree with the printed sides)"); continue
        img = r.get("img")
        pg = dict(page=r.get("page", t.get("page", "")), scan="", img=f"sim/img/{img}" if img and (IMG / img).exists() else asset(RAWD / img, sid) if img and (RAWD / img).exists() else "",
                  boxes=(r["box"] if isinstance(r["box"][0], list) else [r["box"]]) if r.get("box") else [])
        raw = r.get("raw"); se = r.get("se")
        tris.append(dict(id=r.get("id") or str(i + 1), series=t.get("section") or d.get("title"), no=t.get("no") or r.get("id") or i + 1, ll=ll,
                         corners=corners, sides=sides, sum=t.get("angle_sum_printed"), se=t.get("spherical_excess_printed"),
                         sev=se, raw=raw, area=(r.get("area") or 0) / 1e6, use=bool(r.get("use")) and raw is not None,
                         why=r.get("why"), note=t.get("note") or "", basis=r.get("basis"), pg=pg))
    stations = []
    for n, p_ in pos.items():
        st = ST.get(n)
        rec = dict(name=n, ll=p_, occupied=bool(st and st.get("occupied")), calcpos=n in CALCPOS)
        if st:
            sh = st.get("shot")
            rec.update(when=st.get("occupied"), who=st.get("observers"), inst=st.get("instrument"), pe=st.get("probable_error"),
                       series=st.get("signal") and f"Signal: {st['signal']}",
                       dirs=[dict(to=x.get("to") or (" / ".join(str(y) for y in x.get("between") or [] if y)), v=x.get("value_printed"), note=(x.get("note") or "")[:160])
                             for x in st.get("directions") or []],
                       pg=dict(page=st.get("source") or "", scan="", img=asset(f / sh, sid), boxes=[]) if sh and (f / sh).exists() else None)
        stations.append(rec)
    bl = [dict(name=b["name"], ll=[[e["lat"], e["lon"]] for e in b["ends"]], m=b.get("length_m"), printed=b.get("length_printed"),
               app=b.get("apparatus"), dates=b.get("dates"), who=b.get("observers"), pe=b.get("probable_error_printed"),
               red=b.get("reductions") if isinstance(b.get("reductions"), (str, dict)) else None,
               second="; ".join(f"{x.get('apparatus')}: {x.get('length_printed') or 'partial'}" for x in b.get("second_measurements") or [])
               if isinstance(b.get("second_measurements"), list) else b.get("second_measurements"),
               pages=", ".join(b.get("pages") or []) if isinstance(b.get("pages"), list) else b.get("pages"),
               net=[list(l) for l in b.get("net_lines") or []],
               netll={x["name"]: [x["lat"], x["lon"]] for x in b.get("net_stations") or []},
               cite=[dict(page=b.get("pages") and str(b["pages"]), scan="", img=asset(ARCS / "bases" / sh, sid), boxes=[])
                     for sh in (b.get("shots") or [])[:3] if isinstance(sh, str) and (ARCS / "bases" / sh).exists()])
          for b in bases if b.get("length_m")]
    return dict(id=sid, title=d.get("title"), years=d.get("years"), region=d.get("region"), summary=d.get("summary"),
                angle_status=text(d.get("angle_status")), excess_formula=text(d.get("excess_formula")),
                refs=d.get("refs") or [], tris=tris, stations=stations, bases=bl, skipped=skipped)


def us39n():
    import build_map as M
    s = survey("us39n")
    s.update(tris=M.tris, stations=M.stations, bases=M.bases, skipped=[])
    for t in s["tris"]:
        t.setdefault("sev", float(t["se"]) if t.get("se") not in (None, "") else None)
    return s


if __name__ == "__main__":
    out = []
    for sid in DATA:
        if sid not in EXTRA and not datafile(sid).exists():
            print("skip (no positions):", sid); continue
        s = us39n() if sid == "us39n" else survey(sid)
        out.append(s)
        print(f"{sid:30s} {len(s['tris']):4d} drawn, {len(s['skipped']):3d} without positions, {len(s['bases'])} bases")
    def conv(j):
        j[1].parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["magick", str(j[0]), "-resize", "1100x>", "-quality", "80", str(j[1])], check=True)
    with ThreadPoolExecutor(2) as ex:   # gentle on the machine
        list(ex.map(conv, {str(d): (s_, d) for s_, d in JOBS}.values()))
    print(len(JOBS), "images converted")
    world = json.load(open(R / "sim/world_countries.json"))
    doc = (R / "sim/world_template.html").read_text().replace("%DATA%", json.dumps(dict(surveys=out, world=world), separators=(",", ":")))
    (R / "World_Triangulation_Map.html").write_text(doc)
