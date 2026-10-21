"""Generate the profile figures (light and dark variants) as standalone SVG.

    python assets/build.py                        # rebuild from assets/data/*.json
    python assets/build.py --geostats atus.parquet  # recompute Fig. 1 hex counts first

Only the --geostats path needs pandas + pyarrow; everything else is stdlib.
"""

import argparse
import json
import math
import random
from pathlib import Path

HERE = Path(__file__).parent
DATA = HERE / "data"

THEMES = {
    "light": {
        "ink": "#1B2430", "graphite": "#5B6675", "rule": "#C9D1DA",
        "ramp": ["#DCE6F0", "#A9C3DE", "#6E9CCB", "#3A6FAE", "#1D4E89"],
        "hazard": "#A23B2A",
        "genus": ["#3D7A5B", "#8A9A2B", "#7A4E2D", "#C08A1E"],
    },
    "dark": {
        "ink": "#D3DAE3", "graphite": "#8B96A5", "rule": "#30363D",
        "ramp": ["#1A2A3D", "#24476E", "#3468A3", "#5A8FD0", "#8FB8EC"],
        "hazard": "#F2766B",
        "genus": ["#6CBF94", "#B9C95A", "#C08A62", "#E5B84B"],
    },
}

SERIF = "Charter, 'Bitstream Charter', 'Sitka Text', Cambria, Georgia, serif"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
W = 880


def svg(width, height, body, title):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{title}">'
        f"<title>{title}</title>{body}</svg>\n"
    )


def text(x, y, s, size, fill, family=SANS, anchor="start", weight=400, extra=""):
    return (
        f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" '
        f'style="font-variant-numeric: tabular-nums" {extra}>{s}</text>'
    )


# ---------------------------------------------------------------- header

def header(t):
    h = 158
    body = [
        text(0, 64, "Eduardo Luna", 46, t["ink"], SERIF, weight=600),
        text(2, 100, "Applied mathematics and data science", 19, t["graphite"]),
        f'<line x1="0" y1="124" x2="{W}" y2="124" stroke="{t["rule"]}" stroke-width="1"/>',
        text(W - 4, 146, "Tecnológico de Monterrey, 25.67° N 100.31° W", 13,
             t["graphite"], anchor="end"),
    ]
    return svg(W, h, "".join(body), "Eduardo Luna, applied mathematics and data science")


# ---------------------------------------------------------------- Fig. 1

HEX_KM = 1.0                      # flat-to-flat distance of each cell
R = HEX_KM / math.sqrt(3)         # centre-to-vertex radius
LAT0 = 25.7
KM_LON = 111.32 * math.cos(math.radians(LAT0))
KM_LAT = 110.57
VIEW = (-100.50, -100.10, 25.58, 25.83)  # lon0, lon1, lat0, lat1


def hex_round(q, r):
    x, z = q, r
    y = -x - z
    rx, ry, rz = round(x), round(y), round(z)
    dx, dy, dz = abs(rx - x), abs(ry - y), abs(rz - z)
    if dx > dy and dx > dz:
        rx = -ry - rz
    elif dy > dz:
        ry = -rx - rz
    else:
        rz = -rx - ry
    return int(rx), int(rz)


def compute_geostats(parquet):
    import pandas as pd

    d = pd.read_parquet(parquet, columns=["LONGITUD", "LATITUD"]).dropna()
    xs = (d["LONGITUD"] - VIEW[0]) * KM_LON
    ys = (d["LATITUD"] - VIEW[2]) * KM_LAT
    counts = {}
    for x, y in zip(xs, ys):
        q = (math.sqrt(3) / 3 * x - y / 3) / R   # pointy-top axial
        r = (2 / 3 * y) / R
        key = "%d,%d" % hex_round(q, r)
        counts[key] = counts.get(key, 0) + 1
    out = {"n": int(len(d)), "cells": counts}
    DATA.mkdir(exist_ok=True)
    (DATA / "geostats_hex.json").write_text(json.dumps(out, separators=(",", ":")))


