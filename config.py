# config.py - Configuration file for Indian Railway App

# API Configuration
API_CONFIG = {
    'RAILWAYS_API_BASE': 'https://api.railwayapi.com',
    'RAILWAYS_API_KEY': 'YOUR_API_KEY_HERE',
    'TIMEOUT': 10,  # seconds
    'RETRY_ATTEMPTS': 3
}

# Trains Database
TRAINS_DATABASE = [
    {
        "number": "12001",
        "name": "Shatabdi Express",
        "source": "Delhi",
        "destination": "Agra",
        "departure": "06:00",
        "arrival": "09:30",
        "category": "Premium"
    },
    {
        "number": "15015",
        "name": "Brahmaputra Mail",
        "source": "Kolkata",
        "destination": "Guwahati",
        "departure": "16:00",
        "arrival": "11:00",
        "category": "Mail"
    },
    {
        "number": "2954",
        "name": "Rajdhani Express",
        "source": "Mumbai",
        "destination": "Delhi",
        "departure": "16:50",
        "arrival": "08:10",
        "category": "Express"
    },
    {
        "number": "12309",
        "name": "Rajendra Nagar Rajdhani",
        "source": "Delhi",
        "destination": "Patna",
        "departure": "17:00",
        "arrival": "09:00",
        "category": "Rajdhani"
    },
    {
        "number": "12002",
        "name": "Bhopal Shatabdi",
        "source": "Delhi",
        "destination": "Bhopal",
        "departure": "10:15",
        "arrival": "15:30",
        "category": "Shatabdi"
    },
    {
        "number": "12622",
        "name": "Tamil Nadu Express",
        "source": "Chennai",
        "destination": "Delhi",
        "departure": "21:00",
        "arrival": "09:25",
        "category": "Express"
    },
    {
        "number": "12673",
        "name": "Chennai Central Rajdhani",
        "source": "Chennai",
        "destination": "Delhi",
        "departure": "15:10",
        "arrival": "10:10",
        "category": "Rajdhani"
    },
    {
        "number": "14005",
        "name": "Howrah - Bombay Mail",
        "source": "Kolkata",
        "destination": "Mumbai",
        "departure": "20:10",
        "arrival": "07:45",
        "category": "Mail"
    },
]

# Signal Patterns for Routes
SIGNAL_PATTERNS = {
    "Delhi-Agra": [
        {"station": "Delhi Cantt", "signal": "Green", "status": "Clear"},
        {"station": "Faridabad Jn", "signal": "Yellow", "status": "Caution"},
        {"station": "Mathura Jn", "signal": "Green", "status": "Clear"},
        {"station": "Agra Cantt", "signal": "Green", "status": "Clear"},
    ],
    "Mumbai-Delhi": [
        {"station": "Mumbai Central", "signal": "Green", "status": "Clear"},
        {"station": "Ratlam Jn", "signal": "Yellow", "status": "Caution"},
        {"station": "Indore Jn", "signal": "Green", "status": "Clear"},
        {"station": "Bhopal Jn", "signal": "Red", "status": "Stop"},
        {"station": "Jhansi Jn", "signal": "Yellow", "status": "Caution"},
        {"station": "Gwalior Jn", "signal": "Green", "status": "Clear"},
        {"station": "Agra Cantt", "signal": "Green", "status": "Clear"},
        {"station": "Delhi Cantt", "signal": "Green", "status": "Clear"},
    ],
    "Kolkata-Guwahati": [
        {"station": "Kolkata", "signal": "Green", "status": "Clear"},
        {"station": "Asansol Jn", "signal": "Yellow", "status": "Caution"},
        {"station": "Durgapur", "signal": "Green", "status": "Clear"},
        {"station": "Raniganj", "signal": "Green", "status": "Clear"},
        {"station": "Malda Town", "signal": "Yellow", "status": "Caution"},
        {"station": "New Jalpaiguri", "signal": "Green", "status": "Clear"},
        {"station": "Siliguri Jn", "signal": "Green", "status": "Clear"},
        {"station": "Guwahati", "signal": "Green", "status": "Clear"},
    ],
    "Chennai-Delhi": [
        {"station": "Chennai Central", "signal": "Green", "status": "Clear"},
        {"station": "Bangalore City", "signal": "Yellow", "status": "Caution"},
        {"station": "Hyderabad Deccan", "signal": "Green", "status": "Clear"},
        {"station": "Vikarabad", "signal": "Green", "status": "Clear"},
        {"station": "Parli Vaijnath", "signal": "Yellow", "status": "Caution"},
        {"station": "Aurangabad", "signal": "Red", "status": "Stop"},
        {"station": "Parbhani", "signal": "Yellow", "status": "Caution"},
        {"station": "Partur", "signal": "Green", "status": "Clear"},
        {"station": "Jalna", "signal": "Green", "status": "Clear"},
        {"station": "Delhi", "signal": "Green", "status": "Clear"},
    ]
}

