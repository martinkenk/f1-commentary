"""
Per-venue reference data — the *known-now* editorial layer.

Formula1.com gives us the calendar, the session times and the hard circuit
numbers (see ``calendar_scraper.py``). What it doesn't give us is the commentary
material: what the place actually demands of a car, where the passes happen,
which corners to name-check, and the trivia that fills a quiet lap. That lives
here, keyed by the Formula1.com racing slug.

Everything in this file is stable, season-independent knowledge, so it can be
written well ahead of a race weekend. The volatile material — tyre compounds,
rookie FP1 line-ups, upgrades, penalties, weather — is deliberately *not* here;
that gets filled in automatically as each event approaches.

`coords` are the circuit centres and drive the weather forecast, so they need to
be right to a few hundred metres.
"""

QATAR_F1_RACE_WEEK_STATS = (
    "https://www.formula1.com/en/latest/article/"
    "need-to-know-the-most-important-facts-stats-and-trivia-ahead-of-the-2026-qatar-grand-prix."
    "7Ayey9W9IVQ1yNkR8F6zEI"
)

F1_ABU_DHABI_CIRCUIT_GUIDE = (
    "https://www.formula1.com/en/latest/article/"
    "circuit-guide-everything-you-need-to-know-about-the-yas-marina-circuit."
    "1aaIXECMvzP6cSYaC79vaf"
)

F1_ABU_DHABI_TRACK_MAP_IMAGE = (
    "https://media.formula1.com/image/upload/f_png,q_auto/v1740000001/"
    "fom-website/2026/Abu%20Dhabi/2026trackyasmarinadetailed.webp"
)


