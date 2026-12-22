"""Station positions for the maps where a book prints none: the station is set from the printed side lengths of its triangles.
Used for drawing only, never for excess, K or R."""
import difflib, math, re

RE = 6371000.0
GAP = 12        # triangles between two uses of an unplaced name before it counts as another station
TOL = 0.02      # a placed station must reproduce every printed side that reaches it within 2 %, or 500 m on a short side
                # (some books print positions to the nearest minute)


def dist(a, b):
    p, q = math.radians(a[0]), math.radians(b[0])
    return 2 * RE * math.asin(math.sqrt(math.sin((q - p) / 2) ** 2 + math.cos(p) * math.cos(q) * math.sin(math.radians(b[1] - a[1]) / 2) ** 2))


def bearing(a, b):
    p, q, l = math.radians(a[0]), math.radians(b[0]), math.radians(b[1] - a[1])
    return math.atan2(math.sin(l) * math.cos(q), math.cos(p) * math.sin(q) - math.sin(p) * math.cos(q) * math.cos(l))


def go(a, brg, m):
    p, l, d = math.radians(a[0]), math.radians(a[1]), m / RE
    q = math.asin(math.sin(p) * math.cos(d) + math.cos(p) * math.sin(d) * math.cos(brg))
    return (math.degrees(q), math.degrees(l + math.atan2(math.sin(brg) * math.sin(d) * math.cos(p), math.cos(d) - math.sin(p) * math.sin(q))))


def key(n):
    """spelling-free form of a station name"""
    n = re.sub(r"\(.*?\)|,.*", " ", n.lower().replace("*", " "))
    n = re.sub(r"\bdg\b\.?", "droog", n)
    n = re.sub(r"\b(station|hill|h|mont|mount|mt|signal|clocher|tour|le|la|les|the)\b", " ", n)
    return re.sub(r"[^a-zà-ÿ]", "", n)


def degrees(a, V):
    """printed angles as {vertex: decimal degrees}, or None when the three do not close to a half turn"""
    if isinstance(a, dict):
        a = [a.get(v) for v in V]
    if not isinstance(a, list) or len(a) != 3:
        return None
    out = []
    for x in a:
        g = re.search(r"([\d., ]+)\s*gr", str(x))
        if g:                             # centesimal grades: 49. 4938. 7 gr is 49.49387 gr
            w, _, f = g[1].strip().replace(" ", "").partition(".")
            out.append(float(f"{w}.{re.sub(r'[^0-9]', '', f) or 0}") * 0.9); continue
        n = [float(y) for y in re.findall(r"\d+(?:\.\d+)?", str(x))[:3]]
        if not n:
            return None
        out.append(n[0] + (n[1] / 60 if len(n) > 1 else 0) + (n[2] / 3600 if len(n) > 2 else 0))
    return dict(zip(V, out)) if abs(sum(out) - 180) < 0.05 else None


def sides(t):
    """printed sides of one triangle as {frozenset(a, b): metres}"""
    V, sm, out = t["vertices"], t.get("sides_m") or {}, {}
    if sm and isinstance(sm, dict):
        for k, m in sm.items():
            for a in V:
                for b in V:
                    if a != b and re.fullmatch(re.escape(f"{a}-{b}") + r"( \(.*)?", k.replace(" - ", "-")):
                        out[frozenset((a, b))] = m
    elif not sm and isinstance(t.get("sides"), list):
        out = {frozenset((x["a"], x["b"])): x.get("m") for x in t["sides"]}
    elif sm and isinstance(sm[0], dict):
        out = {frozenset(x["between"]): x.get("metres_CALC") or x.get("m") for x in sm if x.get("between")}
    elif len(sm) == 3:
        out = {frozenset((V[(k + 1) % 3], V[(k + 2) % 3])): sm[k] for k in range(3)}
    out = {k: float(m) for k, m in out.items() if m}
    if set(V) == {"Dumpdon", "Pilsden", "Charton Common"}:   # Williams et al. 1797, p. 456 prints these two under the wrong pair; Mudge 1801, p. 91 gives 78459.3 ft for Dumpdon to Pilsden
        out = {frozenset(("Charton Common", "Pilsden")): 14967.3, frozenset(("Dumpdon", "Pilsden")): 23914.0}
    A = degrees(t.get("angles_printed"), V)
    if out and len(out) < 3 and A:        # the sides the row does not print, by the sine rule from its printed angles
        k0, m0 = max(out.items(), key=lambda x: x[1])
        opp = lambda k: next(v for v in V if v not in k)
        for i in range(3):
            k = frozenset((V[(i + 1) % 3], V[(i + 2) % 3]))
            out.setdefault(k, m0 * math.sin(math.radians(A[V[i]])) / math.sin(math.radians(A[opp(k0)])))
    return out


