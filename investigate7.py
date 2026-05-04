import pandas as pd
import numpy as np
import re

df = pd.read_csv('c:/Users/prash/Desktop/motor_fault_detection_project/Motor_faults_dataset_clean.csv')

def clean_numeric_string(x):
    if not isinstance(x, str):
        return x
    # For 9,92E+10
    if 'E' in x or 'e' in x:
        x = x.replace(',', '.')
        try:
            return float(x)
        except:
            return np.nan
    
    # Keeping only the first dot
    parts = x.split('.')
    if len(parts) > 1:
        # join the first part (integer), a dot, and the rest concatenated
        return float(parts[0] + '.' + ''.join(parts[1:]))
    else:
        try:
            return float(x)
        except:
            return np.nan

df_clean = df.copy()
for col in df_clean.columns:
    if col != 'Fault Label':
        df_clean[col] = df_clean[col].apply(clean_numeric_string)

print("NaNs after conversion:")
print(df_clean.isna().sum())

print("\nHumidity describe:")
print(df_clean['Humidity (%)'].describe())

