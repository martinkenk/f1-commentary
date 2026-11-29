"""Source-reviewed Las Vegas technical information and post-race briefing."""
from html import escape
import content_generic
from f1lib import card, render_penalties, render_reliability
from upgrade_render import render_submissions


FIA_ROOT = "https://www.fia.com/system/files/decision-document/2026_las_vegas_grand_prix_-_"
FIA_POWER_UNIT = FIA_ROOT + "power_unit_information.pdf"
FIA_USAGE = FIA_ROOT + "pu_elements_used_per_driver_up_to_now.pdf"
FIA_NEW = FIA_ROOT + "new_pu_elements_for_this_competition.pdf"
FIA_FP1_FP2_SCRUTINEERING = FIA_ROOT + "fp1_and_fp2_scrutineering.pdf"
FIA_SCRUTINEERING = FIA_ROOT + "fp3_and_qualifying_scrutineering.pdf"
FIA_SC2_SC1_LIMIT = FIA_ROOT + "race_director_notes_-_sc2_-_sc1_times.pdf"
FIA_UPGRADES = FIA_ROOT + "car_presentation_submissions.pdf"
FIA_PIRELLI = FIA_ROOT + "competition_notes_-_pirelli_preview_v3.pdf"
FIA_PRE_QUALIFYING = FIA_ROOT + "post-qualifying_procedure.pdf"
FIA_PRE_RACE = FIA_ROOT + "pre-race_procedure.pdf"
FIA_POST_RACE = FIA_ROOT + "post-race_procedure.pdf"
FIA_CURFEW = FIA_ROOT + "curfew.pdf"
FIA_TIMETABLE = FIA_ROOT + "timetable_v3.pdf"
FIA_CAR_DISPLAY = FIA_ROOT + "car_display_procedure.pdf"
FIA_SELF_SCRUTINEERING = FIA_ROOT + "self_scrutineering.pdf"
FIA_COMPETITION_VISA = FIA_ROOT + "competition_visa.pdf"
FIA_RACE_NOTES_V2 = FIA_ROOT + "race_directors_competition_notes_v2.pdf"
FIA_RACE_NOTES = FIA_ROOT + "race_directors_competition_notes.pdf"
FIA_COVERS_ON_TIME = FIA_ROOT + "covers-on_time_-_corrected.pdf"
FIA_FP1_DELETED_LAPS = FIA_ROOT + "infringement_-_free_practice_1_deleted_lap_times.pdf"
FIA_FP2_DELETED_LAPS = FIA_ROOT + "infringement_-_free_practice_2_deleted_lap_times.pdf"
FIA_FP2_DOUBLE_YELLOW = FIA_ROOT + "infringement_-_free_practice_2_deleted_lap_times_-_double_yellow_flags.pdf"
PEREZ_PENALTY = FIA_ROOT + "infringement_-_car_11_-_causing_a_collision_with_car_51.pdf"
FP1_REPORT = ("https://www.formula1.com/en/latest/article/"
              "fp1-wet-conditions-limit-running-in-first-practice-at-las-vegas-grand-prix."
              "7H085JgIW1k8jM3ysejVqJ")
HAAS_LINEUP_URL = (
    "https://www.formula1.com/en/latest/article/"
    "haas-confirm-camara-to-race-for-the-team-in-las-vegas-as-hirakawa-returns-"
    "for-fp1-appearance.2as7TuSF4UHgXczZlu4245"
)
RACE_RESULT = "https://www.formula1.com/en/results/2026/races/1300/las-vegas/race-result"
RACE_REPORT = (
    "https://www.formula1.com/en/latest/article/"
    "verstappen-wins-exhilarating-las-vegas-grand-prix-from-norris-and-piastri."
    "2eeBWqekZdir9mdDVK9YVX"
)
HAMILTON_PENALTY_REPORT = (
    "https://www.formula1.com/en/latest/article/"
    "hamilton-frustrated-by-really-harsh-las-vegas-penalty-as-hes-quizzed-on-leclerc-clash."
    "5ASq9S5FeEJNdNi6Igej0Z"
)
LECLERC_PENALTY_REPORT = (
    "https://www.formula1.com/en/latest/article/"
    "ill-accept-the-blame-leclerc-embarrassed-for-ferrari-as-he-assesses-latest-hamilton-clash-in-las-vegas."
    "7hVueR5bwYsCGdIaYph3mK"
)
FINAL_CLASSIFICATION = FIA_ROOT + "final_race_classification.pdf"
HAMILTON_TRACK_LIMITS = FIA_ROOT + "infringement_-_car_44_-_leaving_the_track_and_gaining_an_advantage.pdf"
PIRELLI_RACE = "https://press.pirelli.com/verstappen-wins-overtaking-spectacle-on-the-strip/"
PIRELLI_INFOGRAPHICS = (
    "https://www.pirelli.com/global/en-ww/emotions-and-numbers/"
    "formula-1-heineken-las-vegas-grand-prix-2026-202000/"
)
FIA_PARC_FERME = FIA_ROOT + "parts_and_parameters_been_replaced_and_or_changed_during_parc_ferme.pdf"
PEREZ_SUMMONS = FIA_ROOT + "summons_-_car_11_-_alleged_causing_a_collision_with_car_51.pdf"
CAMARA_SUMMONS = FIA_ROOT + "summons_-_car_51_-_alleged_causing_a_collision_with_car_11.pdf"
VERSTAPPEN_FP3_SUMMONS = FIA_ROOT + "summons_-_car_3_-_alleged_erratic_driving_in_turn_16.pdf"
VERSTAPPEN_FP3_DECISION = FIA_ROOT + "decision_-_alleged_driving_erratically.pdf"

