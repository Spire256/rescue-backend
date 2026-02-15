# ============================================================================
# FILE: apps/breakdown/serializers.py
# ============================================================================
"""Breakdown service serializers."""
from rest_framework import serializers
from .models import BreakdownService
from apps.users.serializers import UserSerializer


class BreakdownServiceSerializer(serializers.ModelSerializer):
    """Serializer for Breakdown service."""
    
    client_info = UserSerializer(source='client', read_only=True)
    operator_info = UserSerializer(source='tow_operator', read_only=True)
    
    class Meta:
        model = BreakdownService
        fields = '__all__'
        read_only_fields = [
            'client', 'tow_operator', 'operator_earnings',
            'platform_commission', 'status'
        ]


class CreateBreakdownRequestSerializer(serializers.Serializer):
    """Serializer for creating breakdown request."""
    
    breakdown_reason = serializers.CharField()
    vehicle_type = serializers.ChoiceField(choices=['small_car', 'suv', 'van', 'truck'])
    vehicle_make = serializers.CharField(max_length=50)
    vehicle_model = serializers.CharField(max_length=50)
    vehicle_plate_number = serializers.CharField(max_length=10)
    
    breakdown_location_lat = serializers.DecimalField(max_digits=9, decimal_places=6)
    breakdown_location_lng = serializers.DecimalField(max_digits=9, decimal_places=6)
    breakdown_address = serializers.CharField()
    
    destination_lat = serializers.DecimalField(max_digits=9, decimal_places=6)
    destination_lng = serializers.DecimalField(max_digits=9, decimal_places=6)
    destination_address = serializers.CharField()
    
    recovery_method = serializers.ChoiceField(choices=['tow_truck', 'flatbed'])
    is_emergency = serializers.BooleanField(default=False)
    
    selected_operator_id = serializers.UUIDField(required=False)


class CalculateBreakdownCostSerializer(serializers.Serializer):
    """Serializer for calculating breakdown cost."""
    
    vehicle_type = serializers.ChoiceField(choices=['small_car', 'suv', 'van', 'truck'])
    breakdown_location_lat = serializers.DecimalField(max_digits=9, decimal_places=6)
    breakdown_location_lng = serializers.DecimalField(max_digits=9, decimal_places=6)
    destination_lat = serializers.DecimalField(max_digits=9, decimal_places=6)
    destination_lng = serializers.DecimalField(max_digits=9, decimal_places=6)

