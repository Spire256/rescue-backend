# ============================================================================
# FILE: apps/disputes/resolution.py
# ============================================================================
"""Dispute resolution logic."""
from django.utils import timezone
from .models import Dispute


def resolve_dispute(dispute, resolution_action, resolution_text, admin_user):
    """Resolve a dispute with specific action."""
    
    dispute.status = 'resolved'
    dispute.resolution = resolution_text
    dispute.resolution_action = resolution_action
    dispute.resolved_at = timezone.now()
    dispute.assigned_to_admin = admin_user
    dispute.save()
    
    # Apply resolution action
    if resolution_action == 'warning':
        issue_warning(dispute.filed_against, resolution_text)
    elif resolution_action == 'suspension':
        suspend_account(dispute.filed_against, resolution_text)
    elif resolution_action == 'penalty':
        apply_penalty_fee(dispute.filed_against, dispute)
    
    # Notify both parties
    notify_dispute_resolution(dispute)
    
    return dispute


def issue_warning(user, reason):
    """Issue warning to user."""
    from apps.notifications.services.in_app import create_in_app_notification
    
    create_in_app_notification(
        user,
        "Warning Issued",
        f"A warning has been issued to your account: {reason}",
        'system'
    )


def suspend_account(user, reason):
    """Suspend user account."""
    user.is_active = False
    user.save()
    
    from apps.notifications.services.in_app import create_in_app_notification
    
    create_in_app_notification(
        user,
        "Account Suspended",
        f"Your account has been suspended: {reason}",
        'system'
    )


def apply_penalty_fee(user, dispute):
    """Apply penalty fee to user."""
    # TODO: Implement penalty fee logic
    from apps.notifications.services.in_app import create_in_app_notification
    
    create_in_app_notification(
        user,
        "Penalty Applied",
        f"A penalty has been applied to your account regarding dispute #{str(dispute.id)[:8]}",
        'system'
    )


def notify_dispute_resolution(dispute):
    """Notify both parties about dispute resolution."""
    from apps.notifications.services.in_app import create_in_app_notification
    from apps.notifications.services.email import send_email_notification
    
    # Notify person who filed
    create_in_app_notification(
        dispute.filed_by,
        "Dispute Resolved",
        f"Your dispute has been resolved. Resolution: {dispute.resolution_action}",
        'system',
        'dispute',
        dispute.id
    )
    
    # Notify person filed against
    create_in_app_notification(
        dispute.filed_against,
        "Dispute Resolved",
        f"A dispute filed against you has been resolved. Resolution: {dispute.resolution_action}",
        'system',
        'dispute',
        dispute.id
    )
    
    # Send email notifications
    send_email_notification(
        dispute.filed_by.email,
        "Dispute Resolved - RESCUE Platform",
        f"Your dispute has been resolved. Resolution action: {dispute.resolution_action}"
    )


def dismiss_dispute(dispute, reason, admin_user):
    """Dismiss a dispute."""
    dispute.status = 'dismissed'
    dispute.resolution = f"Dispute dismissed: {reason}"
    dispute.resolved_at = timezone.now()
    dispute.assigned_to_admin = admin_user
    dispute.save()
    
    # Notify filer
    from apps.notifications.services.in_app import create_in_app_notification
    
    create_in_app_notification(
        dispute.filed_by,
        "Dispute Dismissed",
        f"Your dispute has been dismissed: {reason}",
        'system'
    )
    
    return dispute


def escalate_to_super_admin(dispute, escalation_reason, admin_user):
    """Escalate dispute to Super Admin."""
    dispute.status = 'appealed'
    dispute.appeal_reason = escalation_reason
    dispute.appealed_at = timezone.now()
    dispute.save()
    
    # Notify Super Admins
    from django.contrib.auth import get_user_model
    from apps.admin_panel.models import AdminProfile
    
    User = get_user_model()
    
    super_admins = AdminProfile.objects.filter(admin_level='super_admin')
    
    for admin_profile in super_admins:
        from apps.notifications.services.in_app import create_in_app_notification
        
        create_in_app_notification(
            admin_profile.user,
            "Dispute Escalated",
            f"Dispute #{str(dispute.id)[:8]} has been escalated for your review",
            'system'
        )
    
    return dispute
