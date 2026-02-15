# ============================================================================
# FILE: apps/payments/models.py
# ============================================================================
"""Payment models."""
import uuid
from django.db import models
from django.contrib.auth import get_user_model
from core.constants import PAYMENT_METHODS, PAYMENT_STATUSES
from core.mixins import TimestampMixin

User = get_user_model()


class Payment(TimestampMixin):
    """Model for payment transactions."""
    
    PAYMENT_TYPE_CHOICES = (
        ('full_payment', 'Full Payment'),
        ('deposit', 'Deposit'),
        ('balance', 'Balance'),
        ('overtime', 'Overtime'),
    )
    
    SERVICE_TYPE_CHOICES = (
        ('jam_rescue', 'Jam Rescue'),
        ('breakdown', 'Breakdown'),
        ('personal_driver', 'Personal Driver'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Service Reference
    service_type = models.CharField(max_length=20, choices=SERVICE_TYPE_CHOICES)
    service_id = models.UUIDField()
    
    # Transaction Parties
    payer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='payments_made')
    payee = models.ForeignKey(User, on_delete=models.CASCADE, related_name='payments_received')
    
    # Payment Details
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHODS)
    payment_type = models.CharField(max_length=20, choices=PAYMENT_TYPE_CHOICES)
    
    # Transaction Info
    transaction_id = models.CharField(max_length=100, unique=True)
    status = models.CharField(max_length=20, choices=PAYMENT_STATUSES, default='pending')
    payment_proof_url = models.URLField(blank=True)  # For cash payments
    
    # Commission
    commission_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    commission_deducted = models.BooleanField(default=False)
    
    # Timestamps
    completed_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        db_table = 'payments'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Payment {self.transaction_id} - {self.amount}"
