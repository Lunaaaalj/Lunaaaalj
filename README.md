<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" alt="Eduardo Luna. Applied mathematics and data science, Tecnológico de Monterrey." width="100%">
</picture>

Quantitative modelling for operational decisions under uncertainty: spatial risk, resource allocation and stochastic planning. Undergraduate in Data Science and Mathematics at Tecnológico de Monterrey.

**Practice.** Raw data is immutable; every derived table and figure is regenerated from versioned code. Formulations are specified in LaTeX before implementation and, where tractable, validated against an exact solution. Solvers are written in C++; analysis and modelling in Python.

**Current work.** Chance-constrained optimisation and metaheuristics for reforestation planning; hierarchical Bayesian models for spatial count data; dataset distillation for convolutional networks.

### Methods by project

| Method | [GeoStats](https://github.com/Lunaaaalj/GeoStats) | [RefInit](https://github.com/Lunaaaalj/Stochastic_RefInit) | [Casa Monarca](https://github.com/Lunaaaalj/Optimizacion-de-recursos) | [GBM](https://github.com/Lunaaaalj/random_walk_simulator) | [CNN](https://github.com/Lunaaaalj/NeuralNetworksTeamEnvironment) | [MSED](https://github.com/Lunaaaalj/MSED) |
|---|:-:|:-:|:-:|:-:|:-:|:-:|
| Hierarchical Bayesian models | ● | | | | | |
| Spatial statistics | ● | | | | | |
| Mixed-integer programming | | ● | ● | | | |
| Chance constraints | | ● | | | | |
| Metaheuristics | | ● | | | | |
| Monte Carlo simulation | | | | ● | | |
| Differential equations | | | | | | ● |
| Regression | ● | | | | | ● |
| Deep learning | | | | | ● | |
| Implementation | Python | C++ | Python | Python | Python | Python |

**Libraries.** PyMC, statsmodels, scikit-learn, SciPy, pandas, GeoPandas, PySAL, Pyomo with GLPK, TensorFlow and Keras, Dear ImGui.\
**Tooling.** uv, CMake, Quarto, LaTeX, Jupyter, Streamlit, Weights & Biases, Neovim.

---

### GeoStats

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/fig1-geostats-dark.svg">
  <img src="assets/fig1-geostats-light.svg" alt="Hexagonal density map of traffic incidents in central Monterrey. Density concentrates along a central corridor; the highest-percentile cells are marked in red." width="100%">
</picture>

<sub>**Fig. 1.** Traffic incidents recorded by INEGI (ATUS), 2019–2024, aggregated to 1 km hexagonal cells over central Monterrey, from 379,294 geocoded records. Red cells are the top percentile (≥ 2,277 records each). Generated from the repository's processed data.</sub>

**Problem.** Identify where traffic risk concentrates across the 18 municipalities of the Monterrey metropolitan area, who bears its cost, and how predictable it is.\
**Method.** Reproducible INEGI pipeline to Parquet; 2,241-cell hexagonal grid; spatial autocorrelation; hierarchical model forecasting incidents per cell for 2027.\
**Stack.** Python, GeoPandas, PySAL, PyMC, statsmodels.\
**Output.** [Interactive presentation](https://geo-stats-three.vercel.app) and [model application](https://app-geo-eosin.vercel.app).

### Stochastic_RefInit

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/fig2-lattice-dark.svg">
  <img src="assets/fig2-lattice-light.svg" alt="Two staggered planting grids. Random species assignment produces 182 same-genus contacts; competition-aware assignment produces 57." width="100%">
</picture>

<sub>**Fig. 2.** Illustrative comparison on a staggered (tresbolillo) grid: ten species in four genera under equal quotas, assigned at random and by a greedy competition-aware rule. Red edges mark same-genus neighbours. The project itself solves this with a memetic algorithm and tabu search.</sub>

**Problem.** Reforest 30 polygons along the Dominica–Charcas transmission line (San Luis Potosí) with ten native species at 658 plants/ha: determine purchase quantities that meet the target with probability at least 1 − α within budget, and arrange species to minimise competition.\
**Method.** Chance-constrained purchasing model; memetic algorithm with tabu search for spatial arrangement, benchmarked against an exact integer program.\
**Stack.** C++, CMake, Dear ImGui and ImPlot desktop application; Python and LaTeX for analysis and reporting.\
**Output.** Planning tool for CONAFOR technicians. [Project site](https://stochastic-reforestation-initiative.vercel.app).

### Optimización de recursos, Casa Monarca

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/fig3-sparsity-dark.svg">
  <img src="assets/fig3-sparsity-light.svg" alt="Sparsity pattern of a mixed-integer program with 1,092 variables and 934 constraints, showing time-staged diagonal blocks." width="100%">
</picture>

<sub>**Fig. 3.** Nonzero structure of the mixed-integer program as formulated: 30 ingredients, 7 days, 3 meals, 12 dishes. Columns are variable blocks; rows are constraint families. Recipe coefficients are schematic; every other block follows the published constraints.</sub>

**Problem.** Minimise weekly food-purchasing cost for approximately 100 residents of a migrant shelter, subject to a fixed budget, commercial lot sizes, scheduled donations and inventory continuity.\
**Method.** Mixed-integer linear program with Big-M menu scheduling and inventory balance, solved with GLPK.\
**Stack.** Python, Pyomo, Streamlit, LaTeX.\
**Output.** [Web application](https://diseno-de-un-modelo-de-optimizacion-agrusbtims2qhtgdq75k6s.streamlit.app/) operated by shelter staff.

<details>
<summary><b>Further work</b></summary>
<br>

| Repository | Subject |
|---|---|
| [random_walk_simulator](https://github.com/Lunaaaalj/random_walk_simulator) | Vectorised Monte Carlo under geometric Brownian motion; VaR and CVaR |
| [NeuralNetworksTeamEnvironment](https://github.com/Lunaaaalj/NeuralNetworksTeamEnvironment) | 104-class image classification with distribution-matching dataset distillation |
| [MSED](https://github.com/Lunaaaalj/MSED) | Regression-derived ODE systems (RK4) for demographic and economic series |
| [snake_game](https://github.com/Lunaaaalj/snake_game), [cvector](https://github.com/Lunaaaalj/cvector) | C with ncurses; generic dynamic array |

</details>

---

### Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api?username=Lunaaaalj&show_icons=true&hide_border=true&bg_color=00000000&title_color=D3DAE3&text_color=8B96A5&icon_color=8FB8EC">
  <img height="165" src="https://github-readme-stats.vercel.app/api?username=Lunaaaalj&show_icons=true&hide_border=true&bg_color=00000000&title_color=1B2430&text_color=5B6675&icon_color=1D4E89" alt="GitHub statistics">
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com/?user=Lunaaaalj&hide_border=true&background=00000000&ring=8FB8EC&fire=F2766B&currStreakNum=D3DAE3&sideNums=D3DAE3&currStreakLabel=8FB8EC&sideLabels=8B96A5&dates=8B96A5&stroke=30363D">
  <img height="165" src="https://streak-stats.demolab.com/?user=Lunaaaalj&hide_border=true&background=00000000&ring=1D4E89&fire=A23B2A&currStreakNum=1B2430&sideNums=1B2430&currStreakLabel=1D4E89&sideLabels=5B6675&dates=5B6675&stroke=C9D1DA" alt="Contribution streak">
</picture>

### Contact

[![LinkedIn](https://img.shields.io/badge/LinkedIn-1D4E89?style=flat-square)](https://www.linkedin.com/in/angel-eduardo-luna-0b69223b8/)
[![Email](https://img.shields.io/badge/Email-1D4E89?style=flat-square)](mailto:lunaleija@outlook.com)

<sub>Figures are generated by [`assets/build.py`](assets/build.py).</sub>
