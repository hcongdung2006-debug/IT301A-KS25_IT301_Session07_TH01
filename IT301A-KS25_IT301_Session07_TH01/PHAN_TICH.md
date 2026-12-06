# Phân tích và thiết kế: quầy thuốc Long Châu

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem quầy thuốc** | Không | Danh sách từng thuốc: `<i>. <mã> \| <tên> \| <số hộp> hộp` và dòng trạng thái `Đang lưu <size>/<capacity> ô, đã chép <copies> lần` | Quầy chỉ lấy `size` ô đã lưu, bỏ qua các ô đệm `None` còn trống |
| **2. Nhập thuốc** | `Mã thuốc` (str), `Tên thuốc` (str), `Số hộp` (str) | - Mã mới: `Đã thêm mới <MÃ>: còn <n> hộp.`<br>- Mã đã có: `Đã cộng thêm <MÃ>: còn <n> hộp.` (bỏ qua tên nhập) | - Mã sai: `Lỗi: Mã thuốc phải có dạng LC và 3 chữ số`<br>- Tên trống (mã mới): `Lỗi: Tên thuốc không được để trống`<br>- Số hộp sai: `Lỗi: Số hộp phải là số nguyên dương` |
| **3. Tra cứu thuốc** | `Mã thuốc` (str) | `Vị trí <i>: <tên>, còn <n> hộp (so sánh <k> mã).` | Không tìm thấy: `Không có thuốc này (so sánh <k> mã).` |
| **4. Bán thuốc** | `Mã thuốc` (str), `Số hộp` (str) | `Đã bán <MÃ>: còn <n> hộp.` | - Mã không tồn tại: `Lỗi: Không có thuốc <MÃ>`<br>- Số hộp sai: `Lỗi: Số hộp phải là số nguyên dương`<br>- Bán quá tồn: `Lỗi: Không đủ hàng: còn <n> hộp` |
| **5. Thoát & Menu chính** | Lựa chọn `1-5` (str) | Chọn `5` in `Đã đóng quầy. Chúc sức khỏe!` và thoát | Nhập ngoài `1–5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. **Khởi tạo:** Gọi `make_shelf()` tạo đối tượng `DrugArray` với 3 thuốc mẫu (`size = 3, capacity = 4, copies = 0, checks = 0`).
2. **Vòng lặp menu (`while True`):**
   * Gọi `show_menu()` in menu 5 chức năng.
   * Đọc lựa chọn người dùng từ `input("Chọn chức năng (1-5): ")`.
   * **Chọn 1:** Gọi `show_shelf(shelf)` lấy danh sách qua `shelf.items()`, in từng thuốc kèm chỉ số và dòng thống kê `size/capacity` và `copies`.
   * **Chọn 2:** Nhập mã, tên, số hộp; gọi `receive(shelf, code, name, qty_text)`. In thông báo thêm mới hoặc cộng dồn; nếu lỗi bắt `ValueError` và in `Lỗi: <thông báo>`.
   * **Chọn 3:** Nhập mã, đặt `shelf.checks = 0`, gọi `shelf.find(code)`. Nếu thấy thì in vị trí (1-based), tên, tồn và số lần so sánh; nếu không thấy thì in không có thuốc kèm số lần so sánh.
   * **Chọn 4:** Nhập mã, số hộp; gọi `sell(shelf, code, qty_text)`. In số hộp còn lại; nếu lỗi bắt `ValueError` và in `Lỗi: <thông báo>`.
   * **Chọn 5:** In `Đã đóng quầy. Chúc sức khỏe!` và thoát vòng lặp (`break`).
   * **Lựa chọn khác:** In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và lặp lại.

## 3. Mảng động khi thêm 1 đến 9 thuốc

| Lần thêm | size | capacity | copies (cộng dồn) |
|---|---|---|---|
| 1 | 1 | 1 | 0 |
| 2 | 2 | 2 | 1 (chép 1) |
| 3 | 3 | 4 | 3 (1 + 2) |
| 4 | 4 | 4 | 3 |
| 5 | 5 | 8 | 7 (3 + 4) |
| 6 | 6 | 8 | 7 |
| 7 | 7 | 8 | 7 |
| 8 | 8 | 8 | 7 |
| 9 | 9 | 16 | 15 (7 + 8) |

* **Tổng số lần chép khi thêm $n$ thuốc:**
  Các lần mở rộng xảy ra tại các mốc lũy thừa của $2$ nhỏ hơn $n$: $1, 2, 4, 8, \dots, 2^k$. Tổng số lần sao chép là:
  $$1 + 2 + 4 + \dots + 2^k = 2^{k+1} - 1 < 2n$$
  Như vậy tổng số lượt sao chép luôn **nhỏ hơn $2n$** (khoảng dưới $2n$ lần chép cho $n$ lần thêm).
* **Vì sao thêm vào cuối vẫn nhanh tính trung bình (amortized $O(1)$)?**
  Tuy thỉnh thoảng một lần `append` phải tốn $O(n)$ để cấp phát gấp đôi và sao chép, nhưng sau mỗi lần gấp đôi lại có rất nhiều lần thêm tiếp theo không cần sao chép (chỉ tốn $O(1)$). Chia đều tổng chi phí dưới $2n$ lượt chép (cộng $n$ lượt gán mới) cho $n$ lần thêm, chi phí trung bình (khấu hao) của mỗi lần `append` chỉ khoảng $\le 3$ thao tác, tức là **$O(1)$**.

## 4. Tìm theo mã và Big-O

* **Số lần so sánh của `find` (trên $n$ thuốc):**
  * Mã ở đầu danh sách (chỉ số `0`): **1 lần** so sánh.
  * Mã ở cuối danh sách (chỉ số `n - 1`): **$n$ lần** so sánh.
  * Mã không có trong danh sách: **$n$ lần** so sánh.

| Thao tác | Big-O | Lý do |
|---|---|---|
| `append` (không đổi vùng) | $O(1)$ | Chỉ gán trực tiếp vào `self._data[self._size]` và tăng `self._size` |
| `append` (khi đổi vùng) | $O(n)$ | Phải cấp phát mảng mới kích thước $2n$ và chép toàn bộ $n$ phần tử sang |
| `append` (trung bình / khấu hao) | $O(1)$ | Tổng số phép chép qua $n$ lần thêm nhỏ hơn $2n$, chia đều cho $n$ là hằng số |
| `find` | $O(n)$ | Tìm kiếm tuần tự từ đầu đến cuối; trường hợp xấu nhất duyệt cả $n$ phần tử |
| `items` | $O(n)$ | Duyệt đúng $n$ phần tử đầu tiên (`range(self._size)`) để tạo list kết quả |
