# utils.py - Utility functions for Indian Railway App

import logging
from datetime import datetime, timedelta
from typing import List, Dict, Tuple
import os

# Configure Logging
def setup_logging(log_file='railway_app.log', log_level=logging.INFO):
    """Setup logging configuration"""
    logging.basicConfig(
        filename=log_file,
        level=log_level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    return logging.getLogger(__name__)

logger = setup_logging()

# ==================== TIME UTILITIES ====================

def parse_time_24h(time_str: str) -> datetime.time:
    """Convert HH:MM string to time object"""
    try:
        return datetime.strptime(time_str, '%H:%M').time()
    except ValueError:
        logger.error(f"Invalid time format: {time_str}")
        return None

def time_difference_minutes(time1_str: str, time2_str: str) -> int:
    """Calculate difference between two times in minutes"""
    try:
        t1 = parse_time_24h(time1_str)
        t2 = parse_time_24h(time2_str)
        if t1 and t2:
            delta = datetime.combine(datetime.today(), t2) - datetime.combine(datetime.today(), t1)
            return int(delta.total_seconds() / 60)
    except Exception as e:
        logger.error(f"Error calculating time difference: {e}")
    return 0

def get_journey_duration(departure_str: str, arrival_str: str) -> str:
    """Get formatted journey duration"""
    minutes = time_difference_minutes(departure_str, arrival_str)
    hours = minutes // 60
    mins = minutes % 60
    if hours > 24:
        days = hours // 24
        hours = hours % 24
        return f"{days}d {hours}h {mins}m"
    return f"{hours}h {mins}m"

def is_peak_hour(hour: int) -> bool:
    """Check if hour is peak time (8 AM - 6 PM)"""
    return 8 <= hour <= 18

def get_current_hour() -> int:
    """Get current hour"""
    return datetime.now().hour

def get_current_day_of_week() -> int:
    """Get current day of week (0=Monday, 6=Sunday)"""
    return datetime.now().weekday()

# ==================== SIGNAL UTILITIES ====================

def count_signals_by_type(signals: List[Dict]) -> Dict[str, int]:
    """Count signals by type"""
    result = {'Green': 0, 'Yellow': 0, 'Red': 0}
    for signal in signals:
        sig_type = signal.get('signal', 'Green')
        if sig_type in result:
            result[sig_type] += 1
    return result

def get_signal_severity(signal_type: str) -> int:
    """Get severity level for signal type (0=low, 2=high)"""
    severity_map = {'Green': 0, 'Yellow': 1, 'Red': 2}
    return severity_map.get(signal_type, 0)

def get_signal_color_code(signal_type: str) -> str:
    """Get color code for signal type"""
    colors = {
        'Green': '#51cf66',
        'Yellow': '#ffa500',
        'Red': '#ff6b6b'
    }
    return colors.get(signal_type, '#00d4ff')

def get_signal_emoji(signal_type: str) -> str:
    """Get emoji for signal type"""
    emojis = {
        'Green': '🟢',
        'Yellow': '🟡',
        'Red': '🔴'
    }
    return emojis.get(signal_type, '⚪')

def calculate_signal_impact(signals: List[Dict]) -> int:
    """Calculate total impact on delay from signals"""
    red_signals = len([s for s in signals if s['signal'] == 'Red'])
    yellow_signals = len([s for s in signals if s['signal'] == 'Yellow'])
    return (red_signals * 5) + (yellow_signals * 2)

# ==================== DELAY UTILITIES ====================

def get_delay_category(delay_minutes: int) -> str:
    """Categorize delay"""
    if delay_minutes == 0:
        return "On Time"
    elif delay_minutes < 5:
        return "Minimal"
    elif delay_minutes < 15:
        return "Minor"
    elif delay_minutes < 30:
        return "Moderate"
    elif delay_minutes < 60:
        return "Major"
    else:
        return "Severe"

def get_delay_emoji(delay_minutes: int) -> str:
    """Get emoji for delay category"""
    category = get_delay_category(delay_minutes)
    emojis = {
        'On Time': '✅',
        'Minimal': '🟢',
        'Minor': '🟡',
        'Moderate': '🟠',
        'Major': '🔴',
        'Severe': '🚨'
    }
    return emojis.get(category, '⚪')

def get_delay_color(delay_minutes: int) -> str:
    """Get color for delay category"""
    category = get_delay_category(delay_minutes)
    colors = {
        'On Time': '#51cf66',
        'Minimal': '#69db7c',
        'Minor': '#ffa500',
        'Moderate': '#ff8c42',
        'Major': '#ff6b6b',
        'Severe': '#cc0000'
    }
    return colors.get(category, '#00d4ff')

def calculate_predicted_arrival(scheduled_arrival_str: str, delay_minutes: int) -> str:
    """Calculate predicted arrival time"""
    try:
        scheduled_time = datetime.strptime(scheduled_arrival_str, '%H:%M')
        predicted_time = scheduled_time + timedelta(minutes=delay_minutes)
        return predicted_time.strftime('%H:%M')
    except Exception as e:
        logger.error(f"Error calculating predicted arrival: {e}")
        return scheduled_arrival_str

# ==================== TRAIN UTILITIES ====================

def format_train_number(train_number: str) -> str:
    """Format train number"""
    return f"#{train_number}"

def get_train_category_emoji(category: str) -> str:
    """Get emoji for train category"""
    emojis = {
        'Rajdhani': '🚄',
        'Shatabdi': '⚡',
        'Express': '🚇',
        'Mail': '📬',
        'Passenger': '🚂',
        'Goods': '🚃',
        'Premium': '👑'
    }
    return emojis.get(category, '🚂')

def validate_train_data(train: Dict) -> bool:
    """Validate train data completeness"""
    required_fields = ['number', 'name', 'source', 'destination', 'departure', 'arrival']
    for field in required_fields:
        if field not in train or not train[field]:
            logger.warning(f"Missing field {field} in train data")
            return False
    return True

def validate_signal_data(signal: Dict) -> bool:
    """Validate signal data completeness"""
    required_fields = ['station', 'signal', 'status']
    for field in required_fields:
        if field not in signal or not signal[field]:
            logger.warning(f"Missing field {field} in signal data")
            return False
    return True

# ==================== ROUTE UTILITIES ====================

def parse_route(route_str: str) -> Tuple[str, str]:
    """Parse route string into source and destination"""
    parts = route_str.split(' → ')
    if len(parts) == 2:
        return parts[0].strip(), parts[1].strip()
    logger.warning(f"Invalid route format: {route_str}")
    return None, None

def format_route(source: str, destination: str) -> str:
    """Format source and destination into route string"""
    return f"{source} → {destination}"

def route_distance_estimate(source: str, destination: str) -> int:
    """Estimate distance between two cities (in km)"""
    distances = {
        ('Delhi', 'Agra'): 240,
        ('Mumbai', 'Delhi'): 1440,
        ('Kolkata', 'Guwahati'): 1500,
        ('Chennai', 'Delhi'): 2180,
        ('Delhi', 'Patna'): 1000,
        ('Delhi', 'Bhopal'): 700,
        ('Kolkata', 'Mumbai'): 2000,
    }
    key = (source, destination)
    reverse_key = (destination, source)
    return distances.get(key) or distances.get(reverse_key) or 0

# ==================== VALIDATION UTILITIES ====================

def is_valid_time_format(time_str: str) -> bool:
    """Validate time format HH:MM"""
    try:
        datetime.strptime(time_str, '%H:%M')
        return True
    except ValueError:
        return False

def is_valid_train_number(train_number: str) -> bool:
    """Validate train number format"""
    return len(train_number) >= 4 and train_number.isdigit()

def is_valid_station_name(station_name: str) -> bool:
    """Validate station name"""
    return len(station_name) >= 2 and station_name.replace(' ', '').replace('-', '').isalpha()

# ==================== DATA FORMATTING UTILITIES ====================

def format_percentage(value: float, decimal_places: int = 1) -> str:
    """Format value as percentage"""
    return f"{value:.{decimal_places}f}%"

def format_minutes(minutes: int) -> str:
    """Format minutes as readable string"""
    if minutes < 60:
        return f"{minutes} min"
    hours = minutes // 60
    mins = minutes % 60
    if mins == 0:
        return f"{hours}h"
    return f"{hours}h {mins}m"

def format_currency(value: float, currency: str = '₹') -> str:
    """Format currency value"""
    return f"{currency}{value:,.2f}"

# ==================== STATISTICS UTILITIES ====================

def calculate_average_delay(delays: List[int]) -> float:
    """Calculate average delay"""
    if not delays:
        return 0.0
    return sum(delays) / len(delays)

def calculate_on_time_percentage(total: int, on_time: int) -> float:
    """Calculate on-time percentage"""
    if total == 0:
        return 0.0
    return (on_time / total) * 100

def get_delay_statistics(delays: List[int]) -> Dict:
    """Get comprehensive delay statistics"""
    if not delays:
        return {
            'min': 0,
            'max': 0,
            'avg': 0,
            'median': 0,
            'std_dev': 0
        }
    
    import statistics
    return {
        'min': min(delays),
        'max': max(delays),
        'avg': statistics.mean(delays),
        'median': statistics.median(delays),
        'std_dev': statistics.stdev(delays) if len(delays) > 1 else 0
    }

# ==================== CACHING UTILITIES ====================

def clear_cache_file(file_path: str) -> bool:
    """Clear cache file if exists"""
    try:
        if os.path.exists(file_path):
            os.remove(file_path)
            logger.info(f"Cache cleared: {file_path}")
            return True
    except Exception as e:
        logger.error(f"Error clearing cache: {e}")
    return False

# ==================== TESTING UTILITIES ====================

def test_all_utilities():
    """Test all utility functions"""
    print("Testing Utility Functions...")
    
    # Time utilities
    assert parse_time_24h("14:30") is not None
    assert time_difference_minutes("10:00", "14:30") == 270
    assert get_journey_duration("10:00", "14:30") == "4h 30m"
    
    # Signal utilities
    signals = [
        {'signal': 'Green', 'status': 'Clear'},
        {'signal': 'Red', 'status': 'Stop'},
        {'signal': 'Yellow', 'status': 'Caution'}
    ]
    assert count_signals_by_type(signals) == {'Green': 1, 'Yellow': 1, 'Red': 1}
    assert get_signal_severity('Red') == 2
    
    # Delay utilities
    assert get_delay_category(0) == "On Time"
    assert get_delay_category(25) == "Minor"
    
    # Validation
    assert is_valid_time_format("14:30")
    assert not is_valid_time_format("25:70")
    assert is_valid_train_number("12001")
    
    print("✓ All utility tests passed!")

if __name__ == "__main__":
    test_all_utilities()
