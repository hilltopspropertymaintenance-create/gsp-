import numpy as np
import pandas as pd
from models.ou_model import fit_ou_model, calculate_zscore, generate_ou_signal

# -----------------------------------
# Backtesting Engine for OU Strategy
# -----------------------------------

def load_metals_data(csv_path):
    """
    Load metals dataset (gold, silver, ratio).
    """
    df = pd.read_csv(csv_path, parse_dates=["date"])
    df = df.sort_values("date")
    df = df.dropna()
    return df


def run_backtest(df, entry_z=2.0, exit_z=0.5):
    """
    Run OU-based mean reversion backtest on gold/silver ratio.
    """

    # Fit OU model parameters
    params = fit_ou_model(df["ratio"])
    mu = params["mu"]
    sigma = params["sigma"]

    # Generate Z-scores
    df["zscore"] = calculate_zscore(df["ratio"], mu, sigma)

    # Generate signals
    df["signal"] = df["zscore"].apply(
        lambda z: generate_ou_signal(z, mu, sigma, entry_z, exit_z)
    )

    # Convert signals to numeric positions
    df["position"] = df["signal"].map({
        "LONG": 1,
        "SHORT": -1,
        "FLAT": 0,
        "HOLD": np.nan
    }).ffill().fillna(0)

    # Compute returns of the ratio
    df["ratio_return"] = np.log(df["ratio"] / df["ratio"].shift(1)).fillna(0)

    # Strategy returns
    df["strategy_return"] = df["position"].shift(1).fillna(0) * df["ratio_return"]

    # Equity curve
    df["equity"] = np.exp(df["strategy_return"].cumsum())

    # Performance metrics
    total_return = df["equity"].iloc[-1] - 1
    cagr = df["equity"].iloc[-1] ** (252 / len(df)) - 1
    vol = df["strategy_return"].std() * np.sqrt(252)
    sharpe = cagr / vol if vol != 0 else np.nan
    max_dd = (df["equity"].cummax() - df["equity"]).max()

    stats = {
        "Total Return": total_return,
        "CAGR": cagr,
        "Volatility": vol,
        "Sharpe Ratio": sharpe,
        "Max Drawdown": max_dd
    }

    return df, stats
Ctrl + S
