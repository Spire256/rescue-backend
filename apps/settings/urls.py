# ============================================================================
# FILE: apps/settings/urls.py
# ============================================================================
"""Settings URLs."""
from django.urls import path
from . import views

urlpatterns = [
    path('pricing/current/', views.get_current_pricing, name='current-pricing'),
    path('all/', views.list_all_settings, name='list-settings'),
    path('<str:setting_key>/', views.get_setting, name='get-setting'),
    path('<str:setting_key>/update/', views.update_setting, name='update-setting'),
    path('changes/history/', views.get_change_history, name='change-history'),
]
