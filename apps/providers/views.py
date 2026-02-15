# ============================================================================
# FILE: apps/providers/views.py
# ============================================================================
"""Provider views."""
from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
from core.permissions import IsProvider, IsOperationsManager
from .models import (
    MotorcycleRiderProfile,
    CarDriverProfile,
    TowOperatorProfile,
    PersonalDriverProfile
)
from .serializers import (
    MotorcycleRiderProfileSerializer,
    CarDriverProfileSerializer,
    TowOperatorProfileSerializer,
    PersonalDriverProfileSerializer,
    ProviderAvailabilitySerializer
)


class MotorcycleRiderProfileView(generics.RetrieveUpdateAPIView):
    """Get and update motorcycle rider profile."""
    
    serializer_class = MotorcycleRiderProfileSerializer
    permission_classes = [IsAuthenticated, IsProvider]
    
    def get_object(self):
        return self.request.user.motorcycle_rider_profile


class CarDriverProfileView(generics.RetrieveUpdateAPIView):
    """Get and update car driver profile."""
    
    serializer_class = CarDriverProfileSerializer
    permission_classes = [IsAuthenticated, IsProvider]
    
    def get_object(self):
        return self.request.user.car_driver_profile


class TowOperatorProfileView(generics.RetrieveUpdateAPIView):
    """Get and update tow operator profile."""
    
    serializer_class = TowOperatorProfileSerializer
    permission_classes = [IsAuthenticated, IsProvider]
    
    def get_object(self):
        return self.request.user.tow_operator_profile


class PersonalDriverProfileView(generics.RetrieveUpdateAPIView):
    """Get and update personal driver profile."""
    
    serializer_class = PersonalDriverProfileSerializer
    permission_classes = [IsAuthenticated, IsProvider]
    
    def get_object(self):
        return self.request.user.personal_driver_profile


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsProvider])
def toggle_availability(request):
    """Toggle provider availability status."""
    serializer = ProviderAvailabilitySerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    
    user = request.user
    is_available = serializer.validated_data['is_available']
    
    # Get provider profile based on user type
    profile = None
    if hasattr(user, 'motorcycle_rider_profile'):
        profile = user.motorcycle_rider_profile
    elif hasattr(user, 'car_driver_profile'):
        profile = user.car_driver_profile
    elif hasattr(user, 'tow_operator_profile'):
        profile = user.tow_operator_profile
    
    if not profile:
        return Response(
            {'error': 'Provider profile not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    profile.is_available = is_available
    
    # Update location if going online
    if is_available:
        profile.location_lat = serializer.validated_data.get('location_lat')
        profile.location_lng = serializer.validated_data.get('location_lng')
        profile.last_location_update = timezone.now()
    
    profile.save()
    
    return Response({
        'message': f'Availability set to {"online" if is_available else "offline"}',
        'is_available': is_available
    })


@api_view(['PUT'])
@permission_classes([IsAuthenticated, IsProvider])
def update_location(request):
    """Update provider's current location."""
    lat = request.data.get('latitude')
    lng = request.data.get('longitude')
    
    if not lat or not lng:
        return Response(
            {'error': 'Latitude and longitude required'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    user = request.user
    profile = None
    
    if hasattr(user, 'motorcycle_rider_profile'):
        profile = user.motorcycle_rider_profile
    elif hasattr(user, 'car_driver_profile'):
        profile = user.car_driver_profile
    elif hasattr(user, 'tow_operator_profile'):
        profile = user.tow_operator_profile
    
    if profile:
        profile.location_lat = lat
        profile.location_lng = lng
        profile.last_location_update = timezone.now()
        profile.save()
        
        return Response({'message': 'Location updated successfully'})
    
    return Response(
        {'error': 'Provider profile not found'},
        status=status.HTTP_404_NOT_FOUND
    )


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def nearby_requests(request):
    """Get nearby service requests for provider."""
    # This will be implemented in jam_rescue and breakdown apps
    return Response({
        'message': 'Nearby requests endpoint',
        'requests': []
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsProvider])
def earnings_summary(request):
    """Get provider earnings summary."""
    # This will be implemented in payments app
    return Response({
        'today': 0,
        'this_week': 0,
        'this_month': 0,
        'pending_payout': 0
    })

