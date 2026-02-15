# ============================================================================
# FILE: apps/disputes/urls.py
# ============================================================================
"""Dispute URLs."""
from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_dispute, name='create-dispute'),
    path('my-disputes/', views.get_my_disputes, name='my-disputes'),
    path('<uuid:dispute_id>/review/', views.review_dispute, name='review-dispute'),
    path('<uuid:dispute_id>/resolve/', views.resolve_dispute, name='resolve-dispute'),
    path('<uuid:dispute_id>/appeal/', views.appeal_dispute, name='appeal-dispute'),
]