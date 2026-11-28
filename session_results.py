"""Collect official session tables before deployment persists data.

Missing/failed sources retain last-good classifications, never imply no running.
The build consumes the same timestamped snapshot, including its source status.
"""
import argparse
import datetime
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import urlparse
import urllib.request

import f1lib

UTC = datetime.timezone.utc
FIA_FINAL_GRID_URL = (
    "https://www.fia.com/system/files/decision-document/"
    "2026_sao_paulo_grand_prix_-_final_starting_grid.pdf"
)
FIA_FINAL_GRID_SHA256 = "daabad4b35602f1a82251d490254d6cca849f092664656b9a087bde5b0e0897e"


def reviewed_fia_grid_kind(ctx, block, data_dir=None):
    """Return the reviewed FIA grid kind only when all source hashes agree."""
    if block.get("label") != "Starting Grid":
        return None
    url = block.get("source_url", "")
    if url == FIA_FINAL_GRID_URL:
        return None
    filename = Path(urlparse(url).path).name
    if (not url.startswith("https://www.fia.com/system/files/decision-document/")
            or not filename.startswith(f"{ctx['year']}_")
            or not re.search(r"_(provisional|final)_starting_grid\.pdf$", filename)):
        return None
    kind = "provisional" if "_provisional_" in filename else "final"
    source_hash = block.get("source_sha256", "")
    label = block.get("source_label", "")
    if (not re.fullmatch(r"[0-9a-f]{64}", source_hash)
            or not re.match(r"FIA Document \d+\b", label)
            or f"{kind} starting grid" not in label.casefold()):
        return None

    directory = Path(data_dir or f1lib.DATA_DIR) / ctx["dir"]
    documents = json.loads((directory / "fia_documents.json").read_text(
        encoding="utf-8"))["documents"]
    listed = next((doc for doc in documents
                   if doc.get("url") == url and doc.get("filename") == filename), None)
    if listed is None:
        return None
    media = json.loads((directory / "fia_media.json").read_text(
        encoding="utf-8"))["documents"]
    rendered = next((doc for doc in media
                     if doc.get("url") == url and doc.get("filename") == filename), None)
    if (not rendered or rendered.get("sha256") != source_hash
            or not rendered.get("pages")):
        return None
    review = json.loads((directory / "coverage_review.json").read_text(
        encoding="utf-8"))
    if review.get("fia_sha256", {}).get(url) != source_hash:
        return None
    return kind


def identity(ctx):
    return {key: str(ctx[key]) for key in ("year", "race_id", "results_slug")} | {
        "gp": ctx["dir"]}


def source_url(ctx, endpoint):
    return (f"https://www.formula1.com/en/results/{ctx['year']}/races/"
            f"{ctx['race_id']}/{ctx['results_slug']}/{endpoint}")


def session_start(ctx, label):
    target = "Qualifying" if label == "Starting Grid" else label
    session = next((s for s in ctx.get("cal", {}).get("sessions", [])
                    if s["label"] == target), None)
    if session is None:
        return None
    start = datetime.datetime.fromisoformat(
        session["date"] + "T" + session["time"] + session["gmt_offset"])
    return start + datetime.timedelta(hours=1 if label == "Starting Grid" else 0)


def validate_table(headers, rows):
    low = [header.lower().rstrip(".") for header in headers]
    if any(column not in low for column in ("pos", "no", "driver", "team")):
        raise ValueError(f"Unexpected classification columns: {headers}")
    if len(rows) < 18:
        raise ValueError(f"Incomplete classification: {len(rows)} entrants")
    numbers, codes, positions = set(), set(), []
    for row in rows:
        if len(row) != len(headers):
            raise ValueError("Misaligned classification row")
        values = dict(zip(low, row))
        name, code = f1lib._split_driver(values["driver"])
        number, pos = values["no"], values["pos"].upper()
        if (not number.isdigit() or number in numbers or not name or not code
                or code in codes or not values["team"]):
            raise ValueError("Missing or duplicate entrant identity")
        if pos.isdigit():
            if int(pos) < 1:
                raise ValueError("Invalid classification position")
            positions.append(int(pos))
        elif pos not in ("NC", "DNF", "RT", "DNS", "DSQ", "DQ"):
            raise ValueError(f"Unknown classification position: {pos}")
        numbers.add(number)
        codes.add(code)
    if positions != sorted(set(positions)):
        raise ValueError("Duplicate or unordered classification positions")
    return numbers