# UI/UX Configuration
UI_CONFIG = {
    'PRIMARY_COLOR': '#00d4ff',
    'SECONDARY_COLOR': '#7e22ce',
    'SUCCESS_COLOR': '#51cf66',
    'WARNING_COLOR': '#ffa500',
    'DANGER_COLOR': '#ff6b6b',
    'BACKGROUND_GRADIENT': 'linear-gradient(135deg, #1e3c72 0%, #2a5298 50%, #7e22ce 100%)',
    'FONT_FAMILY': "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif",
    'CARD_SHADOW': '0 12px 40px rgba(0,212,255,0.15)',
    'ANIMATION_DURATION': '0.6s',
    'ANIMATION_TIMING': 'ease-out'
}

# ML Model Configuration
ML_CONFIG = {
    'MODEL_TYPE': 'RandomForestRegressor',
    'N_ESTIMATORS': 100,
    'RANDOM_STATE': 42,
    'MAX_DEPTH': None,
    'MIN_SAMPLES_SPLIT': 2,
    'MIN_SAMPLES_LEAF': 1,
    'DELAY_MIN': 0,
    'DELAY_MAX': 300,
    'CONFIDENCE_MIN': 70,
    'CONFIDENCE_MAX': 95
}

# Delay Factor Configuration
DELAY_FACTORS = {
    'RED_SIGNAL_IMPACT': 5,      # minutes per red signal
    'YELLOW_SIGNAL_IMPACT': 2,   # minutes per yellow signal
    'CONGESTION_FACTOR': 0.1,    # minutes per congestion % (0-100)
    'WEATHER_FACTOR': 3,         # minutes per weather level (0-5)
    'HOUR_PEAK_IMPACT': 5        # extra delay during peak hours (8-18)
}

# Streamlit Configuration
STREAMLIT_CONFIG = {
    'PAGE_TITLE': '🚄 Indian Railways Live',
    'PAGE_ICON': '🚂',
    'LAYOUT': 'wide',
    'INITIAL_SIDEBAR': 'expanded',
    'CACHE_SECONDS': 300
}

# Refresh Configuration
REFRESH_CONFIG = {
    'AUTO_REFRESH': True,
    'REFRESH_INTERVAL': 30,  # seconds
    'HISTORY_LIMIT': 10  # search history items to keep
}

# Logging Configuration
LOGGING_CONFIG = {
    'ENABLED': True,
    'LOG_FILE': 'railway_app.log',
    'LOG_LEVEL': 'INFO',
    'LOG_FORMAT': '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
}

# Prediction Configuration
PREDICTION_CONFIG = {
    'SHOW_CONFIDENCE': True,
    'SHOW_FACTORS': True,
    'SHOW_TIMELINE': True,
    'PREDICTION_RANGE_MIN': -10,
    'PREDICTION_RANGE_MAX': 300,
    'DEFAULT_CONGESTION': 50,
    'DEFAULT_WEATHER': 2.0
}

# Alert Configuration
ALERT_CONFIG = {
    'ENABLE_RED_SIGNAL_ALERT': True,
    'ENABLE_YELLOW_SIGNAL_ALERT': True,
    'ENABLE_DELAY_ALERT': True,
    'ALERT_THRESHOLD_MINUTES': 10,
    'SHOW_NOTIFICATIONS': True
}

# Statistics Configuration
STATS_CONFIG = {
    'SHOW_SUMMARY': True,
    'SHOW_DISTRIBUTION': True,
    'SHOW_PEAK_HOURS': True,
    'SHOW_TRENDS': True,
    'HISTORY_DAYS': 30,
    'BINS_FOR_HISTOGRAM': 15
}

# Feature Engineering Configuration
FEATURES_CONFIG = {
    'INCLUDE_HOUR': True,
    'INCLUDE_DAY_OF_WEEK': True,
    'INCLUDE_SIGNAL_COUNT': True,
    'INCLUDE_CONGESTION': True,
    'INCLUDE_WEATHER': True,
    'INCLUDE_HISTORICAL': False  # Enable when real data available
}
