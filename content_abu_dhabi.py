"""Source-reviewed team watch for the 2026 Abu Dhabi season finale."""
import content_generic
from circuits import F1_ABU_DHABI_CIRCUIT_GUIDE
from f1lib import card, render_penalties, render_reliability
from upgrade_render import render_submissions


F1DB_RELEASE = "https://github.com/f1db/f1db/releases/tag/v2026.22.0"
F1_ABU_DHABI_NEED_TO_KNOW = (
    "https://www.formula1.com/en/latest/article/"
    "need-to-know-the-most-important-facts-stats-and-trivia-ahead-of-the-2026-"
    "abu-dhabi-grand-prix.2VoPE7vh4aYnpjowln9nOf"
)
TEAM_STANDINGS = "https://www.formula1.com/en/results/2026/team"
DRIVER_STANDINGS = "https://www.formula1.com/en/results/2026/drivers"
QATAR_RACE_RESULT = "https://www.formula1.com/en/results/2026/races/1301/qatar/race-result"
ABU_DHABI_SCHEDULE = (
    "https://www.formula1.com/en/latest/article/"
    "formula-1-etihad-airways-abu-dhabi-grand-prix-2026."
    "5mmDojxBdiltjPgeIxAKOq"
)
STROLL_FP1_ARTICLE = (
    "https://www.formula1.com/en/latest/article/"
    "stroll-confident-that-hell-be-fit-as-aston-martin-run-reserves-in-abu-dhabi-fp1."
    "3ObsIm2uSrERjAEkdaN0NV"
)
FP1_RESULTS = (
    "https://www.formula1.com/en/results/2026/races/1302/abu-dhabi/practice/1"
)
FP2_RESULTS = (
    "https://www.formula1.com/en/results/2026/races/1302/abu-dhabi/practice/2"
)
FP2_REPORT = (
    "https://www.formula1.com/en/latest/article/"
    "fp2-norris-beats-verstappen-to-top-spot-in-second-practice-at-abu-dhabi-"
    "grand-prix.1gtQ2m62uZSdyDg3i2Hmv1"
)
FP3_RESULTS = (
    "https://www.formula1.com/en/results/2026/races/1302/abu-dhabi/practice/3"
)
FP3_REPORT = (
    "https://www.formula1.com/en/latest/article/"
    "fp3-norris-beats-russell-and-piastri-in-final-practice-session-of-2026-in-"
    "abu-dhabi.110C4RNqACNPpZEesXaNPc"
)
RACING_BULLS_FRIDAY_REPORT = (
    "https://www.formula1.com/en/latest/article/"
    "permane-explains-racing-bulls-issues-on-toughest-friday-of-the-year-by-far-"
    "in-abu-dhabi.6sVgsj4oVi3hHCOrJI1Nzd"
)
RACING_BULLS_QUALIFYING_REPORT = (
    "https://www.formula1.com/en/latest/article/"
    "how-racing-bulls-bounced-back-from-a-challenging-friday-to-reach-q3-in-"
    "abu-dhabi.UJbX5NTrAlbGCzYhvQoMH"
)
FRIDAY_TEAMS_ROUNDUP = (
    "https://www.formula1.com/en/latest/article/"
    "what-the-teams-said-friday-in-abu-dhabi-2026."
    "3EdrjRE3VUBzfMz7XoLzsR"
)
PIRELLI_FRIDAY_REPORT = (
    "https://press.pirelli.com/norris-tops-friday-in-abu-dhabi-on-soft/"
)
PIRELLI_QUALIFYING_REPORT = (
    "https://press.pirelli.com/hadjar-claims-maiden-yas-marina-pole-on-soft/"
)
PIRELLI_QUALIFYING_GRAPHIC = "pirelli-abu-dhabi-2026-saturday-report.jpg"
PIRELLI_QUALIFYING_GRAPHIC_SOURCE = (
    "https://content.presspage.com/uploads/2363/"
    "ca44b59c-f9e8-4699-8253-ab8fa73ed22b/1920_23-ae26-quali3-en.jpg"
    "?10000"
)
PIRELLI_FRIDAY_GRAPHIC = "pirelli-abu-dhabi-2026-friday-report.jpg"
PIRELLI_FRIDAY_GRAPHIC_SOURCE = (
    "https://content.presspage.com/uploads/2363/"
    "c7526390-1c7c-4bc1-9440-7d4bbbc550fe/1920_23-ae26-practice3-en.jpg"
    "?10000"
)
PADDOCKINTEL_FP2_LONG_RUN = (
    "https://www.paddockintel.com/feed/"
    "abu-dhabi-gp-2026-fp2-verstappen-long-run-0-29s-faster-than-norris/"
)
FIA_FP2_CLASSIFICATION = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_free_practice_2_classification.pdf"
)
FIA_FP3_CLASSIFICATION = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_free_practice_3_classification.pdf"
)
QUALIFYING_RESULTS = (
    "https://www.formula1.com/en/results/2026/races/1302/abu-dhabi/qualifying"
)
STARTING_GRID_RESULTS = (
    "https://www.formula1.com/en/results/2026/races/1302/abu-dhabi/starting-grid"
)
FIA_QUALIFYING_CLASSIFICATION = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_provisional_qualifying_classification.pdf"
)
FIA_COVERS_ON_TIME = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_covers-on_time.pdf"
)
FIA_SUMMONS_GASLY = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_summons_-_car_10_-_alleged_impeding_of_car_27.pdf"
)
FIA_SUMMONS_HULKENBERG = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_summons_-_car_27_-_alleged_impeding_by_car_10.pdf"
)
FIA_SUMMONS_PIASTRI = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_summons_-_car_81_-_alleged_impeding_by_car_18.pdf"
)
FIA_SUMMONS_STROLL = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_summons_-_car_18_-_alleged_impeding_of_car_81.pdf"
)
FIA_SUMMONS_VERSTAPPEN = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_summons_-_car_3_-_alleged_unsafe_release_by_car_87.pdf"
)
FIA_SUMMONS_BEARMAN = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_summons_-_car_87_-_alleged_unsafe_release.pdf"
)
FIA_PIT_LANE_SPEEDING = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_infringement_-_car_27_-_pit_lane_speeding.pdf"
)
FIA_FP1_DELETED_LAPS = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_infringement_-_free_practice_1_deleted_lap_times.pdf"
)
FIA_FP2_DOUBLE_YELLOW = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_infringement_-_free_practice_2_deleted_lap_times_-_double_yellow_flags.pdf"
)
FIA_FP3_DOUBLE_YELLOW = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_infringement_-_free_practice_3_deleted_lap_times_-_double_yellow_flags.pdf"
)
FIA_FP3_TRACK_USE = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_infringement_-_free_practice_3_deleted_lap_times.pdf"
)
FIA_FP2_DELETED_LAPS = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_infringement_-_free_practice_2_deleted_lap_times.pdf"
)
FIA_QUALIFYING_DELETED_LAPS = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_infringement_-_qualifying_deleted_lap_times.pdf"
)
FIA_QUALIFYING_SC2_SC1 = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_decision_-_qualifying_sc2-sc1_times.pdf"
)
FIA_UNSAFE_RELEASE_DECISION = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_infringement_-_car_87_-_unsafe_release.pdf"
)
FIA_FP2_GASLY_DECISION = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_infringement_-_car_10_-_unnecessarily_impeding_of_car_27.pdf"
)
FIA_FP2_STROLL_DECISION = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_infringement_-_car_18_-_unnecessarily_impeding_of_car_81.pdf"
)
FIA_FP1_FP2_SCRUTINEERING = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_fp1_and_fp2_scrutineering.pdf"
)
FIA_FP3_QUALIFYING_SCRUTINEERING = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_fp3_and_qualifying_scrutineering.pdf"
)
FIA_FINAL_QUALIFYING_CLASSIFICATION = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_final_qualifying_classification.pdf"
)
FIA_PROVISIONAL_STARTING_GRID = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_provisional_starting_grid.pdf"
)
FIA_FINAL_STARTING_GRID = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_final_starting_grid.pdf"
)
MERCEDES_TEST_REPORT = (
    "https://www.the-race.com/formula-1/"
    "mercedes-to-debut-macarena-wing-in-abu-dhabi-as-part-of-2027-experiment/"
)
RED_BULL_FP1 = "https://x.com/redbullracing/status/2128115849173016664"
VERSTAPPEN_ABU_DHABI = (
    "https://www.formula1.com/en/latest/article/"
    "hope-that-we-can-be-more-in-the-fight-verstappen-previews-red-bulls-chances-"
    "in-abu-dhabi.4ZF12U7EqCAWXdh7aCESna"
)
HAMILTON_TEAM_ORDERS = (
    "https://www.formula1.com/en/latest/article/"
    "it-was-a-good-decision-hamilton-explains-ferrari-stance-on-team-orders-after-"
    "qatar-situation-with-leclerc.4LrdBSQCgUYsoBAaI4LjvT"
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
HAAS_AUDI_P7_REPORT = (
    "https://www.formula1.com/en/latest/article/"
    "haas-and-audi-set-for-final-showdown-over-p7-in-abu-dhabi."
    "4bVAsSTGPW2LwuaxfDZ2M0"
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
FIA_POST_RACE_PROCEDURE = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_post-race_procedure.pdf"
)
FIA_PRE_RACE_PROCEDURE = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_pre-race_procedure.pdf"
)
FIA_POWER_UNIT_INFORMATION = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_power_unit_information_v2.pdf"
)
FIA_POWER_UNIT_INFORMATION_PREVIOUS = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_power_unit_information.pdf"
)
FIA_PU_ELEMENTS_USED = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_pu_elements_used_per_driver_up_to_now.pdf"
)
FIA_PARC_FERME_PARTS = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_parts_and_parameters_been_replaced_and_or_changed_during_parc_ferme.pdf"
)
FIA_CURFEW = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_curfew.pdf"
)
FIA_CURFEW_PERIOD_3 = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_curfew_period_3.pdf"
)
FIA_POST_QUALIFYING_PROCEDURE = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_post-qualifying_procedure.pdf"
)
FIA_SELF_SCRUTINEERING = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_self_scrutineering.pdf"
)
FIA_EVENT_LISTING = (
    "https://www.fia.com/documents/championships/fia-formula-one-world-"
    "championship-14/season/season-2026-2072/event/Abu%20Dhabi%20Grand%20Prix"
)
FIA_ENTRY_LIST = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_entry_list.pdf"
)
FIA_CAR_PRESENTATION_SUBMISSIONS = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_car_presentation_submissions.pdf"
)
FIA_UPGRADES_ASSET = "fia-united-arab-emirates-7153657bf3b6-032ebdbdae3bed13"
UPGRADE_SUBMISSIONS = (
    ("McLaren", 2, ()),
    ("Mercedes", 3, (
        ("Rear wing", "Performance - Local Load",
         "Reprofiled endplate and removed flap-tip winglets permit an inverted flap "
         "under Straight Mode, increasing the drag/downforce delta from Corner Mode "
         "to Straight Mode."),
    )),
    ("Red Bull", 4, (
        ("Front wing endplate", "Performance - Local Load",
         "A raised front-wing endplate dive-plane, further developed from Las Vegas, "
         "is intended to improve flow stability around the front-wing outboard region "
         "and downstream surfaces."),
    )),
    ("Ferrari", 7, ()),
    ("Williams", 8, ()),
    ("Racing Bulls", 9, ()),
    ("Aston Martin", 10, ()),
    ("Haas", 11, ()),
    ("Audi", 12, (
        ("Front corner", "Performance - Flow Conditioning",
         "An updated lower front-brake-duct deflector continues the previous event's "
         "geometry development to improve flow around the rest of the car."),
    )),
    ("Alpine", 14, ()),
    ("Cadillac", 15, ()),
)
UPGRADE_DIAGRAM_PAGES = {"Red Bull": (5, 6), "Audi": (13,)}
FIA_CAR_DISPLAY_PROCEDURE = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_car_display_procedure.pdf"
)
FIA_CIRCUIT_MAP = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_competition_notes_-_circuit_map_pit_lane_"
    "drawing_emergency_exits_map_and_red_zone.pdf"
)
FIA_RACE_DIRECTORS_NOTES = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_race_directors_competition_notes.pdf"
)
FIA_RACE_DIRECTORS_NOTES_V2 = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_race_directors_competition_notes_v2.pdf"
)
FIA_SC2_SC1_LIMIT = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_race_director_notes_-_sc2_-_sc1_times.pdf"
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

