import pandas as pd
import re

df = pd.read_csv('c:/Users/prash/Desktop/motor_fault_detection_project/Motor_faults_dataset_clean.csv')

# Let's inspect the Humidity column closely
humid = df['Humidity (%)']

# Check for any alphabet characters
alpha_humid = humid[humid.str.contains('[a-zA-Z]', na=False)]
print("Humidity values with alphabets:")
print(alpha_humid)

def extract_dots(x):
    return x.count('.')

print("\nDot counts in Humidity:")
print(humid.apply(extract_dots).value_counts())

print("\nDot counts in Voltage:")
print(df['Voltage (V)'].apply(extract_dots).value_counts())
