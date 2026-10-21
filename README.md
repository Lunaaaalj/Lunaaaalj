<div align="center">

# Eduardo Luna

**Data Science & Applied Mathematics** · Tecnológico de Monterrey · Monterrey, MX

Stochastic optimization · Spatial & Bayesian statistics · Mathematical modeling

</div>

---

### About

I build quantitative models for real decisions: where traffic collisions concentrate in a city, how many plants to buy so a reforestation target is met under survival uncertainty, how a shelter should spend a fixed food budget.

- **How I work:** raw data is read-only, every result is regenerable from code, and the math is written down (LaTeX) before it is implemented.
- **Currently:** chance-constrained optimization and metaheuristics in C++, hierarchical Bayesian models for spatial data, and CNN training with dataset distillation.

---

### Tech Stack

| Area | Tools |
|---|---|
| **Languages** | Python · C++ · C · LaTeX · Lua |
| **Data & Statistics** | pandas · NumPy · SciPy · statsmodels · scikit-learn · PyMC |
| **Geospatial** | GeoPandas · PySAL (esda, libpysal) · contextily |
| **Optimization** | Pyomo · GLPK · MILP · memetic algorithms · tabu search |
| **Machine Learning** | TensorFlow · Keras · Weights & Biases · Kaggle |
| **Visualization & Apps** | Matplotlib · Streamlit · Dear ImGui / ImPlot · HTML/CSS decks |
| **Data Formats** | Parquet · Apache Arrow |
| **Tooling** | uv · CMake · Quarto · Jupyter · Git · Neovim · Vercel |

---

### Featured Projects

#### [GeoStats](https://github.com/Lunaaaalj/GeoStats) — Where is it dangerous to move in Monterrey?
Geostatistical analysis of **379,294 traffic incidents** (INEGI ATUS, 2019–2024) across the 18 municipalities of the Monterrey metro area, binned into **2,241 one-km hexagons**, with a hierarchical model forecasting incidents per zone for 2027.
- **Stack:** Python, GeoPandas, PySAL, PyMC, statsmodels, Parquet, uv
- **What sets it apart:** a reproducible pipeline (raw → processed → model) plus spatial autocorrelation analysis, not just maps.
- [Interactive presentation](https://geo-stats-three.vercel.app) · [Model app](https://app-geo-eosin.vercel.app)

#### [Stochastic_RefInit](https://github.com/Lunaaaalj/Stochastic_RefInit) — Stochastic optimization for reforestation
Decision tool for reforesting 30 polygons along a transmission line in San Luis Potosí with 10 native species: **how much to buy** (purchase plus expected replacement cost, met with probability ≥ 1 − α under a budget) and **how to arrange** species in a staggered grid to minimize competition between neighboring plants.
- **Stack:** C++, CMake, Dear ImGui + ImPlot, Python, LaTeX
- **What sets it apart:** a memetic algorithm with tabu search, benchmarked against an exact integer-programming model, inside a desktop GUI built for CONAFOR planners.
- [Project site](https://stochastic-reforestation-initiative.vercel.app)

#### [Optimizacion-de-recursos](https://github.com/Lunaaaalj/Optimizacion-de-recursos) — MILP for a migrant shelter
Mixed-integer linear program that minimizes weekly food purchasing cost for ~100 people at Casa Monarca (30 ingredients × 7 days × 3 meals), with inventory balance, commercial lot sizes, scheduled donations and a hard budget.
- **Stack:** Python, Pyomo, GLPK, Streamlit, LaTeX
- **What sets it apart:** a formal model for a real nonprofit, deployed as a Streamlit app that staff can run.
- [Live app](https://diseno-de-un-modelo-de-optimizacion-agrusbtims2qhtgdq75k6s.streamlit.app/)

<details>
<summary><b>More work</b></summary>

- [random_walk_simulator](https://github.com/Lunaaaalj/random_walk_simulator): vectorized Monte Carlo GBM simulator with VaR / CVaR risk metrics (NumPy, SciPy)
- [NeuralNetworksTeamEnvironment](https://github.com/Lunaaaalj/NeuralNetworksTeamEnvironment): CNN classification of 104 flower classes with Distribution-Matching dataset distillation (TensorFlow/Keras)
- [MSED](https://github.com/Lunaaaalj/MSED): regression-derived ODE models (RK4) of population, health and tourism dynamics in Chile and Mexico
- [snake_game](https://github.com/Lunaaaalj/snake_game) · [cvector](https://github.com/Lunaaaalj/cvector): C and ncurses projects

</details>

---

### GitHub Stats

<!-- Placeholders: these widgets render live once pushed. Swap the theme or host your own instance of github-readme-stats if the public one is rate-limited. -->
<div align="center">

<img height="165" src="https://github-readme-stats.vercel.app/api?username=Lunaaaalj&show_icons=true&hide_border=true&count_private=true" alt="GitHub stats" />
<img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=Lunaaaalj&layout=compact&hide_border=true&hide=jupyter%20notebook,html" alt="Top languages" />

<img src="https://streak-stats.demolab.com/?user=Lunaaaalj&hide_border=true" alt="GitHub streak" />

</div>

---

### Contact

<!-- TODO: replace YOUR-LINKEDIN-HANDLE and YOUR-PORTFOLIO-URL -->
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/YOUR-LINKEDIN-HANDLE)
[![Portfolio](https://img.shields.io/badge/Portfolio-111111?style=flat-square&logo=vercel&logoColor=white)](https://YOUR-PORTFOLIO-URL)
[![Email](https://img.shields.io/badge/Email-D14836?style=flat-square&logo=gmail&logoColor=white)](mailto:A00842657@tec.mx)
