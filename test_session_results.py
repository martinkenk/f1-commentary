import copy
import datetime
import json
import tempfile
from pathlib import Path
import unittest
from unittest.mock import patch

import f1lib
import session_results as results

NOW = datetime.datetime(2026, 9, 25, 11, 40, tzinfo=datetime.timezone.utc)
CTX = {
    "year": "2026", "dir": "test", "race_id": "1295", "results_slug": "test",
    "cal": {"sessions": [
        {"label": "Practice 3", "date": "2026-09-25", "time": "12:30", "gmt_offset": "+04:00"},
        {"label": "Qualifying", "date": "2026-09-25", "time": "16:00", "gmt_offset": "+04:00"},
        {"label": "Race", "date": "2026-09-26", "time": "15:00", "gmt_offset": "+04:00"},
    ]},
}


def table():
    headers = ["Pos.", "No.", "Driver", "Team", "Time / Gap", "Laps"]
    rows = [[str(i + 1), str(i + 1), f"Driver {i} AA{chr(65 + i)}",
             f"Team {i // 2}", "1:43.922" if i == 0 else "+0.099s", "21"]
            for i in range(22)]
    return headers, rows


def page(headers=None, rows=None):
    if headers is None:
        headers, rows = table()
    return ("<table><thead><tr>" + "".join(f"<th>{h}</th>" for h in headers)
            + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{v}</td>" for v in row) + "</tr>" for row in rows)
            + "</tbody></table>")


class Response:
    url = results.source_url(CTX, "practice/3")

    def __init__(self, body=None):
        self.body = body if body is not None else page()

    def read(self):
        return self.body.encode()

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass


