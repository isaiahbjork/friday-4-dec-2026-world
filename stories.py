"""The page's text: every story of Friday 4 December 2026, its outlets and how sure the
reporting is. build.py counts stories and continents from these lists.

Each story was checked against sources dated 4 December 2026 (Wikipedia's Current Events
portal and country pages, Al Jazeera's dated sitemap, Reuters, AP, AFP, BBC, BLS)."""

KICKER = "THE WORLD IN ONE DAY  ·  EVERY STORY DATED FRIDAY 4 DECEMBER"
DATE_TITLE = "Friday 4 December 2026"
SUBLINE = ("<b>A US jet lost near Hormuz</b>, Kyiv in mourning, deadly unrest in Papua and an AI-stock rout "
           "from Seoul to Wall Street")
RIGHT1 = "ALL DATED FRI 4 DEC 2026"
RIGHT2 = "{conts} CONTINENTS · {drawn} DRAWN · TIMES UTC"
NUM_LABEL = "FRIDAY IN<br>NUMBERS"

NUMBERS = [  # value, caption, colour, story number
    ("−6,000", "US jobs lost in November", "#c8202e", 4),
    ("−5.01%", "KOSPI close, Seoul", "#c8202e", 5),
    ("$48,500", "Bitcoin by Friday night, −8%", "#c8202e", 6),
    ("62", "dead in Papua unrest", "#14213a", 3),
    ("26", "killed in China tunnel fire", "#14213a", 7),
    ("6.00%", "India repo rate, up 0.50", "#14213a", 9),
    ("41.7°C", "Sydney Airport, fire bans", "#c8202e", 15),
]

