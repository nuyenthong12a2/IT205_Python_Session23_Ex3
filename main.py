from core import logistics, manager
from utils import time_helper, file_helper, display_logistics

flights = [
    {"flight_id": "RA001", "passengers": 154, "depart_time": "2026-06-15 08:00:00", "duration_min": 120},
    {"flight_id": "RA002", "passengers": 85,  "depart_time": "2026-06-15 13:30:00", "duration_min": 45}
]

while True :
    print ("\n ===== HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION ===")
    print ("1.Hiển thị lịch trình và Thống kê kê hậu cần")
    print ("2.Tiếp nhận chuyến bay")
    print ("3.Tiếp nhận chuyến bay mới (ETA)")
    print ("4.Khởi tạo thư mục lưu trữ log hệ thống")
    print ("5.Thoát chương trình")
    print ("==============================================================")
    
    try:
        choice = int(input("Nhập lựa chọn của bạn :"))
    except ValueError:
        print ("Lựa chọn không hợp lệ ! Vui lòng nhập số từ 1 đến 5.")
        continue
    if choice == '1':
        display_logistics()
        
        
    elif choice =='5':
        print ("Cảm ơn đã sử dụng hệ thống !")
        break
    else :
        print ("Lỗi : Lựa chọn của bạn không hợp lệ ! Vui lòng nhập số từ 1 đến 5 .")
        
    