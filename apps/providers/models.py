# ============================================================================
# FILE: apps/providers/models.py (COMPLETE VERSION)
# ============================================================================
"""Provider models for RESCUE platform."""
import uuid
from django.db import models
from django.contrib.auth import get_user_model
from core.constants import (
    LICENSE_CLASSES, VERIFICATION_STATUSES, VEHICLE_TYPES
)
from core.validators import validate_license_plate, validate_national_id
from core.mixins import TimestampMixin, LocationMixin

User = get_user_model()


class MotorcycleRiderProfile(TimestampMixin, LocationMixin):
    """Profile for motorcycle riders."""
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='motorcycle_rider_profile')
    
    # Personal Documents
    national_id_number = models.CharField(max_length=20, validators=[validate_national_id])
    national_id_photo = models.URLField()
    
    # License
    license_number = models.CharField(max_length=20)
    license_class = models.CharField(max_length=5, choices=LICENSE_CLASSES)
    license_expiry_date = models.DateField()
    license_photo = models.URLField()
    
    # Motorcycle Details
    motorcycle_make = models.CharField(max_length=50)
    motorcycle_model = models.CharField(max_length=50)
    motorcycle_year = models.IntegerField()
    motorcycle_plate_number = models.CharField(
        max_length=10,
        validators=[validate_license_plate]
    )
    motorcycle_registration_doc = models.URLField()
    motorcycle_insurance_doc = models.URLField()
    motorcycle_photo = models.URLField()
    
    # Status
    is_available = models.BooleanField(default=False)
    last_location_update = models.DateTimeField(null=True, blank=True)
    
    # Verification
    verification_status = models.CharField(
        max_length=10,
        choices=VERIFICATION_STATUSES,
        default='pending'
    )
    rejection_reason = models.TextField(blank=True)
    
    # Performance
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=5.0)
    total_services_completed = models.IntegerField(default=0)
    
    class Meta:
        db_table = 'motorcycle_rider_profiles'
    
    def __str__(self):
        return f"{self.user.username} - Motorcycle Rider"


class CarDriverProfile(TimestampMixin, LocationMixin):
    """Profile for car drivers in Jam Rescue service."""
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='car_driver_profile')
    
    # Personal Documents
    national_id_number = models.CharField(max_length=20, validators=[validate_national_id])
    national_id_photo = models.URLField()
    
    # License
    license_number = models.CharField(max_length=20)
    license_class = models.CharField(max_length=5, choices=LICENSE_CLASSES)
    license_expiry_date = models.DateField()
    license_photo = models.URLField()
    
    # Status
    is_available = models.BooleanField(default=False)
    last_location_update = models.DateTimeField(null=True, blank=True)
    
    # Dual Role
    can_also_ride = models.BooleanField(default=False)
    
    # Verification
    verification_status = models.CharField(
        max_length=10,
        choices=VERIFICATION_STATUSES,
        default='pending'
    )
    rejection_reason = models.TextField(blank=True)
    
    # Performance
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=5.0)
    total_services_completed = models.IntegerField(default=0)
    
    class Meta:
        db_table = 'car_driver_profiles'
    
    def __str__(self):
        return f"{self.user.username} - Car Driver"


class TowOperatorProfile(TimestampMixin, LocationMixin):
    """Profile for tow truck operators."""
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='tow_operator_profile')
    
    # Company Details
    company_name = models.CharField(max_length=200)
    company_registration_number = models.CharField(max_length=50)
    business_license_doc = models.URLField()
    company_address = models.TextField()
    
    # Driver Details
    driver_national_id = models.URLField()
    driver_license_number = models.CharField(max_length=20)
    driver_license_class = models.CharField(max_length=5, choices=LICENSE_CLASSES)
    driver_license_photo = models.URLField()
    
    # Truck Details
    truck_type = models.CharField(
        max_length=20,
        choices=[('tow_truck', 'Tow Truck'), ('flatbed', 'Flatbed'), ('both', 'Both')]
    )
    truck_plate_number = models.CharField(
        max_length=10,
        validators=[validate_license_plate]
    )
    truck_registration_doc = models.URLField()
    truck_insurance_doc = models.URLField()
    truck_photo = models.URLField()
    max_vehicle_capacity = models.CharField(max_length=20, choices=VEHICLE_TYPES)
    
    # Status
    is_available = models.BooleanField(default=False)
    last_location_update = models.DateTimeField(null=True, blank=True)
    
    # Verification
    verification_status = models.CharField(
        max_length=10,
        choices=VERIFICATION_STATUSES,
        default='pending'
    )
    rejection_reason = models.TextField(blank=True)
    
    # Performance
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=5.0)
    total_services_completed = models.IntegerField(default=0)
    
    class Meta:
        db_table = 'tow_operator_profiles'
    
    def __str__(self):
        return f"{self.company_name} - Tow Operator"


class PersonalDriverProfile(TimestampMixin):
    """Profile for personal drivers."""
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='personal_driver_profile')
    
    # Personal Documents
    national_id_number = models.CharField(max_length=20, validators=[validate_national_id])
    national_id_photo = models.URLField()
    
    # License
    license_number = models.CharField(max_length=20)
    license_classes = models.JSONField(default=list)  # Array of license classes
    license_expiry_date = models.DateField()
    license_photo = models.URLField()
    
    # Background Check Documents
    proof_of_residence_doc = models.URLField()
    criminal_record_clearance_doc = models.URLField()
    reference_letter_1 = models.URLField()
    reference_letter_2 = models.URLField()
    medical_fitness_certificate = models.URLField()
    
    # Experience
    years_of_experience = models.IntegerField()
    age = models.IntegerField()
    specializations = models.JSONField(default=list)
    languages_spoken = models.JSONField(default=list)
    
    # Status
    is_available = models.BooleanField(default=True)
    
    # Verification
    verification_status = models.CharField(
        max_length=10,
        choices=VERIFICATION_STATUSES,
        default='pending'
    )
    rejection_reason = models.TextField(blank=True)
    
    # Performance
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=5.0)
    total_contracts_completed = models.IntegerField(default=0)
    
    # Compensation
    monthly_salary = models.DecimalField(max_digits=10, decimal_places=2, default=800000)
    bonuses_earned = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    class Meta:
        db_table = 'personal_driver_profiles'
    
    def __str__(self):
        return f"{self.user.username} - Personal Driver"