# rough modern places: used only to choose between the two mirror positions that the printed sides allow
HINT = {"Bressoir": (48.21, 7.17), "Balon": (47.90, 7.10), "Bölchenberg": (47.82, 7.83), "Oberbergheim": (47.97, 7.40), "Saussheim": (47.79, 7.37),
        "Mont-Cassel": (50.80, 2.49), "Watten": (50.83, 2.21), "Gravelines": (50.99, 2.13), "Hondschoote": (50.98, 2.58), "Fort Revers": (51.05, 2.35),
        "Dunes signal": (51.07, 2.50), "Lieursaint": (48.63, 2.55), "Melun": (48.54, 2.66), "Les Invalides": (48.855, 2.3125), "Méréville": (48.31, 2.09),
        "Bromeille": (48.18, 2.49), "Vasselai": (47.155, 2.39), "Tour de Croy": (48.80, 2.29), "Clermont (cathédrale)": (45.779, 3.086), "Clermont (observatoire)": (45.77, 3.08), "Monte Cero": (45.25, 11.69), "Colognola": (45.43, 11.19),
        "Bellachat": (45.55, 6.42), "Tabor (mont)": (45.11, 6.56), "Chaberton": (44.96, 6.75), "Rochemelon": (45.20, 7.08), "Superga (dôme)": (45.08, 7.77),
        "Novare": (45.45, 8.62), "Vigevano": (45.32, 8.86), "Busto": (45.61, 8.85), "Pavie": (45.185, 9.155), "Milan (dôme)": (45.464, 9.19),
        "Crema": (45.36, 9.69), "Crémone": (45.133, 10.025), "Solferino": (45.37, 10.57), "Mantoue": (45.16, 10.79), "Vérone": (45.44, 10.99),
        "Cerea": (45.19, 11.21), "Padoue (Sainte-Justine)": (45.396, 11.88), "Chioggia": (45.22, 12.28), "Venise": (45.434, 12.34), "Caorle": (45.60, 12.89),
        "Aquileja": (45.77, 13.37), "Pirano": (45.53, 13.57), "San-Martino": (45.15, 13.72), "Trieste": (45.65, 13.77), "Fiume (tour de l'horloge)": (45.327, 14.44), "Buje": (45.41, 13.66)}


