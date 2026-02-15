# ============================================================================
# FILE: apps/jam_rescue/tracking.py
# ============================================================================
"""Real-time tracking utilities for Jam Rescue."""
from apps.tracking.services import broadcast_location_update, broadcast_status_update


def update_rider_location(service_id, latitude, longitude):
    """Update and broadcast rider location."""
    broadcast_location_update(
        service_id,
        latitude,
        longitude,
        'motorcycle_rider'
    )


def update_driver_location(service_id, latitude, longitude):
    """Update and broadcast car driver location."""
    broadcast_location_update(
        service_id,
        latitude,
        longitude,
        'car_driver'
    )


def update_service_status(service_id, status, user_type):
    """Update and broadcast service status."""
    broadcast_status_update(
        service_id,
        status,
        user_type
    )


def notify_client_of_arrival(service_id, user_type):
    """Notify client that provider has arrived."""
    from apps.notifications.services.push import send_service_update_push
    from apps.jam_rescue.models import JamRescueService
    
    try:
        service = JamRescueService.objects.get(id=service_id)
        
        if user_type == 'motorcycle_rider':
            message = "Your motorcycle rider has arrived!"
        else:
            message = "Your car driver has arrived!"
        
        # Send push notification
        send_service_update_push(service.client, 'jam_rescue', message)
        
        # Broadcast via WebSocket
        update_service_status(service_id, 'provider_arrived', user_type)
    except JamRescueService.DoesNotExist:
        pass