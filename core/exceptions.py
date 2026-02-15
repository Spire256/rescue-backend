
"""Custom exceptions for RESCUE platform."""
from rest_framework.exceptions import APIException
from rest_framework import status


class NoProvidersAvailable(APIException):
    status_code = status.HTTP_404_NOT_FOUND
    default_detail = 'No providers available in your area at the moment.'
    default_code = 'no_providers'


class ServiceAlreadyActive(APIException):
    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = 'You already have an active service.'
    default_code = 'service_active'


class ProviderNotAvailable(APIException):
    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = 'Selected provider is no longer available.'
    default_code = 'provider_unavailable'


class InsufficientBalance(APIException):
    status_code = status.HTTP_402_PAYMENT_REQUIRED
    default_detail = 'Insufficient balance for this transaction.'
    default_code = 'insufficient_balance'


class PaymentFailed(APIException):
    status_code = status.HTTP_402_PAYMENT_REQUIRED
    default_detail = 'Payment processing failed. Please try again.'
    default_code = 'payment_failed'


class DocumentVerificationFailed(APIException):
    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = 'Document verification failed.'
    default_code = 'verification_failed'


class InvalidVerificationCode(APIException):
    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = 'Invalid verification code.'
    default_code = 'invalid_code'


class CancellationNotAllowed(APIException):
    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = 'Service cannot be cancelled at this stage.'
    default_code = 'cancellation_not_allowed'


class UnauthorizedAction(APIException):
    status_code = status.HTTP_403_FORBIDDEN
    default_detail = 'You are not authorized to perform this action.'
    default_code = 'unauthorized'