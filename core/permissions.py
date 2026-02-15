
"""Base permission classes for RESCUE platform."""
from rest_framework import permissions
from core.constants import (
    USER_TYPE_CLIENT, USER_TYPE_ADMIN,
    ADMIN_LEVEL_SUPER, ADMIN_LEVEL_OPERATIONS
)


class IsClient(permissions.BasePermission):
    """Allow access only to client users."""
    
    def has_permission(self, request, view):
        return (
            request.user and 
            request.user.is_authenticated and 
            request.user.user_type == USER_TYPE_CLIENT
        )


class IsProvider(permissions.BasePermission):
    """Allow access only to service providers."""
    
    def has_permission(self, request, view):
        return (
            request.user and 
            request.user.is_authenticated and 
            request.user.user_type in [
                'motorcycle_rider', 'car_driver', 
                'tow_operator', 'personal_driver'
            ]
        )


class IsAdmin(permissions.BasePermission):
    """Allow access only to admin users."""
    
    def has_permission(self, request, view):
        return (
            request.user and 
            request.user.is_authenticated and 
            request.user.user_type == USER_TYPE_ADMIN
        )


class IsSuperAdmin(permissions.BasePermission):
    """Allow access only to super admin."""
    
    def has_permission(self, request, view):
        if not (request.user and request.user.is_authenticated):
            return False
        
        if request.user.user_type != USER_TYPE_ADMIN:
            return False
        
        try:
            return request.user.adminprofile.admin_level == ADMIN_LEVEL_SUPER
        except:
            return False


class IsOperationsManager(permissions.BasePermission):
    """Allow access to operations manager and above."""
    
    def has_permission(self, request, view):
        if not (request.user and request.user.is_authenticated):
            return False
        
        if request.user.user_type != USER_TYPE_ADMIN:
            return False
        
        try:
            admin_level = request.user.adminprofile.admin_level
            return admin_level in [ADMIN_LEVEL_SUPER, ADMIN_LEVEL_OPERATIONS]
        except:
            return False


class IsVerified(permissions.BasePermission):
    """Check if user account is verified."""
    
    def has_permission(self, request, view):
        return request.user and request.user.is_verified