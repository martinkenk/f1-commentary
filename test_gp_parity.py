"""Offline content parity checks: verified event evidence, not borrowed GP facts."""
import hashlib
import json
from pathlib import Path
import re
import unittest
from unittest.mock import mock_open, patch

import build
import content_azerbaijan
import content_bahrain
import content_brazil
import content_abu_dhabi
import content_generic
import content_las_vegas
import content_italy
import content_mexico
import content_qatar
import content_singapore
import content_spain
import f1lib


class GPParityTests(unittest.TestCase):
    def setUp(self):
        self.contexts = {
            ctx["dir"]: ctx for ctx in build.season_gps()
            if ctx["dir"] in (
                "italy", "spain", "bahrain", "singapore", "brazil", "mexico",
                "las-vegas",
            )
        }
        for slug, ctx in self.contexts.items():
            ctx.update(status="past", results=[], extra={}, weather={}, weather_ok=False)
        self.env = {
            "schedule_rows": lambda: "SCHEDULE_ROWS",
            "weather_cards": lambda: "WEATHER_CARDS",
            "weather": {}, "weather_ok": False,
        }

    def test_tsunoda_appeal_and_qatar_tyre_review_are_current(self):
        italy = content_italy.build_pages(self.contexts["italy"], self.env)
        penalties = " ".join(italy["penalties"]["body"].split())
        self.assertIn("dismissed it on the merits and upheld Document 69", penalties)
        self.assertIn("full decision will follow", penalties)
        self.assertIn(content_italy.FIA_TSUNODA_APPEAL_URL, penalties)
        self.assertNotIn("tracked here as a pending follow-up", penalties)
        self.assertNotIn("incorrect grid positioning caused an aborted", content_italy._race_review())

        qatar = next(ctx for ctx in build.season_gps() if ctx["dir"] == "qatar")
        qatar.update(status="live", results=[], extra={}, weather={}, weather_ok=False)
        pages = content_qatar.build_pages(qatar, self.env)
        notes = " ".join(pages["notes"]["body"].split())
        tyres = " ".join(pages["tyres"]["body"].split())
        overview = " ".join(pages["overview"]["body"].split())
        self.assertIn("Both 2026 championships are settled", overview)
        self.assertIn(content_las_vegas.ANTONELLI_TITLE_URL, overview)
        self.assertIn(content_las_vegas.MERCEDES_TITLE_URL, overview)
        self.assertIn(content_italy.FIA_TSUNODA_APPEAL_URL, notes)
        self.assertIn("not a Qatar penalty", notes)
        self.assertIn(content_qatar.QATAR_TYRE_REVIEW_UPDATE, tyres)
        self.assertIn(
            "no structural issue requiring changes to prescribed pressures or the 27-lap maximum",
            tyres,
        )
        self.assertIn(content_qatar.QATAR_PIRELLI_QUALIFYING_STRATEGY, tyres)
        self.assertIn(content_qatar.QATAR_TYRE_RACE_AVAILABILITY, tyres)
        self.assertIn("all 22 drivers", tyres)
        self.assertIn("new/used C1, C2 and C3 categories", tyres)
        self.assertIn("image-bound six-cell counts have been visually reviewed", tyres)
        self.assertIn("C2 Medium to C1 Hard to C1 Hard", tyres)
        self.assertIn("laps 10–16 and 30–36", tyres)
        self.assertIn(content_qatar.QATAR_RACE_STRATEGY_IMAGE, tyres)
        self.assertNotIn("Câmara is shown 15th", tyres)
        self.assertNotIn("another evaluation after Saturday", tyres)
        self.assertNotIn("Pirelli is still inspecting the returned tyres", tyres)
        schedule = " ".join(pages["schedule"]["body"].split())
        self.assertIn("Crawford drove Fernando Alonso's car in FP1", schedule)
        self.assertNotIn("confirmed he will drive Fernando Alonso's car", schedule)

    def test_qatar_carryover_is_removed_after_race_classification(self):
        qatar = next(ctx for ctx in build.season_gps() if ctx["dir"] == "qatar")
        qatar.update(
            status="live",
            results=[{
                "label": "Race",
                "headers": [
                    "Pos.", "No.", "Driver", "Team", "Laps", "Time / Retired", "Pts."
                ],
                "rows": [[
                    "1", "12", "Kimi Antonelli ANT", "Mercedes", "57",
                    "1:23:58.209", "25",
                ]],
            }],
            extra={}, weather={}, weather_ok=False,
        )
        pages = content_qatar.build_pages(qatar, self.env)
        for slug in ("overview", "notes", "schedule"):
            self.assertNotIn("Verified Las Vegas carry-over", pages[slug]["body"])
            self.assertNotIn("expected to be Qatar", pages[slug]["body"])
        for slug in ("overview", "teams", "notes"):
            self.assertIn("Perez started 22nd in Qatar", pages[slug]["body"])
            self.assertNotIn("Perez carries a five-place grid drop", pages[slug]["body"])
        self.assertEqual(pages["penalties"]["kicker"], "Served carry-over sanction")
        self.assertIn("started 22nd", pages["penalties"]["sub"])
        self.assertNotIn("expected to be Qatar", pages["penalties"]["body"])

        qatar.update(status="past", results=[])
        post_race_pages = content_qatar.build_pages(qatar, self.env)
        for slug in ("overview", "notes", "schedule"):
            self.assertNotIn("Verified Las Vegas carry-over", post_race_pages[slug]["body"])

        qatar.update(status="future", results=[])
        pre_race_pages = content_qatar.build_pages(qatar, self.env)
        for slug in ("overview", "notes", "schedule"):
            self.assertIn("Verified Las Vegas carry-over", pre_race_pages[slug]["body"])
        self.assertEqual(
            pre_race_pages["penalties"]["kicker"], "Confirmed carry-over sanction"
        )
        self.assertIn(
            "applies a five-place grid drop", pre_race_pages["penalties"]["sub"]
        )

    def test_las_vegas_mclaren_update_is_not_mislabeled_as_an_fia_filing(self):
        ctx = dict(self.contexts["las-vegas"], status="future")
        self.assertIs(build.BESPOKE["las-vegas"], content_las_vegas.build_pages)
        pages = content_las_vegas.build_pages(ctx, self.env)
        for slug in ("teams", "upgrades", "notes"):
            self.assertIn(content_las_vegas.MCLAREN_VEGAS_URL, pages[slug]["body"])
        for slug in ("rookies", "teams", "notes"):
            self.assertIn(content_las_vegas.HAAS_LINEUP_URL, pages[slug]["body"])
            self.assertIn("Rafael Camara", pages[slug]["body"])
        self.assertNotIn(
            "Team-by-team weekend storylines: awaiting", pages["teams"]["body"]
        )
        self.assertNotIn(
            "FIA car presentation submissions for this round: awaiting",
            pages["upgrades"]["body"],
        )
        self.assertIn("not an FIA filing", pages["upgrades"]["body"])
        self.assertEqual(len(content_las_vegas.UPGRADE_SUBMISSIONS), 11)
        self.assertIn(content_las_vegas.FIA_UPGRADES, pages["upgrades"]["body"])
        for source in (
            content_las_vegas.ANTONELLI_TITLE_URL,
            content_las_vegas.MERCEDES_TITLE_URL,
        ):
            self.assertIn(source, pages["notes"]["body"])
        briefing = json.loads(
            (Path(__file__).parent / "data/las-vegas/news_highlights.json").read_text()
        )
        self.assertEqual(briefing["through_session"], "Race")
        self.assertTrue(any("result" in item["topic"].lower() for item in briefing["items"]))
        collision = next(
            item for item in briefing["items"] if item["topic"] == "Ferrari collision"
        )
        self.assertIn("differ on whether it was Lap 37 or Lap 38", collision["summary"])
        self.assertNotIn("lap-38", collision["summary"])

    def test_las_vegas_penalty_note_matches_the_served_penalty_to_the_final_result(self):
        pages = content_las_vegas.build_pages(
            dict(self.contexts["las-vegas"], status="future"), self.env
        )
        notes = pages["notes"]["body"]
        self.assertIn("after serving this separate", notes)
        self.assertIn("absent Doc 54 footnote does not", notes)
        self.assertNotIn("Unresolved FIA classification footnote mismatch", notes)
        self.assertIn(content_las_vegas.LECLERC_PENALTY_REPORT, notes)

    def test_abu_dhabi_constructors_fifth_place_remains_mathematically_open(self):
        briefing = json.loads(
            (Path(__file__).parent / "data/united-arab-emirates/news_highlights.json").read_text()
        )
        item = next(item for item in briefing["items"]
                    if item["topic"] == "Constructors' standings")
        self.assertIn("Racing Bulls (116) and Alpine (87)", item["summary"])
        self.assertIn("no Sprint", item["summary"])
        self.assertIn("up to 43 team points", item["summary"])
        self.assertIn("fifth", item["why_it_matters"])
        sources = {source["url"] for source in item["sources"]}
        self.assertIn(
            "https://www.formula1.com/en/results/2026/team",
            sources,
        )
        self.assertIn(
            "https://www.formula1.com/en/latest/article/"
            "haas-and-audi-set-for-final-showdown-over-p7-in-abu-dhabi."
            "4bVAsSTGPW2LwuaxfDZ2M0",
            sources,
        )
        self.assertIn("Haas (31) lead Audi (29)", item["summary"])
        self.assertIn(
            "Haas hold the P7 tie-break through Bearman’s China P5", item["summary"]
        )
        self.assertIn(
            "an Audi P8 (4 points) and Haas P10 (1 point)", item["summary"]
        )
        self.assertIn("P10 is sufficient under these points values", item["summary"])
        self.assertIn(content_abu_dhabi.HAAS_AUDI_P7_REPORT, sources)
        self.assertIn(content_abu_dhabi.QATAR_RACE_RESULT, sources)
        uae = next(
            ctx for ctx in build.season_gps()
            if ctx["dir"] == "united-arab-emirates"
        )
        uae.update(status="future", results=[], extra={}, weather={}, weather_ok=False)
        pages = content_abu_dhabi.build_pages(uae, self.env)
        for surface in ("teams", "notes"):
            self.assertIn("Bearman", pages[surface]["body"])
            self.assertIn("P8 (4 points)", pages[surface]["body"])
            self.assertIn("P10 (1 point)", pages[surface]["body"])
            self.assertIn(
                content_abu_dhabi.HAAS_AUDI_P7_REPORT, pages[surface]["body"]
            )

    def test_abu_dhabi_unsafe_release_summons_are_superseded_by_the_ruling(self):
        briefing = json.loads(
            (Path(__file__).parent / "data/united-arab-emirates/news_highlights.json").read_text()
        )
        item = next(
            item for item in briefing["items"]
            if item["topic"] == "Unsafe-release ruling"
        )
        self.assertIn("resolves the unsafe-release summons", item["summary"])
        self.assertIn("fined TGR Haas F1 Team €5,000", item["summary"])
        self.assertIn("not Bearman personally", item["summary"])
        self.assertIn(
            content_abu_dhabi.FIA_UNSAFE_RELEASE_DECISION + "#page=1",
            {source["url"] for source in item["sources"]},
        )

        uae = next(
            ctx for ctx in build.season_gps()
            if ctx["dir"] == "united-arab-emirates"
        )
        uae.update(status="live", results=[], extra={}, weather={}, weather_ok=False)
        pages = content_abu_dhabi.build_pages(uae, self.env)
        for surface in ("penalties", "notes"):
            self.assertIn("Qualifying decisions — FIA Documents 39–41",
                          pages[surface]["body"])
            self.assertIn(content_abu_dhabi.FIA_UNSAFE_RELEASE_DECISION,
                          pages[surface]["body"])
            self.assertIn("fined TGR Haas F1 Team €5,000", pages[surface]["body"])
            self.assertIn("no further action", pages[surface]["body"])

    def test_abu_dhabi_friday_reliability_reports_new_racing_bulls_failures(self):
        uae = next(
            ctx for ctx in build.season_gps()
            if ctx["dir"] == "united-arab-emirates"
        )
        uae.update(status="live", results=[], extra={}, weather={}, weather_ok=False)
        pages = content_abu_dhabi.build_pages(uae, self.env)
        for surface in ("teams", "reliability", "powerunit", "notes"):
            self.assertIn(
                content_abu_dhabi.RACING_BULLS_FRIDAY_REPORT,
                pages[surface]["body"],
            )
        self.assertIn("seven laps in FP2", pages["reliability"]["body"])
        self.assertIn("No official Race classification", pages["reliability"]["body"])
        self.assertIn(
            "which regulated PU elements were changed for Lawson",
            pages["powerunit"]["body"],
        )

    def test_abu_dhabi_parc_ferme_parts_report_is_summarized_and_hash_bound(self):
        uae = next(
            ctx for ctx in build.season_gps()
            if ctx["dir"] == "united-arab-emirates"
        )
        uae.update(status="live", results=[], extra={}, weather={}, weather_ok=False)
        pages = content_abu_dhabi.build_pages(uae, self.env)
        upgrades = " ".join(pages["upgrades"]["body"].split())
        powerunit = " ".join(pages["powerunit"]["body"].split())
        notes = " ".join(pages["notes"]["body"].split())

        self.assertIn("Parc Fermé parts report — FIA Document 47", upgrades)
        self.assertIn(content_abu_dhabi.FIA_PARC_FERME_PARTS + "#page=1", upgrades)
        self.assertIn("ICE, TC and EXH (previously used)", upgrades)
        self.assertIn("T-tray bracket", upgrades)
        self.assertIn("Do not assign car 41's elements to Lawson", powerunit)
        self.assertIn("does not resolve Lawson's Friday change", notes)

        media = json.loads(
            (Path(__file__).parent / "data/united-arab-emirates/fia_media.json").read_text()
        )
        document = next(
            item for item in media["documents"]
            if item["url"] == content_abu_dhabi.FIA_PARC_FERME_PARTS
        )
        review = json.loads(
            (Path(__file__).parent / "data/united-arab-emirates/coverage_review.json").read_text()
        )
        self.assertEqual(
            review["fia_sha256"][content_abu_dhabi.FIA_PARC_FERME_PARTS],
            document["sha256"],
        )
        self.assertIn("FIA Document 47", review["basis"])

    def test_abu_dhabi_final_grid_is_hash_bound_and_matches_qualifying_order(self):
        uae = next(
            ctx for ctx in build.season_gps()
            if ctx["dir"] == "united-arab-emirates"
        )
        uae.update(status="live", results=[], extra={}, weather={}, weather_ok=False)
        pages = content_abu_dhabi.build_pages(uae, self.env)
        notes = " ".join(pages["notes"]["body"].split())
        self.assertIn("Document 48’s final grids match Formula1.com", notes)
        self.assertIn(content_abu_dhabi.FIA_FINAL_STARTING_GRID + "#page=2", notes)

        base = Path(__file__).parent / "data/united-arab-emirates"
        media = json.loads((base / "fia_media.json").read_text())
        document = next(
            item for item in media["documents"]
            if item["url"] == content_abu_dhabi.FIA_FINAL_STARTING_GRID
        )
        review = json.loads((base / "coverage_review.json").read_text())
        self.assertEqual(
            review["fia_sha256"][content_abu_dhabi.FIA_FINAL_STARTING_GRID],
            document["sha256"],
        )

        results = json.loads((base / "session_results.json").read_text())
        grid = next(item for item in results["sessions"] if item["label"] == "Starting Grid")
        qualifying = next(item for item in results["sessions"] if item["label"] == "Qualifying")
        self.assertEqual(len(grid["rows"]), 22)
        self.assertEqual(
            [row[1] for row in grid["rows"]],
            [row[1] for row in qualifying["rows"]],
        )

    def test_abu_dhabi_live_notes_replace_generic_pending_placeholder(self):
        uae = next(
            ctx for ctx in build.season_gps()
            if ctx["dir"] == "united-arab-emirates"
        )
        uae.update(status="live", results=[], extra={}, weather={}, weather_ok=False)
        live_notes = content_abu_dhabi.build_pages(uae, self.env)["notes"]["body"]
        self.assertIn(
            "Latest completed session — Qualifying (final classification)",
            live_notes,
        )
        self.assertNotIn(
            "Latest completed session — Qualifying (provisional)",
            live_notes,
        )
        self.assertNotIn("Session-by-session commentary notes: awaiting", live_notes)

        uae["status"] = "future"
        future_notes = content_abu_dhabi.build_pages(uae, self.env)["notes"]["body"]
        self.assertIn("Session-by-session commentary notes: awaiting", future_notes)

    def test_abu_dhabi_published_friday_tyre_assessment_replaces_pending_copy(self):
        uae = next(
            ctx for ctx in build.season_gps()
            if ctx["dir"] == "united-arab-emirates"
        )
        uae.update(status="live", results=[], extra={}, weather={}, weather_ok=False)
        tyres = " ".join(
            content_abu_dhabi.build_pages(uae, self.env)["tyres"]["body"].split()
        )
        self.assertIn("Pirelli's Friday tyre assessment", tyres)
        self.assertIn(content_abu_dhabi.PIRELLI_FRIDAY_REPORT, tyres)
        self.assertIn("Simone Berra", tyres)
        self.assertIn("43°C in FP1 to 28°C", tyres)
        self.assertIn("Antonelli completed 23 laps on one C4 Medium set", tyres)
        self.assertIn("Bottas and Perez each ran 21 laps on a C5 Soft set", tyres)
        self.assertIn("Gasly ran 26 laps on C3 Hards", tyres)
        self.assertIn("observed practice stints, not race-set counts", tyres)
        self.assertIn("Pirelli's 1 December preview says the right-hand tyres", tyres)
        self.assertIn("Formula1.com’s 2 December article", tyres)
        self.assertIn("The published sources conflict; the side is unresolved", tyres)
        self.assertIn(content_abu_dhabi.PIRELLI_QUALIFYING_REPORT, tyres)
        self.assertIn("first stop likely between laps 23 and 29", tyres)
        self.assertIn("Soft–Medium–Soft", tyres)
        self.assertIn("about 2.5 seconds", tyres)
        self.assertIn("about five seconds slower", tyres)
        self.assertIn(content_abu_dhabi.PIRELLI_PREVIEW, tyres)
        self.assertIn(content_abu_dhabi.PIRELLI_TYRE_ALLOCATION, tyres)
        self.assertIn("2,651 km on C5 across 37 sets", tyres)
        self.assertIn("2,049 km on C4 across 29 sets", tyres)
        self.assertIn("1,468 km on C3 across 21 sets", tyres)
        self.assertIn("not the drivers' remaining race inventory", tyres)
        notes = content_abu_dhabi.build_pages(uae, self.env)["notes"]["body"]
        self.assertIn("Turn 9 tyre-side source conflict", notes)
        self.assertIn(content_abu_dhabi.PIRELLI_QUALIFYING_REPORT, notes)
        self.assertIn("Pirelli post-qualifying race outlook", notes)
        self.assertIn("Pirelli’s 1 December preview says the right-hand tyres", notes)
        self.assertIn("Formula1.com’s 2 December article quotes the preview as saying left-hand", notes)
        overview = content_abu_dhabi.build_pages(uae, self.env)["overview"]["body"]
        self.assertIn(content_abu_dhabi.PIRELLI_QUALIFYING_REPORT, overview)
        review = json.loads(
            (Path(__file__).parent / "data/united-arab-emirates/coverage_review.json")
            .read_text()
        )["race_strategy"]
        self.assertIn(content_abu_dhabi.PIRELLI_QUALIFYING_REPORT, review["sources"])
        self.assertIn("laps 23–29", review["basis"])
        self.assertIn(content_abu_dhabi.PIRELLI_FRIDAY_GRAPHIC_SOURCE, tyres)
        self.assertEqual(
            tyres.count(
                f'src="../assets/{content_abu_dhabi.PIRELLI_FRIDAY_GRAPHIC}"'
            ),
            1,
        )
        self.assertIn("Complete, uncropped Pirelli Friday report graphic", tyres)
        self.assertIn('role="button" tabindex="0"', tyres)
        self.assertIn("Click to zoom / full screen", tyres)
        self.assertTrue(
            (Path(build.ROOT) / "assets_src"
             / content_abu_dhabi.PIRELLI_FRIDAY_GRAPHIC).is_file()
        )
        self.assertIn(content_abu_dhabi.PIRELLI_QUALIFYING_GRAPHIC_SOURCE, tyres)
        self.assertEqual(
            tyres.count(
                f'src="../assets/{content_abu_dhabi.PIRELLI_QUALIFYING_GRAPHIC}"'
            ),
            1,
        )
        self.assertIn("Complete, uncropped Pirelli Saturday Report infographic", tyres)
        self.assertIn("It is not a remaining race-set inventory", tyres)
        self.assertTrue(
            (Path(build.ROOT) / "assets_src"
             / content_abu_dhabi.PIRELLI_QUALIFYING_GRAPHIC).is_file()
        )
        self.assertIn("low, consistent degradation", tyres)
        self.assertIn("C4/C5", tyres)
        self.assertIn("PaddockIntel's revised OpenF1-based sample", tyres)
        self.assertIn("1:29.532", tyres)
        self.assertIn("1:29.806", tyres)
        self.assertIn("1:30.164", tyres)
        self.assertIn("1:30.759", tyres)
        self.assertIn(content_abu_dhabi.PADDOCKINTEL_FP2_LONG_RUN, tyres)
        self.assertIn("not a degradation curve", tyres)
        self.assertIn(content_abu_dhabi.FRIDAY_TEAMS_ROUNDUP, tyres)
        self.assertNotIn("Long-run degradation data: awaiting a verified update", tyres)

        uae["status"] = "future"
        future_tyres = " ".join(
            content_abu_dhabi.build_pages(uae, self.env)["tyres"]["body"].split()
        )
        self.assertIn(
            "Long-run degradation data: awaiting a verified update", future_tyres
        )
        self.assertNotIn(content_abu_dhabi.FRIDAY_TEAMS_ROUNDUP, future_tyres)
        self.assertNotIn(content_abu_dhabi.PADDOCKINTEL_FP2_LONG_RUN, future_tyres)

    def test_abu_dhabi_driver_p3_briefing_does_not_overattribute_threshold(self):
        briefing = json.loads(
            (Path(__file__).parent / "data/united-arab-emirates/news_highlights.json").read_text()
        )
        item = next(item for item in briefing["items"]
                    if item["topic"] == "Championships settled")
        self.assertIn("George Russell (282), Lewis Hamilton (275) and Lando Norris (274)",
                      item["summary"])
        self.assertNotIn("finale preview says Russell secures third", item["summary"])
        sources = {source["url"] for source in item["sources"]}
        self.assertIn("https://www.formula1.com/en/results/2026/drivers", sources)
        self.assertIn(
            "https://www.formula1.com/en/latest/article/"
            "formula-1-etihad-airways-abu-dhabi-grand-prix-2026."
            "5mmDojxBdiltjPgeIxAKOq",
            sources,
        )

    def test_las_vegas_briefing_keeps_constructors_fifth_open(self):
        briefing = json.loads(
            (Path(__file__).parent / "data/las-vegas/news_highlights.json").read_text()
        )
        item = next(item for item in briefing["items"]
                    if item["topic"] == "Lindblad retirement")
        self.assertIn("Racing Bulls on 116 points and Alpine on 87", item["summary"])
        self.assertIn("up to 43", item["summary"])
        self.assertIn("Fifth remains open", item["summary"])
        self.assertNotIn("margin exceeds the 25", item["summary"])

    def test_abu_dhabi_published_compounds_and_race_seat_replace_stale_placeholders(self):
        ctx = next(gp for gp in build.season_gps() if gp["dir"] == "united-arab-emirates")
        ctx.update(status="future", results=[], extra={}, weather={}, weather_ok=False)
        pages = content_generic.build_pages(ctx, self.env)

        rookies = pages["rookies"]["body"]
        for page in ("rookies", "teams"):
            self.assertIn("Rafael Camara is confirmed", pages[page]["body"])
            self.assertIn(
                "https://www.formula1.com/en/latest/article/"
                "haas-confirm-camara-will-drive-for-the-team-in-final-races-of-2026."
                "2wYY9ymhyqr7rXcuK6S7bj",
                pages[page]["body"],
            )
            self.assertNotIn(
                "Reserve or replacement driver changes: awaiting",
                pages[page]["body"],
            )
        self.assertIn("Rookie FP1 line-ups for this round: awaiting", rookies)
        self.assertIn("not an Abu Dhabi FP1 rookie-line-up announcement", rookies)

        tyres = pages["tyres"]["body"]
        self.assertIn("C3 Hard / C4 Medium / C5 Soft", tyres)
        self.assertIn("C5 for Qualifying", tyres)
        self.assertIn("C3/C4 for the Race", tyres)
        self.assertNotIn("Pirelli's compound allocation: awaiting", tyres)
        self.assertIn(
            "pirelli-abu-dhabi-2026-technical-preview.jpg",
            tyres,
        )
        self.assertIn(
            "https://press.pirelli.com/the-final-challenge-of-the-season-at-yas-marina/",
            tyres,
        )
        self.assertIn("minimum starting pressures of 25.0 psi front and rear", tyres)
        self.assertIn("at least 26.0 psi front and rear", tyres)
        self.assertIn("-3.00 degrees front and -2.00 degrees rear", tyres)
        self.assertIn("subject to change after FP2", tyres)
        self.assertIn("latest Abu Dhabi-specific release remains the 1 December preview", tyres)
        self.assertIn("no newer pressure or camber limits", tyres)
        self.assertIn("last year's race sat on the one-/two-stop borderline", tyres)
        self.assertIn("cooler evening temperatures this year could make C5 more attractive", tyres)
        self.assertNotIn(
            "Full Pirelli pressure-and-camber preview graphic for Abu Dhabi: awaiting",
            tyres,
        )
        self.assertEqual(
            tyres.count('src="../assets/pirelli-abu-dhabi-2026-tyre-nominations.jpg"'),
            1,
        )
        self.assertEqual(
            tyres.count('src="../assets/pirelli-abu-dhabi-2026-technical-preview.jpg"'),
            1,
        )
        self.assertIn("Full-resolution original", tyres)
        self.assertTrue(
            (Path(build.ROOT) / "assets_src"
             / "pirelli-abu-dhabi-2026-tyre-nominations.jpg").is_file()
        )
        self.assertTrue(
            (Path(build.ROOT) / "assets_src"
             / "pirelli-abu-dhabi-2026-technical-preview.jpg").is_file()
        )

        for page in ("overview", "teams", "notes"):
            self.assertIn("Both 2026 titles are settled", pages[page]["body"])
            self.assertNotIn(
                "title, constructors' places and driver farewells",
                pages[page]["body"],
            )
        self.assertIn("Pirelli’s 1 December preview", pages["notes"]["body"])
        self.assertIn("25.0 psi minimum starting pressure", pages["notes"]["body"])
        self.assertIn("-3.00° front / -2.00° rear", pages["notes"]["body"])
        self.assertIn(
            "https://press.pirelli.com/the-final-challenge-of-the-season-at-yas-marina/",
            pages["notes"]["body"],
        )
        moments = pages["moments"]["body"]
        self.assertEqual(moments.count("First Grand Prix"), 1)
        self.assertIn("2010 — Vettel’s first title", moments)
        self.assertIn("finished seventh", moments)
        self.assertIn("clinched the championship by four points", moments)
        self.assertIn("2021 — a one-lap title finish", moments)
        self.assertIn("passed Lewis Hamilton into Turn 5 on the final lap", moments)
        self.assertIn(
            "https://www.formula1.com/en/latest/article/"
            "f1-abu-dhabi-previous-title-deciders.2LNYjiKoBy8QvVBdJKtZ8Y",
            moments,
        )
        self.assertIn(
            "https://www.formula1.com/en/results/2021/races/1107/abu-dhabi/race-result",
            moments,
        )
        self.assertNotIn("A curated moments list", moments)
        circuit = pages["circuit"]["body"]
        abu_dhabi_guide = (
            "https://www.formula1.com/en/latest/article/"
            "what-makes-the-abu-dhabi-grand-prix-special-and-why-you-should-see-it."
            "2SPlcsPWUwX6RgS752fMKh"
        )
        self.assertIn("1.2km straight to Turn 6", circuit)
        self.assertIn(abu_dhabi_guide, circuit)
        self.assertIn(abu_dhabi_guide, pages["notes"]["body"])
        for page in ("overview", "circuit", "tyres"):
            self.assertIn("active aero replaces DRS", pages[page]["body"])
            self.assertIn("Overtake is a separate aid", pages[page]["body"])
            self.assertIn("5052 m (L23/SC1)", pages[page]["body"])
            self.assertIn("5109 m (L24)", pages[page]["body"])
            self.assertNotIn("await verification", pages[page]["body"])
            self.assertNotIn("helped by two DRS zones", pages[page]["body"])
        self.assertIn("1:25.637 — Kevin Magnussen, 2024", circuit)
        self.assertIn(
            "https://www.formula1.com/en/results/2024/races/1252/abudhabi/fastest-laps",
            circuit,
        )

    def test_abu_dhabi_team_watch_covers_current_constructor_fights(self):
        ctx = next(gp for gp in build.season_gps() if gp["dir"] == "united-arab-emirates")
        ctx.update(status="future", results=[], extra={}, weather={}, weather_ok=False)
        self.assertIs(build.BESPOKE["united-arab-emirates"], content_abu_dhabi.build_pages)

        pages = content_abu_dhabi.build_pages(ctx, self.env)
        body = " ".join(pages["teams"]["body"].split())
        for detail in (
            "McLaren and Red Bull are level on 456 points for third",
            "Racing Bulls lead Alpine 116–87 for fifth",
            "Haas lead Audi 31–29 for seventh",
            "Haas (31), Audi (29), Williams (16), Aston Martin (7) and Cadillac (0)",
            "those positions remain mathematically open",
            "George Russell (282), Lewis Hamilton (275) and Lando Norris (274)",
            content_abu_dhabi.STELLA_REPORT,
            content_abu_dhabi.AUDI_REPORT,
            content_abu_dhabi.HAAS_REPORT,
            content_abu_dhabi.ABU_DHABI_SCHEDULE,
            content_abu_dhabi.CONSTRUCTORS_GUIDE,
        ):
            self.assertIn(detail, body)
        past_pages = content_abu_dhabi.build_pages(
            dict(ctx, status="past"), self.env
        )
        self.assertNotIn("Constructor places still open", past_pages["teams"]["body"])

    def test_abu_dhabi_record_book_flags_pirelli_edition_count_discrepancy(self):
        ctx = next(gp for gp in build.season_gps() if gp["dir"] == "united-arab-emirates")
        ctx.update(status="future", results=[], extra={}, weather={}, weather_ok=False)
        pages = content_abu_dhabi.build_pages(ctx, self.env)

        for page in ("facts", "notes"):
            body = " ".join(pages[page]["body"].split())
            self.assertIn("F1DB's checksum-verified v2026.22.0 release records 17", body)
            self.assertIn("Pirelli's 1 December preview calls 2025 the 18th consecutive edition", body)
            self.assertIn("2026 is scheduled to be the 18th edition", body)
            self.assertIn(content_abu_dhabi.F1DB_RELEASE, body)
            self.assertIn(content_abu_dhabi.F1_ABU_DHABI_CIRCUIT_GUIDE, body)
            self.assertIn(content_abu_dhabi.PIRELLI_PREVIEW, body)

    def test_abu_dhabi_f1_race_week_stats_keep_distinct_methods(self):
        ctx = next(gp for gp in build.season_gps() if gp["dir"] == "united-arab-emirates")
        ctx.update(status="future", results=[], extra={}, weather={}, weather_ok=False)
        pages = content_abu_dhabi.build_pages(ctx, self.env)

        for page in ("circuit", "facts"):
            body = " ".join(pages[page]["body"].split())
            self.assertIn("pole-to-Turn 1 braking point at 194 metres", body)
            self.assertIn("125 overtakes in the 2025 Abu Dhabi race", body)
            self.assertIn("38% / 50%", body)
            self.assertIn("previous eight races", body)
            self.assertIn("not a 2026 forecast", body)
            self.assertIn("21.84 seconds for pit-stop time loss", body)
            self.assertIn("timing basis", body)
            self.assertIn("23-second pre-weekend average estimate", body)
            self.assertIn(content_abu_dhabi.F1_ABU_DHABI_NEED_TO_KNOW, body)

    def test_abu_dhabi_fp1_plans_are_not_presented_as_results(self):
        ctx = next(
            gp for gp in build.season_gps()
            if gp["dir"] == "united-arab-emirates"
        )
        ctx.update(
            status="live",
            results=[],
            results_status=[{
                "label": "Practice 1",
                "state": "unavailable",
                "error": "Official classification table is not published",
            }],
            results_checked_at="2026-12-04T10:44:52+00:00",
            extra={},
            weather={},
            weather_ok=False,
        )
        pages = content_abu_dhabi.build_pages(ctx, self.env)
        for page in ("rookies", "teams", "upgrades", "notes"):
            self.assertIn("official classification table was not published", pages[page]["body"])
            self.assertIn(content_abu_dhabi.FP1_RESULTS, pages[page]["body"])
        self.assertIn(
            "pre-session plan was to run",
            pages["teams"]["body"],
        )
        self.assertIn(
            "The report does not verify the test's outcome",
            pages["teams"]["body"],
        )
        self.assertNotIn("will drive Stroll's car", pages["rookies"]["body"])

        ctx["results_status"] = [{
            "label": "Practice 1",
            "state": "available",
            "source_url": content_abu_dhabi.FP1_RESULTS,
        }]
        ctx["results"] = [{
            "label": "Practice 1",
            "rows": [
                ["5", "36", "Ayumu Iwasa IWA"],
                ["7", "72", "Frederik Vesti VES"],
                ["20", "34", "Jak Crawford CRA"],
                ["21", "35", "Stoffel Vandoorne VAN"],
            ],
        }]
        pages = content_abu_dhabi.build_pages(ctx, self.env)
        self.assertIn("official classification is available", pages["teams"]["body"])
        self.assertIn(
            "classification confirms that Iwasa, Vesti, Crawford and Vandoorne took part",
            pages["teams"]["body"],
        )
        self.assertNotIn(
            "official classification table was not published",
            pages["teams"]["body"],
        )

    def test_abu_dhabi_fia_documents_are_visually_reviewed_and_summarized(self):
        ctx = next(gp for gp in build.season_gps() if gp["dir"] == "united-arab-emirates")
        ctx.update(status="future", results=[], extra={}, weather={}, weather_ok=False)
        pages = content_abu_dhabi.build_pages(ctx, self.env)

        tyres = pages["tyres"]["body"]
        for detail in (
            "FIA tyre prescriptions",
            "Mandatory race tyres are C3 and C4",
            "25.0 psi",
            "≥26.0 psi",
            "26.0 psi",
            "≥27.0 psi",
            "−3.25°",
            "−2.25°",
            "Maximum tyre heating time is 2 hours",
            content_abu_dhabi.FIA_PIRELLI_PREVIEW + "#page=2",
        ):
            self.assertIn(detail, tyres)
        for detail in (
            "two sets of C3 Hard",
            "three C4 Medium",
            "eight C5 Soft",
            "extra Soft set reserved for",
            "two different slick compounds",
            "not the remaining sets available for the race",
            content_abu_dhabi.PIRELLI_TYRE_ALLOCATION,
        ):
            self.assertIn(detail, tyres)
        self.assertIn("average pit-stop loss of 23 seconds", tyres)
        self.assertIn("pre-weekend estimate, not a measured Abu Dhabi race value", tyres)
        self.assertIn(content_abu_dhabi.PIRELLI_PREVIEW, tyres)
        self.assertIn(
            content_abu_dhabi.PIRELLI_TYRE_ALLOCATION,
            pages["notes"]["body"],
        )
        self.assertIn("average pit-stop loss of 23 seconds", pages["notes"]["body"])
        self.assertIn(content_abu_dhabi.PIRELLI_PREVIEW, pages["notes"]["body"])

        powerunit = " ".join(pages["powerunit"]["body"].split())
        for detail in (
            "FIA power and energy limits — Document 9 V2",
            "republishes the numeric limits and sector table from the earlier Document 5",
            "maximum recharge per lap of 8.5 MJ",
            "9.0 MJ when it is active",
            "6.5 MJ in qualifying",
            "3065 m power-limited distance",
            "100 kW/s maximum PU power-reduction rate",
            "T12–T16 (4300–5000 m)",
            "Exit T16 (5000–5200 m)",
            "T2–T3 (550–850 m) at 270 km/h",
            "5052 m (L23/SC1)",
            "5109 m (L24)",
            "Straight Mode A1–A4 separately",
            content_abu_dhabi.FIA_POWER_UNIT_INFORMATION + "#page=2",
        ):
            self.assertIn(detail, powerunit)
        self.assertNotIn(
            "The FIA power-unit and energy-map document for this event: awaiting",
            powerunit,
        )
        self.assertIn("map alone does not predict a Saturday-to-Sunday speed difference", powerunit)
        self.assertNotIn("expect Sunday straight-line speed to look weaker", powerunit)
        self.assertEqual(len(content_abu_dhabi.PU_ELEMENTS_USED), 22)
        for car, driver, *counts in content_abu_dhabi.PU_ELEMENTS_USED:
            row = (
                f'<th scope="row">{car}</th><td>{driver}</td>'
                + "".join(f"<td>{count}</td>" for count in counts)
            )
            self.assertIn(row, powerunit)
        self.assertIn(content_abu_dhabi.FIA_PU_ELEMENTS_USED + "#page=2", powerunit)
        self.assertIn("5052 m (L23/SC1)", pages["circuit"]["body"])
        self.assertIn("Straight Mode A1–A4", pages["circuit"]["body"])
        circuit = pages["circuit"]["body"]
        for detail in (
            "four Straight Mode zones in dry conditions",
            "between Turns 3–5, between Turns 5–6, and between Turns 8–9",
            "Overtake detection at the entry to Turn 16",
            "sector labels, Straight Mode zones, Overtake detection "
            "and activation points, and the Speed Trap",
            content_abu_dhabi.F1_ABU_DHABI_CIRCUIT_GUIDE,
        ):
            self.assertIn(detail, circuit)
        self.assertNotIn("marked overtaking zones", circuit)
        self.assertIn(">4</div><div class=\"stat-lbl\">Straight Mode zones", circuit)
        self.assertIn(">1</div><div class=\"stat-lbl\">Overtake activation zones", circuit)
        self.assertIn(
            "separate normal- and low-grip Straight Mode activation points for A1–A4",
            powerunit,
        )
        self.assertIn("A1 70/90 m after T16", pages["notes"]["body"])
        self.assertIn("A2 75 m before T4", pages["notes"]["body"])
        self.assertIn("A3 90/140 m after T5", pages["notes"]["body"])
        self.assertIn("A4 70 m after T8 entry/50 m after T8", pages["notes"]["body"])
        self.assertIn("FIA power-unit map, Document 9 V2", pages["notes"]["body"])
        self.assertIn("FP1 and FP2 technical checks — FIA Document 25",
                      pages["powerunit"]["body"])
        self.assertIn("All listed items complied", pages["powerunit"]["body"])
        self.assertIn(content_abu_dhabi.FIA_FP1_FP2_SCRUTINEERING + "#page=1",
                      pages["powerunit"]["body"])
        self.assertIn(
            "FP3 and qualifying technical checks — FIA Document 42",
            pages["powerunit"]["body"],
        )
        self.assertIn("all listed items complied with the 2026 Technical",
                      pages["powerunit"]["body"])
        self.assertIn(
            content_abu_dhabi.FIA_FP3_QUALIFYING_SCRUTINEERING + "#page=1",
            pages["powerunit"]["body"],
        )
        self.assertIn("FIA Document 43 and Formula1.com agree across all 22",
                      pages["notes"]["body"])
        self.assertIn("FIA Document 44, page 2", pages["notes"]["body"])
        self.assertIn(
            content_abu_dhabi.FIA_FP3_QUALIFYING_SCRUTINEERING + "#page=1",
            pages["notes"]["body"],
        )
        self.assertIn("Finale storylines", pages["notes"]["body"])
        self.assertIn(content_abu_dhabi.VERSTAPPEN_ABU_DHABI,
                      pages["notes"]["body"])
        self.assertIn(content_abu_dhabi.HAMILTON_TEAM_ORDERS,
                      pages["notes"]["body"])
        self.assertIn("9.0 MJ race recharge with Overtake active", pages["notes"]["body"])

        schedule = " ".join(pages["schedule"]["body"].split())
        for detail in (
            "Visa 23F1/301126",
            "5.281 km",
            "58-lap / 120-minute Grand Prix",
            "Sunday 6 December at 17:00",
            content_abu_dhabi.FIA_COMPETITION_VISA + "#page=3",
            content_abu_dhabi.FIA_COMPETITION_VISA + "#page=4",
            content_abu_dhabi.FIA_COMPETITION_VISA + "#page=9",
            "post-season tests for 8–10 December",
            content_abu_dhabi.FIA_COMPETITION_VISA + "#page=10",
            "will run Freddie Slater in the Young Driver Test at Yas Marina",
            "does not specify his test day",
            content_abu_dhabi.SLATER_TEST,
            "Post-season test, Tuesday 8 December",
            "Zhou Guanyu in its Pirelli tire-testing car",
            "Felipe Drugovich in the Young Driver test car",
            content_abu_dhabi.CADILLAC_TEST_LINEUP,
            "FIA Timetable V2, Document 3, issued 2 December",
            "standard non-Sprint format",
            "FIA Formula 2 Sprint Race is scheduled for Saturday at 16:15",
            "Friday 4 December has FP1 at 13:30 and FP2 at 17:00",
            "Saturday 5 December has FP3 at 14:30 and Qualifying at 18:00",
            "Grand Prix starts Sunday 6 December at 17:00 local time",
            content_abu_dhabi.FIA_TIMETABLE + "#page=3",
            content_abu_dhabi.FIA_TIMETABLE + "#page=4",
            content_abu_dhabi.FIA_TIMETABLE + "#page=5",
        ):
            self.assertIn(detail, schedule)
        for detail in (
            "drivers move to the National Anthem position at 16:40 local",
            "must be there by 16:42",
            "anthem is scheduled for 16:44",
            "2026 World Champion",
            content_abu_dhabi.FIA_PRE_RACE_PROCEDURE + "#page=2",
            content_abu_dhabi.FIA_PRE_RACE_PROCEDURE + "#page=3",
            content_abu_dhabi.FIA_POST_RACE_PROCEDURE + "#page=2",
            content_abu_dhabi.FIA_POST_RACE_PROCEDURE + "#page=3",
            content_abu_dhabi.FIA_POST_RACE_PROCEDURE + "#page=4",
        ):
            self.assertIn(detail, schedule)
        for detail in (
            "Race-day procedures — FIA Media Delegate",
            "2026 champion Kimi Antonelli",
            content_abu_dhabi.FIA_PRE_RACE_PROCEDURE + "#page=2",
            content_abu_dhabi.FIA_POST_RACE_PROCEDURE + "#page=2",
        ):
            self.assertIn(detail, pages["notes"]["body"])
        self.assertIn("Friday FP1 substitutions", pages["rookies"]["body"])
        self.assertIn(content_abu_dhabi.STROLL_FP1_ARTICLE, pages["rookies"]["body"])
        for page in ("rookies", "teams", "notes"):
            self.assertIn(content_abu_dhabi.RED_BULL_FP1, pages[page]["body"])
            self.assertIn("Iwasa", pages[page]["body"])
        self.assertIn("Fred Vesti", pages["rookies"]["body"])
        rookies = " ".join(pages["rookies"]["body"].split())
        for pairing in (
            "No. 36, Isack Hadjar's car",
            "No. 72, George Russell's car",
            "No. 34, Fernando Alonso's car",
            "No. 35, Lance Stroll's car",
            content_abu_dhabi.FIA_ENTRY_LIST + "#page=2",
        ):
            self.assertIn(pairing, rookies)
        self.assertIn("Eligibility is not evidence of actual participation",
                      pages["notes"]["body"])
        self.assertNotIn("Rookie FP1 line-ups for this round: awaiting", pages["rookies"]["body"])
        self.assertIn(content_abu_dhabi.STROLL_FP1_ARTICLE, pages["teams"]["body"])
        self.assertIn(content_abu_dhabi.MERCEDES_TEST_REPORT, pages["teams"]["body"])
        self.assertIn(content_abu_dhabi.MERCEDES_TEST_REPORT, pages["upgrades"]["body"])
        self.assertIn(content_abu_dhabi.STROLL_FP1_ARTICLE, pages["notes"]["body"])
        self.assertIn(content_abu_dhabi.FIA_CAR_DISPLAY_PROCEDURE + "#page=2",
                      pages["notes"]["body"])
        self.assertIn(content_abu_dhabi.FIA_POST_QUALIFYING_PROCEDURE + "#page=2",
                      pages["notes"]["body"])
        self.assertIn(content_abu_dhabi.FIA_CURFEW_PERIOD_3 + "#page=1",
                      pages["notes"]["body"])
        self.assertIn("fourth of four permitted individual exceptions",
                      pages["notes"]["body"])
        self.assertIn("see the full table on Tyres &amp; Strategy", pages["notes"]["body"])
        self.assertIn("Latest completed session — Qualifying (final classification)",
                      pages["notes"]["body"])
        self.assertIn("1:23.956", pages["notes"]["body"])
        self.assertIn("FP2 reliability watch", pages["teams"]["body"])
        self.assertIn(
            "sudden loss of power",
            " ".join(pages["teams"]["body"].split()),
        )
        self.assertIn("second driving reprimand", pages["teams"]["body"])
        self.assertIn(
            content_abu_dhabi.RACING_BULLS_QUALIFYING_REPORT,
            pages["teams"]["body"],
        )
        self.assertIn(
            "Lindblad qualified ninth and Lawson tenth",
            " ".join(pages["teams"]["body"].split()),
        )
        self.assertIn(
            content_abu_dhabi.RACING_BULLS_QUALIFYING_REPORT,
            pages["notes"]["body"],
        )
        self.assertIn("88 entries", pages["penalties"]["body"])
        self.assertIn("four entries through a double-waved-yellow sector",
                      pages["penalties"]["body"])
        powerunit = " ".join(pages["powerunit"]["body"].split())
        self.assertIn("fuel and engine-oil samples were taken from car", powerunit)
        self.assertIn("car 77", powerunit)
        self.assertIn("car 14", powerunit)
        self.assertIn("car 16 was weighed", powerunit)
        for source in (
            content_abu_dhabi.FIA_FP3_DOUBLE_YELLOW,
            content_abu_dhabi.FIA_FP2_DOUBLE_YELLOW,
            content_abu_dhabi.FIA_FP2_DELETED_LAPS,
            content_abu_dhabi.FIA_FP2_GASLY_DECISION,
            content_abu_dhabi.FIA_FP2_STROLL_DECISION,
        ):
            self.assertIn(source, pages["penalties"]["body"])
        self.assertIn("four entries at Turn 16", pages["penalties"]["body"])
        self.assertIn("Bortoleto twice (one marked PIT)", pages["penalties"]["body"])
        self.assertIn("not a separate grid or race penalty",
                      pages["penalties"]["body"])
        self.assertIn("31 entries involving 15 drivers",
                      pages["penalties"]["body"])
        self.assertIn("Turns 1, 7, 9, 12 and 16",
                      pages["penalties"]["body"])
        self.assertIn(content_abu_dhabi.FIA_FP3_TRACK_USE,
                      pages["penalties"]["body"])
        for source in (
            content_abu_dhabi.FIA_SUMMONS_GASLY,
            content_abu_dhabi.FIA_SUMMONS_HULKENBERG,
            content_abu_dhabi.FIA_SUMMONS_PIASTRI,
            content_abu_dhabi.FIA_SUMMONS_STROLL,
        ):
            self.assertIn(source, pages["penalties"]["body"])
        briefing = json.loads(
            (Path(__file__).parent / "data/united-arab-emirates/news_highlights.json")
            .read_text()
        )
        self.assertEqual(len(briefing["items"]), 5)
        self.assertEqual(briefing["through_session"], "Qualifying")
        qualifying = next(
            item for item in briefing["items"]
            if item["topic"] == "Qualifying classification"
        )
        qualifying_sources = {source["url"] for source in qualifying["sources"]}
        self.assertIn(content_abu_dhabi.QUALIFYING_RESULTS, qualifying_sources)
        self.assertIn(content_abu_dhabi.STARTING_GRID_RESULTS, qualifying_sources)
        self.assertIn(
            content_abu_dhabi.FIA_QUALIFYING_CLASSIFICATION + "#page=2",
            qualifying_sources,
        )
        self.assertIn(
            content_abu_dhabi.FIA_FINAL_QUALIFYING_CLASSIFICATION + "#page=2",
            qualifying_sources,
        )
        self.assertIn(
            content_abu_dhabi.FIA_PROVISIONAL_STARTING_GRID + "#page=2",
            qualifying_sources,
        )
        self.assertIn("1:23.956", qualifying["summary"])
        self.assertIn("1:24.073", qualifying["summary"])
        self.assertIn("provisional", qualifying["summary"])
        self.assertIn("official Starting Grid now confirms", qualifying["summary"])
        self.assertNotIn("No results available", qualifying["summary"])
        notes = " ".join(pages["notes"]["body"].split())
        self.assertIn(
            "Latest completed session — Qualifying (final classification)",
            notes,
        )
        self.assertIn("1:23.956", notes)
        self.assertIn("official Starting Grid is now published", notes)
        self.assertIn(content_abu_dhabi.STARTING_GRID_RESULTS, notes)
        self.assertIn(content_abu_dhabi.FIA_QUALIFYING_CLASSIFICATION, notes)
        self.assertIn("ready for FIA seals by 21:07 local", notes)
        self.assertIn(content_abu_dhabi.FIA_COVERS_ON_TIME, notes)
        self.assertIn(content_abu_dhabi.FIA_FP3_DOUBLE_YELLOW, notes)
        self.assertIn(content_abu_dhabi.FIA_FP3_TRACK_USE, notes)
        self.assertIn("four entries at Turn 16", notes)
        self.assertIn("31 entries involving 15 drivers", notes)
        self.assertIn("Qualifying decisions — FIA Documents 39–41", notes)
        self.assertIn("fined TGR Haas F1 Team €5,000", notes)
        self.assertIn("1:35.0 SC2–SC1 limit on lap 4 of Q1", notes)
        self.assertIn("seven deleted lap-time entries", notes)
        self.assertIn(
            content_abu_dhabi.FIA_QUALIFYING_DELETED_LAPS + "#page=2",
            notes,
        )
        self.assertIn("Doc 41", pages["penalties"]["body"])
        self.assertIn(
            "../assets/fia-united-arab-emirates-9715d7ddb949-"
            "92f5306ae3b35d82-p2.png",
            pages["penalties"]["body"],
        )
        self.assertIn(
            "Lance Stroll; Rafael Camara; Kimi Antonelli; "
            "Nico Hulkenberg; Isack Hadjar",
            pages["penalties"]["body"],
        )
        unsafe_release = next(
            item for item in briefing["items"]
            if item["topic"] == "Unsafe-release ruling"
        )
        self.assertIn("resolves the unsafe-release summons",
                      unsafe_release["summary"])
        self.assertIn("€5,000", unsafe_release["summary"])
        self.assertTrue({
            content_abu_dhabi.FIA_UNSAFE_RELEASE_DECISION + "#page=1",
        }.issubset({source["url"] for source in unsafe_release["sources"]}))
        self.assertIn(content_abu_dhabi.FIA_FP2_GASLY_DECISION,
                      pages["penalties"]["body"])
        self.assertIn(content_abu_dhabi.FIA_FP2_STROLL_DECISION,
                      pages["penalties"]["body"])
        championship = next(
            item for item in briefing["items"] if item["topic"] == "Championships settled"
        )
        self.assertIn("Russell (282), Lewis Hamilton (275) and Lando Norris (274)",
                      championship["summary"])
        self.assertIn("https://www.formula1.com/en/results/2026/drivers",
                      {source["url"] for source in championship["sources"]})
        strategy = next(
            item for item in briefing["items"]
            if item["topic"] == "Race strategy"
        )
        self.assertIn("laps 23–29", strategy["summary"])
        self.assertIn("Soft–Medium–Soft", strategy["summary"])
        self.assertIn(
            content_abu_dhabi.PIRELLI_QUALIFYING_REPORT,
            {source["url"] for source in strategy["sources"]},
        )
        constructors = next(
            item for item in briefing["items"]
            if item["topic"] == "Constructors' standings"
        )
        self.assertIn("Oscar Piastri qualified P5 and Lando Norris P7",
                      constructors["summary"])
        self.assertIn(
            "https://www.formula1.com/en/latest/article/"
            "just-not-quick-enough-norris-and-piastri-rue-mclarens-"
            "qualifying-performance-in-abu-dhabi.EPR3O1Qiv8gD9bXBmcjeU",
            {source["url"] for source in constructors["sources"]},
        )
        self.assertIn(
            "https://www.formula1.com/en/latest/article/"
            "haas-and-audi-set-for-final-showdown-over-p7-in-abu-dhabi."
            "4bVAsSTGPW2LwuaxfDZ2M0",
            {source["url"] for source in constructors["sources"]},
        )

        review = json.loads(
            (Path(__file__).parent / "data/united-arab-emirates/coverage_review.json")
            .read_text()
        )
        media = json.loads(
            (Path(__file__).parent / "data/united-arab-emirates/fia_media.json")
            .read_text()
        )
        for source, expected_pages in (
            (content_abu_dhabi.FIA_ENTRY_LIST, [2]),
            (content_abu_dhabi.FIA_SC2_SC1_LIMIT, [1]),
            (content_abu_dhabi.FIA_UNSAFE_RELEASE_DECISION, [1]),
            (content_abu_dhabi.FIA_QUALIFYING_SC2_SC1, [2]),
            (content_abu_dhabi.FIA_QUALIFYING_DELETED_LAPS, [2]),
            (
                content_abu_dhabi.FIA_CAR_PRESENTATION_SUBMISSIONS,
                list(range(2, 16)),
            ),
            (content_abu_dhabi.FIA_FP2_CLASSIFICATION, [2]),
            (content_abu_dhabi.FIA_FP3_DOUBLE_YELLOW, [2]),
            (content_abu_dhabi.FIA_FP3_TRACK_USE, [2, 3]),
            (content_abu_dhabi.FIA_SUMMONS_GASLY, [1]),
            (content_abu_dhabi.FIA_SUMMONS_HULKENBERG, [1]),
            (content_abu_dhabi.FIA_SUMMONS_PIASTRI, [1]),
            (content_abu_dhabi.FIA_SUMMONS_STROLL, [1]),
            (content_abu_dhabi.FIA_FP2_DOUBLE_YELLOW, [2]),
            (content_abu_dhabi.FIA_FP2_DELETED_LAPS, [2, 3, 4, 5]),
            (content_abu_dhabi.FIA_FP2_GASLY_DECISION, [1, 2]),
            (content_abu_dhabi.FIA_FP2_STROLL_DECISION, [1, 2]),
            (content_abu_dhabi.FIA_FP1_FP2_SCRUTINEERING, [1, 2, 3, 4]),
            (content_abu_dhabi.FIA_POST_QUALIFYING_PROCEDURE, [2, 3, 4]),
            (content_abu_dhabi.FIA_COVERS_ON_TIME, [1]),
            (content_abu_dhabi.FIA_CURFEW_PERIOD_3, [1]),
            (content_abu_dhabi.FIA_RACE_DIRECTORS_NOTES_V2, [2, 3, 4, 5, 6, 7]),
        ):
            document = next(doc for doc in media["documents"] if doc["url"] == source)
            self.assertEqual(review["fia_sha256"][source], document["sha256"])
            self.assertEqual(
                [page["page"] for page in document["pages"]],
                expected_pages,
            )
            for page in document["pages"]:
                self.assertTrue(
                    (Path(__file__).parent / "assets_src" / page["asset"]).is_file()
                )
        schedule_gallery = f1lib.render_fia_media(
            ctx, "schedule", pages["schedule"]["body"]
        )
        self.assertIn("Original FIA Document 29", pages["schedule"]["body"])
        self.assertIn("This is a curfew report, not a driver penalty",
                      pages["penalties"]["body"])
        for asset in (
            "fia-united-arab-emirates-b90bf5b185db-bac2ba99b37bc195-p2.png",
            "fia-united-arab-emirates-b90bf5b185db-bac2ba99b37bc195-p3.png",
            "fia-united-arab-emirates-b90bf5b185db-bac2ba99b37bc195-p4.png",
            "fia-united-arab-emirates-b750a75745bd-ab7918989719061e-p1.png",
        ):
            self.assertIn(f"../assets/{asset}", schedule_gallery)
        schedule = " ".join(pages["schedule"]["body"].split())
        self.assertIn("fourth of four individual exceptions", schedule)
        self.assertIn("planned FP3 test, not a response to an incident", schedule)
        self.assertIn(
            content_abu_dhabi.FIA_RACE_DIRECTORS_NOTES_V2 + "#page=7",
            schedule,
        )
        self.assertIn("between 12:00 and 13:00 local", schedule)
        self.assertIn(content_abu_dhabi.FIA_CAR_DISPLAY_PROCEDURE + "#page=2", schedule)
        upgrades = " ".join(pages["upgrades"]["body"].split())
        self.assertNotIn("no car-presentation-submissions document", upgrades)
        self.assertNotIn("team declarations remain pending", upgrades)
        self.assertEqual(len(content_abu_dhabi.UPGRADE_SUBMISSIONS), 11)
        self.assertEqual(
            sum(len(updates) for _, _, updates in content_abu_dhabi.UPGRADE_SUBMISSIONS),
            3,
        )
        self.assertIn("Declared items", upgrades)
        self.assertIn("Nil returns", upgrades)
        for component in ("Rear wing", "Front wing endplate", "Front corner"):
            self.assertIn(component, upgrades)
        for detail in (
            "drag/downforce delta from Corner Mode to Straight Mode",
            "further developed from Las Vegas",
            "improve flow around the rest of the car",
            "All eleven teams are included",
            "explicit no-update submissions",
            content_abu_dhabi.FIA_CAR_PRESENTATION_SUBMISSIONS,
        ):
            self.assertIn(detail, upgrades)
        for page in (5, 6, 13):
            self.assertIn(
                f'src="../assets/{content_abu_dhabi.FIA_UPGRADES_ASSET}-p{page}.png"',
                upgrades,
            )
        self.assertNotIn(
            f'alt="Mercedes Abu Dhabi Grand Prix component-location diagram, '
            f'FIA Document 14 page 4"',
            upgrades,
        )
        self.assertIn(content_abu_dhabi.FIA_EVENT_LISTING, upgrades)
        self.assertIn(
            content_abu_dhabi.FIA_CAR_DISPLAY_PROCEDURE + "#page=2",
            upgrades,
        )
        penalties = " ".join(pages["penalties"]["body"].split())
        self.assertIn("third of six permitted individual exceptions", penalties)
        self.assertIn("no action should be taken", penalties)
        self.assertIn(content_abu_dhabi.FIA_CURFEW + "#page=1", penalties)
        self.assertIn("85.9 km/h against the event's 80 km/h limit", penalties)
        self.assertIn("fined competitor Audi Revolut F1 Team €600", penalties)
        self.assertIn("team fine, not a driver penalty", penalties)
        self.assertIn(content_abu_dhabi.FIA_PIT_LANE_SPEEDING + "#page=1", penalties)
        self.assertIn("5.9 km/h, at 85.9 km/h", pages["notes"]["body"])
        self.assertIn(content_abu_dhabi.FIA_PIT_LANE_SPEEDING + "#page=1",
                      pages["notes"]["body"])
        self.assertIn(
            "all 11 teams submitted their self-scrutineering declarations",
            schedule,
        )
        self.assertIn("before 09:56", schedule)
        self.assertIn("checks were successfully completed with Stoffel Vandoorne", schedule)
        self.assertIn(content_abu_dhabi.FIA_SELF_SCRUTINEERING + "#page=1", schedule)
        self.assertIn(
            "all 11 teams had submitted self-scrutineering declarations",
            pages["notes"]["body"],
        )
        self.assertIn(content_abu_dhabi.FIA_CURFEW + "#page=1", pages["notes"]["body"])
        circuit = " ".join(pages["circuit"]["body"].split())
        self.assertIn("70 m after Turn 16", circuit)
        self.assertIn("90 m after Turn 16", circuit)
        self.assertIn("75 m before Turn 4", circuit)
        self.assertIn("90 m after Turn 5", circuit)
        self.assertIn("140 m after Turn 5", circuit)
        self.assertIn("70 m after Turn 8 entry", circuit)
        self.assertIn("50 m after Turn 8", circuit)
        self.assertIn(
            content_abu_dhabi.FIA_CIRCUIT_MAP + "#page=2",
            circuit,
        )
        self.assertIn(
            content_abu_dhabi.FIA_RACE_DIRECTORS_NOTES_V2 + "#page=7",
            circuit,
        )
        self.assertIn(
            content_abu_dhabi.FIA_RACE_DIRECTORS_NOTES_V2 + "#page=3",
            circuit,
        )
        self.assertIn("practice starts are not permitted at the pit exit", circuit)
        self.assertIn("Overtaking on the pit-exit road is prohibited", circuit)
        self.assertIn("invalidates that lap and the immediately following lap", circuit)
        self.assertIn("Safety Car resumption point is before Turn 9", circuit)
        self.assertIn("SC2-to-SC1 time", circuit)
        self.assertIn("below 1:35.0 between the Safety Car lines", circuit)
        self.assertIn(content_abu_dhabi.FIA_SC2_SC1_LIMIT + "#page=1", circuit)
        self.assertIn("backup link", schedule)
        updated_notes = " ".join(pages["notes"]["body"].split())
        self.assertIn("Race Director’s Competition Notes V2 — Document 31",
                      updated_notes)
        self.assertIn(content_abu_dhabi.FIA_RACE_DIRECTORS_NOTES_V2 + "#page=4",
                      updated_notes)
        map_doc = next(
            doc for doc in media["documents"]
            if doc["url"] == content_abu_dhabi.FIA_CIRCUIT_MAP
        )
        self.assertEqual([page["page"] for page in map_doc["pages"]], [2, 3, 4, 5])
        notes_doc = next(
            doc for doc in media["documents"]
            if doc["url"] == content_abu_dhabi.FIA_RACE_DIRECTORS_NOTES
        )
        self.assertEqual([page["page"] for page in notes_doc["pages"]],
                         [2, 3, 4, 5, 6, 7])
        self.assertTrue(review["reviewed_at"])
        self.assertIn("Visually reviewed", review["basis"])
        for source in (content_abu_dhabi.FIA_CAR_DISPLAY_PROCEDURE,
                       content_abu_dhabi.FIA_COMPETITION_VISA,
                       content_abu_dhabi.FIA_CIRCUIT_MAP,
                       content_abu_dhabi.FIA_RACE_DIRECTORS_NOTES,
                       content_abu_dhabi.FIA_SC2_SC1_LIMIT,
                       content_abu_dhabi.FIA_QUALIFYING_CLASSIFICATION,
                       content_abu_dhabi.FIA_UNSAFE_RELEASE_DECISION,
                       content_abu_dhabi.FIA_QUALIFYING_SC2_SC1,
                       content_abu_dhabi.FIA_QUALIFYING_DELETED_LAPS):
            self.assertRegex(review["fia_sha256"][source], r"^[0-9a-f]{64}$")
            self.assertTrue(any(doc["url"] == source for doc in media["documents"]))
        sc2_sc1_doc = next(
            doc for doc in media["documents"]
            if doc["url"] == content_abu_dhabi.FIA_SC2_SC1_LIMIT
        )
        self.assertEqual(
            review["fia_sha256"][content_abu_dhabi.FIA_SC2_SC1_LIMIT],
            sc2_sc1_doc["sha256"],
        )
        qualifying_doc = next(
            doc for doc in media["documents"]
            if doc["url"] == content_abu_dhabi.FIA_QUALIFYING_CLASSIFICATION
        )
        self.assertEqual(
            review["fia_sha256"][content_abu_dhabi.FIA_QUALIFYING_CLASSIFICATION],
            qualifying_doc["sha256"],
        )
        self.assertEqual([page["page"] for page in qualifying_doc["pages"]], [2])
        circuit_media = f1lib.render_fia_media(
            ctx, "circuit", pages["circuit"]["body"]
        )
        self.assertIn(sc2_sc1_doc["filename"], circuit_media)
        v2_doc = next(
            doc for doc in media["documents"]
            if doc["url"] == content_abu_dhabi.FIA_RACE_DIRECTORS_NOTES_V2
        )
        self.assertEqual(
            review["fia_sha256"][content_abu_dhabi.FIA_RACE_DIRECTORS_NOTES_V2],
            v2_doc["sha256"],
        )
        self.assertEqual(
            [page["page"] for page in v2_doc["pages"]],
            [2, 3, 4, 5, 6, 7],
        )
        self.assertIn(v2_doc["filename"], circuit_media)
        self.assertIn(
            "../assets/" + sc2_sc1_doc["pages"][0]["asset"],
            circuit_media,
        )
        self.assertIn(
            content_abu_dhabi.FIA_SC2_SC1_LIMIT + "#page=1",
            circuit_media,
        )
        for source in (
            content_abu_dhabi.FIA_PU_ELEMENTS_USED,
            content_abu_dhabi.FIA_CURFEW,
            content_abu_dhabi.FIA_SELF_SCRUTINEERING,
        ):
            document = next(doc for doc in media["documents"] if doc["url"] == source)
            self.assertEqual(review["fia_sha256"][source], document["sha256"])
            expected_pages = [2] if source == content_abu_dhabi.FIA_PU_ELEMENTS_USED else [1]
            self.assertEqual([page["page"] for page in document["pages"]], expected_pages)
            self.assertTrue(
                (Path(__file__).parent / "assets_src"
                 / document["pages"][0]["asset"]).is_file()
            )
        visa = next(doc for doc in media["documents"]
                    if doc["url"] == content_abu_dhabi.FIA_COMPETITION_VISA)
        self.assertEqual([page["page"] for page in visa["pages"]], list(range(2, 11)))

    def test_las_vegas_moments_cite_a_historic_race(self):
        ctx = next(ctx for ctx in build.season_gps() if ctx["dir"] == "las-vegas")
        ctx.update(status="future", results=[], extra={}, weather={}, weather_ok=False)

        moments = content_generic.build_pages(ctx, self.env)["moments"]["body"]

        self.assertIn("2023 — final-lap fight for second", moments)
        self.assertIn("Leclerc passed Sergio Perez on the final lap", moments)
        self.assertIn(
            "https://www.formula1.com/en/latest/article/"
            "verstappen-beats-leclerc-and-perez-to-victory-in-action-packed-las-vegas."
            "czJOEppYohzdjCwIugjwN",
            moments,
        )
        self.assertIn(
            "https://www.formula1.com/en/results/2023/races/1225/las-vegas/race-result",
            moments,
        )
        self.assertNotIn("A curated moments list", moments)

    def test_qatar_tyre_history_distinguishes_incidents_and_causes(self):
        ctx = next(ctx for ctx in build.season_gps() if ctx["dir"] == "qatar")
        ctx.update(status="future", results=[], extra={}, weather={}, weather_ok=False)
        body = content_qatar.build_pages(ctx, self.env)["tyres"]["body"]
        for driver in ("Valtteri Bottas", "Lando Norris", "George Russell",
                       "Nicholas Latifi", "Lewis Hamilton", "Carlos Sainz", "Isack Hadjar"):
            self.assertIn(driver, body)
        self.assertIn("not a complete\ninventory", body)
        self.assertIn("should not be attributed to that mirror debris", body)
        self.assertIn("Hadjar attributed\nit to a broken front wing", body)
        self.assertIn("not another named puncture", body)
        for url in (content_qatar.QATAR_2021_PUNCTURES, content_qatar.QATAR_2021_NORRIS_PUNCTURE,
                    content_qatar.QATAR_2021_PIRELLI_FINDINGS, content_qatar.QATAR_2023_TYRE_LIMIT,
                    content_qatar.QATAR_2024_TYRE_FAILURES, content_qatar.QATAR_2025_HADJAR_PUNCTURE):
            self.assertIn(url, body)

    def test_qatar_fia_scrutineering_report_is_scoped_to_its_compliance_finding(self):
        ctx = next(gp for gp in build.season_gps() if gp["dir"] == "qatar")
        ctx.update(status="live", results=[], extra={}, weather={}, weather_ok=False)
        pages = content_qatar.build_pages(ctx, self.env)
        for slug in ("powerunit", "notes"):
            body = " ".join(pages[slug]["body"].split())
            self.assertIn(content_qatar.FIA_QATAR_FP1_FP2_SCRUTINEERING, body)
            self.assertIn(content_qatar.FIA_QATAR_P3_QUALIFYING_SCRUTINEERING, body)
            self.assertIn("found compliant with the 2026 Technical Regulations", body)
            self.assertIn("Car 12 was weighed after", body)
            self.assertIn("no mass or separate finding about that weighing", body)
            self.assertIn("Documents 25 and 37", body)
            self.assertIn("pressure measurements or car weights", body)
            self.assertIn(content_qatar.FIA_QATAR_RACE_SCRUTINEERING, body)
            self.assertIn("FIA Document 49, race scrutineering", body)
            self.assertIn("0.7-litre sample", body)
            self.assertIn("minimum 770 kg weight", body)
            self.assertIn("not a reported defect or power-unit change", body)
        powerunit = " ".join(pages["powerunit"]["body"].split())
        for team, version in (
            ("McLaren Mastercard F1 Team", "SR1844"),
            ("Mercedes-AMG PETRONAS Formula One Team", "SR1844"),
            ("Oracle Red Bull Racing", "SR1843"),
            ("Scuderia Ferrari HP", "SR1843"),
            ("Atlassian Williams Racing", "SR1844"),
            ("VISA Cash App Racing Bulls Formula One Team", "SR1844"),
            ("Aston Martin Aramco Formula One Team", "SR1843"),
            ("TGR Haas F1 Team", "SR1843"),
            ("Audi Revolut F1 Team", "SR1843"),
            ("BWT Alpine Formula One Team", "SR1844"),
            ("Cadillac Formula 1 Team", "SR1843"),
        ):
            self.assertIn(team, powerunit)
            self.assertIn(version, powerunit)
        self.assertIn("not a PU element change or performance claim", powerunit)

    def test_qatar_post_race_inspection_reports_compliance_and_flags_classification_conflict(self):
        ctx = next(gp for gp in build.season_gps() if gp["dir"] == "qatar")
        ctx.update(status="past", results=[], extra={}, weather={}, weather_ok=False)
        pages = content_qatar.build_pages(ctx, self.env)

        for slug in ("reliability", "notes"):
            body = " ".join(pages[slug]["body"].split())
            self.assertIn(content_qatar.FIA_QATAR_POST_RACE_CHECKS, body)
            self.assertIn("all inspected components were found compliant", body)
            self.assertIn("car 27 12th and car 05 10th", body)
            self.assertIn("sampling description conflicts", body)
            self.assertIn("this technical report does not itself issue a penalty", body)
            self.assertIn(content_qatar.FIA_QATAR_FINAL_RACE_CLASSIFICATION, body)
        self.assertNotIn(
            content_qatar.FIA_QATAR_POST_RACE_CHECKS,
            pages["penalties"]["body"],
        )

    def test_qatar_nomination_and_history_are_source_scoped(self):
        ctx = next(ctx for ctx in build.season_gps() if ctx["dir"] == "qatar")
        ctx.update(status="future", results=[], extra={}, weather={}, weather_ok=False)
        pages = content_qatar.build_pages(ctx, self.env)
        self.assertIn("C1 Hard / C2 Medium / C3 Soft", pages["tyres"]["body"])
        self.assertIn(
            "This is the compound selection, not a driver-by-driver remaining-set inventory.",
            pages["tyres"]["body"],
        )
        self.assertNotIn("or an FIA-mandated set", pages["tyres"]["body"])
        self.assertIn(content_qatar.PIRELLI_NOMINATION, pages["tyres"]["body"])
        self.assertIn(content_qatar.PIRELLI_TYRE_LIMIT, pages["tyres"]["body"])
        self.assertIn(content_qatar.QATAR_TYRE_LIMIT_EXPLAINER, pages["tyres"]["body"])
        self.assertIn(
            "The FIA's Qatar power-unit map is published and reviewed",
            pages["overview"]["body"],
        )
        self.assertNotIn(
            "event document remains unverified",
            pages["overview"]["body"],
        )
        self.assertNotIn(
            "Any FIA-mandated stint limit turns the race into a fixed-stop sprint",
            pages["overview"]["body"],
        )
        self.assertIn(
            f'src="../assets/{content_qatar.QATAR_TYRE_PREVIEW}"',
            pages["tyres"]["body"],
        )
        self.assertTrue(
            (Path(__file__).parent / "assets_src" / content_qatar.QATAR_TYRE_PREVIEW).is_file()
        )
        preview_asset = ctx["ref"]["tyre_preview_asset"]
        self.assertIn(f'src="../assets/{preview_asset}"', pages["tyres"]["body"])
        self.assertEqual(
            pages["tyres"]["body"].count(f'src="../assets/{preview_asset}"'), 1
        )
        self.assertIn(ctx["ref"]["tyre_preview_source"], pages["tyres"]["body"])
        self.assertEqual(preview_asset, "pirelli-qatar-2026-full-preview.webp")

        self.assertIn(
            "Document 37 says the P3 and qualifying starting-pressure checks were compliant",
            " ".join(pages["tyres"]["body"].split()),
        )
        self.assertIn(
            "Pirelli's separate 24 November event infographic prints expected stabilized",
            pages["tyres"]["body"],
        )
        self.assertIn(
            "Pirelli's graphic lists 26.5 seconds average pit-stop time loss",
            pages["tyres"]["body"],
        )
        self.assertTrue(
            (Path(__file__).parent / "assets_src" / preview_asset).is_file()
        )
        self.assertIn(
            "Full, uncropped Qatar 2026 compound and mandatory-set graphic",
            pages["tyres"]["body"],
        )
        self.assertIn(content_qatar.FIA_QATAR_TYRE_NOTES, pages["tyres"]["body"])
        tyre_preview_start = pages["tyres"]["body"].index(
            f'<figure class="circuit-fig">\n<img class="circuit-img tyre-preview-img" '
            f'src="../assets/{content_qatar.QATAR_TYRE_PREVIEW}"'
        )
        tyre_preview_end = pages["tyres"]["body"].index(
            "</figure>", tyre_preview_start
        ) + len("</figure>")
        self.assertNotIn(
            content_qatar.FIA_QATAR_TYRE_NOTES,
            pages["tyres"]["body"][tyre_preview_start:tyre_preview_end],
        )
        self.assertIn(
            f'href="{content_qatar.FIA_QATAR_TYRE_NOTES}#page=2"',
            pages["tyres"]["body"],
        )
        v2_pirelli_pdf = {
            "filename": "2026_qatar_grand_prix_-_competition_notes_-_pirelli_preview_v2.pdf",
            "url": content_qatar.FIA_QATAR_TYRE_NOTES,
            "pages": [{
                "page": 2,
                "asset": "fia-qatar-49af81e4d201-9c75c27bbcd9da52-p2.png",
            }],
            "fetched_at": "2026-11-28T11:25:06+00:00",
        }
        with patch.object(
            f1lib,
            "_load_fia_record",
            return_value={"documents": [v2_pirelli_pdf], "errors": []},
        ):
            tyre_gallery = f1lib.render_fia_media(
                ctx, "tyres", pages["tyres"]["body"]
            )
        self.assertIn(
            'src="../assets/fia-qatar-49af81e4d201-9c75c27bbcd9da52-p2.png"',
            tyre_gallery,
        )
        self.assertIn(
            "The FIA's official Qatar competition notes",
            pages["tyres"]["body"],
        )
        self.assertNotIn(
            "not a transcription from the FIA event listing",
            pages["tyres"]["body"],
        )
        self.assertIn(
            "<th>Slicks</th><td>29.0</td><td>&gt;=30.0</td><td>-2.75 degrees</td>"
            "<td>27.5</td><td>&gt;=28.5</td><td>-1.50 degrees</td>",
            pages["tyres"]["body"],
        )
        self.assertIn(
            "<th>Intermediates</th><td>30.0</td><td>&gt;=31.0</td><td>-3 degrees</td>"
            "<td>27.5</td><td>&gt;=28.5</td><td>-2 degrees</td>",
            pages["tyres"]["body"],
        )
        self.assertIn(
            "<th>Wets</th><td>28.5</td><td>&gt;=31.0</td><td>-3 degrees</td>"
            "<td>25.5</td><td>&gt;=28.5</td><td>-2 degrees</td>",
            pages["tyres"]["body"],
        )
        self.assertIn("subject to change after FP2", pages["tyres"]["body"])
        self.assertIn(
            "Pirelli's graphic lists 26.5 seconds average pit-stop time loss",
            pages["tyres"]["body"],
        )
        self.assertIn(
            "not a driver-by-driver remaining-set inventory",
            " ".join(pages["tyres"]["body"].split()),
        )
        self.assertIn("27-lap maximum stint per set", pages["tyres"]["body"])
        self.assertIn(content_qatar.QATAR_TYRE_STRATEGY, pages["tyres"]["body"])
        tyre_text = " ".join(pages["tyres"]["body"].split())
        self.assertIn("three C2 Medium and eight C3 Soft sets", tyre_text)
        self.assertIn("four C2 Medium and seven C3 Soft", tyre_text)
        self.assertIn("is accessible again on 27 November", tyre_text)
        self.assertNotIn("article URLs currently returns 404", pages["tyres"]["body"])
        self.assertNotIn("cannot currently be verified", pages["tyres"]["body"])
        self.assertIn(
            "the published allocation discrepancy remains unresolved",
            tyre_text,
        )
        self.assertIn("A lap started but not completed counts in full", tyre_text)
        self.assertIn("reconnaissance and formation laps before the start", tyre_text)
        self.assertIn("post-session laps to return to the pits and practice-start laps", tyre_text)
        self.assertIn("earliest safe opportunity after it reopens", tyre_text)
        self.assertIn("Virtual Safety Car", pages["tyres"]["body"].replace("\n", " "))
        self.assertIn("Document 14 V3, page 7", pages["tyres"]["body"])
        self.assertIn(content_qatar.QATAR_TYRE_ALLOCATION, pages["tyres"]["body"])
        self.assertIn(content_qatar.QATAR_TYRE_LIMIT, pages["tyres"]["body"])
        self.assertIn(content_qatar.QATAR_TYRE_LIMIT_EXPLAINER, pages["notes"]["body"])
        self.assertNotIn("remains unverified", pages["tyres"]["body"])
        self.assertIn(content_qatar.QATAR_TYRE_LIMIT, pages["notes"]["body"])
        self.assertIn("Virtual Safety Car", pages["notes"]["body"].replace("\n", " "))
        self.assertNotIn(
            "Session-by-session commentary notes: awaiting",
            pages["notes"]["body"],
        )
        self.assertNotIn("Pirelli's compound allocation: awaiting", pages["tyres"]["body"])
        self.assertIn("1:22.400", pages["overview"]["body"])
        self.assertIn(content_qatar.FIA_QATAR_FP3_CLASSIFICATION, pages["overview"]["body"])
        self.assertIn("FIA Document 29, Free Practice 3", pages["penalties"]["body"])
        self.assertIn("ten lap times across nine drivers", pages["penalties"]["body"])
        self.assertIn("270 km/h higher-speed threshold at T8–T9",
                      pages["powerunit"]["body"])
        self.assertIn("4,450 m to 4,500 m", pages["powerunit"]["body"])
        self.assertIn(content_qatar.FIA_QATAR_POWER_UNIT, pages["powerunit"]["body"])
        self.assertIn(content_qatar.CAMARA_QATAR_ANNOUNCEMENT, pages["rookies"]["body"])
        self.assertIn("22 race drivers", pages["rookies"]["body"])
        self.assertIn(
            "not an additional race entrant",
            pages["rookies"]["body"].replace("\n", " "),
        )
        self.assertIn(content_qatar.QATAR_FP1_ANNOUNCEMENT, pages["rookies"]["body"])
        notes_body = " ".join(pages["notes"]["body"].split())
        self.assertIn(content_qatar.QATAR_FP1_ANNOUNCEMENT, notes_body)
        self.assertIn("Jak Crawford drove Alonso's car in Qatar FP1",
                      notes_body)
        rookies_body = " ".join(pages["rookies"]["body"].split())
        self.assertIn("drove Fernando Alonso's car in Friday's session; Alonso returned for FP2",
                      rookies_body)
        self.assertNotIn("Rookie FP1 line-ups for this round: awaiting",
                         rookies_body)
        self.assertNotIn("Reserve or replacement driver changes", pages["rookies"]["body"])
        self.assertIn(content_qatar.QATAR_LINDBLAD_FOLLOWUP,
                      pages["rookies"]["body"])
        self.assertIn("Lindblad reflects on his Las Vegas retirement",
                      pages["rookies"]["body"])
        schedule_body = " ".join(pages["schedule"]["body"].split())
        self.assertIn("19:00 local (18:00 Tallinn)", schedule_body)
        self.assertNotIn("19:00 local (16:00 Tallinn)", schedule_body)
        self.assertIn(content_qatar.CAMARA_QATAR_ANNOUNCEMENT, pages["teams"]["body"])
        self.assertIn(content_qatar.QATAR_RACE_WEEK_STORYLINES, pages["teams"]["body"])
        self.assertIn(content_qatar.FIA_VEGAS_LECLERC_COLLISION, pages["teams"]["body"])
        self.assertIn(content_qatar.BEARMAN_HAAS_SEAT, pages["teams"]["body"])
        self.assertIn(content_qatar.HAAS_BEARMAN_ANNOUNCEMENT, pages["teams"]["body"])
        self.assertIn(content_qatar.HAAS_BEARMAN_ANNOUNCEMENT, pages["notes"]["body"])
        self.assertIn("signed a new deal to continue with the team in 2027",
                      " ".join(pages["teams"]["body"].split()))
        for slug in ("teams", "notes"):
            body = " ".join(pages[slug]["body"].split())
            self.assertIn("front-wing failure", body)
            self.assertIn("remains under investigation", body)
            self.assertIn("reinforced the assembly for Qatar", body)
            self.assertIn(content_qatar.QATAR_THURSDAY_PRESS_CONFERENCE, body)
            self.assertIn(content_qatar.QATAR_RUSSELL_VERSTAPPEN_FOLLOWUP, body)
            self.assertIn("quite amusing", body)
            self.assertIn(content_qatar.QATAR_FERRARI_FOLLOWUP, body)
            self.assertIn("securing second in the Constructors' Championship", body)
            self.assertIn("remain free to race", body)
            self.assertIn("denying a contractual number-one clause", body)
            self.assertIn(content_qatar.LECLERC_PENALTY_REPORT, body)
            self.assertNotIn("footnote discrepancy remains unresolved", body)
        self.assertNotIn("expectation, not a formal announcement",
                         pages["teams"]["body"])
        self.assertNotIn("Team-by-team weekend storylines: awaiting", pages["teams"]["body"])
        for slug in ("teams", "notes"):
            self.assertIn("Honda checks Alonso's reported Las Vegas engine problem", pages[slug]["body"])
            self.assertIn("had not identified an\nengine issue", pages[slug]["body"])
            self.assertIn(content_qatar.QATAR_MERCEDES_ENERGY_FOLLOWUP, pages[slug]["body"])
        self.assertIn(
            "Qatar FIA filing: Audi declares one front-corner update",
            pages["teams"]["body"],
        )
        self.assertIn(content_qatar.QATAR_RACE_WEEK_STORYLINES, pages["notes"]["body"])
        self.assertIn(content_qatar.QATAR_2025_RACE, pages["moments"]["body"])
        self.assertIn(content_qatar.PIRELLI_TYRE_LIMIT, pages["moments"]["body"])
        self.assertNotIn("A curated moments list", pages["moments"]["body"])
        briefing = json.loads(
            (Path(__file__).parent / "data/qatar/news_highlights.json").read_text()
        )
        self.assertEqual(briefing["through_session"], "Race")
        self.assertEqual(len(briefing["items"]), 5)
        stories = {item["topic"]: item for item in briefing["items"]}
        self.assertEqual(
            set(stories),
            {"Session outcome", "Ferrari team agreement", "Start safety", "Raceability",
             "Championship picture"},
        )
        ferrari = stories["Ferrari team agreement"]
        self.assertIn("The agreement remains private", ferrari["summary"])
        self.assertIn("Hamilton's pass normal", ferrari["summary"])
        self.assertTrue(any("leclerc-rows-back" in source["url"]
                            for source in ferrari["sources"]))
        self.assertTrue(any("leclerc-hints-hamilton" in source["url"]
                            for source in ferrari["sources"]))
        safety = stories["Start safety"]
        self.assertIn("FIA and circuit reviewed the incident", safety["summary"])
        self.assertTrue(any("fia-reinforces-procedures-after-qatar" in source["url"]
                            for source in safety["sources"]))
        raceability = stories["Raceability"]
        self.assertIn("Norris and Oliver Bearman", raceability["summary"])
        self.assertTrue(any("overtaking-is-impossible" in source["url"]
                            for source in raceability["sources"]))
        session = stories["Session outcome"]
        self.assertIn("won by 31.476 seconds", session["summary"])
        self.assertIn("Arvid Lindblad hit a brake board on Lap 1", session["summary"])
        self.assertIn("damaging Russell's floor", session["summary"])
        self.assertIn("gravel from Isack Hadjar's Lap 1 run-wide damaged Max Verstappen",
                      session["summary"])
        self.assertIn("front wing, sidepod and rear wing", session["summary"])
        self.assertNotIn("linked Russell's car damage to gravel from Isack Hadjar",
                         session["summary"])
        self.assertNotIn("rival front-wing dive plane", session["summary"])
        session_sources = {source["url"] for source in session["sources"]}
        self.assertIn(
            "https://www.formula1.com/en/latest/article/"
            "antonelli-wins-qatar-grand-prix-as-car-damage-denies-mercedes-team-mate-russell-a-shot-at-victory."
            "61oCN0LccWDDdxuxJJo8nT",
            session_sources,
        )
        self.assertIn(
            "https://www.formula1.com/en/latest/article/"
            "it-shouldnt-have-been-that-way-russell-reacts-to-damage-ruining-his-victory-chances-in-qatar-grand-prix."
            "27NCSQqwFbiohFvxhmRaAB",
            session_sources,
        )
        self.assertIn(
            "https://www.formula1.com/en/results/2026/races/1301/qatar/race-result",
            session_sources,
        )
        self.assertTrue(any("an-unfortunate-sequence-mekies-clarifies" in url
                            for url in session_sources))
        self.assertNotIn(
            "preview",
            " ".join(item["title"] for item in briefing["items"]).casefold(),
        )
        championship = stories["Championship picture"]
        self.assertIn("Ferrari secured Teams' P2", championship["summary"])
        self.assertIn("tied on 456 for third", championship["summary"])
        self.assertIn("Racing Bulls ahead of Alpine 116–87", championship["summary"])
        self.assertIn("Haas ahead of Audi 31–29", championship["summary"])
        self.assertTrue(any(
            source["url"] == "https://www.formula1.com/en/results/2026/team"
            for source in championship["sources"]
        ))
        review = json.loads(
            (Path(__file__).parent / "data/qatar/coverage_review.json").read_text()
        )
        media = json.loads(
            (Path(__file__).parent / "data/qatar/fia_media.json").read_text()
        )
        media_hashes = {doc["url"]: doc["sha256"] for doc in media["documents"]}
        self.assertTrue(review["fia_sha256"])
        for url, digest in review["fia_sha256"].items():
            self.assertEqual(digest, media_hashes.get(url), url)
        vegas_briefing = json.loads(
            (Path(__file__).parent / "data/las-vegas/news_highlights.json").read_text()
        )
        self.assertTrue(any(
            item["topic"] == "Ferrari collision"
            and item["date"] == "2026-11-26"
            and "remain free to race" in item["summary"]
            and any(s["url"] == content_qatar.QATAR_FERRARI_FOLLOWUP
                    for s in item["sources"])
            for item in vegas_briefing["items"]
        ))
        self.assertTrue(any(
            item["topic"] == "Lindblad retirement"
            and item["date"] == "2026-11-26"
            and any(s["url"] == "https://www.formula1.com/en/latest/article/"
                    "lindblad-left-trying-to-hold-back-tears-after-las-vegas-spin-as-he-reflects-on-emotional-social-media-post."
                    "6eGFigwGZhsbeR31PHHf4j"
                    for s in item["sources"])
            for item in vegas_briefing["items"]
        ))
        self.assertNotIn(
            "not the event prescription",
            " ".join(item["summary"] for item in briefing["items"]),
        )
        self.assertIn(content_qatar.QATAR_ANTONELLI_QUALIFYING,
                      pages["tyres"]["body"])
        self.assertNotIn(
            "official FP2 result table currently says no results",
            " ".join(item["why_it_matters"] for item in briefing["items"]),
        )
        self.assertIn(content_qatar.QATAR_TYRE_WEAR_REPORT, pages["tyres"]["body"])
        self.assertIn("Document 25", pages["tyres"]["body"])
        self.assertIn("Documents 25 and", pages["tyres"]["body"])
        self.assertIn("FIA Document 37, page 3", pages["tyres"]["body"])
        self.assertNotIn("not a post-FP2 reaffirmation", pages["tyres"]["body"])
        self.assertNotIn("through Document 23", pages["tyres"]["body"])
        self.assertIn("Friday tyre-wear review", pages["tyres"]["body"])
        self.assertNotIn(
            "Long-run degradation data: awaiting a verified update",
            pages["tyres"]["body"],
        )
        self.assertNotIn(
            "official FP2 result table currently says no results",
            " ".join(item["why_it_matters"] for item in briefing["items"]),
        )
        vegas_briefing = json.loads(
            (Path(__file__).parent / "data/las-vegas/news_highlights.json").read_text()
        )
        self.assertTrue(any(
            item["topic"] == "Ferrari collision"
            and item["date"] == "2026-11-26"
            and "remain free to race" in item["summary"]
            and any(s["url"] == content_qatar.QATAR_FERRARI_FOLLOWUP
                    for s in item["sources"])
            for item in vegas_briefing["items"]
        ))
        self.assertTrue(any(
            item["topic"] == "Lindblad retirement"
            and item["date"] == "2026-11-26"
            and any(s["url"] == "https://www.formula1.com/en/latest/article/"
                    "lindblad-left-trying-to-hold-back-tears-after-las-vegas-spin-as-he-reflects-on-emotional-social-media-post."
                    "6eGFigwGZhsbeR31PHHf4j"
                    for s in item["sources"])
            for item in vegas_briefing["items"]
        ))
        self.assertNotIn(
            "not the event prescription",
            " ".join(item["summary"] for item in briefing["items"]),
        )

    def test_qatar_post_qualifying_strategy_uses_current_pirelli_guidance(self):
        ctx = next(ctx for ctx in build.season_gps() if ctx["dir"] == "qatar")
        ctx.update(status="future", results=[], extra={}, weather={}, weather_ok=False)
        pages = content_qatar.build_pages(ctx, self.env)
        for slug in ("tyres", "notes"):
            body = " ".join(pages[slug]["body"].split())
            self.assertIn(content_qatar.QATAR_PIRELLI_QUALIFYING_STRATEGY, body)
            self.assertIn("two stints on C1 Hard and one on C2 Medium", body)
            self.assertIn("no stint order or lap windows", body)
        self.assertIn(
            "pre-race projections, not observed race stints",
            " ".join(pages["overview"]["body"].split()),
        )
        self.assertNotIn("Qatar Race: provisional classification",
                         pages["overview"]["body"])
        self.assertIn(
            "Formula1.com's pre-weekend allocation reports conflict; neither is a remaining-set inventory",
            " ".join(pages["tyres"]["body"].split()),
        )
        self.assertNotIn("22:20 UTC", pages["tyres"]["body"])
        self.assertIn(
            "latest public-feed status and access restrictions are shown",
            " ".join(pages["tyres"]["body"].split()),
        )
        self.assertNotIn("could stop after laps 19 and 38", pages["tyres"]["body"])
        self.assertIn("Formula1.com / Pirelli", pages["tyres"]["body"])
        self.assertIn(
            "FIA Document 13 V2 remains the latest numerical pressure prescription",
            " ".join(pages["tyres"]["body"].split()),
        )
        review = json.loads(
            (Path(__file__).parent / "data/qatar/coverage_review.json").read_text()
        )["race_strategy"]
        self.assertIn(content_qatar.QATAR_PIRELLI_QUALIFYING_STRATEGY, review["sources"])
        self.assertIn("two C1 Hard stints and one C2 Medium", review["basis"])

    def test_qatar_race_result_and_deleted_laps_are_interpreted(self):
        ctx = next(ctx for ctx in build.season_gps() if ctx["dir"] == "qatar")
        ctx.update(
            status="past",
            results=[{
                "label": "Race",
                "headers": ["Pos.", "Driver", "Time / Gap"],
                "rows": [
                    ["1", "Kimi Antonelli ANT", "1:23:58.209"],
                    ["2", "George Russell RUS", "+31.476s"],
                    ["3", "Oscar Piastri PIA", "+33.017s"],
                ],
            }],
            extra={}, weather={}, weather_ok=False,
        )
        pages = content_qatar.build_pages(ctx, self.env)
        overview = " ".join(pages["overview"]["body"].split())
        penalties = " ".join(pages["penalties"]["body"].split())
        notes = " ".join(pages["notes"]["body"].split())
        self.assertIn("Qatar Race: final classification", overview)
        self.assertNotIn("Qatar Race: provisional classification", overview)
        for driver in ("Kimi Antonelli ANT", "George Russell RUS", "Oscar Piastri PIA"):
            self.assertIn(driver, overview)
        self.assertIn(content_qatar.QATAR_RACE_RESULT, overview)
        self.assertIn(
            content_qatar.FIA_QATAR_FINAL_RACE_CLASSIFICATION + "#page=2",
            overview,
        )
        self.assertIn(
            content_qatar.FIA_QATAR_PROVISIONAL_RACE_CLASSIFICATION + "#page=2",
            overview,
        )
        self.assertIn(content_qatar.FIA_QATAR_CHAMPIONSHIP_POINTS + "#page=2", overview)
        self.assertIn(content_qatar.FIA_QATAR_CHAMPIONSHIP_POINTS + "#page=3", overview)
        self.assertIn("he retired after 12 laps with damage", overview)
        self.assertIn(content_qatar.QATAR_RACING_BULLS_CONTACT, overview)
        self.assertIn("Stewards: no further action on Lawson–Lindblad contact", penalties)
        self.assertIn(content_qatar.QATAR_RACING_BULLS_CONTACT, penalties)
        self.assertIn("six stints at the 27-lap cap", overview)
        for page in (overview, notes):
            self.assertIn("18 C2 Medium starters", page)
            self.assertIn("20 first stints on C2", page)
            self.assertIn(
                "Colapinto and Perez as the only C1 Hard starters",
                page,
            )
            self.assertIn(content_qatar.QATAR_F1_RACE_REPORT, page)
        self.assertIn(
            "Qatar Race: observed tyre strategy",
            " ".join(pages["tyres"]["body"].split()),
        )
        tyres = pages["tyres"]["body"]
        normalized_tyres = " ".join(tyres.split())
        self.assertIn(content_qatar.QATAR_PIRELLI_RACE_REPORT, tyres)
        self.assertIn("degradation within manageable levels", normalized_tyres)
        self.assertIn(
            "pit-in lap markers for each listed driver", normalized_tyres
        )
        self.assertIn("18 drivers started on C2 Medium", normalized_tyres)
        self.assertIn(
            "20 first stints on C2",
            normalized_tyres,
        )
        self.assertIn(
            "Colapinto and Perez were the only C1 Hard starters, consistent with "
            "20 Medium and two Hard starts",
            normalized_tyres,
        )
        self.assertIn(content_qatar.QATAR_F1_RACE_REPORT, tyres)
        for asset, source in (
            (
                content_qatar.QATAR_PIRELLI_RACE_STINTS_ASSET,
                content_qatar.QATAR_PIRELLI_RACE_STINTS_IMAGE,
            ),
            (
                content_qatar.QATAR_PIRELLI_RACE_PIT_STOPS_ASSET,
                content_qatar.QATAR_PIRELLI_RACE_PIT_STOPS_IMAGE,
            ),
        ):
            self.assertIn(asset, tyres)
            self.assertIn(source, tyres)
            self.assertTrue((Path(build.ROOT) / "assets_src" / asset).is_file())
        review = json.loads(
            (Path(__file__).parent / "data/qatar/coverage_review.json").read_text()
        )
        strategy_review = review["race_strategy"]
        self.assertIn(
            content_qatar.QATAR_PIRELLI_RACE_REPORT, strategy_review["sources"]
        )
        self.assertIn(
            content_qatar.QATAR_PIRELLI_RACE_STINTS_IMAGE,
            strategy_review["sources"],
        )
        self.assertIn(
            content_qatar.QATAR_PIRELLI_RACE_PIT_STOPS_IMAGE,
            strategy_review["sources"],
        )
        self.assertIn(
            "all three podium drivers first stopped on lap 11",
            strategy_review["basis"],
        )
        self.assertIn("14 lap-time deletions", penalties)
        self.assertIn("one entry marked PIT", penalties)
        self.assertIn("Turns 4, 5, 10, 13, 14 and 15", penalties)
        self.assertIn("no grid or points penalty", penalties)
        self.assertIn("Qatar Doc 48", penalties)
        self.assertIn("€30,000", penalties)
        self.assertIn("€20,000 is suspended for 12 months", penalties)
        self.assertIn("not a driver grid penalty", penalties)
        self.assertNotIn("a separate decision remains pending", penalties)
        self.assertIn(content_qatar.FIA_QATAR_STROLL_DECISION + "#page=1", penalties)
        doc48_row = next(
            row for row in re.findall(r"<tr>(.*?)</tr>", pages["penalties"]["body"], re.S)
            if "Qatar Doc 48" in row
        )
        self.assertIn('class="penalty-document"', doc48_row)
        self.assertIn(content_qatar.FIA_QATAR_STROLL_DECISION, doc48_row)
        self.assertIn("FIA Document 48, Race", notes)
        self.assertIn(content_qatar.FIA_QATAR_STROLL_SUMMONS + "#page=1", notes)
        self.assertIn(
            content_qatar.FIA_QATAR_RACE_DELETED_LAP_TIMES + "#page=3",
            notes,
        )
        self.assertNotIn("For Sunday's 19:00 Lusail start", pages["schedule"]["body"])

    def test_qatar_curfew_report_is_no_action_not_a_driver_penalty(self):
        ctx = next(ctx for ctx in build.season_gps() if ctx["dir"] == "qatar")
        ctx.update(status="future", results=[], extra={}, weather={}, weather_ok=False)
        pages = content_qatar.build_pages(ctx, self.env)
        source = content_qatar.FIA_QATAR_CURFEW

        for slug in ("schedule", "notes", "penalties"):
            self.assertIn("Document 10", pages[slug]["body"])
            self.assertIn("no action should be taken", pages[slug]["body"])
            self.assertIn(source, pages[slug]["body"])
        self.assertIn("not a driver penalty", pages["penalties"]["body"])

        receipt = json.loads(
            (Path(__file__).parent / "data/qatar/coverage_review.json").read_text()
        )
        self.assertEqual(
            receipt["fia_sha256"][source],
            "0e2a99f3ec983dfbfe5a66530f5cb2945adf3915f4b909f494cc3bd3cb3b9f10",
        )

    def test_qatar_latest_fia_procedures_are_reviewed_and_source_bound(self):
        ctx = next(ctx for ctx in build.season_gps() if ctx["dir"] == "qatar")
        ctx.update(status="live", results=[], extra={}, weather={}, weather_ok=False)
        pages = content_qatar.build_pages(ctx, self.env)
        receipt = json.loads(
            (Path(__file__).parent / "data/qatar/coverage_review.json").read_text()
        )
        media = json.loads(
            (Path(__file__).parent / "data/qatar/fia_media.json").read_text()
        )
        media_hashes = {doc["url"]: doc["sha256"] for doc in media["documents"]}

        for slug in ("schedule", "notes"):
            body = pages[slug]["body"]
            self.assertIn("Document 26", body)
            self.assertIn("Document 27", body)
            self.assertIn(content_qatar.FIA_QATAR_POST_QUALIFYING + "#page=2", body)
            self.assertIn(content_qatar.FIA_QATAR_POST_QUALIFYING + "#page=4", body)
            self.assertIn(content_qatar.FIA_QATAR_CURFEW_27 + "#page=1", body)
            self.assertIn("time offsets do not align", body)
        self.assertIn("Document 27", pages["penalties"]["body"])
        self.assertIn(
            "no driver penalty",
            " ".join(pages["penalties"]["body"].split()),
        )

        for source in (
            content_qatar.FIA_QATAR_POST_QUALIFYING,
            content_qatar.FIA_QATAR_CURFEW_27,
        ):
            self.assertEqual(receipt["fia_sha256"][source], media_hashes[source])

    def test_qatar_pirelli_artwork_does_not_hide_fia_page_two(self):
        ctx = next(ctx for ctx in build.season_gps() if ctx["dir"] == "qatar")
        ctx.update(status="live", results=[], extra={}, weather={}, weather_ok=False)
        body = content_qatar.build_pages(ctx, self.env)["tyres"]["body"]
        preview = f'src="../assets/{content_qatar.QATAR_TYRE_PREVIEW}"'
        image_start = body.index(preview)
        figure_start = body.rfind("<figure", 0, image_start)
        figure_end = body.index("</figure>", image_start) + len("</figure>")

        self.assertNotIn(
            content_qatar.FIA_QATAR_TYRE_NOTES,
            body[figure_start:figure_end],
        )
        self.assertIn(
            f'href="{content_qatar.FIA_QATAR_TYRE_NOTES}#page=2"',
            body,
        )
        media = json.loads(
            (Path(__file__).parent / "data/qatar/fia_media.json").read_text()
        )
        document = next(
            item for item in media["documents"]
            if item["url"] == content_qatar.FIA_QATAR_TYRE_NOTES
        )
        page_two_asset = next(
            page["asset"] for page in document["pages"] if page["page"] == 2
        )
        gallery = f1lib.render_fia_media(ctx, "tyres", body)
        self.assertIn(f'src="../assets/{page_two_asset}"', gallery)

    def test_qatar_covers_published_fia_cost_cap_agreements(self):
        ctx = next(ctx for ctx in build.season_gps() if ctx["dir"] == "qatar")
        ctx.update(status="future", results=[], extra={}, weather={}, weather_ok=False)
        pages = content_qatar.build_pages(ctx, self.env)

        for slug in ("news", "teams", "notes"):
            body = pages[slug]["body"]
            self.assertIn("11 team submissions", body)
            self.assertIn("10 teams that raced in 2025 plus newcomer Cadillac", body)
            self.assertIn("£627,000 (0.48%)", body)
            self.assertIn("1.5 percentage points", body)
            self.assertIn("90% becomes 88.5%", body)
            self.assertIn("no sporting advantage", body)
            self.assertIn("no sporting penalty", body)
            self.assertIn("not a Qatar grid or race penalty", body)
            for source in (
                content_qatar.FIA_COST_CAP_REVIEW,
                content_qatar.FIA_WILLIAMS_ABA,
                content_qatar.FIA_WILLIAMS_ABA_SUMMARY,
                content_qatar.FIA_ALPINE_ABA,
                content_qatar.FIA_ALPINE_ABA_SUMMARY,
                content_qatar.F1_COST_CAP_REPORT,
            ):
                self.assertIn(source, body)

    def test_qatar_penalties_include_las_vegas_carryover_in_its_source_reader(self):
        ctx = next(ctx for ctx in build.season_gps() if ctx["dir"] == "qatar")
        ctx.update(status="future", results=[], extra={}, weather={}, weather_ok=False)
        page = content_qatar.build_pages(ctx, self.env)["penalties"]["body"]
        row = next(
            match.group(1)
            for match in re.finditer(r"<tr>(.*?)</tr>", page, re.S)
            if ">Las Vegas Doc 61</a>" in match.group(1)
        )
        self.assertIn("Sergio Perez", row)
        self.assertIn("Rafael Câmara", row)
        self.assertIn("five grid places", row)
        self.assertIn(content_qatar.PEREZ_PENALTY, row)
        self.assertIn('<details class="penalty-document"', row)
        self.assertIn("data-document-reader", row)
        self.assertIn("fia-las-vegas-132895e7c355-8555a89b68a9be62-p1.png", row)
        self.assertIn("fia-las-vegas-132895e7c355-8555a89b68a9be62-p2.png", row)
        self.assertIn(content_qatar.PEREZ_PENALTY_ARTICLE, page)
        self.assertIn("This is not a Qatar ruling", page)

    def test_qatar_car_display_and_doc5_summons_are_source_bound(self):
        ctx = next(ctx for ctx in build.season_gps() if ctx["dir"] == "qatar")
        ctx.update(status="future", results=[], extra={}, weather={}, weather_ok=False)
        pages = content_qatar.build_pages(ctx, self.env)

        upgrades = pages["upgrades"]["body"]
        self.assertIn("FIA car-display procedure — Document 4", upgrades)
        self.assertIn("not team upgrade declarations", upgrades)
        self.assertIn("distinct from the car-presentation submissions", upgrades)
        self.assertIn(content_qatar.FIA_QATAR_CAR_PRESENTATION, upgrades)
        self.assertNotIn("awaiting a verified update", upgrades)
        self.assertNotIn("Upgrade packages brought to this round", pages["upgrades"]["sub"])
        self.assertIn(content_qatar.FIA_QATAR_CAR_DISPLAY, upgrades)
        self.assertIn(content_qatar.FIA_QATAR_CAR_DISPLAY, pages["schedule"]["body"])
        self.assertIn(content_qatar.FIA_QATAR_CAR_DISPLAY, pages["notes"]["body"])

        penalties = pages["penalties"]["body"]
        row = next(
            match.group(1)
            for match in re.finditer(r"<tr>(.*?)</tr>", penalties, re.S)
            if ">Qatar Doc 5</a>" in match.group(1)
        )
        self.assertIn("Sergio Perez", row)
        self.assertIn("Alleged late attendance", row)
        self.assertIn("not a finding or penalty", row)
        self.assertIn(content_qatar.FIA_QATAR_PEREZ_SUMMONS, row)
        self.assertIn('<details class="penalty-document"', row)
        self.assertIn("data-document-reader", row)
        self.assertIn("fia-qatar-4346f4d2c612-3d800b74e6cd774d-p1.png", row)
        source_panel = f1lib.render_fia_documents(ctx, "penalties")
        self.assertIn(content_qatar.FIA_QATAR_PEREZ_SUMMONS, source_panel)
        self.assertIn("Summons request a hearing; they are not findings or penalties", source_panel)

        review = json.loads(
            (Path(__file__).parent / "data/qatar/coverage_review.json").read_text()
        )
        media = json.loads(
            (Path(__file__).parent / "data/qatar/fia_media.json").read_text()
        )
        hashes = {doc["url"]: doc["sha256"] for doc in media["documents"]}
        for source in (
            content_qatar.FIA_QATAR_CAR_DISPLAY,
            content_qatar.FIA_QATAR_PEREZ_SUMMONS,
            content_qatar.FIA_QATAR_FP1_DELETED_LAP_TIMES,
            content_qatar.FIA_QATAR_HADJAR_DECISION,
            content_qatar.FIA_QATAR_PEREZ_DECISION,
        ):
            self.assertEqual(review["fia_sha256"].get(source), hashes[source])
        for slug in ("notes", "penalties"):
            body = " ".join(pages[slug]["body"].split())
            self.assertIn("32 deleted-lap entries for 12 drivers", body)
            self.assertIn("€30,000, with €20,000 suspended for 12 months", body)
            self.assertIn("22 minutes late", body)
            self.assertIn(content_qatar.FIA_QATAR_FP1_DELETED_LAP_TIMES, body)

    def test_qatar_qualifying_summons_have_hash_bound_readers_in_their_rows(self):
        ctx = next(ctx for ctx in build.season_gps() if ctx["dir"] == "qatar")
        ctx.update(status="future", results=[], extra={}, weather={}, weather_ok=False)
        pages = content_qatar.build_pages(ctx, self.env)
        penalties = pages["penalties"]["body"]
        notes = " ".join(pages["notes"]["body"].split())
        review = json.loads(
            (Path(__file__).parent / "data/qatar/coverage_review.json").read_text()
        )
        media = json.loads(
            (Path(__file__).parent / "data/qatar/fia_media.json").read_text()
        )
        hashes = {doc["url"]: doc["sha256"] for doc in media["documents"]}
        expected = (
            (
                "Qatar Doc 32",
                "Rafael Câmara",
                content_qatar.FIA_QATAR_CAMARA_SUMMONS,
                "fia-qatar-83f8b557b590-500f489f24cb86b6-p1.png",
                "500f489f24cb86b6a74c5060b18d9220cf49a97e9f07505e1a687fecbf2f7e3b",
            ),
            (
                "Qatar Doc 31",
                "Gabriel Bortoleto",
                content_qatar.FIA_QATAR_BORTOLETO_SUMMONS,
                "fia-qatar-845db1f1e9fe-889d1baf8dc1cb62-p1.png",
                "889d1baf8dc1cb62a8b2e2946d9c03a936acfdcd2e1679fcd013b283481b1f89",
            ),
        )
        for document, driver, source, asset, digest in expected:
            row = next(
                match.group(1)
                for match in re.finditer(r"<tr>(.*?)</tr>", penalties, re.S)
                if f">{document}</a>" in match.group(1)
            )
            self.assertIn(driver, row)
            self.assertIn("alleged impeding", row.lower())
            self.assertIn("Car 5 by Car 51", row)
            self.assertIn("not a finding or penalty", row)
            self.assertIn("Document 36 records the subsequent decision", row)
            self.assertIn(source, row)
            self.assertIn('<details class="penalty-document"', row)
            self.assertIn("data-document-reader", row)
            self.assertIn(asset, row)
            self.assertIn(source, notes)
            self.assertEqual(hashes[source], digest)
            self.assertEqual(review["fia_sha256"].get(source), digest)
        self.assertIn("same alleged impeding of Car 5 by Car 51", notes)
        self.assertNotIn("reciprocal alleged impeding", notes)
        self.assertNotIn("unresolved impeding summonses", notes)

    def test_qatar_qualifying_and_starting_grid_match_sources(self):
        ctx = next(ctx for ctx in build.season_gps() if ctx["dir"] == "qatar")
        ctx.update(status="live", results=[], extra={}, weather={}, weather_ok=False)
        pages = content_qatar.build_pages(ctx, self.env)
        notes = " ".join(pages["notes"]["body"].split())
        overview = " ".join(pages["overview"]["body"].split())
        tyres = " ".join(pages["tyres"]["body"].split())
        penalties = pages["penalties"]["body"]
        review = json.loads(
            (Path(__file__).parent / "data/qatar/coverage_review.json").read_text()
        )
        session_results = json.loads(
            (Path(__file__).parent / "data/qatar/session_results.json").read_text()
        )
        media = json.loads(
            (Path(__file__).parent / "data/qatar/fia_media.json").read_text()
        )
        hashes = {doc["url"]: doc["sha256"] for doc in media["documents"]}
        grid = next(
            block for block in session_results["sessions"]
            if block["label"] == "Starting Grid"
        )
        grid_status = next(
            status for status in session_results["statuses"]
            if status["label"] == "Starting Grid"
        )
        self.assertEqual(grid["source_url"], content_qatar.QATAR_STARTING_GRID)
        self.assertEqual(len(grid["rows"]), 22)
        self.assertFalse(grid.get("provisional", False))
        self.assertEqual(grid_status["state"], "available")
        for body in (notes, overview):
            self.assertIn("George Russell set 1:21.695", body)
            self.assertIn("Kimi Antonelli", body)
            self.assertIn("Lando Norris", body)
            self.assertIn(content_qatar.QATAR_QUALIFYING_RESULTS, body)
            self.assertIn(content_qatar.FIA_QATAR_FINAL_QUALIFYING_CLASSIFICATION, body)
            self.assertIn(content_qatar.QATAR_STARTING_GRID, body)
            self.assertIn(
                "all 22 penalty-adjusted positions match Formula1.com's official Starting Grid",
                body,
            )
            self.assertIn(content_qatar.FIA_QATAR_FINAL_STARTING_GRID + "#page=2", body)
            self.assertIn("the same incident; Document 36 records the decision", body)
            self.assertNotIn("no separate ruling on Document 32", body)
            self.assertNotIn("Starting Grid endpoint still has no table", body)
        self.assertIn("Alexander Albon's 1:27.224 lap", notes)
        self.assertIn("Carlos Sainz's 1:24.913 lap", notes)
        self.assertIn("Pierre Gasly and Franco Colapinto", notes)
        self.assertIn("21:10:44 and 21:10:53 local", notes)
        self.assertIn("no further action", notes.lower())
        self.assertIn("latest public-feed status and access restrictions are shown", tyres.lower())
        doc35_row = next(
            match.group(1)
            for match in re.finditer(r"<tr>(.*?)</tr>", penalties, re.S)
            if "Qatar Doc 35" in match.group(1)
        )
        self.assertIn("Pierre Gasly; Franco Colapinto", doc35_row)
        self.assertIn("no further action", doc35_row.lower())
        self.assertIn(content_qatar.FIA_QATAR_DOC35, doc35_row)
        self.assertIn('<details class="penalty-document"', doc35_row)
        self.assertIn("fia-qatar-127cacbfabeb-fd550887cdac8d97-p2.png", doc35_row)
        for source, digest in (
            (
                content_qatar.FIA_QATAR_FINAL_QUALIFYING_CLASSIFICATION,
                "c58f6f451e31507d677acc014ad576b25e4f5a96346a03b8972712f02dfa6631",
            ),
            (
                content_qatar.FIA_QATAR_PROVISIONAL_STARTING_GRID,
                "5a2067bfeb60d356ef9af0363065e2a0bd6106c9380fa6370050e4b5a7f12682",
            ),
            (
                content_qatar.FIA_QATAR_QUALIFYING_DELETED_LAP_TIMES,
                "dfd03c8360cfa98ab9324d0f61f1df5911fec26611b49baa8c9477f32957fd59",
            ),
            (
                content_qatar.FIA_QATAR_DOC35,
                "fd550887cdac8d97d3c4e4f7b9448be23f8d0610b925f98e65cb1dfaeb960f05",
            ),
        ):
            self.assertEqual(hashes[source], digest)
            self.assertEqual(review["fia_sha256"].get(source), digest)

    def test_qatar_fp2_power_loss_is_cause_limited_on_reliability_page(self):
        ctx = next(ctx for ctx in build.season_gps() if ctx["dir"] == "qatar")
        ctx.update(status="live", results=[], extra={}, weather={}, weather_ok=False)
        page = content_qatar.build_pages(ctx, self.env)["reliability"]

        self.assertEqual(page["kicker"], "POST-RACE")
        reliability = page["body"]
        self.assertIn("FP2 incident (cause unconfirmed)", reliability)
        self.assertIn("does not establish a cause", reliability)
        self.assertIn("do not label this a confirmed power-unit failure", reliability)

    def test_qatar_entry_list_and_car_presentation_are_transcribed(self):
        ctx = next(ctx for ctx in build.season_gps() if ctx["dir"] == "qatar")
        ctx.update(status="future", results=[], extra={}, weather={}, weather_ok=False)
        pages = content_qatar.build_pages(ctx, self.env)

        self.assertEqual(len(content_qatar.UPGRADE_SUBMISSIONS), 11)
        self.assertEqual(
            sum(len(updates) for _, _, updates in content_qatar.UPGRADE_SUBMISSIONS), 1
        )
        self.assertEqual(
            [team for team, _, updates in content_qatar.UPGRADE_SUBMISSIONS if updates],
            ["Audi"],
        )
        upgrades = pages["upgrades"]["body"]
        self.assertIn("10</div><div class=\"stat-lbl\">Nil returns", upgrades)
        self.assertIn("Front Corner", upgrades)
        self.assertIn("Performance - Flow Conditioning", upgrades)
        self.assertIn(
            "fia-qatar-7ac412c052cb-259a83f98d072bc8-p10.png", upgrades
        )
        self.assertIn(
            "fia-qatar-7ac412c052cb-259a83f98d072bc8-p11.png", upgrades
        )
        self.assertIn(content_qatar.FIA_QATAR_CAR_PRESENTATION, upgrades)
        self.assertNotIn(
            "FIA car presentation submissions for this round: awaiting", upgrades
        )
        for slug in ("upgrades", "overview", "teams", "notes"):
            body = " ".join(pages[slug]["body"].split())
            self.assertIn(
                content_qatar.QATAR_MCLAREN_QUALIFYING_REPORT, body
            )
            self.assertIn("latest floor development was fitted", body)
            self.assertIn("zero submitted items", body)
            self.assertIn("do not clarify how that nil return relates", body)
        self.assertIn("22 race drivers", pages["rookies"]["body"])
        self.assertIn(content_qatar.FIA_QATAR_ENTRY_LIST, pages["rookies"]["body"])
        self.assertIn(content_qatar.FIA_QATAR_ENTRY_LIST, pages["schedule"]["body"])
        for slug in ("overview", "teams", "notes"):
            self.assertIn("Audi declares one front-corner update", pages[slug]["body"])

        media = json.loads(
            (Path(__file__).parent / "data/qatar/fia_media.json").read_text()
        )
        review = json.loads(
            (Path(__file__).parent / "data/qatar/coverage_review.json").read_text()
        )
        hashes = {doc["url"]: doc["sha256"] for doc in media["documents"]}
        for source in (
            content_qatar.FIA_QATAR_ENTRY_LIST,
            content_qatar.FIA_QATAR_CAR_PRESENTATION,
        ):
            self.assertEqual(review["fia_sha256"].get(source), hashes[source])

    def test_qatar_doc43_parts_changes_are_reviewed_separately_from_upgrades(self):
        ctx = next(ctx for ctx in build.season_gps() if ctx["dir"] == "qatar")
        ctx.update(status="future", results=[], extra={}, weather={}, weather_ok=False)
        pages = content_qatar.build_pages(ctx, self.env)
        upgrades = " ".join(pages["upgrades"]["body"].split())

        self.assertIn("Parc Fermé parts report — FIA Document 43", upgrades)
        self.assertIn("approved parts changes, not declared aerodynamic upgrades", upgrades)
        self.assertIn("not a nil-return statement", upgrades)
        self.assertIn("Article B3.5.4", upgrades)
        for part in (
            "RHS front brake-duct drum infill",
            "RHS EXH primary (new #4)",
            "PU harness guide",
            "LHS front inner brake-duct drum",
            "Headrest pads",
            "LHS rear brake-duct datum frame",
            "Upper radiator-duct fasteners",
            "LHS rear-view mirror lens",
            "Chassis puck",
            "RHS T-tray Seeger ring",
            "LHS and RHS rear brake-duct drums",
            "Chassis buffer panel",
            "RHS diffuser flick",
            "BBW unit",
        ):
            self.assertIn(part, upgrades)
        notes = " ".join(pages["notes"]["body"].split())
        self.assertIn("separate from the declared upgrade submissions", notes)
        self.assertIn(content_qatar.FIA_QATAR_DOC43, upgrades)

        media = json.loads(
            (Path(__file__).parent / "data/qatar/fia_media.json").read_text()
        )
        document = next(
            item
            for item in media["documents"]
            if item["url"] == content_qatar.FIA_QATAR_DOC43
        )
        reader = f1lib.render_fia_media(ctx, "upgrades", pages["upgrades"]["body"])
        self.assertRegex(
            reader,
            rf"<details(?: open)?><summary>{re.escape(document['filename'])}</summary>",
        )
        self.assertIn(content_qatar.FIA_QATAR_DOC43 + "#page=1", reader)
        self.assertIn("fia-qatar-ef2186dfc9cf-338c561ba426947c-p1.png", reader)
        self.assertIn("fia-qatar-ef2186dfc9cf-338c561ba426947c-p2.png", reader)

        review = json.loads(
            (Path(__file__).parent / "data/qatar/coverage_review.json").read_text()
        )
        hashes = {doc["url"]: doc["sha256"] for doc in media["documents"]}
        self.assertEqual(
            review["fia_sha256"].get(content_qatar.FIA_QATAR_DOC43),
            hashes[content_qatar.FIA_QATAR_DOC43],
        )
        self.assertIn("Document 43", review["basis"])

    def test_qatar_map_strategy_and_timetable_keep_source_limits_explicit(self):
        ctx = next(ctx for ctx in build.season_gps() if ctx["dir"] == "qatar")
        ctx.update(status="future", results=[], extra={}, weather={}, weather_ok=False)
        pages = content_qatar.build_pages(ctx, self.env)
        circuit = pages["circuit"]["body"]
        circuit_text = " ".join(circuit.split())
        self.assertIn('4</div><div class="stat-lbl">Straight Mode zones', circuit)
        self.assertIn('1</div><div class="stat-lbl">Overtake activation zones', circuit)
        self.assertIn(content_qatar.QATAR_TRACK_MAP, circuit)
        self.assertIn(content_qatar.FIA_QATAR_F1_CIRCUIT_MAP, circuit)
        self.assertIn("A3", circuit)
        self.assertIn("N/A (low grip)", " ".join(circuit.split()))
        self.assertIn("40 m after Turn 16", circuit)
        self.assertIn("Document 14 V3", circuit)
        self.assertIn("Trackside Light Panel 16 was moved to before Turn 14", circuit)
        self.assertIn("V2-specific permission", circuit_text)
        self.assertIn("B5.14.2g and B5.10.9b", circuit_text)
        self.assertIn(content_qatar.FIA_QATAR_RACE_DIRECTOR_NOTES, circuit)
        self.assertIn("5,020 m / L24", circuit)
        self.assertIn("5,078 m / L25/SC1", circuit)
        self.assertIn("403 m", circuit)
        self.assertIn("75% and 50%", circuit)
        self.assertIn("previous four Qatar races", circuit)
        self.assertIn(
            "no separate low-grip-specific Overtake points",
            " ".join(circuit.split()),
        )
        self.assertNotIn("55 m after Turn 15", circuit)
        self.assertNotIn("190 m after Turn 16", circuit)
        self.assertNotIn("document listing has been unavailable", circuit)
        self.assertNotIn("Legacy DRS zones", circuit)
        self.assertNotIn("DRS run", circuit)
        notes = " ".join(pages["notes"]["body"].split())
        self.assertIn("Formula 2 map", notes)
        self.assertIn(content_qatar.FIA_QATAR_RACE_DIRECTOR_NOTES, notes)
        self.assertIn("3.0 s", notes)
        self.assertIn("1.2 s", notes)
        self.assertIn("immediately following lap", notes)
        self.assertIn("403 m", notes)
        facts = pages["facts"]["body"]
        self.assertIn("41 overtakes in the 2025 race", facts)
        self.assertIn("no counting methodology", facts)
        self.assertIn("keep that figure separate from the source-specific history above", facts)
        self.assertIn("26.17-second pit-stop time-loss figure", pages["tyres"]["body"])
        self.assertIn("not an individual stop duration", pages["tyres"]["body"])
        review = json.loads(
            (Path(__file__).parent / "data/qatar/coverage_review.json").read_text()
        )
        media = json.loads(
            (Path(__file__).parent / "data/qatar/fia_media.json").read_text()
        )
        media_hashes = {doc["url"]: doc["sha256"] for doc in media["documents"]}
        for source in (
            content_qatar.FIA_QATAR_F1_CIRCUIT_MAP,
            content_qatar.FIA_QATAR_RACE_DIRECTOR_NOTES,
            content_qatar.FIA_QATAR_SUPPORT_CIRCUIT_MAP,
            content_qatar.FIA_QATAR_TYRE_NOTES,
        ):
            self.assertEqual(review["fia_sha256"].get(source), media_hashes[source])
        self.assertIn("Pirelli Preview V2", review["basis"])
        self.assertIn("Document 14 V2", review["basis"])
        self.assertIn("competition notes V3", review["basis"])
        for slug in ("tyres", "notes"):
            body = " ".join(pages[slug]["body"].split())
            self.assertIn("two stints on C1 Hard and one on C2 Medium", body)
            self.assertIn("no stint order or lap windows", body)
            self.assertIn("Prior practice and qualifying use reduces", body)
            self.assertNotIn("could stop after laps 19 and 38", body)
            self.assertIn(content_qatar.QATAR_TYRE_LIMIT_EXPLAINER, pages[slug]["body"])
            self.assertIn(content_qatar.QATAR_TYRE_COUNTING, pages[slug]["body"])
        self.assertIn("F2 qualifying follows FP1", pages["schedule"]["body"])
        self.assertIn(content_qatar.QATAR_TIMETABLE, pages["schedule"]["body"])

    def test_qatar_published_power_map_is_reviewed_and_interpreted(self):
        ctx = next(ctx for ctx in build.season_gps() if ctx["dir"] == "qatar")
        ctx.update(status="future", results=[], extra={}, weather={}, weather_ok=False)
        body = " ".join(
            content_qatar.build_pages(ctx, self.env)["powerunit"]["body"].split()
        )
        for value in (
            "5.419 km", "8.0 MJ", "8.5 MJ", "6.5 MJ", "9.0 MJ",
            "3,108 m", "100 kW/s", "750–1,050 m", "2,880–3,100 m",
            "4,900–5,300 m", "310 km/h", "5,020 m / L24",
            "5,078 m / L25/SC1",
        ):
            self.assertIn(value, body)
        self.assertIn(content_qatar.FIA_QATAR_POWER_UNIT, body)
        self.assertIn(content_qatar.QATAR_MERCEDES_ENERGY_FOLLOWUP, body)
        self.assertIn("not a revision to the FIA's published recharge limits", body)
        self.assertIn("Straight Mode setting", body)
        self.assertIn("standard-format weekend", body)
        self.assertNotIn("once it is issued", body)
        self.assertNotIn("awaiting a verified update", body)
        self.assertNotIn("expect Sunday straight-line speed", body)
        self.assertIn(content_qatar.FIA_QATAR_PU_USAGE, body)
        self.assertEqual(body.count('class="drv">'), 22)
        self.assertIn(
            '<td class="num">18</td><td class="team">Aston Martin Aramco Honda</td>'
            '<td class="drv">Lance Stroll</td><td class="num">6</td>'
            '<td class="num">7</td><td class="num">3</td><td class="num">5</td>'
            '<td class="num">9</td><td class="num">8</td><td class="num">9</td>',
            body,
        )
        self.assertIn("season-to-date counts, not Qatar-specific", body)
        self.assertIn(
            content_qatar.FIA_QATAR_SELF_SCRUTINEERING,
            content_qatar.build_pages(ctx, self.env)["schedule"]["body"],
        )

        review = json.loads(
            (Path(__file__).parent / "data/qatar/coverage_review.json").read_text()
        )
        media = json.loads(
            (Path(__file__).parent / "data/qatar/fia_media.json").read_text()
        )
        media_hashes = {doc["url"]: doc["sha256"] for doc in media["documents"]}
        self.assertEqual(
            review["fia_sha256"].get(content_qatar.FIA_QATAR_POWER_UNIT),
            media_hashes[content_qatar.FIA_QATAR_POWER_UNIT],
        )
        for source in (
            content_qatar.FIA_QATAR_PU_USAGE,
            content_qatar.FIA_QATAR_SELF_SCRUTINEERING,
        ):
            self.assertEqual(review["fia_sha256"].get(source), media_hashes[source])

    def test_las_vegas_collision_summons_are_distinguished_from_final_ruling(self):
        pages = content_las_vegas.build_pages(self.contexts["las-vegas"], self.env)
        review_path = Path(__file__).parent / "data/las-vegas/coverage_review.json"
        review = json.loads(review_path.read_text())
        expected = {
            content_las_vegas.PEREZ_SUMMONS:
                "beaf14b9b7a2ec9692cdc7bd783fa5a90b864ce035e6d92a61b0c589c95e7aae",
            content_las_vegas.CAMARA_SUMMONS:
                "5976b6f50175a874ae853a23aaf11294d0ead80ab55e867fe7b5b4d4c1d0d26e",
        }
        for slug in ("overview", "notes"):
            body = pages[slug]["body"]
            self.assertIn("summonses are allegations, not rulings", body)
            for url in expected:
                self.assertIn(url, body)
        self.assertEqual(
            {url: review["fia_sha256"].get(url) for url in expected},
            expected,
        )

    def test_las_vegas_fp3_erratic_driving_summons_is_resolved_by_doc38(self):
        pages = content_las_vegas.build_pages(self.contexts["las-vegas"], self.env)
        body = " ".join(pages["penalties"]["body"].split())
        review_path = Path(__file__).parent / "data/las-vegas/coverage_review.json"
        review = json.loads(review_path.read_text())
        expected = {
            content_las_vegas.VERSTAPPEN_FP3_SUMMONS:
                "df42227eaed78d570ef370fc32f8e1d905f8be29ddbfcece7c110f9d1c7cae11",
            content_las_vegas.VERSTAPPEN_FP3_DECISION:
                "7255ea3b8534d447018449a94d20c057ad168583449051fdd0bb5e0e2f0862d2",
            "https://www.fia.com/system/files/decision-document/"
            "2026_las_vegas_grand_prix_-_summons_-_car_63_-_alleged_incident_with_car_3.pdf":
                "aa21bd77968e2c1f1612af42185002b9b25be338b0b2db73fafa45b7c1fd2c46",
            "https://www.fia.com/system/files/decision-document/"
            "2026_las_vegas_grand_prix_-_summons_-_car_3_-_alleged_incident_with_car_63.pdf":
                "4ffa398e6e14dad3b0a3bb630bbc5e2246d13b38dd1891aac4272dd0dbc10643",
            "https://www.fia.com/system/files/decision-document/"
            "2026_las_vegas_grand_prix_-_summons_-_car_23_-_alleged_erratic_driving_in_turn_17.pdf":
                "cc8da02e9ef6549da264a418a78b24f0b11c7586c2107249f5aa8494cdd3199b",
            "https://www.fia.com/system/files/decision-document/"
            "2026_las_vegas_grand_prix_-_infringement_-_car_3_-_erratic_driving_in_turn_14.pdf":
                "b92a8b1ba0716c483c0f6b4a06ec5b3bfae36cb308bcfb4ecb59767ddc3a79d5",
            "https://www.fia.com/system/files/decision-document/"
            "2026_las_vegas_grand_prix_-_infringement_-_car_23_-_erratic_driving_in_turn_17.pdf":
                "4c020c56ac97660f6090601b7001ce340409a035f689cc7e111b03ba60f74817",
            "https://www.fia.com/system/files/decision-document/"
            "2026_las_vegas_grand_prix_-_infringement_-_free_practice_3_deleted_lap_times.pdf":
                "c329907bd6ba36e8cd0afce9e29e92dc0d5fae3ab9777bd5296cf0a527caad5f",
            "https://www.fia.com/system/files/decision-document/"
            "2026_las_vegas_grand_prix_-_infringement_-_free_practice_3_deleted_lap_times_-_double_yellow_flags.pdf":
                "f6c1b2ce478c1e550929b0cd7d160c33dcceed0dda40094562b251edc7a18cea",
        }

        self.assertIn(content_las_vegas.VERSTAPPEN_FP3_SUMMONS, body)
        self.assertIn("Document 38 resolved that same summons", body)
        self.assertIn("no further action", body)
        self.assertNotIn("outcome remains unresolved", body)
        self.assertNotIn("current 66-document event listing", body)
        self.assertNotIn("FP3 Turn 16 summons", body)
        self.assertIn("Document 38 decision", body)
        self.assertIn("Document 37's Turn 14 warning", body)
        self.assertNotIn("Document 38's separate Turn 17", body)
        self.assertEqual(
            {url: review["fia_sha256"].get(url) for url in expected},
            expected,
        )

    def test_las_vegas_parc_ferme_report_is_not_a_penalty(self):
        pages = content_las_vegas.build_pages(self.contexts["las-vegas"], self.env)
        body = pages["powerunit"]["body"]
        self.assertIn(content_las_vegas.FIA_PARC_FERME, body)
        self.assertIn("previously used energy-store and control-electronics", body)
        self.assertIn("not itself a penalty decision", body)

    def test_las_vegas_fp1_fp2_scrutineering_is_summarized_and_hash_reviewed(self):
        pages = content_las_vegas.build_pages(self.contexts["las-vegas"], self.env)
        body = pages["powerunit"]["body"]
        review = json.loads(
            (Path(__file__).parent / "data/las-vegas/coverage_review.json").read_text()
        )
        self.assertIn(content_las_vegas.FIA_FP1_FP2_SCRUTINEERING, body)
        self.assertIn("FIA Document 24", body)
        self.assertIn("All listed items were found compliant", " ".join(body.split()))
        self.assertEqual(
            review["fia_sha256"].get(content_las_vegas.FIA_FP1_FP2_SCRUTINEERING),
            "63e3cc201f32c04f3ccacddc7467d76cb699c0105b8e8c365c864babf767a8dc",
        )

    def test_las_vegas_procedure_documents_are_reviewed_and_linked(self):
        pages = content_las_vegas.build_pages(self.contexts["las-vegas"], self.env)
        body = " ".join(pages["schedule"]["body"].split())
        review = json.loads(
            (Path(__file__).parent / "data/las-vegas/coverage_review.json").read_text()
        )
        urls = (
            content_las_vegas.FIA_PRE_QUALIFYING,
            content_las_vegas.FIA_PRE_RACE,
            content_las_vegas.FIA_POST_RACE,
            content_las_vegas.FIA_CURFEW,
            content_las_vegas.FIA_TIMETABLE,
            content_las_vegas.FIA_COVERS_ON_TIME,
            content_las_vegas.FIA_CAR_DISPLAY,
            content_las_vegas.FIA_SELF_SCRUTINEERING,
            content_las_vegas.FIA_COMPETITION_VISA,
            content_las_vegas.FIA_RACE_NOTES,
            content_las_vegas.FIA_RACE_NOTES_V2,
            content_las_vegas.FIA_FP1_DELETED_LAPS,
            content_las_vegas.FIA_FP2_DELETED_LAPS,
            content_las_vegas.FIA_FP2_DOUBLE_YELLOW,
        )
        for url in urls:
            self.assertIn(url, body)
            self.assertIn(url, review["fia_sha256"])
        self.assertIn("not evidence of compliance", body)
        self.assertIn("not classified race penalties", body)

    def test_las_vegas_scrutineering_report_states_checked_items_complied(self):
        pages = content_las_vegas.build_pages(self.contexts["las-vegas"], self.env)
        body = pages["powerunit"]["body"]
        self.assertIn(content_las_vegas.FIA_SCRUTINEERING, body)
        self.assertIn("All listed items were found compliant", " ".join(body.split()))
        self.assertIn("not a component-use update or penalty", body)

    def test_las_vegas_lindblad_summons_is_linked_to_the_later_fine(self):
        pages = content_las_vegas.build_pages(self.contexts["las-vegas"], self.env)
        body = " ".join(pages["penalties"]["body"].split())
        review = json.loads(
            (Path(__file__).parent / "data/las-vegas/coverage_review.json").read_text()
        )
        summons = (
            "https://www.fia.com/system/files/decision-document/"
            "2026_las_vegas_grand_prix_-_summons_-_car_41_-_alleged_unsafe_release.pdf"
        )
        self.assertIn(summons, body)
        self.assertIn("Document 45 later found", body)
        self.assertIn("summons was an allegation, not the finding", body)
        self.assertEqual(
            review["fia_sha256"].get(summons),
            "5d047fba1071d2963f978e8af7a82d0e05e9bd1cbbc79d0762db16c8ad6c18b0",
        )

    def test_las_vegas_sc2_sc1_limit_is_in_circuit_and_notes(self):
        pages = content_las_vegas.build_pages(self.contexts["las-vegas"], self.env)
        review = json.loads(
            (Path(__file__).parent / "data/las-vegas/coverage_review.json").read_text()
        )
        for slug in ("circuit", "notes"):
            self.assertIn(content_las_vegas.FIA_SC2_SC1_LIMIT, pages[slug]["body"])
            self.assertRegex(
                pages[slug]["body"],
                r"below 2:00\.0 between the Safety Car\s+lines",
            )
        self.assertEqual(
            review["fia_sha256"].get(content_las_vegas.FIA_SC2_SC1_LIMIT),
            "5d9947774fca4d0afa35b79a944a97a18b6d3bbe4797fbda76e8a03fd075a773",
        )

    def test_las_vegas_postrace_replaces_team_preview_and_reconciles_penalty_result(self):
        ctx = dict(
            self.contexts["las-vegas"],
            status="past",
            results=[],
        )
        pages = content_las_vegas.build_pages(ctx, self.env)

        teams = pages["teams"]["body"]
        self.assertIn("two McLaren floor-furniture", teams)
        self.assertIn(content_las_vegas.FIA_UPGRADES, teams)
        self.assertIn(content_las_vegas.REDBULL_VEGAS_URL, teams)
        self.assertRegex(teams, r"new\s+front-wing endplate")
        self.assertRegex(teams, r"compared endplate\s+versions")
        self.assertNotIn("more parts are planned for Las Vegas", teams)
        self.assertNotIn("Further team-specific weekend details", teams)
        self.assertNotIn("awaiting a verified update", teams)

        for slug in ("overview", "notes"):
            body = pages[slug]["body"]
            self.assertNotIn("Unresolved FIA classification footnote mismatch", body)
            self.assertIn("seventh at +12.795s", body)
            self.assertIn("after serving this separate", body)
            self.assertIn(content_las_vegas.HAMILTON_TRACK_LIMITS, body)
            self.assertIn(content_las_vegas.FINAL_CLASSIFICATION, body)
            self.assertIn(content_las_vegas.HAMILTON_PENALTY_REPORT, body)
            self.assertIn(content_las_vegas.LECLERC_PENALTY_REPORT, body)
        self.assertIn(
            content_las_vegas.PIRELLI_INFOGRAPHICS,
            pages["tyres"]["body"],
        )
        self.assertNotIn("awaiting a verified update", pages["notes"]["body"])

    def test_las_vegas_team_page_replaces_pre_race_watch_with_result(self):
        future_ctx = dict(self.contexts["las-vegas"], status="future")
        future = content_las_vegas.build_pages(future_ctx, self.env)["teams"]["body"]
        self.assertIn("What to watch for here", future)

        past_ctx = dict(self.contexts["las-vegas"], status="past")
        past = content_las_vegas.build_pages(past_ctx, self.env)["teams"]["body"]
        self.assertNotIn("What to watch for here", past)
        self.assertNotIn("Track temperature falling through the session changes", past)
        self.assertNotIn("Low-downforce trim exaggerates", past)
        self.assertIn("Las Vegas race result", past)
        self.assertIn(content_las_vegas.RACE_RESULT, past)

    def italy(self):
        return content_italy.build_pages(self.contexts["italy"], self.env)

    def spain(self):
        return content_spain.build_pages(self.contexts["spain"], self.env)

    def bahrain(self):
        ctx = self.contexts["bahrain"].copy()
        ctx["status"] = "future"
        return content_bahrain.build_pages(ctx, self.env)

    def singapore(self):
        ctx = self.contexts["singapore"].copy()
        ctx["status"] = "live"
        return content_singapore.build_pages(ctx, self.env)

    def test_mexico_post_race_replaces_stale_event_page_placeholders(self):
        self.assertIs(build.BESPOKE["mexico"], content_mexico.build_pages)
        ctx = dict(
            self.contexts["mexico"],
            status="past",
            results=[{"label": "Race"}],
        )
        pages = content_mexico.build_pages(ctx, self.env)
        for slug in ("teams", "notes"):
            self.assertNotIn("awaiting a verified update", pages[slug]["body"])
        moments = pages["moments"]["body"]
        self.assertNotIn("A curated moments list", moments)
        for year, source in (
            ("2019", content_mexico.MOMENT_2019),
            ("2021", content_mexico.MOMENT_2021),
            ("2024", content_mexico.MOMENT_2024),
        ):
            self.assertIn(year, moments)
            self.assertIn(source, moments)
        self.assertIn("Antonelli", pages["teams"]["body"])
        self.assertIn("630–504", pages["teams"]["body"])
        self.assertIn("Piastri's ten-second", pages["teams"]["body"])
        self.assertIn("Pirelli", pages["teams"]["body"])
        self.assertIn("0.799 seconds", pages["notes"]["body"])
        self.assertIn("final classification", pages["notes"]["body"])
        self.assertIn(content_mexico.RACE_RESULT, pages["notes"]["body"])
        self.assertIn("Turn 12 entry to the", pages["notes"]["body"])
        self.assertIn("Turn 14 apex", pages["notes"]["body"])
        self.assertIn("one and four", pages["notes"]["body"])
        for source in (
            content_mexico.FIA_VERSTAPPEN_LAWSON_DECISION,
            content_mexico.FIA_LAWSON_VERSTAPPEN_DECISION,
            content_mexico.FIA_VERSTAPPEN_LAWSON_SUMMONS,
            content_mexico.FIA_LAWSON_VERSTAPPEN_SUMMONS,
        ):
            self.assertIn(source, pages["notes"]["body"])

        rookies = pages["rookies"]["body"]
        self.assertNotIn("awaiting a verified update", rookies)
        for driver in (
            "Frederik Vesti", "Ayumu Iwasa", "Nikola Tsolov",
            "Gabriele Mini", "Leonardo Fornaroli", "Jak Crawford",
            "Luke Browning", "Freddie Slater", "Colton Herta",
        ):
            self.assertIn(driver, rookies)
        self.assertIn("George Russell", rookies)
        self.assertIn("Valtteri Bottas", rookies)
        self.assertIn(content_mexico.FP1_RESULT, rookies)
        self.assertIn(content_mexico.RACE_RESULT, rookies)

        upgrades = pages["upgrades"]["body"]
        self.assertIn("9", upgrades)
        self.assertIn("6", upgrades)
        self.assertIn("5", upgrades)
        self.assertIn(content_mexico.FIA_CAR_PRESENTATION, upgrades)
        self.assertNotIn("Published source; event-specific interpretation pending", upgrades)
        self.assertNotIn("FIA car presentation submissions for this round: awaiting", upgrades)
        for team in ("McLaren", "Mercedes", "Red Bull", "Ferrari", "Williams",
                     "Racing Bulls", "Aston Martin", "Haas", "Audi", "Alpine", "Cadillac"):
            self.assertIn(team, upgrades)
        self.assertIn("No updates submitted", upgrades)
        self.assertIn("Larger cooling-exit louvres", upgrades)
        self.assertIn("rear brake-duct deflector", upgrades)
        for team, page, updates in content_mexico.UPGRADE_SUBMISSIONS:
            pages_to_show = (page, page + 1) if updates else (page,)
            self.assertIn(f'href="#upgrade-submission-{page}" data-document-reader', upgrades)
            for source_page in pages_to_show:
                asset = (
                    f"{content_mexico.FIA_CAR_PRESENTATION_ASSET}"
                    f"-p{source_page}.png"
                )
                self.assertIn(f"../assets/{asset}", upgrades)
                self.assertTrue((Path(__file__).parent / "assets_src" / asset).is_file())

        powerunit = pages["powerunit"]["body"]
        self.assertNotIn("Published source; event-specific interpretation pending", powerunit)
        self.assertIn(content_mexico.FIA_POWER_UNIT, powerunit)
        self.assertIn(content_mexico.FIA_PU_NEW_ELEMENTS, powerunit)
        self.assertIn(content_mexico.FIA_PU_USAGE, powerunit)
        self.assertIn(content_mexico.FIA_BOTTAS_PU_PENALTY, powerunit)
        self.assertIn("8.5 / 9.0 MJ", powerunit)
        self.assertIn("2,101 m", powerunit)
        self.assertIn("100 kW/s", powerunit)
        self.assertIn("3,871 m", powerunit)
        self.assertIn("4,051 m", powerunit)
        self.assertIn("250 km/h", powerunit)
        self.assertIn("fifth ICE and turbocharger", powerunit)
        self.assertIn("fourth MGU-K, energy store and control electronics", powerunit)
        self.assertIn("50-place drop", powerunit)
        self.assertIn("Straight Mode markings are active-aero zones", powerunit)
        for asset in (
            f"{content_mexico.FIA_POWER_UNIT_ASSET}-p2.png",
            f"{content_mexico.FIA_PU_NEW_ELEMENTS_ASSET}-p2.png",
            f"{content_mexico.FIA_PU_NEW_ELEMENTS_ASSET}-p3.png",
            f"{content_mexico.FIA_PU_USAGE_ASSET}-p2.png",
        ):
            self.assertIn(f"../assets/{asset}", powerunit)
            self.assertTrue((Path(__file__).parent / "assets_src" / asset).is_file())
        review = json.loads(
            (Path(__file__).parent / "data/mexico/coverage_review.json").read_text()
        )
        media = json.loads(
            (Path(__file__).parent / "data/mexico/fia_media.json").read_text()
        )
        media_hashes = {doc["url"]: doc["sha256"] for doc in media["documents"]}
        for source in (
            content_mexico.FIA_CAR_PRESENTATION,
            content_mexico.FIA_POWER_UNIT,
            content_mexico.FIA_PU_NEW_ELEMENTS,
            content_mexico.FIA_PU_USAGE,
            content_mexico.FIA_BOTTAS_PU_PENALTY,
        ):
            self.assertEqual(review["fia_sha256"].get(source), media_hashes[source])

        future = content_mexico.build_pages(
            dict(ctx, status="future", results=[]), self.env
        )
        self.assertIn("awaiting a verified update", future["teams"]["body"])
        self.assertIn("awaiting a verified update", future["notes"]["body"])
        self.assertIn("awaiting a verified update", future["rookies"]["body"])
        self.assertIn("awaiting a verified update", future["upgrades"]["body"])
        self.assertIn("awaiting a verified update", future["powerunit"]["body"])

    def test_brazil_published_lineup_replaces_pending_placeholders(self):
        ctx = dict(self.contexts["brazil"], status="live")
        self.assertIs(build.BESPOKE["brazil"], content_brazil.build_pages)
        pages = content_brazil.build_pages(ctx, self.env)
        for slug in ("rookies", "overview", "teams", "notes"):
            self.assertIn("Rafael Camara", pages[slug]["body"])
            for name in (
                "Leonardo Fornaroli", "Oscar Piastri", "Dino Beganovic",
                "Charles Leclerc", "Luke Browning", "Carlos Sainz",
                "Freddie Slater", "Nico Hulkenberg", "Gabriele Mini",
                "Pierre Gasly", "Colton Herta", "Sergio Perez",
            ):
                self.assertIn(name, pages[slug]["body"])
        self.assertNotIn("awaiting a verified update", pages["rookies"]["body"])
        self.assertIn("whole Sao Paulo weekend", pages["rookies"]["body"])
        self.assertIn("picked up his final Super Licence point", pages["rookies"]["body"])
        self.assertIn("does not confirm a 2027 seat", pages["rookies"]["body"])
        self.assertNotIn("Herta needs at least 100 km", pages["rookies"]["body"])
        self.assertIn(content_brazil.FP1_LINEUP, pages["rookies"]["body"])
        self.assertIn(content_brazil.FP1_RESULT, pages["rookies"]["body"])
        self.assertIn(content_brazil.THE_RACE_FP1, pages["rookies"]["body"])
        self.assertIn("100 km", pages["rookies"]["body"])

    def test_live_overview_marks_race_complete_when_classification_is_published(self):
        ctx = dict(
            self.contexts["brazil"],
            status="live",
            results=[{"label": "Race", "rows": [["1", "1", "Lando Norris"]]}],
        )
        overview = content_brazil.build_pages(ctx, self.env)["overview"]
        self.assertEqual(overview["kicker"], "Race complete · post-race")
        self.assertIn("official Race classification is published", overview["sub"])
        self.assertNotIn("weekend is under way", overview["sub"])

    def test_past_overview_uses_non_predictive_storyline_copy(self):
        pages = content_brazil.build_pages(
            self.contexts["brazil"], self.env
        )
        overview = pages["overview"]["body"]
        self.assertIn("Weekend takeaways", overview)
        for body in (overview, pages["notes"]["body"]):
            self.assertNotIn("Storylines to prepare", body)
            self.assertNotIn("Rain probability is high enough", body)
            self.assertNotIn("Late-season championship maths often becomes live", body)

    def test_generic_circuit_guide_title_does_not_repeat_circuit(self):
        ctx = next(
            event for event in build.season_gps()
            if event["dir"] == "las-vegas"
        )
        pages = content_generic.build_pages(ctx, self.env)
        self.assertEqual(pages["circuit"]["title"], "Las Vegas Strip Circuit Guide")

    def test_brazil_notes_link_to_published_session_coverage(self):
        body = content_brazil.build_pages(
            dict(self.contexts["brazil"], status="live"), self.env
        )["notes"]["body"]
        self.assertIn("Official classifications are published for FP1, FP2, FP3, Qualifying and Race", body)
        self.assertIn('href="results.html">Results</a>', body)
        self.assertIn('href="news.html">Weekend News</a>', body)
        self.assertNotIn("Recheck after each session", body)
        self.assertNotIn("Session-by-session commentary notes: awaiting", body)

    def test_brazil_pre_and_post_race_procedures_are_interpreted(self):
        pages = content_brazil.build_pages(
            dict(self.contexts["brazil"], status="live"), self.env
        )
        schedule = " ".join(pages["schedule"]["body"].split())
        self.assertIn("move to the anthem position at 13:40 BRT", schedule)
        self.assertIn("in place by 13:42", schedule)
        self.assertIn("national anthem was scheduled for 13:44", schedule)
        self.assertIn(content_brazil.FIA_PRE_RACE_URL + "#page=2", schedule)
        self.assertIn(content_brazil.FIA_PRE_RACE_URL + "#page=3", schedule)
        self.assertIn("1–3 boards are at the entrance", schedule)
        self.assertIn("full race attire", schedule)
        self.assertIn("classified fourth or lower proceed to the TV pen", schedule)
        self.assertIn("not a penalty or confirmation that any individual complied", schedule)
        self.assertIn(content_brazil.FIA_POST_RACE_URL + "#page=4", schedule)
        notes = " ".join(pages["notes"]["body"].split())
        self.assertIn("FIA race-day procedure", notes)
        self.assertIn(content_brazil.FIA_PRE_RACE_URL + "#page=2", notes)
        self.assertIn(content_brazil.FIA_POST_RACE_URL + "#page=2", notes)

    def test_brazil_race_recap_replaces_expired_pre_race_briefing(self):
        pages = content_brazil.build_pages(
            dict(self.contexts["brazil"], status="live"), self.env
        )
        for slug in ("overview", "notes"):
            body = " ".join(pages[slug]["body"].split())
            self.assertIn("wet-dry-wet 71-lap race", body)
            self.assertIn("Norris made another stop on Lap 49", body)
            self.assertIn("Rain returned at Lap 61", body)
            self.assertIn(
                "FIA Document 81 confirms the final classification after 71 laps and 305.879 km",
                body,
            )
            self.assertNotIn("Race classification remains provisional", body)
            self.assertIn(content_brazil.FIA_FINAL_RACE_CLASSIFICATION_URL, body)
            self.assertIn(content_brazil.FIA_EVENT, body)
            self.assertNotIn("two Soft stints and one Medium", body)
            self.assertNotIn("Post-qualifying tyre strategy", body)
        for slug in ("overview", "teams", "upgrades"):
            body = pages[slug]["body"]
            self.assertIn("Mercedes clinches constructors' title in Sao Paulo", body)
            self.assertIn("secured the 2026 Constructors' Championship in Brazil", body)
            self.assertNotIn("constructors' title still in play", body)
        tyres = " ".join(pages["tyres"]["body"].split())
        self.assertIn("Race strategy in the wet-dry-wet race", tyres)
        self.assertIn("Pre-race strategy forecast (for comparison)", tyres)
        self.assertIn("These dry-race projections did not describe the wet-dry-wet race", tyres)
        self.assertIn(content_brazil.F1_RACE_REPORT, tyres)
        self.assertIn(content_brazil.PIRELLI_RACE_REPORT, tyres)
        self.assertIn(content_brazil.PIRELLI_RACE_STINTS_IMAGE, tyres)
        self.assertIn("914 Soft laps (64%) and 521 Intermediate laps (36%)", tyres)
        self.assertIn("The separate pit-stop graphic records 58 stops", tyres)

    def test_brazil_final_points_review_is_linked_from_notes_and_schedule(self):
        pages = content_brazil.build_pages(
            dict(self.contexts["brazil"], status="live"), self.env
        )
        for slug in ("notes", "schedule"):
            self.assertIn("FIA Document 81", pages[slug]["body"])
            self.assertIn("FIA Document 82", pages[slug]["body"])
        self.assertIn(content_brazil.FIA_CHAMPIONSHIP_POINTS_URL, pages["notes"]["body"])

    def test_brazil_revised_power_unit_sheet_and_curfew_are_interpreted(self):
        pages = content_brazil.build_pages(
            dict(self.contexts["brazil"], status="live"), self.env
        )
        powerunit = pages["powerunit"]["body"]
        self.assertIn("240 km/h", powerunit)
        self.assertIn("2870–2970 m", powerunit)
        self.assertIn("3250 m on timing loop L17", powerunit)
        self.assertIn("3411 m on L18", powerunit)
        self.assertNotIn("3250 m (TBC)", powerunit)
        self.assertIn(
            "fia-brazil-8181546ca72d-ac646baaf86f1a4c-p2.png", powerunit
        )
        self.assertIn("power_unit_information_v2.pdf#page=2", powerunit)
        schedule = pages["schedule"]["body"]
        self.assertIn("Oracle Red Bull Racing and Aston Martin", schedule)
        self.assertIn(
            "Oracle Red Bull Racing's second and Aston Martin's third", schedule
        )
        self.assertIn("no action should be taken", schedule)
        self.assertIn("curfew_0.pdf", schedule)
        self.assertIn("FIA Document 47", schedule)
        self.assertIn("19:27 local time", schedule)
        self.assertIn("covers-on_time.pdf", schedule)
        self.assertIn(
            "FIA Competition Notes, Document 2, version 5 issue A",
            pages["tyres"]["body"],
        )
        self.assertNotIn("00:16 UTC", pages["tyres"]["body"])
        self.assertIn("FIA Technical Delegate Document 49", powerunit)
        self.assertIn("all listed items complied", powerunit)
        self.assertIn("fp3_and_qualifying_scrutineering.pdf", powerunit)

    def test_brazil_russell_penalty_is_attributed_and_not_mistaken_for_upgrade(self):
        body = content_brazil.build_pages(
            dict(self.contexts["brazil"], status="live"), self.env
        )["overview"]["body"]
        body = " ".join(body.split())
        self.assertIn("five-place drop", body)
        self.assertIn(content_brazil.RUSSELL_PENALTY, body)
        self.assertIn(content_brazil.FIA_NEW_PU_URL, body)
        self.assertIn(content_brazil.RUSSELL_FIA_PENALTY, body)
        self.assertIn("sixth against four allowed", body)
        self.assertIn("season-to-date usage report (Document 8)", body)
        self.assertIn("not an event-specific parts declaration", body)
        self.assertIn("do not establish whether the planned ADUO", body)
        self.assertIn(content_brazil.HAMILTON_F1_UPDATE, body)
        self.assertIn(content_brazil.FIA_HAMILTON_NEW_PU_URL, body)
        self.assertIn(content_brazil.FIA_HAMILTON_ADDITIONAL_PENALTY_URL, body)
        self.assertIn("further 65-place drop", body)
        self.assertIn("75-place penalty", body)
        self.assertIn("Car 44 qualified 11th", body)
        self.assertIn("official Formula1.com Starting Grid now also lists him 20th", body)
        self.assertIn("Verstappen qualified 16th and the official Starting Grid placed him 21st", body)
        self.assertIn("Perez qualified 21st and the official Starting Grid placed him 22nd", body)
        self.assertIn(content_brazil.F1_STARTING_GRID, body)
        self.assertNotIn("that position is not confirmed", body)
        self.assertNotIn("If Car 3 is classified in Qualifying", body)
        self.assertNotIn("If Car 11 is classified in Qualifying", body)
        self.assertNotIn("check the FIA event page", body)
        self.assertNotIn("14:00 UTC targeted FIA check", body)
        self.assertNotIn("12:46 UTC", body)
        powerunit = content_brazil.build_pages(
            dict(self.contexts["brazil"], status="live"), self.env
        )["powerunit"]["body"]
        powerunit = " ".join(powerunit.split())
        self.assertIn("brazil-new-pu-elements", powerunit)
        self.assertIn(content_brazil.FIA_NEW_PU_ASSET, powerunit)
        self.assertIn("Rafael Câmara", powerunit)
        self.assertIn(content_brazil.RUSSELL_FIA_PENALTY, powerunit)
        self.assertIn("Document 15 imposes a five-place", powerunit)
        self.assertIn(content_brazil.HAMILTON_F1_UPDATE, powerunit)
        self.assertIn(content_brazil.FIA_HAMILTON_NEW_PU_URL, powerunit)
        self.assertIn("Sixth of four; not compliant", powerunit)
        self.assertIn("Seventh of six; not compliant", powerunit)
        self.assertIn("FIA document</th>", powerunit)
        self.assertIn("additional 65-place penalty", powerunit)
        self.assertIn("official Starting Grid placed him 21st", powerunit)
        self.assertIn("official Starting Grid placed him 22nd", powerunit)
        self.assertIn("Starting Grid places Hamilton 20th", powerunit)
        self.assertNotIn("conditional Race-grid allocation", powerunit)
        self.assertIn("FIA Document 59's final Starting Grid applies both penalties", powerunit)
        self.assertIn("Lindblad starts 18th and Bortoleto 19th", powerunit)
        self.assertNotIn("application is unresolved", powerunit)
        self.assertNotIn("check the FIA event page", powerunit)
        notes = content_brazil.build_pages(
            dict(self.contexts["brazil"], status="live"), self.env
        )["notes"]["body"]
        notes = " ".join(notes.split())
        self.assertIn(content_brazil.FIA_HAMILTON_ADDITIONAL_PENALTY_URL, notes)
        self.assertIn("75 places cumulatively", notes)
        self.assertIn("penalty-adjusted official Starting Grid", notes)
        self.assertIn(
            "official Starting Grid page checked at 18:40 UTC agrees with FIA Document 59",
            notes,
        )
        self.assertIn(
            "FIA Document 81 later records the final Race classification after",
            notes,
        )
        self.assertIn(content_brazil.FIA_FINAL_RACE_CLASSIFICATION_URL, notes)
        self.assertIn("Lindblad 18th and Bortoleto 19th", notes)
        self.assertNotIn("still-pending official Starting Grid", notes)
        schedule = content_brazil.build_pages(
            dict(self.contexts["brazil"], status="live"), self.env
        )["schedule"]["body"]
        self.assertIn("lists all 22 qualifiers", schedule)
        self.assertIn("Document 59 is the final Starting Grid", schedule)
        self.assertIn("Document 59 is the final Starting Grid", schedule)
        self.assertIn("FIA Document 50, final Qualifying classification p. 2", schedule)
        self.assertIn("FIA Document 51, provisional Starting Grid p. 2", schedule)
        self.assertIn("Lindblad 18th and Bortoleto 19th", schedule)
        self.assertNotIn("application to this Race is unresolved", schedule)
        self.assertNotIn("No replacement start time", schedule)
        self.assertNotIn("Race is scheduled for 14:00", schedule)
        self.assertNotIn("approximate finish 16:00", schedule)
        self.assertIn(content_brazil.F1_STARTING_GRID, schedule)
        self.assertIn(content_brazil.THE_RACE_PROVISIONAL_GRID, schedule)

    def test_brazil_double_yellow_document_is_interpreted_in_briefings(self):
        pages = content_brazil.build_pages(
            dict(self.contexts["brazil"], status="live"), self.env
        )
        for slug in ("overview", "notes"):
            body = pages[slug]["body"]
            normalized = " ".join(body.split())
            for name in ("Franco Colapinto", "Alexander Albon", "Luke Browning",
                         "Rafael Câmara", "Dino Beganovic"):
                self.assertIn(name, normalized)
            self.assertIn(
                "not a race penalty or a revised FP1 classification", normalized
            )
            self.assertIn(content_brazil.FIA_FP1_DOUBLE_YELLOW_URL, normalized)

    def test_brazil_qualifying_grid_and_strategy_are_distinguished(self):
        pages = content_brazil.build_pages(
            dict(self.contexts["brazil"], status="live"), self.env
        )
        schedule = " ".join(pages["schedule"]["body"].split())
        self.assertIn("Lando Norris took pole in 1:27.470", schedule)
        self.assertIn("Document 51 was provisional and predates the final grid", schedule)
        self.assertIn("Do not substitute starting positions for qualifying results", schedule)
        self.assertNotIn("Qualifying and Starting Grid pages both returned", schedule)

        notes = " ".join(pages["notes"]["body"].split())
        self.assertIn("eight deleted Qualifying lap-time entries", notes)
        self.assertIn("Stroll's 1:42.680 lap", notes)
        self.assertIn(content_brazil.FIA_QUALIFYING_DELETIONS_URL, notes)
        self.assertIn(content_brazil.FIA_STROLL_DOUBLE_YELLOW_URL, notes)

        tyres = " ".join(pages["tyres"]["body"].split())
        self.assertIn("Pre-race strategy forecast (for comparison)", tyres)
        self.assertIn("Race strategy in the wet-dry-wet race", tyres)
        self.assertIn("Hamilton was first to switch to Softs at the end of Lap 14", tyres)
        self.assertIn("Norris's Soft stints lasted 33 and 13 laps", tyres)
        self.assertIn("Pirelli's 8 November race report confirms", tyres)
        self.assertIn(content_brazil.PIRELLI_RACE_REPORT, tyres)
        self.assertIn(content_brazil.PIRELLI_RACE_PIT_STOPS_IMAGE, tyres)
        self.assertIn("914 Soft laps (64%) and 521 Intermediate laps (36%)", tyres)
        self.assertIn("The separate pit-stop graphic records 58 stops", tyres)
        self.assertIn("two stints on Soft and one on Medium", tyres)
        self.assertIn("about three seconds quicker", tyres)
        self.assertIn("around ten seconds slower", tyres)
        self.assertNotIn("Long-run degradation data: awaiting a verified update.", tyres)
        self.assertIn("no graining and similar abrasion", tyres)
        self.assertIn("No driver-by-driver practice long-run table is transcribed here.", tyres)
        self.assertIn("Pirelli report itself gives no lap windows", tyres)
        self.assertIn("Soft → Medium → Soft", tyres)
        self.assertIn("23–29; 50–56", tyres)
        self.assertIn("16–22; 44–50", tyres)
        self.assertIn("28–34", tyres)
        self.assertIn(content_brazil.CCM_BRAZIL_STRATEGY, tyres)
        self.assertIn(content_brazil.BRAZIL_STRATEGY_ASSET, tyres)
        self.assertTrue(
            (Path(build.ROOT) / "assets_src" / content_brazil.BRAZIL_STRATEGY_ASSET).is_file()
        )
        self.assertIn("60% when published", tyres)
        self.assertNotIn("00:29 UTC", tyres)
        self.assertNotIn("00:16 UTC", tyres)
        self.assertNotIn("pre-qualifying assessment", tyres)
        self.assertIn(content_brazil.PIRELLI_FP2_STRATEGY, tyres)
        self.assertIn(content_brazil.PIRELLI_POST_QUALI_STRATEGY, tyres)
        self.assertIn("one new C3 Hard and one new C4 Medium for", tyres)
        self.assertIn("four new C5 Softs", tyres)
        self.assertIn("all six new/used cells for every driver", tyres)
        self.assertNotIn("lists new sets by compound only", tyres)
        self.assertNotIn("no driver-by-driver used figures are transcribed", tyres)
        self.assertNotIn("used-slick counts are zero", tyres)
        self.assertNotIn("not a strategy-window", tyres)

    def test_brazil_late_pu_penalties_are_hash_reviewed_and_grid_agreement_is_current(
        self,
    ):
        pages = content_brazil.build_pages(
            dict(self.contexts["brazil"], status="live"), self.env
        )
        for slug in ("overview", "powerunit", "notes", "schedule"):
            body = " ".join(pages[slug]["body"].split())
            self.assertIn(content_brazil.FIA_LINDBLAD_PU_PENALTY_URL, body)
            self.assertIn(content_brazil.FIA_BORTOLETO_PU_PENALTY_URL, body)
        notes = " ".join(pages["notes"]["body"].split())
        self.assertIn(
            "snapshot retrieved at 16:09 UTC still listed Lindblad 12th", notes
        )
        self.assertIn("Stroll 16th, Bottas 17th", notes)
        self.assertIn("Lindblad 18th and Bortoleto 19th", notes)
        self.assertNotIn("their application is unresolved", notes)
        schedule = " ".join(pages["schedule"]["body"].split())
        self.assertIn("Document 59 is the final Starting Grid", schedule)
        self.assertIn("Lindblad 18th and Bortoleto 19th", schedule)

        base = Path(__file__).parent / "data/brazil"
        results = json.loads((base / "session_results.json").read_text())
        grid = next(
            session for session in results["sessions"]
            if session["label"] == "Starting Grid"
        )
        grid_status = next(
            status for status in results["statuses"]
            if status["label"] == "Starting Grid"
        )
        self.assertIn(grid_status["state"], ("available", "conflict"))
        self.assertEqual(grid["retained"], grid_status["state"] == "conflict")
        if grid_status["state"] == "conflict":
            self.assertIn("conflicts with the verified FIA Document 59", grid_status["error"])
        grid_rows = {row[0]: row[1:3] for row in grid["rows"]}
        self.assertEqual(grid_rows["16"], ["18", "Lance Stroll STR"])
        self.assertEqual(grid_rows["17"], ["77", "Valtteri Bottas BOT"])
        self.assertEqual(grid_rows["18"], ["41", "Arvid Lindblad LIN"])
        self.assertEqual(grid_rows["19"], ["5", "Gabriel Bortoleto BOR"])
        race_status = next(
            status for status in results["statuses"] if status["label"] == "Race"
        )
        self.assertEqual(race_status["state"], "available")
        race = next(
            session for session in results["sessions"] if session["label"] == "Race"
        )
        self.assertEqual(len(race["rows"]), 22)
        self.assertEqual(race["source_url"], content_brazil.F1_RACE_RESULTS)
        self.assertFalse(race["retained"])

        review = json.loads((base / "coverage_review.json").read_text())
        media = json.loads((base / "fia_media.json").read_text())
        media_hashes = {item["url"]: item["sha256"] for item in media["documents"]}
        for filename in (
            "2026_sao_paulo_grand_prix_-_infringement_-_car_27_-_leaving_the_track_and_gaining_an_advantage.pdf",
            "2026_sao_paulo_grand_prix_-_summons_-_car_87_-_alleged_unsafe_release.pdf",
            "2026_sao_paulo_grand_prix_-_summons_-_car_16_-_alleged_unsafe_release_by_car_87.pdf",
        ):
            document = next(item for item in media["documents"]
                            if item["filename"] == filename)
            self.assertEqual(review["fia_sha256"].get(document["url"]),
                             document["sha256"])
        self.assertEqual(
            review["fia_sha256"].get(content_brazil.FIA_FINAL_STARTING_GRID_URL),
            media_hashes[content_brazil.FIA_FINAL_STARTING_GRID_URL],
        )
        self.assertEqual(grid["source_url"], content_brazil.FIA_FINAL_STARTING_GRID_URL)
        self.assertEqual(
            grid["source_sha256"], media_hashes[content_brazil.FIA_FINAL_STARTING_GRID_URL]
        )
        penalties = json.loads((base / "penalties_auto.json").read_text())
        hulkenberg = next(item for item in penalties if item["doc"] == "Doc 71")
        self.assertEqual(hulkenberg["driver"], "Nico Hulkenberg")
        self.assertEqual(hulkenberg["kind"], "penalty")
        self.assertIn("10 second time penalty", hulkenberg["outcome"])
        for document, url, driver in (
            ("Doc 56", content_brazil.FIA_LINDBLAD_PU_PENALTY_URL, "Arvid Lindblad"),
            ("Doc 57", content_brazil.FIA_BORTOLETO_PU_PENALTY_URL, "Gabriel Bortoleto"),
        ):
            self.assertEqual(review["fia_sha256"].get(url), media_hashes[url])
            record = next(item for item in penalties if item["doc"] == document)
            self.assertEqual(record["source_url"], url)
            self.assertEqual(record["driver"], driver)
            self.assertIn("Drop of 10 grid positions", record["outcome"])
        for document, url, driver, ordinal in (
            ("Doc 60", next(u for u in media_hashes if "car_27_" in u and "practice_start" in u), "Nico Hulkenberg", "3rd"),
            ("Doc 61", next(u for u in media_hashes if "car_11_" in u and "practice_start" in u), "Sergio Perez", "4th"),
            ("Doc 62", next(u for u in media_hashes if "car_6_" in u), "Isack Hadjar", "2nd"),
            ("Doc 63", next(u for u in media_hashes if "car_77_" in u), "Valtteri Bottas", "1st"),
        ):
            self.assertEqual(review["fia_sha256"].get(url), media_hashes[url])
            record = next(item for item in penalties if item["doc"] == document)
            self.assertEqual(record["source_url"], url)
            self.assertEqual(record["driver"], driver)
            self.assertEqual(record["kind"], "reprimand")
            self.assertIn("Reprimand (Driving)", record["outcome"])
            self.assertIn(ordinal, record["outcome"])

    def test_brazil_latest_post_race_fia_documents_are_reviewed(self):
        pages = content_brazil.build_pages(
            dict(self.contexts["brazil"], status="live"), self.env
        )
        base = Path(__file__).parent / "data/brazil"
        review = json.loads((base / "coverage_review.json").read_text())
        media = json.loads((base / "fia_media.json").read_text())
        media_by_name = {item["filename"]: item for item in media["documents"]}
        for filename, url in (
            (
                "2026_sao_paulo_grand_prix_-_infringement_-_race_deleted_lap_times.pdf",
                "https://www.fia.com/system/files/decision-document/2026_sao_paulo_grand_prix_-_infringement_-_race_deleted_lap_times.pdf",
            ),
            (
                "2026_sao_paulo_grand_prix_-_race_scrutineering.pdf",
                content_brazil.FIA_RACE_SCRUTINEERING_URL,
            ),
            (
                "2026_sao_paulo_grand_prix_-_infringement_-_car_87_-_unsafe_release.pdf",
                content_brazil.FIA_BEARMAN_UNSAFE_RELEASE_URL,
            ),
            (
                "2026_sao_paulo_grand_prix_-_infringement_-_car_16_-_causing_a_collision.pdf",
                content_brazil.FIA_LECLERC_COLLISION_URL,
            ),
            (
                "2026_sao_paulo_grand_prix_-_infringement_-_car_12_-_unsafe_release.pdf",
                content_brazil.FIA_ANTONELLI_UNSAFE_RELEASE_URL,
            ),
            (
                "2026_sao_paulo_grand_prix_-_final_race_classification.pdf",
                content_brazil.FIA_FINAL_RACE_CLASSIFICATION_URL,
            ),
            (
                "2026_sao_paulo_grand_prix_-_championship_points.pdf",
                content_brazil.FIA_CHAMPIONSHIP_POINTS_URL,
            ),
        ):
            document = media_by_name[filename]
            self.assertEqual(document["url"], url)
            self.assertEqual(review["fia_sha256"].get(url), document["sha256"])
            for page in document["pages"]:
                self.assertTrue(
                    (Path(__file__).parent / "assets_src" / page["asset"]).is_file()
                )

        latest_review = review["latest_fia_review"]
        self.assertEqual(latest_review["reviewed_at"], review["reviewed_at"])
        self.assertIn("Visually reviewed FIA Document 81", latest_review["basis"])
        self.assertIn("Visually reviewed FIA Document 82", latest_review["basis"])
        self.assertIn(content_brazil.FIA_FINAL_RACE_CLASSIFICATION_URL,
                      latest_review["sources"])
        self.assertIn(content_brazil.FIA_CHAMPIONSHIP_POINTS_URL,
                      latest_review["sources"])

        penalties = pages["penalties"]["body"]
        rows = re.findall(r"<tr>(.*?)</tr>", penalties, re.S)
        for document, driver, source in (
            (
                "Doc 78",
                "Oliver Bearman",
                content_brazil.FIA_BEARMAN_UNSAFE_RELEASE_URL,
            ),
            (
                "Doc 79",
                "Charles Leclerc",
                content_brazil.FIA_LECLERC_COLLISION_URL,
            ),
            (
                "Doc 80",
                "Kimi Antonelli",
                content_brazil.FIA_ANTONELLI_UNSAFE_RELEASE_URL,
            ),
        ):
            row = next(match for match in rows if f">{document}</a>" in match)
            self.assertIn(driver, row)
            self.assertIn(source, row)
            self.assertIn("5 second time penalty", row)
            self.assertIn('<details class="penalty-document"', row)
            self.assertIn("data-document-reader", row)

        notes = " ".join(pages["notes"]["body"].split())
        self.assertIn("22 deleted Race lap-time entries", notes)
        self.assertIn("Document 80 resolves Documents 68 and 69", notes)
        self.assertIn("Document 79 resolves Documents 72 and 73", notes)
        self.assertIn("Document 78 resolves Documents 74 and 75", notes)
        self.assertNotIn("remain summons, not findings", notes)
        powerunit = " ".join(pages["powerunit"]["body"].split())
        self.assertIn("Race scrutineering — FIA Document 77", powerunit)
        self.assertIn("all checked items and car weights complied", powerunit)

    def test_brazil_parc_ferme_report_is_hash_reviewed_and_not_a_penalty(self):
        pages = content_brazil.build_pages(
            dict(self.contexts["brazil"], status="live"), self.env
        )
        upgrades = " ".join(pages["upgrades"]["body"].split())
        powerunit = " ".join(pages["powerunit"]["body"].split())
        self.assertIn(content_brazil.FIA_PARC_FERME_PARTS_URL, upgrades)
        self.assertIn(content_brazil.FIA_PARC_FERME_PARTS_URL, powerunit)
        self.assertIn("performance-upgrade claims", upgrades)
        self.assertIn("not a Stewards' penalty decision", upgrades)
        self.assertIn("new Car 41 ICE and TC and Car 5 ES and PU-CE", powerunit)

        review = json.loads(
            (Path(__file__).parent / "data/brazil/coverage_review.json").read_text()
        )
        media = json.loads(
            (Path(__file__).parent / "data/brazil/fia_media.json").read_text()
        )
        document = next(
            item for item in media["documents"]
            if item["url"] == content_brazil.FIA_PARC_FERME_PARTS_URL
        )
        self.assertEqual(
            review["fia_sha256"][content_brazil.FIA_PARC_FERME_PARTS_URL],
            document["sha256"],
        )
        for page in (1, 2, 3):
            asset = f"fia-brazil-6b37cfed4f17-d33f7f0159074489-p{page}"
            self.assertIn(asset, upgrades)
            self.assertTrue((Path(__file__).parent / "assets_src" / f"{asset}.png").is_file())
            self.assertIn(
                f"{content_brazil.FIA_PARC_FERME_PARTS_URL}#page={page}", upgrades
            )

    def test_brazil_published_technical_sources_replace_generic_pending_copy(self):
        ctx = dict(self.contexts["brazil"], status="live")
        pages = content_brazil.build_pages(ctx, self.env)
        tyres = pages["tyres"]["body"]
        self.assertIn("brazil_pirelli_tyres_2026.webp", tyres)
        self.assertIn("brazil-tyre-limits", tyres)
        self.assertNotIn("Pirelli's compound allocation:", tyres)
        self.assertIn("tyre-preview-img", tyres)
        self.assertIn("brazil-energy-limits", pages["powerunit"]["body"])
        self.assertNotIn("once it is issued", pages["powerunit"]["body"])
        self.assertIn("Two Straight Mode zones, one Overtake activation", pages["circuit"]["body"])
        upgrades = pages["upgrades"]["body"]
        upgrades_text = " ".join(upgrades.split())
        self.assertIn("14:00 and 14:29 UTC listing checks", upgrades_text)
        self.assertIn("15:32 CET", upgrades_text)
        self.assertIn("FIA Document 12", upgrades_text)
        self.assertIn("lists four performance-motivated items", upgrades_text)
        self.assertIn("other ten teams each submitted an explicit nil return", upgrades_text)
        self.assertIn("Performance - Flow Conditioning", upgrades_text)
        self.assertIn("Performance - Local Load", upgrades_text)
        self.assertNotIn("If the filing appears", upgrades_text)
        for team, page, items in content_brazil.UPGRADE_SUBMISSIONS:
            self.assertIn(f'href="#upgrade-submission-{page}" data-document-reader', upgrades)
            self.assertIn(f'<details id="upgrade-submission-{page}">', upgrades)
            for number in ([page, page + 1] if items else [page]):
                asset = f"{content_brazil.FIA_UPGRADES_ASSET}-p{number}.png"
                self.assertIn(asset, upgrades)
                self.assertTrue((Path(__file__).parent / "assets_src" / asset).is_file())
                self.assertIn(content_brazil.FIA_UPGRADES_URL + f"#page={number}", upgrades)
        self.assertEqual(upgrades.count('<details id="upgrade-submission-'), 11)
        self.assertNotIn("12:46 UTC", pages["upgrades"]["body"])
        self.assertNotIn("Review at 06:05 UTC", pages["upgrades"]["body"])
        powerunit = pages["powerunit"]["body"]
        usage = re.search(
            r'<table class="data compact" id="brazil-pu-usage">(.*?)</table>',
            powerunit,
            re.S,
        )
        self.assertIsNotNone(usage)
        self.assertEqual(len(re.findall(r"<tr>", usage.group(1))), 23)
        self.assertIn("<td>63</td><td>George Russell</td><td>5</td><td>5</td><td>5</td>"
                      "<td>4</td><td>4</td><td>4</td><td>5</td>", usage.group(1))
        self.assertIn("pu_elements_used_per_driver_up_to_now.pdf#page=2", powerunit)
        new_elements = re.search(
            r'<table class="data compact" id="brazil-new-pu-elements">(.*?)</table>',
            powerunit,
            re.S,
        )
        self.assertIsNotNone(new_elements)
        for row in (
            "<td>41</td><td>Racing Bulls RB Ford</td><td>Arvid Lindblad</td>"
            "<td>ICE</td><td>6</td><td>4</td>"
            "<td>Seventh of four; not compliant</td><td>55</td>",
            "<td>41</td><td>Racing Bulls RB Ford</td><td>Arvid Lindblad</td>"
            "<td>TC</td><td>5</td><td>4</td>"
            "<td>Sixth of four; not compliant</td><td>55</td>",
            "<td>05</td><td>Audi</td><td>Gabriel Bortoleto</td>"
            "<td>ES</td><td>5</td><td>3</td>"
            "<td>Sixth of three; not compliant</td><td>55</td>",
            "<td>05</td><td>Audi</td><td>Gabriel Bortoleto</td>"
            "<td>PU-CE</td><td>5</td><td>3</td>"
            "<td>Sixth of three; not compliant</td><td>55</td>",
        ):
            self.assertIn(row, new_elements.group(1))
        self.assertIn("not a Stewards' penalty decision", powerunit)
        self.assertIn("not a Stewards' penalty decision", pages["overview"]["body"])
        notes = " ".join(pages["notes"]["body"].split())
        self.assertIn("no grid penalty is inferred", notes)
        for page, asset in (
            (2, content_brazil.FIA_NEW_PU_REV3_P2_ASSET),
            (3, content_brazil.FIA_NEW_PU_REV3_P3_ASSET),
        ):
            self.assertIn(f"{asset}.png", powerunit)
            self.assertTrue((Path(build.ROOT) / "assets_src" / f"{asset}.png").is_file())
            self.assertIn(content_brazil.FIA_NEW_PU_REV3_URL + f"#page={page}", powerunit)
        for slug in ("tyres", "powerunit", "circuit"):
            body = pages[slug]["body"]
            for asset in re.findall(r'src="\.\./assets/([^"]+)"', body):
                self.assertTrue((Path(build.ROOT) / "assets_src" / asset).is_file(), asset)
            media = f1lib.render_fia_media(ctx, slug, body)
            for asset in re.findall(r'src="\.\./assets/(fia-[^"]+)"', body):
                self.assertNotIn(asset, media)

    def test_mexico_published_pirelli_preview_replaces_pending_compound_copy(self):
        body = content_generic.build_pages(
            self.contexts["mexico"], self.env
        )["tyres"]["body"]
        self.assertIn("C3 Hard / C4 Medium / C5 Soft", body)
        self.assertIn("mexico_pirelli_tyres_2026.webp", body)
        self.assertIn(
            "what-tyres-will-the-teams-and-drivers-have-for-the-2026-mexico-city-grand-prix",
            body,
        )
        self.assertIn("Full-resolution original", body)
        self.assertNotIn("Pirelli's compound allocation:", body)
        self.assertTrue(
            (Path(build.ROOT) / "assets_src" / "mexico_pirelli_tyres_2026.webp").is_file()
        )

    def test_past_generic_tyre_page_does_not_keep_friday_pending_placeholder(self):
        future_ctx = dict(self.contexts["mexico"], status="future")
        future = content_generic.build_pages(future_ctx, self.env)["tyres"]["body"]
        self.assertIn("Long-run degradation data: awaiting a verified update.", future)
        past = content_generic.build_pages(
            dict(self.contexts["mexico"], status="past"), self.env
        )["tyres"]["body"]
        self.assertNotIn("Long-run degradation data: awaiting a verified update.", past)
        self.assertIn("No source-reviewed stint-by-stint degradation transcription", past)
        self.assertIn("not stint data", past)

    def test_all_seventeen_surfaces_are_authored_or_engine_provided(self):
        engine_pages = {"results", "news", "h2h", "reliability", "penalties"}
        for slug, pages in (("italy", self.italy()), ("spain", self.spain()),
                            ("bahrain", self.bahrain())):
            nav = {row[0] for row in self.contexts[slug]["nav"]}
            self.assertEqual(len(nav), 17)
            self.assertFalse(nav - set(pages) - engine_pages)
            self.assertTrue(all(page["body"].strip() for page in pages.values()))

    def test_standings_subtitle_tracks_event_phase(self):
        future_ctx = dict(self.contexts["bahrain"], status="future", results=[])
        future = content_generic.build_pages(future_ctx, self.env)
        completed_ctx = dict(
            future_ctx, status="past", results=[{"label": "Race"}]
        )
        completed = content_generic.build_pages(completed_ctx, self.env)
        live_ctx = dict(future_ctx, status="live")
        live = content_generic.build_pages(live_ctx, self.env)
        self.assertIn("ahead of this round", future["standings"]["sub"])
        self.assertIn(
            self.contexts["bahrain"]["standings"]["summary"],
            future["overview"]["body"],
        )
        self.assertIn(
            self.contexts["bahrain"]["standings"]["as_of"],
            future["overview"]["body"],
        )
        self.assertIn("Full drivers and constructors standings",
                      future["overview"]["body"])
        without_standings = content_generic.build_pages(
            dict(future_ctx, standings={}), self.env
        )
        self.assertNotIn("Official championship snapshot",
                         without_standings["overview"]["body"])
        self.assertIn(
            "before this Grand Prix's Race classification",
            live["standings"]["sub"],
        )
        self.assertIn("after the completed Grand Prix", completed["standings"]["sub"])

    def test_sepang_pirelli_preview_is_full_and_source_linked(self):
        body = self.bahrain()["tyres"]["body"]
        self.assertIn("../assets/bahrain_pirelli_tyres_2026.webp", body)
        self.assertIn("4vcrMxYY9DWg7PwyiNMrEV", body)
        self.assertIn("Official Pirelli event-preview graphic", body)
        self.assertTrue(
            (Path(build.ROOT) / "assets_src" / "bahrain_pirelli_tyres_2026.webp").is_file()
        )

    def test_singapore_uses_verified_event_specific_coverage(self):
        self.assertIs(build.BESPOKE["singapore"], content_singapore.build_pages)
        pages = self.singapore()
        tyres = pages["tyres"]["body"]
        self.assertIn("../assets/singapore_pirelli_tyres_2026.webp", tyres)
        self.assertIn("4rG7uAn2d6vveGmRlkE5RM", tyres)
        self.assertIn("C3 / C4 / C5", tyres)
        self.assertTrue(
            (Path(build.ROOT) / "assets_src" / "singapore_pirelli_tyres_2026.webp").is_file()
        )

        self.assertIn("Heat Hazard", pages["overview"]["body"])
        self.assertIn("Heat Hazard", pages["schedule"]["body"])
        self.assertIn("Heat Hazard", pages["notes"]["body"])
        circuit = pages["circuit"]["body"]
        self.assertIn("five Straight Mode zones", circuit)
        self.assertIn("30 m after Turn 17", circuit)
        self.assertIn("A5", circuit)

        upgrades = pages["upgrades"]["body"]
        for team in ("McLaren", "Mercedes", "Red Bull"):
            self.assertIn(team, upgrades)
        self.assertIn("No updates submitted", upgrades)
        self.assertNotIn("will be populated", upgrades)

        overview = pages["overview"]["body"]
        self.assertIn("George Russell", overview)
        self.assertIn("1:32.274", overview)

    def test_singapore_figures_fit_screen_and_support_zoom(self):
        pages = self.singapore()
        for name in ("tyres", "upgrades", "circuit", "powerunit"):
            figures = re.findall(r"<figure.*?</figure>", pages[name]["body"], re.S)
            self.assertTrue(figures, name)
            for figure in figures:
                if "fia-singapore-" not in figure and "singapore_pirelli_" not in figure:
                    continue
                self.assertIn('class="circuit-fig"', figure)
                self.assertIn('class="circuit-img tyre-preview-img"', figure)
                self.assertIn('onclick="zoomImg(this)"', figure)
                self.assertIn('role="button" tabindex="0"', figure)
                self.assertIn("event.key==='Enter'", figure)
                self.assertIn("event.key===' '", figure)
                self.assertIn("Click to zoom / full screen.", figure)

    def test_sepang_carries_colapinto_sanction_with_original_fia_reader(self):
        pages = self.bahrain()
        article = content_bahrain.F1_PENALTY_ARTICLE
        pdf = content_bahrain.FIA_DOC_66
        for page in ("overview", "notes", "penalties"):
            self.assertIn("five-place drop", pages[page]["body"])
            self.assertIn(article, pages[page]["body"])
            self.assertIn(pdf, pages[page]["body"])
        penalty = pages["penalties"]["body"]
        row = next(
            match.group(1)
            for match in re.finditer(r"<tr>(.*?)</tr>", penalty, re.S)
            if ">Azerbaijan Doc 66</a>" in match.group(1)
        )
        self.assertIn("10-second time penalty converted to five grid places", row)
        self.assertIn("Turn 1 collision with team-mate Pierre Gasly", row)
        self.assertNotIn("Overtaking under yellow flags", row)
        self.assertIn('<details class="penalty-document"', row)
        self.assertIn("data-document-reader", row)
        self.assertIn("fia-azerbaijan-b7d2f0775263-9d5a9ffc644dfc50-p1.png", row)
        self.assertIn("fia-azerbaijan-b7d2f0775263-9d5a9ffc644dfc50-p2.png", row)
        self.assertIn("Qualifying and the official Bahrain starting grid are still",
                      pages["penalties"]["body"])

    def test_sepang_team_watch_replaces_placeholder_with_dated_official_form(self):
        page = self.bahrain()["teams"]
        body = page["body"]
        self.assertIn("Baku to Sepang: team-by-team watch", body)
        self.assertIn(content_bahrain.F1_AZERBAIJAN_RESULT, body)
        self.assertIn("one-race form, not season totals", body)
        self.assertNotIn("Team-by-team weekend storylines: awaiting", body)
        for team in (
            "Mercedes", "Red Bull Racing", "Ferrari", "McLaren", "Racing Bulls",
            "Haas F1 Team", "Williams", "Audi", "BWT Alpine F1 Team", "Cadillac",
            "Aston Martin Aramco F1 Team",
        ):
            self.assertIn(f"<th scope=\"row\">{team}</th>", body)
        self.assertIn("Colapinto DNF; Gasly DNF", body)
        self.assertIn("confirmed five-place grid drop", body)

    def test_cross_event_penalty_does_not_hide_same_number_local_document(self):
        ctx = self.contexts["bahrain"]
        local = dict(
            doc="Doc 66", no="1", driver="Local driver", team="Local team",
            session="Race", fact="Local matter", outcome="Local ruling",
            kind="warning", source_url="https://www.fia.com/system/files/local.pdf",
        )
        carryover = dict(
            doc="Azerbaijan Doc 66", source_event="azerbaijan", no="43",
            driver="Franco Colapinto", session="Race", fact="Carry-over",
            outcome="Five grid places", kind="penalty",
            source_url=content_bahrain.FIA_DOC_66,
        )
        with patch.object(f1lib, "_load_auto", return_value=[local]):
            body = f1lib.render_penalties(ctx, [carryover])
        self.assertIn("Azerbaijan Doc 66", body)
        self.assertIn("Local driver", body)
        self.assertIn("Local ruling", body)

    def test_completed_italy_leads_with_sourced_race_chronology(self):
        pages = self.italy()
        self.assertIn("Completed 6 September", pages["overview"]["kicker"])
        for slug in ("overview", "notes", "teams"):
            body = pages[slug]["body"]
            self.assertIn("6 September: Antonelli wins from P19", body)
            self.assertIn(content_italy.RACE_REPORT_URL, body)
            self.assertLess(body.index("Qualifying and grid"), body.index("Opening laps"))
            self.assertLess(body.index("Opening laps"), body.index("Strategy split"))
            self.assertLess(body.index("Strategy split"), body.index("Finish:"))
        self.assertIn("Pre-race briefing archive", pages["overview"]["body"])
        self.assertIn("Antonelli wins at Monza from P19", pages["news"]["body"])
        self.assertNotIn("Session-by-session commentary notes: awaiting", pages["notes"]["body"])

    def test_italy_practice_data_and_actual_strategy_replace_stale_placeholder(self):
        body = self.italy()["tyres"]["body"]
        self.assertIn('href="results.html">FP2 clean-lap long runs', body)
        self.assertIn("not a fitted degradation curve", body)
        self.assertIn("fresh mediums under the later VSC", body)
        self.assertNotIn("Long-run degradation data: awaiting", body)
        self.assertNotIn("every driver must use both compounds", body)
        self.assertNotIn("top-10 runners who start on their Q2 time", body)
        self.assertIn("no requirement for top-ten qualifiers", body)
        self.assertNotIn("Tyre sets available for the race (official)", body)
        self.assertFalse(hasattr(content_italy, "TYRES_AVAILABLE_FOR_RACE"))

    def test_italian_home_win_history_is_not_frozen_before_race(self):
        pages = self.italy()
        for slug in ("overview", "facts", "moments"):
            self.assertNotIn("No Italian driver has won", pages[slug]["body"])
            self.assertNotIn("No Italian has won", pages[slug]["body"])
        self.assertIn("2026 — Antonelli wins", pages["moments"]["body"])
        self.assertIn("2021–2025", pages["facts"]["body"])
        self.assertIn("Current-grid track-history", pages["facts"]["body"])

    def test_automatic_comparisons_and_pit_data_are_preserved(self):
        with patch.object(content_italy, "auto_h2h", return_value="EVENT_H2H"), \
             patch.object(content_italy, "render_reliability", return_value="PIT_DATA") as pits:
            pages = self.italy()
        self.assertIn("EVENT_H2H", pages["h2h"]["body"])
        self.assertNotIn("No audited season-long", pages["h2h"]["body"])
        self.assertEqual(pages["reliability"]["body"], "PIT_DATA")
        self.assertIn("suspected car damage", pits.call_args.kwargs["intro_html"])
        self.assertIn("not establish medical clearance", pits.call_args.kwargs["intro_html"])

    def test_madrid_confirmed_replacements_are_not_pending(self):
        pages = self.spain()
        for slug in ("overview", "notes", "rookies", "teams"):
            self.assertIn("Liam Lawson", pages[slug]["body"])
            self.assertIn("Yuki Tsunoda", pages[slug]["body"])
            self.assertIn(content_spain.LINEUP_URL, pages[slug]["body"])
        self.assertNotIn("Reserve or replacement driver changes: awaiting",
                         pages["rookies"]["body"])
        self.assertIn("Rookie FP1 line-ups", pages["rookies"]["body"])
        self.assertNotIn("Team-by-team weekend storylines: awaiting", pages["teams"]["body"])

    def test_madrid_history_and_unknowns_are_explicit(self):
        pages = self.spain()
        for slug in ("facts", "moments"):
            self.assertIn("not applicable before its debut", pages["facts"]["body"])
            self.assertIn("different-track", pages["facts"]["body"])
        self.assertNotIn("Past winners, polesitters and weekend-specific trivia: awaiting",
                         pages["facts"]["body"])
        self.assertIn("Antonelli won the Madring's inaugural Grand Prix", pages["moments"]["body"])
        self.assertIn("Measured long-run degradation and stint strategy: unavailable in this build",
                      pages["tyres"]["body"])
        self.assertIn("no Madrid Heat Hazard", pages["schedule"]["body"])
        self.assertIn("Hadjar", pages["schedule"]["body"])
        self.assertIn("WEATHER_CARDS", pages["schedule"]["body"])

    def test_madrid_permutations_are_dated_and_do_not_reuse_old_scoring(self):
        body = self.spain()["standings"]["body"]
        self.assertIn("Madrid's effect on the title fight", body)
        self.assertIn("widened his lead, it did not narrow it", body)
        self.assertIn("Russell concedes the title fight", body)
        self.assertNotIn("10 September snapshot", body)
        self.assertIn(self.contexts["spain"]["standings"]["drivers"], body)

    def test_sepang_compounds_and_2026_overtaking_modes_are_current(self):
        pages = content_generic.build_pages(self.contexts["bahrain"], self.env)
        tyres = pages["tyres"]["body"]
        circuit = pages["circuit"]["body"]
        powerunit = pages["powerunit"]["body"]
        notes = pages["notes"]["body"]

        self.assertIn("C2 Hard / C3 Medium / C4 Soft", tyres)
        self.assertIn(
            "https://press.pirelli.com/tyre-compound-selections-for-baku-sepang-and-singapore/",
            tyres,
        )
        self.assertIn("not a driver-by-driver remaining-set inventory", tyres)
        self.assertNotIn("Pirelli's compound allocation: awaiting", tyres)
        self.assertIn("Sepang's asphalt is abrasive", tyres)
        self.assertIn("rates tyre stress and abrasion 4/5", tyres)
        self.assertIn("Turns 6–12 section was resurfaced in 2023", tyres)
        self.assertIn("additional levelling and cleaning took place", tyres)
        self.assertIn("overall surface characteristics remain similar to 2017", tyres)
        self.assertNotIn("has not been resurfaced since", tyres)
        self.assertIn("lap-time differential between one- and two-stop strategies", tyres)
        self.assertNotIn("Historically one of the toughest tyre circuits", tyres)
        self.assertIn("Straight Mode zones", circuit)
        self.assertIn("4", circuit)
        self.assertIn("start/finish straight", circuit)
        self.assertIn("Turns 3–4, 8–9 and 14–15", circuit)
        self.assertIn(
            "https://www.formula1.com/en/latest/article/"
            "circuit-guide-everything-you-need-to-know-about-the-sepang-international-circuit."
            "2KTLvyxBXmwVftSJxmYeZ2",
            circuit,
        )
        self.assertIn("Straight Mode zones", notes)
        self.assertIn("Overtake activation", notes)
        self.assertIn("Circuit Map v4", circuit)
        self.assertIn("absolute Overtake line distances TBC", circuit)
        self.assertIn("Overtake activation zones", circuit)
        self.assertNotIn("Not confirmed", circuit)
        self.assertNotIn("DRS", circuit)
        self.assertNotIn("with DRS", pages["overview"]["body"])
        self.assertIn("Straight Mode", powerunit)
        self.assertIn("<strong>Overtake</strong>", powerunit)
        self.assertEqual(pages["powerunit"]["title"], "Power Unit & Overtake")
        self.assertNotIn("override", powerunit.casefold())

    def test_bahrain_published_fia_maps_are_transcribed(self):
        pages = self.bahrain()
        powerunit = pages["powerunit"]["body"]
        circuit = pages["circuit"]["body"]
        tyres = pages["tyres"]["body"]
        notes = pages["notes"]["body"]

        for value in (
            "8.5 MJ", "9.0 MJ", "7.5 MJ", "3365 m", "100 kW/s",
            "T4–T7 (1550–2500 m)", "T9–T14 (3100–4100 m)",
            "5110 m (TBC)", "5160 m (TBC)", "loop L18", "loop L19",
        ):
            self.assertIn(value, powerunit)
        self.assertIn(
            "../assets/fia-bahrain-776bb5f3f154-50419bb38d97434c-p2.png",
            powerunit,
        )
        self.assertIn(content_bahrain.FIA_PU_URL + "#page=2", powerunit)
        self.assertNotIn(
            "The FIA power-unit and energy-map document for this event: awaiting",
            powerunit,
        )

        self.assertIn("FIA Circuit Map v4", circuit)
        self.assertIn("65 m after T15", circuit)
        self.assertIn("85 m after T15", circuit)
        self.assertIn("45 m before the exit of T15", circuit)
        self.assertIn("Overtake activation zones", circuit)
        self.assertIn(content_bahrain.FIA_CIRCUIT_MAP_URL + "#page=2", circuit)

        for value in (
            "25.0 psi", "≥25.5 psi", "−3.25°", "0.124",
            "0.122", "2 hours", "Mandatory race tyres:</strong> C2 and C3",
        ):
            self.assertIn(value, tyres)
        self.assertIn(content_bahrain.FIA_TYRE_PREVIEW_URL + "#page=2", tyres)
        self.assertIn("3365 m at 100 kW/s", notes)
        self.assertIn("both TBC", notes)
        self.assertIn("during and after qualifying", " ".join(notes.split()))
        self.assertIn("invalidates that lap time", notes)
        self.assertIn(
            "may also invalidate the immediately following lap time",
            notes,
        )
        self.assertIn("less than 90 seconds remaining", notes)
        self.assertIn(content_bahrain.FIA_RD_NOTES_URL + "#page=7", notes)

    def test_sepang_preview_is_responsive_and_preserves_original(self):
        body = self.bahrain()["tyres"]["body"]
        self.assertIn('class="circuit-img tyre-preview-img"', body)
        self.assertIn('class="circuit-fig"', body)
        self.assertIn('role="button" tabindex="0"', body)
        self.assertIn("event.key==='Enter'", body)
        self.assertIn("Full-resolution original", body)
        self.assertNotIn('class="tyre-fig"', body)
        self.assertIn("22.5 seconds pit-stop loss", body)

    def test_sepang_heat_grid_reports_and_history_are_source_qualified(self):
        pages = self.bahrain()
        for slug in ("overview", "schedule", "notes"):
            self.assertIn("Heat Hazard declared", pages[slug]["body"])
            self.assertIn(content_bahrain.HEAT_URL, pages[slug]["body"])
        for slug in ("overview", "penalties", "powerunit", "notes"):
            self.assertIn("not yet event rulings", pages[slug]["body"])
            self.assertIn("Isack Hadjar", pages[slug]["body"])
        self.assertIn("06:00–07:00 Tallinn", pages["upgrades"]["body"])
        self.assertIn("distinct from the Car Presentation Submissions", pages["upgrades"]["body"])
        self.assertIn("second race and", pages["moments"]["body"])
        self.assertNotIn("Brawn GP's first race", pages["moments"]["body"])
        self.assertIn("complied", pages["powerunit"]["body"])

    def test_sepang_all_upgrade_rows_and_inline_sources_are_populated(self):
        submissions = content_bahrain.UPGRADE_SUBMISSIONS
        self.assertEqual(len(submissions), 11)
        self.assertEqual(sum(len(items) for _, _, items in submissions), 14)
        self.assertEqual(sum(bool(items) for _, _, items in submissions), 7)
        self.assertEqual([name for name, _, items in submissions if not items],
                         ["Williams", "Aston Martin", "Audi", "Cadillac"])
        self.assertEqual(len(next(items for team, _, items in submissions if team == "Mercedes")), 7)
        pages = self.bahrain()
        body = pages["upgrades"]["body"]
        self.assertNotIn("FIA car presentation submissions for this round: awaiting", body)
        self.assertNotIn("not yet a filed component", body)
        for team, page, items in submissions:
            self.assertIn(f'href="#upgrade-submission-{page}" data-document-reader', body)
            self.assertIn(f'<details id="upgrade-submission-{page}">', body)
            for number in ([page, page + 1] if items else [page]):
                asset = f"{content_bahrain.UPGRADES_ASSET}-p{number}.png"
                self.assertIn(asset, body)
                self.assertTrue((Path(__file__).parent / "assets_src" / asset).is_file())
                self.assertIn(content_bahrain.UPGRADES_URL + f"#page={number}", body)
        self.assertEqual(body.count('<details id="upgrade-submission-'), 11)
        for slug in ("overview", "teams", "notes"):
            self.assertIn("FIA Document 12", pages[slug]["body"])
        media = f1lib.render_fia_media(self.contexts["bahrain"], "upgrades", body)
        self.assertNotIn(content_bahrain.UPGRADES_ASSET, media)

    def test_sepang_pu_inventory_has_all_named_drivers_and_dated_scope(self):
        body = self.bahrain()["powerunit"]["body"]
        table = body.split('id="sepang-pu-inventory">', 1)[1].split("</table>", 1)[0]
        rows = re.findall(r"<tr>(.*?)</tr>", table.split("<tbody>", 1)[1], re.S)
        self.assertEqual(len(rows), 22)
        self.assertTrue(all(len(re.findall(r"<td>", row)) == 9 for row in rows))
        self.assertIn("<td>Fernando Alonso</td><td>5</td><td>5</td><td>3</td><td>5</td><td>7</td><td>6</td><td>9</td>", table)
        self.assertIn("not remaining allocation or final post-Sepang totals", body)
        self.assertIn("Friday 08:30 snapshot", body)
        self.assertIn("pu_elements_used_per_driver_up_to_now.pdf#page=2", body)

    def test_event_specific_fia_cautions_and_values_survive(self):
        italy, spain = self.italy(), self.spain()
        self.assertIn("5.0 MJ", italy["powerunit"]["body"])
        self.assertIn("Pre-running snapshot, not final post-Monza totals", italy["powerunit"]["body"])
        self.assertIn("Document 33", italy["powerunit"]["body"])
        self.assertIn("1:42.0 between the Safety Car lines", italy["circuit"]["body"])
        self.assertIn("during and after qualifying", italy["circuit"]["body"])
        self.assertIn(content_italy.FIA_SC_TIME_URL, italy["circuit"]["body"])
        for slug in ("overview", "facts", "notes", "circuit", "powerunit"):
            self.assertIn("5.414 km", spain[slug]["body"])
            self.assertIn("5.416 km", spain[slug]["body"])
        self.assertIn("7.5 MJ", spain["powerunit"]["body"])
        self.assertIn("L24 at 5160 m", spain["powerunit"]["body"])
        self.assertIn("L25 at 5230 m", spain["powerunit"]["body"])
        self.assertIn("Document 25", spain["powerunit"]["body"])
        self.assertIn("Team-by-team car presentation submissions", spain["upgrades"]["body"])


