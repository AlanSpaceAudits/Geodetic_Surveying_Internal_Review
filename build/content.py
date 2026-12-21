"""Content of review.html. Blocks: ("p"|"q"|"claim"|"verdict"|"h3", text). Citations in text: {{id}} or {{id,id}}.
Quotes are copied from the page images; the window shows each cited page with the passage highlighted."""

TITLE = "How the Big Triangulations Were Measured: an Internal Review"

INTRO = ("<p>This review checks claims made about the large nineteenth- and early twentieth-century triangulation surveys "
         "against the printed survey reports themselves, starting with the United States Coast and Geodetic Survey's "
         "<i>Transcontinental Triangulation and the American Arc of the Parallel</i> (Schott, 1900). Each quotation from a report "
         "carries a citation in brackets. Click it to open the cited pages with the passage highlighted.</p>"
         "<p>The same questions are then put to our own work on the 1879 Spain-Algeria junction and the Hanover triangulation.</p>")

SP4 = dict(id="sp4", n=1, key="sp4", pdf="project_sources/pdf/1900_Schott_Transcontinental_Triangulation_SP4.pdf",
           offsets=[(0, 1), (88, 2), (154, 3), (264, 4), (291, 5), (321, 6), (350, 7), (354, 8), (372, 9), (400, 10), (430, 11), (481, 12), (520, 13), (552, 14), (554, 21), (558, 24), (568, 25), (572, 26), (579, 27), (584, 28), (600, 29), (601, 30), (621, 31)],
           harvard="Schott, C.A. (1900) <i>The transcontinental triangulation and the American arc of the parallel</i>. U.S. Coast and "
                   "Geodetic Survey Special Publication No. 4. Washington, DC: Government Printing Office.",
           url="https://library.oarcloud.noaa.gov/docs.lib/htdocs/rescue/cgs_specpubs/QB275U35no41900.pdf")
IP86 = dict(id="ip86", n=2, key="ip86", pdf="project_sources/pdf/1886_Ibanez_Perrier_Jonction_Algerie_Espagne.pdf", lang="fra", dpi=170,
            offsets=[(0, 30)],
            harvard="Ibáñez, C. and Perrier, F. (1886) <i>Jonction géodésique et astronomique de l'Algérie avec l'Espagne, exécutée en "
                    "commun en 1879</i>. Paris: Imprimerie nationale.",
            url="https://gallica.bnf.fr/ark:/12148/bpt6k317496c")
GW = dict(id="gw", n=3, key="gw", pdf="project_sources/pdf/1903_Gauss_Werke_Bd09_Geodaesie.pdf", lang="deu", dpi=150,
          offsets=[(0, 7)],
          harvard="Gauss, C.F. (1903) <i>Werke, Band IX: Geodäsie</i>. Edited by L. Krüger. Göttingen: Königliche Gesellschaft der "
                  "Wissenschaften.",
          url="https://gdz.sub.uni-goettingen.de/id/PPN23601515X")
SP7 = dict(id="sp7", n=4, key="sp7", pdf="project_sources/pdf/1902_Schott_Eastern_Oblique_Arc_SP7.pdf",
           offsets=[(0, 7), (235, 12)],
           harvard="Schott, C.A. (1902) <i>The eastern oblique arc of the United States and osculating spheroid</i>. U.S. Coast and "
                   "Geodetic Survey Special Publication No. 7. Washington, DC: Government Printing Office.",
           url="https://library.oarcloud.noaa.gov/docs.lib/htdocs/rescue/cgs_specpubs/QB275U35no71902.pdf")
AR88 = dict(id="ar88", n=5, key="ar88", pdf="project_sources/pdf/1889_USCGS_Annual_Report_1888.pdf", offsets=[(0, 30)],
            harvard="U.S. Coast and Geodetic Survey (1889) <i>Report of the Superintendent of the U.S. Coast and Geodetic Survey "
                    "showing the progress of the work during the fiscal year ending with June, 1888</i>. Washington, DC: Government "
                    "Printing Office.",
            url="https://library.oarcloud.noaa.gov/docs.lib/htdocs/rescue/cgs/002_pdf/CSC-0087.PDF")
SOURCES = [SP4, IP86, GW, SP7, AR88]

CITES = [
    dict(id="sl", src="sp4", label="p. 47", pages=[dict(page=47, find=[
        "The resulting directions at a station, as given in the abstracts, still need a small correction to reduce them",
        "This correction has been applied systematically to all measured directions of the base nets",
        "About the Salina base stations the average reduction of a sight to the sea level is but"],
        why="The only correction made to the observed directions for the Earth's shape: the reduction to sea level. "
            "Its size is 0.000066″ × sin 2α × height of the station sighted, in metres. Around the Salina base it averages "
            "0.02″ per sight, and it was not applied at all east of Salina.")]),
    dict(id="se", src="sp4", label="pp. 51-53", pages=[
        dict(page=51, find=["the comparative shortness of the sides of the triangles admits of the application of Legendre's theorem",
                             "Clarke's Geodesy", "Helmert's Theorieen der Hoheren Geodasie"],
             why="The spherical excess printed in the triangle tables is computed, from the sides and a radius of curvature "
                 "(Legendre's theorem). The footnotes give the textbooks for the formulas: Clarke's Geodesy (1880) and Helmert's "
                 "Theorieen der höheren Geodäsie (1880). It is the value the observed angle sums are compared with. It does not enter the observed angles."),
        dict(page=52, find=["For the largest triangle", "Tushar, Wheeler Peak, Mount Nebo"],
             why="The worked example: the largest triangle, Tushar, Wheeler Peak and Mount Nebo, with a computed excess of 73.758″."),
        dict(page=53, find=["The difference in the value of", "of itself"],
             why="Changing the reference spheroid from Clarke (1866) to Bessel (1841) changes the computed excess of that triangle "
                 "by 0.0171″, 1/4314 of itself. The assumed figure of the Earth moves the comparison value in the fourth decimal.")]),
    dict(id="series", src="sp4", label="p. 36", pages=[dict(page=36, find=[
        "The great majority of the angular measures were made in series with different positions of the circle"],
        why="How the angles were observed: directions read in repeated series, each with the circle turned to a new position, "
            "so that errors of the graduation average out.")]),
    dict(id="pointing", src="sp4", label="p. 47", pages=[dict(page=47, find=[
        "A single observation of a direction comprises two", "one with telescope direct and one with telescope reversed, and two readings"],
        why="What one 'observation' is: two pointings (telescope direct and reversed), each read at usually three microscopes, "
            "forward and backward.")]),
    dict(id="equal", src="sp4", label="p. 39", pages=[dict(page=39, find=[
        "In actually making the local adjustment all observations are given equal weight"],
        why="The station adjustment gives every observation the same weight. Nothing about the Earth's shape enters it.")]),
    dict(id="notall", src="sp4", label="p. 40", pages=[dict(page=40, find=[
        "In the usual case occurring in practice, in which not all of the signals are observed in each series"],
        why="Not every signal is visible in every series, and the report says so. The station adjustment is built for it: "
            "each series contributes the directions to the signals that were showing, and all series are combined.")]),
    dict(id="helio", src="sp4", label="p. 553", pages=[dict(page=553, find=[
        "with but few exceptions the horizontal directions and zenith distances were observed upon heliotrope light",
        "these powerful lights were easily discernible with the unaided eye by the heliotropers, even up to distances of 150 statute miles"],
        why="How the far stations were seen in the Nevada series: heliotropes, mirrors reflecting sunlight toward the observer. "
            "3-inch mirrors for 80 to 100-mile lines, 4-inch for 100 to 150 miles, 6-inch for the longest.")]),
    dict(id="abstract", src="sp4", label="pp. 555-556", pages=[
        dict(page=555, find=["Piute County, Utah. August", "Probable error of a single observation of a direction"],
             why="What the report prints for each station: the direction from the station adjustment, its probable error, the "
                 "reduction to sea level, the correction from the figure adjustment, and the final value, each in its own column. "
                 "Tushar 1885: sea-level reductions -0.24″ to +0.23″, figure corrections -0.39″ to +0.37″."),
        dict(page=556, find=["Probable error of a single observation of a direction"],
             why="The same layout for Wasatch, Mount Waas, Mount Ellen and Treasury Mountain. Probable error of one observation "
                 "of a direction: ±0.58″ to ±0.95″.")]),
]