class ResultsTests(unittest.TestCase):
    def test_reviewed_no_times_never_accepts_truncated_or_changed_classifications(self):
        outcome = {"state": "no_times", "basis": "Official report confirms no timed laps",
                   "source_url": "https://www.formula1.com/en/latest/article/example.id",
                   "reviewed_at": NOW.isoformat(), "headers": ["Driver"],
                   "rows": [["Error No results available"]]}
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "test"
            path.mkdir()
            (path / "session_outcomes.json").write_text(json.dumps({
                "event": results.identity(CTX), "sessions": {"Practice 3": outcome}}))
            with patch.object(f1lib, "DATA_DIR", directory):
                empty = page(outcome["headers"], outcome["rows"])
                self.assertEqual(results.reviewed_no_times(CTX, "Practice 3", empty)["state"], "no_times")
                self.assertIsNone(results.reviewed_no_times(CTX, "Practice 3", page()))
                self.assertIsNone(results.reviewed_no_times(CTX, "Qualifying", empty))
                self.assertIsNone(results.reviewed_no_times(CTX, "Practice 2", empty))
                with self.assertRaises(ValueError):
                    results.parse_table(empty)
                rendered = f1lib.render_results({"results_status": [dict(outcome, label="Practice 3")]})
                self.assertIn("no timed laps", rendered)
                self.assertNotIn("official table pending or unavailable", rendered)
                self.assertNotIn("No official classifications available here yet", rendered)

    def test_unavailable_official_result_placeholder_is_not_a_partial_classification(self):
        headers = ["Pos.", "No.", "Driver", "Team", "Time / Gap"]
        unavailable = page(headers, [["Error No results available"]])
        with self.assertRaisesRegex(ValueError, "classification table is not published"):
            results.parse_table(unavailable)

    def test_practice_tyres_match_driver_and_time_including_relative_gaps(self):
        headers, rows = table()
        block = {"label": "Practice 1", "headers": headers, "rows": rows}
        original = copy.deepcopy(block)
        pace = {"fastest": [
            {"code": "AAA", "lap_time": "1:43.922", "compound": "MEDIUM"},
            {"code": "AAB", "lap_time": "1:44.021", "compound": "SOFT"},
            {"code": "AAC", "lap_time": "1:44.022", "compound": "HARD"},
            {"code": "AAD", "lap_time": "1:44.021", "compound": None},
        ]}
        augmented = f1lib._result_lap_tyres(block, pace)
        self.assertEqual(augmented["headers"][5], "Tyre")
        self.assertEqual([row[5] for row in augmented["rows"][:5]],
                         ["Medium", "Soft", "Unknown", "Unknown", "Unknown"])
        self.assertEqual(block, original)
        self.assertIn("<th>Tyre</th>", f1lib._result_table(block, pace))
        self.assertEqual(f1lib._result_lap_tyres(block, None)["rows"][0][5], "Unknown")

    def test_qualifying_tyres_are_specific_to_each_segment(self):
        block = {"label": "Qualifying",
                 "headers": ["Pos.", "No.", "Driver", "Team", "Q1", "Q2", "Q3", "Laps"],
                 "rows": [["1", "63", "George Russell RUS", "Mercedes",
                           "1:32.001", "1:31.500", "1:31.100", "18"],
                          ["20", "1", "Lando Norris NOR", "McLaren",
                           "1:33.001", "", "", "5"]]}
        pace = {"qualifying_segments": {
            "Q1": [{"code": "RUS", "lap_time": "1:32.001", "compound": "MEDIUM"},
                   {"code": "NOR", "lap_time": "1:33.001", "compound": "INTERMEDIATE"}],
            "Q2": [{"code": "RUS", "lap_time": "1:31.500", "compound": "SOFT"}],
            "Q3": [{"code": "RUS", "lap_time": "1:31.101", "compound": "WET"}],
        }}
        for label in ("Qualifying", "Sprint Qualifying"):
            block["label"] = label
            augmented = f1lib._result_lap_tyres(block, pace)
            self.assertEqual(augmented["headers"][4:10],
                             ["Q1", "Q1 tyre", "Q2", "Q2 tyre", "Q3", "Q3 tyre"])
            self.assertEqual(augmented["rows"][0][5:10:2], ["Medium", "Soft", "Unknown"])
            self.assertEqual(augmented["rows"][1][5:10:2], ["Intermediate", "—", "—"])
        block["label"] = "Race"
        self.assertIs(f1lib._result_lap_tyres(block, pace), block)

    def test_results_and_pace_tables_render_lap_tyres_with_source_explanation(self):
        headers, rows = table()
        pace = {"label": "Practice 1", "fastest": [
            {"driver": "Driver 0", "code": "AAA", "lap_time": "1:43.922", "compound": "WET"}
        ], "qualifying_segments": {
            "Q1": [{"driver": "Driver 0", "code": "AAA", "lap_time": "1:43.922", "compound": "SOFT"}]
        }}
        with patch.object(f1lib, "_load_pace", return_value=[pace]):
            rendered = f1lib.render_results({"results": [
                {"label": "Practice 1", "headers": headers, "rows": rows}
            ]})
        self.assertIn("<th>Tyre</th>", rendered)
        self.assertIn("<td>Wet</td>", rendered)
        self.assertIn("<td>Soft</td>", rendered)
        self.assertIn("does not match the published time", rendered)

    def collect(self, old=None, response=None, error=None, now=NOW):
        with patch.object(results, "load", return_value=old or {}), patch.object(
                results.urllib.request, "urlopen", return_value=response or Response(),
                side_effect=error) as fetch:
            record = results.refresh(copy.deepcopy(CTX), now=now, persist=False)
        return record, fetch

    def test_full_table_identity_provenance_and_future_gate(self):
        record, fetch = self.collect()
        self.assertEqual(fetch.call_count, 1)
        block = record["sessions"][0]
        self.assertEqual(len(block["rows"]), 22)
        self.assertEqual(block["label"], "Practice 3")
        self.assertEqual(block["session_start"], "2026-09-25T12:30:00+04:00")
        self.assertEqual(block["fetched_at"], NOW.isoformat(timespec="seconds"))
        self.assertEqual(block["source_url"], Response.url)
        self.assertEqual(record["event"], results.identity(CTX))
        self.assertEqual(f1lib._split_driver(block["rows"][0][2]), ("Driver 0", "AAA"))

    def test_network_and_empty_or_partial_tables_retain_last_good(self):
        old, _ = self.collect()
        headers, rows = table()
        cases = [
            {"error": OSError("HTTP 503")},
            {"response": Response("<html>No results available</html>")},
            {"response": Response(page(headers, rows[:-1]))},
            {"response": Response(page(headers, rows[:5]))},
            {"response": Response(page() + page())},
        ]
        for case in cases:
            with self.subTest(case=case):
                current, _ = self.collect(old=old, **case)
                self.assertTrue(current["sessions"][0]["retained"])
                self.assertEqual(current["sessions"][0]["rows"], old["sessions"][0]["rows"])
                self.assertEqual(current["sessions"][0]["fetched_at"], old["sessions"][0]["fetched_at"])
                self.assertEqual(current["statuses"][0]["state"], "unavailable")
                self.assertTrue(current["statuses"][0]["error"])

    def test_missing_table_never_claims_no_running(self):
        record, _ = self.collect(error=OSError("timeout"))
        rendered = f1lib.render_results({"results": [], "results_status": record["statuses"]})
        self.assertIn("Practice 3", rendered)
        self.assertIn("does not mean the session has not run", rendered)
        self.assertNotIn("No sessions have been completed", rendered)

    def test_in_progress_missing_table_is_pending(self):
        now = NOW.replace(hour=8, minute=40)
        record, _ = self.collect(now=now, error=OSError("unpublished"))
        self.assertEqual(record["statuses"][0]["state"], "pending")

    def test_revised_classification_replaces_old_without_losing_status_rows(self):
        old, _ = self.collect()
        headers, rows = table()
        rows[0][4] = "1:43.900"
        rows[-2][4:6] = ["", "0"]
        rows[-1][0], rows[-1][4] = "DSQ", "DSQ"
        record, _ = self.collect(old=old, response=Response(page(headers, rows)))
        block = record["sessions"][0]
        self.assertEqual(block["rows"], rows)
        self.assertFalse(block["retained"])
        self.assertEqual(len(block["rows"]), 22)

    def test_duplicate_identities_and_positions_rejected(self):
        for column in (0, 1, 2):
            headers, rows = table()
            rows[1][column] = rows[0][column]
            with self.assertRaises(ValueError):
                results.parse_table(page(headers, rows))

    def test_retired_row_keeps_source_status_and_empty_qualifying_times(self):
        _, rows = table()
        headers = ["Pos.", "No.", "Driver", "Team", "Q1", "Q2", "Q3", "Laps"]
        rows = [row[:4] + ["1:33.000", "", "", "3"] for row in rows]
        rows[-1][0], rows[-1][4] = "RT", ""
        parsed_headers, parsed_rows = results.parse_table(page(headers, rows))
        self.assertEqual(parsed_headers, headers)
        self.assertEqual(parsed_rows, rows)
        self.assertEqual(parsed_rows[-1][0], "RT")
        self.assertEqual(parsed_rows[-1][4:7], ["", "", ""])

    def test_wrong_event_year_source_or_session_cache_rejected(self):
        record, _ = self.collect()
        variants = []
        for key in ("year", "gp", "race_id", "results_slug"):
            changed = copy.deepcopy(record)
            changed["event"][key] = "wrong"
            variants.append(changed)
        for key in ("source_url", "session_start"):
            changed = copy.deepcopy(record)
            changed["sessions"][0][key] = "wrong"
            variants.append(changed)
        for changed in variants:
            with patch.object(Path, "exists", return_value=True), patch.object(
                    Path, "read_text", return_value=json.dumps(changed)):
                with self.assertRaises(ValueError):
                    results.load(CTX)

    def test_offline_build_uses_persisted_snapshot_and_latest_active_tab(self):
        record, _ = self.collect()
        ctx = copy.deepcopy(CTX)
        with patch.object(results, "load", return_value=record), patch.object(
                results.urllib.request, "urlopen", side_effect=AssertionError("No build refetch")):
            ctx["results"] = results.results(ctx, now=NOW)
        rendered = f1lib.render_results(ctx)
        self.assertIn('nav-link active" id="res-practice-3-tab"', rendered)
        self.assertEqual(rendered.count("<tr>"), 23)
        self.assertIn(Response.url, rendered)
        self.assertNotIn("Qualifying</button>", rendered)
        with patch.object(results, "load", return_value=record):
            self.assertEqual(results.results(ctx, now=NOW.replace(hour=7)), [])

    def test_starting_grid_does_not_displace_latest_completed_session(self):
        headers, rows = table()
        rendered = f1lib.render_results({"results": [
            {"label": "Qualifying", "headers": headers, "rows": rows},
            {"label": "Starting Grid", "headers": headers, "rows": rows},
        ]})
        self.assertIn('nav-link active" id="res-qualifying-tab"', rendered)
        self.assertIn('id="res-starting-grid-tab"', rendered)
        self.assertNotIn('nav-link active" id="res-starting-grid-tab"', rendered)

    def test_verified_fia_final_grid_survives_stale_formula1_snapshot(self):
        now = NOW.replace(hour=17, minute=30)
        ctx = dict(CTX, dir="brazil")
        old, _ = self.collect()
        old["event"] = results.identity(ctx)
        headers, rows = table()
        start = results.session_start(ctx, "Starting Grid")
        grid = {
            "label": "Starting Grid",
            "headers": headers,
            "rows": rows,
            "source_url": results.FIA_FINAL_GRID_URL,
            "source_sha256": results.FIA_FINAL_GRID_SHA256,
            "source_label": "FIA Document 59 final Starting Grid",
            "fetched_at": NOW.isoformat(timespec="seconds"),
            "session_start": start.isoformat(),
            "retained": False,
        }
        old["sessions"].append(grid)
        grid["source_url"] = results.FIA_FINAL_GRID_URL
        grid["source_sha256"] = results.FIA_FINAL_GRID_SHA256
        grid["source_label"] = "FIA Document 59 final Starting Grid"
        grid["rows"][0][1:4], grid["rows"][1][1:4] = (
            grid["rows"][1][1:4], grid["rows"][0][1:4]
        )
        old["statuses"].append({
            "label": "Starting Grid", "state": "available",
            "source_url": results.FIA_FINAL_GRID_URL,
        })

        with patch.object(Path, "exists", return_value=True), patch.object(
                Path, "read_text", return_value=json.dumps(old)):
            self.assertEqual(len(results.load(ctx)["sessions"]), len(old["sessions"]))
            invalid = copy.deepcopy(old)
            invalid_grid = next(
                block for block in invalid["sessions"] if block["label"] == "Starting Grid"
            )
            invalid_grid["source_sha256"] = "0" * 64
            with patch.object(Path, "read_text", return_value=json.dumps(invalid)):
                with self.assertRaises(ValueError):
                    results.load(ctx)

        def matching_response(request, timeout):
            response = Response(page(headers, grid["rows"]))
            response.url = request.full_url
            return response

        def stale_response(request, timeout):
            response = Response()
            response.url = request.full_url
            return response

        with patch.object(results, "load", return_value=old), patch.object(
                results.urllib.request, "urlopen", side_effect=matching_response):
            matched = results.refresh(copy.deepcopy(ctx), now=now, persist=False)
        pinned = next(
            block for block in matched["sessions"] if block["label"] == "Starting Grid"
        )
        matched_status = next(
            item for item in matched["statuses"] if item["label"] == "Starting Grid"
        )
        self.assertEqual(pinned["source_url"], results.FIA_FINAL_GRID_URL)
        self.assertEqual(pinned["source_sha256"], results.FIA_FINAL_GRID_SHA256)
        self.assertEqual(pinned["source_label"], "FIA Document 59 final Starting Grid")
        self.assertFalse(pinned["retained"])
        self.assertEqual(matched_status["state"], "available")
        self.assertEqual(matched_status["source_url"], results.source_url(ctx, "starting-grid"))

        with patch.object(results, "load", return_value=old), patch.object(
                results.urllib.request, "urlopen", side_effect=stale_response):
            record = results.refresh(copy.deepcopy(ctx), now=now, persist=False)
        retained = next(block for block in record["sessions"] if block["label"] == "Starting Grid")
        status = next(item for item in record["statuses"] if item["label"] == "Starting Grid")
        self.assertEqual(retained["rows"], grid["rows"])
        self.assertTrue(retained["retained"])
        self.assertEqual(status["state"], "conflict")
        self.assertIn("verified FIA Document 59", status["error"])
        rendered = f1lib.render_results({
            "results": [retained], "results_status": [status],
        })
        self.assertIn("conflicts with the verified FIA Document 59", rendered)
        self.assertIn(results.FIA_FINAL_GRID_URL, rendered)
        self.assertNotIn("A missing table does not mean the session has not run", rendered)

    def test_hash_reviewed_fia_provisional_grid_is_shown_until_formula1_publishes(self):
        ctx = copy.deepcopy(CTX)
        url = ("https://www.fia.com/system/files/decision-document/"
               "2026_test_grand_prix_-_provisional_starting_grid.pdf")
        filename = url.rsplit("/", 1)[-1]
        source_hash = "a" * 64
        source_label = "FIA Document 39 — Provisional Starting Grid"
        headers = ["Pos.", "No.", "Driver", "Team"]
        rows = [[str(i + 1), str(i + 1), f"Driver {i} AA{chr(65 + i)}",
                 f"Team {i // 2}"] for i in range(22)]
        grid = {
            "label": "Starting Grid", "headers": headers, "rows": rows,
            "source_url": url, "source_sha256": source_hash,
            "source_label": source_label,
            "fetched_at": NOW.isoformat(timespec="seconds"),
            "session_start": results.session_start(ctx, "Starting Grid").isoformat(),
            "retained": False, "provisional": True,
        }
        with tempfile.TemporaryDirectory() as directory:
            event_dir = Path(directory) / "test"
            event_dir.mkdir()
            (event_dir / "fia_documents.json").write_text(json.dumps({
                "documents": [{"url": url, "filename": filename}],
            }))
            (event_dir / "fia_media.json").write_text(json.dumps({
                "documents": [{"url": url, "filename": filename, "sha256": source_hash,
                               "pages": [{"page": 2, "asset": "grid.png"}]}],
            }))
            review_path = event_dir / "coverage_review.json"
            review_path.write_text(json.dumps({"fia_sha256": {url: source_hash}}))
            record = {"event": results.identity(ctx), "checked_at": NOW.isoformat(),
                      "sessions": [grid], "statuses": []}
            (event_dir / "session_results.json").write_text(json.dumps(record))

            with patch.object(f1lib, "DATA_DIR", directory):
                self.assertEqual(len(results.load(ctx)["sessions"]), 1)

                review_path.write_text(json.dumps({"fia_sha256": {url: "b" * 64}}))
                with self.assertRaisesRegex(ValueError, "source/session mismatch"):
                    results.load(ctx)
                review_path.write_text(json.dumps({"fia_sha256": {url: source_hash}}))

                def response_for(request, timeout):
                    body = ("<html>No results available</html>"
                            if request.full_url.endswith("/starting-grid")
                            else page())
                    response = Response(body)
                    response.url = request.full_url
                    return response

                with patch.object(results, "load", return_value=record), patch.object(
                        results.urllib.request, "urlopen", side_effect=response_for):
                    refreshed = results.refresh(
                        copy.deepcopy(ctx), now=NOW.replace(hour=17), persist=False)

        retained = next(
            block for block in refreshed["sessions"] if block["label"] == "Starting Grid"
        )
        status = next(
            item for item in refreshed["statuses"] if item["label"] == "Starting Grid"
        )
        self.assertEqual(status["state"], "provisional")
        self.assertTrue(retained["retained"])
        self.assertEqual(retained["source_url"], url)
        rendered = f1lib.render_results({
            "results": [retained], "results_status": [status],
        })
        self.assertIn("reviewed FIA provisional grid is shown", rendered)
        self.assertIn("FIA Document 39", rendered)
        self.assertIn(url, rendered)

    def test_collector_precedes_persistence_and_build_in_deployment(self):
        workflow = Path(__file__).with_name(".github").joinpath("workflows/deploy.yml").read_text()
        self.assertLess(workflow.index("python3 session_results.py"),
                        workflow.index("- name: Persist enrichment data"))
        self.assertLess(workflow.index("- name: Persist enrichment data"),
                        workflow.index("- name: Build site"))
        self.assertIn(
            "if: inputs.refresh == '' || inputs.refresh == 'full' || inputs.refresh == 'results'",
            workflow,
        )


if __name__ == "__main__":
    unittest.main()
