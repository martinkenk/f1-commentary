"""
Generic Grand Prix pages — used for every event that doesn't have a bespoke
``content_<gp>.py`` module.

The point of this module is *progressive disclosure*. A race four months away
still has plenty of genuinely useful material: the circuit, the session times,
the format, the history, the power-unit rules, the talking points. What it
doesn't have is tyre allocations, rookie line-ups, upgrade filings or results.

Every page renders known material and labels missing editorial detail as
awaiting verification, not as proof that the source is unpublished. Automated
FIA source links can appear before the detailed transcription is reviewed.

Reference material comes from ``circuits.py``; hard numbers and session times
come from ``data/calendar_2026.json`` via ``calendar_scraper.py``.
"""
from f1lib import card, stat, ul
import datetime
import circuit_history

LAS_VEGAS_2023_MOMENT = (
    '<strong>2023 — final-lap fight for second:</strong> After receiving a '
    'five-second penalty for forcing Charles Leclerc wide at Turn 1, Max '
    'Verstappen recovered to win; Leclerc passed Sergio Perez on the final lap '
    'for second, 2.070 seconds behind. '
    '<a href="https://www.formula1.com/en/latest/article/'
    'verstappen-beats-leclerc-and-perez-to-victory-in-action-packed-las-vegas.'
    'czJOEppYohzdjCwIugjwN">Formula1.com race report</a> · '
    '<a href="https://www.formula1.com/en/results/2023/races/1225/las-vegas/'
    'race-result">official classification</a>.'
)

ABU_DHABI_TITLE_DECIDERS = [
    '<strong>2010 — Vettel’s first title:</strong> Sebastian Vettel took pole '
    'and led from the start, while Fernando Alonso finished seventh after '
    'being caught behind Vitaly Petrov; Vettel clinched the championship by '
    'four points. <a href="https://www.formula1.com/en/latest/article/'
    'f1-abu-dhabi-previous-title-deciders.2LNYjiKoBy8QvVBdJKtZ8Y">'
    'Formula1.com title-decider retrospective</a>.',
    '<strong>2021 — a one-lap title finish:</strong> After a late Safety Car, '
    'Max Verstappen passed Lewis Hamilton into Turn 5 on the final lap to win '
    'the race and his first World Championship. '
    '<a href="https://www.formula1.com/en/latest/article/'
    'highlights-relive-hamilton-and-verstappens-dramatic-fight-in-the-abu-dhabi.'
    '2S7ncmbbmpmyjoZ02ndXxD">Formula1.com race highlights</a> · '
    '<a href="https://www.formula1.com/en/results/2021/races/1107/abu-dhabi/'
    'race-result">official classification</a>.',
]


def pending(what, when="", icon="bi-hourglass-split"):
    """Mark missing coverage without asserting that its source is unpublished.

    Being explicit about *what* is missing and *when* it lands is the difference
    between a page that looks unfinished and one that looks scheduled.
    """
    tail = f" Usually published {when}." if when else ""
    return (f'<div class="callout watch"><i class="bi {icon}"></i> '
            f"<strong>{what}: awaiting a verified update.</strong>{tail} "
            "Check the linked official sources for published material. Source discovery "
            "refreshes automatically; detailed editorial coverage requires review.</div>")


def _fmt(value, fallback="To be confirmed"):
    return value if value else fallback


def _km(length):
    """'5.793km' -> 5.793. Returns 0.0 when the length isn't published yet."""
    try:
        return float(str(length).lower().replace("km", "").strip())
    except ValueError:
        return 0.0


def ul_or(items, fallback="<p>To be added.</p>"):
    """`ul([])` renders an empty list rather than nothing, so guard explicitly."""
    return ul(items) if items else fallback


def storyline_heading(status):
    return {
        "future": "Storylines to prepare",
        "live": "Weekend storylines",
        "past": "Weekend takeaways",
    }.get(status, "Weekend storylines")


def _corner_cards(ref):
    return "".join(
        card(name, f"<p>{desc}</p>", "bi-signpost-split")
        for name, desc in ref.get("key_corners", [])
    )


