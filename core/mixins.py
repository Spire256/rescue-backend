
"""Model and view mixins for RESCUE platform."""
from django.db import models
from django.utils import timezone


class TimestampMixin(models.Model):
    """Add created_at and updated_at fields to models."""
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        abstract = True


class SoftDeleteMixin(models.Model):
    """Add soft delete functionality to models."""
    is_deleted = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        abstract = True
    
    def soft_delete(self):
        """Mark record as deleted."""
        self.is_deleted = True
        self.deleted_at = timezone.now()
        self.save()
    
    def restore(self):
        """Restore soft-deleted record."""
        self.is_deleted = False
        self.deleted_at = None
        self.save()


class LocationMixin(models.Model):
    """Add location fields to models."""
    location_lat = models.DecimalField(
        max_digits=9, 
        decimal_places=6,
        null=True,
        blank=True
    )
    location_lng = models.DecimalField(
        max_digits=9, 
        decimal_places=6,
        null=True,
        blank=True
    )
    location_address = models.TextField(blank=True)
    
    class Meta:
        abstract = True
    
    @property
    def coordinates(self):
        """Return coordinates as tuple."""
        if self.location_lat and self.location_lng:
            return (float(self.location_lat), float(self.location_lng))
        return None
