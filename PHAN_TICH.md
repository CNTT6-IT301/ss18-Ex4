# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem thứ tự | không có | `<stt>. <mã> \| <nhóm> \| ghế <ghế>` | Danh sách trống: `Không còn khách chờ` |
| 2. Check-in | mã vé, nhóm, ghế (str) | `Đã check-in <mã>` | Sai mã: `Lỗi: Mã vé phải có dạng VJ và 4 chữ số`; trùng mã: `Lỗi: Hành khách đã check-in: <mã>`; sai nhóm: `Lỗi: Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường`; sai ghế: `Lỗi: Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F`; trùng ghế: `Lỗi: Ghế <ghế> đã có người` |
| 3. Mời khách | k (str, đổi sang int) | `Mời lên máy bay: <mã>, <mã>` | k = 0, quá lớn hoặc là chữ: `Lỗi: Số khách phải từ 1 đến <n>`; hết khách: `Không còn khách chờ` |
| 4. Thoát | không có | `Còn <n> khách chờ. Tạm biệt!` | Chọn sai menu: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

Chữ thường (`vj1007`, `thường`, `25d`) hợp lệ và được lưu dạng chuẩn (`VJ1007`, `Thường`, `25D`).

## 2. Luồng chương trình

1. Tạo danh sách mẫu bằng `make_passengers()`.
2. Lặp: in menu, đọc lựa chọn.
3. Chọn 1: xếp trên bản chép rồi in. Chọn 2: đọc 3 giá trị, gọi `check_in`. Chọn 3: đọc k, gọi `board`. Chọn 4: in lời chào và dừng.
4. Gặp `ValueError` thì in `Lỗi: <thông báo>` rồi quay lại menu.

## 3. Khóa so sánh ba tiêu chí

Khóa là tuple `(hạng nhóm, -hàng, chữ ghế)`. Python so lần lượt từng phần tử.

- Hạng nhóm: Hỗ trợ đặc biệt 0, SkyBoss 1, Thường 2 (tăng dần).
- Hàng cần giảm dần nên đổi dấu: hàng 31 thành -31, nhỏ hơn -12 nên đứng trước.
- Chữ ghế tăng dần: A đứng trước F.

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

1. Chép danh sách.
2. Với i từ 1 đến n - 1, giữ `current = result[i]`.
3. Khi phần tử bên trái có khóa lớn hơn `current`, dời nó sang phải.
4. Đặt `current` vào chỗ trống.

```mermaid
flowchart TD
    A[Chép danh sách, i = 1] --> B{i < n?}
    B -- Không --> Z[Trả về bản chép]
    B -- Có --> C["current = result[i], j = i - 1"]
    C --> D{"j >= 0 và key(result[j]) > key(current)?"}
    D -- Có --> E["result[j+1] = result[j], j = j - 1"]
    E --> D
    D -- Không --> F["result[j+1] = current, i = i + 1"]
    F --> B
```

Chạy tay (4 số cuối của mã vé):

| Bước | Chèn (khóa) | Số lần so sánh | Số lần dời | Danh sách đã xếp |
|---|---|---|---|---|
| Đầu | 1001 (2, -12, C) | 0 | 0 | 1001 |
| i=1 | 1002 (1, -2, A) | 1 | 1 | 1002, 1001 |
| i=2 | 1003 (2, -31, F) | 2 | 1 | 1002, 1003, 1001 |
| i=3 | 1004 (0, -18, B) | 3 | 3 | 1004, 1002, 1003, 1001 |
| i=4 | 1005 (2, -31, A) | 3 | 2 | 1004, 1002, 1005, 1003, 1001 |
| i=5 | 1006 (1, -1, C) | 4 | 3 | 1004, 1002, 1006, 1005, 1003, 1001 |

Danh sách gần xếp xong thì Insertion sort gần O(n), xấu nhất O(n²). Bản chép tốn thêm O(n) bộ nhớ.
