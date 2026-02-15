# ============================================================================
# FILE: apps/jam_rescue/pricing.py
# ============================================================================
"""Jam Rescue pricing logic."""
from decimal import Decimal
from django.utils import timezone
from core.utils import is_peak_hour, is_night_time, calculate_percentage


def get_pricing_settings():
    """Get current pricing settings from database."""
    from apps.settings.models import SystemSettings
    
    settings = {}
    pricing_keys = [
        'jam_rescue_base_fee',
        'jam_rescue_per_km_rate',
        'peak_hour_surcharge',
        'night_surcharge',
        'rain_surcharge'
    ]
    
    for key in pricing_keys:
        try:
            setting = SystemSettings.objects.get(setting_key=key, is_active=True)
            settings[key] = Decimal(str(setting.setting_value))
        except SystemSettings.DoesNotExist:
            # Use defaults from constants
            from core.constants import (
                DEFAULT_JAM_RESCUE_BASE_FEE,
                DEFAULT_JAM_RESCUE_PER_KM,
                DEFAULT_PEAK_HOUR_SURCHARGE,
                DEFAULT_NIGHT_SURCHARGE,
                DEFAULT_RAIN_SURCHARGE
            )
            defaults = {
                'jam_rescue_base_fee': DEFAULT_JAM_RESCUE_BASE_FEE,
                'jam_rescue_per_km_rate': DEFAULT_JAM_RESCUE_PER_KM,
                'peak_hour_surcharge': DEFAULT_PEAK_HOUR_SURCHARGE,
                'night_surcharge': DEFAULT_NIGHT_SURCHARGE,
                'rain_surcharge': DEFAULT_RAIN_SURCHARGE
            }
            settings[key] = Decimal(str(defaults[key]))
    
    return settings


def calculate_jam_rescue_fare(distance_km, is_raining=False, dt=None):
    """Calculate Jam Rescue fare with all surcharges."""
    if dt is None:
        dt = timezone.now()
    
    settings = get_pricing_settings()
    
    # Base calculation
    base_fee = settings['jam_rescue_base_fee']
    per_km = settings['jam_rescue_per_km_rate']
    distance_cost = Decimal(str(distance_km)) * per_km
    subtotal = base_fee + distance_cost
    
    # Calculate surcharges
    surcharges = {
        'peak_hour': Decimal('0'),
        'night_time': Decimal('0'),
        'weather': Decimal('0')
    }
    
    if is_peak_hour(dt):
        surcharges['peak_hour'] = subtotal * settings['peak_hour_surcharge']
    
    if is_night_time(dt):
        surcharges['night_time'] = subtotal * settings['night_surcharge']
    
    if is_raining:
        surcharges['weather'] = subtotal * settings['rain_surcharge']
    
    # Total fare
    total_surcharge = sum(surcharges.values())
    total_fare = subtotal + total_surcharge
    
    return {
        'base_fee': base_fee,
        'per_km_rate': per_km,
        'distance_km': Decimal(str(distance_km)),
        'distance_cost': distance_cost,
        'subtotal': subtotal,
        'peak_hour_surcharge': surcharges['peak_hour'],
        'night_time_surcharge': surcharges['night_time'],
        'weather_surcharge': surcharges['weather'],
        'total_fare': total_fare,
        'is_peak_hour': is_peak_hour(dt),
        'is_night_time': is_night_time(dt),
        'is_raining': is_raining
    }
