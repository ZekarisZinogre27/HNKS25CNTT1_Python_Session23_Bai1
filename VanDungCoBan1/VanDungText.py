from math import * # Import bừa bãi gây ô nhiễm bộ nhớ
import os
import datetime

# Dữ liệu giả lập các chuyến xe đẩy về từ tổng đài
shipments = [
    {
        "id": "TRK-001", 
        "from_lat": 21.0285, 
        "from_lon": 105.8542, 
        "to_lat": 10.8231, 
        "to_lon": 106.6297, 
        "depart": "2026-06-10 08:00:00", 
        "deadline": "2026-06-11 12:00:00"
    }, # Đúng chuẩn
    {
        "id": "TRK-002", 
        "from_lat": 21.0285, 
        "from_lon": 105.8542, 
        "to_lat": 16.0544, 
        "to_lon": 108.2022, 
        "depart": "2026-06-10 09:30:00", 
        "deadline": "2026-06-10 15:00:00"
    }, # Quá hạn ETA
]

# Code tính toán dồn cục, biến đặt tên khó hiểu
for s in shipments:
    # 1. Tính toán khoảng cách (Công thức đơn giản hóa của dev cũ gây sai số)
    # Rõ ràng bị trùng lặp hoặc che mờ nếu có hàm trùng tên từ 'import *'
    x = s["to_lat"] - s["from_lat"]
    y = s["to_lon"] - s["from_lon"]
    d = sqrt(x**2 + y**2) * 111 # Quy đổi thô sơ ra km
    
    # 2. Tạo thư mục lưu log giao hàng
    # Code này sẽ văng lỗi FileExistsError nếu thư mục 'logs' đã có sẵn trên máy
    os.mkdir("logs") 
    
    # 3. Tính toán thời gian
    dep_time = datetime.datetime.strptime(s["depart"], "%Y-%m-%d %H:%M:%S")
    # Giả định xe chạy vận tốc cố định 60km/h
    hours_needed = d / 60
    eta = dep_time + datetime.timedelta(hours=hours_needed)
    
    print(f"Xe {s['id']} - KC: {d:.2f}km - ETA: {eta}")
    
"""
1. Import * là một Anti-pattern xấu vì khi sử dụng nó sẽ gọi tất cả module có trong file đó khiến cho thiết bị chạy code có khả năng bị quá tải, chạy chậm đi đáng kể hoặc nếu những máy quá yếu sẽ bị crash máy.
    + Giải pháp: Cần sử dụng thư viện nào thì import tên thư viện đó thôi. Khi chạy code sẽ an toàn hơn đáng kể cho bất kì ai sử dụng code.
2. Để biến một thư mục thông thường thành một Package, chúng ta cần tệp __init__.py.
Vai trò: Nó đánh dấu cho trình thông dịch của Python biết thư mục này là một package chứa các module để có thể import lẫn nhau.
"""