CIRCUITS = {
    # ------------------------------------------------- already covered in full
    # These two have bespoke content modules, so only the fields the build
    # driver needs (name, coordinates, local-time label) are kept here.
    "belgium": {
        "circuit": "Circuit de Spa-Francorchamps",
        "coords": (50.4372, 5.9714),
        "tz_local": "Spa (CEST)",
        "character": (
            "The longest lap on the calendar — a high-speed, high-commitment run through "
            "the Ardennes forest, with its own weather system."
        ),
        "lap_record": "1:44.701 — Sergio Perez, 2024",
    },
    "hungary": {
        "circuit": "Hungaroring, Budapest",
        "coords": (47.5789, 19.2486),
        "tz_local": "Budapest (CEST)",
        "character": (
            "Tight, twisty and relentless — often described as Monaco without the walls. "
            "Track position is everything and the heat punishes both cars and drivers."
        ),
        "lap_record": "1:16.627 — Lewis Hamilton, 2020",
    },

    # ---------------------------------------------------------------- upcoming
    "netherlands": {
        "circuit": "Circuit Zandvoort",
        "coords": (52.3888, 4.5409),
        "tz_local": "Zandvoort (CEST)",
        "character": (
            "A banked, old-school rollercoaster squeezed into the dunes. Narrow, "
            "relentlessly cambered and almost entirely blind — the corners fall away "
            "and climb back at you, and the wind off the North Sea changes the balance "
            "session to session."
        ),
        "key_corners": [
            ("Turn 3 — Hugenholtzbocht", "Steeply banked (18°) hairpin; cars can run two abreast on different lines, which is what makes the banking more than a gimmick."),
            ("Turns 7–8 — Scheivlak", "Fast, downhill, blind right. Genuinely intimidating and the corner drivers talk about all weekend."),
            ("Turn 14 — Arie Luyendijkbocht", "The final banked (18°) right that launches the cars onto the pit straight — get it wrong and the DRS run to Turn 1 is lost."),
        ],
        "overtaking": (
            "Hard. Effectively one real passing place — into Turn 1 out of the banked "
            "final corner, with DRS. Track position and the undercut usually decide it, "
            "which is why strategy and safety-car timing carry so much weight here."
        ),
        "tyre_notes": (
            "High-energy, continuous loading with very little straight-line rest, so "
            "front-left and rear temperatures build. Graining on the softer compounds is "
            "the usual complaint; track evolution across the weekend is strong."
        ),
        "drs": 2,
        "lap_record": "1:11.097 — Lewis Hamilton, 2021",
        "notes": [
            "Zandvoort's first World Championship Grand Prix was in 1952; it returned in 2021 after a 36-year absence.",
            "The 2026 race is scheduled to be one of the venue's last under its current deal — expect plenty of farewell framing.",
            "Grandstands are famously orange and the crowd noise is a genuine broadcast feature.",
        ],
        "storylines": [
            "A sprint weekend: only one hour of practice before parc fermé, so set-up mistakes are expensive.",
            "Wind direction off the sea is the single biggest set-up variable — ask about it in every session.",
        ],
    },
    "italy": {
        "circuit": "Autodromo Nazionale Monza",
        "coords": (45.6156, 9.2811),
        "tz_local": "Monza (CEST)",
        "character": (
            "The Temple of Speed. The lowest-downforce configuration of the year: long "
            "straights, heavy braking into chicanes, and the fastest average speed on the "
            "calendar. Cars are trimmed out to the point of being nervous under braking."
        ),
        "key_corners": [
            ("Turns 1–2 — Variante del Rettifilo", "Huge braking zone from ~340 km/h. The classic passing spot and the classic lap-one flashpoint."),
            ("Turns 4–5 — Variante della Roggia", "Second-best passing chance; a late lunge here often decides a place."),
            ("Turns 6–7 — Lesmo 1 & 2", "Quick, blind, unforgiving rights where a trimmed car feels its lack of downforce."),
            ("Turn 11 — Parabolica (Curva Alboreto)", "Long, loaded right onto the main straight — exit speed here sets up the overtake into Turn 1."),
        ],
        "overtaking": (
            "Among the easiest on the calendar. Two long DRS runs into heavy braking zones "
            "mean slipstream trains, late lunges and genuine multi-car battles. Track "
            "position matters far less than usual."
        ),
        "tyre_notes": (
            "Low lateral energy but severe braking loads; usually the softest end of the "
            "range and often a straightforward one-stop. Rear locking and flat-spots under "
            "braking are the thing to watch."
        ),
        "drs": 2,
        "lap_record": "1:20.901 — Lando Norris, 2025",
        "notes": [
            "Monza has hosted a Grand Prix in every World Championship season bar one (1980) since 1950.",
            "Norris reset a race-lap record in 2025 that had stood since Barrichello's 2004 victory.",
            "The old banking still stands beside the current circuit and is a reliable piece of colour.",
        ],
        "storylines": [
            "Ferrari's home race — the tifosi and the podium reaction are part of the broadcast.",
            "Low-downforce packages expose power-unit deployment differences more than anywhere else.",
        ],
    },
    "spain": {
        "circuit": "Madring, Madrid",
        "coords": (40.4653, -3.6156),
        "tz_local": "Madrid (CEST)",
        "character": (
            "Brand new for 2026 — a part-street, part-permanent lap around the IFEMA "
            "exhibition grounds, including a banked corner. There is no previous Grand Prix "
            "here to benchmark: the FIA's operating limits are published, while measured "
            "degradation and strategy depend on this weekend's running."
        ),
        "key_corners": [
            ("Turn 1", "First heavy braking zone off the start straight; the obvious opening-lap risk point."),
            ("The banked corner (Turn 12 area)", "A ~24° banked turn, the headline design feature — expect multiple lines and unusual loadings."),
            ("Final sector", "Tighter, street-style stop-start section where traction and kerb-riding decide the lap."),
        ],
        "overtaking": (
            "Unknown in practice. The layout is designed with long acceleration zones into "
            "slow corners to promote passing, but first-year circuits routinely disappoint — "
            "treat any confident prediction with scepticism on air."
        ),
        "tyre_notes": (
            "Pirelli has confirmed C2 hard, C3 medium and C4 soft for the debut. "
            "There is no historic race data; Friday is about establishing warm-up, "
            "degradation and graining behaviour."
        ),
        "drs": None,
        "lap_record": "No record yet — first Grand Prix",
        "notes": [
            "Madrid takes over as Spain's championship round; Barcelona-Catalunya also appears on the 2026 calendar earlier in the year.",
            "First Grand Prix: 2026. Qualifying and the race establish separate lap-time benchmarks.",
            "A debut venue means the FIA circuit notes and track-limits definitions are worth reading closely before FP1.",
        ],
        "storylines": [
            "Anything can be called a 'first' here — first pole, first lap record, first winner.",
            "Watch for track evolution: green, dusty new asphalt usually means enormous lap-time gains across the weekend.",
        ],
    },
    "azerbaijan": {
        "circuit": "Baku City Circuit",
        "coords": (40.3725, 49.8533),
        "tz_local": "Baku (AZT)",
        "character": (
            "A contradiction: a 2.2 km flat-out blast along the seafront bolted onto a "
            "medieval old-town section barely wide enough for one car. Teams must choose "
            "between straight-line speed and the confidence to run close to the walls."
        ),
        "key_corners": [
            ("Turn 1", "Tight left after the start; a regular first-lap incident spot."),
            ("Turns 8–12 — the castle section", "The narrowest point on the calendar (~7.6 m) — walls on both sides and no room to correct."),
            ("Turn 16 into the main straight", "Exit here defines the whole 2.2 km run to the line; the single most important corner of the lap."),
        ],
        "overtaking": (
            "The long run into Turn 1 creates slipstream and braking opportunities. "
            "For 2026, distinguish the two active-aero Straight Mode zones from the "
            "separate Overtake electrical-power aid; battery state and cold front tyres "
            "can change how a move develops."
        ),
        "tyre_notes": (
            "Low abrasion but severe warm-up difficulty — getting the fronts switched on for "
            "a single lap is the classic Baku headache, especially in qualifying."
        ),
        "drs": 2,
        "lap_record": "1:43.009 — Charles Leclerc, 2019",
        "notes": [
            "Baku has produced dramatic neutralisations, but historic incidents are not a guaranteed Safety Car or a probability forecast.",
            "First Grand Prix: 2016 (as the European Grand Prix), 2017 onwards as the Azerbaijan Grand Prix.",
            "Wind off the Caspian regularly swings the balance between sectors.",
        ],
        "storylines": [
            "Prepare separate green-flag and neutralised-stop scenarios rather than treating a Safety Car as inevitable.",
            "The straight rewards efficient 2026 deployment — a good yardstick for power-unit form.",
        ],
    },
    "bahrain": {
        "circuit": "Sepang International Circuit, Malaysia",
        "coords": (2.7608, 101.7382),
        "tz_local": "Kuala Lumpur (MYT)",
        "character": (
            "The Bahrain Grand Prix, staged in Malaysia — Sepang returns to the calendar as "
            "the host venue. Wide, sweeping and punishing: long fast corners, two enormous "
            "straights, extreme heat and humidity, and the constant threat of tropical rain."
        ),
        "key_corners": [
            ("Turns 1–2", "A wide, decreasing-radius right-left that invites side-by-side running off the line."),
            ("Turns 5–6", "Fast, sustained loading — a real test of front-end stability and tyre temperature."),
            ("Turn 15 — final hairpin", "Slow, heavy braking at the end of the back straight; the primary overtaking spot."),
        ],
        "overtaking": (
            "Sepang's long straights into heavy braking zones have historically supported "
            "multi-lap passing. The "
            '<a href="https://www.formula1.com/en/latest/article/'
            'circuit-guide-everything-you-need-to-know-about-the-sepang-international-circuit.'
            '2KTLvyxBXmwVftSJxmYeZ2">Formula1.com circuit guide</a> identifies four 2026 '
            "Straight Mode zones: the start/finish straight and between Turns 3–4, 8–9 "
            "and 14–15. Straight Mode is separate from electrical Overtake. The FIA's "
            "1 October Circuit Map v4 marks four Straight Mode zones and one Overtake "
            "activation line; its separate power-unit map still marks the absolute Overtake "
            "line distances TBC."
        ),
        "tyre_notes": (
            "Sepang's asphalt is abrasive. Pirelli reports that the Turns 6–12 section "
            "was resurfaced in 2023, with further work around Turn 9, and that additional "
            "levelling and cleaning took place from early September 2026. Despite that, "
            "Pirelli says the overall surface characteristics remain similar to 2017. "
            "Its current event poster rates tyre stress and abrasion 4/5, updating the "
            "earlier August assessment of medium relative stress. The C2/C3/C4 selection "
            "aims to reduce the lap-time differential between one- and two-stop strategies; "
            "2026 degradation remains unmeasured until the weekend."
        ),
        "straight_mode_zones": 4,
        "overtake_zones": 1,
        "tyre_compounds": ("C2 Hard", "C3 Medium", "C4 Soft"),
        "tyre_compounds_source": "https://press.pirelli.com/tyre-compound-selections-for-baku-sepang-and-singapore/",
        "tyre_preview_asset": "bahrain_pirelli_tyres_2026.webp",
        "tyre_preview_source": (
            "https://www.formula1.com/en/latest/article/"
            "what-tyres-will-the-teams-and-drivers-have-for-the-2026-bahrain-grand-prix-in-malaysia."
            "4vcrMxYY9DWg7PwyiNMrEV"
        ),
        "lap_record": "1:34.080 — Sebastian Vettel, 2017 (Malaysian GP)",
        "notes": [
            "The event is officially the 'Formula 1 Gulf Air Bahrain Grand Prix in Malaysia' — the Bahrain race relocated for 2026.",
            "Sepang last held a Formula 1 round in 2017; it was a calendar fixture from 1999.",
            "Afternoon tropical downpours are a genuine and frequent feature, not a rarity.",
        ],
        "storylines": [
            "A returning circuit with no current-generation data — reference points and tyre behaviour are effectively new.",
            "Heat and humidity make driver cooling and hydration a legitimate story, as does brake and PU cooling.",
            '<a href="https://www.formula1.com/en/latest/article/'
            'circuit-guide-everything-you-need-to-know-about-the-sepang-international-circuit.'
            '2KTLvyxBXmwVftSJxmYeZ2">Formula1.com confirms four Straight Mode zones</a>: '
            "start/finish, between Turns 3–4, 8–9 and 14–15. The FIA's 1 October "
            "Circuit Map v4 separately marks four Straight Mode zones and one Overtake "
            "activation line; the PU map's absolute Overtake distances remain TBC.",
        ],
    },
    "singapore": {
        "circuit": "Marina Bay Street Circuit",
        "coords": (1.2914, 103.8640),
        "tz_local": "Singapore (SGT)",
        "character": (
            "The most physically demanding race of the year. A bumpy, humid, walled night "
            "race run at close to 100% humidity, where concentration fades before the tyres "
            "do. Maximum downforce, minimum margin for error."
        ),
        "key_corners": [
            ("Turn 1 — Sheares", "Heavy braking off the start straight; the main passing opportunity."),
            ("Turns 13–16", "Quick, walled sequence that punishes any imprecision immediately."),
            ("Turn 14", "Traditional late-braking lunge point where the leaders often get held up by traffic."),
        ],
        "overtaking": (
            "Difficult. Track position is close to decisive, so qualifying and the undercut "
            "dominate. Safety cars have historically been near-inevitable and are the most "
            "reliable source of position change."
        ),
        "tyre_notes": (
            "Traction and braking dominate; low average speed keeps energy moderate but the "
            "surface is bumpy and warm-up on restarts matters enormously."
        ),
        "drs": 3,
        "lap_record": "1:29.525 — Daniel Ricciardo, 2024",
        "notes": [
            "First held in 2008 as Formula 1's first night race.",
            "Races here regularly run close to the two-hour limit.",
            "Driver weight loss across the race is among the highest of the season — a reliable colour point.",
        ],
        "storylines": [
            "A sprint weekend in 2026, which compresses set-up time on a circuit that traditionally needs the most.",
            "Safety-car timing is the single biggest strategic variable of the night.",
        ],
    },
    "united-states": {
        "circuit": "Circuit of The Americas, Austin",
        "coords": (30.1328, -97.6411),
        "tz_local": "Austin (CDT)",
        "character": (
            "A greatest-hits layout: a steep uphill run to a blind first corner, an "
            "Esses sequence lifted from Silverstone's Maggotts-Becketts, and a stadium "
            "section. Notoriously bumpy from ground movement, which hurts stiff modern cars."
        ),
        "key_corners": [
            ("Turn 1", "Steep uphill, blind apex, huge braking zone — the signature corner and a major passing spot."),
            ("Turns 3–6 — the Esses", "Fast direction changes that reward aerodynamic platform control."),
            ("Turn 12", "End of the long back straight; the second, and often best, overtaking place."),
        ],
        "overtaking": (
            "Good. Two DRS zones feeding heavy braking zones (Turns 1 and 12) create "
            "repeatable passing opportunities and frequent position swaps."
        ),
        "tyre_notes": (
            "High energy through the Esses combined with traction demands in the stadium "
            "section; blistering and graining both appear. Bumps add to the tyre workload."
        ),
        "drs": 2,
        "tyre_compounds": ("C2 Hard", "C3 Medium", "C4 Soft"),
        "tyre_compounds_source": (
            "https://www.formula1.com/en/latest/article/"
            "what-tyres-will-the-teams-and-drivers-have-for-the-2026-united-states-grand-prix."
            "44LKddYSbUJK1LxMAa6VLI"
        ),
        "tyre_preview_asset": "united-states_pirelli_tyres_2026.webp",
        "tyre_preview_source": (
            "https://www.formula1.com/en/latest/article/"
            "what-tyres-will-the-teams-and-drivers-have-for-the-2026-united-states-grand-prix."
            "44LKddYSbUJK1LxMAa6VLI"
        ),
        "lap_record": "1:36.169 — Charles Leclerc, 2019",
        "notes": [
            "First Grand Prix: 2012.",
            "Track bumps have previously been severe enough to prompt resurfacing work and driver complaints — always worth checking the Friday reaction.",
            "A sprint venue in several recent seasons; check the 2026 format before assuming practice running.",
        ],
        "storylines": [
            "Ride quality over the bumps is a real differentiator between the 2026 cars.",
            "The uphill Turn 1 launch makes the start one of the most watchable of the year.",
        ],
    },
    "mexico": {
        "circuit": "Autódromo Hermanos Rodríguez, Mexico City",
        "coords": (19.4042, -99.0907),
        "tz_local": "Mexico City (CST)",
        "character": (
            "Raced at 2,240 m altitude — the thinnest air of the season. Roughly a quarter "
            "less aerodynamic downforce for the same wing angle, so teams run maximum wing "
            "and still slide. Cooling is the defining engineering problem of the weekend."
        ),
        "key_corners": [
            ("Turn 1", "End of one of the longest full-throttle runs on the calendar; enormous braking zone and the main passing place."),
            ("Turns 7–11 — Esses", "Quick sequence where the lack of downforce is most obvious."),
            ("Turns 12–13 — the Foro Sol stadium", "Slow, tight section through the grandstand — visually spectacular, technically a traction test."),
        ],
        "overtaking": (
            "Good into Turn 1, helped by the very long approach and a big tow effect in "
            "thin air. Elsewhere it is harder than the layout suggests."
        ),
        "tyre_notes": (
            "Extensive resurfacing from Turn 16 to Turn 1 and Turns 7–16 left only the "
            "first sector largely unchanged. Pirelli said the new asphalt's grip and "
            "roughness needed assessment in early running; thin air reduces aerodynamic "
            "load, so tyre slip and graining remain concerns. Warm-up and braking are "
            "also affected by the altitude. The initial allocation was two Hard, three "
            "Medium and eight Soft sets per driver, with an extra Soft reserved for Q3 "
            "qualifiers; a dry race requires two different slick compounds. These are "
            "pre-weekend rules, not the chart's post-qualifying remaining-set counts."
        ),
        "tyre_compounds": ("C3 Hard", "C4 Medium", "C5 Soft"),
        "tyre_compounds_source": (
            "https://www.formula1.com/en/latest/article/"
            "what-tyres-will-the-teams-and-drivers-have-for-the-2026-mexico-city-grand-prix."
            "3a3o08HqrmdQ9IqXYUwJrH"
        ),
        "tyre_preview_asset": "mexico_pirelli_tyres_2026.webp",
        "tyre_preview_source": (
            "https://www.formula1.com/en/latest/article/"
            "what-tyres-will-the-teams-and-drivers-have-for-the-2026-mexico-city-grand-prix."
            "3a3o08HqrmdQ9IqXYUwJrH"
        ),
        "drs": 3,
        "lap_record": "1:17.774 — Valtteri Bottas, 2021",
        "notes": [
            "First Grand Prix: 1963; returned to the calendar in 2015.",
            "Altitude cuts engine cooling efficiency and brake cooling alike — bodywork is opened up more than anywhere else.",
            "The Foro Sol stadium section gives the loudest crowd atmosphere of the year.",
        ],
        "storylines": [
            "Cooling-driven bodywork compromises can shuffle the competitive order.",
            "Long full-throttle run makes deployment strategy unusually visible.",
        ],
    },
    "brazil": {
        "circuit": "Autódromo José Carlos Pace, Interlagos",
        "coords": (-23.7036, -46.6997),
        "tz_local": "São Paulo (BRT)",
        "character": (
            "Short, anti-clockwise, hilly and permanently interesting. Barely 4.3 km, so the "
            "field is compressed and traffic is constant. Weather is famously volatile — "
            "sun and a downpour within the same hour is normal."
        ),
        "key_corners": [
            ("Turns 1–2 — Senna S", "Downhill left-hander at the end of the main straight; the classic overtaking spot and a lap-one flashpoint."),
            ("Turn 4 — Descida do Lago", "Downhill left where cars can run side by side."),
            ("Subida dos Boxes", "The long, climbing final sequence onto the pit straight — exit speed here sets up the next lap's pass."),
        ],
        "overtaking": (
            "Very good. A long uphill straight into a downhill braking zone, plus "
            "several secondary opportunities. Interlagos reliably produces genuine racing."
        ),
        "tyre_notes": (
            "Anti-clockwise loading stresses the right-hand tyres and the neck. Sections "
            "between Turns 3–5 and Turns 8–9 were resurfaced in 2026. Pirelli rates track "
            "evolution 5/5; practice must establish degradation on the new surface."
        ),
        "straight_mode_zones": 2,
        "overtake_zones": 1,
        "tyre_compounds": ("C3 Hard", "C4 Medium", "C5 Soft"),
        "tyre_compounds_source": "https://www.formula1.com/en/latest/article/what-tyres-will-the-teams-and-drivers-have-for-the-2026-sao-paulo-grand-prix.bjn9KJgqDprqvVr9z7i5V",
        "tyre_preview_asset": "brazil_pirelli_tyres_2026.webp",
        "tyre_preview_source": "https://www.formula1.com/en/latest/article/what-tyres-will-the-teams-and-drivers-have-for-the-2026-sao-paulo-grand-prix.bjn9KJgqDprqvVr9z7i5V",
        "lap_record": "1:10.540 — Valtteri Bottas, 2018",
        "notes": [
            "First Grand Prix: 1973.",
            "Anti-clockwise, one of only a handful on the calendar.",
            "The circuit has decided multiple World Championships and the crowd knows it.",
        ],
        "storylines": [
            "Use the current forecast and observed session conditions when discussing Interlagos weather.",
            "Check the latest official standings before describing any live championship permutations.",
        ],
    },
    "las-vegas": {
        "circuit": "Las Vegas Strip Circuit",
        "coords": (36.1147, -115.1728),
        "tz_local": "Las Vegas (PST)",
        "character": (
            "A cold, late-night, very low-downforce blast down the Strip. Enormous top "
            "speeds and almost no corners of consequence — the whole weekend is defined by "
            "the struggle to get tyres into their working range on a cold street surface."
        ),
        "key_corners": [
            ("Turn 1", "Tight left immediately after the start; first-lap chaos point."),
            ("Turns 5–7", "The slow sequence before the Strip — traction out of here defines the long straight."),
            ("Turn 14", "End of the Strip; the heaviest braking zone and the primary overtaking place."),
        ],
        "overtaking": (
            "Good, thanks to a very long full-throttle stretch into a slow corner. Slipstream "
            "effects are large because everyone runs skinny wings."
        ),
        "tyre_notes": (
            "The defining issue is cold: graining and warm-up dominate, and track temperature "
            "keeps falling through the night. Getting temperature into the fronts on an out-lap "
            "is genuinely difficult."
        ),
        "tyre_compounds": ("C3 Hard", "C4 Medium", "C5 Soft"),
        "tyre_compounds_source": "https://www.formula1.com/en/latest/article/what-tyres-will-the-teams-and-drivers-have-for-the-2026-las-vegas-grand-prix.1HEaoIW48MVZs9cAT7rP2w",
        "tyre_preview_asset": "pirelli-las-vegas-2026-full-preview.webp",
        "tyre_preview_source": "https://www.formula1.com/en/latest/article/what-tyres-will-the-teams-and-drivers-have-for-the-2026-las-vegas-grand-prix.1HEaoIW48MVZs9cAT7rP2w",
        "straight_mode_zones": 3,
        "overtake_zones": 1,
        "lap_record": "1:34.876 — Oscar Piastri, 2024",
        "notes": [
            "First Grand Prix: 2023 (the modern Strip circuit).",
            "Sessions run very late local time — a scheduling quirk worth explaining on air for European viewers.",
            "Cold-weather running makes it one of the least representative weekends of the year for form.",
        ],
        "storylines": [
            "Track temperature falling through the session changes the tyre picture in real time.",
            "Low-downforce trim exaggerates power-unit and deployment differences.",
        ],
    },
    "qatar": {
        "circuit": "Lusail International Circuit",
        "coords": (25.4900, 51.4542),
        "tz_local": "Lusail (AST)",
        "character": (
            "A fast, flowing, medium-to-high-speed loop originally built for motorcycles. "
            "Almost no slow corners and very high sustained lateral loads — physically brutal "
            "and historically the hardest race of the year on tyre construction."
        ),
        "key_corners": [
            ("Turn 1", "Heavy braking off the main straight; the main passing opportunity. "
             f'<a href="{QATAR_F1_RACE_WEEK_STATS}">Formula1.com 26 November race-week guide</a> '
             "puts the pole-to-braking point run at 403 m."),
            ("Turns 6–7", "Fast, sustained loading that generates the tyre stress the circuit is known for."),
            ("Turns 12–14", "Fast, sustained right-hand sequence leading into the final sector."),
        ],
        "overtaking": (
            "Moderate. The main straight offers a genuine chance, but the flowing middle "
            "sector makes following closely difficult and rewards clean air."
        ),
        "tyre_notes": (
            "Sustained high-speed loading puts the front-left under particular stress. "
            "For 2026, Pirelli announced a 27-lap maximum stint per set in agreement with "
            "the FIA, making the scheduled 57-lap race a minimum two-stop event. The "
            "reviewed Pirelli preview confirms the C1/C2/C3 nomination, mandatory sets "
            "and event prescriptions; the conflicting Formula1.com set-allocation reports "
            "are not a post-qualifying remaining-set chart. "
            f'<a href="{QATAR_F1_RACE_WEEK_STATS}">Formula1.com 26 November guide</a> '
            "lists a 26.17-second pit-stop time-loss figure; this is not an individual stop duration."
        ),
        "tyre_compounds": ("C1 Hard", "C2 Medium", "C3 Soft"),
        "tyre_compounds_source": "https://press.pirelli.com/tyre-compounds-selected-for-the-final-three-races-of-the-season/",
        "tyre_preview_asset": "pirelli-qatar-2026-full-preview.webp",
        "tyre_preview_source": (
            "https://www.formula1.com/en/latest/article/"
            "what-tyres-will-the-teams-and-drivers-have-for-the-2026-qatar-grand-prix."
            "7JllCRweDY5sW1N9LzdkLm"
        ),
        "straight_mode_zones": 4,
        "overtake_zones": 1,
        "lap_record": "1:22.384 — Lando Norris, 2024",
        "notes": [
            "First Grand Prix: 2021.",
            "Run at night under lights, with big day-to-night track temperature swings.",
            "Previous editions have required enforced maximum stint lengths on tyre-safety grounds.",
            f'<a href="{QATAR_F1_RACE_WEEK_STATS}">Formula1.com 26 November race-week guide</a> '
            "reports 41 overtakes in the 2025 race, but gives no counting methodology; "
            "keep that figure separate from the source-specific history above.",
            f'<a href="{QATAR_F1_RACE_WEEK_STATS}">Formula1.com 26 November race-week guide</a> '
            "reports Safety Car and Virtual Safety Car probabilities of 75% and 50%, respectively, "
            "based on the previous four Qatar races; these are small-sample historical frequencies, "
            "not a forecast for 2026.",
        ],
        "storylines": [
            "The FIA's Qatar power-unit map is published and reviewed: use its 1.0-second Overtake detection gap, and keep electrical Overtake separate from the four Straight Mode zones.",
            "Sergio Perez started 22nd in Qatar after serving the five-place Las Vegas penalty; keep that separate from Qatar's own event sanctions.",
        ],
    },
    "united-arab-emirates": {
        "circuit": "Yas Marina Circuit, Abu Dhabi",
        "straight_mode_zones": 4,
        "overtake_zones": 1,
        "track_map_caption": (
            "turn numbers, sector labels, Straight Mode zones, Overtake detection "
            "and activation points, and the Speed Trap"
        ),
        "track_map_source_url": F1_ABU_DHABI_CIRCUIT_GUIDE,
        "track_map_source_label": "Formula1.com Yas Marina circuit guide, 3 December 2026",
        "track_map_image_url": F1_ABU_DHABI_TRACK_MAP_IMAGE,
        "coords": (24.4672, 54.6031),
        "tz_local": "Abu Dhabi (GST)",
        "character": (
            "The season finale, run into the dusk so that track temperature drops steadily "
            "through the race. Reprofiled in 2021 into a faster, more flowing lap with "
            "banked corners; still fundamentally a traction-and-braking circuit."
        ),
        "key_corners": [
            (
                "Turns 5–6",
                '<a href="https://www.formula1.com/en/latest/article/'
                'what-makes-the-abu-dhabi-grand-prix-special-and-why-you-should-see-it.'
                '2SPlcsPWUwX6RgS752fMKh">Formula1.com’s Abu Dhabi guide</a> describes '
                "the 1.2km straight to Turn 6 as the lap’s best chance to overtake; "
                "slow corners frame either end.",
            ),
            ("Turns 9 and the banked left", "Faster, flowing sequence introduced in the 2021 reprofile."),
            ("Final sector", "Tight, walled, low-speed section where traction and kerb use decide the lap."),
        ],
        "overtaking": (
            "Improved since the reprofile but still not easy; the long straights into heavy "
            "braking zones provide passing opportunities. For 2026, "
            '<a href="https://www.formula1.com/en/latest/article/'
            'everything-you-need-to-know-about-the-new-f1-rules-for-2026.'
            '48bv0VTxhIlhrQXmxercXk">active aero replaces DRS</a>; electrical '
            "Overtake is a separate aid. The "
            f'<a href="{F1_ABU_DHABI_CIRCUIT_GUIDE}">Formula1.com Yas Marina guide, '
            "3 December</a>, lists four Straight Mode zones in dry conditions: the "
            "start/finish straight, between Turns 3–5, between Turns 5–6, and between "
            "Turns 8–9. It places Overtake detection at the entry to Turn 16 and "
            "activation at the start/finish straight. FIA Document 9 V2 sets a 1.0 s detection gap, "
            "a detection line at 5052 m (L23/SC1) and an activation line at 5109 m "
            "(L24). Its diagram labels Straight Mode A1–A4 separately from Overtake. "
            '<a href="https://www.fia.com/system/files/decision-document/'
            '2026_abu_dhabi_grand_prix_-_power_unit_information_v2.pdf#page=2">'
            "FIA Power Unit Information, Document 9 V2, page 2</a>."
        ),
        "tyre_notes": (
            "Falling track temperature through the race means graining early and better grip "
            "later — the classic Yas Marina strategy question is when to give up track position. "
            '<a href="https://press.pirelli.com/the-final-challenge-of-the-season-at-yas-marina/">'
            "Pirelli's 1 December preview</a> says last year's race sat on the one-/two-stop "
            "borderline; cooler evening temperatures this year could make C5 more attractive "
            "as a race tyre. On Turn 9, Pirelli's 1 December preview says the right-hand tyres "
            "are most stressed, while "
            '<a href="https://www.formula1.com/en/latest/article/'
            "what-tyres-will-the-teams-and-drivers-have-for-the-2026-abu-dhabi-grand-prix."
            '6WBwC0BfRpZdK4j7VFTna7">Formula1.com’s 2 December article</a> quotes it as '
            "the left-hand tyres. The published sources conflict; the side is unresolved. "
            "Both describe the surface as more abrasive than Qatar and say this helps limit "
            "graining. This is pre-weekend guidance, not a strategy forecast."
        ),
        "tyre_compounds": ("C3 Hard", "C4 Medium", "C5 Soft"),
        "tyre_compounds_source": (
            "https://press.pirelli.com/tyre-compounds-selected-for-the-final-three-races-of-the-season/"
        ),
        "tyre_mandatory_sets": (
            "The mandatory-set panel lists C5 for Qualifying and C3/C4 for the Race."
        ),
        "tyre_nomination_asset": "pirelli-abu-dhabi-2026-tyre-nominations.jpg",
        "tyre_nomination_source": (
            "https://press.pirelli.com/tyre-compounds-selected-for-the-final-three-races-of-the-season/"
        ),
        "tyre_preview_asset": "pirelli-abu-dhabi-2026-technical-preview.jpg",
        "tyre_preview_source": (
            "https://press.pirelli.com/the-final-challenge-of-the-season-at-yas-marina/"
        ),
        "tyre_preview_source_label": "Pirelli technical preview, 1 December 2026",
        "tyre_preview_details": (
            "For slicks, Pirelli lists minimum starting pressures of 25.0 psi front "
            "and rear, expected stabilized running pressure of at least 26.0 psi "
            "front and rear, and end-of-stint camber limits of -3.00 degrees front "
            "and -2.00 degrees rear. Pirelli said the figures are subject to change "
            "after FP2. As checked on 4 December, its latest Abu Dhabi-specific "
            "release remains the 1 December preview, and the FIA listing contains "
            "no newer pressure or camber limits. Treat these as pre-weekend figures "
            "and recheck before qualifying."
        ),
        "lineup_updates": [
            {
                "team": "Haas",
                "summary": (
                    "Rafael Camara is confirmed for the final two 2026 Grands Prix, "
                    "including Abu Dhabi, alongside Oliver Bearman. This is a race-seat "
                    "confirmation, not an Abu Dhabi FP1 rookie-line-up announcement."
                ),
                "sources": [
                    (
                        "Formula1.com confirmation, 22 November",
                        "https://www.formula1.com/en/latest/article/"
                        "haas-confirm-camara-will-drive-for-the-team-in-final-races-of-2026."
                        "2wYY9ymhyqr7rXcuK6S7bj",
                    ),
                    (
                        "Formula1.com interview, 26 November",
                        "https://www.formula1.com/en/latest/article/"
                        "obviously-not-easy-camara-reacts-to-decision-to-sacrifice-f2-title-"
                        "challenge-for-haas-drive.ltxdSbb5ibvHqIXHBAMId",
                    ),
                ],
            },
        ],
        "drs": 2,
        "lap_record": "1:25.637 — Kevin Magnussen, 2024",
        "notes": [
            "First Grand Prix: 2009.",
            "The day-to-night transition is the defining feature: qualifying conditions match the start of the race, not the end.",
            '<a href="https://www.formula1.com/en/results/2024/races/1252/abudhabi/fastest-laps">'
            "Formula1.com’s 2024 fastest-laps table records Kevin Magnussen’s "
            "1:25.637 on lap 57</a>; the "
            '<a href="https://www.formula1.com/en/latest/article/'
            'what-makes-the-abu-dhabi-grand-prix-special-and-why-you-should-see-it.'
            '2SPlcsPWUwX6RgS752fMKh">2026 Yas Marina guide</a> identifies it as '
            "the current race lap record.",
            "Both 2026 titles are settled before this finale; check the current standings for any remaining-place battles.",
            '<a href="https://www.formula1.com/en/latest/article/haas-confirm-camara-will-drive-for-the-team-in-final-races-of-2026.2wYY9ymhyqr7rXcuK6S7bj">Haas confirmed Rafael Camara</a> for the final two 2026 Grands Prix, including Abu Dhabi; this does not confirm an FP1 rookie outing.',
            '<a href="https://press.pirelli.com/the-final-challenge-of-the-season-at-yas-marina/">Pirelli’s 1 December preview</a> confirms C3/C4/C5, 25.0 psi minimum starting pressure and at least 26.0 psi expected running pressure front and rear, with -3.00° front / -2.00° rear end-of-stint camber limits. Pirelli says the figures may change after FP2.',
        ],
        "storylines": [
            "Both 2026 titles are settled; use the live standings to identify the final positions still mathematically open.",
            '<a href="https://www.formula1.com/en/latest/article/haas-confirm-camara-will-drive-for-the-team-in-final-races-of-2026.2wYY9ymhyqr7rXcuK6S7bj">Haas confirmed Rafael Camara</a> for Abu Dhabi; FP1 rookie entries remain a separate question.',
            '<a href="https://press.pirelli.com/the-final-challenge-of-the-season-at-yas-marina/">Pirelli’s 1 December preview</a> confirms 25.0 psi minimum starting pressure and 26.0 psi expected running pressure on both axles, with -3.00° front / -2.00° rear end-of-stint camber limits; subject to change after FP2.',
            '<a href="https://press.pirelli.com/hadjar-claims-maiden-yas-marina-pole-on-soft/">Pirelli’s post-qualifying outlook</a> keeps one- and two-stop plans in play, with a likely first stop on laps 23–29; these are estimates, not a race prediction.',
        ],
    },
}


def get(slug):
    """Reference data for a racing slug, or {} when we have none yet."""
    return CIRCUITS.get(slug, {})
