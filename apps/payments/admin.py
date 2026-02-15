# ============================================================================
# FILE: apps/payments/admin.py
# ============================================================================
"""Payment admin configuration."""
from django.contrib import admin
from .models import Payment


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    """Admin for payments."""
    
    list_display = ['transaction_id', 'payer', 'payee', 'amount', 'payment_method', 'status', 'created_at']
    list_filter = ['status', 'payment_method', 'payment_type', 'service_type', 'created_at']
    search_fields = ['transaction_id', 'payer__username', 'payee__username']
    readonly_fields = ['created_at', 'completed_at']