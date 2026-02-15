# ============================================================================
# FILE: apps/admin_panel/serializers.py
# ============================================================================
"""Admin panel serializers."""
from rest_framework import serializers
from .models import AdminProfile


class AdminProfileSerializer(serializers.ModelSerializer):
    """Serializer for admin profiles."""
    
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.CharField(source='user.email', read_only=True)
    
    class Meta:
        model = AdminProfile
        fields = '__all__'
        read_only_fields = ['user']
