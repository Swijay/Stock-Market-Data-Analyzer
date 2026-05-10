import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def create_charts_folder():
    """
    Create outputs/charts folder.
    """

    os.makedirs("outputs/charts", exist_ok=True)


def plot_price_trend(df: pd.DataFrame, symbol: str):
    """
    Plot stock closing price trend.
    """

    create_charts_folder()

    plt.figure(figsize=(12, 6))
    plt.plot(df["Date"], df["Close"], label="Close Price")
    plt.title(f"{symbol} Stock Price Trend")
    plt.xlabel("Date")
    plt.ylabel("Close Price")
    plt.legend()
    plt.grid(True)

    output_path = f"outputs/charts/{symbol}_price_trend.png"
    plt.savefig(output_path, bbox_inches="tight")
    plt.close()

    print(f"Saved chart: {output_path}")


def plot_moving_averages(df: pd.DataFrame, symbol: str):
    """
    Plot close price with moving averages.
    """

    create_charts_folder()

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

    print(f"Saved chart: {output_path}")


def plot_return_distribution(df: pd.DataFrame, symbol: str):
    """
    Plot return distribution chart.
    """

    create_charts_folder()

    plt.figure(figsize=(10, 6))
    sns.histplot(df["Daily_Return"].dropna(), bins=40, kde=True)

    plt.title(f"{symbol} Daily Return Distribution")
    plt.xlabel("Daily Return")
    plt.ylabel("Frequency")

    output_path = f"outputs/charts/{symbol}_return_distribution.png"
    plt.savefig(output_path, bbox_inches="tight")
    plt.close()

    print(f"Saved chart: {output_path}")


def plot_volatility(df: pd.DataFrame, symbol: str):
    """
    Plot rolling volatility.
    """

    create_charts_folder()

    plt.figure(figsize=(12, 6))
    plt.plot(df["Date"], df["Volatility_20"], label="20-Day Rolling Volatility")

    plt.title(f"{symbol} Volatility Analysis")
    plt.xlabel("Date")
    plt.ylabel("Volatility")
    plt.legend()
    plt.grid(True)

    output_path = f"outputs/charts/{symbol}_volatility.png"
    plt.savefig(output_path, bbox_inches="tight")
    plt.close()

    print(f"Saved chart: {output_path}")


def generate_all_visualizations(df: pd.DataFrame, symbol: str):
    """
    Generate all project charts.
    """

    print("Generating visualizations...")

    plot_price_trend(df, symbol)
    plot_moving_averages(df, symbol)
    plot_return_distribution(df, symbol)
    plot_volatility(df, symbol)

    print("All charts generated successfully.")


if __name__ == "__main__":
    input_file = input("Enter analyzed CSV file path: ")
    symbol = input("Enter stock symbol: ").upper().strip()

    df = pd.read_csv(input_file)
    df["Date"] = pd.to_datetime(df["Date"])

    generate_all_visualizations(df, symbol)