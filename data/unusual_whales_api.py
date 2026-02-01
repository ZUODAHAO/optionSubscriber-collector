# data/unusual_whales_api.py
import os
import requests
from  utils.config import UNUSUAL_WHALES_API_KEY
from datetime import datetime, timedelta

def get_unusual_option_flows(limit=10):
    """
    Fetches unusual option flow data from Unusual Whales API.

    Parameters:
        limit (int): Number of results to retrieve

    Returns:
        list: List of option flow dictionaries, each ready for GPT analysis
    """

    # url = "https://phx.unusualwhales.com/api/historic_chains"
    # url = "https://api.unusualwhales.com/api/option-trades/flow-alerts"
    url = "https://api.unusualwhales.com/api/screener/option-contracts"

    # url = "https://api.unusualwhales.com/api/option-trades/flow-alerts"
    headers = {
        "Authorization": f"Bearer {UNUSUAL_WHALES_API_KEY}",
        "Accept": "application/json"
    }

    params = {
        "limit": limit,
        "page": 1,
        "type": "all",                  # call / put / all
        "direction": "all",             # bullish / bearish / neutral / all
        "min_total_premium": 50000,     # filter by trade size
        "min_relative_volume": 3.0      # flow is 3x average volume
    }

    try:
        response = requests.get(url, headers=headers,params=params)
        response.raise_for_status()
        data = response.json()
        flows = []
        for item in data.get("data", []):
            # if not all([item.get("ticker"), item.get("strike_price"), item.get("total_premium")]):
            #     print(f"---------------------")
            #     continue
            # print(f"{item}")
            flow = {
                "symbol": item["option_symbol"],
                "option_type": "Call" if "C" in item["option_symbol"] else "Put",
                "strike": float(item["option_symbol"][-8:]) / 1000,  # 最后 8 位是 strike * 1000
                "exp_date": f"20{item['option_symbol'][5:7]}-{item['option_symbol'][7:9]}-{item['option_symbol'][9:11]}",  # 年-月-日
                "stock_price": float(item["stock_price"]),
                "amount": float(item["premium"]),
                "volume": item["volume"],
                # "oi": item["open_interest"],
                "delta": float(item.get("delta", 0)),
                "avg_amount": float(item.get("avg_price", 0)),
                # "last_fill": item["last_fill"]
            }
            flows.append(flow)
        return flows

    except Exception as e:
        print(f"❌ Failed to fetch Unusual Whales data: {e}")
        return []


def get_unusual_option_all_stock():
    
    url = "https://api.unusualwhales.com/api/option-trades/flow-alerts"

    headers = {
        "Authorization": f"Bearer {UNUSUAL_WHALES_API_KEY}",
        "Accept": "application/json,text/plain'"
    }
    direction = "bullish"
    min_premium = 10000000
    max_premium = 20000000
    min_volume = 10000
    days_back = 1

    end_date = datetime.utcnow()
    start_date = end_date - timedelta(days=days_back)

    params = {
        "direction": f"{direction}",
        "min_premium": f"{min_premium}",
        "max_premium": f"{max_premium}",
        "min_volume": f"{min_volume}",
        "start_date": start_date.isoformat() + "Z",
        "end_date": end_date.isoformat() + "Z",
        "sort_by": "premium",
        "order": "desc",
        "limit": 100
    }
    try:
        response = requests.get(url, headers=headers,params=params)
        data = response.json()
        print(f"length=>>>>{len(data['data'])}")
        for item in data.get("data", []):
            print(f"yayayayayya=>>>>{item['ticker']}---Price:{item['price']} --- total_premium:{item['total_premium']}")

        return 

    except Exception as e:
        print(f"❌ Failed to fetch Unusual Whales data: {e}")
        return []



def get_unusual_option_one_stock(ticker):
    """
    获取指定股票的大额期权合约（按 premium ≥ 100000 过滤），来自 Unusual Whales API。
    """
    url = f"https://api.unusualwhales.com/api/stock/{ticker}/option-contracts"
    headers = {
        "Authorization": f"Bearer {UNUSUAL_WHALES_API_KEY}",
        "Accept": "application/json,text/plain'"
    }

    params = {
        "ticker": ticker,
        "limit": 60,
        "vol_greater_oi": "true"
    }

    try:
        response = requests.get(url, headers=headers, params=params)
        data = response.json()
        flows = []

        for item in data.get("data", []):
            # 过滤小额交易（< $50,000）
            if float(item.get("total_premium", 0)) < 50000:
                continue

            flow = {
                "symbol": item["option_symbol"],
                "option_type": "Call" if "C" in item["option_symbol"] else "Put",
                "strike": float(item["option_symbol"][-8:]) / 1000,
                "exp_date": f"20{item['option_symbol'][5:7]}-{item['option_symbol'][7:9]}-{item['option_symbol'][9:11]}",
                "amount": float(item["total_premium"]),
                "volume": item["volume"],
                "delta": float(item.get("delta", 0)),
                "avg_amount": float(item.get("avg_price", 0)),
            }
            flows.append(flow)

        return flows

    except Exception as e:
        print(f"❌ Failed to fetch stock {ticker} option flows: {e}")
        return []


def filter_high_value_flows(flows):
    filtered = []
    for flow in flows:
        delta = abs(flow.get("delta", 0))
        size_ratio = flow["amount"] / (flow["avg_amount"] + 1)
        tags = []

        if delta > 0.3:
            tags.append("directional")

        if size_ratio > 3:
            tags.append("high_volume")

        if flow["symbol"] in {"NVAX", "RIOT", "FUBO"}:  # 示例冷门股
            tags.append("low_interest")

        if tags:
            flow["tags"] = tags
            filtered.append(flow)

    return filtered
