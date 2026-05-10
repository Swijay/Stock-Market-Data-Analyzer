import os
import pandas as pd


def clean_stock_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean raw stock data.

    Cleaning steps:
    - Remove duplicate rows
    - Convert Date column to datetime
    - Sort data by Date
    - Keep useful columns
    - Convert numeric columns
    - Remove missing values
    """

    print("Cleaning stock data...")

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Standardize column names
    df.columns = [col.replace(" ", "_") for col in df.columns]

    # Some yfinance data may use Datetime instead of Date
    if "Datetime" in df.columns and "Date" not in df.columns:
        df.rename(columns={"Datetime": "Date"}, inplace=True)

    if "Date" not in df.columns:
        raise ValueError("Date column not found in dataset.")

    # Convert Date column to datetime
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce", utc=True)
    df["Date"] = df["Date"].dt.tz_convert(None)

    # Keep only important columns
    required_columns = ["Date", "Open", "High", "Low", "Close", "Volume"]
    available_columns = [col for col in required_columns if col in df.columns]

    df = df[available_columns]

    # Convert numeric columns
    numeric_columns = ["Open", "High", "Low", "Close", "Volume"]

    for col in numeric_columns:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Remove missing values
    df = df.dropna()

    # Remove invalid price rows
    df = df[df["Close"] > 0]

    # Sort by date
    df = df.sort_values(by="Date")

    # Reset index
    df = df.reset_index(drop=True)

    print("Data cleaning completed.")

    return df


def save_cleaned_data(df: pd.DataFrame, symbol: str) -> str:
    """
    Save cleaned stock data into data/processed folder.
    """

    os.makedirs("data/processed", exist_ok=True)

    file_path = f"data/processed/{symbol}_cleaned.csv"
    df.to_csv(file_path, index=False)

    print(f"Cleaned data saved at: {file_path}")

    return file_path


if __name__ == "__main__":
    input_file = input("Enter raw CSV path: ")

    df = pd.read_csv(input_file)
    cleaned_df = clean_stock_data(df)

    symbol = input("Enter stock symbol for saving file: ").upper().strip()
    save_cleaned_data(cleaned_df, symbol)

    print(cleaned_df.head())