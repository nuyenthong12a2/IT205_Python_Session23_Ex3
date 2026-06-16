from datetime import datetime, timedelta

def calculate_eta(flights):
    print("\n----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")
    flight_id = input("Nhập mã chuyến bay cần tính: ").strip().upper()
    
    for flight in flights:
        if flight["flight_id"].strip().upper() == flight_id:
            depart_str = flight["depart_time"]
            duration = flight["duration_min"]
             

            depart_dt = datetime.strptime(depart_str, "%Y-%m-%d %H:%M:%S")
            
            eta_dt = depart_dt + timedelta(minutes=duration)
            
            print(f"-> Chuyến bay {flight_id} cất cánh lúc: {depart_str}")
            print(f"-> Thời gian hạ cánh dự kiến (ETA): {eta_dt.strftime('%Y-%m-%d %H:%M:%S')}")
            return
            
    print(f"[LỖI] Không tìm thấy chuyến bay mang mã {flight_id}.")