from datetime import datetime
from utils.file_helper import create_log_dir
from core.geo_calculator import calculate_distance
from core.time_estimator import predict_eta

shipment_data = [
    {
        "id": "TRK-001",
        "start_lat": 21.0285, 
        "start_lon": 105.8542,
        "end_lat": 10.8231, 
        "end_lon": 106.6297,
        "depart": "2026-06-10 08:00:00",
        "deadline": "2026-06-11 12:00:00"
    },
    {
        "id": "TRK-002",
        "start_lat": 21.0285, 
        "start_lon": 105.8542,
        "end_lat": 16.0544, 
        "end_lon": 108.2022,
        "depart": "2026-06-10 09:30:00",
        "deadline": "2026-06-10 15:00:00"
    }
]

def run_logistics_system():
    print("====== HỆ THỐNG ĐIỀU PHỐI RIKKEI LOGISTICS =======")
    create_log_dir("logs")
    print("-" * 75)
    for shipment in shipment_data:
        shipment_id = shipment["id"]
        
        distance = calculate_distance(
            shipment["start_lat"], shipment["start_lon"],
            shipment["end_lat"], shipment["end_lon"]
        )
        
        # Dự đoán thời gian đến nơi dự kiến (ETA)
        eta = predict_eta(shipment["depart"], distance, speed=60.0)
        
        deadline_time = datetime.strptime(shipment["deadline"], "%Y-%m-%d %H:%M:%S")
        
        if eta <= deadline_time:
            status = ("AN TOÀN (Kịp tiến độ trước deadline)")
        else:
            deadline_str_only = deadline_time.strftime("%H:%M:%S")
            status = (f"CẢNH BÁO (Trễ hạn! Deadline yêu cầu lúc {deadline_str_only})")
            
        print(f"[CHUYẾN XE {shipment_id}]")
        print(f" + Khoảng cách vận chuyển: {distance:.2f} km")
        print(f" + Thời gian khởi hành: {shipment['depart']}")
        print(f" + Dự kiến cập bến (ETA): {eta.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f" + Trạng thái: {status}")
        
    print("=" * 56)

run_logistics_system()