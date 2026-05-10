import os
import pandas as pd


def clean_stock_data(input_file_path):
    """
    This function cleans raw stock market data.

    It performs:
    - load CSV file
    - remove missing values
    - remove duplicate rows
    - convert Date column to datetime
    - sort data by Date
    - keep important columns
    - save cleaned data to data/processed folder
    """

    print("Loading raw stock data...")

    # Check if file exists
    if not os.path.exists(input_file_path):
        print(f"File not found: {input_file_path}")
        return None

    # Load CSV file
    df = pd.read_csv(input_file_path)

    print("Raw data loaded successfully.")
    print(f"Original shape: {df.shape}")

    # Show column names
    print("\nColumns before cleaning:")
    print(df.columns.tolist())

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Convert Date column to datetime
    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce", utc=True)
        df["Date"] = df["Date"].dt.tz_convert(None)
    else:
        print("Date column not found.")
        return None

    # Remove rows where Date conversion failed
    df = df.dropna(subset=["Date"])

    # Sort data by Date
    df = df.sort_values(by="Date")

    # Reset index
    df = df.reset_index(drop=True)

    # Keep only useful columns if they exist
    required_columns = ["Date", "Open", "High", "Low", "Close", "Volume"]

    available_columns = []

    for col in required_columns:
        if col in df.columns:
            available_columns.append(col)

    df = df[available_columns]

    # Convert price columns to numeric
    numeric_columns = ["Open", "High", "Low", "Close", "Volume"]

    for col in numeric_columns:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Remove rows with missing important price values
    df = df.dropna(subset=["Open", "High", "Low", "Close"])

    # Remove rows where price is zero or negative
    df = df[df["Close"] > 0]

    print("\nData cleaning completed.")
    print(f"Cleaned shape: {df.shape}")

    print("\nMissing values after cleaning:")
    print(df.isnull().sum())

    # Create processed folder if not exists
    os.makedirs("data/processed", exist_ok=True)

    # Get original file name
    file_name = os.path.basename(input_file_path)

    # Create output file name
    output_file_path = os.path.join("data", "processed", file_name.replace(".csv", "_cleaned.csv"))

    # Save cleaned CSV
    df.to_csv(output_file_path, index=False)

    print(f"\nCleaned file saved at: {output_file_path}")

    return df


# Test code
if __name__ == "__main__":
    file_path = input("Enter raw CSV file path: ")

    cleaned_data = clean_stock_data(file_path)

    if cleaned_data is not None:
        print("\nFirst 5 rows of cleaned data:")
        print(cleaned_data.head())

        print("\nLast 5 rows of cleaned data:")
        print(cleaned_data.tail())