import os
def create_log_dir(dir_name):
    if not os.path.exists(dir_name):
        os.mkdir(dir_name)
        print(f"[INFO] Khởi tạo hệ thống lưu trữ {dir_name}... Thành công.")
    else:
        print(f"[INFO] Hệ thống lưu trữ {dir_name} đã sẵn sàng.")