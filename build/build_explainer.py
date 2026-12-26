#!/usr/bin/env python3
"""Builds Triangle_Excess_Explained.html from the data inside Master_Triangle_Table.html.
Usage: uv run --no-project --with numpy python build/build_explainer.py
Analysis rule: https://alanspaceaudits.github.io/theorema-egregium/goose/RULE.md"""
import base64
import json
import math
import re
import statistics as st
from pathlib import Path

import numpy as np

R = Path(__file__).resolve().parents[1]
RHO = 180 / math.pi * 3600          # arcseconds in one radian
K0 = RHO / 6371 ** 2                # arcseconds of excess per km2 on a 6,371 km sphere
TIER = {"A": 1, "B": .5, "C": .25}
below = lambda x: .5 * math.erfc(x / math.sqrt(2))   # share of a bell curve more than x sigma below its centre

page = (R / "Master_Triangle_Table.html").read_text()
D = json.JSONDecoder().raw_decode(page, re.search(r'\bD\s*=\s*(?=\{"s")', page).end())[0]
T = [dict(s=r[0], v=r[2], a=r[4], t=r[5], e=r[6], id=str(r[1])) for r in D["r"] if r[11] and r[6] is not None and (r[4] or 0) > 0]
by = {}
for t in T:
    by.setdefault(t["s"], []).append(t)


def sigma(u):
    k = sum(t["a"] * t["e"] for t in u) / sum(t["a"] ** 2 for t in u)
    r = [t["e"] - k * t["a"] for t in u]
    m = st.median(r)
    return 1.4826 * st.median(abs(x - m) for x in r)


SIG = {s: g for s, u in by.items() if len(u) >= 3 and (g := sigma(u))}
U = [dict(t, sg=SIG[t["s"]], snr=K0 * t["a"] / SIG[t["s"]]) for t in T if t["s"] in SIG]


def fit(u):
    a, e, s = (np.array([t[k] for t in u], float) for k in ("a", "e", "sg"))
    w = np.array([TIER[t["t"]] for t in u]) / s ** 2
    k = (w * a * e).sum() / (w * a * a).sum()
    r = e - k * a
    sk = math.sqrt(((w * a * r) ** 2).sum()) / (w * a * a).sum() * math.sqrt(max(1, ((r / s) ** 2).sum() / (len(u) - 1)))
    if k <= 0:
        return dict(R=None, sR=None, nsig=round(k / sk))
    rad = math.sqrt(RHO / k)
    return dict(R=round(rad), sR=round(rad * sk / 2 / k), nsig=round(k / sk))


def row(u):
    return dict(n=len(u), sv=len({t["s"] for t in u}), low=sum(t["e"] <= 0 for t in u), flat=len(u) / 2, sph=sum(below(t["snr"]) for t in u))


cuts = [dict(c=c, **row(g), **fit(g)) for c in (0, 1, 2, 3, 5) for g in [[t for t in U if t["snr"] >= c]]]
EDGE = (0, 50, 100, 200, 300, 500, 1000, 2000, 20000)
cls = [dict(lo=a, hi=b, **row(g), mean=st.mean(t["e"] for t in g), msph=st.mean(K0 * t["a"] for t in g), miss=st.median(abs(t["e"] - K0 * t["a"]) for t in g))
       for a, b in zip(EDGE, EDGE[1:]) for g in [[t for t in U if a <= t["a"] < b]]]
mur = next(t for t in U if t["v"][:2] == ["Mur", "Ménétréol"])
z = [(t["e"] - K0 * t["a"]) / t["sg"] for t in U]
zm = (mur["e"] - K0 * mur["a"]) / mur["sg"]
bourges = [t for t in U if t["s"] == mur["s"]]
sea = [abs(r[7]) for r in D["r"] if r[7] not in (None, "")]