PU_ELEMENTS_USED = (
    ("81", "Oscar Piastri", 5, 4, 4, 2, 3, 3, 6),
    ("01", "Lando Norris", 4, 4, 4, 2, 3, 4, 6),
    ("63", "George Russell", 6, 5, 5, 4, 4, 4, 6),
    ("12", "Kimi Antonelli", 6, 4, 4, 2, 4, 4, 6),
    ("03", "Max Verstappen", 5, 5, 5, 3, 3, 3, 6),
    ("06", "Isack Hadjar", 8, 7, 7, 4, 4, 4, 8),
    ("16", "Charles Leclerc", 5, 4, 4, 3, 3, 3, 6),
    ("44", "Lewis Hamilton", 6, 5, 5, 4, 4, 4, 7),
    ("23", "Alexander Albon", 5, 4, 4, 2, 3, 4, 5),
    ("55", "Carlos Sainz", 4, 5, 4, 2, 3, 4, 5),
    ("41", "Arvid Lindblad", 7, 6, 5, 2, 3, 3, 6),
    ("30", "Liam Lawson", 5, 5, 5, 2, 3, 3, 7),
    ("18", "Lance Stroll", 6, 7, 3, 5, 9, 8, 9),
    ("14", "Fernando Alonso", 5, 6, 4, 5, 7, 6, 9),
    ("51", "Rafael Câmara", 4, 4, 4, 3, 3, 3, 6),
    ("87", "Oliver Bearman", 5, 5, 5, 5, 4, 4, 5),
    ("27", "Nico Hülkenberg", 4, 4, 4, 3, 3, 3, 5),
    ("05", "Gabriel Bortoleto", 5, 5, 5, 4, 6, 6, 7),
    ("10", "Pierre Gasly", 4, 4, 4, 2, 3, 3, 5),
    ("43", "Franco Colapinto", 5, 4, 3, 2, 3, 4, 5),
    ("11", "Sergio Perez", 5, 5, 4, 4, 3, 3, 5),
    ("77", "Valtteri Bottas", 5, 5, 4, 4, 4, 4, 5),
)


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


def _official_weekend_overtaking_stats():
    return f"""
<h2 class="sec">Formula1.com race-week statistics</h2>
<p>Formula1.com's 3 December guide puts the pole-to-Turn 1 braking point at
194 metres. It also reports 125 overtakes in the 2025 Abu Dhabi race, and lists
Safety Car / Virtual Safety Car probabilities of 38% / 50% based on the previous
eight races. The guide does not state its overtaking counting rules, so keep its
single-race figure separate from the source-specific series above. The
probabilities are historical source estimates, not a 2026 forecast.</p>
<p>The same guide lists 21.84 seconds for pit-stop time loss but does not state
its timing basis. Keep that figure separate from Pirelli's 23-second pre-weekend
average estimate; neither is a measured 2026 stop.</p>
<p class="src">Source: <a href="{F1_ABU_DHABI_NEED_TO_KNOW}" target="_blank"
rel="noopener">Formula1.com, “Need to Know: 2026 Abu Dhabi Grand Prix”,
3 December 2026</a>.</p>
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


def _friday_tyre_wear_review():
    return f"""
<h2 class="sec">Pirelli's Friday tyre assessment</h2>
<p>Pirelli reported track temperature falling from nearly 43°C in FP1 to 28°C
by the end of FP2, while air temperature fell from 30°C to 26°C. In FP2,
Antonelli completed 23 laps on one C4 Medium set; Bottas and Perez each ran
21 laps on a C5 Soft set, and Gasly ran 26 laps on C3 Hards. These are observed
practice stints, not race-set counts or recommended race stint lengths.</p>
<p>Pirelli Chief Engineer Simone Berra said representative stints on all three
compounds showed low, consistent degradation. Front-tyre graining varied by
team and driver; cooler FP2 conditions eased rear-tyre thermal management, and
track evolution was expected to reduce graining. The Soft offered the most grip,
with degradation broadly in line with Medium and Hard. Pirelli considered the
Medium viable, saw no clear advantage for the Hard, and said C4/C5 combinations
currently looked most attractive for either a one- or two-stop approach. This
was a qualitative Friday assessment; see Pirelli's post-qualifying outlook
below for its later first-stop window.</p>
<p>Pirelli's Friday graphic records 2,651 km on C5 across 37 sets, 2,049 km on
C4 across 29 sets, and 1,468 km on C3 across 21 sets. These are totals across
practice sessions, not the drivers' remaining race inventory.</p>
<p class="src">Source: <a href="{PIRELLI_FRIDAY_REPORT}" target="_blank"
rel="noopener">Pirelli's official Friday report, 4 December 2026</a> ·
<a href="{FRIDAY_TEAMS_ROUNDUP}" target="_blank" rel="noopener">
Formula1.com Friday team report, 4 December 2026</a> (Simone Berra).</p>
"""


def _postqualifying_strategy():
    return f"""
<h2 class="sec">Pirelli's post-qualifying race outlook</h2>
<p>Pirelli Motorsport Director Dario Marrafuschi says both one-stop and two-stop
plans remain realistic. The most competitive option currently appears to use
Soft and Medium tyres, with the first stop likely between laps 23 and 29. A
two-stop alternative is Soft–Medium–Soft; Pirelli says an undercut could be
worth up to about 2.5 seconds depending on traffic and the race. One-stop plans
that finish on the Hard are theoretically about five seconds slower over the
full distance. These are Pirelli's estimates, not a measured forecast; timing,
traffic and race conditions can change the choice.</p>
<p class="src">Source: <a href="{PIRELLI_QUALIFYING_REPORT}" target="_blank"
rel="noopener">Pirelli's official post-qualifying report, 5 December 2026</a>.</p>
<figure class="circuit-fig">
<img class="circuit-img tyre-preview-img"
src="../assets/{PIRELLI_QUALIFYING_GRAPHIC}"
alt="Full Pirelli Yas Marina Saturday Report for 2026: FP3 top-three times, best time by compound and the qualifying top ten with tyre compounds."
loading="lazy" role="button" tabindex="0"
onclick="zoomImg(this)"
onkeydown="if(event.key==='Enter'||event.key===' '){{event.preventDefault();zoomImg(this)}}"
title="Click to zoom / full screen">
<figcaption>Complete, uncropped Pirelli Saturday Report infographic: FP3 top-three
times, best time by compound and the qualifying top ten. It is not a remaining
race-set inventory.
<strong>Click to zoom / full screen.</strong>
<a href="../assets/{PIRELLI_QUALIFYING_GRAPHIC}">Full-resolution image</a> ·
<a href="{PIRELLI_QUALIFYING_GRAPHIC_SOURCE}" target="_blank" rel="noopener">
Published original graphic</a> ·
<a href="{PIRELLI_QUALIFYING_REPORT}" target="_blank" rel="noopener">
Pirelli's 5 December report</a>. The graphic states rights free for media use.
</figcaption>
</figure>
"""


def _friday_pirelli_graphic():
    return f"""
