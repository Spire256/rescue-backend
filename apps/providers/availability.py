# ============================================================================
# FILE: apps/providers/availability.py
# ============================================================================
"""Provider availability management."""
from django.db.models import Q
from datetime import timedelta
from django.utils import timezone


def get_available_riders(radius_km=5, location=None):
    """Get available motorcycle riders within radius."""
    from .models import MotorcycleRiderProfile
    
    riders = MotorcycleRiderProfile.objects.filter(
        is_available=True,
        verification_status='approved'
    )
    
    # Filter by location if provided
    if location:
        # Simple distance filter (in production, use PostGIS distance queries)
        lat, lng = location
        riders = riders.filter(
            location_lat__isnull=False,
            location_lng__isnull=False
        )
    
    return riders


def get_available_car_drivers(radius_km=5, location=None):
    """Get available car drivers within radius."""
    from .models import CarDriverProfile
    
    drivers = CarDriverProfile.objects.filter(
        is_available=True,
        verification_status='approved'
    )
    
    if location:
        lat, lng = location
        drivers = drivers.filter(
            location_lat__isnull=False,
            location_lng__isnull=False
        )
    
    return drivers


def get_available_tow_operators(vehicle_type, radius_km=15, location=None):
    """Get available tow operators for vehicle type."""
    from .models import TowOperatorProfile
    
    operators = TowOperatorProfile.objects.filter(
        is_available=True,
        verification_status='approved',
        max_vehicle_capacity=vehicle_type
    )
    
    if location:
        lat, lng = location
        operators = operators.filter(
            location_lat__isnull=False,
            location_lng__isnull=False
        )
    
    return operators


def mark_provider_busy(provider):
    """Mark provider as busy (not available)."""
    provider.is_available = False
    provider.save()


def mark_provider_available(provider):
    """Mark provider as available."""
    provider.is_available = True
    provider.save()
