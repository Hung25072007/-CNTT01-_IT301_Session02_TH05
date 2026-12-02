# Phân tích và thiết kế: nhật ký quẹt thẻ Viettel Tower

## 1. Input / Output

| **Chức năng** | **Dữ liệu nhập (kiểu)** | **Kết quả in ra khi hợp lệ** | **Thông báo trong các bẫy** |
|---|---|---|---|
| 1. Xem lượt gần nhất | k (số nguyên dương) | In k lượt mới nhất trước theo dạng `<i>. HH:MM \| mã thẻ` | `Lỗi: Số lượt phải là số nguyên dương` |
| 2. Ghi lượt mới | Mã thẻ (chuỗi), giờ HH:MM (chuỗi) | Thêm lượt quẹt vào cuối nhật ký | `Lỗi: Mã thẻ phải gồm VT và 4 chữ số`; `Lỗi: Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59`; `Lỗi: Giờ quẹt không được sớm hơn lượt trước (HH:MM)` |
| 3.1. Đếm lượt thẻ | Mã thẻ (chuỗi) | In tổng số lượt quẹt của thẻ | `Lỗi: Mã thẻ phải gồm VT và 4 chữ số` |
| 3.2. Giờ đông nhất | Không cần nhập | In giờ có nhiều lượt quẹt nhất; nếu bằng nhau lấy giờ sớm hơn | Nhật ký rỗng: không có lượt quẹt |
| 4. Đo hiệu năng | n = 20.000, 40.000, 80.000 | In bảng thời gian thực hiện hai thao tác và tỉ lệ so với lần đo trước | Không có bẫy dữ liệu |
| 5. Thoát | Lựa chọn 5 | `Đã lưu nhật ký. Tạm biệt!` | Không có |
| Menu chính | Số từ 1 đến 5 | Thực hiện chức năng tương ứng | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| Menu phụ | Số 1 hoặc 2 | Thực hiện tra cứu tương ứng | `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

**Bước 1: Khởi tạo**
- Gọi `make_logs()` để tạo nhật ký mẫu.
- Hiển thị menu chính.

**Bước 2: Xử lý lựa chọn**
- Chọn 1: Nhập k, kiểm tra số nguyên dương, lấy k lượt mới nhất và hiển thị.
- Chọn 2: Nhập mã thẻ và giờ quẹt, kiểm tra dữ liệu rồi thêm vào cuối nhật ký.
- Chọn 3: Hiển thị menu phụ:
  - Chọn 1: Nhập mã thẻ và đếm số lượt quẹt.
  - Chọn 2: Tìm giờ có nhiều lượt quẹt nhất.
- Chọn 4: Chạy benchmark với n = 20.000, 40.000 và 80.000.
- Chọn 5: In thông báo và kết thúc chương trình.

**Bước 3: Xử lý lỗi**
- Kiểm tra định dạng mã thẻ, giờ quẹt và số lượt cần xem.
- Bắt lỗi nhập sai bằng `try-except`.
- Nếu giờ quẹt mới sớm hơn giờ cuối, từ chối thêm dữ liệu.
- Khi nhập sai menu, in thông báo tương ứng và quay lại menu.
- Chương trình không dừng đột ngột khi gặp dữ liệu sai.

## 3. Big-O

Gọi:
- n: Tổng số lượt quẹt trong nhật ký.
- k: Số lượt cần xem.
- 24: Số khung giờ trong ngày.

| **Thao tác** | **Thời gian** | **Bộ nhớ phụ** | **Lý do** |
|---|---|---|---|
| Xem k lượt gần nhất | O(k) | O(k) | Lấy và đảo ngược k phần tử cuối |
| Ghi lượt mới | O(1) trung bình | O(1) | Dùng `append()` để thêm phần tử |
| Đếm lượt theo thẻ | O(n) | O(1) | Duyệt toàn bộ nhật ký một lần |
| Tìm giờ đông nhất | O(n) | O(1) | Dùng danh sách cố định 24 phần tử để đếm lượt theo giờ |

**Giải thích:**

- Xem k lượt gần nhất chỉ xử lý tối đa k phần tử cuối danh sách.
- Ghi lượt mới dùng `append()`, có độ phức tạp O(1) trung bình.
- Đếm lượt theo thẻ phải duyệt toàn bộ n lượt quẹt.
- Tìm giờ đông nhất duyệt n lượt để đếm, sau đó duyệt 24 khung giờ. Vì 24 là hằng số nên độ phức tạp là O(n).
- Bộ nhớ phụ của chức năng tìm giờ đông nhất luôn cố định 24 phần tử, không tăng theo số lượt quẹt.

## 4. Số đo trên máy của bạn

Phiên bản Python: Python 3.x (ghi phiên bản thực tế bằng lệnh `python --version`).

Máy đo: Laptop Lenovo, CPU và RAM theo cấu hình máy.

Sử dụng thư viện `timeit` để đo thời gian trung bình một lần gọi hàm trên dữ liệu giả lập.

| **n** | **Đếm lượt một thẻ (ms)** | **Giờ đông nhất (ms)** |
|---|---:|---:|
| 20.000 | ... | ... |
| 40.000 | ... | ... |
| 80.000 | ... | ... |

**Nhận xét:**

- Hai thao tác đếm lượt theo thẻ và tìm giờ đông nhất đều có độ phức tạp O(n).
- Khi số lượt quẹt tăng gấp đôi, thời gian thực hiện dự kiến tăng khoảng 2 lần.
- Nếu thời gian thực tế tăng gần 2 lần thì kết quả phù hợp với phân tích Big-O.
- Kết quả có thể chênh lệch do CPU, RAM, hệ điều hành và các chương trình chạy nền.
- Không thể kết luận chính xác từ một lần đo vì thời gian thực thi có thể bị ảnh hưởng bởi nhiều yếu tố. Cần đo nhiều lần và so sánh xu hướng.
