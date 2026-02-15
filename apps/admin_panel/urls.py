# ============================================================================
# FILE: apps/admin_panel/urls.py
# ============================================================================
"""Admin panel URLs."""
from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/stats/', views.admin_dashboard_stats, name='admin-dashboard-stats'),
    path('providers/<uuid:provider_id>/verify/', views.verify_provider_documents, name='verify-provider'),
]
