"""Offline FIA discovery, source rendering and extraction retry regression tests."""
import contextlib
import io
import json
from pathlib import Path
import shutil
import unittest
from unittest.mock import patch
import urllib.error
import uuid

import enrich
import f1lib


CTX = {
    "dir": "italy", "flag": "IT", "name": "Italian Grand Prix",
    "year": 2026, "round": "Round 16", "nav": [], "keywords": {"monza"},
    "fia_url": "https://www.fia.com/events/f1/season-2026/event/italian-grand-prix",
}


def document(filename):
    return {"filename": filename,
            "url": "https://www.fia.com/system/files/documents/" + filename}


PU = document("2026_italian_grand_prix_-_power_unit_information.pdf")
MAP = document("2026_italian_grand_prix_-_competition_notes_-_circuit_map.pdf")
DECISION = document("2026_italian_grand_prix_-_decision_-_car_12.pdf")
TECHNICAL_REPORT = document(
    "2026_mexico_city_grand_prix_-_mgu-k_infringement_car_30.pdf")
ARTICLE = {"url": "https://www.the-race.com/formula-1/monza-test/",
           "title": "Monza report", "source": "The Race", "src_kind": "race",
           "body": "A race report.", "when": "6 Sep", "date": "2026-09-06"}
CARD = {"id": "news1", "url": ARTICLE["url"], "title": ARTICLE["title"],
        "paragraphs": ["A race report."]}
RULING = {"doc": "Doc 12", "outcome": "No further action", "kind": "noaction",
          "source_pdf": DECISION["filename"]}


