# ============================================================================
# FILE: config/urls.py
# ============================================================================
"""Main URL configuration for RESCUE platform."""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView
)

from django.http import JsonResponse


def health_check(request):
    return JsonResponse({'status': 'ok', 'message': 'Server is running'})


urlpatterns = [
    path('admin/', admin.site.urls),
    path('health/', health_check, name='health-check'), 
    # API Documentation
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
    
    # API v1
    path('api/v1/', include('api.v1.urls')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

# Admin site customization
admin.site.site_header = "RESCUE Platform Admin"
admin.site.site_title = "RESCUE Admin Portal"
admin.site.index_title = "Welcome to RESCUE Platform Administration"