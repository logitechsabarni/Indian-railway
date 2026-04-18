import streamlit as st
import pandas as pd
import numpy as np
import requests
import json
from datetime import datetime, timedelta
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error
import random
import warnings
warnings.filterwarnings('ignore')

# ========================
# PAGE CONFIG
# ========================
st.set_page_config(
    page_title="🚄 Indian Railways Intelligence Hub",
    page_icon="🚂",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ========================
# PREMIUM CSS
# ========================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Rajdhani:wght@300;400;500;600;700&family=Nunito:wght@300;400;600;700;800&family=Space+Mono:wght@400;700&display=swap');

    :root {
        --primary: #00e5ff;
        --secondary: #7c3aed;
        --accent: #f59e0b;
        --success: #10b981;
        --danger: #ef4444;
        --warning: #f59e0b;
        --bg-dark: #050d1a;
        --bg-card: rgba(255,255,255,0.04);
        --border: rgba(0,229,255,0.15);
        --text-primary: #e2f4ff;
        --text-muted: #7a9bb5;
    }

    * { box-sizing: border-box; }

    body, .main, .block-container {
        background: var(--bg-dark) !important;
        color: var(--text-primary) !important;
        font-family: 'Nunito', sans-serif !important;
    }

    .block-container { padding: 1.5rem 2rem !important; max-width: 100% !important; }

    /* ---- HEADER ---- */
    .hero-header {
        background: linear-gradient(135deg, #050d1a 0%, #0a1628 40%, #12052e 100%);
        border: 1px solid var(--border);
        border-radius: 24px;
        padding: 32px 40px;
        margin-bottom: 28px;
        position: relative;
        overflow: hidden;
    }
    .hero-header::before {
        content: '';
        position: absolute;
        top: -50%; left: -10%;
        width: 60%; height: 200%;
        background: radial-gradient(ellipse, rgba(0,229,255,0.07) 0%, transparent 60%);
        pointer-events: none;
    }
    .hero-header::after {
        content: '';
        position: absolute;
        top: -50%; right: -10%;
        width: 50%; height: 200%;
        background: radial-gradient(ellipse, rgba(124,58,237,0.07) 0%, transparent 60%);
        pointer-events: none;
    }
    .hero-title {
        font-family: 'Rajdhani', sans-serif;
        font-size: 3rem;
        font-weight: 700;
        background: linear-gradient(90deg, #00e5ff 0%, #7c3aed 50%, #f59e0b 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
        letter-spacing: 2px;
    }
    .hero-sub {
        font-family: 'Space Mono', monospace;
        font-size: 0.75rem;
        color: var(--text-muted);
        letter-spacing: 3px;
        margin-top: 6px;
        text-transform: uppercase;
    }
    .live-badge {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        background: rgba(16,185,129,0.15);
        border: 1px solid rgba(16,185,129,0.4);
        border-radius: 50px;
        padding: 4px 14px;
        font-size: 12px;
        font-weight: 700;
        color: #10b981;
        letter-spacing: 1px;
    }
    .live-dot {
        width: 8px; height: 8px;
        background: #10b981;
        border-radius: 50%;
        animation: pulse-dot 1.5s infinite;
    }
    @keyframes pulse-dot {
        0%, 100% { opacity:1; transform: scale(1); box-shadow: 0 0 0 0 rgba(16,185,129,0.7); }
        50% { opacity:0.7; transform: scale(1.2); box-shadow: 0 0 0 6px rgba(16,185,129,0); }
    }

    /* ---- METRICS ---- */
    .metric-card {
        background: var(--bg-card);
        border: 1px solid var(--border);
        border-radius: 16px;
        padding: 20px;
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }
    .metric-card::before {
        content: '';
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 3px;
        background: linear-gradient(90deg, var(--primary), var(--secondary));
        border-radius: 16px 16px 0 0;
    }
    .metric-card:hover {
        border-color: rgba(0,229,255,0.4);
        transform: translateY(-3px);
        box-shadow: 0 12px 30px rgba(0,229,255,0.1);
    }
    .metric-value {
        font-family: 'Rajdhani', sans-serif;
        font-size: 2.2rem;
        font-weight: 700;
        color: var(--primary);
        line-height: 1;
    }
    .metric-label {
        font-size: 0.75rem;
        color: var(--text-muted);
        text-transform: uppercase;
        letter-spacing: 1.5px;
        margin-top: 4px;
    }
    .metric-delta {
        font-size: 0.8rem;
        font-weight: 600;
        margin-top: 8px;
    }
    .delta-up { color: #10b981; }
    .delta-down { color: #ef4444; }

    /* ---- TRAIN CARD ---- */
    .train-card {
        background: linear-gradient(135deg, rgba(0,229,255,0.05) 0%, rgba(124,58,237,0.05) 100%);
        border: 1px solid var(--border);
        border-radius: 20px;
        padding: 24px;
        margin: 12px 0;
        transition: all 0.3s ease;
        animation: slideUp 0.5s ease-out;
    }
    @keyframes slideUp {
        from { opacity:0; transform: translateY(20px); }
        to { opacity:1; transform: translateY(0); }
    }
    .train-card:hover {
        border-color: rgba(0,229,255,0.5);
        box-shadow: 0 16px 40px rgba(0,229,255,0.12);
        transform: translateY(-4px);
    }

    /* ---- BADGES ---- */
    .badge {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 50px;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 0.5px;
        text-transform: uppercase;
    }
    .badge-green { background: rgba(16,185,129,0.2); color: #10b981; border: 1px solid rgba(16,185,129,0.4); }
    .badge-yellow { background: rgba(245,158,11,0.2); color: #f59e0b; border: 1px solid rgba(245,158,11,0.4); }
    .badge-red { background: rgba(239,68,68,0.2); color: #ef4444; border: 1px solid rgba(239,68,68,0.4); }
    .badge-blue { background: rgba(0,229,255,0.1); color: #00e5ff; border: 1px solid rgba(0,229,255,0.3); }
    .badge-purple { background: rgba(124,58,237,0.2); color: #a78bfa; border: 1px solid rgba(124,58,237,0.4); }

    /* ---- SIGNAL DOTS ---- */
    .sig-dot {
        display: inline-block;
        width: 14px; height: 14px;
        border-radius: 50%;
        margin-right: 6px;
        vertical-align: middle;
        animation: sigblink 2s infinite;
    }
    .sig-green { background: #10b981; box-shadow: 0 0 10px #10b981; }
    .sig-yellow { background: #f59e0b; box-shadow: 0 0 10px #f59e0b; }
    .sig-red { background: #ef4444; box-shadow: 0 0 10px #ef4444; animation: sigblink-red 0.8s infinite; }
    @keyframes sigblink { 0%,100%{opacity:1} 50%{opacity:0.6} }
    @keyframes sigblink-red { 0%,100%{opacity:1; transform:scale(1)} 50%{opacity:0.5; transform:scale(1.2)} }

    /* ---- TABS ---- */
    .stTabs [data-baseweb="tab-list"] {
        background: rgba(255,255,255,0.03);
        border-radius: 12px;
        padding: 4px;
        border: 1px solid var(--border);
        gap: 2px;
    }
    .stTabs [data-baseweb="tab"] {
        background: transparent;
        border-radius: 8px;
        color: var(--text-muted) !important;
        font-family: 'Nunito', sans-serif;
        font-weight: 600;
        font-size: 14px;
        padding: 8px 20px;
        transition: all 0.2s;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, rgba(0,229,255,0.15), rgba(124,58,237,0.15)) !important;
        color: var(--primary) !important;
        border: 1px solid var(--border) !important;
    }

    /* ---- BUTTONS ---- */
    .stButton > button {
        background: linear-gradient(135deg, #00e5ff 0%, #7c3aed 100%) !important;
        color: #050d1a !important;
        border: none !important;
        border-radius: 12px !important;
        font-family: 'Rajdhani', sans-serif !important;
        font-weight: 700 !important;
        font-size: 15px !important;
        letter-spacing: 1px !important;
        padding: 10px 28px !important;
        transition: all 0.3s ease !important;
        text-transform: uppercase !important;
    }
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 20px rgba(0,229,255,0.35) !important;
    }

    /* ---- INPUTS ---- */
    .stSelectbox > div > div, .stTextInput > div > div > input, .stTextArea > div > div > textarea {
        background: rgba(255,255,255,0.05) !important;
        border: 1px solid var(--border) !important;
        border-radius: 10px !important;
        color: var(--text-primary) !important;
        font-family: 'Nunito', sans-serif !important;
    }

    /* ---- AI CHAT ---- */
    .ai-chat-bubble-user {
        background: linear-gradient(135deg, rgba(124,58,237,0.2), rgba(0,229,255,0.1));
        border: 1px solid rgba(124,58,237,0.4);
        border-radius: 18px 18px 4px 18px;
        padding: 14px 18px;
        margin: 10px 0 10px 20%;
        color: #e2f4ff;
        font-size: 14px;
    }
    .ai-chat-bubble-bot {
        background: rgba(0,229,255,0.06);
        border: 1px solid rgba(0,229,255,0.2);
        border-radius: 18px 18px 18px 4px;
        padding: 14px 18px;
        margin: 10px 20% 10px 0;
        color: #e2f4ff;
        font-size: 14px;
    }
    .ai-avatar {
        display: inline-block;
        width: 32px; height: 32px;
        background: linear-gradient(135deg, #00e5ff, #7c3aed);
        border-radius: 50%;
        text-align: center;
        line-height: 32px;
        font-size: 16px;
        margin-right: 8px;
        vertical-align: middle;
    }
    .ai-thinking {
        display: inline-flex;
        gap: 4px;
        align-items: center;
        padding: 8px 16px;
        color: var(--text-muted);
        font-style: italic;
        font-size: 13px;
    }
    .dot-flashing {
        display: inline-block;
        width: 6px; height: 6px;
        background: var(--primary);
        border-radius: 50%;
        animation: dot-flash 1.2s linear infinite;
    }
    .dot-flashing:nth-child(2) { animation-delay: 0.2s; }
    .dot-flashing:nth-child(3) { animation-delay: 0.4s; }
    @keyframes dot-flash { 0%,80%,100%{opacity:0.3} 40%{opacity:1} }

    /* ---- SECTION HEADERS ---- */
    .section-header {
        display: flex;
        align-items: center;
        gap: 12px;
        margin-bottom: 20px;
        padding-bottom: 12px;
        border-bottom: 1px solid var(--border);
    }
    .section-title {
        font-family: 'Rajdhani', sans-serif;
        font-size: 1.4rem;
        font-weight: 600;
        color: var(--text-primary);
        letter-spacing: 1px;
    }
    .section-line {
        flex: 1;
        height: 1px;
        background: linear-gradient(90deg, var(--border) 0%, transparent 100%);
    }

    /* ---- TABLE ---- */
    .dataframe { background: transparent !important; }
    .stDataFrame { border: 1px solid var(--border) !important; border-radius: 12px !important; overflow: hidden; }

    /* ---- SIDEBAR ---- */
    .css-1d391kg, [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #070f1f 0%, #0d0721 100%) !important;
        border-right: 1px solid var(--border) !important;
    }

    /* ---- PROGRESS BARS ---- */
    .progress-bar-wrap {
        background: rgba(255,255,255,0.06);
        border-radius: 50px;
        height: 8px;
        overflow: hidden;
        margin-top: 6px;
    }
    .progress-bar-fill {
        height: 100%;
        border-radius: 50px;
        transition: width 1s ease;
    }

    /* ---- INFO BOX ---- */
    .info-box {
        background: rgba(0,229,255,0.06);
        border-left: 4px solid var(--primary);
        border-radius: 0 12px 12px 0;
        padding: 14px 18px;
        margin: 12px 0;
        font-size: 14px;
    }
    .warn-box {
        background: rgba(245,158,11,0.06);
        border-left: 4px solid var(--warning);
        border-radius: 0 12px 12px 0;
        padding: 14px 18px;
        margin: 12px 0;
        font-size: 14px;
    }
    .danger-box {
        background: rgba(239,68,68,0.06);
        border-left: 4px solid var(--danger);
        border-radius: 0 12px 12px 0;
        padding: 14px 18px;
        margin: 12px 0;
        font-size: 14px;
    }

    /* ---- SCROLLBAR ---- */
    ::-webkit-scrollbar { width: 6px; }
    ::-webkit-scrollbar-track { background: transparent; }
    ::-webkit-scrollbar-thumb { background: rgba(0,229,255,0.25); border-radius: 3px; }

    /* hide default streamlit elements */
    #MainMenu, footer, header { visibility: hidden; }
    .stDeployButton { display: none; }
</style>
""", unsafe_allow_html=True)

# ========================
# DATA & CONFIG
# ========================
TRAINS_DATABASE = [
    {"number": "12001", "name": "Shatabdi Express", "source": "Delhi", "destination": "Agra", "departure": "06:00", "arrival": "08:00", "category": "Shatabdi", "distance": 240, "coaches": 12, "fare_2A": 850, "fare_CC": 620},
    {"number": "15015", "name": "Brahmaputra Mail", "source": "Kolkata", "destination": "Guwahati", "departure": "16:00", "arrival": "11:00", "category": "Mail", "distance": 1000, "coaches": 18, "fare_2A": 1450, "fare_SL": 380},
    {"number": "12952", "name": "Mumbai Rajdhani", "source": "Mumbai", "destination": "Delhi", "departure": "16:50", "arrival": "08:10", "category": "Rajdhani", "distance": 1384, "coaches": 20, "fare_1A": 4750, "fare_2A": 2800},
    {"number": "12309", "name": "Rajendra Nagar Rajdhani", "source": "Delhi", "destination": "Patna", "departure": "17:00", "arrival": "09:00", "category": "Rajdhani", "distance": 998, "coaches": 16, "fare_1A": 3600, "fare_2A": 2100},
    {"number": "12002", "name": "Bhopal Shatabdi", "source": "Delhi", "destination": "Bhopal", "departure": "10:15", "arrival": "15:30", "category": "Shatabdi", "distance": 702, "coaches": 14, "fare_CC": 945, "fare_2S": 335},
    {"number": "12622", "name": "Tamil Nadu Express", "source": "Chennai", "destination": "Delhi", "departure": "21:00", "arrival": "09:25", "category": "Express", "distance": 2175, "coaches": 24, "fare_2A": 2150, "fare_SL": 545},
    {"number": "12673", "name": "Cheran SF Express", "source": "Chennai", "destination": "Coimbatore", "departure": "15:10", "arrival": "21:30", "category": "Express", "distance": 495, "coaches": 18, "fare_2A": 890, "fare_SL": 225},
    {"number": "14005", "name": "Howrah Bombay Mail", "source": "Kolkata", "destination": "Mumbai", "departure": "20:10", "arrival": "07:45", "category": "Mail", "distance": 2001, "coaches": 22, "fare_2A": 1980, "fare_SL": 510},
    {"number": "12301", "name": "Howrah Rajdhani", "source": "Kolkata", "destination": "Delhi", "departure": "14:05", "arrival": "09:55", "category": "Rajdhani", "distance": 1441, "coaches": 20, "fare_1A": 4600, "fare_2A": 2700},
    {"number": "12431", "name": "Trivandrum Rajdhani", "source": "Trivandrum", "destination": "Delhi", "departure": "11:00", "arrival": "20:30", "category": "Rajdhani", "distance": 3077, "coaches": 18, "fare_1A": 6200, "fare_2A": 3650},
    {"number": "12259", "name": "Sealdah Duronto", "source": "Kolkata", "destination": "Delhi", "departure": "20:00", "arrival": "11:30", "category": "Duronto", "distance": 1442, "coaches": 22, "fare_2A": 2400, "fare_SL": 620},
    {"number": "22691", "name": "Bengaluru Rajdhani", "source": "Bengaluru", "destination": "Delhi", "departure": "20:00", "arrival": "05:30", "category": "Rajdhani", "distance": 2429, "coaches": 20, "fare_1A": 5100, "fare_2A": 3000},
]

SIGNAL_PATTERNS = {
    "Delhi → Agra": [
        {"station": "Delhi Cantt", "signal": "Green", "status": "Clear", "platform": 3},
        {"station": "Faridabad Jn", "signal": "Yellow", "status": "Caution", "platform": 1},
        {"station": "Palwal", "signal": "Green", "status": "Clear", "platform": 2},
        {"station": "Mathura Jn", "signal": "Green", "status": "Clear", "platform": 4},
        {"station": "Agra Cantt", "signal": "Green", "status": "Clear", "platform": 2},
    ],
    "Mumbai → Delhi": [
        {"station": "Mumbai Central", "signal": "Green", "status": "Clear", "platform": 1},
        {"station": "Surat", "signal": "Yellow", "status": "Caution", "platform": 2},
        {"station": "Vadodara Jn", "signal": "Green", "status": "Clear", "platform": 3},
        {"station": "Ratlam Jn", "signal": "Yellow", "status": "Caution", "platform": 1},
        {"station": "Bhopal Jn", "signal": "Red", "status": "Stop", "platform": 4},
        {"station": "Jhansi Jn", "signal": "Yellow", "status": "Caution", "platform": 2},
        {"station": "Gwalior Jn", "signal": "Green", "status": "Clear", "platform": 1},
        {"station": "Agra Cantt", "signal": "Green", "status": "Clear", "platform": 3},
        {"station": "Delhi Cantt", "signal": "Green", "status": "Clear", "platform": 2},
    ],
    "Kolkata → Guwahati": [
        {"station": "Kolkata", "signal": "Green", "status": "Clear", "platform": 6},
        {"station": "Asansol Jn", "signal": "Yellow", "status": "Caution", "platform": 1},
        {"station": "Durgapur", "signal": "Green", "status": "Clear", "platform": 2},
        {"station": "Malda Town", "signal": "Yellow", "status": "Caution", "platform": 3},
        {"station": "New Jalpaiguri", "signal": "Green", "status": "Clear", "platform": 1},
        {"station": "Guwahati", "signal": "Green", "status": "Clear", "platform": 4},
    ],
    "Chennai → Delhi": [
        {"station": "Chennai Central", "signal": "Green", "status": "Clear", "platform": 8},
        {"station": "Vijayawada Jn", "signal": "Yellow", "status": "Caution", "platform": 2},
        {"station": "Hyderabad Deccan", "signal": "Green", "status": "Clear", "platform": 1},
        {"station": "Aurangabad", "signal": "Red", "status": "Stop", "platform": 3},
        {"station": "Pune Jn", "signal": "Green", "status": "Clear", "platform": 5},
        {"station": "Mumbai CSMT", "signal": "Green", "status": "Clear", "platform": 2},
        {"station": "Bhopal Jn", "signal": "Yellow", "status": "Caution", "platform": 4},
        {"station": "Agra Cantt", "signal": "Green", "status": "Clear", "platform": 1},
        {"station": "Delhi", "signal": "Green", "status": "Clear", "platform": 9},
    ],
    "Delhi → Patna": [
        {"station": "Delhi Jn", "signal": "Green", "status": "Clear", "platform": 2},
        {"station": "Kanpur Central", "signal": "Yellow", "status": "Caution", "platform": 1},
        {"station": "Allahabad Jn", "signal": "Green", "status": "Clear", "platform": 3},
        {"station": "Varanasi Jn", "signal": "Green", "status": "Clear", "platform": 4},
        {"station": "Patna Jn", "signal": "Green", "status": "Clear", "platform": 5},
    ],
    "Delhi → Bhopal": [
        {"station": "Hazrat Nizamuddin", "signal": "Green", "status": "Clear", "platform": 3},
        {"station": "Agra Cantt", "signal": "Green", "status": "Clear", "platform": 2},
        {"station": "Gwalior Jn", "signal": "Yellow", "status": "Caution", "platform": 1},
        {"station": "Jhansi Jn", "signal": "Green", "status": "Clear", "platform": 4},
        {"station": "Bhopal Jn", "signal": "Green", "status": "Clear", "platform": 2},
    ],
    "Chennai → Coimbatore": [
        {"station": "Chennai Central", "signal": "Green", "status": "Clear", "platform": 4},
        {"station": "Katpadi Jn", "signal": "Yellow", "status": "Caution", "platform": 1},
        {"station": "Salem Jn", "signal": "Green", "status": "Clear", "platform": 2},
        {"station": "Erode Jn", "signal": "Green", "status": "Clear", "platform": 3},
        {"station": "Coimbatore Jn", "signal": "Green", "status": "Clear", "platform": 1},
    ],
    "Kolkata → Mumbai": [
        {"station": "Howrah", "signal": "Green", "status": "Clear", "platform": 12},
        {"station": "Kharagpur Jn", "signal": "Yellow", "status": "Caution", "platform": 2},
        {"station": "Rourkela", "signal": "Green", "status": "Clear", "platform": 1},
        {"station": "Raipur Jn", "signal": "Red", "status": "Stop", "platform": 3},
        {"station": "Nagpur Jn", "signal": "Yellow", "status": "Caution", "platform": 4},
        {"station": "Bhusaval Jn", "signal": "Green", "status": "Clear", "platform": 2},
        {"station": "Mumbai CSMT", "signal": "Green", "status": "Clear", "platform": 7},
    ],
}

def get_route_key(train):
    return f"{train['source']} → {train['destination']}"

def get_signals(train):
    key = get_route_key(train)
    return SIGNAL_PATTERNS.get(key, [
        {"station": train['source'], "signal": "Green", "status": "Clear", "platform": 1},
        {"station": train['destination'], "signal": "Green", "status": "Clear", "platform": 2},
    ])

# ========================
# ML MODEL
# ========================
class AdvancedDelayPredictor:
    def __init__(self):
        np.random.seed(42)
        n = 2000
        X = np.column_stack([
            np.random.randint(0, 24, n),      # hour
            np.random.randint(0, 7, n),        # day_of_week
            np.random.randint(0, 10, n),       # red_signals
            np.random.randint(0, 15, n),       # yellow_signals
            np.random.uniform(0, 100, n),      # congestion
            np.random.uniform(0, 5, n),        # weather
            np.random.uniform(100, 3000, n),   # distance
            np.random.randint(12, 24, n),      # coaches
        ])
        y = (
            X[:,2] * 8 + X[:,3] * 3
            + X[:,4] * 0.3
            + X[:,5] * 2
            + (X[:,0] >= 8) * (X[:,0] <= 18) * 5
            + np.random.normal(0, 4, n)
        ).clip(0, 240)

        self.scaler = StandardScaler()
        X_s = self.scaler.fit_transform(X)
        self.rf = RandomForestRegressor(n_estimators=150, max_depth=8, random_state=42)
        self.gb = GradientBoostingRegressor(n_estimators=100, max_depth=4, random_state=42)
        self.rf.fit(X_s, y)
        self.gb.fit(X_s, y)

    def predict(self, hour, dow, reds, yellows, cong, weather, dist, coaches):
        X = np.array([[hour, dow, reds, yellows, cong, weather, dist, coaches]])
        X_s = self.scaler.transform(X)
        rf_pred = self.rf.predict(X_s)[0]
        gb_pred = self.gb.predict(X_s)[0]
        ensemble = (rf_pred * 0.6 + gb_pred * 0.4)
        confidence = min(95, 65 + (ensemble / 5))
        return max(0, ensemble), confidence

    def feature_importance(self):
        names = ['Hour','Day','Red Signals','Yellow Signals','Congestion','Weather','Distance','Coaches']
        imp = self.rf.feature_importances_
        return dict(zip(names, imp))

@st.cache_resource
def load_predictor():
    return AdvancedDelayPredictor()

predictor = load_predictor()

# ========================
# SESSION STATE
# ========================
if 'chat_messages' not in st.session_state:
    st.session_state.chat_messages = []
if 'search_history' not in st.session_state:
    st.session_state.search_history = []
if 'favorite_trains' not in st.session_state:
    st.session_state.favorite_trains = []
if 'alert_count' not in st.session_state:
    st.session_state.alert_count = 0

# ========================
# SIDEBAR
# ========================
with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding: 20px 0 10px;">
        <div style="font-family:'Rajdhani',sans-serif; font-size:1.6rem; font-weight:700;
             background:linear-gradient(90deg,#00e5ff,#7c3aed); -webkit-background-clip:text;
             -webkit-text-fill-color:transparent;">🚂 IR Intelligence</div>
        <div style="font-size:11px; color:#7a9bb5; letter-spacing:2px; margin-top:4px;">COMMAND CENTER</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("---")

    now = datetime.now()
    st.markdown(f"""
    <div class="metric-card" style="margin-bottom:12px;">
        <div class="metric-label">🕐 Current Time</div>
        <div class="metric-value" style="font-size:1.6rem;">{now.strftime('%H:%M:%S')}</div>
        <div style="color:#7a9bb5; font-size:12px; margin-top:4px;">{now.strftime('%A, %d %B %Y')}</div>
    </div>
    """, unsafe_allow_html=True)

    all_cities = sorted(set([t['source'] for t in TRAINS_DATABASE] + [t['destination'] for t in TRAINS_DATABASE]))
    st.markdown("### 🔍 Quick Search")
    city_filter = st.selectbox("Filter by city", ["All Cities"] + all_cities)

    category_filter = st.multiselect(
        "Train Category",
        ['Rajdhani', 'Shatabdi', 'Express', 'Mail', 'Duronto'],
        default=['Rajdhani', 'Shatabdi', 'Express', 'Mail', 'Duronto']
    )

    st.markdown("---")
    st.markdown("### ⚡ System Status")

    status_items = [
        ("API Gateway", "Operational", "green"),
        ("ML Engine", "Active", "green"),
        ("Signal Monitor", "Live", "green"),
        ("Alert System", "Enabled", "green"),
    ]
    for name, status, color in status_items:
        st.markdown(f"""
        <div style="display:flex; justify-content:space-between; align-items:center;
             padding:8px 12px; background:rgba(255,255,255,0.03); border-radius:8px; margin-bottom:6px;">
            <span style="font-size:13px; color:#a0b8cc;">{name}</span>
            <span class="badge badge-{color}">{status}</span>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    # Recent searches
    if st.session_state.search_history:
        st.markdown("### 🕘 Recent Searches")
        for h in st.session_state.search_history[-4:]:
            st.markdown(f"<div style='font-size:13px; color:#7a9bb5; padding:4px 0;'>🔹 {h}</div>", unsafe_allow_html=True)

# ========================
# ACTIVE TRAINS (reacts to sidebar filters)
# ========================
active_trains = [
    t for t in TRAINS_DATABASE
    if t['category'] in category_filter and
    (city_filter == "All Cities" or t['source'] == city_filter or t['destination'] == city_filter)
]
if not active_trains:
    active_trains = TRAINS_DATABASE  # fallback so nothing breaks

# ========================
# HERO HEADER
# ========================
st.markdown(f"""
<div class="hero-header">
    <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:16px;">
        <div>
            <h1 class="hero-title">🚄 INDIAN RAILWAYS INTELLIGENCE HUB</h1>
            <div class="hero-sub">REAL-TIME MONITORING · AI-POWERED PREDICTION · LIVE ANALYTICS</div>
        </div>
        <div style="display:flex; flex-direction:column; gap:8px; text-align:right;">
            <span class="live-badge"><span class="live-dot"></span> LIVE SYSTEM</span>
            <span style="font-family:'Space Mono',monospace; font-size:11px; color:#7a9bb5;">
                Updated: {datetime.now().strftime('%d %b %Y · %H:%M IST')}
            </span>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ========================
# TOP KPI ROW
# ========================
all_signals_flat = []
for t in active_trains:
    sigs = get_signals(t)
    all_signals_flat.extend(sigs)

total_trains = len(active_trains)
red_count_total = len([s for s in all_signals_flat if s['signal'] == 'Red'])
yellow_count_total = len([s for s in all_signals_flat if s['signal'] == 'Yellow'])
green_count_total = len([s for s in all_signals_flat if s['signal'] == 'Green'])
delayed_count = len([t for t in active_trains if any(s['signal'] == 'Red' for s in get_signals(t))])
on_time_count = total_trains - delayed_count
on_time_pct = (on_time_count / total_trains) * 100 if total_trains else 0
avg_dist = np.mean([t['distance'] for t in active_trains]) if active_trains else 0

k1, k2, k3, k4, k5, k6 = st.columns(6)
kpi_data = [
    (k1, "🚂", str(total_trains), "ACTIVE TRAINS", "+2 today", True),
    (k2, "✅", f"{on_time_pct:.0f}%", "ON-TIME RATE", "+3.2%", True),
    (k3, "🔴", str(red_count_total), "RED SIGNALS", f"-{red_count_total} vs avg", False),
    (k4, "🟡", str(yellow_count_total), "CAUTION ZONES", "Monitor", None),
    (k5, "🟢", str(green_count_total), "CLEAR SIGNALS", "Normal", True),
    (k6, "📍", f"{avg_dist:.0f}km", "AVG ROUTE", "Network-wide", None),
]
for col, icon, val, label, delta, up in kpi_data:
    delta_class = "delta-up" if up else ("delta-down" if up is False else "")
    delta_icon = "▲" if up else ("▼" if up is False else "◆")
    with col:
        st.markdown(f"""
        <div class="metric-card">
            <div style="font-size:24px; margin-bottom:6px;">{icon}</div>
            <div class="metric-value">{val}</div>
            <div class="metric-label">{label}</div>
            <div class="metric-delta {delta_class}">{delta_icon} {delta}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ========================
# TABS
# ========================
tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8 = st.tabs([
    "🔍 Track Train",
    "📊 Analytics Dashboard",
    "🚨 Signals & Alerts",
    "🔮 AI Delay Predictor",
    "🤖 AI Assistant",
    "📈 Network Stats",
    "🗺️ Route Explorer",
    "🎫 Booking Insights"
])

# ============================================================
# TAB 1 – TRACK TRAIN
# ============================================================
with tab1:
    st.markdown('<div class="section-header"><span class="section-title">🔎 Train Tracker</span><div class="section-line"></div></div>', unsafe_allow_html=True)

    col_sel, col_btn = st.columns([4, 1])
    with col_sel:
        filtered_trains = active_trains
        route_options = [f"{t['name']} ({t['number']}) — {t['source']} → {t['destination']}" for t in filtered_trains]
        selected_route_str = st.selectbox("Select train to track:", route_options if route_options else ["No trains match filter"])
    with col_btn:
        st.markdown("<br>", unsafe_allow_html=True)
        refresh = st.button("🔄 Refresh")

    if route_options and selected_route_str != "No trains match filter":
        idx = route_options.index(selected_route_str)
        train = filtered_trains[idx]
        route_key = get_route_key(train)
        signals = get_signals(train)

        # Add to history
        entry = f"{train['name']} ({train['number']})"
        if entry not in st.session_state.search_history:
            st.session_state.search_history.insert(0, entry)

        red_s = [s for s in signals if s['signal'] == 'Red']
        yel_s = [s for s in signals if s['signal'] == 'Yellow']
        current_delay = len(red_s) * 8 + len(yel_s) * 3
        status = "🔴 DELAYED" if current_delay > 10 else "🟡 MINOR DELAY" if current_delay > 0 else "✅ ON TIME"
        status_badge = "red" if current_delay > 10 else "yellow" if current_delay > 0 else "green"
        category_emoji = {"Rajdhani": "👑", "Shatabdi": "⚡", "Express": "🚇", "Mail": "📬", "Duronto": "💨"}.get(train['category'], "🚂")

        st.markdown(f"""
        <div class="train-card">
            <div style="display:flex; justify-content:space-between; align-items:flex-start; flex-wrap:wrap; gap:12px;">
                <div>
                    <div style="font-family:'Rajdhani',sans-serif; font-size:1.8rem; font-weight:700; color:#00e5ff;">
                        {category_emoji} {train['name']}
                    </div>
                    <div style="margin:6px 0;">
                        <span class="badge badge-blue">#{train['number']}</span>&nbsp;
                        <span class="badge badge-purple">{train['category']}</span>&nbsp;
                        <span class="badge badge-{status_badge}">{status}</span>
                    </div>
                    <div style="color:#7a9bb5; font-size:14px; margin-top:8px;">
                        📍 {train['source']} → {train['destination']} &nbsp;|&nbsp; 🛤️ {train['distance']} km &nbsp;|&nbsp; 🚃 {train['coaches']} coaches
                    </div>
                </div>
                <div style="text-align:right;">
                    <div style="font-family:'Rajdhani',sans-serif; font-size:2rem; font-weight:700; color:{'#ef4444' if current_delay>10 else '#f59e0b' if current_delay>0 else '#10b981'};">
                        {f'+{current_delay} min' if current_delay > 0 else 'On Schedule'}
                    </div>
                    <div style="color:#7a9bb5; font-size:12px;">CURRENT DELAY</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Journey metrics row
        col_a, col_b, col_c, col_d, col_e = st.columns(5)
        metrics = [
            (col_a, "🛫 Departs", train['departure'], "Scheduled"),
            (col_b, "🛬 Arrives", train['arrival'], "Scheduled"),
            (col_c, "⏱️ Duration", f"{int(train['distance']/80)}h {int((train['distance']%80)/1.3)}m", "Approx."),
            (col_d, "🛤️ Distance", f"{train['distance']} km", "Route length"),
            (col_e, "⚠️ Est. Delay", f"{current_delay} min" if current_delay > 0 else "None", "Current est."),
        ]
        for col, label, val, sub in metrics:
            with col:
                st.markdown(f"""
                <div class="metric-card" style="text-align:center; padding:14px;">
                    <div style="font-size:12px; color:#7a9bb5; text-transform:uppercase; letter-spacing:1px;">{label}</div>
                    <div style="font-family:'Rajdhani',sans-serif; font-size:1.5rem; font-weight:700; color:#00e5ff; margin:4px 0;">{val}</div>
                    <div style="font-size:11px; color:#4a6278;">{sub}</div>
                </div>
                """, unsafe_allow_html=True)

        # Signal Route Map
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="section-header"><span class="section-title">🛤️ Signal Route Map</span><div class="section-line"></div></div>', unsafe_allow_html=True)

        sig_colors = {'Green': '#10b981', 'Yellow': '#f59e0b', 'Red': '#ef4444'}
        sig_sizes = {'Green': 20, 'Yellow': 22, 'Red': 26}

        fig_route = go.Figure()
        # Route line
        fig_route.add_trace(go.Scatter(
            x=list(range(len(signals))), y=[1]*len(signals),
            mode='lines',
            line=dict(color='rgba(0,229,255,0.3)', width=3, dash='dot'),
            showlegend=False, hoverinfo='none'
        ))
        # Signal dots
        for i, sig in enumerate(signals):
            c = sig_colors.get(sig['signal'], '#00e5ff')
            fig_route.add_trace(go.Scatter(
                x=[i], y=[1],
                mode='markers+text',
                marker=dict(size=sig_sizes.get(sig['signal'], 20), color=c,
                           line=dict(color='rgba(255,255,255,0.3)', width=2)),
                text=sig['station'],
                textposition='top center',
                textfont=dict(color='#a0b8cc', size=11),
                name=sig['signal'],
                hovertemplate=f"<b>{sig['station']}</b><br>Signal: {sig['signal']}<br>Status: {sig['status']}<br>Platform: {sig.get('platform','?')}<extra></extra>",
                showlegend=False
            ))

        fig_route.update_layout(
            height=200, template='plotly_dark',
            paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
            margin=dict(l=10, r=10, t=40, b=20),
            yaxis=dict(visible=False, range=[0.5, 1.8]),
            xaxis=dict(visible=False),
        )
        st.plotly_chart(fig_route, use_container_width=True)

        # Signal cards
        cols_per_row = 4
        sig_cols = st.columns(cols_per_row)
        for i, sig in enumerate(signals):
            c = sig['signal']
            badge_class = c.lower()
            with sig_cols[i % cols_per_row]:
                st.markdown(f"""
                <div style="background:rgba(255,255,255,0.03); border:1px solid rgba(255,255,255,0.07);
                     border-radius:12px; padding:12px; margin:4px 0;">
                    <span class="sig-dot sig-{badge_class}"></span>
                    <span style="font-weight:600; font-size:13px; color:#e2f4ff;">{sig['station']}</span>
                    <div style="margin-top:6px;">
                        <span class="badge badge-{badge_class}" style="font-size:10px;">{c}</span>
                        <span style="font-size:11px; color:#7a9bb5; margin-left:6px;">Pf. {sig.get('platform','?')}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)

# ============================================================
# TAB 2 – ANALYTICS DASHBOARD
# ============================================================
with tab2:
    st.markdown('<div class="section-header"><span class="section-title">📊 Analytics Dashboard</span><div class="section-line"></div></div>', unsafe_allow_html=True)

    # Build analytics dataframe — uses active_trains (respects sidebar filters)
    rows = []
    for t in active_trains:
        sigs = get_signals(t)
        r = len([s for s in sigs if s['signal'] == 'Red'])
        y = len([s for s in sigs if s['signal'] == 'Yellow'])
        g = len([s for s in sigs if s['signal'] == 'Green'])
        delay = r * 8 + y * 3
        rows.append({
            'Train': t['name'], 'Number': t['number'],
            'Route': get_route_key(t), 'Category': t['category'],
            'Distance': t['distance'], 'Coaches': t['coaches'],
            'Red': r, 'Yellow': y, 'Green': g,
            'Delay': delay, 'Status': 'Delayed' if delay > 0 else 'On Time'
        })
    df = pd.DataFrame(rows)

    r1c1, r1c2 = st.columns(2)

    with r1c1:
        # Grouped bar: signal counts by train
        fig_signals = go.Figure()
        fig_signals.add_trace(go.Bar(name='🟢 Green', x=df['Train'], y=df['Green'], marker_color='#10b981', opacity=0.85))
        fig_signals.add_trace(go.Bar(name='🟡 Yellow', x=df['Train'], y=df['Yellow'], marker_color='#f59e0b', opacity=0.85))
        fig_signals.add_trace(go.Bar(name='🔴 Red', x=df['Train'], y=df['Red'], marker_color='#ef4444', opacity=0.85))
        fig_signals.update_layout(
            title="Signal Distribution by Train", barmode='group', template='plotly_dark',
            paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0.05)',
            legend=dict(orientation='h', y=1.1), height=380,
            xaxis_tickangle=-30, margin=dict(b=80)
        )
        st.plotly_chart(fig_signals, use_container_width=True)

    with r1c2:
        # Pie: On Time vs Delayed
        fig_pie = go.Figure(go.Pie(
            labels=['On Time', 'Delayed'],
            values=[len(df[df['Status']=='On Time']), len(df[df['Status']=='Delayed'])],
            marker_colors=['#10b981', '#ef4444'],
            hole=0.55,
            textfont_size=13,
        ))
        fig_pie.add_annotation(text=f"{on_time_pct:.0f}%<br><span style='font-size:10px'>ON TIME</span>",
                               x=0.5, y=0.5, showarrow=False,
                               font=dict(size=18, color='#00e5ff', family='Rajdhani'))
        fig_pie.update_layout(
            title="Train Status Overview", template='plotly_dark',
            paper_bgcolor='rgba(0,0,0,0)', height=380,
            legend=dict(orientation='h', y=-0.1)
        )
        st.plotly_chart(fig_pie, use_container_width=True)

    r2c1, r2c2 = st.columns(2)

    with r2c1:
        # Delay by category (grouped bar)
        cat_df = df.groupby('Category').agg({'Delay': 'mean', 'Train': 'count'}).reset_index()
        cat_df.columns = ['Category', 'Avg Delay', 'Count']
        fig_cat = px.bar(cat_df, x='Category', y='Avg Delay', color='Category',
                         color_discrete_sequence=['#00e5ff', '#7c3aed', '#10b981', '#f59e0b', '#ef4444'],
                         title="Average Delay by Train Category",
                         text=cat_df['Avg Delay'].round(1))
        fig_cat.update_traces(texttemplate='%{text} min', textposition='outside')
        fig_cat.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)',
                              plot_bgcolor='rgba(0,0,0,0.05)', height=360, showlegend=False)
        st.plotly_chart(fig_cat, use_container_width=True)

    with r2c2:
        # Scatter: Distance vs Delay
        fig_scatter = px.scatter(df, x='Distance', y='Delay', color='Category', size='Coaches',
                                 hover_name='Train', color_discrete_sequence=px.colors.qualitative.Bold,
                                 title="Distance vs Estimated Delay",
                                 labels={'Distance': 'Route Distance (km)', 'Delay': 'Est. Delay (min)'})
        fig_scatter.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)',
                                  plot_bgcolor='rgba(0,0,0,0.05)', height=360)
        st.plotly_chart(fig_scatter, use_container_width=True)

    r3c1, r3c2 = st.columns(2)

    with r3c1:
        # Signal type pie (all trains)
        total_r = df['Red'].sum()
        total_y = df['Yellow'].sum()
        total_g = df['Green'].sum()
        fig_sig_pie = go.Figure(go.Pie(
            labels=['Green (Clear)', 'Yellow (Caution)', 'Red (Stop)'],
            values=[total_g, total_y, total_r],
            marker_colors=['#10b981', '#f59e0b', '#ef4444'],
            hole=0.4,
        ))
        fig_sig_pie.update_layout(
            title="Network Signal Health", template='plotly_dark',
            paper_bgcolor='rgba(0,0,0,0)', height=350,
            legend=dict(orientation='h', y=-0.15)
        )
        st.plotly_chart(fig_sig_pie, use_container_width=True)

    with r3c2:
        # Horizontal bar: delay ranking
        df_sorted = df.sort_values('Delay', ascending=True).tail(10)
        colors = ['#ef4444' if d > 10 else '#f59e0b' if d > 0 else '#10b981' for d in df_sorted['Delay']]
        fig_rank = go.Figure(go.Bar(
            x=df_sorted['Delay'], y=df_sorted['Train'],
            orientation='h', marker_color=colors, text=df_sorted['Delay'],
            texttemplate='%{text} min', textposition='outside',
        ))
        fig_rank.update_layout(
            title="Delay Ranking (All Trains)", template='plotly_dark',
            paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0.05)',
            height=350, xaxis_title="Delay (minutes)"
        )
        st.plotly_chart(fig_rank, use_container_width=True)

    # Heatmap: coaches × category vs delay
    st.markdown('<div class="section-header"><span class="section-title">🔥 Delay Heatmap by Category & Distance Band</span><div class="section-line"></div></div>', unsafe_allow_html=True)

    df['DistBand'] = pd.cut(df['Distance'], bins=[0, 500, 1000, 1500, 2000, 5000],
                            labels=['<500km', '500-1000km', '1-1.5k km', '1.5-2k km', '>2000km'])
    heat_df = df.groupby(['Category', 'DistBand'], observed=True)['Delay'].mean().unstack(fill_value=0)

    fig_heat = px.imshow(heat_df, color_continuous_scale='RdYlGn_r',
                         title="Avg Delay (min) by Category & Distance",
                         labels=dict(color="Delay (min)"))
    fig_heat.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)', height=320)
    st.plotly_chart(fig_heat, use_container_width=True)

# ============================================================
# TAB 3 – SIGNALS & ALERTS
# ============================================================
with tab3:
    st.markdown('<div class="section-header"><span class="section-title">🚨 Live Signal Monitor</span><div class="section-line"></div></div>', unsafe_allow_html=True)

    col_f1, col_f2, col_f3 = st.columns([2, 2, 1])
    with col_f1:
        sig_filter = st.multiselect("Signal Types", ['Red', 'Yellow', 'Green'], default=['Red', 'Yellow'])
    with col_f2:
        train_filter_s = st.multiselect("Trains", [t['name'] for t in active_trains],
                                        default=[t['name'] for t in active_trains])
    with col_f3:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("🔔 Subscribe Alerts"):
            st.success("✅ Alerts enabled!")

    # Build signals df from active_trains only
    all_sig_rows = []
    for t in active_trains:
        for s in get_signals(t):
            all_sig_rows.append({
                'Train': t['name'], 'Number': t['number'], 'Category': t['category'],
                'Station': s['station'], 'Signal': s['signal'],
                'Status': s['status'], 'Platform': s.get('platform', 1),
                'Route': get_route_key(t)
            })
    sig_df = pd.DataFrame(all_sig_rows)

    display_sig_df = sig_df[
        (sig_df['Signal'].isin(sig_filter)) &
        (sig_df['Train'].isin(train_filter_s) if train_filter_s else True)
    ]

    # Summary metrics
    cm1, cm2, cm3 = st.columns(3)
    with cm1:
        n_red = len(sig_df[sig_df['Signal'] == 'Red'])
        st.markdown(f"""<div class="metric-card" style="border-top: 3px solid #ef4444; text-align:center;">
            <div class="metric-value" style="color:#ef4444;">{n_red}</div>
            <div class="metric-label">🔴 Red Signals</div>
        </div>""", unsafe_allow_html=True)
    with cm2:
        n_yel = len(sig_df[sig_df['Signal'] == 'Yellow'])
        st.markdown(f"""<div class="metric-card" style="border-top: 3px solid #f59e0b; text-align:center;">
            <div class="metric-value" style="color:#f59e0b;">{n_yel}</div>
            <div class="metric-label">🟡 Yellow Signals</div>
        </div>""", unsafe_allow_html=True)
    with cm3:
        n_green = len(sig_df[sig_df['Signal'] == 'Green'])
        st.markdown(f"""<div class="metric-card" style="border-top: 3px solid #10b981; text-align:center;">
            <div class="metric-value" style="color:#10b981;">{n_green}</div>
            <div class="metric-label">🟢 Green Signals</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Signal timeline chart
    sig_counts = sig_df.groupby(['Train', 'Signal']).size().reset_index(name='Count')
    fig_sig_bar = px.bar(sig_counts, x='Train', y='Count', color='Signal',
                         color_discrete_map={'Green': '#10b981', 'Yellow': '#f59e0b', 'Red': '#ef4444'},
                         title="Signal Count per Train", barmode='stack')
    fig_sig_bar.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)',
                              plot_bgcolor='rgba(0,0,0,0.05)', height=330,
                              xaxis_tickangle=-30, margin=dict(b=80))
    st.plotly_chart(fig_sig_bar, use_container_width=True)

    # Alert cards
    for _, row in display_sig_df.iterrows():
        c = row['Signal']
        icon = '🔴' if c == 'Red' else '🟡' if c == 'Yellow' else '🟢'
        badge = 'red' if c == 'Red' else 'yellow' if c == 'Yellow' else 'green'
        box_class = 'danger-box' if c == 'Red' else 'warn-box' if c == 'Yellow' else 'info-box'
        st.markdown(f"""
        <div class="{box_class}">
            <div style="display:flex; justify-content:space-between; align-items:center;">
                <div>
                    <span style="font-weight:700; font-size:15px;">{icon} {row['Station']}</span>
                    <span style="color:#7a9bb5; font-size:12px; margin-left:10px;">Platform {row['Platform']}</span>
                    <div style="margin-top:4px; font-size:13px; color:#a0b8cc;">
                        🚂 {row['Train']} &nbsp;|&nbsp; {row['Route']}
                    </div>
                </div>
                <span class="badge badge-{badge}">{row['Status']}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

# ============================================================
# TAB 4 – AI DELAY PREDICTOR
# ============================================================
with tab4:
    st.markdown('<div class="section-header"><span class="section-title">🔮 AI Delay Predictor (ML Ensemble)</span><div class="section-line"></div></div>', unsafe_allow_html=True)

    pc1, pc2 = st.columns([3, 2])
    with pc1:
        pred_train_options = [f"{t['name']} ({t['number']})" for t in active_trains]
        pred_train_str = st.selectbox("Select Train", pred_train_options, key='pred_sel')
        pred_idx = pred_train_options.index(pred_train_str)
        pred_train = active_trains[pred_idx]
        pred_sigs = get_signals(pred_train)

        col_s1, col_s2 = st.columns(2)
        with col_s1:
            congestion = st.slider("Congestion Level (%)", 0, 100, 50, 5)
            weather = st.slider("Weather Impact (0–5)", 0.0, 5.0, 2.0, 0.5)
        with col_s2:
            extra_coaches = st.slider("Extra Coaches", 0, 6, 0)
            day_offset = st.slider("Days ahead", 0, 7, 0)

    reds = len([s for s in pred_sigs if s['signal'] == 'Red'])
    yellows = len([s for s in pred_sigs if s['signal'] == 'Yellow'])
    h = datetime.now().hour
    dow = (datetime.now().weekday() + day_offset) % 7
    coaches = pred_train['coaches'] + extra_coaches
    dist = pred_train['distance']

    predicted_delay, confidence = predictor.predict(h, dow, reds, yellows, congestion, weather, dist, coaches)

    with pc2:
        delay_color = '#ef4444' if predicted_delay > 30 else '#f59e0b' if predicted_delay > 5 else '#10b981'
        delay_label = '🔴 MAJOR DELAY' if predicted_delay > 30 else '🟡 MINOR DELAY' if predicted_delay > 5 else '✅ ON TIME'

        st.markdown(f"""
        <div class="train-card" style="text-align:center; padding:30px;">
            <div style="font-size:12px; color:#7a9bb5; letter-spacing:2px; text-transform:uppercase;">Predicted Delay</div>
            <div style="font-family:'Rajdhani',sans-serif; font-size:4rem; font-weight:700; color:{delay_color}; line-height:1.1;">
                {predicted_delay:.0f}<span style="font-size:1.5rem; color:#7a9bb5;">min</span>
            </div>
            <div style="font-size:1.1rem; font-weight:700; color:{delay_color}; margin:8px 0;">{delay_label}</div>
            <div style="margin-top:14px;">
                <div style="font-size:12px; color:#7a9bb5; margin-bottom:4px;">CONFIDENCE: {confidence:.0f}%</div>
                <div class="progress-bar-wrap">
                    <div class="progress-bar-fill" style="width:{confidence:.0f}%; background:linear-gradient(90deg,#00e5ff,#7c3aed);"></div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # Predicted arrival
    dep = datetime.strptime(pred_train['departure'], '%H:%M')
    arr = datetime.strptime(pred_train['arrival'], '%H:%M')
    pred_arr = arr + timedelta(minutes=predicted_delay)
    st.markdown(f"""
    <div class="info-box">
        <b>📍 {pred_train['source']}</b> departs {pred_train['departure']} &nbsp;→&nbsp;
        <b>🎯 {pred_train['destination']}</b>
        scheduled {pred_train['arrival']}, <b style="color:#f59e0b;">predicted {pred_arr.strftime('%H:%M')}</b>
        (+{predicted_delay:.0f} min)
    </div>
    """, unsafe_allow_html=True)

    pa1, pa2 = st.columns(2)

    with pa1:
        # Feature importance
        fi = predictor.feature_importance()
        fig_fi = px.bar(
            x=list(fi.values()), y=list(fi.keys()),
            orientation='h', title="🧠 Model Feature Importance",
            color=list(fi.values()),
            color_continuous_scale='Blues',
            labels={'x': 'Importance', 'y': 'Feature'}
        )
        fig_fi.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)',
                             plot_bgcolor='rgba(0,0,0,0.05)', height=360, showlegend=False,
                             coloraxis_showscale=False)
        st.plotly_chart(fig_fi, use_container_width=True)

    with pa2:
        # Sensitivity: delay vs congestion
        cong_range = list(range(0, 105, 5))
        delays_range = [predictor.predict(h, dow, reds, yellows, c, weather, dist, coaches)[0] for c in cong_range]
        fig_sens = go.Figure()
        fig_sens.add_trace(go.Scatter(
            x=cong_range, y=delays_range,
            mode='lines+markers',
            line=dict(color='#00e5ff', width=3),
            marker=dict(size=6, color='#7c3aed'),
            fill='tozeroy', fillcolor='rgba(0,229,255,0.08)',
            name='Predicted Delay'
        ))
        fig_sens.update_layout(
            title="Delay vs Congestion Sensitivity",
            xaxis_title="Congestion (%)", yaxis_title="Delay (min)",
            template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0.05)', height=360
        )
        st.plotly_chart(fig_sens, use_container_width=True)

    # Hourly forecast
    hour_delays = [predictor.predict(h_i, dow, reds, yellows, congestion, weather, dist, coaches)[0] for h_i in range(24)]
    fig_hourly = go.Figure()
    fig_hourly.add_trace(go.Bar(
        x=list(range(24)), y=hour_delays,
        marker_color=['#ef4444' if d > 30 else '#f59e0b' if d > 10 else '#10b981' for d in hour_delays],
        name='Delay'
    ))
    fig_hourly.add_hline(y=predicted_delay, line_dash='dot', line_color='#00e5ff', annotation_text='Current Prediction')
    fig_hourly.update_layout(
        title="📅 24-Hour Delay Forecast",
        xaxis_title="Hour of Day", yaxis_title="Predicted Delay (min)",
        template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0.05)', height=320,
        xaxis=dict(tickvals=list(range(24)), ticktext=[f"{i:02d}:00" for i in range(24)], tickangle=-45)
    )
    st.plotly_chart(fig_hourly, use_container_width=True)

# ============================================================
# TAB 5 – AI ASSISTANT
# ============================================================
with tab5:
    st.markdown('<div class="section-header"><span class="section-title">🤖 AI Railway Assistant</span><div class="section-line"></div></div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="info-box">
        <b>🤖 Your intelligent railway companion.</b> Ask me about train schedules, delays, best routes,
        signal status, booking tips, or anything about Indian Railways!
    </div>
    """, unsafe_allow_html=True)

    # Quick action chips
    st.markdown("**Quick Questions:**")
    qa_cols = st.columns(4)
    quick_qs = [
        "Which trains are delayed?",
        "Best route Mumbai to Delhi?",
        "Rajdhani vs Shatabdi?",
        "Which train has most red signals?"
    ]
    for i, (col, q) in enumerate(zip(qa_cols, quick_qs)):
        with col:
            if st.button(q, key=f"quickq_{i}", use_container_width=True):
                st.session_state.chat_messages.append({"role": "user", "content": q})
                st.session_state['_needs_reply'] = True

    st.markdown("<br>", unsafe_allow_html=True)

    # AI Response logic — defined before we render chat so quick buttons work
    def generate_ai_response(question):
        q = question.lower()
        delayed = [t for t in active_trains if any(s['signal'] == 'Red' for s in get_signals(t))]
        on_time_list = [t for t in active_trains if not any(s['signal'] == 'Red' for s in get_signals(t))]

        # --- delay / status ---
        if any(w in q for w in ['delayed', 'late', 'delay', 'behind', 'on time', 'running late']):
            if delayed:
                names = ', '.join([f"**{t['name']}** ({t['number']})" for t in delayed])
                est = sum(len([s for s in get_signals(t) if s['signal']=='Red'])*8 for t in delayed)
                return (f"🔴 **{len(delayed)} train(s) delayed** out of {len(active_trains)} being monitored:\n\n"
                        f"{names}\n\nEach red signal adds ~8 min. Total estimated delay across these trains: ~{est} min. "
                        f"Check the Signals & Alerts tab for station-level details.")
            else:
                return (f"✅ **All {len(active_trains)} monitored trains are running on schedule!** "
                        f"No red signals detected on any active route right now.")

        # --- worst / most red signals ---
        elif any(w in q for w in ['worst', 'most red', 'most signals', 'highest delay', 'most delayed']):
            worst = max(active_trains, key=lambda t: len([s for s in get_signals(t) if s['signal']=='Red']))
            rc = len([s for s in get_signals(worst) if s['signal']=='Red'])
            yc = len([s for s in get_signals(worst) if s['signal']=='Yellow'])
            return (f"⚠️ **Worst performer right now:** {worst['name']} ({worst['number']})\n\n"
                    f"Route: {get_route_key(worst)}\n"
                    f"🔴 Red signals: {rc} (+{rc*8} min delay)\n"
                    f"🟡 Yellow signals: {yc} (+{yc*3} min caution)\n"
                    f"Estimated total delay: **{rc*8 + yc*3} minutes**")

        # --- best route / fastest ---
        elif any(w in q for w in ['best route', 'fastest', 'quickest', 'recommend', 'suggest']):
            # Check if specific cities mentioned
            cities_mentioned = []
            for t in active_trains:
                if t['source'].lower() in q or t['destination'].lower() in q:
                    cities_mentioned.append(t)
            if cities_mentioned:
                best = min(cities_mentioned, key=lambda t: len([s for s in get_signals(t) if s['signal']!='Green']))
                return (f"🏆 **Best option for your route:** {best['name']} ({best['number']})\n\n"
                        f"📍 {best['source']} → {best['destination']}\n"
                        f"⏰ Departs: {best['departure']} | Arrives: {best['arrival']}\n"
                        f"🛤️ Distance: {best['distance']} km | Category: {best['category']}\n"
                        f"Signal health: {'✅ All clear' if not any(s['signal']=='Red' for s in get_signals(best)) else '⚠️ Some delays'}")
            else:
                rajdhanis = [t for t in active_trains if t['category'] == 'Rajdhani']
                if rajdhanis:
                    best = min(rajdhanis, key=lambda t: len([s for s in get_signals(t) if s['signal']=='Red']))
                    return (f"🏆 **Top pick from current filters:** {best['name']} ({best['number']})\n\n"
                            f"📍 {best['source']} → {best['destination']} | {best['distance']} km\n"
                            f"Currently: {'✅ On time' if not any(s['signal']=='Red' for s in get_signals(best)) else '⚠️ Minor delays'}\n\n"
                            f"Rajdhani trains offer the best speed + comfort for long-distance journeys.")
                else:
                    t = min(active_trains, key=lambda t: len([s for s in get_signals(t) if s['signal']!='Green']))
                    return f"🏆 **Cleanest signal route right now:** {t['name']} — {get_route_key(t)}"

        # --- Rajdhani vs Shatabdi comparison ---
        elif any(w in q for w in ['rajdhani', 'shatabdi', 'compare', 'vs', 'versus', 'difference between']):
            rj = [t for t in active_trains if t['category']=='Rajdhani']
            sh = [t for t in active_trains if t['category']=='Shatabdi']
            rj_info = f"{len(rj)} Rajdhani train(s) in current view" if rj else "No Rajdhani in current filter"
            sh_info = f"{len(sh)} Shatabdi train(s) in current view" if sh else "No Shatabdi in current filter"
            return (f"⚖️ **Rajdhani vs Shatabdi — Current Selection:**\n\n"
                    f"**Rajdhani** 👑 ({rj_info})\n"
                    f"• Overnight, long-distance (avg {int(np.mean([t['distance'] for t in rj])) if rj else 'N/A'} km)\n"
                    f"• All meals included, priority routing\n"
                    f"• Best for: overnight travel across states\n\n"
                    f"**Shatabdi** ⚡ ({sh_info})\n"
                    f"• Day intercity (avg {int(np.mean([t['distance'] for t in sh])) if sh else 'N/A'} km)\n"
                    f"• Breakfast & tea included, faster acceleration\n"
                    f"• Best for: same-day return trips\n\n"
                    f"**Bottom line:** Long overnight? → Rajdhani. Day trip? → Shatabdi!")

        # --- schedule / timing ---
        elif any(w in q for w in ['schedule', 'timing', 'when', 'depart', 'arrive', 'time']):
            name_matches = [t for t in active_trains if
                            any(word in q for word in t['name'].lower().split() if len(word) > 3)]
            if name_matches:
                t = name_matches[0]
                sigs = get_signals(t)
                delay_est = len([s for s in sigs if s['signal']=='Red'])*8 + len([s for s in sigs if s['signal']=='Yellow'])*3
                pred_arr = (datetime.strptime(t['arrival'],'%H:%M') + timedelta(minutes=delay_est)).strftime('%H:%M')
                return (f"🕐 **{t['name']} ({t['number']}) Schedule:**\n\n"
                        f"📍 From: **{t['source']}** at **{t['departure']}**\n"
                        f"🎯 To: **{t['destination']}** at **{t['arrival']}** (scheduled)\n"
                        f"🔮 Predicted arrival: **{pred_arr}** ({'+'+str(delay_est)+' min' if delay_est>0 else 'on time'})\n"
                        f"🛤️ Distance: {t['distance']} km | Category: {t['category']}")
            else:
                lines = []
                for t in active_trains[:5]:
                    lines.append(f"• **{t['name']}**: {t['source']} {t['departure']} → {t['destination']} {t['arrival']}")
                return "🗓️ **Schedules for current selection:**\n\n" + "\n".join(lines) + \
                       ("\n\n...and more. Name a specific train for full details!" if len(active_trains)>5 else "")

        # --- fare / booking / price ---
        elif any(w in q for w in ['fare', 'price', 'cost', 'ticket', 'booking', 'cheap', 'expensive']):
            fare_info = []
            for t in active_trains:
                fares = []
                if 'fare_1A' in t: fares.append(f"1A: ₹{t['fare_1A']}")
                if 'fare_2A' in t: fares.append(f"2A: ₹{t['fare_2A']}")
                if 'fare_CC' in t: fares.append(f"CC: ₹{t['fare_CC']}")
                if 'fare_SL' in t: fares.append(f"SL: ₹{t['fare_SL']}")
                if fares:
                    fare_info.append(f"• **{t['name']}**: {', '.join(fares)}")
            fare_block = "\n".join(fare_info[:6]) if fare_info else "No fare data for current selection."
            cheapest = min([t for t in active_trains if 'fare_2A' in t], key=lambda t: t['fare_2A'], default=None)
            return (f"🎫 **Fares for current selection:**\n\n{fare_block}\n\n"
                    + (f"💡 **Best value (2A):** {cheapest['name']} at ₹{cheapest['fare_2A']} "
                       f"(₹{cheapest['fare_2A']/cheapest['distance']:.2f}/km)" if cheapest else "")
                    + "\n\n📱 Book on IRCTC app — open 120 days in advance for best availability!")

        # --- signal status ---
        elif any(w in q for w in ['signal', 'red signal', 'green signal', 'yellow', 'caution', 'clear']):
            total_r = sum(len([s for s in get_signals(t) if s['signal']=='Red']) for t in active_trains)
            total_y = sum(len([s for s in get_signals(t) if s['signal']=='Yellow']) for t in active_trains)
            total_g = sum(len([s for s in get_signals(t) if s['signal']=='Green']) for t in active_trains)
            health = int(total_g / max(total_r+total_y+total_g, 1) * 100)
            return (f"🚦 **Signal health for {len(active_trains)} selected trains:**\n\n"
                    f"🟢 Green (Clear): **{total_g}** signals\n"
                    f"🟡 Yellow (Caution): **{total_y}** signals\n"
                    f"🔴 Red (Stop): **{total_r}** signals\n\n"
                    f"Overall network health: **{health}%** ({'✅ Good' if health>75 else '⚠️ Moderate' if health>50 else '🚨 Poor'})\n\n"
                    f"Check the Signals & Alerts tab for station-level details.")

        # --- network summary / count ---
        elif any(w in q for w in ['how many', 'total', 'count', 'network', 'summary', 'overview']):
            cats = {}
            for t in active_trains: cats[t['category']] = cats.get(t['category'],0)+1
            cat_str = ", ".join([f"{v} {k}" for k,v in cats.items()])
            return (f"📊 **Network Summary ({len(active_trains)} trains selected):**\n\n"
                    f"🚂 Categories: {cat_str}\n"
                    f"🏙️ Cities covered: {len(set([t['source'] for t in active_trains]+[t['destination'] for t in active_trains]))}\n"
                    f"📍 Active routes: {len(active_trains)}\n"
                    f"✅ On-time: {len(on_time_list)} | 🔴 Delayed: {len(delayed)}\n"
                    f"⏱️ On-time rate: **{len(on_time_list)/max(len(active_trains),1)*100:.0f}%**\n\n"
                    f"Use sidebar filters to drill into a specific city or category!")

        # --- hello / help ---
        elif any(w in q for w in ['hello', 'hi', 'hey', 'help', 'what can', 'what do']):
            return (f"👋 **Hello! I'm your AI Railway Assistant.**\n\n"
                    f"I'm currently watching **{len(active_trains)} trains** based on your sidebar filters.\n\n"
                    f"I can help with:\n"
                    f"🔴 **Delay status** — which trains are late right now\n"
                    f"📅 **Schedules** — departure & predicted arrival times\n"
                    f"🏆 **Route recommendations** — best train for your journey\n"
                    f"🚦 **Signal health** — red/yellow/green breakdown\n"
                    f"🎫 **Fares & booking** — class-wise prices & tips\n"
                    f"⚖️ **Comparisons** — Rajdhani vs Shatabdi etc.\n\n"
                    f"Just ask me anything!")

        # --- fallback ---
        else:
            active_red = sum(len([s for s in get_signals(t) if s['signal']=='Red']) for t in active_trains)
            return (f"🤔 I'm not sure exactly what you're asking, but here's a quick snapshot:\n\n"
                    f"Currently tracking **{len(active_trains)} trains** — "
                    f"**{len(on_time_list)} on time**, **{len(delayed)} delayed**.\n"
                    f"Active red signals across network: **{active_red}**\n\n"
                    f"Try asking: 'Which trains are delayed?', 'Show me fares', "
                    f"'Best route Mumbai to Delhi', or 'Signal status'.")

    # Process pending reply (from quick buttons or form)
    if st.session_state.chat_messages and st.session_state.chat_messages[-1]['role'] == 'user':
        if st.session_state.get('_needs_reply', False) or st.session_state.get('_form_submitted', False):
            response = generate_ai_response(st.session_state.chat_messages[-1]['content'])
            st.session_state.chat_messages.append({"role": "assistant", "content": response})
            st.session_state['_needs_reply'] = False
            st.session_state['_form_submitted'] = False
            st.rerun()

    # Chat display
    chat_container = st.container()
    with chat_container:
        if not st.session_state.chat_messages:
            st.markdown('<div class="info-box">💬 No messages yet — click a quick question above or type below!</div>', unsafe_allow_html=True)
        for msg in st.session_state.chat_messages[-20:]:
            if msg['role'] == 'user':
                st.markdown(f'<div class="ai-chat-bubble-user">👤 {msg["content"]}</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="ai-chat-bubble-bot"><span class="ai-avatar">🤖</span> {msg["content"]}</div>', unsafe_allow_html=True)

    # Chat input form
    with st.form("chat_form", clear_on_submit=True):
        inp_col, btn_col = st.columns([5, 1])
        with inp_col:
            user_input = st.text_input("Ask about trains, routes, delays, booking...",
                                       placeholder="e.g. Which trains are delayed? / Show fares / Best route Mumbai to Delhi",
                                       label_visibility="collapsed")
        with btn_col:
            submitted = st.form_submit_button("Send 🚀")

    if submitted and user_input.strip():
        st.session_state.chat_messages.append({"role": "user", "content": user_input.strip()})
        st.session_state['_form_submitted'] = True
        st.rerun()

    if st.session_state.chat_messages:
        if st.button("🗑️ Clear Chat"):
            st.session_state.chat_messages = []
            st.rerun()

# ============================================================
# TAB 6 – NETWORK STATS
# ============================================================
with tab6:
    st.markdown('<div class="section-header"><span class="section-title">📈 Network Statistics & Performance</span><div class="section-line"></div></div>', unsafe_allow_html=True)

    # Simulate 30-day historical data — seed based on active_trains so it changes with filters
    seed_val = sum(hash(t['number']) for t in active_trains) % 10000
    np.random.seed(seed_val)
    days = pd.date_range(end=datetime.today(), periods=30, freq='D')
    base_ontime = 60 + min(len(active_trains) * 2, 25)
    daily_ontime = np.clip(np.random.normal(base_ontime, 8, 30), 50, 98)
    base_delay = max(5, 20 - len(active_trains))
    daily_avg_delay = np.clip(np.random.normal(base_delay, 5, 30), 0, 60)
    daily_trains = np.random.randint(max(50, len(active_trains)*30), max(100, len(active_trains)*50), 30)

    # KPIs
    kc1, kc2, kc3, kc4 = st.columns(4)
    with kc1:
        st.markdown(f"""<div class="metric-card">
            <div class="metric-label">📅 30-Day On-Time Rate</div>
            <div class="metric-value">{daily_ontime.mean():.1f}%</div>
            <div class="metric-delta delta-up">▲ +2.1% vs last month</div>
        </div>""", unsafe_allow_html=True)
    with kc2:
        st.markdown(f"""<div class="metric-card">
            <div class="metric-label">⏱️ Avg Daily Delay</div>
            <div class="metric-value">{daily_avg_delay.mean():.1f} min</div>
            <div class="metric-delta delta-up">▲ -3.2 min improvement</div>
        </div>""", unsafe_allow_html=True)
    with kc3:
        st.markdown(f"""<div class="metric-card">
            <div class="metric-label">🚂 Peak Daily Trains</div>
            <div class="metric-value">{daily_trains.max()}</div>
            <div class="metric-delta delta-up">▲ Network capacity</div>
        </div>""", unsafe_allow_html=True)
    with kc4:
        st.markdown(f"""<div class="metric-card">
            <div class="metric-label">🛤️ Network Coverage</div>
            <div class="metric-value">67,368 km</div>
            <div class="metric-delta delta-up">▲ 4th largest globally</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    sc1, sc2 = st.columns(2)

    with sc1:
        # On-time trend
        fig_trend = go.Figure()
        fig_trend.add_trace(go.Scatter(
            x=days, y=daily_ontime,
            mode='lines', fill='tozeroy',
            fillcolor='rgba(16,185,129,0.1)',
            line=dict(color='#10b981', width=3),
            name='On-Time %'
        ))
        fig_trend.add_hline(y=daily_ontime.mean(), line_dash='dash', line_color='#f59e0b',
                            annotation_text=f"Avg: {daily_ontime.mean():.1f}%")
        fig_trend.update_layout(title="30-Day On-Time Performance Trend",
                                template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)',
                                plot_bgcolor='rgba(0,0,0,0.05)', height=340)
        st.plotly_chart(fig_trend, use_container_width=True)

    with sc2:
        # Delay distribution histogram
        sim_delays = np.clip(np.random.exponential(12, 500), 0, 120)
        fig_hist = go.Figure()
        fig_hist.add_trace(go.Histogram(
            x=sim_delays, nbinsx=25,
            marker=dict(color='#7c3aed', opacity=0.8,
                       line=dict(color='rgba(0,229,255,0.3)', width=1)),
            name='Frequency'
        ))
        fig_hist.update_layout(title="Delay Distribution (Simulated Network)",
                               xaxis_title="Delay (min)", yaxis_title="Frequency",
                               template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)',
                               plot_bgcolor='rgba(0,0,0,0.05)', height=340)
        st.plotly_chart(fig_hist, use_container_width=True)

    sc3, sc4 = st.columns(2)

    with sc3:
        # Dual axis: trains operated + avg delay
        fig_dual = make_subplots(specs=[[{"secondary_y": True}]])
        fig_dual.add_trace(go.Bar(x=days, y=daily_trains, name='Trains Operated',
                                  marker_color='rgba(0,229,255,0.5)'), secondary_y=False)
        fig_dual.add_trace(go.Scatter(x=days, y=daily_avg_delay, mode='lines+markers',
                                      line=dict(color='#f59e0b', width=2),
                                      marker=dict(size=4), name='Avg Delay (min)'), secondary_y=True)
        fig_dual.update_layout(title="Daily Operations & Delays",
                               template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)',
                               plot_bgcolor='rgba(0,0,0,0.05)', height=340)
        fig_dual.update_yaxes(title_text="Trains Operated", secondary_y=False, color='#00e5ff')
        fig_dual.update_yaxes(title_text="Avg Delay (min)", secondary_y=True, color='#f59e0b')
        st.plotly_chart(fig_dual, use_container_width=True)

    with sc4:
        # Category pie — based on active_trains
        cat_counts = {}
        for t in active_trains:
            cat_counts[t['category']] = cat_counts.get(t['category'], 0) + 1
        fig_cat_pie = go.Figure(go.Pie(
            labels=list(cat_counts.keys()), values=list(cat_counts.values()),
            pull=[0.1 if k == 'Rajdhani' else 0 for k in cat_counts.keys()],
            marker_colors=['#00e5ff', '#7c3aed', '#10b981', '#f59e0b', '#ef4444'],
            hole=0.35
        ))
        fig_cat_pie.update_layout(title="Fleet Mix by Category",
                                   template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)',
                                   height=340, legend=dict(orientation='h', y=-0.1))
        st.plotly_chart(fig_cat_pie, use_container_width=True)

    # Zone performance radar
    st.markdown('<div class="section-header"><span class="section-title">🎯 Zone Performance Radar</span><div class="section-line"></div></div>', unsafe_allow_html=True)

    zones = ['Northern', 'Southern', 'Eastern', 'Western', 'Central', 'South-Central']
    metrics_z = {
        'On-Time %': [82, 78, 71, 85, 79, 74],
        'Signal Health': [88, 91, 75, 87, 83, 77],
        'Capacity': [79, 72, 83, 76, 81, 69],
        'Maintenance': [85, 80, 77, 82, 78, 73],
        'Passenger Satisfaction': [80, 83, 72, 79, 76, 71],
    }
    fig_radar = go.Figure()
    colors_radar = ['#00e5ff', '#7c3aed', '#10b981', '#f59e0b', '#ef4444', '#a78bfa']
    for i, zone in enumerate(zones):
        vals = [metrics_z[m][i] for m in metrics_z]
        vals += [vals[0]]
        cats = list(metrics_z.keys()) + [list(metrics_z.keys())[0]]
        fig_radar.add_trace(go.Scatterpolar(
            r=vals, theta=cats, fill='toself', name=zone,
            line_color=colors_radar[i], fillcolor=colors_radar[i].replace(')', ',0.1)').replace('rgb', 'rgba') if 'rgb' in colors_radar[i] else colors_radar[i]
        ))
    fig_radar.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[60, 100], gridcolor='rgba(255,255,255,0.1)'),
                   bgcolor='rgba(0,0,0,0)'),
        template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)',
        height=450, legend=dict(orientation='h', y=-0.05)
    )
    st.plotly_chart(fig_radar, use_container_width=True)

# ============================================================
# TAB 7 – ROUTE EXPLORER
# ============================================================
with tab7:
    st.markdown('<div class="section-header"><span class="section-title">🗺️ Route Explorer</span><div class="section-line"></div></div>', unsafe_allow_html=True)

    # City network graph — based on active_trains only
    city_pairs = [(t['source'], t['destination'], t['distance'], t['name'], t['category']) for t in active_trains]
    city_pos = {
        'Delhi': (77.2, 28.6), 'Mumbai': (72.8, 19.1), 'Kolkata': (88.4, 22.6),
        'Chennai': (80.3, 13.1), 'Agra': (78.0, 27.2), 'Guwahati': (91.7, 26.1),
        'Bhopal': (77.4, 23.3), 'Patna': (85.1, 25.6), 'Coimbatore': (76.9, 11.0),
        'Bengaluru': (77.6, 12.9), 'Trivandrum': (76.9, 8.5)
    }

    fig_map = go.Figure()
    # Draw route lines
    for src, dst, dist, name, cat in city_pairs:
        if src in city_pos and dst in city_pos:
            x0, y0 = city_pos[src]
            x1, y1 = city_pos[dst]
            cat_colors = {'Rajdhani': '#ef4444', 'Shatabdi': '#00e5ff', 'Express': '#10b981', 'Mail': '#f59e0b', 'Duronto': '#7c3aed'}
            c = cat_colors.get(cat, '#ffffff')
            fig_map.add_trace(go.Scatter(
                x=[x0, x1], y=[y0, y1], mode='lines',
                line=dict(color=c, width=2, dash='solid'),
                opacity=0.6, showlegend=False,
                hovertemplate=f"<b>{name}</b><br>{src} → {dst}<br>{dist} km<extra></extra>"
            ))
    # City markers
    cities = list(city_pos.keys())
    cx = [city_pos[c][0] for c in cities]
    cy = [city_pos[c][1] for c in cities]
    train_counts = {c: sum(1 for t in active_trains if t['source']==c or t['destination']==c) for c in cities}
    # Only show cities that appear in active routes
    active_cities = [c for c in cities if train_counts.get(c, 0) > 0]
    acx = [city_pos[c][0] for c in active_cities]
    acy = [city_pos[c][1] for c in active_cities]
    fig_map.add_trace(go.Scatter(
        x=acx, y=acy, mode='markers+text',
        marker=dict(size=[10 + train_counts.get(c,0)*6 for c in active_cities],
                   color='#00e5ff', opacity=0.9,
                   line=dict(color='white', width=1.5)),
        text=active_cities, textposition='top center',
        textfont=dict(color='#e2f4ff', size=11),
        name='Cities',
        hovertemplate='<b>%{text}</b><br>Connections: %{customdata}<extra></extra>',
        customdata=[train_counts.get(c, 0) for c in active_cities]
    ))
    fig_map.update_layout(
        title="Indian Railways Network Map (Schematic)",
        template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0.03)', height=480,
        xaxis=dict(showgrid=False, zeroline=False, range=[70, 95]),
        yaxis=dict(showgrid=False, zeroline=False, range=[5, 32]),
        showlegend=False
    )
    # Legend annotations
    for i, (cat, col) in enumerate([('Rajdhani','#ef4444'),('Shatabdi','#00e5ff'),('Express','#10b981'),('Mail','#f59e0b'),('Duronto','#7c3aed')]):
        fig_map.add_annotation(x=72.5, y=30 - i*1.5, text=f"● {cat}", showarrow=False,
                               font=dict(color=col, size=11), xanchor='left')
    st.plotly_chart(fig_map, use_container_width=True)

    st.markdown("### 📏 Route Distance Matrix")
    key_cities_all = ['Delhi', 'Mumbai', 'Kolkata', 'Chennai', 'Bengaluru', 'Bhopal', 'Patna',
                      'Agra', 'Guwahati', 'Coimbatore', 'Trivandrum']
    active_city_set = set([t['source'] for t in active_trains] + [t['destination'] for t in active_trains])
    key_cities = [c for c in key_cities_all if c in active_city_set]
    if len(key_cities) < 2:
        key_cities = list(active_city_set)[:8]
    distance_matrix = np.zeros((len(key_cities), len(key_cities)))
    known_d = {('Delhi','Agra'):240, ('Mumbai','Delhi'):1384, ('Kolkata','Guwahati'):1000,
               ('Chennai','Delhi'):2175, ('Delhi','Patna'):998, ('Delhi','Bhopal'):702,
               ('Kolkata','Mumbai'):2001, ('Kolkata','Delhi'):1441, ('Bengaluru','Delhi'):2429,
               ('Trivandrum','Delhi'):3077, ('Chennai','Coimbatore'):495}
    for i, c1 in enumerate(key_cities):
        for j, c2 in enumerate(key_cities):
            if i != j:
                k = (c1, c2)
                rk = (c2, c1)
                if k in known_d: distance_matrix[i][j] = known_d[k]
                elif rk in known_d: distance_matrix[i][j] = known_d[rk]
                else: distance_matrix[i][j] = abs(city_pos.get(c1,(0,0))[0]-city_pos.get(c2,(0,0))[0]) * 100 + abs(city_pos.get(c1,(0,0))[1]-city_pos.get(c2,(0,0))[1]) * 100

    fig_dm = px.imshow(distance_matrix, x=key_cities, y=key_cities,
                       color_continuous_scale='Plasma',
                       title="Approximate Distances (km)",
                       text_auto='.0f')
    fig_dm.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)', height=380)
    st.plotly_chart(fig_dm, use_container_width=True)

# ============================================================
# TAB 8 – BOOKING INSIGHTS
# ============================================================
with tab8:
    st.markdown('<div class="section-header"><span class="section-title">🎫 Booking & Fare Insights</span><div class="section-line"></div></div>', unsafe_allow_html=True)

    # Fare comparison — based on active_trains only
    fare_rows = []
    for t in active_trains:
        if 'fare_1A' in t: fare_rows.append({'Train': t['name'], 'Class': '1A', 'Fare': t['fare_1A'], 'Category': t['category'], 'Distance': t['distance']})
        if 'fare_2A' in t: fare_rows.append({'Train': t['name'], 'Class': '2A', 'Fare': t['fare_2A'], 'Category': t['category'], 'Distance': t['distance']})
        if 'fare_CC' in t: fare_rows.append({'Train': t['name'], 'Class': 'CC', 'Fare': t['fare_CC'], 'Category': t['category'], 'Distance': t['distance']})
        if 'fare_SL' in t: fare_rows.append({'Train': t['name'], 'Class': 'SL', 'Fare': t['fare_SL'], 'Category': t['category'], 'Distance': t['distance']})
        if 'fare_2S' in t: fare_rows.append({'Train': t['name'], 'Class': '2S', 'Fare': t['fare_2S'], 'Category': t['category'], 'Distance': t['distance']})

    if not fare_rows:
        st.markdown('<div class="warn-box">⚠️ No fare data for current filter. Try selecting different categories or cities from the sidebar.</div>', unsafe_allow_html=True)
    else:
        fare_df = pd.DataFrame(fare_rows)

        fc1, fc2 = st.columns(2)

        with fc1:
            ac_df = fare_df[fare_df['Class'].isin(['1A', '2A'])]
            if ac_df.empty:
                st.markdown('<div class="info-box">No 1A/2A data for this selection.</div>', unsafe_allow_html=True)
            else:
                fig_fare = px.bar(ac_df, x='Train', y='Fare', color='Class', barmode='group',
                                  color_discrete_map={'1A': '#f59e0b', '2A': '#00e5ff'},
                                  title=f"AC Class Fares — {len(active_trains)} trains (₹)",
                                  labels={'Fare': 'Fare (₹)'})
                fig_fare.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)',
                                       plot_bgcolor='rgba(0,0,0,0.05)', height=360,
                                       xaxis_tickangle=-30, margin=dict(b=80))
                st.plotly_chart(fig_fare, use_container_width=True)

        with fc2:
            vfm_rows = [{'Train': t['name'], 'Fare/km': round(t['fare_2A'] / t['distance'], 2),
                         'Category': t['category']}
                        for t in active_trains if 'fare_2A' in t]
            if not vfm_rows:
                st.markdown('<div class="info-box">No 2A fare data for value-for-money chart.</div>', unsafe_allow_html=True)
            else:
                vfm_df = pd.DataFrame(vfm_rows).sort_values('Fare/km')
                fig_vfm = px.bar(vfm_df, x='Train', y='Fare/km', color='Category',
                                 title=f"Value for Money — 2A Fare/km ({len(vfm_rows)} trains)",
                                 color_discrete_sequence=['#00e5ff', '#7c3aed', '#10b981', '#f59e0b', '#ef4444'],
                                 text=vfm_df['Fare/km'])
                fig_vfm.update_traces(texttemplate='₹%{text}', textposition='outside')
                fig_vfm.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)',
                                      plot_bgcolor='rgba(0,0,0,0.05)', height=360,
                                      xaxis_tickangle=-30, margin=dict(b=80))
                st.plotly_chart(fig_vfm, use_container_width=True)

        # Booking demand heatmap — peaks derived from actual departure hours
        st.markdown("### 📅 Booking Demand Heatmap (Based on Selected Trains)")
        hours_of_day = [f"{h:02d}:00" for h in range(0, 24, 2)]
        days_of_week = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
        demand_seed = sum(hash(t['number']) for t in active_trains) % 9999
        np.random.seed(demand_seed)
        demand = np.random.randint(20, 80, (7, 12))
        for t in active_trains:
            dep_h = int(t['departure'].split(':')[0])
            h_idx = min(dep_h // 2, 11)
            demand[:, h_idx] = np.clip(demand[:, h_idx] + np.random.randint(10, 30, 7), 0, 100)
        demand[4, 8:12] = np.clip(demand[4, 8:12] + 20, 0, 100)
        demand[6, 6:10] = np.clip(demand[6, 6:10] + 15, 0, 100)

        fig_demand = px.imshow(demand, x=hours_of_day, y=days_of_week,
                               color_continuous_scale='YlOrRd',
                               title="Seat Demand Heatmap (% capacity) — reflects departure hours of selected trains",
                               labels=dict(color="Demand %"), text_auto=True)
        fig_demand.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)', height=360)
        st.plotly_chart(fig_demand, use_container_width=True)

        # Class availability pie + fare vs distance
        bc1, bc2 = st.columns(2)
        with bc1:
            class_label_map = {'fare_1A': '1st AC (1A)', 'fare_2A': '2nd AC (2A)',
                               'fare_CC': 'Chair Car (CC)', 'fare_SL': 'Sleeper (SL)', 'fare_2S': '2nd Sitting (2S)'}
            class_counts = {}
            for t in active_trains:
                for k, label in class_label_map.items():
                    if k in t:
                        class_counts[label] = class_counts.get(label, 0) + 1
            if class_counts:
                fig_class = go.Figure(go.Pie(
                    labels=list(class_counts.keys()), values=list(class_counts.values()),
                    marker_colors=['#f59e0b', '#00e5ff', '#10b981', '#7c3aed', '#ef4444'],
                    hole=0.4
                ))
                fig_class.update_layout(
                    title=f"Available Classes — {len(active_trains)} trains",
                    template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)',
                    height=340, legend=dict(orientation='h', y=-0.15))
                st.plotly_chart(fig_class, use_container_width=True)

        with bc2:
            fare2a = fare_df[fare_df['Class'] == '2A']
            if not fare2a.empty:
                fig_fd = px.scatter(fare2a, x='Distance', y='Fare', color='Category',
                                    size='Fare', hover_name='Train',
                                    title=f"2A Fare vs Distance — {len(fare2a)} trains",
                                    labels={'Fare': '2A Fare (₹)', 'Distance': 'Distance (km)'},
                                    color_discrete_sequence=['#00e5ff', '#7c3aed', '#10b981', '#f59e0b', '#ef4444'])
                fig_fd.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)',
                                     plot_bgcolor='rgba(0,0,0,0.05)', height=340)
                st.plotly_chart(fig_fd, use_container_width=True)

        # Summary table
        st.markdown("### 📋 Fare Summary Table")
        summary_rows = []
        for t in active_trains:
            row = {'Train': t['name'], 'Route': get_route_key(t), 'Category': t['category'], 'Distance (km)': t['distance']}
            for k, label in [('fare_1A', '1A (₹)'), ('fare_2A', '2A (₹)'), ('fare_CC', 'CC (₹)'),
                             ('fare_SL', 'SL (₹)'), ('fare_2S', '2S (₹)')]:
                row[label] = t.get(k, '—')
            summary_rows.append(row)
        st.dataframe(pd.DataFrame(summary_rows), use_container_width=True, hide_index=True)

# ========================
# FOOTER
# ========================
st.markdown("---")
st.markdown(f"""
<div style="text-align:center; padding:20px; color:#7a9bb5;">
    <div style="font-family:'Rajdhani',sans-serif; font-size:1.1rem; color:#a0b8cc; margin-bottom:8px;">
        🚂 Indian Railways Intelligence Hub
    </div>
    <div style="font-size:12px; letter-spacing:1px;">
        Real-time Signal Monitoring &nbsp;·&nbsp; ML-Powered Delay Prediction &nbsp;·&nbsp; AI Assistant &nbsp;·&nbsp; Live Analytics
    </div>
    <div style="font-size:11px; margin-top:8px; color:#4a6278;">
        Data updated every 30 seconds &nbsp;·&nbsp; Powered by Ensemble ML (RandomForest + GradientBoosting)
        &nbsp;·&nbsp; {datetime.now().strftime('%Y')} Indian Railways Intelligence Hub
    </div>
</div>
""", unsafe_allow_html=True)
