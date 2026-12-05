"""World map for the page: land outlines from Natural Earth's 1:110m land (the public-domain
`world-atlas` TopoJSON), drawn in an equirectangular projection cropped to the inhabited
latitudes, with numbered pins for the drawn stories.

The TopoJSON is fetched once at build time into .cache/ (the entry program itself never
touches the network: it only copies the finished page)."""

import json
import os
import urllib.request

LAND_URL = "https://cdn.jsdelivr.net/npm/world-atlas@2.0.2/land-110m.json"
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".cache", "land-110m.json")

# crop: longitudes -170..190 (so the Pacific edge does not split Oceania), latitudes 75N..-50S
LON0, LON1 = -168.0, 192.0
LAT0, LAT1 = 76.0, -50.0


def _load():
    if not os.path.exists(CACHE):
        os.makedirs(os.path.dirname(CACHE), exist_ok=True)
        with urllib.request.urlopen(LAND_URL, timeout=30) as r:
            data = r.read()
        with open(CACHE, "wb") as f:
            f.write(data)
    with open(CACHE) as f:
        return json.load(f)


def _arcs(topo):
    sx, sy = topo["transform"]["scale"]
    tx, ty = topo["transform"]["translate"]
    out = []
    for arc in topo["arcs"]:
        x = y = 0
        pts = []
        for dx, dy in arc:
            x += dx
            y += dy
            pts.append((x * sx + tx, y * sy + ty))
        out.append(pts)
    return out


def project(lon, lat, w, h):
    if lon < LON0:
        lon += 360
    x = (lon - LON0) / (LON1 - LON0) * w
    y = (LAT0 - lat) / (LAT0 - LAT1) * h
    return x, y


def land_path(w, h):
    topo = _load()
    arcs = _arcs(topo)
    geoms = topo["objects"]["land"]["geometries"]
    d = []
    for g in geoms:
        polys = g["arcs"] if g["type"] == "MultiPolygon" else [g["arcs"]]
        for poly in polys:
            for ring in poly:
                pts = []
                for i in ring:
                    seg = arcs[i] if i >= 0 else list(reversed(arcs[~i]))
                    pts.extend(seg if not pts else seg[1:])
                # unwrap so a ring that crosses the crop's left edge stays whole
                lons = [p[0] for p in pts]
                shift = 360 if max(lons) < LON0 + 25 and min(lons) < LON0 else 0
                xy = []
                for lon, lat in pts:
                    lon2 = lon + shift
                    if lon2 < LON0:
                        lon2 += 360
                    x = (lon2 - LON0) / (LON1 - LON0) * w
                    y = (LAT0 - lat) / (LAT0 - LAT1) * h
                    xy.append((x, y))
                # drop Antarctica-like rings fully outside the crop
                if all(p[1] > h + 2 for p in xy):
                    continue
                # a ring that jumps across the whole width wraps the date line: skip the jump
                parts = [[xy[0]]]
                for a, b in zip(xy, xy[1:]):
                    if abs(b[0] - a[0]) > w * 0.5:
                        parts.append([b])
                    else:
                        parts[-1].append(b)
                for p in parts:
                    if len(p) < 3:
                        continue
                    d.append("M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in p) + "Z")
    return "".join(d)


def map_svg(pins, w, h, colors):
    """pins: list of (number, lon, lat, color_key). Returns an <svg> string."""
    land = land_path(w, h)
    parts = [
        f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg">',
        f'<rect width="{w}" height="{h}" fill="{colors["sea"]}"/>',
    ]
    # light graticule
    for lat in (60, 30, 0, -30):
        _, y = project(0, lat, w, h)
        parts.append(f'<line x1="0" y1="{y:.1f}" x2="{w}" y2="{y:.1f}" stroke="{colors["grid"]}" stroke-width="0.6"/>')
    parts.append(f'<path d="{land}" fill="{colors["land"]}" stroke="{colors["coast"]}" stroke-width="0.5" stroke-linejoin="round"/>')
    for num, lon, lat, ck in pins:
        x, y = project(lon, lat, w, h)
        parts.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8.2" fill="{colors[ck]}" stroke="#fff" stroke-width="1.4"/>'
            f'<text x="{x:.1f}" y="{y + 3.6:.1f}" text-anchor="middle" font-size="10" font-weight="700" fill="#fff" '
            f'font-family="Avenir Next Condensed, Avenir Next, sans-serif">{num}</text>'
        )
    parts.append("</svg>")
    return "".join(parts)
