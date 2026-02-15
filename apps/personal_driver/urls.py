# ============================================================================
# FILE: apps/personal_driver/urls.py
# ============================================================================
"""Personal driver URLs."""
from django.urls import path
from . import views

urlpatterns = [
    path('calculate-cost/', views.calculate_contract_cost, name='calculate-driver-cost'),
    path('browse/', views.browse_drivers, name='browse-drivers'),
    path('<uuid:driver_id>/', views.get_driver_details, name='driver-details'),
    path('contract/create/', views.create_driver_contract, name='create-contract'),
    path('contract/<uuid:contract_id>/approve/', views.approve_contract, name='approve-contract'),
    path('contract/<uuid:contract_id>/complete/', views.complete_contract, name='complete-contract'),
    path('contracts/history/', views.get_contract_history, name='contract-history'),
]