CITES += [
    dict(id="tri", src="sp4", label="pp. 564-566", pages=[
        dict(page=564, find=["Adjusted triangles, Colorado and Utah", "Observed angles"],
             why="The triangle table. For each triangle: the observed angles (from the station results above, reduced to sea level), "
                 "the corrections from the figure adjustment, the adjusted spherical angles and the computed spherical excess. "
                 "Under each triangle: the observed excess (sum of the observed angles minus 180°) and the computed excess side by side. "
                 "Triangle 1, Wasatch, Tushar and Mount Nebo: observed 22.325″, computed 21.643″."),
        dict(page=565, find=["Mount Ouray"], why="Triangles 9 to 17 of the Colorado-Utah section, same layout."),
        dict(page=566, find=["Big Springs"], why="Triangles 18 to 23, ending at Big Springs, Pikes Peak and Divide.")]),
]

CITES += [
    dict(id="helena", src="sp4", label="pp. 43-46", pages=[
        dict(page=43, find=["The following portions of the local adjustment at the station Mount Helena"],
             why="A worked example of the station adjustment at Mount Helena, California, 1876, with the readings themselves."),
        dict(page=44, find=["In the abstract proper two series only, the thirty-third and thirty-sixth, are here given out of the 152 series shown in the original computation",
                            "no series included all ten signals"],
             why="Two of the 152 series are printed as raw readings: the mean of the three microscopes for each signal, telescope "
                 "direct, then reversed. The other 150 are in the original computation. No series at Mount Helena caught all ten signals."),
        dict(page=46, find=["Hence the probable error of a single observation of a direction"],
             why="From those 152 series and 683 observations: probable error of one observation of a direction ±0.60″, and of the "
                 "adjusted angle between Table Mountain and Mount Diablo ±0.10″.")]),
    dict(id="broken", src="sp4", label="p. 553", pages=[dict(page=553, find=[
        "on account of unavoidable broken series their numbers had generally to be increased for each position",
        "observations were extended over twenty or more days"],
        why="Nevada series: when a signal did not show and a series broke, more series were observed in that position of the "
            "circle, not fewer. Each station was observed over twenty days or more.")]),
    dict(id="season", src="sp4", label="pp. 572-573", pages=[
        dict(page=572, find=["On an average two stations were occupied in a season", "each requiring about two months"],
             why="Nevada and Utah (the Davidson quadrilateral and Great Hexagon): about two months at each station, two stations a season. On Wheeler Peak the party was snowed in "
                 "and dug trenches through the drifts along the lines of sight so the observations on the distant stations could go on."),
        dict(page=573, find=["might be continued, deep and broad trenches had to be cut through the snowdrifts in the line of sight"],
             why="The trenches through the snowdrifts, cut along the lines of sight.")]),
    dict(id="night", src="sp4", label="pp. 418, 435", pages=[
        dict(page=418, find=["All the observations were made on lights at night"],
             why="Indiana series, 1879: lights at night from towers above the forest. Average side 32 km (19.9 miles); more than "
                 "34 series at each station."),
        dict(page=435, find=["after that all observations were made on lights at night"],
             why="Same practice on the next series east, from 1881 on.")]),
    dict(id="longest", src="sp4", label="p. 591", pages=[dict(page=591, find=["Wheeler Peak"],
        why="The Utah-Nevada triangles. The side Tushar-Wheeler Peak is 237,770 m (148 miles), among the longest in the arc.")]),
]

CITES += [
    dict(id="rejaz", src="sp4", label="p. 745", pages=[dict(page=745, find=["Rejected"],
        why="Astronomic azimuth at Cape Henlopen Light-House, 1897: every set is printed with its residual. A set that was not used "
            "is still printed, in brackets, marked \"Rejected\".")]),
    dict(id="rejh", src="sp4", label="p. 311", pages=[dict(page=311, find=["two of which are very doubtful and are therefore rejected"],
        why="Heights: six values for the height of Pine Hill, all printed; the two left out are named and the reason given.")]),
]

CITES += [
    dict(id="big", src="sp4", label="p. 591", pages=[dict(page=591, find=["Mount Nebo", "Tushar", "Wheeler Peak"],
        why="Triangle 10-32, Mount Nebo, Tushar and Wheeler Peak, the largest in the arc. Observed angles 48° 03′ 65.671″, "
            "88° 16′ 31.284″ and 43° 40′ 38.377″: sum 180° + 75.33″ as printed. Computed excess 73.759″.")]),
    dict(id="first", src="sp4", label="p. 364", pages=[dict(page=364, find=["Adjusted triangles"],
        why="The first page of the triangle tables (pp. 364-610). Each triangle prints its observed angles, the figure-adjustment "
            "corrections, the spherical angles and the computed excess; most also print the observed sum.")]),
]