# continent keys: europe, mideast, asia, americas, africa, oceania, global
DRAWN = [
    dict(n=1, scene="hormuz", flag="PILOT RESCUED", cont="mideast", kicker="Iran war · Strait of Hormuz",
         head="US F-16 lost near Hormuz; cause not yet known",
         detail="CENTCOM confirms the loss; the pilot ejected off Oman and a drone boat picked him up. "
                "Iran's Mehr agency claimed a shoot-down, then withdrew it.",
         why="A fifth of the world's oil passes through the strait. The cause is under investigation.",
         when="Fri 4 Dec, Gulf evening", src="CENTCOM · BBC", cert="CONFIRMED", pin=(56.3, 26.6)),
    dict(n=2, scene="kyiv", flag="DAY OF MOURNING", cont="europe", kicker="Ukraine · War",
         head="Kyiv mourns 13 civilians killed in Russian strikes",
         detail="Mayor Vitali Klitschko declared Friday a day of mourning: flags at half-mast, "
                "entertainment cancelled across the capital.",
         why="Two days of strikes, 2–3 Dec, including a missile hit on a shopping centre that killed 4.",
         when="Fri 4 Dec", src="Kyiv city hall · Al Jazeera", cert="OFFICIAL", pin=(30.5, 50.45)),
    dict(n=3, scene="papua", flag="62 DEAD", cont="asia", kicker="Indonesia · Papua",
         head="Papua unrest death toll climbs to 62",
         detail="Police raise the count from riots in Jayapura and Paniai that began on Tuesday: "
                "69 hurt, more than 11,000 people evacuated.",
         why="A fourth day of violence in Indonesia's easternmost region.",
         when="Fri 4 Dec", src="Indonesian police · Reuters", cert="OFFICIAL", pin=(139.5, -3.0)),
    dict(n=4, scene="jobs", flag="−6,000", cont="americas", kicker="USA · Jobs",
         head="US loses 6,000 jobs in November",
         detail="Forecasts were for about +85,000; jobless rate 4.0%.",
         src="BLS · 13:30 UTC", cert="OFFICIAL", pin=(-80.0, 37.5)),
    dict(n=5, scene="selloff", flag="KOSPI −5%", cont="global", kicker="Markets · AI",
         head="AI stocks slide around the world",
         detail="KOSPI −5.01%, Nasdaq −2.4% on a WSJ report of weak OpenAI sales.",
         src="KRX · Nasdaq · WSJ", cert="CONFIRMED", pin=(-72.0, 42.5)),
    dict(n=6, scene="bitcoin", flag="< $50,000", cont="global", kicker="Markets · Crypto",
         head="Bitcoin falls below $50,000",
         detail="First time in two years; about $48,500 (−8%) by Friday evening.",
         src="Yahoo Finance · 18:08 UTC", cert="CONFIRMED"),
    dict(n=7, scene="tunnel", flag="26 DEAD", cont="asia", kicker="China · Disaster",
         head="China tunnel fire kills 26",
         detail="Lorry fire in a Fujian province tunnel; most dead were on a bus.",
         src="CCTV · AFP · BBC", cert="CONFIRMED", pin=(120.2, 27.3)),
    dict(n=8, scene="raids", flag="DOZENS DEAD", cont="africa", kicker="Nigeria · Attacks",
         head="Village raids kill dozens in Nigeria",
         detail="Attackers burn homes and churches in Plateau State.",
         src="Punch · Al Jazeera", cert="REPORTED", pin=(8.9, 9.4)),
    dict(n=9, scene="rbi", flag="6.00%", cont="asia", kicker="India · Economy",
         head="India lifts key rate to 6%",
         detail="A half-point hike from 5.50%, its second rise in a row.",
         src="RBI · Reuters", cert="OFFICIAL", pin=(72.9, 19.1)),
    dict(n=10, scene="boat", flag="23 DEAD", cont="africa", kicker="Tunisia · Migration",
         head="23 migrants drown off Tunisia",
         detail="Four children among the dead off Mahdia; 14 rescued.",
         src="Tunisian court · Reuters", cert="OFFICIAL", pin=(11.06, 35.5)),
    dict(n=11, scene="yoon", flag="23 YEARS", cont="asia", kicker="South Korea · Courts",
         head="Yoon's sentence cut to 23 years",
         detail="Seoul High Court trims the ex-president's 30-year sentence.",
         src="Yonhap · AFP", cert="OFFICIAL", pin=(126.98, 37.57)),
    dict(n=12, scene="classified", flag="6 MONTHS", cont="americas", kicker="USA · Justice",
         head="Bolton sentenced to six months",
         detail="Ex-adviser kept classified notes; prosecutors sought five years.",
         src="US court · AP · CNBC", cert="OFFICIAL", pin=(-77.0, 38.9)),
    dict(n=13, scene="nuclear", flag="5 DEAD", cont="europe", kicker="Russia · Nuclear",
         head="Sarov nuclear-site blast kills 5",
         detail="Non-nuclear workshop fire; no radiation released, Rosatom says.",
         src="Rosatom · NBC · Reuters", cert="OFFICIAL", pin=(43.3, 54.9)),
    dict(n=14, scene="leaflets", flag="LEAFLETS", cont="americas", kicker="Cuba · Airspace",
         head="Plane drops leaflets over Havana",
         detail="Anti-government flyers; Cuba scrambles fighter jets.",
         src="AP · BBC", cert="CONFIRMED", pin=(-82.4, 23.1)),
    dict(n=15, scene="heat", flag="41.7°C", cont="oceania", kicker="Australia · Weather",
         head="Sydney swelters at 41.7°C",
         detail="Total fire bans across Greater Sydney and the Blue Mountains.",
         src="Bureau of Meteorology", cert="OFFICIAL", pin=(151.2, -33.9)),
]

