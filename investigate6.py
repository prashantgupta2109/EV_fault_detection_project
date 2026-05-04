import pandas as pd

df = pd.read_csv('c:/Users/prash/Desktop/motor_fault_detection_project/Motor_faults_dataset_clean.csv')

for i in df.columns:
    if df[i].dtype == object:
        out = df[i][df[i].str.contains('\?', na=False, regex=True)]
        if not out.empty:
            print(f"Col {i}:\n", out)
