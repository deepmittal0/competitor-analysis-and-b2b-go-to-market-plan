"""Synthetic market sizing and sensitivity analysis; no external market claims."""
import csv
from pathlib import Path

SEGMENTS = [("Industrial", 120, 60), ("Retail", 80, 70),
            ("Healthcare", 50, 100), ("Technology", 100, 45)]

def size(accounts: int, profit: float, penetration: float = 1.0) -> float:
    if accounts < 0 or profit < 0 or not 0 <= penetration <= 1:
        raise ValueError("Invalid market assumption")
    return round(accounts * profit * penetration, 2)

def main():
    target = Path("reports/market_sizing.csv")
    target.parent.mkdir(exist_ok=True)
    with target.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["segment", "accounts", "profit_per_account", "low_10pct", "base_25pct", "high_50pct"])
        for name, accounts, profit in SEGMENTS:
            writer.writerow([name, accounts, profit, *[size(accounts, profit, p) for p in (.1,.25,.5)]])
if __name__ == "__main__":
    main()