UPGRADE_SUBMISSIONS = [
    ("McLaren", 2, [
        ("Floor Furniture", "Performance - Flow Conditioning", "New floor board and floor edge target floor loading."),
        ("Floor Furniture", "Performance - Flow Conditioning", "Rear floor furniture changes condition diffuser flow."),
    ]),
    ("Mercedes", 4, [
        ("Rear Wing", "Circuit specific - Drag Range", "Removed winglet devices reduce drag for Las Vegas."),
        ("Front Bodywork", "Circuit specific - Drag Range", "Trimmed mirror rear stay reduces camber and loading."),
        ("Rear Corner", "Performance - Local Load", "Repositioned rear-corner winglets target the local load requirement."),
        ("Engine Cover", "Cooling Range", "Narrower rear exit matches the event cooling requirement."),
    ]),
    ("Red Bull", 6, [
        ("Front Wing Endplate", "Performance - Local Load", "Lower, shorter dive-plane protects downstream flow stability."),
    ]),
    ("Ferrari", 8, [
        ("Floor Board", "Circuit specific - Drag Range", "Optimised floor-board elements and a single vertical element reduce drag, with some downforce reduction."),
    ]),
    ("Williams", 10, []),
    ("Racing Bulls", 11, [
        ("Floor Board", "Circuit specific - Drag Range", "Shorter-chord board elements reduce floor-generated load."),
        ("Rear Corner", "Circuit specific - Drag Range", "Alternative drum-winglet arrangement reduces load for efficiency."),
        ("Front Wing", "Circuit specific - Balance Range", "Reduced flap chord and incidence extend the low-balance range."),
    ]),
    ("Aston Martin", 13, []),
    ("Haas", 14, [
        ("Rear Wing", "Performance - Drag reduction", "Revised Straight Mode deployment arrangement with associated geometry changes."),
    ]),
    ("Audi", 16, [
        ("Rear Corner", "Circuit Specific - Drag Range", "Revised rear brake-duct deflector matches the circuit efficiency requirement."),
    ]),
    ("Alpine", 18, []),
    ("Cadillac", 19, []),
]

# 19 November report, before the event's newly declared components.
PU_USAGE = [
    ("81", "Oscar Piastri", 4, 3, 3, 2, 3, 3, 5),
    ("1", "Lando Norris", 4, 3, 3, 2, 3, 4, 5),
    ("63", "George Russell", 6, 5, 5, 4, 4, 4, 6),
    ("12", "Kimi Antonelli", 5, 3, 3, 2, 4, 4, 6),
    ("3", "Max Verstappen", 5, 5, 5, 3, 3, 3, 6),
    ("6", "Isack Hadjar", 8, 7, 7, 4, 4, 4, 8),
    ("16", "Charles Leclerc", 5, 4, 4, 3, 3, 3, 6),
    ("44", "Lewis Hamilton", 6, 5, 5, 4, 4, 4, 7),
    ("23", "Alexander Albon", 5, 3, 3, 2, 3, 4, 5),
    ("55", "Carlos Sainz", 4, 4, 3, 2, 3, 4, 5),
    ("41", "Arvid Lindblad", 7, 6, 5, 2, 3, 3, 6),
    ("30", "Liam Lawson", 5, 5, 2, 2, 3, 3, 7),
    ("18", "Lance Stroll", 6, 7, 3, 5, 8, 7, 9),
    ("14", "Fernando Alonso", 5, 6, 3, 5, 7, 6, 9),
    ("51", "Rafael Câmara", 4, 4, 4, 3, 3, 3, 6),
    ("87", "Oliver Bearman", 4, 4, 4, 4, 4, 4, 4),
    ("27", "Nico Hulkenberg", 4, 4, 4, 3, 3, 3, 5),
    ("5", "Gabriel Bortoleto", 5, 5, 5, 4, 6, 6, 7),
    ("10", "Pierre Gasly", 4, 3, 3, 2, 3, 3, 5),
    ("43", "Franco Colapinto", 5, 3, 2, 2, 3, 4, 5),
    ("11", "Sergio Perez", 5, 5, 4, 4, 3, 3, 5),
    ("77", "Valtteri Bottas", 5, 5, 4, 4, 4, 4, 5),
]


