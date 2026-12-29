"""Seplat scenario simulator. It answers 'what if?', it does not predict."""
import random

def year(production, oil_price, cost_per_boe, tax_rate, days=365):
    """production in boepd, prices and costs in US$. Returns US$ millions."""
    volume = production * days / 1_000_000          # million barrels equivalent
    revenue = volume * oil_price * PRICE_FACTOR
    ebitda = revenue - volume * cost_per_boe - revenue * OTHER_SHARE
    before_tax = ebitda - BELOW_EBITDA * days / 365
    profit = before_tax - max(before_tax, 0) * tax_rate
    return revenue, ebitda, profit

# --- Settings worked out from the FY 2025 report ---
VOL_2025 = 131_506 * 365 / 1_000_000
PRICE_FACTOR = 2725.9 / (VOL_2025 * 70.29)          # gas sells for less than oil
OTHER_SHARE = (2725.9 - 1275.4 - VOL_2025 * 15.7) / 2725.9   # royalties, overheads etc.
BELOW_EBITDA = 1275.4 - 497.8                       # depreciation, interest etc.

#Test: first half of 2026 (not used to build the model)
model = year(139_509, 94.13, 15.8, 338.7 / 497.8, days=181)
actual = (1820.0, 938.6, 164.0)
print("TEST ON JAN-JUN 2026 (US$m)")
for name, m, a in zip(("Revenue", "EBITDA", "Profit after tax"), model, actual):
    print(f"  {name:17} model {m:7.0f}  actual {a:7.0f}  error {m / a - 1:+.0%}")

#Simulate full-year 2026. CHANGE THESE ASSUMPTIONS
random.seed(1)                                      # same answer every run
runs = []
for _ in range(10_000):
    runs.append(year(
        production=random.triangular(135_000, 155_000, 145_000),
        oil_price=random.triangular(90, 110, 100),
        cost_per_boe=random.uniform(14.5, 15.5),
        tax_rate=random.uniform(0.60, 0.75)))

print("\n2026 SCENARIOS (10,000 runs, US$m)")
for i, name in enumerate(("Revenue", "EBITDA", "Profit after tax")):
    v = sorted(r[i] for r in runs)
    print(f"  {name:17} low {v[1000]:6.0f}  middle {v[5000]:6.0f}  high {v[9000]:6.0f}")
print(f"\nRuns with EBITDA above 2025: {sum(r[1] > 1275.4 for r in runs) / len(runs):.0%}")
print(f"Runs with profit above 2025: {sum(r[2] > 159.1 for r in runs) / len(runs):.0%}")