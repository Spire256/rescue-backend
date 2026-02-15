# ============================================================================
# FILE: apps/admin_panel/models.py
# ============================================================================
"""Admin panel models."""
import uuid
from django.db import models
from django.contrib.auth import get_user_model
from core.constants import ADMIN_LEVELS
from core.mixins import TimestampMixin

User = get_user_model()


class AdminProfile(TimestampMixin):
    """Profile for admin users."""
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='adminprofile')
    
    admin_level = models.CharField(max_length=20, choices=ADMIN_LEVELS)
    permissions = models.JSONField(default=dict)
    department = models.CharField(max_length=100, blank=True)
    employee_id = models.CharField(max_length=50, unique=True)
    
    class Meta:
        db_table = 'admin_profiles'
    
    def __str__(self):
        return f"{self.user.username} - {self.get_admin_level_display()}"