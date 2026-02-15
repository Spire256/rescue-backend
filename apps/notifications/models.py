# ============================================================================
# FILE: apps/notifications/models.py
# ============================================================================
"""Notification models."""
import uuid
from django.db import models
from django.contrib.auth import get_user_model
from core.constants import NOTIFICATION_TYPES
from core.mixins import TimestampMixin

User = get_user_model()


class Notification(TimestampMixin):
    """Model for user notifications."""
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    
    title = models.CharField(max_length=200)
    message = models.TextField()
    notification_type = models.CharField(max_length=20, choices=NOTIFICATION_TYPES)
    
    # Related Service
    related_service_type = models.CharField(max_length=20, blank=True)
    related_service_id = models.UUIDField(null=True, blank=True)
    
    # Status
    is_read = models.BooleanField(default=False)
    is_sent_sms = models.BooleanField(default=False)
    is_sent_email = models.BooleanField(default=False)
    is_sent_push = models.BooleanField(default=False)
    
    # Additional Data
    data = models.JSONField(default=dict, blank=True)
    
    read_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        db_table = 'notifications'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.title}"