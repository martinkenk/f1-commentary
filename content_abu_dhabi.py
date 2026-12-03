"""Source-reviewed team watch for the 2026 Abu Dhabi season finale."""
import content_generic
from circuits import F1_ABU_DHABI_CIRCUIT_GUIDE
from f1lib import card


F1DB_RELEASE = "https://github.com/f1db/f1db/releases/tag/v2026.22.0"
TEAM_STANDINGS = "https://www.formula1.com/en/results/2026/team"
DRIVER_STANDINGS = "https://www.formula1.com/en/results/2026/drivers"
ABU_DHABI_SCHEDULE = (
    "https://www.formula1.com/en/latest/article/"
    "formula-1-etihad-airways-abu-dhabi-grand-prix-2026."
    "5mmDojxBdiltjPgeIxAKOq"
)
CONSTRUCTORS_GUIDE = (
    "https://www.formula1.com/en/latest/article/"
    "the-beginners-guide-to-the-f1-constructors-championship."
    "66nTfWSqrUYv3bnbosPkHV"
)
STELLA_REPORT = (
    "https://www.formula1.com/en/latest/article/"
    "why-stella-is-encouraged-ahead-of-mclarens-championship-showdown-with-red-bull."
    "5kp23twZUrWJh6Ez8FdhOE"
)
AUDI_REPORT = (
    "https://www.formula1.com/en/latest/article/"
    "we-did-everything-we-could-bortoleto-hopeful-for-audi-in-championship-fight-"
    "after-qatar-point-score.2ggFTtRC2Eki9aEviWQZUh"
)
HAAS_REPORT = (
    "https://www.formula1.com/en/latest/article/"
    "why-bearman-believes-haas-threw-away-crucial-opportunity-for-points-in-qatar."
    "4z71PZoWFlMnLYn1z7yFJW"
)
FIA_PIRELLI_PREVIEW = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_competition_notes_-_pirelli_preview.pdf"
)
FIA_COMPETITION_VISA = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_competition_visa.pdf"
)
FIA_TIMETABLE = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_timetable_v2.pdf"
)
FIA_POWER_UNIT_INFORMATION = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_power_unit_information.pdf"
)
SLATER_TEST = (
    "https://www.formula1.com/en/latest/article/"
    "slater-to-drive-for-audi-in-abu-dhabi-post-season-test."
    "vpzPMVWHL9FedzM0uZF9m"
)
CADILLAC_TEST_LINEUP = (
    "https://www.cadillacf1team.com/news/"
    "cadillac-formula-1-r-team-confirms-driver-line-up-for-abu-dhabi-post-season-test"
)
PIRELLI_TYRE_ALLOCATION = (
    "https://www.formula1.com/en/latest/article/"
    "what-tyres-will-the-teams-and-drivers-have-for-the-2026-abu-dhabi-grand-prix."
    "6WBwC0BfRpZdK4j7VFTna7"
)
PIRELLI_PREVIEW = "https://press.pirelli.com/the-final-challenge-of-the-season-at-yas-marina/"


def _edition_count_note():
    return f"""
<div class="callout accent"><strong>Abu Dhabi edition-count discrepancy:</strong>
F1DB's checksum-verified v2026.22.0 release records 17 completed Abu Dhabi/Yas
Marina races from 2009 through 2025, so 2026 is scheduled to be the 18th edition,
consistent with Formula1.com's 3 December guide. Pirelli's 1 December preview
calls 2025 the 18th consecutive edition; that source count is one year ahead and
is not adopted. <a href="{F1DB_RELEASE}">F1DB release</a> ·
<a href="{F1_ABU_DHABI_CIRCUIT_GUIDE}">Formula1.com circuit guide</a> ·
<a href="{PIRELLI_PREVIEW}">Pirelli preview</a>.</div>
"""


