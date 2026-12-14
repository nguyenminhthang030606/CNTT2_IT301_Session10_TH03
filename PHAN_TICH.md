# Phân tích và thiết kế: mẫu in Sapo

## 1. Input / Output

| Chức năng | Input | Output | Trường hợp lỗi |
|---|---|---|---|
| Xem mẫu | Không | Danh sách mẫu | Không |
| Thêm mẫu | Mẫu (str) | Đã thêm mẫu in | Sai ngoặc, sai độ dài |
| Kiểm tra đúng/sai | Mẫu (str) | Hợp lệ/Không hợp lệ | Mẫu trống, quá dài |
| Chi tiết lỗi | Mẫu (str) | Hợp lệ hoặc vị trí lỗi | Sai ngoặc, thiếu nháy |
| Thoát | Không | Kết thúc | Không |
| Menu | Lựa chọn (str) | Thực hiện chức năng | Menu sai |

## 2. Luồng chương trình

Khởi tạo danh sách mẫu
Hiển thị menu
Nhập lựa chọn
Thực hiện chức năng
In kết quả hoặc lỗi
Quay lại menu (chọn 4 thì thoát)

## 3. Chạy tay check_template

| Mẫu | Ký tự (vị trí) | Ngăn xếp (đáy -> đỉnh) | Kết luận |
|---|---|---|---|
| Giảm (10%] | ( (6) | [(] | Push |
| Giảm (10%] | ] (10) | [(] | Không khớp, báo lỗi |
| ([)] | ( (1) | [(] | Push |
| ([)] | [ (2) | [(, [] | Push |
| ([)] | ) (3) | [(, [] | Không khớp, báo lỗi |

Chỉ đếm số ngoặc không đủ vì không kiểm tra được
thứ tự đóng mở. Ví dụ: ([)].

Stack sử dụng LIFO nên ngoặc mở gần nhất phải
được đóng trước.

## 4. Big-O, bộ nhớ

| Phương thức | Big-O |
|---|---|
| push() | O(1) |
| pop() | O(1) |
| peek() | O(1) |
| is_empty() | O(1) |
| size() | O(1) |
| check_template() | O(n) |
| is_balanced() | O(n) |
| add_template() | O(n) |

- n là độ dài mẫu in.
- Bộ nhớ phụ: O(n).
- Stack chứa nhiều phần tử nhất khi toàn bộ mẫu
  là ngoặc mở chưa được đóng.