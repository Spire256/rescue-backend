# ============================================================================
# FILE: apps/disputes/views.py
# ============================================================================
"""Dispute views."""
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
from datetime import timedelta
from core.permissions import IsOperationsManager, IsSuperAdmin
from .models import Dispute
from .serializers import DisputeSerializer, CreateDisputeSerializer


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_dispute(request):
    """Create a new dispute."""
    serializer = CreateDisputeSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    
    data = serializer.validated_data
    service_type = data['service_type']
    service_id = data['service_id']
    
    # Get service and determine the other party
    filed_against = None
    
    if service_type == 'jam_rescue':
        from apps.jam_rescue.models import JamRescueService
        try:
            service = JamRescueService.objects.get(id=service_id)
            if service.client == request.user:
                filed_against = service.motorcycle_rider  # Or car_driver
            elif service.motorcycle_rider == request.user:
                filed_against = service.client
            elif service.car_driver == request.user:
                filed_against = service.client
        except JamRescueService.DoesNotExist:
            return Response({'error': 'Service not found'}, status=status.HTTP_404_NOT_FOUND)
    
    elif service_type == 'breakdown':
        from apps.breakdown.models import BreakdownService
        try:
            service = BreakdownService.objects.get(id=service_id)
            if service.client == request.user:
                filed_against = service.tow_operator
            elif service.tow_operator == request.user:
                filed_against = service.client
        except BreakdownService.DoesNotExist:
            return Response({'error': 'Service not found'}, status=status.HTTP_404_NOT_FOUND)
    
    else:  # personal_driver
        from apps.personal_driver.models import PersonalDriverContract
        try:
            service = PersonalDriverContract.objects.get(id=service_id)
            if service.client == request.user:
                filed_against = service.driver.user
            elif service.driver.user == request.user:
                filed_against = service.client
        except PersonalDriverContract.DoesNotExist:
            return Response({'error': 'Contract not found'}, status=status.HTTP_404_NOT_FOUND)
    
    # Create dispute
    dispute = Dispute.objects.create(
        service_type=service_type,
        service_id=service_id,
        filed_by=request.user,
        filed_against=filed_against,
        dispute_type=data['dispute_type'],
        description=data['description'],
        evidence_urls=data.get('evidence_urls', []),
        status='submitted',
        appeal_deadline=timezone.now() + timedelta(days=7)
    )
    
    return Response({
        'message': 'Dispute filed successfully',
        'dispute': DisputeSerializer(dispute).data
    }, status=status.HTTP_201_CREATED)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_my_disputes(request):
    """Get disputes filed by or against current user."""
    from django.db.models import Q
    
    disputes = Dispute.objects.filter(
        Q(filed_by=request.user) | Q(filed_against=request.user)
    ).order_by('-created_at')
    
    serializer = DisputeSerializer(disputes, many=True)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsOperationsManager])
def review_dispute(request, dispute_id):
    """Operations Manager reviews a dispute."""
    try:
        dispute = Dispute.objects.get(id=dispute_id)
    except Dispute.DoesNotExist:
        return Response({'error': 'Dispute not found'}, status=status.HTTP_404_NOT_FOUND)
    
    if dispute.status != 'submitted':
        return Response(
            {'error': 'Dispute already reviewed'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    dispute.status = 'under_review'
    dispute.assigned_to_admin = request.user
    dispute.reviewed_at = timezone.now()
    dispute.save()
    
    return Response({'message': 'Dispute review started'})


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsOperationsManager])
def resolve_dispute(request, dispute_id):
    """Operations Manager resolves a dispute."""
    try:
        dispute = Dispute.objects.get(id=dispute_id)
    except Dispute.DoesNotExist:
        return Response({'error': 'Dispute not found'}, status=status.HTTP_404_NOT_FOUND)
    
    resolution = request.data.get('resolution')
    resolution_action = request.data.get('resolution_action')
    
    dispute.status = 'resolved'
    dispute.resolution = resolution
    dispute.resolution_action = resolution_action
    dispute.resolved_at = timezone.now()
    dispute.save()
    
    # TODO: Send notifications to both parties
    
    return Response({'message': 'Dispute resolved successfully'})


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def appeal_dispute(request, dispute_id):
    """Appeal a dispute resolution."""
    try:
        dispute = Dispute.objects.get(id=dispute_id)
    except Dispute.DoesNotExist:
        return Response({'error': 'Dispute not found'}, status=status.HTTP_404_NOT_FOUND)
    
    if dispute.status != 'resolved':
        return Response(
            {'error': 'Can only appeal resolved disputes'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    if timezone.now() > dispute.appeal_deadline:
        return Response(
            {'error': 'Appeal deadline has passed'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    dispute.status = 'appealed'
    dispute.appealed_at = timezone.now()
    dispute.appeal_reason = request.data.get('reason', '')
    dispute.save()
    
    return Response({'message': 'Appeal submitted successfully'})