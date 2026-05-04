import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Ensure artifacts directory exists
artifacts_dir = r"C:\Users\prash\.gemini\antigravity\brain\4f8e0c3c-889b-41d4-9f8c-364e9601fc9e\artifacts"
os.makedirs(artifacts_dir, exist_ok=True)

print("Loading datasets...")
X_train = pd.read_csv('c:/Users/prash/Desktop/motor_fault_detection_project/X_train.csv')
y_train = pd.read_csv('c:/Users/prash/Desktop/motor_fault_detection_project/y_train.csv')
X_test = pd.read_csv('c:/Users/prash/Desktop/motor_fault_detection_project/X_test.csv')
y_test = pd.read_csv('c:/Users/prash/Desktop/motor_fault_detection_project/y_test.csv')

print("Training Random Forest Model...")
rf = RandomForestClassifier(random_state=42)
rf.fit(X_train, y_train['Fault Label'])

print("Making predictions on test set...")
y_pred = rf.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
print(f"\nEvaluating Model...")
print(f"Accuracy: {accuracy * 100:.2f}%")

print("\nConfusion Matrix:")
cm = confusion_matrix(y_test, y_pred)
print(cm)

print("\nClassification Report:")
print(classification_report(y_test, y_pred, zero_division=0))

# Plot confusion matrix
plt.figure(figsize=(6, 4))
labels = sorted(y_test['Fault Label'].unique())
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=labels, yticklabels=labels)
plt.title('Confusion Matrix')
plt.ylabel('True Label')
plt.xlabel('Predicted Label')
plt.tight_layout()

cm_path = os.path.join(artifacts_dir, 'confusion_matrix.png')
plt.savefig(cm_path)
plt.close()

print(f"\nConfusion matrix plot saved to {cm_path}")
