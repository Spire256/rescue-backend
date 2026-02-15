# ============================================================================
# FILE: apps/tracking/services.py
# ============================================================================
"""Tracking service utilities."""
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync


def broadcast_location_update(service_id, latitude, longitude, user_type):
    """Broadcast location update via WebSocket."""
    channel_layer = get_channel_layer()
    
    async_to_sync(channel_layer.group_send)(
        f'tracking_{service_id}',
        {
            'type': 'location_message',
            'latitude': latitude,
            'longitude': longitude,
            'user_type': user_type,
            'timestamp': str(timezone.now())
        }
    )


def broadcast_status_update(service_id, status, user_type):
    """Broadcast status update via WebSocket."""
    from django.utils import timezone
    channel_layer = get_channel_layer()
    
    async_to_sync(channel_layer.group_send)(
        f'tracking_{service_id}',
        {
            'type': 'status_message',
            'status': status,
            'user_type': user_type,
            'timestamp': str(timezone.now())
        }
    )


def send_notification_to_user(user_id, notification_data):
    """Send notification to specific user via WebSocket."""
    channel_layer = get_channel_layer()
    
    async_to_sync(channel_layer.group_send)(
        f'notifications_{user_id}',
        {
            'type': 'notification_message',
            'notification': notification_data
        }
    )

