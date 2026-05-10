import os
import pandas as pd
import yfinance as yf


def fetch_stock_data(symbol, period="1y", interval="1d"):
    """
    This function downloads stock market data from Yahoo Finance.

    symbol  = stock symbol like AAPL, TSLA, RELIANCE.NS
    period  = how much data we want, like 6mo, 1y, 5y
    interval = data frequency, like 1d, 1wk, 1mo
    """

    # Convert symbol to uppercase and remove extra spaces
    symbol = symbol.upper().strip()

    print(f"Fetching data for: {symbol}")

    # Download stock data
    stock = yf.Ticker(symbol)
    df = stock.history(period=period, interval=interval)

    # Check if data is empty
    if df.empty:
        print("No data found. Please check the stock symbol.")
        return None

    # Reset index so Date becomes a normal column
    df.reset_index(inplace=True)

    # Create data/raw folder if it does not exist
    os.makedirs("data/raw", exist_ok=True)

    # File name
    file_name = f"data/raw/{symbol}_{period}_{interval}.csv"

    # Save data to CSV
    df.to_csv(file_name, index=False)

    print("Data downloaded successfully!")
    print(f"CSV saved at: {file_name}")

    return df


def fetch_live_price(symbol):
    """
    This function fetches latest available stock information.
    """

    symbol = symbol.upper().strip()

    stock = yf.Ticker(symbol)
    info = stock.info

    live_data = {
        "symbol": symbol,
        "company_name": info.get("longName", "N/A"),
        "current_price": info.get("currentPrice", info.get("regularMarketPrice", "N/A")),
        "currency": info.get("currency", "N/A"),
        "exchange": info.get("exchange", "N/A"),
        "sector": info.get("sector", "N/A"),
        "market_cap": info.get("marketCap", "N/A"),
    }

    return live_data


# Test code
# This part runs only when we directly run this file
if __name__ == "__main__":
    stock_symbol = input("Enter stock symbol: ")

    data = fetch_stock_data(stock_symbol, period="1y", interval="1d")

    if data is not None:
        print("\nFirst 5 rows:")
        print(data.head())

        print("\nLast 5 rows:")
        print(data.tail())

        print("\nLive Stock Info:")
        live = fetch_live_price(stock_symbol)
        print(live)