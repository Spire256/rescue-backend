# ============================================================================
# FILE: apps/settings/models.py
# ============================================================================
"""System settings models."""
import uuid
from django.db import models
from django.contrib.auth import get_user_model
from core.mixins import TimestampMixin

User = get_user_model()


class SystemSettings(TimestampMixin):
    """Model for system-wide settings."""
    
    CATEGORY_CHOICES = (
        ('pricing', 'Pricing'),
        ('commission', 'Commission'),
        ('surcharge', 'Surcharge'),
        ('operational', 'Operational'),
        ('time_range', 'Time Range'),
    )
    
    DATA_TYPE_CHOICES = (
        ('decimal', 'Decimal'),
        ('integer', 'Integer'),
        ('percentage', 'Percentage'),
        ('time_range', 'Time Range'),
        ('json', 'JSON'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    setting_key = models.CharField(max_length=100, unique=True, db_index=True)
    setting_value = models.JSONField()
    setting_category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    setting_data_type = models.CharField(max_length=20, choices=DATA_TYPE_CHOICES)
    
    description = models.TextField()
    display_name = models.CharField(max_length=200)
    
    is_active = models.BooleanField(default=True)
    updated_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    
    class Meta:
        db_table = 'system_settings'
        ordering = ['setting_category', 'setting_key']
    
    def __str__(self):
        return f"{self.display_name}: {self.setting_value}"


class SettingChangeLog(TimestampMixin):
    """Audit log for setting changes."""
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    setting_key = models.CharField(max_length=100)
    old_value = models.JSONField()
    new_value = models.JSONField()
    changed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    change_reason = models.TextField(blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    
    class Meta:
        db_table = 'setting_change_logs'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.setting_key} changed by {self.changed_by}"