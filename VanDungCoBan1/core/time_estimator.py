from datetime import datetime, timedelta

def predict_eta(departure_str, distance_km, speed = 60.0):
    dep_time = datetime.strptime(
        departure_str, "%Y-%m-%d %H:%M:%S"
    )
    
    hours_needed = distance_km / speed
    
    eta_time = dep_time + timedelta(hours=hours_needed)
    
    return eta_time