"""Builds review.html: the text with in-line citations "quote"[n, p. X]; clicking a citation opens an in-page window with
the cited page images, the quoted passage highlighted in light pink, and a note beside each page on what it supports.
Content: build/content.py. Page images and highlight boxes: build/pages/ (cached). Usage: python3 build/build.py"""
import html, json, re, subprocess, sys, pathlib
from xml.etree import ElementTree as ET
B = pathlib.Path(__file__).resolve().parent
R = B.parent
sys.path.insert(0, str(B))
import content as C

PAGES = B / "pages"; PAGES.mkdir(exist_ok=True)
E = html.escape
norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())


_TXT = {}


def scan_of(src, page):
    """printed page -> scan page: the scan whose running head carries the printed number (plates without numbers make
    the offset jump); the offset table [(first printed page, offset)] is the fallback"""
    off = 0
    for first, o in src["offsets"]:
        if page >= first:
            off = o
    if src["key"] not in _TXT:
        t = subprocess.run(["pdftotext", "-layout", str(R / src["pdf"]), "-"], capture_output=True, text=True).stdout
        _TXT[src["key"]] = t.split("\f")
    P = _TXT[src["key"]]
    def hit(pg):
        pat = re.compile(rf"(^\s*{pg}[\s.])|(\s{pg}\s*\.?\s*$)")
        for scan in sorted(range(max(1, pg), min(len(P), pg + 60) + 1), key=lambda x: abs(x - pg - off)):
            head = [l for l in P[scan - 1].split("\n") if l.strip()][:3]
            if any(pat.search(h) for h in head):
                return scan
    s = hit(page)
    if s:
        return s
    for d in (1, -1, 2, -2):       # page header unreadable: count from a neighbouring page
        s = hit(page - d)
        if s:
            return s + d
    return page + off


def words(pdf, scan, lang="eng"):
    """word boxes of one scan page, as fractions of the page size; scan-only PDFs fall back to tesseract (cached)"""
    out = subprocess.run(["pdftotext", "-bbox", "-f", str(scan), "-l", str(scan), str(pdf), "-"], capture_output=True, text=True).stdout
    out = re.sub(r"<!DOCTYPE[^>]*>", "", out).replace("xmlns=\"http://www.w3.org/1999/xhtml\"", "")
    root = ET.fromstring(out)
    pg = root.find(".//page"); W, H = float(pg.get("width")), float(pg.get("height"))
    ws = [(norm(w.text or ""), float(w.get("xMin")) / W, float(w.get("yMin")) / H, float(w.get("xMax")) / W, float(w.get("yMax")) / H)
          for w in pg.iter("word") if norm(w.text or "")]
    if ws:
        return ws
    tsv = PAGES / f"{pathlib.Path(pdf).stem[:24]}_s{scan:04d}.tsv"
    if not tsv.exists():
        tmp = PAGES / "ocr"
        subprocess.run(["pdftoppm", "-r", "250", "-f", str(scan), "-l", str(scan), "-png", "-singlefile", str(pdf), str(tmp)], check=True)
        t = subprocess.run(["tesseract", str(tmp) + ".png", "-", "-l", lang, "tsv"], capture_output=True, text=True).stdout
        tsv.write_text(t); pathlib.Path(str(tmp) + ".png").unlink()
    rows = [r.split("\t") for r in tsv.read_text().splitlines()[1:]]
    pw = next((r for r in rows if r[0] == "1"), None)
    W, H = float(pw[8]), float(pw[9])
    return [(norm(r[11]), int(r[6]) / W, int(r[7]) / H, (int(r[6]) + int(r[8])) / W, (int(r[7]) + int(r[9])) / H)
            for r in rows if len(r) > 11 and r[0] == "5" and norm(r[11])]


def _sim(a, b):
    if a == b:
        return True
    if min(len(a), len(b)) < 4:
        return False
    import difflib
    return difflib.SequenceMatcher(None, a, b).ratio() >= 0.72


