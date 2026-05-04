import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

df = pd.read_csv('c:/Users/prash/Desktop/motor_fault_detection_project/NEV_fault_dataset_cleaned.csv')
artifacts_dir = r"C:\Users\prash\.gemini\antigravity\brain\4f8e0c3c-889b-41d4-9f8c-364e9601fc9e\artifacts"
os.makedirs(artifacts_dir, exist_ok=True)

# 1. Correlation heatmap
plt.figure(figsize=(10, 8))
corr = df.corr()

# No longer dropping Fault Label because we now have an informative multiclass property!
sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".3f")
plt.title('Correlation Heatmap Among Motor Parameters')
plt.tight_layout()
plt.savefig(os.path.join(artifacts_dir, 'correlation_heatmap.png'))
plt.close()

print("\nHeatmap successfully generated and saved.")
