# ⚡ Electric Vehicle & Industrial Motor Predictive Maintenance

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Random%20Forest-orange)
![Streamlit](https://img.shields.io/badge/Streamlit-Live%20Dashboard-red)
![Status](https://img.shields.io/badge/Status-Completed-success)

An end-to-end Machine Learning architecture and real-time monitoring dashboard designed to detect and predict fault conditions in Electric Vehicle (EV) and industrial induction motors before catastrophic failures occur.

## 📖 Executive Summary
In modern industrial and automotive applications, unexpected motor failures lead to significant downtime, safety hazards, and financial loss. Traditional maintenance relies on scheduled check-ups, which are often inefficient. 

This project implements an **Industrial Internet of Things (IIoT) Predictive Maintenance** approach. By continuously monitoring critical sensor data (Voltage, Current, Temperature, and Vibration), we trained an AI model to recognize the subtle, multi-variable signatures of impending mechanical and electrical failures.

## 🧠 Machine Learning Architecture

The core intelligence of this project is built upon a **Random Forest Classifier**, an ensemble learning method that constructs a multitude of decision trees during training. 

### Why Random Forest?
- **High Dimensionality**: It excels at capturing complex, non-linear relationships between physical sensor readings (e.g., the exact ratio of vibration to temperature that indicates a bearing failure).
- **Robustness**: Highly resistant to overfitting and resilient to noise in raw sensor data.
- **Performance**: Achieved **>91.8% accuracy** on unseen test data, with high precision and recall, ensuring minimal false alarms ("crying wolf") while successfully catching genuine faults.

### Fault Categories Detected
The model actively monitors and classifies the system into one of four states:
0. `SYSTEM NORMAL` - Motor is operating within safe parameters.
1. `BEARING FAULT` - Mechanical degradation detected in the rotor bearings (often preceded by high frequency vibrations).
2. `STATOR FAULT` - Electrical anomalies detected in the stationary part of the rotary system.
3. `ROTOR FAULT` - Imbalances or electrical issues detected in the rotating component.

## 🛠️ The Data Pipeline

The project is structured as a complete, production-ready data science pipeline:

1. **Data Ingestion & Cleaning (`data_cleaning.py`)**: 
   - Handles dirty sensor data, corrects European decimal formatting (e.g., `9,92` to `9.92`), and standardizes data types.
   - Drops `NaN` values to prevent mathematical errors during training.
2. **Exploratory Data Analysis (`eda.py` & `eda_heatmap.py`)**: 
   - Utilizes statistical boxplots and correlation matrices to mathematically verify physical phenomena (e.g., confirming the direct correlation between current spikes and temperature rises).
3. **Feature Engineering & Splitting (`prepare_ml_data.py`)**: 
   - Isolates features (`X`) from targets (`y`).
   - Implements a strict 70/30 Train-Test split to prevent data leakage and ensure unbiased model evaluation.
4. **Model Training (`evaluate_model.py`)**: 
   - Fits the Random Forest algorithm to the training data.
   - Generates comprehensive evaluation metrics including Accuracy, Precision, Recall, and a Confusion Matrix.

## 📈 Real-Time Streamlit Dashboard (`dashboard.py`)

To simulate a real-world SCADA (Supervisory Control and Data Acquisition) system, the project features a high-performance, single-page Streamlit application.

**Dashboard Features:**
- **Live Telemetry Stream**: Simulates 1-second interval IoT sensor readings pushing to the UI.
- **Instantaneous Probability Gauges**: Visualizes the AI's real-time confidence percentage of an impending fault.
- **Dynamic Alerting System**: Automatically shifts UI elements from Green (Healthy) to Yellow (Pre-Fault Warning) to Red (Critical Fault) based on threshold logic.
- **Historical Plotting**: Maintains a rolling window of Vibration and Temperature metrics using `Plotly`, allowing operators to visually track degradation over time.
- **Timestamped Audit Log**: Records a running history of status changes and fault probabilities for maintenance teams to review.

## 🚀 How to Run the Project Locally

**1. Clone the repository**
```bash
git clone https://github.com/prashantgupta2109/EV_fault_detection_project.git
cd EV_fault_detection_project
```

**2. Install Dependencies**
Ensure you have Python installed, then run:
```bash
pip install -r requirements.txt
```

**3. Launch the Dashboard**
Start the Streamlit server to view the live simulation:
```bash
python -m streamlit run dashboard.py
```
*The dashboard will automatically open in your default web browser at `http://localhost:8501`.*

## 📌 Future Enhancements
- Integration with Apache Kafka for handling true distributed streaming data.
- Implementation of Deep Learning (LSTM Networks) to capture chronological degradation patterns over longer time-horizons.
- Deployment of the inference engine to edge devices (e.g., Raspberry Pi) near the physical motors.

---
*Developed as a comprehensive showcase of applied Data Science in Industrial IoT.*
