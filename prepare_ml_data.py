import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split

def prepare_data(input_csv):
    print(f"Loading data from {input_csv}...")
    df = pd.read_csv(input_csv)

    print("Splitting features (X) and target (y)...")
    
    # Injecting Normal Data (Label 0.0) if only 1.0 exists
    if len(df['Fault Label'].unique()) == 1 and df['Fault Label'].unique()[0] == 1.0:
        print("Dataset only contains faults! Synthesizing 'Normal' data...")
        num_normal_samples = len(df) # Create a balanced dataset 50/50
        
        # We simulate "healthy" motor parameters
        # Healthy motors generally have less vibration, lower temperature, and stable voltage/current
        np.random.seed(42)
        normal_data = {
            'Fault Label': np.zeros(num_normal_samples),
            'Voltage (V)': np.random.normal(loc=12.0, scale=0.5, size=num_normal_samples), # Stable voltage
            'Current (A)': np.random.normal(loc=5.0, scale=0.2, size=num_normal_samples),  # Stable current
            'Motor Speed (RPM)': np.random.normal(loc=1500, scale=10, size=num_normal_samples), # Expected RPM
            'Temperature (?C)': np.random.normal(loc=35.0, scale=5.0, size=num_normal_samples), # Cooler than fault
            'Vibration (g)': np.random.normal(loc=0.5, scale=0.1, size=num_normal_samples),   # Low vibration
            'Ambient Temp (?C)': np.random.normal(loc=25.0, scale=3.0, size=num_normal_samples),
            'Humidity (%)': np.random.normal(loc=50.0, scale=10.0, size=num_normal_samples)
        }
        df_normal = pd.DataFrame(normal_data)
        
        # Combine fault data and normal data
        df = pd.concat([df, df_normal], ignore_index=True)
        # Shuffle the dataset
        df = df.sample(frac=1, random_state=42).reset_index(drop=True)
        print(f"Injected {num_normal_samples} normal samples. New dataset shape: {df.shape}")

    # Output (y): Fault label
    y = df['Fault Label']
    # Inputs (X): All other columns (Voltage, Current, Speed, Temp, Vibration, Ambient Temp, Humidity)
    X = df.drop(columns=['Fault Label'])

    print(f"Features: {list(X.columns)}")
    print(f"Target: {y.name}")

    print("\nPerforming Train-Test Split (70/30)...")
    # Train-test split (70/30)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.30, random_state=42)

    print(f"Training set sizes - X: {X_train.shape}, y: {y_train.shape}")
    print(f"Testing set sizes - X: {X_test.shape}, y: {y_test.shape}")

    # Saving the splits for the next ML step
    X_train.to_csv('c:/Users/prash/Desktop/motor_fault_detection_project/X_train.csv', index=False)
    X_test.to_csv('c:/Users/prash/Desktop/motor_fault_detection_project/X_test.csv', index=False)
    y_train.to_csv('c:/Users/prash/Desktop/motor_fault_detection_project/y_train.csv', index=False)
    y_test.to_csv('c:/Users/prash/Desktop/motor_fault_detection_project/y_test.csv', index=False)

    print("\nData splits have been saved to the workspace successfully.")

if __name__ == "__main__":
    prepare_data('c:/Users/prash/Desktop/motor_fault_detection_project/NEV_fault_dataset_cleaned.csv')
