"""CA Safety AI mock data and simulated AI scoring module."""

from datetime import datetime
from typing import Dict, List

MOCK_POLICE_STATIONS = [
    {"name": "Northside Police Station", "distance_km": 1.2},
    {"name": "Riverfront Precinct", "distance_km": 2.1},
    {"name": "Downtown Community Patrol", "distance_km": 2.8},
]

MOCK_HOSPITALS = [
    {"name": "CityCare Medical", "distance_km": 1.9},
    {"name": "Lakeside Hospital", "distance_km": 3.4},
]

MOCK_SHOPS = [
    {"name": "24/7 Mart", "distance_km": 0.6},
    {"name": "SafeStop Cafe", "distance_km": 0.9},
    {"name": "River Mall", "distance_km": 1.6},
]

MOCK_CROWDED_AREAS = [
    {"name": "Main Square", "distance_km": 1.0},
    {"name": "Central Transit Hub", "distance_km": 1.4},
    {"name": "Night Market", "distance_km": 1.8},
]

MOCK_GARAGES = [
    {"name": "Secure Garage A", "distance_km": 1.7},
    {"name": "24/7 Auto Shelter", "distance_km": 2.2},
]

MOCK_WEATHER = {
    "clear": 0,
    "rain": -8,
    "storm": -14,
    "fog": -10,
}

TRANSPORT_MODE_ADJUSTMENTS = {
    "walking": -8,
    "bike": -5,
    "car": 6,
    "cab": 8,
    "bus": 4,
}

def get_weather_adjustment(weather: str) -> int:
    return MOCK_WEATHER.get(weather.lower(), 0)

def get_safety_risk_label(score: int) -> Dict[str, str]:
    if score <= 30:
        return {"level": "High", "color": "red", "status": "High Risk"}
    if score <= 70:
        return {"level": "Medium", "color": "yellow", "status": "Medium Risk"}
    return {"level": "Low", "color": "green", "status": "Safe"}

def recommend_route(location: str, destination: str, transport_mode: str) -> str:
    if transport_mode == "walking":
        return "Main Avenue safe route"
    if transport_mode == "bike":
        return "Parkline corridor"
    return "Greenway safe corridor"

def estimate_travel_time(distance_km: float, transport_mode: str) -> str:
    speeds = {"walking": 5, "bike": 12, "car": 40, "cab": 35, "bus": 30}
    speed = speeds.get(transport_mode, 30)
    minutes = max(7, int(distance_km / speed * 60))
    return f"{minutes} min"

def compute_safety_score(
    travel_time: str,
    transport_mode: str,
    weather: str,
    nearby_police: int,
    nearby_hospitals: int,
    nearby_crowds: int,
) -> int:
    score = 70
    try:
        hour = int(travel_time.split(":")[0])
    except (ValueError, IndexError):
        hour = 14

    if hour >= 20 or hour <= 5:
        score -= 18
    score += TRANSPORT_MODE_ADJUSTMENTS.get(transport_mode, 0)
    score += get_weather_adjustment(weather)
    score += nearby_police * 4
    score += nearby_hospitals * 3
    score += nearby_crowds * 3
    return max(10, min(100, score))

def generate_safety_analysis(
    current_location: str,
    destination: str,
    travel_date: str,
    travel_time: str,
    transport_mode: str,
    weather: str = "clear",
) -> Dict[str, object]:
    nearby_police = len(MOCK_POLICE_STATIONS)
    nearby_hospitals = len(MOCK_HOSPITALS)
    nearby_shops = len(MOCK_SHOPS)
    nearby_crowds = len(MOCK_CROWDED_AREAS)
    nearby_garages = len(MOCK_GARAGES)

    score = compute_safety_score(
        travel_time=travel_time,
        transport_mode=transport_mode,
        weather=weather,
        nearby_police=nearby_police,
        nearby_hospitals=nearby_hospitals,
        nearby_crowds=nearby_crowds,
    )
    route = recommend_route(current_location, destination, transport_mode)
    eta = estimate_travel_time(4.2, transport_mode)
    risk = get_safety_risk_label(score)

    return {
        "current_location": current_location,
        "destination": destination,
        "travel_date": travel_date,
        "travel_time": travel_time,
        "transport_mode": transport_mode,
        "weather": weather,
        "score": score,
        "risk": risk,
        "recommended_route": route,
        "estimated_travel_time": eta,
        "areas_to_avoid": [
            "Isolated roads after 10pm",
            "Poorly lit alley near the river",
            "Construction zone on 3rd Avenue",
        ],
        "personalized_recommendations": [
            "Avoid isolated roads",
            "Share your trip with trusted contacts",
            "Stay on the recommended route",
        ],
        "nearby": {
            "police_stations": MOCK_POLICE_STATIONS,
            "hospitals": MOCK_HOSPITALS,
            "shops": MOCK_SHOPS,
            "crowded_areas": MOCK_CROWDED_AREAS,
            "garages": MOCK_GARAGES,
        },
    }

if __name__ == "__main__":
    sample = generate_safety_analysis(
        current_location="Central Park",
        destination="Riverfront Mall",
        travel_date=datetime.now().strftime("%Y-%m-%d"),
        travel_time="21:00",
        transport_mode="walking",
        weather="rain",
    )

    import json
    print(json.dumps(sample, indent=2))
