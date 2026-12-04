# Integer-Valued Modeling of High-Frequency Prices
### How can we distinguish fleeting market movements from persistent price changes?

![Automated Python tests](https://github.com/Mads981h/applied_time_series_econometrics_project/actions/workflows/python-tests.yml/badge.svg)

**Collaborative academic project · Applied Time Series Econometrics (APTE) · Aarhus University · 2025**

**Original project authors:** Mads Thomns Kristensen and **Johannes Østergaard Andersen** (author confirmation). The original report and joint source have not been republished.  
**Python · Lévy processes · Trawl processes · Simulation · Monte Carlo · Statistical diagnostics**

> **The problem:** At high frequencies, observed financial prices include temporary microstructure effects as well as persistent changes. Standard continuous-price models can struggle to capture discrete signed jumps and their duration.
>
> **Our approach:** Study integer-valued processes built on a signed Poisson/Lévy basis and trawl functions, focusing on how transitory and permanent price components behave and how their parameters might be inferred.

![Conceptual decomposition of transient and permanent price moves](figures/trawl_concept.svg)

## 1. The original academic project

The report investigated an integer-valued model with a **fleeting component `L(A_t)`** and a **permanent component `L(B_t)`**. The project combined mathematical derivation, analytical moments, Monte Carlo experiments and empirical analysis of high-frequency prices.

| Element | Techniques used |
|---|---|
| Jump structure | Signed Poisson / Skellam-type jumps and a Lévy basis |
| Dependence | Exponential, sup-Gamma and sup-GIG trawl functions |
| Mathematical analysis | Mean, variance, autocorrelation and theoretical price dynamics |
| Simulations | Discrete price paths and transient/permanent components |
| Estimation | Investigations of moment-based parameter estimation |
| Empirical assessment | Sensitivity to tick-data cleaning, sampling and instrument choices |

**What we learned:** Model behaviour depended strongly on sample selection, parameter specification and data quality. The original report found that some simulations recovered theoretical dependence patterns, while parameter recovery, long-memory cases and empirical fits remained challenging.

These are **results from the original joint report**, not from the new script below.

## 2. A runnable Python example based on the original code

After reviewing the original exploratory notebook, I added a **new independently written, tested exponential-trawl demonstration**. It preserves the same core mathematical construction without copying the complete shared notebook or running its expensive time × event matrices.

- [`src/exponential_trawl.py`](src/exponential_trawl.py) — signed Poisson events, fleeting and permanent price changes, theoretical moments and sample/theoretical ACF.
- [`tests/test_exponential_trawl.py`](tests/test_exponential_trawl.py) — five tests.
- [Exponential-trawl methodology](docs/exponential-trawl-method.md) — formulas, performance improvement and assumptions.
- [Original notebook audit](docs/notebook-audit.md) — what the uploaded code contains and where it is exploratory or unfinished.

### Run locally

```bash
python -m pip install -r requirements.txt
python src/exponential_trawl.py --seed 42 --output figures/exponential_trawl_demo.svg
python -m unittest discover -s tests -v
```

With the default artificial parameters and seed 42, the local run generated 402 signed Poisson events. The transient-component **observed** mean was −0.040 (theoretical 0.000), while observed variance was 0.735 (theoretical 0.758). These are **simulation outputs, not findings from the APTE report or real financial data**.

### Why the implementation changed

The exploratory notebook often evaluated every signed jump against every timestamp in large matrices; two stored runs were interrupted. This new script uses a signed event's **entry and expiry times** and a cumulative difference array, which is much lighter on memory for the exponential trawl.

It currently **does not** reproduce the sup-Gamma/sup-GIG simulations, full moment-estimation exercises or the empirical results from the joint report.

### Python-generated simulation output

![Actual output from the standalone fictional exponential-trawl script](figures/exponential_trawl_demo.svg)

*Generated directly by the checked-in Python demonstration (seed 42). The panels show a fictional price path, its fleeting component, and the sample versus theoretical exponential-trawl ACF. **Not a plot of real high-frequency market observations.***

## 3. What this demonstrates

- **Mathematical modelling:** connect a model's assumptions to an interpretable price decomposition.
- **Programming:** translate stochastic-process definitions into executable simulation code.
- **Performance engineering:** identify an expensive algorithm and implement a more efficient equivalent for the exponential case.
- **Critical testing:** check model identities, reproducibility, parameter validity and theoretical moments.
- **Research integrity:** distinguish an exploratory notebook, a new simulation and findings reported by the original study.

## 4. Collaboration, provenance and publication status

This was a **joint university project with Johannes Østergaard Andersen**. Both original contributors are credited. The new demonstration was written separately for portfolio purposes. The original notebook is deliberately **not uploaded unchanged**: it contains unfinished estimation work and expensive/previously interrupted cells, and the original notebook has not yet been reviewed for publication as a complete codebase.

The original report's empirical analyses and other results are described for context only. **This repository is not a full reproduction of the 2025 research.**

- [Full notebook audit and limitations](docs/notebook-audit.md)
- [Possible next implementation steps](docs/implementation-roadmap.md)

**Repository is public.** The independent fictional demonstration and the original collaborative project are explicitly distinguished.


## The wider portfolio

**Numerical modelling and data quality:** simulate complex dynamics efficiently and critically examine whether assumptions match observed data.

This is one of four complementary case studies spanning **business analysis, data analytics, process automation and quantitative modelling**.

[Business process automation](https://github.com/Mads981h/business-process-automation) · [Mixed-frequency volatility forecasting](https://github.com/Mads981h/mixed-frequency-volatility-modeling) · [State-space pairs trading](https://github.com/Mads981h/state-space-pairs-trading)

All four portfolio cases are publicly available; see the linked projects above.
