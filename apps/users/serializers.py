# ============================================================================
# FILE: apps/users/serializers.py
# ============================================================================
"""User serializers."""
from rest_framework import serializers
from .models import User


class UserSerializer(serializers.ModelSerializer):
    """Serializer for User model."""
    
    full_name = serializers.CharField(read_only=True)
    
    class Meta:
        model = User
        fields = [
            'id', 'username', 'email', 'phone_number', 'user_type',
            'first_name', 'last_name', 'full_name', 'profile_photo',
            'is_verified', 'emergency_contact_name', 'emergency_contact_phone',
            'client_rating', 'created_at'
        ]
        read_only_fields = ['id', 'is_verified', 'client_rating', 'created_at']


class UserProfileSerializer(serializers.ModelSerializer):
    """Serializer for user profile updates."""
    
    class Meta:
        model = User
        fields = [
            'first_name', 'last_name', 'profile_photo',
            'emergency_contact_name', 'emergency_contact_phone'
        ]