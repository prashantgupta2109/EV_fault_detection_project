import pandas as pd

def perform_data_cleaning(input_path, output_path):
    print(f"Loading data from {input_path}")
    df = pd.read_csv(input_path)

    # 1. Fix corrupted column (Humidity)
    # The Humidity column contains a corrupted value like '9,92E+10' with a comma instead of a dot.
    print("Fixing corrupted column (Humidity)...")
    df['Humidity (%)'] = df['Humidity (%)'].astype(str).str.replace(',', '.')

    # 2. Convert all columns to numeric
    # All numeric columns have extraneous dots added as thousands separators (e.g., 8.048.544.972.606.560)
    print("Converting all columns to numeric...")
    def fix_dots(x):
        if pd.isna(x):
            return x
        x = str(x)
        parts = x.split('.')
        if len(parts) > 1:
            # Keep the first dot, concatenate the rest
            return parts[0] + '.' + ''.join(parts[1:])
        return x

    for col in df.columns:
        if col != 'Fault Label':
            # Apply the dot fix
            df[col] = df[col].apply(fix_dots)
            # Convert to numeric, coercing any remaining unparsable errors to NaN
            df[col] = pd.to_numeric(df[col], errors='coerce')

    # 3. Remove missing value
    missing_before = df.isna().sum().sum()
    print(f"Missing values found: {missing_before}")
    print("Removing missing values...")
    df_clean = df.dropna()

    print(f"Dataset shape before cleaning: {df.shape}")
    print(f"Dataset shape after cleaning: {df_clean.shape}")

    df_clean.to_csv(output_path, index=False)
    print(f"Data cleaning successfully completed! Saved to {output_path}")

if __name__ == '__main__':
    input_file = 'c:/Users/prash/Desktop/motor_fault_detection_project/NEV_fault_dataset new.csv'
    output_file = 'c:/Users/prash/Desktop/motor_fault_detection_project/NEV_fault_dataset_cleaned.csv'
    perform_data_cleaning(input_file, output_file)
