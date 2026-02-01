# mock/mock_data.py

def get_mock_flows():
    return [
        {
            "symbol": "TSLA",
            "option_type": "Call",
            "strike": 200,
            "amount": 1200000,
            "avg_amount": 300000,
            "delta": 0.45,
            "tags": ["directional", "high_volume"]
        },
        {
            "symbol": "AAPL",
            "option_type": "Put",
            "strike": 170,
            "amount": 850000,
            "avg_amount": 250000,
            "delta": -0.55,
            "tags": ["directional", "high_volume"]
        },
        {
            "symbol": "RIOT",
            "option_type": "Call",
            "strike": 14,
            "amount": 180000,
            "avg_amount": 50000,
            "delta": 0.35,
            "tags": ["directional", "low_interest"]
        },
        {
            "symbol": "NVAX",
            "option_type": "Put",
            "strike": 6,
            "amount": 100000,
            "avg_amount": 15000,
            "delta": -0.6,
            "tags": ["directional", "low_interest", "high_volume"]
        },
        {
            "symbol": "NVDA",
            "option_type": "Call",
            "strike": 1050,
            "amount": 1500000,
            "avg_amount": 500000,
            "delta": 0.48,
            "tags": ["directional", "high_volume"]
        }
    ]
