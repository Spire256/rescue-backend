# ============================================================================
# FILE: apps/ratings/urls.py
# ============================================================================
"""Rating URLs."""
from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_rating, name='create-rating'),
    path('user/<uuid:user_id>/', views.get_user_ratings, name='user-ratings'),
    path('my-ratings/', views.get_my_ratings_given, name='my-ratings'),
]