import os
import pandas as pd


def get_symbol_from_file(input_file_path):
    """
    Extracts stock symbol from file name.
    Example:
    data/processed/AAPL_1y_1d_risk_analysis.csv
    Output:
    AAPL
    """

    file_name = os.path.basename(input_file_path)
    symbol = file_name.split("_")[0]

    return symbol


def identify_trend(latest_row):
    """
    Identifies stock trend using Close price and moving averages.
    """

    close_price = latest_row["Close"]
    sma_20 = latest_row["SMA_20"]
    sma_50 = latest_row["SMA_50"]

    if close_price > sma_20 and sma_20 > sma_50:
        return "Strong Uptrend"

    elif close_price > sma_50:
        return "Uptrend"

    elif close_price < sma_20 and sma_20 < sma_50:
        return "Strong Downtrend"

    elif close_price < sma_50:
        return "Downtrend"

    else:
        return "Sideways"


def generate_signal(latest_row):
    """
    Generates BUY / SELL / HOLD signal using indicators.
    """

    sma_20 = latest_row["SMA_20"]
    sma_50 = latest_row["SMA_50"]
    rsi = latest_row["RSI"]
    macd = latest_row["MACD"]
    macd_signal = latest_row["MACD_Signal"]

    if sma_20 > sma_50 and rsi < 70 and macd > macd_signal:
        return "BUY"

    elif sma_20 < sma_50 or rsi > 70 or macd < macd_signal:
        return "SELL"

    else:
        return "HOLD"


def classify_rsi(rsi):
    """
    Classifies RSI condition.
    """

    if rsi > 70:
        return "Overbought"

    elif rsi < 30:
        return "Oversold"

    else:
        return "Neutral"


def classify_volatility(annualized_volatility):
    """
    Classifies risk level using annualized volatility percentage.
    """

    if annualized_volatility < 15:
        return "Low Risk"

    elif annualized_volatility < 30:
        return "Medium Risk"

    else:
        return "High Risk"


def create_final_insight(signal, trend, risk_level, rsi_condition):
    """
    Creates readable final insight.
    """

    insight = ""

    if signal == "BUY":
        insight += "The stock shows a positive technical setup based on moving averages and momentum indicators. "

    elif signal == "SELL":
        insight += "The stock currently shows weak or risky technical conditions based on the selected indicators. "

    else:
        insight += "The stock does not show a strong buy or sell condition at the moment. "

    insight += f"The current trend is identified as {trend}. "
    insight += f"The RSI condition is {rsi_condition}. "
    insight += f"The overall risk level is {risk_level}. "

    insight += (
        "This report is generated for educational analysis only and should not be considered financial advice."
    )

    return insight


def generate_stock_report(input_file_path):
    """
    Generates final stock analysis report.

    Input:
    - risk analysis CSV file

    Output:
    - final CSV report
    - final text report
    """

    print("Loading processed stock data...")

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

    required_columns = [
        "Close",
        "SMA_20",
        "SMA_50",
        "EMA_20",
        "RSI",
        "MACD",
        "MACD_Signal",
        "Daily_Return",
        "Cumulative_Return",
        "Volatility_20",
        "Drawdown",
    ]

    missing_columns = []

    for col in required_columns:
        if col not in df.columns:
            missing_columns.append(col)

    if missing_columns:
        print("Missing required columns:")
        print(missing_columns)
        print("Please run Phase 6 and Phase 7 again.")
        return None

    df = df.sort_values(by="Date")
    df = df.reset_index(drop=True)

    symbol = get_symbol_from_file(input_file_path)

    latest_row = df.iloc[-1]

    start_date = df["Date"].min()
    end_date = df["Date"].max()

    first_close = df["Close"].iloc[0]
    latest_close = latest_row["Close"]

    price_change = latest_close - first_close
    price_change_percent = (price_change / first_close) * 100

    average_daily_return = df["Daily_Return"].mean() * 100
    best_day_return = df["Daily_Return"].max() * 100
    worst_day_return = df["Daily_Return"].min() * 100
    cumulative_return = ((latest_close - first_close) / first_close) * 100

    daily_volatility = df["Daily_Return"].std() * 100
    annualized_volatility = daily_volatility * (252 ** 0.5)

    max_drawdown = df["Drawdown"].min() * 100

    trend = identify_trend(latest_row)
    signal = generate_signal(latest_row)
    rsi_condition = classify_rsi(latest_row["RSI"])
    risk_level = classify_volatility(annualized_volatility)

    final_insight = create_final_insight(
        signal=signal,
        trend=trend,
        risk_level=risk_level,
        rsi_condition=rsi_condition
    )

    report = {
        "Stock Symbol": symbol,
        "Start Date": start_date,
        "End Date": end_date,
        "Latest Close Price": round(latest_close, 2),
        "Price Change": round(price_change, 2),
        "Price Change %": round(price_change_percent, 2),
        "SMA 20": round(latest_row["SMA_20"], 2),
        "SMA 50": round(latest_row["SMA_50"], 2),
        "EMA 20": round(latest_row["EMA_20"], 2),
        "RSI": round(latest_row["RSI"], 2),
        "RSI Condition": rsi_condition,
        "MACD": round(latest_row["MACD"], 4),
        "MACD Signal": round(latest_row["MACD_Signal"], 4),
        "Average Daily Return %": round(average_daily_return, 4),
        "Best Day Return %": round(best_day_return, 4),
        "Worst Day Return %": round(worst_day_return, 4),
        "Cumulative Return %": round(cumulative_return, 2),
        "Daily Volatility %": round(daily_volatility, 4),
        "Annualized Volatility %": round(annualized_volatility, 2),
        "Maximum Drawdown %": round(max_drawdown, 2),
        "Risk Level": risk_level,
        "Trend": trend,
        "Final Signal": signal,
        "Final Insight": final_insight,
    }

    print("\n========== FINAL STOCK ANALYSIS REPORT ==========")

    for key, value in report.items():
        print(f"{key}: {value}")

    os.makedirs("data/reports", exist_ok=True)

    csv_report_path = os.path.join(
        "data",
        "reports",
        f"{symbol}_final_stock_report.csv"
    )

    text_report_path = os.path.join(
        "data",
        "reports",
        f"{symbol}_final_stock_report.txt"
    )

    report_df = pd.DataFrame([report])
    report_df.to_csv(csv_report_path, index=False)

    with open(text_report_path, "w", encoding="utf-8") as file:
        file.write("STOCK MARKET DATA ANALYZER\n")
        file.write("FINAL STOCK ANALYSIS REPORT\n")
        file.write("=" * 50)
        file.write("\n\n")

        for key, value in report.items():
            file.write(f"{key}: {value}\n")

        file.write("\n")
        file.write("=" * 50)
        file.write("\n")
        file.write("Disclaimer: This report is for educational purposes only. It is not financial advice.\n")

    print(f"\nCSV report saved at: {csv_report_path}")
    print(f"Text report saved at: {text_report_path}")

    return report


if __name__ == "__main__":
    file_path = input("Enter risk analysis CSV file path: ")

    final_report = generate_stock_report(file_path)

    if final_report is not None:
        print("\nFinal report generated successfully.")