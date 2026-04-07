from langchain_core.tools import tool

# ===============================================================
# MOCK DATA – Dữ liệu giả lập hệ thống du lịch
# Lưu ý: Giá cả có logic (VD: cuối tuần đắt hơn, hạng cao hơn đắt hơn)
# Sinh viên cần đọc hiểu data để debug test cases.
# ===============================================================

FLIGHTS_DB = {
    ("Hà Nội", "Đà Nẵng"): [
        {"airline": "Vietnam Airlines", "departure": "06:00", "arrival": "07:20", "price": 1_450_000, "class": "economy"},
        {"airline": "Vietnam Airlines", "departure": "14:00", "arrival": "15:20", "price": 2_800_000, "class": "business"},
        {"airline": "VietJet Air", "departure": "08:30", "arrival": "09:50", "price": 890_000, "class": "economy"},
        {"airline": "Bamboo Airways", "departure": "11:00", "arrival": "12:20", "price": 1_200_000, "class": "economy"},
    ],
    ("Hà Nội", "Phú Quốc"): [
        {"airline": "Vietnam Airlines", "departure": "07:00", "arrival": "09:15", "price": 2_100_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "10:00", "arrival": "12:15", "price": 1_350_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "16:00", "arrival": "18:15", "price": 1_100_000, "class": "economy"},
    ],
    ("Hà Nội", "Hồ Chí Minh"): [
        {"airline": "Vietnam Airlines", "departure": "06:00", "arrival": "08:10", "price": 1_600_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "07:30", "arrival": "09:40", "price": 950_000, "class": "economy"},
        {"airline": "Bamboo Airways", "departure": "12:00", "arrival": "14:10", "price": 1_300_000, "class": "economy"},
        {"airline": "Vietnam Airlines", "departure": "18:00", "arrival": "20:10", "price": 3_200_000, "class": "business"},
    ],
    ("Hồ Chí Minh", "Đà Nẵng"): [
        {"airline": "Vietnam Airlines", "departure": "09:00", "arrival": "10:20", "price": 1_300_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "13:00", "arrival": "14:20", "price": 780_000, "class": "economy"},
    ],
    ("Hồ Chí Minh", "Phú Quốc"): [
        {"airline": "Vietnam Airlines", "departure": "08:00", "arrival": "09:00", "price": 1_100_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "15:00", "arrival": "16:00", "price": 650_000, "class": "economy"},
    ],
}

HOTELS_DB = {
    "Đà Nẵng": [
        {"name": "Mường Thanh Luxury", "stars": 5, "price_per_night": 1_800_000, "area": "Mỹ Khê", "rating": 4.5},
        {"name": "Sala Danang Beach", "stars": 4, "price_per_night": 1_200_000, "area": "Mỹ Khê", "rating": 4.3},
        {"name": "Fivitel Danang", "stars": 3, "price_per_night": 650_000, "area": "Sơn Trà", "rating": 4.1},
        {"name": "Memory Hostel", "stars": 2, "price_per_night": 250_000, "area": "Hải Châu", "rating": 4.6},
        {"name": "Christina's Homestay", "stars": 2, "price_per_night": 350_000, "area": "An Thượng", "rating": 4.7},
    ],
    "Phú Quốc": [
        {"name": "Vinpearl Resort", "stars": 5, "price_per_night": 3_500_000, "area": "Bãi Dài", "rating": 4.4},
        {"name": "Sol by Meliá", "stars": 4, "price_per_night": 1_500_000, "area": "Bãi Trường", "rating": 4.2},
        {"name": "Lahana Resort", "stars": 3, "price_per_night": 800_000, "area": "Dương Đông", "rating": 4.0},
        {"name": "9Station Hostel", "stars": 2, "price_per_night": 200_000, "area": "Dương Đông", "rating": 4.5},
    ],
    "Hồ Chí Minh": [
        {"name": "Rex Hotel", "stars": 5, "price_per_night": 2_800_000, "area": "Quận 1", "rating": 4.3},
        {"name": "Liberty Central", "stars": 4, "price_per_night": 1_400_000, "area": "Quận 1", "rating": 4.1},
        {"name": "Cochin Zen Hotel", "stars": 3, "price_per_night": 550_000, "area": "Quận 3", "rating": 4.4},
        {"name": "The Common Room", "stars": 2, "price_per_night": 180_000, "area": "Quận 1", "rating": 4.6},
    ],
}