def _figure(asset, source, page, caption):
    return (f'<figure class="circuit-fig"><img src="../assets/{asset}-p{page}.png" '
            f'alt="{escape(caption)}" class="circuit-img" loading="lazy" onclick="zoomImg(this)">'
            f'<figcaption>{escape(caption)}. <a href="{source}#page={page}">Original PDF, '
            f'page {page}</a>. Click to zoom.</figcaption></figure>')


def _powerunit():
    rows = "".join("<tr>" + "".join(f"<td>{escape(str(value))}</td>" for value in row)
                   + "</tr>" for row in PU_USAGE)
    return f"""
<h2 class="sec">Las Vegas FIA power and energy map</h2>
<p>FIA Power Unit Information: 6.201 km, standard format, 19–21 November.
Maximum <strong>recharge</strong> per lap is <strong>8.0 MJ</strong> in the race
without Overtake, <strong>8.5 MJ</strong> with Overtake, <strong>6.0 MJ</strong> in
qualifying, <strong>8.5 MJ</strong> in free practice and <strong>9.0 MJ</strong>
on out laps other than in the race. These are recharge limits, not deployment allowances.</p>
<p>Article C5.12.8: power-limited distance <strong>4448 m</strong>, reduction-rate
limit <strong>50 kW/s</strong>. Main overtaking-zone curves are Base–Standard
without Overtake and Base–Overtake with it; elsewhere the race uses Alt 1.
Practice including qualifying uses Base–Overtake. The complete curves and
exception windows remain in the original diagram below.</p>
<p>Alternative-curve sectors: T1–T3, 300–500 m; T5–T12, 1520–3150 m.
Power-reduction exceptions permit 350 kW at T1–T3 (300–500 m), T7–T9
(2000–2200 m), T10–T11 (2670–3100 m), plus [Exit T14, 5100–5700 m].
Reset windows: Exit T3, 540–800 m; [Exit T16, 5700–6200 m]. Brackets apply
only in SQ/Q as the source specifies; they do not establish a Sprint session
at this standard-format event. Higher-speed thresholds are 240 km/h at T3–T4
(450–620 m) and 310 km/h at T10–T12 (2550–3100 m).</p>
<p><strong>Overtake:</strong> 1.0-second detection gap, detection at
<strong>5299 m / L19</strong>, activation at <strong>5400 m / L20</strong>.
Loop labels are not turn numbers. Straight Mode is active aero, separate from
the Overtake energy system; do not describe the map's SM markings as extra
Overtake activation lines.</p>
{_figure("fia-las-vegas-a1e5fd5704ed-06d0a2b4c9220ec2", FIA_POWER_UNIT, 2, "FIA Las Vegas power-unit map, visually reviewed")}
<h2 class="sec">Season usage entering Las Vegas</h2>
<p>The Technical Delegate's <strong>19 November</strong> table is the
pre-addition baseline, not a post-race total and not itself a penalty ruling.
ICE = engine; TC = turbo; EXH = exhaust; MGU-K = kinetic motor-generator;
ES = energy store; PU-CE = control electronics; PU-ANC = ancillary component.</p>
<div class="table-wrap"><table class="data compact"><thead><tr>
<th>No.</th><th>Driver</th><th>ICE</th><th>TC</th><th>EXH</th><th>MGU-K</th>
<th>ES</th><th>PU-CE</th><th>PU-ANC</th></tr></thead><tbody>{rows}</tbody></table></div>
{_figure("fia-las-vegas-2ff6e2a73f1d-0de7b2288d26e13d", FIA_USAGE, 2, "Technical Delegate season-usage baseline, 19 November")}
<h2 class="sec">New components and separately imposed grid sanctions</h2>
<p>Document 14 declares new ICEs for Piastri (previously 4), Antonelli (5) and
Bearman (4); new TCs for Piastri, Norris, Antonelli, Albon, Gasly and Colapinto
(each previously 3), and Sainz and Bearman (4). New exhausts: Norris,
Antonelli, Albon, Sainz, Alonso and Gasly (3), Bearman (4), Colapinto (2).
Bearman also adds an MGU-K (4); Stroll an ES (8) and PU-CE (7).
Piastri and Norris add PU-ANCs (5), and Bearman adds one (4).
Parentheses mean <em>previously used</em>, not the new ordinal.</p>
<div class="table-wrap"><table class="data"><thead><tr><th>Driver</th><th>New ordinal</th>
<th>Stewards' decision</th></tr></thead><tbody>
<tr><td>Piastri</td><td>5th ICE</td><td><a href="{FIA_ROOT}infringement_-_car_81_-_changes_to_pu_element.pdf">Doc 16: 10 places</a></td></tr>
<tr><td>Antonelli</td><td>6th ICE</td><td><a href="{FIA_ROOT}infringement_-_car_12_-_changes_to_pu_element.pdf">Doc 17: 5 places</a></td></tr>
<tr><td>Sainz</td><td>5th TC</td><td><a href="{FIA_ROOT}infringement_-_car_55_-_changes_to_pu_element.pdf">Doc 18: 10 places</a></td></tr>
<tr><td>Stroll</td><td>9th ES; 8th PU-CE</td><td><a href="{FIA_ROOT}infringement_-_car_18_-_changes_to_pu_elements.pdf">Doc 19: 10 places</a></td></tr>
<tr><td>Bearman</td><td>5th ICE, TC, EXH and MGU-K</td><td><a href="{FIA_ROOT}infringement_-_car_87_-_changes_to_pu_elements.pdf">Doc 20: 35 places</a></td></tr>
</tbody></table></div>
<p>These are Las Vegas sanctions for the next race in which each driver
participated, not new Qatar penalties. Use the actual <a href="results.html">
starting grid</a>, not arithmetic subtraction from qualifying.</p>
{''.join(_figure("fia-las-vegas-4306f3b83583-64fd82ee490939fc", FIA_NEW, page, "FIA Document 14 new PU elements") for page in (2, 3, 4))}
<h2 class="sec">FP3 and qualifying scrutineering — FIA Document 47</h2>
<p>The Technical Delegate's five-page report records checks across both
sessions, including fuel flow, ERS recharge, engine and MGU-K limits, car
software and aerodynamic components. <strong>All listed items were found
compliant</strong> with the 2026 Technical Regulations. This is a compliance
report, not a component-use update or penalty.
<a href="{FIA_SCRUTINEERING}">Complete FIA report</a>.</p>
<h2 class="sec">FP1 and FP2 scrutineering — FIA Document 24</h2>
<p>The four-page Technical Delegate report records checks of exhaust
declarations, tyre pressures, fuel-flow and engine limits, ERS recharge, MGU-K,
software and control systems across both practice sessions. <strong>All listed
items were found compliant</strong>; the report is not a component-use update
or penalty. <a href="{FIA_FP1_FP2_SCRUTINEERING}">Complete FIA report</a>.</p>
<h2 class="sec">Approved parc fermé replacements</h2>
<p>In <a href="{FIA_PARC_FERME}">Document 52, 21 November</a>, the Technical
Delegate lists approved replacements and parameter changes across several cars.
Leclerc's Car 16 received previously used energy-store and control-electronics
elements and a new intercooler water pump, with associated parameter changes.
The report says the listed work was approved after written team requests; it
is not itself a penalty decision or an updated season-wide usage table.</p>
"""


