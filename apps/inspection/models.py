# ============================================================================
# FILE: apps/inspection/models.py
# ============================================================================
"""Vehicle inspection models."""
import uuid
from django.db import models
from django.contrib.auth import get_user_model
from core.mixins import TimestampMixin

User = get_user_model()


class VehicleInspectionChecklist(TimestampMixin):
    """Model for vehicle inspection checklists."""
    
    INSPECTION_TIME_CHOICES = (
        ('before_service', 'Before Service'),
        ('after_service', 'After Service'),
    )
    
    SERVICE_TYPE_CHOICES = (
        ('jam_rescue', 'Jam Rescue'),
        ('breakdown', 'Breakdown'),
        ('personal_driver', 'Personal Driver'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Service Reference
    service_type = models.CharField(max_length=20, choices=SERVICE_TYPE_CHOICES)
    service_id = models.UUIDField()
    inspection_time = models.CharField(max_length=20, choices=INSPECTION_TIME_CHOICES)
    
    # Condition Details
    exterior_condition = models.TextField()
    interior_condition = models.TextField()
    fuel_level_percentage = models.IntegerField()
    mileage_reading = models.IntegerField()
    
    # Photos
    photos = models.JSONField(default=list)  # Array of photo URLs
    
    # Damage
    damage_noted = models.BooleanField(default=False)
    damage_description = models.TextField(blank=True)
    
    # Inspector
    inspector = models.ForeignKey(User, on_delete=models.CASCADE, related_name='inspections_done')
    
    # Signatures
    client_signature = models.TextField(blank=True)  # Digital signature data
    inspector_signature = models.TextField(blank=True)
    
    class Meta:
        db_table = 'vehicle_inspection_checklists'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Inspection {self.service_type} - {self.inspection_time}"