class EnrichmentTests(unittest.TestCase):
    def setUp(self):
        self.directory = Path.cwd() / (".test-enrichment-" + uuid.uuid4().hex)
        self.directory.mkdir()
        self.addCleanup(shutil.rmtree, self.directory)
        for module in (enrich, f1lib):
            mock = patch.object(module, "DATA_DIR", str(self.directory))
            mock.start()
            self.addCleanup(mock.stop)
        output = contextlib.redirect_stdout(io.StringIO())
        output.__enter__()
        self.addCleanup(output.__exit__, None, None, None)
        enrich.FAILURES.clear()
        self.addCleanup(enrich.FAILURES.clear)
        for cache in (enrich._F1_PAGE_CACHE, enrich._F1_BODY_CACHE, enrich._F1_META_CACHE):
            cache.clear()
            self.addCleanup(cache.clear)

    def read(self, name):
        return json.loads((self.directory / "italy" / (name + ".json")).read_text())

    def save(self, name, data):
        enrich.save_json(str(self.directory / "italy" / (name + ".json")), data)

    def test_relevant_rejects_explicit_other_event_in_headline(self):
        spain = {
            "dir": "spain",
            "keywords": {"spain", "spanish", "madrid", "madring"},
        }
        article = {
            "title": "2026 Azerbaijan Grand Prix FP2 report",
            "url": "https://www.formula1.com/en/latest/article/fp2-baku",
            "body": "The championship leader discussed Madrid after practice.",
        }
        self.assertFalse(enrich.relevant(article, spain))

    def test_promotions_do_not_trigger_failed_article_extraction(self):
        ctx = {"dir": "bahrain", "keywords": {"bahrain", "sepang"}}
        with patch.object(enrich, "f1_body", side_effect=AssertionError("Must not fetch")):
            for title in ("Best value early bets to consider for the Bahrain Grand Prix",
                          "Play Higher or Lower to win Bahrain tickets"):
                self.assertFalse(enrich.relevant({
                    "title": title, "url": "https://www.formula1.com/en/latest/article/sepang-promo"
                }, ctx))
        self.assertTrue(enrich.relevant({
            "title": "Sepang tyre strategy and Mercedes upgrades",
            "url": "https://www.the-race.com/formula-1/sepang-tyres/",
            "body": "Bahrain Grand Prix preparation",
        }, ctx))

    def test_formula1_description_is_used_when_article_body_is_not_in_html(self):
        article = {
            "url": "https://www.formula1.com/en/latest/article/example",
            "title": "Hamilton approaches 400 Grand Prix starts",
            "source": "Formula1.com",
            "src_kind": "f1",
        }
        description = (
            "Formula 1 heads to Brazil this weekend, with Lewis Hamilton becoming "
            "only the second driver in history to reach 400 Grand Prix starts."
        )
        page = (
            '<meta content="Fallback summary" property="og:description">'
            f'<meta content="{description}" name="description">'
        )
        with patch.object(enrich, "_f1_page", return_value=page), \
                patch.object(enrich, "llm_json", return_value=None):
            card = enrich.summarise_article(article, {"name": "Sao Paulo Grand Prix"})
        self.assertEqual(card["paragraphs"], [description])

    def test_safety_and_compliance_filings_have_visible_destinations(self):
        for filename in ("heat_hazard_declaration.pdf", "competition_visa.pdf",
                         "timetable_v3.pdf", "garage_doors.pdf", "covers-on_time.pdf"):
            self.assertEqual(f1lib.fia_document_categories(filename), ["schedule"])
        self.assertEqual(f1lib.fia_document_categories(
            "post-race_checks_on_car_number_16_2026_azerbaijan_gp.pdf"), ["powerunit"])
        self.assertEqual(f1lib.fia_document_categories(
            "2026_sao_paulo_grand_prix_-_fp1_and_fp2_scrutineering.pdf"),
            ["powerunit"])
        self.assertEqual(f1lib.fia_document_categories(
            "2026_sao_paulo_grand_prix_-_fp3_and_qualifying_scrutineering.pdf"),
            ["powerunit"])

    def test_relevant_keeps_cross_event_context_without_other_event_headline(self):
        spain = {
            "dir": "spain",
            "keywords": {"spain", "spanish", "madrid", "madring"},
        }
        article = {
            "title": "Championship fight remains open",
            "url": "https://www.the-race.com/formula-1/title-fight/",
            "body": "After Madrid, the title battle remains mathematically open.",
        }
        self.assertTrue(enrich.relevant(article, spain))

    def test_relevant_rejects_other_event_only_in_body(self):
        spain = {
            "dir": "spain",
            "keywords": {"spain", "spanish", "madrid", "madring"},
        }
        article = {
            "title": "Contrasting fortunes in practice",
            "url": "https://www.formula1.com/en/latest/article/practice-report",
            "body": "It was an eventful Thursday in Azerbaijan and Baku.",
        }
        self.assertFalse(enrich.relevant(article, spain))

    def test_relevant_rejects_other_event_body_even_with_target_context(self):
        spain = {
            "dir": "spain",
            "keywords": {"spain", "spanish", "madrid", "madring"},
        }
        article = {
            "title": "Driver line-up update",
            "url": "https://www.formula1.com/en/latest/article/driver-update",
            "body": "The Azerbaijan Grand Prix follows Madrid on the calendar.",
        }
        self.assertFalse(enrich.relevant(article, spain))

    def test_relevant_keeps_target_lead_in_multi_event_article(self):
        qatar = {"dir": "qatar", "keywords": {"qatar", "lusail"}}
        article = {
            "title": "F1 drivers who won at least 10 Grands Prix in a single season",
            "url": "https://www.formula1.com/en/latest/article/season-wins",
            "source": "Formula1.com",
            "src_kind": "f1",
        }
        body = (
            "Kimi Antonelli's victory in the Qatar Grand Prix was his tenth of 2026. "
            "The young Italian's win at Lusail put him in the ten-wins-in-a-season club. "
            "The achievement joined an exclusive group. "
            "Earlier victories came in China, Japan and Miami."
        )
        with patch.object(enrich, "_f1_body_cached", return_value=body), \
                patch.object(enrich, "_upgrade_f1_meta"):
            self.assertTrue(enrich.relevant(article, qatar))

    def test_relevant_rejects_competing_event_after_deferred_body_fetch(self):
        spain = {
            "dir": "spain",
            "keywords": {"spain", "spanish", "madrid", "madring"},
        }
        article = {
            "title": "Driver line-up update",
            "url": "https://www.formula1.com/en/latest/article/driver-update",
        }
        with patch.object(
            enrich, "_f1_body_cached",
            return_value="The Azerbaijan Grand Prix follows Madrid on the calendar.",
        ):
            self.assertFalse(enrich.relevant(article, spain))

    def test_discovery_retains_all_documents_but_penalties_are_filtered(self):
        docs = [PU, MAP, DECISION,
                document("2026_car_presentation_submissions.pdf"),
                document("2026_final_classification.pdf"),
                document("2026_summons_alleged_infringement.pdf"),
                TECHNICAL_REPORT]
        page = "".join(f'<a href="{d["url"]}">PDF</a>' for d in docs + [PU])
        with patch.object(enrich, "_get", return_value=page):
            found = enrich.fia_documents(CTX)
            decisions = enrich.fia_decision_pdfs(CTX)
        self.assertEqual(len(found), len(docs))
        self.assertEqual([d["filename"] for d in decisions], [DECISION["filename"]])
        self.assertEqual(found[-1]["categories"], ["penalties"])
        self.assertTrue(enrich.is_fia_decision(document(
            "2026_dutch_grand_prix_-_infringement-_car_55.pdf")))
        self.assertTrue(enrich.is_fia_decision(document(
            "2026_belgian_grand_prix_-_tyre_return_infringement.pdf")))
        typo_decision = document(
            "2026_mexico_city_grand_prix_-_infringment_-_car_14_-_pit_lane_speeding.pdf")
        self.assertEqual(f1lib.fia_document_categories(typo_decision["filename"]), ["penalties"])
        self.assertTrue(enrich.is_fia_decision(typo_decision))
        self.assertEqual(found[0]["categories"], ["powerunit"])
        self.assertEqual(found[1]["categories"], ["circuit"])

    def test_categories_match_real_fia_subjects_not_generic_reports(self):
        subjects = {
            "pu_elements_used_per_driver_up_to_now": ["powerunit"],
            "new_pu_elements_for_this_competition_1": ["powerunit"],
            "race_directors_competition_notes_v2": ["circuit"],
            "race_director_notes_-_sc2_-_sc1_times": ["circuit"],
            "race_director_s_event_notes": ["circuit"],
            "competition_notes_-_pirelli_preview": ["tyres"],
            "available_tyres": ["tyres"],
            "car_presentation_submissions": ["upgrades"],
            "car_display_procedure": ["upgrades"],
            "infringement_-_car_30_-_change_to_pu_elements": ["penalties"],
            "summons_-_car_30_-_alleged_infringement": ["stewards"],
            "free_practice_2_classification": ["results"],
            "provisional_starting_grid": ["results"],
            "entry_list": ["schedule"],
            "curfew": ["schedule"],
            "self_scrutineering": ["schedule"],
            "post-qualifying_procedure": ["schedule"],
            "pre-race_procedure": ["schedule"],
            "post-race_procedure": ["schedule"],
            "decision_-_permission_to_start": ["penalties"],
            "race_scrutineering": ["powerunit"],
            "p3_and_qualifying_scrutineering": ["powerunit"],
            "parc_ferme_issues": ["powerunit"],
            "post-race_inspections_on_car_number_63_2026_united_states_gp": ["powerunit"],
            "communication_from_the_stewards": ["circuit"],
            "covering_of_components_on_car_05_during_fp2": ["upgrades"],
            "championship_points": ["standings"],
            "infringment_-_car_77_-_pit_lane_speeding": ["penalties"],
        }
        for subject, expected in subjects.items():
            with self.subTest(subject=subject):
                self.assertEqual(f1lib.fia_document_categories(subject + ".pdf"), expected)

    def test_event_failure_falls_back_to_matching_inline_event(self):
        page = ('<div class="event-title active">Italian Grand Prix</div>'
                f'<a href="{PU["url"]}">PDF</a>')
        with patch.object(enrich, "_get", side_effect=[OSError("403"), page]):
            self.assertEqual(enrich.fia_documents(CTX)[0]["url"], PU["url"])
        self.assertFalse(enrich.FAILURES)

    def test_event_failure_falls_back_to_ajax(self):
        index = ('<a href="/decision-document-list/nojs/123">Italian Grand Prix</a>'
                 '<a href="/decision-document-list/nojs/456">Dutch Grand Prix</a>')
        ajax = json.dumps([{"command": "insert", "data": f'<a href="{MAP["url"]}">PDF</a>'}])
        with patch.object(enrich, "_get", side_effect=[OSError("502"), index, ajax]) as get:
            self.assertEqual(enrich.fia_documents(CTX)[0]["url"], MAP["url"])
        self.assertEqual(get.call_args.args[0], "https://www.fia.com/decision-document-list/ajax/123")

    def test_invalid_http_success_uses_fallback(self):
        page = ('<div class="event-title active">Italian Grand Prix</div>'
                f'<a href="{PU["url"]}">PDF</a>')
        with patch.object(enrich, "_get", side_effect=["Access denied", page]):
            self.assertEqual(enrich.fia_documents(CTX)[0]["url"], PU["url"])

    def test_failed_discovery_retains_last_good_manifest(self):
        with patch.object(enrich, "fia_documents", return_value=[PU, MAP]):
            enrich.discover_fia(CTX)
        original = self.read("fia_documents")
        self.assertTrue(original["retrieved_at"])
        self.assertEqual(original["source_url"], CTX["fia_url"])
        with patch.object(enrich, "_get", side_effect=OSError("HTTP 500")):
            self.assertEqual(enrich.discover_fia(CTX), [])
        self.assertEqual(self.read("fia_documents"), original)
        self.assertFalse(self.read("fia_discovery_status")["ok"])
        rendered = f1lib.render_fia_documents(CTX, "powerunit")
        self.assertIn("Latest discovery attempt failed", rendered)
        self.assertIn(PU["url"], rendered)
        self.assertNotIn("not published documents for this event yet", rendered)
        self.assertTrue(enrich.FAILURES)

    def test_successful_empty_listing_is_recorded_without_publication_claim(self):
        with patch.object(enrich, "_get", return_value='<div class="document-list">No documents</div>'):
            self.assertEqual(enrich.discover_fia(CTX), [])
        self.assertEqual(self.read("fia_documents")["documents"], [])
        self.assertTrue(self.read("fia_discovery_status")["ok"])
        self.assertIn("not a statement of non-publication",
                      f1lib.render_fia_documents(CTX, "powerunit"))

    def test_discovery_preserves_explicit_supplemental_official_documents(self):
        supplemental = {
            "filename": "2026_lusail_event_-_circuit_map_-_lusail_2026.pdf",
            "url": "https://www.fia.com/system/files/decision-document/"
                   "2026_lusail_event_-_circuit_map_-_lusail_2026.pdf",
            "categories": ["circuit"],
            "source_note": "Official FIA Lusail Event Document 5.",
        }
        self.save("fia_documents", {"documents": [MAP],
                                    "supplemental_documents": [supplemental]})
        with patch.object(enrich, "fia_documents", return_value=[PU]):
            enrich.discover_fia(CTX)
        manifest = self.read("fia_documents")
        self.assertEqual(manifest["documents"], [PU])
        self.assertEqual(manifest["supplemental_documents"], [supplemental])
        rendered = f1lib.render_fia_documents(CTX, "circuit")
        self.assertIn(supplemental["url"], rendered)
        self.assertIn("supplemental to the saved event listing", rendered)

    def test_shell_injects_sources_and_preserves_curated_content(self):
        docs = [PU, MAP, document("available_tyres.pdf"),
                document("car_presentation_submissions.pdf")]
        with patch.object(enrich, "fia_documents", return_value=docs):
            enrich.discover_fia(CTX)
        for category, doc in zip(("powerunit", "circuit", "tyres", "upgrades"), docs):
            with self.subTest(category=category):
                rendered = f1lib.shell(CTX, category, "Title", "Kicker", "Title",
                                       "Subtitle", '<p id="curated">Reviewed data: 42.</p>')
                self.assertIn(doc["url"], rendered)
                self.assertIn('<ul class="fia-documents">', rendered)
                self.assertIn(".fia-documents a{overflow-wrap:anywhere}", f1lib.CSS)
                self.assertIn(".fia-documents summary{overflow-wrap:anywhere}", f1lib.CSS)
                self.assertIn("Official source; curated transcription may await review.", rendered)
                self.assertIn('<p id="curated">Reviewed data: 42.</p>', rendered)
                self.assertIn("retrieval time, not issue time", rendered)
        self.assertEqual(f1lib.render_fia_documents(CTX, "news"), "")

    def test_unsafe_document_urls_are_not_rendered(self):
        self.save("fia_documents", {"retrieved_at": "2026-09-06",
                  "documents": [{"filename": PU["filename"], "url": "javascript:alert(1)"}]})
        self.assertNotIn("javascript:", f1lib.render_fia_documents(CTX, "powerunit"))

    def test_unrecorded_discovery_is_not_claimed_unpublished(self):
        rendered = f1lib.render_fia_documents(CTX, "circuit")
        self.assertIn("Automatic discovery has not yet been recorded", rendered)
        self.assertIn(CTX["fia_url"], rendered)

    def test_corrupt_discovery_is_not_silently_treated_as_missing(self):
        self.save("fia_documents", [])
        with self.assertRaisesRegex(ValueError, "Invalid FIA discovery record"):
            f1lib.render_fia_documents(CTX, "circuit")

    def test_failed_extractions_retry_and_reconcile_legacy_seen(self):
        self.save("_seen", {"articles": [ARTICLE["url"]], "fia": [DECISION["filename"]]})
        with patch.object(enrich, "fia_documents", return_value=[PU, DECISION]), \
                patch.object(enrich, "the_race_articles", return_value=[ARTICLE]), \
                patch.object(enrich, "f1_articles", return_value=[]), \
                patch.object(enrich, "summarise_article", side_effect=[None, CARD]) as summary, \
                patch.object(enrich, "_pdf_text", side_effect=["", "Document 12"]) as pdf, \
                patch.object(enrich, "structure_decision", return_value=RULING):
            self.assertEqual(enrich.enrich_gp(CTX), 0)
            self.assertEqual(self.read("_seen"), {"articles": [], "fia": []})
            self.assertEqual(enrich.enrich_gp(CTX), 2)
            self.assertEqual(self.read("_seen")["articles"], [ARTICLE["url"]])
            self.assertEqual(self.read("_seen")["fia"], [DECISION["filename"]])
            self.assertEqual(self.read("penalties_auto")[0]["source_url"], DECISION["url"])
            self.assertEqual(enrich.enrich_gp(CTX), 0)
            self.assertEqual(summary.call_count, 2)
            self.assertEqual(pdf.call_count, 2)
        self.assertEqual(len(self.read("fia_documents")["documents"]), 2)

    def test_incomplete_ruling_is_retryable(self):
        with patch.object(enrich, "fia_documents", return_value=[DECISION]), \
                patch.object(enrich, "the_race_articles", return_value=[]), \
                patch.object(enrich, "f1_articles", return_value=[]), \
                patch.object(enrich, "_pdf_text", return_value="Document 12"), \
                patch.object(enrich, "structure_decision", return_value={"doc": "Doc 12"}):
            enrich.enrich_gp(CTX)
        self.assertEqual(self.read("_seen")["fia"], [])
        self.assertEqual(self.read("penalties_auto"), [])
        self.assertTrue(enrich.FAILURES)

    def test_permission_to_start_prose_preserves_both_drivers_as_a_note(self):
        text = (
            "Document\n55\nIn accordance with Article B2.4.3b of the FIA F1 Regulations, "
            "the Stewards determine the following F1 Cars are eligible to start the Race:\n"
            "1. 87 - Oliver Bearman - TGR Haas F1 Team\n"
            "2. 18 - Lance Stroll - Aston Martin Aramco F1 Team\n"
            "The F1 Cars will be placed on the grid in accordance with Article B2.5.4."
        ).replace(" ", "\u00a0")
        with patch.object(enrich, "llm_json", return_value=None):
            record = enrich.structure_decision(text, "decision_-_permission_to_start.pdf")
        self.assertEqual(record["doc"], "Doc 55")
        self.assertEqual(record["kind"], "note")
        self.assertEqual(record["session"], "Race")
        self.assertIn("87 - Oliver Bearman", record["outcome"])
        self.assertIn("18 - Lance Stroll", record["outcome"])
        self.assertNotIn("grid", record["outcome"])
        self.assertEqual(record["no"], "")

    def test_singular_permission_to_start_is_extracted_as_a_note(self):
        text = (
            "2026 MEXICO CITY GRAND PRIX\n"
            "In accordance with Article B2.4.3b of the FIA F1 Regulations, "
            "the Stewards determine the following F1 Car is eligible to start the Race:\n"
            "1. 30 - Liam Lawson – Visa Cash App Racing Bulls F1 Team\n"
            "The F1 Car will be placed on the grid in accordance with Article B2.5.4.\n"
            "Document 58"
        )
        with patch.object(enrich, "llm_json", return_value=None):
            record = enrich.structure_decision(
                text, "decision_-_car_30_-_permission_to_start.pdf")
        self.assertEqual(record["doc"], "Doc 58")
        self.assertEqual(record["kind"], "note")
        self.assertEqual(record["session"], "Race")
        self.assertEqual(record["no"], "30")
        self.assertEqual(record["driver"], "Liam Lawson")
        self.assertEqual(record["team"], "Visa Cash App Racing Bulls F1 Team")
        self.assertIn("Eligible to start", record["outcome"])

    def test_driver_change_permission_is_an_explicit_administrative_note(self):
        text = (
            "2026 MEXICO CITY GRAND PRIX\n"
            "The Stewards have received a request from TGR Haas F1 Team to change "
            "the driver of car 31, Esteban Ocon.\n"
            "In accordance with Article B1.7.2 of the FIA F1 Regulations, "
            "the Stewards grant permission for the driver, Ryo Hirakawa, "
            "with the car number 50, to participate in the 2026 Mexico City "
            "Grand Prix in place of Esteban Ocon for the rest of the competition.\n"
            "Further, this permission is subject to Ryo Hirakawa passing the "
            "scrutineering requirements.\nDocument 36"
        )
        with patch.object(enrich, "llm_json", return_value=None):
            record = enrich.structure_decision(
                text, "decision_-_driver_change_tgr_haas_f1_team.pdf")
        self.assertEqual(record["doc"], "Doc 36")
        self.assertEqual(record["kind"], "note")
        self.assertEqual(record["no"], "50")
        self.assertEqual(record["driver"], "Ryo Hirakawa")
        self.assertEqual(record["team"], "TGR Haas F1 Team")
        self.assertEqual(record["fact"], "Driver change")
        self.assertIn("Esteban Ocon (car 31)", record["outcome"])
        self.assertIn("subject to passing scrutineering", record["outcome"])

    def test_session_stoppage_prose_is_not_a_driver_penalty(self):
        text = (
            "The Stewards, exercising their authority given under Article 11.7.3.r "
            "of the FIA International Sporting Code, decided to temporarily stop Free Practice 3.\n"
            "Free Practice 3 was red flagged at 12:53:17 for barrier repairs. "
            "The session was stopped at 13:14:22 with 15 minutes and 38 seconds remaining.\n"
            "The session was restarted at 13:32:00 and the remainder of the session was completed.\n"
            "The Stewards\nFrom\nThe Stewards\nDocument\n31\nDate\n12 September 2026"
        )
        record = enrich._fake_decision(text)
        self.assertEqual(record["doc"], "Doc 31")
        self.assertEqual(record["kind"], "note")
        self.assertEqual(record["session"], "Practice 3")
        for time in ("12:53:17", "13:14:22", "13:32:00", "15 minutes and 38 seconds"):
            self.assertIn(time, record["outcome"])
        self.assertNotIn("Document", record["outcome"])
        self.assertEqual(enrich._fake_decision("Document 31 No ruling text")["outcome"], "")

    def test_wrapped_decision_outcome_preserves_the_full_ruling(self):
        text = (
            "Document 23\nSession Free Practice 2\n\n"
            "Fact The F1 Cars below did not use the track at turns 1 and 4.\n\n"
            "Decision Deletion of the lap times shown in accordance with "
            "Article 12.4.1.e of the FIA International\n"
            "Sporting Code.\n\n"
            "Note Competitors may appeal within the applicable time limits."
        )
        with patch.object(enrich, "llm_json", return_value=None):
            record = enrich.structure_decision(
                text, "infringement_-_free_practice_2_deleted_lap_times.pdf")
        self.assertEqual(record["doc"], "Doc 23")
        self.assertEqual(record["session"], "Free Practice 2")
        self.assertEqual(
            record["outcome"],
            "Deletion of the lap times shown in accordance with Article "
            "12.4.1.e of the FIA International Sporting Code.")

    def test_source_http_failures_are_visible(self):
        error = urllib.error.HTTPError("https://example.test", 503, "Unavailable", {}, None)
        self.addCleanup(error.close)
        with patch.object(enrich, "_get", side_effect=error):
            self.assertEqual(enrich.the_race_articles(), [])
            self.assertEqual(enrich.f1_articles(), [])
            self.assertEqual(enrich._f1_page(ARTICLE["url"]), "")
        self.assertEqual(len(enrich.FAILURES), 3)

    def test_main_exits_nonzero_but_continues_after_gp_exception(self):
        with patch.object(enrich, "load_gps", return_value=[CTX, CTX]), \
                patch.object(enrich, "enrich_gp", side_effect=[OSError("HTTP 503"), 1]) as run, \
                patch("sys.argv", ["enrich.py", "--all"]):
            self.assertEqual(enrich.main(), 1)
        self.assertEqual(run.call_count, 2)

    def test_main_exits_nonzero_after_recorded_source_failure(self):
        def failed_source(*args, **kwargs):
            enrich._failure("Source unavailable")
            return 0
        with patch.object(enrich, "load_gps", return_value=[CTX]), \
                patch.object(enrich, "enrich_gp", side_effect=failed_source), \
                patch("sys.argv", ["enrich.py", "--all"]):
            self.assertEqual(enrich.main(), 1)

    def test_main_success_resets_previous_failure_state(self):
        enrich.FAILURES.append("previous run")
        with patch.object(enrich, "load_gps", return_value=[CTX]), \
                patch.object(enrich, "enrich_gp", return_value=1), \
                patch("sys.argv", ["enrich.py", "--all"]):
            self.assertEqual(enrich.main(), 0)

    def test_fia_only_mode_discovers_documents_without_running_other_enrichment(self):
        with patch.object(enrich, "load_gps", return_value=[CTX]), \
                patch.object(enrich, "discover_fia", return_value=[]) as discover, \
                patch.object(enrich, "enrich_gp", side_effect=AssertionError("not FIA-only")), \
                patch("sys.argv", ["enrich.py", "--gp", "italy", "--fia-only"]):
            self.assertEqual(enrich.main(), 0)
        discover.assert_called_once_with(CTX)

    def test_fia_only_mode_requires_a_single_gp(self):
        with patch.object(enrich, "load_gps", return_value=[CTX]), \
                patch("sys.argv", ["enrich.py", "--fia-only"]):
            with self.assertRaises(SystemExit) as error:
                enrich.main()
        self.assertEqual(error.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
