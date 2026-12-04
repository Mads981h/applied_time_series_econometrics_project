# Implementation roadmap — high-frequency price processes

## Original scope
Collaborative applied time-series econometrics project (2025) investigating integer-valued prices with fleeting and persistent components. The project employed a Lévy basis, squashed trawl functions, moment-based estimation, Monte Carlo simulation and cleaned tick-level financial data.

## Completed independent demonstration

The new [`src/exponential_trawl.py`](../src/exponential_trawl.py) is a runnable, signed-event simulation of the **exponential** trawl case with a separate fleeting and permanent component, theoretical moment calculations and ACF illustration. It replaces the exploratory time × events matrix computation with an event-entry/expiry algorithm. Five local tests passed.

See the [method description](exponential-trawl-method.md) and [original notebook audit](notebook-audit.md).

## Future extensions
1. Extend the independent code to **sup-Gamma and sup-GIG** boundaries with numerically stable lifetime calculations.
2. Run **multiple independent Monte Carlo replications**, documenting estimator sampling variability rather than displaying a histogram of one realization.
3. Confirm the moment-based estimation formulas, empirical time units and jump-count normalization before making quantitative parameter-recovery claims.
4. Introduce a simplified **synthetic tick-data cleaning** experiment with irregular timestamps and duplicates.
5. Analyse sampling-grid frequency sensitivity on fully artificial input.

This is a **teaching demonstration**, not an implementation of the complete original 2025 Lévy/trawl estimation framework.

## Key analytical lessons from the report
- Exponential, sup-Gamma and sup-GIG trawls provide different dependence structures.
- Simulation diagnostics can look reasonable while estimates remain sensitive to sample and parameter configuration.
- Long-memory parameter estimation was particularly challenging.
- In empirical work, the trading venue/instrument and tick-cleaning procedure mattered substantially.

## Co-authorship and publication
The original work was **jointly prepared with Johannes Østergaard Andersen** (author-confirmed attribution). The repository owner has confirmed it may be publicly presented with that credit. The original source and figures are still excluded pending technical and data-rights review. Never redistribute original licensed tick data.

*Current repository: original report-based case description + independently authored, tested exponential-trawl code. Unreviewed original shared notebook and licensed tick data remain excluded.*