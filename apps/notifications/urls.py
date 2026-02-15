# ============================================================================
# FILE: apps/notifications/urls.py
# ============================================================================
"""Notification URLs."""
from django.urls import path
from . import views

urlpatterns = [
    path('', views.get_notifications, name='get-notifications'),
    path('<uuid:notification_id>/read/', views.mark_as_read, name='mark-read'),
    path('<uuid:notification_id>/', views.delete_notification, name='delete-notification'),
]

