import openai
from utils.config import OPENAI_API_KEY, OPENAI_MODEL
from data.unusual_whales_api import get_unusual_option_one_stock, filter_high_value_flows
from data.finnhub_earnings import get_todays_earnings
from utils.config import OPENAI_API_KEY, OPENAI_MODEL
from utils.parser import extract_rating

openai.api_key = OPENAI_API_KEY

def analyze_option_flow(flow):
    """
    Analyze a single option flow data point using GPT and return a structured strategy-grade analysis.
    """

    prompt = f"""
You're a senior options strategist. Analyze the following unusual option trade like a professional trader newsletter. Go beyond description — explain the possible intent, technical setup, and strategic implications.

【Trade Overview】
- Symbol: {flow['symbol']}
- Type: {flow['option_type']} at strike ${flow['strike']}
- Premium: ${flow['amount']:,} (vs avg ${flow['avg_amount']:,})
- Delta: {flow['delta']}

【Technical Snapshot】
- Current Price (approx): ${flow.get('current_price', 'N/A')}
- Support: {flow.get('support', 'N/A')}
- Resistance: {flow.get('resistance', 'N/A')}

【Signal Insight】
1. Is this a directional bet? What makes it unusual (volume, timing, etc)?
2. Is it linked to earnings, macro news, sector momentum, or a technical setup?
3. How confident does this flow appear? Is it aggressive or cautious?

【Strategic Take】
- Could this be a leading signal for a breakout/reversal?
- What type of trader might follow this setup?
- Any risk it’s part of a hedge or fake-out flow?

【Tracking Value】
Rate the value of tracking this trade, from ★☆☆☆☆ to ★★★★★ based on clarity, risk/reward, and signal strength.

Be concise but sharp — think like a trader. Avoid fluff. No generic advice.
"""

    try:
        response = openai.chat.completions.create(
            model=OPENAI_MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"⚠️ GPT analysis failed: {str(e)}"



# =============================
# 📊 财报公司批量分析
# =============================

def analyze_earnings_flows():
    earnings_tickers = get_todays_earnings()
    all_flows = []

    for ticker in earnings_tickers:
        print(f"🎯 Processing earnings stock: {ticker}")
        flows = get_unusual_option_one_stock(ticker)
        high_value_flows = filter_high_value_flows(flows)

        for flow in high_value_flows:
            result = analyze_option_flow(flow)
            flow["analysis"] = result
            flow["rating"] = extract_rating(result)
            all_flows.append(flow)

    return all_flows