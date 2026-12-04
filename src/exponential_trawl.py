"""Independent, scalable adaptation of the exponential-trawl experiment.

This is educational code based on the method explored in the APTE notebook.
Original notebooks and co-authored code are not copied wholesale.
All simulated price changes and rates are artificial.
"""
from dataclasses import dataclass
from pathlib import Path
import argparse
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


@dataclass(frozen=True)
class TrawlParameters:
    lambda_positive: float = 0.7
    lambda_negative: float = 0.7
    decay: float = 1.2
    b: float = 0.35
    duration: float = 250.0
    burn_in: float = 25.0
    step: float = 0.1

    def __post_init__(self):
        if min(self.lambda_positive, self.lambda_negative) < 0:
            raise ValueError('Jump intensities must be nonnegative')
        if self.decay <= 0 or self.duration <= 0 or self.step <= 0:
            raise ValueError('Decay, duration and step must be positive')
        if not (0 <= self.b < 1):
            raise ValueError('0 <= b < 1 is required')
        if self.burn_in < 0:
            raise ValueError('Burn-in must be nonnegative')


def simulate(params=TrawlParameters(), seed=42):
    """Simulate signed Poisson jumps and split price into L(A_t) and L(B_t).

    Rather than building a (time_grid x jump_count) matrix, each event
    changes two cells in a difference array (birth and expiry). This reduces
    memory use from O(grid * jumps) to O(grid + jumps).

    Transient jumps enter A between height b and the exponential boundary;
    permanent jumps enter B for height < b and birth time >= 0.
    """
    rng = np.random.default_rng(seed)
    t = np.arange(0.0, params.duration + params.step / 2, params.step)
    count_rate = params.lambda_positive + params.lambda_negative
    if count_rate == 0:
        zeros = np.zeros(len(t), dtype=int)
        return {'time': t, 'fleeting': zeros.copy(), 'permanent': zeros.copy(),
                'price': zeros.copy(), 'n_events': 0}

    n = rng.poisson(count_rate * (params.duration + params.burn_in))
    born = rng.uniform(-params.burn_in, params.duration, n)
    heights = rng.uniform(0, 1, n)
    signs = np.where(rng.random(n) < params.lambda_positive / count_rate, 1, -1)

    # A_t: a signed event enters at birth, leaves when the moving trawl
    # boundary drops below its height. height == b has zero probability.
    is_fleeting = heights >= params.b
    transient_born = born[is_fleeting]
    transient_heights = heights[is_fleeting]
    transient_signs = signs[is_fleeting]
    lifetimes = -np.log(np.clip((transient_heights - params.b) /
                                  (1 - params.b), 1e-14, 1)) / params.decay
    start = np.searchsorted(t, transient_born, side='left')
    end = np.searchsorted(t, transient_born + lifetimes, side='left')
    diff_a = np.zeros(len(t) + 1, dtype=int)
    np.add.at(diff_a, start, transient_signs)
    np.add.at(diff_a, end, -transient_signs)
    fleeting = np.cumsum(diff_a[:-1])

    # B_t: a signed permanent price jump occurs once, after time zero.
    is_permanent = (heights < params.b) & (born >= 0)
    permanent_born = born[is_permanent]
    permanent_signs = signs[is_permanent]
    start_b = np.searchsorted(t, permanent_born, side='left')
    diff_b = np.zeros(len(t) + 1, dtype=int)
    np.add.at(diff_b, start_b, permanent_signs)
    permanent = np.cumsum(diff_b[:-1])

    return {'time': t, 'fleeting': fleeting, 'permanent': permanent,
            'price': fleeting + permanent, 'n_events': int(n)}


def theoretical_fleeting_moments(params):
    """Stationary infinite-past A_t mean and variance; finite burn-in approximates it."""
    area = (1 - params.b) / params.decay
    return (area * (params.lambda_positive - params.lambda_negative),
            area * (params.lambda_positive + params.lambda_negative))


def empirical_acf(y, max_lag):
    z = np.asarray(y, float) - np.mean(y)
    v = np.dot(z, z)
    if v == 0:
        return np.ones(max_lag + 1)
    return np.array([np.dot(z[:len(z) - h], z[h:]) / v
                     for h in range(max_lag + 1)])


def plot_demo(result, params, out_file):
    time = result['time']
    a = result['fleeting']
    b = result['permanent']
    acf = empirical_acf(a, 50)
    lags = np.arange(len(acf)) * params.step
    fig, axes = plt.subplots(3, 1, figsize=(10, 9), constrained_layout=True)
    axes[0].step(time, result['price'], where='post', label='Price = A + B', linewidth=1)
    axes[0].step(time, b, where='post', label='Permanent B', alpha=.7)
    axes[0].set(title='Simulated integer-valued price changes (fictional)', xlabel='Time', ylabel='Cumulative ticks')
    axes[0].legend(loc='upper left')
    axes[1].step(time, a, where='post', label='Fleeting A', linewidth=1)
    axes[1].set(xlabel='Time', ylabel='Transient ticks')
    axes[1].legend(loc='upper left')
    axes[2].plot(lags, acf, label='Sample ACF')
    axes[2].plot(lags, np.exp(-params.decay * lags), '--', label='Exponential theoretical ACF')
    axes[2].set(xlabel='Lag (simulation time)', ylabel='Autocorrelation', ylim=(-.2, 1.05))
    axes[2].legend()
    for ax in axes:
        ax.grid(alpha=.15)
    fig.savefig(out_file, bbox_inches='tight')
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--seed', type=int, default=42)
    parser.add_argument('--output', type=Path, default=Path('figures/exponential_trawl_demo.svg'))
    args = parser.parse_args()
    params = TrawlParameters()
    result = simulate(params, args.seed)
    mean, var = theoretical_fleeting_moments(params)
    print(f"Signed Poisson events: {result['n_events']}")
    print(f"A mean (observed / theory): {result['fleeting'].mean():.3f} / {mean:.3f}")
    print(f"A variance (observed / theory): {result['fleeting'].var():.3f} / {var:.3f}")
    args.output.parent.mkdir(exist_ok=True, parents=True)
    plot_demo(result, params, args.output)
    print(f"Figure: {args.output}")


if __name__ == '__main__':
    main()
