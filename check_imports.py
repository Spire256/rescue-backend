
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings.development')
django.setup()

print("Checking imports...")

try:
    print("✓ Importing core...")
    from core import constants, exceptions, permissions, validators, utils, mixins
    
    print("✓ Importing apps.users...")
    from apps.users.models import User
    from apps.users.views import UserProfileView
    
    print("✓ Importing apps.authentication...")
    from apps.authentication.views import RegisterView
    
    print("✓ Importing apps.providers...")
    from apps.providers.models import (
        MotorcycleRiderProfile,
        CarDriverProfile,
        TowOperatorProfile,
        PersonalDriverProfile
    )
    
    print("✓ Importing apps.jam_rescue...")
    from apps.jam_rescue.models import JamRescueService
    
    print("✓ Importing apps.payments...")
    from apps.payments.models import Payment
    
    print("✓ Importing apps.ratings...")
    from apps.ratings.models import Rating
    
    print("✓ Importing apps.notifications...")
    from apps.notifications.models import Notification
    
    print("✓ Importing apps.settings...")
    from apps.settings.models import SystemSettings
    
    print("\n✅ All imports successful!")
    
except ImportError as e:
    print(f"\n❌ Import Error: {e}")
    import traceback
    traceback.print_exc()