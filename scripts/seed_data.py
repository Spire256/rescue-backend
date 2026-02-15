# ============================================================================
# FILE: scripts/seed_data.py
# ============================================================================
"""Script to seed initial data for development."""
import os
import sys
import django

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings.development')
django.setup()

from django.contrib.auth import get_user_model
from apps.providers.models import MotorcycleRiderProfile, CarDriverProfile
from apps.settings.models import SystemSettings

User = get_user_model()


def create_test_users():
    """Create test users."""
    print("Creating test users...")
    
    # Create test client
    if not User.objects.filter(username='testclient').exists():
        client = User.objects.create_user(
            username='testclient',
            email='client@test.com',
            phone_number='+256700000001',
            password='testpass123',
            user_type='client',
            first_name='Test',
            last_name='Client',
            is_verified=True
        )
        print(f"Created client: {client.username}")
    
    # Create test rider
    if not User.objects.filter(username='testrider').exists():
        rider_user = User.objects.create_user(
            username='testrider',
            email='rider@test.com',
            phone_number='+256700000002',
            password='testpass123',
            user_type='motorcycle_rider',
            first_name='Test',
            last_name='Rider',
            is_verified=True
        )
        
        MotorcycleRiderProfile.objects.create(
            user=rider_user,
            national_id_number='CM12345678901234',
            national_id_photo='https://example.com/id.jpg',
            license_number='DL123456',
            license_class='A',
            license_expiry_date='2026-12-31',
            license_photo='https://example.com/license.jpg',
            motorcycle_make='Honda',
            motorcycle_model='CB150',
            motorcycle_year=2022,
            motorcycle_plate_number='UBE 123A',
            motorcycle_registration_doc='https://example.com/reg.jpg',
            motorcycle_insurance_doc='https://example.com/insurance.jpg',
            motorcycle_photo='https://example.com/bike.jpg',
            verification_status='approved',
            location_lat=0.347596,
            location_lng=32.582520
        )
        print(f"Created rider: {rider_user.username}")
    
    # Create test car driver
    if not User.objects.filter(username='testdriver').exists():
        driver_user = User.objects.create_user(
            username='testdriver',
            email='driver@test.com',
            phone_number='+256700000003',
            password='testpass123',
            user_type='car_driver',
            first_name='Test',
            last_name='Driver',
            is_verified=True
        )
        
        CarDriverProfile.objects.create(
            user=driver_user,
            national_id_number='CM12345678901235',
            national_id_photo='https://example.com/id.jpg',
            license_number='DL123457',
            license_class='B',
            license_expiry_date='2026-12-31',
            license_photo='https://example.com/license.jpg',
            verification_status='approved',
            location_lat=0.347596,
            location_lng=32.582520
        )
        print(f"Created car driver: {driver_user.username}")
    
    # Create super admin
    if not User.objects.filter(username='admin').exists():
        admin = User.objects.create_superuser(
            username='admin',
            email='admin@rescue.ug',
            phone_number='+256700000000',
            password='admin123',
            first_name='Super',
            last_name='Admin'
        )
        print(f"Created admin: {admin.username}")


def run():
    """Run seeding."""
    print("Starting data seeding...")
    create_test_users()
    print("Seeding completed!")


if __name__ == '__main__':
    run()
