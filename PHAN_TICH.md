# Phân tích và thiết kế: mã vận đơn J&T

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1.1 Kiểm tra một mã | raw_code (str): chuỗi mã vận đơn người dùng gõ | Mã <MÃ> hợp lệ. hoặc Mã <MÃ> sai chữ số kiểm tra. | Sai định dạng (thiếu/thừa ký tự, không bắt đầu bằng JT, phần số chứa chữ): Lỗi: Mã vận đơn phải gồm JT và 10 chữ số |
| 1.2 Tính chữ số kiểm tra | body (str): chuỗi 9 chữ số đầu | Mã đầy đủ: JT<body + digit> | Không đủ/thừa 9 ký tự hoặc chứa ký tự không phải số: Lỗi: Cần đúng 9 chữ số |
| Menu phụ chức năng 1 | sub_choice (str): "1" hoặc "2" | Chuyển vào luồng 1.1 hoặc 1.2 | Nhập khác "1", "2": Lựa chọn không hợp lệ. |
| 2. Nhận đơn | code_text (str), receiver (str) | Đã nhận <MÃ> cho <Người nhận>. Có <n> đơn. | - Sai dạng: Lỗi: Mã vận đơn phải gồm JT và 10 chữ số<br>- Sai số kiểm tra: Lỗi: Mã vận đơn sai chữ số kiểm tra<br>- Mã trùng: Lỗi: Mã <MÃ> đã được nhận<br>- Tên rỗng/chỉ có dấu cách: Lỗi: Người nhận không được để trống |
| 3. Kiểm tra lô mã | batch_input (str): các mã cách nhau bởi dấu , | Hợp lệ <a>/<n> mã. và Mã sai: <mã 1>, <mã 2>... | - Lô không có mã sai: chỉ in Hợp lệ <n>/<n> mã., không in dòng Mã sai:<br>- Chuỗi rỗng: Hợp lệ 0/0 mã. |
| 4. Xem đơn đã nhận | Không nhập dữ liệu | Danh sách dạng <stt>. <MÃ> \| <Người nhận> | Không có bẫy nhập liệu |
| 5. Thoát & Menu chính | choice (str): "1" đến "5" | Đã đóng ca nhận hàng. Tạm biệt! và kết thúc chương trình | Nhập ngoài khoảng "1"–"5": Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

1. Khởi tạo danh sách parcels = make_parcels() chứa 3 đơn hàng mẫu ban đầu.
2. Bắt đầu vòng lặp vô hạn while True:
   - Gọi show_menu() hiển thị 5 chức năng.
   - Đọc lựa chọn choice từ bàn phím và loại bỏ khoảng trắng thừa hai đầu.
   - Dùng cấu trúc điều hướng match choice:
     - "1": Gọi check_menu(). Đọc sub_choice:
       - Nếu "1": đọc mã, gọi normalize() trong khối try...except ValueError. Nếu hợp lệ dạng thì gọi is_valid() kiểm tra Luhn và in kết quả; nếu bắt được lỗi thì in Lỗi: <thông báo>.
       - Nếu "2": đọc 9 chữ số, gọi check_digit() trong khối try...except ValueError để tính chữ số thứ 10 và in mã đầy đủ.
       - Trường hợp khác: báo Lựa chọn không hợp lệ..
     - "2": Đọc mã vận đơn và tên người nhận. Gọi receive(parcels, code_text, receiver) trong khối try...except ValueError. Nếu thành công thì in xác nhận và tổng số đơn hiện có; nếu thất bại thì giữ nguyên danh sách và in Lỗi: <thông báo>.
     - "3": Đọc chuỗi lô mã. Nếu rỗng in Hợp lệ 0/0 mã.. Ngược lại tách chuỗi bằng split(","), gọi hàm đệ quy invalid_codes(codes) để lọc danh sách mã sai, tính số mã hợp lệ, in Hợp lệ <a>/<n> mã. và chỉ in Mã sai: ... khi danh sách mã sai khác rỗng.
     - "4": Duyệt qua parcels bằng enumerate(..., start=1) và in từng đơn hàng.
     - "5": In câu chào tạm biệt và dùng break để thoát vòng lặp.
     - Trường hợp khác: In thông báo yêu cầu nhập lại số từ 1 đến 5 và tiếp tục vòng lặp.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| clean | text == "" -> trả về "" | Xét ký tự đầu text[0]: nếu là " " hoặc "-" thì bỏ qua và gọi clean(text[1:]); ngược lại nối text[0].upper() + clean(text[1:]) | Mỗi lần gọi đệ quy, độ dài chuỗi text[1:] giảm đi đúng 1 ký tự, sau n bước sẽ chạm chuỗi rỗng "". |
| luhn_sum | digits == "" -> trả về 0 | Lấy chữ số cuối int(digits[-1]), nhân đôi (và trừ 9 nếu > 9) khi double == True, sau đó cộng với luhn_sum(digits[:-1], not double) | Mỗi lần gọi đệ quy, chuỗi digits[:-1] bị cắt bớt 1 ký tự ở cuối, chắc chắn giảm về "". |
| invalid_codes | not codes (list rỗng []) -> trả về [] | Kiểm tra phần tử đầu codes[0].strip(). Nếu sai dạng hoặc sai Luhn thì trả về [raw_code] + invalid_codes(codes[1:]), ngược lại trả về invalid_codes(codes[1:]) | Mỗi bước đệ quy, danh sách codes[1:] giảm đi 1 phần tử, sau n lần gọi sẽ trở thành list rỗng []. |

Chạy tay luhn_sum("8402193752", False):

| Tầng | Chữ số | Gấp đôi? | Giá trị cộng |
|---|---|---|---|
| 1 | 2 | False | 2 |
| 2 | 5 | True | 1 (5 x 2 = 10 -> 10 - 9 = 1) |
| 3 | 7 | False | 7 |
| 4 | 3 | True | 6 (3 x 2 = 6) |
| 5 | 9 | False | 9 |
| 6 | 1 | True | 2 (1 x 2 = 2) |
| 7 | 2 | False | 2 |
| 8 | 0 | True | 0 (0 x 2 = 0) |
| 9 | 4 | False | 4 |
| 10 | 8 | True | 7 (8 x 2 = 16 -> 16 - 9 = 7) |
| 11 | "" | False | 0 (Trường hợp cơ sở -> Tổng = 2 + 1 + 7 + 6 + 9 + 2 + 2 + 0 + 4 + 7 = 40) |

## 4. Chi phí chép chuỗi khi cắt text[1:]

Trong Python, kiểu str là bất biến (immutable), nên mỗi phép cắt lát text[1:] phải cấp phát vùng nhớ mới và sao chép toàn bộ các ký tự còn lại của chuỗi.

Với chuỗi đầu vào có độ dài n:
- Lần gọi thứ 1 (text dài n): cắt text[1:] chép n - 1 ký tự.
- Lần gọi thứ 2 (text dài n - 1): cắt text[1:] chép n - 2 ký tự.
- ...
- Lần gọi thứ n (text dài 1): cắt text[1:] chép 0 ký tự.

Tổng số ký tự phải sao chép qua toàn bộ quá trình đệ quy là tổng cấp số cộng:
S = (n - 1) + (n - 2) + ... + 1 + 0 = n(n - 1)/2 = (n^2 - n)/2

Do đó, độ phức tạp thời gian (và không gian bộ nhớ tạm cấp phát cho các chuỗi con) của hàm clean khi dùng text[1:] là O(n^2).