def _fia_tyre_prescriptions():
    return f"""
<h2 class="sec">FIA tyre prescriptions — Competition Notes, Document 2</h2>
<p>The FIA's version 5, Issue A Pirelli preview confirms the slick limits and also
publishes intermediate and wet prescriptions. Mandatory race tyres are C3 and C4;
C5 is the Q3 tyre. These are operating limits, not a driver-by-driver remaining-set
inventory.</p>
<div class="table-wrap"><table class="data compact">
  <thead><tr><th>Tyre</th><th>Axle</th><th class="num">Minimum starting pressure</th>
    <th class="num">Expected stabilized pressure</th><th class="num">Camber limit</th></tr></thead>
  <tbody>
    <tr><td>Slick</td><td>Front</td><td class="num">25.0 psi</td><td class="num">≥26.0 psi</td><td class="num">−3°</td></tr>
    <tr><td>Slick</td><td>Rear</td><td class="num">25.0 psi</td><td class="num">≥26.0 psi</td><td class="num">−2.00°</td></tr>
    <tr><td>Intermediate</td><td>Front</td><td class="num">26.0 psi</td><td class="num">≥27.0 psi</td><td class="num">−3.25°</td></tr>
    <tr><td>Intermediate</td><td>Rear</td><td class="num">26.0 psi</td><td class="num">≥27.0 psi</td><td class="num">−2.25°</td></tr>
    <tr><td>Wet</td><td>Front</td><td class="num">24.0 psi</td><td class="num">≥27.0 psi</td><td class="num">−3.25°</td></tr>
    <tr><td>Wet</td><td>Rear</td><td class="num">24.0 psi</td><td class="num">≥27.0 psi</td><td class="num">−2.25°</td></tr>
  </tbody>
</table></div>
<p>Maximum tyre heating time is 2 hours for slicks, intermediates and wets. The FIA
defines the temperature checks at the tread and sidewall, not at blanket or controller
set-points; its note allows prescriptions to be revised during the event.</p>
<p class="src">Source: <a href="{FIA_PIRELLI_PREVIEW}#page=2" target="_blank" rel="noopener">
FIA Competition Notes — Pirelli Preview, Document 2, version 5 Issue A, page 2</a>.
Values were visually checked against the original page image.</p>
"""


def _pirelli_tyre_allocation():
    return f"""
<h2 class="sec">Pirelli's Abu Dhabi set allocation</h2>
<p>Formula1.com reports that each driver has two sets of C3 Hard, three C4 Medium
and eight C5 Soft tyres for the weekend, with an extra Soft set reserved for
drivers who reach Q3. Intermediate and full-wet tyres are also available. If the
race is dry, drivers must use at least two different slick compounds.</p>
<p>These are initial weekend allocations, not the remaining sets available for the race;
keep them separate from the event's race-set inventory.</p>
<p>Pirelli's event-preview graphic lists an average pit-stop loss of 23 seconds. This is
a pre-weekend estimate, not a measured Abu Dhabi race value.
<a href="{PIRELLI_PREVIEW}">Pirelli's 1 December preview</a>.</p>
<p class="src">Source: <a href="{PIRELLI_TYRE_ALLOCATION}" target="_blank" rel="noopener">
Formula1.com, “What tyres will the teams and drivers have for the 2026 Abu Dhabi
Grand Prix?”, 2 December 2026</a>.</p>
"""


def _fia_visa_summary():
    return f"""
<div class="callout accent">
  <strong>FIA Competition Visa:</strong> Visa 23F1/301126 covers 3–6 December at
  Yas Marina. It lists a 5.281 km lap and a 58-lap / 120-minute Grand Prix, starting
  Sunday 6 December at 17:00 local time. Appendix B3 also schedules post-season
  tests for 8–10 December. The weekend timetable below gives the Formula 1 session
  schedule.
  <span class="src">Source: <a href="{FIA_COMPETITION_VISA}#page=3" target="_blank" rel="noopener">
  FIA Competition Visa, Appendix B3, page 3</a>;
  <a href="{FIA_COMPETITION_VISA}#page=4" target="_blank" rel="noopener">page 4</a>;
  <a href="{FIA_COMPETITION_VISA}#page=9" target="_blank" rel="noopener">Sunday timetable, page 9</a>;
  <a href="{FIA_COMPETITION_VISA}#page=10" target="_blank" rel="noopener">post-season test timetable, page 10</a>.</span>
</div>
"""


