
import pandas as pd
from pathlib import Path

# Input files
SALES_FILE = Path("data/raw/sales_train_validation.csv")
CALENDAR_FILE = Path("data/raw/calendar.csv")

# Output directory
OUTPUT_DIR = Path("data/processed/sales_parquet")

# Processing configuration
CHUNK_SIZE = 50

# Check input files
if not SALES_FILE.exists() or not CALENDAR_FILE.exists():
    raise FileNotFoundError("Required M5 input files were not found.")

# Prevent mixing results from previous runs
if OUTPUT_DIR.exists() and any(OUTPUT_DIR.iterdir()):
    raise RuntimeError(
        "Output directory is not empty. "
        "Check previous processing results before running again."
    )

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load calendar
calendar = pd.read_csv(CALENDAR_FILE)
calendar["date"] = pd.to_datetime(calendar["date"])

# Check calendar key uniqueness
if calendar["d"].duplicated().any():
    raise ValueError("Duplicate day identifiers found in calendar.")

# Identify columns
metadata_columns = [
    "id", "item_id", "dept_id",
    "cat_id", "store_id", "state_id"
]

sales_columns = [
    col for col in pd.read_csv(SALES_FILE, nrows=0).columns
    if col.startswith("d_")
]

total_rows_processed = 0
chunk_number = 0

print("Starting M5 sales processing...")
print("Chunk size:", CHUNK_SIZE)

# Read sales data in chunks
for chunk in pd.read_csv(SALES_FILE, chunksize=CHUNK_SIZE):

    chunk_number += 1

    # Wide-to-long transformation
    sales_long = chunk.melt(
        id_vars=metadata_columns,
        value_vars=sales_columns,
        var_name="d",
        value_name="sales"
    )

    # Integrate calendar information
    sales_long = sales_long.merge(
        calendar,
        on="d",
        how="left",
        validate="many_to_one"
    )

    # Validate calendar matching
    missing_dates = sales_long["date"].isna().sum()

    if missing_dates > 0:
        raise ValueError(
            f"Chunk {chunk_number} has {missing_dates} missing dates."
        )

    # Ensure datetime format
    sales_long["date"] = pd.to_datetime(sales_long["date"])

    # Save current chunk
    output_file = OUTPUT_DIR / (
        f"sales_chunk_{chunk_number:03d}.parquet"
    )

    sales_long.to_parquet(
        output_file,
        index=False,
        engine="pyarrow",
        compression="snappy"
    )

    total_rows_processed += len(sales_long)

    print(
        f"Chunk {chunk_number} completed | "
        f"Rows: {len(sales_long):,} | "
        f"Total: {total_rows_processed:,}"
    )

print("\nProcessing completed successfully!")
print("Total chunks:", chunk_number)
print("Total records:", f"{total_rows_processed:,}")
print("Output directory:", OUTPUT_DIR)
