# ============================================================================
# FILE: apps/personal_driver/admin.py
# ============================================================================
"""Personal driver admin configuration."""
from django.contrib import admin
from .models import PersonalDriverContract


@admin.register(PersonalDriverContract)
class PersonalDriverContractAdmin(admin.ModelAdmin):
    """Admin for personal driver contracts."""
    
    list_display = ['contract_number', 'client', 'driver', 'status', 'start_date', 'end_date', 'created_at']
    list_filter = ['status', 'duration_type', 'created_at']
    search_fields = ['contract_number', 'client__username', 'driver__user__username']
    readonly_fields = ['contract_number', 'created_at', 'updated_at']
    
    fieldsets = (
        ('Contract Info', {
            'fields': ('contract_number', 'status')
        }),
        ('Participants', {
            'fields': ('client', 'driver')
        }),
        ('Vehicle', {
            'fields': ('client_vehicle_type', 'client_vehicle_make', 
                      'client_vehicle_model', 'client_vehicle_plate')
        }),
        ('Contract Terms', {
            'fields': ('duration_type', 'duration_value', 'start_date', 'end_date',
                      'working_hours_per_day', 'working_days_per_week', 'rest_day')
        }),
        ('Pricing', {
            'fields': ('base_rate', 'total_contract_value', 'deposit_amount', 
                      'balance_amount', 'overtime_hours', 'overtime_cost',
                      'driver_monthly_salary', 'platform_commission')
        }),
        ('Performance', {
            'fields': ('attendance_log', 'performance_notes', 'bonus_earned', 'penalties_applied')
        }),
        ('Status', {
            'fields': ('interview_requested', 'interview_date', 'replacement_requested')
        }),
    )