# ============================================================================
# FILE: apps/disputes/serializers.py
# ============================================================================
"""Dispute serializers."""
from rest_framework import serializers
from .models import Dispute


class DisputeSerializer(serializers.ModelSerializer):
    """Serializer for disputes."""
    
    filed_by_name = serializers.CharField(source='filed_by.username', read_only=True)
    filed_against_name = serializers.CharField(source='filed_against.username', read_only=True)
    
    class Meta:
        model = Dispute
        fields = '__all__'
        read_only_fields = ['filed_by', 'filed_against', 'status', 'assigned_to_admin']


class CreateDisputeSerializer(serializers.Serializer):
    """Serializer for creating a dispute."""
    
    service_type = serializers.ChoiceField(choices=['jam_rescue', 'breakdown', 'personal_driver'])
    service_id = serializers.UUIDField()
    dispute_type = serializers.ChoiceField(
        choices=['payment', 'service_quality', 'damage', 'contract', 'rating', 'other']
    )
    description = serializers.CharField()
    evidence_urls = serializers.ListField(child=serializers.URLField(), required=False)