# Original APTE notebook — source audit

**Source inspected:** `APTE_Project_Code (3).ipynb` (18 cells: 16 code and 2 Markdown). This is the author's supplied original project material; it is **not** posted in this repository unchanged.

## What the actual notebook contains

| Section/cells | Observed content |
|---|---|
| 0–1 | Signed Skellam jump generator; exponential, sup-Gamma and sup-GIG trawl boundary functions; theoretical mean/variance functions |
| 2–6 | Exponential trawl samples: signed Poisson jumps, fleeting trawl `A_t`, permanent `B_t`, plots and ACF check |
| 7–8 | sup-Gamma trawl demonstration |
| 9–10 | sup-GIG trawl demonstration using SciPy modified Bessel function |
| 11–17 | Monte Carlo experiments, sampling-frequency calculations and attempts to estimate `b`, `lambda` and signed jump rates |

The notebook is an **exploratory research artifact**, not a clean, self-contained publication script.

## Issues to resolve before sharing the entire original notebook

- Two stored notebook outputs show **KeyboardInterrupt** (cells 3 and 7), reflecting computationally heavy paths, not successful completed runs.
- Several experiments construct very large time-grid × event matrices (up to one million grid points and thousands of jumps), creating large computational and memory costs.
- The Monte Carlo cell currently sets `N_sim = 1`. Its plots of the distribution of parameter estimates therefore cannot support a broad Monte Carlo sampling-distribution conclusion.
- The moment-estimation code contains exploratory placeholders (`sum_a = 1`), alternative normalization choices, and comments questioning whether the time scale and count denominators are correct.
- One estimation alternative uses `deltas[1]` inside a loop over `delta`, making the sampling grid invariant to the intended delta. This requires review before quantitative estimation claims.
- The notebook uses global variables and execution-order dependencies across cells, including reused `b`, `lambda`, jump lists and gridding parameters.
- Two stored runs were interrupted, so the complete raw notebook **has not been verified by clean, sequential execution**.
- The notebook contains collaborative university-project material. **Johannes Østergaard Andersen is credited as co-author**; the repository owner has confirmed the APTE project may be shared. Full original material still requires a separate content/data-license review before upload.

## What the new GitHub example does

[`src/exponential_trawl.py`](../src/exponential_trawl.py) is **new independent educational code**, inspired by the documented exponential-trawl setup.

It preserves the core design:
- signed Poisson jump arrivals with rates `lambda_positive` and `lambda_negative`;
- `g(a) = b + (1-b)exp(-lambda a)` for the transient trawl boundary;
- fleeting `L(A_t)` and permanent `L(B_t)` components;
- integer-valued combined simulated price;
- theoretical fleeting-component mean, variance and exponential ACF.

It **does not claim to implement** the original joint estimation study, or the sup-Gamma/sup-GIG simulations. It uses efficient event-entry/expiry accounting in place of memory-intensive matrix evaluation.

## Test status

Five unit checks passed locally (decomposition, determinism, zero rates, theoretical moment calculations and input validation). An example run with synthetic inputs and seed 42 yielded:
- signed Poisson events: **402**;
- fleeting mean: **−0.040**, theoretical mean: **0.000**;
- fleeting variance: **0.735**, theoretical variance: **0.758**.

Those values are **synthetic demonstrations**, not estimates from the original APTE report or real tick data.

## Follow-on options

1. Preserve clear credit for **Johannes Østergaard Andersen** and review the original joint files for data licensing and publication suitability.
2. Refactor and test a standalone **sup-Gamma** simulation.
3. Add a carefully checked theoretical moment/ACF Monte Carlo, with more than one replication and well-defined sampling periods.
4. Only then revisit moment-based parameter estimation with validated time units and denominators.
