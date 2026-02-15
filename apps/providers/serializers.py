# ============================================================================
# FILE: apps/providers/serializers.py (COMPLETE VERSION)
# ============================================================================
"""Provider serializers."""
from rest_framework import serializers
from .models import (
    MotorcycleRiderProfile,
    CarDriverProfile,
    TowOperatorProfile,
    PersonalDriverProfile
)


class MotorcycleRiderProfileSerializer(serializers.ModelSerializer):
    """Serializer for motorcycle rider profile."""
    
    user_info = serializers.SerializerMethodField()
    
    class Meta:
        model = MotorcycleRiderProfile
        fields = '__all__'
        read_only_fields = ['user', 'rating', 'total_services_completed', 'verification_status']
    
    def get_user_info(self, obj):
        return {
            'id': str(obj.user.id),
            'username': obj.user.username,
            'phone_number': obj.user.phone_number,
        }


class CarDriverProfileSerializer(serializers.ModelSerializer):
    """Serializer for car driver profile."""
    
    user_info = serializers.SerializerMethodField()
    
    class Meta:
        model = CarDriverProfile
        fields = '__all__'
        read_only_fields = ['user', 'rating', 'total_services_completed', 'verification_status']
    
    def get_user_info(self, obj):
        return {
            'id': str(obj.user.id),
            'username': obj.user.username,
            'phone_number': obj.user.phone_number,
        }


class TowOperatorProfileSerializer(serializers.ModelSerializer):
    """Serializer for tow operator profile."""
    
    user_info = serializers.SerializerMethodField()
    
    class Meta:
        model = TowOperatorProfile
        fields = '__all__'
        read_only_fields = ['user', 'rating', 'total_services_completed', 'verification_status']
    
    def get_user_info(self, obj):
        return {
            'id': str(obj.user.id),
            'username': obj.user.username,
            'phone_number': obj.user.phone_number,
        }


class PersonalDriverProfileSerializer(serializers.ModelSerializer):
    """Serializer for personal driver profile."""
    
    user_info = serializers.SerializerMethodField()
    
    class Meta:
        model = PersonalDriverProfile
        fields = '__all__'
        read_only_fields = ['user', 'rating', 'total_contracts_completed', 'verification_status']
    
    def get_user_info(self, obj):
        return {
            'id': str(obj.user.id),
            'username': obj.user.username,
            'first_name': obj.user.first_name,
            'last_name': obj.user.last_name,
            'phone_number': obj.user.phone_number,
        }


class ProviderAvailabilitySerializer(serializers.Serializer):
    """Serializer for toggling provider availability."""
    
    is_available = serializers.BooleanField()
    location_lat = serializers.DecimalField(max_digits=9, decimal_places=6, required=False)
    location_lng = serializers.DecimalField(max_digits=9, decimal_places=6, required=False)
