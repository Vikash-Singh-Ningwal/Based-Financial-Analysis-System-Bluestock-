from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import mysql.connector
import json
import yfinance as yf
from ml_model import analyze_financial_data
import os
# ✅ tell Flask where to find static files
app = Flask(__name__, static_folder=".", static_url_path="")
CORS(app)

# ---------- DB CONNECTION ----------
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="@Vikash2004",
        database="bluestock_db"
    )

# ---------- FINANCIAL DATA FETCH ----------
def fetch_financial_data(company_id):
    stock = yf.Ticker(f"{company_id}.NS")
    info = stock.info
    return {
        "net_profit_margin": float(info.get("profitMargins", 0)) * 100,
        "operating_cash_flow": float(info.get("operatingCashflow", 0)),
        "debt_to_equity_ratio": float(info.get("debtToEquity", 0)),
        "return_on_equity_3y": float(info.get("returnOnEquity", 0)) * 100,
        "compounded_sales_growth_5y": 0,
        "compounded_profit_growth_5y": 0
    }

# ---------- SAVE ML RESULTS ----------
def save_ml_results(company_id, financial_data):
    ml_results = analyze_financial_data(financial_data)
    pros = json.dumps(ml_results.get("pros", []))
    cons = json.dumps(ml_results.get("cons", []))

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO ml (company_id, pros, cons, net_profit_margin, operating_cash_flow, debt_to_equity_ratio)
        VALUES (%s, %s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE 
            pros = VALUES(pros), 
            cons = VALUES(cons), 
            net_profit_margin = VALUES(net_profit_margin), 
            operating_cash_flow = VALUES(operating_cash_flow), 
            debt_to_equity_ratio = VALUES(debt_to_equity_ratio)
    """, (
        company_id, pros, cons,
        financial_data.get("net_profit_margin", 0),
        financial_data.get("operating_cash_flow", 0),
        financial_data.get("debt_to_equity_ratio", 0)
    ))
    conn.commit()
    conn.close()

# ---------- ROUTES ----------
@app.route('/')
def home():
    # ✅ serve index.html directly
    return send_from_directory(".", "index.html")

@app.route('/api/companies')
def get_companies():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT DISTINCT company_id FROM ml")
    companies = [row[0] for row in cursor.fetchall()]
    conn.close()
    return jsonify(companies)

@app.route('/api/company')
def get_company():
    company_id = request.args.get('id')
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM ml WHERE company_id = %s LIMIT 1", (company_id,))
    result = cursor.fetchone()

    if not result:
        financial_data = fetch_financial_data(company_id)
        if financial_data:
            save_ml_results(company_id, financial_data)
            cursor.execute("SELECT * FROM ml WHERE company_id = %s LIMIT 1", (company_id,))
            result = cursor.fetchone()

    conn.close()

    if result:
        if "pros" in result and result["pros"]:
            try:
                result["pros"] = json.loads(result["pros"])
            except:
                result["pros"] = []
        if "cons" in result and result["cons"]:
            try:
                result["cons"] = json.loads(result["cons"])
            except:
                result["cons"] = []
        return jsonify(result)

    return jsonify({'error': 'No data found for this company'}), 404

# ---------- MAIN ----------
if __name__ == '__main__':
    app.run(debug=True, port=5000)
