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


def main():
    """Vòng lặp menu; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    passengers = make_passengers()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        try:
            if choice == "1":
                if not passengers:
                    print("Không còn khách chờ")
                number = 1
                for ticket, group, seat in boarding_order(passengers):
                    print(f"{number}. {ticket} | {group} | ghế {seat}")
                    number += 1
            elif choice == "2":
                ticket = input("Mã vé: ")
                group = input("Nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): ")
                seat = input("Ghế: ")
                print("Đã check-in", check_in(passengers, ticket, group, seat))
            elif choice == "3":
                # Hết khách thì không hỏi số lượng
                if not passengers:
                    print("Không còn khách chờ")
                else:
                    k_text = input("Số khách: ")
                    print("Mời lên máy bay:", ", ".join(board(passengers, k_text)))
            elif choice == "4":
                print(f"Còn {len(passengers)} khách chờ. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except ValueError as error:
            print("Lỗi:", error)


if __name__ == "__main__":
    main()
