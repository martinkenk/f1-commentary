"""Verified carry-over information; local Qatar documents remain source-dependent."""
import html
import content_generic
from content_italy import FIA_TSUNODA_APPEAL_URL
import f1lib
from circuits import QATAR_F1_RACE_WEEK_STATS
from content_las_vegas import (
    FINAL_CLASSIFICATION,
    HAMILTON_TRACK_LIMITS,
    LECLERC_PENALTY_REPORT,
    PEREZ_PENALTY,
)
from f1lib import auto_news, card, news_page_subtitle, render_penalties
from upgrade_render import render_submissions


PIRELLI_NOMINATION = "https://press.pirelli.com/tyre-compounds-selected-for-the-final-three-races-of-the-season/"
PIRELLI_TYRE_LIMIT = "https://press.pirelli.com/in-qatar-with-the-hardest-tyre-compounds-in-the-range/"
QATAR_PIRELLI_QUALIFYING_STRATEGY = (
    "https://press.pirelli.com/mercedes-lock-out-front-row-at-lusail-where-tyre-wear-will-drive-strategy/"
)
QATAR_PIRELLI_RACE_REPORT = (
    "https://press.pirelli.com/antonelli-claims-tenth-win-of-the-season-in-qatar/"
)
QATAR_F1_RACE_REPORT = (
    "https://www.formula1.com/en/latest/article/"
    "antonelli-wins-qatar-grand-prix-as-car-damage-denies-mercedes-team-mate-russell-a-shot-at-victory."
    "61oCN0LccWDDdxuxJJo8nT"
)
QATAR_PIRELLI_RACE_STINTS_IMAGE = (
    "https://content.presspage.com/uploads/2363/0495a17b-ae3c-4495-9d66-718f7e6c19ec/"
    "1920_22-qt26-race2-en.jpg?10000"
)
QATAR_PIRELLI_RACE_PIT_STOPS_IMAGE = (
    "https://content.presspage.com/uploads/2363/ce57731e-c920-4bf4-b35b-931b9ed7b8cf/"
    "1920_22-qt26-pitstop-en.jpg?10000"
)
QATAR_PIRELLI_RACE_STINTS_ASSET = "pirelli-qatar-2026-race-stints-71565d7f.jpg"
QATAR_PIRELLI_RACE_PIT_STOPS_ASSET = "pirelli-qatar-2026-race-pit-stops-2830e264.jpg"
QATAR_RACING_BULLS_CONTACT = (
    "https://www.formula1.com/en/latest/article/"
    "a-bit-rude-to-say-the-least-racing-bulls-drivers-offer-verdict-on-opening-lap-contact-in-qatar-gp."
    "4tmtUZKAYLopoDac84M87o"
)
QATAR_TYRE_RACE_AVAILABILITY = (
    "https://coffeecornermotorsport.com/qatar-grand-prix-2026-tyre-strategy/"
)
QATAR_RACE_STRATEGY_IMAGE = (
    "https://coffeecornermotorsport.com/wp-content/uploads/2026/11/"
    "1920_22-qt26strategies-1.webp"
)
QATAR_TYRE_LIMIT = (
    "https://www.motorsport.com/f1/news/pirelli-introduces-stint-limit-for-f1-qatar-gp-but-increases-total-from-2025/10875950/"
)
QATAR_TYRE_WEAR_REPORT = (
    "https://www.the-race.com/formula-1/"
    "100-wear-in-15-laps-qatar-tyre-issue-has-got-even-worse/"
)
FIA_QATAR_EVENT_INDEX = (
    "https://www.fia.com/documents/championships/fia-formula-one-world-championship-14/"
    "season/season-2026-2072/event/Qatar%20Grand%20Prix"
)
QATAR_TYRE_ALLOCATION = (
    "https://www.formula1.com/en/latest/article/"
    "what-tyres-will-the-teams-and-drivers-have-for-the-2026-qatar-grand-prix."
    "7JllCRweDY5sW1N9LzdkLm"
)
QATAR_TYRE_LIMIT_EXPLAINER = (
    "https://www.formula1.com/en/latest/article/"
    "explained-why-theres-a-27-lap-limit-on-tyres-for-the-qatar-grand-prix."
    "4oeu38BqJh1h7llxUeILBe"
)
QATAR_TYRE_STRATEGY = "https://coffeecornermotorsport.com/qatar-grand-prix-2026-tyre-preview/"
QATAR_TYRE_COUNTING = "https://coffeecornermotorsport.com/qatar-grand-prix-tyre-limit-2026/"
QATAR_TYRE_REVIEW_UPDATE = "https://www.planetf1.com/news/qatar-grand-prix-pirelli-tyre-pressures-27-lap-limit"
QATAR_TRACK_MAP = "https://media.formula1.com/image/upload/f_auto/q_auto/v1751632421/common/f1/2026/track/2026tracklusaildetailed.png"
QATAR_TIMETABLE = "https://www.formula1.com/en/latest/article/formula-1-qatar-airways-qatar-grand-prix-2026.3XJyoYSnpJEcuZovstTdcG"
QATAR_TYRE_PREVIEW = "pirelli-qatar-2026-preview.jpg"
QATAR_RACE_STRATEGY_ASSET = "pirelli-qatar-2026-strategies-cda4fcd17ae6930d.webp"
QATAR_RACE_RESULT = (
    "https://www.formula1.com/en/results/2026/races/1301/qatar/race-result"
)
FIA_QATAR_POST_RACE_CHECKS = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_abu_dhabi_grand_prix_-_post-race_checks_on_car_numbers_27_and_05_2026_qatar_gp.pdf"
)
FIA_QATAR_PROVISIONAL_RACE_CLASSIFICATION = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_provisional_race_classification.pdf"
)
FIA_QATAR_FINAL_RACE_CLASSIFICATION = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_final_race_classification.pdf"
)
FIA_QATAR_CHAMPIONSHIP_POINTS = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_championship_points.pdf"
)
FIA_QATAR_RACE_DELETED_LAP_TIMES = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_infringement_-_race_deleted_lap_times.pdf"
)
QATAR_2025_RACE = (
    "https://www.formula1.com/en/latest/article/"
    "verstappen-wins-qatar-gp-as-title-battle-goes-to-abu-dhabi-with-piastri."
    "5KlYT7q8OcrJ7AnMALjkxJ"
)
QATAR_2021_PUNCTURES = (
    "https://www.formula1.com/en/latest/article/"
    "pirelli-boss-isola-explains-qatar-tyre-issues-that-saw-bottas-russell-and."
    "10WNRRptmywRBmvNRL7Wb4"
)
QATAR_2021_NORRIS_PUNCTURE = (
    "https://www.formula1.com/en/latest/article/"
    "we-should-have-outscored-ferrari-says-norris-after-late-tyre-issue-costs-him."
    "5mtdD6imPkZUAQADtWbkUx"
)
QATAR_2021_PIRELLI_FINDINGS = (
    "https://www.formula1.com/en/latest/article/"
    "pirelli-share-initial-findings-from-qatar-grand-prix-tyre-issue."
    "4a7a2sny3wCTCW6exjhnnP"
)
QATAR_2023_TYRE_LIMIT = (
    "https://www.motorsport.com/f1/news/"
    "fia-mandates-maximum-18-lap-stints-in-qatar-gp-due-to-tyre-issues/10530448/"
)
QATAR_2024_TYRE_FAILURES = (
    "https://www.the-race.com/formula-1/"
    "what-pirelli-told-f1-teams-lewis-hamilton-carlos-sainz-qatar-failures/"
)
QATAR_2025_HADJAR_PUNCTURE = (
    "https://www.formula1.com/en/video/"
    "the-front-wing-broke-hadjar-explains-his-late-puncture-in-qatar.1850238257586160104"
)
CAMARA_QATAR_ANNOUNCEMENT = (
    "https://www.formula1.com/en/latest/article/"
    "haas-confirm-camara-will-drive-for-the-team-in-final-races-of-2026."
    "2wYY9ymhyqr7rXcuK6S7bj"
)
QATAR_FP1_ANNOUNCEMENT = "https://x.com/AstonMartinF1/status/2125575387375948173"
QATAR_FP1_RESULTS = "https://www.formula1.com/en/results/2026/races/1301/qatar/practice/1"
FIA_QATAR_FP1_CLASSIFICATION = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_free_practice_1_classification.pdf"
)
QATAR_FP3_RESULTS = "https://www.formula1.com/en/results/2026/races/1301/qatar/practice/3"
QATAR_FP3_REPORT = (
    "https://www.formula1.com/en/latest/article/"
    "fp3-antonelli-and-mercedes-sweep-fastest-practice-times-in-qatar."
    "1mqTYzM7bK8pChk9n7szdO"
)
FIA_QATAR_FP3_CLASSIFICATION = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_free_practice_3_classification.pdf"
)
QATAR_QUALIFYING_RESULTS = "https://www.formula1.com/en/results/2026/races/1301/qatar/qualifying"
QATAR_STARTING_GRID = "https://www.formula1.com/en/results/2026/races/1301/qatar/starting-grid"
QATAR_QUALIFYING_REPORT = (
    "https://www.formula1.com/en/latest/article/"
    "russell-seizes-pole-position-for-qatar-grand-prix-ahead-of-antonelli-and-norris."
    "35eDWSp6CLyv0Nmq5zxhXi"
)
QATAR_TEAMS_QUALIFYING = (
    "https://www.formula1.com/en/latest/article/"
    "what-the-teams-said-qualifying-in-qatar-2026.4edXRsCozPVWBb7op3mc7S"
)
QATAR_MCLAREN_QUALIFYING_REPORT = (
    "https://www.mclaren.com/racing/formula-1/2026/qatar-grand-prix/qualifying-report/"
)
QATAR_ANTONELLI_QUALIFYING = (
    "https://www.formula1.com/en/latest/article/"
    "why-did-you-send-me-first-antonelli-questions-mercedes-qualifying-run-plan-in-qatar."
    "pxEMGQt1I1x0JFWI7YEhM"
)
QATAR_NORRIS_QUALIFYING = (
    "https://www.formula1.com/en/latest/article/"
    "theyve-been-in-another-category-norris-doubtful-mclaren-can-challenge-mercedes-for-victory-in-qatar."
    "3YW7bpNm078EAB3lslCjiV"
)
FIA_QATAR_FINAL_QUALIFYING_CLASSIFICATION = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_final_qualifying_classification.pdf"
)
FIA_QATAR_PROVISIONAL_STARTING_GRID = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_provisional_starting_grid.pdf"
)
FIA_QATAR_FINAL_STARTING_GRID = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_final_starting_grid.pdf"
)
FIA_QATAR_QUALIFYING_DELETED_LAP_TIMES = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_infringement_-_qualifying_deleted_lap_times.pdf"
)
QATAR_FP2_RESULTS = "https://www.formula1.com/en/results/2026/races/1301/qatar/practice/2"
QATAR_FP2_REPORT = (
    "https://www.formula1.com/en/latest/article/"
    "fp2-antonelli-tops-extended-second-practice-from-russell-and-norris-in-qatar."
    "6jAa2kcIAVqOPHW30oipfm"
)
FIA_QATAR_FP2_CLASSIFICATION = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_free_practice_2_classification.pdf"
)
FIA_QATAR_DOC20 = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_infringement_-_car_27_-_pit_lane_speeding.pdf"
)
FIA_QATAR_DOC22 = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_drivers_meeting_covers-on_time_and_restricted_period_three.pdf"
)
FIA_QATAR_DOC23 = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_race_director_notes_-_sc2_-_sc1_times.pdf"
)
FIA_QATAR_DOC35 = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_decision_-_qualifying_sc2-sc1_times.pdf"
)
FIA_QATAR_FP1_FP2_SCRUTINEERING = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_fp1_and_fp2_scrutineering.pdf"
)
FIA_QATAR_P3_QUALIFYING_SCRUTINEERING = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_p3_and_qualifying_scrutineering.pdf"
)
FIA_QATAR_RACE_SCRUTINEERING = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_race_scrutineering.pdf"
)
QATAR_RACE_WEEK_STORYLINES = (
    "https://www.formula1.com/en/latest/article/"
    "its-race-week-5-storylines-were-excited-about-ahead-of-the-2026-qatar-grand-prix."
    "1bXINUYO8R8X3K7DjINr1A"
)
QATAR_RUSSELL_VERSTAPPEN_FOLLOWUP = (
    "https://www.formula1.com/en/latest/article/"
    "it-was-quite-amusing-russell-shares-his-reaction-to-verstappens-las-vegas-comments."
    "6sv6Xkop4lBcCxge8ZgxXv"
)
QATAR_FERRARI_FOLLOWUP = (
    "https://www.formula1.com/en/latest/article/"
    "were-all-disappointed-leclerc-and-hamilton-address-aftermath-of-las-vegas-clash."
    "34d9bV1J0varyAnDCWPAjU"
)
QATAR_MERCEDES_ENERGY_FOLLOWUP = (
    "https://www.the-race.com/formula-1/"
    "everything-we-learned-on-day-one-of-f1s-2026-qatar-grand-prix/"
)
QATAR_THURSDAY_PRESS_CONFERENCE = (
    "https://www.fia.com/news/f1-2026-qatar-grand-prix-thursday-press-conference-transcript"
)
QATAR_LINDBLAD_FOLLOWUP = (
    "https://www.formula1.com/en/latest/article/"
    "lindblad-left-trying-to-hold-back-tears-after-las-vegas-spin-as-he-reflects-on-"
    "emotional-social-media-post.6eGFigwGZhsbeR31PHHf4j"
)
FERRARI_VASSEUR_REPORT = (
    "https://www.formula1.com/en/latest/article/"
    "its-a-lack-of-respect-vasseur-calls-latest-hamilton-leclerc-clash-in-las-vegas-"
    "unacceptable.5NGehhmEEtLqzDKxm7bi4z"
)
FIA_VEGAS_LECLERC_COLLISION = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_las_vegas_grand_prix_-_infringement_-_car_16_-_causing_a_collision_with_car_44.pdf"
)
BEARMAN_HAAS_SEAT = (
    "https://www.formula1.com/en/latest/article/"
    "bearman-to-continue-with-haas-for-2027-as-he-completes-next-years-grid."
    "dRq9fWh9OGjhXuShgGnqE"
)
HAAS_BEARMAN_ANNOUNCEMENT = (
    "https://www.haasf1team.com/news/"
    "tgr-haas-f1-team-confirms-ollie-bearman-2027-fia-formula-1-world-championship"
)
FIA_QATAR_VISA = "https://www.fia.com/system/files/decision-document/2026_qatar_grand_prix_-_competition_visa.pdf"
FIA_QATAR_POWER_UNIT = "https://www.fia.com/system/files/decision-document/2026_qatar_grand_prix_-_power_unit_information_v2.pdf"
FIA_QATAR_PU_USAGE = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_pu_elements_used_per_driver_up_to_now.pdf"
)
FIA_QATAR_SELF_SCRUTINEERING = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_self_scrutineering.pdf"
)
FIA_QATAR_CURFEW = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_curfew.pdf"
)
FIA_QATAR_CURFEW_27 = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_curfew_0.pdf"
)
FIA_QATAR_POST_QUALIFYING = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_post-qualifying_procedure.pdf"
)
FIA_QATAR_PRE_RACE_PROCEDURE = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_pre-race_procedure.pdf"
)
FIA_QATAR_POST_RACE_PROCEDURE = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_post-race_procedure.pdf"
)
FIA_QATAR_TYRE_NOTES = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_competition_notes_-_pirelli_preview_v2.pdf"
)
FIA_QATAR_F1_CIRCUIT_MAP = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_competition_notes_-_circuit_map_pit_lane_drawing_emergency_exits_map_and_red_zone.pdf"
)
FIA_QATAR_F1_CIRCUIT_MAP_IMAGE = (
    "fia-qatar-32198d476fbc-d4e6898c25a3e5e9-p2.png"
)
FIA_QATAR_RACE_DIRECTOR_NOTES = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_race_directors_competition_notes_v3.pdf"
)
FIA_QATAR_SUPPORT_CIRCUIT_MAP = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_lusail_event_-_circuit_map_-_lusail_2026.pdf"
)
FIA_QATAR_CAR_DISPLAY = "https://www.fia.com/system/files/decision-document/2026_qatar_grand_prix_-_car_display_procedure.pdf"
FIA_QATAR_ENTRY_LIST = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_entry_list.pdf"
)
FIA_QATAR_CAR_PRESENTATION = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_car_presentation_submissions.pdf"
)
FIA_QATAR_CAR_PRESENTATION_ASSET = (
    "fia-qatar-7ac412c052cb-259a83f98d072bc8"
)
FIA_QATAR_DOC43 = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_parts_and_parameters_been_replaced_and_or_changed_during_parc_ferme.pdf"
)
UPGRADE_SUBMISSIONS = (
    ("McLaren", 2, ()),
    ("Mercedes", 3, ()),
    ("Red Bull Racing", 4, ()),
    ("Ferrari", 5, ()),
    ("Williams", 6, ()),
    ("Racing Bulls", 7, ()),
    ("Aston Martin", 8, ()),
    ("Haas", 9, ()),
    ("Audi", 10, (
        (
            "Front Corner",
            "Performance - Flow Conditioning",
            "The revised lower front brake-duct deflector is described as improving "
            "flow-field quality delivered to the rest of the car.",
        ),
    )),
    ("Alpine", 12, ()),
    ("Cadillac", 13, ()),
)
FIA_QATAR_PEREZ_SUMMONS = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_summons_-_car_11_-_late_attendance_of_the_thursday_press_conference.pdf"
)
FIA_QATAR_HADJAR_SUMMONS = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_summons_-_car_6_-_alleged_unsafe_act.pdf"
)
FIA_QATAR_STROLL_SUMMONS = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_summons_-_car_18_-_alleged_unsafe_act.pdf"
)
FIA_QATAR_STROLL_DECISION = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_infringement_-_car_18_-_unsafe_act.pdf"
)
FIA_QATAR_FP1_DELETED_LAP_TIMES = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_infringement_-_free_practice_1_deleted_lap_times.pdf"
)
FIA_QATAR_FP3_DELETED_LAP_TIMES = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_infringement_-_free_practice_3_deleted_lap_times.pdf"
)
FIA_QATAR_BORTOLETO_SUMMONS = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_summons_-_car_5_-_alleged_impeding_by_car_51.pdf"
)
FIA_QATAR_CAMARA_SUMMONS = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_summons_-_car_51_-_alleged_impeding_of_car_5.pdf"
)
FIA_QATAR_CAMARA_DECISION = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_infringement_-_car_51_-_unnecessarily_impeding_of_car_5.pdf"
)
FIA_QATAR_HADJAR_DECISION = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_infringement_-_car_6_-_unsafe_act.pdf"
)
FIA_QATAR_PEREZ_DECISION = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_qatar_grand_prix_-_infringement_-_car_11_-_media_commitment.pdf"
)
FIA_APPEAL_HEARING = "https://www.fia.com/news/international-court-appeal-hearing-november-25-2026"
FIA_ITALY_DOC69 = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_italian_grand_prix_-_decision_-_car_22_-_alleged_start_procedure_infringement.pdf"
)
FIA_VEGAS_DOC66 = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_las_vegas_grand_prix_-_championship_points.pdf"
)
PEREZ_PENALTY_ARTICLE = (
    "https://www.formula1.com/en/latest/article/"
    "perez-hit-with-five-place-penalty-in-qatar-after-camara-clash-during-las-vegas-grand-prix."
    "30GG7oJuJ1As0MrkavmStN"
)
FIA_COST_CAP_REVIEW = (
    "https://www.fia.com/news/"
    "fia-completes-its-review-compliance-2025-fia-formula-1-financial-regulations"
)
FIA_WILLIAMS_ABA = (
    "https://www.fia.com/news/"
    "accepted-breach-agreement-between-williams-grand-prix-engineering-limited-and-fia-breach-fia"
)
FIA_WILLIAMS_ABA_SUMMARY = (
    "https://www.fia.com/sites/default/files/"
    "summary_aba_for_public_disclosure_-_wgpe_0.pdf"
)
FIA_ALPINE_ABA = (
    "https://www.fia.com/news/"
    "accepted-breach-agreement-between-alpine-racing-limited-and-fia-procedural-breach-fia-formula-1"
)
FIA_ALPINE_ABA_SUMMARY = (
    "https://www.fia.com/sites/default/files/"
    "summary_aba_for_public_disclosure_-_alpine_1.pdf"
)
F1_COST_CAP_REPORT = (
    "https://www.formula1.com/en/latest/article/"
    "fia-confirm-williams-minor-overspend-breach-in-2025-cost-cap-review."
    "12rGorQ1pzc6aH0LX2WdLZ"
)


