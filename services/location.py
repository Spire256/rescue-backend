# ============================================================================
# FILE: services/location.py
# ============================================================================
"""Location and GPS services."""
import requests
from decouple import config


def geocode_address(address):
    """Convert address to coordinates using Google Maps API."""
    api_key = config('GOOGLE_MAPS_API_KEY', default='')
    if not api_key:
        return None
    
    url = 'https://maps.googleapis.com/maps/api/geocode/json'
    params = {
        'address': address,
        'key': api_key
    }
    
    try:
        response = requests.get(url, params=params)
        data = response.json()
        
        if data['status'] == 'OK' and data['results']:
            location = data['results'][0]['geometry']['location']
            return {
                'lat': location['lat'],
                'lng': location['lng'],
                'formatted_address': data['results'][0]['formatted_address']
            }
    except Exception as e:
        print(f"Geocoding error: {e}")
    
    return None


def reverse_geocode(lat, lng):
    """Convert coordinates to address using Google Maps API."""
    api_key = config('GOOGLE_MAPS_API_KEY', default='')
    if not api_key:
        return None
    
    url = 'https://maps.googleapis.com/maps/api/geocode/json'
    params = {
        'latlng': f'{lat},{lng}',
        'key': api_key
    }
    
    try:
        response = requests.get(url, params=params)
        data = response.json()
        
        if data['status'] == 'OK' and data['results']:
            return data['results'][0]['formatted_address']
    except Exception as e:
        print(f"Reverse geocoding error: {e}")
    
    return None


def get_route_details(origin, destination, waypoints=None):
    """Get route details using Google Directions API."""
    api_key = config('GOOGLE_MAPS_API_KEY', default='')
    if not api_key:
        return None
    
    url = 'https://maps.googleapis.com/maps/api/directions/json'
    params = {
        'origin': f'{origin[0]},{origin[1]}',
        'destination': f'{destination[0]},{destination[1]}',
        'key': api_key
    }
    
    if waypoints:
        waypoints_str = '|'.join([f'{wp[0]},{wp[1]}' for wp in waypoints])
        params['waypoints'] = waypoints_str
    
    try:
        response = requests.get(url, params=params)
        data = response.json()
        
        if data['status'] == 'OK' and data['routes']:
            route = data['routes'][0]
            leg = route['legs'][0]
            
            return {
                'distance_km': leg['distance']['value'] / 1000,
                'duration_minutes': leg['duration']['value'] / 60,
                'polyline': route['overview_polyline']['points']
            }
    except Exception as e:
        print(f"Route details error: {e}")
    
    return None
