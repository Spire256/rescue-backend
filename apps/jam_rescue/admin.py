# ============================================================================
# FILE: apps/jam_rescue/admin.py
# ============================================================================
"""Jam Rescue admin configuration."""
from django.contrib import admin
from .models import JamRescueService


@admin.register(JamRescueService)
class JamRescueServiceAdmin(admin.ModelAdmin):
    """Admin for Jam Rescue services."""
    
    list_display = ['id', 'client', 'status', 'total_fare', 'payment_status', 'created_at']
    list_filter = ['status', 'payment_status', 'payment_method', 'created_at']
    search_fields = ['client__username', 'client__phone_number', 'client_vehicle_plate']
    readonly_fields = ['created_at', 'updated_at', 'verification_code']
    
    fieldsets = (
        ('Participants', {
            'fields': ('client', 'motorcycle_rider', 'car_driver')
        }),
        ('Locations', {
            'fields': ('pickup_lat', 'pickup_lng', 'pickup_address',
                      'dropoff_lat', 'dropoff_lng', 'dropoff_address', 'waypoints')
        }),
        ('Vehicle', {
            'fields': ('client_vehicle_make', 'client_vehicle_model', 'client_vehicle_plate')
        }),
        ('Pricing', {
            'fields': ('base_fee', 'per_km_rate', 'distance_km', 'subtotal',
                      'peak_hour_surcharge', 'night_time_surcharge', 'weather_surcharge',
                      'total_fare', 'rider_earnings', 'driver_earnings', 'platform_commission')
        }),
        ('Payment', {
            'fields': ('payment_method', 'payment_status', 'payment_transaction_id')
        }),
        ('Status', {
            'fields': ('status', 'verification_code', 'special_instructions')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'accepted_at', 'started_at', 'rider_arrived_at',
                      'vehicle_delivered_at', 'completed_at', 'cancelled_at')
        }),
    )
