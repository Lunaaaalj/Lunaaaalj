"""Generate the profile pictures (dark and light variants) as standalone SVG.

    python assets/build.py                          # rebuild from assets/data/ (stdlib only)
    python assets/build.py --geostats atus.parquet  # recompute the hex counts first (pandas, pyarrow)
    python assets/build.py --font xanh.woff2        # re-extract the letter outlines (fonttools, brotli)

Every picture is a calligram: letters on a fixed grid that never move or change
size. Light and dark come only from how bold and how faint each letter is.
Motion is CSS inside the SVG. Without it, or with reduced motion, each picture
rests on a complete still.
"""

import argparse
import json
import math
import random
import re
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).parent
DATA = HERE / "data"

INK = {"dark": "#DEDEDE", "light": "#0F0F0F"}

WIDTH, HEIGHT = 380, 330      # the three pictures
MARGIN = 30                   # blank strip below each, since GitHub offers no spacing
CW, CH, SIZE = 6, 11, 11.2    # one letter cell and the type size, in px
SWELL = [0, 0, .01, .02, .03, .045, .06, .075]  # outline per weight step, in ems


# ---------------------------------------------------------------- type

def extract_font(path):
    """Cache the outlines, in font units with y pointing down, so builds need no font."""
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    from fontTools.ttLib import TTFont

    font = TTFont(path)
    glyphs, cmap = font.getGlyphSet(), font.getBestCmap()
    out = {}
    for ch in [chr(c) for c in range(33, 127)] + list("áéíóúñüÁÉÍÓÚÑ¿¡·"):
        pen = SVGPathPen(glyphs)
        glyphs[cmap[ord(ch)]].draw(TransformPen(pen, (1, 0, 0, -1, 0, 0)))
        out[ch] = pen.getCommands()
    (DATA / "xanh-mono.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")


@lru_cache
def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def outline(ch, size):
    k = size / 1000
    return re.sub(r"-?\d+\.?\d*", lambda m: f" {float(m[0]) * k:.2f}", load("xanh-mono.json")[ch])


def svg(width, height, body, title):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{title}">'
        f"<title>{title}</title>{body}</svg>\n"
    )


def look(w):
    """Opacity and outline width for an amount of ink, 0..1."""
    return min(1, .16 * min(1, w * 8) + .95 * w), SWELL[min(len(SWELL) - 1, int(w * len(SWELL)))] * SIZE


def grid():
    for row in range(int(HEIGHT / CH)):
        for col in range(int(WIDTH / CW)):
            yield col * CW, row * CH


def samples(x, y):
    """Four points inside a letter cell."""
    return [(x + a * CW, y + b * CH) for a in (.25, .75) for b in (.25, .75)]


def letter(ch, x, y):
    return f'<use href="#g{ord(ch)}" x="{x:g}" y="{y + CH * .76:.1f}"/>'


def calligram(ink, used, css, body, title):
    css += "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
    defs = "".join(f'<path id="g{ord(c)}" d="{outline(c, SIZE)}"/>' for c in sorted(used))
    return svg(WIDTH, HEIGHT + MARGIN, f'<style>{css}</style><defs>{defs}</defs>'
               f'<g fill="{ink}" stroke="{ink}" stroke-linejoin="round">{body}</g>', title)


def running_text(name):
    words = (DATA / "words" / f"{name}.txt").read_text(encoding="utf-8")
    return "·".join(words.split()) + "·"


# ---------------------------------------------------------------- header

def header(ink):
    name, width = "Angel Eduardo Luna", 880
    step = width / len(name)
    size = step / .45  # advance is 0.5 em, tightened by 0.05 em as on the blog
    body = "".join(
        f'<path transform="translate({i * step - .025 * size:.2f} {size * .76:.2f})" d="{outline(c, size)}"/>'
        for i, c in enumerate(name) if c != " ")
    return svg(width, round(size * 1.02), f'<g fill="{ink}">{body}</g>', name)


# ---------------------------------------------------------------- GeoStats

HEX_KM = 1.0                      # flat-to-flat distance of each cell
R = HEX_KM / math.sqrt(3)         # centre-to-vertex radius
LAT0 = 25.7
KM_LON = 111.32 * math.cos(math.radians(LAT0))
KM_LAT = 110.57
ORIGIN = (-100.50, 25.58)         # lon, lat of the hex grid's origin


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


def hex_at(x, y):
    """Pointy-top axial cell that holds a point given in km."""
    return hex_round((math.sqrt(3) / 3 * x - y / 3) / R, (2 / 3 * y) / R)


