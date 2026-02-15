# ============================================================================
# FILE: apps/admin_panel/views.py
# ============================================================================
"""Admin panel views."""
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from core.permissions import IsAdmin, IsSuperAdmin, IsOperationsManager


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsAdmin])
def admin_dashboard_stats(request):
    """Get dashboard statistics for admin."""
    from apps.jam_rescue.models import JamRescueService
    from apps.breakdown.models import BreakdownService
    from apps.personal_driver.models import PersonalDriverContract
    from apps.providers.models import (
        MotorcycleRiderProfile,
        CarDriverProfile,
        TowOperatorProfile,
        PersonalDriverProfile
    )
    from django.db.models import Sum, Count
    from datetime import datetime, timedelta
    
    today = datetime.now().date()
    week_ago = today - timedelta(days=7)
    month_ago = today - timedelta(days=30)
    
    # Active services
    active_jam_rescue = JamRescueService.objects.filter(
        status__in=['requested', 'matched', 'accepted', 'in_progress']
    ).count()
    
    active_breakdown = BreakdownService.objects.filter(
        status__in=['requested', 'matched', 'accepted', 'en_route', 'arrived']
    ).count()
    
    active_contracts = PersonalDriverContract.objects.filter(
        status='active'
    ).count()
    
    # Revenue
    today_revenue = JamRescueService.objects.filter(
        completed_at__date=today,
        status='completed'
    ).aggregate(total=Sum('total_fare'))['total'] or 0
    
    # Providers
    pending_verifications = (
        MotorcycleRiderProfile.objects.filter(verification_status='pending').count() +
        CarDriverProfile.objects.filter(verification_status='pending').count() +
        TowOperatorProfile.objects.filter(verification_status='pending').count() +
        PersonalDriverProfile.objects.filter(verification_status='pending').count()
    )
    
    stats = {
        'active_services': {
            'jam_rescue': active_jam_rescue,
            'breakdown': active_breakdown,
            'contracts': active_contracts,
            'total': active_jam_rescue + active_breakdown + active_contracts
        },
        'revenue': {
            'today': float(today_revenue),
            'this_week': 0,  # TODO: Calculate
            'this_month': 0  # TODO: Calculate
        },
        'providers': {
            'pending_verifications': pending_verifications,
            'total_riders': MotorcycleRiderProfile.objects.count(),
            'total_drivers': CarDriverProfile.objects.count(),
            'total_operators': TowOperatorProfile.objects.count()
        }
    }
    
    return Response(stats)


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsOperationsManager])
def verify_provider_documents(request, provider_id):
    """Verify provider documents (Operations Manager)."""
    action = request.data.get('action')  # 'approve' or 'reject'
    provider_type = request.data.get('provider_type')  # 'rider', 'driver', 'operator', 'personal_driver'
    rejection_reason = request.data.get('rejection_reason', '')
    
    from apps.providers.models import (
        MotorcycleRiderProfile,
        CarDriverProfile,
        TowOperatorProfile,
        PersonalDriverProfile
    )
    
    # Get provider based on type
    profile = None
    if provider_type == 'rider':
        profile = MotorcycleRiderProfile.objects.filter(id=provider_id).first()
    elif provider_type == 'driver':
        profile = CarDriverProfile.objects.filter(id=provider_id).first()
    elif provider_type == 'operator':
        profile = TowOperatorProfile.objects.filter(id=provider_id).first()
    elif provider_type == 'personal_driver':
        profile = PersonalDriverProfile.objects.filter(id=provider_id).first()
    
    if not profile:
        return Response({'error': 'Provider not found'}, status=status.HTTP_404_NOT_FOUND)
    
    if action == 'approve':
        profile.verification_status = 'approved'
        profile.rejection_reason = ''
    elif action == 'reject':
        profile.verification_status = 'rejected'
        profile.rejection_reason = rejection_reason
    else:
        return Response({'error': 'Invalid action'}, status=status.HTTP_400_BAD_REQUEST)
    
    profile.save()
    
    return Response({
        'message': f'Provider {action}d successfully',
        'verification_status': profile.verification_status
    })