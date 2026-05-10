import os
import pandas as pd


def perform_eda(input_file_path):
    """
    This function performs Exploratory Data Analysis on cleaned stock data.

    It calculates:
    - total records
    - start date
    - end date
    - highest close price
    - lowest close price
    - average close price
    - average volume
    - missing values
    - basic trend insight
    """

    print("Loading cleaned stock data...")

    # Check if file exists
    if not os.path.exists(input_file_path):
        print(f"File not found: {input_file_path}")
        return None

    # Load cleaned CSV
    df = pd.read_csv(input_file_path)

    print("Cleaned data loaded successfully.")
    print(f"Dataset shape: {df.shape}")

    # Convert Date column to datetime
    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    else:
        print("Date column not found.")
        return None

    # Basic dataset information
    total_records = len(df)
    total_columns = len(df.columns)

    start_date = df["Date"].min()
    end_date = df["Date"].max()

    highest_close = df["Close"].max()
    lowest_close = df["Close"].min()
    average_close = df["Close"].mean()

    highest_volume = df["Volume"].max()
    lowest_volume = df["Volume"].min()
    average_volume = df["Volume"].mean()

    first_close = df["Close"].iloc[0]
    last_close = df["Close"].iloc[-1]

    price_change = last_close - first_close
    price_change_percent = (price_change / first_close) * 100

    # Basic trend logic
    if last_close > first_close:
        trend = "Uptrend"
    elif last_close < first_close:
        trend = "Downtrend"
    else:
        trend = "Sideways"

    # Missing values
    missing_values = df.isnull().sum()

    # Summary dictionary
    summary = {
        "Total Records": total_records,
        "Total Columns": total_columns,
        "Start Date": start_date,
        "End Date": end_date,
        "First Close Price": round(first_close, 2),
        "Last Close Price": round(last_close, 2),
        "Highest Close Price": round(highest_close, 2),
        "Lowest Close Price": round(lowest_close, 2),
        "Average Close Price": round(average_close, 2),
        "Highest Volume": int(highest_volume),
        "Lowest Volume": int(lowest_volume),
        "Average Volume": int(average_volume),
        "Price Change": round(price_change, 2),
        "Price Change %": round(price_change_percent, 2),
        "Trend": trend,
    }

    print("\n========== EDA SUMMARY ==========")

    for key, value in summary.items():
        print(f"{key}: {value}")

    print("\n========== MISSING VALUES ==========")
    print(missing_values)

    print("\n========== FIRST 5 ROWS ==========")
    print(df.head())

    print("\n========== LAST 5 ROWS ==========")
    print(df.tail())

    print("\n========== DESCRIPTIVE STATISTICS ==========")
    print(df.describe())

    # Create reports folder if not exists
    os.makedirs("data/reports", exist_ok=True)

    # Save EDA summary as CSV
    file_name = os.path.basename(input_file_path)
    output_file = os.path.join(
        "data",
        "reports",
        file_name.replace("_cleaned.csv", "_eda_summary.csv")
    )

    summary_df = pd.DataFrame([summary])
    summary_df.to_csv(output_file, index=False)

    print(f"\nEDA summary report saved at: {output_file}")

    return summary


# Test code
if __name__ == "__main__":
    file_path = input("Enter cleaned CSV file path: ")

    eda_summary = perform_eda(file_path)

    if eda_summary is not None:
        print("\nEDA completed successfully.")