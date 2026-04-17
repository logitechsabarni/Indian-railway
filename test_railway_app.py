"""
test_railway_app.py - Test Suite for Indian Railway Application
"""

import unittest
from datetime import datetime, timedelta
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

# Import utilities
import utils

class TestTimeUtilities(unittest.TestCase):
    """Test time-related utility functions"""
    
    def test_parse_time_24h(self):
        """Test time parsing"""
        time_obj = utils.parse_time_24h("14:30")
        self.assertIsNotNone(time_obj)
        self.assertEqual(time_obj.hour, 14)
        self.assertEqual(time_obj.minute, 30)
    
    def test_invalid_time_format(self):
        """Test invalid time format"""
        time_obj = utils.parse_time_24h("25:70")
        self.assertIsNone(time_obj)
    
    def test_time_difference(self):
        """Test time difference calculation"""
        diff = utils.time_difference_minutes("10:00", "14:30")
        self.assertEqual(diff, 270)
    
    def test_journey_duration(self):
        """Test journey duration formatting"""
        duration = utils.get_journey_duration("10:00", "14:30")
        self.assertEqual(duration, "4h 30m")
    
    def test_peak_hour_check(self):
        """Test peak hour detection"""
        self.assertTrue(utils.is_peak_hour(14))
        self.assertFalse(utils.is_peak_hour(22))


class TestSignalUtilities(unittest.TestCase):
    """Test signal-related utility functions"""
    
    def setUp(self):
        """Set up test data"""
        self.signals = [
            {'signal': 'Green', 'status': 'Clear'},
            {'signal': 'Red', 'status': 'Stop'},
            {'signal': 'Yellow', 'status': 'Caution'},
            {'signal': 'Green', 'status': 'Clear'},
        ]
    
    def test_count_signals_by_type(self):
        """Test signal counting"""
        counts = utils.count_signals_by_type(self.signals)
        self.assertEqual(counts['Green'], 2)
        self.assertEqual(counts['Yellow'], 1)
        self.assertEqual(counts['Red'], 1)
    
    def test_signal_severity(self):
        """Test signal severity levels"""
        self.assertEqual(utils.get_signal_severity('Green'), 0)
        self.assertEqual(utils.get_signal_severity('Yellow'), 1)
        self.assertEqual(utils.get_signal_severity('Red'), 2)
    
    def test_signal_color_code(self):
        """Test signal color mapping"""
        self.assertEqual(utils.get_signal_color_code('Green'), '#51cf66')
        self.assertEqual(utils.get_signal_color_code('Yellow'), '#ffa500')
        self.assertEqual(utils.get_signal_color_code('Red'), '#ff6b6b')
    
    def test_signal_emoji(self):
        """Test signal emoji mapping"""
        self.assertEqual(utils.get_signal_emoji('Green'), '🟢')
        self.assertEqual(utils.get_signal_emoji('Yellow'), '🟡')
        self.assertEqual(utils.get_signal_emoji('Red'), '🔴')
    
    def test_calculate_signal_impact(self):
        """Test signal impact calculation"""
        impact = utils.calculate_signal_impact(self.signals)
        # 1 Red (5) + 1 Yellow (2) = 7
        self.assertEqual(impact, 7)


class TestDelayUtilities(unittest.TestCase):
    """Test delay-related utility functions"""
    
    def test_delay_category_on_time(self):
        """Test on-time category"""
        self.assertEqual(utils.get_delay_category(0), "On Time")
    
    def test_delay_category_minor(self):
        """Test minor delay category"""
        self.assertEqual(utils.get_delay_category(10), "Minor")
    
    def test_delay_category_major(self):
        """Test major delay category"""
        self.assertEqual(utils.get_delay_category(45), "Major")
    
    def test_delay_category_severe(self):
        """Test severe delay category"""
        self.assertEqual(utils.get_delay_category(120), "Severe")
    
    def test_delay_emoji(self):
        """Test delay emoji assignment"""
        emoji = utils.get_delay_emoji(0)
        self.assertIn(emoji, ['✅', '🟢', '🟡', '🟠', '🔴', '🚨'])
    
    def test_delay_color(self):
        """Test delay color assignment"""
        color = utils.get_delay_color(0)
        self.assertEqual(color, '#51cf66')
    
    def test_predicted_arrival(self):
        """Test predicted arrival calculation"""
        arrival = utils.calculate_predicted_arrival("14:30", 15)
        self.assertEqual(arrival, "14:45")


