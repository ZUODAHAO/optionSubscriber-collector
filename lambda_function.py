# step1_merge_tickers.py
from data.finnhub_earnings import get_todays_earnings

def lambda_handler(event, context):
    focus_tickers = set(event.get("focusTickers", []))
    earnings_tickers = set(get_todays_earnings())
    myPortfolio = set(event.get("myPortfolio", []))

    if not focus_tickers and not earnings_tickers:
        return {"error": "No tickers to analyze."}

    all_tickers = sorted(focus_tickers.union(earnings_tickers))
    
    return {
        "allTickers": all_tickers,
        "earningsTickers": list(earnings_tickers),
        'myPortfolio':myPortfolio,
        "pilotUsers": event.get("pilotUsers", [])
    }
