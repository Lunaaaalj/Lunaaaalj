# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

The GitHub profile repository for `Lunaaaalj`: `README.md` renders on github.com/Lunaaaalj. There is no application, test suite or linter. The only code is `assets/build.py`, which generates the SVG figures the README embeds.

## Commands

```bash
python3 assets/build.py                     # regenerate every SVG from assets/data/*.json (stdlib only)

# Recompute Fig. 1 hex counts from GeoStats' processed data (needs pandas + pyarrow):
gh api -H "Accept: application/vnd.github.raw" \
  repos/Lunaaaalj/GeoStats/contents/data/processed/atus_zmm.parquet > /tmp/atus_zmm.parquet
uv run --no-project --with pandas --with pyarrow python assets/build.py --geostats /tmp/atus_zmm.parquet

# Preview a figure as it would appear on GitHub's dark theme
rsvg-convert -b "#0d1117" assets/fig1-geostats-dark.svg -o preview.png

# Check how GitHub will render the README
gh api markdown -f mode=gfm -f text="$(cat README.md)" > preview.html
```

## How the figures work

- `build.py` writes four figures (`header`, `fig1-geostats`, `fig2-lattice`, `fig3-sparsity`) in two variants each, `-light.svg` and `-dark.svg`, from the `THEMES` dict. The README swaps them with `<picture><source media="(prefers-color-scheme: dark)">`, which is the only theme-switching mechanism GitHub honours. Never edit the generated SVGs by hand; change `build.py` and rebuild.
- The colour tokens in `THEMES` are also hard-coded as hex query parameters in the README's streak-stats and Shields.io badge URLs. (The github-readme-stats card was removed in October 2026 because its public deployment returns 503 `DEPLOYMENT_PAUSED`.) Changing the palette means updating both places.
- SVGs are displayed through `<img>`, so web fonts cannot load. Text uses system font stacks (`SERIF` = Charter-first, `SANS`). Fig. 2's italic species names use `<tspan>` for this reason.
- Captions, figures and facts live in the README markdown, not inside the SVGs. At phone width an 880 px figure scales down to about 360 px, where text inside the image is unreadable. Keep in-figure text to legends and axis labels of 13 px or more.

## How truthful each figure is

The figure captions in the README state this, and they must stay accurate whenever a figure changes:

- **Fig. 1 (GeoStats):** real data. Counts of 379,294 INEGI ATUS records in 1 km pointy-top hexagons, cached in `assets/data/geostats_hex.json`. The class breaks (log-spaced, plus a top-1% hazard class) are computed at build time, so the "≥ 2,277" threshold in the caption must be updated if the data changes.
- **Fig. 2 (Stochastic_RefInit):** illustrative. A greedy rule, not the project's memetic/tabu solver. The "182 / 57 contacts" figures come from `random.Random(7)` and change if the seed or polygon changes; the README alt text repeats them.
- **Fig. 3 (Optimizacion-de-recursos):** structural. The nonzero pattern follows the published MILP formulation (I=30, T=7, C=3, M=12). Only the recipe matrix `a[i][m]` is synthetic (seeded, 25% density).

## README conventions

The owner's explicit preferences:

- Keep the register formal, authoritative and technical: impersonal declarative sentences, no casual first-person enthusiasm, no emoji.
- British spelling ("modelling", "optimisation").
- Content must come from the owner's actual repositories. Pull facts from them (`gh repo list Lunaaaalj`, each repo's README and dependency files) rather than inventing skills or metrics.
- Each featured project uses the same block: figure, `<sub>` caption, then **Problem / Method / Stack / Output** lines. Every line except the last ends with `\`, because GitHub treats a single newline in a `.md` file as a space.
- Avoid the generic template look: no centred banners, no all-caps eyebrow labels, no arrows appended to links. Shields.io no longer serves LinkedIn or Microsoft logos, so badges are plain text.
- A portfolio badge is intentionally absent until the portfolio site exists.
