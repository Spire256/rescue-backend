# ============================================================================
# FILE: apps/settings/admin.py
# ============================================================================
"""Settings admin configuration."""
from django.contrib import admin
from .models import SystemSettings, SettingChangeLog


@admin.register(SystemSettings)
class SystemSettingsAdmin(admin.ModelAdmin):
    """Admin for system settings."""
    
    list_display = ['display_name', 'setting_key', 'setting_value', 'setting_category', 'is_active', 'updated_at']
    list_filter = ['setting_category', 'setting_data_type', 'is_active']
    search_fields = ['setting_key', 'display_name', 'description']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(SettingChangeLog)
class SettingChangeLogAdmin(admin.ModelAdmin):
    """Admin for setting change logs."""
    
    list_display = ['setting_key', 'changed_by', 'created_at']
    list_filter = ['created_at']
    search_fields = ['setting_key', 'changed_by__username']
    readonly_fields = ['created_at']