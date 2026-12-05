"""Lays the page out in HTML and renders it with headless Chrome to page.png (1024 x 1024).

    python3 build.py           # render page.png
    python3 build.py --check   # also list any text box whose text overflows it

The story text lives in stories.py, the drawings in scenes.py, the map in worldmap.py."""

import html
import os
import re
import subprocess
import sys

import scenes
import stories as S
import worldmap

HERE = os.path.dirname(os.path.abspath(__file__))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

INK = "#14213a"
PAPER = "#f5f0e6"
CARD = "#fffdf8"
RED = "#c8202e"
GOLD = "#e8b84a"

CERT = {  # badge text, background
    "OFFICIAL": ("OFFICIAL", "#1d4f91"),
    "CONFIRMED": ("CONFIRMED", "#1f7a45"),
    "REPORTED": ("REPORTED", "#b7791f"),
    "CLAIM": ("CLAIM", "#b3262f"),
}

CONT = {  # continent colour for tags, pins and list labels
    "europe": "#2f5fb3",
    "mideast": "#b5532a",
    "asia": "#b0306a",
    "americas": "#1f7a6d",
    "africa": "#a8741a",
    "oceania": "#6a4bb5",
    "global": "#4b5563",
}

MAP_COLORS = {
    "sea": "#dfe9f0", "land": "#efe6d2", "coast": "#b9ab8f", "grid": "#cbd8e2",
    **CONT,
}


def esc(s):
    return html.escape(s, quote=False)


def rich(s):
    """**bold** inside story text."""
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", esc(s))


def badge(cert):
    t, bg = CERT[cert]
    return f'<span class="cert" style="background:{bg}">{t}</span>'


def picture(st, w, h):
    inner = scenes.draw(st["scene"], w, h)
    tag = f'<div class="ptag">{esc(st["flag"])}</div>' if st.get("flag") else ""
    num = f'<div class="pnum" style="background:{CONT[st["cont"]]}">{st["n"]}</div>'
    return (f'<div class="pic" style="height:{h}px">'
            f'<svg viewBox="0 0 {w} {h}" width="100%" height="{h}" preserveAspectRatio="xMidYMid slice" '
            f'xmlns="http://www.w3.org/2000/svg">{inner}</svg>{num}{tag}</div>')


def lead_card(st):
    why = f'<div class="why fit"><b>WHY IT MATTERS</b> {rich(st["why"])}</div>' if st.get("why") else ""
    return f"""<div class="card lead">
  {picture(st, 330, getattr(S, "LEAD_PIC", 94))}
  <div class="body">
    <div class="kick" style="color:{CONT[st['cont']]}">{esc(st['kicker'])}</div>
    <div class="hl fit">{esc(st['head'])}</div>
    <div class="dt fit">{rich(st['detail'])}</div>
    {why}
    <div class="foot"><span class="src">{esc(st['when'])} · {esc(st['src'])}</span>{badge(st['cert'])}</div>
  </div>
</div>"""


def small_card(st):
    return f"""<div class="card small">
  {picture(st, 160, getattr(S, "SMALL_PIC", 50))}
  <div class="body">
    <div class="kick" style="color:{CONT[st['cont']]}">{esc(st['kicker'])}</div>
    <div class="hl fit">{esc(st['head'])}</div>
    <div class="dt fit">{rich(st['detail'])}</div>
    <div class="foot"><span class="src">{esc(st['src'])}</span>{badge(st['cert'])}</div>
  </div>
</div>"""


def brief_line(b):
    cert = f' <span class="bc" style="color:{CERT[b["cert"]][1]}">{b["cert"]}</span>' if b.get("cert") in ("REPORTED", "CLAIM") else ""
    return (f'<div class="bl"><span class="bn">{b["n"]}</span>'
            f'<span class="bp" style="color:{CONT[b["cont"]]}">{esc(b["place"])}</span>'
            f'<span class="bt">{rich(b["text"])}{cert}</span></div>')


def page():
    leads = S.DRAWN[:3]
    smalls = S.DRAWN[3:]
    n_total = len(S.DRAWN) + len(S.BRIEFS)
    conts = sorted({s["cont"] for s in S.DRAWN + S.BRIEFS} - {"global"})
    pins = [(s["n"], s["pin"][0], s["pin"][1], s["cont"]) for s in S.DRAWN if s.get("pin")]
    mapsvg = worldmap.map_svg(pins, S.MAP_W, S.MAP_H, MAP_COLORS)
    ncol = getattr(S, "BRIEF_COLS", 2)
    per = (len(S.BRIEFS) + ncol - 1) // ncol
    cols = "".join(f'<div class="col">{"".join(brief_line(b) for b in S.BRIEFS[i * per:(i + 1) * per])}</div>' for i in range(ncol))
    show_map = getattr(S, "SHOW_MAP", True)
    nums = "".join(f'<div class="num"><div class="nv" style="color:{c}">{esc(v)}<sup>{k}</sup></div><div class="nc">{esc(cap)}</div></div>'
                   for v, cap, c, k in S.NUMBERS)
    clock = "".join(f'<div class="tk"><b>{t}</b>{esc(e)}</div>' for t, e in S.TIMELINE)
    mapbox = (f'<div class="mapbox"><div class="boxh">WHERE IT HAPPENED <span>PIN = STORY NUMBER</span></div>{mapsvg}'
              f'<div class="mapkey">{"".join(f"<span><i style=\'background:{CONT[c]}\'></i>{n}</span>" for c, n in S.MAPKEY)}</div></div>')
    legend = " ".join(f'{badge(k)} <span class="lg">{esc(t)}</span>' for k, t in S.LEGEND)
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: 1024px; height: 1024px; overflow: hidden; background: {PAPER}; }}
body {{ font-family: "Avenir Next", "Helvetica Neue", sans-serif; color: {INK}; -webkit-font-smoothing: antialiased; }}
b {{ font-weight: 700; }}
.mast {{ background: {INK}; color: #fff; height: 108px; padding: 8px 16px 0 16px; position: relative; border-bottom: 4px solid {RED}; }}
.mast .k {{ font: 700 13px/1 "Avenir Next Condensed", sans-serif; letter-spacing: 1.2px; color: {GOLD}; }}
.mast .t {{ font: 700 50px/1.02 ui-serif, "New York", Georgia, serif; letter-spacing: -0.5px; margin-top: 3px; }}
.mast .s {{ font: 600 14.4px/1 "Avenir Next Condensed", sans-serif; color: #e7ecf5; margin-top: 6px; white-space: nowrap; }}
.mast .s b {{ color: #ff8a8a; font-weight: 700; }}
.mast .r {{ position: absolute; right: 16px; top: 9px; text-align: right; }}
.mast .r .big {{ font: 700 36px/1 ui-serif, Georgia, serif; }}
.mast .r .sm {{ font: 600 11.5px/1.35 "Avenir Next Condensed", sans-serif; color: {GOLD}; letter-spacing: 0.6px; margin-top: 4px; }}
.wrap {{ padding: 7px 10px 0 10px; }}
.nums {{ display: flex; height: 50px; background: {CARD}; border: 1px solid #d9cfbd; }}
.nums .lab {{ width: 86px; background: {RED}; color: #fff; font: 700 12px/1.15 "Avenir Next Condensed", sans-serif; letter-spacing: 0.8px; display: flex; align-items: center; padding: 0 9px; }}
.num {{ flex: 1; padding: 5px 7px 0 9px; border-left: 1px solid #e3dac9; }}
.nv {{ font: 700 20px/1 ui-serif, Georgia, serif; white-space: nowrap; }}
.nv sup {{ font: 700 10px/1 "Avenir Next", sans-serif; color: #6b7280; margin-left: 2px; vertical-align: 7px; }}
.nc {{ font: 500 10.6px/1.15 "Avenir Next Condensed", sans-serif; color: #4a5468; margin-top: 3px; }}
.row {{ display: flex; gap: 7px; margin-top: 7px; }}
.clock {{ display: flex; height: 24px; margin-top: 5px; background: {CARD}; border: 1px solid #d9cfbd; align-items: center; }}
.clock .lab {{ width: 116px; height: 100%; background: {INK}; color: {GOLD}; font: 700 10.8px/24px "Avenir Next Condensed", sans-serif; letter-spacing: 0.6px; padding: 0 7px; flex: none; white-space: nowrap; }}
.tk {{ flex: 1; font: 500 11.2px/1 "Avenir Next Condensed", sans-serif; color: #2b3447; white-space: nowrap; padding: 0 0 0 9px; border-left: 1px solid #e3dac9; overflow: hidden; }}
.tk b {{ color: {RED}; margin-right: 3px; }}
.card {{ background: {CARD}; border: 1px solid #d9cfbd; flex: 1; display: flex; flex-direction: column; overflow: hidden; }}
.pic {{ position: relative; overflow: hidden; border-bottom: 1px solid #d9cfbd; }}
.pic svg {{ display: block; }}
.pnum {{ position: absolute; left: 5px; top: 5px; width: 21px; height: 21px; border-radius: 50%; color: #fff; font: 700 12px/21px "Avenir Next", sans-serif; text-align: center; border: 1.5px solid #fff; }}
.ptag {{ position: absolute; right: 0; top: 0; background: {INK}; color: #fff; font: 700 11.5px/1 "Avenir Next Condensed", sans-serif; letter-spacing: 0.6px; padding: 4px 6px 3px; }}
.small .pnum {{ width: 18px; height: 18px; font-size: 10.5px; line-height: 18px; left: 3px; top: 3px; }}
.small .ptag {{ font-size: 10.5px; padding: 3px 5px 2px; }}
.body {{ padding: 5px 9px 5px 9px; display: flex; flex-direction: column; flex: 1; }}
.kick {{ font: 700 10.5px/1 "Avenir Next Condensed", sans-serif; letter-spacing: 0.9px; text-transform: uppercase; }}
.lead .hl {{ font: 700 20px/1.12 ui-serif, Georgia, serif; margin-top: 4px; max-height: 45px; overflow: hidden; }}
.lead .dt {{ font: 400 12.2px/1.3 "Avenir Next", sans-serif; color: #2b3447; margin-top: 4px; max-height: 48px; overflow: hidden; }}
.why {{ font: 400 11.4px/1.28 "Avenir Next", sans-serif; color: #2b3447; margin-top: 4px; max-height: 30px; overflow: hidden; }}
.why b {{ color: {RED}; font: 700 10.5px "Avenir Next Condensed", sans-serif; letter-spacing: 0.6px; margin-right: 3px; }}
.foot {{ margin-top: auto; display: flex; justify-content: space-between; align-items: center; padding-top: 3px; }}
.src {{ font: 500 10.4px/1 "Avenir Next Condensed", sans-serif; color: #5a6376; white-space: nowrap; overflow: hidden; }}
.cert {{ color: #fff; font: 700 9.6px/1 "Avenir Next Condensed", sans-serif; letter-spacing: 0.6px; padding: 3px 4px 2px; border-radius: 2px; white-space: nowrap; }}
.small .body {{ padding: 4px 6px 4px 7px; }}
.small .kick {{ font-size: 9.8px; letter-spacing: 0.5px; }}
.small .hl {{ font: 700 14.2px/1.1 ui-serif, Georgia, serif; margin-top: 3px; max-height: 32px; overflow: hidden; }}
.small .dt {{ font: 500 11.2px/1.18 "Avenir Next Condensed", "Avenir Next", sans-serif; color: #2b3447; margin-top: 3px; max-height: 26px; overflow: hidden; }}
.small .src {{ font-size: 9.4px; }}
.small .cert {{ font-size: 8.8px; padding: 2px 3px 1px; }}
.bottom {{ display: flex; gap: 7px; margin-top: 7px; }}
.mapbox {{ width: 318px; background: {CARD}; border: 1px solid #d9cfbd; padding: 5px 7px 4px; }}
.boxh {{ font: 700 11.5px/1 "Avenir Next Condensed", sans-serif; letter-spacing: 1px; display: flex; justify-content: space-between; margin-bottom: 4px; }}
.boxh span {{ color: {RED}; }}
.mapbox svg {{ display: block; }}
.mapkey {{ font: 500 9.8px/1 "Avenir Next Condensed", sans-serif; color: #4a5468; margin-top: 4px; display: flex; gap: 7px; }}
.mapkey i {{ display: inline-block; width: 8px; height: 8px; border-radius: 50%; margin-right: 2px; vertical-align: -0.5px; }}
.also {{ flex: 1; background: {CARD}; color: {INK}; border: 1px solid #d9cfbd; border-top: 3px solid {INK}; padding: 5px 10px 4px; }}
.also .boxh {{ color: {INK}; }}
.also .boxh span {{ color: #5a6376; font-weight: 500; }}
.cols {{ display: flex; gap: 12px; }}
.col {{ flex: 1; min-width: 0; }}
.bl {{ display: flex; font: 500 13.4px/1.18 "Avenir Next Condensed", sans-serif; white-space: nowrap; overflow: hidden; margin-bottom: 1.4px; }}
.bn {{ width: 20px; flex: none; color: {RED}; font-weight: 700; }}
.bp {{ flex: none; font-weight: 700; margin-right: 5px; filter: brightness(0.8); }}
.bt {{ overflow: hidden; text-overflow: clip; color: #1c2536; }}
.bt b {{ color: {INK}; }}
.bc {{ font-size: 10px; font-weight: 700; letter-spacing: 0.5px; }}
.check {{ margin-top: 7px; background: #fbeceb; border: 1px solid #e7b9b6; padding: 4px 9px 3px; font: 500 11.2px/1.25 "Avenir Next Condensed", sans-serif; color: #3b2a2a; }}
.check b {{ color: {RED}; letter-spacing: 0.6px; margin-right: 4px; }}
.legend {{ margin-top: 5px; font: 500 10.5px/1 "Avenir Next Condensed", sans-serif; color: #4a5468; display: flex; align-items: center; gap: 5px; }}
.legend .lg {{ margin-right: 8px; }}
.legend .right {{ margin-left: auto; font-style: italic; }}
</style></head><body>
<div class="mast">
  <div class="k">{esc(S.KICKER)}</div>
  <div class="t">{esc(S.DATE_TITLE)}</div>
  <div class="s">{S.SUBLINE}</div>
  <div class="r"><div class="big">{n_total} stories</div><div class="sm">{esc(S.RIGHT1)}<br>{esc(S.RIGHT2.format(conts=len(conts), drawn=len(S.DRAWN)))}</div></div>
</div>
<div class="wrap">
  <div class="nums"><div class="lab">{S.NUM_LABEL}</div>{nums}</div>
  <div class="clock fit"><div class="lab">HOUR BY HOUR, UTC</div>{clock}</div>
  <div class="row" style="height:{getattr(S, 'LEAD_ROW', 262)}px">{''.join(lead_card(s) for s in leads)}</div>
  <div class="row" style="height:{getattr(S, 'SMALL_ROW', 146)}px">{''.join(small_card(s) for s in smalls[:6])}</div>
  <div class="row" style="height:{getattr(S, 'SMALL_ROW', 146)}px">{''.join(small_card(s) for s in smalls[6:12])}</div>
  <div class="bottom" style="height:{S.BOTTOM_H}px">
    {mapbox if show_map else ""}
    <div class="also"><div class="boxh">ALSO ON FRIDAY 4 DECEMBER <span>stories {len(S.DRAWN) + 1}–{n_total}</span></div>
      <div class="cols">{cols}</div></div>
  </div>
  <div class="check fit"><b>DATE CHECK</b>{rich(S.DATE_CHECK)}</div>
  <div class="legend">{legend}<span class="right">{esc(S.FOOTNOTE)}</span></div>
</div>
<script>
const bad = [];
document.querySelectorAll('.fit, .bl, .tk, .nc').forEach((el, i) => {{
  if (el.scrollHeight > el.clientHeight + 1 || el.scrollWidth > el.clientWidth + 1)
    bad.push((el.className + ': ' + el.textContent.trim().slice(0, 70)));
}});
const ov = document.body.scrollHeight > 1024 ? ['PAGE taller than 1024: ' + document.body.scrollHeight] : [];
const last = document.querySelector('.legend').getBoundingClientRect().bottom;
const pre = document.createElement('pre'); pre.id = 'overflow'; pre.style.display = 'none';
pre.textContent = JSON.stringify({{bad: bad.concat(ov), legendBottom: last}});
document.body.appendChild(pre);
</script>
</body></html>"""


def main():
    out_html = os.path.join(HERE, ".cache", "page.html")
    os.makedirs(os.path.dirname(out_html), exist_ok=True)
    with open(out_html, "w") as f:
        f.write(page())
    url = "file://" + out_html
    png = os.path.join(HERE, "page.png")
    flags = ["--headless=new", "--hide-scrollbars", "--force-device-scale-factor=1",
             "--window-size=1024,1024", "--virtual-time-budget=3000", "--disable-gpu"]
    subprocess.run([CHROME, *flags, f"--screenshot={png}", url], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if "--check" in sys.argv:
        dom = subprocess.run([CHROME, *flags, "--dump-dom", url], check=True,
                             capture_output=True, text=True).stdout
        m = re.search(r'<pre id="overflow"[^>]*>(.*?)</pre>', dom, re.S)
        print(html.unescape(m.group(1)) if m else "no overflow report")
    print("wrote", png, os.path.getsize(png), "bytes")


if __name__ == "__main__":
    main()