<figure class="circuit-fig">
<img class="circuit-img tyre-preview-img"
src="../assets/{PIRELLI_FRIDAY_GRAPHIC}"
alt="Pirelli's complete Abu Dhabi Friday report infographic: FP1 and FP2 top-three lap times and best times by compound, with practice-only totals of 2,651 km and 37 sets on C5, 2,049 km and 29 sets on C4, and 1,468 km and 21 sets on C3."
loading="lazy" role="button" tabindex="0"
onclick="zoomImg(this)"
onkeydown="if(event.key==='Enter'||event.key===' '){{event.preventDefault();zoomImg(this)}}"
title="Click to zoom / full screen">
<figcaption>Complete, uncropped Pirelli Friday report graphic. Its tyre statistics
are aggregate practice use, not remaining race-set inventory.
<strong>Click to zoom / full screen.</strong>
<a href="../assets/{PIRELLI_FRIDAY_GRAPHIC}">Full-resolution image</a> ·
<a href="{PIRELLI_FRIDAY_GRAPHIC_SOURCE}" target="_blank" rel="noopener">
Published original graphic</a> ·
<a href="{PIRELLI_FRIDAY_REPORT}" target="_blank" rel="noopener">
Pirelli's Friday report, 4 December</a>.
The graphic states rights free for media use.</figcaption>
</figure>
"""


def _fp2_long_run_analysis():
    return f"""
<h2 class="sec">Published FP2 soft-run averages</h2>
<p>PaddockIntel's revised OpenF1-based sample excludes out-laps, in-laps and
laps deleted for track limits. These are secondary-source averages from runs
of different lengths, not a degradation curve or a controlled pace comparison;
fuel loads are unpublished, so they are not a race forecast.</p>
<div class="table-wrap"><table class="data compact">
<thead><tr><th>Driver</th><th>Compound</th><th>Valid laps</th><th>Average</th></tr></thead>
<tbody>
<tr><td>Max Verstappen</td><td>Soft</td><td>9</td><td>1:29.532</td></tr>
<tr><td>Lando Norris</td><td>Soft</td><td>13</td><td>1:29.806</td></tr>
<tr><td>George Russell</td><td>Soft</td><td>8</td><td>1:30.164</td></tr>
<tr><td>Lewis Hamilton</td><td>Soft</td><td>9</td><td>1:30.759</td></tr>
</tbody></table></div>
<p class="src">Source and method: <a href="{PADDOCKINTEL_FP2_LONG_RUN}"
target="_blank" rel="noopener">PaddockIntel's Abu Dhabi FP2 analysis</a>,
updated after FIA Document 28.</p>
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


def _fia_race_procedures_summary():
    return f"""
<h2 class="sec">Race-day procedures — FIA Media Delegate</h2>
<p>The pre-race notice says drivers move to the National Anthem position at
16:40 local and must be there by 16:42; the anthem is scheduled for 16:44,
ahead of the 17:00 Grand Prix start. This supplements, but does not change,
the published session timetable.
<a href="{FIA_PRE_RACE_PROCEDURE}#page=2">Pre-race procedure, page 2</a> ·
<a href="{FIA_PRE_RACE_PROCEDURE}#page=3">grid diagram, page 3</a>.</p>
<p>The post-race notice requires the top three and, if outside that group, the
2026 World Champion to remain on track and proceed directly to the Grid for
the celebration opportunity. Kimi Antonelli is the champion; the notice also
sets out weighing, Parc Fermé and interview routing.
<a href="{FIA_POST_RACE_PROCEDURE}#page=2">Post-race procedure, page 2</a> ·
<a href="{FIA_POST_RACE_PROCEDURE}#page=3">Parc Fermé diagram, page 3</a> ·
<a href="{FIA_POST_RACE_PROCEDURE}#page=4">podium diagram, page 4</a>.</p>
"""


def _fia_car_display_summary():
    return f"""
<h2 class="sec">FIA car-display procedure — Document 6</h2>
<p>For Friday 4 December, the FIA requires one car from each team at its pit-stop
position between 12:00 and 13:00 local, with the other car available inside the
garage. If only one car carries major aerodynamic or bodywork components not run
at a previous Competition or TCC and intended for this event, that is the car to
display. The notice also covers pit-stop practice and adverse weather. This is
media-display logistics, not an upgrade declaration or a list of parts.
<a href="{FIA_CAR_DISPLAY_PROCEDURE}#page=2" target="_blank" rel="noopener">
Original FIA Document 6, page 2</a>.</p>
"""


def _fia_circuit_map_summary():
    return f"""
<h2 class="sec">FIA circuit and pit-lane maps — map V3</h2>
<p>The FIA's 29 November map gives a 5.281 km centreline and sector lengths of
1.203, 2.349 and 1.729 km. Its four Straight Mode zones have distinct normal-
and low-grip activation points:</p>
<div class="table-wrap"><table class="data compact">
  <thead><tr><th>Zone</th><th>Normal grip</th><th>Low grip</th></tr></thead>
  <tbody>
    <tr><td>A1</td><td>70 m after Turn 16</td><td>90 m after Turn 16</td></tr>
    <tr><td>A2</td><td>75 m before Turn 4</td><td>Not listed</td></tr>
    <tr><td>A3</td><td>90 m after Turn 5</td><td>140 m after Turn 5</td></tr>
    <tr><td>A4</td><td>70 m after Turn 8 entry</td><td>50 m after Turn 8</td></tr>
  </tbody>
</table></div>
<p>The map places Overtake detection at the entry to Turn 16 and activation
75 m after Turn 16. The separate Power Unit Information sheet expresses those
points as 5052 m (L23/SC1) and 5109 m (L24); they are not Straight Mode markers.
Its remaining pages show the pit-lane drawing, emergency exits and red-zone /
no-access areas.</p>
<p class="src">Source: <a href="{FIA_CIRCUIT_MAP}#page=2" target="_blank"
rel="noopener">FIA circuit map, version 3, 29 November, page 2</a> ·
<a href="{FIA_CIRCUIT_MAP}#page=3" target="_blank" rel="noopener">pit lane, page 3</a> ·
<a href="{FIA_CIRCUIT_MAP}#page=4" target="_blank" rel="noopener">emergency exits, page 4</a> ·
<a href="{FIA_CIRCUIT_MAP}#page=5" target="_blank" rel="noopener">red zones, page 5</a>.
Values were visually checked against the original images.</p>
"""


def _fia_race_directors_summary():
    return f"""
<h2 class="sec">Race Director's Competition Notes V2 — 5 December</h2>
<p>Cars must stay below 1:35.0 between the Safety Car lines during and after
Qualifying, and on reconnaissance laps when the pit exit is open for the Race.
The FIA published this SC2-to-SC1 time in Document 23 after FP2. Cars entering
or leaving the pit lane remain subject to the relevant sector's yellow or
double-yellow state until they cross the marked blue line.</p>
<p>At Turn 16, a track-limits breach at entry or exit invalidates that lap and the
immediately following lap. The Safety Car resumption point is before Turn 9.
The notes also record an extended Turn 9 kerb, a widened white line and
repositioned blue line at the apex of Turn 6, and one bollard at each of Turns 9,
12 and 13.</p>
<p>Document 31 V2 clarifies that practice starts are not permitted at the pit
exit or on the pit-exit road. On Race reconnaissance, a practice start may be
made only on the left-hand side before Safety Car Line 2; cars not making a
start must cross the marked white line at the earliest opportunity and must
not cross back. Overtaking on the pit-exit road is prohibited except for an
obvious problem or when a car is stopped for a practice start on reconnaissance.
<a href="{FIA_RACE_DIRECTORS_NOTES_V2}#page=3" target="_blank" rel="noopener">
Document 31 V2, page 3</a> ·
<a href="{FIA_RACE_DIRECTORS_NOTES_V2}#page=4" target="_blank" rel="noopener">
page 4</a>.</p>
<p class="src">Source: <a href="{FIA_RACE_DIRECTORS_NOTES_V2}#page=2" target="_blank"
rel="noopener">FIA Race Director's Competition Notes V2, page 2</a> ·
<a href="{FIA_SC2_SC1_LIMIT}#page=1" target="_blank" rel="noopener">FIA Document 23,
SC2–SC1 time, page 1</a> ·
<a href="{FIA_RACE_DIRECTORS_NOTES_V2}#page=3" target="_blank" rel="noopener">pit-lane
marshalling and practice starts, page 3</a> ·
<a href="{FIA_RACE_DIRECTORS_NOTES_V2}#page=6" target="_blank" rel="noopener">Safety
Car resumption, page 6</a> ·
<a href="{FIA_RACE_DIRECTORS_NOTES_V2}#page=7" target="_blank" rel="noopener">track
limits and circuit changes, page 7</a>. Values and instructions were visually
checked against the original images. Document 31 V2 was reviewed separately;
its FP3 collective test is shown on Schedule.</p>
"""


def _fia_fp3_test_summary():
    return f"""
<h2 class="sec">FIA FP3 collective test — Document 31 V2</h2>
<p>After the last car performs its grid practice start, the Race Director's
notes call for a Virtual Safety Car while the primary marshalling-system
communications link is remotely disabled on several cars, requiring those
cars to use the backup link. The VSC is to end before all cars return to the
pit lane. This is a planned FP3 test, not a response to an incident.
<a href="{FIA_RACE_DIRECTORS_NOTES_V2}#page=7" target="_blank" rel="noopener">
FIA Document 31 V2, page 7</a>.</p>
"""


