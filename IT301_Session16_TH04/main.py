"""Chương trình menu dòng lệnh thứ tự lên máy bay Vietjet Air. Chạy: python main.py"""
from len_may_bay import make_passengers, check_in, boarding_order, board


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETJET AIR - THỨ TỰ LÊN MÁY BAY =====")
    print("1. Xem thứ tự lên máy bay")
    print("2. Check-in hành khách")
    print("3. Mời khách lên máy bay")
    print("4. Thoát")


def show_order_menu(passengers):
    """Chức năng 1: hiển thị danh sách thứ tự lên máy bay."""
    if not passengers:
        print("Không còn khách chờ")
        return
    for i, person in enumerate(boarding_order(passengers), 1):
        print(f"{i}. {person[0]} | {person[1]} | ghế {person[2]}")


def check_in_menu(passengers):
    """Chức năng 2: nhập thông tin check-in cho khách mới."""
    ticket = input("Mã vé: ")
    group = input("Nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): ")
    seat = input("Ghế: ")
    try:
        code = check_in(passengers, ticket, group, seat)
        print(f"Đã check-in {code}")
    except ValueError as error:
        print(f"Lỗi: {error}")


def board_menu(passengers):
    """Chức năng 3: mời k khách đầu danh sách lên máy bay."""
    if not passengers:
        print("Không còn khách chờ")
        return
    k_text = input("Số khách mời lên máy bay: ")
    try:
        boarded = board(passengers, k_text)
        print("Mời lên máy bay: " + ", ".join(boarded))
    except ValueError as error:
        print(f"Lỗi: {error}")


def main():
    """Vòng lặp menu; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    passengers = make_passengers()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        match choice:
            case "1":
                show_order_menu(passengers)
            case "2":
                check_in_menu(passengers)
            case "3":
                board_menu(passengers)
            case "4":
                print(f"Còn {len(passengers)} khách chờ. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