def build_pages(ctx, env):
    schedule_rows = env["schedule_rows"]
    weather_cards = env["weather_cards"]
    ref = ctx.get("ref") or {}
    cal = ctx.get("cal") or {}
    status = ctx.get("status", "future")
    storylines_title = storyline_heading(status)
    sprint = bool(cal.get("is_sprint"))
    gp = ctx["name"]
    circuit = ctx["circuit"]
    circuit_title = circuit if circuit.casefold().endswith(" circuit") else f"{circuit} Circuit"
    tz_local = ctx["tz_local"]
    tz_east = ctx["tz_east"]
    laps = cal.get("laps") or ""
    length = cal.get("circuit_length") or ""
    distance = cal.get("race_distance") or ""
    first_gp = cal.get("first_gp") or ""
    standings = ctx.get("standings") or {}
    championship = ""
    if standings.get("summary"):
        championship = (
            '<div class="callout"><strong>Official championship snapshot '
            f'as of {standings.get("as_of", "the latest update")}:</strong> '
            f'{standings["summary"]} <a href="standings.html">Full drivers and '
            "constructors standings</a>.</div>\n"
            f'{standings.get("notice", "")}'
        )
    history_ready = bool(circuit_history.context(ctx).get("profile"))
    fia_url = ctx.get("fia_url", "")
    P = {}
    lineup_cards = "".join(
        card(
            f'{update["team"]} — confirmed race-seat update',
            f'<p>{update["summary"]}</p><p class="src">Sources: '
            + " · ".join(
                f'<a href="{url}" target="_blank" rel="noopener">{label}</a>'
                for label, url in update["sources"]
            )
            + ".</p>",
            "bi-person-badge",
        )
        for update in ref.get("lineup_updates", [])
    )

    fmt_line = ("<strong>Sprint weekend</strong> — one hour of practice, then Sprint "
                "Qualifying, the Sprint, Qualifying and the Grand Prix."
                if sprint else
                "Conventional weekend — three practice sessions, Qualifying and the Grand Prix.")

    # ---- OVERVIEW ----------------------------------------------------------
    if status == "past":
        ov_kicker, ov_sub = "Race weekend · complete", (
            "The weekend is done — full session results are on the Results page and "
            "the reports on Weekend News.")
    elif status == "live":
        race_complete = any(
            session.get("label") == "Race" and session.get("rows")
            for session in ctx.get("results", [])
        )
        if race_complete:
            ov_kicker, ov_sub = "Race complete · post-race", (
                "The official Race classification is published. Full session results "
                "are on the Results page; post-race reports and decisions are on Weekend News.")
        else:
            ov_kicker, ov_sub = "Race weekend · live", (
                "The weekend is under way. Results, news and stewards' decisions refresh "
                "every time the site rebuilds.")
    else:
        ov_kicker, ov_sub = "Upcoming round", (
            "Everything known about this round so far. Weekend-specific material fills "
            "in automatically as Formula 1, Pirelli and the FIA publish it.")

    countdown = ""
    if status == "future" and cal.get("race_date"):
        day = datetime.date.fromisoformat(cal["race_date"])
        away = (day - datetime.date.today()).days
        when = f" — {away} days away" if away > 0 else ""
        countdown = (f'<div class="callout"><strong>Race day:</strong> '
                     f'{day.strftime("%A %d %B %Y")}{when}.</div>')

    P["overview"] = dict(
        kicker=ov_kicker,
        title="Weekend Overview",
        sub=ov_sub,
        body=f"""
<div class="stat-row">
  {stat(_fmt(length, "TBC"), "Circuit length", circuit)}
  {stat(_fmt(laps, "TBC"), "Race laps", _fmt(distance, "distance TBC"))}
  {stat(_fmt(first_gp, "New"), "First Grand Prix", "at this venue")}
  {stat("Sprint" if sprint else "Standard", "Format", "6 sprints in 2026" if sprint else "3 practice sessions")}
</div>

{countdown}

{championship}

<div class="grid cols-2">
  {card("What the circuit demands", f"<p>{ref.get('character', 'Circuit character notes to be added.')}</p>",
        "bi-map", "accent")}
  {card("Weekend format", f"<p>{fmt_line}</p>" + ul([
     f"All session times are shown in <strong>{tz_local}</strong> and <strong>{tz_east}</strong>.",
     "Live weather is attached to each session on the Schedule &amp; Weather page.",
     "Session results appear on the Results page as soon as each session finishes.",
  ]), "bi-calendar-week")}
</div>

<div class="grid cols-2">
  {card(storylines_title, ul_or(ref.get("storylines"), "<p>Storylines will be added as the round approaches.</p>"),
        "bi-broadcast")}
  {card("Overtaking picture", f"<p>{ref.get('overtaking', 'To be confirmed.')}</p>",
        "bi-arrow-left-right")}
</div>

<h2 class="sec">Session times</h2>
<div class="table-wrap"><table class="data">
  <thead><tr><th>Session</th><th>Day</th><th>{tz_local}</th><th>{tz_east}</th></tr></thead>
  <tbody>{schedule_rows()}</tbody>
</table></div>
""")

    # ---- CIRCUIT -----------------------------------------------------------
    asset = cal.get("track_asset")
    if asset:
        map_caption = ref.get(
            "track_map_caption", "turn numbers, sectors and the marked overtaking zones"
        )
        map_source_url = ref.get("track_map_source_url")
        map_source_label = ref.get("track_map_source_label", "Formula1.com 2026 track guide")
        map_source = (
            f'<a href="{map_source_url}" target="_blank" rel="noopener">'
            f"{map_source_label}</a>"
            if map_source_url
            else map_source_label
        )
        fig = f"""<figure class="circuit-fig">
  <img src="../assets/{asset}" alt="Official 2026 Formula 1 track map for {circuit} showing turn numbers and sectors"
       class="circuit-img" onclick="zoomImg(this)" title="Click to zoom / full screen">
  <figcaption><strong>Official 2026 {circuit} track map</strong> — {map_caption}.
  <strong>Click the map to zoom / full screen.</strong>
  <span class="src">Source: {map_source}.</span></figcaption>
</figure>"""
    else:
        fig = pending("Official 2026 track map", "with the circuit guide", "bi-image")

    if "straight_mode_zones" in ref or "overtake_zones" in ref:
        zone_stats = (
            stat(_fmt(ref.get("straight_mode_zones"), "Not confirmed"),
                 "Straight Mode zones", "Active-aero low-drag mode")
            + stat(_fmt(ref.get("overtake_zones"), "Not confirmed"),
                   "Overtake activation zones", "Separate electrical-power aid")
        )
    else:
        drs = ref.get("drs")
        drs_txt = f"{drs} zone{'s' if drs != 1 else ''}" if drs else "TBC"
        zone_stats = stat(drs_txt, "Legacy DRS zones",
                          "Historical reference; not 2026 activation zones")

    P["circuit"] = dict(
        kicker=f"{_fmt(length, 'Length TBC')} · {_fmt(laps + ' laps' if laps else '', 'laps TBC')}",
        title=f"{circuit_title} Guide",
        sub=ref.get("character", "Circuit guide."),
        body=f"""
<h2 class="sec">Circuit map</h2>
{fig}

<div class="stat-row">
  {stat(_fmt(length, "TBC"), "Circuit length")}
  {stat(_fmt(laps, "TBC"), "Race laps")}
  {stat(_fmt(distance, "TBC"), "Race distance")}
  {zone_stats}
</div>

<h2 class="sec">Corners that matter</h2>
<div class="grid cols-3">{_corner_cards(ref) or card("Corner guide", "<p>To be added.</p>", "bi-signpost-split")}</div>

<div class="grid cols-2">
  {card("Where the passes happen", f"<p>{ref.get('overtaking', 'To be confirmed.')}</p>",
        "bi-arrow-left-right", "accent")}
  {card("What it does to the tyres", f"<p>{ref.get('tyre_notes', 'To be confirmed.')}</p>",
        "bi-record-circle")}
</div>

<h2 class="sec">Worth knowing</h2>
{card("Circuit notes", ul_or(ref.get("notes")), "bi-info-circle")}

<div class="callout">
  <strong>Lap record:</strong> {_fmt(ref.get("lap_record"), "To be confirmed")}.
  Race-control specifics — track limits, pit-entry definitions and the marked overtaking
  zones — are confirmed in the FIA event documents published on the Thursday of the
  race week; see Commentary Notes for the link.
</div>
""")

    # ---- TYRES -------------------------------------------------------------
    tyre_compounds = ref.get("tyre_compounds")
    tyre_compounds_source = ref.get("tyre_compounds_source")
    if tyre_compounds and tyre_compounds_source:
        compound_status = (
            '<div class="callout"><strong>2026 nominated compounds:</strong> '
            f'{" / ".join(tyre_compounds)}. This is the compound selection, not a '
            'driver-by-driver remaining-set inventory. '
            f'{ref.get("tyre_mandatory_sets", "")} '
            f'<a href="{tyre_compounds_source}">Official Pirelli compound selection</a>.</div>'
        )
    else:
        compound_status = pending("Pirelli's compound allocation", "about two weeks before the race")

    nomination_graphic = ""
    nomination_asset = ref.get("tyre_nomination_asset")
    nomination_source = ref.get("tyre_nomination_source")
    if nomination_asset and nomination_source:
        nomination_graphic = f"""
<h2 class="sec">Pirelli's compound nomination graphic</h2>
<figure class="circuit-fig">
  <img src="../assets/{nomination_asset}"
       alt="Complete Pirelli Abu Dhabi 2026 nomination graphic showing C3 Hard, C4 Medium, C5 Soft, C5 for qualifying and C3/C4 for the race"
       class="circuit-img" loading="lazy" role="button" tabindex="0"
       onclick="zoomImg(this)" title="Click to zoom / full screen"
       onkeydown="if(event.key==='Enter'||event.key===' '){{event.preventDefault();zoomImg(this)}}">
  <figcaption>Full official Pirelli Abu Dhabi compound and mandatory-set nomination graphic.
  It shows C3 Hard, C4 Medium and C5 Soft; the mandatory-set panel marks C5 for Qualifying
  and C3/C4 for the Race. This is not a remaining-sets chart or a technical pressure preview.
  <span class="src">Source: <a href="{nomination_source}" target="_blank" rel="noopener">Pirelli release, 13 November 2026</a>.
  <a href="../assets/{nomination_asset}" target="_blank" rel="noopener">Full-resolution original</a>.</span></figcaption>
</figure>
"""

    preview = ""
    preview_asset = ref.get("tyre_preview_asset")
    preview_source = ref.get("tyre_preview_source")
    preview_source_label = ref.get("tyre_preview_source_label", "Formula1.com / Pirelli")
    preview_details = ref.get("tyre_preview_details")
    preview_details_html = (
        f'<p><strong>Official Pirelli limits:</strong> {preview_details}</p>'
        if preview_details else ""
    )
    if preview_asset and preview_source:
        preview = f"""
<h2 class="sec">Pirelli's event preview</h2>
<figure class="circuit-fig">
  <img src="../assets/{preview_asset}"
       alt="Full Pirelli event preview infographic for the {gp}, including circuit information, tyre demands, pressure and camber limits, and compound selection"
       class="circuit-img tyre-preview-img" loading="lazy" role="button" tabindex="0"
       onclick="zoomImg(this)" title="Click to zoom / full screen"
       onkeydown="if(event.key==='Enter'||event.key===' '){{event.preventDefault();zoomImg(this)}}">
  <figcaption><strong>Official Pirelli event-preview graphic</strong> — circuit data,
  tyre demands, starting-pressure and camber limits, and the nominated compound selection.
  {preview_details_html}
  <strong>Click the graphic to zoom / full screen.</strong>
  <span class="src">Source: <a href="{preview_source}" target="_blank" rel="noopener">{preview_source_label}</a>.
  <a href="../assets/{preview_asset}" target="_blank" rel="noopener">Full-resolution original</a>.</span></figcaption>
</figure>
"""
    elif ctx.get("status") != "past" and ref.get("tyre_preview_pending"):
        preview = pending(ref["tyre_preview_pending"])

    tyre_body = f"""
<div class="grid cols-2">
  {card("What this circuit does to a tyre", f"<p>{ref.get('tyre_notes', 'To be confirmed.')}</p>",
        "bi-record-circle", "accent")}
  {card("Why it matters here", f"<p>{ref.get('overtaking', '')}</p>"
        "<p>Where passing is hard, strategy and the undercut decide the race; where it is easy, "
        "teams can afford to run longer and recover track position on merit.</p>",
        "bi-diagram-3")}
</div>

{compound_status}
{nomination_graphic}
{preview}
{(
    '<div class="callout watch"><i class="bi bi-graph-down"></i> '
    '<strong>Post-race degradation review:</strong> No source-reviewed stint-by-stint '
    'degradation transcription is curated for this event. This is a coverage gap, not '
    'evidence that the underlying session data was unpublished; any pre-race set '
    'inventory shown is not stint data.</div>'
    if ctx.get("status") == "past"
    else pending("Long-run degradation data", "after Friday practice", "bi-graph-down")
)}
"""
    P["tyres"] = dict(
        kicker="Pirelli · strategy",
        title="Tyres & Strategy",
        sub="Compound allocation, degradation and the strategic shape of the race.",
        body=tyre_body)

    # ---- ROOKIES -----------------------------------------------------------
    P["rookies"] = dict(
        kicker="Line-ups",
        title="Rookies & Line-ups",
        sub="Mandatory rookie practice outings and any driver changes for this round.",
        body=f"""
{card("The rookie rule", ul([
   "Every team must field a rookie driver in <strong>two FP1 sessions per car</strong> across the season "
   "— four rookie outings per team in total.",
   "A 'rookie' is a driver who has started no more than two World Championship Grands Prix.",
   "Teams announce their choices in the days before the event; late changes do happen.",
   "Rookie running costs the race driver a full practice session, which matters most at "
   + ("a sprint weekend like this one, where there is only one hour of practice to begin with."
      if sprint else "circuits where track time is at a premium."),
]), "bi-person-badge", "accent")}

{pending("Rookie FP1 line-ups for this round", "in the week before the event")}
{lineup_cards or pending("Reserve or replacement driver changes", "as teams confirm them", "bi-people")}
""")

    # ---- STANDINGS ---------------------------------------------------------
    st = standings
    if st.get("drivers"):
        standings_body = f"""
<div class="callout"><strong>Standings as of {st.get('as_of', 'the most recent completed round')}.</strong>
  {st.get('summary', '')}
  Gaps under each points total show the deficit to P1 and to the position ahead.</div>
{st.get('notice', '')}

<div class="standings-grid">
  <div>
    <h2 class="sec">Drivers</h2>
    <div class="table-wrap"><table class="data ranked filterable">
      <thead><tr><th>Pos</th><th>Driver</th><th>Team</th><th class="num">Pts</th></tr></thead>
      <tbody>{st['drivers']}</tbody>
    </table></div>
  </div>
  <div>
    <h2 class="sec">Constructors</h2>
    <div class="table-wrap"><table class="data ranked filterable">
      <thead><tr><th>Pos</th><th>Team</th><th class="num">Pts</th></tr></thead>
      <tbody>{st.get('ctors', '')}</tbody>
    </table></div>
  </div>
</div>
"""
    else:
        standings_body = pending("Championship standings", "after the most recent race", "bi-trophy")
    race_complete = any(
        block.get("label") == "Race" for block in (ctx.get("results") or [])
    )
    if race_complete:
        standings_sub = "Current-season standings and form after the completed Grand Prix."
    elif ctx.get("status") == "past":
        standings_sub = "Current-season standings and form through the latest published classification."
    elif ctx.get("status") == "live":
        standings_sub = "Current-season standings before this Grand Prix's Race classification."
    else:
        standings_sub = "Current-season standings ahead of this round."
    P["standings"] = dict(
        kicker="Championship",
        title="Championship & Form",
        sub=standings_sub,
        body=standings_body)

    # ---- TEAMS -------------------------------------------------------------
    P["teams"] = dict(
        kicker="Team watch",
        title="Team Watch & News",
        sub="Team-by-team storylines for the weekend.",
        body=f"""
{card("What to watch for here", ul_or(ref.get("storylines")),
      "bi-people", "accent")}

{lineup_cards or pending("Team-by-team weekend storylines", "in the week before the race")}

<div class="callout">
  Weekend news from Formula1.com and The Race is collected automatically on the
  <strong>Weekend News</strong> page as soon as it is published, split into general
  stories and reports for each completed session.
</div>
""")

    # ---- UPGRADES ----------------------------------------------------------
    P["upgrades"] = dict(
        kicker="Development",
        title="Car Development & Upgrades",
        sub="Upgrade packages brought to this round, from the FIA's car presentation submissions.",
        body=f"""
{card("How this page gets filled", ul([
   "Teams must submit a <strong>car presentation</strong> to the FIA listing every changed component "
   "and the reason for the change.",
   "That document is published in the FIA event documents, normally on the <strong>Friday</strong> of the race week.",
   "Each entry gives the component, the geometric change and the intended performance effect — "
   "the most reliable upgrade source there is.",
   "Circuit-specific packages are common at " + circuit + "; general performance upgrades appear anywhere.",
]), "bi-tools", "accent")}

{pending("FIA car presentation submissions for this round", "on the Friday of the race week")}
""")

    # ---- POWER UNIT --------------------------------------------------------
    P["powerunit"] = dict(
        kicker="2026 Rules",
        title="Power Unit & Overtake",
        sub="The 2026 power unit, active aero and the per-event energy map.",
        body=f"""
<div class="callout">
  In 2026, active-aero <strong>Straight Mode</strong> and electrical-power
  <strong>Overtake</strong> are separate systems. The FIA publishes a power and energy map
  for every individual event — that is where the numbers below come from once it is issued.
</div>

<div class="grid cols-2">
  {card("What changed for 2026", ul([
     "Roughly a <strong>50/50 split</strong> between internal combustion and electrical power.",
     "The <strong>MGU-H is gone</strong>; the MGU-K is substantially more powerful.",
     "<strong>100% sustainable fuel</strong>.",
     "<strong>Overtake</strong> is a separate electrical-power aid with an event-specific "
     "energy allowance defined by the FIA map.",
     "<strong>Active aerodynamics</strong> let the cars switch between a high-downforce and a "
     "low-drag straight-line mode.",
  ]), "bi-lightning-charge", "accent")}

  {card("What to look for at this circuit", ul([
     "Deployment matters most where the full-throttle run is longest — "
     + ("a long lap like this one puts a premium on efficient energy management."
        if _km(length) >= 5.4 else
        "watch the longest straight for where Overtake deployment is most valuable."),
     "Energy-rich layouts let drivers deploy more freely; energy-limited ones force lifting and coasting.",
     "Overtake detection and activation points are defined per circuit in the FIA document.",
     "Practice and qualifying generally run a more permissive power curve than the race — "
     "expect Sunday straight-line speed to look weaker than Saturday's.",
  ]), "bi-battery-charging")}
</div>

{pending("The FIA power-unit and energy-map document for this event",
         "with the event documents in the race week")}
""")

    # ---- FACTS -------------------------------------------------------------
    P["facts"] = dict(
        kicker="Stats",
        title="Facts, Stats & Records",
        sub=f"Reference numbers and history for {circuit}.",
        body=f"""
<div class="stat-row">
  {stat(_fmt(length, "TBC"), "Circuit length")}
  {stat(_fmt(laps, "TBC"), "Race laps")}
  {stat(_fmt(distance, "TBC"), "Race distance")}
  {stat(_fmt(first_gp, "New"), "First Grand Prix")}
</div>

<div class="grid cols-2">
  {card("Lap record", f'<p><strong>{_fmt(ref.get("lap_record"), "To be confirmed")}</strong></p>'
        "<p>Official race lap records only count laps set during the Grand Prix itself.</p>",
        "bi-stopwatch", "accent")}
  {card("Circuit notes", ul_or(ref.get("notes")), "bi-journal-text")}
</div>

{"" if history_ready else pending("Past winners, polesitters and weekend-specific trivia",
         "in the official preview material for the round", "bi-bar-chart")}
""")

    # ---- MOMENTS -----------------------------------------------------------
    moments = list(ref.get("notes", []))
    if first_gp and f"First Grand Prix: {first_gp}." not in moments:
        moments.insert(
            0, f"First Grand Prix at this venue: <strong>{first_gp}</strong>."
        )
    if ctx.get("dir") == "las-vegas":
        moments.append(LAS_VEGAS_2023_MOMENT)
    if ctx.get("dir") == "united-arab-emirates":
        moments.extend(ABU_DHABI_TITLE_DECIDERS)
    moments_pending = (
        pending("A curated moments list for this venue",
                "in the official preview material for the round", "bi-stars")
        if ctx.get("dir") not in {"las-vegas", "united-arab-emirates"} else ""
    )
    P["moments"] = dict(
        kicker="History",
        title="Great Moments",
        sub=f"Memorable races and moments at {circuit}.",
        body=f"""
{card("History in brief", ul_or(
   moments), "bi-stars", "accent")}

{moments_pending}
""")

    # ---- SCHEDULE ----------------------------------------------------------
    P["schedule"] = dict(
        kicker="Timing",
        title="Schedule & Weather",
        sub=(f"All sessions in {tz_local} and {tz_east}; completed-session archive estimates "
             "and upcoming forecasts are labelled separately."),
        body=f"""
<div class="callout">{fmt_line}</div>

<h2 class="sec">Session times</h2>
<div class="table-wrap"><table class="data">
  <thead><tr><th>Session</th><th>Day</th><th>{tz_local}</th><th>{tz_east}</th></tr></thead>
  <tbody>{schedule_rows()}</tbody>
</table></div>

<h2 class="sec">Weather</h2>
{weather_cards()}
""")

    # ---- NOTES -------------------------------------------------------------
    P["notes"] = dict(
        kicker="Cheat sheet",
        title="Commentator's Cheat Sheet",
        sub=f"The short version for {gp} — everything worth having to hand.",
        body=f"""
<div class="grid cols-2">
  {card("The circuit in one paragraph", f"<p>{ref.get('character', 'To be added.')}</p>",
        "bi-mic", "accent")}
  {card("Numbers to have ready", ul([
     f"Circuit length: <strong>{_fmt(length, 'TBC')}</strong>",
     f"Race: <strong>{_fmt(laps, 'TBC')} laps</strong>, {_fmt(distance, 'distance TBC')}",
     f"First Grand Prix here: <strong>{_fmt(first_gp, 'this year')}</strong>",
     f"Lap record: <strong>{_fmt(ref.get('lap_record'), 'TBC')}</strong>",
     f"Format: <strong>{'Sprint weekend' if sprint else 'Standard weekend'}</strong>",
  ]), "bi-list-ol")}
</div>

<div class="grid cols-2">
  {card("Talking points", ul_or(ref.get("storylines")), "bi-chat-quote")}
  {card("Name-check these corners", ul_or(
     [f"<strong>{n}</strong> — {d}" for n, d in ref.get("key_corners", [])]),
     "bi-signpost-split")}
</div>

<div class="callout">
  <strong>Official documents:</strong>
  {f'<a href="{fia_url}" target="_blank" rel="noopener">FIA event documents for this round</a> — '
   "race-control notes, the car presentation submissions, the power-unit map and every "
   "stewards' decision. Published through the race week."
   if fia_url else "FIA event document link to be added."}
</div>

{pending("Session-by-session commentary notes", "as the weekend runs", "bi-mic")}
""")

    return P
