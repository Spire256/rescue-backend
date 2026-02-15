# ============================================================================
# FILE: apps/ratings/serializers.py
# ============================================================================
"""Rating serializers."""
from rest_framework import serializers
from .models import Rating


class RatingSerializer(serializers.ModelSerializer):
    """Serializer for ratings."""
    
    reviewer_name = serializers.CharField(source='reviewer.username', read_only=True)
    reviewee_name = serializers.CharField(source='reviewee.username', read_only=True)
    
    class Meta:
        model = Rating
        fields = '__all__'
        read_only_fields = ['reviewer', 'reviewee']


class CreateRatingSerializer(serializers.Serializer):
    """Serializer for creating a rating."""
    
    service_type = serializers.ChoiceField(choices=['jam_rescue', 'breakdown', 'personal_driver'])
    service_id = serializers.UUIDField()
    rating = serializers.IntegerField(min_value=1, max_value=5)
    review_comment = serializers.CharField(max_length=500, required=False, allow_blank=True)
    
    # Optional detailed ratings
    professionalism_rating = serializers.IntegerField(min_value=1, max_value=5, required=False)
    communication_rating = serializers.IntegerField(min_value=1, max_value=5, required=False)
    cleanliness_rating = serializers.IntegerField(min_value=1, max_value=5, required=False)
    timeliness_rating = serializers.IntegerField(min_value=1, max_value=5, required=False)
    safety_rating = serializers.IntegerField(min_value=1, max_value=5, required=False)