def find(ws, phrase, start=0):
    """boxes of the run of words that best matches the phrase, in order, OCR-tolerant; returns (boxes, end index)"""
    target = [norm(t) for t in phrase.split() if norm(t)]
    if not target:
        return [], start
    best = (0, 0, 0, 0)
    for i in range(start, len(ws)):
        if not _sim(ws[i][0], target[0]) and not (len(target) > 1 and _sim(ws[i][0], target[1])):
            continue
        k, j, first, last = 0, i, None, None
        while j < len(ws) and j - i < len(target) * 1.5 + 3 and k < len(target):
            hit = next((d for d in range(0, 9) if k + d < len(target) and _sim(ws[j][0], target[k + d])), None)
            if hit is not None:
                k += hit + 1; first = j if first is None else first; last = j
            j += 1
        n = k
        if first is not None and n > best[0]:
            best = (n, first, last + 1, j)
    n, bi, bj, end = best
    if n < max(min(2, len(target)), 0.55 * len(target)):
        return [], start
    # highlighter-pen span: first line from the first word to the line's end, middle lines whole, last line to the last word
    # (words the OCR missed, e.g. italics, are covered too)
    def line_of(w):
        same = [v for v in ws if abs((v[2] + v[4]) / 2 - (w[2] + w[4]) / 2) < 0.006]
        return min(v[1] for v in same), max(v[3] for v in same), min(v[2] for v in same), max(v[4] for v in same)
    rows = []
    for w in ws[bi:bj]:
        if not rows or abs((w[2] + w[4]) / 2 - rows[-1][4]) > 0.006:
            rows.append([w[1], w[2], w[3], w[4], (w[2] + w[4]) / 2, w])
        else:
            r = rows[-1]; r[0], r[1], r[2], r[3] = min(r[0], w[1]), min(r[1], w[2]), max(r[2], w[3]), max(r[3], w[4])
    import statistics
    ends = sorted(line_of(w)[1] for w in ws[::7]); starts = sorted(line_of(w)[0] for w in ws[::7])
    colR = ends[int(len(ends) * 0.9)] if ends else 1; colL = starts[int(len(starts) * 0.1)] if starts else 0   # text column
    lines = []
    for i, r in enumerate(rows):
        L, Rt, T, Bm = line_of(r[5])
        L, Rt = min(L, colL), max(Rt, colR)
        x0 = r[0] if i == 0 else L
        x1 = r[2] if i == len(rows) - 1 else Rt
        lines.append([x0, min(r[1], T), x1, max(r[3], Bm)])
    return [[round(v, 4) for v in l] for l in lines], bj


def page_asset(src, page, scan=None):
    scan = scan or scan_of(src, page)
    img = PAGES / f"{src['key']}_s{scan:04d}.webp"
    if not img.exists():
        tmp = PAGES / "tmp"
        subprocess.run(["pdftoppm", "-r", str(src.get("dpi", 110)), "-f", str(scan), "-l", str(scan), "-png", "-singlefile", str(R / src["pdf"]), str(tmp)], check=True)
        subprocess.run(["magick", str(tmp) + ".png", "-quality", "82", str(img)], check=True)
        (tmp.parent / "tmp.png").unlink()
    return scan, img


def build():
    srcs = {s["id"]: s for s in C.SOURCES}
    cites = {}
    for c in C.CITES:
        s = srcs[c["src"]]
        pages = []
        for p in c["pages"]:
            scan, img = page_asset(s, p["page"], p.get("scan"))
            ws = words(R / s["pdf"], scan, s.get("lang", "eng"))
            boxes, at = [], 0
            for ph in p.get("find", []):   # later phrases are looked for after the earlier ones first
                bx, end = find(ws, ph, at)
                if not bx:
                    bx, end = find(ws, ph, 0)
                boxes += bx; at = end if bx else at
            if p.get("find") and not boxes:
                print(f"  ! no highlight found: {c['id']} p. {p['page']}: {p['find'][0][:50]}")
            pages.append(dict(page=p["page"], scan=scan, img=f"build/pages/{img.name}", boxes=boxes, why=p["why"]))
        cites[c["id"]] = dict(src=s["n"], label=c["label"], pages=pages)

    def cite_html(m):
        ids = m.group(1).split(",")
        parts = []
        for i in ids:
            c = cites[i.strip()]
            parts.append(f'<a class="ct" data-c="{E(i.strip())}">{c["src"]}, {E(c["label"])}</a>')
        return "[" + "; ".join(parts) + "]"

    body = []
    for sec in C.SECTIONS:
        body.append(f'<section id="{sec["id"]}"><h2>{E(sec["title"])}</h2>')
        for blk in sec["blocks"]:
            t = E(blk[1])
            t = re.sub(r"\{\{([^}]+)\}\}", cite_html, t)
            t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
            body.append({"p": f"<p>{t}</p>", "q": f'<blockquote>{t}</blockquote>', "claim": f'<div class="claim">{t}</div>',
                         "verdict": f'<div class="verdict">{t}</div>', "h3": f"<h3>{t}</h3>", "html": blk[1]}[blk[0]])
        body.append("</section>")
    refs = "".join(f'<li id="ref{s["n"]}">{s["harvard"]} Available at: <a href="{E(s["url"])}">{E(s["url"])}</a></li>' for s in sorted(C.SOURCES, key=lambda s: s["n"]))
    toc = "".join(f'<li><a href="#{s["id"]}">{E(s["title"])}</a></li>' for s in C.SECTIONS)
    doc = (B / "template.html").read_text().replace("%TITLE%", E(C.TITLE)).replace("%INTRO%", C.INTRO).replace("%TOC%", toc) \
        .replace("%BODY%", "\n".join(body)).replace("%REFS%", refs).replace("%CITES%", json.dumps(cites))
    (R / "review.html").write_text(doc)
    print("review.html:", len(cites), "citations,", sum(len(c["pages"]) for c in cites.values()), "page images")


if __name__ == "__main__":
    build()
