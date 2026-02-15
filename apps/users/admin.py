# ============================================================================
# FILE: apps/users/admin.py
# ============================================================================
"""User admin configuration."""
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """Admin configuration for User model."""
    
    list_display = ['username', 'email', 'phone_number', 'user_type', 'is_verified', 'created_at']
    list_filter = ['user_type', 'is_verified', 'is_active', 'created_at']
    search_fields = ['username', 'email', 'phone_number', 'first_name', 'last_name']
    ordering = ['-created_at']
    
    fieldsets = BaseUserAdmin.fieldsets + (
        ('RESCUE Info', {
            'fields': ('phone_number', 'user_type', 'profile_photo', 'is_verified',
                      'firebase_token', 'emergency_contact_name', 'emergency_contact_phone',
                      'client_rating')
        }),
    )
    
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('RESCUE Info', {
            'fields': ('phone_number', 'user_type', 'email')
        }),
    )