MCLAREN_VEGAS_URL = (
    "https://www.formula1.com/en/latest/article/"
    "technically-a-very-interesting-race-stella-reveals-how-norris-and-mclaren-"
    "triumphed-at-interlagos.SRa4ORrmm9CcPqhwssoum"
)
REDBULL_VEGAS_URL = (
    "https://www.formula1.com/en/latest/article/"
    "the-rb22-tweaks-that-helped-verstappen-take-victory-in-las-vegas."
    "67NV2uD7vnuxKuW9SHi685"
)
ANTONELLI_TITLE_URL = (
    "https://www.formula1.com/en/latest/article/"
    "antonelli-crowned-youngest-ever-f1-champion-as-verstappen-wins-eventful-"
    "mexico-git-grand-prix.xpMMeef0KmRURs9IDs3LH"
)
MERCEDES_TITLE_URL = (
    "https://www.formula1.com/en/latest/article/"
    "norris-beats-verstappen-in-wet-sao-paulo-gp-thriller-as-mercedes-win-"
    "constructors-championship.7JN7MXLZf5lk5l0C3gfKGI"
)


def build_pages(ctx, env):
    pages = content_generic.build_pages(ctx, env)
    if ctx.get("status") == "past":
        preview = content_generic.card(
            "What to watch for here",
            content_generic.ul_or(ctx["ref"].get("storylines")),
            "bi-people",
            "accent",
        )
        result = card(
            "Las Vegas race result",
            f"""<p>Max Verstappen won, with Lando Norris second and Oscar Piastri
third. These are the completed Las Vegas results, not a forecast for the next
round. <a href="{RACE_RESULT}">Official race classification</a>.</p>""",
            "bi-flag-checkered",
            "accent",
        )
        pages["teams"]["body"] = pages["teams"]["body"].replace(preview, result, 1)
    pages["rookies"]["body"] = card(
        "Actual Las Vegas FP1 substitutions",
        f"""<p>Dino Beganovic drove Lewis Hamilton's Ferrari, Ryo Hirakawa replaced
Oliver Bearman at Haas, and Jak Crawford took Fernando Alonso's Aston Martin.
These are practice substitutions, not changes to the race line-up. Rain limited
the hour to installation running with no official timed laps.
<a href="{FP1_REPORT}">Official completed-session report</a>.</p>
<p>Separately, Haas confirmed Rafael Camara as a race entrant alongside Bearman;
Hirakawa replaced Bearman for FP1 only.
<a href="{HAAS_LINEUP_URL}">Formula1.com, 16 November</a>.</p>""",
        "bi-person-badge", "accent")
    haas_lineup = card(
        "Haas race line-up and FP1 substitution",
        f"""<p>Rafael Camara was confirmed to race alongside Ollie Bearman at Las
Vegas; Ryo Hirakawa replaced Bearman for FP1 only. The practice substitution
does not describe the race line-up.
<a href="{HAAS_LINEUP_URL}">Formula1.com, 16 November</a>.</p>""",
        "bi-people",
        "accent",
    )
    update = card(
        "McLaren's Las Vegas package is now documented",
        f"""<p>The FIA car-presentation filing lists two McLaren floor-furniture
items: a new floor board and a floor-edge change, both described as performance
flow-conditioning work. Andrea Stella's earlier interview previewed more parts
for Las Vegas but did not identify them. That interview is a team statement and
was not an FIA filing. The event filing is evidence of declared parts, not proof
of a measured lap-time gain. <a href="{FIA_UPGRADES}">
FIA team submissions</a> · <a href="{MCLAREN_VEGAS_URL}" target="_blank"
rel="noopener">Formula1.com, 9 November</a>.</p>""",
        "bi-tools",
        "accent",
    )
    red_bull_update = card(
        "Red Bull's Las Vegas front-wing update",
        f"""<p>Formula1.com's 24 November technical report says Red Bull ran a new
front-wing endplate to complement earlier sidepod changes and compared endplate
versions while working on Max Verstappen's car balance. The FIA filing lists
one front-wing-endplate declaration and describes a lower, shorter dive-plane
intended to protect downstream flow stability. This is technical context, not
evidence of a measured lap-time gain. <a href="{REDBULL_VEGAS_URL}"
target="_blank" rel="noopener">Formula1.com report</a> ·
<a href="{FIA_UPGRADES}">FIA team submissions</a>.</p>""",
        "bi-tools",
        "accent",
    )
    championships = card(
        "Both 2026 championships are settled",
        f"""<p>Kimi Antonelli clinched the Drivers' Championship with third place
in Mexico City on 1 November. Mercedes secured the Constructors' title in São
Paulo on 8 November, where George Russell finished fourth and Antonelli fifth.
The Las Vegas weekend is no longer a title-decider; focus on race wins and the
remaining finishing positions. <a href="{ANTONELLI_TITLE_URL}" target="_blank"
rel="noopener">Formula1.com on Antonelli's title</a> ·
<a href="{MERCEDES_TITLE_URL}" target="_blank" rel="noopener">Formula1.com on
Mercedes' title</a>.</p>""",
        "bi-trophy",
        "accent",
    )
    pending = content_generic.pending(
        "Team-by-team weekend storylines", "in the week before the race"
    )
    pages["teams"]["body"] = pages["teams"]["body"].replace(
        pending,
        haas_lineup + update + red_bull_update,
    )
    pages["upgrades"]["body"] = render_submissions(
        UPGRADE_SUBMISSIONS, source_url=FIA_UPGRADES,
        asset_prefix="fia-las-vegas-2033bd1bf5b6-90bbeb5438e3a5c1",
        document="FIA Car Presentation Submissions", event="Las Vegas",
        issued="19 November 2026") + update
    pages["powerunit"]["body"] = _powerunit()
    circuit_source = FIA_ROOT + "competition_notes_-_circuit_map_pit_lane_drawing_emergency_exits_map_and_red_zone.pdf"
    pages["circuit"]["body"] += f"""
<h2 class="sec">2026 active-aero and circuit operations</h2>
<p>The FIA circuit map marks three Straight Mode zones, distinct from the
single electrical Overtake zone. Normal/low-grip activation points are:
zone 1, 40/90 metres after Turn 4; zone 2, 110/150 metres after Turn 12;
zone 3, 45/95 metres after Turn 16. The map labels Overtake detection at
the Turn 16 exit and activation 40 metres after Turn 16.
<a href="powerunit.html">The separate PU sheet</a> provides its centreline
metre references, gap threshold and energy curves.</p>
<p>Sector 1 timing is 90 metres after Turn 5; Sector 2 timing is 170 metres
after Turn 12. The speed trap is 140 metres before Turn 14. The pit-lane
drawing specifies an 80 km/h limit and marks Safety Car lines separately
from the pit-lane speed-limit lines. The complete source also marks marshal
posts, emergency exits and the medical/helicopter red zone.
<a href="{circuit_source}">FIA circuit and operational maps</a>.</p>
{_figure("fia-las-vegas-f7a696e2bf75-0541c9259419e977", circuit_source, 2, "FIA circuit map: normal and low-grip Straight Mode, Overtake and timing lines")}
<h2 class="sec">Safety Car line time — FIA Document 21</h2>
<p>Race Director's Note 21 (19 November, 22:02) requires cars to stay
<strong>below 2:00.0 between the Safety Car lines</strong> on any lap during
and after qualifying, and on reconnaissance laps while the pit exit is open
for the race. This is a maximum-time instruction between the marked lines,
not a sector or full-lap target.
<a href="{FIA_SC2_SC1_LIMIT}">Original FIA note</a>.</p>"""
    race_tyres = f"""
<h2 class="sec">Actual race strategy: Soft to Medium for the podium</h2>
<p>Pirelli's post-race report confirms Verstappen, Norris and Piastri all started
on Softs and switched to Mediums during the lap-19 Safety Car period. Antonelli,
Lawson and Bearman started on Mediums. The complete chart records 23 pit stops;
its bars show stint compounds, used/new status and stop laps, <strong>not
stationary stop durations or pitlane elapsed times</strong>.</p>
<p>Pirelli reports a longest Medium stint of 30 tyre laps and Lawson's Soft
stint of 33. Those are reported tyre ages, not an inferred remaining-set
inventory. Track temperature was around 12°C. These are actual race findings,
not the earlier one-stop forecast. <a href="{PIRELLI_RACE}">Pirelli, 22 November</a> ·
<a href="{PIRELLI_INFOGRAPHICS}">Official Pirelli race infographics</a>.</p>"""
    for asset, caption in (
        ("pirelli-las-vegas-2026-pitstops.jpg", "Actual driver-by-driver stints and stop laps; used/new key retained"),
        ("pirelli-las-vegas-2026-race-stints.jpg", "Actual longest stints, compound use and fastest laps"),
    ):
        race_tyres += f"""
<figure class="circuit-fig">
<img src="../assets/{asset}" class="circuit-img" loading="lazy"
alt="{caption}" role="button" tabindex="0" onclick="zoomImg(this)"
onkeydown="if(event.key==='Enter'||event.key===' '){{event.preventDefault();zoomImg(this)}}">
<figcaption>{caption}. <a href="{PIRELLI_RACE}">Pirelli race report</a> ·
<a href="../assets/{asset}">Full-resolution original</a>.</figcaption></figure>"""
    pages["tyres"]["body"] = race_tyres + pages["tyres"]["body"]
    pages["reliability"] = dict(
        kicker="Post-race", title="Reliability & Pit Stops",
        sub="Official classifications and Pirelli's actual race-stint chart.",
        body=render_reliability(ctx) + race_tyres)
    pages["tyres"]["body"] += f"""
<h2 class="sec">Pre-race strategy context, not a race-set inventory</h2>
<p>Pirelli's 16 November preview favoured one stop on paper, with all three
compounds potentially usable. Cold tyres after the pit exit weakened the
traditional undercut. Its complete infographic gives an average pit-stop loss
of 21 seconds; this is a preview estimate, not stationary stop time.
The graphic's 20–22 November header does not override the official calendar's
19–21 November local sessions. The newer FIA V3 prescriptions below take
precedence over the preview. No driver-by-driver remaining sets or actual
race stints are inferred from either source.
<a href="https://press.pirelli.com/the-night-time-challenge-of-las-vegas/">Pirelli preview</a>.</p>
<h2 class="sec">Reviewed Pirelli prescriptions — V3 / Issue C</h2>
<p>C3/C4/C5; mandatory race compounds C3 and C4, Q3 compound C5.
Minimum starting pressures, front/rear: slick 27.5/28.0 psi; intermediate
29.0/29.0 psi; wet 29.0/28.5 psi. Expected stabilised minima: slick
28.0/28.5 psi, intermediate and wet 29.5/29.5 psi. Camber limits,
front/rear: slick −3°/−1.75°, intermediate and wet −3.25°/−2.25°.
Maximum tyre heating: slick/intermediate 70°C, wet 60°C, at most two hours.
These are prescriptions, not the driver-by-driver remaining race-set inventory.</p>
{_figure("fia-las-vegas-d7c138a1cb75-e5af5f2c22303676", FIA_PIRELLI, 2, "Pirelli prescriptions V3, document version 5 Issue C")}"""
    pages["notes"]["body"] = (
        championships + haas_lineup + update + pages["notes"]["body"]
    )
    pages["notes"]["body"] += f"""
<p><strong>Race control:</strong> keep below 2:00.0 between the Safety Car
lines during and after qualifying and on race-reconnaissance laps with the pit
exit open. <a href="{FIA_SC2_SC1_LIMIT}">FIA Document 21</a>.</p>"""
    pages["schedule"]["body"] += f"""
<h2 class="sec">FIA procedure and compliance documents</h2>
<p><strong>Post-qualifying procedure:</strong> the top three drivers had to
weigh immediately after the session, remain fully attired and attend the FIA
interviews and podium media commitments in the prescribed order. Cars that stop
during qualifying must proceed through the FIA scales through the pit lane.
<a href="{FIA_PRE_QUALIFYING}#page=2">FIA post-qualifying procedure</a>.</p>
<p><strong>Pre-race procedure:</strong> all drivers moved to the national-anthem
position no later than 19:42 and remained attired in the pit lane until 19:42.
The procedure is an instruction, not a report of compliance.
<a href="{FIA_PRE_RACE}#page=2">FIA pre-race procedure</a>.</p>
<p><strong>Post-race procedure:</strong> the top three weighed after the chequered
flag, took the podium in 1st/2nd/3rd order and were escorted back to the pit lane
and press conference. The procedure is not evidence of compliance or an individual
ruling. <a href="{FIA_POST_RACE}#page=2">FIA post-race procedure</a>.</p>
<p><strong>Curfew and weekend forms:</strong> the official timetable, corrected
covers-on-time report, curfew report, self-scrutineering declaration, competition
visa and car-display procedure remain linked source records. The Friday display
ran 15:00–16:00 local at one team's pit-stop position, with only that car shown
and major aerodynamic/bodywork components unrun before display.
<a href="{FIA_TIMETABLE}#page=2">Timetable</a> ·
<a href="{FIA_CURFEW}">Curfew</a> ·
<a href="{FIA_COVERS_ON_TIME}">Corrected covers-on-time report</a> ·
<a href="{FIA_CAR_DISPLAY}#page=2">Car display</a> ·
<a href="{FIA_SELF_SCRUTINEERING}">Self-scrutineering</a> ·
<a href="{FIA_COMPETITION_VISA}#page=2">Competition visa</a>.</p>
<p><strong>Race-control V2:</strong> the revised competition notes retain 23:02
as the Qualifying lap-time car-line deadline and confirm the race lapping,
blue-cockpit-light and marshalling-system rules.
<a href="{FIA_RACE_NOTES}#page=2">FIA competition notes</a> ·
<a href="{FIA_RACE_NOTES_V2}#page=2">FIA competition notes V2</a>.</p>
<p><strong>Practice deleted laps:</strong> separate FP1 and FP2 documents record
lap deletions and the double-waved-yellow-sector FP2 ruling; they are not
classified race penalties or grid consequences.
<a href="{FIA_FP1_DELETED_LAPS}#page=2">FP1 deleted laps</a> ·
<a href="{FIA_FP2_DELETED_LAPS}#page=2">FP2 deleted laps</a> ·
<a href="{FIA_FP2_DOUBLE_YELLOW}#page=2">FP2 double yellow</a>.</p>"""
    recap = f"""<h2 class="sec">Las Vegas result and Qatar carry-over</h2>
<p>Max Verstappen won from Lando Norris (+0.639s) and Oscar Piastri (+1.529s).
Antonelli qualified first but did not start on pole after his PU sanction.
<a href="{RACE_RESULT}">Official race classification</a> ·
<a href="results.html">All session tables and actual starting grid</a>.</p>
<p><strong>Hamilton's penalty and final classification:</strong>
Stewards' Document 54 orders a 10-second penalty for Lewis Hamilton after
leaving the track at Turn 8 and retaining an advantage. Formula1.com's
post-race report says Hamilton finished seventh after serving this separate
penalty; the final Document 65 classification lists him seventh at +12.795s
and its footnote names the Leclerc and Hadjar penalties. The sources therefore
agree on Hamilton's classified result; the absent Doc 54 footnote does not
indicate a contrary final order.
<a href="{HAMILTON_TRACK_LIMITS}">Document 54</a> ·
<a href="{FINAL_CLASSIFICATION}">Document 65</a> ·
<a href="{HAMILTON_PENALTY_REPORT}">Formula1.com on Hamilton's penalty</a> ·
<a href="{LECLERC_PENALTY_REPORT}">Formula1.com on the final classification</a>.</p>
<p>FP1 finished with <strong>no timed laps</strong> in wet conditions: installation
running is not a classification. <a href="{FP1_REPORT}">Official FP1 report</a>.</p>
<p><strong>Qatar watch:</strong> Stewards' Documents 55 and 56 summoned Sergio
Perez (Car 11) and Rafael Câmara (Car 51), respectively, over the alleged Turn 14
incident at 20:33; summonses are allegations, not rulings. The later Document 61
decision found Perez wholly responsible. Because he retired and could not serve
the 10-second time penalty, it became a five-place drop at his next race.
<a href="{PEREZ_SUMMONS}">Doc 55: Perez summons</a> ·
<a href="{CAMARA_SUMMONS}">Doc 56: Câmara summons</a> ·
<a href="{PEREZ_PENALTY}">Doc 61: Stewards' ruling</a> ·
<a href="../qatar/notes.html">Qatar briefing</a>.</p>"""
    for slug in ("overview", "notes"):
        pages[slug]["body"] = recap + pages[slug]["body"]
    pages["notes"]["body"] = pages["notes"]["body"].replace(
        content_generic.pending(
            "Session-by-session commentary notes", "as the weekend runs", "bi-mic"
        ),
        '<p>The weekend is complete. <a href="results.html">Official session '
        'classifications</a> and <a href="news.html">session reports</a> retain '
        "the full event record.</p>",
    )
    fp3_summons = card(
        "FP3 erratic-driving summons: no further action",
        f"""<p>FIA Document 29 summoned Max Verstappen over alleged erratic
driving at 16:33 during FP3. Document 38 resolved that same summons: the
Stewards reviewed video, telemetry, radio and onboard footage, and took no
further action. They noted that Verstappen stopped weaving at the entry to
Turn 17 and allowed Franco Colapinto's Car 43 to pass; the earlier energy-
deployment issue and the circumstances were mitigating factors. This was not
a penalty and is distinct from Document 37's Turn 14 warning.
<a href="{VERSTAPPEN_FP3_SUMMONS}">Document 29 summons</a> ·
<a href="{VERSTAPPEN_FP3_DECISION}">Document 38 decision</a> ·
<a href="{ctx['fia_url']}">FIA event document listing</a>.</p>""",
        "bi-check-circle",
        "accent",
    )
    lindblad_unsafe_release = card(
        "Arvid Lindblad summons followed by ruling",
        f"""<p>FIA Document 39 summoned the Racing Bulls team representative over
an alleged unsafe release of Car 41 at 20:29. Document 45 later found that
Lindblad's car was released into the path of Alex Albon's Car 23 and fined the
team €5,000. The summons was an allegation, not the finding; the ruling and
full report appear in the table below.
<a href="{FIA_ROOT}summons_-_car_41_-_alleged_unsafe_release.pdf">Document 39
summons</a> · <a href="{FIA_ROOT}infringement_-_car_41_unsafe_release.pdf">
Document 45 ruling</a>.</p>""",
        "bi-exclamation-triangle",
        "accent",
    )
    pages["penalties"] = dict(
        kicker="FIA race control",
        title="Penalties & Stewards",
        sub="FIA rulings, fines, warnings and summonses, with allegations distinguished from findings.",
        body=render_penalties(
            ctx,
            intro_html=fp3_summons + lindblad_unsafe_release,
            fia_url=ctx.get("fia_url", ""),
        ),
    )
    return pages
