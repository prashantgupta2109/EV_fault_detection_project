import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

df = pd.read_csv('c:/Users/prash/Desktop/motor_fault_detection_project/Motor_faults_dataset_cleaned.csv')
artifacts_dir = r"C:\Users\prash\.gemini\antigravity\brain\7df3ab0c-01ad-4ef3-a589-3572c3779cfc\artifacts"
os.makedirs(artifacts_dir, exist_ok=True)

# 1. Correlation heatmap
plt.figure(figsize=(10, 8))
corr = df.corr()
# dropping Fault label from correlation because it's constant
if 'Fault Label' in corr.columns:
    corr = corr.drop('Fault Label', axis=0).drop('Fault Label', axis=1)

sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".3f")
plt.title('Correlation Heatmap Among Motor Parameters')
plt.tight_layout()
plt.savefig(os.path.join(artifacts_dir, 'correlation_heatmap.png'))
plt.close()
