# ============================================================================
# FILE: core/middlewares.py
# ============================================================================
"""Custom middleware for RESCUE platform."""
import logging
from django.utils import timezone

logger = logging.getLogger(__name__)


class RequestLoggingMiddleware:
    """Middleware to log all API requests."""
    
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        # Log request
        logger.info(f"{request.method} {request.path} - User: {request.user}")
        
        # Process request
        response = self.get_response(request)
        
        # Log response
        logger.info(f"{request.method} {request.path} - Status: {response.status_code}")
        
        return response


class UserActivityMiddleware:
    """Middleware to track user activity."""
    
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        response = self.get_response(request)
        
        # Update last activity timestamp
        if request.user.is_authenticated:
            # You can add a last_activity field to User model if needed
            pass
        
        return response