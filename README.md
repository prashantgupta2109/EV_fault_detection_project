# ⚡ EV Predictive Maintenance & Motor Fault Detection

An end-to-end Machine Learning project designed to monitor industrial motor sensors in real-time and predict potential faults before critical failures occur. 

## 📖 Overview
This project simulates an industrial IoT pipeline for Electric Vehicle (EV) and industrial induction motors. It takes raw sensor data, processes it, trains a Random Forest Classifier to distinguish between healthy and faulty states, and deploys the model via a live interactive dashboard.

## ✨ Key Features
- **Real-Time Dashboard**: A high-performance Streamlit dashboard simulating live sensor data streams.
- **Machine Learning**: Utilizes a Random Forest algorithm to achieve >91% accuracy in detecting bearing, stator, and rotor faults.
- **Data Pipeline**: Fully implemented data cleaning and exploratory data analysis (EDA) scripts.
- **Visualizations**: Interactive Plotly graphs and probability gauges for instantaneous health assessment.

## 🚀 How to Run the Dashboard
1. Ensure you have the necessary dependencies installed:
```bash
pip install -r requirements.txt
```
2. Start the Streamlit application:
```bash
python -m streamlit run dashboard.py
```
3. Open your browser and navigate to `http://localhost:8501`.

## 📁 Project Structure
- `dashboard.py`: The main Streamlit web application.
- `data_cleaning.py`: Script used for cleaning the raw sensor dataset.
- `eda.py` & `eda_heatmap.py`: Exploratory Data Analysis and visualization scripts.
- `prepare_ml_data.py`: Prepares the train/test splits for the machine learning model.
- `evaluate_model.py`: Trains and scores the Random Forest classifier.
- `simulate_real_time.py`: A terminal-based real-time prediction simulation.
- `ProjectWalkthrough_EVpredictive_maintenance`: A comprehensive guide explaining the methodology behind this project.

## 📊 Sensor Data Tracked
- Voltage (V)
- Current (A)
- Temperature (°C)
- Vibration (g)

---
*Built as a comprehensive guide to understanding IoT Predictive Maintenance pipelines.*
