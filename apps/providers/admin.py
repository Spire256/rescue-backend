
# ============================================================================
# FILE: apps/providers/admin.py
# ============================================================================
"""Provider admin configuration."""
from django.contrib import admin
from .models import (
    MotorcycleRiderProfile,
    CarDriverProfile,
    TowOperatorProfile,
    PersonalDriverProfile
)


@admin.register(MotorcycleRiderProfile)
class MotorcycleRiderProfileAdmin(admin.ModelAdmin):
    """Admin for motorcycle rider profiles."""
    
    list_display = ['user', 'motorcycle_plate_number', 'verification_status', 'is_available', 'rating', 'created_at']
    list_filter = ['verification_status', 'is_available', 'license_class']
    search_fields = ['user__username', 'motorcycle_plate_number', 'national_id_number']
    readonly_fields = ['rating', 'total_services_completed', 'created_at', 'updated_at']
    
    fieldsets = (
        ('User', {'fields': ('user',)}),
        ('Personal Info', {'fields': ('national_id_number', 'national_id_photo')}),
        ('License', {'fields': ('license_number', 'license_class', 'license_expiry_date', 'license_photo')}),
        ('Motorcycle', {'fields': ('motorcycle_make', 'motorcycle_model', 'motorcycle_year', 
                                    'motorcycle_plate_number', 'motorcycle_registration_doc',
                                    'motorcycle_insurance_doc', 'motorcycle_photo')}),
        ('Status', {'fields': ('is_available', 'location_lat', 'location_lng', 'last_location_update')}),
        ('Verification', {'fields': ('verification_status', 'rejection_reason')}),
        ('Performance', {'fields': ('rating', 'total_services_completed')}),
    )


@admin.register(CarDriverProfile)
class CarDriverProfileAdmin(admin.ModelAdmin):
    """Admin for car driver profiles."""
    
    list_display = ['user', 'license_class', 'verification_status', 'is_available', 'rating', 'created_at']
    list_filter = ['verification_status', 'is_available', 'can_also_ride']
    search_fields = ['user__username', 'national_id_number']
    readonly_fields = ['rating', 'total_services_completed', 'created_at', 'updated_at']


@admin.register(TowOperatorProfile)
class TowOperatorProfileAdmin(admin.ModelAdmin):
    """Admin for tow operator profiles."""
    
    list_display = ['company_name', 'truck_plate_number', 'verification_status', 'is_available', 'rating', 'created_at']
    list_filter = ['verification_status', 'is_available', 'truck_type', 'max_vehicle_capacity']
    search_fields = ['company_name', 'truck_plate_number', 'company_registration_number']
    readonly_fields = ['rating', 'total_services_completed', 'created_at', 'updated_at']


@admin.register(PersonalDriverProfile)
class PersonalDriverProfileAdmin(admin.ModelAdmin):
    """Admin for personal driver profiles."""
    
    list_display = ['user', 'years_of_experience', 'verification_status', 'is_available', 'rating', 'created_at']
    list_filter = ['verification_status', 'is_available', 'age']
    search_fields = ['user__username', 'national_id_number']
    readonly_fields = ['rating', 'total_contracts_completed', 'bonuses_earned', 'created_at', 'updated_at']
