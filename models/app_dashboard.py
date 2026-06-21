import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from config.settings import (
    METALS_CSV_PATH,
    DEFAULT_ENTRY_Z,
    DEFAULT_EXIT_Z
)
from backtesting.backtest_engine import load_metals_data, run_backtest
from live.data_feed import get_live_ratio


st.set_page_config(page_title="Precious Metals OU Dashboard", layout="wide")


def main():
    st.title("Precious Metals OU Trading Dashboard")

    # Sidebar controls
    st.sidebar.header("Backtest Settings")
    entry_z = st.sidebar.slider("Entry Z-score", 1.0, 4.0, float(DEFAULT_ENTRY_Z), 0.1)
    exit_z = st.sidebar.slider("Exit Z-score", 0.1, 2.0, float(DEFAULT_EXIT_Z), 0.1)

    st.sidebar.header("Actions")
    run_bt = st.sidebar.button("Run Backtest")
    show_live = st.sidebar.button("Get Live Ratio")

    # Live ratio section
    st.subheader("Live Gold/Silver Ratio")
    if show_live:
        try:
            ratio = get_live_ratio()
            st.metric("Live Gold/Silver Ratio", f"{ratio:.2f}")
        except Exception as e:
            st.error(f"Error fetching live ratio: {e}")

    st.markdown("---")

    # Backtest section
    st.subheader("OU Backtest on Historical Data")

    if run_bt:
        with st.spinner("Running backtest..."):
            df = load_metals_data(METALS_CSV_PATH)
            results_df, stats = run_backtest(df, entry_z=entry_z, exit_z=exit_z)

        # Stats
        st.write("### Performance Statistics")
        stats_df = pd.DataFrame(stats, index=["Value"]).T
        st.table(stats_df)

        # Equity curve
        st.write("### Equity Curve")
        fig, ax = plt.subplots(figsize=(10, 4))
        ax.plot(results_df["date"], results_df["equity"], label="Equity")
        ax.set_xlabel("Date")
        ax.set_ylabel("Equity")
        ax.legend()
        st.pyplot(fig)

        # Optional: show last few rows
        st.write("### Last 10 Backtest Rows")
        st.dataframe(results_df.tail(10))


if __name__ == "__main__":
    main()

Ctrl + S
ls 