def parse_table(page):
    tables = re.findall(r"<table\b[^>]*>.*?</table>", page, re.S)
    if len(tables) != 1:
        raise ValueError("Official classification table is not published or is ambiguous")
    parsed = f1lib._parse_result_table(tables[0])
    if not parsed:
        raise ValueError("Official classification table is not published")
    _, rows = parsed
    if any(re.search(r"\bno results available\b", " ".join(row), re.I) for row in rows):
        raise ValueError("Official classification table is not published")
    validate_table(*parsed)
    return parsed


def reviewed_no_times(ctx, label, page=None, data_dir=None):
    """Only an explicitly reviewed practice outcome can explain an empty table."""
    path = Path(data_dir or f1lib.DATA_DIR) / ctx["dir"] / "session_outcomes.json"
    if not path.exists() or not label.startswith("Practice "):
        return None
    record = json.loads(path.read_text())
    if record.get("event") != identity(ctx):
        raise ValueError("Reviewed session outcome event mismatch")
    outcome = record.get("sessions", {}).get(label)
    if not outcome:
        return None
    if (outcome.get("state") != "no_times" or not outcome.get("basis")
            or not outcome.get("reviewed_at")
            or not outcome.get("source_url", "").startswith("https://www.formula1.com/en/latest/article/")):
        raise ValueError("Incomplete reviewed no-time session evidence")
    if page is not None:
        tables = re.findall(r"<table\b[^>]*>.*?</table>", page, re.S)
        if len(tables) != 1 or f1lib._parse_result_table(tables[0]) != (
                outcome["headers"], outcome["rows"]):
            return None
    return dict(outcome, digest=hashlib.sha256(
        json.dumps(outcome, sort_keys=True, ensure_ascii=False).encode()).hexdigest())


def load(ctx):
    path = Path(f1lib.DATA_DIR) / ctx["dir"] / "session_results.json"
    if not path.exists():
        return {}
    record = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(record, dict) or record.get("event") != identity(ctx):
        raise ValueError(f"Session-results snapshot event mismatch: {path}")
    for block in record.get("sessions", []):
        endpoint = dict(f1lib.RESULT_SESSIONS).get(block["label"])
        start = session_start(ctx, block["label"])
        fia_final_grid = (
            ctx.get("dir") == "brazil" and str(ctx.get("year")) == "2026"
            and block["label"] == "Starting Grid"
            and block.get("source_url") == FIA_FINAL_GRID_URL
            and block.get("source_sha256") == FIA_FINAL_GRID_SHA256
            and block.get("source_label") == "FIA Document 59 final Starting Grid"
        )
        fia_grid_kind = ("final" if fia_final_grid else
                         reviewed_fia_grid_kind(ctx, block))
        if (not endpoint or (
                block["source_url"] != source_url(ctx, endpoint) and not fia_grid_kind)
                or start is None or block["session_start"] != start.isoformat()):
            raise ValueError("Session-results snapshot source/session mismatch")
        if (fia_grid_kind == "provisional" and block.get("provisional") is not True
                or fia_grid_kind == "final" and block.get("provisional", False)):
            raise ValueError("FIA Starting Grid status does not match its reviewed source")
        validate_table(block["headers"], block["rows"])
    return record


