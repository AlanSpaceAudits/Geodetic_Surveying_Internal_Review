# Findings: Schott (1900), Special Publication No. 4

Page = printed page; scan = page of the NOAA PDF. Part I: scan = page + 1. Part III (Nevada series): scan = page + 21.

## Claim: "insane corrections assuming the R value"

- **Sea-level reduction of directions** (p. 47, scan 48): correction = 0.000066″ × sin 2α × h (h = height of the station observed, metres), Clarke 1866 spheroid. Applied only from the Salina base westward; "About the Salina base stations the average reduction of a sight to the sea level is but 0″.02."
- **Computed spherical excess** (pp. 51-53, scans 52-54): Legendre's theorem; osculating-sphere radius for larger triangles; higher terms for the largest. Largest triangle Tushar, Wheeler Peak, Mount Nebo: ε = 73.758″ (Clarke) vs 73.776″ (Bessel), a 0.017″ difference, about 1/4,300 of ε. The second-order term is 0.0087″.
- The radius enters only this computed comparison value, not the observed angles.

## Claim: "they rarely even can see all the points"

- **Nevada series signals** (p. 553, scan 574): "with but few exceptions the horizontal directions and zenith distances were observed upon heliotrope light". 3-inch mirrors sufficed for 80 to 100-mile lines, 4-inch for 100 to 150 miles, 6-inch (15 cm) for the longest line. Call lights of 8 to 12-inch reflectors were "easily discernible with the unaided eye by the heliotropers, even up to distances of 150 statute miles (240 kilometres)".
- Vertical angle measures "spread over not less than twelve days, at least for the main lines" (same page).

## Claim: "they rarely even can see all the points" (the station adjustment)

- **Station adjustment** (pp. 36-40, scans 37-41): directions observed in series with different circle positions; a least-squares adjustment per station. "In the usual case occurring in practice, in which not all of the signals are observed in each series..." (p. 40). The method exists to combine series in which only some signals were showing. All observations get equal weight (p. 39). No radius enters.

## Claim: "they only give averages and the corrected values beside them"

- **Abstract of directions** (pp. 555-556, scans 576-577), e.g. Tushar 1885, Mount Nebo 1887: per direction, the result of the station adjustment, its probable error (±0.05″ to ±0.12″), the reduction to sea level, the correction from the figure adjustment, and the final value. Probable error of one observation of a direction ±0.58″ to ±0.95″. Observing spans of 2 to 6 weeks per station.
- True: individual pointings are not printed (they are in the field records). Also true: every correction is printed separately, so the sums can be rebuilt from the station-adjusted directions before any correction.

## Raw closures, Colorado-Utah, 23 triangles (pp. 555-566)

Script: `analysis/sp4_colorado_utah_raw_closures.py`, output `.txt`. Angles from the station-adjusted directions only: no sea-level reduction, no figure adjustment, no spheroid.

- Raw excess 5.28″ to 49.43″ over areas of 1,103 to 9,718 km².
- Fit excess = k × area through the origin: **R = 6,372 ± 22 km** (rms 0.97″). With the sea-level reduction added: 6,371 ± 23 km.
- Raw minus Schott's computed excess: mean +0.18″, sd 0.97″, range -1.43″ to +2.16″.

## Still to read

- Station adjustment, eccentric reductions, phase (pp. 36-46, scans 37-47).
- Abstracts of horizontal directions: number of observations per direction, probable errors, whether rejected values are listed (claim: "only averages, no raw measurements").
- Triangle closures against the excess for the Rocky Mountain and Nevada series.

## Status 2026-12-21 (review.html sections 1-11)
- SP4 p. 44: 2 of 152 Mount Helena series printed raw; "no series included all ten signals".
- SP4 p. 553: broken series re-observed; 20+ days per station. pp. 572-573: ~2 months per station (Nevada/Utah).
- SP4 rejections printed: azimuth p. 745 (bracketed "Rejected"), heights p. 311.
- Whole arc: 485 triangles with printed observed sums, R = 6,381 +- 18 km, rms 1.47".
- SP7: 267 triangles, R = 6,472 +- 48 km, obs-SE mean -0.22", sd 1.44".
- Colorado-Utah: sea level <= 0.19" per triangle sum; figure adjustment <= 2.31" (mean 0.81").
- 1879: night only (p. 44), all series printed (pp. 46-48), reduction formula p. 9; recomputed from elements
  (analysis/ip86_reduction_to_centre.py): 5 of 6 within 0.002", Mulhacen M'Sabiha-Tetica off 0.123".
  Two directions on Tetica's Filhaoussen/M'Sabiha reflectors need Plate VI.
- Gauss: heliotrope GGA 1821 (Werke IX pp. 461-463), mirrors 2 x 1 1/4 in; p. 300 misclosures; p. 367 Olbers letter.
- Open: SP11/SP13/SP19 not transcribed; IGE Memorias VII and CR t. 89 public links not found.
