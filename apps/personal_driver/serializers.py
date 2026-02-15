# ============================================================================
# FILE: apps/personal_driver/serializers.py
# ============================================================================
"""Personal driver service serializers."""
from rest_framework import serializers
from .models import PersonalDriverContract
from apps.providers.serializers import PersonalDriverProfileSerializer


class PersonalDriverContractSerializer(serializers.ModelSerializer):
    """Serializer for personal driver contracts."""
    
    driver_info = PersonalDriverProfileSerializer(source='driver', read_only=True)
    
    class Meta:
        model = PersonalDriverContract
        fields = '__all__'
        read_only_fields = [
            'client', 'contract_number', 'platform_commission', 'status'
        ]


class CreateDriverContractSerializer(serializers.Serializer):
    """Serializer for creating driver contract."""
    
    driver_id = serializers.UUIDField()
    
    client_vehicle_type = serializers.CharField(max_length=50)
    client_vehicle_make = serializers.CharField(max_length=50)
    client_vehicle_model = serializers.CharField(max_length=50)
    client_vehicle_plate = serializers.CharField(max_length=10)
    
    duration_type = serializers.ChoiceField(choices=['daily', 'weekly', 'monthly'])
    duration_value = serializers.IntegerField(min_value=1)
    start_date = serializers.DateField()
    
    working_hours_per_day = serializers.IntegerField(default=8)
    working_days_per_week = serializers.IntegerField(default=6)
    rest_day = serializers.CharField(max_length=10)
    
    interview_requested = serializers.BooleanField(default=False)


class CalculateDriverCostSerializer(serializers.Serializer):
    """Serializer for calculating driver contract cost."""
    
    duration_type = serializers.ChoiceField(choices=['daily', 'weekly', 'monthly'])
    duration_value = serializers.IntegerField(min_value=1)
