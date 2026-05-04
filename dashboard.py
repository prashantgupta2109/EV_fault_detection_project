import streamlit as st
import pandas as pd
import numpy as np
import time
import datetime
import plotly.graph_objects as go
from sklearn.ensemble import RandomForestClassifier

# Page Config MUST be the very first command
st.set_page_config(page_title="Electrical Vehicle Predictive Maintenance", layout="wide", page_icon="⚡", initial_sidebar_state="collapsed")

# Ultra Compact CSS to fit everything instantly on 1 screen without scrolling
st.markdown("""
    <style>
    .stApp { background-color: #0e1117; }
    .block-container { padding-top: 3rem !important; padding-bottom: 2rem !important; max-width: 95% !important; overflow-y: auto;}
    h1 { font-size: 24px !important; margin-top: 0px !important; margin-bottom: 10px !important;}
    h3 { font-size: 16px !important; margin-top: 0px !important; margin-bottom: 5px !important;}
    
    .status-healthy { color: #00ff00; font-size: 18px; font-weight: bold; text-align: center; }
    .status-warning { color: #ffff00; font-size: 18px; font-weight: bold; text-align: center; }
    .status-fault { color: #ff0000; font-size: 18px; font-weight: bold; text-align: center; animation: blinker 1s linear infinite;}
    @keyframes blinker { 50% { opacity: 0; } }
    
    .status-box { padding: 10px; border-radius: 5px; border: 1px solid #555; background: rgba(30,30,30,0.6); }
    .label-text { font-size: 14px; color: #ccc; }
    .val-text { font-size: 16px; color: white; font-weight: bold; float: right;}
    </style>
""", unsafe_allow_html=True)

# Helper functions
@st.cache_resource
def load_model():
    X_train = pd.read_csv('X_train.csv')
    y_train = pd.read_csv('y_train.csv')
    rf = RandomForestClassifier(n_estimators=50, random_state=42)
    rf.fit(X_train, y_train['Fault Label'])
    return rf

@st.cache_data
def load_data():
    return pd.read_csv('X_test.csv')

rf = load_model()
df_live = load_data()

# Session State Initialization
if 'sim_state' not in st.session_state:
    st.session_state['sim_state'] = 'paused'
if 'idx' not in st.session_state:
    st.session_state['idx'] = 0
if 'vib_hist' not in st.session_state:
    st.session_state['vib_hist'] = []
if 'temp_hist' not in st.session_state:
    st.session_state['temp_hist'] = []
if 'fault_log' not in st.session_state:
    st.session_state['fault_log'] = []

# Top Row: Controls & Title perfectly side-by-side
ctrl_col1, ctrl_col2, ctrl_col3, title_col = st.columns([1, 1, 1, 3])
with ctrl_col1:
    if st.button("▶ START RUN", use_container_width=True):
        st.session_state['sim_state'] = 'running'
with ctrl_col2:
    if st.button("⏸ PAUSE RUN", use_container_width=True):
        st.session_state['sim_state'] = 'paused'
with ctrl_col3:
    if st.button("🔄 RESET", use_container_width=True):
        st.session_state['sim_state'] = 'paused'
        st.session_state['idx'] = 0
        st.session_state['vib_hist'] = []
        st.session_state['temp_hist'] = []
        st.session_state['fault_log'] = []
with title_col:
    st.markdown("<h1 style='text-align: right; color:#00ccff;'>⚡ Electrical Vehicle Predictive Maintenance</h1>", unsafe_allow_html=True)

st.markdown("---", unsafe_allow_html=True)

placeholder = st.empty()

