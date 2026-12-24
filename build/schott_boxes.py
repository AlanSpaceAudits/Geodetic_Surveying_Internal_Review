"""Find the three printed rows of every triangle on the Schott (1900, 1902) table pages. Writes schott_boxes.json.

Every triangle has three rows in the distance column, right of the last vertical rule. The sum line has no entry there.
The rows are read from the page image and given to the triangles in printed order.
"""
import io
import json
import os
import pathlib
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor

import numpy as np
from PIL import Image

R = pathlib.Path(__file__).resolve().parent.parent
RAWD = pathlib.Path.home() / "claude/theorema-egregium/raw_excess"
SIDS = ("us39n", "us_eastern_oblique_arc")


def runs(mask):
    e = np.flatnonzero(np.diff(np.r_[0, mask.astype(int), 0]))
    return list(zip(e[::2], e[1::2]))


def rows_at(a, x0, wide):
    """row spans of the text in the strip of the given width right of x0; tilted lines that touch are split"""
    s = a[:, x0:x0 + int(a.shape[1] * wide)].sum(1)
    unit = a.shape[1] / 1100
    out = []
    for t, b in runs(s >= 2):
        if out and t - out[-1][1] <= 2 and b - out[-1][0] <= 22 * unit:
            out[-1] = (out[-1][0], b)
        else:
            out.append((t, b))
    k = lambda t, b: max(1, round((b - t + 6 * unit) / (21.5 * unit)))
    return [(t + (b - t) * i / k(t, b), t + (b - t) * (i + 1) / k(t, b)) for t, b in out if b - t >= 5 * unit for i in range(k(t, b))]


def seconds(img):
    """(height as a fraction, digits) of every word on the page, by OCR"""
    im = Image.open(img).convert("L")
    im = im.resize((im.width * 2, im.height * 2))
    b = io.BytesIO()
    im.save(b, "PNG")
    t = subprocess.run(["tesseract", "-", "-", "--psm", "6", "tsv"], input=b.getvalue(), capture_output=True, check=True, env={**os.environ, "OMP_THREAD_LIMIT": "1"}).stdout.decode()
    c = [x.split("\t") for x in t.split("\n")[1:]]
    return [((int(x[7]) + int(x[9]) / 2) / im.height, re.sub(r"\D", "", x[11].translate(str.maketrans("SsIlOoB", "8811008")))) for x in c if len(x) > 11]


def hits(boxes, rows, words):
    """number of printed angle seconds that lie inside their own triangle's box"""
    want = [{re.sub(r"\D", "", a.split()[-1]) for a in r["ang"] if a and re.search(r"\d\.\d", a.split()[-1])} for r in rows]
    return sum(any(d == s and b[1] <= y <= b[3] for y, d in words) for b, w in zip(boxes, want) for s in w if len(s) >= 4)


def page(img, rows):
    """the block of rows with the most angle seconds in the right boxes"""
    words, n = seconds(img), len(rows)
    return max(((hits(b, rows, words), b) for b in blocks(img, n)), key=lambda c: c[0], default=(0, None))


def blocks(img, n):
    a = np.array(Image.open(img).convert("L")) < 150
    h, w = a.shape
    p = 21.5 * w / 1100     # row pitch
    rules = [x for x in range(int(w * .4), int(w * .8)) if max((b - t for t, b in runs(a[:, x:x + 3].any(1))), default=0) > h * .05]
    starts = [x + 6 for i, x in enumerate(rules) if i + 1 == len(rules) or rules[i + 1] - x > 6][::-1]
    for x0 in starts:
        for wide in (.07, .1, .2):
            lines = rows_at(a, x0, wide)
            for k in range(len(lines) - 3 * n, -1, -1):     # lowest block of 3n rows with a wider gap after each third row
                blk = lines[k:k + 3 * n]
                g = np.diff([(t + b) / 2 for t, b in blk])
                if not all(.76 * p < v < 2.24 * p if i % 3 != 2 else v > 1.04 * p for i, v in enumerate(g)):
                    continue
                if n > 1 and np.median(g[2::3]) < 1.15 * p:
                    continue
                ink = np.flatnonzero(a[int(blk[0][0]):int(blk[-1][1])].sum(0) > 3)
                xa, xb = max(0, ink[0] - 8) / w, min(w, ink[-1] + 8) / w
                out = []
                for i in range(n):
                    t, b = blk[3 * i][0], blk[3 * i + 2][1]
                    summed = np.median(g[2::3]) > 2 * p if n > 1 else True     # a sum line is printed under each triangle
                    out.append([round(float(v), 4) for v in (xa, (t - 4) / h, xb, (b + (1.55 * p if summed else 0) + 4) / h)])
                yield out


def main():
    data = json.loads(subprocess.run(["node", "-e", f"const fs=require('fs');const w={{}};new Function('window',fs.readFileSync('{RAWD}/data.js','utf8')+';window.__d=typeof DATA!==\"undefined\"?DATA:window.DATA')(w);console.log(JSON.stringify(w.__d))"], capture_output=True, text=True, check=True).stdout)
    out, bad, moved = {}, [], 0
    for d in data:
        if d["id"] not in SIDS:
            continue
        pages = {}
        for r in d["rows"]:
            pages.setdefault(pathlib.Path(r["img"]).stem, []).append(r)
        with ThreadPoolExecutor(6) as ex:
            found = list(ex.map(lambda k: page(R / "sim/img" / d["id"] / f"{k}.webp", pages[k]), pages))
        for (stem, rs), (score, bx) in zip(pages.items(), found):
            if score < len(rs):     # at least one angle per triangle, on average
                bad.append((stem, score, len(rs)))
                continue
            for r, b in zip(rs, bx):
                out[f'{d["id"]}|{r["id"]}'] = b
                o = r.get("box")
                moved += bool(o) and (abs(o[1] - b[1]) > .012 or o[3] - b[3] > .012)
    (R / "build/schott_boxes.json").write_text(json.dumps(out))
    print(len(out), "boxes;", moved, "differ from the old ones; pages not solved:", len(bad), bad)


if __name__ == "__main__":
    main()
