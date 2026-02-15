# ============================================================================
# FILE: apps/ratings/admin.py
# ============================================================================
"""Rating admin configuration."""
from django.contrib import admin
from .models import Rating


@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    """Admin for ratings."""
    
    list_display = ['reviewer', 'reviewee', 'service_type', 'rating', 'created_at']
    list_filter = ['service_type', 'rating', 'is_anonymous', 'created_at']
    search_fields = ['reviewer__username', 'reviewee__username', 'review_comment']
    readonly_fields = ['created_at']