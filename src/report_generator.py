import os
import pandas as pd


def create_final_insight(summary: dict) -> str:
    """
    Create beginner-friendly final insight based on stock summary.
    """

    trend = summary["Trend"]
    price_change_percent = summary["Price Change %"]
    annualized_volatility = summary["Annualized Volatility %"]

    if annualized_volatility < 15:
        risk_level = "Low Risk"
    elif annualized_volatility < 30:
        risk_level = "Medium Risk"
    else:
        risk_level = "High Risk"

    insight = (
        f"The stock is currently showing a {trend}. "
        f"During the selected period, the stock changed by {price_change_percent}%. "
        f"The annualized volatility is {annualized_volatility}%, which indicates {risk_level}. "
    )

    if trend == "Uptrend":
        insight += "The stock has shown positive price movement during the selected period."
    elif trend == "Downtrend":
        insight += "The stock has shown negative price movement during the selected period."
    else:
        insight += "The stock has mostly moved sideways during the selected period."

    insight += " This report is for educational analysis only and not financial advice."

    return insight


def generate_summary_report(symbol: str, summary: dict):
    """
    Generate final stock analysis report in CSV and TXT format.
    """

    os.makedirs("reports", exist_ok=True)

    final_insight = create_final_insight(summary)
    summary["Final Insight"] = final_insight

    csv_path = f"reports/{symbol}_final_summary_report.csv"
    txt_path = f"reports/{symbol}_final_summary_report.txt"

    # Save CSV report
    report_df = pd.DataFrame([summary])
    report_df.to_csv(csv_path, index=False)

    # Save text report
    with open(txt_path, "w", encoding="utf-8") as file:
        file.write("STOCK MARKET DATA ANALYZER\n")
        file.write("FINAL SUMMARY REPORT\n")
        file.write("=" * 50)
        file.write("\n\n")

        file.write(f"Stock Symbol: {symbol}\n\n")

        for key, value in summary.items():
            file.write(f"{key}: {value}\n")

        file.write("\n")
        file.write("=" * 50)
        file.write("\nDisclaimer: This report is for educational purposes only. It is not financial advice.\n")

    print(f"CSV report saved at: {csv_path}")
    print(f"Text report saved at: {txt_path}")

    return csv_path, txt_path


if __name__ == "__main__":
    sample_summary = {
        "Start Date": "2025-01-01",
        "End Date": "2025-12-31",
        "First Close Price": 100,
        "Last Close Price": 120,
        "Price Change": 20,
        "Price Change %": 20,
        "Average Daily Return %": 0.15,
        "Best Day Return %": 4.5,
        "Worst Day Return %": -3.2,
        "Daily Volatility %": 1.5,
        "Annualized Volatility %": 23.8,
        "Trend": "Uptrend",
        "Highest Close Price": 125,
        "Lowest Close Price": 95,
    }

    generate_summary_report("TEST", sample_summary)