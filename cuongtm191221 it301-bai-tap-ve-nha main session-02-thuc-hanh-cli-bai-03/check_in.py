"""Nghiệp vụ danh sách hành khách check-in chuyến VJ123 của Vietjet Air.

Mỗi hành khách là một list: [mã đặt chỗ, họ tên, hành lý ký gửi (kg)].
Danh sách luôn được xếp tăng dần theo mã đặt chỗ.
"""

import re

SAMPLE_PASSENGERS = [
    ["AB123", "Nguyễn Minh An", 15],
    ["BK207", "Trần Thu Bình", 23],
    ["CK310", "Lê Hoàng Cường", 7],
    ["DN452", "Phạm Ngọc Dung", 20],
    ["HV518", "Võ Thanh Hà", 32],
    ["QT609", "Đỗ Quang Tùng", 0],
]

BAGGAGE_LIMIT = 20


def make_passengers():
    """Có sẵn. Trả về bản sao danh sách mẫu."""
    return [p[:] for p in SAMPLE_PASSENGERS]


def format_passenger(p):
    """Có sẵn. Định dạng thông tin hành khách."""
    return f"{p[0]} | {p[1]} | {p[2]} kg"


def normalize_code(text):
    """Chuẩn hóa và kiểm tra định dạng mã đặt chỗ."""

    code = text.strip().upper()

    # Mã gồm đúng 2 chữ cái và 3 chữ số.
    if not re.fullmatch(r"[A-Z]{2}[0-9]{3}", code):
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")

    return code


def parse_count(text):
    """Chuyển chuỗi thành số nguyên dương."""

    try:
        count = int(text.strip())

        if count <= 0:
            raise ValueError

        return count

    except (ValueError, AttributeError):
        raise ValueError("Số hành khách phải là số nguyên dương")


def first_k(passengers, k):
    """Trả về k hành khách đầu tiên."""

    if k <= 0:
        return []

    return passengers[:k]


def last_k(passengers, k):
    """Trả về k hành khách cuối cùng, giữ nguyên thứ tự."""

    if k <= 0:
        return []

    return passengers[-k:]


def find_linear(passengers, code):
    """Tìm kiếm tuần tự từ đầu đến cuối.

    Trả về:
    (hành khách hoặc None, số lần so sánh mã).
    """

    comparisons = 0

    for passenger in passengers:
        comparisons += 1

        if passenger[0] == code:
            return passenger, comparisons

    return None, comparisons


def find_early_stop(passengers, code):
    """Tìm kiếm tuần tự có dừng sớm.

    Vì danh sách đã được sắp xếp tăng dần nên khi gặp
    mã lớn hơn mã cần tìm, có thể dừng ngay.
    """

    comparisons = 0

    for passenger in passengers:
        comparisons += 1

        if passenger[0] == code:
            return passenger, comparisons

        if passenger[0] > code:
            return None, comparisons

    return None, comparisons


def check_in(passengers, code_text, name, kg_text):
    """Thêm hành khách vào đúng vị trí trong danh sách.

    Các lỗi:
    - Mã sai định dạng.
    - Mã đã check-in.
    - Họ tên không được để trống.
    - Hành lý phải là số nguyên từ 0 đến 40 kg.

    Danh sách không thay đổi nếu xảy ra lỗi.
    """

    # Bước 1: Chuẩn hóa và kiểm tra mã đặt chỗ.
    code = normalize_code(code_text)

    # Bước 2: Kiểm tra mã đã tồn tại hay chưa.
    for passenger in passengers:
        if passenger[0] == code:
            raise ValueError(f"Mã đặt chỗ {code} đã check-in")

    # Bước 3: Kiểm tra họ tên.
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Họ tên không được để trống")

    name = name.strip()

    # Bước 4: Kiểm tra hành lý.
    try:
        kg_text = kg_text.strip()

        # Chỉ chấp nhận chuỗi biểu diễn số nguyên.
        if not re.fullmatch(r"[+-]?[0-9]+", kg_text):
            raise ValueError

        kg = int(kg_text)

        if kg < 0 or kg > 40:
            raise ValueError

    except (ValueError, AttributeError):
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg")

    # Bước 5: Tìm vị trí cần chèn.
    insert_index = 0

    while insert_index < len(passengers):
        if passengers[insert_index][0] > code:
            break

        insert_index += 1

    # Bước 6: Chèn hành khách vào đúng vị trí.
    passengers.insert(insert_index, [code, name, kg])

    # Trả về vị trí tính từ 1.
    return insert_index + 1


def baggage_stats(passengers):
    """Tính tổng hành lý và số người vượt 20 kg.

    Không tạo list phụ, bộ nhớ phụ O(1).
    """

    total_kg = 0
    overweight_count = 0

    for passenger in passengers:
        kg = passenger[2]

        total_kg += kg

        if kg > BAGGAGE_LIMIT:
            overweight_count += 1

    return total_kg, overweight_count