def _fia_timetable_summary():
    return f"""
<h2 class="sec">Revised FIA weekend timetable</h2>
<p>FIA Timetable V2, Document 3, issued 2 December, confirms Formula 1's
standard non-Sprint format: Friday 4 December has FP1 at 13:30 and FP2 at
17:00; Saturday 5 December has FP3 at 14:30 and Qualifying at 18:00; the
Grand Prix starts Sunday 6 December at 17:00 local time. A separate FIA
Formula 2 Sprint Race is scheduled for Saturday at 16:15. These F1 session
times match the calendar above.</p>
<p class="src">FIA Timetable V2: <a href="{FIA_TIMETABLE}#page=3" target="_blank"
rel="noopener">Friday, page 3</a> · <a href="{FIA_TIMETABLE}#page=4"
target="_blank" rel="noopener">Saturday, page 4</a> ·
<a href="{FIA_TIMETABLE}#page=5" target="_blank" rel="noopener">Sunday, page 5</a>.
</p>
"""


def _fia_power_unit_summary():
    return f"""
<h2 class="sec">FIA power and energy limits — Document 5</h2>
<p>The FIA's 3 December Power Unit Information map gives a maximum recharge per
lap of 8.5 MJ in the race when Overtake is inactive and 9.0 MJ when it is active;
the limits are 6.5 MJ in qualifying, 9.0 MJ in free practice, and 9.0 MJ on
out-laps other than in a Race.
It sets a 3065 m power-limited distance and a 100 kW/s maximum PU power-reduction
rate.</p>
<p>For maximum ERS-K DC power, the map assigns Base–Standard in the main
overtaking zones when Overtake is inactive and Base–Overtake when active; Alt 1
applies elsewhere on the lap, while Base–Overtake applies in practice and
qualifying. Article C5.2.8iii applies the alternative curve in T12–T16
(4300–5000 m). Article C5.12.4 permits a reduction greater than 150 kW at up to
350 kW in T12–T14 (4300–4520 m), T15–T16 (4780–4950 m), and, for sprint
qualifying and qualifying only, Exit T16 (5000–5200 m). Article C5.12.5 permits
MGU-K power-reduction resets at Exit T2 (800–1050 m) and, for sprint qualifying
and qualifying only, Exit T16 (5100–5300 m). The higher-speed threshold applies
at T2–T3 (550–850 m) at 270 km/h.</p>
<p>Article B7.2 sets a 1.0 s detection gap, a detection line at 5052 m
(L23/SC1), and an activation line at 5109 m (L24). These are electrical
Overtake references, not Straight Mode activation points. The FIA diagram
labels Straight Mode A1–A4 separately. <a href="{FIA_POWER_UNIT_INFORMATION}#page=2"
target="_blank" rel="noopener">FIA Power Unit Information, Document 5, page 2</a>;
values and map labels were checked against the original screenshot.</p>
<p><a href="{F1_ABU_DHABI_CIRCUIT_GUIDE}" target="_blank" rel="noopener">
Formula1.com's 3 December Yas Marina guide</a> places the four dry-condition
Straight Mode zones on the start/finish straight, between Turns 3–5, 5–6 and
8–9. It locates Overtake detection at the entry to Turn 16 and activation on
the start/finish straight. The FIA diagram shows paired red/blue A1–A4 markers;
it does not tabulate separate meter values for those Straight Mode markers.</p>
"""