def _fia_power_unit_summary():
    usage_table = "".join(
        f'<tr><th scope="row">{car}</th><td>{driver}</td>'
        f"<td>{ice}</td><td>{tc}</td><td>{exh}</td><td>{mgu_k}</td>"
        f"<td>{es}</td><td>{pu_ce}</td><td>{pu_anc}</td></tr>"
        for car, driver, ice, tc, exh, mgu_k, es, pu_ce, pu_anc in PU_ELEMENTS_USED
    )
    return f"""
<h2 class="sec">FIA power and energy limits — Document 9 V2</h2>
<p>The FIA's 3 December Power Unit Information V2 republishes the numeric limits
and sector table from the earlier Document 5, with a revised circuit-position
schematic. The current map gives a maximum recharge per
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
target="_blank" rel="noopener">FIA Power Unit Information, Document 9 V2, page 2</a>
and <a href="{FIA_POWER_UNIT_INFORMATION_PREVIOUS}#page=2" target="_blank"
rel="noopener">earlier Document 5, page 2</a>; both original screenshots were
visually compared.</p>
<p><a href="{FIA_CIRCUIT_MAP}#page=2" target="_blank" rel="noopener">The FIA's
version 3 circuit map</a> gives separate normal- and low-grip Straight Mode
activation points for A1–A4, and locates Overtake detection at Turn 16 with
activation 75 m later. See the <a href="circuit.html">circuit page</a> for the
full zone table and visual map; this active-aero system is separate from
electrical Overtake deployment.</p>
<h2 class="sec">Power-unit elements used before Abu Dhabi — Document 10</h2>
<p>The FIA's 4 December Technical Delegate's Report records season-to-date use
for all 22 drivers before Abu Dhabi running. It reports element counts, not a
weekend parts change or a penalty decision. The table below transcribes the
seven component columns from page 2; the source image is available in the FIA
document reader.</p>
<div class="table-wrap"><table class="data compact">
<thead><tr><th>Car</th><th>Driver</th><th>ICE</th><th>TC</th><th>EXH</th>
<th>MGU-K</th><th>ES</th><th>PU-CE</th><th>PU-ANC</th></tr></thead>
<tbody>{usage_table}</tbody></table></div>
<p><a href="{FIA_PU_ELEMENTS_USED}#page=2" target="_blank" rel="noopener">
Original FIA Document 10, page 2</a>. The FIA sheet's red highlighting is
preserved in its source image; no separate allowance or penalty is inferred
from the color.</p>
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
    generic_speed_prediction = (
        "Practice and qualifying generally run a more permissive power curve than the race — "
        "expect Sunday straight-line speed to look weaker than Saturday's."
    )
    if generic_speed_prediction not in pages["powerunit"]["body"]:
        raise ValueError("Could not locate Abu Dhabi's generic power-unit speed prediction")
    pages["powerunit"]["body"] = pages["powerunit"]["body"].replace(
        generic_speed_prediction,
        "The FIA map assigns Base–Overtake in practice and qualifying, and different "
        "race curves by zone and Overtake status; the map alone does not predict "
        "a Saturday-to-Sunday speed difference.",
        1,
    )
    pages["powerunit"]["body"] += f"""
<h2 class="sec">FP1 and FP2 technical checks — FIA Document 25</h2>
<p>The Technical Delegate reports tyre-pressure checks on all cars in both
sessions, followed by checks of fuel, engine, energy-recovery, control and
software systems. After FP1, fuel and engine-oil samples were taken from car
77. After FP2, car 16 was weighed and fuel and engine-oil samples were taken
from car 14; the report says those samples matched approved references and
remained within permitted limits. All listed items complied with the 2026
Technical Regulations; these are checks, not a breach or penalty.
<a href="{FIA_FP1_FP2_SCRUTINEERING}#page=1" target="_blank"
rel="noopener">Original FIA Document 25, pages 1–4</a>.</p>
"""
    pages["powerunit"]["body"] += f"""
<h2 class="sec">FP3 and qualifying technical checks — FIA Document 42</h2>
<p>The Technical Delegate's 5 December report records a front-wing range check
on car 18 before FP3; checks of tyre pressures and power-unit, energy-recovery
and fuel systems during FP3; and component, weighing and bodywork checks during
qualifying. Fuel samples were taken from cars 55, 41 and 10 before qualifying,
and an engine-oil sample from car 3 after FP3 and car 44 after qualifying.
The report states that all listed items complied with the 2026 Technical
Regulations. These are inspection results, not a new parts allocation or
penalty. <a href="{FIA_FP3_QUALIFYING_SCRUTINEERING}#page=1" target="_blank"
rel="noopener">Original FIA Document 42, all six pages</a>.</p>
"""
    pages["powerunit"]["body"] += f"""
<h2 class="sec">Team-reported Friday power-unit change</h2>
<p>Racing Bulls Team Principal Alan Permane said Liam Lawson's power unit was
changed after FP1 so he could run in FP2. The team report does not identify
which regulated PU elements were changed for Lawson. FIA Document 47 later
lists previously used ICE, TC and EXH for Arvid Lindblad's car 41, with
associated parameter changes; it separately lists a T-tray bracket for
Lawson's car 30. That Parc Fermé report does not resolve the Friday PU change
or state a sporting penalty. Do not assign car 41's elements to Lawson or infer
a new element allocation from Document 47.
<a href="{RACING_BULLS_FRIDAY_REPORT}">Formula1.com, 4 December</a> ·
<a href="{FIA_PU_ELEMENTS_USED}#page=2">FIA Document 10, page 2</a> ·
<a href="{FIA_PARC_FERME_PARTS}#page=1">FIA Document 47, page 1</a>.</p>
"""
    if ctx.get("status") == "live":
        tyre_pending = content_generic.pending(
            "Long-run degradation data", "after Friday practice", "bi-graph-down"
        )
        if tyre_pending not in pages["tyres"]["body"]:
            raise ValueError("Could not locate Abu Dhabi's Friday tyre placeholder")
        pages["tyres"]["body"] = pages["tyres"]["body"].replace(
            tyre_pending,
            _friday_tyre_wear_review()
            + _postqualifying_strategy()
            + _friday_pirelli_graphic()
            + _fp2_long_run_analysis(),
            1,
        )
    pages["tyres"]["body"] += _fia_tyre_prescriptions() + _pirelli_tyre_allocation()
    pages["schedule"]["body"] = (
        _fia_visa_summary()
        + _fia_timetable_summary()
        + _fia_race_procedures_summary()
        + _fia_car_display_summary()
        + _fia_fp3_test_summary()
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
    pages["circuit"]["body"] = (
        _fia_circuit_map_summary()
        + _fia_race_directors_summary()
        + _official_weekend_overtaking_stats()
        + pages["circuit"]["body"]
    )
    fp1_status = next(
        (status for status in ctx.get("results_status", [])
         if status["label"] == "Practice 1"),
        None,
    )
    fp1_checked = ctx.get("results_checked_at")
    fp1_checked_note = f" (last checked {fp1_checked})" if fp1_checked else ""
    if fp1_status and fp1_status["state"] != "pending":
        if fp1_status["state"] == "available":
            fp1_rows = next(
                (session["rows"] for session in ctx.get("results", [])
                 if session["label"] == "Practice 1"),
                [],
            )
            reserve_drivers = (
                "Ayumu Iwasa", "Frederik Vesti", "Jak Crawford", "Stoffel Vandoorne",
            )
            confirmed_reserves = all(
                any(
                    row[0].isdigit()
                    and name.casefold() in " ".join(row).casefold()
                    for row in fp1_rows
                )
                for name in reserve_drivers
            )
            participation = (
                " The classification confirms that Iwasa, Vesti, Crawford and "
                "Vandoorne took part."
                if confirmed_reserves else ""
            )
            fp1_status_note = (
                '<p><strong>FP1 status:</strong> The official classification is '
                f'available.{participation} Use the '
                '<a href="results.html">Results</a> page for '
                'confirmed positions and times. '
                f'<a href="{FP1_RESULTS}">Formula1.com classification</a>.</p>'
            )
        elif fp1_status["state"] == "no_times":
            fp1_status_note = (
                '<p><strong>FP1 status:</strong> The reviewed official session '
                'report records no timed laps; see <a href="results.html">Results</a>. '
                f'<a href="{FP1_RESULTS}">Formula1.com classification</a>.</p>'
            )
        elif fp1_status.get("error") == "Official classification table is not published":
            fp1_status_note = (
                '<p><strong>FP1 status:</strong> The session is over, but the '
                f'official classification table was not published{fp1_checked_note}. '
                'No positions or times are inferred from pre-session plans. '
                f'<a href="{FP1_RESULTS}">Check Formula1.com</a> or the '
                '<a href="results.html">Results</a> page.</p>'
            )
        else:
            fp1_status_note = (
                '<p><strong>FP1 status:</strong> The official classification '
                'could not be verified; no positions or times are reported. '
                f'<a href="{FP1_RESULTS}">Check Formula1.com</a> or the '
                '<a href="results.html">Results</a> page for source status.</p>'
            )
    else:
        fp1_status_note = ""
    rookie_pending = content_generic.pending(
        "Rookie FP1 line-ups for this round", "in the week before the event"
    )
    if rookie_pending not in pages["rookies"]["body"]:
        raise ValueError("Could not locate Abu Dhabi's rookie FP1 placeholder")
    pages["rookies"]["body"] = f"""
