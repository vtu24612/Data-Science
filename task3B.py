import pandas as pd
import numpy as np
from scipy.stats import skew

dataset_path = 'friance new.csv'

df = pd.read_csv(dataset_path, decimal=',')
print(f"\nDataset '{dataset_path}' loaded successfully.")
print("Dataset Information:")
df.info()
print("\n" + "-" * 50)

print("\nOUTLIER DETECTION & DISTRIBUTION SHAPE\n")

numerical_cols = df.select_dtypes(include=np.number).columns.tolist()
numerical_cols = [col for col in numerical_cols if 'id' not in col.lower()]

for col in numerical_cols:
    print(f"--- Analysis for Attribute: '{col}' ---")
    
    # 1. Find outliers using Interquartile Range (IQR)
    print("\nStep 1: Calculating Interquartile Range (IQR) for Outlier Detection...")
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    
    outliers = df[(df[col] < lower_bound) | (df[col] > upper_bound)]
    
    print(f"\nInterquartile Range (IQR) Analysis Results:")
    print(f"  - Q1 (25th percentile) : {Q1:.2f}")
    print(f"  - Q3 (75th percentile) : {Q3:.2f}")
    print(f"  - IQR                  : {IQR:.2f}")
    print(f"  - Outlier Lower Bound  : {lower_bound:.2f}")
    print(f"  - Outlier Upper Bound  : {upper_bound:.2f}")
    
    if not outliers.empty:
        print(f"  - Result: Found {len(outliers)} outliers for '{col}'.")
    else:
        print(f"  - Result: No outliers were detected for '{col}'.")

    # 2. Describe distribution shape using Skewness
    print("\nStep 2: Calculating Skewness to understand distribution shape...")
    skewness = df[col].skew()
    
    print(f"\nDistribution Shape Analysis Results:")
    print(f"  - Skewness Value: {skewness:.2f}")

    if -0.5 < skewness < 0.5:
        interpretation = "The distribution is fairly symmetrical."
    elif -1 < skewness <= -0.5:
        interpretation = "The distribution is moderately negatively skewed (left-skewed)."
    elif 0.5 <= skewness < 1:
        interpretation = "The distribution is moderately positively skewed (right-skewed)."
    elif skewness <= -1:
        interpretation = "The distribution is highly negatively skewed (left-skewed)."
    else:
        interpretation = "The distribution is highly positively skewed (right-skewed)."
    
    print(f"  - Interpretation: {interpretation}")
    print("\n" + "=" * 50 + "\n")

print("\n--- Task 3b Finished ---")
