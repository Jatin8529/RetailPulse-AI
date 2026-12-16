import pandas as pd

file_path = "data/raw/sales_train_validation.csv"

# Read only the header
columns = pd.read_csv(file_path, nrows = 0).columns

#Count rows without loading the complete dataset
with open(file_path, "r", encoding = "utf-8") as file:
    total_lines = sum(1 for _ in file) - 1
    
    print("Total product-store records:", total_lines)
    print("Total columns:", len(columns))
    print("Metadata columns:", list(columns[:6]))
    print("Daily sales columns:", len(columns) - 6)