# every figure typed in the template text is checked here
assert len(U) == 7844 and len(SIG) == 88 and len(bourges) == 79 and fit(bourges)["nsig"] == 4
assert (cuts[2]["n"], cuts[2]["low"], cuts[2]["sv"], cuts[3]["n"], cuts[3]["low"], cuts[3]["sv"]) == (2102, 16, 62, 1332, 0, 55)
assert (cuts[0]["low"], round(cuts[0]["sph"]), cuts[0]["nsig"], cuts[2]["R"], cuts[2]["sR"], cuts[2]["nsig"]) == (1624, 1539, 286, 6398, 11, 298)
assert (mur["e"], round(K0 * mur["a"], 2), round(mur["sg"], 2), round(zm, 1), round(mur["snr"], 1), round(mur["e"] / mur["sg"], 1)) == (-3.888, 5.85, 3.94, -2.5, 1.5, -1.0)
assert (sum(x <= zm for x in z), sum(x >= -zm for x in z)) == (157, 130), (sum(x <= zm for x in z), sum(x >= -zm for x in z))
assert (st.median(sea), max(sea), len(sea)) == (.02, 1.7, 226)
assert [round(100 * sum(abs(x) <= k for x in z) / len(z)) for k in (1, 2, 3)] == [67, 92, 98]
assert round(st.median(SIG.values()), 1) == 1.4 and round(1 / K0, 1) == 196.8
assert all(t["e"] > 0 for t in U if t["a"] >= 2000) and sum(t["a"] >= 2000 for t in U) == 389
best = sorted((fit(u) for s in SIG if len(u := [t for t in U if t["s"] == s]) >= 10), key=lambda f: -f["nsig"])[:12]
assert (min(f["R"] for f in best), max(f["R"] for f in best)) == (6291, 6500), best
tri, mi75 = math.sqrt(3) / 4, 75 * 2.589988
assert (round(tri, 3), round(tri * K0, 4), round(mi75), round(mi75 / tri), round(mi75 * K0, 2)) == (.433, .0022, 194, 449, .99)
dms = lambda d, m, s: d * 3600 + m * 60 + s
assert round(dms(22, 28, 45.269) + dms(78, 48, 45.563) + dms(78, 43, 39.198) - 648000, 3) == 70.030

pair = {frozenset(t["v"]): t["e"] for t in U if "Mulhacén" in t["v"] and "M'Sabiha" in t["v"]}   # share the line Mulhacén to M'Sabiha
assert (pair[frozenset(("M'Sabiha", "Mulhacén", "Tetica"))], pair[frozenset(("M'Sabiha", "Mulhacén", "Filhaoussen"))]) == (45.424, 70.03)
# 1879 predicted from the other surveys only
js = next(t["s"] for t in U if t["v"] == ["M'Sabiha", "Tetica", "Mulhacén"])
rest = [t for t in U if t["s"] != js]
wt = [TIER[t["t"]] / t["sg"] ** 2 for t in rest]
kr = sum(w * t["a"] * t["e"] for w, t in zip(wt, rest)) / sum(w * t["a"] ** 2 for w, t in zip(wt, rest))
got = [(round(t["a"]), round(kr * t["a"], 2), round(t["e"], 2), round(t["e"] - kr * t["a"], 2)) for t in U if frozenset(t["v"]) in pair]
assert len(rest) == 7840 and round(1 / kr, 1) == 198.7 and sorted(got) == [(8560, 43.07, 45.42, 2.35), (13920, 70.04, 70.03, -.01)], got
assert (cuts[0]["n"], cuts[0]["R"], cuts[0]["sR"], cuts[2]["n"], cuts[2]["low"]) == (7844, 6401, 11, 2102, 16)
assert [round(100 * (c["n"] - c["low"]) / c["n"]) for c in cls] == [51, 64, 70, 80, 88, 95, 99, 100]
short = lambda s: re.split(r"[(:]", s)[0].strip().rstrip(",")
used = sorted(SIG)
data = dict(K0=K0, cuts=cuts, cls=cls, s=[[short(D["s"][s]["t"]), round(SIG[s], 3)] for s in used],
            p=[[round(t["a"], 1), round(t["e"], 2), used.index(t["s"]), "–".join(t["v"])] for t in sorted(U, key=lambda t: t["a"])])
font = base64.b64encode((R / "build/fonts/Overpass_latin.woff2").read_bytes()).decode()
out = (R / "build/explainer_template.html").read_text().replace("%FONT%", font).replace("%DATA%", json.dumps(data, ensure_ascii=False, separators=(",", ":")))
for f in re.findall(r'src="(sim/[^"]+)"', out):
    assert (R / f).exists(), f
(R / "Triangle_Excess_Explained.html").write_text(out)
print("built", len(out) // 1024, "KB;", *[f"cut {c['c']}: {c['n']}/{c['low']} R {c['R']}±{c['sR']} {c['nsig']}σ;" for c in cuts])