class TestTrainUtilities(unittest.TestCase):
    """Test train-related utility functions"""
    
    def test_format_train_number(self):
        """Test train number formatting"""
        formatted = utils.format_train_number("12001")
        self.assertEqual(formatted, "#12001")
    
    def test_train_category_emoji(self):
        """Test train category emoji"""
        emoji = utils.get_train_category_emoji('Rajdhani')
        self.assertEqual(emoji, '🚄')
    
    def test_validate_train_data(self):
        """Test train data validation"""
        valid_train = {
            'number': '12001',
            'name': 'Test Train',
            'source': 'Delhi',
            'destination': 'Agra',
            'departure': '10:00',
            'arrival': '14:00'
        }
        self.assertTrue(utils.validate_train_data(valid_train))
    
    def test_validate_train_data_missing_field(self):
        """Test train data validation with missing field"""
        invalid_train = {
            'number': '12001',
            'name': 'Test Train',
            'source': 'Delhi',
            # Missing destination, departure, arrival
        }
        self.assertFalse(utils.validate_train_data(invalid_train))
    
    def test_validate_signal_data(self):
        """Test signal data validation"""
        valid_signal = {
            'station': 'Delhi Cantt',
            'signal': 'Green',
            'status': 'Clear'
        }
        self.assertTrue(utils.validate_signal_data(valid_signal))


class TestRouteUtilities(unittest.TestCase):
    """Test route-related utility functions"""
    
    def test_parse_route(self):
        """Test route parsing"""
        source, dest = utils.parse_route("Delhi → Agra")
        self.assertEqual(source, "Delhi")
        self.assertEqual(dest, "Agra")
    
    def test_format_route(self):
        """Test route formatting"""
        route = utils.format_route("Delhi", "Agra")
        self.assertEqual(route, "Delhi → Agra")
    
    def test_route_distance_estimate(self):
        """Test distance estimation"""
        distance = utils.route_distance_estimate("Delhi", "Agra")
        self.assertEqual(distance, 240)
    
    def test_route_distance_estimate_reverse(self):
        """Test distance estimation (reverse)"""
        distance = utils.route_distance_estimate("Agra", "Delhi")
        self.assertEqual(distance, 240)


class TestValidationUtilities(unittest.TestCase):
    """Test validation utility functions"""
    
    def test_valid_time_format(self):
        """Test valid time format"""
        self.assertTrue(utils.is_valid_time_format("14:30"))
        self.assertTrue(utils.is_valid_time_format("00:00"))
        self.assertTrue(utils.is_valid_time_format("23:59"))
    
    def test_invalid_time_format(self):
        """Test invalid time format"""
        self.assertFalse(utils.is_valid_time_format("25:70"))
        self.assertFalse(utils.is_valid_time_format("14:60"))
        self.assertFalse(utils.is_valid_time_format("not-a-time"))
    
    def test_valid_train_number(self):
        """Test valid train number"""
        self.assertTrue(utils.is_valid_train_number("12001"))
        self.assertTrue(utils.is_valid_train_number("2954"))
    
    def test_invalid_train_number(self):
        """Test invalid train number"""
        self.assertFalse(utils.is_valid_train_number("123"))  # Too short
        self.assertFalse(utils.is_valid_train_number("ABC"))  # Non-numeric
    
    def test_valid_station_name(self):
        """Test valid station name"""
        self.assertTrue(utils.is_valid_station_name("Delhi"))
        self.assertTrue(utils.is_valid_station_name("New Delhi"))
        self.assertTrue(utils.is_valid_station_name("Kanpur"))
    
    def test_invalid_station_name(self):
        """Test invalid station name"""
        self.assertFalse(utils.is_valid_station_name("A"))  # Too short
        self.assertFalse(utils.is_valid_station_name("123"))  # Not alphabetic


