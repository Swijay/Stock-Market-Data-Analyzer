import sys
import os

# Allow Streamlit file to import from src folder
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from src.data_collection import get_stock_data
from src.data_cleaning import clean_stock_data
from src.analysis import run_analysis
from src.report_generator import create_final_insight


st.set_page_config(
    page_title="Stock Market Data Analyzer",
    page_icon="📈",
    layout="wide"
)


st.title("📈 Stock Market Data Analyzer")
st.write("Analyze stock price movement, returns, moving averages, volatility, and generate final insights.")

st.warning("This dashboard is for educational analysis only. It is not financial advice.")


# Sidebar inputs
st.sidebar.header("Input Settings")

symbol = st.sidebar.text_input("Enter Stock Symbol", value="AAPL")

period = st.sidebar.selectbox(
    "Select Period",
    ["3mo", "6mo", "1y", "2y", "5y"],
    index=2
)

interval = st.sidebar.selectbox(
    "Select Interval",
    ["1d", "1wk", "1mo"],
    index=0
)

uploaded_file = st.sidebar.file_uploader("Optional: Upload CSV file", type=["csv"])

analyze_button = st.sidebar.button("Analyze Stock")


def plot_price_chart(df, symbol):
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(df["Date"], df["Close"], label="Close Price")
    ax.set_title(f"{symbol} Price Trend")
    ax.set_xlabel("Date")
    ax.set_ylabel("Close Price")
    ax.legend()
    ax.grid(True)
    return fig


def plot_moving_average_chart(df, symbol):
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(df["Date"], df["Close"], label="Close Price")
    ax.plot(df["Date"], df["SMA_20"], label="SMA 20")
    ax.plot(df["Date"], df["SMA_50"], label="SMA 50")
    ax.plot(df["Date"], df["EMA_20"], label="EMA 20")
    ax.set_title(f"{symbol} Moving Average Analysis")
    ax.set_xlabel("Date")
    ax.set_ylabel("Price")
    ax.legend()
    ax.grid(True)
    return fig


def plot_return_distribution_chart(df, symbol):
    fig, ax = plt.subplots(figsize=(10, 5))
    sns.histplot(df["Daily_Return"].dropna(), bins=40, kde=True, ax=ax)
    ax.set_title(f"{symbol} Return Distribution")
    ax.set_xlabel("Daily Return")
    ax.set_ylabel("Frequency")
    return fig


def plot_volatility_chart(df, symbol):
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(df["Date"], df["Volatility_20"], label="20-Day Volatility")
    ax.set_title(f"{symbol} Volatility Analysis")
    ax.set_xlabel("Date")
    ax.set_ylabel("Volatility")
    ax.legend()
    ax.grid(True)
    return fig


if analyze_button:
    try:
        with st.spinner("Fetching and analyzing stock data..."):

            if uploaded_file is not None:
                raw_df = pd.read_csv(uploaded_file)
            else:
                raw_df = get_stock_data(symbol=symbol, period=period, interval=interval)

            cleaned_df = clean_stock_data(raw_df)

            analyzed_df, summary = run_analysis(cleaned_df, symbol.upper())

            final_insight = create_final_insight(summary)

        st.success("Analysis completed successfully!")

        st.subheader("Summary Metrics")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("First Close", summary["First Close Price"])

        with col2:
            st.metric("Last Close", summary["Last Close Price"])

        with col3:
            st.metric("Price Change %", f'{summary["Price Change %"]}%')

        with col4:
            st.metric("Trend", summary["Trend"])

        col5, col6, col7, col8 = st.columns(4)

        with col5:
            st.metric("Avg Daily Return %", summary["Average Daily Return %"])

        with col6:
            st.metric("Daily Volatility %", summary["Daily Volatility %"])

        with col7:
            st.metric("Annual Volatility %", summary["Annualized Volatility %"])

        with col8:
            st.metric("Highest Close", summary["Highest Close Price"])

        st.subheader("Final Insight")
        st.info(final_insight)

        st.subheader("Price Trend Chart")
        st.pyplot(plot_price_chart(analyzed_df, symbol.upper()))

        st.subheader("Moving Average Chart")
        st.pyplot(plot_moving_average_chart(analyzed_df, symbol.upper()))

        st.subheader("Return Distribution Chart")
        st.pyplot(plot_return_distribution_chart(analyzed_df, symbol.upper()))

        st.subheader("Volatility Chart")
        st.pyplot(plot_volatility_chart(analyzed_df, symbol.upper()))

        st.subheader("Analyzed Data")
        st.dataframe(analyzed_df.tail(50), use_container_width=True)

        csv_data = analyzed_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download Analyzed CSV",
            data=csv_data,
            file_name=f"{symbol.upper()}_analyzed_data.csv",
            mime="text/csv"
        )

        report_df = pd.DataFrame([summary])
        report_csv = report_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download Summary Report CSV",
            data=report_csv,
            file_name=f"{symbol.upper()}_summary_report.csv",
            mime="text/csv"
        )

    except Exception as e:
        st.error(f"Error: {e}")
        st.info("Check stock symbol or CSV format. For Indian stocks, use .NS like RELIANCE.NS or TCS.NS.")

else:
    st.info("Enter stock symbol from sidebar and click Analyze Stock.")

    st.write("Example US stocks: AAPL, MSFT, TSLA, NVDA")
    st.write("Example Indian stocks: RELIANCE.NS, TCS.NS, INFY.NS, HDFCBANK.NS")