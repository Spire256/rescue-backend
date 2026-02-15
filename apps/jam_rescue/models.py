# ============================================================================
# FILE: apps/jam_rescue/models.py
# ============================================================================
"""Jam Rescue service models."""
import uuid
from decimal import Decimal
from django.db import models
from django.contrib.auth import get_user_model
from core.constants import (
    STATUS_REQUESTED, STATUS_MATCHED, STATUS_ACCEPTED,
    STATUS_IN_PROGRESS, STATUS_COMPLETED, STATUS_CANCELLED,
    JAM_STATUS_RIDER_ARRIVED, JAM_STATUS_VEHICLE_DELIVERED,
    PAYMENT_METHODS, PAYMENT_STATUSES
)
from core.mixins import TimestampMixin

User = get_user_model()


class JamRescueService(TimestampMixin):
    """Model for Jam Rescue service requests."""
    
    # Status choices
    STATUS_CHOICES = (
        (STATUS_REQUESTED, 'Requested'),
        (STATUS_MATCHED, 'Matched'),
        (STATUS_ACCEPTED, 'Accepted'),
        (STATUS_IN_PROGRESS, 'In Progress'),
        (JAM_STATUS_RIDER_ARRIVED, 'Rider Arrived'),
        (JAM_STATUS_VEHICLE_DELIVERED, 'Vehicle Delivered'),
        (STATUS_COMPLETED, 'Completed'),
        (STATUS_CANCELLED, 'Cancelled'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Participants
    client = models.ForeignKey(User, on_delete=models.CASCADE, related_name='jam_rescue_requests')
    motorcycle_rider = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='jam_rescue_rides'
    )
    car_driver = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='jam_rescue_deliveries'
    )
    
    # Locations
    pickup_lat = models.DecimalField(max_digits=9, decimal_places=6)
    pickup_lng = models.DecimalField(max_digits=9, decimal_places=6)
    pickup_address = models.TextField()
    
    dropoff_lat = models.DecimalField(max_digits=9, decimal_places=6)
    dropoff_lng = models.DecimalField(max_digits=9, decimal_places=6)
    dropoff_address = models.TextField()
    
    waypoints = models.JSONField(default=list, blank=True)
    
    # Distance
    distance_km = models.DecimalField(max_digits=6, decimal_places=2)
    
    # Vehicle Info
    client_vehicle_make = models.CharField(max_length=50)
    client_vehicle_model = models.CharField(max_length=50)
    client_vehicle_plate = models.CharField(max_length=10)
    
    # Status
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_REQUESTED)
    
    # Pricing
    base_fee = models.DecimalField(max_digits=10, decimal_places=2, default=15000)
    per_km_rate = models.DecimalField(max_digits=10, decimal_places=2, default=2500)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
    
    peak_hour_surcharge = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    night_time_surcharge = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    weather_surcharge = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    total_fare = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Payment
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHODS)
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUSES, default='pending')
    payment_transaction_id = models.CharField(max_length=100, blank=True)
    
    # Earnings split
    rider_earnings = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    driver_earnings = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    platform_commission = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    # Additional info
    special_instructions = models.TextField(blank=True)
    verification_code = models.CharField(max_length=6)
    
    # Timing
    rider_eta_minutes = models.IntegerField(null=True, blank=True)
    estimated_duration_minutes = models.IntegerField(null=True, blank=True)
    actual_duration_minutes = models.IntegerField(null=True, blank=True)
    
    # Timestamps
    accepted_at = models.DateTimeField(null=True, blank=True)
    started_at = models.DateTimeField(null=True, blank=True)
    rider_arrived_at = models.DateTimeField(null=True, blank=True)
    vehicle_delivered_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    cancelled_at = models.DateTimeField(null=True, blank=True)
    
    # Cancellation
    cancellation_reason = models.TextField(blank=True)
    cancelled_by = models.CharField(max_length=20, blank=True)
    
    class Meta:
        db_table = 'jam_rescue_services'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Jam Rescue #{str(self.id)[:8]} - {self.status}"
    
    def calculate_earnings_split(self):
        """Calculate earnings split between rider, driver, and platform."""
        # Platform takes 10% commission first
        commission_rate = Decimal('0.10')
        self.platform_commission = self.total_fare * commission_rate
        
        # Remaining 90% split: Rider 60%, Driver 30%
        remaining = self.total_fare - self.platform_commission
        self.rider_earnings = remaining * Decimal('0.60')  # 60% of remaining
        self.driver_earnings = remaining * Decimal('0.30')  # 30% of remaining
        
        self.save()
