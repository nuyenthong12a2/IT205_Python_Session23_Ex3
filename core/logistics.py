import math

def display_logistics(flights):
    print("\n----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    for i, flight in enumerate(flights, 1):
        # Cứ 10 khách thì cần 1 thùng nước, làm tròn lên
        water_boxes = math.ceil(flight["passengers"] / 10)
        
        f_id = flight["flight_id"]
        d_time = flight["depart_time"]
        pax = flight["passengers"]
        
        print(f"{i}. Mã: {f_id} | Khởi hành: {d_time} | Số khách: {pax} | Dự phòng: {water_boxes} thùng nước.")