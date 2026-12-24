"""Builds Master_Triangle_Table.html: every triangle of every transcribed survey in one table, filterable and sortable,
with the sigma analysis of Goose's pre-declared rule run live on the filtered set.
Source: theorema-egregium raw_excess/data.js (observed sums, sea-level-reduced sums, computed excess, areas, use flags)."""
import json, re, shutil, subprocess, pathlib
R = pathlib.Path(__file__).resolve().parents[1]
RAWD = pathlib.Path.home() / "claude/theorema-egregium/raw_excess"
DATA = json.loads(subprocess.run(
    ["node", "-e", f"global.window={{}};eval(require('fs').readFileSync('{RAWD}/data.js','utf8'));process.stdout.write(JSON.stringify(window.DATA))"],
    capture_output=True, text=True, check=True).stdout)
# surveys transcribed in this repository: rows in the same format, with stations and triangles for the map
EXTRA = [json.loads(f.read_text()) for f in sorted((R / "surveys").glob("*.json"))]
DATA += EXTRA
# replaced by a fuller transcription of the same book in surveys/
SUPERSEDED = {"struve_arc", "france_meridian_delambre"}
DATA = [d for d in DATA if d["id"] not in SUPERSEDED]
TIER = {"printed sides": "A", "one printed side and the angles": "B", "printed positions": "C"}
ARCS = pathlib.Path.home() / "claude/gauss_egregium/project_sources/arcs_parallel"
num = lambda x: float(str(x).replace("+", "").replace("−", "-").replace(",", ".").replace(" ", ""))
sec = lambda a: (lambda d, m, s: int(d) * 3600 + int(m) * 60 + num(s))(*re.findall(r"[\d.,]+", a)[:3]) + (0.5 if a.endswith(" 1/2") else 0)
GR = 3240.0  # arcseconds per grade


def dms(t):
    """arcseconds -> 'd m s.ss'"""
    t = round(t, 3)
    return f"{int(t // 3600)} {int(t % 3600 // 60)} {f'{t % 60:.3f}'.rstrip('0').rstrip('.')}"


def total(v):
    """sum of a printed correction column; None when an entry is missing"""
    try:
        return round(sum(num(x) for x in v if x != ""), 4)
    except (TypeError, ValueError):
        return None


def angles(sid, r, t):
    """-> (observed angles 'd m s', source code, how each was obtained, total change printed in the book, print note)
    P = observed angle printed, D = difference of two printed observed directions, R = printed adjusted angle with the printed correction removed"""
    a, t = r["ang"], t or {}
    if r.get("src"):
        return a, r["src"], r["how"], r["pc"]
    if sid == "australia_nsw":
        d = [re.findall(r"(\d+ \d+ [\d.]+)", x) for x in a]
        return [dms((sec(x) - sec(y)) % 1296000) for x, y in d], "D", "Angle = printed direction − printed direction (station-adjusted).", None
    if sid == "britain_ireland52n":
        by = "printed excess + printed Error of triangle" if t.get("error_printed", "").find("?") < 0 else "station bearings"
        pc = total([t["error_printed"]]) if "?" not in t["error_printed"] else None
        if not t["angles_observed_printed"]:
            return a, "S", "Corrected angles as printed; the bearings of one station are not in the pages read. Observed sum = printed excess + printed Error of triangle.", None if pc is None else -pc
        return t["angles_observed_printed"], "D", f"Angle = difference of two printed station bearings. Observed sum = {by}. The book tabulates the corrected angles.", None if pc is None else -pc
    if sid.startswith("india_gts_") and "longitudinal" in sid:
        tot = [re.search(r"total ([+-][\d.]+)", x) for x in a]
        return t["angles_observed_printed"], "R", "Observed angle = printed corrected plane angle + printed excess − printed total correction. It equals the angle C printed in the Observed Angles tables.", total([x.group(1) for x in tot]) if all(tot) else None
    if sid == "france_paris_parallel":
        g = [num("".join(re.match(r"([\d. ]+?) gr", x).group(1).split()).replace(".", "", 9)) / 1e5 * GR for x in a]
        if "chords" in a[0]:
            return [dms(x) for x in g], "R", "Chord angles as printed, which carry the observation error. Observed excess = chord sum − 180° + printed spherical excess.", None
        e = r["se"] - r["raw"]  # = − erreur, printed once per triangle and removed in thirds (Puissant 1832, p. 52)
        return [dms(x - e / 3) for x in g], "R", "Observed angle = printed angle sphérique + one third of the printed erreur (Puissant 1832, p. 52).", round(e, 4)
    if sid == "europe52n":
        out = []
        for x in a:
            f, o = sec(x), num(re.search(r"observed ([\d,]+)", x).group(1))
            b = f - f % 60 + o
            out.append(dms(min((b - 60, b, b + 60), key=lambda y: abs(y - f))))
        return out, "P", "Observed seconds as printed beside the final angle.", total([re.search(r"v ([+-]?[\d,]+)", x).group(1) for x in a])
    if sid == "france_meridian_delambre":
        sph = [sec(re.search(r"spherical (.*)\)", x).group(1)) for x in a]
        return [dms(sec(x)) for x in a], "P", "Observed angle as printed.", round((sum(sph) - sum(sec(x) for x in a) + 1800) % 3600 - 1800, 4)
    if sid == "england50n_ordnance":
        return [dms(sec(x.split(";")[0])) for x in a], "P", "Observed angle as printed.", None
    if sid == "australia_tasmania":
        return [dms(sec(x)) for x in a], "P", "Observed angle as printed.", None
    pc = None
    if sid == "struve_arc":
        pc = total([t["correction_printed"]])
    elif sid == "south_africa_gill":
        pc = total(t["figural_corrections_printed"] + t["circuit_corrections_printed"])
    elif sid in ("us39n", "us_eastern_oblique_arc", "cape_maclear_arc"):
        pc = total(t["corrections_printed"])
    return [str(x) for x in a], "P", "Observed angle as printed.", pc


