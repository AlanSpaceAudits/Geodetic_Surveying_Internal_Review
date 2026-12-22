"""Builds Master_Triangle_Table.html: every triangle of every transcribed survey in one table, filterable and sortable,
with the sigma analysis of Goose's pre-declared rule run live on the filtered set.
Source: theorema-egregium raw_excess/data.js (observed sums, sea-level-reduced sums, computed excess, areas, use flags)."""
import json, subprocess, pathlib
R = pathlib.Path(__file__).resolve().parents[1]
RAWD = pathlib.Path.home() / "claude/theorema-egregium/raw_excess"
DATA = json.loads(subprocess.run(
    ["node", "-e", f"global.window={{}};eval(require('fs').readFileSync('{RAWD}/data.js','utf8'));process.stdout.write(JSON.stringify(window.DATA))"],
    capture_output=True, text=True, check=True).stdout)
TIER = {"printed sides": "A", "one printed side and the angles": "B", "printed positions": "C"}
surveys, rows = [], []
for d in DATA:
    if d["id"] == "us39n_colorado_raw":
        continue
    si = len(surveys)
    surveys.append(dict(id=d["id"], t=d["title"], y=d.get("years") or "", ref=(d.get("refs") or [""])[0]))
    for r in d.get("rows") or []:
        raw, obs, se = r.get("raw"), r.get("obs"), r.get("se")
        after = obs if obs is not None else raw
        rows.append([si, r.get("id") or "", r.get("v") or [], r.get("ang") or [], round((r.get("area") or 0) / 1e6, 2),
                     TIER.get(r.get("ab") or "", "C"), raw,
                     None if obs is None or raw is None or abs(obs - raw) < 1e-9 else round(obs - raw, 4),
                     None if se is None or after is None else round(se - after, 4), se,
                     None if se is None or raw is None else round(raw - se, 4),
                     1 if r.get("use") and raw is not None else 0, r.get("why") or "", r.get("page") or ""])
# chain geometry from the world map build: positions, corner angles and side lengths for every drawn triangle
import re
W = json.loads(re.search(r"const D=(\{.*?\}), SV=", (R / "World_Triangulation_Map.html").read_text(), re.S).group(1))
CH = {}
for sv in W["surveys"]:
    CH[sv["id"]] = [dict(id=str(t["id"]), ll=[[round(a, 5), round(b, 5)] for a, b in t["ll"]], n=[c["name"] for c in t["corners"]],
                         a=[c["obs"] for c in t["corners"]], s=[[x["a"], x["b"], x["m"], x.get("fa"), x.get("fb")] for x in t["sides"]]) for t in sv["tris"]]
land = json.load(open(R / "sim/world_countries.json"))
doc = (R / "build/master_template.html").read_text().replace("%DATA%", json.dumps(dict(s=surveys, r=rows, ch=CH, land=land), separators=(",", ":")))
(R / "Master_Triangle_Table.html").write_text(doc)
print(len(surveys), "surveys,", len(rows), "triangles,", sum(x[11] for x in rows), "with an observed sum")
