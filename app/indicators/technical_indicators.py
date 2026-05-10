import os
import pandas as pd


def add_moving_averages(df):
    """
    Adds moving average columns:
    - SMA_20
    - SMA_50
    - EMA_20
    """

    df["SMA_20"] = df["Close"].rolling(window=20).mean()
    df["SMA_50"] = df["Close"].rolling(window=50).mean()
    df["EMA_20"] = df["Close"].ewm(span=20, adjust=False).mean()

    return df


def add_rsi(df, window=14):
    """
    Adds RSI indicator.
    RSI helps identify overbought and oversold conditions.
    """

    delta = df["Close"].diff()

    gain = delta.where(delta > 0, 0)
    loss = -delta.where(delta < 0, 0)

    avg_gain = gain.rolling(window=window).mean()
    avg_loss = loss.rolling(window=window).mean()

    rs = avg_gain / avg_loss
    df["RSI"] = 100 - (100 / (1 + rs))

    return df


def add_macd(df):
    """
    Adds MACD indicator:
    - MACD
    - MACD_Signal
    - MACD_Histogram
    """

    ema_12 = df["Close"].ewm(span=12, adjust=False).mean()
    ema_26 = df["Close"].ewm(span=26, adjust=False).mean()

    df["MACD"] = ema_12 - ema_26
    df["MACD_Signal"] = df["MACD"].ewm(span=9, adjust=False).mean()
    df["MACD_Histogram"] = df["MACD"] - df["MACD_Signal"]

    return df


def add_bollinger_bands(df, window=20):
    """
    Adds Bollinger Bands:
    - BB_Middle
    - BB_Upper
    - BB_Lower
    """

    df["BB_Middle"] = df["Close"].rolling(window=window).mean()
    rolling_std = df["Close"].rolling(window=window).std()

    df["BB_Upper"] = df["BB_Middle"] + (2 * rolling_std)
    df["BB_Lower"] = df["BB_Middle"] - (2 * rolling_std)

    return df


def add_returns_and_volatility(df):
    """
    Adds return and volatility columns:
    - Daily_Return
    - Cumulative_Return
    - Volatility_20
    """

    df["Daily_Return"] = df["Close"].pct_change()
    df["Cumulative_Return"] = (1 + df["Daily_Return"]).cumprod() - 1
    df["Volatility_20"] = df["Daily_Return"].rolling(window=20).std()

    return df


def calculate_all_indicators(input_file_path):
    """
    Loads cleaned stock CSV, calculates indicators,
    and saves new CSV with indicators.
    """

    print("Loading cleaned stock data...")

    if not os.path.exists(input_file_path):
        print(f"File not found: {input_file_path}")
        return None

    df = pd.read_csv(input_file_path)

    print("Cleaned data loaded successfully.")
    print(f"Original shape: {df.shape}")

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

    print("Calculating moving averages...")
    df = add_moving_averages(df)

    print("Calculating RSI...")
    df = add_rsi(df)

    print("Calculating MACD...")
    df = add_macd(df)

    print("Calculating Bollinger Bands...")
    df = add_bollinger_bands(df)

    print("Calculating returns and volatility...")
    df = add_returns_and_volatility(df)

    # Remove rows where indicators are not available because of rolling windows
    df = df.dropna()
    df = df.reset_index(drop=True)

    print("Indicator calculation completed.")
    print(f"Final shape after removing NaN rows: {df.shape}")

    os.makedirs("data/processed", exist_ok=True)

    file_name = os.path.basename(input_file_path)
    output_file = os.path.join(
        "data",
        "processed",
        file_name.replace("_cleaned.csv", "_with_indicators.csv")
    )

    df.to_csv(output_file, index=False)

    print(f"Indicator file saved at: {output_file}")

    return df


if __name__ == "__main__":
    file_path = input("Enter cleaned CSV file path: ")

    indicator_df = calculate_all_indicators(file_path)

    if indicator_df is not None:
        print("\nFirst 5 rows with indicators:")
        print(indicator_df.head())

        print("\nLast 5 rows with indicators:")
        print(indicator_df.tail())

        print("\nColumns created:")
        print(indicator_df.columns.tolist())