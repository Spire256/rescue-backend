# ============================================================================
# FILE: apps/tasks/notifications.py
# ============================================================================
"""Celery tasks for notifications."""
from celery import shared_task
from apps.notifications.services.sms import send_sms
from apps.notifications.services.email import send_email_notification
from apps.notifications.services.push import send_push_notification
from apps.notifications.services.in_app import create_in_app_notification


@shared_task
def send_notification_task(user_id, title, message, notification_type, channels=None):
    """
    Send notification via multiple channels.
    channels: list of ['sms', 'email', 'push', 'in_app']
    """
    from django.contrib.auth import get_user_model
    User = get_user_model()
    
    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        return
    
    if channels is None:
        channels = ['in_app']
    
    # Send via each channel
    if 'sms' in channels:
        send_sms(user.phone_number, message)
    
    if 'email' in channels:
        send_email_notification(user.email, title, message)
    
    if 'push' in channels:
        send_push_notification(user, title, message)
    
    if 'in_app' in channels:
        create_in_app_notification(user, title, message, notification_type)


@shared_task
def send_service_update_notification(user_id, service_type, status):
    """Send service status update notification."""
    title = "Service Update"
    message = f"Your {service_type.replace('_', ' ')} service status: {status}"
    
    send_notification_task.delay(
        user_id,
        title,
        message,
        'service_update',
        ['sms', 'push', 'in_app']
    )


@shared_task
def send_rating_reminder(user_id, service_type, service_id):
    """Send rating reminder 24 hours after service."""
    from django.contrib.auth import get_user_model
    from apps.notifications.services.in_app import notify_rating_reminder
    
    User = get_user_model()
    
    try:
        user = User.objects.get(id=user_id)
        notify_rating_reminder(user, service_type, service_id)
    except User.DoesNotExist:
        pass
