from datetime import datetime

def check_duplicate_id(flight_id, flight_list):
    """Hàm trợ giúp kiểm tra mã chuyến bay trùng lặp."""
    formatted_id = flight_id.strip().upper()
    for flight in flight_list:
        if flight["flight_id"].strip().upper() == formatted_id:
            return True
    return False

def add_flight(flights):
    print("\n----- TIẾP NHẬN CHUYẾN BAY MỚI -----")
    flight_id = input("Nhập mã chuyến bay: ").strip().upper()
    
    
    if check_duplicate_id(flight_id, flights):
        print(f"[LỖI] Mã chuyến bay {flight_id} đã tồn tại! Hệ thống từ chối tiếp nhận.")
        return

    try:
        passengers = int(input("Nhập số lượng hành khách: "))
    except ValueError:
        print("[LỖI] Số lượng hành khách phải là số nguyên!")
        return

    depart_time = input("Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): ").strip()
    
   
    try:
        datetime.strptime(depart_time, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        print("Sai định dạng thời gian! Vui lòng nhập đúng chuẩn YYYY-MM-DD HH:MM:SS")
        return

    try:
        duration_min = int(input("Nhập số phút bay: "))
    except ValueError:
        print("[LỖI] Số phút bay phải là số nguyên!")
        return

   
    flights.append({
        "flight_id": flight_id,
        "passengers": passengers,
        "depart_time": depart_time,
        "duration_min": duration_min
    })
    print(f">> Thêm chuyến bay {flight_id} thành công!")