def fig_geostats(t):
    data = json.loads((DATA / "geostats_hex.json").read_text())
    cells = {tuple(map(int, k.split(","))): v for k, v in data["cells"].items()}
    w_km = (VIEW[1] - VIEW[0]) * KM_LON
    h_km = (VIEW[3] - VIEW[2]) * KM_LAT
    H, map_w = 330, 600
    s = min(map_w / w_km, (H - 20) / h_km)
    oy = (H - h_km * s) / 2

    vals = sorted(cells.values())
    # class breaks on log counts; the top 1 % of cells get the hazard colour
    lo, hi = math.log(vals[0]), math.log(vals[int(len(vals) * 0.99)])
    top = vals[int(len(vals) * 0.99)]
    breaks = [math.exp(lo + (hi - lo) * k / 5) for k in range(1, 5)]

    def colour(v):
        if v >= top:
            return t["hazard"]
        return t["ramp"][sum(v >= b for b in breaks)]

    corners = [(math.cos(math.radians(60 * i - 30)), math.sin(math.radians(60 * i - 30)))
               for i in range(6)]
    rp = R * s * 0.94
    polys = []
    for (q, r), v in cells.items():
        cx = R * math.sqrt(3) * (q + r / 2)
        cy = R * 1.5 * r
        if not (0 <= cx <= w_km and 0 <= cy <= h_km):
            continue
        px, py = cx * s, H - oy - cy * s
        pts = " ".join(f"{px + rp * a:.1f},{py + rp * b:.1f}" for a, b in corners)
        polys.append(f'<polygon points="{pts}" fill="{colour(v)}"/>')

    # legend
    lx, ly = 650, 78
    lab = [f"&lt; {breaks[0]:,.0f}"] + [f"{breaks[i]:,.0f} – {breaks[i + 1]:,.0f}" for i in range(3)]
    lab += [f"{breaks[3]:,.0f} – {top:,.0f}", f"≥ {top:,} (top 1 %)"]
    sw = t["ramp"] + [t["hazard"]]
    leg = [text(lx, ly - 30, "Records per 1 km cell", 15, t["ink"], weight=600)]
    for i, (c, l) in enumerate(zip(sw, lab)):
        y = ly + i * 30
        leg.append(f'<rect x="{lx}" y="{y - 14}" width="22" height="18" fill="{c}"/>')
        leg.append(text(lx + 34, y, l, 14, t["graphite"]))
    # scale bar, 10 km
    bx, by = 650, ly + 6 * 30 + 26
    leg.append(f'<line x1="{bx}" y1="{by}" x2="{bx + 10 * s:.1f}" y2="{by}" '
               f'stroke="{t["ink"]}" stroke-width="2"/>')
    leg.append(text(bx, by + 22, "10 km", 14, t["graphite"]))

    return svg(W, H, "".join(polys + leg),
               "Hexagonal density map of traffic incidents in the Monterrey metropolitan area")


# ---------------------------------------------------------------- Fig. 2

GENUS_OF = [0, 0, 0, 1, 1, 1, 2, 3, 3, 3]  # ten species across four genera


