# ============================================================================
# FILE: services/verification.py
# ============================================================================
"""Document verification services."""
import re
from datetime import date


def verify_national_id(id_number):
    """Verify Uganda National ID format."""
    # Format: CM12345678901234 (2 letters + 14 digits)
    pattern = r'^[A-Z]{2}\d{14}'
    
    if not re.match(pattern, id_number.upper()):
        return False, "Invalid National ID format"
    
    return True, "Valid format"


def verify_license_plate(plate_number):
    """Verify Uganda license plate format."""
    # Format: UAB 123C
    pattern = r'^U[A-Z]{2}\s?\d{3}[A-Z]'
    
    if not re.match(pattern, plate_number.upper()):
        return False, "Invalid license plate format"
    
    return True, "Valid format"


def verify_license_expiry(expiry_date):
    """Check if license is not expired."""
    if expiry_date < date.today():
        return False, "License has expired"
    
    # Check if expiring soon (within 30 days)
    days_to_expiry = (expiry_date - date.today()).days
    if days_to_expiry < 30:
        return True, f"License expiring in {days_to_expiry} days"
    
    return True, "License valid"


def verify_age_requirement(age, min_age=25, max_age=60):
    """Verify age meets requirements."""
    if age < min_age:
        return False, f"Minimum age requirement: {min_age}"
    
    if age > max_age:
        return False, f"Maximum age limit: {max_age}"
    
    return True, "Age requirement met"
