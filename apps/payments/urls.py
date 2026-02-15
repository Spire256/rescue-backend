# ============================================================================
# FILE: apps/payments/urls.py
# ============================================================================
"""Payment URLs."""
from django.urls import path
from . import views

urlpatterns = [
    path('initiate/', views.initiate_payment, name='initiate-payment'),
    path('history/', views.get_payment_history, name='payment-history'),
    path('<uuid:payment_id>/status/', views.get_payment_status, name='payment-status'),
]