BRIEFS = [  # place, text, continent, optional cert
    dict(place="Lebanon", text="Grenade wounds 3 soldiers at Hezbollah protest", cont="mideast"),
    dict(place="Paris", text="40 nations vow tougher shadow-fleet checks", cont="europe"),
    dict(place="Austria", text="Military service to rise from 6 to 9 months", cont="europe"),
    dict(place="Italy", text="24-hour general strike disrupts trains, flights", cont="europe"),
    dict(place="Syria", text="Israel kills 6 gunmen near Daraa", cont="mideast"),
    dict(place="Hormuz", text="Tehran says more tankers hit sea mines", cont="mideast", cert="CLAIM"),
    dict(place="Gaza", text="Guterres urges Israel to lift aid limits", cont="mideast"),
    dict(place="ECB", text="Christine Lagarde picked to chair the WEF", cont="europe"),
    dict(place="India", text="Toxic liquor kills 25 in Odisha's Balasore", cont="asia"),
    dict(place="Hong Kong", text="Life terms for 3 over model Abby Choi's murder", cont="asia"),
    dict(place="Philippines", text="VP Sara Duterte testifies at impeachment trial", cont="asia"),
    dict(place="Myanmar", text="Monks march against ICJ genocide ruling", cont="asia"),
    dict(place="Uzbekistan", text="President's daughter elected party leader", cont="asia"),
    dict(place="Russia", text="Far East volcano throws ash 10 km high", cont="asia"),
    dict(place="Madagascar", text="Warrants for ex-president Rajoelina", cont="africa"),
    dict(place="USA", text="Report: China-linked hackers used AI on CIA, FBI", cont="americas"),
    dict(place="USA", text="Judge strikes down refugee-detention policy", cont="americas"),
    dict(place="Uruguay", text="Milei takes Mercosur chair in Montevideo", cont="americas"),
    dict(place="Chess", text="Game 9 drawn; Sindarov leads Gukesh 5½–3½", cont="global"),
    dict(place="Cricket", text="Pretorius, 20, has 100s in all three formats", cont="africa"),
]
for i, b in enumerate(BRIEFS):
    b["n"] = str(len(DRAWN) + 1 + i)

MAP_W, MAP_H = 302, 156
BOTTOM_H = 194
MAPKEY = [("europe", "Europe"), ("mideast", "Middle East"), ("asia", "Asia"), ("americas", "Americas"),
          ("africa", "Africa"), ("oceania", "Oceania")]

DATE_CHECK = ("Left out as earlier news: the Kyiv strikes (2–3 Dec), Gaza's oxygen cut (2 Dec), Senegal's lost pirogue (1–3 Dec), "
              "Japan's same-sex marriage ruling (1 Dec), Trump's permitting law (3 Dec).")

TIMELINE = [  # UTC time, event
    ("04:30", "Sydney hits 41.7°C"),
    ("04:30", "RBI lifts rate to 6%"),
    ("06:30", "KOSPI closes −5.01%"),
    ("13:30", "US jobs: −6,000"),
    ("18:08", "Bitcoin under $50k"),
    ("21:00", "Nasdaq closes −2.4%"),
]
LEGEND = [("OFFICIAL", "authority's own figures"), ("CONFIRMED", "two or more outlets"),
          ("REPORTED", "one outlet's account"), ("CLAIM", "one side, unverified")]
FOOTNOTE = "Drawn illustrations, not photos"

import os as _os
if _os.environ.get("VARIANT") == "nomap":
    SHOW_MAP = False
    BRIEF_COLS = 3
    BRIEFS[6:6] = [dict(place="Iraq", text="Tens of thousands at Sadr rally in Baghdad", cont="mideast")]
    BRIEFS += [dict(place="N. Korea", text="Seoul: nuclear submarine nearly built", cont="asia"),
               dict(place="Burkina Faso", text="Quits mining transparency body", cont="africa"),
               dict(place="Australia", text="Woolworths hack exposes 14m customers", cont="oceania")]
    for _i, _b in enumerate(BRIEFS):
        _b["n"] = str(len(DRAWN) + 1 + _i)
    BOTTOM_H = 168
    LEAD_PIC, LEAD_ROW = 110, 278
    SMALL_PIC, SMALL_ROW = 58, 153
