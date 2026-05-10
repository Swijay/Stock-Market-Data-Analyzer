import os
import pandas as pd
import numpy as np


def calculate_risk_level(annualized_volatility):
    """
    Classifies risk level based on annualized volatility.
    """

    if annualized_volatility < 0.15:
        return "Low Risk"
    elif annualized_volatility < 0.30:
        return "Medium Risk"
    else:
        return "High Risk"


def calculate_max_drawdown(df):
    """
    Calculates maximum drawdown.

    Drawdown means how much the stock fell from its previous peak.
    """

    df["Running_Max"] = df["Close"].cummax()
    df["Drawdown"] = (df["Close"] - df["Running_Max"]) / df["Running_Max"]

    max_drawdown = df["Drawdown"].min()

    return max_drawdown


def perform_risk_analysis(input_file_path):
    """
    Performs return and volatility analysis on stock data.

    It calculates:
    - daily return
    - average daily return
    - cumulative return
    - volatility
    - annualized volatility
    - best day return
    - worst day return
    - maximum drawdown
    - risk level
    """

    print("Loading stock data with indicators...")

    if not os.path.exists(input_file_path):
        print(f"File not found: {input_file_path}")
        return None

    df = pd.read_csv(input_file_path)

    print("Data loaded successfully.")
    print(f"Dataset shape: {df.shape}")

    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    else:
        print("Date column not found.")
        return None

    if "Close" not in df.columns:
        print("Close column not found.")
        return None

    df = df.sort_values(by="Date")
    df = df.reset_index(drop=True)

    # Calculate Daily Return if not already present
    if "Daily_Return" not in df.columns:
        df["Daily_Return"] = df["Close"].pct_change()

    # Remove first NaN row from daily return
    df = df.dropna(subset=["Daily_Return"])

    # Return metrics
    average_daily_return = df["Daily_Return"].mean()
    best_day_return = df["Daily_Return"].max()
    worst_day_return = df["Daily_Return"].min()

    # Cumulative return
    first_close = df["Close"].iloc[0]
    last_close = df["Close"].iloc[-1]
    cumulative_return = (last_close - first_close) / first_close

    # Volatility
    daily_volatility = df["Daily_Return"].std()

    # Annualized volatility
    # 252 is commonly used because stock markets have about 252 trading days in a year
    annualized_volatility = daily_volatility * np.sqrt(252)

    # Maximum drawdown
    max_drawdown = calculate_max_drawdown(df)

    # Risk level
    risk_level = calculate_risk_level(annualized_volatility)

    # Price change
    price_change = last_close - first_close
    price_change_percent = cumulative_return * 100

    # Trend
    if last_close > first_close:
        trend = "Uptrend"
    elif last_close < first_close:
        trend = "Downtrend"
    else:
        trend = "Sideways"

    # Create final summary
    risk_summary = {
        "Start Date": df["Date"].min(),
        "End Date": df["Date"].max(),
        "First Close Price": round(first_close, 2),
        "Last Close Price": round(last_close, 2),
        "Price Change": round(price_change, 2),
        "Price Change %": round(price_change_percent, 2),
        "Average Daily Return %": round(average_daily_return * 100, 4),
        "Best Day Return %": round(best_day_return * 100, 4),
        "Worst Day Return %": round(worst_day_return * 100, 4),
        "Cumulative Return %": round(cumulative_return * 100, 2),
        "Daily Volatility %": round(daily_volatility * 100, 4),
        "Annualized Volatility %": round(annualized_volatility * 100, 2),
        "Maximum Drawdown %": round(max_drawdown * 100, 2),
        "Risk Level": risk_level,
        "Trend": trend,
    }

    print("\n========== RETURN AND VOLATILITY SUMMARY ==========")

    for key, value in risk_summary.items():
        print(f"{key}: {value}")

    # Create reports folder
    os.makedirs("data/reports", exist_ok=True)

    # Save report
    file_name = os.path.basename(input_file_path)

    output_file = os.path.join(
        "data",
        "reports",
        file_name.replace("_with_indicators.csv", "_risk_summary.csv")
    )

    summary_df = pd.DataFrame([risk_summary])
    summary_df.to_csv(output_file, index=False)

    print(f"\nRisk summary report saved at: {output_file}")

    # Save updated data with drawdown columns
    processed_output_file = os.path.join(
        "data",
        "processed",
        file_name.replace("_with_indicators.csv", "_risk_analysis.csv")
    )

    df.to_csv(processed_output_file, index=False)

    print(f"Processed risk analysis data saved at: {processed_output_file}")

    return risk_summary


if __name__ == "__main__":
    file_path = input("Enter indicator CSV file path: ")

    summary = perform_risk_analysis(file_path)

    if summary is not None:
        print("\nRisk analysis completed successfully.")