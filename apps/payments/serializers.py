# ============================================================================
# FILE: apps/payments/serializers.py
# ============================================================================
"""Payment serializers."""
from rest_framework import serializers
from .models import Payment


class PaymentSerializer(serializers.ModelSerializer):
    """Serializer for payments."""
    
    class Meta:
        model = Payment
        fields = '__all__'
        read_only_fields = ['payer', 'payee', 'transaction_id', 'status', 'commission_deducted']


class InitiatePaymentSerializer(serializers.Serializer):
    """Serializer for initiating payment."""
    
    service_type = serializers.ChoiceField(choices=['jam_rescue', 'breakdown', 'personal_driver'])
    service_id = serializers.UUIDField()
    payment_method = serializers.ChoiceField(choices=['cash', 'mtn_mobile_money', 'airtel_mobile_money'])
    payment_type = serializers.ChoiceField(choices=['full_payment', 'deposit', 'balance', 'overtime'])
    amount = serializers.DecimalField(max_digits=10, decimal_places=2)