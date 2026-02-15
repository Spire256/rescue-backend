# ============================================================================
# FILE: apps/personal_driver/views.py
# ============================================================================
"""Personal driver service views."""
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
from datetime import timedelta
from core.permissions import IsClient, IsProvider, IsOperationsManager
from .models import PersonalDriverContract
from .serializers import (
    PersonalDriverContractSerializer,
    CreateDriverContractSerializer,
    CalculateDriverCostSerializer
)
from .pricing import calculate_driver_contract_cost
from .matching import find_available_drivers, assign_driver_to_contract
from apps.providers.models import PersonalDriverProfile


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsClient])
def calculate_contract_cost(request):
    """Calculate driver contract cost before booking."""
    serializer = CalculateDriverCostSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    
    data = serializer.validated_data
    cost_details = calculate_driver_contract_cost(
        data['duration_type'],
        data['duration_value']
    )
    
    return Response(cost_details)


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsClient])
def browse_drivers(request):
    """Browse available personal drivers."""
    license_class = request.query_params.get('license_class')
    experience_years = request.query_params.get('experience_years')
    
    if experience_years:
        experience_years = int(experience_years)
    
    drivers = find_available_drivers(license_class, experience_years)
    
    driver_list = []
    for driver in drivers:
        driver_list.append({
            'id': str(driver.id),
            'user_id': str(driver.user.id),
            'first_name': driver.user.first_name,
            'years_of_experience': driver.years_of_experience,
            'age': driver.age,
            'rating': float(driver.rating),
            'total_contracts': driver.total_contracts_completed,
            'license_classes': driver.license_classes,
            'specializations': driver.specializations,
            'languages_spoken': driver.languages_spoken
        })
    
    return Response({'drivers': driver_list})


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsClient])
def get_driver_details(request, driver_id):
    """Get detailed information about a driver."""
    try:
        driver = PersonalDriverProfile.objects.get(id=driver_id)
    except PersonalDriverProfile.DoesNotExist:
        return Response({'error': 'Driver not found'}, status=status.HTTP_404_NOT_FOUND)
    
    from apps.providers.serializers import PersonalDriverProfileSerializer
    return Response(PersonalDriverProfileSerializer(driver).data)


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsClient])
def create_driver_contract(request):
    """Create new personal driver contract."""
    serializer = CreateDriverContractSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    
    data = serializer.validated_data
    
    # Get driver
    try:
        driver = PersonalDriverProfile.objects.get(id=data['driver_id'], is_available=True)
    except PersonalDriverProfile.DoesNotExist:
        return Response(
            {'error': 'Driver not available'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    # Calculate cost
    cost_details = calculate_driver_contract_cost(
        data['duration_type'],
        data['duration_value']
    )
    
    # Calculate end date
    start_date = data['start_date']
    if data['duration_type'] == 'daily':
        end_date = start_date + timedelta(days=data['duration_value'])
    elif data['duration_type'] == 'weekly':
        end_date = start_date + timedelta(weeks=data['duration_value'])
    else:  # monthly
        end_date = start_date + timedelta(days=data['duration_value'] * 30)
    
    # Create contract
    contract = PersonalDriverContract.objects.create(
        client=request.user,
        driver=driver,
        contract_number='',  # Will be generated
        client_vehicle_type=data['client_vehicle_type'],
        client_vehicle_make=data['client_vehicle_make'],
        client_vehicle_model=data['client_vehicle_model'],
        client_vehicle_plate=data['client_vehicle_plate'],
        duration_type=data['duration_type'],
        duration_value=data['duration_value'],
        start_date=start_date,
        end_date=end_date,
        working_hours_per_day=data.get('working_hours_per_day', 8),
        working_days_per_week=data.get('working_days_per_week', 6),
        rest_day=data['rest_day'],
        base_rate=cost_details['base_rate'],
        total_contract_value=cost_details['total_contract_value'],
        deposit_amount=cost_details['deposit_required'],
        balance_amount=cost_details['balance_due'],
        balance_payment_schedule='weekly' if data['duration_type'] in ['daily', 'weekly'] else 'monthly',
        driver_monthly_salary=cost_details.get('driver_receives', 800000),
        interview_requested=data.get('interview_requested', False),
        status='pending'
    )
    
    # Generate contract number
    contract.contract_number = contract.generate_contract_number()
    contract.calculate_commission()
    
    return Response({
        'message': 'Contract created successfully',
        'contract': PersonalDriverContractSerializer(contract).data,
        'cost_details': cost_details
    }, status=status.HTTP_201_CREATED)


@api_view(['POST'])
@permission_classes([IsAuthenticated, IsOperationsManager])
def approve_contract(request, contract_id):
    """Operations Manager approves driver contract."""
    try:
        contract = PersonalDriverContract.objects.get(id=contract_id)
    except PersonalDriverContract.DoesNotExist:
        return Response({'error': 'Contract not found'}, status=status.HTTP_404_NOT_FOUND)
    
    if contract.status != 'pending':
        return Response(
            {'error': 'Contract not in pending status'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    contract.status = 'active'
    contract.started_at = timezone.now()
    contract.save()
    
    # Mark driver as unavailable
    contract.driver.is_available = False
    contract.driver.save()
    
    return Response({'message': 'Contract approved and activated'})


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def complete_contract(request, contract_id):
    """Complete a driver contract."""
    try:
        contract = PersonalDriverContract.objects.get(id=contract_id)
    except PersonalDriverContract.DoesNotExist:
        return Response({'error': 'Contract not found'}, status=status.HTTP_404_NOT_FOUND)
    
    # Check authorization
    if contract.client != request.user and not request.user.user_type == 'admin':
        return Response({'error': 'Unauthorized'}, status=status.HTTP_403_FORBIDDEN)
    
    contract.status = 'completed'
    contract.completed_at = timezone.now()
    contract.save()
    
    # Make driver available again
    contract.driver.is_available = True
    contract.driver.total_contracts_completed += 1
    contract.driver.save()
    
    return Response({'message': 'Contract completed successfully'})


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_contract_history(request):
    """Get user's contract history."""
    if request.user.user_type == 'client':
        contracts = PersonalDriverContract.objects.filter(client=request.user)
    elif hasattr(request.user, 'personal_driver_profile'):
        contracts = PersonalDriverContract.objects.filter(
            driver=request.user.personal_driver_profile
        )
    else:
        return Response({'error': 'Invalid user type'}, status=status.HTTP_400_BAD_REQUEST)
    
    contracts = contracts.order_by('-created_at')
    serializer = PersonalDriverContractSerializer(contracts, many=True)
    
    return Response(serializer.data)
