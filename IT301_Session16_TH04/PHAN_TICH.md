# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả hợp lệ | Gặp bẫy |
|---|---|---|---|
| 1. Xem thứ tự lên máy bay | Không nhập | In danh sách theo thứ tự ưu tiên trên bản chép | Không còn khách thì báo Không còn khách chờ, không đổi danh sách gốc |
| 2. Check-in hành khách | Mã vé, nhóm, ghế | Chuẩn hóa rồi thêm vào cuối danh sách | Sai mã, sai nhóm, sai ghế hoặc trùng mã, trùng ghế báo Lỗi |
| 3. Mời khách lên máy bay | Số khách k | Xóa k khách đầu theo thứ tự ưu tiên và in mã vé | k <= 0, k > n hoặc chữ báo Lỗi, hết khách báo Không còn khách chờ |
| Menu | Chọn số từ 1 đến 4 | Chạy mục chọn, chọn 4 báo số khách chờ và thoát | Ngoài 1 đến 4 báo Lựa chọn không hợp lệ |

## 2. Luồng chương trình
1. Khởi tạo danh sách 6 hành khách mẫu theo thứ tự check-in.
2. Lặp lại việc in menu chính và nhận lựa chọn từ 1 đến 4.
3. Chọn 1: chép danh sách rồi xếp theo khóa 3 tiêu chí bằng Insertion sort để in ra.
4. Chọn 2: nhập mã vé, nhóm, ghế, kiểm tra hợp lệ và không trùng rồi thêm vào cuối danh sách.
5. Chọn 3: nhập số k từ 1 đến n, lấy k khách đứng đầu thứ tự lên máy bay, xóa khỏi danh sách chờ và in ra.
6. Chọn 4: in số khách còn chờ và thoát, nhập sai báo lỗi rồi lặp lại.

## 3. Khóa so sánh ba tiêu chí
- Mỗi khách đổi thành bộ 3 giá trị: (hạng nhóm, -số hàng, chữ ghế).
  - Hạng nhóm: 0 cho Hỗ trợ đặc biệt, 1 cho SkyBoss, 2 cho Thường (xếp tăng dần).
  - Hàng ghế: lấy số âm của hàng (-row) để khi xếp tăng dần thì hàng lớn hơn đứng trước (ví dụ -31 nhỏ hơn -12 nên hàng 31 lên trước hàng 12).
  - Chữ ghế: xếp tăng dần từ A đến F.

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay
Các bước giải thuật:
- B1: Chép từng khách sang list mới copied.
- B2: Cho i chạy từ 1 đến n - 1. Lấy key_item = copied[i] và đặt j = i - 1.
- B3: Khi j >= 0 và khóa của copied[j] lớn hơn khóa của key_item thì dịch copied[j] sang phải và giảm j đi 1.
- B4: Đặt key_item vào vị trí j + 1.
- B5: Lặp lại đến hết danh sách và trả về copied.

Lưu đồ đơn giản:
    Bắt đầu -> Chép list sang copied -> i = 1..n-1 -> Lưu key_item -> Dịch các phần tử khóa lớn hơn sang phải -> Chèn key_item -> Hết i -> Trả về copied -> Kết thúc

Chạy tay trên 6 khách mẫu (ban đầu: VJ1001, VJ1002, VJ1003, VJ1004, VJ1005, VJ1006):
- Sau i = 1 (xét VJ1002 SkyBoss 2A): VJ1002, VJ1001, VJ1003, VJ1004, VJ1005, VJ1006
- Sau i = 2 (xét VJ1003 Thường 31F): VJ1002, VJ1003, VJ1001, VJ1004, VJ1005, VJ1006
- Sau i = 3 (xét VJ1004 Hỗ trợ đặc biệt 18B): VJ1004, VJ1002, VJ1003, VJ1001, VJ1005, VJ1006
- Sau i = 4 (xét VJ1005 Thường 31A): VJ1004, VJ1002, VJ1005, VJ1003, VJ1001, VJ1006
- Sau i = 5 (xét VJ1006 SkyBoss 1C): VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001
