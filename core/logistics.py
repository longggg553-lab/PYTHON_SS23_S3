import math

def show_flights(flight_list):
    print("----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")

    count = 1

    for flight in flight_list:
        water_boxes = math.ceil(
            flight["passengers"] / 10
        )

        print(
            f"{count}. Mã: {flight['flight_id']} | "
            f"Khởi hành: {flight['depart_time']} | "
            f"Số khách: {flight['passengers']} | "
            f"Dự phòng: {water_boxes} thùng nước."
        )

        count += 1