import numpy as np
import pandas as pd

# -----------------------------------
# Ornstein–Uhlenbeck Model Functions
# -----------------------------------

def fit_ou_model(series):
    """
    Estimate OU parameters (theta, mu, sigma) from a price or ratio series.
    """
    x = series.values
    dx = np.diff(x)

    x_lag = x[:-1]
    theta = -np.polyfit(x_lag, dx, 1)[0]
    mu = np.mean(x)
    sigma = np.std(dx)

    return {
        "theta": theta,
        "mu": mu,
        "sigma": sigma
    }


def simulate_ou_paths(theta, mu, sigma, x0, steps=252, paths=10):
    """
    Generate simulated OU paths for visualisation or stress testing.
    """
    dt = 1 / 252
    sims = np.zeros((steps, paths))
    sims[0] = x0

    for t in range(1, steps):
        sims[t] = sims[t-1] + theta * (mu - sims[t-1]) * dt + sigma * np.sqrt(dt) * np.random.randn(paths)

    return sims


def calculate_zscore(series, mu, sigma):
    """
    Compute Z-score for mean reversion signals.
    """
    return (series - mu) / sigma


def generate_ou_signal(latest_ratio, mu, sigma, entry_z=2.0, exit_z=0.5):
    """
    Generate trading signals based on OU Z-score thresholds.
    Returns: 'LONG', 'SHORT', 'FLAT', or 'HOLD'
    """
    z = (latest_ratio - mu) / sigma

    if z > entry_z:
        return "SHORT"   # ratio too high → short ratio (long silver, short gold)
    elif z < -entry_z:
        return "LONG"    # ratio too low → long ratio (long gold, short silver)
    elif abs(z) < exit_z:
        return "FLAT"    # exit positions
    else:
        return "HOLD"    # maintain current position
Ctrl + S
