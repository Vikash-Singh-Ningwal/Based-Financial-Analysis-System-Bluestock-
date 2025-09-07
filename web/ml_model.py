def analyze_financial_data(data):
    pros = []
    cons = []

    # ---------------------------
    # Core ratios from Yahoo Finance
    # ---------------------------
    roe_3y = data.get("return_on_equity_3y", 0) or 0
    sales_growth_5y = data.get("compounded_sales_growth_5y", 0) or 0
    profit_growth_5y = data.get("compounded_profit_growth_5y", 0) or 0
    net_profit_margin = data.get("net_profit_margin", 0) or 0
    operating_cash_flow = data.get("operating_cash_flow", 0) or 0
    debt_to_equity = data.get("debt_to_equity_ratio", 0) or 0

    # ---------------------------
    # Return on Equity (ROE)
    # ---------------------------
    if roe_3y > 10:
        pros.append(f"Company has a good return on equity (ROE) track record: 3 Years ROE {roe_3y:.2f}%")
    elif roe_3y > 0:
        cons.append(f"Company has a low return on equity of {roe_3y:.2f}% over last 3 years")

    # ---------------------------
    # Sales Growth
    # ---------------------------
    if sales_growth_5y > 10:
        pros.append(f"Company's median sales growth is {sales_growth_5y:.2f}% over the last 5 years")
    elif sales_growth_5y > 0:
        cons.append(f"The company has delivered a poor sales growth of {sales_growth_5y:.2f}% over past five years")

    # ---------------------------
    # Profit Growth
    # ---------------------------
    if profit_growth_5y > 10:
        pros.append(f"Company has delivered good profit growth of {profit_growth_5y:.2f}%")
    elif profit_growth_5y > 0:
        cons.append(f"The company has delivered a poor profit growth of {profit_growth_5y:.2f}% over past five years")

    # ---------------------------
    # Net Profit Margin
    # ---------------------------
    if net_profit_margin > 10:
        pros.append(f"Strong net profit margin of {net_profit_margin:.2f}%")
    elif net_profit_margin > 0:
        cons.append(f"Low net profit margin of {net_profit_margin:.2f}%")

    # ---------------------------
    # Operating Cash Flow
    # ---------------------------
    if operating_cash_flow > 1000:
        pros.append("Company has strong operating cash flow")
    elif operating_cash_flow > 0:
        cons.append("Company has weak operating cash flow")

    # ---------------------------
    # Debt-to-Equity Ratio
    # ---------------------------
    if debt_to_equity < 0.5:
        pros.append("Company is almost debt-free")
    elif debt_to_equity > 1:
        cons.append("Company has a high debt-to-equity ratio")

    return {
        "pros": pros[:3],  # Top 3 pros
        "cons": cons[:3]   # Top 3 cons
    }
