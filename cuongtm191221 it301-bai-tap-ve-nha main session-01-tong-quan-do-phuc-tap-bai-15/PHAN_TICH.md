# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

=
Bộ Dữ liệu (buyers, min_orders) Kết quả đúng Kết quả của mã AI Đúng / Sai Sau khi sửa (hàm 1 / hàm 2)
1 (["KH01", "KH01", "KH02"], 2) ["KH01"] [] Sai ["KH01"] / ["KH01"]
2 (["KH03", "kh03 "], 1) ["KH03"] [] Sai ["KH03"] / ["KH03"]
3 (["KH09", "KH02", "KH09", "KH02"], 1) ["KH02", "KH09"] ["KH09", "KH02"] Sai ["KH02", "KH09"] / ["KH02", "KH09"]
4 (["KH01", "KH01", "KH02", "KH02", "KH02"], 3) ["KH02"] [] Sai ["KH02"] / ["KH02"]
5 ([], 2) [] [] Đúng [] / []
6 50.000 đơn của 25.000 khách, mỗi khách có 2 đơn; min_orders = 1 25.000 mã khách đã chuẩn hóa, sắp xếp tăng dần Kết quả lý thuyết giống kết quả đúng; thời gian chạy rất lớn Chưa đo mã AI Hai hàm trả về 25.000 mã đ

## 2. Các lỗi tìm được

Lỗi Bộ dữ liệu làm lộ lỗi Dòng lệnh gây lỗi Nguyên nhân

1. Sai điều kiện ngưỡng Bộ 1 buyers.count(b) > min_orders Dùng > thay vì >=, khiến khách có đúng số đơn tối thiểu bị loại.
2. Không chuẩn hóa mã khách Bộ 2 buyers.count(b) count() so sánh chuỗi nguyên bản nên "KH03" và "kh03 " bị xem là hai mã khác nhau.
3. Không sắp xếp kết quả Bộ 3 result.append(b) và return result Khách được thêm theo thứ tự xuất hiện trong danh sách đơn, không theo thứ tự mã tăng dần.

### Chạy tay lỗi 1

### Chạy tay lỗi 2

### Chạy tay lỗi 3

## 3. Độ phức tạp thật của mã AI

Số lần so sánh của count(): (n \times n = n^2).
Số lần so sánh của in result trong trường hợp xấu nhất O(n2).

Big-O thời gian: O(n²).

Bộ nhớ phụ: O(n) vì danh sách result có thể chứa n khách hàng.

Big-O thời gian: ... ; bộ nhớ phụ: ...

Thời gian đo với 50.000 đơn: ... giây (Python ..., máy ...)

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI                   | Quyết định (giữ / sửa / loại bỏ) | Lý do                                  |
| -------------------------------------- | -------------------------------- | -------------------------------------- |
| Vòng lặp `for b in buyers`             | Giữ                              | Dùng để duyệt danh sách.               |
| `buyers.count(b) > min_orders`         | Sửa                              | Chuẩn hóa mã và đổi > thành >=.        |
| `b not in result` và `append`          | Giữ                              | Tránh thêm khách trùng lặp.            |
| Giá trị trả về `result`                | Sửa                              | Phải sắp xếp trước khi trả về.         |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | Loại bỏ                          | Phân tích độ phức tạp không chính xác. |

## 5. Giải pháp thứ hai

Ý tưởng:

Mã giả:

| Tiêu chí                         | Mã AI đã sửa | Giải pháp thứ hai |
| -------------------------------- | ------------ | ----------------- |
| Thời gian (Big-O)                | O(n²)        | O(n log n)        |
| Bộ nhớ phụ (Big-O)               | O(n)         | O(n)              |
| Thời gian đo với 50.000 đơn      |              |                   |
| Dễ đọc                           | Dễ hiểu      | Khó hơn           |
| Phù hợp với 100 đơn / 50.000 đơn |              |                   |

Giải pháp chọn cho báo cáo quý và lý do:
