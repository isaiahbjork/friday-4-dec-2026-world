"""Flat SVG drawings for the page's numbered stories.

draw(key, w, h) returns the inner SVG of one picture drawn in a w x h box. Leads are drawn
at 330 x 116, the small cards at 160 x 54; every scene scales its parts from w and h so a
scene can be used at either size. Labels inside pictures are few and large, so they stay
legible when the page is seen at about 300 pixels across."""

FONT = 'font-family="Avenir Next Condensed, Avenir Next, sans-serif"'


def t(x, y, s, size, fill="#fff", weight=700, anchor="start", extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size:.1f}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}" {FONT} {extra}>{s}</text>')


def grad(id_, top, bottom, vertical=True):
    x2, y2 = ("0", "1") if vertical else ("1", "0")
    return (f'<defs><linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">'
            f'<stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient></defs>')


def sky(w, h, top, bottom, gid):
    return grad(gid, top, bottom) + f'<rect width="{w}" height="{h}" fill="url(#{gid})"/>'


# ---------------------------------------------------------------- scenes


def hormuz(w, h):
    """US F-16 down near the Strait of Hormuz; pilot picked up by an uncrewed boat."""
    g = sky(w, h, "#f7b267", "#f4845f", "hz")
    sea_y = h * 0.62
    s = [g,
         f'<circle cx="{w*0.80:.1f}" cy="{h*0.50:.1f}" r="{h*0.16:.1f}" fill="#ffe8a3"/>',
         # coasts: Iran top-left, Oman right
         f'<path d="M0,{sea_y-h*0.10:.1f} Q{w*0.25:.1f},{sea_y-h*0.22:.1f} {w*0.45:.1f},{sea_y-h*0.06:.1f} L{w*0.45:.1f},{sea_y:.1f} L0,{sea_y:.1f}Z" fill="#9c6b4e"/>',
         f'<path d="M{w*0.70:.1f},{sea_y:.1f} Q{w*0.85:.1f},{sea_y-h*0.12:.1f} {w:.1f},{sea_y-h*0.08:.1f} L{w:.1f},{sea_y:.1f}Z" fill="#8a5d43"/>',
         f'<rect y="{sea_y:.1f}" width="{w}" height="{h-sea_y:.1f}" fill="#2f6f9f"/>',
         f'<path d="M0,{sea_y+h*0.08:.1f} Q{w*0.25:.1f},{sea_y+h*0.05:.1f} {w*0.5:.1f},{sea_y+h*0.08:.1f} T{w:.1f},{sea_y+h*0.08:.1f}" stroke="#5d98c4" stroke-width="1.2" fill="none"/>',
         ]
    # falling jet with smoke trail
    jx, jy = w * 0.60, h * 0.30
    sc = h / 116
    s.append(f'<path d="M{w*0.30:.1f},{h*0.10:.1f} Q{w*0.48:.1f},{h*0.12:.1f} {jx-8*sc:.1f},{jy-2*sc:.1f}" stroke="#5b5b66" stroke-width="{5*sc:.1f}" fill="none" stroke-linecap="round" opacity="0.55"/>')
    s.append(f'<g transform="translate({jx:.1f},{jy:.1f}) rotate(28) scale({sc:.2f})">'
             '<path d="M-26,0 L22,-3 L30,0 L22,3 Z" fill="#3b4252"/>'
             '<path d="M-4,-1 L-14,-16 L-8,-16 L8,-1 Z" fill="#3b4252"/>'
             '<path d="M-4,1 L-14,16 L-8,16 L8,1 Z" fill="#3b4252"/>'
             '<path d="M-24,-1 L-30,-9 L-26,-9 L-18,-1 Z" fill="#3b4252"/>'
             '<circle cx="-27" cy="0" r="3.2" fill="#ff9a3c"/></g>')
    # parachute
    px, py = w * 0.33, h * 0.30
    s.append(f'<g transform="translate({px:.1f},{py:.1f}) scale({sc:.2f})">'
             '<path d="M-13,0 A13,11 0 0 1 13,0 Z" fill="#fff" stroke="#d8d8d8"/>'
             '<path d="M-13,0 L0,18 M13,0 L0,18 M-4,0 L0,18 M4,0 L0,18" stroke="#fff" stroke-width="0.8"/>'
             '<circle cx="0" cy="20" r="2.4" fill="#2b2b2b"/><rect x="-1.6" y="21.5" width="3.2" height="5" fill="#2b2b2b"/></g>')
    # uncrewed boat with V wake
    bx, by = w * 0.30, sea_y + h * 0.20
    s.append(f'<g transform="translate({bx:.1f},{by:.1f}) scale({sc:.2f})">'
             '<path d="M-60,6 L-18,0 M-60,-2 L-18,0" stroke="#cfe3f1" stroke-width="1.4"/>'
             '<path d="M-18,-4 L22,-4 L16,5 L-14,5 Z" fill="#e9ecef"/><rect x="-6" y="-10" width="12" height="6" fill="#adb5bd"/>'
             '<line x1="0" y1="-10" x2="0" y2="-16" stroke="#495057" stroke-width="1.2"/></g>')
    if w > 200:
        s.append(t(w*0.04, sea_y-h*0.15, "IRAN", 10.5, "#fff3e6", 700))
        s.append(t(w*0.96, sea_y-h*0.12, "OMAN", 10.5, "#fff3e6", 700, "end"))
        s.append(t(w*0.97, sea_y + h*0.13, "STRAIT OF HORMUZ", 10.5, "#d8ebf7", 700, "end", 'letter-spacing="1"'))
        s.append(t(bx + 26*sc, by + 4*sc, "drone boat picks up pilot", 10.5, "#ffffff", 700))
    return "".join(s)


def kyiv(w, h):
    """Kyiv's day of mourning: flag at half-mast, a row of candles."""
    s = [sky(w, h, "#1e2a4a", "#3a4a72", "kv")]
    # skyline silhouette with a domed church
    base = h * 0.78
    sil = (f'M0,{base:.1f} L0,{h*0.55:.1f} L{w*0.08:.1f},{h*0.55:.1f} L{w*0.08:.1f},{h*0.45:.1f} L{w*0.15:.1f},{h*0.45:.1f} '
           f'L{w*0.15:.1f},{h*0.58:.1f} L{w*0.22:.1f},{h*0.58:.1f} L{w*0.22:.1f},{h*0.50:.1f} L{w*0.30:.1f},{h*0.50:.1f} '
           f'L{w*0.30:.1f},{h*0.62:.1f} L{w*0.62:.1f},{h*0.62:.1f} L{w*0.62:.1f},{h*0.48:.1f} L{w*0.70:.1f},{h*0.48:.1f} '
           f'L{w*0.70:.1f},{h*0.40:.1f} L{w*0.78:.1f},{h*0.40:.1f} L{w*0.78:.1f},{h*0.56:.1f} L{w:.1f},{h*0.56:.1f} L{w:.1f},{base:.1f}Z')
    s.append(f'<path d="{sil}" fill="#141d36"/>')
    cx = w * 0.46
    s.append(f'<rect x="{cx-w*0.05:.1f}" y="{h*0.42:.1f}" width="{w*0.10:.1f}" height="{h*0.22:.1f}" fill="#141d36"/>')
    s.append(f'<ellipse cx="{cx:.1f}" cy="{h*0.42:.1f}" rx="{w*0.04:.1f}" ry="{h*0.08:.1f}" fill="#c9a227"/>')
    s.append(f'<line x1="{cx:.1f}" y1="{h*0.34:.1f}" x2="{cx:.1f}" y2="{h*0.26:.1f}" stroke="#c9a227" stroke-width="1.5"/>')
    # flagpole with Ukrainian flag at half-mast
    fx = w * 0.13
    s.append(f'<line x1="{fx:.1f}" y1="{h*0.06:.1f}" x2="{fx:.1f}" y2="{base:.1f}" stroke="#d9d9d9" stroke-width="{max(1.5, w/220):.1f}"/>')
    fw, fh = w * 0.11, h * 0.15
    fy = h * 0.30
    s.append(f'<rect x="{fx:.1f}" y="{fy:.1f}" width="{fw:.1f}" height="{fh/2:.1f}" fill="#2f6fd6"/>')
    s.append(f'<rect x="{fx:.1f}" y="{fy+fh/2:.1f}" width="{fw:.1f}" height="{fh/2:.1f}" fill="#f7cf3b"/>')
    s.append(f'<path d="M{fx+fw:.1f},{fy:.1f} l0,{fh:.1f}" stroke="#141d36" stroke-width="0.6" opacity="0.4"/>')
    # ground and 13 candles
    s.append(f'<rect y="{base:.1f}" width="{w}" height="{h-base:.1f}" fill="#2a2f3f"/>')
    n = 13
    x0, x1 = w * 0.25, w * 0.97
    for i in range(n):
        x = x0 + (x1 - x0) * i / (n - 1)
        ch = h * (0.20 if i % 2 else 0.24)
        cw = max(2.6, w * 0.014)
        y = base + h * 0.04 - ch + h * 0.12
        s.append(f'<ellipse cx="{x:.1f}" cy="{y-h*0.05:.1f}" rx="{cw*1.6:.1f}" ry="{h*0.09:.1f}" fill="#ffc94d" opacity="0.18"/>')
        s.append(f'<rect x="{x-cw/2:.1f}" y="{y:.1f}" width="{cw:.1f}" height="{ch:.1f}" fill="#f4ecdc" rx="0.8"/>')
        s.append(f'<path d="M{x:.1f},{y-h*0.075:.1f} q{cw*0.6:.1f},{h*0.04:.1f} 0,{h*0.065:.1f} q{-cw*0.6:.1f},{-h*0.025:.1f} 0,{-h*0.065:.1f}Z" fill="#ffb22e"/>')
    if w > 200:
        s.append(t(fx + fw + 4, fy + fh * 0.62, "HALF-MAST", 10.5, "#dfe6f5", 700, "start", 'letter-spacing="1"'))
        s.append(t(w*0.97, h*0.40, "13 candles · 13 lives", 11.5, "#ffd77a", 700, "end"))
    return "".join(s)


def papua(w, h):
    """Unrest in Indonesia's Papua: highland town, smoke from burning buildings."""
    s = [sky(w, h, "#9fb8c9", "#e3d6c3", "pp")]
    s.append(f'<path d="M0,{h*0.55:.1f} L{w*0.18:.1f},{h*0.22:.1f} L{w*0.36:.1f},{h*0.52:.1f} L{w*0.55:.1f},{h*0.18:.1f} L{w*0.78:.1f},{h*0.50:.1f} L{w*0.92:.1f},{h*0.30:.1f} L{w:.1f},{h*0.42:.1f} L{w:.1f},{h:.1f} L0,{h:.1f}Z" fill="#4e7a5a"/>')
    s.append(f'<path d="M0,{h*0.70:.1f} Q{w*0.5:.1f},{h*0.58:.1f} {w:.1f},{h*0.68:.1f} L{w:.1f},{h:.1f} L0,{h:.1f}Z" fill="#6b9a5b"/>')
    s.append(f'<rect y="{h*0.86:.1f}" width="{w}" height="{h*0.14:.1f}" fill="#a68a64"/>')
    # houses, two burning
    for i, (fx, burn) in enumerate([(0.10, False), (0.27, True), (0.46, False), (0.63, True), (0.82, False)]):
        x = w * fx
        hw, hh = w * 0.10, h * 0.16
        y = h * 0.86 - hh
        s.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{hw:.1f}" height="{hh:.1f}" fill="{"#5c4033" if burn else "#c9a27a"}"/>')
        s.append(f'<path d="M{x-hw*0.12:.1f},{y:.1f} L{x+hw/2:.1f},{y-hh*0.75:.1f} L{x+hw*1.12:.1f},{y:.1f}Z" fill="{"#3a2a22" if burn else "#8b4a3a"}"/>')
        if burn:
            s.append(f'<path d="M{x+hw*0.2:.1f},{y:.1f} q{hw*0.15:.1f},{-hh*0.9:.1f} {hw*0.3:.1f},{-hh*0.2:.1f} q{hw*0.1:.1f},{-hh*0.8:.1f} {hw*0.3:.1f},0 q{hw*0.15:.1f},{-hh*0.5:.1f} {hw*0.2:.1f},{hh*0.2:.1f}Z" fill="#ff7a1a"/>')
            s.append(f'<path d="M{x+hw*0.5:.1f},{y-hh*0.6:.1f} C{x+hw*0.1:.1f},{y-hh*2:.1f} {x+hw*1.2:.1f},{y-hh*2.4:.1f} {x+hw*0.7:.1f},{h*0.02:.1f}" stroke="#5a5a5a" stroke-width="{w*0.05:.1f}" fill="none" stroke-linecap="round" opacity="0.6"/>')
    if w > 200:
        s.append(f'<rect x="{w*0.03:.1f}" y="{h*0.74:.1f}" width="{w*0.30:.1f}" height="{h*0.15:.1f}" fill="#14213a" opacity="0.75"/>')
        s.append(t(w*0.05, h*0.855, "Jayapura · Paniai", 11, "#ffffff", 700))
    return "".join(s)


def jobs(w, h):
    """US November payrolls: monthly bar chart with a red bar below zero."""
    s = [f'<rect width="{w}" height="{h}" fill="#f2f5fa"/>']
    vals = [("JUL", 0.55), ("AUG", 0.35), ("SEP", 0.62), ("OCT", 0.40), ("NOV", -0.12)]
    zero = h * 0.70
    bw = w * 0.11
    for i, (m, v) in enumerate(vals):
        x = w * 0.14 + i * w * 0.155
        hh = v * h * 0.62
        col = "#c8202e" if v < 0 else "#3d6fb6"
        y = zero - hh if v > 0 else zero
        s.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{abs(hh):.1f}" fill="{col}"/>')
        if h > 80:
            s.append(t(x + bw/2, h*0.97, m, 10.5, "#4a5468", 700, "middle"))
    s.append(f'<line x1="{w*0.08:.1f}" y1="{zero:.1f}" x2="{w*0.96:.1f}" y2="{zero:.1f}" stroke="#14213a" stroke-width="1.2"/>')
    return "".join(s)


def selloff(w, h):
    """AI-stock sell-off: a falling price line on a dark trading screen."""
    s = [f'<rect width="{w}" height="{h}" fill="#151b2e"/>']
    for i in range(1, 4):
        s.append(f'<line x1="0" y1="{h*i/4:.1f}" x2="{w}" y2="{h*i/4:.1f}" stroke="#26304a" stroke-width="0.8"/>')
    pts = [(0.03, 0.22), (0.15, 0.28), (0.25, 0.20), (0.36, 0.30), (0.46, 0.34), (0.55, 0.30), (0.64, 0.50), (0.74, 0.56), (0.84, 0.72), (0.97, 0.84)]
    d = "M" + " L".join(f"{x*w:.1f},{y*h:.1f}" for x, y in pts)
    s.append(f'<path d="{d} L{w*0.97:.1f},{h:.1f} L{w*0.03:.1f},{h:.1f}Z" fill="#e5484d" opacity="0.18"/>')
    s.append(f'<path d="{d}" stroke="#ff5a5f" stroke-width="{max(1.8, h/40):.1f}" fill="none" stroke-linejoin="round"/>')
    pts2 = [(0.03, 0.40), (0.2, 0.42), (0.4, 0.46), (0.6, 0.52), (0.8, 0.60), (0.97, 0.64)]
    s.append(f'<path d="M' + " L".join(f"{x*w:.1f},{y*h:.1f}" for x, y in pts2) + f'" stroke="#f5a3a5" stroke-width="{max(1, h/70):.1f}" fill="none" stroke-dasharray="3 2"/>')
    return "".join(s)


def rbi(w, h):
    """Reserve Bank of India raises its repo rate: columned bank and a rising arrow."""
    s = [sky(w, h, "#fde6c8", "#f6c48f", "rb")]
    bx, bw, by = w * 0.08, w * 0.50, h * 0.30
    s.append(f'<path d="M{bx:.1f},{by:.1f} L{bx+bw/2:.1f},{by-h*0.18:.1f} L{bx+bw:.1f},{by:.1f}Z" fill="#9a5b2c"/>')
    s.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{h*0.07:.1f}" fill="#b5713d"/>')
    for i in range(5):
        x = bx + bw * (0.08 + i * 0.2)
        s.append(f'<rect x="{x:.1f}" y="{by+h*0.07:.1f}" width="{bw*0.07:.1f}" height="{h*0.42:.1f}" fill="#c98a52"/>')
    s.append(f'<rect x="{bx-w*0.02:.1f}" y="{by+h*0.49:.1f}" width="{bw+w*0.04:.1f}" height="{h*0.08:.1f}" fill="#9a5b2c"/>')
    s.append(f'<rect y="{h*0.87:.1f}" width="{w}" height="{h*0.13:.1f}" fill="#d9a066"/>')
    ax = w * 0.66
    s.append(f'<path d="M{ax:.1f},{h*0.78:.1f} L{w*0.78:.1f},{h*0.55:.1f} L{w*0.84:.1f},{h*0.62:.1f} L{w*0.94:.1f},{h*0.22:.1f}" stroke="#c8202e" stroke-width="{max(2.2, h/22):.1f}" fill="none" stroke-linejoin="round"/>')
    s.append(f'<path d="M{w*0.96:.1f},{h*0.12:.1f} L{w*0.96:.1f},{h*0.36:.1f} L{w*0.86:.1f},{h*0.26:.1f}Z" fill="#c8202e"/>')
    return "".join(s)


def oxygen(w, h):
    """Gaza hospitals short of oxygen and fuel: an oxygen cylinder with a near-empty gauge."""
    s = [f'<rect width="{w}" height="{h}" fill="#eef1f2"/>']
    s.append(f'<rect y="{h*0.80:.1f}" width="{w}" height="{h*0.2:.1f}" fill="#d5dadd"/>')
    # cylinder
    cx, cw = w * 0.20, w * 0.10
    s.append(f'<rect x="{cx:.1f}" y="{h*0.22:.1f}" width="{cw:.1f}" height="{h*0.62:.1f}" rx="{cw*0.45:.1f}" fill="#2f8f5b"/>')
    s.append(f'<rect x="{cx+cw*0.3:.1f}" y="{h*0.10:.1f}" width="{cw*0.4:.1f}" height="{h*0.14:.1f}" fill="#6b7177"/>')
    s.append(t(cx + cw/2, h*0.62, "O₂", max(8, h*0.18), "#fff", 700, "middle"))
    # gauge
    gx, gy, r = w * 0.56, h * 0.48, h * 0.30
    s.append(f'<circle cx="{gx:.1f}" cy="{gy:.1f}" r="{r:.1f}" fill="#fff" stroke="#3b4252" stroke-width="{max(1.2,h/45):.1f}"/>')
    s.append(f'<path d="M{gx-r*0.8:.1f},{gy+r*0.2:.1f} A{r*0.82:.1f},{r*0.82:.1f} 0 0 1 {gx-r*0.45:.1f},{gy-r*0.65:.1f}" stroke="#c8202e" stroke-width="{max(2,h/25):.1f}" fill="none"/>')
    s.append(f'<line x1="{gx:.1f}" y1="{gy:.1f}" x2="{gx-r*0.68:.1f}" y2="{gy+r*0.05:.1f}" stroke="#14213a" stroke-width="{max(1.4,h/40):.1f}" stroke-linecap="round"/>')
    s.append(f'<circle cx="{gx:.1f}" cy="{gy:.1f}" r="{r*0.1:.1f}" fill="#14213a"/>')
    # hospital cross
    hx = w * 0.84
    s.append(f'<rect x="{hx-w*0.08:.1f}" y="{h*0.20:.1f}" width="{w*0.16:.1f}" height="{h*0.60:.1f}" fill="#fff" stroke="#c9ced2"/>')
    s.append(f'<rect x="{hx-w*0.015:.1f}" y="{h*0.32:.1f}" width="{w*0.03:.1f}" height="{h*0.26:.1f}" fill="#c8202e"/>')
    s.append(f'<rect x="{hx-w*0.055:.1f}" y="{h*0.41:.1f}" width="{w*0.11:.1f}" height="{h*0.08:.1f}" fill="#c8202e"/>')
    return "".join(s)


def boat(w, h):
    """Migrant boat capsized at sea, a lifebuoy in the water."""
    s = [sky(w, h, "#9ab3c9", "#cfdbe6", "bt")]
    sea = h * 0.48
    s.append(f'<rect y="{sea:.1f}" width="{w}" height="{h-sea:.1f}" fill="#1f4e74"/>')
    for k in range(3):
        y = sea + h * (0.12 + k * 0.14)
        s.append(f'<path d="M0,{y:.1f} q{w*0.08:.1f},{-h*0.05:.1f} {w*0.16:.1f},0 t{w*0.16:.1f},0 t{w*0.16:.1f},0 t{w*0.16:.1f},0 t{w*0.16:.1f},0 t{w*0.16:.1f},0" stroke="#3f74a0" stroke-width="1.2" fill="none"/>')
    # overturned hull
    hx, hy = w * 0.40, sea + h * 0.06
    s.append(f'<path d="M{hx-w*0.20:.1f},{hy:.1f} Q{hx:.1f},{hy-h*0.26:.1f} {hx+w*0.20:.1f},{hy:.1f}Z" fill="#7a4a2a"/>')
    s.append(f'<path d="M{hx-w*0.16:.1f},{hy-h*0.05:.1f} Q{hx:.1f},{hy-h*0.20:.1f} {hx+w*0.16:.1f},{hy-h*0.05:.1f}" stroke="#a56b43" stroke-width="1" fill="none"/>')
    # lifebuoy
    lx, ly, r = w * 0.80, sea + h * 0.20, h * 0.12
    s.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="{r:.1f}" fill="none" stroke="#ff6b1a" stroke-width="{r*0.55:.1f}"/>')
    s.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="{r:.1f}" fill="none" stroke="#fff" stroke-width="{r*0.55:.1f}" stroke-dasharray="{r*0.5:.1f} {r*1.07:.1f}"/>')
    return "".join(s)


def gavel(w, h):
    """A court ruling: gavel striking, the old term crossed out for the new one."""
    s = [f'<rect width="{w}" height="{h}" fill="#f6efe4"/>']
    s.append(f'<rect x="{w*0.05:.1f}" y="{h*0.78:.1f}" width="{w*0.40:.1f}" height="{h*0.12:.1f}" rx="2" fill="#6b3f22"/>')
    s.append(f'<g transform="translate({w*0.25:.1f},{h*0.48:.1f}) rotate(-28)">'
             f'<rect x="{-w*0.02:.1f}" y="{-h*0.02:.1f}" width="{w*0.24:.1f}" height="{h*0.08:.1f}" rx="2" fill="#8a5a33"/>'
             f'<rect x="{-w*0.10:.1f}" y="{-h*0.17:.1f}" width="{w*0.09:.1f}" height="{h*0.38:.1f}" rx="3" fill="#6b3f22"/></g>')
    return "".join(s)


def gavel_terms(old, new):
    def f(w, h):
        base = gavel(w, h)
        fs = h * 0.42
        return (base + t(w*0.58, h*0.60, old, fs, "#9aa0a8", 700, "middle")
                + f'<line x1="{w*0.50:.1f}" y1="{h*0.48:.1f}" x2="{w*0.66:.1f}" y2="{h*0.36:.1f}" stroke="#c8202e" stroke-width="{max(1.6,h/30):.1f}"/>'
                + t(w*0.71, h*0.58, "→", fs*0.8, "#14213a", 700, "middle")
                + t(w*0.86, h*0.62, new, fs, "#c8202e", 700, "middle"))
    return f


def classified(w, h):
    """Classified papers stamped, behind bars."""
    s = [f'<rect width="{w}" height="{h}" fill="#e9e3d6"/>']
    s.append(f'<rect x="{w*0.16:.1f}" y="{h*0.14:.1f}" width="{w*0.50:.1f}" height="{h*0.76:.1f}" fill="#fffaf0" stroke="#cfc3a8" transform="rotate(-4 {w*0.4:.1f} {h*0.5:.1f})"/>')
    s.append(f'<rect x="{w*0.20:.1f}" y="{h*0.36:.1f}" width="{w*0.40:.1f}" height="{h*0.26:.1f}" fill="none" stroke="#c8202e" stroke-width="{max(1.2,h/35):.1f}" transform="rotate(-10 {w*0.4:.1f} {h*0.5:.1f})"/>')
    s.append(t(w*0.40, h*0.56, "CLASSIFIED", h*0.16, "#c8202e", 800, "middle", f'transform="rotate(-10 {w*0.4:.1f} {h*0.5:.1f})"'))
    for i in range(5):
        x = w * (0.72 + i * 0.06)
        s.append(f'<rect x="{x:.1f}" y="0" width="{w*0.018:.1f}" height="{h}" fill="#4b5563"/>')
    return "".join(s)


def train_strike(w, h):
    """General strike: a halted train under a strike banner."""
    s = [sky(w, h, "#dfe8ef", "#f3efe6", "ts")]
    s.append(f'<rect y="{h*0.82:.1f}" width="{w}" height="{h*0.18:.1f}" fill="#8b8b8b"/>')
    s.append(f'<line x1="0" y1="{h*0.84:.1f}" x2="{w}" y2="{h*0.84:.1f}" stroke="#555" stroke-width="1.4"/>')
    s.append(f'<rect x="{w*0.06:.1f}" y="{h*0.42:.1f}" width="{w*0.70:.1f}" height="{h*0.38:.1f}" rx="{h*0.06:.1f}" fill="#d22e2e"/>')
    s.append(f'<path d="M{w*0.76:.1f},{h*0.42:.1f} Q{w*0.90:.1f},{h*0.46:.1f} {w*0.92:.1f},{h*0.80:.1f} L{w*0.76:.1f},{h*0.80:.1f}Z" fill="#b51f1f"/>')
    for i in range(5):
        s.append(f'<rect x="{w*(0.10+i*0.13):.1f}" y="{h*0.50:.1f}" width="{w*0.09:.1f}" height="{h*0.12:.1f}" fill="#e8f1f8"/>')
    s.append(f'<rect x="{w*0.06:.1f}" y="{h*0.68:.1f}" width="{w*0.86:.1f}" height="{h*0.03:.1f}" fill="#fff"/>')
    s.append(f'<rect x="{w*0.30:.1f}" y="{h*0.06:.1f}" width="{w*0.40:.1f}" height="{h*0.24:.1f}" fill="#14213a"/>')
    s.append(t(w*0.50, h*0.245, "SCIOPERO", h*0.18, "#fff", 800, "middle"))
    return "".join(s)


def heat(w, h):
    """Sydney heatwave: blazing sun over the Opera House, a thermometer."""
    s = [sky(w, h, "#ffb347", "#ffe29a", "ht")]
    s.append(f'<circle cx="{w*0.22:.1f}" cy="{h*0.36:.1f}" r="{h*0.22:.1f}" fill="#fff3b0"/>')
    s.append(f'<circle cx="{w*0.22:.1f}" cy="{h*0.36:.1f}" r="{h*0.30:.1f}" fill="#fff3b0" opacity="0.35"/>')
    s.append(f'<rect y="{h*0.80:.1f}" width="{w}" height="{h*0.2:.1f}" fill="#2f7fb0"/>')
    # opera house sails
    ox = w * 0.46
    for i, (dx, hh) in enumerate([(0, 0.40), (0.07, 0.48), (0.14, 0.36), (0.21, 0.30)]):
        x = ox + w * dx
        s.append(f'<path d="M{x:.1f},{h*0.80:.1f} Q{x+w*0.02:.1f},{h*(0.80-hh):.1f} {x+w*0.09:.1f},{h*(0.80-hh*0.95):.1f} Q{x+w*0.06:.1f},{h*0.70:.1f} {x+w*0.08:.1f},{h*0.80:.1f}Z" fill="#fbfbf7" stroke="#d8d2c4" stroke-width="0.6"/>')
    s.append(f'<rect x="{ox-w*0.02:.1f}" y="{h*0.78:.1f}" width="{w*0.34:.1f}" height="{h*0.04:.1f}" fill="#c9b79c"/>')
    # thermometer
    tx = w * 0.90
    s.append(f'<rect x="{tx-w*0.018:.1f}" y="{h*0.10:.1f}" width="{w*0.036:.1f}" height="{h*0.62:.1f}" rx="{w*0.018:.1f}" fill="#fff" stroke="#8a3b12" stroke-width="0.8"/>')
    s.append(f'<rect x="{tx-w*0.009:.1f}" y="{h*0.18:.1f}" width="{w*0.018:.1f}" height="{h*0.56:.1f}" fill="#d62828"/>')
    s.append(f'<circle cx="{tx:.1f}" cy="{h*0.76:.1f}" r="{w*0.035:.1f}" fill="#d62828"/>')
    return "".join(s)


def volcano(w, h):
    """Shiveluch erupting: a tall ash column."""
    s = [sky(w, h, "#a9c3d6", "#e5e9ec", "vc")]
    s.append(f'<path d="M{w*0.10:.1f},{h:.1f} L{w*0.42:.1f},{h*0.50:.1f} L{w*0.52:.1f},{h*0.52:.1f} L{w*0.86:.1f},{h:.1f}Z" fill="#5b4b43"/>')
    s.append(f'<path d="M{w*0.37:.1f},{h*0.58:.1f} L{w*0.42:.1f},{h*0.50:.1f} L{w*0.52:.1f},{h*0.52:.1f} L{w*0.58:.1f},{h*0.60:.1f} L{w*0.50:.1f},{h*0.57:.1f} L{w*0.45:.1f},{h*0.61:.1f}Z" fill="#f4f4f4"/>')
    for cx, cy, r in [(0.47, 0.40, 0.10), (0.44, 0.28, 0.12), (0.52, 0.20, 0.13), (0.60, 0.12, 0.14), (0.70, 0.10, 0.12), (0.40, 0.14, 0.11)]:
        s.append(f'<circle cx="{w*cx:.1f}" cy="{h*cy:.1f}" r="{h*r*1.4:.1f}" fill="#6e6a6a" opacity="0.85"/>')
    s.append(f'<line x1="{w*0.88:.1f}" y1="{h*0.10:.1f}" x2="{w*0.88:.1f}" y2="{h*0.90:.1f}" stroke="#14213a" stroke-width="1"/>')
    s.append(f'<line x1="{w*0.86:.1f}" y1="{h*0.10:.1f}" x2="{w*0.90:.1f}" y2="{h*0.10:.1f}" stroke="#14213a" stroke-width="1"/>')
    return "".join(s)


def leaflets(w, h):
    """A light plane scattering leaflets over Havana's seafront."""
    s = [sky(w, h, "#7fc3e8", "#cbe8f6", "lf")]
    s.append(f'<rect y="{h*0.86:.1f}" width="{w}" height="{h*0.14:.1f}" fill="#2a8fbf"/>')
    for i, (x, hh, c) in enumerate([(0.02, 0.22, "#f2c6a0"), (0.12, 0.30, "#9fd3c7"), (0.22, 0.18, "#f7e3a1"), (0.30, 0.34, "#f4b6b6"),
                                    (0.40, 0.24, "#c8d6f0"), (0.50, 0.40, "#efe0c8"), (0.60, 0.20, "#b8e0b0"), (0.70, 0.28, "#f2c6a0"), (0.82, 0.22, "#e9d1f0")]):
        s.append(f'<rect x="{w*x:.1f}" y="{h*(0.86-hh):.1f}" width="{w*0.095:.1f}" height="{h*hh:.1f}" fill="{c}"/>')
    sc = h / 54
    px, py = w * 0.70, h * 0.22
    s.append(f'<g transform="translate({px:.1f},{py:.1f}) scale({sc:.2f})"><path d="M-14,0 L12,-2 L16,0 L12,2 Z" fill="#c8202e"/>'
             '<path d="M-2,-1 L-6,-9 L-2,-9 L4,-1Z" fill="#a01a25"/><path d="M-2,1 L-6,9 L-2,9 L4,1Z" fill="#a01a25"/>'
             '<path d="M-13,-1 L-16,-6 L-13,-6 L-10,-1Z" fill="#a01a25"/></g>')
    import random
    rnd = random.Random(4)
    for i in range(16):
        x = w * (0.30 + rnd.random() * 0.40)
        y = h * (0.30 + rnd.random() * 0.40)
        a = rnd.randint(-40, 40)
        s.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w*0.025:.1f}" height="{h*0.07:.1f}" fill="#fff" stroke="#8aa" stroke-width="0.4" transform="rotate({a} {x:.1f} {y:.1f})"/>')
    return "".join(s)


