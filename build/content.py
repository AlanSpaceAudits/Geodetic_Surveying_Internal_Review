"""Content of review.html. Blocks: ("p"|"q"|"claim"|"verdict"|"h3", text). Citations in text: {{id}} or {{id,id}}.
Quotes are copied from the page images; the window shows each cited page with the passage highlighted."""

TITLE = "How the Big Triangulations Were Measured: an Internal Review"

INTRO = ("<p>This review checks claims made about the large nineteenth- and early twentieth-century triangulation surveys "
         "against the printed survey reports themselves, starting with the United States Coast and Geodetic Survey's "
         "<i>Transcontinental Triangulation and the American Arc of the Parallel</i> (Schott, 1900). Each quotation from a report "
         "carries a citation in brackets. Click it to open the cited pages with the passage highlighted.</p>"
         "<p>The same questions are then put to our own work on the 1879 Spain-Algeria junction and the Hanover triangulation.</p>")

SP4 = dict(id="sp4", n=1, key="sp4", pdf="project_sources/pdf/1900_Schott_Transcontinental_Triangulation_SP4.pdf",
           offsets=[(0, 1)],
           harvard="Schott, C.A. (1900) <i>The transcontinental triangulation and the American arc of the parallel</i>. U.S. Coast and "
                   "Geodetic Survey Special Publication No. 4. Washington, DC: Government Printing Office.",
           url="https://library.oarcloud.noaa.gov/docs.lib/htdocs/rescue/cgs_specpubs/QB275U35no41900.pdf")
SOURCES = [SP4]

CITES = [
    dict(id="sl", src="sp4", label="p. 47", pages=[dict(page=47, find=[
        "The resulting directions at a station, as given in the abstracts, still need a small correction to reduce them",
        "This correction has been applied systematically to all measured directions of the base nets",
        "About the Salina base stations the average reduction of a sight to the sea level is but"],
        why="The only correction made to the observed directions for the Earth's shape: the reduction to sea level. "
            "Its size is 0.000066″ × sin 2α × height of the station sighted, in metres. Around the Salina base it averages "
            "0.02″ per sight, and it was not applied at all east of Salina.")]),
    dict(id="se", src="sp4", label="pp. 51-53", pages=[
        dict(page=51, find=["the comparative shortness of the sides of the triangles admits of the application of Legendre's theorem"],
             why="The spherical excess printed in the triangle tables is computed, from the sides and a radius of curvature "
                 "(Legendre's theorem). It is the value the observed angle sums are compared with. It does not enter the observed angles."),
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

RAW = [  # Colorado-Utah, from analysis/sp4_colorado_utah_raw_closures.txt: station-adjusted directions only
    ("Mount Ellen, Tushar, Wasatch", 6761, 34.078), ("Mount Waas, Mount Ellen, Patmos Head", 9592, 48.504),
    ("Treasury Mountain, Mount Waas, Tavaputs", 9718, 49.434), ("Mount Elbert, Mount Ouray, Treasury Mountain", 2292, 13.549),
    ("Big Springs, Pikes Peak, Divide", 1103, 5.278)]

SECTIONS = [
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
        ("verdict", "True that the individual pointings are not printed; they are in the original field records. Not true that only "
                    "corrected values are given: the uncorrected station result and every correction are printed side by side, and the "
                    "uncorrected values alone give the excess and a radius of 6,372 ± 22 km."),
    ]),
]
