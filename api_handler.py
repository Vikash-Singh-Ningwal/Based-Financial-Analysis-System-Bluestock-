# api_handler.py

import requests

def fetch_financial_data(company_id, statement_type):
    base_url = "https://bluemutualfund.in/server/api/company.php"
    url = f"{base_url}?id={company_id}&type={statement_type}&api_key=ghfkffu6378382826hhdjgk"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        print(f"API Response for {company_id}/{statement_type}: {data}")  # Debug
        return data if data else None
    except requests.exceptions.RequestException as e:
        print(f"⚠️ Error fetching {statement_type} for {company_id}: {e}")
        return None