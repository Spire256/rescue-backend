# ============================================================================
# FILE: apps/personal_driver/matching.py
# ============================================================================
"""Driver-client matching logic."""
from apps.providers.models import PersonalDriverProfile


def find_available_drivers(license_class_required=None, experience_years=None, limit=3):
    """Find available personal drivers matching criteria."""
    
    drivers = PersonalDriverProfile.objects.filter(
        is_available=True,
        verification_status='approved'
    ).select_related('user')
    
    # Filter by license class if specified
    if license_class_required:
        drivers = drivers.filter(license_classes__contains=[license_class_required])
    
    # Filter by experience if specified
    if experience_years:
        drivers = drivers.filter(years_of_experience__gte=experience_years)
    
    # Order by rating (descending) then experience (descending)
    drivers = drivers.order_by('-rating', '-years_of_experience')
    
    return drivers[:limit]


def assign_driver_to_contract(contract, driver):
    """Assign driver to a contract."""
    contract.driver = driver
    contract.status = 'pending'  # Waiting for interview/confirmation
    contract.save()
    
    # Don't mark driver unavailable yet - only after contract starts
    return contract