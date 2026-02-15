# ============================================================================
# FILE: apps/jam_rescue/urls.py
# ============================================================================
"""Jam Rescue URLs."""
from django.urls import path
from . import views

urlpatterns = [
    path('calculate-fare/', views.calculate_fare, name='calculate-fare'),
    path('create/', views.create_jam_rescue_request, name='create-jam-rescue'),
    path('<uuid:service_id>/confirm-team/', views.confirm_team_selection, name='confirm-team'),
    path('<uuid:service_id>/accept/', views.accept_service, name='accept-service'),
    path('<uuid:service_id>/start/', views.start_service, name='start-service'),
    path('<uuid:service_id>/verify-code/', views.verify_client_code, name='verify-code'),
    path('<uuid:service_id>/arrived/', views.mark_arrived, name='mark-arrived'),
    path('<uuid:service_id>/vehicle-delivered/', views.mark_vehicle_delivered, name='vehicle-delivered'),
    path('<uuid:service_id>/complete/', views.complete_service, name='complete-service'),
    path('<uuid:service_id>/cancel/', views.cancel_service, name='cancel-service'),
    path('active/', views.get_active_service, name='active-service'),
    path('history/', views.get_service_history, name='service-history'),
]