class TestDataFormattingUtilities(unittest.TestCase):
    """Test data formatting utility functions"""
    
    def test_format_percentage(self):
        """Test percentage formatting"""
        self.assertEqual(utils.format_percentage(75.5), "75.5%")
        self.assertEqual(utils.format_percentage(100.0), "100.0%")
    
    def test_format_minutes(self):
        """Test minutes formatting"""
        self.assertEqual(utils.format_minutes(30), "30 min")
        self.assertEqual(utils.format_minutes(120), "2h")
        self.assertEqual(utils.format_minutes(90), "1h 30m")
    
    def test_format_currency(self):
        """Test currency formatting"""
        result = utils.format_currency(1500)
        self.assertIn("₹", result)
        self.assertIn("1,500", result)


class TestStatisticsUtilities(unittest.TestCase):
    """Test statistics utility functions"""
    
    def test_calculate_average_delay(self):
        """Test average delay calculation"""
        delays = [5, 10, 15, 20]
        avg = utils.calculate_average_delay(delays)
        self.assertEqual(avg, 12.5)
    
    def test_calculate_average_delay_empty(self):
        """Test average delay for empty list"""
        avg = utils.calculate_average_delay([])
        self.assertEqual(avg, 0.0)
    
    def test_calculate_on_time_percentage(self):
        """Test on-time percentage calculation"""
        percentage = utils.calculate_on_time_percentage(100, 75)
        self.assertEqual(percentage, 75.0)
    
    def test_calculate_on_time_percentage_zero(self):
        """Test on-time percentage with zero total"""
        percentage = utils.calculate_on_time_percentage(0, 0)
        self.assertEqual(percentage, 0.0)
    
    def test_get_delay_statistics(self):
        """Test comprehensive delay statistics"""
        delays = [0, 5, 10, 15, 20]
        stats = utils.get_delay_statistics(delays)
        self.assertEqual(stats['min'], 0)
        self.assertEqual(stats['max'], 20)
        self.assertEqual(stats['avg'], 10)
        self.assertEqual(stats['median'], 10)


class TestIntegration(unittest.TestCase):
    """Integration tests for utility functions"""
    
    def test_complete_signal_analysis(self):
        """Test complete signal analysis workflow"""
        signals = [
            {'station': 'Delhi Cantt', 'signal': 'Green', 'status': 'Clear'},
            {'station': 'Faridabad', 'signal': 'Yellow', 'status': 'Caution'},
            {'station': 'Mathura', 'signal': 'Green', 'status': 'Clear'},
            {'station': 'Agra Cantt', 'signal': 'Red', 'status': 'Stop'},
        ]
        
        # Count signals
        counts = utils.count_signals_by_type(signals)
        self.assertEqual(counts['Green'], 2)
        self.assertEqual(counts['Yellow'], 1)
        self.assertEqual(counts['Red'], 1)
        
        # Calculate impact
        impact = utils.calculate_signal_impact(signals)
        # 1 Red (5) + 1 Yellow (2) = 7
        self.assertEqual(impact, 7)
    
    def test_complete_route_journey(self):
        """Test complete route journey workflow"""
        departure = "10:00"
        arrival = "14:30"
        delay_minutes = 15
        
        # Get journey duration
        duration = utils.get_journey_duration(departure, arrival)
        self.assertIn("4h", duration)
        
        # Calculate predicted arrival
        predicted = utils.calculate_predicted_arrival(arrival, delay_minutes)
        self.assertEqual(predicted, "14:45")
        
        # Get delay category
        category = utils.get_delay_category(delay_minutes)
        self.assertEqual(category, "Minor")


def run_tests():
    """Run all tests"""
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add all test classes
    suite.addTests(loader.loadTestsFromTestCase(TestTimeUtilities))
    suite.addTests(loader.loadTestsFromTestCase(TestSignalUtilities))
    suite.addTests(loader.loadTestsFromTestCase(TestDelayUtilities))
    suite.addTests(loader.loadTestsFromTestCase(TestTrainUtilities))
    suite.addTests(loader.loadTestsFromTestCase(TestRouteUtilities))
    suite.addTests(loader.loadTestsFromTestCase(TestValidationUtilities))
    suite.addTests(loader.loadTestsFromTestCase(TestDataFormattingUtilities))
    suite.addTests(loader.loadTestsFromTestCase(TestStatisticsUtilities))
    suite.addTests(loader.loadTestsFromTestCase(TestIntegration))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Return exit code
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    exit_code = run_tests()
    sys.exit(exit_code)
