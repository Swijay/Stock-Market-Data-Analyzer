import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def create_output_folder():
    """
    Creates outputs/charts folder if it does not exist.
    """

    os.makedirs("outputs/charts", exist_ok=True)


def load_stock_data(input_file_path):
    """
    Loads processed stock data.
    """

    if not os.path.exists(input_file_path):
        print(f"File not found: {input_file_path}")
        return None

    df = pd.read_csv(input_file_path)

    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    else:
        print("Date column not found.")
        return None

    df = df.sort_values(by="Date")
    df = df.reset_index(drop=True)

    return df


def get_symbol_from_file(input_file_path):
    """
    Extracts symbol name from file name.
    Example:
    data/processed/AAPL_1y_1d_risk_analysis.csv
    Output:
    AAPL
    """

    file_name = os.path.basename(input_file_path)
    symbol = file_name.split("_")[0]

    return symbol


def plot_close_price(df, symbol):
    """
    Plots stock closing price.
    """

    plt.figure(figsize=(12, 6))
    plt.plot(df["Date"], df["Close"], label="Close Price")
    plt.title(f"{symbol} Closing Price")
    plt.xlabel("Date")
    plt.ylabel("Close Price")
    plt.legend()
    plt.grid(True)

    output_path = f"outputs/charts/{symbol}_close_price.png"
    plt.savefig(output_path, bbox_inches="tight")
    plt.close()

    print(f"Saved: {output_path}")


def plot_moving_averages(df, symbol):
    """
    Plots close price with moving averages.
    """

    plt.figure(figsize=(12, 6))
    plt.plot(df["Date"], df["Close"], label="Close Price")
    plt.plot(df["Date"], df["SMA_20"], label="SMA 20")
    plt.plot(df["Date"], df["SMA_50"], label="SMA 50")
    plt.plot(df["Date"], df["EMA_20"], label="EMA 20")

    plt.title(f"{symbol} Moving Average Analysis")
    plt.xlabel("Date")
    plt.ylabel("Price")
    plt.legend()
    plt.grid(True)

    output_path = f"outputs/charts/{symbol}_moving_averages.png"
    plt.savefig(output_path, bbox_inches="tight")
    plt.close()

    print(f"Saved: {output_path}")


def plot_daily_returns(df, symbol):
    """
    Plots daily returns.
    """

    plt.figure(figsize=(12, 6))
    plt.plot(df["Date"], df["Daily_Return"], label="Daily Return")
    plt.axhline(0, linestyle="--")

    plt.title(f"{symbol} Daily Returns")
    plt.xlabel("Date")
    plt.ylabel("Daily Return")
    plt.legend()
    plt.grid(True)

    output_path = f"outputs/charts/{symbol}_daily_returns.png"
    plt.savefig(output_path, bbox_inches="tight")
    plt.close()

    print(f"Saved: {output_path}")


def plot_volatility(df, symbol):
    """
    Plots rolling volatility.
    """

    plt.figure(figsize=(12, 6))
    plt.plot(df["Date"], df["Volatility_20"], label="20-Day Rolling Volatility")

    plt.title(f"{symbol} 20-Day Rolling Volatility")
    plt.xlabel("Date")
    plt.ylabel("Volatility")
    plt.legend()
    plt.grid(True)

    output_path = f"outputs/charts/{symbol}_volatility.png"
    plt.savefig(output_path, bbox_inches="tight")
    plt.close()

    print(f"Saved: {output_path}")


def plot_drawdown(df, symbol):
    """
    Plots drawdown.
    """

    if "Drawdown" not in df.columns:
        print("Drawdown column not found. Skipping drawdown chart.")
        return

    plt.figure(figsize=(12, 6))
    plt.plot(df["Date"], df["Drawdown"], label="Drawdown")
    plt.axhline(0, linestyle="--")

    plt.title(f"{symbol} Drawdown Analysis")
    plt.xlabel("Date")
    plt.ylabel("Drawdown")
    plt.legend()
    plt.grid(True)

    output_path = f"outputs/charts/{symbol}_drawdown.png"
    plt.savefig(output_path, bbox_inches="tight")
    plt.close()

    print(f"Saved: {output_path}")


