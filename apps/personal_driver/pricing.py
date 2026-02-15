# ============================================================================
# FILE: apps/personal_driver/pricing.py
# ============================================================================
"""Personal driver pricing logic."""
from decimal import Decimal
from datetime import timedelta


def get_driver_pricing_settings():
    """Get personal driver pricing from database."""
    from apps.settings.models import SystemSettings
    
    settings = {}
    pricing_keys = [
        'driver_daily_rate',
        'driver_weekly_rate',
        'driver_monthly_rate',
        'driver_overtime_rate',
        'driver_monthly_salary'
    ]
    
    for key in pricing_keys:
        try:
            setting = SystemSettings.objects.get(setting_key=key, is_active=True)
            settings[key] = Decimal(str(setting.setting_value))
        except SystemSettings.DoesNotExist:
            from core.constants import (
                DEFAULT_DRIVER_DAILY_RATE,
                DEFAULT_DRIVER_WEEKLY_RATE,
                DEFAULT_DRIVER_MONTHLY_RATE,
                DEFAULT_DRIVER_OVERTIME_RATE,
                DEFAULT_DRIVER_MONTHLY_SALARY
            )
            
            defaults = {
                'driver_daily_rate': DEFAULT_DRIVER_DAILY_RATE,
                'driver_weekly_rate': DEFAULT_DRIVER_WEEKLY_RATE,
                'driver_monthly_rate': DEFAULT_DRIVER_MONTHLY_RATE,
                'driver_overtime_rate': DEFAULT_DRIVER_OVERTIME_RATE,
                'driver_monthly_salary': DEFAULT_DRIVER_MONTHLY_SALARY
            }
            
            settings[key] = Decimal(str(defaults[key]))
    
    return settings


def calculate_driver_contract_cost(duration_type, duration_value):
    """Calculate personal driver contract cost."""
    pricing = get_driver_pricing_settings()
    
    if duration_type == 'daily':
        base_rate = pricing['driver_daily_rate']
        total = base_rate * Decimal(str(duration_value))
    elif duration_type == 'weekly':
        base_rate = pricing['driver_weekly_rate']
        total = base_rate * Decimal(str(duration_value))
    elif duration_type == 'monthly':
        base_rate = pricing['driver_monthly_rate']
        total = base_rate * Decimal(str(duration_value))
    else:
        raise ValueError(f"Invalid duration type: {duration_type}")
    
    # Calculate commission (15%)
    commission_rate = Decimal('0.15')
    commission = total * commission_rate
    
    # Calculate deposit (35%)
    deposit_percentage = Decimal('0.35')
    deposit = total * deposit_percentage
    balance = total - deposit
    
    return {
        'duration_type': duration_type,
        'duration_value': duration_value,
        'base_rate': base_rate,
        'total_contract_value': total,
        'platform_commission': commission,
        'driver_receives': pricing['driver_monthly_salary'] if duration_type == 'monthly' else total - commission,
        'deposit_required': deposit,
        'deposit_percentage': float(deposit_percentage * 100),
        'balance_due': balance,
        'overtime_rate_per_hour': pricing['driver_overtime_rate']
    }
