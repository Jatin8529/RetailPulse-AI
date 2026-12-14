
from pathlib import Path
import pandas as pd

DATA_DIR = Path("data/raw")

sales_file = DATA_DIR / "sales_train_validation.csv"
calendar_file = DATA_DIR / "calendar.csv"

# Step 1: Load a small sample of sales records
sales = pd.read_csv(sales_file, nrows=20)

# Step 2: Identify metadata columns
metadata_columns = [
    "id",
    "item_id",
    "dept_id",
    "cat_id",
    "store_id",
    "state_id"
]

# Step 3: Identify daily sales columns
day_columns = [
    col for col in sales.columns
    if col.startswith("d_")
]

print("Original sales shape:", sales.shape)

# Step 4: Convert wide format into long format
sales_long = sales.melt(
    id_vars=metadata_columns,
    value_vars=day_columns,
    var_name="d",
    value_name="sales"
)

print("\nTransformed sales shape:", sales_long.shape)

# Step 5: Load calendar data
calendar = pd.read_csv(calendar_file)

# Step 6: Attach actual dates to sales records
sales_long = sales_long.merge(
    calendar[["d", "date", "wm_yr_wk", "weekday", "month", "year"]],
    on="d",
    how="left",
    validate="many_to_one"
)

# Convert date column from string to datetime
sales_long["date"] = pd.to_datetime(sales_long["date"])

print("\nDate column type:", sales_long["date"].dtype)

# Step 7: Inspect the transformed dataset
print("\nFinal transformed shape:", sales_long.shape)

print("\nFirst 10 records:")
print(
    sales_long[
        ["item_id", "store_id", "d", "date", "sales"]
    ].head(10).to_string(index=False)
)

print("\nMissing dates:", sales_long["date"].isna().sum())

print("\nData types:")
print(sales_long.dtypes)

# Step 8: Save our sample output
output_dir = Path("data/processed")
output_dir.mkdir(parents=True, exist_ok=True)

sales_long.to_csv(
    output_dir / "sales_sample_long.csv",
    index=False
)

print("\nSaved: data/processed/sales_sample_long.csv")
