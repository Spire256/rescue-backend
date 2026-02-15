# ============================================================================
# FILE: apps/notifications/services/email.py
# ============================================================================
"""Email notification service."""
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.conf import settings


def send_email_notification(recipient_email, subject, message, html_template=None, context=None):
    """Send email notification."""
    try:
        if html_template and context:
            html_message = render_to_string(html_template, context)
        else:
            html_message = None
        
        send_mail(
            subject=subject,
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[recipient_email],
            html_message=html_message,
            fail_silently=False
        )
        
        return True
    except Exception as e:
        print(f"Email sending failed: {e}")
        return False


def send_welcome_email(user):
    """Send welcome email to new user."""
    subject = "Welcome to RESCUE Platform"
    message = f"Hello {user.first_name or user.username},\n\nWelcome to RESCUE! Your account has been created successfully."
    
    context = {
        'user': user,
        'platform_name': 'RESCUE'
    }
    
    return send_email_notification(
        user.email,
        subject,
        message,
        'email/welcome.html',
        context
    )


def send_verification_email(user, code):
    """Send verification code via email."""
    subject = "Verify Your RESCUE Account"
    message = f"Your verification code is: {code}"
    
    context = {
        'user': user,
        'code': code
    }
    
    return send_email_notification(
        user.email,
        subject,
        message,
        'email/verification.html',
        context
    )


def send_service_receipt_email(user, service):
    """Send service receipt via email."""
    subject = f"RESCUE Service Receipt - {service.id}"
    message = "Thank you for using RESCUE. Your service has been completed."
    
    context = {
        'user': user,
        'service': service
    }
    
    return send_email_notification(
        user.email,
        subject,
        message,
        'email/service_receipt.html',
        context
    )
