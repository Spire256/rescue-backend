# ============================================================================
# FILE: apps/breakdown/admin.py
# ============================================================================
"""Breakdown service admin configuration."""
from django.contrib import admin
from .models import BreakdownService


@admin.register(BreakdownService)
class BreakdownServiceAdmin(admin.ModelAdmin):
    """Admin for breakdown services."""
    
    list_display = ['id', 'client', 'vehicle_type', 'status', 'total_cost', 'created_at']
    list_filter = ['status', 'vehicle_type', 'recovery_method', 'is_emergency', 'created_at']
    search_fields = ['client__username', 'vehicle_plate_number', 'breakdown_reason']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Participants', {
            'fields': ('client', 'tow_operator')
        }),
        ('Vehicle', {
            'fields': ('vehicle_type', 'vehicle_make', 'vehicle_model', 'vehicle_plate_number')
        }),
        ('Breakdown Details', {
            'fields': ('breakdown_reason', 'recovery_method', 'is_emergency')
        }),
        ('Locations', {
            'fields': ('breakdown_location_lat', 'breakdown_location_lng', 'breakdown_address',
                      'destination_lat', 'destination_lng', 'destination_address', 'distance_km')
        }),
        ('Pricing', {
            'fields': ('base_fee', 'per_km_rate', 'total_cost', 
                      'deposit_amount', 'balance_amount',
                      'operator_earnings', 'platform_commission')
        }),
        ('Payment', {
            'fields': ('deposit_paid', 'deposit_payment_method', 'deposit_transaction_id',
                      'balance_paid', 'balance_payment_method', 'balance_transaction_id')
        }),
        ('Documentation', {
            'fields': ('vehicle_condition_photos_before', 'vehicle_condition_photos_after')
        }),
        ('Status & Timing', {
            'fields': ('status', 'created_at', 'accepted_at', 'arrived_at', 
                      'delivered_at', 'completed_at', 'cancelled_at')
        }),
    )
