# ============================================================================
# FILE: apps/admin_panel/permissions.py
# ============================================================================
"""Admin panel permission helpers."""
from core.constants import ADMIN_LEVEL_SUPER, ADMIN_LEVEL_OPERATIONS


def can_manage_pricing(admin_profile):
    """Check if admin can manage pricing settings."""
    return admin_profile.admin_level == ADMIN_LEVEL_SUPER


def can_verify_providers(admin_profile):
    """Check if admin can verify provider documents."""
    return admin_profile.admin_level in [ADMIN_LEVEL_SUPER, ADMIN_LEVEL_OPERATIONS]


def can_assign_services(admin_profile):
    """Check if admin can manually assign services."""
    return admin_profile.admin_level in [ADMIN_LEVEL_SUPER, ADMIN_LEVEL_OPERATIONS]


def can_resolve_disputes(admin_profile):
    """Check if admin can resolve disputes."""
    return admin_profile.admin_level in [ADMIN_LEVEL_SUPER, ADMIN_LEVEL_OPERATIONS]