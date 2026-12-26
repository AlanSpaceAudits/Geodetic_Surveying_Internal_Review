# How the Big Triangulations Were Measured

### ▶ [Launch the Master Triangle Table](https://alanspaceaudits.github.io/Geodetic_Surveying_Internal_Review/Master_Triangle_Table.html)

All pages: [landing page](https://alanspaceaudits.github.io/Geodetic_Surveying_Internal_Review/)

A check of how the angles of the large triangulation surveys were observed, corrected and adjusted, read from the survey reports themselves. Every claim links to the printed page.

| Item | Open |
|---|---|
| **Master Triangle Table**: every triangle of 90 surveys, filterable and sortable, with the live sigma analysis and a chain map for each triangle | [Launch](https://alanspaceaudits.github.io/Geodetic_Surveying_Internal_Review/Master_Triangle_Table.html) |
| Triangle Excess, Explained: signal, noise, the filter, corrections and sideways refraction, in high-school steps with sliders | [Launch](https://alanspaceaudits.github.io/Geodetic_Surveying_Internal_Review/Triangle_Excess_Explained.html) |
| The review: claims about the surveys checked against the printed reports, with every citation opening the page | [Read](https://alanspaceaudits.github.io/Geodetic_Surveying_Internal_Review/review.html) |
| World triangulation map: 90 surveys, 8,879 of 8,886 triangles, survey analysis and excess threshold filter | [Launch](https://alanspaceaudits.github.io/Geodetic_Surveying_Internal_Review/World_Triangulation_Map.html) |
| The 39th-parallel arc, triangle by triangle (Schott, 1900) | [Launch](https://alanspaceaudits.github.io/Geodetic_Surveying_Internal_Review/Transcontinental_Triangulation_Map.html) |
| What the surveys measured and how they corrected it: 20 surveys side by side, every triangle stage by stage, station records and charts | [Read](https://alanspaceaudits.github.io/Geodetic_Surveying_Internal_Review/Survey_Measurements_and_Corrections.html) |
| Sources with download links | [List](project_sources/master_source.md) |

## Related work

| Item | Open | Author |
|---|---|---|
| Curvature measured from surveyors' triangles: report and the pre-declared analysis rule | [Read](https://alanspaceaudits.github.io/theorema-egregium/goose/) · [Source repository](https://github.com/rooster-ninja/TheoremaEgregium_CurvatureMeasuredFromSurveyorsTriangles) | Goose |
| Gauss's Great Triangle: Hohehagen, Brocken and Inselsberg, from the Braak base through the chain to the observed angle sum, the spherical excess, its error budget and the implied radius | [Launch](https://rooster-ninja.github.io/simulations/gauss-great-triangle/) | Goose |
| Theorema Egregium and the Shape of the Earth, with the raw triangle excess of 20 surveys, the 1879 junction and the Hanover triangulation | [Launch](https://alanspaceaudits.github.io/theorema-egregium/) · [Repository](https://github.com/AlanSpaceAudits/theorema-egregium) | Aether Cosmology Research Group |

## Contents

| File | What it is |
|---|---|
| `review.html` | The written review. Each quotation carries a citation such as [1, p. 47]; click it to open the cited pages with the passage highlighted in pink and a note on what the page supports. |
| `Master_Triangle_Table.html` | The master table. Built by `build/build_master.py` from `build/master_template.html`. |
| `Triangle_Excess_Explained.html` | Signal, noise and the filter explained on 7,844 measured triangles. Built by `build/build_explainer.py` from `build/explainer_template.html`. |
| `Survey_Measurements_and_Corrections.html` | Every survey's triangles stage by stage, station records, and comparison charts. Built by `build/build_corrections.py`. |
| `World_Triangulation_Map.html` | Interactive map of every transcribed survey (90 surveys, 8,879 of 8,886 triangles). |
| `Transcontinental_Triangulation_Map.html` | The same map for the U.S. arc of the 39th parallel alone (Schott, 1900), 504 triangles. |
| `surveys/` | One data file for each survey transcribed for this repository: stations, triangles, printed angles, corrections, spherical excess, sides and page references. |
| `project_sources/master_source.md` | Every source with full citation and download link. |
| `project_sources/pdf/` | The source volumes. |
| `analysis/` | Scripts and outputs for the calculations in the review. |
| `index.html` | Landing page. |
| `build/`, `sim/` | Builders for the review and the maps. |

The pages run in the browser from the links above, or offline from a clone of this repository (they load their page images from `build/pages/` and `sim/img/`).

## The maps

### Map and colours

- **Teal triangle:** all three angles measured at their stations; the observed angle sum is used in the fits.
- **Orange triangle:** one angle not measured. That station sighted one of its two lines from the far end only, so the angle there is the remainder of the other two. No observed sum; not in the fits.
- **Grey triangle:** no observed sum printed, or left out by the source check (the reason is shown when clicked).
- **Dashed purple line:** a line sighted from one end only.
- **Red line:** a base line, a length measured on the ground with bars, rods or tapes.
- **Dots:** stations.
- Drag to pan, mouse wheel to zoom.

### Survey list and survey analysis (world map)

Click a survey in the list to zoom to it and open its analysis:

- Counts: triangles drawn, triangles with three measured angles, triangles with an observed sum used.
- **Excess against area:** every used triangle's observed excess (sum of the three measured angles minus 180°) against its area, with the fit through the origin, excess = area ÷ R², and the radius R it gives with its 1σ uncertainty and rms scatter. A dashed line shows R = 6,371 km for comparison.
- Observed minus computed excess: mean and range.
- Distances: shortest, longest and median side; range of computed excess; range of triangle areas.
- **Base lines:** each measured base of the survey with its length and dates; click one for its record.
- How the angles were measured, and how the computed excess was found, as stated by the source.
- The source citation, and a list of any triangles not drawn with the reason (a vertex without a printed position, or placed positions that do not give the printed sides).

### Excess threshold filter (world map)

The **Minimum computed excess** slider drops every triangle whose computed excess is below the value, in all surveys at once. Dropped triangles fade on the map, and every fit, chart and radius in the survey list is recomputed for the triangles left.

### Clicking a triangle

- Status: whether all three angles were measured, the observed and computed excess, and whether it is in the fit.
- **Angles table:** each corner's printed angle, whether it was measured, the figure-adjustment correction (where printed) and when the station was occupied.
- **Station positions:** the printed latitudes and longitudes. A station without a printed position, or with one that contradicts its printed sides, is set from the printed side lengths of its triangles (`sim/place.py`). Positions are for drawing only and enter no excess or radius.
- **Click a corner:** opens the station's own printed record. For the U.S. arc this is the station abstract page with the station heading and the two direction rows that make that angle highlighted, the two printed directions, their difference and the table angle; where the table's degrees or minutes differ from the station's directions while the seconds agree, the panel says whether the book or the transcription is at fault. For the other surveys it opens the station record pages with the printed values.
- **Sides table:** each side's length, how the length is known (measured base, inside a base net, or carried through the angles from the named base nets), and whether each end sighted it.
- **Open the printed page:** the triangle table page with the triangle's rows highlighted.
- A chart of the survey's excess against area with this triangle marked.

### Clicking a station

Occupation dates, observers, instrument, precision, every direction or angle observed there as printed, a button to the station record page, and links to every triangle at that station. Where a survey prints no coordinates (the Struve Arc), the panel says the map position is computed from the printed sides, for drawing only.

### Clicking a base line

Length as printed, dates, observers, apparatus, probable error, reductions and repeat measures, with its base net drawn on the map and a button to the source pages (for the U.S. arc, Table I on p. 54 with the base's row highlighted and the base's own account).

### Other controls

- **Show only the triangles with a computed angle:** fades every triangle with three measured angles.
- **Find a station:** type three or more letters to zoom to a station and open it.

## Rebuilding

```
python3 build/build.py          # review.html
python3 sim/build_map.py        # Transcontinental_Triangulation_Map.html
python3 sim/build_world.py      # World_Triangulation_Map.html
python3 sim/place.py            # self-check of the station placer
python3 build/build_master.py   # Master_Triangle_Table.html (after build_world.py)
python3 build/build_explainer.py  # Triangle_Excess_Explained.html (after build_master.py, needs numpy)
```

The map builders read the transcribed survey data (stations, triangles, station records, bases) and the per-triangle observed sums and areas from the companion data projects.

## Master Triangle Table

- **Opening chart:** observed excess and change needed against triangle area on one scale, with the flat-surface line at 0″, and the same data by area class. It follows the filters. Hover a point for its values; click it for the chain map.
- **Screen sizes:** text and chart sizes follow the window width. On a phone the filters fold away, each triangle is a card, and the chain map drags and pinches by touch.
- **Source page:** the triangle window shows the printed page beside the map with the triangle marked in light pink. Click the page to enlarge it.
- **Computed angles:** triangles with a computed third angle enter no fit. The section above the table gives the pages of Schott (1900, 1902) and Delambre and Méchain (1806) on these triangles.
- **Print slips:** † marks a row where the printed angles, sum or corrections do not add up; hover for the slip.
- **Columns:** survey, triangle number, stations, the measured angles, how each angle was obtained (printed, printed with the sea-level reduction, difference of directions, printed correction removed, or only the sum recovered), area, provenance tier, observed excess (the three measured angles minus 180°), sea-level reduction, change needed (computed excess minus observed excess, after the sea-level reduction), change printed (the total correction the book prints for the triangle), computed excess, observed minus computed, z (observed excess ÷ the survey's σ), SNR, page, and why a triangle is not used.
- **Sorting:** click any column header; click again to reverse. It opens sorted by the largest area. A button sorts by the largest change needed.
- **Filters:** surveys, minimum |change needed|, how the angles were obtained, minimum |observed − computed|, observed higher or lower than computed, minimum observed and computed excess, minimum SNR, tiers A/B/C, only triangles with an observed sum, and a station or survey search.
- **Summary tiles** and the **per-survey sigma table** recompute on the filtered triangles. Click a survey in the sigma table to bring its triangles to the top of the table.
- **Sigma analysis** follows Goose's pre-declared rule: σ per survey = 1.4826 × the median absolute residual from the survey's own fit, excess = k × area; SNR = (area ÷ 6,371²) ÷ σ; weighted least squares through the origin with weights tier ÷ σ² and a sandwich error inflated by √(χ²/dof). Also shown: the share of positive excesses with a sign test, and mean ÷ standard error.
- **Chain map:** click a triangle row. The survey's chain is drawn on land with the same colours as the world map; the selected triangle has a yellow outline, station names, measured angles and side lengths. A computed corner is ringed and labelled, a line sighted from one end only is dashed purple and labelled with the end that sighted it. Click a triangle on the map to switch; click again on overlapping triangles to cycle through them.
- **Shading:** rows whose |change needed| is at least the value set above the table are shaded.
