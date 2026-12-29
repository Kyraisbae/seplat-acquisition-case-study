"""Version 2: learns from past quarters. Keep the CSV file in the same folder."""
import csv, math

rows = list(csv.DictReader(open("seplat_quarterly_2021_2026.csv")))

def days(quarter):
    year, q = quarter.split()
    return {"Q1": 91 if year == "2024" else 90, "Q2": 91, "Q3": 92, "Q4": 92}[q]

def volume(r):                                   # million barrels equivalent
    return float(r["production_boepd"]) * days(r["quarter"]) / 1_000_000

def fit(history, column):
    """Straight line: money earned per barrel = start + slope x Brent."""
    x = [float(r["brent_usd_bbl"]) for r in history]
    y = [float(r[column]) / volume(r) for r in history]
    mx, my = sum(x) / len(x), sum(y) / len(y)
    slope = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx) ** 2 for a in x)
    return my - slope * mx, slope

def learned(history, r, column):                 # version 2
    start, slope = fit(history, column)
    return volume(r) * (start + slope * float(r["brent_usd_bbl"]))

def simple(history, r, column):                  # version 1, using Brent
    vol_2025 = 131_506 * 365 / 1_000_000
    factor = 2725.9 / (vol_2025 * 68.33)
    other = (2725.9 - 1275.4 - vol_2025 * 15.7) / 2725.9
    revenue = volume(r) * float(r["brent_usd_bbl"]) * factor
    if column == "revenue_usd_m":
        return revenue
    return revenue * (1 - other) - volume(r) * 15.7

def repeat_last(history, r, column):             # "same per barrel as last quarter"
    last = history[-1]
    return float(last[column]) / volume(last) * volume(r)

def errors(model, column, first):
    """Predict each quarter using only the quarters before it."""
    out = []
    for i in range(first, len(rows)):
        predicted = model(rows[:i], rows[i], column)
        out.append(predicted / float(rows[i][column]) - 1)
    return out

def average_miss(errs):
    return sum(abs(e) for e in errs) / len(errs)

names = [("Version 1 (simple)", simple), ("Version 2 (learned)", learned), ("Repeat last quarter", repeat_last)]
for column in ("revenue_usd_m", "ebitda_usd_m"):
    print(f"\n{column}: average miss")
    for name, model in names:
        line = f"  {name:22} 2026 only {average_miss(errors(model, column, 20)):4.0%}"
        if model is not simple:                  # version 1 was built from 2025, so no earlier test
            line += f"   2024-2026 {average_miss(errors(model, column, 12)):4.0%}"
        print(line)