def build_pages(ctx, env):
    pages = content_generic.build_pages(ctx, env)
    if ctx.get("status") not in ("future", "live"):
        return pages

    power_unit_pending = content_generic.pending(
        "The FIA power-unit and energy-map document for this event",
        "with the event documents in the race week",
    )
    if power_unit_pending not in pages["powerunit"]["body"]:
        raise ValueError("Could not locate Abu Dhabi's FIA power-unit placeholder")
    pages["powerunit"]["body"] = _fia_power_unit_summary() + pages["powerunit"]["body"].replace(
        power_unit_pending, "", 1
    )
    pages["tyres"]["body"] += _fia_tyre_prescriptions() + _pirelli_tyre_allocation()
    pages["schedule"]["body"] = (
        _fia_visa_summary()
        + _fia_timetable_summary()
        + f'<p><strong>Post-season test, Tuesday 8 December:</strong> Cadillac '
        f'confirms Zhou Guanyu in its Pirelli tire-testing car and Felipe Drugovich '
        f'in the Young Driver test car. '
        f'<a href="{CADILLAC_TEST_LINEUP}">Official Cadillac driver line-up</a>. '
        f'Formula1.com reports that Audi will run Freddie Slater in the Young '
        f'Driver Test at Yas Marina, but does not specify his test day. '
        f'This is separate from the Grand Prix and its FP1 line-up. '
        f'<a href="{SLATER_TEST}">Official announcement</a>.</p>'
        + pages["schedule"]["body"]
    )
    pages["notes"]["body"] = (
        f'<div class="callout accent"><strong>FIA power-unit map:</strong> '
        f'9.0 MJ race recharge with Overtake active versus 8.5 MJ inactive; '
        f'6.5 MJ in qualifying; 3065 m power-limited distance and 100 kW/s rate. '
        f'Overtake detection/activation are 5052 m (L23/SC1) and 5109 m (L24), '
        f'distinct from Straight Mode. A1–A4 run on the start/finish straight, '
        f'Turns 3–5, 5–6 and 8–9. '
        f'<a href="powerunit.html">Full energy map</a> · '
        f'<a href="{FIA_POWER_UNIT_INFORMATION}#page=2">FIA Document 5, page 2</a> · '
        f'<a href="{F1_ABU_DHABI_CIRCUIT_GUIDE}">Formula1.com circuit guide</a>.</div>'
        '<div class="callout accent"><strong>FIA tyre check:</strong> '
        'the event prescription now confirms slick, intermediate and wet limits; '
        '<a href="tyres.html">see the full table on Tyres &amp; Strategy</a>. '
        f'<strong>Pirelli allocation:</strong> two C3 Hard, three C4 Medium and '
        f'eight C5 Soft sets per driver, with an extra Soft for Q3 and two slick '
        f'compounds required in a dry race; these are initial allocations, not '
        f'remaining sets. Pirelli estimates an average pit-stop loss of 23 seconds '
        f'in its pre-weekend graphic; this is not a measured race value. '
        f'<a href="{PIRELLI_TYRE_ALLOCATION}">Formula1.com, 2 December</a> · '
        f'<a href="{PIRELLI_PREVIEW}">Pirelli preview, 1 December</a>.</div>'
        + _edition_count_note()
        + pages["notes"]["body"]
    )
    pages["facts"]["body"] += _edition_count_note()
    pages["teams"]["body"] = card(
        "Constructor places still open",
        f"""<p>Mercedes have clinched the title and Ferrari are secured in second.
McLaren and Red Bull are level on 456 points for third. After Qatar, McLaren
principal Andrea Stella said the team's tyre choice had been wrong and that
Lando Norris's car-related start issue needed attention before Abu Dhabi.
Oscar Piastri finished third and Norris fifth.
<a href="{STELLA_REPORT}">Formula1.com report, 30 November</a>.</p>
<p>Racing Bulls lead Alpine 116–87 for fifth, while Haas lead Audi 31–29 for
seventh. One non-Sprint Grand Prix remains, with up to 43 points available to
a team; Alpine can still catch Racing Bulls. Audi's Gabriel Bortoleto scored
the final point in Qatar; Haas's Oliver Bearman finished 11th and attributed
the lost chance to strategy.
<a href="{TEAM_STANDINGS}">Official Teams' standings</a> ·
<a href="{AUDI_REPORT}">Formula1.com on Bortoleto</a> ·
<a href="{HAAS_REPORT}">Formula1.com on Bearman</a> ·
<a href="{ABU_DHABI_SCHEDULE}">official Abu Dhabi timetable</a> ·
<a href="{CONSTRUCTORS_GUIDE}">Constructors' scoring guide</a>.</p>
<p>Haas (31), Audi (29), Williams (16), Aston Martin (7) and Cadillac (0)
occupy P7–P11, separated by less than one team's maximum race score; those
positions remain mathematically open. George Russell (282), Lewis Hamilton
(275) and Lando Norris (274) are separated by eight points in the fight for
third in the Drivers' Championship.
<a href="{TEAM_STANDINGS}">Official Teams' standings</a> ·
<a href="{DRIVER_STANDINGS}">Official Drivers' standings</a>.</p>""",
        "bi-flag-checkered",
        "accent",
    ) + pages["teams"]["body"]
    return pages
