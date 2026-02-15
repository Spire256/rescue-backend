# ============================================================================
# FILE: apps/personal_driver/models.py
# ============================================================================
"""Personal driver service models."""
import uuid
from decimal import Decimal
from django.db import models
from django.contrib.auth import get_user_model
from core.constants import (
    STATUS_REQUESTED, STATUS_ACCEPTED, STATUS_COMPLETED,
    STATUS_CANCELLED, DURATION_TYPES, PAYMENT_METHODS
)
from core.mixins import TimestampMixin

User = get_user_model()


class PersonalDriverContract(TimestampMixin):
    """Model for personal driver contracts."""
    
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('interview_scheduled', 'Interview Scheduled'),
        ('active', 'Active'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
        ('suspended', 'Suspended'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    contract_number = models.CharField(max_length=20, unique=True)
    
    # Participants
    client = models.ForeignKey(User, on_delete=models.CASCADE, related_name='driver_contracts')
    driver = models.ForeignKey(
        'providers.PersonalDriverProfile',
        on_delete=models.SET_NULL,
        null=True,
        related_name='contracts'
    )
    
    # Vehicle Details
    client_vehicle_type = models.CharField(max_length=50)
    client_vehicle_make = models.CharField(max_length=50)
    client_vehicle_model = models.CharField(max_length=50)
    client_vehicle_plate = models.CharField(max_length=10)
    
    # Contract Terms
    duration_type = models.CharField(max_length=10, choices=DURATION_TYPES)
    duration_value = models.IntegerField()  # Number of days/weeks/months
    start_date = models.DateField()
    end_date = models.DateField()
    
    working_hours_per_day = models.IntegerField(default=8)
    working_days_per_week = models.IntegerField(default=6)
    rest_day = models.CharField(max_length=10)  # Day of week
    
    # Pricing
    base_rate = models.DecimalField(max_digits=10, decimal_places=2)
    total_contract_value = models.DecimalField(max_digits=10, decimal_places=2)
    
    deposit_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=35.0)
    deposit_amount = models.DecimalField(max_digits=10, decimal_places=2)
    deposit_paid = models.BooleanField(default=False)
    deposit_payment_date = models.DateField(null=True, blank=True)
    deposit_payment_method = models.CharField(max_length=20, choices=PAYMENT_METHODS, blank=True)
    
    balance_amount = models.DecimalField(max_digits=10, decimal_places=2)
    balance_payment_schedule = models.CharField(max_length=10)  # 'weekly' or 'monthly'
    payments_made = models.JSONField(default=list)  # Array of payment records
    
    # Overtime
    overtime_hours = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    overtime_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    # Driver Compensation
    driver_monthly_salary = models.DecimalField(max_digits=10, decimal_places=2, default=800000)
    platform_commission = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    # Status & Performance
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    interview_requested = models.BooleanField(default=False)
    interview_date = models.DateTimeField(null=True, blank=True)
    interview_notes = models.TextField(blank=True)
    
    replacement_requested = models.BooleanField(default=False)
    replacement_reason = models.TextField(blank=True)
    
    attendance_log = models.JSONField(default=list)
    performance_notes = models.TextField(blank=True)
    
    bonus_earned = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    penalties_applied = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    # Contract Documents
    contract_document_url = models.URLField(blank=True)
    client_signature = models.TextField(blank=True)  # Digital signature data
    driver_signature = models.TextField(blank=True)
    
    # Timestamps
    signed_at = models.DateTimeField(null=True, blank=True)
    started_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    cancelled_at = models.DateTimeField(null=True, blank=True)
    cancellation_reason = models.TextField(blank=True)
    cancelled_by = models.CharField(max_length=20, blank=True)
    
    class Meta:
        db_table = 'personal_driver_contracts'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Contract {self.contract_number} - {self.client.username}"
    
    def calculate_commission(self):
        """Calculate platform commission (15%)."""
        commission_rate = Decimal('0.15')
        self.platform_commission = self.total_contract_value * commission_rate
        self.save()
    
    def generate_contract_number(self):
        """Generate unique contract number."""
        from datetime import datetime
        timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
        return f'PDC{timestamp}'