def nuclear(w, h):
    """An accident at a guarded research site, the radiation sign, no leak."""
    s = [sky(w, h, "#cfd6dd", "#eef0f2", "nc")]
    s.append(f'<rect y="{h*0.78:.1f}" width="{w}" height="{h*0.22:.1f}" fill="#9aa39a"/>')
    s.append(f'<rect x="{w*0.08:.1f}" y="{h*0.40:.1f}" width="{w*0.44:.1f}" height="{h*0.38:.1f}" fill="#7b8794"/>')
    s.append(f'<rect x="{w*0.40:.1f}" y="{h*0.20:.1f}" width="{w*0.06:.1f}" height="{h*0.22:.1f}" fill="#6b7682"/>')
    s.append(f'<circle cx="{w*0.43:.1f}" cy="{h*0.12:.1f}" r="{h*0.09:.1f}" fill="#8c8c8c" opacity="0.6"/>')
    for i in range(4):
        s.append(f'<rect x="{w*(0.12+i*0.09):.1f}" y="{h*0.50:.1f}" width="{w*0.05:.1f}" height="{h*0.10:.1f}" fill="#c8d0d8"/>')
    # fence
    for i in range(18):
        x = w * (0.02 + i * 0.055)
        s.append(f'<line x1="{x:.1f}" y1="{h*0.70:.1f}" x2="{x:.1f}" y2="{h*0.86:.1f}" stroke="#3b4252" stroke-width="0.8"/>')
    s.append(f'<line x1="0" y1="{h*0.72:.1f}" x2="{w}" y2="{h*0.72:.1f}" stroke="#3b4252" stroke-width="0.8"/>')
    # trefoil sign
    cx, cy, r = w * 0.78, h * 0.42, h * 0.26
    s.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="#ffd43b" stroke="#14213a" stroke-width="1.2"/>')
    import math
    for k in range(3):
        a0 = math.radians(-90 + k * 120 - 30)
        a1 = math.radians(-90 + k * 120 + 30)
        r0, r1 = r * 0.22, r * 0.85
        s.append(f'<path d="M{cx+r0*math.cos(a0):.1f},{cy+r0*math.sin(a0):.1f} L{cx+r1*math.cos(a0):.1f},{cy+r1*math.sin(a0):.1f} '
                 f'A{r1:.1f},{r1:.1f} 0 0 1 {cx+r1*math.cos(a1):.1f},{cy+r1*math.sin(a1):.1f} L{cx+r0*math.cos(a1):.1f},{cy+r0*math.sin(a1):.1f}Z" fill="#14213a"/>')
    s.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r*0.14:.1f}" fill="#14213a"/>')
    return "".join(s)


def bitcoin(w, h):
    """Bitcoin breaks below a dashed $50,000 line."""
    s = [f'<rect width="{w}" height="{h}" fill="#1b1a2e"/>']
    ly = h * 0.30
    s.append(f'<line x1="0" y1="{ly:.1f}" x2="{w}" y2="{ly:.1f}" stroke="#f2c94c" stroke-width="1.2" stroke-dasharray="4 3"/>')
    s.append(t(w*0.17, ly - h*0.06, "$50,000", h*0.20, "#f2c94c", 700))
    pts = [(0.02, 0.14), (0.12, 0.20), (0.22, 0.16), (0.32, 0.24), (0.42, 0.22), (0.50, 0.36), (0.58, 0.50), (0.66, 0.62)]
    s.append(f'<path d="M' + " L".join(f"{x*w:.1f},{y*h:.1f}" for x, y in pts) + f'" stroke="#ff5a5f" stroke-width="{max(1.6,h/30):.1f}" fill="none" stroke-linejoin="round"/>')
    cx, cy, r = w * 0.80, h * 0.62, h * 0.30
    s.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="#f7931a" stroke="#c46f0a" stroke-width="{max(1,h/40):.1f}"/>')
    s.append(t(cx, cy + r * 0.38, "₿", r * 1.15, "#fff", 700, "middle", f'transform="rotate(14 {cx:.1f} {cy:.1f})"'))
    s.append(f'<path d="M{cx-r*1.55:.1f},{cy-r*1.1:.1f} l{r*0.45:.1f},{r*0.45:.1f} M{cx-r*1.75:.1f},{cy-r*0.6:.1f} l{r*0.45:.1f},{r*0.45:.1f}" stroke="#9aa0c8" stroke-width="1" />')
    return "".join(s)


