# ============================================================================
# FILE: apps/settings/views.py
# ============================================================================
"""Settings views."""
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from core.permissions import IsSuperAdmin
from .models import SystemSettings, SettingChangeLog
from .serializers import SystemSettingsSerializer, SettingChangeLogSerializer


@api_view(['GET'])
@permission_classes([AllowAny])
def get_current_pricing(request):
    """Get current pricing settings (public endpoint for fare calculation)."""
    settings = SystemSettings.objects.filter(is_active=True)
    
    pricing = {
        'jam_rescue': {},
        'breakdown': {},
        'personal_driver': {}
    }
    
    for setting in settings:
        if setting.setting_key.startswith('jam_rescue'):
            key = setting.setting_key.replace('jam_rescue_', '')
            pricing['jam_rescue'][key] = setting.setting_value
        elif setting.setting_key.startswith('breakdown'):
            key = setting.setting_key.replace('breakdown_', '')
            pricing['breakdown'][key] = setting.setting_value
        elif setting.setting_key.startswith('driver'):
            key = setting.setting_key.replace('driver_', '')
            pricing['personal_driver'][key] = setting.setting_value
    
    return Response(pricing)


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsSuperAdmin])
def list_all_settings(request):
    """List all system settings (Super Admin only)."""
    category = request.query_params.get('category')
    
    settings = SystemSettings.objects.all()
    
    if category:
        settings = settings.filter(setting_category=category)
    
    serializer = SystemSettingsSerializer(settings, many=True)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsSuperAdmin])
def get_setting(request, setting_key):
    """Get specific setting (Super Admin only)."""
    try:
        setting = SystemSettings.objects.get(setting_key=setting_key)
        serializer = SystemSettingsSerializer(setting)
        return Response(serializer.data)
    except SystemSettings.DoesNotExist:
        return Response({'error': 'Setting not found'}, status=status.HTTP_404_NOT_FOUND)


@api_view(['PUT'])
@permission_classes([IsAuthenticated, IsSuperAdmin])
def update_setting(request, setting_key):
    """Update a setting (Super Admin only)."""
    try:
        setting = SystemSettings.objects.get(setting_key=setting_key)
    except SystemSettings.DoesNotExist:
        return Response({'error': 'Setting not found'}, status=status.HTTP_404_NOT_FOUND)
    
    old_value = setting.setting_value
    new_value = request.data.get('setting_value')
    
    # Create change log
    SettingChangeLog.objects.create(
        setting_key=setting_key,
        old_value=old_value,
        new_value=new_value,
        changed_by=request.user,
        change_reason=request.data.get('change_reason', ''),
        ip_address=request.META.get('REMOTE_ADDR'),
        user_agent=request.META.get('HTTP_USER_AGENT', '')
    )
    
    # Update setting
    setting.setting_value = new_value
    setting.updated_by = request.user
    setting.save()
    
    return Response({
        'message': 'Setting updated successfully',
        'setting': SystemSettingsSerializer(setting).data
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsSuperAdmin])
def get_change_history(request):
    """Get setting change history (Super Admin only)."""
    logs = SettingChangeLog.objects.all().order_by('-created_at')[:50]
    serializer = SettingChangeLogSerializer(logs, many=True)
    return Response(serializer.data)