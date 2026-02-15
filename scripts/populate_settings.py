# ============================================================================
# FILE: scripts/populate_settings.py
# ============================================================================
"""Script to populate initial system settings."""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings.development')
django.setup()

from apps.settings.models import SystemSettings
from core.constants import *


def populate_settings():
    """Populate all system settings."""
    print("Populating system settings...")
    
    settings_data = [
        # Jam Rescue Pricing
        {
            'setting_key': 'jam_rescue_base_fee',
            'setting_value': DEFAULT_JAM_RESCUE_BASE_FEE,
            'setting_category': 'pricing',
            'setting_data_type': 'decimal',
            'description': 'Base fee for Jam Rescue service',
            'display_name': 'Jam Rescue Base Fee (UGX)'
        },
        {
            'setting_key': 'jam_rescue_per_km_rate',
            'setting_value': DEFAULT_JAM_RESCUE_PER_KM,
            'setting_category': 'pricing',
            'setting_data_type': 'decimal',
            'description': 'Per kilometer rate for Jam Rescue',
            'display_name': 'Jam Rescue Per KM Rate (UGX)'
        },
        
        # Surcharges
        {
            'setting_key': 'peak_hour_surcharge',
            'setting_value': DEFAULT_PEAK_HOUR_SURCHARGE,
            'setting_category': 'surcharge',
            'setting_data_type': 'percentage',
            'description': 'Peak hour surcharge percentage',
            'display_name': 'Peak Hour Surcharge (%)'
        },
        {
            'setting_key': 'night_surcharge',
            'setting_value': DEFAULT_NIGHT_SURCHARGE,
            'setting_category': 'surcharge',
            'setting_data_type': 'percentage',
            'description': 'Night time surcharge percentage',
            'display_name': 'Night Time Surcharge (%)'
        },
        {
            'setting_key': 'rain_surcharge',
            'setting_value': DEFAULT_RAIN_SURCHARGE,
            'setting_category': 'surcharge',
            'setting_data_type': 'percentage',
            'description': 'Heavy rain surcharge percentage',
            'display_name': 'Rain Surcharge (%)'
        },
        
        # Breakdown Pricing
        {
            'setting_key': 'breakdown_small_car_base',
            'setting_value': DEFAULT_BREAKDOWN_SMALL_CAR_BASE,
            'setting_category': 'pricing',
            'setting_data_type': 'decimal',
            'description': 'Base fee for small car breakdown',
            'display_name': 'Small Car Breakdown Base Fee (UGX)'
        },
        {
            'setting_key': 'breakdown_suv_base',
            'setting_value': DEFAULT_BREAKDOWN_SUV_BASE,
            'setting_category': 'pricing',
            'setting_data_type': 'decimal',
            'description': 'Base fee for SUV breakdown',
            'display_name': 'SUV Breakdown Base Fee (UGX)'
        },
        
        # Personal Driver Pricing
        {
            'setting_key': 'driver_daily_rate',
            'setting_value': DEFAULT_DRIVER_DAILY_RATE,
            'setting_category': 'pricing',
            'setting_data_type': 'decimal',
            'description': 'Daily rate for personal driver',
            'display_name': 'Personal Driver Daily Rate (UGX)'
        },
        {
            'setting_key': 'driver_monthly_rate',
            'setting_value': DEFAULT_DRIVER_MONTHLY_RATE,
            'setting_category': 'pricing',
            'setting_data_type': 'decimal',
            'description': 'Monthly rate for personal driver (client pays)',
            'display_name': 'Personal Driver Monthly Rate (UGX)'
        },
        
        # Commissions
        {
            'setting_key': 'commission_jam_rescue',
            'setting_value': DEFAULT_JAM_RESCUE_COMMISSION,
            'setting_category': 'commission',
            'setting_data_type': 'percentage',
            'description': 'Platform commission for Jam Rescue',
            'display_name': 'Jam Rescue Commission (%)'
        },
        
        # Operational
        {
            'setting_key': 'max_search_radius_km',
            'setting_value': MAX_SEARCH_RADIUS_KM,
            'setting_category': 'operational',
            'setting_data_type': 'integer',
            'description': 'Maximum search radius for providers',
            'display_name': 'Max Search Radius (KM)'
        },
    ]
    
    for setting_data in settings_data:
        setting, created = SystemSettings.objects.get_or_create(
            setting_key=setting_data['setting_key'],
            defaults=setting_data
        )
        
        if created:
            print(f"✓ Created: {setting_data['display_name']}")
        else:
            print(f"- Already exists: {setting_data['display_name']}")
    
    print("Settings population completed!")


if __name__ == '__main__':
    populate_settings()
