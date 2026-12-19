# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

The GitHub profile repository for `Lunaaaalj`: `README.md` renders on github.com/Lunaaaalj. There is no application, test suite or linter. The only code is `assets/build.py`, which generates the SVG pictures the README embeds.

## Commands

```bash
python3 assets/build.py                     # regenerate every SVG from assets/data/ (stdlib only)

# Recompute the GeoStats hex counts from GeoStats' processed data (needs pandas + pyarrow):
gh api -H "Accept: application/vnd.github.raw" \
  repos/Lunaaaalj/GeoStats/contents/data/processed/atus_zmm.parquet > /tmp/atus_zmm.parquet
uv run --no-project --with pandas --with pyarrow python assets/build.py --geostats /tmp/atus_zmm.parquet

# Re-extract the Xanh Mono letter outlines (needs fonttools + brotli and the font file):
uv run --no-project --with fonttools --with brotli python assets/build.py --font xanh-mono.woff2

# Preview a picture as it would appear on GitHub's dark theme
rsvg-convert -b "#0d1117" assets/geostats-dark.svg -o preview.png

# Check how GitHub will render the README (style it with the github-markdown-css package, and keep a doctype)
gh api markdown -f mode=gfm -f text="$(cat README.md)" > preview.html
```

## How the pictures work

The look follows the owner's blog (the Calligram design in Graphite, in the separate `blog` repository): greys only, and pictures drawn in the words of their own project.

- `build.py` writes `header`, `geostats`, `refinit` and `casa-monarca`, each as `-light.svg` and `-dark.svg`. The README swaps them with `<picture><source media="(prefers-color-scheme: dark)">`, which is the only theme-switching mechanism GitHub honours. Never edit the generated SVGs by hand; change `build.py` and rebuild.
- The calligram approach ports the blog's `src/scripts/plate.ts`. Letters sit on a fixed grid and never move or change size. Tone comes only from boldness (outline width) and faintness (opacity), through `look()`. Do not add hue: both inks are in `INK`.
- Motion is CSS inside the SVG, which runs through `<img>`; scripts and hover do not. Every picture must rest on a complete still when animation is off, and `calligram()` adds the `prefers-reduced-motion` rule.
- In GeoStats, letters with a similar daily rhythm share one animated group (k-means, 48 groups), which keeps each file near 115 KB.
- SVGs are displayed through `<img>`, so web fonts cannot load. Xanh Mono is stored as outlines in `assets/data/xanh-mono.json` and stamped with `<use>`. Its licence, `XanhMono-OFL.txt`, must stay beside it.
- The running text inside GeoStats and Casa Monarca is excerpted from those repositories' READMEs into `assets/data/words/`.
- Each picture floats beside its text with `align="left"`, and each entry ends with `<br clear="all">`. These are the only layout tools GitHub keeps. The blank strip below each picture (`MARGIN`) is part of the SVG.
- Facts and captions live in the README markdown, not inside the SVGs, where they would be unreadable at phone width.

## How truthful each picture is

The `<sub>` caption in each work entry states this, and it must stay accurate whenever a picture changes:

- **GeoStats:** real data. Counts of 379,294 INEGI ATUS records in 1 km hexagons and eight three-hour steps, cached in `assets/data/geostats_hex.json`. Tone is the count raised to a power for contrast. The still is the average of the eight steps.
- **Stochastic_RefInit:** real result, after an invented start. The solved state is planting key 1 as published in that repository (`reports/final/figuras/clave1.tex`), cached in `assets/data/refinit_key.json` and repeated as the project repeats it. The opening state is a seeded shuffle of the same plants, not a solver run. Each hexagon is set in its species name. Tone marks the genus.
- **Casa Monarca:** structural. The nonzero pattern follows the published MILP (I=30, T=7, C=3, M=12; 1,092 variables, 934 constraints), ordered by day and cropped to the first two days. Only the recipe matrix is synthetic (seeded, 25% density).

## README conventions

The owner's explicit preferences:

- Display name: Angel Eduardo Luna.
- Voice: first person, scientific and brutalist. Short declarative sentences, numbers before adjectives, no selling, no enthusiasm, no emoji.
- British spelling ("modelling", "optimisation").
- Content must come from the owner's actual repositories. Pull facts from them (`gh repo list Lunaaaalj`, each repo's README and dependency files) rather than inventing skills or metrics.
- Team projects say so: "our" for the work, and the number of authors.
- Each featured project is one entry: linked name in bold, area in italics, then one short paragraph ending in its links, then the caption of its picture. Tools and other work get one line each. Lines in a block end with `\`, except the last, because a single newline is not a reliable line break in GitHub markdown.
- Avoid the generic template look: no badges, stats cards, centred banners, all-caps eyebrow labels, or arrows appended to links.
- The blog link is a TODO comment at the end of the README until the blog has a public address.