def render_ui(voltage, current, temp, vib, fault_prob, pred, log_data):
    fault_map = {0.0: "SYSTEM NORMAL", 1.0: "BEARING FAULT", 2.0: "STATOR FAULT", 3.0: "ROTOR FAULT"}
    fault_name = fault_map.get(pred, "UNKNOWN FAULT")
    
    # Status Alert Rules
    if pred == 0.0 and fault_prob < 50:
        status_html = "<div class='status-box'><div class='status-healthy'>🟢 SYSTEM NORMAL</div></div>"
    elif pred == 0.0 and fault_prob >= 50:
        status_html = "<div class='status-box'><div class='status-warning'>🟡 WARNING: PRE-FAULT</div></div>"
    else:
        status_html = f"<div class='status-box'><div class='status-fault'>🔴 {fault_name}</div><div style='text-align:center;color:red;margin-top:2px;font-size:12px;font-weight:bold;'>⚠ Immediate Maintenance Required!</div></div>"

    # Gauge Chart
    fig_gauge = go.Figure(go.Indicator(
        mode="gauge+number",
        value=fault_prob,
        number={'suffix': "%", 'font': {'color': 'white', 'size': 30}},
        gauge={
            'axis': {'range': [0, 100], 'tickwidth': 1, 'tickcolor': "white"},
            'bar': {'color': "white", 'thickness': 0.2},
            'bgcolor': "rgba(0,0,0,0)",
            'borderwidth': 1,
            'bordercolor': "gray",
            'steps': [
                {'range': [0, 50], 'color': "rgba(0,255,0,0.5)"},
                {'range': [50, 75], 'color': "rgba(255,255,0,0.5)"},
                {'range': [75, 100], 'color': "rgba(255,0,0,0.5)"}],
        }))
    fig_gauge.update_layout(height=180, margin=dict(l=10, r=10, t=10, b=10), paper_bgcolor="rgba(0,0,0,0)")

    # Compressed Line Charts
    fig_vib = go.Figure()
    fig_vib.add_trace(go.Scatter(y=st.session_state['vib_hist'], mode='lines', line=dict(color='#ff33cc', width=2, shape='spline'), fill='tozeroy'))
    fig_vib.update_layout(title=dict(text="Vibration vs Time", font=dict(size=14)), template="plotly_dark", height=230, margin=dict(l=5, r=5, t=25, b=5))

    fig_temp = go.Figure()
    fig_temp.add_trace(go.Scatter(y=st.session_state['temp_hist'], mode='lines', line=dict(color='#ff9900', width=2, shape='spline'), fill='tozeroy'))
    fig_temp.update_layout(title=dict(text="Temperature vs Time", font=dict(size=14)), template="plotly_dark", height=230, margin=dict(l=5, r=5, t=25, b=5))

    with placeholder.container():
        # MIDDLE ROW: Status/Metrics (Col 1), Gauge (Col 2), Table (Col 3)
        c1, c2, c3 = st.columns([1, 1, 2])
        with c1:
            st.markdown("### System Status")
            st.markdown(status_html, unsafe_allow_html=True)
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown(f"<div><span class='label-text'>Voltage:</span><span class='val-text'>{voltage:.1f} V</span></div>", unsafe_allow_html=True)
            st.markdown(f"<div><span class='label-text'>Current:</span><span class='val-text'>{current:.2f} A</span></div>", unsafe_allow_html=True)
            st.markdown(f"<div><span class='label-text'>Temperature:</span><span class='val-text'>{temp:.1f} °C</span></div>", unsafe_allow_html=True)
            st.markdown(f"<div><span class='label-text'>Vibration:</span><span class='val-text'>{vib:.2f} g</span></div>", unsafe_allow_html=True)
        with c2:
            st.markdown("### Fault Probability")
            st.plotly_chart(fig_gauge, use_container_width=True)
        with c3:
            st.markdown("### 📋 Fault History Log")
            if len(log_data) > 0:
                df_log = pd.DataFrame(log_data, columns=["Time", "Status", "Probability"])
                st.dataframe(df_log.iloc[::-1], use_container_width=True, height=180) # Latest first
            else:
                st.info("No logs generated yet. Press '▶ START RUN' to begin.")
        
        st.markdown("---", unsafe_allow_html=True)
        
        # BOTTOM ROW: Graphs
        g1, g2 = st.columns(2)
        with g1:
            st.plotly_chart(fig_vib, use_container_width=True)
        with g2:
            st.plotly_chart(fig_temp, use_container_width=True)

# Main Loop Logic
if st.session_state['sim_state'] == 'running':
    idx = st.session_state['idx']
    
    if idx >= len(df_live):
        idx = 0
        st.session_state['vib_hist'] = []
        st.session_state['temp_hist'] = []
        st.session_state['fault_log'] = []
        
    current_row = df_live.iloc[idx:idx+1]
    
    voltage = current_row.iloc[0, 0]
    current = current_row.iloc[0, 1]
    temp    = current_row.iloc[0, 3]
    vib     = current_row.iloc[0, 4]
    
    probs = rf.predict_proba(current_row)[0]
    pred = rf.predict(current_row)[0]
    fault_prob = (1.0 - probs[0]) * 100
    
    fault_map = {0.0: "Healthy", 1.0: "Bearing Fault", 2.0: "Stator Fault", 3.0: "Rotor Fault"}
    
    if pred == 0.0 and fault_prob >= 50:
        log_stat = "Warning"
    else:
        log_stat = fault_map.get(pred, "Fault")
        
    st.session_state['vib_hist'].append(vib)
    st.session_state['temp_hist'].append(temp)
    if len(st.session_state['vib_hist']) > 30: 
        st.session_state['vib_hist'].pop(0)
        st.session_state['temp_hist'].pop(0)
        
    now_str = datetime.datetime.now().strftime("%H:%M:%S")
    st.session_state['fault_log'].append([now_str, log_stat, f"{fault_prob:.0f}%"])
    if len(st.session_state['fault_log']) > 50:
        st.session_state['fault_log'].pop(0)

    render_ui(voltage, current, temp, vib, fault_prob, pred, st.session_state['fault_log'])
    
    st.session_state['idx'] = idx + 1
    
    # 2 Seconds prevents the page from frantically reloading so the user can interact!
    time.sleep(2.0) 
    st.rerun()

else:
    if st.session_state['idx'] > 0:
        idx = st.session_state['idx'] - 1
        current_row = df_live.iloc[idx:idx+1]
        probs = rf.predict_proba(current_row)[0]
        pred = rf.predict(current_row)[0]
        fault_prob = (1.0 - probs[0]) * 100
        render_ui(current_row.iloc[0, 0], current_row.iloc[0, 1], current_row.iloc[0, 3], current_row.iloc[0, 4], fault_prob, pred, st.session_state['fault_log'])
    else:
        render_ui(0.0, 0.0, 0.0, 0.0, 0.0, 0.0, [])
