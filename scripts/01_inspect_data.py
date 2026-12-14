
from pathlib import Path
import pandas as pd

# Locate the raw dataset folder
DATA_DIR = Path("data/raw")

sales_file = DATA_DIR / "sales_train_validation.csv"
calendar_file = DATA_DIR / "calendar.csv"
prices_file = DATA_DIR / "sell_prices.csv"

# Check that all three files exist
for file in [sales_file, calendar_file, prices_file]:
    if not file.exists():
        raise FileNotFoundError(f"File not found: {file}")

print("\n========== 1. SALES DATA ==========")

# Read only the first 5 rows.
# The sales file is very wide, so we avoid loading it fully.
sales = pd.read_csv(sales_file, nrows=5)

print("Preview shape:", sales.shape)
print("\nColumn names (first 15):")
print(sales.columns[:15].tolist())

print("\nFirst 5 rows (selected columns):")
day_columns = [col for col in sales.columns if col.startswith("d_")]

selected_columns = (
    ["id", "item_id", "dept_id", "cat_id", "store_id", "state_id"]
    + day_columns[:5]
)

print(sales[selected_columns].to_string(index=False))

print("\n========== 2. CALENDAR DATA ==========")

calendar = pd.read_csv(calendar_file)

print("Shape:", calendar.shape)
print("\nColumns:")
print(calendar.columns.tolist())

print("\nFirst 5 rows:")
print(calendar.head().to_string(index=False))

print("\nMissing values:")
print(calendar.isnull().sum())

print("\n========== 3. SELL PRICES DATA ==========")

prices = pd.read_csv(prices_file, nrows=5)

print("Preview shape:", prices.shape)
print("\nColumns:")
print(prices.columns.tolist())

print("\nFirst 5 rows:")
print(prices.head().to_string(index=False))

print("\n========== INSPECTION COMPLETE ==========")
