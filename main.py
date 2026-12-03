"""Chương trình menu dòng lệnh kiểm tra mã vận đơn J&T Express. Chạy: python main.py"""
from van_don import make_parcels, normalize, is_valid, check_digit, invalid_codes, receive


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== J&T EXPRESS - BƯU CỤC THỦ ĐỨC =====")
    print("1. Kiểm tra mã vận đơn")
    print("2. Nhận đơn")
    print("3. Kiểm tra lô mã của đối tác")
    print("4. Xem đơn đã nhận")
    print("5. Thoát")


def check_menu():
    """Chức năng 1, menu phụ: 1 kiểm tra một mã; 2 tính chữ số kiểm tra cho 9 chữ số đầu."""
    print("1. Kiểm tra một mã  2. Tính chữ số kiểm tra")
    sub_choice = input("Chọn: ").strip()
    match sub_choice:
        case "1":
            raw_code = input("Mã vận đơn: ")
            try:
                code = normalize(raw_code)
                if is_valid(code):
                    print(f"Mã {code} hợp lệ.")
                else:
                    print(f"Mã {code} sai chữ số kiểm tra.")
            except ValueError as err:
                print(f"Lỗi: {err}")
        case "2":
            body = input("9 chữ số đầu: ").strip()
            try:
                digit = check_digit(body)
                print(f"Mã đầy đủ: JT{body}{digit}")
            except ValueError as err:
                print(f"Lỗi: {err}")
        case _:
            print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    parcels = make_parcels()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                check_menu()
            case "2":
                code_text = input("Mã vận đơn: ")
                receiver = input("Người nhận: ")
                try:
                    parcel = receive(parcels, code_text, receiver)
                    print(f"Đã nhận {parcel[0]} cho {parcel[1]}. Có {len(parcels)} đơn.")
                except ValueError as err:
                    print(f"Lỗi: {err}")
            case "3":
                batch_input = input("Danh sách mã (cách nhau dấu phẩy): ")
                if batch_input.strip() == "":
                    print("Hợp lệ 0/0 mã.")
                else:
                    codes = batch_input.split(",")
                    bad_codes = invalid_codes(codes)
                    total = len(codes)
                    valid_count = total - len(bad_codes)
                    print(f"Hợp lệ {valid_count}/{total} mã.")
                    if bad_codes:
                        print("Mã sai: " + ", ".join(bad_codes))
            case "4":
                for idx, parcel in enumerate(parcels, start=1):
                    print(f"{idx}. {parcel[0]} | {parcel[1]}")
            case "5":
                print("Đã đóng ca nhận hàng. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()