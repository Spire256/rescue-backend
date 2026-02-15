# ============================================================================
# FILE: services/matching.py
# ============================================================================
"""Base matching algorithm utilities."""
from decimal import Decimal


def calculate_match_score(provider, client_location, preferences=None):
    """
    Calculate match score for a provider.
    
    Factors:
    - Distance from client
    - Provider rating
    - Number of completed services
    - Availability
    """
    from services.distance import calculate_distance
    
    score = Decimal('100.0')
    
    # Distance factor (closer is better)
    if provider.location_lat and provider.location_lng:
        distance = calculate_distance(
            (float(provider.location_lat), float(provider.location_lng)),
            client_location
        )
        
        # Penalize for each km
        distance_penalty = Decimal(str(distance)) * Decimal('2')
        score -= distance_penalty
    
    # Rating factor (higher rating is better)
    rating_bonus = (Decimal(str(provider.rating)) - Decimal('3.0')) * Decimal('10')
    score += rating_bonus
    
    # Experience factor
    if provider.total_services_completed > 100:
        score += Decimal('10')
    elif provider.total_services_completed > 50:
        score += Decimal('5')
    
    # Ensure score is not negative
    score = max(score, Decimal('0'))
    
    return float(score)


def rank_providers(providers, client_location, limit=3):
    """Rank providers by match score and return top matches."""
    
    scored_providers = []
    
    for provider in providers:
        score = calculate_match_score(provider, client_location)
        scored_providers.append({
            'provider': provider,
            'score': score
        })
    
    # Sort by score (descending)
    scored_providers.sort(key=lambda x: x['score'], reverse=True)
    
    # Return top matches
    return [item['provider'] for item in scored_providers[:limit]]