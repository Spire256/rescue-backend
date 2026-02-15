# ============================================================================
# FILE: apps/ratings/views.py
# ============================================================================
"""Rating views."""
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Rating
from .serializers import RatingSerializer, CreateRatingSerializer


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_rating(request):
    """Create a rating for a completed service."""
    serializer = CreateRatingSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    
    data = serializer.validated_data
    service_type = data['service_type']
    service_id = data['service_id']
    
    # Get service and determine reviewee
    reviewee = None
    
    if service_type == 'jam_rescue':
        from apps.jam_rescue.models import JamRescueService
        try:
            service = JamRescueService.objects.get(id=service_id)
            if service.client == request.user:
                # Client rating providers
                reviewee = service.motorcycle_rider  # Or could rate both
            elif service.motorcycle_rider == request.user or service.car_driver == request.user:
                # Provider rating client
                reviewee = service.client
            else:
                return Response({'error': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
        except JamRescueService.DoesNotExist:
            return Response({'error': 'Service not found'}, status=status.HTTP_404_NOT_FOUND)
    
    elif service_type == 'breakdown':
        from apps.breakdown.models import BreakdownService
        try:
            service = BreakdownService.objects.get(id=service_id)
            if service.client == request.user:
                reviewee = service.tow_operator
            elif service.tow_operator == request.user:
                reviewee = service.client
            else:
                return Response({'error': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
        except BreakdownService.DoesNotExist:
            return Response({'error': 'Service not found'}, status=status.HTTP_404_NOT_FOUND)
    
    else:  # personal_driver
        from apps.personal_driver.models import PersonalDriverContract
        try:
            service = PersonalDriverContract.objects.get(id=service_id)
            if service.client == request.user:
                reviewee = service.driver.user
            elif service.driver.user == request.user:
                reviewee = service.client
            else:
                return Response({'error': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
        except PersonalDriverContract.DoesNotExist:
            return Response({'error': 'Contract not found'}, status=status.HTTP_404_NOT_FOUND)
    
    # Check if already rated
    existing_rating = Rating.objects.filter(
        service_type=service_type,
        service_id=service_id,
        reviewer=request.user
    ).first()
    
    if existing_rating:
        return Response(
            {'error': 'You have already rated this service'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    # Create rating
    rating = Rating.objects.create(
        service_type=service_type,
        service_id=service_id,
        reviewer=request.user,
        reviewee=reviewee,
        rating=data['rating'],
        review_comment=data.get('review_comment', ''),
        professionalism_rating=data.get('professionalism_rating'),
        communication_rating=data.get('communication_rating'),
        cleanliness_rating=data.get('cleanliness_rating'),
        timeliness_rating=data.get('timeliness_rating'),
        safety_rating=data.get('safety_rating')
    )
    
    # Update reviewee's average rating
    rating.update_reviewee_rating()
    
    return Response({
        'message': 'Rating submitted successfully',
        'rating': RatingSerializer(rating).data
    }, status=status.HTTP_201_CREATED)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_user_ratings(request, user_id):
    """Get ratings received by a user."""
    ratings = Rating.objects.filter(reviewee_id=user_id).order_by('-created_at')
    serializer = RatingSerializer(ratings, many=True)
    
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_my_ratings_given(request):
    """Get ratings given by current user."""
    ratings = Rating.objects.filter(reviewer=request.user).order_by('-created_at')
    serializer = RatingSerializer(ratings, many=True)
    
    return Response(serializer.data)