# Dữ liệu thời tiết
WEATHER_DB = {
    "Đà Nẵng": "28-32°C, Trời nắng đẹp, gió biển nhẹ.",
    "Phú Quốc": "26-30°C, Trời nhiều mây, có lúc có mưa rào nhẹ.",
    "Hà Nội": "22-25°C, Thời tiết mát mẻ, nắng nhẹ đầu mùa.",
    "Hồ Chí Minh": "30-34°C, Nắng gắt, chỉ số UV cao.",
}

# Dữ liệu địa điểm nổi tiếng
PLACES_DB = {
    "Đà Nẵng": ["Bà Nà Hills", "Cầu Vàng", "Bán đảo Sơn Trà", "Ngũ Hành Sơn", "Cầu Rồng"],
    "Phú Quốc": ["VinWonders", "Sơn Thế Giới", "Vườn quốc gia Phú Quốc", "Bãi Sao", "Nhà tù Phú Quốc"],
    "Hồ Chí Minh": ["Dinh Độc Lập", "Nhà thờ Đức Bà", "Bưu điện Trung tâm", "Phố đi bộ Nguyễn Huệ", "Địa đạo Củ Chi"],
}

# Dữ liệu đặc sản và quán ăn
FOOD_DB = {
    "Đà Nẵng": [
        {"dish": "Mì Quảng", "restaurant": "Mì Quảng Ếch Bếp Trang"},
        {"dish": "Bánh tráng cuốn thịt heo", "restaurant": "Quán Trần"},
        {"dish": "Bún chả cá", "restaurant": "Bún chả cá Ông Tạ"},
    ],
    "Phú Quốc": [
        {"dish": "Gỏi cá trích", "restaurant": "Nhà hàng Trùng Dương"},
        {"dish": "Bún quậy", "restaurant": "Bún quậy Kiến Xây"},
        {"dish": "Hải sản tươi sống", "restaurant": "Làng chài Hàm Ninh"},
    ],
    "Hồ Chí Minh": [
        {"dish": "Cơm tấm", "restaurant": "Cơm tấm Ba Ghiền"},
        {"dish": "Bánh mì", "restaurant": "Bánh mì Huỳnh Hoa"},
        {"dish": "Hủ tiếu Nam Vang", "restaurant": "Hủ tiếu Thành Đạt"},
    ],
}

@tool
def search_flights(origin: str, destination: str) -> str:
    """
    Tìm kiếm các chuyến bay giữa hai thành phố.
    Tham số:
    - origin: thành phố khởi hành (VD: 'Hà Nội', 'Hồ Chí Minh')
    - destination: thành phố đến (VD: 'Đà Nẵng', 'Phú Quốc')
    Trả về danh sách chuyến bay với hãng, giờ bay, giá vé.
    Nếu không tìm thấy tuyến bay, trả về thông báo không có chuyến.
    """
    def format_price(price):
        return f"{price:,.0f}".replace(",", ".") + "đ"

    flights = FLIGHTS_DB.get((origin, destination))
    if not flights:
        # Thử tra ngược
        flights = FLIGHTS_DB.get((destination, origin))
        if not flights:
            return f"Không tìm thấy chuyến bay từ {origin} đến {destination}."
    
    result = [f"Danh sách chuyến bay từ {origin} đến {destination}:"]
    for f in flights:
        result.append(f"- {f['airline']} ({f['class']}): {f['departure']} -> {f['arrival']} | Giá: {format_price(f['price'])}")
    
    return "\n".join(result)

