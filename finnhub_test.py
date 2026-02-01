# test_earnings.py
from data.finnhub_earnings import get_todays_earnings

if __name__ == "__main__":
    tickers = get_todays_earnings()
    print("📆 今日财报公司:", tickers)
