
from pathlib import Path
import pandas as pd

DATA_DIR = Path("data/raw")

sales_file = DATA_DIR / "sales_train_validation.csv"
calendar_file = DATA_DIR / "calendar.csv"
prices_file = DATA_DIR / "sell_prices.csv"

# 1. Inspect sales columns without loading sales records
sales_header = pd.read_csv(sales_file, nrows=0)

day_columns = [
    col for col in sales_header.columns
    if col.startswith("d_")
]

print("\n========== SALES STRUCTURE ==========")
print("Daily sales columns:", len(day_columns))
print("First day:", day_columns[0])
print("Last day:", day_columns[-1])

# 2. Inspect calendar relationships
calendar = pd.read_csv(calendar_file)

print("\n========== CALENDAR VALIDATION ==========")
print("Calendar records:", len(calendar))
print("First date:", calendar["date"].min())
print("Last date:", calendar["date"].max())
print("Unique day identifiers:", calendar["d"].nunique())
print("Duplicate day identifiers:", calendar["d"].duplicated().sum())

# Check whether every sales day exists in the calendar
sales_days = set(day_columns)
calendar_days = set(calendar["d"])

print("\nSales days missing from calendar:",
      len(sales_days - calendar_days))

print("Extra calendar days:",
      len(calendar_days - sales_days))

# 3. Inspect price dataset using chunks
print("\n========== PRICE DATA VALIDATION ==========")

price_rows = 0
price_min = float("inf")
price_max = float("-inf")

for chunk in pd.read_csv(
    prices_file,
    usecols=["store_id", "item_id", "wm_yr_wk", "sell_price"],
    chunksize=100000
):
    price_rows += len(chunk)
    price_min = min(price_min, chunk["sell_price"].min())
    price_max = max(price_max, chunk["sell_price"].max())

print("Total price records:", price_rows)
print("Minimum recorded price:", price_min)
print("Maximum recorded price:", price_max)

print("\nValidation completed.")
