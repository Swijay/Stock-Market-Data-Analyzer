import os
import pandas as pd
import yfinance as yf


def fetch_stock_data(symbol: str, period: str = "1y", interval: str = "1d") -> pd.DataFrame:
    """
    Fetch historical stock data from Yahoo Finance using yfinance.

    Parameters:
        symbol: Stock ticker symbol, example AAPL, TSLA, RELIANCE.NS
        period: Time period, example 6mo, 1y, 2y, 5y
        interval: Data interval, example 1d, 1wk, 1mo

    Returns:
        Pandas DataFrame containing stock data
    """

    symbol = symbol.upper().strip()

    print(f"Fetching data for {symbol} from Yahoo Finance...")

    stock = yf.Ticker(symbol)
    df = stock.history(period=period, interval=interval)

    if df.empty:
        raise ValueError(f"No data found for symbol: {symbol}")

    # Convert Date index into normal column
    df.reset_index(inplace=True)

    # Create folder if not exists
    os.makedirs("data/raw", exist_ok=True)

    # Save raw data
    file_path = f"data/raw/{symbol}_{period}_{interval}.csv"
    df.to_csv(file_path, index=False)

    print(f"Raw stock data saved at: {file_path}")

    return df


def load_stock_data_from_csv(csv_path: str) -> pd.DataFrame:
    """
    Load stock data from a CSV file.

    This acts as fallback when internet/yfinance is not available.

    Parameters:
        csv_path: Path of CSV file

    Returns:
        Pandas DataFrame
    """

    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"CSV file not found: {csv_path}")

    print(f"Loading stock data from CSV: {csv_path}")

    df = pd.read_csv(csv_path)

    if df.empty:
        raise ValueError("CSV file is empty.")

    return df


def get_stock_data(symbol: str, period: str = "1y", interval: str = "1d", csv_path: str = None) -> pd.DataFrame:
    """
    Main function to get stock data.

    Priority:
    1. If CSV path is provided, load CSV.
    2. Otherwise fetch data from yfinance.
    """

    if csv_path:
        return load_stock_data_from_csv(csv_path)

    return fetch_stock_data(symbol, period, interval)


if __name__ == "__main__":
    stock_symbol = input("Enter stock symbol: ")
    data = fetch_stock_data(stock_symbol)

    print("\nFirst 5 rows:")
    print(data.head())

    print("\nLast 5 rows:")
    print(data.tail())