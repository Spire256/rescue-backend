# ============================================================================
# FILE: apps/breakdown/views.py
# ============================================================================
"""Breakdown service views."""
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
from core.permissions import IsClient, IsProvider
from core.exceptions import NoProvidersAvailable, ServiceAlreadyActive
from .models import BreakdownService
from .serializers import (
    BreakdownServiceSerializer,
    CreateBreakdownRequestSerializer,
    CalculateBreakdownCostSerializer
)
from .pricing import calculate_breakdown_cost
from services.distance import calculate_distance
from apps.providers.models import TowOperatorProfile


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsClient])
def calculate_cost(request):
    """Calculate breakdown service cost before booking."""
    serializer = CalculateBreakdownCostSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    
    data = serializer.validated_data
    
    # Calculate distance
    distance = calculate_distance(
        (float(data['breakdown_location_lat']), float(data['breakdown_location_lng'])),
        (float(data['destination_lat']), float(data['destination_lng']))
    )
    
    # Calculate cost
    cost_details = calculate_breakdown_cost(data['vehicle_type'], distance)
    
    return Response(cost_details)


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsClient])
def create_breakdown_request(request):
    """Create new breakdown service request."""
    # Check for active service
    active_service = BreakdownService.objects.filter(
        client=request.user,
        status__in=['requested', 'matched', 'accepted', 'en_route', 'arrived', 'in_transit']
    ).first()
    
    if active_service:
        raise ServiceAlreadyActive()
    
    serializer = CreateBreakdownRequestSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    
    data = serializer.validated_data
    
    # Calculate distance
    distance = calculate_distance(
        (float(data['breakdown_location_lat']), float(data['breakdown_location_lng'])),
        (float(data['destination_lat']), float(data['destination_lng']))
    )
    
    # Calculate cost
    cost_details = calculate_breakdown_cost(data['vehicle_type'], distance)
    
    # Create service
    service = BreakdownService.objects.create(
        client=request.user,
        breakdown_reason=data['breakdown_reason'],
        vehicle_type=data['vehicle_type'],
        vehicle_make=data['vehicle_make'],
        vehicle_model=data['vehicle_model'],
        vehicle_plate_number=data['vehicle_plate_number'],
        breakdown_location_lat=data['breakdown_location_lat'],
        breakdown_location_lng=data['breakdown_location_lng'],
        breakdown_address=data['breakdown_address'],
        destination_lat=data['destination_lat'],
        destination_lng=data['destination_lng'],
        destination_address=data['destination_address'],
        distance_km=distance,
        recovery_method=data['recovery_method'],
        is_emergency=data['is_emergency'],
        base_fee=cost_details['base_fee'],
        per_km_rate=cost_details['per_km_rate'],
        total_cost=cost_details['total_cost'],
        deposit_amount=cost_details['deposit_required'],
        balance_amount=cost_details['balance_due'],
        status='requested'
    )
    
    # Find available operators
    available_operators = TowOperatorProfile.objects.filter(
        is_available=True,
        verification_status='approved',
        max_vehicle_capacity=data['vehicle_type'],
        location_lat__isnull=False,
        location_lng__isnull=False
    ).select_related('user')[:3]
    
    if not available_operators:
        service.status = 'cancelled'
        service.cancellation_reason = 'No operators available'
        service.save()
        raise NoProvidersAvailable()
    
    # Format operators for response
    operators = []
    for operator in available_operators:
        op_distance = calculate_distance(
            (float(operator.location_lat), float(operator.location_lng)),
            (float(data['breakdown_location_lat']), float(data['breakdown_location_lng']))
        )
        
        operators.append({
            'id': str(operator.user.id),
            'company_name': operator.company_name,
            'truck_type': operator.truck_type,
            'rating': float(operator.rating),
            'total_services': operator.total_services_completed,
            'distance_km': op_distance,
            'eta_minutes': int(op_distance * 4)  # Rough estimate
        })
    
    return Response({
        'service_id': service.id,
        'cost_details': cost_details,
        'available_operators': operators
    }, status=status.HTTP_201_CREATED)


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsClient])
def confirm_operator_selection(request, service_id):
    """Confirm selection of tow operator."""
    try:
        service = BreakdownService.objects.get(id=service_id, client=request.user)
    except BreakdownService.DoesNotExist:
        return Response({'error': 'Service not found'}, status=status.HTTP_404_NOT_FOUND)
    
    if service.status != 'requested':
        return Response(
            {'error': 'Service already assigned'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    operator_id = request.data.get('operator_id')
    
    try:
        operator = TowOperatorProfile.objects.get(user_id=operator_id, is_available=True)
    except TowOperatorProfile.DoesNotExist:
        return Response(
            {'error': 'Operator no longer available'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    # Assign operator
    service.tow_operator = operator.user
    service.status = 'matched'
    service.save()
    
    operator.is_available = False
    operator.save()
    
    return Response({
        'message': 'Operator assigned successfully',
        'service': BreakdownServiceSerializer(service).data
    })


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsProvider])
def accept_breakdown_service(request, service_id):
    """Operator accepts the breakdown service."""
    try:
        service = BreakdownService.objects.get(id=service_id, tow_operator=request.user)
    except BreakdownService.DoesNotExist:
        return Response({'error': 'Service not found'}, status=status.HTTP_404_NOT_FOUND)
    
    if service.status != 'matched':
        return Response(
            {'error': 'Service cannot be accepted at this stage'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    service.status = 'accepted'
    service.accepted_at = timezone.now()
    service.save()
    
    return Response({'message': 'Service accepted'})


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsProvider])
def mark_en_route(request, service_id):
    """Mark that operator is en route to breakdown location."""
    try:
        service = BreakdownService.objects.get(id=service_id, tow_operator=request.user)
    except BreakdownService.DoesNotExist:
        return Response({'error': 'Service not found'}, status=status.HTTP_404_NOT_FOUND)
    
    service.status = 'en_route'
    service.save()
    
    return Response({'message': 'Marked as en route'})


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsProvider])
def mark_arrived_at_breakdown(request, service_id):
    """Mark that operator has arrived at breakdown location."""
    try:
        service = BreakdownService.objects.get(id=service_id, tow_operator=request.user)
    except BreakdownService.DoesNotExist:
        return Response({'error': 'Service not found'}, status=status.HTTP_404_NOT_FOUND)
    
    service.status = 'arrived'
    service.arrived_at = timezone.now()
    service.save()
    
    return Response({'message': 'Marked as arrived'})


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsProvider])
def upload_vehicle_photos(request, service_id):
    """Upload vehicle condition photos."""
    try:
        service = BreakdownService.objects.get(id=service_id, tow_operator=request.user)
    except BreakdownService.DoesNotExist:
        return Response({'error': 'Service not found'}, status=status.HTTP_404_NOT_FOUND)
    
    photo_type = request.data.get('photo_type')  # 'before' or 'after'
    photos = request.data.get('photos', [])  # List of photo URLs
    
    if photo_type == 'before':
        service.vehicle_condition_photos_before = photos
    elif photo_type == 'after':
        service.vehicle_condition_photos_after = photos
    else:
        return Response({'error': 'Invalid photo type'}, status=status.HTTP_400_BAD_REQUEST)
    
    service.save()
    
    return Response({'message': 'Photos uploaded successfully'})


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsProvider])
def mark_vehicle_delivered(request, service_id):
    """Mark that vehicle has been delivered to destination."""
    try:
        service = BreakdownService.objects.get(id=service_id, tow_operator=request.user)
    except BreakdownService.DoesNotExist:
        return Response({'error': 'Service not found'}, status=status.HTTP_404_NOT_FOUND)
    
    service.status = 'delivered'
    service.delivered_at = timezone.now()
    service.save()
    
    return Response({
        'message': 'Vehicle marked as delivered',
        'balance_due': float(service.balance_amount)
    })


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def complete_breakdown_service(request, service_id):
    """Complete breakdown service after payment."""
    try:
        service = BreakdownService.objects.get(id=service_id)
    except BreakdownService.DoesNotExist:
        return Response({'error': 'Service not found'}, status=status.HTTP_404_NOT_FOUND)
    
    # Check authorization
    if service.client != request.user and service.tow_operator != request.user:
        return Response({'error': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
    
    # Check if balance is paid
    if not service.balance_paid:
        return Response(
            {'error': 'Balance payment required'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    service.status = 'completed'
    service.completed_at = timezone.now()
    service.calculate_earnings_split()
    
    # Make operator available
    if service.tow_operator:
        operator_profile = service.tow_operator.tow_operator_profile
        operator_profile.is_available = True
        operator_profile.total_services_completed += 1
        operator_profile.save()
    
    return Response({
        'message': 'Service completed successfully',
        'service': BreakdownServiceSerializer(service).data
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_breakdown_history(request):
    """Get user's breakdown service history."""
    if request.user.user_type == 'client':
        services = BreakdownService.objects.filter(client=request.user)
    elif hasattr(request.user, 'tow_operator_profile'):
        services = BreakdownService.objects.filter(tow_operator=request.user)
    else:
        return Response({'error': 'Invalid user type'}, status=status.HTTP_400_BAD_REQUEST)
    
    services = services.order_by('-created_at')
    serializer = BreakdownServiceSerializer(services, many=True)
    
    return Response(serializer.data)