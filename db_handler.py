# db_handler.py

import mysql.connector
from config import DB_CONFIG

def save_analysis_to_db(company_id, insights):
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        cursor = connection.cursor()

        create_table_query = """
        CREATE TABLE IF NOT EXISTS ml (
            id INT AUTO_INCREMENT PRIMARY KEY,
            company_id VARCHAR(20),
            net_profit_margin FLOAT,
            operating_cash_flow FLOAT,
            debt_to_equity_ratio FLOAT,
            pros TEXT,
            cons TEXT
        )
        """
        cursor.execute(create_table_query)

        insert_query = """
        INSERT INTO ml (company_id, net_profit_margin, operating_cash_flow, debt_to_equity_ratio, pros, cons)
        VALUES (%s, %s, %s, %s, %s, %s)
        """
        cursor.execute(insert_query, (
            company_id,
            insights.get("net_profit_margin"),
            insights.get("operating_cash_flow"),
            insights.get("debt_to_equity_ratio"),
            str(insights.get("pros", [])),
            str(insights.get("cons", []))
        ))

        connection.commit()
        print(f"✅ Analysis saved to DB for {company_id}")
    except mysql.connector.Error as e:
        print(f"❌ Database error: {e}")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()