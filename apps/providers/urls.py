# ============================================================================
# FILE: apps/providers/urls.py
# ============================================================================
"""Provider URLs."""
from django.urls import path
from . import views

urlpatterns = [
    path('motorcycle-rider/profile/', views.MotorcycleRiderProfileView.as_view(), name='motorcycle-rider-profile'),
    path('car-driver/profile/', views.CarDriverProfileView.as_view(), name='car-driver-profile'),
    path('tow-operator/profile/', views.TowOperatorProfileView.as_view(), name='tow-operator-profile'),
    path('personal-driver/profile/', views.PersonalDriverProfileView.as_view(), name='personal-driver-profile'),
    path('availability/', views.toggle_availability, name='toggle-availability'),
    path('location/', views.update_location, name='update-location'),
    path('nearby-requests/', views.nearby_requests, name='nearby-requests'),
    path('earnings/', views.earnings_summary, name='earnings-summary'),
]

