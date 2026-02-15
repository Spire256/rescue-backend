# ============================================================================
# FILE: apps/inspection/admin.py
# ============================================================================
"""Inspection admin configuration."""
from django.contrib import admin
from .models import VehicleInspectionChecklist


@admin.register(VehicleInspectionChecklist)
class VehicleInspectionChecklistAdmin(admin.ModelAdmin):
    """Admin for vehicle inspection checklists."""
    
    list_display = ['service_type', 'service_id', 'inspection_time', 'damage_noted', 'inspector', 'created_at']
    list_filter = ['service_type', 'inspection_time', 'damage_noted', 'created_at']
    search_fields = ['service_id', 'inspector__username']
    readonly_fields = ['created_at']
