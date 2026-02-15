# ============================================================================
# FILE: apps/breakdown/urls.py
# ============================================================================
"""Breakdown service URLs."""
from django.urls import path
from . import views

urlpatterns = [
    path('calculate-cost/', views.calculate_cost, name='calculate-breakdown-cost'),
    path('create/', views.create_breakdown_request, name='create-breakdown'),
    path('<uuid:service_id>/confirm-operator/', views.confirm_operator_selection, name='confirm-operator'),
    path('<uuid:service_id>/accept/', views.accept_breakdown_service, name='accept-breakdown'),
    path('<uuid:service_id>/en-route/', views.mark_en_route, name='mark-en-route'),
    path('<uuid:service_id>/arrived/', views.mark_arrived_at_breakdown, name='mark-arrived-breakdown'),
    path('<uuid:service_id>/photos/', views.upload_vehicle_photos, name='upload-photos'),
    path('<uuid:service_id>/delivered/', views.mark_vehicle_delivered, name='mark-delivered'),
    path('<uuid:service_id>/complete/', views.complete_breakdown_service, name='complete-breakdown'),
    path('history/', views.get_breakdown_history, name='breakdown-history'),
]