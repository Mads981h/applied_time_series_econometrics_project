# Integer-Valued Modeling of High-Frequency Prices
#### Applied Time Series Econometrics · Aarhus University · 2025

**Collaborative academic project:** a quantitative investigation of fleeting and persistent movements in high-frequency market prices.

## Problem → Method → Result

### The challenge
Tick-level financial prices move in discrete increments, occur at irregular times and often show short-lived fluctuations associated with market microstructure. Smooth-price models can miss these effects.

### Technical approach
We investigated **integer-valued price processes** constructed from a Lévy basis and trawl processes to distinguish fleeting from permanent price movements.

The project considered **exponential, sup-Gamma and sup-GIG trawl functions** and combined:
- theoretical cumulants and autocorrelation structures;
- moment-based inference;
- **Monte Carlo** assessment of parameter estimation;
- empirical analysis of cleaned high-frequency trade data;
- diagnostics of sensitivity to sampling frequency and exchange/instrument selection.

### Findings and judgement
Simulation results captured several expected properties, but **long-memory cases and parameter recovery were more difficult**. Empirical fit varied by instrument, trading venue and cleaning decisions. Some individual-stock samples produced boundary estimates for permanence, while alternative samples including E-mini futures gave more informative fits.

**Practical conclusion:** The underlying data-generating process, market microstructure and cleaning choices can matter as much as model sophistication.

## What this demonstrates
High-frequency data processing · Monte Carlo simulation · Statistical estimation · Data cleaning · Model limitations · Explaining ambiguous results

## Collaboration, ownership and status
This was a **joint university project**. Before making the repository public or adding the original report, code or figures, the collaborator's preferred name and permission to share joint material should be confirmed. The scanned report has inconsistent co-author surnames between the cover and running header, so this README intentionally avoids guessing.

This repository currently provides a **report-based case**, not a runnable reproduction. See [implementation roadmap](docs/implementation-roadmap.md). All research claims refer to the 2025 original project, not to new simulations.

*Source: “Integer-valued modeling of high-frequency prices”, Applied Time Series Econometrics project (2025).*