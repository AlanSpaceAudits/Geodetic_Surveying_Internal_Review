"""Test every page box against the printed angles, and list the wrong ones. Writes box_candidates.json.

The corrections that were checked by eye on the page are in box_fixes.json.

usage: check_boxes.py OCR.pkl...     each file: {page image: [line: [(x0, y0, x1, y1, text), ...], ...]}, as fractions of the page

An angle is found on the page by its degrees and minutes and by seconds within 6 of the listed value, because many
tables print the adjusted angle. Some French tables print grades; those are found by the same angle in grades.
A box is right when the printed rows of its triangle are inside it.
"""
import difflib
import json
import pathlib
import pickle
import re
import sys

R = pathlib.Path(__file__).resolve().parents[1]
DIG = str.maketrans("SsIlOoB", "8811008")
SHARED = ("us39n", "us_eastern_oblique_arc")     # set by schott_boxes.py


def forms(a):
    """digit strings that can stand for the printed angle"""
    a = str(a)
    g = re.match(r"\s*(\d+)\.\s*(\d{4})", a)
    if "gr" in a and g:
        return {g[1] + g[2]}
    m = re.search(r"(\d{1,3}) (\d{1,2}) (\d{1,2})(?:[.,](\d+))?", a)
    if not m:
        return set()
    d, mi, s = int(m[1]), int(m[2]), int(m[3])
    out = set()
    for k in range(-6, 7):
        t = d * 3600 + mi * 60 + s + k
        if t > 0:
            D, M, S = t // 3600, t // 60 % 60, t % 60
            out |= {f"{D}{M:02d}{S:02d}", f"{D:02d}{M:02d}{S:02d}", f"{D}{M}{S:02d}"}
            out.add(f"{D}{(t - k) // 60 % 60:02d}{s + k}") if 60 <= s + k < 70 else None
    t = round((d + mi / 60 + (s + float("0." + (m[4] or "0"))) / 3600) / .9 * 1e4)
    out |= {f"{(t + k) // 10000}{(t + k) % 10000:04d}" for k in range(-8, 9)}
    return {f for f in out if len(f) >= 5}


def places(page, ang, x0, x1):
    """[(top, bottom)] of every spot where the angle is printed between x0 and x1"""
    out = []
    want = forms(ang)
    for line in page:
        ch = [(c, w) for w in line if w[2] > x0 - .01 and w[0] < x1 + .01 for c in re.sub(r"\D", "", w[4].translate(DIG))]
        s = "".join(c for c, _ in ch)
        for f in want:
            for m in re.finditer(f, s):
                w = [w for _, w in ch[m.start():m.end()]]
                if m.start() and ch[m.start() - 1][1] is w[0]:
                    continue        # starts inside a longer number
                out.append((min(v[1] for v in w), max(v[3] for v in w)))
    return sorted(set(out))


def named(page, name, x0, x1):
    """[(top, bottom)] of every word that reads like the longest word of the station name"""
    w = max(re.findall(r"[^\W\d_]{4,}", re.sub(r"\(.*?\)", "", name)), key=len, default="").lower()
    return [(v[1], v[3]) for line in page for v in line if w and v[2] > x0 - .01 and v[0] < x1 + .01
            and abs(len(v[4]) - len(w)) < 5 and difflib.SequenceMatcher(None, w, re.sub(r"\W", "", v[4]).lower()).ratio() >= .8]


def rows_of(page, r, box):
    """(top, bottom, row height, found by angles alone) of the three printed rows nearest to the present box

    With two angles found, the third row is placed by the row spacing: rows are printed in the listed order.
    """
    P = [places(page, a, box[0], box[2]) for a in r[3] or []]
    best = None
    for i in range(len(P)):
        for j in range(i + 1, len(P)):
            for a in P[i]:
                for b in P[j]:
                    h, step = (a[1] - a[0] + b[1] - b[0]) / 2, (b[0] - a[0]) / (j - i)
                    if not .9 * h < step < 2.6 * h:
                        continue
                    lo, hi = a[0] - i * step, b[1] + (len(P) - 1 - j) * step
                    third = [q for k in range(len(P)) if k not in (i, j) for q in P[k] if abs(q[0] - a[0] - (k - i) * step) < .8 * h]
                    lo, hi = min([lo] + [q[0] for q in third]), max([hi] + [q[1] for q in third])
                    cost = (-len(third), abs((lo + hi - box[1] - box[3]) / 2))
                    if best is None or cost < best[0]:
                        best = cost, lo, hi, h
    if best:
        return *best[1:], True
    if sum(map(bool, P)) == 1:      # one angle: its row and a named row in the present box
        k = [bool(p) for p in P].index(True)
        for a in P[k]:
            h = a[1] - a[0]
            if box[1] - .3 * h <= a[0] and a[1] <= box[3] + .3 * h and any(
                    .6 * h < abs(q[0] - a[0]) < 5 * h and box[1] - .3 * h <= q[0] and q[1] <= box[3] + .3 * h
                    for m, n in enumerate(r[2]) if m != k for q in named(page, n, box[0], box[2])):
                return a[0], a[1], h, False
    return None


def main():
    ocr = {}
    for f in sys.argv[1:]:
        ocr |= pickle.loads(pathlib.Path(f).read_bytes())
    s = (R / "Master_Triangle_Table.html").read_text()
    D = json.JSONDecoder().raw_decode(s, re.search(r'\bD\s*=\s*(?=\{"s")', s).end())[0]
    stat, bad = {}, []
    for r in D["r"]:
        sid, box = D["s"][r[0]]["id"], r[20]
        if not r[19] or not box or sid in SHARED:
            continue
        c = stat.setdefault(sid, dict(rows=0, untested=0, right=0, wrong=0, directions=0))
        c["rows"] += 1
        if isinstance(box[0], list):
            if len(box) > 1:
                c["directions"] += 1
                continue
            box = box[0]
        g = rows_of(ocr[r[19]], r, box)
        if not g:
            c["untested"] += 1
            continue
        lo, hi, h, sure = g
        ok = lo >= box[1] - .3 * h and hi <= box[3] + .3 * h        # a row that is cut by the edge is wrong as well
        c["right" if ok else "wrong"] += 1
        if not ok:
            bad.append(dict(sid=sid, id=r[1], page=r[19], names=r[2], box=box, lo=lo, hi=hi, h=h))
    for k, v in stat.items():
        print(f"{k:42s}", *(f"{a} {b}" for a, b in v.items() if b))
    print({k: sum(v[k] for v in stat.values()) for k in ("rows", "untested", "right", "wrong", "directions")})
    return bad


if __name__ == "__main__":
    assert "431436" in forms("43 14 34.35") and "1000123" in forms("90 0 39.8")
    (R / "build/box_candidates.json").write_text(json.dumps(main()))
