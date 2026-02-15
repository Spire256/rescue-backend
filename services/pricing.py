# ============================================================================
# FILE: services/pricing.py
# ============================================================================
"""Base pricing utilities."""
from decimal import Decimal


def apply_discount(amount, discount_percentage):
    """Apply discount percentage to amount."""
    discount = Decimal(str(amount)) * Decimal(str(discount_percentage))
    return Decimal(str(amount)) - discount


def calculate_commission(amount, commission_rate):
    """Calculate commission amount."""
    return Decimal(str(amount)) * Decimal(str(commission_rate))


def split_earnings(total_amount, splits):
    """
    Split earnings based on percentages.
    
    splits: {'rider': 0.60, 'driver': 0.30, 'platform': 0.10}
    """
    result = {}
    
    total = Decimal(str(total_amount))
    
    for party, percentage in splits.items():
        result[party] = total * Decimal(str(percentage))
    
    return result
