# ============================================================================
# FILE: apps/settings/serializers.py
# ============================================================================
"""Settings serializers."""
from rest_framework import serializers
from .models import SystemSettings, SettingChangeLog


class SystemSettingsSerializer(serializers.ModelSerializer):
    """Serializer for system settings."""
    
    class Meta:
        model = SystemSettings
        fields = '__all__'
        read_only_fields = ['updated_by', 'created_at', 'updated_at']


class SettingChangeLogSerializer(serializers.ModelSerializer):
    """Serializer for setting change logs."""
    
    class Meta:
        model = SettingChangeLog
        fields = '__all__'