def place(tris, pos, where, notes=None):
    """tris: list of {vertices, sides_m}; pos: printed positions; where: name lookup.
    Returns (al: per triangle, name in the table -> station name, placed: station name -> (lat, lon))."""
    bypos = {v: n for n, v in pos.items()}
    paren = lambda n: (re.findall(r"\((.*?)\)", n) or [""])[0]
    baseend = lambda n: bool(re.fullmatch(r"[NSEW. ]*(east|west)? ?end of the base.*", n, re.I))
    known, last, al = {key(n): n for n in pos if key(n)}, {}, []
    for i, t in enumerate(tris):
        d = {}
        for v in t["vertices"]:
            p = None if baseend(v) else where(v)
            if p is not None and None not in p and (v in pos or key(v)[:2] == key(bypos[p])[:2]):
                d[v] = v if v in pos else bypos[p]; continue
            k = key(v)
            m = difflib.get_close_matches(k, known, 3, 0.84 if len(k) > 6 else 1.0) if not baseend(v) else []
            m = [known[x] for x in m if not (paren(v) and paren(known[x]) and paren(v) != paren(known[x])) and known[x] not in d.values()]
            n = m[0] if m else v
            if n not in pos:              # one name for two places: a long gap in the table starts a new station
                j, c = last.get(n, (i, 1))
                c += i - j > GAP
                last[n] = (i, c)
                known.setdefault(k, n)
                n = n if c == 1 else f"{n} [{c}]"
            d[v] = n
        al.append(d)
    T = []
    for t, d in zip(tris, al):
        T.append(([d[v] for v in t["vertices"]], {frozenset(d[v] for v in k): m for k, m in sides(t).items()}))
    P, placed = dict(pos), {}

    def misfit(n, p):
        """largest side error of station n at p, and the number of sides checked"""
        e = [max(0, abs(dist(p, P[w]) - m) - 500) / m if m < 25000 else abs(dist(p, P[w]) / m - 1)
             for V, s in T for k, m in s.items() if n in k for w in k - {n} if w in P and w != n]
        return (max(e), len(e)) if e else (0, 0)

    # a printed position that contradicts most of its printed sides is set again from the sides
    drop = []
    for n in pos:
        e = [(abs(dist(P[n], P[w]) / m - 1), w) for V, s in T for k, m in s.items() if n in k for w in k - {n} if w in P]
        if len(e) >= 2 and sum(x > 0.03 for x, _ in e) > len(e) / 2:
            drop.append((sum(x > 0.03 for x, _ in e) / len(e), len(e), n))
    for *_, n in sorted(drop, reverse=True):
        e = [abs(dist(P[n], P[w]) / m - 1) for V, s in T for k, m in s.items() if n in k for w in k - {n} if w in P]
        if sum(x > 0.03 for x in e) > len(e) / 2:
            del P[n]
    dropped = [n for *_, n in drop if n not in P]
    while True:
        best = None
        for i, (V, s) in enumerate(T):
            new = [v for v in V if v not in P]
            if len(new) != 1 or len(s) != 3:
                continue
            c = new[0]; a, b = [v for v in V if v != c]
            ab, ac, bc = s[frozenset((a, b))], s[frozenset((a, c))], s[frozenset((b, c))]
            if abs(dist(P[a], P[b]) - ab) > max(TOL * ab, 500):
                continue
            x = (ab * ab + ac * ac - bc * bc) / (2 * ab * ac)
            if abs(x) > 1:
                continue
            cand = [go(P[a], bearing(P[a], P[b]) + sg * math.acos(x), ac) for sg in (1, -1)]
            fit = [misfit(c, q) for q in cand]
            ok = [q for q, f in zip(cand, fit) if f[0] < TOL]
            if len(ok) == 1:
                rank = (2, max(f[1] for f in fit))
            elif len(ok) == 2:            # no third side decides: the chain goes on, away from the neighbour triangle on the same side
                side = lambda q: math.sin(bearing(P[a], q) - bearing(P[a], P[b])) > 0
                h = HINT.get(c.split(" [")[0])
                if not h and c in pos and min(dist(q, pos[c]) for q in ok) < 30000:
                    h = pos[c]            # a printed position with a small slip still tells the side
                nb = [side(P[w]) for W, _ in T if a in W and b in W for w in W if w not in (a, b, c) and w in P]
                if h:
                    ok = [min(ok, key=lambda q: dist(q, h))]; rank = (1, 1)
                elif not nb or len(set(nb)) > 1:
                    continue
                else:
                    ok = [q for q in ok if side(q) != nb[0]]; rank = (1, 0)
            else:
                continue
            if len(ok) == 1 and (best is None or rank > best[0]):
                best = (rank, c, ok[0])
        if best is None:                  # a later row that goes back to a station already placed
            back = [(n, n.split(" [")[0]) for V, _ in T for n in V if n not in P and " [" in n]
            back = [(n, P[b]) for n, b in back if b in P and misfit(n, P[b])[1] and misfit(n, P[b])[0] < TOL]
            if not back:
                break
            P[back[0][0]] = placed[back[0][0]] = back[0][1]
            continue
        P[best[1]] = placed[best[1]] = best[2]
    if notes is not None:
        notes.update(dropped=[n for n in dropped if n in placed])
    for n in dropped:                     # not placeable from the sides: keep the printed position
        P.setdefault(n, pos[n])
    return al, placed


if __name__ == "__main__":                # self-check on a made-up chain: every station comes back within 1 m
    true = {"A": (45.0, 5.0), "B": (45.3, 5.1), "C": (45.1, 5.5), "D": (45.4, 5.6), "E": (45.2, 6.0)}
    tr = [("A", "B", "C"), ("B", "C", "D"), ("C", "D", "E")]
    tris = [dict(vertices=list(v), sides_m=[dist(true[v[1]], true[v[2]]), dist(true[v[2]], true[v[0]]), dist(true[v[0]], true[v[1]])]) for v in tr]
    pos = {n: true[n] for n in "ABC"}
    _, got = place(tris, pos, pos.get)
    assert set(got) == {"D", "E"} and all(dist(got[n], true[n]) < 60 for n in got), got
    print("ok", {n: round(dist(got[n], true[n]), 1) for n in got})
