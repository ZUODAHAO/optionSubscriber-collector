# report/sectionizer.py

def group_flows_by_section(flows, earnings_tickers=None):
    """
    根据标签和财报信息，将期权流分为栏目。
    """
    sections = {
        "top_picks": [],
        "earnings_watch": [],
        "hidden_movers": [],
        "bear_radar": [],
    }

    for flow in flows:
        tags = flow.get("tags", [])
        symbol = flow.get("symbol", "")
        
        if earnings_tickers and symbol in earnings_tickers:
            sections["earnings_watch"].append(flow)
        elif "low_interest" in tags:
            sections["hidden_movers"].append(flow)
        elif flow["option_type"] == "Put":
            sections["bear_radar"].append(flow)
        else:
            sections["top_picks"].append(flow)

    return sections
