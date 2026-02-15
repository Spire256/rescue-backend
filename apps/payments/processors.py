# ============================================================================
# FILE: apps/payments/processors.py
# ============================================================================
"""Payment processing logic."""
from decimal import Decimal
from django.utils import timezone
from core.utils import generate_transaction_id
from .models import Payment


def process_cash_payment(service_type, service_id, payer, payee, amount, payment_type):
    """Process cash payment."""
    
    payment = Payment.objects.create(
        service_type=service_type,
        service_id=service_id,
        payer=payer,
        payee=payee,
        amount=amount,
        payment_method='cash',
        payment_type=payment_type,
        transaction_id=generate_transaction_id(),
        status='completed',  # Cash is immediate
        completed_at=timezone.now()
    )
    
    return payment


def process_mobile_money_payment(service_type, service_id, payer, payee, amount, 
                                 payment_type, provider='mtn'):
    """Process mobile money payment."""
    
    # TODO: Integrate with MTN/Airtel Mobile Money API
    # For now, create pending payment
    
    payment = Payment.objects.create(
        service_type=service_type,
        service_id=service_id,
        payer=payer,
        payee=payee,
        amount=amount,
        payment_method=f'{provider}_mobile_money',
        payment_type=payment_type,
        transaction_id=generate_transaction_id(),
        status='pending'
    )
    
    # In production, this would:
    # 1. Call mobile money API
    # 2. Return payment prompt to user
    # 3. Wait for callback confirmation
    # 4. Update payment status
    
    return payment


def confirm_mobile_money_payment(transaction_id, external_ref):
    """Confirm mobile money payment (called by webhook)."""
    
    try:
        payment = Payment.objects.get(transaction_id=transaction_id)
        payment.status = 'completed'
        payment.completed_at = timezone.now()
        payment.save()
        
        return payment
    except Payment.DoesNotExist:
        return None


def calculate_and_deduct_commission(payment, commission_rate):
    """Calculate and deduct platform commission."""
    
    commission = payment.amount * Decimal(str(commission_rate))
    payment.commission_amount = commission
    payment.commission_deducted = True
    payment.save()
    
    return commission
