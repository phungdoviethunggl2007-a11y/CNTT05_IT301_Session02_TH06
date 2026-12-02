# Phân tích và thiết kế: sổ quỹ Circle K
## 1. Input / Output
| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1.1 Xem toàn bộ | Lựa chọn (str) | Danh sách giao dịch kèm số dư sau từng giao dịch | Lựa chọn không hợp lệ. |
| 1.2 Xem giao dịch gần nhất | Số lượng k (int) | In k giao dịch mới nhất trước | Lỗi: Số giao dịch phải là số nguyên dương |
| 2. Ghi giao dịch | Loại giao dịch (str), số tiền (str) | Thêm giao dịch mới, in mã và số dư hiện tại | Lỗi: Loại giao dịch phải là THU hoặc CHI; Lỗi: Số tiền phải là số nguyên dương; Lỗi: Không đủ tiền trong quỹ: số dư ... |
| 3.1 Báo cáo tổng thu chi | Lựa chọn (str) | Tổng thu, tổng chi và số dư cuối | Lựa chọn không hợp lệ. |
| 3.2 Top 3 khoản chi | Lựa chọn (str) | In 3 khoản chi lớn nhất theo thứ tự giảm dần | Chưa có khoản chi nào. |
| 4. Đo hiệu năng | Không có | Bảng thời gian tính số dư và kích thước list sổ | Không có |
| Menu chính, menu phụ | Lựa chọn (str) | Thực hiện chức năng tương ứng | Lựa chọn không hợp lệ; Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình
- Bắt đầu chương trình, tạo sổ quỹ mẫu bằng `make_book()`.
- Hiển thị menu chính gồm 5 chức năng.
- Nếu chọn 1: mở menu xem sổ quỹ.
  - Chọn 1: gọi `running_balances()` để tính số dư sau từng giao dịch rồi in toàn bộ sổ.
  - Chọn 2: nhập số lượng k, lấy k giao dịch gần nhất và in theo thứ tự mới nhất trước.
- Nếu chọn 2: nhập loại giao dịch và số tiền.
  - Gọi `add_tx()` để kiểm tra dữ liệu.
  - Nếu hợp lệ, thêm giao dịch vào cuối sổ và in mã giao dịch cùng số dư.
  - Nếu không hợp lệ, in thông báo lỗi và giữ nguyên sổ.
- Nếu chọn 3: mở menu báo cáo.
  - Chọn 1: gọi `totals()` để tính tổng thu, tổng chi và số dư.
  - Chọn 2: gọi `top_expenses()` để lấy 3 khoản chi lớn nhất.
- Nếu chọn 4: gọi `benchmark()` để đo thời gian tính số dư và dung lượng list sổ.
- Nếu chọn 5: in số dư cuối ca và kết thúc chương trình.
- Nếu nhập lựa chọn không hợp lệ, thông báo lỗi và quay lại menu.

## 3. Hai cách tính số dư từng dòng
| Cách | Số phép cộng với n giao dịch | Big-O | Ước tính với 40.000 |
|---|---|---|---|
| Cộng lại từ đầu cho mỗi dòng | 1 + 2 + ... + n = n(n+1)/2 | O(n²) | 800.020.000 lượt cập nhật số dư |
| Một lượt duyệt | n | O(n) | 40.000 lượt cập nhật số dư |
Nhận xét:
- Cách cộng lại từ đầu cho mỗi dòng phải duyệt lại các giao dịch trước đó, nên số phép tính tăng rất nhanh khi số giao dịch tăng.
- Cách một lượt duyệt chỉ cần giữ số dư hiện tại, mỗi giao dịch được xử lý đúng một lần.
- Vì vậy, chương trình sử dụng cách một lượt duyệt trong hàm `running_balances()` để tiết kiệm thời gian.

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo:
- Python: 3.13.5
- Máy đo: Môi trường chạy Python của ChatGPT
| n | Tính số dư (ms) | getsizeof list sổ (byte) |
|---|---:|---:|
| 20.000 | 1.62 | 173.016 |
| 40.000 | 1.93 | 351.064 |
| 80.000 | 4.28 | 711.960 |
Nhận xét:
- Khi số giao dịch tăng, thời gian tính số dư cũng tăng.
- Khi số giao dịch tăng gấp đôi, dung lượng list sổ cũng tăng gần gấp đôi.
- Hàm balance() chỉ duyệt qua danh sách một lần nên có độ phức tạp O(n).
- Cách tính này phù hợp với sổ quỹ có số lượng giao dịch lớn.
- sys.getsizeof() chỉ đo kích thước list bên ngoài, chưa tính toàn bộ dữ liệu bên trong.