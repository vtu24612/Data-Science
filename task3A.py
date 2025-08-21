import pandas as pd
import numpy as np

dataset_path = 'friance new.csv'

df = pd.read_csv(dataset_path, decimal=',')
print(f"\nDataset '{dataset_path}' loaded successfully.")
print("First 5 rows of the dataset:")
print(df.head())
print("\n" + "-" * 50)

numerical_cols = df.select_dtypes(include=np.number).columns.tolist()
numerical_cols = [col for col in numerical_cols if 'id' not in col.lower()]
categorical_cols = [col for col in df.columns if df[col].dtype == 'object']

print("\n--- Calculating Central Tendency & Dispersion for Numerical Attributes ---")
for col in numerical_cols:
    mean_val = df[col].mean()
    median_val = df[col].median()
    mode_val = df[col].mode()[0]
    variance_val = df[col].var()
    std_dev_val = df[col].std()
    
    print(f"\nAttribute: '{col}'")
    print(f"  - Mean               : {mean_val:.2f}")
    print(f"  - Median             : {median_val:.2f}")
    print(f"  - Mode               : {mode_val}")
    print(f"  - Variance           : {variance_val:.2f}")
    print(f"  - Standard Deviation : {std_dev_val:.2f}")

print("\n" + "-" * 50)

print("\nMODE")
for col in categorical_cols:
    if not df[col].empty:
        mode_val = df[col].mode()[0]
        print(f"\nAttribute: '{col}'")
        print(f"  - Mode    : {mode_val}")
