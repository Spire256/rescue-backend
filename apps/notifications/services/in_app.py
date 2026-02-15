# ============================================================================
# FILE: apps/notifications/services/in_app.py
# ============================================================================
"""In-app notification service."""
from apps.notifications.models import Notification


def create_in_app_notification(user, title, message, notification_type, 
                               service_type=None, service_id=None, data=None):
    """Create in-app notification."""
    notification = Notification.objects.create(
        user=user,
        title=title,
        message=message,
        notification_type=notification_type,
        related_service_type=service_type or '',
        related_service_id=service_id,
        data=data or {}
    )
    
    return notification


def notify_service_update(user, service_type, service_id, status):
    """Create service update notification."""
    title = "Service Update"
    message = f"Your {service_type.replace('_', ' ')} service status: {status}"
    
    return create_in_app_notification(
        user,
        title,
        message,
        'service_update',
        service_type,
        service_id
    )


def notify_payment_received(user, amount, service_type):
    """Create payment received notification."""
    title = "Payment Received"
    message = f"Payment of UGX {amount:,.0f} received for {service_type}"
    
    return create_in_app_notification(
        user,
        title,
        message,
        'payment'
    )


def notify_rating_reminder(user, service_type, service_id):
    """Create rating reminder notification."""
    title = "Rate Your Service"
    message = "Please rate your recent service experience"
    
    return create_in_app_notification(
        user,
        title,
        message,
        'rating_reminder',
        service_type,
        service_id
    )