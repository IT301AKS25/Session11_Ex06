# PHÂN TÍCH VÀ THIẾT KẾ: HỆ THỐNG MÀN HÌNH BẾP JOLLIBEE

## 1. Phân tích Input / Output

| Chức năng | Input | Output |
|---|---|---|
| 1. Xem màn hình | Không có | Danh sách đơn hàng và số đơn đang hiển thị. |
| 2. Thêm đơn | Tên món (str) | Thêm đơn mới, cấp mã JBxxx. Nếu màn hình đầy, đơn cũ nhất rời màn hình. |
| 3. Bếp làm xong đơn | Mã đơn (str) | Xóa đơn hoàn thành và trả về thông tin đơn. |
| 4. Đo thời gian | N = 1000, 2000, 4000 | Bảng so sánh thời gian của ba cách giữ N phần tử gần nhất. |
| 5. Thoát | Lựa chọn 5 | In thông báo và kết thúc chương trình. |

### Các trường hợp đặc biệt

- Tên món trống hoặc chỉ chứa khoảng trắng: báo lỗi tên món phải có từ 1 đến 40 ký tự.
- Tên món dài hơn 40 ký tự: báo lỗi và không thêm đơn.
- Mã đơn không có trên màn hình: báo lỗi, không thay đổi danh sách.
- Nhập mã đơn bằng chữ thường: chuyển thành chữ hoa trước khi tìm kiếm.
- Màn hình chưa đủ 6 đơn: thêm đơn mà không loại bỏ đơn cũ.
- Màn hình đủ 6 đơn: tự động loại bỏ đơn cũ nhất khi thêm đơn mới.
- Nhập lựa chọn menu không hợp lệ: thông báo lỗi và quay lại menu.

## 2. Luồng xử lý chương trình

1. Khởi tạo màn hình bếp bằng make_board(), tạo sẵn 5 đơn hàng.
2. Hiển thị menu và nhận lựa chọn từ người dùng.
3. Nếu chọn 1: Duyệt deque, hiển thị mã đơn, tên món và số đơn hiện tại.
4. Nếu chọn 2: Nhập tên món, kiểm tra dữ liệu, tạo mã đơn mới và thêm vào deque.
5. Nếu màn hình đã đủ 6 đơn, deque(maxlen=6) tự động loại bỏ đơn cũ nhất.
6. Nếu chọn 3: Nhập mã đơn, chuẩn hóa mã, tìm và xóa đơn hoàn thành.
7. Nếu chọn 4: Sử dụng timeit đo thời gian thực hiện ba phương pháp với N = 1000, 2000, 4000 và m = 20000.
8. Nếu chọn 5: Thông báo kết thúc chương trình.
9. Nếu nhập sai: Hiển thị thông báo lỗi và tiếp tục vòng lặp.

## 3. Phân tích độ phức tạp Big-O

Gọi N là số phần tử tối đa được giữ và m là tổng số lần thêm.

| Phương pháp | Độ phức tạp mỗi lần thêm | Tổng m lần thêm |
|---|---|---|
| del items[0] | O(N) khi danh sách đầy | O(mN) |
| Cắt lát items[-n:] | O(N) | O(mN) |
| deque(maxlen=N) | O(1) | O(m) |

### Giải thích

**Cách 1: del items[0]**

Khi danh sách đầy, xóa phần tử đầu tiên khiến các phần tử phía sau phải dịch chuyển vị trí. Vì vậy thao tác có độ phức tạp O(N).

**Cách 2: Cắt lát**

Sau mỗi lần thêm, chương trình tạo danh sách mới bằng items[-n:]. Việc sao chép tối đa N phần tử khiến độ phức tạp mỗi lần thêm là O(N).

**Cách 3: deque(maxlen=N)**

Deque tự động loại bỏ phần tử cũ nhất khi đạt giới hạn maxlen. Thao tác append() có độ phức tạp O(1), không cần tự viết lệnh xóa.

## 4. Bảng đo thời gian thực tế

Máy đo: Windows 11, Python 3.x.

Số lần thêm: m = 20.000.

Thời gian được đo bằng timeit với number=1, đơn vị mili giây (ms).

| N | del items[0] (ms) | Cắt lát (ms) | deque (ms) |
|---:|---:|---:|---:|
| 1.000 | Điền số đo | Điền số đo | Điền số đo |
| 2.000 | Điền số đo | Điền số đo | Điền số đo |
| 4.000 | Điền số đo | Điền số đo | Điền số đo |

### Nhận xét số liệu

Sau khi chạy chương trình, so sánh thời gian ở ba mức N:

- Khi N tăng gấp đôi, phương pháp xóa đầu list thường tăng thời gian do phải dịch chuyển nhiều phần tử hơn.
- Phương pháp cắt lát tăng thời gian do phải sao chép lại danh sách sau mỗi lần thêm.
- deque(maxlen=N) có thời gian gần như ổn định vì thao tác thêm có độ phức tạp O(1).

Tỉ lệ tăng thời gian thực tế phụ thuộc vào cấu hình máy tính và môi trường Python.

## 5. Phân tích hàm finish()

Hàm finish() sử dụng remove() để xóa đơn hàng đã hoàn thành khỏi deque.

- remove() phải duyệt tìm phần tử cần xóa nên có độ phức tạp O(N).
- Với màn hình Jollibee chỉ có tối đa 6 đơn, số phần tử cần duyệt rất nhỏ.
- Vì vậy sử dụng remove() đơn giản, dễ hiểu và đáp ứng tốt yêu cầu.

Nếu N = 100.000, việc tìm và xóa phần tử bằng remove() có thể mất nhiều thời gian hơn. Khi đó nên cân nhắc cấu trúc dữ liệu phù hợp với thao tác tìm kiếm và xóa thường xuyên.

## 6. Kết luận

Deque(maxlen=N) phù hợp với màn hình bếp Jollibee vì tự động giữ lại N đơn gần nhất, loại bỏ đơn cũ nhất khi thêm đơn mới và có thao tác append() O(1).

Với màn hình chỉ chứa 6 đơn, việc sử dụng remove() để xóa đơn hoàn thành vẫn hiệu quả.

Đối với hệ thống nhật ký cần lưu hàng nghìn hoặc hàng trăm nghìn sự kiện gần nhất, deque(maxlen=N) là lựa chọn phù hợp hơn so với việc liên tục xóa đầu list hoặc cắt lát danh sách.