CITES += [
    dict(id="j_red", src="ip86", label="p. 9", pages=[dict(page=9, find=["Ajoutons qu'en chacune de nos stations, les directions réduites sont encore soumises à une correction",
            "dans laquelle r est la distance horizontale"],
        why="Why the directions are reduced to the centre: the four stations were occupied at the same time, so the light projectors "
            "stood around each station centre, not on it. The correction for each direction is r sin ω ÷ (D′ sin 1″): r the measured "
            "distance from the station centre to the projector, ω the measured angle at the centre, D′ the length of the line. "
            "The elements were measured on the ground and drawn in Plate VI.")]),
    dict(id="j_helio", src="ip86", label="p. 10", pages=[dict(page=10, find=["seraient certainement visibles dans les lunettes des instruments de géodésie, à des distances voisines de 300 kilomètres",
            "mais ces deux conditions sont rarement remplies en Algérie"],
        why="Heliotropes of about one square decimetre would be visible in the telescopes at close to 300 km in bright sun and clear "
            "air, but those conditions are rarely met in Algeria near the sea; summer haze carries fine Sahara sand. Larger "
            "heliotropes, 3 dm square, were built for the junction.")]),
    dict(id="j_night", src="ip86", label="p. 44", pages=[dict(page=44, find=["elles ont été exécutées exclusivement de nuit, les signaux solaires n'ayant jamais été aperçus à travers le détroit",
            "chaque direction observée correspondent huit pointés au micromètre", "quarante-huit tours d'horizon complets"],
        why="Mulhacén: every observation was made at night, because the sunlight signals were never seen across the strait. Each "
            "direction is eight micrometer pointings, four in one sense and four in the other. 48 complete rounds of the horizon.")]),
    dict(id="j_ecc", src="ip86", label="p. 45", pages=[dict(page=45, find=["DISTANCES DU CENTRE DE LA STATION", "ANGLES AU CENTRE DE LA STATION"],
        why="The reduction elements at Mulhacén: the distances from the station centre to the reflector aimed at M'Sabiha "
            "(6.920 m) and to the one aimed at Filhaoussen (6.905 m), and to the collimator aimed at Tetica (4.140 m), and the angles between them at the centre.")]),
    dict(id="j_series", src="ip86", label="pp. 46-48", pages=[
        dict(page=46, find=["Tableau des directions azimutales observées"],
             why="Every series observed at Mulhacén, numbered, with the date, the hour, the position of the circle and the "
                 "reading on each light: Tetica, Filhaoussen, M'Sabiha. Rounds where a light did not show have a dash."),
        dict(page=47, find=["STATION DE MULHACÉN"], why="The series continue to the end of the occupation."),
        dict(page=48, find=["Tableau des groupes de séries de poids égal"],
             why="Series that saw the same lights are grouped with equal weight and the station directions are solved from all of them.")]),
    dict(id="j_88", src="ip86", label="p. 88", pages=[dict(page=88, find=["ÉLÉMENTS POUR LA COMPENSATION DU QUADRILATÈRE", "EXCÈS SPHÉRIQUES ET ERREURS DE FERMETURE DES TRIANGLES"],
        why="The station directions reduced to the station centres, the computed spherical excess of each of the four triangles and "
            "its closing error before the figure adjustment: +0.26″, -0.71″, +1.93″, +0.95″.")]),
]

CITES += [
    dict(id="j_proj", src="ip86", label="pp. 16-17", pages=[
        dict(page=16, find=["Mais, au sortir du miroir"], why="The night signal: an electric arc lamp at the focus of a silvered "
             "aplanatic mirror, throwing a beam across the sea toward the far station."),
        dict(page=17, find=["La distance focale OF est de 60 centimètres"], why="Mirror focal length 60 cm; the arc's bright core about 6 mm.")]),
]

CITES += [
    dict(id="j_el", src="ip86", label="pp. 56, 69, 83", pages=[
        dict(page=56, find=["DISTANCES DU CENTRE DE LA STATION", "ANGLES AU CENTRE DE LA STATION"],
             why="Tetica: reflectors aimed at Mulhacén 4.460 m, Filhaoussen 5.265 m and M'Sabiha 4.235 m from the centre, and the "
                 "angles between them at the centre."),
        dict(page=69, find=["ÉLÉMENTS DE RÉDUCTION", "DISTANCES DU CENTRE DE LA STATION AUX CENTRES DES PROJECTEURS"],
             why="M'Sabiha: projectors for Tetica, Mulhacén and Filhaoussen at 5.707, 5.636 and 5.941 m, with their angles in "
                 "grades (23.93, 26.06, 23.73)."),
        dict(page=83, find=["Les éléments de réduction pour les trois projecteurs au centre de station"],
             why="Filhaoussen: projectors for M'Sabiha, Tetica and Mulhacén at 6.882, 6.638 and 10.940 m, angles 32.45, 50.85 and "
                 "114.37 grades.")]),
    dict(id="j_51", src="ip86", label="p. 51", pages=[dict(page=51, find=["DIRECTIONS LES PLUS PROBABLES", "RÉDUITES AU CENTRE DE LA STATION"],
        why="Mulhacén: the station directions without reduction (Filhaoussen 287° 30′ 31.3151″, M'Sabiha 309° 59′ 22.8944″) "
            "and reduced to the centre (48.797″, 34.066″). Tetica, M'Sabiha and Filhaoussen print the same pair on pp. 62, 75 and 85.")]),
]

CITES += [
    dict(id="g_helio", src="gw", label="pp. 461-463", pages=[
        dict(page=461, find=["Die Messungen bei Nacht mit Hülfe Argandscher Lampen sind zwar diesen Fehlern nicht unterworfen"],
             why="Göttingische gelehrte Anzeigen, 9 August 1821. Tower signals are hard to see and point at over great distances; "
                 "night measures on Argand lamps avoid that but are impractical on remote mountains."),
        dict(page=462, find=["dass das von einem nur sehr kleinen Planspiegel reflectirte Sonnenlicht auch in den allergrössten Entfernungen",
                             "den Namen eines Heliotrops zu führen"],
             why="Gauss's answer: sunlight reflected by a very small plane mirror is bright enough as a target at the greatest "
                 "distances that occur in triangulation. The instrument that aims it is named the heliotrope."),
        dict(page=463, find=["dass alle zur Reflexion angewandten Spiegel eine Breite von 2 Zoll und eine Höhe von 1¼ Zoll haben"],
             why="The mirrors used were 2 inches wide and 1¼ inches high; experience confirmed larger ones are unnecessary.")]),
    dict(id="g_comet", src="gw", label="p. 440", pages=[dict(page=440, find=["Das Heliotroplicht ist dann öfters eine cometenartige Scheibe",
            "in ein feines Fixsternlicht von grosser Intensität übergeht"],
        why="Gauss to Schumacher: in the morning over flat country the heliotrope light is often a comet-like disc up to a minute "
            "across; toward evening it shrinks to a fine, intense star-like point.")]),
    dict(id="g_300", src="gw", label="p. 300", pages=[dict(page=300, find=["Zusammenstellung der beobachteten Dreiecke und ihrer Widersprüche"],
        why="Gauss's table of his observed triangles: each corner angle, the sum, the computed excess and the misclosure. "
            "Triangle 4, Hohehagen, Brocken and Inselsberg: sum 180° 0′ 14.173″, excess 14.853″, misclosure -0.680″.")]),
    dict(id="g_367", src="gw", label="p. 367", pages=[dict(page=367, find=["Das grosse Dreieck Hohehagen- Brocken - Inselsberg",
            "geben sie aber doch einen vortrefflichen Schluss dieses grossen Dreiecks"],
        why="Gauss to Olbers, 16 November 1823: the angle at Inselsberg was measured by Gerling; bad weather on the Brocken allowed "
            "only 15 intersections in 1823, which with the 15 of 1821 differ by less than 1″ and close the great triangle well. "
            "Where a target was not a heliotrope, he wanted to go back and take the direction on heliotrope light.")]),
]

