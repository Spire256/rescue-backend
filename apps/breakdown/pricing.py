# ============================================================================
# FILE: apps/breakdown/pricing.py
# ============================================================================
"""Breakdown service pricing logic."""
from decimal import Decimal


def get_breakdown_pricing_settings():
    """Get breakdown pricing from database."""
    from apps.settings.models import SystemSettings
    
    settings = {}
    vehicle_types = ['small_car', 'suv', 'van', 'truck']
    
    for vehicle_type in vehicle_types:
        try:
            base_setting = SystemSettings.objects.get(
                setting_key=f'breakdown_{vehicle_type}_base',
                is_active=True
            )
            per_km_setting = SystemSettings.objects.get(
                setting_key=f'breakdown_{vehicle_type}_per_km',
                is_active=True
            )
            
            settings[vehicle_type] = {
                'base': Decimal(str(base_setting.setting_value)),
                'per_km': Decimal(str(per_km_setting.setting_value))
            }
        except SystemSettings.DoesNotExist:
            # Use defaults
            from core.constants import (
                DEFAULT_BREAKDOWN_SMALL_CAR_BASE,
                DEFAULT_BREAKDOWN_SUV_BASE,
                DEFAULT_BREAKDOWN_VAN_BASE,
                DEFAULT_BREAKDOWN_TRUCK_BASE,
                DEFAULT_BREAKDOWN_SMALL_CAR_PER_KM,
                DEFAULT_BREAKDOWN_SUV_PER_KM,
                DEFAULT_BREAKDOWN_VAN_PER_KM,
                DEFAULT_BREAKDOWN_TRUCK_PER_KM
            )
            
            defaults = {
                'small_car': {'base': DEFAULT_BREAKDOWN_SMALL_CAR_BASE, 'per_km': DEFAULT_BREAKDOWN_SMALL_CAR_PER_KM},
                'suv': {'base': DEFAULT_BREAKDOWN_SUV_BASE, 'per_km': DEFAULT_BREAKDOWN_SUV_PER_KM},
                'van': {'base': DEFAULT_BREAKDOWN_VAN_BASE, 'per_km': DEFAULT_BREAKDOWN_VAN_PER_KM},
                'truck': {'base': DEFAULT_BREAKDOWN_TRUCK_BASE, 'per_km': DEFAULT_BREAKDOWN_TRUCK_PER_KM}
            }
            
            settings[vehicle_type] = {
                'base': Decimal(str(defaults[vehicle_type]['base'])),
                'per_km': Decimal(str(defaults[vehicle_type]['per_km']))
            }
    
    return settings


def calculate_breakdown_cost(vehicle_type, distance_km):
    """Calculate breakdown service cost based on vehicle type and distance."""
    pricing = get_breakdown_pricing_settings()
    
    if vehicle_type not in pricing:
        raise ValueError(f"Invalid vehicle type: {vehicle_type}")
    
    vehicle_pricing = pricing[vehicle_type]
    base_fee = vehicle_pricing['base']
    per_km_rate = vehicle_pricing['per_km']
    
    distance_cost = Decimal(str(distance_km)) * per_km_rate
    total_cost = base_fee + distance_cost
    
    from core.constants import DEFAULT_BREAKDOWN_DEPOSIT
    deposit = Decimal(str(DEFAULT_BREAKDOWN_DEPOSIT))
    balance = total_cost - deposit
    
    return {
        'vehicle_type': vehicle_type,
        'base_fee': base_fee,
        'per_km_rate': per_km_rate,
        'distance_km': Decimal(str(distance_km)),
        'distance_cost': distance_cost,
        'total_cost': total_cost,
        'deposit_required': deposit,
        'balance_due': balance
    }
