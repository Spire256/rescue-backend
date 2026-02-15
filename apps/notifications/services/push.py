# ============================================================================
# FILE: apps/notifications/services/push.py
# ============================================================================
"""Push notification service."""
import requests
from decouple import config


def send_push_notification(user, title, body, data=None):
    """Send push notification via Firebase Cloud Messaging."""
    if not user.firebase_token:
        return False
    
    fcm_server_key = config('FCM_SERVER_KEY', default='')
    
    if not fcm_server_key:
        print("Firebase not configured")
        return False
    
    url = 'https://fcm.googleapis.com/fcm/send'
    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'key={fcm_server_key}'
    }
    
    payload = {
        'to': user.firebase_token,
        'notification': {
            'title': title,
            'body': body,
            'sound': 'default'
        },
        'data': data or {}
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers)
        return response.status_code == 200
    except Exception as e:
        print(f"Push notification failed: {e}")
        return False


def send_service_update_push(user, service_type, status):
    """Send service status update push notification."""
    title = f"{service_type.replace('_', ' ').title()} Update"
    body = f"Your service status: {status}"
    
    data = {
        'type': 'service_update',
        'service_type': service_type,
        'status': status
    }
    
    return send_push_notification(user, title, body, data)


def send_new_request_push(provider, service_type):
    """Send new service request push to provider."""
    title = "New Service Request"
    body = f"New {service_type.replace('_', ' ')} request in your area"
    
    data = {
        'type': 'new_request',
        'service_type': service_type
    }
    
    return send_push_notification(provider, title, body, data)