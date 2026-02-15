# ============================================================================
# FILE: apps/tasks/cleanup.py
# ============================================================================
"""Celery tasks for data cleanup."""
from celery import shared_task


@shared_task
def cleanup_old_notifications():
    """Delete notifications older than 30 days."""
    from apps.notifications.models import Notification
    from datetime import timedelta
    from django.utils import timezone
    
    cutoff_date = timezone.now() - timedelta(days=30)
    
    deleted_count = Notification.objects.filter(
        created_at__lt=cutoff_date,
        is_read=True
    ).delete()[0]
    
    return f"Deleted {deleted_count} old notifications"


@shared_task
def cleanup_expired_sessions():
    """Clean up expired sessions."""
    from django.core.management import call_command
    call_command('clearsessions')


@shared_task
def update_provider_ratings():
    """Update provider average ratings."""
    from apps.ratings.models import Rating
    from django.db.models import Avg
    
    # This is handled in real-time when ratings are created
    # But can run as a daily job for consistency
    pass
