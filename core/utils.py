

"""General utility functions for RESCUE platform."""
import random
import string
from datetime import datetime, time
from decimal import Decimal


def generate_verification_code(length=6):
    """Generate random numeric verification code."""
    return ''.join(random.choices(string.digits, k=length))


def generate_transaction_id():
    """Generate unique transaction ID."""
    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
    random_suffix = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
    return f'TXN{timestamp}{random_suffix}'


def is_peak_hour(dt=None):
    """Check if given datetime is during peak hours."""
    if dt is None:
        dt = datetime.now()
    
    # Morning peak: 7:00 AM - 10:00 AM
    morning_start = time(7, 0)
    morning_end = time(10, 0)
    
    # Evening peak: 5:00 PM - 8:00 PM
    evening_start = time(17, 0)
    evening_end = time(20, 0)
    
    current_time = dt.time()
    
    is_morning_peak = morning_start <= current_time < morning_end
    is_evening_peak = evening_start <= current_time < evening_end
    
    return is_morning_peak or is_evening_peak


def is_night_time(dt=None):
    """Check if given datetime is during night hours."""
    if dt is None:
        dt = datetime.now()
    
    # Night time: 9:00 PM - 5:00 AM
    night_start = time(21, 0)
    day_start = time(5, 0)
    
    current_time = dt.time()
    
    return current_time >= night_start or current_time < day_start


def calculate_percentage(amount, percentage):
    """Calculate percentage of amount."""
    return Decimal(str(amount)) * Decimal(str(percentage))


def format_currency(amount):
    """Format amount as UGX currency."""
    return f"UGX {amount:,.0f}"


def get_day_of_week(date):
    """Get day of week name from date."""
    return date.strftime('%A')
