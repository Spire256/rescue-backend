# ============================================================================
# FILE: apps/authentication/views.py
# ============================================================================
"""Authentication views."""
from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.views import TokenObtainPairView
from django.contrib.auth import get_user_model
from .serializers import (
    RegisterSerializer,
    CustomTokenObtainPairSerializer,
    PhoneVerificationSerializer,
    PasswordResetRequestSerializer,
    PasswordResetConfirmSerializer
)
from core.utils import generate_verification_code

User = get_user_model()


class RegisterView(generics.CreateAPIView):
    """User registration endpoint."""
    
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]
    
    def create(self, request, *args, **kwargs):
        """Create user and send verification SMS."""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        
        # TODO: Send SMS verification code
        verification_code = generate_verification_code()
        # Store code in cache or database
        
        return Response({
            'message': 'Registration successful. Please verify your phone number.',
            'user_id': user.id,
            'phone_number': user.phone_number
        }, status=status.HTTP_201_CREATED)


class CustomTokenObtainPairView(TokenObtainPairView):
    """Custom login endpoint with user info."""
    
    serializer_class = CustomTokenObtainPairSerializer


@api_view(['POST'])
@permission_classes([AllowAny])
def verify_phone(request):
    """Verify phone number with code."""
    serializer = PhoneVerificationSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    
    phone_number = serializer.validated_data['phone_number']
    code = serializer.validated_data['code']
    
    # TODO: Verify code from cache/database
    # For now, accept any 6-digit code
    
    try:
        user = User.objects.get(phone_number=phone_number)
        user.is_verified = True
        user.save()
        
        return Response({
            'message': 'Phone number verified successfully'
        })
    except User.DoesNotExist:
        return Response({
            'error': 'User not found'
        }, status=status.HTTP_404_NOT_FOUND)


@api_view(['POST'])
@permission_classes([AllowAny])
def password_reset_request(request):
    """Request password reset."""
    serializer = PasswordResetRequestSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    
    email = serializer.validated_data['email']
    
    try:
        user = User.objects.get(email=email)
        # TODO: Send reset code via email/SMS
        code = generate_verification_code()
        
        return Response({
            'message': 'Password reset code sent to your email'
        })
    except User.DoesNotExist:
        # Don't reveal if email exists
        return Response({
            'message': 'If the email exists, a reset code has been sent'
        })


@api_view(['POST'])
@permission_classes([AllowAny])
def password_reset_confirm(request):
    """Confirm password reset with code."""
    serializer = PasswordResetConfirmSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    
    email = serializer.validated_data['email']
    code = serializer.validated_data['code']
    new_password = serializer.validated_data['new_password']
    
    # TODO: Verify code
    
    try:
        user = User.objects.get(email=email)
        user.set_password(new_password)
        user.save()
        
        return Response({
            'message': 'Password reset successful'
        })
    except User.DoesNotExist:
        return Response({
            'error': 'Invalid request'
        }, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout(request):
    """Logout user (client-side token removal)."""
    # With JWT, logout is handled client-side by removing the token
    # Optionally implement token blacklisting here
    
    return Response({
        'message': 'Logged out successfully'
    })
