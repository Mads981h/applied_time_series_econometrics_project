# Exponential trawl — a teaching example

## What problem does the model address?

A transaction price can move because of short-lived market microstructure effects and more persistent price changes. An integer-valued trawl construction is one model for that decomposition.

In the original APTE notebook, signed Poisson points (positive and negative jumps) are placed at times and heights. A transient trawl set selects some points and loses them as the boundary contracts. A permanent region retains jumps that occurred after time zero.

For nonnegative age `a`, the **exponential transient boundary** is

```text
g(a) = b + (1 - b) exp(-lambda * a),  0 <= b < 1, lambda > 0
```

The simulated price is

```text
P(t) = L(A_t) + L(B_t)
```

where `A_t` is the fleeting signed-jump component and `B_t` is the permanent component. The demonstration uses ±1 jumps only.

## Expected transient-component moments

With independent signed Poisson event rates `nu_plus` and `nu_minus`, the infinite-past stationary exponential trawl has

```text
E[L(A_t)]   = ((1-b)/lambda) (nu_plus - nu_minus)
Var[L(A_t)] = ((1-b)/lambda) (nu_plus + nu_minus)
Corr[L(A_t), L(A_{t+h})] = exp(-lambda * h)
```

A finite simulated history approximates these stationary moments after a burn-in period, but any individual realization exhibits sampling noise.

## Why this independent version is faster

The original exploratory code computed point-in-trawl membership for each time point and all Poisson events, creating time × event matrices.

For an exponential trawl, a transient event born at time `s` and height `u > b` expires after

```text
lifetime = -log((u-b)/(1-b)) / lambda
```

The demo therefore records an event at its entry time and an opposite event at its expiry time in an integer **difference array**, then computes cumulative sums. It does not have to evaluate all events against all timestamps. The difference-array storage is O(number of time points + number of events), excluding the search work for entry/expiry indices.

This is a **new engineering implementation of the method**, not an original code excerpt.

## Run

```bash
python -m pip install -r requirements.txt
python src/exponential_trawl.py --seed 42 --output figures/exponential_trawl_demo.svg
python -m unittest discover -s tests -v
```

The resulting figure contains the simulated total/long-run price processes, a separate fleeting component and the empirical versus theoretical ACF.

## Boundaries

- Only **exponential trawl**, not sup-Gamma or sup-GIG.
- Simulation uses only fictional signed points, **not real stock or futures data**.
- Does not reproduce APTE's full moment-based estimation, tick cleaning or empirically reported performance.
- Signed jump rates, decay and permanent-region fraction are fixed, not estimated.
- The 5 passing checks establish basic code behaviour, not universal statistical adequacy.
