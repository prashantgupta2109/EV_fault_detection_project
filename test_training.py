import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.metrics import classification_report

X_train = pd.read_csv('c:/Users/prash/Desktop/motor_fault_detection_project/X_train.csv')
y_train = pd.read_csv('c:/Users/prash/Desktop/motor_fault_detection_project/y_train.csv')

print("Unique classes in y_train:", y_train['Fault Label'].unique())

try:
    rf = RandomForestClassifier(random_state=42)
    rf.fit(X_train, y_train['Fault Label'])
    print("Random Forest fitted successfully.")
except ValueError as e:
    print(f"Random Forest fit error: {e}")

try:
    svc = SVC(probability=True, random_state=42)
    svc.fit(X_train, y_train['Fault Label'])
    print("SVC fitted successfully.")
except ValueError as e:
    print(f"SVC fit error: {e}")
