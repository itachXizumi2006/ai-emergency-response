# hospitals.py
import math

HOSPITALS = [
    {"id": 1, "name": "City Trauma Center", "lat": 11.0168, "lon": 76.9558, "type": "Trauma", "facilities": ["Emergency Surgery", "ICU"], "avg_response_time": 12, "severity_bonus": {"accident": 15, "stroke": 10}},
    {"id": 2, "name": "HeartCare Hospital", "lat": 11.0250, "lon": 76.9680, "type": "Cardiac", "facilities": ["Cath Lab", "Cardiac ICU"], "avg_response_time": 8, "severity_bonus": {"heart issue": 20, "chest pain": 18}},
    {"id": 3, "name": "General Multi-Specialty", "lat": 11.0100, "lon": 76.9450, "type": "General", "facilities": ["Emergency", "ICU"], "avg_response_time": 15, "severity_bonus": {}},
    {"id": 4, "name": "Neuro Trauma Hospital", "lat": 11.0400, "lon": 76.9800, "type": "Trauma", "facilities": ["Neurosurgery", "CT Scan"], "avg_response_time": 10, "severity_bonus": {"stroke": 15, "accident": 12}}
]

def haversine_distance(lat1, lon1, lat2, lon2):
    R = 6371
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat/2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon/2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

def analyze_and_select_hospital(user_lat, user_lon, emergency_type, severity="moderate"):
    severity_multiplier = {"mild": 1.0, "moderate": 1.2, "critical": 1.5}
    multiplier = severity_multiplier.get(severity.lower(), 1.2)

    emergency_map = {
        "accident": "Trauma", "trauma": "Trauma",
        "heart issue": "Cardiac", "chest pain": "Cardiac",
        "stroke": "Trauma",
        "breathing difficulty": "General",
        "other": "General"
    }
    
    preferred_type = emergency_map.get(emergency_type.lower(), "General")
    
    scored = []
    for h in HOSPITALS:
        dist = haversine_distance(user_lat, user_lon, h["lat"], h["lon"])
        type_match = 0 if h["type"] == preferred_type else 25
        severity_bonus = h.get("severity_bonus", {}).get(emergency_type.lower(), 0)
        
        score = (dist * 1.8) + (h["avg_response_time"] * multiplier) + type_match - severity_bonus
        
        reason = f"Best match for {preferred_type}. Distance {dist:.1f}km."
        if severity_bonus > 0:
            reason += f" High suitability for {severity} case."
        
        scored.append({
            **h,
            "distance_km": round(dist, 2),
            "score": round(score, 2),
            "reason": reason,
            "confidence": round(85 + (severity_bonus * 0.5) - (dist * 1.5), 1)
        })
    
    best = min(scored, key=lambda x: x["score"])
    return best
