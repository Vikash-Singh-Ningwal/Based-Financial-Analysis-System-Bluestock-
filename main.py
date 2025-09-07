# main.py

import pandas as pd
from api_handler import fetch_financial_data
from analysis import generate_insights
from db_handler import save_analysis_to_db

def main():
    try:
        df = pd.read_excel("company_list.xlsx")
        print("✅ Excel file loaded successfully!")
        print("🧾 Available columns:", df.columns.tolist())
    except Exception as e:
        print(f"❌ Failed to load Excel file: {e}")
        return

    for company_id in df['company_id']:
        print(f"\n📥 Fetching data for company: {company_id}")

        balance_data = fetch_financial_data(company_id, 'balance_sheet')
        profit_data = fetch_financial_data(company_id, 'profit_loss')
        cash_data = fetch_financial_data(company_id, 'cash_flow')

        if not balance_data or not profit_data or not cash_data:
            print(f"⚠️ Missing data for {company_id}. Skipping.")
            continue

        insights = generate_insights(balance_data, profit_data, cash_data)
        save_analysis_to_db(company_id, insights)
        print(f"✅ Analysis completed and stored for {company_id}")

if __name__ == "__main__":
    main()