def lattice_panel(t, ox, optimise, seed):
    """One staggered-grid plot; returns (svg parts, same-genus contact count)."""
    rng = random.Random(seed)
    spacing = 19
    row_h = spacing * math.sqrt(3) / 2
    poly = [(10, 52), (150, 34), (282, 60), (290, 280), (190, 316), (16, 296)]

    def inside(x, y):
        c = False
        for i in range(len(poly)):
            (x1, y1), (x2, y2) = poly[i], poly[i - 1]
            if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
                c = not c
        return c

    pts = {}
    for j in range(int(330 / row_h) + 1):
        for i in range(int(300 / spacing) + 1):
            x = i * spacing + (spacing / 2 if j % 2 else 0)
            y = j * row_h + 30
            if inside(x, y):
                pts[(i, j)] = (x, y)

    def nbrs(i, j):
        d = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        d += [(1, -1), (1, 1)] if j % 2 else [(-1, -1), (-1, 1)]
        return [(i + a, j + b) for a, b in d if (i + a, j + b) in pts]

    order = list(pts)
    rng.shuffle(order)
    quota = [len(pts) // 10 + (1 if k < len(pts) % 10 else 0) for k in range(10)]
    sp = {}
    if optimise:  # greedy: fewest same-genus neighbours among placed plants
        for p in order:
            def cost(k):
                ns = [sp[n] for n in nbrs(*p) if n in sp]
                return (quota[k] == 0, sum(GENUS_OF[n] == GENUS_OF[k] for n in ns), -quota[k])
            k = min(range(10), key=cost)
            sp[p] = k
            quota[k] -= 1
    else:
        bag = [k for k in range(10) for _ in range(quota[k])]
        sp = dict(zip(order, bag))

    parts = [f'<polygon points="{" ".join(f"{x + ox},{y}" for x, y in poly)}" fill="none" '
             f'stroke="{t["graphite"]}" stroke-width="1.5" stroke-dasharray="5 4"/>']
    edges, clash = [], 0
    for p, (x, y) in pts.items():
        for n in nbrs(*p):
            if n > p:
                x2, y2 = pts[n]
                same = GENUS_OF[sp[p]] == GENUS_OF[sp[n]]
                clash += same
                c, w = (t["hazard"], 3) if same else (t["rule"], 1)
                edges.append((same, f'<line x1="{x + ox}" y1="{y}" x2="{x2 + ox}" y2="{y2}" '
                                    f'stroke="{c}" stroke-width="{w}"/>'))
    parts += [e for _, e in sorted(edges, key=lambda e: e[0])]  # draw contacts on top
    for p, (x, y) in pts.items():
        parts.append(f'<circle cx="{x + ox}" cy="{y}" r="4.5" fill="{t["genus"][GENUS_OF[sp[p]]]}"/>')
    return parts, clash


def fig_lattice(t):
    H = 330
    body = []
    for ox, opt, label in [(0, False, "Random assignment"), (320, True, "Competition-aware")]:
        parts, clash = lattice_panel(t, ox, opt, seed=7)
        body += parts
        body.append(text(ox + 10, 16, label, 15, t["ink"], weight=600))
        body.append(text(ox + 290, 16, f"{clash} contacts", 14, t["hazard"], anchor="end"))

    lx, ly = 660, 78
    body.append(text(lx, ly - 30, "Genus", 15, t["ink"], weight=600))
    for g, name in enumerate(["Agave", "Opuntia", "Prosopis", "Yucca"]):
        y = ly + g * 30
        body.append(f'<circle cx="{lx + 9}" cy="{y - 5}" r="7" fill="{t["genus"][g]}"/>')
        body.append(text(lx + 34, y, f"<tspan font-style='italic'>{name}</tspan>", 14, t["graphite"]))
    y = ly + 4 * 30 + 16
    body.append(f'<line x1="{lx}" y1="{y}" x2="{lx + 22}" y2="{y}" stroke="{t["hazard"]}" stroke-width="3"/>')
    body.append(text(lx + 34, y + 5, "Same-genus contact", 14, t["graphite"]))
    body.append(f'<line x1="{lx}" y1="{y + 30}" x2="{lx + 22}" y2="{y + 30}" stroke="{t["graphite"]}" '
                f'stroke-width="1.5" stroke-dasharray="5 4"/>')
    body.append(text(lx + 34, y + 35, "Polygon boundary", 14, t["graphite"]))
    return svg(W, H, "".join(body),
               "Random versus competition-aware species assignment on a staggered planting lattice")


# ---------------------------------------------------------------- Fig. 3

def fig_sparsity(t):
    I, T, C, M = 30, 7, 3, 12
    rng = random.Random(3)
    recipe = [[rng.random() < 0.25 for _ in range(M)] for _ in range(I)]

    col, blocks = {}, []
    def block(name, keys):
        blocks.append((name, len(col)))
        for k in keys:
            col[(name,) + k] = len(col)
    block("z", [(m, tt, c) for tt in range(T) for c in range(C) for m in range(M)])
    for v in ("y", "x", "γ", "μ"):
        block(v, [(i, tt) for tt in range(T) for i in range(I)])

    rows, fams = [], []
    def fam(name, entries):
        fams.append((name, len(rows)))
        rows.extend(entries)
    fam("Demand", [[col["z", m, tt, c] for m in range(M)] for tt in range(T) for c in range(C)])
    fam("Calendar", [[col["z", m, tt, c]] for tt in range(T) for c in range(C) for m in range(M)])
    fam("Recipes", [[col["γ", i, tt]] + [col["z", m, tt, c] for c in range(C) for m in range(M)
                                         if recipe[i][m]] for tt in range(T) for i in range(I)])
    fam("Lot sizes", [[col["x", i, tt], col["y", i, tt]] for tt in range(T) for i in range(I)])
    fam("Budget", [[col["x", i, tt] for tt in range(T) for i in range(I)]])
    fam("Inventory", [[col["μ", i, tt], col["x", i, tt], col["γ", i, tt]]
                      + ([col["μ", i, tt - 1]] if tt else []) for tt in range(T) for i in range(I)])
    fam("Terminal", [[col["μ", i, T - 1]] for i in range(I)])

    H = 330
    x0, y0, pw, ph = 96, 34, 540, 284
    sx, sy = pw / len(col), ph / len(rows)
    lit = set()
    for r, cols in enumerate(rows):
        for c in cols:
            lit.add((int(r * sy), int(c * sx)))
    body = []
    # merge horizontal runs of lit pixels into single rects
    for py in sorted({p for p, _ in lit}):
        xs = sorted(px for p, px in lit if p == py)
        start = prev = xs[0]
        for px in xs[1:] + [None]:
            if px is not None and px == prev + 1:
                prev = px
                continue
            body.append(f'<rect x="{x0 + start}" y="{y0 + py - 0.5}" width="{prev - start + 2}" '
                        f'height="2" fill="{t["ink"]}"/>')
            if px is not None:
                start = prev = px

    frame = [f'<rect x="{x0 - 0.5}" y="{y0 - 0.5}" width="{pw + 1}" height="{ph + 1}" '
             f'fill="none" stroke="{t["rule"]}"/>']
    ends = [b[1] for b in blocks[1:]] + [len(col)]
    for (name, s), e in zip(blocks, ends):
        if s:
            frame.append(f'<line x1="{x0 + s * sx:.1f}" y1="{y0}" x2="{x0 + s * sx:.1f}" '
                         f'y2="{y0 + ph}" stroke="{t["rule"]}"/>')
        frame.append(text(x0 + (s + e) / 2 * sx, y0 - 12, name, 16, t["ink"],
                          anchor="middle", extra='font-style="italic"'))
    ends = [f[1] for f in fams[1:]] + [len(rows)]
    for (name, s), e in zip(fams, ends):
        if s:
            frame.append(f'<line x1="{x0}" y1="{y0 + s * sy:.1f}" x2="{x0 + pw}" '
                         f'y2="{y0 + s * sy:.1f}" stroke="{t["rule"]}"/>')
        mid = y0 + (s + e) / 2 * sy
        if e - s > 20:  # Budget is a single row: labelled in the legend instead
            frame.append(text(x0 - 10, mid + 5, name, 13, t["graphite"], anchor="end"))

    lx, ly = 670, 78
    nnz = sum(len(r) for r in rows)
    leg = [text(lx, ly - 30, "Constraint matrix", 15, t["ink"], weight=600)]
    for i, (k, v) in enumerate([("Variables", f"{len(col):,}"), ("Constraints", f"{len(rows):,}"),
                                ("Nonzeros", f"{nnz:,}"), ("Density", f"{nnz / len(col) / len(rows):.2%}")]):
        y = ly + i * 30
        leg.append(text(lx, y, k, 14, t["graphite"]))
        leg.append(text(W - 8, y, v, 14, t["ink"], anchor="end"))
    leg.append(text(lx, ly + 4 * 30 + 10, "Budget couples all", 13, t["graphite"]))
    leg.append(text(lx, ly + 4 * 30 + 28, "purchases in one row.", 13, t["graphite"]))
    return svg(W, H, "".join(frame + body + leg),
               "Sparsity pattern of the Casa Monarca mixed-integer program")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--geostats", help="path to GeoStats data/processed/atus_zmm.parquet")
    args = ap.parse_args()
    if args.geostats:
        compute_geostats(args.geostats)
    for name, t in THEMES.items():
        for stem, fn in [("header", header), ("fig1-geostats", fig_geostats),
                         ("fig2-lattice", fig_lattice), ("fig3-sparsity", fig_sparsity)]:
            (HERE / f"{stem}-{name}.svg").write_text(fn(t))


if __name__ == "__main__":
    main()
