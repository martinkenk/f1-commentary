"""One-minute deterministic clock; only dispatch when calendar/data evidence requires it."""
import datetime as dt
import fcntl
import json
import os
from pathlib import Path
import subprocess
import sys
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import coverage_health as health
import session_results
from ops import agent_queue, watchdog

STATE = watchdog.STATE
UTC = dt.timezone.utc
LIVE = "https://martinkenk.github.io/f1-commentary/automation-health.json"


def editorial_targets(gps, now):
    races = [(session_results.session_start(ctx, "Race"), ctx) for ctx in gps]
    races = sorted(((race, ctx) for race, ctx in races if race), key=lambda row: row[0])
    previous = [ctx for race, ctx in races if race <= now]
    upcoming = [(race, ctx) for race, ctx in races if now < race <= now + dt.timedelta(days=10)]
    selected = previous[-1:] + ([upcoming[0][1]] if upcoming else [])
    urgent = any(abs((start - now).total_seconds()) <= 48 * 3600
                 for ctx in selected for label, _ in session_results.f1lib.RESULT_SESSIONS
                 if (start := session_results.session_start(ctx, label)))
    return [ctx["dir"] for ctx in selected], dt.timedelta(hours=1 if urgent else 6)


def editorial_audit(state, gps, now, audit_only, runs=()):
    targets, interval = editorial_targets(gps, now)
    records = [job for job in agent_queue.jobs(STATE) if job.get("kind") == "editorial_audit"
               and set(targets).issubset(job.get("gps", []))]
    latest = records[-1] if records else None
    if latest and latest.get("status") == "waiting_publication":
        run_id = latest.get("run_id", "")
        if agent_queue.RUN_ID.fullmatch(run_id):
            report = health.read(STATE / "runs" / run_id / "report.json")
            commit = report.get("commit")
            matching = [run for run in runs if commit and run.get("head_sha") == commit]
            if matching and matching[0].get("status") == "completed" and matching[0].get("conclusion") == "failure":
                latest = agent_queue.update(
                    STATE, latest["id"], status="blocked",
                    error=f"Editorial fix deployment failed: {matching[0].get('html_url', matching[0].get('id'))}")
    valid = []
    for job in records:
        if job.get("status") not in ("healthy", "fixed") or not job.get("finished_at"):
            continue
        run_id = job.get("run_id", "")
        report = (health.read(STATE / "runs" / run_id / "report.json")
                  if agent_queue.RUN_ID.fullmatch(run_id) else {})
        error = watchdog.publication_followup.editorial_completion_error(report, job.get("gps"))
        if not error and job["status"] == "fixed" and not job.get("publication"):
            error = "Editorial fix has no verified publication"
        if error:
            if latest is job:
                latest = dict(job, status="blocked",
                              summary=f"Editorial audit completion is unverified: {error}")
        else:
            valid.append(job)
    last_good = valid[-1] if valid else None
    last_report = (health.read(STATE / "runs" / last_good["run_id"] / "report.json")
                   if last_good else {})
    limitations = last_report.get("limitations", [])
    last_at = health.timestamp(last_good["finished_at"]) if last_good else None
    due = (last_at + interval if last_at else
           health.timestamp(records[0]["created_at"]) if records else now)
    outstanding = latest and latest.get("status") in ("queued", "running", "waiting_publication")
    retry_at = (health.timestamp(latest["finished_at"]) + dt.timedelta(hours=1)
                if latest and latest.get("finished_at") and latest.get("status") not in
                ("healthy", "fixed", "queued", "running", "waiting_publication") else None)
    if retry_at and (not last_good or latest["created_at"] > last_good["created_at"]):
        due = min(due, retry_at)
    if targets and now >= due and not outstanding and not audit_only and (not retry_at or now >= retry_at):
        recovery = ""
        if latest and latest.get("status") not in ("healthy", "fixed") and latest.get("run_id"):
            recovery = (f" First inspect retained work and report for prior run {latest['run_id']}; "
                        "verify prior publication and finish outstanding work without resetting or duplicating it.")
        prompt = (
            f"Review current official sources and all 17 live pages for: {', '.join(targets)}. "
            "Compare source documents, results, figures and page content; repair verified gaps, "
            "test and publish safely, and verify live publication. Record inaccessible sources "
            "and unfinished work explicitly." + recovery)
        latest = agent_queue.enqueue_editorial(STATE, targets, prompt)
        outstanding = True
    deadline = due + max(interval, dt.timedelta(hours=2))
    result = {"targets": targets, "interval_hours": interval.total_seconds() / 3600,
              "last_reviewed_at": last_good.get("finished_at") if last_good else None,
              "limitations": limitations,
              "next_due": due.isoformat(), "deadline": deadline.isoformat(),
              "status": latest.get("status", "not_scheduled") if latest else "not_scheduled",
              "task_id": latest.get("id") if latest else None,
              "run_id": latest.get("run_id") if latest else None,
              "not_before": latest.get("not_before") if latest else None,
              "retry_at": retry_at.isoformat() if retry_at else None,
              "summary": (latest.get("summary") or latest.get("error")) if latest else None}
    if limitations:
        state["errors"].append(f"Editorial review has {len(limitations)} documented source limitations")
    if targets and (not last_good or now >= deadline or
                    (latest and latest.get("status") in ("blocked", "failed", "agent_failed",
                                                          "timed_out", "interrupted", "read_only"))):
        state["errors"].append("Editorial audit incomplete or overdue; see scheduled review task")
    return result


