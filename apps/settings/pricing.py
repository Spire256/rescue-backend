# ============================================================================
# FILE: apps/settings/pricing.py
# ============================================================================
"""Pricing configuration utilities."""
from decimal import Decimal
from .models import SystemSettings


def get_all_pricing_settings():
    """Get all pricing-related settings."""
    return SystemSettings.objects.filter(
        setting_category='pricing',
        is_active=True
    )


def get_commission_settings():
    """Get all commission-related settings."""
    return SystemSettings.objects.filter(
        setting_category='commission',
        is_active=True
    )


def get_surcharge_settings():
    """Get all surcharge-related settings."""
    return SystemSettings.objects.filter(
        setting_category='surcharge',
        is_active=True
    )


def calculate_total_price(base_amount, surcharges_dict):
    """
    Calculate total price with surcharges.
    
    surcharges_dict: {'peak_hour': 0.20, 'night': 0.30}
    """
    total = Decimal(str(base_amount))
    
    for surcharge_name, surcharge_rate in surcharges_dict.items():
        surcharge_amount = total * Decimal(str(surcharge_rate))
        total += surcharge_amount
    
    return total


def preview_pricing_impact(setting_key, new_value, sample_scenarios):
    """
    Preview the impact of a pricing change on sample scenarios.
    
    sample_scenarios: list of dicts with scenario details
    Returns: list of before/after comparisons
    """
    results = []
    
    # Get current value
    try:
        setting = SystemSettings.objects.get(setting_key=setting_key)
        current_value = setting.setting_value
    except SystemSettings.DoesNotExist:
        return []
    
    for scenario in sample_scenarios:
        # Calculate with current value
        # Calculate with new value
        # Compare
        
        result = {
            'scenario': scenario.get('description', ''),
            'current_price': 0,  # Calculate based on current
            'new_price': 0,      # Calculate based on new
            'difference': 0,
            'percentage_change': 0
        }
        
        results.append(result)
    
    return results