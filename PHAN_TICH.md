# Phân tích và thiết kế: màn hình bếp Jollibee

## 1. Input / Output

| Chức năng       | Dữ liệu nhập (kiểu)  | Kết quả in ra khi hợp lệ                                    | Thông báo trong các bẫy                                                                                            |
| --------------- | -------------------- | ----------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| 1. Xem màn hình | Không có             | Danh sách mã đơn, tên món và số đơn đang hiện trên màn hình | Màn hình rỗng: Đang hiện 0/6 đơn                                                                                   |
| 2. Thêm đơn     | Tên món (str)        | Đã thêm JBxxx: tên món.                                     | Tên rỗng hoặc dài hơn 40 ký tự: Lỗi: Tên món phải có từ 1 đến 40 ký tự. Màn hình đầy: mã đơn cũ nhất rời màn hình. |
| 3. Làm xong đơn | Mã đơn (str)         | Đã xong JBxxx: tên món.                                     | Mã không tồn tại: Lỗi: Đơn JBxxx không có trên màn hình.                                                           |
| 4. Đo thời gian | N = 1000, 2000, 4000 | Bảng thời gian của ba cách giữ N phần tử gần nhất           | Nếu dữ liệu ít hơn N, vẫn giữ toàn bộ phần tử theo đúng thứ tự.                                                    |
| 5. Thoát        | Lựa chọn 5           | Bếp đóng ca. Tạm biệt!                                      | Lựa chọn sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.                                                  |

## 2. Luồng chương trình

1. Khởi tạo Board bằng make_board(), tạo sẵn 5 đơn.
2. Hiển thị menu và nhận lựa chọn từ người dùng.
3. Nếu chọn 1: Hiển thị danh sách đơn và số đơn đang có.
4. Nếu chọn 2: Nhập tên món, kiểm tra dữ liệu, cấp mã và thêm đơn. Nếu màn hình đầy, đơn cũ nhất tự rời màn hình.
5. Nếu chọn 3: Nhập mã đơn, tìm và xóa đơn đã hoàn thành.
6. Nếu chọn 4: Đo thời gian ba cách giữ N phần tử gần nhất.
7. Nếu chọn 5: Thông báo và kết thúc chương trình.
8. Nếu nhập sai: Hiển thị thông báo lỗi và quay lại menu.

## 3. Ba cách giữ N phần tử gần nhất

| Cách          | Mỗi lần thêm (Big-O theo N) | m lần thêm |
| ------------- | --------------------------- | ---------- |
| del items[0]  | O(N) khi danh sách đầy      | O(mN)      |
| Cắt lát       | O(N)                        | O(mN)      |
| deque(maxlen) | O(1)                        | O(m)       |

### Bảng đo thời gian thực tế

Phiên bản Python, máy đo: Python 3.12, Windows 11.

| N     | del items[0] (ms) | Cắt lát (ms) | deque (ms) |
| ----- | ----------------- | ------------ | ---------- |
| 1.000 | Chưa đo           | Chưa đo      | Chưa đo    |
| 2.000 | Chưa đo           | Chưa đo      | Chưa đo    |
| 4.000 | Chưa đo           | Chưa đo      | Chưa đo    |

### Nhận xét

- Khi N tăng, cách dùng del và cắt lát thường mất nhiều thời gian hơn.
- deque(maxlen=N) có thời gian thêm phần tử gần như không đổi vì append() có độ phức tạp O(1).
- Khi N tăng gấp đôi, thời gian thực tế có thể tăng khác nhau tùy phương pháp và cấu hình máy tính.

## 4. finish và kết luận

### Phân tích finish()

Hàm finish() sử dụng remove() để xóa đơn theo mã.

- remove() có độ phức tạp O(N) vì phải tìm phần tử cần xóa.
- Với màn hình chỉ chứa tối đa 6 đơn, số phần tử cần duyệt rất nhỏ nên sử dụng remove() là hợp lý.
- Nếu N = 100.000, remove() có thể phải duyệt rất nhiều phần tử, gây chậm khi xóa thường xuyên.

### Kết luận

deque(maxlen=N) phù hợp với màn hình bếp Jollibee vì tự động giữ N đơn gần nhất và loại bỏ đơn cũ nhất khi thêm đơn mới.

Đối với màn hình có 6 đơn, remove() vẫn đáp ứng tốt yêu cầu. Với hệ thống nhật ký có hàng nghìn hoặc hàng trăm nghìn phần tử, deque giúp tối ưu thao tác thêm dữ liệu so với list.
