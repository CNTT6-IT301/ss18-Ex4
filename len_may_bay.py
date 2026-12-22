"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    seat = text.strip().upper()
    row = seat[:-1]
    letter = seat[-1:]
    # Phải có cả số hàng và chữ ghế
    if row != "" and all(c in "0123456789" for c in row):
        if 1 <= int(row) <= 40 and letter in "ABCDEF":
            return int(row), letter
    raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    for rank in range(len(GROUPS)):
        if GROUPS[rank].lower() == name.strip().lower():
            return rank
    raise ValueError("Nhóm phải là một trong: " + ", ".join(GROUPS))


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    ticket = ticket.strip().upper()
    number = ticket[2:]
    if len(ticket) != 6 or ticket[:2] != "VJ" or not all(c in "0123456789" for c in number):
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")
    for passenger in passengers:
        if passenger[0] == ticket:
            raise ValueError(f"Hành khách đã check-in: {ticket}")
    group_name = GROUPS[group_rank(group)]
    row, letter = parse_seat(seat)
    seat_name = f"{row}{letter}"
    for passenger in passengers:
        if passenger[2] == seat_name:
            raise ValueError(f"Ghế {seat_name} đã có người")
    passengers.append([ticket, group_name, seat_name])
    return ticket


def boarding_key(passenger):
    """Khóa so sánh: nhóm tăng, hàng giảm (đổi dấu), chữ ghế tăng."""
    row, letter = parse_seat(passenger[2])
    return group_rank(passenger[1]), -row, letter


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    result = passengers[:]
    for i in range(1, len(result)):
        current = result[i]
        j = i - 1
        # Dời các khách đứng sau current sang phải
        while j >= 0 and boarding_key(result[j]) > boarding_key(current):
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current
    return result


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    text = k_text.strip()
    if text == "" or not all(c in "0123456789" for c in text) or not 1 <= int(text) <= len(passengers):
        raise ValueError(f"Số khách phải từ 1 đến {len(passengers)}")
    tickets = []
    for passenger in boarding_order(passengers)[:int(text)]:
        tickets.append(passenger[0])
        passengers.remove(passenger)
    return tickets
