# ============================================================================
# FILE: apps/inspection/views.py
# ============================================================================
"""Inspection views."""
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import VehicleInspectionChecklist
from .serializers import VehicleInspectionChecklistSerializer, CreateInspectionSerializer


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_inspection(request):
    """Create vehicle inspection checklist."""
    serializer = CreateInspectionSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    
    data = serializer.validated_data
    
    inspection = VehicleInspectionChecklist.objects.create(
        service_type=data['service_type'],
        service_id=data['service_id'],
        inspection_time=data['inspection_time'],
        exterior_condition=data['exterior_condition'],
        interior_condition=data['interior_condition'],
        fuel_level_percentage=data['fuel_level_percentage'],
        mileage_reading=data['mileage_reading'],
        photos=data.get('photos', []),
        damage_noted=data.get('damage_noted', False),
        damage_description=data.get('damage_description', ''),
        inspector=request.user,
        client_signature=data.get('client_signature', ''),
        inspector_signature=data.get('inspector_signature', '')
    )
    
    return Response({
        'message': 'Inspection created successfully',
        'inspection': VehicleInspectionChecklistSerializer(inspection).data
    }, status=status.HTTP_201_CREATED)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_service_inspections(request, service_id):
    """Get inspections for a service."""
    inspections = VehicleInspectionChecklist.objects.filter(service_id=service_id)
    serializer = VehicleInspectionChecklistSerializer(inspections, many=True)
    
    return Response(serializer.data)
