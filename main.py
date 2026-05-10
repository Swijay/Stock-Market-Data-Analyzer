from src.data_collection import get_stock_data
from src.data_cleaning import clean_stock_data, save_cleaned_data
from src.analysis import run_analysis
from src.visualization import generate_all_visualizations
from src.report_generator import generate_summary_report


def main():
    """
    Main project pipeline.

    Steps:
    1. Take user input
    2. Fetch stock data or load CSV
    3. Clean data
    4. Analyze data
    5. Generate charts
    6. Generate reports
    """

    print("=" * 60)
    print("STOCK MARKET DATA ANALYZER")
    print("=" * 60)

    symbol = input("Enter stock symbol, example AAPL, TSLA, RELIANCE.NS: ").upper().strip()

    print("\nChoose data source:")
    print("1. Fetch data using yfinance")
    print("2. Load data from CSV file")

    choice = input("Enter choice 1 or 2: ")

    if choice == "1":
        period = input("Enter period, example 6mo, 1y, 2y, 5y: ").strip()
        interval = input("Enter interval, example 1d, 1wk, 1mo: ").strip()

        raw_df = get_stock_data(symbol=symbol, period=period, interval=interval)

    elif choice == "2":
        csv_path = input("Enter CSV file path: ").strip()
        raw_df = get_stock_data(symbol=symbol, csv_path=csv_path)

    else:
        print("Invalid choice. Please run again.")
        return

    # Clean data
    cleaned_df = clean_stock_data(raw_df)
    save_cleaned_data(cleaned_df, symbol)

    # Analyze data
    analyzed_df, summary = run_analysis(cleaned_df, symbol)

    # Generate charts
    generate_all_visualizations(analyzed_df, symbol)

    # Generate report
    generate_summary_report(symbol, summary)

    print("\nProject pipeline completed successfully!")
    print("Check these folders:")
    print("- data/raw/")
    print("- data/processed/")
    print("- outputs/charts/")
    print("- outputs/csv_outputs/")
    print("- reports/")


if __name__ == "__main__":
    main()