def compute_geostats(parquet):
    import pandas as pd

    d = pd.read_parquet(parquet, columns=["LONGITUD", "LATITUD", "HORA"]).dropna()
    xs = (d["LONGITUD"] - ORIGIN[0]) * KM_LON
    ys = (d["LATITUD"] - ORIGIN[1]) * KM_LAT
    counts = {}
    for x, y, h in zip(xs, ys, d["HORA"]):
        counts.setdefault("%d,%d" % hex_at(x, y), [0] * 8)[int(h) // 3] += 1
    out = {"n": int(len(d)), "cells": counts}
    (DATA / "geostats_hex.json").write_text(json.dumps(out, separators=(",", ":")))


def geostats(ink):
    """Real data: the bolder the letter, the more incidents in its 1 km cell in those three hours.

    Letters with a similar daily rhythm share one animated group, which keeps the file
    small: every letter is written once instead of once per step.
    """
    cells = {tuple(map(int, k.split(","))): v for k, v in load("geostats_hex.json")["cells"].items()}
    top = sorted(max(v) for v in cells.values())[int(len(cells) * .985)]
    km, seconds, groups = 30, 20, 48  # km across, length of one day, number of rhythms
    x0, y0 = 4, 13.6 - km * HEIGHT / WIDTH / 2
    text, letters = running_text("geostats"), []
    for i, (x, y) in enumerate(grid()):
        tone = [0] * 8
        for px, py in samples(x, y):
            n = cells.get(hex_at(x0 + px * km / WIDTH, y0 + (HEIGHT - py) * km / WIDTH))
            if n:
                tone = [t + min(1, (k / top) ** .62) / 4 for t, k in zip(tone, n)]
        if max(tone) > .07:
            letters.append((tone, text[i % len(text)], x, y))

    centres = [t[0] for t in random.Random(2).sample(letters, groups)]  # k-means
    for _ in range(14):
        members = [[] for _ in centres]
        for l in letters:
            members[min(range(groups), key=lambda k: math.dist(centres[k], l[0]))].append(l)
        centres = [[sum(l[0][h] for l in m) / len(m) for h in range(8)] if m else c
                   for m, c in zip(members, centres)]

    def style(w):
        return "opacity:%.2f;stroke-width:%.2fpx" % look(w)

    css, body = "", ""
    for k, (c, m) in enumerate(zip(centres, members)):
        if m:
            frames = "".join(f'{h * 12.5:g}%{"" if h else ",100%"}{{{style(c[h])}}}' for h in range(8))
            css += (f"@keyframes k{k}{{{frames}}}.k{k}{{{style(sum(c) / 8)};"
                    f"animation:k{k} {seconds}s linear infinite}}")
            body += f'<g class="k{k}">{"".join(letter(*l[1:]) for l in m)}</g>'

    # clock: the hour at which each step starts, hidden when nothing moves
    css += ("@keyframes c{0%{opacity:1}12.5%,100%{opacity:0}}"
            f".c{{opacity:0;animation:c {seconds}s step-end infinite}}")
    size, step = 64, seconds / 8
    for h in range(8):
        digits = "".join(f'<path transform="translate({WIDTH - size * (1.2 - .46 * i):.1f} {HEIGHT - 14})" '
                         f'd="{outline(d, size)}"/>' for i, d in enumerate(f"{h * 3:02d}"))
        delay = (h - .5) * step - (0 if h else seconds)
        body += f'<g class="c" stroke="none" style="animation-delay:{delay:g}s">{digits}</g>'
    return calligram(ink, {l[1] for l in letters}, css, body,
                     "Traffic incidents in Monterrey through the day, drawn in letters")


# ---------------------------------------------------------------- Stochastic_RefInit

SPECIES = {  # name set inside each hexagon, and its tone by genus
    "Ale": ("lechuguilla", .3), "Asa": ("salmiana", .3), "Asc": ("scabra", .3), "Ast": ("striata", .3),
    "Oca": ("cantabrigiensis", .1), "Oen": ("engelmannii", .1), "Oro": ("robusta", .1),
    "Ost": ("streptacantha", .1), "Pla": ("laevigata", 1), "Yfi": ("filifera", .55),
}


def refinit(ink):
    """A seeded shuffle of the same plants, then planting key 1 as published (a real result)."""
    solved = [s for row in load("refinit_key.json")["key"] for s in row]  # 4 x 13, repeats in both directions
    shuffled = solved[:]
    random.Random(5).shuffle(shuffled)
    gap, seconds = 88, 14  # px between neighbouring plants, length of the loop
    pitch = gap * math.sqrt(3) / 2
    used, seen, plants = set(), {}, {}
    for x, y in grid():
        px, py = x + CW / 2, y + CH / 2
        near = []
        for f in range(int(py / pitch) - 1, int(py / pitch) + 3):
            c = round(px / gap - f / 2)
            dx, dy = abs(px - (c + f / 2) * gap), abs(py - f * pitch)
            near.append((max(dx, dx / 2 + dy * math.sqrt(3) / 2), f, c))
        d, f, c = min(near)
        if d > gap * .43:
            continue  # the blank between hexagons
        n = seen[f, c] = seen.get((f, c), -1) + 1
        place = f % 4 * 13 + c % 13
        for state, key in (("a", shuffled), ("z", solved)):
            name, tone = SPECIES[key[place]]
            ch = (name + "·")[n % (len(name) + 1)]
            used.add(ch)
            plants.setdefault((state, place), (tone, []))[1].append(letter(ch, x, y))

    css = ("@keyframes a{0%,100%{opacity:1}14%,92%{opacity:0}}"
           "@keyframes z{0%,14%,100%{opacity:0}22%,86%{opacity:1}}"
           f".a{{opacity:0;animation:a {seconds}s both infinite}}.z{{animation:z {seconds}s both infinite}}")
    body = ""
    for (state, place), (tone, letters) in plants.items():
        opacity, stroke = look(tone)
        body += (f'<g class="{state}" style="animation-delay:{place * 7 % 52 / 52 * 2.4:.2f}s">'
                 f'<g opacity="{opacity:.2f}" stroke-width="{stroke:.2f}">{"".join(letters)}</g></g>')
    return calligram(ink, used, css, body,
                     "Planting pattern: hexagons set in species names, mesquite boldest")


# ---------------------------------------------------------------- Casa Monarca

def matrix():
    """Nonzeros of the published MILP, as (rows, number of columns), ordered by day.

    Only the recipe coefficients are synthetic.
    """
    I, T, C, M = 30, 7, 3, 12
    rng = random.Random(3)
    recipe = [[rng.random() < 0.25 for _ in range(M)] for _ in range(I)]

    col = {}
    for tt in range(T):
        for c in range(C):
            for m in range(M):
                col["z", m, tt, c] = len(col)
        for v in ("y", "x", "γ", "μ"):
            for i in range(I):
                col[v, i, tt] = len(col)

    rows = []
    for tt in range(T):
        rows += [[col["z", m, tt, c] for m in range(M)] for c in range(C)]  # demand
        rows += [[col["z", m, tt, c]] for c in range(C) for m in range(M)]  # calendar
        rows += [[col["γ", i, tt]] + [col["z", m, tt, c] for c in range(C) for m in range(M) if recipe[i][m]]
                 for i in range(I)]
        rows += [[col["x", i, tt], col["y", i, tt]] for i in range(I)]  # lot sizes
        rows += [[col["μ", i, tt], col["x", i, tt], col["γ", i, tt]] + ([col["μ", i, tt - 1]] if tt else [])
                 for i in range(I)]  # inventory
    rows += [[col["μ", i, T - 1]] for i in range(I)]  # terminal stock
    rows += [[col["x", i, tt] for tt in range(T) for i in range(I)]]  # budget
    return rows, len(col)


def casa_monarca(ink):
    """The first two days of seven, typed in from left to right."""
    rows, ncol = matrix()
    days, per_day = 2, 3 + 36 + 3 * 30  # rows added per day in matrix()
    ncol, nrow = ncol * days // 7, per_day * days
    nx, ny = int(WIDTH / CW), int(HEIGHT / CH)
    count = {}
    for r, cols in enumerate(rows[:nrow]):
        for c in cols:
            cell = int(c / ncol * nx), int(r / nrow * ny)
            count[cell] = count.get(cell, 0) + 1
    full = sorted(count.values())[int(len(count) * .9)]

    text, used, body, steps = running_text("casa-monarca"), set(), "", 24
    typed = [{} for _ in range(steps)]
    for i, (x, y) in enumerate(grid()):
        n = count.get((round(x / CW), round(y / CH)))
        if n:
            ch = text[i % len(text)]
            used.add(ch)
            typed[int(x / WIDTH * steps)].setdefault(look(min(1, .32 + .68 * n / full)), []).append(letter(ch, x, y))
    for k, tones in enumerate(typed):
        inner = "".join(f'<g opacity="{o:.2f}" stroke-width="{w:.2f}">{"".join(l)}</g>' for (o, w), l in tones.items())
        body += f'<g class="t" style="animation-delay:{k / steps * 3:.2f}s">{inner}</g>'
    return calligram(ink, used, "@keyframes t{from{opacity:0}}.t{animation:t .12s both}", body,
                     "Nonzero pattern of the Casa Monarca integer program, drawn in letters")


PICTURES = {"header": header, "geostats": geostats, "refinit": refinit, "casa-monarca": casa_monarca}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--geostats", help="path to GeoStats data/processed/atus_zmm.parquet")
    ap.add_argument("--font", help="path to Xanh Mono regular (ttf or woff2)")
    args = ap.parse_args()
    if args.geostats:
        compute_geostats(args.geostats)
    if args.font:
        extract_font(args.font)
    for ground, ink in INK.items():
        for stem, draw in PICTURES.items():
            (HERE / f"{stem}-{ground}.svg").write_text(draw(ink), encoding="utf-8")


if __name__ == "__main__":
    main()
