
"""Custom validators for RESCUE platform."""
import re
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _


def validate_phone_number(value):
    """Validate Uganda phone number format."""
    # Uganda phone numbers: +256... or 0...
    pattern = r'^(\+256|0)[37]\d{8}$'
    if not re.match(pattern, value):
        raise ValidationError(
            _('Invalid phone number format. Use +256XXXXXXXXX or 07XXXXXXXX')
        )


def validate_license_plate(value):
    """Validate Uganda license plate format."""
    # Uganda format: UAB 123C or UBA 123D
    pattern = r'^U[A-Z]{2}\s?\d{3}[A-Z]$'
    if not re.match(pattern, value.upper()):
        raise ValidationError(
            _('Invalid license plate format. Use format: UAB 123C')
        )


def validate_national_id(value):
    """Validate Uganda National ID format."""
    # Format: CM12345678901234
    pattern = r'^[A-Z]{2}\d{14}$'
    if not re.match(pattern, value.upper()):
        raise ValidationError(
            _('Invalid National ID format. Should be 2 letters followed by 14 digits.')
        )


def validate_rating(value):
    """Validate rating is between 1 and 5."""
    if not 1 <= value <= 5:
        raise ValidationError(
            _('Rating must be between 1 and 5.')
        )


def validate_positive_decimal(value):
    """Validate value is positive."""
    if value < 0:
        raise ValidationError(
            _('Value must be positive.')
        )