def tunnel(w, h):
    """A lorry burning inside a road tunnel, smoke pouring from the portal."""
    s = [sky(w, h, "#5d6b7a", "#9aa7b3", "tn")]
    s.append(f'<path d="M0,{h:.1f} L0,{h*0.20:.1f} Q{w*0.25:.1f},{h*0.02:.1f} {w*0.55:.1f},{h*0.10:.1f} Q{w*0.85:.1f},{h*0.05:.1f} {w:.1f},{h*0.22:.1f} L{w:.1f},{h:.1f}Z" fill="#4f6b4a"/>')
    # portal
    px, pw, ph = w * 0.20, w * 0.60, h * 0.66
    base = h * 0.92
    s.append(f'<path d="M{px-w*0.04:.1f},{base:.1f} L{px-w*0.04:.1f},{base-ph*0.72:.1f} A{pw/2+w*0.04:.1f},{ph*0.40:.1f} 0 0 1 {px+pw+w*0.04:.1f},{base-ph*0.72:.1f} L{px+pw+w*0.04:.1f},{base:.1f}Z" fill="#b8b2a6"/>')
    s.append(f'<path d="M{px:.1f},{base:.1f} L{px:.1f},{base-ph*0.68:.1f} A{pw/2:.1f},{ph*0.34:.1f} 0 0 1 {px+pw:.1f},{base-ph*0.68:.1f} L{px+pw:.1f},{base:.1f}Z" fill="#141414"/>')
    # glow and flames
    s.append(f'<ellipse cx="{w*0.50:.1f}" cy="{base-h*0.16:.1f}" rx="{w*0.22:.1f}" ry="{h*0.22:.1f}" fill="#ff7a1a" opacity="0.35"/>')
    s.append(f'<rect x="{w*0.36:.1f}" y="{base-h*0.24:.1f}" width="{w*0.26:.1f}" height="{h*0.16:.1f}" fill="#3a3a3a"/>')
    for fx in (0.38, 0.45, 0.52, 0.58):
        s.append(f'<path d="M{w*fx:.1f},{base-h*0.22:.1f} q{w*0.02:.1f},{-h*0.20:.1f} {w*0.035:.1f},{-h*0.05:.1f} q{w*0.01:.1f},{-h*0.12:.1f} {w*0.025:.1f},{h*0.05:.1f}Z" fill="#ffb22e"/>')
    # smoke from the top of the portal
    for cx, cy, r in [(0.40, 0.30, 0.10), (0.52, 0.22, 0.12), (0.64, 0.16, 0.12), (0.30, 0.20, 0.09), (0.76, 0.10, 0.10)]:
        s.append(f'<circle cx="{w*cx:.1f}" cy="{h*cy:.1f}" r="{h*r*1.3:.1f}" fill="#2e2e2e" opacity="0.75"/>')
    s.append(f'<rect y="{base:.1f}" width="{w}" height="{h-base:.1f}" fill="#55585c"/>')
    return "".join(s)


def raids(w, h):
    """Village raid in Nigeria's Plateau: burning round huts and a church on the savanna."""
    s = [sky(w, h, "#f0a66b", "#f7d8a8", "rd")]
    s.append(f'<path d="M0,{h*0.55:.1f} Q{w*0.3:.1f},{h*0.42:.1f} {w*0.6:.1f},{h*0.52:.1f} T{w:.1f},{h*0.48:.1f} L{w:.1f},{h:.1f} L0,{h:.1f}Z" fill="#8a7a3c"/>')
    s.append(f'<rect y="{h*0.80:.1f}" width="{w}" height="{h*0.2:.1f}" fill="#b08850"/>')
    for fx, burn in [(0.08, True), (0.26, False), (0.62, True), (0.82, True)]:
        x = w * fx
        r = w * 0.055
        y = h * 0.80
        s.append(f'<rect x="{x-r:.1f}" y="{y-h*0.18:.1f}" width="{2*r:.1f}" height="{h*0.18:.1f}" fill="{"#4a3424" if burn else "#c08a58"}"/>')
        s.append(f'<path d="M{x-r*1.3:.1f},{y-h*0.17:.1f} L{x:.1f},{y-h*0.38:.1f} L{x+r*1.3:.1f},{y-h*0.17:.1f}Z" fill="{"#2e241c" if burn else "#d9b36c"}"/>')
        if burn:
            s.append(f'<path d="M{x-r*0.8:.1f},{y-h*0.20:.1f} q{r*0.3:.1f},{-h*0.22:.1f} {r*0.7:.1f},{-h*0.08:.1f} q{r*0.4:.1f},{-h*0.2:.1f} {r*0.9:.1f},{h*0.06:.1f}Z" fill="#ff6a13"/>')
            s.append(f'<path d="M{x:.1f},{y-h*0.36:.1f} C{x-r:.1f},{h*0.25:.1f} {x+r*2:.1f},{h*0.15:.1f} {x+r*0.5:.1f},{h*0.0:.1f}" stroke="#4a4a4a" stroke-width="{w*0.04:.1f}" fill="none" stroke-linecap="round" opacity="0.6"/>')
    # small church with cross
    cx = w * 0.44
    s.append(f'<rect x="{cx-w*0.06:.1f}" y="{h*0.52:.1f}" width="{w*0.12:.1f}" height="{h*0.28:.1f}" fill="#d8cdb8"/>')
    s.append(f'<path d="M{cx-w*0.075:.1f},{h*0.53:.1f} L{cx:.1f},{h*0.36:.1f} L{cx+w*0.075:.1f},{h*0.53:.1f}Z" fill="#7a3b2a"/>')
    s.append(f'<path d="M{cx:.1f},{h*0.20:.1f} v{h*0.16:.1f} M{cx-w*0.02:.1f},{h*0.25:.1f} h{w*0.04:.1f}" stroke="#3a2a22" stroke-width="1.4"/>')
    return "".join(s)


def placeholder(w, h):
    return f'<rect width="{w}" height="{h}" fill="#d9d2c3"/>'


SCENES = {
    "hormuz": hormuz,
    "kyiv": kyiv,
    "papua": papua,
    "jobs": jobs,
    "selloff": selloff,
    "rbi": rbi,
    "oxygen": oxygen,
    "boat": boat,
    "yoon": gavel_terms("30", "23"),
    "classified": classified,
    "strike": train_strike,
    "heat": heat,
    "volcano": volcano,
    "leaflets": leaflets,
    "nuclear": nuclear,
    "bitcoin": bitcoin,
    "tunnel": tunnel,
    "raids": raids,
}


def draw(key, w, h):
    return SCENES.get(key, placeholder)(w, h)