@tool
def search_hotels(city: str, max_price_per_night: int = 99999999) -> str:
    """
    Tìm kiếm khách sạn tại một thành phố, có thể lọc theo giá tối đa mỗi đêm.
    Tham số: 
    - city: tên thành phố (VD: 'Đà Nẵng', 'Phú Quốc', 'Hồ Chí Minh')
    - max_price_per_night: giá tối đa mỗi đêm (VNĐ), mặc định không giới hạn
    Trả về danh sách khách sạn phù hợp với tên, số sao, giá, khu vực, rating.
    """
    def format_price(price):
        return f"{price:,.0f}".replace(",", ".") + "đ"

    hotels = HOTELS_DB.get(city)
    if not hotels:
        return f"Không tìm thấy dữ liệu khách sạn tại {city}."

    filtered_hotels = [h for h in hotels if h["price_per_night"] <= max_price_per_night]
    if not filtered_hotels:
        return f"Không tìm thấy khách sạn tại {city} với giá dưới {format_price(max_price_per_night)}/đêm. Hãy thử tăng ngân sách."

    # Sắp xếp theo rating giảm dần
    filtered_hotels.sort(key=lambda x: x["rating"], reverse=True)

    result = [f"Danh sách khách sạn tại {city} (Giá dưới {format_price(max_price_per_night)}):"]
    for h in filtered_hotels:
        result.append(f"- {h['name']} ({h['stars']} sao) - {h['area']} | Rating: {h['rating']} | Giá: {format_price(h['price_per_night'])}/đêm")
    
    return "\n".join(result)

@tool
def calculate_budget(total_budget: int, expenses: str) -> str:
    """
    Tính toán ngân sách còn lại sau khi trừ các khoản chi phí.
    Tham số:
    - total_budget: tổng ngân sách ban đầu (VNĐ)
    - expenses: chuỗi mô tả các khoản chi, mỗi khoản cách nhau bởi dấu phẩy, 
      định dạng 'tên_khoản:số_tiền' (VD: 'vé_máy_bay:890000,khách_sạn:650000')
    Trả về bảng chi tiết các khoản chi và số tiền còn lại.
    Nếu vượt ngân sách, cảnh báo rõ ràng số tiền thiếu.
    """
    def format_price(price):
        return f"{price:,.0f}".replace(",", ".") + "đ"

    try:
        expense_list = []
        total_expense = 0
        
        # Parse chuỗi expenses
        items = expenses.split(",")
        for item in items:
            if not item.strip(): continue
            name, price = item.split(":")
            price_val = int(price.strip())
            expense_list.append((name.strip().replace("_", " ").title(), price_val))
            total_expense += price_val
            
        remaining = total_budget - total_expense
        
        result = ["Bảng chi phí:"]
        for name, price in expense_list:
            result.append(f"- {name}: {format_price(price)}")
        
        result.append("---")
        result.append(f"Tổng chi: {format_price(total_expense)}")
        result.append(f"Ngân sách: {format_price(total_budget)}")
        
        if remaining >= 0:
            result.append(f"Còn lại: {format_price(remaining)}")
        else:
            result.append(f"CẢNH BÁO: Vượt ngân sách {format_price(abs(remaining))}! Cần điều chỉnh.")
            
        return "\n".join(result)

    except Exception as e:
        return f"Lỗi định dạng expenses: {str(e)}. Vui lòng sử dụng định dạng 'tên:số_tiền,tên:số_tiền'."

@tool
def get_weather(city: str) -> str:
    """
    Lấy thông tin thời tiết hiện tại của một thành phố.
    Tham số:
    - city: tên thành phố (VD: 'Đà Nẵng', 'Hà Nội', 'Phú Quốc')
    """
    weather = WEATHER_DB.get(city)
    if weather:
        return f"Thời tiết tại {city} hiện tại: {weather}"
    return f"Không tìm thấy thông tin thời tiết cho {city}."

@tool
def search_famous_places(city: str) -> str:
    """
    Tìm kiếm các địa điểm du lịch nổi tiếng tại một thành phố.
    Tham số:
    - city: tên thành phố
    """
    places = PLACES_DB.get(city)
    if places:
        return f"Các địa điểm nổi tiếng tại {city}: {', '.join(places)}."
    return f"Không tìm thấy thông tin địa điểm nổi tiếng tại {city}."

@tool
def search_specialties(city: str) -> str:
    """
    Tìm kiếm đặc sản và các quán ăn ngon tại một thành phố.
    Tham số:
    - city: tên thành phố
    """
    foods = FOOD_DB.get(city)
    if foods:
        result = [f"Đặc sản và quán ăn gợi ý tại {city}:"]
        for f in foods:
            result.append(f"- {f['dish']} (Gợi ý: {f['restaurant']})")
        return "\n".join(result)
    return f"Không tìm thấy thông tin đặc sản tại {city}."
