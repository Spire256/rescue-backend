# ============================================================================
# FILE: apps/breakdown/models.py (UPDATED - FIX db_table)
# ============================================================================
"""Breakdown/Towing service models."""
import uuid
from decimal import Decimal
from django.db import models
from django.contrib.auth import get_user_model
from core.constants import (
    STATUS_REQUESTED, STATUS_MATCHED, STATUS_ACCEPTED,
    BREAKDOWN_STATUS_EN_ROUTE, BREAKDOWN_STATUS_ARRIVED,
    BREAKDOWN_STATUS_LOADING, BREAKDOWN_STATUS_IN_TRANSIT,
    BREAKDOWN_STATUS_DELIVERED, STATUS_COMPLETED, STATUS_CANCELLED,
    VEHICLE_TYPES, RECOVERY_METHODS, PAYMENT_METHODS, PAYMENT_STATUSES
)
from core.mixins import TimestampMixin

User = get_user_model()


class BreakdownService(TimestampMixin):
    """Model for breakdown/towing service requests."""
    
    STATUS_CHOICES = (
        (STATUS_REQUESTED, 'Requested'),
        (STATUS_MATCHED, 'Matched'),
        (STATUS_ACCEPTED, 'Accepted'),
        (BREAKDOWN_STATUS_EN_ROUTE, 'En Route'),
        (BREAKDOWN_STATUS_ARRIVED, 'Arrived'),
        (BREAKDOWN_STATUS_LOADING, 'Loading Vehicle'),
        (BREAKDOWN_STATUS_IN_TRANSIT, 'In Transit'),
        (BREAKDOWN_STATUS_DELIVERED, 'Delivered'),
        (STATUS_COMPLETED, 'Completed'),
        (STATUS_CANCELLED, 'Cancelled'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Participants
    client = models.ForeignKey(User, on_delete=models.CASCADE, related_name='breakdown_requests')
    tow_operator = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='breakdown_services'
    )
    
    # Breakdown Details
    breakdown_reason = models.TextField()
    vehicle_type = models.CharField(max_length=20, choices=VEHICLE_TYPES)
    vehicle_make = models.CharField(max_length=50)
    vehicle_model = models.CharField(max_length=50)
    vehicle_plate_number = models.CharField(max_length=10)
    
    # Locations
    breakdown_location_lat = models.DecimalField(max_digits=9, decimal_places=6)
    breakdown_location_lng = models.DecimalField(max_digits=9, decimal_places=6)
    breakdown_address = models.TextField()
    
    destination_lat = models.DecimalField(max_digits=9, decimal_places=6)
    destination_lng = models.DecimalField(max_digits=9, decimal_places=6)
    destination_address = models.TextField()
    
    distance_km = models.DecimalField(max_digits=6, decimal_places=2)
    
    # Service Details
    recovery_method = models.CharField(max_length=20, choices=RECOVERY_METHODS)
    is_emergency = models.BooleanField(default=False)
    
    # Documentation
    vehicle_condition_photos_before = models.JSONField(default=list)
    vehicle_condition_photos_after = models.JSONField(default=list)
    
    # Status
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_REQUESTED)
    
    # Pricing
    base_fee = models.DecimalField(max_digits=10, decimal_places=2)
    per_km_rate = models.DecimalField(max_digits=10, decimal_places=2)
    total_cost = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Payment
    deposit_amount = models.DecimalField(max_digits=10, decimal_places=2, default=30000)
    deposit_paid = models.BooleanField(default=False)
    deposit_payment_method = models.CharField(max_length=20, choices=PAYMENT_METHODS, blank=True)
    deposit_transaction_id = models.CharField(max_length=100, blank=True)
    
    balance_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    balance_paid = models.BooleanField(default=False)
    balance_payment_method = models.CharField(max_length=20, choices=PAYMENT_METHODS, blank=True)
    balance_transaction_id = models.CharField(max_length=100, blank=True)
    
    # Earnings
    operator_earnings = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    platform_commission = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    # Timing
    tow_truck_eta_minutes = models.IntegerField(null=True, blank=True)
    
    # Timestamps
    accepted_at = models.DateTimeField(null=True, blank=True)
    arrived_at = models.DateTimeField(null=True, blank=True)
    delivered_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    cancelled_at = models.DateTimeField(null=True, blank=True)
    
    # Cancellation
    cancellation_reason = models.TextField(blank=True)
    cancelled_by = models.CharField(max_length=20, blank=True)
    
    class Meta:
        db_table = 'breakdown_services'  # FIXED: Changed from 'personal_driver_contracts'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Breakdown #{str(self.id)[:8]} - {self.vehicle_type} - {self.status}"
    
    def calculate_earnings_split(self):
        """Calculate earnings split (operator 85%, platform 15%)."""
        commission_rate = Decimal('0.15')
        self.platform_commission = self.total_cost * commission_rate
        self.operator_earnings = self.total_cost - self.platform_commission
        self.save()

