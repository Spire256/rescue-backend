# ============================================================================
# FILE: apps/jam_rescue/matching.py
# ============================================================================
"""Provider matching algorithm for Jam Rescue."""
from django.db.models import F
from apps.providers.models import MotorcycleRiderProfile, CarDriverProfile
from services.distance import calculate_distance


def find_available_teams(pickup_location, max_radius_km=5, limit=3):
    """Find available rider + driver teams within radius."""
    pickup_lat, pickup_lng = pickup_location
    
    # Get available riders
    available_riders = MotorcycleRiderProfile.objects.filter(
        is_available=True,
        verification_status='approved',
        location_lat__isnull=False,
        location_lng__isnull=False
    ).select_related('user')
    
    # Get available car drivers
    available_drivers = CarDriverProfile.objects.filter(
        is_available=True,
        verification_status='approved',
        location_lat__isnull=False,
        location_lng__isnull=False
    ).select_related('user')
    
    # Calculate distances and create teams
    teams = []
    
    for rider in available_riders:
        rider_distance = calculate_distance(
            (float(rider.location_lat), float(rider.location_lng)),
            (pickup_lat, pickup_lng)
        )
        
        if rider_distance > max_radius_km:
            continue
        
        for driver in available_drivers:
            driver_distance = calculate_distance(
                (float(driver.location_lat), float(driver.location_lng)),
                (pickup_lat, pickup_lng)
            )
            
            if driver_distance > max_radius_km:
                continue
            
            # Calculate team average distance and rating
            avg_distance = (rider_distance + driver_distance) / 2
            avg_rating = (float(rider.rating) + float(driver.rating)) / 2
            
            teams.append({
                'rider': rider,
                'driver': driver,
                'rider_distance': rider_distance,
                'driver_distance': driver_distance,
                'avg_distance': avg_distance,
                'avg_rating': avg_rating,
                'rider_eta': int(rider_distance * 3),  # Rough estimate: 3 mins per km
                'driver_eta': int(driver_distance * 3)
            })
    
    # Sort by rating (descending) then distance (ascending)
    teams.sort(key=lambda x: (-x['avg_rating'], x['avg_distance']))
    
    # Return top teams
    return teams[:limit]


def assign_team_to_service(service, rider, driver):
    """Assign rider and driver team to a service."""
    service.motorcycle_rider = rider.user
    service.car_driver = driver.user
    service.status = 'matched'
    service.save()
    
    # Mark providers as busy
    rider.is_available = False
    rider.save()
    
    driver.is_available = False
    driver.save()
