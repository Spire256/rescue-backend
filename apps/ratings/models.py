# ============================================================================
# FILE: apps/ratings/models.py
# ============================================================================
"""Rating and review models."""
import uuid
from django.db import models
from django.contrib.auth import get_user_model
from core.validators import validate_rating
from core.mixins import TimestampMixin

User = get_user_model()


class Rating(TimestampMixin):
    """Model for ratings and reviews."""
    
    SERVICE_TYPE_CHOICES = (
        ('jam_rescue', 'Jam Rescue'),
        ('breakdown', 'Breakdown'),
        ('personal_driver', 'Personal Driver'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Service Reference
    service_type = models.CharField(max_length=20, choices=SERVICE_TYPE_CHOICES)
    service_id = models.UUIDField()
    
    # Rating Parties
    reviewer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='ratings_given')
    reviewee = models.ForeignKey(User, on_delete=models.CASCADE, related_name='ratings_received')
    
    # Rating Details
    rating = models.IntegerField(validators=[validate_rating])
    review_comment = models.TextField(max_length=500, blank=True)
    
    # Detailed Ratings (Optional)
    professionalism_rating = models.IntegerField(
        null=True,
        blank=True,
        validators=[validate_rating]
    )
    communication_rating = models.IntegerField(
        null=True,
        blank=True,
        validators=[validate_rating]
    )
    cleanliness_rating = models.IntegerField(
        null=True,
        blank=True,
        validators=[validate_rating]
    )
    timeliness_rating = models.IntegerField(
        null=True,
        blank=True,
        validators=[validate_rating]
    )
    safety_rating = models.IntegerField(
        null=True,
        blank=True,
        validators=[validate_rating]
    )
    
    is_anonymous = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'ratings'
        ordering = ['-created_at']
        unique_together = ['service_type', 'service_id', 'reviewer']
    
    def __str__(self):
        return f"{self.reviewer.username} rated {self.reviewee.username} - {self.rating} stars"
    
    def update_reviewee_rating(self):
        """Update reviewee's average rating."""
        from django.db.models import Avg
        
        avg_rating = Rating.objects.filter(
            reviewee=self.reviewee
        ).aggregate(Avg('rating'))['rating__avg']
        
        if avg_rating:
            # Update user rating
            self.reviewee.client_rating = round(avg_rating, 2)
            self.reviewee.save()
            
            # Update provider profile rating if applicable
            if hasattr(self.reviewee, 'motorcycle_rider_profile'):
                profile = self.reviewee.motorcycle_rider_profile
                profile.rating = round(avg_rating, 2)
                profile.save()
            elif hasattr(self.reviewee, 'car_driver_profile'):
                profile = self.reviewee.car_driver_profile
                profile.rating = round(avg_rating, 2)
                profile.save()
            elif hasattr(self.reviewee, 'tow_operator_profile'):
                profile = self.reviewee.tow_operator_profile
                profile.rating = round(avg_rating, 2)
                profile.save()
            elif hasattr(self.reviewee, 'personal_driver_profile'):
                profile = self.reviewee.personal_driver_profile
                profile.rating = round(avg_rating, 2)
                profile.save()