<h2 class="sec">Friday FP1 substitutions</h2>
<p>Before FP1, Lance Stroll said his Qatar back issue had improved and he
expected to be fit for Abu Dhabi, but would sit out practice to reduce strain.
Formula1.com reported that reserve Stoffel Vandoorne was scheduled to drive
Stroll's car while Jak Crawford was due to run Fernando Alonso's. These were
announced practice plans, not changes to the planned race line-up.
<a href="{STROLL_FP1_ARTICLE}">Formula1.com report, 3 December</a>.</p>
<p>Red Bull announced that Ayumu Iwasa would drive Isack Hadjar's car in FP1.
The Race reported Fred Vesti was due to drive George Russell's Mercedes in the
same session. These announcements describe practice plans, not race entries.
<a href="{RED_BULL_FP1}">Red Bull announcement</a> ·
<a href="{MERCEDES_TEST_REPORT}">The Race report, 3 December</a>.</p>
{fp1_status_note}
<p>In FP2, the official classification confirms the regular race drivers returned
after the four FP1 substitutions. Rafael Camara finished 16th after a fluid leak
limited his FP1 running.
<a href="{FP2_RESULTS}">Formula1.com FP2 classification</a> ·
<a href="{FP2_REPORT}">Formula1.com FP2 report</a>.</p>
""" + pages["rookies"]["body"].replace(
        rookie_pending,
        f"""<p>FIA Document 13 lists all 22 event entries and separately names four
