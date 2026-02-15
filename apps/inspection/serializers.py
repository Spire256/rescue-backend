# ============================================================================
# FILE: apps/inspection/serializers.py
# ============================================================================
"""Inspection serializers."""
from rest_framework import serializers
from .models import VehicleInspectionChecklist


class VehicleInspectionChecklistSerializer(serializers.ModelSerializer):
    """Serializer for vehicle inspection checklists."""
    
    inspector_name = serializers.CharField(source='inspector.username', read_only=True)
    
    class Meta:
        model = VehicleInspectionChecklist
        fields = '__all__'
        read_only_fields = ['inspector']


class CreateInspectionSerializer(serializers.Serializer):
    """Serializer for creating inspection."""
    
    service_type = serializers.ChoiceField(choices=['jam_rescue', 'breakdown', 'personal_driver'])
    service_id = serializers.UUIDField()
    inspection_time = serializers.ChoiceField(choices=['before_service', 'after_service'])
    
    exterior_condition = serializers.CharField()
    interior_condition = serializers.CharField()
    fuel_level_percentage = serializers.IntegerField(min_value=0, max_value=100)
    mileage_reading = serializers.IntegerField(min_value=0)
    
    photos = serializers.ListField(child=serializers.URLField(), required=False)
    damage_noted = serializers.BooleanField(default=False)
    damage_description = serializers.CharField(required=False, allow_blank=True)
    
    client_signature = serializers.CharField(required=False, allow_blank=True)
    inspector_signature = serializers.CharField(required=False, allow_blank=True)