def plot_rsi(df, symbol):
    """
    Plots RSI indicator.
    """

    plt.figure(figsize=(12, 6))
    plt.plot(df["Date"], df["RSI"], label="RSI")
    plt.axhline(70, linestyle="--", label="Overbought 70")
    plt.axhline(30, linestyle="--", label="Oversold 30")

    plt.title(f"{symbol} RSI Indicator")
    plt.xlabel("Date")
    plt.ylabel("RSI")
    plt.legend()
    plt.grid(True)

    output_path = f"outputs/charts/{symbol}_rsi.png"
    plt.savefig(output_path, bbox_inches="tight")
    plt.close()

    print(f"Saved: {output_path}")


def plot_macd(df, symbol):
    """
    Plots MACD and MACD signal line.
    """

    plt.figure(figsize=(12, 6))
    plt.plot(df["Date"], df["MACD"], label="MACD")
    plt.plot(df["Date"], df["MACD_Signal"], label="MACD Signal")
    plt.bar(df["Date"], df["MACD_Histogram"], label="MACD Histogram", alpha=0.4)

    plt.title(f"{symbol} MACD Indicator")
    plt.xlabel("Date")
    plt.ylabel("MACD")
    plt.legend()
    plt.grid(True)

    output_path = f"outputs/charts/{symbol}_macd.png"
    plt.savefig(output_path, bbox_inches="tight")
    plt.close()

    print(f"Saved: {output_path}")


def plot_bollinger_bands(df, symbol):
    """
    Plots Bollinger Bands.
    """

    plt.figure(figsize=(12, 6))
    plt.plot(df["Date"], df["Close"], label="Close Price")
    plt.plot(df["Date"], df["BB_Upper"], label="Upper Band")
    plt.plot(df["Date"], df["BB_Middle"], label="Middle Band")
    plt.plot(df["Date"], df["BB_Lower"], label="Lower Band")

    plt.title(f"{symbol} Bollinger Bands")
    plt.xlabel("Date")
    plt.ylabel("Price")
    plt.legend()
    plt.grid(True)

    output_path = f"outputs/charts/{symbol}_bollinger_bands.png"
    plt.savefig(output_path, bbox_inches="tight")
    plt.close()

    print(f"Saved: {output_path}")


def plot_correlation_heatmap(df, symbol):
    """
    Plots correlation heatmap for numeric columns.
    """

    numeric_df = df.select_dtypes(include=["int64", "float64"])

    plt.figure(figsize=(12, 8))
    sns.heatmap(numeric_df.corr(), annot=False, cmap="coolwarm")
    plt.title(f"{symbol} Correlation Heatmap")

    output_path = f"outputs/charts/{symbol}_correlation_heatmap.png"
    plt.savefig(output_path, bbox_inches="tight")
    plt.close()

    print(f"Saved: {output_path}")


def generate_all_charts(input_file_path):
    """
    Generates all charts from processed stock data.
    """

    create_output_folder()

    df = load_stock_data(input_file_path)

    if df is None:
        return

    symbol = get_symbol_from_file(input_file_path)

    required_columns = [
        "Date",
        "Close",
        "SMA_20",
        "SMA_50",
        "EMA_20",
        "Daily_Return",
        "Volatility_20",
        "RSI",
        "MACD",
        "MACD_Signal",
        "MACD_Histogram",
        "BB_Upper",
        "BB_Middle",
        "BB_Lower",
    ]

    missing_columns = []

    for col in required_columns:
        if col not in df.columns:
            missing_columns.append(col)

    if missing_columns:
        print("These required columns are missing:")
        print(missing_columns)
        print("Please run Phase 6 and Phase 7 again before visualization.")
        return

    print("\nGenerating charts...")

    plot_close_price(df, symbol)
    plot_moving_averages(df, symbol)
    plot_daily_returns(df, symbol)
    plot_volatility(df, symbol)
    plot_drawdown(df, symbol)
    plot_rsi(df, symbol)
    plot_macd(df, symbol)
    plot_bollinger_bands(df, symbol)
    plot_correlation_heatmap(df, symbol)

    print("\nAll charts generated successfully.")
    print("Check this folder: outputs/charts/")


if __name__ == "__main__":
    file_path = input("Enter risk analysis CSV file path: ")

    generate_all_charts(file_path)