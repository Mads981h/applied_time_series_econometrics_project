# Implementation roadmap — high-frequency price processes

## Original scope
Collaborative applied time-series econometrics project (2025) investigating integer-valued prices with fleeting and persistent components. The project employed a Lévy basis, squashed trawl functions, moment-based estimation, Monte Carlo simulation and cleaned tick-level financial data.

## Planned independent demonstration
1. Generate a **synthetic integer-valued price process** with transient and permanent jumps.
2. Show that fleeting movements can create short-lived autocorrelation/microstructure effects.
3. Compare the behaviour of one elementary (exponential) trawl with a persistent baseline.
4. Simulate repeated samples and illustrate parameter uncertainty.
5. Introduce a simplified data-cleaning experiment: irregular timestamps, duplicates or missing prices, with fully artificial input.
6. Visualise how grid frequency and cleaning can affect calculated moments.

This is a **teaching demonstration**, not an implementation of the complete original 2025 Lévy/trawl estimation framework.

## Key analytical lessons from the report
- Exponential, sup-Gamma and sup-GIG trawls provide different dependence structures.
- Simulation diagnostics can look reasonable while estimates remain sensitive to sample and parameter configuration.
- Long-memory parameter estimation was particularly challenging.
- In empirical work, the trading venue/instrument and tick-cleaning procedure mattered substantially.

## Co-authorship and publication
The original work was **jointly prepared**. The report's cover and running headers disagree about the other author's surname; confirm the correct name and receive consent before adding original code/graphs or the full report. Never share original licensed tick data as part of this demo.

*Current repository: case description + plan; code and original assets still awaiting review.*