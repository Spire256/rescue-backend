# ============================================================================
# FILE: apps/providers/verification.py
# ============================================================================
"""Provider document verification logic."""
from django.core.exceptions import ValidationError
from datetime import date


def verify_license_expiry(expiry_date):
    """Check if license is not expired."""
    if expiry_date < date.today():
        raise ValidationError("License has expired")
    return True


def verify_motorcycle_rider_documents(profile):
    """Verify all motorcycle rider documents."""
    errors = []
    
    # Check license expiry
    try:
        verify_license_expiry(profile.license_expiry_date)
    except ValidationError as e:
        errors.append(str(e))
    
    # Check required documents
    required_docs = [
        'national_id_photo',
        'license_photo',
        'motorcycle_registration_doc',
        'motorcycle_insurance_doc',
        'motorcycle_photo'
    ]
    
    for doc in required_docs:
        if not getattr(profile, doc):
            errors.append(f"{doc.replace('_', ' ').title()} is required")
    
    return errors


def verify_tow_operator_documents(profile):
    """Verify all tow operator documents."""
    errors = []
    
    required_docs = [
        'business_license_doc',
        'driver_national_id',
        'driver_license_photo',
        'truck_registration_doc',
        'truck_insurance_doc',
        'truck_photo'
    ]
    
    for doc in required_docs:
        if not getattr(profile, doc):
            errors.append(f"{doc.replace('_', ' ').title()} is required")
    
    return errors


def verify_personal_driver_documents(profile):
    """Verify all personal driver documents."""
    errors = []
    
    # Age verification
    if profile.age < 25 or profile.age > 60:
        errors.append("Driver must be between 25 and 60 years old")
    
    # Experience verification
    if profile.years_of_experience < 3:
        errors.append("Driver must have at least 3 years of experience")
    
    required_docs = [
        'national_id_photo',
        'license_photo',
        'proof_of_residence_doc',
        'criminal_record_clearance_doc',
        'reference_letter_1',
        'reference_letter_2',
        'medical_fitness_certificate'
    ]
    
    for doc in required_docs:
        if not getattr(profile, doc):
            errors.append(f"{doc.replace('_', ' ').title()} is required")
    
    return errors