def build_pages(ctx, env):
    pages = content_generic.build_pages(ctx, env)
    tyre_pending_copy = (
        "<strong>Long-run degradation data: awaiting a verified update.</strong> "
        "Usually published after Friday practice. Check the linked official sources "
        "for published material. Source discovery refreshes automatically; detailed "
        "editorial coverage requires review."
    )
    if tyre_pending_copy in pages["tyres"]["body"]:
        pages["tyres"]["body"] = pages["tyres"]["body"].replace(
            tyre_pending_copy,
            f"""<strong>Friday tyre-wear review:</strong> The Race reports localized
100% wear indicators in the most-abused front-left areas after 15 laps of
high-fuel running. Pirelli's 28 November post-qualifying report says its
overnight analysis and laboratory checks found no structural issue requiring
changes to prescribed pressures or the 27-lap maximum; both remain unchanged.
This confirms the cap and pressure status, not a driver-by-driver tyre inventory.
<a href="{QATAR_TYRE_WEAR_REPORT}">The Race, 27 November</a> ·
<a href="{QATAR_TYRE_REVIEW_UPDATE}">PlanetF1, 28 November</a> ·
<a href="{QATAR_PIRELLI_QUALIFYING_STRATEGY}">Pirelli's post-qualifying report, 28 November</a>.""",
            1,
        )
    elif ctx.get("status") != "past":
        raise ValueError("Could not locate Qatar's pre-race tyre-wear status callout")
    mclaren_floor_report = f"""<p><strong>McLaren floor report:</strong>
McLaren's 28 November qualifying report says the latest floor development was
fitted to both cars in FP3; it also describes a step forward from Friday's
specification without isolating the floor as the cause. Formula1.com likewise
reported that McLaren bolted on its new floor for Saturday. FIA Document 12,
issued 27 November, records no updates submitted for McLaren. The available
sources do not clarify how that nil return relates to Saturday's reported
fitment. Keep the FIA count at zero submitted items and list the team report
separately; do not present it as a declared Qatar filing or infer a standalone
performance gain.
<a href="{QATAR_MCLAREN_QUALIFYING_REPORT}">McLaren's qualifying report, 28 November</a> ·
<a href="{QATAR_TEAMS_QUALIFYING}">Formula1.com team report, 28 November</a> ·
<a href="{FIA_QATAR_CAR_PRESENTATION}#page=2">FIA Document 12, McLaren nil return</a>.</p>"""
    upgrade_summary = card(
        "Qatar FIA filing: Audi declares one front-corner update",
        f"""<p>FIA Document 12 lists one declared item across all eleven teams:
Audi's revised lower front brake-duct deflector, filed for performance /
flow conditioning. The description says it improves flow-field quality
delivered to the rest of the car; this is the team's stated rationale, not an
independently measured gain. Ten teams explicitly submitted no updates for
Qatar. Audi's component-location diagram is on page 11.
<a href="{FIA_QATAR_CAR_PRESENTATION}#page=10">Audi declaration, page 10</a> ·
<a href="{FIA_QATAR_CAR_PRESENTATION}#page=11">component diagram, page 11</a> ·
<a href="upgrades.html">Full team-by-team filing and readers</a>.</p>
{mclaren_floor_report}""",
        "bi-tools", "accent",
    )
    circuit = f"""<h2 class="sec">2026 FIA Straight Mode and Overtake points</h2>
<p>The current FIA Formula 1 circuit map (version 1, issued 24 November)
lists separate normal-grip and low-grip Straight Mode activation points:
<strong>A1</strong>, 40 m after Turn 16 / 10 m after Pit Exit (normal) and
100 m after Turn 16 / 10 m after Pit Exit (low grip);
<strong>A2</strong>, 60 m after Turn 3 (normal) and 120 m after Turn 3
(low grip); <strong>A3</strong>, 70 m after Turn 10 (normal) and N/A (low
grip); <strong>A4</strong>, 70 m after Turn 15 (normal) and 110 m after
Turn 15 (low grip). These are Straight Mode points, not electrical Overtake
thresholds.</p>
<p>The separate FIA Overtake system detects at the exit of Turn 16 and
activates 40 m after Turn 16. The FIA power-unit map expresses those same
points as <strong>5,020 m / L24</strong> and
<strong>5,078 m / L25/SC1</strong>, with a 1.0-second detection gap. Loop
labels and lap distances are alternate references for Overtake; they are not
Straight Mode zones. The map shows no separate low-grip-specific Overtake
points.
<a href="{FIA_QATAR_F1_CIRCUIT_MAP}#page=2">FIA Formula 1 circuit map, page 2</a> ·
<a href="{FIA_QATAR_POWER_UNIT}#page=2">FIA Document 30 V2, page 2</a> ·
<a href="{QATAR_TRACK_MAP}">Formula1.com 2026 circuit map</a>.</p>"""
    circuit += f"""<figure class="circuit-fig">
<img class="circuit-img" src="../assets/{FIA_QATAR_F1_CIRCUIT_MAP_IMAGE}"
alt="Official FIA 2026 Formula 1 Qatar circuit map showing the track layout, Straight Mode zones, Overtake points, sectors and marshal posts"
loading="lazy" onclick="zoomImg(this)">
<figcaption>FIA 2026 Qatar Grand Prix circuit map, version 1 issued 24 November 2026,
page 2. <a href="{FIA_QATAR_F1_CIRCUIT_MAP}#page=2">Original FIA PDF, page 2</a>.</figcaption>
</figure>"""
    qatar_fia_map_note = f"""<div class="callout accent"><strong>F1 Overtake:</strong>
detection is at the exit of Turn 16 and activation is 40 m after Turn 16.
The map's separate Straight Mode points are not DRS or Overtake points.
The separately discovered Lusail Event Document 5 is a Formula 2 map
(F2 logo), not the Formula 1 circuit map; its DRS markers do not describe
the 2026 F1 system.
<a href="{FIA_QATAR_F1_CIRCUIT_MAP}#page=2">FIA F1 map</a> ·
<a href="{FIA_QATAR_SUPPORT_CIRCUIT_MAP}#page=2">separate FIA support-series map</a>.</div>"""
    qatar_race_director_note = f"""<div class="callout accent"><strong>FIA Race Director's notes, Documents 14 V3 and 23:</strong>
following FP2, Document 23 set a 1:41.0 maximum between the Safety Car Lines
on laps during or after qualifying and on race-reconnaissance laps when pit
exit is open. During the race,
teams receive a lapping pre-warning at 3.0 s; blue panels are shown at 1.2 s,
and the lapped driver must yield at the first opportunity. At Turn 16, a
track-limits infringement invalidates that lap and the immediately following
lap. <a href="{FIA_QATAR_RACE_DIRECTOR_NOTES}#page=2">Document 14 V3, page 2</a> ·
<a href="{FIA_QATAR_RACE_DIRECTOR_NOTES}#page=4">track limits, page 4</a> ·
<a href="{FIA_QATAR_DOC23}">Document 23</a>.</div>"""
    qatar_v3_revision = f"""<div class="callout accent"><strong>Race Director's Notes V3 update, issued 29 November:</strong>
Trackside Light Panel 16 was moved to before Turn 14. V3 removes the V2-specific
permission for team personnel to enter Parc Fermé to fit cooling fans; do not
carry that provision forward. The 27-lap tyre-set cap is unchanged, while V3
updates the regulatory references for suspension and rolling-start lap counting
to Articles B5.14.2g and B5.10.9b.
<a href="{FIA_QATAR_RACE_DIRECTOR_NOTES}#page=3">removed V2 Parc Fermé provision, page 3</a> ·
<a href="{FIA_QATAR_RACE_DIRECTOR_NOTES}#page=5">panel location, page 5</a> ·
<a href="{FIA_QATAR_RACE_DIRECTOR_NOTES}#page=6">lap-counting clauses, page 6</a>.</div>"""
    qatar_sc_time_note = f"""<div class="callout"><strong>Qatar qualifying Safety Car-line timing:</strong>
Document 23 set a 1:41.0 maximum between the Safety Car lines. Document 35
records Pierre Gasly and Franco Colapinto above that interval on Q1 Lap 4 at
21:10:44 and 21:10:53 local, respectively, but the Stewards found they took
appropriate steps to let others pass and took no
further action. This is not a penalty or a finding of unnecessary slow driving.
<a href="{FIA_QATAR_DOC23}">FIA Document 23</a> ·
<a href="{FIA_QATAR_DOC35}#page=2">FIA Document 35, page 2</a>.</div>"""
    pages["circuit"]["body"] += circuit
    pages["circuit"]["body"] += qatar_race_director_note
    pages["circuit"]["body"] += qatar_v3_revision
    powerunit = f"""<h2 class="sec">Qatar FIA power-and-energy map</h2>
<p>The FIA sheet identifies a <strong>5.419 km</strong> lap, standard format
and 27–29 November. Under Article C5.2.10, maximum recharge per lap is
<strong>8.0 MJ</strong> in the race with Overtake inactive,
<strong>8.5 MJ</strong> in the race with Overtake active,
<strong>6.5 MJ</strong> in qualifying, <strong>8.5 MJ</strong> in free
practice and <strong>9.0 MJ</strong> on out laps other than in the race.
These are recharge limits, not deployment allowances.</p>
<p>Article C5.12.8 sets the power-limited distance at <strong>3,108 m</strong>
and the maximum reduction rate at <strong>100 kW/s</strong>. For Sprint and
Race, the map assigns Base–Standard without Overtake and Base–Overtake with
Overtake in the main zones, with Alt 1 elsewhere; all practice sessions,
including qualifying, use Base–Overtake. This is the FIA's ERS-K power curve,
not an active-aero Straight Mode setting.</p>
<p>Alternative-curve windows under C5.2.8iii are T1–T2 (750–1,050 m),
T4–T10 (1,700–3,100 m) and T12–T14 (3,750–4,150 m). Under C5.12.4, the
350 kW power-reduction exceptions are T1–T2 (750–1,050 m), T4–T6
(1,700–2,150 m), T9–T10 (2,880–3,100 m) and T12–T16 (3,750–4,800 m);
the bracketed Exit T16 window is 4,900–5,300 m. The sheet marks bracketed
windows for Sprint Qualifying and Qualifying; Qatar is a standard-format
weekend, so they do not add a Sprint session.</p>
<p>Reset windows under C5.12.5 are Exit T12 (3,750–4,050 m), Exit T14
(4,150–4,300 m), Exit T15 (4,500–4,650 m) and bracketed Exit T16
(5,050–5,400 m). The higher-speed threshold under C5.12.7 is
<strong>310 km/h</strong> at T12–T14 (3,650–4,200 m). Overtake uses a
<strong>1.0-second</strong> detection gap, with detection at
<strong>5,020 m / L24</strong> and activation at
<strong>5,078 m / L25/SC1</strong>. Distances are lap metres; loop labels are
not turn numbers. See the complete map in the FIA source reader below.
<a href="{FIA_QATAR_POWER_UNIT}#page=2">FIA Document 30 V2, page 2</a>.</p>
<p><strong>Revision check, 28 November:</strong> Compared with Document 3,
Document 30 V2 adds a 270 km/h higher-speed threshold at T8–T9
(2,835–3,010 m) and moves the Exit T15 power-reset window start from
4,450 m to 4,500 m. The other transcribed limits above match the earlier
map.
<a href="{FIA_QATAR_POWER_UNIT}#page=2">Original FIA Document 30 V2, page 2</a>.</p>"""
    pending_powerunit = content_generic.pending(
        "The FIA power-unit and energy-map document for this event",
        "with the event documents in the race week",
    )
    powerunit_body = pages["powerunit"]["body"]
    generic_curve_copy = (
        "Practice and qualifying generally run a more permissive power curve than the race — "
        "expect Sunday straight-line speed to look weaker than Saturday's."
    )
    generic_document_copy = "that is where the numbers below come from once it is issued."
    if (
        pending_powerunit not in powerunit_body
        or generic_curve_copy not in powerunit_body
        or generic_document_copy not in powerunit_body
    ):
        raise ValueError("Could not locate Qatar's generic power-unit copy")
    pages["powerunit"]["body"] = powerunit_body.replace(
        pending_powerunit, powerunit, 1
    ).replace(
        generic_curve_copy,
        "The FIA map assigns Base–Overtake to practice and qualifying, while the race "
        "uses different curves inside and outside its main Overtake zones; compare "
        "the published curves rather than assuming a Sunday speed penalty.",
        1,
    ).replace(
        generic_document_copy,
        "Qatar's published event map is summarized below.",
        1,
    )
    pages["powerunit"]["body"] += f"""<p><strong>Reported Mercedes energy-management update:</strong>
The Race's 26 November Qatar report says Kimi Antonelli described a safety
feature Mercedes added after his Las Vegas battery-deployment loss, intended
to make the system more robust. This is an attributed team software change,
not a revision to the FIA's published recharge limits or power map, and its
effect at Qatar has not yet been demonstrated.
<a href="{QATAR_MERCEDES_ENERGY_FOLLOWUP}">The Race's Qatar day-one report</a>.</p>"""
    pu_usage = [
        ("81", "McLaren Mercedes", "Oscar Piastri", 5, 4, 3, 2, 3, 3, 6),
        ("01", "McLaren Mercedes", "Lando Norris", 4, 4, 4, 2, 3, 4, 6),
        ("63", "Mercedes", "George Russell", 6, 5, 5, 4, 4, 4, 6),
        ("12", "Mercedes", "Kimi Antonelli", 6, 4, 4, 2, 4, 4, 6),
        ("03", "Red Bull Racing RB Ford", "Max Verstappen", 5, 5, 5, 3, 3, 3, 6),
        ("06", "Red Bull Racing RB Ford", "Isack Hadjar", 8, 7, 7, 4, 4, 4, 8),
        ("16", "Ferrari", "Charles Leclerc", 5, 4, 4, 3, 3, 3, 6),
        ("44", "Ferrari", "Lewis Hamilton", 6, 5, 5, 4, 4, 4, 7),
        ("23", "Atlassian Williams Mercedes", "Alexander Albon", 5, 4, 4, 2, 3, 4, 5),
        ("55", "Atlassian Williams Mercedes", "Carlos Sainz", 4, 5, 4, 2, 3, 4, 5),
        ("41", "Racing Bulls RB Ford", "Arvid Lindblad", 7, 6, 5, 2, 3, 3, 6),
        ("30", "Racing Bulls RB Ford", "Liam Lawson", 5, 5, 5, 2, 3, 3, 7),
        ("18", "Aston Martin Aramco Honda", "Lance Stroll", 6, 7, 3, 5, 9, 8, 9),
        ("14", "Aston Martin Aramco Honda", "Fernando Alonso", 5, 6, 4, 5, 7, 6, 9),
        ("51", "Haas Ferrari", "Rafael Câmara", 4, 4, 4, 3, 3, 3, 6),
        ("87", "Haas Ferrari", "Oliver Bearman", 5, 5, 5, 5, 4, 4, 5),
        ("27", "Audi", "Nico Hülkenberg", 4, 4, 4, 3, 3, 3, 5),
        ("05", "Audi", "Gabriel Bortoleto", 5, 5, 5, 4, 6, 6, 7),
        ("10", "Alpine Mercedes", "Pierre Gasly", 4, 4, 4, 2, 3, 3, 5),
        ("43", "Alpine Mercedes", "Franco Colapinto", 5, 4, 3, 2, 3, 4, 5),
        ("11", "Cadillac Ferrari", "Sergio Perez", 5, 5, 4, 4, 3, 3, 5),
        ("77", "Cadillac Ferrari", "Valtteri Bottas", 5, 5, 4, 4, 4, 4, 5),
    ]
    pu_usage_rows = "".join(
        "<tr>"
        f'<td class="num">{number}</td><td class="team">{team}</td>'
        f'<td class="drv">{driver}</td>'
        + "".join(f'<td class="num">{count}</td>' for count in counts)
        + "</tr>"
        for number, team, driver, *counts in pu_usage
    )
    pages["powerunit"]["body"] += f"""<h2 class="sec" id="qatar-pu-usage">PU elements used before Qatar running</h2>
<p>FIA Technical Delegate Document 8, published on 27 November before the
weekend's first practice, lists the power-unit elements each of the 22 drivers
has used so far this season. These are season-to-date counts, not Qatar-specific
allocations or penalty decisions; any sanction is reported separately by the
stewards.</p>
<div class="table-wrap"><table class="data compact">
<thead><tr><th>No.</th><th>Constructor</th><th>Driver</th><th>ICE</th><th>TC</th>
<th>EXH</th><th>MGU-K</th><th>ES</th><th>PU-CE</th><th>PU-ANC</th></tr></thead>
<tbody>{pu_usage_rows}</tbody></table></div>
<p>Counts are transcribed from the exact-hash, visually reviewed FIA report.
<a href="{FIA_QATAR_PU_USAGE}#page=2">Document 8, page 2</a>.</p>"""
    carryover = f"""<h2 class="sec">Verified Las Vegas carry-over</h2>
<p><strong>Sergio Perez: five-place grid penalty at his next race.</strong>
FIA Las Vegas Document 61 finds him wholly responsible for contact with
Rafael Câmara at Turn 14. Because he retired and could not serve the time
penalty, it becomes a grid drop at the next race in which he participates,
expected to be Qatar. This is not a five-second Qatar penalty.
<a href="{PEREZ_PENALTY}">Original Stewards' ruling, 21 November</a>.</p>
<p>Las Vegas PU penalties for Antonelli, Piastri, Sainz, Stroll and Bearman
belong to that event; do not carry them forward again.
<a href="../las-vegas/powerunit.html">Reviewed Vegas technical and sanction tables</a>.
Qatar's own energy limits, tyre prescriptions and upgrades must come from
Qatar publications, not copied Las Vegas figures. Published source readers
appear on the relevant pages as collection succeeds; discovery failures stay visible.</p>"""
    race_result_available = any(
        result.get("label") == "Race" and result.get("rows")
        for result in ctx.get("results", [])
    )
    if ctx.get("status") != "past" and not race_result_available:
        for slug in ("overview", "notes", "schedule"):
            pages[slug]["body"] = carryover + pages[slug]["body"]
    pages["notes"]["body"] += f"""<p><strong>PU-use baseline:</strong>
FIA Document 8 lists season-to-date elements used by all 22 drivers before
Qatar running. It is not a local penalty list; see the full table and source
reader on <a href="powerunit.html#qatar-pu-usage">Power Unit</a>.</p>"""
    pages["schedule"]["body"] += f"""<p><strong>Self-scrutineering:</strong>
FIA Document 9 reports that all 11 teams submitted completed declaration forms
before 21:52 on 26 November. This confirms the filing only, not a technical
inspection result.
<a href="{FIA_QATAR_SELF_SCRUTINEERING}">Original FIA Document 9</a>.</p>"""
    fia_decisions_summary = f"""<p><strong>Friday's FIA rulings:</strong>
Document 17 lists 32 deleted-lap entries for 12 drivers at Turns 1–6, 8, 10
and 14–16 in FP1; its table and ruling are on pages 2–3. Document 18 finds an
unsafe pit-box release involving Car 6 / Isack Hadjar and fines Oracle Red
Bull Racing €30,000, with €20,000 suspended for 12 months. A team member's
foot touched the rear-left wheel as the car began to leave with a brake-cooling
blower still fitted. Document 19 confirms Sergio Perez was 22 minutes late to
the Thursday press conference but applies no penalty, after an insurance issue
delayed his flight and road closures delayed arrival. These are separate
decisions, not a new grid penalty. Document 20 fines Audi €500 after Nico
Hülkenberg's Car 27 was measured at 84.4 km/h in the 80 km/h pit lane during
FP2; the fine is against the competitor, not the driver.
<a href="{FIA_QATAR_FP1_DELETED_LAP_TIMES}#page=2">FIA Document 17, pages 2–3</a> ·
<a href="{FIA_QATAR_HADJAR_DECISION}">FIA Document 18</a> ·
<a href="{FIA_QATAR_PEREZ_DECISION}">FIA Document 19</a> ·
<a href="{FIA_QATAR_DOC20}">FIA Document 20</a>.</p>"""
    fp3_deleted_laps = f"""<p><strong>FIA Document 29, Free Practice 3:</strong>
the Stewards deleted ten lap times across nine drivers (Bortoleto appears
twice) after the cars did not use the track at Turns 1, 2, 4, 5, 14 and 15.
The decision records deletion under Article 12.4.1.e and no additional
penalty. The per-entry times and decision pages remain together in the
collapsed FIA reader on the matching table row.
<a href="{FIA_QATAR_FP3_DELETED_LAP_TIMES}#page=2">Original FIA Document 29, pages 2–3</a>.</p>"""
    fia_decisions_summary += fp3_deleted_laps
    qualifying_summonses = f"""<p><strong>Qualifying stewards' decisions — FIA Documents 31, 32 and 36:</strong>
Document 31 summons Car 5 / Gabriel Bortoleto and Document 32 summons
Car 51 / Rafael Câmara over the same alleged impeding of Car 5 by Car 51 at
Turn 16 at 21:32. Both drivers and team representatives were required to report
to the Stewards at 22:30 local. Document 36 subsequently finds that Car 51 unnecessarily impeded Car 5
in Turn 16 and imposes a three-place grid drop for the next race under Article
B4.1.1. Formula1.com reports Camara moving from P15 to P18. FIA Document 44's
final grid lists Camara P18 and Perez P22, with footnotes identifying the
three-place Qatar penalty and Perez's five-place Las Vegas carry-over. All 22
penalty-adjusted positions match Formula1.com's official Starting Grid;
Document 39 remains the earlier provisional version.
<a href="{FIA_QATAR_BORTOLETO_SUMMONS}#page=1">Document 31, page 1</a> ·
<a href="{FIA_QATAR_CAMARA_SUMMONS}#page=1">Document 32, page 1</a> ·
<a href="{FIA_QATAR_CAMARA_DECISION}#page=1">Document 36, page 1</a> ·
<a href="{FIA_QATAR_PROVISIONAL_STARTING_GRID}#page=2">Document 39, page 2</a> ·
<a href="{FIA_QATAR_FINAL_STARTING_GRID}#page=2">Document 44, final grid, page 2</a> ·
<a href="{QATAR_STARTING_GRID}">Formula1.com official Starting Grid</a>.</p>"""
    fia_decisions_summary += qualifying_summonses
    qualifying_deleted_laps = f"""<p><strong>FIA Document 34, Qualifying:</strong>
the Stewards deleted Alexander Albon's 1:27.224 lap at Turn 4 and Carlos
Sainz's 1:24.913 lap at Turn 16 for not using the track. These are lap-time
deletions under Article 12.4.1.e, not grid penalties.
<a href="{FIA_QATAR_QUALIFYING_DELETED_LAP_TIMES}#page=2">Original FIA Document 34, page 2</a>.</p>"""
    fia_decisions_summary += qualifying_deleted_laps
    sc_time_decision = f"""<p><strong>FIA Document 35, Qualifying:</strong>
Pierre Gasly and Franco Colapinto exceeded the 1:41.0 Safety Car-line interval
on Q1 Lap 4 at 21:10:44 and 21:10:53 local, respectively. After reviewing
timing, positioning, onboard and CCTV evidence,
the Stewards found they took appropriate steps to let other drivers pass and
took no further action. This is separate from the impeding incident in
Documents 31, 32 and 36.
<a href="{FIA_QATAR_DOC35}#page=2">Original FIA Document 35, page 2</a>.</p>"""
    fia_decisions_summary += sc_time_decision
    pages["penalties"] = dict(
        kicker=(
            "Served carry-over sanction"
            if race_result_available
            else "Confirmed carry-over sanction"
        ),
        title="Penalties & Stewards",
        sub=(
            "Las Vegas Document 61's five-place grid drop was served; Perez started "
            "22nd on the official Qatar grid. Qatar's own rulings are listed separately below."
            if race_result_available
            else "Las Vegas Document 61 applies a five-place grid drop to Sergio Perez "
            "at this event; the confirmed Qatar rulings are listed separately below."
        ),
        body=render_penalties(
            ctx,
            decisions=[
                dict(
                    doc="Qatar Doc 48",
                    source_event="qatar",
                    no="18",
                    driver="Lance Stroll",
                    team="Aston Martin Aramco F1 Team",
                    session="Qatar Grand Prix — Race",
                    fact=(
                        "Car 18 began to leave its pit box while the car jack was "
                        "still in place, breaching Article 12.2.1.h of the FIA "
                        "International Sporting Code."
                    ),
                    outcome=(
                        "Aston Martin Aramco F1 Team was fined €30,000, of which "
                        "€20,000 is suspended for 12 months subject to no further "
                        "breach of Article 12.2.1.h. The sanction is against the "
                        "competitor, not a driver grid penalty."
                    ),
                    kind="fine",
                    source_url=FIA_QATAR_STROLL_DECISION,
                ),
                dict(
                    doc="Qatar Doc 15",
                    source_event="qatar",
                    no="6",
                    driver="Isack Hadjar",
                    team="Red Bull Racing",
                    session="Qatar Grand Prix — Practice 1",
                    fact=(
                        "The summons alleges a breach of Article 12.2.1.h of the "
                        "FIA International Sporting Code after an unsafe situation "
                        "involving team personnel in the pit lane at 16:45 local."
                    ),
                    outcome=(
                        "The team representative was required to report to the "
                        "Stewards at 18:15 local. The summons records an allegation "
                        "only; it is not a finding or penalty."
                    ),
                    kind="note",
                    source_url=FIA_QATAR_HADJAR_SUMMONS,
                ),
                dict(
                    doc="Qatar Doc 5",
                    source_event="qatar",
                    no="11",
                    driver="Sergio Perez",
                    team="Cadillac Formula 1 Team",
                    session="Qatar Grand Prix — Stewards' hearing",
                    fact="Alleged late attendance at the Thursday Press Conference.",
                    outcome=(
                        "The driver and team representative are summoned for 18:30 local "
                        "on Friday 27 November. This is an allegation, not a finding or "
                        "penalty; no ruling is recorded in this summons."
                    ),
                    kind="note",
                    source_url=FIA_QATAR_PEREZ_SUMMONS,
                ),
                dict(
                    doc="Qatar Doc 32",
                    source_event="qatar",
                    no="51",
                    driver="Rafael Câmara",
                    team="TGR Haas F1 Team",
                    session="Qatar Grand Prix — Qualifying",
                    fact=(
                        "Alleged impeding of Car 5 by Car 51 at Turn 16 at 21:32."
                    ),
                    outcome=(
                        "The driver and team representative were required to report "
                        "to the Stewards at 22:30 local. This is an allegation, not "
                        "a finding or penalty; Document 36 records the subsequent decision."
                    ),
                    kind="note",
                    source_url=FIA_QATAR_CAMARA_SUMMONS,
                ),
                dict(
                    doc="Qatar Doc 31",
                    source_event="qatar",
                    no="5",
                    driver="Gabriel Bortoleto",
                    team="Audi Revolut F1 Team",
                    session="Qatar Grand Prix — Qualifying",
                    fact=(
                        "Alleged impeding of Car 5 by Car 51 at Turn 16 at 21:32."
                    ),
                    outcome=(
                        "The driver and team representative were required to report "
                        "to the Stewards at 22:30 local. This is an allegation, not "
                        "a finding or penalty; Document 36 records the subsequent decision."
                    ),
                    kind="note",
                    source_url=FIA_QATAR_BORTOLETO_SUMMONS,
                ),
                dict(
                    doc="Qatar Doc 35",
                    source_event="qatar",
                    no="10; 43",
                    driver="Pierre Gasly; Franco Colapinto",
                    team="BWT Alpine F1 Team",
                    session="Qatar Grand Prix — Qualifying",
                    fact=(
                        "Exceeded the 1:41.0 Safety Car-line interval on Q1 Lap 4 "
                        "at 21:10:44 and 21:10:53 local."
                    ),
                    outcome=(
                        "The Stewards found the drivers took appropriate steps to "
                        "let others pass and took no further action. No penalty was imposed."
                    ),
                    kind="note",
                    source_url=FIA_QATAR_DOC35,
                ),
                dict(
                    doc="Las Vegas Doc 61",
                    source_event="las-vegas",
                    no="11",
                    driver="Sergio Perez",
                    team="Cadillac Formula 1 Team",
                    session="Las Vegas Grand Prix — Race",
                    fact=("Turn 14 collision with Rafael Câmara; the stewards found "
                          "Perez wholly responsible."),
                    outcome=(
                        "The 10-second time penalty was converted after his retirement "
                        "into five grid places at the next race in which he participates "
                        "(Qatar)."
                    ),
                    kind="penalty",
                    source_url=PEREZ_PENALTY,
                )
            ],
            intro_html=(
                '<div class="callout accent"><strong>'
                + (
                    'Served carry-over:</strong> Las Vegas Document 61 imposed the '
                    'five-place grid drop for Qatar; Formula1.com’s official Starting Grid '
                    'shows Perez started 22nd. '
                    if race_result_available
                    else 'Confirmed carry-over:</strong> Las Vegas Document 61 is the '
                    'source of this Qatar grid sanction; Formula1.com confirms it applies here. '
                )
                + 'This is not a Qatar ruling; '
                'Qatar decisions are listed separately with their original FIA documents. '
                f'<a href="{PEREZ_PENALTY_ARTICLE}">Official Formula1.com report</a>.</div>'
                f'<div class="callout"><strong>Qatar Document 10: no action.</strong> '
                'The Technical Delegate reported Alpine car-operating personnel '
                'inside the circuit during a curfew period, identified as the team’s '
                'second of six permitted exceptions for 2026; the report says no '
                'action should be taken. This is not a driver penalty. '
                f'<a href="{FIA_QATAR_CURFEW}">Original FIA report</a>.</div>'
                + fia_decisions_summary
            ),
            fia_url=ctx.get("fia_url", ""),
        ),
    )
    lineup = card(
        "Haas confirms Rafael Câmara for Qatar and Abu Dhabi",
        f"""<p>Haas confirmed on 22 November that Câmara will drive for the team
at both remaining 2026 Grands Prix, after his race outings in Brazil and Las
Vegas. The announcement also identifies him as a full-time Haas driver for
2027. FIA Document 11 lists 22 race drivers and separately names Jak Crawford
as eligible to take part in FP1 under regulations B1.7.3 and B1.7.4; he is not
an additional race entrant.
<a href="{CAMARA_QATAR_ANNOUNCEMENT}">Formula1.com, 22 November</a> ·
<a href="{FIA_QATAR_ENTRY_LIST}#page=2">FIA entry list, page 2</a>.</p>""",
        "bi-person-badge", "accent",
    )
    qatar_fp1 = card(
        "Jak Crawford drove Alonso's car in Qatar FP1",
        f"""<p>FIA Document 11 lists Crawford separately from the 22 race drivers
as eligible to participate in FP1 under regulations B1.7.3 and B1.7.4. He
drove Fernando Alonso's car in Friday's session; Alonso returned for FP2.
This was a practice substitution, not a race-entry change.
<a href="{FIA_QATAR_ENTRY_LIST}#page=2">FIA entry list, page 2</a> ·
<a href="{QATAR_FP1_ANNOUNCEMENT}">Aston Martin's announcement</a> ·
<a href="{QATAR_FP1_RESULTS}">Formula1.com FP1 classification</a> ·
<a href="{QATAR_FP2_REPORT}">Formula1.com FP2 report</a>.</p>""",
        "bi-person-badge", "accent",
    )
    ferrari_story = card(
        "Ferrari's Las Vegas tension carries into Qatar",
        f"""<p>Formula1.com's 25 November Qatar preview also revisits the Ferrari
collision in Las Vegas: Charles Leclerc hit team-mate Lewis Hamilton during
their Turn 7 fight. FIA Document 60 found Leclerc wholly responsible and
imposed a 10-second penalty; team principal Fred Vasseur described the
incident as unacceptable. At Thursday's FIA press conference, Leclerc said
the team needed a solution, accepted responsibility for the Vegas clash, and
declined to disclose whether the rules of engagement would change. This does
not confirm new team rules or a Qatar sanction. Formula1.com reports Hamilton
finished seventh after serving a separate 10-second penalty; the final
classification is consistent with that result. In a 26 November media-day
report, Hamilton said securing second in the Constructors' Championship is
Ferrari's immediate priority, that the drivers remain free to race, and that
improvements to their processes and communication will be discussed over
winter. The FIA press conference also records Leclerc denying a contractual
number-one clause; this does not establish operational race instructions.
These are updates to ongoing discussions, not a new team rule.
<a href="{QATAR_RACE_WEEK_STORYLINES}">Formula1.com Qatar preview</a> ·
<a href="{FIA_VEGAS_LECLERC_COLLISION}">FIA Las Vegas Document 60</a> ·
<a href="{FERRARI_VASSEUR_REPORT}">Vasseur's post-race comments</a> ·
<a href="{QATAR_THURSDAY_PRESS_CONFERENCE}">FIA Thursday press-conference transcript, 26 November</a> ·
<a href="{QATAR_FERRARI_FOLLOWUP}">Formula1.com, Leclerc and Hamilton's Qatar media-day comments, 26 November</a> ·
<a href="{HAMILTON_TRACK_LIMITS}">FIA Document 54</a> ·
<a href="{FINAL_CLASSIFICATION}">FIA final Document 65</a> ·
<a href="{LECLERC_PENALTY_REPORT}">Formula1.com final-result account</a>.</p>""",
        "bi-people", "accent",
    )
    verstappen_russell_story = card(
        "Russell and Verstappen move on from their Las Vegas exchange",
        f"""<p>Formula1.com's 26 November Qatar media-day report says Russell
found some of Verstappen's post-race comments "quite amusing", but is moving
on and does not want to continue the off-track exchange. Verstappen said
there was nothing else to add and that his focus was a good Qatar weekend.
These are attributed comments, not a prediction of how they will race each
other here.
<a href="{QATAR_RUSSELL_VERSTAPPEN_FOLLOWUP}">Formula1.com, 26 November</a>.</p>""",
        "bi-people", "accent",
    )
    appeal_story = card(
        "Audi's Italian GP appeal dismissed",
        f"""<p>On 27 November, the FIA International Court of Appeal declared
Audi's appeal against the stewards' Tsunoda restart decision admissible but
dismissed it on the merits, upholding Italian GP Document 69. The published
operative decision says the full decision will follow; it does not set out
the court's full reasoning. This is an Italian GP ruling, not a Qatar penalty.
<a href="{FIA_TSUNODA_APPEAL_URL}">FIA operative decision, 27 November</a> ·
<a href="../italy/penalties.html">Italian GP stewards' decisions</a>.</p>""",
        "bi-flag", "accent",
    )
    bearman_story = card(
        "Haas confirms Bearman will continue into 2027",
        f"""<p>On 26 November, TGR Haas confirmed that Oliver Bearman signed a
new deal to continue with the team in 2027, completing next year's driver
grid. This supersedes the 25 November report that his contract was still
being finalised. It confirms his future seat, not a change to the 2026 Qatar
entry list; Bearman remains a Haas driver this weekend.
<a href="{HAAS_BEARMAN_ANNOUNCEMENT}">TGR Haas official announcement</a> ·
<a href="{BEARMAN_HAAS_SEAT}">Formula1.com report</a>.</p>""",
        "bi-person-badge", "accent",
    )
    hadjar_front_wing_story = card(
        "Red Bull reinforces Hadjar's front wing after Las Vegas failure",
        f"""<p>In the FIA's Thursday press-conference transcript, Isack Hadjar
said the front-wing failure that ended his Las Vegas race remains under
investigation. He said the team reinforced the assembly for Qatar and expects
it to prevent a repeat. This is the driver's update, not a confirmed
engineering root cause.
<a href="{QATAR_THURSDAY_PRESS_CONFERENCE}">FIA Thursday press-conference transcript, 26 November</a>.</p>""",
        "bi-tools", "accent",
    )
    alonso_honda_story = card(
        "Honda checks Alonso's reported Las Vegas engine problem",
        f"""<p>Fernando Alonso stopped late in the Las Vegas race after reporting
an engine problem. Honda's trackside representative Shintaro Orihara told
The Race that its data and maintenance inspections had not identified an
engine issue, and that Honda would check again on Friday in Qatar. Neither
the cause of Alonso's report nor a Qatar failure has been established.
<a href="{QATAR_MERCEDES_ENERGY_FOLLOWUP}">The Race's Qatar day-one report, 26 November</a>.</p>""",
        "bi-tools", "accent",
    )
    cost_cap_story = card(
        "FIA resolves 2025 financial-regulation cases for Williams and Alpine",
        f"""<p>The FIA's 25 November 2026 review covered 11 team submissions:
the 10 teams that raced in 2025 plus newcomer Cadillac. Nine were compliant
with the 2025 financial regulations; Williams had a minor overspend and
procedural breach, while Alpine had a procedural breach. All five power-unit
manufacturers were compliant. The Williams agreement says the unintentional
overspend was £627,000 (0.48%) and found no sporting advantage. Its 12-month sporting
sanction subtracts 1.5 percentage points from the coefficient used to set
restricted wind-tunnel and CFD allowances (for example, 90% becomes 88.5%);
this is not a Qatar grid or race penalty. The Alpine agreement requires a
financial penalty and investigation costs, but no sporting penalty. The
public summaries do not state either financial-penalty amount.
<a href="{FIA_COST_CAP_REVIEW}">FIA's 2025 compliance review</a> ·
<a href="{FIA_WILLIAMS_ABA}">Williams accepted breach agreement</a> ·
<a href="{FIA_WILLIAMS_ABA_SUMMARY}">Williams public summary</a> ·
<a href="{FIA_ALPINE_ABA}">Alpine accepted breach agreement</a> ·
<a href="{FIA_ALPINE_ABA_SUMMARY}">Alpine public summary</a> ·
<a href="{F1_COST_CAP_REPORT}">Formula1.com report</a>.</p>""",
        "bi-info-circle", "accent",
    )
    for slug in ("overview", "rookies", "notes"):
        pages[slug]["body"] = lineup + pages[slug]["body"]
    pages["rookies"]["body"] = pages["rookies"]["body"].replace(
        content_generic.pending(
            "Rookie FP1 line-ups for this round", "in the week before the event"
        ),
        qatar_fp1,
        1,
    )
    pages["rookies"]["body"] = pages["rookies"]["body"].replace(
        content_generic.pending(
            "Reserve or replacement driver changes", "as teams confirm them", "bi-people"
        ),
        "",
        1,
    )
    pages["rookies"]["body"] += card(
        "Lindblad reflects on his Las Vegas retirement",
        f"""<p>Formula1.com reported on 26 November that Lindblad was upset
after a Safety Car-period spin ended his Las Vegas race while he was running
near the front. He said he is now trying to focus on Qatar and Abu Dhabi.
This is the driver's account of the disappointment, not a confirmed technical
cause for the spin.
<a href="{QATAR_LINDBLAD_FOLLOWUP}">Formula1.com interview, 26 November</a>.</p>""",
        "bi-person-badge", "accent",
    )
    pages["news"] = dict(
        kicker="Weekend News",
        title="Weekend News & Session Reports",
        sub=news_page_subtitle(ctx),
        body=cost_cap_story + auto_news(ctx),
    )
    pages["teams"]["body"] = (
        lineup + cost_cap_story + verstappen_russell_story + ferrari_story + bearman_story
        + hadjar_front_wing_story + alonso_honda_story + pages["teams"]["body"]
    )
    pages["notes"]["body"] = cost_cap_story + pages["notes"]["body"]
    pages["notes"]["body"] = appeal_story + pages["notes"]["body"]
    pages["notes"]["body"] = alonso_honda_story + pages["notes"]["body"]
    pages["notes"]["body"] = hadjar_front_wing_story + pages["notes"]["body"]
    pages["notes"]["body"] = verstappen_russell_story + pages["notes"]["body"]
    pending_team_storylines = content_generic.pending(
        "Team-by-team weekend storylines", "in the week before the race"
    )
    if pending_team_storylines not in pages["teams"]["body"]:
        raise ValueError("Could not locate Qatar's generic pending team-storyline copy")
    pages["teams"]["body"] = pages["teams"]["body"].replace(
        pending_team_storylines, upgrade_summary, 1
    )
    nomination = f"""<p>Pirelli nominated <strong>C1 Hard, C2 Medium and C3 Soft</strong>
for Qatar. The 13 November Pirelli table confirms that compound selection;
FIA Document 13 V2, page 2, separately identifies C3 as the qualifying
mandatory set and C1 and C2 as the race mandatory sets. Neither source is a
driver-by-driver remaining-set inventory.</p>
<p>Two Formula1.com articles currently give different pre-weekend set counts.
The 10:05 UTC preview says two C1 Hard, three C2 Medium and eight C3 Soft
sets, and separately says an extra Soft is reserved for Q3. The 10:43 UTC
explainer explicitly lists 13 sets as two C1 Hard, four C2 Medium and seven
C3 Soft. The earlier preview, which returned HTTP 404 when checked before,
is accessible again on 27 November; the published allocation discrepancy
remains unresolved. Pirelli confirms the compounds and 27-lap cap, not the
per-driver set totals. Do not treat either article as a remaining-set
inventory. Formula1.com also says a dry race requires two different slick
compounds.
<a href="{QATAR_TYRE_ALLOCATION}">Formula1.com tyre preview, 10:05 UTC (accessible again)</a> ·
<a href="{QATAR_TYRE_LIMIT_EXPLAINER}">Formula1.com 27-lap explainer,
10:43 UTC</a> ·
<a href="{FIA_QATAR_TYRE_NOTES}#page=2">FIA Document 13 V2, page 2</a>.</p>
<p>On 24 November, Pirelli announced a maximum 27-lap stint per set, agreed
with the FIA, and said the race will require at least two stops. At the full
scheduled 57-lap distance, two sets cover only 54 laps. The FIA's Qatar
competition notes (Document 13, Pirelli Preview V2 / Issue B, page 2)
independently specify the same limit.
<a href="{PIRELLI_TYRE_LIMIT}">Pirelli's official Qatar tyre briefing, 24 November</a>.</p>
<p>Document 13 V2 clarifies the 27-lap cap's cumulative count across all track
sessions, including laps under the Safety Car or Virtual Safety Car. For the
Race, count each lap started after the start signal and before the
end-of-session signal; reconnaissance and formation laps before the start and
laps after the end signal do not count. In every other session, any lap started
counts, including post-session laps to return to the pits and practice-start
laps. A lap started but not completed counts in full, and a mixed set takes the
mileage of its highest-mileage tyre. Document 14 V3 repeats this rule and
clarifies that a set exceeding its limit because pit entry was closed must
be changed at the earliest safe opportunity after it reopens; when both
cars of a team exceed the limit this way, at least one must pit at that
opportunity. The second car may pass pit entry once before entering.
Formula1.com's 25 November explainer describes the earlier rule.
<a href="{QATAR_TYRE_LIMIT_EXPLAINER}">Formula1.com, 25 November explainer</a> ·
<a href="{FIA_QATAR_TYRE_NOTES}#page=2">FIA Document 13 V2, page 2</a> ·
<a href="{FIA_QATAR_RACE_DIRECTOR_NOTES}#page=7">FIA Document 14 V3, page 7</a>.</p>
<p>The FIA's official Qatar competition notes (Document 13 V2 / Issue B,
page 2) give the latest pressure and compound prescriptions. Minimum starting
and expected stabilized pressures are in psi:</p>
<div class="table-wrap"><table class="data compact">
<thead><tr><th>Compound</th><th>Front start</th><th>Front stabilized</th><th>Front camber</th><th>Rear start</th><th>Rear stabilized</th><th>Rear camber</th></tr></thead>
<tbody>
<tr><th>Slicks</th><td>29.0</td><td>&gt;=30.0</td><td>-2.75 degrees</td><td>27.5</td><td>&gt;=28.5</td><td>-1.50 degrees</td></tr>
<tr><th>Intermediates</th><td>30.0</td><td>&gt;=31.0</td><td>-3 degrees</td><td>27.5</td><td>&gt;=28.5</td><td>-2 degrees</td></tr>
<tr><th>Wets</th><td>28.5</td><td>&gt;=31.0</td><td>-3 degrees</td><td>25.5</td><td>&gt;=28.5</td><td>-2 degrees</td></tr>
</tbody></table></div>
<p>The sheet also specifies C1 and C2 as mandatory race tyres, C3 as the Q3 tyre,
and caps each set at 27 laps across all sessions and tyre history.
Pirelli's separate 24 November event infographic prints expected stabilized
pressures as &gt;30.0 psi front and &gt;28.5 psi rear; FIA Document 13 V2 /
Issue B uses &gt;=30.0 and &gt;=28.5 psi. Preserve the source-specific
inequalities instead of silently normalizing them. Pirelli marks its figures
subject to change after FP2. The FIA event index now includes Documents 25 and
37. Document 37 says the P3 and qualifying starting-pressure checks were
compliant, but publishes neither measured pressures nor a revised pressure
table; Document 13 V2 remains the latest numerical FIA prescription.
Pirelli's graphic lists 26.5 seconds average pit-stop time loss, while
<a href="{QATAR_F1_RACE_WEEK_STATS}">Formula1.com's 26 November guide</a>
reports 26.17 seconds. The sources do not state a shared method, so retain
these as separately attributed time-loss estimates, not stationary wheel-change
durations. These event prescriptions do not resolve the
published Formula1.com discrepancy in driver-by-driver set allocations; both
articles were accessible when reviewed on 27 November. Neither article should
be used as a remaining-set inventory.
<a href="{FIA_QATAR_TYRE_NOTES}#page=2">FIA Document 13 V2 - Pirelli Preview, page 2</a> ·
<a href="{QATAR_TYRE_ALLOCATION}">Formula1.com tyre preview, 10:05 UTC</a> ·
<a href="{QATAR_TYRE_LIMIT_EXPLAINER}">Formula1.com 27-lap explainer, 10:43 UTC</a> ·
<a href="{PIRELLI_TYRE_LIMIT}">Pirelli's official Qatar tyre briefing, 24 November</a> ·
<a href="{FIA_QATAR_EVENT_INDEX}">Current FIA Qatar event index</a> ·
<a href="{FIA_QATAR_FP1_FP2_SCRUTINEERING}#page=4">FIA Document 25, page 4</a> ·
<a href="{FIA_QATAR_P3_QUALIFYING_SCRUTINEERING}#page=1">FIA Document 37, page 1</a> ·
<a href="{FIA_QATAR_P3_QUALIFYING_SCRUTINEERING}#page=3">FIA Document 37, page 3</a> ·
<a href="{FIA_QATAR_P3_QUALIFYING_SCRUTINEERING}#page=4">FIA Document 37, page 4</a>.</p>
<p><strong>Friday tyre-wear review:</strong> The Race reports that localized
wear indicators on the most-abused front-left tyres reached 100% after 15
laps of high-fuel running. PlanetF1 reported on 28 November that analysis
after Friday brought no immediate change. Pirelli's post-qualifying report
says overnight analysis and laboratory checks found no structural issue
requiring changes to prescribed pressures or the 27-lap limit; neither changed.
FIA Document 13 V2 remains the latest numerical pressure prescription. A
localized indicator reading is not a claim that the whole tyre was worn through.
<a href="{QATAR_TYRE_WEAR_REPORT}">The Race, 27 November</a> ·
<a href="{QATAR_TYRE_REVIEW_UPDATE}">PlanetF1, 28 November</a> ·
<a href="{QATAR_PIRELLI_QUALIFYING_STRATEGY}">Pirelli's post-qualifying report, 28 November</a> ·
<a href="{PIRELLI_TYRE_LIMIT}">Pirelli's current event briefing</a> ·
<a href="{FIA_QATAR_TYRE_NOTES}#page=2">FIA Document 13 V2, page 2</a>.</p>
<p>Pirelli F1 chief engineer Simone Berra's earlier Motorsport.com interview
adds details about session-by-session tyre use and remaining allowances after
Saturday running.
<a href="{QATAR_TYRE_LIMIT}">Motorsport.com report and Berra interview, 20 November</a>.
Coffee Corner Motorsport's independent 24 November preview says practice and
qualifying laps consume each set's allowance. <a href="{QATAR_TYRE_STRATEGY}">Coffee
Corner Motorsport, Qatar tyre preview</a> ·
<a href="{PIRELLI_NOMINATION}">Pirelli compound selection and graphic, 13 November</a>.</p>"""
    strategy = f"""<h2 class="sec">Pirelli's post-qualifying strategy guidance</h2>
<p>In its 28 November post-qualifying report, Pirelli says the most competitive
simulation on paper uses two stints on C1 Hard and one on C2 Medium. It says
starting on C2 can offer more early-Safety-Car flexibility than starting on
the Soft; teams without two new C1 sets may use Medium for their second stint,
at a potential time cost from graining. Another option is to use C3 at the
start or near the end, but Pirelli warns its initial grip may be offset by
having to replace it soon after its peak. These are general alternatives,
not team-specific plans. Pirelli's report gives no stint order or lap
windows. Separately, a full Pirelli strategy graphic reproduced by Coffee
Corner Motorsport shows three possible two-stop routes and their windows:
C2 Medium to C1 Hard to C1 Hard, with stops on laps 15–21 and 34–40; C2
Medium to C1 Hard to C2 Medium, with stops on laps 16–22 and 36–42; and C3
Soft to C1 Hard to C2 Medium, with stops on laps 10–16 and 30–36. The
accompanying article calls the first route Pirelli's fastest and discusses a
lap-3 first stop under its Safety Car scenario; lap 3 is not a window printed
on the graphic.
<a href="{QATAR_PIRELLI_QUALIFYING_STRATEGY}">Pirelli's post-qualifying report, 28 November</a>.</p>
<figure class="circuit-fig">
<img class="circuit-img tyre-preview-img" src="../assets/{QATAR_RACE_STRATEGY_ASSET}"
alt="Full Pirelli Lusail possible race-strategies graphic: three two-stop compound routes with lap windows for the 2026 Qatar Grand Prix."
loading="lazy" onclick="zoomImg(this)">
<figcaption>Complete, uncropped Pirelli “Possible Race Strategies” graphic,
reproduced by Coffee Corner Motorsport. Its three rows show C2–C1–C1
(stops L15–21 and L34–40), C2–C1–C2 (L16–22 and L36–42), and C3–C1–C2
(L10–16 and L30–36). The article's separate lap-3 Safety Car scenario is
not a window shown here. Copyright Pirelli 2026; the graphic states rights
free for media use.
<a href="../assets/{QATAR_RACE_STRATEGY_ASSET}">Full-resolution image</a> ·
<a href="{QATAR_RACE_STRATEGY_IMAGE}">Published original graphic</a> ·
<a href="{QATAR_TYRE_RACE_AVAILABILITY}">Coffee Corner Motorsport article, 29 November</a>.</figcaption>
</figure>
<p>The 27-lap maximum across a 57-lap race requires at least two stops. Prior
practice and qualifying use reduces each set's remaining allowance. FIA
Documents 13 and 14 V2 clarify that post-session laps to return to the pits
and practice-start laps count against the cap, while reconnaissance and
formation laps before the race start do not. If pit entry closure causes a
set to exceed the cap, it must be changed at the earliest safe opportunity
after pit entry reopens. These constraints do not identify which sets a driver
has left or prescribe lap windows.
<a href="{QATAR_TYRE_LIMIT_EXPLAINER}">Formula1.com counting-rule explainer</a> ·
<a href="{FIA_QATAR_TYRE_NOTES}#page=2">FIA Document 13 V2, page 2</a> ·
<a href="{FIA_QATAR_RACE_DIRECTOR_NOTES}#page=7">FIA Document 14 V3, page 7</a> ·
<a href="{QATAR_TYRE_COUNTING}">Coffee Corner Motorsport counting report</a>.</p>"""
    post_qualifying_strategy = f"""    <p><strong>Set-count caution:</strong>
Formula1.com's pre-weekend allocation reports conflict; neither is a
remaining-set inventory. Pirelli's post-qualifying report says its strongest
simulation on paper uses two stints on C1 Hard and one on C2 Medium, but gives
no stint order or lap windows; it leaves the 27-lap cap and prescribed
pressures unchanged. The strategy guide's public opening confirms the cap;
its remaining article is access-restricted. The latest public-feed status and
access restrictions are shown in the source notice above. Coffee Corner
Motorsport reproduced both a Pirelli "Lusail | Race Sets" graphic and the
complete "Possible Race Strategies" graphic on 29 November. The race-sets
chart shows all 22 drivers and new/used C1, C2 and C3 categories; its
image-bound six-cell counts have been visually reviewed against the current
chart and are shown separately below, not inferred from grid positions.
<a href="{QATAR_F1_RACE_WEEK_STATS}">Formula1.com Qatar guide</a> ·
<a href="{QATAR_PIRELLI_QUALIFYING_STRATEGY}">Pirelli Saturday report</a> ·
<a href="{QATAR_TYRE_RACE_AVAILABILITY}">Coffee Corner Motorsport race-day tyre strategy and availability graphic, 29 November</a> ·
<a href="https://coffeecornermotorsport.com/wp-content/uploads/2026/11/1920_22-qt26-racesets-1600x900.webp">Current Pirelli race-sets graphic</a> ·
<a href="{QATAR_RACE_STRATEGY_IMAGE}">Pirelli possible-strategies graphic</a> ·
<a href="{PIRELLI_TYRE_LIMIT}">Pirelli Qatar briefing</a> ·
<a href="{FIA_QATAR_TYRE_NOTES}#page=2">FIA Document 13 V2, page 2</a> ·
<a href="{QATAR_ANTONELLI_QUALIFYING}">Antonelli's post-qualifying comments</a> ·
<a href="{QATAR_NORRIS_QUALIFYING}">Norris and Piastri after qualifying</a>.</p>"""
    tyre_preview = f"""<figure class="circuit-fig">
<img class="circuit-img tyre-preview-img" src="../assets/{QATAR_TYRE_PREVIEW}"
alt="Qatar 2026 tyre selection: C1 Hard, C2 Medium and C3 Soft; C3 is mandatory for qualifying and C1 and C2 are mandatory for the race."
loading="lazy" onclick="zoomImg(this)">
<figcaption>Full, uncropped Qatar 2026 compound and mandatory-set graphic.
Its C1/C2 race and C3 qualifying designations are consistent with FIA
Document 13 V2; Pirelli's compound-selection table independently confirms
C1/C2/C3. This is Pirelli artwork, not a screenshot of the FIA prescription
or a driver-by-driver remaining-set inventory.
<a href="../assets/{QATAR_TYRE_PREVIEW}">Full-resolution image</a> ·
<a href="{PIRELLI_NOMINATION}">Pirelli compound-selection source, 13 November 2026</a>.</figcaption>
</figure>
<p class="src">FIA prescription and page-specific screenshot:
<a href="{FIA_QATAR_TYRE_NOTES}#page=2">Document 13 V2, page 2</a>.</p>"""
    pages["tyres"]["body"] += tyre_preview + card(
        "Qatar compounds and 27-lap tyre-set limit",
        nomination,
        "bi-record-circle",
        "accent",
    ) + strategy + post_qualifying_strategy + card(
        "Known Qatar Grand Prix punctures",
        f"""<p>Selected documented race incidents at Lusail, not a complete
inventory. These had different reported causes and should not be treated as
predictions for this year's race.</p>
<ul>
<li><strong>2021 — Valtteri Bottas (Mercedes):</strong> front-left puncture
on lap 33; he later retired.</li>
<li><strong>2021 — Lando Norris (McLaren):</strong> front-left puncture
forced a second stop on lap 49; he recovered to ninth.
<a href="{QATAR_2021_NORRIS_PUNCTURE}">Formula1.com: Norris</a>.</li>
<li><strong>2021 — George Russell (Williams):</strong> front-left puncture
on lap 50; he finished 17th.</li>
<li><strong>2021 — Nicholas Latifi (Williams):</strong> front-left puncture
on lap 52; he retired.
<a href="{QATAR_2021_PUNCTURES}">Formula1.com: Bottas and Williams</a>.</li>
<li><strong>2024 — Lewis Hamilton (Mercedes) and Carlos Sainz (Ferrari):</strong>
both suffered front-left failures in the race. The Race reported in February
2025 that Pirelli's investigation attributed them to excessive wear. Pressure
was already dropping before Bottas struck Alex Albon's mirror, so those
failures should not be attributed to that mirror debris.
<a href="{QATAR_2024_TYRE_FAILURES}">The Race: Pirelli's findings</a>.</li>
<li><strong>2025 — Isack Hadjar (Racing Bulls):</strong> a late front-left
puncture cost him a likely sixth place and ended his race. Hadjar attributed
it to a broken front wing, not to tyre wear.
<a href="{QATAR_2025_RACE}">Formula1.com race report</a> ·
<a href="{QATAR_2025_HADJAR_PUNCTURE}">Hadjar's account</a>.</li>
</ul>
<p><strong>Why the concern:</strong> Pirelli's initial 2021 investigation
linked the four failures mainly to repeated high-speed kerb loading and
sidewall damage.
<a href="{QATAR_2021_PIRELLI_FINDINGS}">Formula1.com: Pirelli's initial findings</a>.
In 2023, analysis found sidewall separation after track running; the FIA and
Pirelli imposed an 18-lap total-life limit per set, including prior use.
That is a separate safety measure, not another named puncture.
<a href="{QATAR_2023_TYRE_LIMIT}">Motorsport.com: 2023 FIA decision</a>.</p>""",
        "bi-record-circle",
    )
    pages["notes"]["body"] = (
        qatar_fia_map_note + qatar_race_director_note + qatar_v3_revision + bearman_story
        + qatar_fp1 + nomination + strategy + ferrari_story
        + pages["notes"]["body"]
    )
    pages["schedule"]["body"] += f"""
<h2 class="sec">Support-race and car-presentation watch</h2>
<p>The FIA competition visa dates the race for 29 November 2026 at 19:00
local (18:00 Tallinn), lists Lusail's lap length as 5.419 km and confirms
57 race laps. The FIA stewards are Garry Connelly and Mathieu Remmerie.
The timetable remains subject to the stewards' approval and published
appendices.
<a href="{FIA_QATAR_VISA}">FIA 2026 Qatar competition visa</a>.</p>
<p>The Formula1.com timetable lists F1 car presentation on Friday 15:00–16:00
local (14:00–15:00 Tallinn). F2 qualifying follows FP1 at 18:00 Friday
(17:00 Tallinn); its Sprint is Saturday 19:15 (18:15 Tallinn), and its
Feature Race Sunday 15:00 (14:00 Tallinn). The F1 weekend is standard, not
a Sprint weekend. Times are subject to change.
<a href="{QATAR_TIMETABLE}">Official full timetable</a>.</p>"""
    car_display = f"""<h2 class="sec">FIA car-display procedure — Document 4</h2>
<p>For Friday 27 November, the FIA requires one car from each team to be
positioned in its pit-stop position between 15:00 and 16:00 local; the other
car is to be available for viewing inside the garage. If only one car carries
major aerodynamic or bodywork components not run at a previous Competition
or TCC and intended for this event, that is the car to display. The outside
car may be used for pit-stop practice, but must return to the same position
when practice is not taking place. The notice also sets out an adverse-weather
procedure. This governs the media display, not team upgrade declarations, and
is distinct from the car-presentation submissions recorded in FIA Document 12.
<a href="{FIA_QATAR_CAR_DISPLAY}#page=2">Original FIA Document 4, page 2</a>.</p>"""
    pages["upgrades"]["sub"] = (
        "Document 12 declares one Audi aero item; Document 43 lists approved Parc Fermé parts changes."
    )
    upgrades_pending = content_generic.pending(
        "FIA car presentation submissions for this round", "on the Friday of the race week"
    )
    if upgrades_pending not in pages["upgrades"]["body"]:
        raise ValueError("Could not locate Qatar's pending FIA upgrade-submission copy")
    pages["upgrades"]["body"] = pages["upgrades"]["body"].replace(
        upgrades_pending,
        render_submissions(
            UPGRADE_SUBMISSIONS,
            source_url=FIA_QATAR_CAR_PRESENTATION,
            asset_prefix=FIA_QATAR_CAR_PRESENTATION_ASSET,
            document="FIA Document 12",
            event="Qatar Grand Prix",
            issued="27 November 2026",
        ),
        1,
    )
    pages["upgrades"]["body"] += (
        '<h2 class="sec">McLaren Saturday floor report</h2>' + mclaren_floor_report
    )
    pages["upgrades"]["body"] += car_display
    parc_ferme_changes = f"""<h2 class="sec">Parc Fermé parts report — FIA Document 43</h2>
<p>Issued on 29 November 2026 at 16:50 local, this Technical Delegate's report
lists parts replaced during Parc Fermé on 28–29 November. Its final note says
the listed parts were replaced with the Technical Delegate's approval after
written team requests under Article B3.5.4 of the 2026 Formula One Sporting
Regulations. These are approved parts changes, not declared aerodynamic
upgrades or evidence of performance gains; the report is not a nil-return
statement for teams absent from its list.</p>
<div class="table-wrap"><table class="data compact">
<thead><tr><th>Team</th><th>Car</th><th>Parts listed</th></tr></thead><tbody>
<tr><td>McLaren Mercedes</td><td>81</td><td>RHS front brake-duct drum infill; RHS EXH primary (new #4)</td></tr>
<tr><td>McLaren Mercedes</td><td>01</td><td>PU harness guide</td></tr>
<tr><td>Mercedes</td><td>63</td><td>LHS front inner brake-duct drum</td></tr>
<tr><td>Ferrari</td><td>16</td><td>Headrest pads</td></tr>
<tr><td>Atlassian Williams Mercedes</td><td>23</td><td>LHS rear brake-duct datum frame</td></tr>
<tr><td>Racing Bulls RB Ford</td><td>30</td><td>Upper radiator-duct fasteners</td></tr>
<tr><td>Haas Ferrari</td><td>51</td><td>LHS rear-view mirror lens</td></tr>
<tr><td>Audi</td><td>27</td><td>Chassis puck; LHS front brake-duct internals; RHS T-tray Seeger ring</td></tr>
<tr><td>Audi</td><td>05</td><td>LHS and RHS rear brake-duct drums</td></tr>
<tr><td>Alpine Mercedes</td><td>10</td><td>Chassis buffer panel</td></tr>
<tr><td>Cadillac Ferrari</td><td>11</td><td>RHS diffuser flick; RHS front upright and axle assembly</td></tr>
<tr><td>Cadillac Ferrari</td><td>77</td><td>BBW unit</td></tr>
</tbody></table></div>
<p><a href="{FIA_QATAR_DOC43}#page=1">Original FIA Document 43, page 1</a> ·
<a href="{FIA_QATAR_DOC43}#page=2">page 2</a>.</p>"""
    pages["upgrades"]["body"] += parc_ferme_changes
    parc_ferme_note = f"""<p><strong>FIA Document 43:</strong> the Technical
Delegate listed approved parts replacements during Parc Fermé after written
team requests under Article B3.5.4. This is separate from the declared upgrade
submissions and is not evidence of performance gains. The full car-by-car list
and original PDF are on the <a href="upgrades.html">Upgrades page</a>:
<a href="{FIA_QATAR_DOC43}">FIA Document 43</a>.</p>"""
    pages["schedule"]["body"] += f"""
<p>The FIA's Document 4 confirms the Friday car-display window is 15:00–16:00
local (14:00–15:00 Tallinn) and requires each team's display car at its pit-stop
position. It is a presentation procedure, not an upgrade submission.
<a href="{FIA_QATAR_CAR_DISPLAY}#page=2">FIA Document 4, page 2</a>.</p>"""
    pages["schedule"]["body"] += f"""
<p><strong>FIA entry list, Document 11:</strong> it lists 22 race drivers and
separately names Jak Crawford as eligible for FP1 under regulations B1.7.3 and
B1.7.4. Crawford drove Fernando Alonso's car in FP1, and Alonso returned for
FP2; this was a practice substitution, not an additional race entry.
<a href="{FIA_QATAR_ENTRY_LIST}#page=2">Official entry list, page 2</a> ·
<a href="{QATAR_FP1_ANNOUNCEMENT}">Aston Martin confirmation</a>.</p>"""
    curfew_report = f"""<h2 class="sec">FIA curfew report — Document 10</h2>
<p>Issued to the stewards on 27 November, the Technical Delegate's report says
BWT Alpine Formula One Team personnel associated with car operation were inside
the circuit during a 13-hour curfew period from 22:30 on Wednesday 25 November
to 11:30 on Thursday 26 November. The period was 42 to 29 hours before the
scheduled start of P1. This was Alpine's second of six permitted individual
exceptions for the 2026 season, so the report says no action should be taken;
it records no driver penalty.
<a href="{FIA_QATAR_CURFEW}">Original FIA Document 10</a>.</p>"""
    pages["schedule"]["body"] += curfew_report
    pages["notes"]["body"] = curfew_report + pages["notes"]["body"]
    latest_curfew_report = f"""<h2 class="sec">FIA curfew report — Document 27</h2>
<p>Issued to the Stewards on 28 November, the Technical Delegate's report says
car-operating personnel from McLaren Mastercard and Oracle Red Bull Racing were
inside the circuit during a 13-hour-17-minute curfew period. The report calls
this the third of four permitted individual exceptions for the two teams during
the 2026 season and says no action should be taken; it records no driver
penalty. The report's stated time offsets do not align with its printed clock
times, so those offsets are not repeated here.
<a href="{FIA_QATAR_CURFEW_27}#page=1">Original FIA Document 27, page 1</a>.</p>"""
    post_qualifying_procedure = f"""<h2 class="sec">FIA post-qualifying procedure — Document 26</h2>
<p>After qualifying, the fastest three drivers return to the pit lane, are
weighed fully attired, then complete the live interviews, Parc Fermé photo
opportunities, FIA press conference and TV pen. Other drivers must also report
to the FIA scales immediately after returning to the garage from their final
qualifying session; the top ten are weighed as soon as they leave their cars.
Drivers eliminated in Q1 or Q2 and those classified fourth to tenth in Q3 must
also attend the TV pen immediately after weighing. The attached diagram shows
the qualifying Parc Fermé layout.
<a href="{FIA_QATAR_POST_QUALIFYING}#page=2">Procedure, page 2</a> ·
<a href="{FIA_QATAR_POST_QUALIFYING}#page=4">Parc Fermé diagram, page 4</a>.</p>"""
    pages["schedule"]["body"] += latest_curfew_report
    pages["schedule"]["body"] += post_qualifying_procedure
    pages["notes"]["body"] = (
        post_qualifying_procedure
        + latest_curfew_report
        + pages["notes"]["body"]
    )
    pages["penalties"]["body"] += latest_curfew_report
    hadjar_summons = f"""<p><strong>FIA Document 15:</strong> the Stewards summoned
the Red Bull team representative after an alleged unsafe situation involving
team personnel in the pit lane at 16:45 local during Practice 1. The report time
was 18:15 local. This is an allegation, not a finding or driver penalty.
<a href="{FIA_QATAR_HADJAR_SUMMONS}">Original summons</a>.</p>"""
    stroll_decision = f"""<p><strong>FIA Document 48, Race:</strong> after the
Document 45 hearing, the Stewards found Car 18 began to leave its pit box while
the jack was still in place, breaching Article 12.2.1.h. Aston Martin Aramco F1
Team was fined €30,000, with €20,000 suspended for 12 months subject to no
further breach of that Article. This is a team fine, not a driver grid penalty.
The team representative attributed the release to a right-rear wheel-gun
malfunction; that explanation is the team's account in the decision.
<a href="{FIA_QATAR_STROLL_DECISION}#page=1">Document 48, page 1</a> ·
<a href="{FIA_QATAR_STROLL_SUMMONS}#page=1">Document 45 summons, page 1</a>.</p>"""
    fp1_summary = f"""<p><strong>Practice 1:</strong> Kimi Antonelli set the
fastest time at 1:23.217, 0.507 seconds ahead of George Russell; Isack Hadjar
was third, 0.661 seconds back. The official FIA classification matches the
Formula1.com results.
<a href="{QATAR_FP1_RESULTS}">Formula1.com classification</a> ·
<a href="{FIA_QATAR_FP1_CLASSIFICATION}#page=2">FIA Document 16, page 2</a>.</p>"""
    fp2_summary = f"""<p><strong>Practice 2:</strong> Kimi Antonelli led in
1:23.077, 0.127 seconds ahead of George Russell; Lando Norris was third at
+0.445s. The FIA Document 21 table matches Formula1.com's 22-driver
classification. Two red flags interrupted the session, which was extended by
13 minutes. Lewis Hamilton stopped after reporting lost power; no cause is
established here.
<a href="{QATAR_FP2_RESULTS}">Formula1.com classification</a> ·
<a href="{QATAR_FP2_REPORT}">Formula1.com FP2 report</a> ·
<a href="{FIA_QATAR_FP2_CLASSIFICATION}#page=2">FIA Document 21, page 2</a>.</p>"""
    fp3_summary = f"""<p><strong>Practice 3:</strong> Kimi Antonelli completed
the fastest-time sweep with 1:22.400, 0.249 seconds ahead of George Russell;
Max Verstappen was third at +0.510s. Russell ran wide at Turn 5 and asked the
team to check the floor; the report does not establish damage. This remains a
practice-session result; the later qualifying classification is linked below.
<a href="{QATAR_FP3_RESULTS}">Formula1.com classification</a> ·
<a href="{QATAR_FP3_REPORT}">Formula1.com FP3 report</a> ·
<a href="{FIA_QATAR_FP3_CLASSIFICATION}#page=2">FIA Document 28, page 2</a>.</p>"""
    qualifying_summary = f"""<p><strong>Qualifying:</strong> FIA Document 38's
final classification matches Formula1.com's 22-driver result. George Russell
set 1:21.695, 0.128 seconds ahead of Kimi Antonelli; Lando Norris was third at
+0.480s. FIA Document 39's provisional grid places Camara P18 after his
three-place penalty and Perez P22 after his separate five-place carry-over.
FIA Document 44's final grid confirms both sanctions; all 22 penalty-adjusted
positions match Formula1.com's official Starting Grid. Documents 31 and 32 summoned both
drivers over the same incident; Document 36 records the decision. A separate
Document 35 review of Gasly and Colapinto's Q1 Safety Car-line times concluded
with no further action.
<a href="{QATAR_QUALIFYING_RESULTS}">Formula1.com classification</a> ·
<a href="{QATAR_STARTING_GRID}">Formula1.com official Starting Grid</a> ·
<a href="{QATAR_QUALIFYING_REPORT}">Formula1.com qualifying report</a> ·
<a href="{FIA_QATAR_FINAL_QUALIFYING_CLASSIFICATION}#page=2">FIA Document 38, page 2</a> ·
<a href="{FIA_QATAR_PROVISIONAL_STARTING_GRID}#page=2">FIA Document 39, page 2</a> ·
<a href="{FIA_QATAR_FINAL_STARTING_GRID}#page=2">FIA Document 44, final grid, page 2</a> ·
<a href="{FIA_QATAR_QUALIFYING_DELETED_LAP_TIMES}#page=2">FIA Document 34, page 2</a>.</p>"""
    fp2_procedure = f"""<p><strong>After FP2:</strong> FIA Document 22 moved
the Drivers' Meeting to 22:43 local on Friday; cars used in FP2 were due
covered and ready for FIA seals by 00:13 Saturday, with Restricted Period
Three beginning at 01:13 Saturday. Document 23 sets a 1:41.0 maximum between
the Safety Car lines for qualifying and race-reconnaissance laps as specified.
<a href="{FIA_QATAR_DOC22}">FIA Document 22</a> ·
<a href="{FIA_QATAR_DOC23}">FIA Document 23</a>.</p>"""
    scrutineering_report = f"""<p><strong>FIA Technical Delegate reports,
Documents 25 and 37:</strong> Document 25 covers FP1/FP2 checks, including
tyre starting pressures and power-unit, fuel-flow and control-system items;
the listed items were found compliant with the 2026 Technical Regulations.
Car 12 was weighed after FP2, but the report gives no mass or separate finding
about that weighing. Document 37 covers P3 and qualifying checks, including tyre
pressures, fuel/energy flow and control systems, and says all listed items
complied with the 2026 FIA Formula One Technical Regulations. It publishes no
pressure measurements or car weights and records no non-compliance finding.
Its FIA Standard ECU system-version table is an inventory, not a PU element
change or performance claim.
<a href="{FIA_QATAR_FP1_FP2_SCRUTINEERING}#page=1">Document 25, page 1</a> ·
<a href="{FIA_QATAR_FP1_FP2_SCRUTINEERING}#page=4">page 4</a> ·
<a href="{FIA_QATAR_P3_QUALIFYING_SCRUTINEERING}#page=1">Document 37, page 1</a> ·
<a href="{FIA_QATAR_P3_QUALIFYING_SCRUTINEERING}#page=4">page 4</a>.</p>
<p><strong>FIA Document 49, race scrutineering:</strong> The Technical
Delegate's post-race report covers checks including floor and plank wear,
fuel, energy and power-unit systems. It says all car weights and items checked
complied with the 2026 FIA Formula One Technical Regulations. Car 27 had
enough fuel for a 0.7-litre sample plus the fuel needed to return to the pits,
and its minimum 770 kg weight was respected throughout the race. These are
compliance findings, not a reported defect or power-unit change.
<a href="{FIA_QATAR_RACE_SCRUTINEERING}#page=1">Document 49, page 1</a> ·
<a href="{FIA_QATAR_RACE_SCRUTINEERING}#page=2">page 2</a> ·
<a href="{FIA_QATAR_RACE_SCRUTINEERING}#page=5">page 5</a>.</p>"""
    ecu_version_table = f"""<h3>FIA Standard ECU system versions</h3>
<p>Document 37 lists the versions used during qualifying. These identifiers
describe standard ECU software, not power-unit element counts.</p>
<div class="table-wrap"><table class="data compact">
<thead><tr><th>Team</th><th>FIA Standard ECU system version</th></tr></thead>
<tbody>
<tr><td>McLaren Mastercard F1 Team</td><td>SR1844</td></tr>
<tr><td>Mercedes-AMG PETRONAS Formula One Team</td><td>SR1844</td></tr>
<tr><td>Oracle Red Bull Racing</td><td>SR1843</td></tr>
<tr><td>Scuderia Ferrari HP</td><td>SR1843</td></tr>
<tr><td>Atlassian Williams Racing</td><td>SR1844</td></tr>
<tr><td>VISA Cash App Racing Bulls Formula One Team</td><td>SR1844</td></tr>
<tr><td>Aston Martin Aramco Formula One Team</td><td>SR1843</td></tr>
<tr><td>TGR Haas F1 Team</td><td>SR1843</td></tr>
<tr><td>Audi Revolut F1 Team</td><td>SR1843</td></tr>
<tr><td>BWT Alpine Formula One Team</td><td>SR1844</td></tr>
<tr><td>Cadillac Formula 1 Team</td><td>SR1843</td></tr>
</tbody></table></div>
<p><a href="{FIA_QATAR_P3_QUALIFYING_SCRUTINEERING}#page=4">
FIA Document 37, page 4</a>.</p>"""
    alonso_fp2 = f"""<p><strong>Fernando Alonso returned for FP2:</strong>
Formula1.com reports that he missed Thursday media day while recovering from
a virus, then handed his Aston Martin to Jak Crawford for FP1 before driving
in FP2. Crawford's practice outing did not change the race entry.
<a href="{QATAR_FP2_REPORT}">Formula1.com FP2 report</a> ·
<a href="{FIA_QATAR_ENTRY_LIST}#page=2">FIA entry list, page 2</a>.</p>"""
    hamilton_fp2 = f"""<p><strong>FP2 incident (cause unconfirmed):</strong>
Lewis Hamilton stopped off track after reporting a loss of power, prompting a
Virtual Safety Car. The official session report does not establish a cause;
do not label this a confirmed power-unit failure.
<a href="{QATAR_FP2_REPORT}">Formula1.com FP2 report</a>.</p>"""
    pages["overview"]["body"] += fp1_summary
    pages["overview"]["body"] += fp2_summary
    pages["overview"]["body"] += fp3_summary
    pages["overview"]["body"] += qualifying_summary
    strategy_briefing = f"""<p><strong>Qatar tyre strategy:</strong>
Pirelli's post-qualifying report says its strongest simulation on paper uses
two C1 Hard stints and one C2 Medium, without specifying their order or lap
windows. Its complete possible-strategies graphic, reproduced by Coffee
Corner Motorsport, shows C2–C1–C1 (stops L15–21/L34–40), C2–C1–C2
(L16–22/L36–42), and C3–C1–C2 (L10–16/L30–36). The article separately
discusses a lap-3 first stop under a Safety Car scenario; that is not a
window printed on the graphic. The current 22-driver race-sets chart has
also been visually reviewed and transcribed against its image hash. These
are pre-race projections, not observed race stints.
<a href="{QATAR_PIRELLI_QUALIFYING_STRATEGY}">Pirelli Saturday report</a> ·
<a href="{QATAR_TYRE_RACE_AVAILABILITY}">Coffee Corner Motorsport, 29 November</a> ·
<a href="{QATAR_RACE_STRATEGY_IMAGE}">Pirelli strategy graphic</a>.</p>"""
    pages["overview"]["body"] = strategy_briefing + pages["overview"]["body"]
    pages["notes"]["body"] = (
        strategy_briefing + qualifying_summary + fia_decisions_summary
        + hadjar_summons + stroll_decision + fp3_summary + fp2_summary + fp1_summary
        + fp2_procedure + qatar_sc_time_note + alonso_fp2 + hamilton_fp2
        + pages["notes"]["body"]
    )
    pages["powerunit"]["body"] += scrutineering_report + ecu_version_table
    pages["notes"]["body"] = scrutineering_report + pages["notes"]["body"]
    pages["notes"]["body"] = car_display + pages["notes"]["body"]
    pages["notes"]["body"] = upgrade_summary + pages["notes"]["body"]
    pages["notes"]["body"] = parc_ferme_note + pages["notes"]["body"]
    session_notes_pending = content_generic.pending(
        "Session-by-session commentary notes", "as the weekend runs", "bi-mic"
    )
    if session_notes_pending not in pages["notes"]["body"]:
        raise ValueError("Could not locate Qatar's generic session-notes placeholder")
    pages["notes"]["body"] = pages["notes"]["body"].replace(
        session_notes_pending, "", 1
    )
    pages["overview"]["body"] += upgrade_summary
    pages["overview"]["body"] += card(
        "Both 2026 championships are settled",
        f"""<p>Kimi Antonelli clinched the Drivers' Championship with third
place in Mexico City on 1 November. Mercedes secured the Constructors' title
in São Paulo on 8 November. Qatar can affect the remaining positions, but
neither championship is still open.
<a href="https://www.formula1.com/en/latest/article/antonelli-crowned-youngest-ever-f1-champion-as-verstappen-wins-eventful-mexico-git-grand-prix.xpMMeef0KmRURs9IDs3LH">Formula1.com on Antonelli's title</a> ·
<a href="https://www.formula1.com/en/latest/article/norris-beats-verstappen-in-wet-sao-paulo-gp-thriller-as-mercedes-win-constructors-championship.7JN7MXLZf5lk5l0C3gfKGI">Formula1.com on Mercedes' title</a>.</p>""",
        "bi-trophy",
        "accent",
    )
    pages["schedule"]["body"] += fp2_procedure
    pages["schedule"]["body"] += qatar_sc_time_note
    pages["rookies"]["body"] += alonso_fp2
    pages["teams"]["body"] += alonso_fp2
    pages["reliability"] = dict(
        kicker="Practice 2",
        title="Reliability & Pit Stops",
        sub="Session incidents are separated from race retirements and confirmed failures.",
        body=hamilton_fp2 + f1lib.auto_reliability(ctx),
    )
    post_race_checks = f"""<h2 class="sec">FIA post-race technical inspection — Document 4</h2>
<p>The FIA's 3 December report says cars 27 and 05 were randomly chosen for
extensive checks of pit-stop equipment and associated control systems; all
inspected components were found compliant with the 2026 Technical Regulations.
The report describes them as selected among the top ten cars, but FIA Document 50
places car 27 12th and car 05 10th in the final classification. That sampling
description conflicts with the official classification and remains unresolved;
this technical report does not itself issue a penalty.
<a href="{FIA_QATAR_POST_RACE_CHECKS}">FIA Abu Dhabi Document 4: Qatar post-race checks</a> ·
<a href="{FIA_QATAR_FINAL_RACE_CLASSIFICATION}#page=2">FIA Qatar Document 50: final classification</a> ·
<a href="{QATAR_RACE_RESULT}">Formula1.com Qatar Race Result</a>.</p>"""
    for page in ("reliability", "notes"):
        pages[page]["body"] = post_race_checks + pages[page]["body"]
    pages["moments"]["body"] = pages["moments"]["body"].replace(
        content_generic.pending(
            "A curated moments list for this venue",
            "in the official preview material for the round", "bi-stars",
        ),
        card(
            "2025: a Safety Car reshapes the title fight",
            f"""<p>With a 25-lap maximum tyre stint imposed for the 2025 race,
Verstappen pitted under the early Safety Car while both McLarens stayed out.
He won ahead of Piastri and Sainz; Norris finished fourth, taking a 12-point
lead over Verstappen into the finale. That 25-lap cap was specific to 2025;
Pirelli announced a separate 27-lap limit for each set in 2026.
<a href="{QATAR_2025_RACE}">Formula1.com race report</a> ·
<a href="{PIRELLI_TYRE_LIMIT}">2026 Pirelli limit announcement</a>.</p>""",
            "bi-stars", "accent",
        ),
    )
    race_day_procedure = f"""<h2 class="sec">FIA pre-race procedure</h2>
<p>Ahead of the 29 November 19:00 Lusail start (18:00 Tallinn), the FIA
Pre-Race Procedure set the National Anthem timetable: drivers were to move to
position at 18:40 local (17:40 Tallinn), be in place by 18:42 (17:42 Tallinn),
and begin the anthem at 18:44 (17:44 Tallinn). Non-compliance would be reported
to the Stewards.
<a href="{FIA_QATAR_PRE_RACE_PROCEDURE}#page=2">FIA pre-race procedure, page 2</a> ·
<a href="{FIA_QATAR_PRE_RACE_PROCEDURE}#page=3">National Anthem diagram, page 3</a>.</p>"""
    race_deleted_lap_times = f"""<p><strong>FIA Document 47 — Race deleted lap times:</strong>
The Stewards' table lists 14 lap-time deletions, including one entry marked
PIT, for cars that did not use the track at Turns 4, 5, 10, 13, 14 and 15.
The decision deletes the listed lap times under Article 12.4.1.e; it records
no grid or points penalty.
<a href="{FIA_QATAR_RACE_DELETED_LAP_TIMES}#page=2">Document 47, table, page 2</a> ·
<a href="{FIA_QATAR_RACE_DELETED_LAP_TIMES}#page=3">decision, page 3</a>.</p>"""
    post_race_procedure = f"""<h2 class="sec">FIA post-race interviews and podium</h2>
<p>After the finish, the top three return to the Pit Lane and are weighed fully
attired before their interviews in Parc Fermé; they then go to the cool-down
room and podium. Drivers fourth and beyond proceed to the TV pen after weighing.
The FIA's procedure describes media and ceremony logistics, not a classification
or sporting penalty.
<a href="{FIA_QATAR_POST_RACE_PROCEDURE}#page=2">FIA post-race procedure, page 2</a> ·
<a href="{FIA_QATAR_POST_RACE_PROCEDURE}#page=4">Parc Fermé and podium diagram, page 4</a>.</p>"""
    pages["schedule"]["body"] += race_day_procedure
    pages["notes"]["body"] = (
        race_day_procedure + post_race_procedure + pages["notes"]["body"]
    )
    pages["penalties"]["body"] = race_deleted_lap_times + pages["penalties"]["body"]
    pages["notes"]["body"] = race_deleted_lap_times + pages["notes"]["body"]
    race_result = next(
        (block for block in ctx.get("results", []) if block.get("label") == "Race"),
        None,
    )
    if race_result:
        headers = [
            str(header).strip().casefold()
            for header in race_result.get("headers", [])
        ]
        position_column = next(
            (i for i, header in enumerate(headers) if header.rstrip(".") == "pos"),
            None,
        )
        driver_column = next(
            (i for i, header in enumerate(headers) if "driver" in header),
            None,
        )
        podium = []
        if position_column is not None and driver_column is not None:
            for row in race_result.get("rows", []):
                if max(position_column, driver_column) >= len(row):
                    continue
                try:
                    position = int(row[position_column])
                except (TypeError, ValueError):
                    continue
                if position in (1, 2, 3):
                    podium.append((position, str(row[driver_column])))
        podium.sort()
        if [position for position, _driver in podium] == [1, 2, 3]:
            podium_html = "".join(
                f"<li>{html.escape(driver)}</li>" for _position, driver in podium
            )
            race_result_summary = card(
                "Qatar Race: final classification",
                f"""<p>FIA Document 50's Final Race Classification confirms:</p>
<ol>{podium_html}</ol>
<p><a href="{QATAR_RACE_RESULT}">Formula1.com Race Result</a> ·
<a href="{FIA_QATAR_FINAL_RACE_CLASSIFICATION}#page=2">
FIA Document 50, page 2</a> ·
<a href="{FIA_QATAR_PROVISIONAL_RACE_CLASSIFICATION}#page=2">
earlier provisional Document 46</a>.</p>
<p>FIA Document 51's visually checked championship-points table agrees with
Formula1.com's current standings after Qatar: Antonelli 427, Verstappen 316
and Russell 282; Mercedes 709, Ferrari 531, Red Bull and McLaren 456 each.
<a href="{FIA_QATAR_CHAMPIONSHIP_POINTS}#page=2">FIA Document 51, driver points</a> ·
<a href="{FIA_QATAR_CHAMPIONSHIP_POINTS}#page=3">constructor points</a> ·
<a href="https://www.formula1.com/en/results/2026/drivers">official drivers' standings</a> ·
<a href="https://www.formula1.com/en/results/2026/team">official teams' standings</a>.</p>
<p><strong>Opening-lap incident:</strong> Formula1.com reports that contact between
Liam Lawson and Arvid Lindblad sent Lindblad into the gravel; he retired after
12 laps with damage, and the Stewards took no further action.
<a href="{QATAR_RACING_BULLS_CONTACT}">Race incident report</a>.</p>
<p><strong>Pirelli's race review:</strong> no Soft was used; every driver who
finished made two stops, and the six stints at the 27-lap cap were all C1 Hard.
The podium's first stops were on lap 11 under VSC. Antonelli and Russell later
used a second C1 set, while Piastri finished on C2.
<a href="{QATAR_PIRELLI_RACE_REPORT}">Pirelli's 29 November race report</a>.</p>""",
                "bi-flag-checkered",
                "accent",
            )
            race_result_summary += f"""<p><strong>Start-tyre cross-check:</strong>
Pirelli's report says 18 C2 Medium starters, but its full 22-row pit-stop
graphic shows 20 first stints on C2. Formula1.com's race report identifies
Colapinto and Perez as the only C1 Hard starters, supporting 20 Medium and two
Hard starts; the discrepancy is in Pirelli's written count.
<a href="{QATAR_PIRELLI_RACE_PIT_STOPS_IMAGE}">Pirelli pit-stop graphic</a> ·
<a href="{QATAR_F1_RACE_REPORT}">Formula1.com race report</a>.</p>"""
            contact_review = card(
                "Stewards: no further action on Lawson–Lindblad contact",
                f"""<p>Formula1.com reports that the Stewards reviewed the opening-lap
contact between Liam Lawson and Arvid Lindblad and took no further action.
Lindblad retired after 12 laps with damage sustained in the contact.
<a href="{QATAR_RACING_BULLS_CONTACT}">Formula1.com incident report, 29 November</a>.</p>""",
                "bi-flag",
                "accent",
            )
            observed_strategy = card(
                "Qatar Race: observed tyre strategy",
                f"""<p>Pirelli reports that no Softs were used; every driver who
reached the chequered flag made two stops, and the six stints that reached the
27-lap limit were all on the C1 Hard. All three podium finishers made their
first stop on lap 11 under the Virtual Safety Car. Antonelli and Russell then
used a second C1 set, while Piastri finished on C2; Pirelli says its fastest
strategy was based on two Hard sets. Its race review says graining remained,
particularly on the front-left, but affected the tyres less than on Friday;
track evolution, set-up and tyre management kept degradation within manageable
levels. These are observed race details, distinct from the pre-race strategy
windows below. Pirelli's full race graphics show compound stints and pit-in
laps; they do not provide measured per-driver tyre wear or a remaining-set
inventory.
<a href="{QATAR_PIRELLI_RACE_REPORT}">Pirelli's 29 November race report</a>.</p>""",
                "bi-stopwatch",
                "accent",
            )
            observed_strategy_graphics = f"""<h2 class="sec">Pirelli's race-day tyre data</h2>
<figure class="circuit-fig">
<img class="circuit-img tyre-preview-img" src="../assets/{QATAR_PIRELLI_RACE_STINTS_ASSET}"
alt="Pirelli's full Qatar race graphic showing the longest tyre stints and aggregate C1 Hard and C2 Medium use."
loading="lazy" onclick="zoomImg(this)">
<figcaption>Complete, uncropped Pirelli race graphic. It shows the longest C1 Hard
stint as 27 laps and the longest C2 Medium stint as 26 laps, alongside total
compound-lap figures. This is race-use data, not a degradation measurement or
remaining-set chart. Copyright Pirelli 2026; the original states rights free
for media use.
<a href="../assets/{QATAR_PIRELLI_RACE_STINTS_ASSET}">Full-resolution image</a> ·
<a href="{QATAR_PIRELLI_RACE_STINTS_IMAGE}">Published original graphic</a> ·
<a href="{QATAR_PIRELLI_RACE_REPORT}">Pirelli race report</a>.</figcaption>
</figure>
<figure class="circuit-fig">
<img class="circuit-img tyre-preview-img" src="../assets/{QATAR_PIRELLI_RACE_PIT_STOPS_ASSET}"
alt="Pirelli's full Qatar pit-stop graphic showing each driver's tyre-compound sequence and pit-in laps."
loading="lazy" onclick="zoomImg(this)">
<figcaption>Complete, uncropped Pirelli pit-stop graphic showing the compound
sequence and pit-in lap markers for each listed driver; Pirelli reports 41
stops in total. It records race strategy, not tyre wear or remaining sets.
Copyright Pirelli 2026; the original states rights free for media use.
<a href="../assets/{QATAR_PIRELLI_RACE_PIT_STOPS_ASSET}">Full-resolution image</a> ·
<a href="{QATAR_PIRELLI_RACE_PIT_STOPS_IMAGE}">Published original graphic</a> ·
<a href="{QATAR_PIRELLI_RACE_REPORT}">Pirelli race report</a>.</figcaption>
</figure>"""
            observed_strategy_graphics += f"""<p><strong>Source discrepancy:</strong>
Pirelli's report says 18 drivers started on C2 Medium, while its 22-row
pit-stop graphic shows 20 first stints on C2. Formula1.com's race report says
Colapinto and Perez were the only C1 Hard starters, consistent with 20 Medium
and two Hard starts among the 22 drivers. The graphic and official report agree;
Pirelli's written Medium count is the outlier.
<a href="{QATAR_PIRELLI_RACE_REPORT}">Pirelli report</a> ·
<a href="{QATAR_PIRELLI_RACE_PIT_STOPS_IMAGE}">Pirelli pit-stop graphic</a> ·
<a href="{QATAR_F1_RACE_REPORT}">Formula1.com race report</a> ·
<a href="{QATAR_RACE_RESULT}">official classification</a>.</p>"""
            pages["overview"]["body"] = race_result_summary + pages["overview"]["body"]
            pages["notes"]["body"] = race_result_summary + pages["notes"]["body"]
            pages["tyres"]["body"] = (
                observed_strategy + observed_strategy_graphics + pages["tyres"]["body"]
            )
            pages["penalties"]["body"] = contact_review + pages["penalties"]["body"]
    return pages
