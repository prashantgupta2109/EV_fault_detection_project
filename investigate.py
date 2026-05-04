import pandas as pd

df = pd.read_csv('c:/Users/prash/Desktop/motor_fault_detection_project/Motor_faults_dataset_clean.csv')
print("Columns:", df.columns)
print("Data Types:\n", df.dtypes)
print("\nUnique types in Humidity:")
print(df['Humidity (%)'].apply(type).value_counts())

print("\nSample Humidity values:")
print(df['Humidity (%)'].head(10))

# Try to find non-numeric or differently formatted humidity
non_numeric_humid = df['Humidity (%)'][pd.to_numeric(df['Humidity (%)'], errors='coerce').isna()]
print("\nNon-numeric Humidity values before any cleaning (first 10):")
print(non_numeric_humid.head(20))

print("\nMissing values:")
print(df.isna().sum())

