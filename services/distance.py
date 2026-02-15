# ============================================================================
# FILE: services/distance.py
# ============================================================================
"""Distance calculation services."""
from math import radians, cos, sin, asin, sqrt


def calculate_distance(coord1, coord2):
    """
    Calculate distance between two coordinates using Haversine formula.
    Returns distance in kilometers.
    """
    lat1, lon1 = coord1
    lat2, lon2 = coord2
    
    # Convert to radians
    lon1, lat1, lon2, lat2 = map(radians, [lon1, lat1, lon2, lat2])
    
    # Haversine formula
    dlon = lon2 - lon1
    dlat = lat2 - lat1
    a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
    c = 2 * asin(sqrt(a))
    
    # Radius of earth in kilometers
    r = 6371
    
    return round(c * r, 2)


def calculate_route_distance(coordinates):
    """
    Calculate total distance for a route with multiple waypoints.
    coordinates: list of (lat, lng) tuples
    """
    if len(coordinates) < 2:
        return 0
    
    total_distance = 0
    for i in range(len(coordinates) - 1):
        total_distance += calculate_distance(coordinates[i], coordinates[i + 1])
    
    return round(total_distance, 2)

