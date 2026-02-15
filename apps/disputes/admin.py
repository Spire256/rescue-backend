# ============================================================================
# FILE: apps/disputes/admin.py
# ============================================================================
"""Dispute admin configuration."""
from django.contrib import admin
from .models import Dispute


@admin.register(Dispute)
class DisputeAdmin(admin.ModelAdmin):
    """Admin for disputes."""
    
    list_display = ['id', 'filed_by', 'filed_against', 'dispute_type', 'status', 'created_at']
    list_filter = ['status', 'dispute_type', 'created_at']
    search_fields = ['filed_by__username', 'filed_against__username', 'description']
    readonly_fields = ['created_at', 'reviewed_at', 'resolved_at']