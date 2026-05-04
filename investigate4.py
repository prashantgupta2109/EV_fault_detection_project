import pandas as pd
import numpy as np

df = pd.read_csv('c:/Users/prash/Desktop/motor_fault_detection_project/Motor_faults_dataset_clean.csv')

# First let's do the "keep first dot, remove others" trick for all columns except Fault Label
for col in df.columns:
    if col != 'Fault Label':
        # Also need to handle "9,92E+10"
        # We can just replace comma with dot, right? 
        pass

# Let's find missing values
df_raw = pd.read_csv('c:/Users/prash/Desktop/motor_fault_detection_project/Motor_faults_dataset_clean.csv', na_values=['', 'NA', 'NaN', 'missing', 'null'])
print("Actual NaNs:\n", df_raw.isna().sum())

# Let's look at the specific row 1903
print("Row 1903:\n", df_raw.loc[1903])

# also look for any other rows with 'null' or such strings
for col in df_raw.columns:
    if df_raw[col].dtype == object:
        print(f"Nulls in {col}:", df_raw[col].str.contains('missing|null|nan', case=False, na=False).sum())
        null_rows = df_raw[df_raw[col].str.contains('missing|null|nan', case=False, na=False, regex=True)]
        if not null_rows.empty:
            print(null_rows)

