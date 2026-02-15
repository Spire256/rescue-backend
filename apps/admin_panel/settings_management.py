# ============================================================================
# FILE: apps/admin_panel/settings_management.py
# ============================================================================
"""Settings management utilities for Super Admin."""
from apps.settings.models import SystemSettings, SettingChangeLog


def update_system_setting(setting_key, new_value, admin_user, reason='', request=None):
    """Update a system setting with audit logging."""
    try:
        setting = SystemSettings.objects.get(setting_key=setting_key)
    except SystemSettings.DoesNotExist:
        return None, "Setting not found"
    
    old_value = setting.setting_value
    
    # Create audit log
    ip_address = None
    user_agent = ''
    
    if request:
        ip_address = request.META.get('REMOTE_ADDR')
        user_agent = request.META.get('HTTP_USER_AGENT', '')
    
    SettingChangeLog.objects.create(
        setting_key=setting_key,
        old_value=old_value,
        new_value=new_value,
        changed_by=admin_user,
        change_reason=reason,
        ip_address=ip_address,
        user_agent=user_agent
    )
    
    # Update setting
    setting.setting_value = new_value
    setting.updated_by = admin_user
    setting.save()
    
    return setting, "Setting updated successfully"


def bulk_update_settings(settings_dict, admin_user, reason='', request=None):
    """Update multiple settings at once."""
    results = []
    
    for setting_key, new_value in settings_dict.items():
        setting, message = update_system_setting(
            setting_key,
            new_value,
            admin_user,
            reason,
            request
        )
        
        results.append({
            'setting_key': setting_key,
            'success': setting is not None,
            'message': message
        })
    
    return results


def revert_setting_change(log_id, admin_user, request=None):
    """Revert a setting to its previous value."""
    try:
        log = SettingChangeLog.objects.get(id=log_id)
    except SettingChangeLog.DoesNotExist:
        return None, "Change log not found"
    
    # Revert to old value
    setting, message = update_system_setting(
        log.setting_key,
        log.old_value,
        admin_user,
        f"Reverted change from {log.created_at}",
        request
    )
    
    return setting, message


def get_setting_history(setting_key, limit=50):
    """Get change history for a specific setting."""
    return SettingChangeLog.objects.filter(
        setting_key=setting_key
    ).order_by('-created_at')[:limit]