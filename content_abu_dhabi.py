"""Source-reviewed team watch for the 2026 Abu Dhabi season finale."""
import content_generic
from f1lib import card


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


def build_pages(ctx, env):
    pages = content_generic.build_pages(ctx, env)
    if ctx.get("status") not in ("future", "live"):
        return pages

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