def refresh(ctx, now=None, persist=True):
    now = now or datetime.datetime.now(UTC)
    previous = load(ctx)
    cached = {block["label"]: block for block in previous.get("sessions", [])}
    blocks, statuses = [], []
    checked = now.isoformat(timespec="seconds")
    for label, endpoint in f1lib.RESULT_SESSIONS:
        start = session_start(ctx, label)
        if start is None or now < start:
            continue
        url = source_url(ctx, endpoint)
        old = cached.get(label)
        try:
            request = urllib.request.Request(url, headers={"User-Agent": f1lib.UA})
            with urllib.request.urlopen(request, timeout=30) as response:
                if response.url != url:
                    raise ValueError(f"Unexpected results redirect: {response.url}")
                page = response.read().decode("utf-8")
            outcome = reviewed_no_times(ctx, label, page)
            if outcome:
                statuses.append(dict(outcome, label=label, checked_at=checked))
                print(f"  {ctx['dir']} {label}: reviewed session with no timed laps")
                continue
            headers, rows = parse_table(page)
            if old:
                lost = (validate_table(old["headers"], old["rows"])
                        - validate_table(headers, rows))
                if lost:
                    raise ValueError(f"Classification lost recorded entrants: {sorted(lost)}")
                if (ctx.get("dir") == "brazil" and str(ctx.get("year")) == "2026"
                        and label == "Starting Grid"
                        and old.get("source_url") == FIA_FINAL_GRID_URL):
                    old_order = [(row[0], row[1], row[2]) for row in old["rows"]]
                    new_order = [(row[0], row[1], row[2]) for row in rows]
                    if new_order != old_order:
                        raise ValueError(
                            "Formula1.com Starting Grid conflicts with the verified "
                            "FIA Document 59 final Starting Grid"
                        )
                    # Preserve the hash-bound FIA source across transient F1 cache matches.
                    blocks.append(dict(old, retained=False))
                    statuses.append({
                        "label": label, "state": "available", "source_url": url,
                    })
                    print(
                        f"  {ctx['dir']} {label}: {len(rows)} official entrants; "
                        "matches verified FIA Document 59"
                    )
                    continue
            blocks.append({
                "label": label, "headers": headers, "rows": rows,
                "source_url": url, "fetched_at": checked,
                "session_start": start.isoformat(), "retained": False,
            })
            statuses.append({"label": label, "state": "available", "source_url": url})
            print(f"  {ctx['dir']} {label}: {len(rows)} official entrants")
        except (OSError, ValueError) as error:
            # A missing table during running is pending, not a failed classification.
            conflict = bool(
                ctx.get("dir") == "brazil" and str(ctx.get("year")) == "2026"
                and old and label == "Starting Grid"
                and old.get("source_url") == FIA_FINAL_GRID_URL
                and "conflicts with the verified FIA Document 59" in str(error)
            )
            reviewed_grid = reviewed_fia_grid_kind(ctx, old) if old else None
            hours = 2 if label == "Race" else 0.5 if label == "Sprint" else 1
            state = ("conflict" if conflict else "provisional"
                     if reviewed_grid == "provisional" else "unavailable"
                     if old or now >= start + datetime.timedelta(hours=hours) else "pending")
            status = {"label": label, "state": state, "source_url": url,
                      "error": str(error), "retained": bool(old)}
            if reviewed_grid == "provisional":
                status.update(
                    source_url=old["source_url"],
                    formula1_url=url,
                    error=("Formula1.com Starting Grid is not published; the "
                           "reviewed FIA provisional grid is shown."),
                )
            statuses.append(status)
            if old:
                blocks.append(dict(old, retained=True))
            print(f"  ! {ctx['dir']} {label}: {error}; "
                  f"{'retaining last-good classification' if old else state}")
    record = {"event": identity(ctx), "checked_at": checked,
              "sessions": blocks, "statuses": statuses}
    if persist:
        path = Path(f1lib.DATA_DIR) / ctx["dir"] / "session_results.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        staging = path.with_suffix(".json.new")
        staging.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                           encoding="utf-8")
        staging.replace(path)
    return record


def results(ctx, now=None):
    now = now or datetime.datetime.now(UTC)
    record = load(ctx) or refresh(ctx, now=now, persist=False)
    ctx["results_status"] = record.get("statuses", [])
    ctx["results_checked_at"] = record["checked_at"]
    return [block for block in record["sessions"]
            if session_start(ctx, block["label"]) <= now]


def main():
    import build
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gp", help="one registered GP; default: all started weekends")
    args = parser.parse_args()
    gps = build.season_gps()
    if args.gp:
        gps = [ctx for ctx in gps if ctx["dir"] == args.gp]
        if not gps:
            parser.error("Unknown GP")
    now = datetime.datetime.now(UTC)
    errors = False
    for ctx in gps:
        if not any(session_start(ctx, label) and session_start(ctx, label) <= now
                   for label, _ in f1lib.RESULT_SESSIONS):
            continue
        record = refresh(ctx, now=now)
        errors |= any(status["state"] == "unavailable" for status in record["statuses"])
    return int(errors)


if __name__ == "__main__":
    raise SystemExit(main())