class AzerbaijanParityTests(unittest.TestCase):
    def setUp(self):
        self.ctx = next(ctx for ctx in build.season_gps() if ctx["dir"] == "azerbaijan")
        self.ctx.update(status="live", results=[], extra={}, weather={}, weather_ok=False)
        self.env = {"schedule_rows": lambda: "SCHEDULE_ROWS",
                    "weather_cards": lambda: "WEATHER_CARDS", "weather_ok": False}
        self.pages = content_azerbaijan.build_pages(self.ctx, self.env)

    def test_directory_url_has_an_overview_redirect(self):
        ctx = dict(self.ctx)
        ctx["nav"] = [row for row in ctx["nav"] if row[0] == "overview"]
        ctx["pages"] = lambda *_: {"overview": self.pages["overview"]}
        files = mock_open()
        lib = content_azerbaijan.f1lib
        with patch.object(lib, "prepare"), patch.object(lib.os.path, "exists", return_value=False), \
             patch.object(lib.os.path, "isdir", return_value=False), \
             patch.object(lib.os, "makedirs"), patch.object(lib, "shell", return_value="OVERVIEW"), \
             patch.object(lib, "render_index", return_value="SEASON_INDEX"), \
             patch("builtins.open", files):
            lib.build_all([ctx])
        files.assert_any_call(lib.os.path.join(lib.OUT, "azerbaijan", "index.html"), "w")
        writes = "".join(call.args[0] for call in files().write.call_args_list)
        self.assertIn('content="0; url=overview.html"', writes)
        self.assertIn('rel="canonical" href="overview.html"', writes)

    def test_seventeen_surfaces_preserve_automatic_feeds(self):
        automatic = {"results", "news", "h2h"}
        self.assertEqual({n[0] for n in self.ctx["nav"]}, set(self.pages) | automatic)
        with patch.object(content_azerbaijan.f1lib, "auto_reliability",
                          return_value="LIVE_PIT_TABLE"):
            pages = content_azerbaijan.build_pages(self.ctx, self.env)
        self.assertIn("LIVE_PIT_TABLE", pages["reliability"]["body"])

    def test_automatic_news_subtitle_stays_phase_accurate(self):
        pending = f1lib.news_page_subtitle(self.ctx)
        complete = f1lib.news_page_subtitle(
            dict(self.ctx, results=[{"label": "Race"}])
        )
        self.assertIn("as each session is completed", pending)
        self.assertIn("the Race is complete", complete)
        self.assertNotIn("rerun during the weekend", complete)

    def test_visually_reviewed_prescriptions_correct_old_errors(self):
        body = self.pages["tyres"]["body"]
        self.assertIn("C3 and C4", body)
        self.assertIn("not C5", body)
        self.assertIn("70&deg;C for slicks\nand intermediates", body)
        self.assertIn("40&deg;C for wets", body)
        self.assertIn("19.5-second", body)
        self.assertIn("not on Pirelli's", body)
        self.assertNotIn("after Friday practice", body)
        self.assertNotIn("mandatory race tyres alongside C5", body)
        self.assertIn(content_azerbaijan.PREVIEW_IMAGE, body)
        self.assertIn(content_azerbaijan.FIA_TYRES_ASSET, body)

    def test_race_day_tyres_replace_stale_inventory_and_illustrative_windows(self):
        body = self.pages["tyres"]["body"]
        for text in ("Laps 26–32", "Laps 16–22", "Laps 21–27",
                     content_azerbaijan.STRATEGY_URL, content_azerbaijan.STRATEGY_IMAGE,
                     "not on Pirelli's", "not a per-driver fitted",
                     "only drivers without a new Medium", "Sainz has no new Soft"):
            self.assertIn(text, body)
        for text in ("No verified post-qualifying race-set chart", "Laps 24–31",
                     "Laps 17–24", "Laps 18–26", "only if Thursday long runs"):
            self.assertNotIn(text, body)
        for slug in ("overview", "notes"):
            self.assertIn("26 September race-day tyre update", self.pages[slug]["body"])
            self.assertIn("Medium–Soft laps 26–32", self.pages[slug]["body"])

    def test_baku_inventory_matches_reviewed_image_and_all_22_entrants(self):
        lib = content_azerbaijan.f1lib
        root = Path(__file__).parent
        saved = json.loads((root / "data/azerbaijan/race_tyres_verified.json").read_text())
        snapshot = {key: saved[key] for key in ("year", "gp", "race_date")}
        snapshot["chart"] = {"sha256": saved["source_sha256"]}
        verified = lib.reviewed_race_tyres(self.ctx, snapshot)
        self.assertEqual(verified["state"], "verified")
        asset = f"race-tyres-2026-azerbaijan-{verified['source_sha256'][:16]}.webp"
        self.assertEqual(verified["source_sha256"], hashlib.sha256(
            (root / "assets_src" / asset).read_bytes()).hexdigest())
        self.assertEqual(verified["compounds"], ["C3", "C4", "C5"])
        self.assertEqual(set(verified["drivers"]), {
            "PIA", "NOR", "RUS", "ANT", "VER", "HAD", "LEC", "HAM", "ALB",
            "SAI", "LIN", "LAW", "STR", "ALO", "OCO", "BEA", "HUL", "BOR",
            "GAS", "COL", "PER", "BOT",
        })
        for code, counts in verified["drivers"].items():
            with self.subTest(driver=code):
                self.assertEqual(counts[4:], [1, 0])
                self.assertEqual(counts[2:4], [0, 1] if code in ("RUS", "ANT") else [1, 0])
        self.assertEqual(verified["drivers"]["ANT"][:2], [4, 1])
        self.assertEqual(verified["drivers"]["SAI"][:2], [0, 4])
        self.assertEqual(verified["drivers"]["ALB"][:2], [1, 4])
        rendered = lib.render_tyre_availability(
            self.ctx, official=verified["drivers"], compounds=verified["compounds"],
            source_url=content_azerbaijan.STRATEGY_URL)
        table_body = re.search(r"<tbody>(.*?)</tbody>", rendered, re.S).group(1)
        self.assertEqual(table_body.count("<tr>"), 22)

    def test_mexico_inventory_review_matches_chart_and_race_entrants(self):
        root = Path(__file__).parent
        snapshot = json.loads((root / "data/mexico/race_tyres.json").read_text())
        verified = f1lib.reviewed_race_tyres({"dir": "mexico"}, snapshot)
        self.assertEqual(verified["state"], "verified")
        image = root / "assets_src" / snapshot["chart"]["asset"]
        self.assertEqual(verified["source_sha256"], hashlib.sha256(image.read_bytes()).hexdigest())
        race = json.loads((root / "data/mexico/session_results.json").read_text())
        race_rows = next(s["rows"] for s in race["sessions"] if s["label"] == "Race")
        self.assertEqual(set(verified["drivers"]), {row[2].split()[-1] for row in race_rows})
        self.assertEqual(verified["drivers"]["STR"][:2], [3, 2])
        self.assertEqual(verified["drivers"]["ALO"][:2], [4, 1])

    def test_complete_energy_sheet_and_qualifying_only_exceptions(self):
        body = self.pages["powerunit"]["body"]
        for value in ("3,796 m", "50 kW/s", "4,177 m", "4,270 m", "(TBC)",
                      "Outlaps other than in the race", "Base–Overtake",
                      "1,500–2,870 m", "[4,050–5,300 m]", "[5,600–6,000 m]",
                      "qualifying only", "1.0 s", "exceed their season allocation"):
            self.assertIn(value, body)
        self.assertNotIn("Sunday", body)
        self.assertNotIn("Manual Override", body)

    def test_circuit_map_notes_are_interpreted_not_just_linked(self):
        body = self.pages["circuit"]["body"]
        for value in ("45 m after T19", "45 m after T20", "110 m after T2",
                      "160 m after T2", "90 m after T16", "20 m before T17",
                      "2.033 / 2.025 / 1.945", "less than 100 seconds",
                      "during and after qualifying", "before T16", "80 km/h"):
            self.assertIn(value, body)
        self.assertNotIn("DRS-assisted", body)
        self.assertNotIn("statistical certainty", body)

    def test_all_teams_upgrades_and_rookie_context(self):
        body = self.pages["teams"]["body"]
        for team in ("Mercedes", "Ferrari", "McLaren", "Red Bull", "Racing Bulls",
                     "Alpine", "Haas", "Audi", "Williams", "Aston Martin", "Cadillac"):
            self.assertIn(team, body)
        self.assertNotIn("Team-by-team weekend storylines: awaiting", body)
        self.assertIn("10:00–11:00 Tallinn", self.pages["upgrades"]["body"])
        self.assertIn("Car Presentation Submissions", self.pages["upgrades"]["body"])
        self.assertIn("Mercedes, Ferrari,\nAston Martin, Haas and Alpine submitted no updates",
                      self.pages["upgrades"]["body"])
        self.assertIn("FIA Document 11 lists 14 Audi component entries", body)
        self.assertNotIn("no verified event upgrade declaration yet", body)
        self.assertIn("(14 listed components)", self.pages["upgrades"]["body"])
        self.assertIn(content_azerbaijan.AUDI_UPGRADE_URL,
                      self.pages["upgrades"]["body"])
        self.assertIn("Arvid Lindblad", self.pages["rookies"]["body"])
        self.assertIn("painful", body)

    def test_schedule_and_notes_follow_saturday_race(self):
        self.assertIn("SCHEDULE_ROWS", self.pages["schedule"]["body"])
        self.assertIn("WEATHER_CARDS", self.pages["schedule"]["body"])
        for slug in ("overview", "notes"):
            self.assertIn("15:00 Baku / 14:00 Tallinn", self.pages[slug]["body"])
            self.assertIn(self.ctx["standings"]["summary"], self.pages[slug]["body"])
            self.assertIn("post-qualifying update", self.pages[slug]["body"])
            self.assertNotIn("qualifying follows later Friday", self.pages[slug]["body"])
        self.assertIn("Russell took pole in 1:42.526", self.pages["notes"]["body"])
        self.assertIn("official starting grid is now available", self.pages["overview"]["body"])
        self.assertNotIn("Session-by-session commentary notes: awaiting",
                         self.pages["notes"]["body"])
        self.assertIn(
            "The Race classification remains pending until the official result is available",
            self.pages["notes"]["body"],
        )
        self.assertNotIn("pending until Saturday", self.pages["notes"]["body"])
        post_race_ctx = dict(self.ctx)
        post_race_ctx["results"] = [{
            "label": "Race",
            "headers": [],
            "rows": [],
        }]
        post_race_notes = content_azerbaijan.build_pages(
            post_race_ctx, self.env
        )["notes"]["body"]
        self.assertIn("the official Race classification is published", post_race_notes)
        self.assertNotIn("remains pending until the official result", post_race_notes)
        self.assertIn("every other rival", self.pages["standings"]["body"])
        self.assertIn("no fastest-lap bonus", self.pages["standings"]["body"])
        self.assertNotIn("A curated moments list", self.pages["moments"]["body"])

    def test_post_race_brief_replaces_pre_race_and_qualifying_material(self):
        results_path = Path(__file__).parent / "data/azerbaijan/session_results.json"
        result_record = json.loads(results_path.read_text(encoding="utf-8"))
        race = next(block for block in result_record["sessions"] if block["label"] == "Race")
        ctx = dict(self.ctx, results=[race])
        pages = content_azerbaijan.build_pages(ctx, self.env)
        self.assertIn("after the completed Grand Prix", pages["standings"]["sub"])
        for slug in ("overview", "notes"):
            body = pages[slug]["body"]
            self.assertIn("Race classification: Russell wins in Baku", body)
            self.assertIn("1:38:02.143", body)
            self.assertNotIn("25 September post-qualifying update", body)
            self.assertNotIn("Russell took pole in 1:42.526", body)
            self.assertNotIn("Championship permutations", body)
        reliability = pages["reliability"]["body"]
        self.assertIn("Post-race result status", reliability)
        self.assertNotIn("The Grand Prix has not run yet", reliability)
        teams = pages["teams"]["body"]
        self.assertIn("Post-race team update", teams)
        self.assertIn("Race-day team results — official classification", teams)
        self.assertIn("George Russell", teams)
        self.assertIn("records 6 entrants as not classified", teams)
        self.assertNotIn("Baku tests whether", teams)

    def test_post_race_pirelli_strategy_is_added_only_after_classification(self):
        self.assertNotIn("Pirelli's account", self.pages["tyres"]["body"])
        record = json.loads(
            (Path(__file__).parent / "data/azerbaijan/session_results.json")
            .read_text(encoding="utf-8")
        )
        race = next(block for block in record["sessions"] if block["label"] == "Race")
        pages = content_azerbaijan.build_pages(
            dict(self.ctx, results=[race]), self.env
        )
        body = " ".join(pages["tyres"]["body"].split())
        for fact in (
            "Russell and Verstappen started on C4 Medium",
            "Hadjar started on C5 Soft",
            "49% of laps were on C4",
            "51% on C5",
            "does not provide a per-driver stint or pit-lap ledger",
            content_azerbaijan.PIRELLI_RACE_URL,
        ):
            self.assertIn(fact, body)

    def test_post_qualifying_updates_replace_expired_weekend_placeholders(self):
        self.assertNotIn("Pre-FP1 watch", self.pages["teams"]["body"])
        self.assertIn("Post-qualifying team context", self.pages["teams"]["body"])
        self.assertIn("Sainz 14th", self.pages["teams"]["body"])
        self.assertIn("FP1 line-up checked", self.pages["rookies"]["body"])
        self.assertNotIn("Rookie FP1 line-ups for this round: awaiting",
                         self.pages["rookies"]["body"])
        self.assertNotIn("24 September pre-FP1 source check",
                         self.pages["tyres"]["body"])
        self.assertNotIn("after Thursday practice",
                         self.pages["tyres"]["body"])
        self.assertIn("Post-qualifying tyre evidence", self.pages["tyres"]["body"])
        self.assertIn("Document 48", self.pages["penalties"]["body"])
        self.assertIn("Document 49", self.pages["penalties"]["body"])
        penalty_body = " ".join(self.pages["penalties"]["body"].split())
        self.assertIn("Sainz 14th, Perez 20th, Alonso 21st and Stroll 22nd",
                      penalty_body)
        for doc, url in (
            ("Doc 48", content_azerbaijan.FIA_ROOT
             + "infringement_-_car_11_-_impeding_car_81.pdf"),
            ("Doc 49", content_azerbaijan.FIA_ROOT
             + "infringement_-_car_55_-_failure_to_slow_for_yellow_flags_0.pdf"),
        ):
            row = next(
                match.group(1)
                for match in re.finditer(r"<tr>(.*?)</tr>",
                                         self.pages["penalties"]["body"], re.S)
                if f">{doc}</a>" in match.group(1)
            )
            self.assertIn('<details class="penalty-document"', row)
            self.assertIn(url, row)
            self.assertIn("data-document-reader", row)

    def test_race_day_fia_updates_are_sourced_and_distinguished(self):
        powerunit = self.pages["powerunit"]["body"]
        upgrades = self.pages["upgrades"]["body"]
        notes = self.pages["notes"]["body"]
        penalties = self.pages["penalties"]["body"]
        self.assertIn("Document 55 (26 September)", powerunit)
        self.assertIn("four of four permitted", powerunit)
        self.assertIn("five of six", powerunit)
        self.assertIn("new_pu_elements_for_this_competition_1.pdf#page=2", powerunit)
        self.assertIn("Parc Fermé component replacements (Document 57)", upgrades)
        self.assertIn("Every listed replacement was approved", upgrades)
        self.assertIn("parts_and_parameters_been_replaced_and_or_changed_during_parc_ferme.pdf",
                      upgrades)
        self.assertIn("not, by itself, evidence of a defect or reliability failure", upgrades)
        self.assertIn("Documents 55 and 57", notes)
        for entry in (
            "McLaren, Car 81", "Mercedes, Cars 63 and 12", "Red Bull Racing, Cars 03 and 06",
            "Ferrari, Car 16", "Atlassian Williams, Car 23", "Racing Bulls, Cars 41 and 30",
            "Aston Martin Aramco Honda, Car 18", "Audi, Car 27", "Alpine, Car 43",
            "Cadillac, Cars 11 and 77", "rotac actuator set", "clutch-shaft torque sensor",
            "ICE sump bumper protection plate", "front ride-height laser lens",
        ):
            self.assertIn(entry, upgrades)
        penalties = self.pages["penalties"]["body"]
        self.assertIn("The Race decisions are now published", penalties)
        self.assertIn("five grid places at the next race in which he participates",
                      " ".join(penalties.split()))
        self.assertIn("late-race Documents 65–67 are listed above", penalties)
        self.assertIn("latest successful recheck, 18:53 UTC", penalties)
        self.assertIn("Documents 68–70 also resolve the three", penalties)
        self.assertIn("Bortoleto received a 10-second penalty", penalties)
        self.assertNotIn("50 PDFs after Qualifying", penalties)
        for document, url, outcome in (
            ("Doc 65", "decision_-_car_41_-_collision_with_car_30_in_turn_1.pdf",
             "No further action"),
            ("Doc 66", "infringement_-_car_43_-_collision_with_car_10_in_turn_1.pdf",
             "next race in which the driver participates"),
            ("Doc 67", "decision_-_car_77_-_turn_15_incident.pdf",
             "No further action"),
        ):
            row = next(
                match.group(1)
                for match in re.finditer(r"<tr>(.*?)</tr>", penalties, re.S)
                if f">{document}</a>" in match.group(1)
            )
            self.assertIn(url, row)
            self.assertIn(outcome, row)
            self.assertIn('<details class="penalty-document"', row)
            self.assertIn("data-document-reader", row)
        for document, url in (
            ("Doc 60", "summons_-_car_5_-_overtaking_under_yellow_flags_.pdf"),
            ("Doc 61", "summons_-_car_55_-_alleged_failure_to_follow_race_directors_instructions_-_practice_start.pdf"),
            ("Doc 62", "summons_-_car_6_-_alleged_failure_to_follow_race_directors_instructions_-_practice_start.pdf"),
        ):
            row = next(
                match.group(1)
                for match in re.finditer(r"<tr>(.*?)</tr>", penalties, re.S)
                if f">{document}</a>" in match.group(1)
            )
            self.assertIn(url, row)
            self.assertIn("Resolved by Document", row)
        for document, url, ruling in (
            ("Doc 68", "car_5_-_overtaking_under_yellow_flags.pdf",
             "10 second time penalty"),
            ("Doc 69", "car_6_-_failing_to_follow_race_directors_instructions_-_practice_start.pdf",
             "Driver: Warning"),
            ("Doc 70", "car_55_-_failing_to_follow_race_directors_instructions_-_practice_start.pdf",
             "Driver: Warning"),
        ):
            row = next(
                match.group(1)
                for match in re.finditer(r"<tr>(.*?)</tr>", penalties, re.S)
                if f">{document}</a>" in match.group(1)
            )
            self.assertIn(url, row)
            self.assertIn(ruling, row)
            self.assertIn('<details class="penalty-document"', row)
            self.assertIn("data-document-reader", row)


if __name__ == "__main__":
    unittest.main()
