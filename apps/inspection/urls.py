# ============================================================================
# FILE: apps/inspection/urls.py
# ============================================================================
"""Inspection URLs."""
from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_inspection, name='create-inspection'),
    path('service/<uuid:service_id>/', views.get_service_inspections, name='service-inspections'),
]
