# ============================================================================
# FILE: apps/jam_rescue/serializers.py
# ============================================================================
"""Jam Rescue serializers."""
from rest_framework import serializers
from .models import JamRescueService
from apps.users.serializers import UserSerializer


class JamRescueServiceSerializer(serializers.ModelSerializer):
    """Serializer for Jam Rescue service."""
    
    client_info = UserSerializer(source='client', read_only=True)
    rider_info = UserSerializer(source='motorcycle_rider', read_only=True)
    driver_info = UserSerializer(source='car_driver', read_only=True)
    
    class Meta:
        model = JamRescueService
        fields = '__all__'
        read_only_fields = [
            'client', 'motorcycle_rider', 'car_driver',
            'verification_code', 'rider_earnings', 'driver_earnings',
            'platform_commission', 'payment_status', 'status'
        ]


class CreateJamRescueSerializer(serializers.Serializer):
    """Serializer for creating Jam Rescue request."""
    
    pickup_lat = serializers.DecimalField(max_digits=9, decimal_places=6)
    pickup_lng = serializers.DecimalField(max_digits=9, decimal_places=6)
    pickup_address = serializers.CharField()
    
    dropoff_lat = serializers.DecimalField(max_digits=9, decimal_places=6)
    dropoff_lng = serializers.DecimalField(max_digits=9, decimal_places=6)
    dropoff_address = serializers.CharField()
    
    waypoints = serializers.ListField(child=serializers.DictField(), required=False)
    
    client_vehicle_make = serializers.CharField(max_length=50)
    client_vehicle_model = serializers.CharField(max_length=50)
    client_vehicle_plate = serializers.CharField(max_length=10)
    
    payment_method = serializers.ChoiceField(choices=['cash', 'mtn_mobile_money', 'airtel_mobile_money'])
    special_instructions = serializers.CharField(required=False, allow_blank=True)
    
    selected_rider_id = serializers.UUIDField(required=False)
    selected_driver_id = serializers.UUIDField(required=False)


class CalculateFareSerializer(serializers.Serializer):
    """Serializer for calculating fare before booking."""
    
    pickup_lat = serializers.DecimalField(max_digits=9, decimal_places=6)
    pickup_lng = serializers.DecimalField(max_digits=9, decimal_places=6)
    dropoff_lat = serializers.DecimalField(max_digits=9, decimal_places=6)
    dropoff_lng = serializers.DecimalField(max_digits=9, decimal_places=6)
    waypoints = serializers.ListField(child=serializers.DictField(), required=False)


class AcceptServiceSerializer(serializers.Serializer):
    """Serializer for accepting a service."""
    
    service_id = serializers.UUIDField()


class VerifyClientSerializer(serializers.Serializer):
    """Serializer for verifying client code."""
    
    verification_code = serializers.CharField(max_length=6)