CITES += [
    dict(id="e_110", src="sp7", label="p. 110", pages=[dict(page=110, find=["Trescott Rock"],
        why="The first of the Eastern Oblique Arc triangle tables (pp. 110-218): observed angle, figure-adjustment correction, "
            "spherical angle, one third of the computed excess, log side and side in metres. No observed-sum line is printed; "
            "the sums here are added from the printed angles.")]),
    dict(id="e_235", src="sp7", label="p. 235", pages=[dict(page=235, find=["SOME STATISTICS OF THE TRIANGULATION", "Weighted mean"],
        why="Section by section: number of triangles, mean error of an angle from the closing errors, and probable error of a "
            "direction. Weighted mean ±0.82″ for an angle.")]),
]

CITES += [
    dict(id="wright", src="sp4", label="p. 37", pages=[dict(page=37, find=["See Wright's Treatise on Adjustment of Observations"],
        why="The station adjustment by least squares: one unknown for each series and one for each direction. The footnote "
            "cites Wright's Treatise on the Adjustment of Observations (1884), pp. 315-320.")]),
]

CITES += [
    dict(id="j_pl6", src="ip86", label="Plate VI", pages=[dict(page="Plate VI", scan=326, find=[],
        why="Plate VI, Éléments de réduction au centre des stations: the station centre and the pillars of the lights at each of the "
            "four stations, with the distances and angles of pp. 45, 56, 69 and 83. At Tetica the lights are counted "
            "counterclockwise from the Mulhacén reflector, the same sense as the directions.")]),
]

CITES += [
    dict(id="ar_guyot", src="ar88", label="p. 86", pages=[dict(page=86, find=["heliotropers (twelve in number) were posted",
            "was occupied in completing the records and computations of his field-work"],
        why="Eimbeck's season of 1887: at Mount Guyot, Utah, signals were built and twelve heliotropers posted before observing "
            "began; in the winter he completed the records and computations of the field work.")]),
    dict(id="ar_arch", src="ar88", label="p. 143", pages=[dict(page=143, find=["619 volumes and 1 package of geodetic observations"],
        why="Archives and Library report for the year to June 1888: 619 volumes of geodetic observations and 224 cahiers of "
            "geodetic computations were registered in the Survey's archives in that one year.")]),
    dict(id="capemay", src="sp4", label="p. 357", pages=[dict(page=357, find=["Cape May Light-house, Cape May County", "Computed value"],
        why="Cape May Light-House, occupied June 30 to July 19, 1896. The direction to Mahon is printed as 93° 53′ with no observed "
            "seconds; the final value carries an asterisk: \"Computed value.\" Mahon was sighted from the other end only.")]),
]

RAW = [  # Colorado-Utah, from analysis/sp4_colorado_utah_raw_closures.txt: station-adjusted directions only
    ("Mount Ellen, Tushar, Wasatch", 6761, 34.078), ("Mount Waas, Mount Ellen, Patmos Head", 9592, 48.504),
    ("Treasury Mountain, Mount Waas, Tavaputs", 9718, 49.434), ("Mount Elbert, Mount Ouray, Treasury Mountain", 2292, 13.549),
    ("Big Springs, Pikes Peak, Divide", 1103, 5.278)]

