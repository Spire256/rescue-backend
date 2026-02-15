# ============================================================================
# FILE: apps/payments/views.py
# ============================================================================
"""Payment views."""
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Payment
from .serializers import PaymentSerializer, InitiatePaymentSerializer
from .processors import process_cash_payment, process_mobile_money_payment


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def initiate_payment(request):
    """Initiate a payment."""
    serializer = InitiatePaymentSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    
    data = serializer.validated_data
    
    # Get service to determine payee
    service_type = data['service_type']
    service_id = data['service_id']
    
    # Determine payee based on service type
    if service_type == 'jam_rescue':
        from apps.jam_rescue.models import JamRescueService
        try:
            service = JamRescueService.objects.get(id=service_id)
            payee = service.motorcycle_rider  # Or could split to both providers
        except JamRescueService.DoesNotExist:
            return Response({'error': 'Service not found'}, status=status.HTTP_404_NOT_FOUND)
    
    elif service_type == 'breakdown':
        from apps.breakdown.models import BreakdownService
        try:
            service = BreakdownService.objects.get(id=service_id)
            payee = service.tow_operator
        except BreakdownService.DoesNotExist:
            return Response({'error': 'Service not found'}, status=status.HTTP_404_NOT_FOUND)
    
    else:  # personal_driver
        from apps.personal_driver.models import PersonalDriverContract
        try:
            service = PersonalDriverContract.objects.get(id=service_id)
            payee = service.driver.user
        except PersonalDriverContract.DoesNotExist:
            return Response({'error': 'Contract not found'}, status=status.HTTP_404_NOT_FOUND)
    
    # Process payment based on method
    if data['payment_method'] == 'cash':
        payment = process_cash_payment(
            service_type,
            service_id,
            request.user,
            payee,
            data['amount'],
            data['payment_type']
        )
    else:
        provider = 'mtn' if data['payment_method'] == 'mtn_mobile_money' else 'airtel'
        payment = process_mobile_money_payment(
            service_type,
            service_id,
            request.user,
            payee,
            data['amount'],
            data['payment_type'],
            provider
        )
    
    return Response({
        'message': 'Payment initiated',
        'payment': PaymentSerializer(payment).data
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_payment_history(request):
    """Get user's payment history."""
    payments = Payment.objects.filter(payer=request.user).order_by('-created_at')
    serializer = PaymentSerializer(payments, many=True)
    
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_payment_status(request, payment_id):
    """Check payment status."""
    try:
        payment = Payment.objects.get(id=payment_id)
    except Payment.DoesNotExist:
        return Response({'error': 'Payment not found'}, status=status.HTTP_404_NOT_FOUND)
    
    return Response(PaymentSerializer(payment).data)