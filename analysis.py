# analysis.py
import pandas as pd

def generate_insights(balance_data, profit_loss_data, cash_flow_data):
    try:
        if not all([balance_data, profit_loss_data, cash_flow_data]):
            print("⚠️ Missing input data for analysis.")
            return {}

        # Extract latest year data, prioritize 'TTM' and handle year sorting
        def get_latest(data_key):
            data_list = balance_data['data'].get(data_key, [])
            if not data_list:
                return {}
            # Sort: 'TTM' first, then chronological by year
            return max(data_list, key=lambda x: (x['year'] == 'TTM', x['year']))

        latest_balance = get_latest('balancesheet')
        latest_profit = get_latest('profitandloss')
        latest_cash = get_latest('cashflow')

        # Calculate metrics with robust conversion
        net_profit = float(str(latest_profit.get('net_profit', '0')).replace(',', '').strip())  # Handle commas and whitespace
        revenue = float(str(latest_profit.get('sales', '1')).replace(',', '').strip())  # Avoid division by zero
        net_profit_margin = (net_profit / revenue * 100) if revenue else 0
        operating_cash_flow = float(str(latest_cash.get('operating_activity', '0')).replace(',', '').strip())
        total_debt = float(str(latest_balance.get('borrowings', '0')).replace(',', '').strip())
        total_equity = float(str(latest_balance.get('equity_capital', '0')).replace(',', '').strip()) + float(str(latest_balance.get('reserves', '0')).replace(',', '').strip())
        debt_to_equity = total_debt / total_equity if total_equity else 0

        # Use pre-computed pros and cons from API
        prosandcons = profit_loss_data['data'].get('prosandcons', [{}])[0]
        pros = prosandcons.get('pros', '').split('\n') if prosandcons.get('pros') else []
        cons = prosandcons.get('cons', '').split('\n') if prosandcons.get('cons') else []
        pros = [p.strip() for p in pros if p.strip()][:3]
        cons = [c.strip() for c in cons if c.strip()][:3]

        # Additional validation
        if net_profit_margin > 10 and "good net profit margin" not in pros:
            pros.append("Company has a good net profit margin.")
        elif net_profit_margin < 10 and net_profit_margin > 0 and "low net profit margin" not in cons:
            cons.append("Company has a low net profit margin.")
        if operating_cash_flow > 1000 and "strong operating cash flow" not in pros:
            pros.append("Company has strong operating cash flow.")
        elif operating_cash_flow < 1000 and "weak operating cash flow" not in cons:
            cons.append("Company has weak operating cash flow.")
        if debt_to_equity < 0.5 and "almost debt-free" not in pros:
            pros.append("Company is almost debt-free.")
        elif debt_to_equity > 1 and "high debt-to-equity ratio" not in cons:
            cons.append("Company has high debt-to-equity ratio.")

        pros = pros[:3]
        cons = cons[:3]

        return {
            "net_profit_margin": net_profit_margin,
            "operating_cash_flow": operating_cash_flow,
            "debt_to_equity_ratio": debt_to_equity,
            "pros": pros,
            "cons": cons
        }
    except Exception as e:
        print(f"⚠️ Error during analysis: {e}")
        return {}