SECTIONS = [
    dict(id="summary", title="Findings at a glance", blocks=[
        ("html", '<table class="t s"><tr><th>Claim</th><th>Finding</th><th>Section</th></tr>'
                 '<tr><td>Insane corrections assuming the r value</td><td>Not supported. The one shape correction to the angles is the sea-level reduction, 0.02″ average. R sets only the computed comparison value.</td><td><a href="#r">2</a></td></tr>'
                 '<tr><td>They rarely can see all the points</td><td>Partly true, stated in the report. Broken series are observed again and combined; nothing is filled in.</td><td><a href="#see">3</a></td></tr>'
                 '<tr><td>Raw measurements not provided</td><td>Pointings: not printed in the 1900 report (2 of 152 series as an example). Station results and every correction: printed side by side. The 1879 memoir prints every series.</td><td><a href="#raw">4</a>, <a href="#tolerance">7</a>, <a href="#spain">8</a></td></tr>'
                 '<tr><td>Calculated from the geodetic manual</td><td>Not supported. The formula gives the computed excess; the observed angles are printed beside it and agree to about 1″ over 485 triangles (R = 6,381 ± 18 km).</td><td><a href="#manual">5</a></td></tr>'
                 '<tr><td>Light seen from 3,000 km</td><td>Not supported. Longest lines about 240 km, on heliotropes with the mirror size stated.</td><td><a href="#lights">6</a></td></tr>'
                 '<tr><td>Averages within a tolerance window</td><td>Not supported. All series with equal weight in a least-squares solution; rejected values are printed and marked.</td><td><a href="#tolerance">7</a></td></tr>'
                 '<tr><td>Lights in 1820</td><td>Not supported. Sunlight from small mirrors (heliotrope, 1821); Gauss printed every angle and misclosure.</td><td><a href="#gauss">9</a></td></tr>'
                 '<tr><td>Corrected values beside the observed</td><td>True. The final angles are adjusted to close on the computed excess (up to 2.31″ per triangle). The observed values are printed beside them and carry the excess on their own.</td><td><a href="#effects">11</a></td></tr><tr><td>Connected triangles to points they could not see</td><td>Not supported. 19 of 504 triangles have one angle computed because one line was sighted from the far end only; the print marks each, and none is in the fit.</td><td><a href="#map">12</a></td></tr><tr><td>Our 1879 work</td><td>Night projectors, all series printed. Reduction to centre up to 17.5″, no R in it; recomputed from the printed offsets to 0.002″ in 7 of 8 checks.</td><td><a href="#spain">8</a></td></tr></table>'),
    ]),
    dict(id="claims", title="1. The claims", blocks=[
        ("p", "The claims under review were made in a Discord discussion of the spherical excess in the 1879 Spain-Algeria "
              "junction and the large American surveys. In the words of the person making them:"),
        ("claim", "\"They tell you themselves they make insane corrections assuming the r value.\""),
        ("claim", "\"They rarely even can see all the points.\" \"They say themselves they couldn't actually see them a lot of the time. "
                  "So how'd they get a value? They literally just calculated it based on the geodetic manual which they cite in the survey.\""),
        ("claim", "\"They have averages they took within the tolerance window and they don't provide all the raw measurements used to get "
                  "the averages. Then they show the corrected values beside them in the table.\""),
        ("p", "The survey he names is the transcontinental triangulation along the 39th parallel (Schott, 1900). Each claim is "
              "checked below against that report."),
    ]),
    dict(id="r", title="2. \"Insane corrections assuming the r value\"", blocks=[
        ("h3", "The one correction for the Earth's shape: reduction to sea level"),
        ("q", "The resulting directions at a station, as given in the abstracts, still need a small correction to reduce them to what "
              "they would have been had the object observed upon been at the sea level. {{sl}}"),
        ("q", "About the Salina base stations the average reduction of a sight to the sea level is but 0″.02. {{sl}}"),
        ("p", "The correction is 0.000066″ × sin 2α × h, with h the height in metres of the station sighted. For a 4,000 m summit it "
              "is at most 0.26″. It was applied only from the Salina base westward. East of Salina it was left out \"on account of the "
              "lower altitudes and consequent smallness of the correction\" {{sl}}."),
        ("h3", "The radius enters the computed excess, not the measured angles"),
        ("p", "The spherical excess printed beside each triangle is computed from its sides and a radius of curvature, by Legendre's "
              "theorem {{se}}. It is the value the observed angle sum is compared with. For the largest triangle, Tushar, Wheeler Peak "
              "and Mount Nebo, the computed excess is 73.758″ on Clarke's spheroid. On Bessel's spheroid it is 73.776″:"),
        ("q", "The difference in the value of ε is 0″.0171, or 1/4314 part of itself. {{se}}"),
        ("verdict", "Not supported. The report's correction for the Earth's shape is the sea-level reduction: hundredths to a few tenths "
                    "of a second per direction, applied only in the high country. The assumed radius sets the comparison value, and "
                    "changing the spheroid moves it by 0.017″ in 73.8″. The observed angles are measured without it."),
    ]),
    dict(id="see", title="3. \"They rarely even can see all the points\"", blocks=[
        ("p", "The report says plainly that not every signal was visible every time. Directions were observed in series {{series}}, and:"),
        ("q", "In the usual case occurring in practice, in which not all of the signals are observed in each series ... {{notall}}"),
        ("p", "That is what the station adjustment is for. Each series contributes the directions to whichever signals were showing, and "
              "a least-squares adjustment combines all series into one set of directions for the station, with every observation given "
              "the same weight {{equal}}. A missing signal in one series costs that series' reading, not the direction."),
        ("p", "For the long lines in the mountains the signals were sunlight: heliotropes."),
        ("q", "with but few exceptions the horizontal directions and zenith distances were observed upon heliotrope light. {{helio}}"),
        ("q", "these powerful lights were easily discernible with the unaided eye by the heliotropers, even up to distances of 150 "
              "statute miles (240 kilometres) {{helio}}"),
        ("verdict", "Partly true, and the conclusion drawn from it is not supported. Signals were not all visible in every series, as the "
                    "report says. Each direction rests on the series in which its signal was seen, combined by the station "
                    "adjustment. Nothing is filled in from a manual."),
    ]),
    dict(id="raw", title="4. \"They don't provide all the raw measurements\"", blocks=[
        ("p", "One observation of a direction is two pointings, telescope direct and reversed, each read at the microscopes {{pointing}}. "
              "The report does not print those pointings. For each station it prints the direction from the station adjustment, its "
              "probable error, then the sea-level reduction, the correction from the figure adjustment and the final value, each in "
              "its own column {{abstract}}."),
        ("p", "So the angle sums can be rebuilt from the station-adjusted directions alone, before the sea-level reduction, the "
              "figure adjustment or any spheroid. Done for the 23 triangles of the Colorado-Utah section (pp. 555-566):"),
        ("p", "**Raw excess 5.28″ to 49.43″, rising with area. Fitting excess = area ÷ R² gives R = 6,372 ± 22 km.** Adding the "
              "sea-level reduction changes no triangle sum by more than 0.19″ (R = 6,371 ± 23 km)."),
        ("p", "The field books themselves went to the Survey's archives: in the year to June 1888 alone, 619 volumes of geodetic "
              "observations were registered there {{ar_arch}}, and observers spent the winter completing the records of the season's "
              "field work {{ar_guyot}}. They are now held by the U.S. National Archives in Record Group 23, Records of the Coast and "
              "Geodetic Survey, series \"Observations of horizontal and vertical angles\" (GH series), 1817-1948. No scanned copy "
              "of those volumes has been found online."),
        ("verdict", "True that the individual pointings are not printed; they are in the original field records. Not true that only "
                    "corrected values are given: the uncorrected station result and every correction are printed side by side, and the "
                    "uncorrected values alone give the excess and a radius of 6,372 ± 22 km."),
    ]),
    dict(id="manual", title="5. \"They literally just calculated it based on the geodetic manual\"", blocks=[
        ("p", "The computed spherical excess does come from the textbook formula: Legendre's theorem with the radii of curvature of "
              "Clarke's spheroid {{se}}. But the triangle tables print it beside the observed excess, the sum of the observed "
              "angles minus 180° {{tri}}. The computed value is the check; the observed value is what the theodolites measured."),
        ("p", "The textbooks the report cites, Clarke's Geodesy and Helmert (1880) for the excess {{se}} and Wright's Treatise "
              "on the Adjustment of Observations (1884) for the station adjustment {{wright}}, supply formulas for the computation. "
              "None of them supplies the observed angles."),
        ("p", "For the Colorado-Utah section, all 23 triangles, the observed excess rebuilt from the station results alone, the "
              "observed excess as printed, and the computed excess:"),
        ("html", '<table class="t"><tr><th>No.</th><th>Triangle</th><th>Area km²</th><th>Raw excess″<br><small>station results only</small></th><th>Printed observed excess″<br><small>after sea-level reduction</small></th><th>Computed excess″</th><th>Raw − computed″</th></tr><tr><td>1</td><td>Wasatch, Tushar, Mount Nebo</td><td>4,263</td><td>22.353</td><td>22.325</td><td>21.643</td><td>+0.710</td></tr><tr><td>2</td><td>Mount Ellen, Tushar, Wasatch</td><td>6,761</td><td>34.078</td><td>34.111</td><td>34.332</td><td>-0.254</td></tr><tr><td>3</td><td>Patmos Head, Wasatch, Mount Nebo</td><td>4,364</td><td>22.448</td><td>22.417</td><td>22.153</td><td>+0.295</td></tr><tr><td>4</td><td>Patmos Head, Mount Ellen, Wasatch</td><td>6,607</td><td>32.475</td><td>32.472</td><td>33.549</td><td>-1.074</td></tr><tr><td>5</td><td>Mount Waas, Mount Ellen, Patmos Head</td><td>9,592</td><td>48.504</td><td>48.581</td><td>48.709</td><td>-0.205</td></tr><tr><td>6</td><td>Tavaputs, Mount Waas, Patmos Head</td><td>6,228</td><td>30.419</td><td>30.352</td><td>31.622</td><td>-1.203</td></tr><tr><td>7</td><td>Treasury Mountain, Mount Waas, Tavaputs</td><td>9,718</td><td>49.434</td><td>49.531</td><td>49.345</td><td>+0.089</td></tr><tr><td>8</td><td>Uncompahgre, Mount Waas, Tavaputs</td><td>9,089</td><td>45.382</td><td>45.494</td><td>46.152</td><td>-0.770</td></tr><tr><td>9</td><td>Uncompahgre, Mount Waas, Treasury Mountain</td><td>8,898</td><td>44.997</td><td>44.951</td><td>45.184</td><td>-0.187</td></tr><tr><td>10</td><td>Treasury Mountain, Uncompahgre, Tavaputs</td><td>9,527</td><td>49.049</td><td>48.988</td><td>48.378</td><td>+0.671</td></tr><tr><td>11</td><td>Uncompahgre, Mount Ellen, Mount Waas</td><td>7,008</td><td>36.051</td><td>36.064</td><td>35.592</td><td>+0.459</td></tr><tr><td>12</td><td>Mount Ouray, Uncompahgre, Treasury Mountain</td><td>5,032</td><td>26.144</td><td>26.159</td><td>25.554</td><td>+0.590</td></tr><tr><td>13</td><td>Mount Elbert, Uncompahgre, Treasury Mountain</td><td>2,770</td><td>15.415</td><td>15.420</td><td>14.064</td><td>+1.351</td></tr><tr><td>14</td><td>Mount Elbert, Mount Ouray, Treasury Mountain</td><td>2,292</td><td>13.549</td><td>13.527</td><td>11.639</td><td>+1.910</td></tr><tr><td>15</td><td>Mount Ouray, Uncompahgre, Mount Elbert</td><td>4,555</td><td>24.278</td><td>24.266</td><td>23.128</td><td>+1.150</td></tr><tr><td>16</td><td>Bison, Mount Ouray, Mount Elbert</td><td>3,288</td><td>15.704</td><td>15.692</td><td>16.695</td><td>-0.991</td></tr><tr><td>17</td><td>Pikes Peak, Mount Ouray, Mount Elbert</td><td>4,404</td><td>20.930</td><td>20.933</td><td>22.362</td><td>-1.432</td></tr><tr><td>18</td><td>Pikes Peak, Mount Ouray, Bison</td><td>3,177</td><td>16.406</td><td>16.471</td><td>16.130</td><td>+0.276</td></tr><tr><td>19</td><td>Bison, Pikes Peak, Mount Elbert</td><td>2,061</td><td>11.180</td><td>11.230</td><td>10.463</td><td>+0.717</td></tr><tr><td>20</td><td>Plateau, Mount Ouray, Pikes Peak</td><td>3,536</td><td>18.876</td><td>18.705</td><td>17.954</td><td>+0.922</td></tr><tr><td>21</td><td>Divide, Pikes Peak, Bison</td><td>1,521</td><td>6.960</td><td>6.770</td><td>7.721</td><td>-0.761</td></tr><tr><td>22</td><td>Big Springs, Plateau, Pikes Peak</td><td>1,503</td><td>9.794</td><td>9.941</td><td>7.630</td><td>+2.164</td></tr><tr><td>23</td><td>Big Springs, Pikes Peak, Divide</td><td>1,103</td><td>5.278</td><td>5.415</td><td>5.602</td><td>-0.324</td></tr></table>'),
        ("p", "The observed sums follow the computed excess triangle by triangle, from 5″ in the smallest triangle to 49″ in the "
              "largest, with a scatter of about 1″ (rms 0.97″). A formula fills in the computed column; it cannot make 23 sets of "
              "measured angles each come out 5″ to 49″ over 180° in proportion to their areas."),
        ("p", "The same holds over the whole arc. Of the 504 triangles in the tables {{first}}, 485 print an observed sum. Their "
              "observed excess runs from about 0″ to 75.3″ for the largest triangle, Mount Nebo, Tushar and Wheeler Peak, where the "
              "computed value is 73.76″ {{big}}. **A fit of observed excess against area over all 485 gives R = 6,381 ± 18 km, rms "
              "1.47″.** Observed minus computed: mean -0.12″, standard deviation 1.41″."),
        ("verdict", "Not supported. The excess formula gives the comparison column. The observed angles are printed beside it, they "
                    "carry the excess themselves, and the two columns agree to about one second."),
    ]),
    dict(id="lights", title="6. \"You think you can shine a light and see it from 3000 km away?\"", blocks=[
        ("p", "No line in the survey is anywhere near 3,000 km. The longest sides are in Utah and Nevada, such as Tushar to Wheeler "
              "Peak, 237,770 m (148 miles) {{longest}}. The report gives the mirror size for each length of line:"),
        ("q", "a 3-inch mirror sufficed for lines of from 80 to 100 miles, but 4-inch mirrors were needed for lines of 100 to 150 "
              "miles; the longest line demanded a square mirror of 6 inches (15 centimetres). {{helio}}"),
        ("p", "These are heliotropes: mirrors turned to throw sunlight at the observing station. Lamps were used at night on the "
              "shorter lines in the forested Midwest, from towers, on sides of about 32 km {{night}}."),
        ("p", "Where a signal did not show, the series broke and was observed again. The report says so for the Nevada series {{broken}}, "
              "and in Nevada and Utah the party spent about two months at each station {{season}}:"),
        ("q", "deep and broad trenches had to be cut through the snowdrifts in the line of sight. {{season}}"),
        ("verdict", "Not supported. The longest lines are about 240 km, observed on sunlight from mirrors 3 to 6 inches across, with "
                    "the mirror size stated for each length. Signals that did not show cost time, not data."),
    ]),
    dict(id="tolerance", title="7. \"Averages within the tolerance window, raw measurements not provided\"", blocks=[
        ("p", "The report shows how a station's directions are made from the raw readings, with a worked example from Mount Helena, "
              "California, in 1876 {{helena}}:"),
        ("q", "In the abstract proper two series only, the thirty-third and thirty-sixth, are here given out of the 152 series shown in "
              "the original computation. The first line gives the seconds of the mean reading of the three microscopes for each signal "
              "sighted with the telescope direct. {{helena}}"),
        ("q", "no series included all ten signals {{helena}}"),
        ("p", "The adjustment uses every series. All observations have equal weight {{equal}}, and the station result is the least-squares "
              "solution of all 683 observations, not an average of the ones that fell inside a window. The report gives the "
              "probable error that comes out of them: ±0.60″ for one observation of a direction at Mount Helena {{helena}}."),
        ("p", "Rejections are printed where they were made. In the astronomic azimuth tables every set is listed and a rejected set "
              "is shown in brackets with the word \"Rejected\" {{rejaz}}. In the heights, two of six values for Pine Hill were rejected and "
              "the report says which and why {{rejh}}."),
        ("verdict", "Partly true. The individual readings of all series are not printed; two series of 152 are, as an example, and the "
                    "rest are in the original computation. The station values are not averages taken within a tolerance window: all "
                    "series enter with equal weight, and the report prints the probable error that results."),
    ]),
    dict(id="spain", title="8. The same questions, put to the 1879 Spain-Algeria junction", blocks=[
        ("p", "Our own work uses the 1879 junction of Spain and Algeria across the Mediterranean, four stations, sides of 105 to "
              "270 km. The memoir (Ibáñez and Perrier, 1886) is checked here against the same claims."),
        ("h3", "Could they see the points?"),
        ("q", "elles ont été exécutées exclusivement de nuit, les signaux solaires n'ayant jamais été aperçus à travers le détroit "
              "{{j_night}}"),
        ("p", "In English: the observations were made only at night, because the sunlight signals were never seen across the strait. "
              "The memoir explains why: ordinary heliotropes reach close to 300 km in clear air, but summer haze with Sahara sand "
              "over the sea rarely allows it {{j_helio}}. The lines were observed at night on electric arc lamps in mirror projectors {{j_proj}}. Each "
              "direction is eight micrometer pointings, and Mulhacén took 48 complete rounds of the horizon {{j_night}}."),
        ("h3", "Are the raw measurements printed?"),
        ("p", "Yes. Every series at every station is printed, with the date, the hour, the position of the circle and the reading on "
              "each light. A light that did not show is a dash {{j_series}}. The station directions are solved from all series, "
              "grouped with equal weight {{j_series}}."),
        ("h3", "How large are the corrections, and do they assume R?"),
        ("p", "The largest correction is the reduction to the station centre. The four stations were occupied at the same time, so "
              "the projectors stood a few metres from each centre {{j_red}}. At Mulhacén the lights were 6.920 m, 6.905 m and 4.140 m "
              "from the centre {{j_ecc}}. The correction is r sin ω ÷ (D′ sin 1″), with r and ω measured on the ground "
              "{{j_red}}: plane geometry, no radius of the Earth. An offset of 6 m seen from 105 to 270 km is 4.6″ to 11.8″."),
        ("p", "Its effect on the triangle sums, from the directions before reduction (pp. 51, 62, 75, 85) and after (p. 88) {{j_88}}:"),
        ("html", '<table class="t"><tr><th>Triangle</th><th>Sum − 180°, before reduction″</th><th>After reduction″</th>'
                 '<th>Computed excess″</th></tr>'
                 '<tr><td>Filhaoussen, Tetica, Mulhacén</td><td>64.275</td><td>54.426</td><td>54.165</td></tr>'
                 '<tr><td>M\'Sabiha, Mulhacén, Filhaoussen</td><td>87.124</td><td>70.030</td><td>70.744</td></tr>'
                 '<tr><td>M\'Sabiha, Tetica, Mulhacén</td><td>47.413</td><td>45.424</td><td>43.498</td></tr>'
                 '<tr><td>Filhaoussen, M\'Sabiha, Tetica</td><td>70.262</td><td>61.028</td><td>60.076</td></tr></table>'),
        ("p", "The reduction changes the corner angles by -17.48″ (Mulhacén), +8.31″ (Tetica), -5.80″ (M'Sabiha) and -4.11″ "
              "(Filhaoussen). Before it, the sums run 4″ to 16″ above the computed excess; after it, within 2″."),
        ("h3", "Recomputed from the printed elements"),
        ("p", "Each station prints its offsets and angles {{j_ecc,j_el}} and its directions before and after reduction {{j_51}}. "
              "With the formula on p. 9 {{j_red}} the reductions come back from the elements alone:"),
        ("html", '<table class="t"><tr><th>Station: pair of directions</th><th>Printed change″</th><th>From the elements″</th>'
                 '<th>Difference″</th></tr>'
                 '<tr><td>Mulhacén: Filhaoussen − Tetica</td><td>+17.482</td><td>+17.482</td><td>0.000</td></tr>'
                 '<tr><td>Mulhacén: M\'Sabiha − Tetica</td><td>+11.172</td><td>+11.049</td><td>−0.123</td></tr>'
                 '<tr><td>Tetica: Filhaoussen − Mulhacén</td><td>+6.407</td><td>+6.407</td><td>0.000</td></tr>'
                 '<tr><td>Tetica: M\'Sabiha − Mulhacén</td><td>+8.305</td><td>+8.304</td><td>−0.001</td></tr>'
                 '<tr><td>M\'Sabiha: Mulhacén − Filhaoussen</td><td>+6.673</td><td>+6.675</td><td>+0.002</td></tr>'
                 '<tr><td>Filhaoussen: Mulhacén − M\'Sabiha</td><td>−4.111</td><td>−4.112</td><td>−0.001</td></tr>'
                 '<tr><td>M\'Sabiha: Filhaoussen − Tetica</td><td>−5.795</td><td>−5.797</td><td>−0.002</td></tr>'
                 '<tr><td>Filhaoussen: Tetica − M\'Sabiha</td><td>−5.337</td><td>−5.338</td><td>−0.001</td></tr></table>'),
        ("p", "Seven of eight agree within 0.002″; the layout of the pillars at Tetica is taken from Plate VI {{j_pl6}}. The largest, "
              "17.48″ at Mulhacén, is Filhaoussen's projector 10.940 m off its centre seen from 269.9 km (8.15″) plus Tetica's "
              "reflector 4.460 m off seen from 82.8 km (9.33″). The one that differs, 0.12″ at Mulhacén on M'Sabiha, uses "
              "M'Sabiha's projector for Mulhacén (5.636 m, 26.06 grades)."),
        ("verdict", "On the three claims the 1879 memoir holds: night-only observations with the reason stated, every series printed, "
                    "and a reduction to centre built from measured offsets with no radius in it. The reduction, up to 17.5″ on one "
                    "corner, is plane geometry on offsets measured on the ground; recomputed from the printed offsets it comes back "
                    "to 0.002″ in seven of eight checks and 0.12″ in the eighth."),
    ]),
    dict(id="gauss", title="9. \"Lights from super far distances in 1820?\" Gauss and the Hanover survey", blocks=[
        ("p", "The light used in the 1820s was the Sun's. Gauss built the heliotrope for the Hanover arc and described it in 1821. "
              "Tower signals are hard to see at great distances and night lamps are impractical on remote summits {{g_helio}}:"),
        ("q", "dass das von einem nur sehr kleinen Planspiegel reflectirte Sonnenlicht auch in den allergrössten Entfernungen, welche "
              "nur bei Triangulirungen vorkommen können, noch hinlängliche Kraft haben müsse, um den schönsten Zielpunkt abzugeben. "
              "{{g_helio}}"),
        ("p", "In English: sunlight reflected by only a very small plane mirror must still be strong enough, even at the greatest "
              "distances that occur in triangulation, to give the finest target. His mirrors were 2 by 1¼ inches {{g_helio}}. Seen in "
              "the telescope the light was a point; in the morning heat over flat land it could swell to a comet-like disc, and "
              "toward evening it shrank again to a fine star-like point {{g_comet}}."),
        ("p", "Gauss printed his observed triangles with each angle, the sum, the computed excess and the misclosure {{g_300}}. "
              "His great triangle Hohehagen, Brocken, Inselsberg sums to 180° 0′ 14.173″ against a computed excess of 14.853″: "
              "misclosure -0.680″. The Inselsberg angle was measured by Gerling, and the Brocken direction to Inselsberg from 15 "
              "intersections in 1823 that agree with the 15 of 1821 to under 1″ {{g_367}}."),
        ("verdict", "Not supported. The far targets of the 1820s were reflected sunlight from small mirrors, with the method published "
                    "in 1821. Gauss printed each observed angle and the misclosure of each triangle, and states where a direction "
                    "was not yet taken on heliotrope light."),
    ]),
    dict(id="sp7", title="10. The same test on the Eastern Oblique Arc (Schott, 1902)", blocks=[
        ("p", "The companion report covers the arc from Maine to the Gulf of Mexico, observed from 1833 to 1898. Its triangle tables "
              "print the observed angles beside the figure corrections and the computed excess {{e_110}}. From the observed angles of "
              "267 triangles: excess up to 26.7″, observed minus computed mean -0.22″, standard deviation 1.44″, and a fit of "
              "excess against area gives R = 6,472 ± 48 km. The report gives a mean error of an angle of ±0.82″ from the closing "
              "errors {{e_235}}."),
        ("p", "The triangles here are smaller than in the western mountains, so the same 1.4″ scatter is a larger share of the "
              "excess, and the radius comes out with a wider margin: 6,472 ± 48 km against 6,381 ± 18 km for the 39th parallel."),
    ]),
    dict(id="effects", title="11. What each correction does to the triangles (Colorado and Utah)", blocks=[
        ("p", "Each triangle sum, minus 180°, at each stage. Column one uses the station results only {{abstract}}. Column two is "
              "the sea-level reduction {{sl}}. Column three is the figure adjustment, the least-squares correction that makes every "
              "triangle close on its computed excess {{tri}}. The last column is the computed excess, which the adjusted angles "
              "satisfy exactly."),
        ("html", '<table class="t"><tr><th>No.</th><th>Triangle</th><th>Station results only″</th><th>Sea-level reduction″</th><th>Figure adjustment″</th><th>Final = computed excess″</th></tr><tr><td>1</td><td>Wasatch, Tushar, Mount Nebo</td><td>22.353</td><td>-0.028</td><td>-0.682</td><td>21.643</td></tr><tr><td>2</td><td>Mount Ellen, Tushar, Wasatch</td><td>34.078</td><td>+0.033</td><td>+0.221</td><td>34.332</td></tr><tr><td>3</td><td>Patmos Head, Wasatch, Mount Nebo</td><td>22.448</td><td>-0.031</td><td>-0.264</td><td>22.153</td></tr><tr><td>4</td><td>Patmos Head, Mount Ellen, Wasatch</td><td>32.475</td><td>-0.003</td><td>+1.077</td><td>33.549</td></tr><tr><td>5</td><td>Mount Waas, Mount Ellen, Patmos Head</td><td>48.504</td><td>+0.077</td><td>+0.128</td><td>48.709</td></tr><tr><td>6</td><td>Tavaputs, Mount Waas, Patmos Head</td><td>30.419</td><td>-0.067</td><td>+1.270</td><td>31.622</td></tr><tr><td>7</td><td>Treasury Mountain, Mount Waas, Tavaputs</td><td>49.434</td><td>+0.097</td><td>-0.186</td><td>49.345</td></tr><tr><td>8</td><td>Uncompahgre, Mount Waas, Tavaputs</td><td>45.382</td><td>+0.112</td><td>+0.658</td><td>46.152</td></tr><tr><td>9</td><td>Uncompahgre, Mount Waas, Treasury Mountain</td><td>44.997</td><td>-0.046</td><td>+0.233</td><td>45.184</td></tr><tr><td>10</td><td>Treasury Mountain, Uncompahgre, Tavaputs</td><td>49.049</td><td>-0.061</td><td>-0.610</td><td>48.378</td></tr><tr><td>11</td><td>Uncompahgre, Mount Ellen, Mount Waas</td><td>36.051</td><td>+0.013</td><td>-0.472</td><td>35.592</td></tr><tr><td>12</td><td>Mount Ouray, Uncompahgre, Treasury Mountain</td><td>26.144</td><td>+0.015</td><td>-0.605</td><td>25.554</td></tr><tr><td>13</td><td>Mount Elbert, Uncompahgre, Treasury Mountain</td><td>15.415</td><td>+0.005</td><td>-1.356</td><td>14.064</td></tr><tr><td>14</td><td>Mount Elbert, Mount Ouray, Treasury Mountain</td><td>13.549</td><td>-0.022</td><td>-1.888</td><td>11.639</td></tr><tr><td>15</td><td>Mount Ouray, Uncompahgre, Mount Elbert</td><td>24.278</td><td>-0.012</td><td>-1.138</td><td>23.128</td></tr><tr><td>16</td><td>Bison, Mount Ouray, Mount Elbert</td><td>15.704</td><td>-0.012</td><td>+1.003</td><td>16.695</td></tr><tr><td>17</td><td>Pikes Peak, Mount Ouray, Mount Elbert</td><td>20.930</td><td>+0.003</td><td>+1.429</td><td>22.362</td></tr><tr><td>18</td><td>Pikes Peak, Mount Ouray, Bison</td><td>16.406</td><td>+0.065</td><td>-0.341</td><td>16.130</td></tr><tr><td>19</td><td>Bison, Pikes Peak, Mount Elbert</td><td>11.180</td><td>+0.050</td><td>-0.767</td><td>10.463</td></tr><tr><td>20</td><td>Plateau, Mount Ouray, Pikes Peak</td><td>18.876</td><td>-0.171</td><td>-0.751</td><td>17.954</td></tr><tr><td>21</td><td>Divide, Pikes Peak, Bison</td><td>6.960</td><td>-0.190</td><td>+0.951</td><td>7.721</td></tr><tr><td>22</td><td>Big Springs, Plateau, Pikes Peak</td><td>9.794</td><td>+0.147</td><td>-2.311</td><td>7.630</td></tr><tr><td>23</td><td>Big Springs, Pikes Peak, Divide</td><td>5.278</td><td>+0.137</td><td>+0.187</td><td>5.602</td></tr></table>'),
        ("p", "**The sea-level reduction changes no triangle sum by more than 0.19″. The figure adjustment changes "
              "them by up to 2.31″, 0.81″ on average.**"),
        ("verdict", "Where the claim and the record overlap: the final adjusted angles are made to close on the computed excess, so "
                    "the printed final values carry the spheroid. The observed values do not. They are printed in their own column, "
                    "and before any adjustment they already sum to 5″ to 49″ over 180° in step with the areas."),
    ]),
    dict(id="map", title="12. Every triangle on the map: which angles were measured", blocks=[
        ("p", "<a href=\"Transcontinental_Triangulation_Map.html\"><b>Open the interactive map</b></a> of all 504 triangles of the "
              "39th-parallel arc (or <a href=\"World_Triangulation_Map.html\"><b>the world map</b></a> of every transcribed survey). Click a triangle for its printed angles, whether each was measured, the figure corrections, the "
              "observed sum and computed excess, how each side is known and from which ends it was sighted, and the printed page. "
              "Click a station for its occupation dates, observers, instrument and every direction it observed."),
        ("p", "485 triangles have all three angles measured and an observed sum printed. 19 have two. In every one of the 19 the "
              "station at the third corner was occupied, but one of its two lines was sighted from the far end only, so the print "
              "gives that direction in degrees and minutes with no observed seconds. At Cape May Light-House the final value is "
              "footnoted \"Computed value\" {{capemay}}. At Wheeler Peak, Pilot Peak was not sighted, and triangle 10-35 prints "
              "\"....\" in that corner {{longest}}. The Eastern Oblique Arc report counts such triangles openly: \"including those "
              "few triangles of which but two angles were measured\" {{e_235}}."),
        ("verdict", "Those 19 triangles have no observed sum and none of them is in the radius fit. Dropping them changes nothing: "
                    "the 485 triangles with three measured angles give R = 6,381 ± 18 km."),
    ]),
]
