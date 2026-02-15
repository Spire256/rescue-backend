
from rest_framework.routers import DefaultRouter

# Currently, most endpoints use APIView or function-based views
# This router is for future ViewSets if needed
# For now, keep it empty as all URLs are defined in individual app urls.py

router = DefaultRouter()

# Example of how to register ViewSets (when you create them):
# from apps.users.views import UserViewSet
# router.register(r'users', UserViewSet, basename='user')

# The router will be included in api/v1/urls.py as:
# path('', include(router.urls))