# ============================================================================
# FILE: apps/personal_driver/contracts.py
# ============================================================================
"""Contract management utilities for personal drivers."""
from datetime import timedelta
from django.utils import timezone
from .models import PersonalDriverContract


def create_contract(client, driver, contract_data):
    """Create a new driver contract."""
    contract = PersonalDriverContract.objects.create(
        client=client,
        driver=driver,
        **contract_data
    )
    
    contract.contract_number = contract.generate_contract_number()
    contract.calculate_commission()
    
    return contract


def activate_contract(contract):
    """Activate a contract and mark driver unavailable."""
    contract.status = 'active'
    contract.started_at = timezone.now()
    contract.save()
    
    # Mark driver as unavailable
    contract.driver.is_available = False
    contract.driver.save()
    
    return contract


def complete_contract(contract):
    """Complete a contract and make driver available."""
    contract.status = 'completed'
    contract.completed_at = timezone.now()
    contract.save()
    
    # Mark driver as available
    contract.driver.is_available = True
    contract.driver.total_contracts_completed += 1
    contract.driver.save()
    
    return contract


def cancel_contract(contract, cancelled_by, reason):
    """Cancel a contract."""
    contract.status = 'cancelled'
    contract.cancelled_at = timezone.now()
    contract.cancelled_by = cancelled_by
    contract.cancellation_reason = reason
    contract.save()
    
    # Make driver available
    if contract.driver:
        contract.driver.is_available = True
        contract.driver.save()
    
    return contract


def add_overtime(contract, hours, rate):
    """Add overtime hours to contract."""
    from decimal import Decimal
    
    overtime_cost = Decimal(str(hours)) * Decimal(str(rate))
    contract.overtime_hours += Decimal(str(hours))
    contract.overtime_cost += overtime_cost
    contract.save()
    
    return contract


def log_attendance(contract, date, status, notes=''):
    """Log driver attendance for a day."""
    attendance_entry = {
        'date': str(date),
        'status': status,  # 'present', 'absent', 'late', 'half_day'
        'notes': notes,
        'logged_at': str(timezone.now())
    }
    
    contract.attendance_log.append(attendance_entry)
    contract.save()
    
    return contract


def apply_bonus(contract, amount, reason):
    """Apply bonus to driver."""
    from decimal import Decimal
    
    contract.bonus_earned += Decimal(str(amount))
    contract.performance_notes += f"\n[{timezone.now()}] Bonus: UGX {amount} - {reason}"
    contract.save()
    
    return contract


def apply_penalty(contract, amount, reason):
    """Apply penalty to driver."""
    from decimal import Decimal
    
    contract.penalties_applied += Decimal(str(amount))
    contract.performance_notes += f"\n[{timezone.now()}] Penalty: UGX {amount} - {reason}"
    contract.save()
    
    return contract
