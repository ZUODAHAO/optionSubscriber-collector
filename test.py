from analysis.gpt_analyze import analyze_option_flow

sample_flow = {
    "symbol": "TSLA",
    "option_type": "Call",
    "strike": 200,
    "amount": 1500000,
    "avg_amount": 250000,
    "delta": 0.55
}

result = analyze_option_flow(sample_flow)
print("\n--- GPT Analysis Output ---\n")
print(result)
