# 🚀 Quick Start Guide

## Installation (30 seconds)

```bash
# Step 1: Navigate to project directory
cd indian_railway_tracker

# Step 2: Install dependencies
pip install -r requirements.txt

# Step 3: Run the app
streamlit run indian_railway_app.py
```

✨ App opens automatically at `http://localhost:8501`

---

## Windows Quick Start

### Option 1: Automatic Setup
```bash
python setup.py
```

### Option 2: Manual
```bash
# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run app
streamlit run indian_railway_app.py
```

---

## macOS/Linux Quick Start

### Option 1: Automatic Setup
```bash
python3 setup.py
```

### Option 2: Manual
```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run app
streamlit run indian_railway_app.py
```

---

## Features at a Glance

### 🔍 Track Train
- Search by route (Source → Destination)
- View complete journey details
- Monitor signal status in real-time

### 📊 Analytics
- Route-wise performance metrics
- Delay distribution analysis
- Signal status visualization

### 🚨 Signals & Alerts
- Real-time signal monitoring
- Customizable alert filtering
- Critical status notifications

### 🔮 Delay Prediction
- AI-powered predictions (±10 min accuracy)
- Multiple factor analysis
- Confidence scoring

### 📈 Statistics
- System-wide performance metrics
- Peak hour analysis
- Detailed train statistics

---

## Testing

```bash
# Run test suite
python test_railway_app.py

# All tests should pass ✓
```

---

## Configuration

Edit `config.py` to customize:
- Train database
- Signal patterns
- UI colors
- ML model parameters

---

## API Integration

Update line 48 in `indian_railway_app.py`:

```python
RAILWAYS_API_KEY = "YOUR_ACTUAL_API_KEY"
```

Get API key at: https://railwayapi.com

---

## Troubleshooting

### Problem: "ModuleNotFoundError"
**Solution:**
```bash
pip install --upgrade streamlit pandas numpy plotly scikit-learn requests
```

### Problem: "Port 8501 is already in use"
**Solution:**
```bash
streamlit run indian_railway_app.py --server.port=8502
```

### Problem: "App runs slow"
**Solution:**
```bash
# Clear Streamlit cache
streamlit cache clear

# Or restart app
```

---

## Next Steps

1. ✓ Install dependencies
2. ✓ Run the app
3. ✓ Explore all 5 tabs
4. ✓ Connect real API (optional)
5. ✓ Deploy to cloud (see DEPLOYMENT.md)

---

## Support

- 📖 Full README: `README.md`
- 🚀 Deployment Guide: `DEPLOYMENT.md`
- ⚙️ Configuration: `config.py`
- 🧪 Tests: `test_railway_app.py`

---

**You're all set! Start tracking trains! 🚂💨**
