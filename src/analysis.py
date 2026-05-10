import os
import pandas as pd
import numpy as np


def calculate_daily_returns(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate daily returns.

    Formula:
    Daily Return = Today's Close / Yesterday's Close - 1
    """

    df["Daily_Return"] = df["Close"].pct_change()
    return df


def calculate_moving_averages(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate moving averages.

    SMA_20 = 20-day simple moving average
    SMA_50 = 50-day simple moving average
    EMA_20 = 20-day exponential moving average
    """

    df["SMA_20"] = df["Close"].rolling(window=20).mean()
    df["SMA_50"] = df["Close"].rolling(window=50).mean()
    df["EMA_20"] = df["Close"].ewm(span=20, adjust=False).mean()

    return df


def calculate_volatility(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate volatility using daily returns.

    Volatility_20 = 20-day rolling volatility
    """

    df["Volatility_20"] = df["Daily_Return"].rolling(window=20).std()

    return df


def analyze_high_low_prices(df: pd.DataFrame) -> dict:
    """
    Analyze highest and lowest stock prices.
    """

    highest_close = df["Close"].max()
    lowest_close = df["Close"].min()

    highest_close_date = df.loc[df["Close"].idxmax(), "Date"]
    lowest_close_date = df.loc[df["Close"].idxmin(), "Date"]

    return {
        "Highest Close Price": round(highest_close, 2),
        "Highest Close Date": highest_close_date,
        "Lowest Close Price": round(lowest_close, 2),
        "Lowest Close Date": lowest_close_date,
    }


def identify_trend(df: pd.DataFrame) -> str:
    """
    Identify simple trend based on first and last closing price.
    """

    first_close = df["Close"].iloc[0]
    last_close = df["Close"].iloc[-1]

    if last_close > first_close:
        return "Uptrend"
    elif last_close < first_close:
        return "Downtrend"
    else:
        return "Sideways"


def calculate_summary_metrics(df: pd.DataFrame) -> dict:
    """
    Calculate final summary metrics.
    """

    first_close = df["Close"].iloc[0]
    last_close = df["Close"].iloc[-1]

    price_change = last_close - first_close
    price_change_percent = (price_change / first_close) * 100

    average_daily_return = df["Daily_Return"].mean() * 100
    best_day_return = df["Daily_Return"].max() * 100
    worst_day_return = df["Daily_Return"].min() * 100

    daily_volatility = df["Daily_Return"].std() * 100
    annualized_volatility = daily_volatility * np.sqrt(252)

    trend = identify_trend(df)
    high_low = analyze_high_low_prices(df)

    summary = {
        "Start Date": df["Date"].min(),
        "End Date": df["Date"].max(),
        "First Close Price": round(first_close, 2),
        "Last Close Price": round(last_close, 2),
        "Price Change": round(price_change, 2),
        "Price Change %": round(price_change_percent, 2),
        "Average Daily Return %": round(average_daily_return, 4),
        "Best Day Return %": round(best_day_return, 4),
        "Worst Day Return %": round(worst_day_return, 4),
        "Daily Volatility %": round(daily_volatility, 4),
        "Annualized Volatility %": round(annualized_volatility, 2),
        "Trend": trend,
    }

    summary.update(high_low)

    return summary


def run_analysis(df: pd.DataFrame, symbol: str) -> tuple[pd.DataFrame, dict]:
    """
    Run complete analysis pipeline.
    """

    print("Running stock analysis...")

    df = calculate_daily_returns(df)
    df = calculate_moving_averages(df)
    df = calculate_volatility(df)

    # Remove rows with NaN values caused by rolling calculations
    df = df.dropna().reset_index(drop=True)

    summary = calculate_summary_metrics(df)

    os.makedirs("outputs/csv_outputs", exist_ok=True)

    output_file = f"outputs/csv_outputs/{symbol}_analyzed_data.csv"
    df.to_csv(output_file, index=False)

    print(f"Analyzed data saved at: {output_file}")

    return df, summary


if __name__ == "__main__":
    input_file = input("Enter cleaned CSV file path: ")
    symbol = input("Enter stock symbol: ").upper().strip()

    df = pd.read_csv(input_file)
    df["Date"] = pd.to_datetime(df["Date"])

    analyzed_df, summary = run_analysis(df, symbol)

    print("\nAnalysis Summary:")
    for key, value in summary.items():
        print(f"{key}: {value}")