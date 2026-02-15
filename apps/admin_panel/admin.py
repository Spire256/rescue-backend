# ============================================================================
# FILE: apps/admin_panel/admin.py
# ============================================================================
"""Admin panel admin configuration."""
from django.contrib import admin
from .models import AdminProfile


@admin.register(AdminProfile)
class AdminProfileAdmin(admin.ModelAdmin):
    """Admin for admin profiles."""
    
    list_display = ['user', 'admin_level', 'department', 'employee_id', 'created_at']
    list_filter = ['admin_level', 'department']
    search_fields = ['user__username', 'employee_id']
