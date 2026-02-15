# ============================================================================
# FILE: apps/jam_rescue/views.py
# ============================================================================
"""Jam Rescue views."""
from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
from core.permissions import IsClient, IsProvider
from core.utils import generate_verification_code
from core.exceptions import NoProvidersAvailable, ServiceAlreadyActive
from .models import JamRescueService
from .serializers import (
    JamRescueServiceSerializer,
    CreateJamRescueSerializer,
    CalculateFareSerializer,
    AcceptServiceSerializer,
    VerifyClientSerializer
)
from .pricing import calculate_jam_rescue_fare
from .matching import find_available_teams, assign_team_to_service
from services.distance import calculate_distance


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsClient])
def calculate_fare(request):
    """Calculate fare before booking."""
    serializer = CalculateFareSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    
    data = serializer.validated_data
    
    # Calculate distance
    distance = calculate_distance(
        (float(data['pickup_lat']), float(data['pickup_lng'])),
        (float(data['dropoff_lat']), float(data['dropoff_lng']))
    )
    
    # Add waypoints distance if any
    if data.get('waypoints'):
        # Calculate additional distance for waypoints
        pass
    
    # Calculate fare
    fare_details = calculate_jam_rescue_fare(distance)
    
    return Response(fare_details)


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsClient])
def create_jam_rescue_request(request):
    """Create new Jam Rescue request."""
    # Check if client has active service
    active_service = JamRescueService.objects.filter(
        client=request.user,
        status__in=['requested', 'matched', 'accepted', 'in_progress', 'rider_arrived']
    ).first()
    
    if active_service:
        raise ServiceAlreadyActive()
    
    serializer = CreateJamRescueSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    
    data = serializer.validated_data
    
    # Calculate distance
    distance = calculate_distance(
        (float(data['pickup_lat']), float(data['pickup_lng'])),
        (float(data['dropoff_lat']), float(data['dropoff_lng']))
    )
    
    # Calculate fare
    is_raining = request.data.get('is_raining', False)
    fare_details = calculate_jam_rescue_fare(distance, is_raining)
    
    # Create service
    service = JamRescueService.objects.create(
        client=request.user,
        pickup_lat=data['pickup_lat'],
        pickup_lng=data['pickup_lng'],
        pickup_address=data['pickup_address'],
        dropoff_lat=data['dropoff_lat'],
        dropoff_lng=data['dropoff_lng'],
        dropoff_address=data['dropoff_address'],
        waypoints=data.get('waypoints', []),
        distance_km=distance,
        client_vehicle_make=data['client_vehicle_make'],
        client_vehicle_model=data['client_vehicle_model'],
        client_vehicle_plate=data['client_vehicle_plate'],
        payment_method=data['payment_method'],
        special_instructions=data.get('special_instructions', ''),
        verification_code=generate_verification_code(),
        base_fee=fare_details['base_fee'],
        per_km_rate=fare_details['per_km_rate'],
        subtotal=fare_details['subtotal'],
        peak_hour_surcharge=fare_details['peak_hour_surcharge'],
        night_time_surcharge=fare_details['night_time_surcharge'],
        weather_surcharge=fare_details['weather_surcharge'],
        total_fare=fare_details['total_fare'],
        status='requested'
    )
    
    # Find available teams
    teams = find_available_teams(
        (float(data['pickup_lat']), float(data['pickup_lng']))
    )
    
    if not teams:
        service.status = 'cancelled'
        service.cancellation_reason = 'No providers available'
        service.save()
        raise NoProvidersAvailable()
    
    # Format teams for response
    available_teams = []
    for team in teams:
        available_teams.append({
            'rider': {
                'id': str(team['rider'].user.id),
                'first_name': team['rider'].user.first_name,
                'rating': float(team['rider'].rating),
                'total_rides': team['rider'].total_services_completed,
                'plate_number': team['rider'].motorcycle_plate_number,
                'eta_minutes': team['rider_eta']
            },
            'driver': {
                'id': str(team['driver'].user.id),
                'first_name': team['driver'].user.first_name,
                'rating': float(team['driver'].rating),
                'total_rides': team['driver'].total_services_completed,
                'eta_minutes': team['driver_eta']
            },
            'avg_rating': team['avg_rating'],
            'avg_eta': (team['rider_eta'] + team['driver_eta']) // 2
        })
    
    return Response({
        'service_id': service.id,
        'fare_details': fare_details,
        'available_teams': available_teams,
        'verification_code': service.verification_code
    }, status=status.HTTP_201_CREATED)


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsClient])
def confirm_team_selection(request, service_id):
    """Confirm selection of rider and driver team."""
    try:
        service = JamRescueService.objects.get(id=service_id, client=request.user)
    except JamRescueService.DoesNotExist:
        return Response({'error': 'Service not found'}, status=status.HTTP_404_NOT_FOUND)
    
    if service.status != 'requested':
        return Response(
            {'error': 'Service already assigned or completed'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    rider_id = request.data.get('rider_id')
    driver_id = request.data.get('driver_id')
    
    from apps.providers.models import MotorcycleRiderProfile, CarDriverProfile
    
    try:
        rider = MotorcycleRiderProfile.objects.get(user_id=rider_id, is_available=True)
        driver = CarDriverProfile.objects.get(user_id=driver_id, is_available=True)
    except (MotorcycleRiderProfile.DoesNotExist, CarDriverProfile.DoesNotExist):
        return Response(
            {'error': 'Selected providers no longer available'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    # Assign team
    assign_team_to_service(service, rider, driver)
    
    # TODO: Send notifications to providers
    
    return Response({
        'message': 'Team assigned successfully',
        'service': JamRescueServiceSerializer(service).data
    })


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsProvider])
def accept_service(request, service_id):
    """Provider accepts the service."""
    try:
        service = JamRescueService.objects.get(id=service_id)
    except JamRescueService.DoesNotExist:
        return Response({'error': 'Service not found'}, status=status.HTTP_404_NOT_FOUND)
    
    user = request.user
    
    # Check if user is assigned to this service
    if service.motorcycle_rider != user and service.car_driver != user:
        return Response(
            {'error': 'You are not assigned to this service'},
            status=status.HTTP_403_FORBIDDEN
        )
    
    if service.status != 'matched':
        return Response(
            {'error': 'Service cannot be accepted at this stage'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    service.status = 'accepted'
    service.accepted_at = timezone.now()
    service.save()
    
    return Response({
        'message': 'Service accepted',
        'service': JamRescueServiceSerializer(service).data
    })


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsProvider])
def start_service(request, service_id):
    """Start the service (rider picks up client)."""
    try:
        service = JamRescueService.objects.get(id=service_id, motorcycle_rider=request.user)
    except JamRescueService.DoesNotExist:
        return Response({'error': 'Service not found'}, status=status.HTTP_404_NOT_FOUND)
    
    if service.status != 'accepted':
        return Response(
            {'error': 'Service must be accepted first'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    service.status = 'in_progress'
    service.started_at = timezone.now()
    service.save()
    
    return Response({'message': 'Service started'})


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsProvider])
def verify_client_code(request, service_id):
    """Verify client's verification code."""
    serializer = VerifyClientSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    
    try:
        service = JamRescueService.objects.get(id=service_id)
    except JamRescueService.DoesNotExist:
        return Response({'error': 'Service not found'}, status=status.HTTP_404_NOT_FOUND)
    
    if service.verification_code != serializer.validated_data['verification_code']:
        return Response(
            {'error': 'Invalid verification code'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    return Response({'message': 'Code verified successfully'})


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsProvider])
def mark_arrived(request, service_id):
    """Mark that rider has arrived at pickup."""
    try:
        service = JamRescueService.objects.get(id=service_id, motorcycle_rider=request.user)
    except JamRescueService.DoesNotExist:
        return Response({'error': 'Service not found'}, status=status.HTTP_404_NOT_FOUND)
    
    service.status = 'rider_arrived'
    service.rider_arrived_at = timezone.now()
    service.save()
    
    return Response({'message': 'Marked as arrived'})


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsProvider])
def mark_vehicle_delivered(request, service_id):
    """Mark that car driver has delivered the vehicle."""
    try:
        service = JamRescueService.objects.get(id=service_id, car_driver=request.user)
    except JamRescueService.DoesNotExist:
        return Response({'error': 'Service not found'}, status=status.HTTP_404_NOT_FOUND)
    
    service.status = 'vehicle_delivered'
    service.vehicle_delivered_at = timezone.now()
    service.save()
    
    return Response({'message': 'Vehicle marked as delivered'})


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def complete_service(request, service_id):
    """Complete the service."""
    try:
        service = JamRescueService.objects.get(id=service_id)
    except JamRescueService.DoesNotExist:
        return Response({'error': 'Service not found'}, status=status.HTTP_404_NOT_FOUND)
    
    # Only client or providers can complete
    if service.client != request.user and service.motorcycle_rider != request.user:
        return Response(
            {'error': 'Unauthorized'},
            status=status.HTTP_403_FORBIDDEN
        )
    
    service.status = 'completed'
    service.completed_at = timezone.now()
    service.payment_status = 'completed'
    
    # Calculate earnings split
    service.calculate_earnings_split()
    
    # Make providers available again
    if service.motorcycle_rider:
        rider_profile = service.motorcycle_rider.motorcycle_rider_profile
        rider_profile.is_available = True
        rider_profile.total_services_completed += 1
        rider_profile.save()
    
    if service.car_driver:
        driver_profile = service.car_driver.car_driver_profile
        driver_profile.is_available = True
        driver_profile.total_services_completed += 1
        driver_profile.save()
    
    service.save()
    
    return Response({
        'message': 'Service completed successfully',
        'service': JamRescueServiceSerializer(service).data
    })


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def cancel_service(request, service_id):
    """Cancel a service."""
    try:
        service = JamRescueService.objects.get(id=service_id)
    except JamRescueService.DoesNotExist:
        return Response({'error': 'Service not found'}, status=status.HTTP_404_NOT_FOUND)
    
    # Check authorization
    if service.client != request.user and service.motorcycle_rider != request.user and service.car_driver != request.user:
        return Response({'error': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
    
    # Check if cancellation is allowed
    if service.status in ['completed', 'cancelled']:
        return Response(
            {'error': 'Service already completed or cancelled'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    service.status = 'cancelled'
    service.cancelled_at = timezone.now()
    service.cancelled_by = request.user.user_type
    service.cancellation_reason = request.data.get('reason', '')
    service.save()
    
    # Make providers available again
    if service.motorcycle_rider:
        rider_profile = service.motorcycle_rider.motorcycle_rider_profile
        rider_profile.is_available = True
        rider_profile.save()
    
    if service.car_driver:
        driver_profile = service.car_driver.car_driver_profile
        driver_profile.is_available = True
        driver_profile.save()
    
    # TODO: Calculate cancellation fees
    
    return Response({'message': 'Service cancelled'})


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsClient])
def get_active_service(request):
    """Get client's active service."""
    service = JamRescueService.objects.filter(
        client=request.user,
        status__in=['requested', 'matched', 'accepted', 'in_progress', 'rider_arrived', 'vehicle_delivered']
    ).first()
    
    if not service:
        return Response({'message': 'No active service'}, status=status.HTTP_404_NOT_FOUND)
    
    return Response(JamRescueServiceSerializer(service).data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_service_history(request):
    """Get user's service history."""
    if request.user.user_type == 'client':
        services = JamRescueService.objects.filter(client=request.user)
    elif hasattr(request.user, 'motorcycle_rider_profile'):
        services = JamRescueService.objects.filter(motorcycle_rider=request.user)
    elif hasattr(request.user, 'car_driver_profile'):
        services = JamRescueService.objects.filter(car_driver=request.user)
    else:
        return Response({'error': 'Invalid user type'}, status=status.HTTP_400_BAD_REQUEST)
    
    services = services.order_by('-created_at')
    serializer = JamRescueServiceSerializer(services, many=True)
    
    return Response(serializer.data)