additional drivers eligible to take part in FP1 under Regulations B1.7.3 and
B1.7.4: Ayumu Iwasa (No. 36, Isack Hadjar's car), Fred Vesti (No. 72, George
Russell's car), Jak Crawford (No. 34, Fernando Alonso's car) and Stoffel Vandoorne
(No. 35, Lance Stroll's car). This confirms the listed pairings and their
eligibility, not proof of actual participation.
<a href="{FIA_ENTRY_LIST}#page=2" target="_blank" rel="noopener">
Original FIA Entry List, Document 13, page 2</a>.</p>""",
        1,
    )
    upgrade_pending = content_generic.pending(
        "FIA car presentation submissions for this round",
        "on the Friday of the race week",
    )
    if upgrade_pending not in pages["upgrades"]["body"]:
        raise ValueError("Could not locate Abu Dhabi's FIA submission placeholder")
    pages["upgrades"]["body"] = pages["upgrades"]["body"].replace(
        upgrade_pending, "", 1
    )
    pages["upgrades"]["body"] += f"""
<div class="callout accent"><strong>FIA car-display procedure — Document 6:</strong>
the Friday 12:00–13:00 local display is media logistics, separate from the
car-presentation submissions in Document 14.
<a href="{FIA_CAR_DISPLAY_PROCEDURE}#page=2" target="_blank" rel="noopener">
Original FIA Document 6, page 2</a> ·
<a href="{FIA_EVENT_LISTING}">FIA event document listing</a>.</div>
"""
    pages["upgrades"]["body"] += render_submissions(
        UPGRADE_SUBMISSIONS,
        source_url=FIA_CAR_PRESENTATION_SUBMISSIONS,
        asset_prefix=FIA_UPGRADES_ASSET,
        document="FIA Document 14",
        event="Abu Dhabi Grand Prix",
        issued="4 December 2026",
        diagram_pages=UPGRADE_DIAGRAM_PAGES,
    )
    pages["upgrades"]["body"] += f"""
<h2 class="sec">Parc Fermé parts report — FIA Document 47</h2>
<p>Issued 6 December 2026 at 15:50 local, this Technical Delegate's report lists
parts and parameters changed during Parc Fermé on 5–6 December. Its final note
says the listed replacements were approved after written team requests under
Article B3.5.4 of the 2026 Formula One Sporting Regulations. These are approved
parts changes, not car-presentation upgrade declarations or performance claims.</p>
<div class="table-wrap"><table class="data compact">
<thead><tr><th>Team</th><th>Car</th><th>Parts and parameters listed</th></tr></thead>
<tbody>
<tr><td>Red Bull Racing</td><td>03</td><td>Headrest</td></tr>
<tr><td>Ferrari</td><td>16</td><td>Exhaust pressure sensor; RHS engine loom</td></tr>
<tr><td>Atlassian Williams Mercedes</td><td>55</td><td>Floor</td></tr>
<tr><td>Racing Bulls RB Ford</td><td>41</td><td>ICE, TC and EXH (previously used); associated PU-element parameter changes</td></tr>
<tr><td>Racing Bulls RB Ford</td><td>30</td><td>T-tray bracket</td></tr>
<tr><td>Aston Martin Aramco Honda</td><td>18</td><td>ES and CE (previously used); associated parameter changes</td></tr>
<tr><td>Aston Martin Aramco Honda</td><td>14</td><td>Forward chassis puck</td></tr>
<tr><td>Audi</td><td>05</td><td>Gearbox cassette, gearbox oil heat exchanger, hydraulic pump, MOOG valve and input shaft; associated parameter changes</td></tr>
<tr><td>Cadillac Ferrari</td><td>77</td><td>Hydraulic charge port QD</td></tr>
</tbody></table></div>
<p>For the power-unit entries, car 41 is Arvid Lindblad and car 18 is Lance
Stroll; the listed components are explicitly marked previously used. This
report does not identify which regulated elements were changed in Lawson's
separate Friday power-unit change, and does not state a sporting penalty. Do
not infer a new element allocation or grid penalty from this document.
<a href="{FIA_PARC_FERME_PARTS}#page=1">Original FIA Document 47, page 1</a> ·
<a href="{FIA_PARC_FERME_PARTS}#page=2">page 2</a>.</p>
"""
    pages["upgrades"]["body"] += f"""
<h2 class="sec">Mercedes practice-only development test</h2>
<p>The Race's pre-session report said Mercedes planned to test an experimental
2027-style rear wing on George Russell's car during practice, with Fred Vesti
scheduled to drive it in FP1; the wing was not intended for qualifying or the
race. The report also said Kimi Antonelli would run a hybrid aero specification.
The FIA separately lists one Mercedes rear-wing submission for Abu Dhabi; the
available sources do not establish whether it is the same part or test programme.
The pre-session report does not verify what was run in practice.
<a href="{MERCEDES_TEST_REPORT}">The Race report, 3 December</a> ·
<a href="{FIA_CAR_PRESENTATION_SUBMISSIONS}#page=3">FIA Document 14, page 3</a>.</p>
{fp1_status_note}
"""
    pages["notes"]["body"] = (
        f'<div class="callout accent"><strong>FIA power-unit map, Document 9 V2:</strong> '
        f'9.0 MJ race recharge with Overtake active versus 8.5 MJ inactive; '
        f'6.5 MJ in qualifying; 3065 m power-limited distance and 100 kW/s rate. '
        f'Overtake detection/activation are 5052 m (L23/SC1) and 5109 m (L24), '
        f'distinct from Straight Mode. The FIA map gives A1 70/90 m after T16, '
        f'A2 75 m before T4 (no low-grip point listed), A3 90/140 m after T5, '
        f'and A4 70 m after T8 entry/50 m after T8 in low grip. '
        f'<a href="powerunit.html">Full energy map</a> · '
        f'<a href="{FIA_POWER_UNIT_INFORMATION}#page=2">FIA Document 9 V2, page 2</a> · '
        f'<a href="{FIA_POWER_UNIT_INFORMATION_PREVIOUS}#page=2">earlier Document 5, page 2</a> · '
        f'<a href="{FIA_CIRCUIT_MAP}#page=2">FIA circuit map, page 2</a> · '
        f'<a href="{F1_ABU_DHABI_CIRCUIT_GUIDE}">Formula1.com circuit guide</a>.</div>'
        f'<div class="callout accent"><strong>FIA Documents 10–12:</strong> '
        f'Document 10 gives the season-to-date power-unit element counts for all '
        f'22 drivers before Abu Dhabi running; <a href="powerunit.html">see the '
        f'full table</a>. Document 11 reports Mercedes used its third of six '
        f'curfew exceptions; the FIA says no action should be taken. Document 12 '
        f'reports all 11 teams had submitted self-scrutineering declarations and '
        f'that cockpit-exit and knee-clearance checks succeeded with Stoffel '
        f'Vandoorne. <a href="{FIA_PU_ELEMENTS_USED}#page=2">Doc 10</a> · '
        f'<a href="{FIA_CURFEW}#page=1">Doc 11</a> · '
        f'<a href="{FIA_SELF_SCRUTINEERING}#page=1">Doc 12</a>.</div>'
        f'<div class="callout accent"><strong>Latest FIA procedure and curfew reports — Documents 29–30:</strong> '
        f'Document 29 sets out the post-qualifying return, weighing and interview '
        f'procedure for the fastest three, the other drivers’ weighing requirements, '
        f'and restricted Parc Fermé access. Document 30 reports personnel from '
        f'McLaren, Red Bull Racing, Racing Bulls and Aston Martin within the circuit '
        f'for 13.5 hours ending three hours before FP3; this was their fourth of four '
        f'permitted individual exceptions, so the FIA says no action should be taken. '
        f'<a href="{FIA_POST_QUALIFYING_PROCEDURE}#page=2">Doc 29, page 2</a> · '
        f'<a href="{FIA_CURFEW_PERIOD_3}#page=1">Doc 30, page 1</a>.</div>'
        f'<div class="callout accent"><strong>FP1 pit-lane fine — FIA Document 15:</strong> '
        f'Nico Hulkenberg’s car exceeded the event’s 80 km/h pit-lane limit by '
        f'5.9 km/h, at 85.9 km/h. The stewards fined competitor Audi Revolut F1 '
        f'Team €600; this is a team fine, not a driver penalty. '
        f'<a href="{FIA_PIT_LANE_SPEEDING}#page=1">Original FIA Document 15, page 1</a>.</div>'
        f'<div class="callout accent"><strong>FP1 track-limit ruling — FIA Document 17:</strong> '
        f'the stewards list 44 entries covering 14 drivers at Turns 1, 4, 7, 11 '
        f'and 16, and delete the lap times shown. The full source reader stays '
        f'with its single sortable ruling row on <a href="penalties.html">Penalties</a>. '
        f'<a href="{FIA_FP1_DELETED_LAPS}#page=2">Original FIA Document 17, pages 2–3</a>.</div>'
        f'<div class="callout accent"><strong>Race Director’s Competition Notes V2 — Document 31:</strong> '
        f'T16 entry/exit track-limit breaches invalidate the current and next lap; '
        f'the Safety Car resumption point is before T9. The T9 kerb is extended, '
        f'the T6 white/blue lines have changed, and Turns 9, 12 and 13 each have '
        f'one bollard. Cars must stay below 1:35.0 between the Safety Car lines '
        f'during and after Qualifying and on reconnaissance laps when the pit exit '
        f'is open for the Race. <a href="{FIA_SC2_SC1_LIMIT}#page=1">FIA Document '
        f'23, page 1</a> · '
        f'<a href="{FIA_RACE_DIRECTORS_NOTES_V2}#page=3">Document 31 V2, page 3</a> · '
        f'<a href="{FIA_RACE_DIRECTORS_NOTES_V2}#page=4">page 4</a> · '
        f'<a href="{FIA_RACE_DIRECTORS_NOTES_V2}#page=7">FP3 test, page 7</a>.</div>'
        f'<div class="callout"><strong>Finale storylines:</strong> both titles are '
        f'settled, but Driver P3 and several Constructors’ positions remain open. '
        f'Verstappen hopes Red Bull can be more in the fight after Qatar; this is '
        f'his final race with engineer Gianpiero Lambiase. Hamilton called Ferrari’s '
        f'Qatar hold-station order a good decision, not a regular plan. Haas hold '
        f'the P7 tie-break over Audi via Bearman’s China P5. With a two-point gap, '
        f'Audi scoring P8 (4 points) while Haas finish P10 (1 point) would put Audi '
        f'a point ahead; a points tie keeps Haas ahead. Formula1.com’s linked preview '
        f'says Haas must be outside the top ten, but P10 is sufficient under these '
        f'points values. '
        f'<a href="{VERSTAPPEN_ABU_DHABI}">Formula1.com on Verstappen</a> · '
        f'<a href="{HAMILTON_TEAM_ORDERS}">Formula1.com on Hamilton</a> · '
        f'<a href="{HAAS_AUDI_P7_REPORT}">Formula1.com on the Haas–Audi P7 tie-break</a> · '
        f'<a href="{TEAM_STANDINGS}">official team standings</a> · '
        f'<a href="{QATAR_RACE_RESULT}">official race points for P8/P10</a> · '
        f'<a href="{DRIVER_STANDINGS}">official driver standings</a>.</div>'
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
        f'<div class="callout accent"><strong>Pirelli post-qualifying race outlook:</strong> '
        f'one- and two-stop plans both remain realistic; the first stop is likely '
        f'on laps 23–29, with Soft–Medium–Soft as a two-stop option. Pirelli says '
        f'the undercut could be worth about 2.5 seconds and a one-stop plan ending '
        f'on Hard is theoretically around five seconds slower. These are estimates, '
        f'not guaranteed race outcomes. '
        f'<a href="{PIRELLI_QUALIFYING_REPORT}">Pirelli, 5 December</a> · '
        f'<a href="tyres.html">Full Tyres &amp; Strategy context</a>.</div>'
        f'<div class="callout accent"><strong>Turn 9 tyre-side source conflict:</strong> '
        f'Pirelli’s 1 December preview says the right-hand tyres are most stressed; '
        f'Formula1.com’s 2 December article quotes the preview as saying left-hand. '
        f'The published sources conflict, so the side remains unresolved. '
        f'<a href="{PIRELLI_PREVIEW}">Pirelli preview</a> · '
        f'<a href="{PIRELLI_TYRE_ALLOCATION}">Formula1.com article</a>.</div>'
        + _edition_count_note()
        + pages["notes"]["body"]
    )
    pages["schedule"]["body"] += f"""
<h2 class="sec">Friday FIA technical reports — Documents 11 and 12</h2>
<p>Document 12, issued at 09:59 local, says all 11 teams submitted their
self-scrutineering declarations before 09:56. Cockpit-exit time and driver
knee-clearance checks were successfully completed with Stoffel Vandoorne.
Document 11 records a Mercedes curfew exception and says no action should be
taken; see <a href="penalties.html">Penalties &amp; Stewards</a> for the
source-specific explanation.
<a href="{FIA_SELF_SCRUTINEERING}#page=1">FIA Document 12</a> ·
<a href="{FIA_CURFEW}#page=1">FIA Document 11</a>.</p>
"""
    pages["schedule"]["body"] += f"""
<h2 class="sec">Qualifying procedure and curfew — FIA Documents 29–30</h2>
<p>Document 29 sets the post-qualifying route and media procedure: the fastest
three return to the Pit Lane, are weighed by the FIA, then complete interviews
in Parc Fermé; other drivers also have specified weighing requirements, and
access to the designated area is restricted. Its diagrams show the Parc Fermé
route and qualifying layout.
<a href="{FIA_POST_QUALIFYING_PROCEDURE}#page=2">Original FIA Document 29,
pages 2–4</a>.</p>
<p>Document 30 reports personnel from McLaren, Red Bull Racing, Racing Bulls
and Aston Martin within the circuit from 22:00 on 4 December until 11:30 on
5 December, a 13.5-hour period ending three hours before FP3. It was the fourth
of four individual exceptions permitted for each named team this season; the
FIA says no action should be taken. This is a curfew report, not a penalty.
<a href="{FIA_CURFEW_PERIOD_3}#page=1">Original FIA Document 30, page 1</a>.</p>
"""
    penalty_intro = f"""
<div class="callout accent"><strong>Curfew report — FIA Document 11, 4 December:</strong>
the FIA Technical Delegate reports that Mercedes night personnel were within
the circuit confines during a 13-hour period from 19:30 on 2 December, between
42 and 29 hours before the scheduled start of FP1. This was the team's third
of six permitted individual exceptions for the season; the report says no
action should be taken. It is a curfew report, not a driver penalty.
<a href="{FIA_CURFEW}#page=1" target="_blank" rel="noopener">
Original FIA Document 11, page 1</a>.</div>
<div class="callout accent"><strong>Latest curfew report — FIA Document 30, 5 December:</strong>
McLaren, Red Bull Racing, Racing Bulls and Aston Martin personnel were within
the circuit from 22:00 on 4 December until 11:30 on 5 December, a 13.5-hour
period ending three hours before FP3. It was the fourth of four permitted
individual exceptions for each named team; the FIA says no action should be
taken. This is a curfew report, not a driver penalty.
<a href="{FIA_CURFEW_PERIOD_3}#page=1" target="_blank" rel="noopener">
Original FIA Document 30, page 1</a>.</div>
<div class="callout accent"><strong>Qualifying decisions — FIA Documents 39–41:</strong>
Document 39 resolves the unsafe-release summons: the stewards found car 87 was
released into car 3's path and fined TGR Haas F1 Team €5,000; this is a team
fine, not a driver penalty. Document 40 records Oscar Piastri exceeding the
1:35.0 SC2–SC1 limit on lap 4 of Q1, but takes no further action. Document 41
lists seven deleted lap-time entries involving Lance Stroll, Rafael Camara
(twice), Kimi Antonelli, Nico Hulkenberg (twice) and Isack Hadjar at Turns 1,
2, 6 and 16. The deletion is not a separate grid or race penalty; each ruling
keeps its own sortable source reader below.
<a href="{FIA_UNSAFE_RELEASE_DECISION}#page=1" target="_blank" rel="noopener">
Document 39, page 1</a> ·
<a href="{FIA_QUALIFYING_SC2_SC1}#page=2" target="_blank" rel="noopener">
Document 40, page 2</a> ·
<a href="{FIA_QUALIFYING_DELETED_LAPS}#page=2" target="_blank" rel="noopener">
Document 41, page 2</a>.</div>
<div class="callout accent"><strong>FP1 pit-lane speeding — FIA Document 15:</strong>
car 27 (Nico Hulkenberg) was recorded at 85.9 km/h against the event's 80 km/h
limit, 5.9 km/h over. The stewards fined competitor Audi Revolut F1 Team €600;
the decision is a team fine, not a driver penalty. The sortable row below keeps
the source reader and original PDF together.
<a href="{FIA_PIT_LANE_SPEEDING}#page=1" target="_blank" rel="noopener">
Original FIA Document 15, page 1</a>.</div>
<div class="callout accent"><strong>FP1 track-limit ruling — FIA Document 17:</strong>
the stewards list 44 entries covering 14 drivers at Turns 1, 4, 7, 11 and 16,
and delete the lap times shown. The page-specific source images remain in the
reader attached to the single sortable ruling row below.
<a href="{FIA_FP1_DELETED_LAPS}#page=2" target="_blank" rel="noopener">
Original FIA Document 17, pages 2–3</a>.</div>
<div class="callout accent"><strong>FP2 impeding decisions — FIA Documents 26 and 27:</strong>
Pierre Gasly received his first driving reprimand of the season for unnecessarily
impeding car 27 at Turn 4; Lance Stroll received his second for impeding car 81
after Turn 2. Both decisions are reprimands, not grid penalties. The sortable
rows below keep each original decision reader with its ruling.
<a href="{FIA_FP2_GASLY_DECISION}#page=1" target="_blank" rel="noopener">Doc 26</a> ·
<a href="{FIA_FP2_STROLL_DECISION}#page=1" target="_blank" rel="noopener">Doc 27</a>.
Documents 18–21 are the original summons and remain available for context:
<a href="{FIA_SUMMONS_GASLY}#page=1" target="_blank" rel="noopener">Doc 18</a> ·
<a href="{FIA_SUMMONS_HULKENBERG}#page=1" target="_blank" rel="noopener">Doc 19</a> ·
<a href="{FIA_SUMMONS_PIASTRI}#page=1" target="_blank" rel="noopener">Doc 20</a> ·
<a href="{FIA_SUMMONS_STROLL}#page=1" target="_blank" rel="noopener">Doc 21</a>.</div>
<div class="callout accent"><strong>FP2 lap-time deletions — FIA Documents 24 and 28:</strong>
Document 24 lists four entries through a double-waved-yellow sector. Document 28
lists 88 entries involving 19 drivers at Turns 1, 2, 4, 5, 7, 10, 11 and 16.
The stewards ordered deletion of the listed lap times; these are not additional
grid or race penalties. The complete page images remain with each sortable row.
<a href="{FIA_FP2_DOUBLE_YELLOW}#page=2" target="_blank" rel="noopener">Doc 24, page 2</a> ·
<a href="{FIA_FP2_DELETED_LAPS}#page=2" target="_blank" rel="noopener">Doc 28, pages 2–4</a>.</div>
<div class="callout accent"><strong>FP3 double-yellow ruling — FIA Document 33:</strong>
four entries at Turn 16 cover Gabriel Bortoleto twice (one marked PIT), Oliver
Bearman and Nico Hulkenberg. The stewards ordered deletion of the listed lap
times under Article 12.4.1.e of the International Sporting Code; the document
cites Article B1.8.4b of the FIA Formula 1 Regulations. This is a lap-time
deletion, not a separate grid or race penalty. The complete page image stays
with its sortable row below.
<a href="{FIA_FP3_DOUBLE_YELLOW}#page=2" target="_blank" rel="noopener">
Original FIA Document 33, page 2</a>.</div>
<div class="callout accent"><strong>Separate FP3 track-use ruling — FIA Document 34:</strong>
the stewards list 31 entries involving 15 drivers for not using the track at
Turns 1, 7, 9, 12 and 16. They ordered deletion of the lap times shown under
Article 12.4.1.e of the International Sporting Code, citing Appendix L,
Chapter IV, Article 2(c) and Article B1.8.6 of the FIA Formula 1 Regulations.
This is distinct from Document 33's double-yellow ruling and specifies no
separate grid or race penalty. Both substantive page images remain with the
sortable ruling row below.
<a href="{FIA_FP3_TRACK_USE}#page=2" target="_blank" rel="noopener">
Original FIA Document 34, pages 2–3</a>.</div>
"""
    pages["penalties"] = {
        "kicker": "Stewards",
        "title": "Penalties & Stewards",
        "sub": "FIA decisions, infringement reports, fines and penalties for this event.",
        "body": render_penalties(
            ctx, intro_html=penalty_intro, fia_url=ctx.get("fia_url", "")
        ),
    }
    pages["facts"]["body"] += (
        _edition_count_note() + _official_weekend_overtaking_stats()
    )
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
the lost chance to strategy. Haas hold the P7 tie-break through Bearman's China
P5. With a two-point deficit, an Audi P8 (4 points) and Haas P10 (1 point)
would put Audi ahead by one; a points tie keeps Haas ahead. Formula1.com's
preview says Haas must be outside the top ten, but P10 is sufficient.
<a href="{TEAM_STANDINGS}">Official Teams' standings</a> ·
<a href="{AUDI_REPORT}">Formula1.com on Bortoleto</a> ·
<a href="{HAAS_REPORT}">Formula1.com on Bearman</a> ·
<a href="{HAAS_AUDI_P7_REPORT}">Formula1.com on the P7 tie-break, 4 December</a> ·
<a href="{QATAR_RACE_RESULT}">official 2026 race points for P8/P10</a> ·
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
    pages["teams"]["body"] = card(
        "Pre-session FP1 line-up and Mercedes test",
        f"""<p>Aston Martin's pre-session plan was to run Stoffel Vandoorne in
Lance Stroll's car and Jak Crawford in Fernando Alonso's car. Stroll said his
Qatar back issue had improved and he expected to be fit; this was a practice
substitution, not a change to the planned race line-up.
<a href="{STROLL_FP1_ARTICLE}">Formula1.com report, 3 December</a>.</p>
<p>The Race's pre-session report said Mercedes planned to use Fred Vesti in
George Russell's car for an experimental rear-wing test in FP1; the part was
intended for practice only. Kimi Antonelli was reported to run a hybrid aero
package. The report does not verify the test's outcome.
<a href="{MERCEDES_TEST_REPORT}">The Race report, 3 December</a>.</p>
<p>Red Bull announced before FP1 that Ayumu Iwasa would take Isack Hadjar's car;
Hadjar remained the race driver. <a href="{RED_BULL_FP1}">Red Bull announcement</a>.</p>
{fp1_status_note}""",
        "bi-wrench",
        "accent",
    ) + pages["teams"]["body"]
    pages["teams"]["body"] = card(
        "FP2 reliability watch",
        f"""<p>Formula1.com's FP2 report says Lance Stroll suffered a sudden loss
of power late in the session and does not identify its cause. FIA Document 27
separately records a throttle issue after Turn 1 during the Turn 2 incident;
Stroll received his second driving reprimand of the season for impeding Oscar
Piastri. Pierre Gasly received his first driving reprimand for impeding Nico
Hulkenberg at Turn 4. These are stewarding outcomes, not grid penalties.
<a href="{FP2_REPORT}">Formula1.com FP2 report</a> ·
<a href="{FIA_FP2_STROLL_DECISION}">FIA Document 27</a> ·
<a href="{FIA_FP2_GASLY_DECISION}">FIA Document 26</a>.</p>
<p>Rafael Camara's FP1 running was restricted by a fluid leak; he completed
30 laps in FP2 and was classified 16th.
<a href="{FP2_REPORT}">Formula1.com FP2 report</a> ·
<a href="{FP2_RESULTS}">official FP2 classification</a>.</p>""",
        "bi-wrench",
        "accent",
    ) + pages["teams"]["body"]
    pages["teams"]["body"] = card(
        "Racing Bulls recover after Friday reliability issues",
        f"""<p>Team Principal Alan Permane said the team changed Liam Lawson's
power unit after FP1 so he could run in FP2. A gearbox change for Arvid Lindblad
was followed by another gearbox problem; Permane also reported a rare rear
suspension-part failure. Lindblad managed seven laps in FP2. These are
team-reported faults; the Friday report does not identify the PU elements
changed for Lawson. FIA Document 47 separately lists previously used ICE, TC
and EXH for Lindblad's car 41, not Lawson's car 30, and does not state a grid
penalty. <a href="{RACING_BULLS_FRIDAY_REPORT}">Formula1.com report, 4 December</a> ·
<a href="{FIA_PARC_FERME_PARTS}#page=1">FIA Document 47, page 1</a>.</p>
<p>Both drivers then reached Q3: Lindblad qualified ninth and Lawson tenth,
ahead of the two Alpines. Formula1.com reports this as a recovery after the
Friday problems; the P5 fight with Alpine remains open.
<a href="{RACING_BULLS_QUALIFYING_REPORT}">Formula1.com report, 6 December</a> ·
<a href="{QUALIFYING_RESULTS}">official Qualifying classification</a>.</p>""",
        "bi-wrench",
        "accent",
    ) + pages["teams"]["body"]
    pages["notes"]["body"] = (
        f'<div class="callout accent"><strong>Latest completed session — Qualifying '
        f'(final classification):</strong> Isack Hadjar took pole in 1:23.956, ahead of Kimi '
        f'Antonelli at +0.117s; George Russell was third at +0.204s and Max Verstappen '
        f'fourth at +0.208s. FIA Document 43 and Formula1.com agree across all 22 '
        f'Qualifying rows. The official Starting Grid is now published; FIA Document 44’s '
        f'provisional and Document 48’s final grids match Formula1.com across all 22 places. '
        f'Document 48 confirms no change from the Qualifying order. See Results for the '
        f'complete official grid. '
        f'<a href="{STARTING_GRID_RESULTS}">Formula1.com official Starting Grid</a> · '
        f'<a href="{QUALIFYING_RESULTS}">Formula1.com qualifying classification</a> · '
        f'<a href="{FIA_QUALIFYING_CLASSIFICATION}#page=2">FIA Document 37, page 2</a> · '
        f'<a href="{FIA_FINAL_QUALIFYING_CLASSIFICATION}#page=2">FIA Document 43, page 2</a> · '
        f'<a href="{FIA_PROVISIONAL_STARTING_GRID}#page=2">FIA Document 44, page 2</a> · '
        f'<a href="{FIA_FINAL_STARTING_GRID}#page=2">FIA Document 48, page 2</a>.</div>'
        f'<div class="callout accent"><strong>Post-qualifying procedure — FIA Document 38:</strong> '
        f'all cars used in Qualifying must be covered and ready for FIA seals by '
        f'21:07 local under Article B3.4.3a. This is a Parc Fermé procedure, not a '
        f'classification change or penalty. '
        f'<a href="{FIA_COVERS_ON_TIME}#page=1">FIA Document 38, page 1</a>.</div>'
        f'<div class="callout accent"><strong>Race-day procedures — FIA Media Delegate:</strong> '
        f'drivers must be in the National Anthem position by 16:42 local, two minutes '
        f'before the 16:44 anthem. After the race, the top three and, if outside that '
        f'group, 2026 champion Kimi Antonelli are to remain on track and go directly '
        f'to the Grid. The notices also specify post-race weighing, Parc Fermé and '
        f'interview routing. '
        f'<a href="{FIA_PRE_RACE_PROCEDURE}#page=2">Pre-race procedure, page 2</a> · '
        f'<a href="{FIA_POST_RACE_PROCEDURE}#page=2">Post-race procedure, page 2</a> · '
        f'<a href="schedule.html">Schedule and FIA diagrams</a>.</div>'
        f'<div class="callout accent"><strong>Qualifying decisions — FIA Documents 39–41:</strong> '
        f'Document 39 resolves the unsafe-release summons: the stewards found car 87 '
        f'was released into car 3’s path and fined TGR Haas F1 Team €5,000; this is a '
        f'team fine, not a driver penalty. Document 40 records Oscar Piastri exceeding '
        f'the 1:35.0 SC2–SC1 limit on lap 4 of Q1, but takes no further action. '
        f'Document 41 lists seven deleted lap-time entries involving Lance Stroll, '
        f'Rafael Camara (twice), Kimi Antonelli, Nico Hulkenberg (twice) and Isack '
        f'Hadjar at Turns 1, 2, 6 and 16. The deletions are not separate grid or race '
        f'penalties; see each sortable source-linked ruling. '
        f'<a href="{FIA_UNSAFE_RELEASE_DECISION}#page=1">Doc 39, page 1</a> · '
        f'<a href="{FIA_QUALIFYING_SC2_SC1}#page=2">Doc 40, page 2</a> · '
        f'<a href="{FIA_QUALIFYING_DELETED_LAPS}#page=2">Doc 41, page 2</a> · '
        f'<a href="penalties.html">Penalties &amp; Stewards</a>.</div>'
        f'<div class="callout accent"><strong>FP3 double-yellow ruling — FIA Document 33:</strong> '
        f'four entries at Turn 16 cover Gabriel Bortoleto twice (one marked PIT), '
        f'Oliver Bearman and Nico Hulkenberg. The stewards ordered deletion of the '
        f'listed lap times under Article 12.4.1.e of the International Sporting Code; '
        f'the document cites Article B1.8.4b of the FIA Formula 1 Regulations. This '
        f'is a lap-time deletion, not a separate grid or race penalty. '
        f'<a href="{FIA_FP3_DOUBLE_YELLOW}#page=2">FIA Document 33, page 2</a> · '
        f'<a href="penalties.html">Sortable source-linked ruling</a>.</div>'
        f'<div class="callout accent"><strong>Separate FP3 track-use ruling — FIA Document 34:</strong> '
        f'the stewards list 31 entries involving 15 drivers for not using the track '
        f'at Turns 1, 7, 9, 12 and 16, and order deletion of the lap times shown under '
        f'Article 12.4.1.e. They cite Appendix L, Chapter IV, Article 2(c) and Article '
        f'B1.8.6 of the FIA Formula 1 Regulations. This is distinct from Document 33’s '
        f'double-yellow ruling; no separate grid or race penalty is stated. '
        f'<a href="{FIA_FP3_TRACK_USE}#page=2">FIA Document 34, pages 2–3</a> · '
        f'<a href="penalties.html">Sortable source-linked ruling</a>.</div>'
        f'<div class="callout accent"><strong>FP2 reliability and stewarding:</strong> '
        f'Formula1.com reports a sudden loss of power for Lance Stroll but gives '
        f'no cause. FIA Document 27 separately records a throttle issue after '
        f'Turn 1 during the Turn 2 incident; Stroll received his second driving '
        f'reprimand of the season for impeding Oscar Piastri. Document 26 gives '
        f'Pierre Gasly his first driving reprimand for impeding Nico Hulkenberg '
        f'at Turn 4. These are reprimands, not grid penalties. '
        f'<a href="{FP2_REPORT}">FP2 report</a> · '
        f'<a href="{FIA_FP2_GASLY_DECISION}">Doc 26</a> · '
        f'<a href="{FIA_FP2_STROLL_DECISION}">Doc 27</a>.</div>'
        f'<div class="callout accent"><strong>FP2 lap-time deletions:</strong> '
        f'Document 24 lists four entries through a double-waved-yellow sector; '
        f'Document 28 lists 88 entries at Turns 1, 2, 4, 5, 7, 10, 11 and 16. '
        f'The stewards ordered deletion of the listed laps. '
        f'<a href="{FIA_FP2_DOUBLE_YELLOW}#page=2">Doc 24, page 2</a> · '
        f'<a href="{FIA_FP2_DELETED_LAPS}#page=2">Doc 28, pages 2–4</a> · '
        f'<a href="penalties.html">Sortable source-linked rows</a>.</div>'
        f'<div class="callout accent"><strong>FP1/FP2 technical checks — FIA Document 25:</strong> '
        f'the Technical Delegate reports all listed items compliant. Car 77 '
        f'supplied fuel and engine-oil samples after FP1; car 16 was weighed and '
        f'car 14 supplied samples after FP2. The car 14 samples matched approved '
        f'references and remained within permitted limits. These are checks, not '
        f'a breach or penalty. '
        f'<a href="{FIA_FP1_FP2_SCRUTINEERING}#page=1">Original report, pages 1–4</a> · '
        f'<a href="powerunit.html">Full technical context</a>.</div>'
        f'<div class="callout accent"><strong>FP3 and qualifying technical checks — FIA Document 42:</strong> '
        f'the Technical Delegate reports checks of tyre pressures, power-unit, '
        f'energy-recovery and fuel systems, samples, weighing and selected bodywork. '
        f'All listed items were compliant with the 2026 Technical Regulations; this '
        f'is not a parts allocation or penalty. '
        f'<a href="{FIA_FP3_QUALIFYING_SCRUTINEERING}#page=1">Original report, all six pages</a> · '
        f'<a href="powerunit.html">Full technical context</a>.</div>'
        f'<div class="callout accent"><strong>Racing Bulls recover after Friday reliability issues:</strong> '
        f'Permane reported a Lawson power-unit change after FP1, a gearbox problem '
        f'and a separate rear-suspension-part failure affecting Lindblad; he managed '
        f'seven FP2 laps. The team report does not identify the replaced PU elements '
        f'for Lawson. FIA Document 47 separately lists previously used ICE, TC and '
        f"EXH for Lindblad's car 41, plus a T-tray bracket for Lawson's car 30; the "
        f"report does not resolve Lawson's Friday change or state a sporting penalty. "
        f'On Saturday, both reached Q3, with Lindblad ninth '
        f'and Lawson tenth; Formula1.com reports this as a recovery after the Friday '
        f'problems. '
        f'<a href="{RACING_BULLS_FRIDAY_REPORT}">Formula1.com, 4 December</a> · '
        f'<a href="{RACING_BULLS_QUALIFYING_REPORT}">Formula1.com, 6 December</a> · '
        f'<a href="{QUALIFYING_RESULTS}">official Qualifying classification</a>.</div>'
        f'<div class="callout accent"><strong>Pre-session FP1 plans:</strong> Aston Martin '
        f'announced Vandoorne in Stroll\'s car and Crawford in Alonso\'s; Stroll said '
        f'he expected to be fit after his Qatar back issue. The Race reported Fred '
        f'Vesti in Russell\'s Mercedes with an experimental wing for practice only. '
        f'Red Bull announced Iwasa in Hadjar\'s car. '
        f'<a href="{STROLL_FP1_ARTICLE}">Formula1.com</a> · '
        f'<a href="{MERCEDES_TEST_REPORT}">The Race</a> · '
        f'<a href="{RED_BULL_FP1}">Red Bull</a>. '
        f'FIA Document 13 confirms 22 race entries and separately lists Iwasa, '
        f'Vesti, Crawford and Vandoorne as FP1-eligible; see the '
        f'<a href="{FIA_ENTRY_LIST}#page=2">official entry list</a>. '
        f'Eligibility is not evidence of actual participation.</div>'
        f'{fp1_status_note}'
        f'<div class="callout accent"><strong>FIA car presentation, Document 14:</strong> '
        f'Mercedes, Red Bull and Audi each filed one item; the other eight teams '
        f'filed nil returns. <a href="upgrades.html">See the complete team-by-team '
        f'table and page-specific declaration/diagram readers</a>.</div>'
        f'<div class="callout"><strong>FIA car display, Document 6:</strong> Friday '
        f'12:00–13:00 local; one car per team at its pit-stop position and the other '
        f'in the garage. This is media logistics, separate from Document 14. '
        f'<a href="{FIA_CAR_DISPLAY_PROCEDURE}#page=2">Original FIA notice, page 2</a>.</div>'
        + pages["notes"]["body"]
    )
    practice_reliability = f"""
<h2 class="sec">Friday practice reliability</h2>
<p>Racing Bulls Team Principal Alan Permane said Liam Lawson's power unit was
changed after FP1. The team also changed Arvid Lindblad's gearbox before FP2,
then encountered another gearbox problem and a separate rear-suspension-part
failure; Lindblad managed seven laps in FP2. These are team-reported faults.
The Friday report does not identify the PU elements changed for Lawson. FIA
Document 47 separately lists previously used ICE, TC and EXH for Lindblad's
car 41, plus a T-tray bracket for Lawson's car 30; the Parc Fermé report does
not resolve Lawson's earlier change or state a sporting penalty.
<a href="{RACING_BULLS_FRIDAY_REPORT}">Formula1.com report, 4 December</a> ·
<a href="{FIA_PARC_FERME_PARTS}#page=1">FIA Document 47, page 1</a>.</p>
"""
    pages["reliability"] = {
        "kicker": "Reliability & Pits",
        "title": "Reliability & Pit Stops",
        "sub": "Friday practice issues are separated from official race retirements and confirmed failures.",
        "body": render_reliability(ctx, intro_html=practice_reliability),
    }
    if ctx.get("status") == "live":
        session_notes_pending = content_generic.pending(
            "Session-by-session commentary notes", "as the weekend runs", "bi-mic"
        )
        if session_notes_pending not in pages["notes"]["body"]:
            raise ValueError("Could not locate Abu Dhabi's session-notes placeholder")
        pages["notes"]["body"] = pages["notes"]["body"].replace(
            session_notes_pending, ""
        )
    return pages