# rows where the printed angles, sum or corrections do not add up: the slip in the printed table
SLIP = {("us39n", "1-22"): "Mahon: 45.26 − 2.35 = 42.91, printed 43.91. The angle sums agree with 43.91.",
        ("us39n", "8-36"): "Excess total printed 1.48. The three printed parts sum to 1.58.",
        ("us_eastern_oblique_arc", "2-53"): "Wooster: correction printed −0.29. 59.13 to 59.42 needs +0.29.",
        ("us_eastern_oblique_arc", "6-11"): "Paris: correction printed −0.10. 47.97 to 48.07 needs +0.10.",
        ("south_africa_gill", "17"): "Wedza: observed 52.38 + 0.08 does not give the printed final 56.46.",
        ("us39n", "3-25"): "Cherry Ridge: degrees printed 20. The printed sum and sides need 28.",
        ("us39n", "10-33"): "Ibepah: degrees printed 10. The printed sum and excess need 110.",
        ("us_eastern_oblique_arc", "2-16"): "Mount Pleasant: degrees printed 19. The spherical angle and the sides need 91.",
        ("france_meridian_delambre", "DM.41"): "Montlhéri: degrees printed 45. The printed sum and spherical angle need 65.",
        ("india_gts_great_arc", "lambton1816b-10"): "Third angle: degrees printed 41. The printed sum and calculated angle need 44.",
        ("india_gts_great_arc", "lambton1820-23"): "Inpahgutt: degrees printed 42. The printed sum and calculated angle need 48.",
        ("india_gts_peninsula_1811", "lambton1811-71"): "Cheetkul Hill: seconds printed 15.16. The printed sum needs 45.16.",
        ("india_gts_peninsula_1811", "lambton1811-82"): "Hannabetta: seconds printed 34.00. The printed sum needs 35.00.",
        ("russia47n", "M1"): "Peresechino: seconds printed 50.97. The printed sum needs 50.37."}
# page boxes found by matching the printed angle digits to the page, for rows without a box in the source data
BOXES = json.loads((R / "build/page_boxes.json").read_text())
# Schott (1900, 1902) pages: boxes set from the printed rows by build/schott_boxes.py
SCHOTT = json.loads((R / "build/schott_boxes.json").read_text())
# boxes corrected against the printed angles, found by build/check_boxes.py
SCHOTT |= json.loads((R / "build/box_fixes.json").read_text())


def computed(sid, r):
    """True when the book marks one angle of the triangle as computed (concluded), not measured"""
    a = " ".join(str(x) for x in r.get("ang") or [])
    return (sid in ("us39n", "us_eastern_oblique_arc") and ".." in a) or (sid == "france_meridian_delambre" and "register p. *" in a) \
        or (sid == "france_paris_parallel" and "conclu" in (r.get("basis") or ""))


def shot(sid, r):
    """page image of the row, as a path under sim/img"""
    if not r.get("img"):
        return ""
    if (R / "sim/img" / r["img"]).exists():
        return r["img"]
    src, name = RAWD / r["img"], f"{sid}/{pathlib.Path(r['img']).stem}.webp"
    dst = R / "sim/img" / name
    if not dst.exists():
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(src, dst)
    return name


