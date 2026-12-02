import pandas as pd

prices = pd.Series(
    [1_490_000, 1_880_000, 2_190_000, 2_450_000, 3_350_000, 41_630_000]
)

q1 = prices.quantile(0.25)
q3 = prices.quantile(0.75)
print(f"Q1:\n{q1:,.0f}")
print(f"Q3:\n{q3:,.0f}")
upper_limit = q3 + 3 * (q3 - q1)
candidates = prices[prices > upper_limit]

print(f"Upper limit:\n{upper_limit:,.0f}")
print(f"\nPrices above the limit:\n{candidates}")