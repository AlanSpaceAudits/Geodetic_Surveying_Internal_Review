"""1879 junction: the reduction to the station centre, recomputed from the printed elements (Ibáñez and Perrier 1886).
Correction to a direction observed from station A on station B: r sin w / (D' sin 1"), r and w the offset of B's light
aimed at A, measured at B (p. 9). Elements: Mulhacén p. 45, Tetica p. 56, M'Sabiha p. 69, Filhaoussen p. 83, layout Plate VI.
Printed change = (direction reduced) - (direction without reduction), each relative to the station's first target
(pp. 51, 62, 75, 85). Sides D': p. 92 and the law of cosines."""
import math
RHO = 206264.806
dms = lambda d, m, s=0: d + m / 60 + s / 3600
gon = lambda g: g * 0.9

# sides, metres (p. 92); the two diagonals from the plane triangle at Filhaoussen (D' only needs ~1e-3)
MT, FM, FT, MF = 82827.196, 269926.93, 257412.28, 105179.35
cos_law = lambda a, b, C: math.sqrt(a * a + b * b - 2 * a * b * math.cos(math.radians(C)))
SM = cos_law(FM, MF, dms(78, 43, 39.142))    # M'Sabiha-Mulhacén
ST = cos_law(FT, MF, dms(60, 51, 12.042))    # M'Sabiha-Tetica
D = {frozenset(k): v for k, v in [(("Mul", "Tet"), MT), (("Fil", "Mul"), FM), (("Fil", "Tet"), FT), (("Fil", "MSa"), MF),
                                    (("MSa", "Mul"), SM), (("MSa", "Tet"), ST)]}

# (station whose light, observer it is aimed at): (r m, w deg). Mulhacén and Tetica print angles between the summit
# direction and their lights; w below is the angle to the observer's direction (Mulhacén: directions at Mulhacén
# Tetica 0, Filhaoussen 287 30 48.8, M'Sabiha 309 59 34.1; lights at -49 02 and -71 04 from Tetica, collimator at 97 38).
EL = {("Tet", "Mul"): (4.460, dms(57, 11)),
      ("Mul", "Tet"): (4.140, dms(49, 2) + dms(22, 2) + dms(26, 34)),
      ("Mul", "MSa"): (6.920, 360 - dms(49, 2) - dms(309, 59, 34.066)),
      ("Mul", "Fil"): (6.905, 360 - dms(71, 4) - dms(287, 30, 48.797)),
      # Tetica, Plate VI: lights counted counterclockwise from the Mulhacén reflector, as the directions (Filhaoussen
      # 89 39 16.2, M'Sabiha 113 40 27.3 from Mulhacén)
      ("Tet", "Fil"): (5.265, dms(89, 39, 16.210) - (dms(131, 48) - dms(57, 11))),
      ("Tet", "MSa"): (4.235, dms(113, 40, 27.271) - (dms(131, 48) + dms(27, 18) - dms(57, 11))),
      ("MSa", "Tet"): (5.707, gon(23.93)), ("MSa", "Mul"): (5.636, gon(26.06)), ("MSa", "Fil"): (5.941, gon(23.73)),
      ("Fil", "MSa"): (6.882, gon(32.45)), ("Fil", "Tet"): (6.638, gon(50.85)), ("Fil", "Mul"): (10.940, gon(114.37))}


def corr(obs, tgt):
    r, w = EL[(tgt, obs)]
    return r * math.sin(math.radians(w)) / D[frozenset((obs, tgt))] * RHO


# printed changes relative to the first target, and the same from the elements (sign set by the side of the pillar)
CHECKS = [("Mulhacén: Filhaoussen - Tetica", 48.797 - 31.3151, corr("Mul", "Fil") + corr("Mul", "Tet")),
          ("Mulhacén: M'Sabiha - Tetica", 34.066 - 22.8944, corr("Mul", "MSa") + corr("Mul", "Tet")),
          ("Tetica: Filhaoussen - Mulhacén", 16.210 - 9.803, -corr("Tet", "Fil") + corr("Tet", "Mul")),
          ("Tetica: M'Sabiha - Mulhacén", 27.271 - 18.966, -corr("Tet", "MSa") + corr("Tet", "Mul")),
          ("M'Sabiha: Mulhacén - Filhaoussen", (52.219 - 51.341) - (37.782 - 43.577), abs(corr("MSa", "Mul")) + corr("MSa", "Fil")),
          ("Filhaoussen: Mulhacén - M'Sabiha", 39.198 - 43.309, abs(corr("Fil", "Mul")) - corr("Fil", "MSa")),
          ("M'Sabiha: Filhaoussen - Tetica", 37.782 - 43.577, -corr("MSa", "Fil") + corr("MSa", "Tet")),
          ("Filhaoussen: Tetica - M'Sabiha", 12.185 - 17.522, -corr("Fil", "Tet") - corr("Fil", "MSa"))]

if __name__ == "__main__":
    print(f"D' M'Sabiha-Mulhacén {SM:,.0f} m, M'Sabiha-Tetica {ST:,.0f} m")
    for (tgt, obs), (r, w) in EL.items():
        print(f"  light at {tgt:4s} aimed at {obs:4s}  r {r:6.3f} m  w {w:8.3f} deg  -> {corr(obs, tgt):7.3f}\"")
    print("check                                printed   from elements   difference")
    for name, p, c in CHECKS:
        print(f"  {name:36s} {p:+8.3f}\"   {c:+8.3f}\"      {c - p:+.3f}\"")
    assert abs(CHECKS[0][2] - CHECKS[0][1]) < 0.01 and abs(CHECKS[2][2] - CHECKS[2][1]) < 0.01
