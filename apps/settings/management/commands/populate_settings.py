from django.core.management.base import BaseCommand
from apps.settings.models import SystemSettings
from core.constants import *


class Command(BaseCommand):
    help = 'Populate initial system settings'

    def handle(self, *args, **options):
        self.stdout.write("Populating system settings...")
        
        settings_data = [
            # Jam Rescue Pricing
            {
                'setting_key': 'jam_rescue_base_fee',
                'setting_value': DEFAULT_JAM_RESCUE_BASE_FEE,
                'setting_category': 'pricing',
                'setting_data_type': 'decimal',
                'description': 'Base fee for Jam Rescue service',
                'display_name': 'Jam Rescue Base Fee (UGX)'
            },
            {
                'setting_key': 'jam_rescue_per_km_rate',
                'setting_value': DEFAULT_JAM_RESCUE_PER_KM,
                'setting_category': 'pricing',
                'setting_data_type': 'decimal',
                'description': 'Per kilometer rate for Jam Rescue',
                'display_name': 'Jam Rescue Per KM Rate (UGX)'
            },
            
            # Surcharges
            {
                'setting_key': 'peak_hour_surcharge',
                'setting_value': DEFAULT_PEAK_HOUR_SURCHARGE,
                'setting_category': 'surcharge',
                'setting_data_type': 'percentage',
                'description': 'Peak hour surcharge percentage',
                'display_name': 'Peak Hour Surcharge (%)'
            },
            {
                'setting_key': 'night_surcharge',
                'setting_value': DEFAULT_NIGHT_SURCHARGE,
                'setting_category': 'surcharge',
                'setting_data_type': 'percentage',
                'description': 'Night time surcharge percentage',
                'display_name': 'Night Time Surcharge (%)'
            },
            {
                'setting_key': 'rain_surcharge',
                'setting_value': DEFAULT_RAIN_SURCHARGE,
                'setting_category': 'surcharge',
                'setting_data_type': 'percentage',
                'description': 'Heavy rain surcharge percentage',
                'display_name': 'Rain Surcharge (%)'
            },
            
            # Breakdown Pricing
            {
                'setting_key': 'breakdown_small_car_base',
                'setting_value': DEFAULT_BREAKDOWN_SMALL_CAR_BASE,
                'setting_category': 'pricing',
                'setting_data_type': 'decimal',
                'description': 'Base fee for small car breakdown',
                'display_name': 'Small Car Breakdown Base Fee (UGX)'
            },
            {
                'setting_key': 'breakdown_suv_base',
                'setting_value': DEFAULT_BREAKDOWN_SUV_BASE,
                'setting_category': 'pricing',
                'setting_data_type': 'decimal',
                'description': 'Base fee for SUV breakdown',
                'display_name': 'SUV Breakdown Base Fee (UGX)'
            },
            {
                'setting_key': 'breakdown_small_car_per_km',
                'setting_value': DEFAULT_BREAKDOWN_SMALL_CAR_PER_KM,
                'setting_category': 'pricing',
                'setting_data_type': 'decimal',
                'description': 'Per km rate for small car',
                'display_name': 'Small Car Per KM (UGX)'
            },
            {
                'setting_key': 'breakdown_suv_per_km',
                'setting_value': DEFAULT_BREAKDOWN_SUV_PER_KM,
                'setting_category': 'pricing',
                'setting_data_type': 'decimal',
                'description': 'Per km rate for SUV',
                'display_name': 'SUV Per KM (UGX)'
            },
            
            # Personal Driver Pricing
            {
                'setting_key': 'driver_daily_rate',
                'setting_value': DEFAULT_DRIVER_DAILY_RATE,
                'setting_category': 'pricing',
                'setting_data_type': 'decimal',
                'description': 'Daily rate for personal driver',
                'display_name': 'Personal Driver Daily Rate (UGX)'
            },
            {
                'setting_key': 'driver_monthly_rate',
                'setting_value': DEFAULT_DRIVER_MONTHLY_RATE,
                'setting_category': 'pricing',
                'setting_data_type': 'decimal',
                'description': 'Monthly rate for personal driver (client pays)',
                'display_name': 'Personal Driver Monthly Rate (UGX)'
            },
            
            # Commissions
            {
                'setting_key': 'commission_jam_rescue',
                'setting_value': DEFAULT_JAM_RESCUE_COMMISSION,
                'setting_category': 'commission',
                'setting_data_type': 'percentage',
                'description': 'Platform commission for Jam Rescue',
                'display_name': 'Jam Rescue Commission (%)'
            },
            
            # Operational
            {
                'setting_key': 'max_search_radius_km',
                'setting_value': MAX_SEARCH_RADIUS_KM,
                'setting_category': 'operational',
                'setting_data_type': 'integer',
                'description': 'Maximum search radius for providers',
                'display_name': 'Max Search Radius (KM)'
            },
        ]
        
        created_count = 0
        existing_count = 0
        
        for setting_data in settings_data:
            setting, created = SystemSettings.objects.get_or_create(
                setting_key=setting_data['setting_key'],
                defaults=setting_data
            )
            
            if created:
                self.stdout.write(self.style.SUCCESS(f"✓ Created: {setting_data['display_name']}"))
                created_count += 1
            else:
                self.stdout.write(f"- Already exists: {setting_data['display_name']}")
                existing_count += 1
        
        self.stdout.write(self.style.SUCCESS(f"\nSettings population completed!"))
        self.stdout.write(f"Created: {created_count}, Existing: {existing_count}")