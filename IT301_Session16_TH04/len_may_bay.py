"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    error_msg = "Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F"
    cleaned = text.strip().upper()
    if len(cleaned) < 2 or len(cleaned) > 3:
        raise ValueError(error_msg)
    row_str = cleaned[:-1]
    letter = cleaned[-1]
    if not row_str.isascii() or not row_str.isdigit() or letter not in "ABCDEF":
        raise ValueError(error_msg)
    row = int(row_str)
    if row < 1 or row > 40:
        raise ValueError(error_msg)
    return row, letter


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    target = name.strip().lower()
    for i, group in enumerate(GROUPS):
        if group.lower() == target:
            return i
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    clean_ticket = ticket.strip().upper()
    if len(clean_ticket) != 6 or clean_ticket[:2] != "VJ" or not (clean_ticket[2:].isascii() and clean_ticket[2:].isdigit()):
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    for person in passengers:
        if person[0] == clean_ticket:
            raise ValueError(f"Hành khách đã check-in: {clean_ticket}")

    rank = group_rank(group)
    clean_group = GROUPS[rank]
    row, letter = parse_seat(seat)
    clean_seat = f"{row}{letter}"

    for person in passengers:
        if person[2].strip().upper() == clean_seat:
            raise ValueError(f"Ghế {clean_seat} đã có người")

    passengers.append([clean_ticket, clean_group, clean_seat])
    return clean_ticket


def _sort_key(passenger):
    """Khóa xếp thứ tự: (hạng nhóm tăng, -số hàng giảm, chữ ghế tăng)."""
    row, letter = parse_seat(passenger[2])
    return group_rank(passenger[1]), -row, letter


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    copied = [p[:] for p in passengers]
    for i in range(1, len(copied)):
        key_item = copied[i]
        key_val = _sort_key(key_item)
        j = i - 1
        while j >= 0 and _sort_key(copied[j]) > key_val:
            copied[j + 1] = copied[j]
            j -= 1
        copied[j + 1] = key_item
    return copied


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    n = len(passengers)
    cleaned = k_text.strip()
    if not cleaned.isascii() or not cleaned.isdigit():
        raise ValueError(f"Số khách phải từ 1 đến {n}")
    k = int(cleaned)
    if k < 1 or k > n:
        raise ValueError(f"Số khách phải từ 1 đến {n}")

    ordered = boarding_order(passengers)
    selected = [p[0] for p in ordered[:k]]
    selected_set = set(selected)
    passengers[:] = [p for p in passengers if p[0] not in selected_set]
    return selected
