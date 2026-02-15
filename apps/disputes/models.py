# ============================================================================
# FILE: apps/disputes/models.py
# ============================================================================
"""Dispute models."""
import uuid
from django.db import models
from django.contrib.auth import get_user_model
from core.mixins import TimestampMixin

User = get_user_model()


class Dispute(TimestampMixin):
    """Model for service disputes."""
    
    DISPUTE_TYPE_CHOICES = (
        ('payment', 'Payment Dispute'),
        ('service_quality', 'Service Quality'),
        ('damage', 'Vehicle Damage'),
        ('contract', 'Contract Dispute'),
        ('rating', 'Rating Dispute'),
        ('other', 'Other'),
    )
    
    STATUS_CHOICES = (
        ('submitted', 'Submitted'),
        ('under_review', 'Under Review'),
        ('resolved', 'Resolved'),
        ('dismissed', 'Dismissed'),
        ('appealed', 'Appealed'),
    )
    
    RESOLUTION_ACTION_CHOICES = (
        ('warning', 'Warning Issued'),
        ('suspension', 'Account Suspension'),
        ('no_action', 'No Action'),
        ('service_correction', 'Service Correction'),
        ('penalty', 'Penalty Applied'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Service Reference
    service_type = models.CharField(max_length=20)
    service_id = models.UUIDField()
    
    # Dispute Parties
    filed_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='disputes_filed')
    filed_against = models.ForeignKey(User, on_delete=models.CASCADE, related_name='disputes_against')
    
    # Dispute Details
    dispute_type = models.CharField(max_length=20, choices=DISPUTE_TYPE_CHOICES)
    description = models.TextField()
    evidence_urls = models.JSONField(default=list)  # Photos, screenshots, etc.
    
    # Status & Resolution
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='submitted')
    assigned_to_admin = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='disputes_assigned'
    )
    
    resolution = models.TextField(blank=True)
    resolution_action = models.CharField(
        max_length=20,
        choices=RESOLUTION_ACTION_CHOICES,
        blank=True
    )
    
    # Timestamps
    reviewed_at = models.DateTimeField(null=True, blank=True)
    resolved_at = models.DateTimeField(null=True, blank=True)
    appeal_deadline = models.DateTimeField(null=True, blank=True)
    appealed_at = models.DateTimeField(null=True, blank=True)
    appeal_reason = models.TextField(blank=True)
    final_decision = models.TextField(blank=True)
    final_decision_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        db_table = 'disputes'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Dispute #{str(self.id)[:8]} - {self.dispute_type} - {self.status}"