surveys, rows, sumbad, pcbad, APA = [], [], [], [], []
for d in DATA:
    if d["id"] == "us39n_colorado_raw":
        continue
    si = len(surveys)
    surveys.append(dict(id=d["id"], t=d["title"], y=d.get("years") or "", ref=(d.get("refs") or [""])[0]))
    tf = ARCS / d["id"] / "triangles_full.json"
    full = json.loads(tf.read_text())["triangles"] if tf.exists() else []
    aligned = len(full) == len(d.get("rows") or [])
    for i, r in enumerate(d.get("rows") or []):
        raw, obs, se = r.get("raw"), r.get("obs"), r.get("se")
        after = obs if obs is not None else raw
        used = r.get("use") and raw is not None
        fa = None if se is None or after is None else round(se - after, 4)
        ang, src, how, pc = angles(d["id"], r, full[i] if aligned else None) if used else (r.get("ang") or [], "", "", None)
        comp = not used and (computed(d["id"], r) or re.search("(is|are) computed", r.get("why") or "") is not None)
        if r.get("apa") and r["apa"] not in APA:
            APA.append(r["apa"])
        note = r.get("note") or SLIP.get((d["id"], r["id"]), "")
        if used:
            off = 0 if src == "S" else sum(sec(x) for x in ang) - 648000 - raw
            if obs is not None and abs(obs - raw) > 1e-9 and src == "P":  # U.S. arcs: the triangle tables print the angles after the sea-level reduction
                src, how = "L", "Angle as printed: station-adjusted, with the sea-level reduction applied. Angle sum − 180° = observed excess + sea-level reduction."
                off -= obs - raw
            if abs(off) > 0.05 and "Chord" not in how and not note:
                sumbad.append((d["id"], r["id"], round(off, 3)))
            if pc is not None and abs(pc - fa) > 0.0995 and not note:
                pcbad.append((d["id"], r["id"], pc, fa))
        rows.append([si, r.get("id") or "", r.get("v") or [], ang, round((r.get("area") or 0) / 1e6, 2),
                     TIER.get(r.get("ab") or "", "C"), raw,
                     None if obs is None or raw is None or abs(obs - raw) < 1e-9 else round(obs - raw, 4),
                     fa, se,
                     None if se is None or raw is None else round(raw - se, 4),
                     1 if r.get("use") and raw is not None else 0, "one angle is computed, not measured" if comp and not r.get("more") else r.get("why") or "", r.get("page") or "",
                     src, how, pc, note, r.get("printed") or (r.get("ang") if used and ang != r.get("ang") else 0),
                     shot(d["id"], r), SCHOTT.get(f'{d["id"]}|{r["id"]}') or r.get("box") or BOXES.get(f'{d["id"]}|{r["id"]}') or 0, APA.index(r["apa"]) if r.get("apa") else -1, 1 if comp else 0] + ([r["more"]] if r.get("more") else []))
# a triangle counts once: no two counted rows of different surveys may have the same three angles (within 0.1″)
seen, clash = {}, {}
for r in rows:
    if r[11] and len(r[3]) == 3:
        k = tuple(sorted(round(sum(float(x) * m for x, m in zip(re.findall(r"\d+(?:\.\d+)?", str(a)), (3600, 60, 1))), 1) for a in r[3]))
        o = seen.setdefault(k, r[0])
        if o != r[0]:
            pair = (surveys[o]["id"], surveys[r[0]]["id"]); clash[pair] = clash.get(pair, 0) + 1
assert not clash, f"the same triangles are counted in two surveys: {clash}"
# Schott (1900), p. 613: number of triangles with a closing error, by section
CLOSING = [("Eastern Shore series", 28), ("Allegheny series", 52), ("Ohio series", 44), ("Indiana series", 27), ("Illinois series", 28), ("Missouri series", 64),
           ("Missouri-Kansas series", 70), ("Kansas-Colorado series", 96), ("Rocky Mountain series", 23), ("Nevada-California series", 30), ("Western or Coast Range series", 23)]
us = [r for r in rows if surveys[r[0]]["id"] == "us39n"]
closing = []
for k, (name, printed) in enumerate(CLOSING, 1):
    sec_rows = [r for r in us if r[1].startswith(f"{k}-")]
    closing.append([name, len(sec_rows), sum(r[22] for r in sec_rows), printed])
    assert len(sec_rows) - closing[-1][2] == printed, closing[-1]
# chain geometry from the world map build: positions, corner angles and side lengths for every drawn triangle
W = json.loads(re.search(r"const D=(\{.*?\}), SV=", (R / "World_Triangulation_Map.html").read_text(), re.S).group(1))
CH = {}
for sv in W["surveys"]:
    CH[sv["id"]] = [dict(id=str(t["id"]), ll=[[round(a, 5), round(b, 5)] for a, b in t["ll"]], n=[c["name"] for c in t["corners"]],
                         a=[c["obs"] + (" .." if c["obs"] and not c["measured"] and ".." not in c["obs"] else "") for c in t["corners"]], s=[[x["a"], x["b"], x["m"], x.get("fa"), x.get("fb")] for x in t["sides"]]) for t in sv["tris"]]
land = json.load(open(R / "sim/world_countries.json"))
doc = (R / "build/master_template.html").read_text().replace("%DATA%", json.dumps(dict(s=surveys, r=rows, ch=CH, land=land, apa=APA, cl=closing), separators=(",", ":")))
(R / "Master_Triangle_Table.html").write_text(doc)
print(len(surveys), "surveys,", len(rows), "triangles,", sum(x[11] for x in rows), "with an observed sum")
print("angle sum differs from the listed observed excess by more than 0.05″:", sumbad)
print("printed change:", sum(x[16] is not None for x in rows), "rows; unexplained differences:", pcbad)
print("computed-angle triangles:", sum(r[22] for r in rows), "rows without a marked page box:", sum(not r[20] for r in rows))
