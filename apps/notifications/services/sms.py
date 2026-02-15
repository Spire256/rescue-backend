# ============================================================================
# FILE: apps/notifications/services/sms.py
# ============================================================================
"""SMS notification service."""
from decouple import config
from twilio.rest import Client


def get_twilio_client():
    """Get Twilio client instance."""
    account_sid = config('TWILIO_ACCOUNT_SID', default='')
    auth_token = config('TWILIO_AUTH_TOKEN', default='')
    
    if not account_sid or not auth_token:
        return None
    
    return Client(account_sid, auth_token)


def send_sms(phone_number, message):
    """Send SMS using Twilio."""
    client = get_twilio_client()
    
    if not client:
        print("Twilio not configured")
        return False
    
    try:
        from_number = config('TWILIO_PHONE_NUMBER', default='')
        
        message = client.messages.create(
            body=message,
            from_=from_number,
            to=phone_number
        )
        
        return True
    except Exception as e:
        print(f"SMS sending failed: {e}")
        return False


def send_verification_sms(phone_number, code):
    """Send verification code via SMS."""
    message = f"Your RESCUE verification code is: {code}. Valid for 10 minutes."
    return send_sms(phone_number, message)


def send_service_notification_sms(phone_number, service_type, status):
    """Send service status update via SMS."""
    message = f"RESCUE: Your {service_type} service status: {status}"
    return send_sms(phone_number, message)


def send_payment_confirmation_sms(phone_number, amount, service_type):
    """Send payment confirmation via SMS."""
    message = f"RESCUE: Payment of UGX {amount:,.0f} received for {service_type} service. Thank you!"
    return send_sms(phone_number, message)