def latest_publisher_failure(runs):
    completed = [run for run in runs if run.get("status") == "completed"
                 and run.get("conclusion") not in ("cancelled", "skipped", None)]
    if completed and completed[0]["conclusion"] != "success":
        return completed[0]
    return None


def checked(args, timeout=60):
    result = subprocess.run(args, cwd=ROOT, capture_output=True, text=True, timeout=timeout)
    if result.returncode:
        raise RuntimeError(f"{args[0]} {args[1]} failed: {result.stderr.strip()}")
    return result.stdout.strip()


def api(endpoint, *args):
    return json.loads(checked(["gh", "api", endpoint, *args]) or "{}")


def fetch_json(url):
    request = urllib.request.Request(url, headers={"User-Agent": "f1-calendar-watchdog",
                                                 "Cache-Control": "no-cache"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def jobs(gps, now, records=None):
    """Recompute deadlines from the calendar every tick, including after timetable revisions."""
    for ctx in gps:
        race = session_results.session_start(ctx, "Race")
        if race is None or now < race - dt.timedelta(days=10):
            continue
        recent = now <= race + dt.timedelta(days=2)
        first_practice = session_results.session_start(ctx, "Practice 1")
        if first_practice is not None and now <= race + dt.timedelta(days=2):
            key = f"{ctx['year']}/{ctx['dir']}/upgrades"
            if key not in (records or {}) or (records or {})[key].get("status") not in (
                    "done", "failed", "missed"):
                yield {"key": key, "kind": "upgrades", "ctx": ctx,
                       "label": "Car Presentation Submissions",
                       "due": first_practice - dt.timedelta(minutes=90),
                       "deadline": first_practice, "start": first_practice}
        for label, endpoint in session_results.f1lib.RESULT_SESSIONS:
            start = session_results.session_start(ctx, label)
            if start is None:
                continue
            end = health.session_end(ctx, label)
            identity = f"{ctx['year']}/{ctx['dir']}/{endpoint}/{start.isoformat()}"
            if recent and label != "Starting Grid":
                yield {"key": identity + "/pre", "kind": "pre", "ctx": ctx, "label": label,
                       "due": start - dt.timedelta(minutes=60),
                       "deadline": start - dt.timedelta(minutes=30), "start": start}
            key = identity + "/results"
            if not recent and (key not in (records or {}) or records[key].get("status") == "done"):
                continue
            # Race duration varies substantially by venue. Cover short dry races
            # without declaring a delayed/red-flagged race finished.
            lead = 60 if label == "Race" else 0 if label == "Starting Grid" else 10
            yield {"key": key, "kind": "results", "ctx": ctx, "label": label,
                   "due": end - dt.timedelta(minutes=lead),
                   "deadline": end + dt.timedelta(minutes=15), "start": start, "url":
                       session_results.source_url(ctx, endpoint)}


def retryable_findings(findings, gps, records):
    """Do not rerun an unchanged missing-upgrades check after its single attempt."""
    upgrade_status = {
        ctx["dir"]: (records or {}).get(f"{ctx['year']}/{ctx['dir']}/upgrades", {}).get("status")
        for ctx in gps
    }
    return [finding for finding in findings
            if not (finding.get("kind") == "expected_source"
                    and finding.get("message", "").startswith(
                        "Check publication/collection of upgrade submissions;")
                    and upgrade_status.get(finding.get("gp", "")) in (
                        "done", "failed", "missed"))]


def live_satisfies(job, item, live):
    if live is None:
        return False
    if job["kind"] == "upgrades":
        collected = live.get("collection", {})
        return (live.get("refresh_mode") == "upgrades"
                and live.get("refresh_key") == item.get("refresh_key")
                and live.get("collection_gp") == job["ctx"]["dir"]
                and job["due"] <= health.timestamp(live["generated_at"]) < job["start"]
                and collected.get("enrichment") == "success"
                and collected.get("fia_media") == "success")
    if job["kind"] == "pre":
        collected = live.get("collection", {})
        return (live.get("collection_gp", "") in ("", job["ctx"]["dir"])
                and job["due"] <= health.timestamp(live["generated_at"]) < job["start"]
                and collected.get("enrichment") == "success"
                and collected.get("calendar") == "success"
                and collected.get("fia_media") == "success"
                and collected.get("race_tyres") == "success")
    evidence = live.get("events", {}).get(job["ctx"]["dir"], {}).get("sessions", {}).get(job["label"], {})
    return bool(item.get("digest") and evidence.get("digest") == item["digest"]
                and not evidence.get("retained"))


def poll_result(job):
    request = urllib.request.Request(job["url"], headers={"User-Agent": session_results.f1lib.UA})
    with urllib.request.urlopen(request, timeout=25) as response:
        if response.url != job["url"]:
            raise ValueError(f"Unexpected classification redirect: {response.url}")
        page = response.read().decode("utf-8")
        outcome = session_results.reviewed_no_times(job["ctx"], job["label"], page)
        if outcome:
            return outcome["digest"]
        headers, rows = session_results.parse_table(page)
    return health.digest(headers, rows)


def reconcile_request(state, runs, live, now):
    request = state.get("request")
    if not request:
        return False
    matching = [run for run in runs if run.get("display_title") == request["title"]]
    if matching:
        run = max(matching, key=lambda row: row["id"])
        request["run_id"] = run["id"]
        request["url"] = run["html_url"]
        if run.get("stalled_unstarted"):
            state["errors"].append(f"Publication stranded without jobs: {run['html_url']}")
            state["last_request"] = state.pop("request")
            state["retry_after"] = (now + dt.timedelta(minutes=2)).isoformat()
            return False
        if run["status"] != "completed":
            if now - health.timestamp(request["at"]) > dt.timedelta(minutes=20):
                state["errors"].append(f"Publication queue/run overdue: {run['html_url']}")
            return True
        if run["conclusion"] != "success":
            state["errors"].append(f"Publication failed ({run['conclusion']}): {run['html_url']}")
        elif live is None or health.timestamp(live["generated_at"]) < health.timestamp(request["at"]):
            state["errors"].append(f"Successful deployment not yet visible live: {run['html_url']}")
            if now - health.timestamp(request["at"]) < dt.timedelta(minutes=20):
                return True
        job_key = request.get("job_key")
        if job_key:
            item = state.setdefault("jobs", {}).setdefault(job_key, {})
            job = {"kind": "upgrades", "ctx": {"dir": request["gp"]},
                   "due": health.timestamp(request["due"]),
                   "start": health.timestamp(request["start"])}
            if run["conclusion"] == "success" and live_satisfies(job, item, live):
                item.update(status="done", published_at=live["generated_at"])
            else:
                item.update(status="failed", error="Targeted upgrade collection or publication failed")
                state["errors"].append(
                    f"{request['gp']} car-upgrade watch failed; this weekend's single attempt is recorded")
        state["last_request"] = request
        state.pop("request")
        state["retry_after"] = (now + dt.timedelta(minutes=2)).isoformat()
        return False
    # Persist before dispatch: recover an accepted request even if the process died before the reply.
    if now - health.timestamp(request["at"]) < dt.timedelta(minutes=5):
        return True
    state["errors"].append(f"Dispatch never appeared in Actions: {request['title']}")
    if request.get("job_key"):
        state.setdefault("jobs", {}).setdefault(request["job_key"], {}).update(
            status="failed", error="Scheduled upgrade dispatch did not appear in Actions")
    state.pop("request")
    return False


def dispatch(state, mode, gp, now, job=None):
    key = now.strftime("%Y%m%dT%H%M%SZ")
    state["request"] = {"at": now.isoformat(), "title": f"Calendar refresh {key}",
                        "mode": mode, "gp": gp}
    if job and job["kind"] == "upgrades":
        state["request"].update(job_key=job["key"], due=job["due"].isoformat(),
                                start=job["start"].isoformat())
        state.setdefault("jobs", {}).setdefault(job["key"], {}).update(
            status="dispatched", refresh_key=key, requested_at=now.isoformat())
    watchdog.write_json(STATE / "scheduler.json", state)
    checked(["gh", "workflow", "run", "deploy.yml", "--repo", watchdog.REPOSITORY,
             "--ref", "main", "-f", f"refresh={mode}", "-f", f"gp={gp}",
             "-f", f"refresh_key={key}"])


def heartbeat(state, preferences, now):
    """Update an operator issue; an independent GitHub clock checks this timestamp."""
    number = preferences.get("health_issue")
    if not number:
        raise ValueError("preferences.json must name the operator's health_issue")
    if (state.get("heartbeat_at") and now - health.timestamp(state["heartbeat_at"])
            < dt.timedelta(minutes=30) and state.get("alert_signature") == state["errors"]
            and state.get("heartbeat_execution_errors") == state["execution_errors"]):
        return
    payload = {"heartbeat_at": now.isoformat(), "errors": state["errors"],
               "execution_errors": state["execution_errors"], "health_status": state["health_status"],
               "pending": state.get("pending", []), "request": state.get("request"),
               "next": state.get("next", []),
               "agent": state.get("agent"), "live_generated_at": state.get("live_generated_at"),
               "editorial_audit": state.get("editorial_audit"),
               "reddit_discovery": state.get("reddit_discovery")}
    body = ("Calendar scheduler health. Updated automatically; stale heartbeat is a failure, "
            "not a healthy idle state.\n\n```json\n" + json.dumps(payload, indent=2) + "\n```\n")
    endpoint = f"repos/{watchdog.REPOSITORY}/issues/{number}"
    api(endpoint, "--method", "PATCH", "-f", f"body={body}")
    if state["errors"] and state.get("alert_signature") != state["errors"]:
        api(endpoint + "/comments", "--method", "POST", "-f",
            "body=Automation needs attention:\n\n" + "\n".join(f"- {e}" for e in state["errors"]))
    state["alert_signature"] = list(state["errors"])
    state["heartbeat_execution_errors"] = list(state["execution_errors"])
    state["heartbeat_at"] = now.isoformat()


def tick(now=None):
    now = now or dt.datetime.now(UTC)
    state = health.read(STATE / "scheduler.json")
    state.update(checked_at=now.isoformat(), errors=[], execution_errors=[])
    preferences = health.read(STATE / "preferences.json")
    try:
        # The clock has its own checkout: agent edits can never change the running scheduler.
        if checked(["git", "status", "--porcelain"]):
            raise RuntimeError("Scheduler checkout is dirty; preserving it rather than overwriting")
        checked(["git", "fetch", "--quiet", "origin", "main"], timeout=120)
        checked(["git", "merge", "--ff-only", "origin/main"])
        import build
        gps = build.season_gps()
        try:
            live = fetch_json(LIVE + f"?t={now.strftime('%Y%m%d%H%M')}")
        except (OSError, ValueError) as error:
            live = None
            message = f"Live publication evidence unavailable: {error}"
            state["errors"].append(message)
            state["execution_errors"].append(message)
        state["live_generated_at"] = live["generated_at"] if live else None
        runs = api(f"repos/{watchdog.REPOSITORY}/actions/workflows/deploy.yml/runs?per_page=30")["workflow_runs"]
        watchdog.check_stalled_queues(runs, now, api)
        for run in runs:
            if run.get("stalled_unstarted"):
                state["errors"].append(
                    f"Stalled publication queue has no jobs; allowing recovery: {run['html_url']}")
        failed_publisher = latest_publisher_failure(runs)
        if failed_publisher:
            state["errors"].append(
                f"Latest publication failed ({failed_publisher['conclusion']}): "
                f"{failed_publisher.get('html_url', failed_publisher.get('id'))}")
        from ops import publication_followup
        state["publication_verifications"] = publication_followup.reconcile(
            STATE, runs, live, gps, checked, now)
        busy = reconcile_request(state, runs, live, now)
        busy |= any(run["status"] in watchdog.ACTIVE and not run.get("stalled_unstarted")
                    for run in runs)
        due, pending = [], []
        records = state.setdefault("jobs", {})
        planned = list(jobs(gps, now, records))
        upcoming = sorted((job for job in planned if job["due"] > now),
                          key=lambda job: job["due"])
        state["next"] = [{"gp": job["ctx"]["dir"], "session": job["label"],
                          "kind": job["kind"], "due": job["due"].isoformat(),
                          "deadline": job["deadline"].isoformat()} for job in upcoming[:6]]
        for job in planned:
            if now < job["due"]:
                continue
            item = records.setdefault(job["key"], {})
            if job["kind"] == "upgrades":
                if item.get("status") in ("done", "failed", "missed"):
                    continue
                if item.get("status") == "dispatched":
                    pending.append({"gp": job["ctx"]["dir"], "session": job["label"],
                                    "kind": job["kind"], "deadline": job["deadline"].isoformat()})
                    continue
                if now >= job["start"]:
                    item.update(status="missed", error="No pre-session upgrade collection recorded")
                    if now <= job["start"] + dt.timedelta(hours=2):
                        state["errors"].append(f"{job['ctx']['dir']}: missed car-upgrade collection")
                    continue
            if (job["kind"] == "pre" and now >= job["start"]
                    and item.get("status") != "done" and not live_satisfies(job, item, live)):
                # Restart catch-up records a missed refresh, never publishes an old pre-session job.
                item.update(status="missed", error="No completed pre-session refresh recorded")
            if item.get("status") == "missed":
                if now <= job["start"] + dt.timedelta(hours=2):
                    state["errors"].append(f"{job['ctx']['dir']} {job['label']}: missed pre-session refresh")
                continue
            if item.get("status") == "done":
                if item.get("late") and now <= job["start"] + dt.timedelta(hours=2):
                    state["errors"].append(f"{job['ctx']['dir']} {job['label']}: pre-session deadline missed")
                continue
            if job["kind"] == "results":
                interval = 2 if now < job["deadline"] + dt.timedelta(hours=6) else 15
                if not item.get("polled_at") or now - health.timestamp(item["polled_at"]) >= dt.timedelta(minutes=interval):
                    item["polled_at"] = now.isoformat()
                    try:
                        item["digest"] = poll_result(job)
                        item.pop("error", None)
                    except (OSError, ValueError) as error:
                        item["error"] = str(error)
                if not item.get("digest"):
                    pending.append({"gp": job["ctx"]["dir"], "session": job["label"],
                                    "kind": "results", "deadline": job["deadline"].isoformat(),
                                    "error": item.get("error")})
                    if now >= job["deadline"]:
                        state["errors"].append(f"{job['ctx']['dir']} {job['label']}: official classification overdue")
                    continue
            if live_satisfies(job, item, live):
                item.update(status="done", published_at=live["generated_at"])
                if job["kind"] == "pre" and health.timestamp(live["generated_at"]) > job["deadline"]:
                    item["late"] = True
                    state["errors"].append(f"{job['ctx']['dir']} {job['label']}: pre-session deadline missed")
                continue
            pending.append({"gp": job["ctx"]["dir"], "session": job["label"],
                            "kind": job["kind"], "deadline": job["deadline"].isoformat()})
            due.append(job)
            if now >= job["deadline"]:
                state["errors"].append(f"{job['ctx']['dir']} {job['label']}: {job['kind']} publication overdue")
        state["pending"] = pending
        findings = live.get("findings", []) if live else [
            {"gp": "site", "kind": "publication", "message": "Live health endpoint unavailable"}]
        state["coverage_findings"] = findings
        actionable_findings = retryable_findings(findings, gps, records)
        if actionable_findings:
            state["errors"].append(
                f"{len(actionable_findings)} live coverage findings need retry/review (see automation-health.json)")
        audit_only = preferences.get("audit_only", False)
        if audit_only:
            state["errors"].append("Operator read-only mode: dispatch and repair disabled")
        reddit_status = health.read(STATE / "reddit-discovery.json")
        credentials = STATE / "reddit-credentials.json"
        if not credentials.exists() and not credentials.is_symlink():
            reddit_status = {"status": "not_configured",
                             "detail": "Reddit discovery needs approved OAuth credentials."}
        elif not reddit_status:
            reddit_status = {"status": "waiting", "detail": "Reddit discovery has not run yet."}
        state["reddit_discovery"] = reddit_status
        if reddit_status.get("status") != "ok":
            state["errors"].append(f"Reddit discovery: {reddit_status.get('detail', 'status unavailable')}")
        state["editorial_audit"] = editorial_audit(
            state, gps, now, audit_only or bool(preferences.get("agent_blocked_reason")), runs)
        retry_ready = not state.get("retry_after") or now >= health.timestamp(state["retry_after"])
        # Re-run the deterministic collectors before escalating stale source data to an agent.
        refresh_due = (actionable_findings and (not state.get("last_coverage_refresh") or
                       now - health.timestamp(state["last_coverage_refresh"]) >= dt.timedelta(hours=1)))
        if not busy and not audit_only and retry_ready and not failed_publisher and (due or refresh_due):
            priority = {"upgrades": 0, "pre": 1, "results": 2}
            chosen = min(due, key=lambda job: (priority[job["kind"]], job["deadline"])) if due else None
            mode = ({"upgrades": "upgrades", "pre": "pre-session", "results": "results"}
                    .get(chosen["kind"], "pre-session") if chosen else "pre-session")
            dispatch(state, mode, chosen["ctx"]["dir"] if chosen else "", now,
                     chosen if chosen and chosen["kind"] == "upgrades" else None)
            state["last_coverage_refresh"] = now.isoformat()
            busy = True
        latest = health.read(STATE / "latest.json")
        state["agent"] = {key: latest.get(key) for key in ("status", "finished_at", "summary", "error")}
        if latest.get("status") in ("failed", "blocked", "agent_failed", "timed_out"):
            state["errors"].append(f"Last AI repair {latest['status']}: "
                                   f"{latest.get('summary') or latest.get('error', 'inspect agent log')}")
        blocked = preferences.get("agent_blocked_reason")
        if blocked:
            state["errors"].append(f"AI repair blocked: {blocked}")
        else:
            imminent = any(job["kind"] == "pre" and job["due"] - dt.timedelta(minutes=45) <= now < job["due"]
                           for job in planned)
            last = state.get("agent_requested_at")
            cooldown = not last or now - health.timestamp(last) >= dt.timedelta(hours=1)
            audit = state["editorial_audit"]
            queued_audit = (audit["status"] == "queued" and
                            (not audit["not_before"] or now >= health.timestamp(audit["not_before"])))
            if (not audit_only and (queued_audit or
                    (not busy and cooldown and (imminent or actionable_findings or failed_publisher)))
                    and checked(["systemctl", "--user", "show", "f1-watchdog.service",
                                 "--property=ActiveState", "--value"]) not in ("active", "activating")):
                watchdog.write_json(STATE / "repair-request.json",
                                    {"requested_at": now.isoformat(), "findings": actionable_findings,
                                     "pre_session": imminent, "pending": pending,
                                     "failed_publisher": failed_publisher})
                checked(["systemctl", "--user", "start", "--no-block", "f1-watchdog.service"])
                state["agent_requested_at"] = now.isoformat()
    except (OSError, ValueError, KeyError, RuntimeError, subprocess.TimeoutExpired) as error:
        state["errors"].append(str(error))
        state["execution_errors"].append(str(error))
    finally:
        state["health_status"] = ("error" if state["execution_errors"] else
                                  "attention" if state["errors"] else "healthy")
        try:
            heartbeat(state, preferences, now)
        except (OSError, ValueError, RuntimeError, subprocess.TimeoutExpired) as error:
            message = f"Health issue update failed: {error}"
            state["errors"].append(message)
            state["execution_errors"].append(message)
            state["health_status"] = "error"
        watchdog.write_json(STATE / "scheduler.json", state)
    print(json.dumps({key: state.get(key) for key in (
        "checked_at", "health_status", "errors", "execution_errors", "pending", "request")}, indent=2))
    # A completed monitoring check is not a service failure merely because it
    # detected a coverage gap. Findings still drive retries and health alerts.
    return int(bool(state["execution_errors"]))


def main():
    os.umask(0o077)
    STATE.mkdir(parents=True, exist_ok=True)
    with (STATE / "scheduler.lock").open("a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return 0
        return tick()


if __name__ == "__main__":
    raise SystemExit(main())
