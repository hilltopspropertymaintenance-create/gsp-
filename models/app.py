import pandas as pd

from config.settings import (
    METALS_CSV_PATH,
    DEFAULT_ENTRY_Z,
    DEFAULT_EXIT_Z
)

from backtesting.backtest_engine import load_metals_data, run_backtest


# -----------------------------------
# Main Application Orchestrator
# -----------------------------------

def main():
    print("Loading metals data...")
    df = load_metals_data(METALS_CSV_PATH)

    print("Running OU backtest...")
    results_df, stats = run_backtest(
        df,
        entry_z=DEFAULT_ENTRY_Z,
        exit_z=DEFAULT_EXIT_Z
    )

    print("\nBacktest Complete\n")
    print("Performance Statistics:")
    for key, value in stats.items():
        print(f"{key}: {value}")

    # Save results
    results_df.to_csv("backtest_results.csv", index=False)
    print("\nBacktest results saved to backtest_results.csv")


if __name__ == "__main__":
    main()
