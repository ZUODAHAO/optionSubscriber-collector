# data/finnhub_earnings.py

import requests
from datetime import datetime
from utils.config import FINNHUB_API_KEY
import finnhub
import websocket
import json
import threading
import time
import finnhub

def get_todays_earnings():
    """
    Fetch today's earnings reports using Finnhub API.
    Returns a list of tickers with scheduled earnings today.
    """
    today = datetime.now().strftime("%Y-%m-%d")
    url = f"https://finnhub.io/api/v1/calendar/earnings"
    params = {
        "from": today,
        "to": today,
        "token": FINNHUB_API_KEY
    }

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        earnings = data.get("earningsCalendar", [])

        if not earnings:
            print("💤 今日无公司财报")
            return []

        symbols = [item["symbol"] for item in earnings if item.get("symbol")]
        print(f"📅 今日财报公司共 {len(symbols)} 家: {', '.join(symbols[:10])}{'...' if len(symbols) > 10 else ''}")
        return symbols

    except Exception as e:
        print(f"❌ 财报数据抓取失败：{e}")
        return []


def get_latest_stock_price(ticker):
    """
    Fetch ticker's current price
    """
    finnhub_client = finnhub.Client(api_key=f"{FINNHUB_API_KEY}")
    try:
        quote = finnhub_client.quote(ticker)
        print(f"{ticker}: Current-{quote['c']}; High-{quote['h']}; Low-{quote['l']}")
        print(f"{ticker}: {quote}")
        return quote

    except Exception as e:
        print(f"❌ 财报数据抓取失败：{e}")
        return []


def get_realTime_stock_price(ticker,ticker2):
    # 初始化 REST 客户端
    finnhub_client = finnhub.Client(api_key=FINNHUB_API_KEY)

    # WebSocket 消息处理函数
    def on_message(ws, message):
        data = json.loads(message)
        if data.get("type") == "trade":
            for trade in data["data"]:
                print(f"[WebSocket] Realtime: ${ticker} = ${trade['p']}")

    def on_open(ws):
        print(f"[WebSocket] Subscribing to {ticker}")
        ws.send(json.dumps({"type": "subscribe", "symbol": ticker}))

    # 启动 WebSocket 线程
    def run_ws():
        ws = websocket.WebSocketApp(
            f"wss://ws.finnhub.io?token={FINNHUB_API_KEY}",
            on_open=on_open,
            on_message=on_message
        )
        ws.run_forever()

    # 启动线程
    threading.Thread(target=run_ws, daemon=True).start()

    # 主线程继续干别的事，例如定时拉取 REST 数据
    while True:
        quote = get_latest_stock_price(ticker2)
        print(f"[REST] {ticker2} snapshot: ${quote['c']} at {int(time.time())}")
        time.sleep(10)
