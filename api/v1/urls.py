# ============================================================================
# FILE: api/v1/urls.py
# ============================================================================
"""API v1 URL configuration."""
from django.urls import path, include
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
 
urlpatterns = [
    path('', include(router.urls)),
    path('auth/', include('apps.authentication.urls')),
    path('users/', include('apps.users.urls')),
    path('providers/', include('apps.providers.urls')),
    path('jam-rescue/', include('apps.jam_rescue.urls')),
    path('breakdown/', include('apps.breakdown.urls')),
    path('personal-driver/', include('apps.personal_driver.urls')),
    path('payments/', include('apps.payments.urls')),
    path('ratings/', include('apps.ratings.urls')),
    path('disputes/', include('apps.disputes.urls')),
    path('notifications/', include('apps.notifications.urls')),
    path('admin-panel/', include('apps.admin_panel.urls')),
    path('settings/', include('apps.settings.urls')),
    path('inspection/', include('apps.inspection.urls')),
]
