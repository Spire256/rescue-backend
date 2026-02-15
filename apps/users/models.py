# FILE: apps/users/models.py
"""User models for RESCUE platform."""
import uuid
from django.contrib.auth.models import AbstractUser
from django.db import models
from core.constants import USER_TYPES
from core.validators import validate_phone_number
from core.mixins import TimestampMixin
from apps.users.managers import UserManager


class User(AbstractUser, TimestampMixin):
    """Custom user model for RESCUE platform."""
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    username = models.CharField(max_length=150, unique=True)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(
        max_length=15,
        unique=True,
        validators=[validate_phone_number]
    )
    user_type = models.CharField(max_length=20, choices=USER_TYPES)
    profile_photo = models.URLField(blank=True, null=True)
    is_verified = models.BooleanField(default=False)
    firebase_token = models.TextField(blank=True, null=True)
    emergency_contact_name = models.CharField(max_length=100, blank=True)
    emergency_contact_phone = models.CharField(
        max_length=15,
        blank=True,
        validators=[validate_phone_number]
    )
    client_rating = models.DecimalField(
        max_digits=3,
        decimal_places=2,
        default=5.0
    )
    
    # Set the custom manager
    objects = UserManager()
    
    # Required fields for createsuperuser
    REQUIRED_FIELDS = ['email', 'phone_number']
    
    class Meta:
        db_table = 'users'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.username} ({self.get_user_type_display()})"
    
    @property
    def full_name(self):
        """Get user's full name."""
        return f"{self.first_name} {self.last_name}".strip() or self.username