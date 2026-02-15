# ============================================================================
# FILE: apps/authentication/tokens.py
# ============================================================================
"""JWT token handling utilities."""
from rest_framework_simplejwt.tokens import RefreshToken


def get_tokens_for_user(user):
    """Generate access and refresh tokens for a user."""
    refresh = RefreshToken.for_user(user)
    
    return {
        'refresh': str(refresh),
        'access': str(refresh.access_token),
    }


def blacklist_token(refresh_token):
    """Blacklist a refresh token (logout)."""
    try:
        token = RefreshToken(refresh_token)
        token.blacklist()
        return True
    except Exception:
        return False