PHÂN TÍCH VÀ THIẾT KẾ: DỌN ĐƠN PHARMACITY


1. Input và Output của từng chức năng

Chức năng 1: Xem danh sách đơn
- Đầu vào: không cần nhập gì, chỉ đọc danh sách đơn hiện tại.
- Hợp lệ: in từng đơn theo dạng i. mã | trạng thái | tiền, cuối cùng in Tổng: n đơn.
- Bẫy dữ liệu rỗng: in Chưa có đơn nào., không báo lỗi.

Chức năng 2: Nhận đơn
- Đầu vào: mã đơn (chuỗi gồm PC và 4 chữ số) và số tiền (chuỗi số nguyên dương).
- Hợp lệ: thêm đơn trạng thái MOI vào cuối, in Đã nhận đơn MÃ (tiền).
- Bẫy nhập sai:
  + Mã không đúng dạng PC và 4 chữ số: in Lỗi: Mã đơn phải có dạng PC và 4 chữ số
  + Số tiền bằng 0, âm, số thực hoặc chữ: in Lỗi: Số tiền phải là số nguyên dương

Chức năng 3: Hủy đơn
- Đầu vào: mã đơn (chuỗi).
- Hợp lệ: đổi tất cả đơn có mã đó đang MOI sang HUY, in Đã hủy k đơn.
- Bẫy nhập sai: không có đơn nào hoặc tất cả đã HUY từ trước thì in Lỗi: Không có đơn MÃ đang chờ

Chức năng 4: Dọn danh sách (menu phụ)
- Thao tác 1 (Bỏ đơn hủy): dồn các đơn MOI lên đầu tại chỗ rồi cắt bỏ phần đuôi. Hợp lệ in Đã bỏ k đơn hủy. Còn n đơn. Nếu rỗng hoặc không có đơn hủy thì k bằng 0.
- Thao tác 2 (Gộp đơn trùng liền nhau): giữ đơn đầu tiên của mỗi nhóm trùng mã đứng cạnh nhau. Hợp lệ in Đã gộp k đơn trùng. Còn n đơn. Nếu danh sách rỗng, chỉ có 1 đơn, hoặc trùng mã nhưng không đứng liền nhau (như A, B, A) thì không gộp đơn nào (k bằng 0).
- Thao tác 3 (Đảo thứ tự): dùng 2 chỉ số đi từ hai đầu vào giữa để đổi chỗ. Hợp lệ in Đã đảo thứ tự danh sách. Nếu rỗng hoặc 1 đơn thì giữ nguyên, không lỗi.
- Bẫy chọn sai menu phụ: nhập khác 1, 2, 3 thì in Lựa chọn không hợp lệ.

Chức năng 5: Thoát và chọn sai menu chính
- Chọn 5: in Đã chốt danh sách đơn. Tạm biệt! và dừng chương trình.
- Nhập khác 1 đến 5: in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. rồi quay lại menu.


2. Luồng chương trình

Bước 1: Khởi tạo danh sách đơn mẫu gồm 9 đơn.

Bước 2: Lặp vô hạn: in menu chính và đọc lựa chọn của người dùng.

Bước 3: Rẽ nhánh theo lựa chọn:
- Chọn 1: nếu rỗng thì báo chưa có đơn, ngược lại duyệt từ đầu đến cuối để in từng đơn.
- Chọn 2: nhập mã đơn và số tiền, kiểm tra hợp lệ, nếu sai thì báo lỗi mà không dừng chương trình.
- Chọn 3: nhập mã đơn, duyệt toàn bộ danh sách để chuyển MOI thành HUY, đếm số đơn đã hủy.
- Chọn 4: hiển thị menu phụ và gọi hàm tương ứng:
  + Bỏ đơn hủy: gọi compact để dồn đơn MOI lên đầu, sau đó cắt bỏ phần đuôi bị hủy đúng 1 lần.
  + Gộp đơn trùng: giữ đơn đầu tiên ở vị trí 0, duyệt từ vị trí 1 trở đi; nếu mã khác với mã cuối cùng đã giữ thì ghi tiếp vào vị trí ghi, xong cắt bỏ phần thừa ở cuối.
  + Đảo thứ tự: đặt left bằng 0, right bằng độ dài trừ 1; trong khi left nhỏ hơn right thì đổi chỗ 2 phần tử này rồi tăng left, giảm right.
- Chọn 5: in lời chào và thoát vòng lặp.


3. Chạy tay compact trên 9 đơn mẫu

Danh sách ban đầu (9 đơn):
PC1001(MOI), PC1002(HUY), PC1003(MOI), PC1003(MOI), PC1004(HUY), PC1005(MOI), PC1005(MOI), PC1005(MOI), PC1006(MOI)

Bước đọc 0 (PC1001, MOI):
- Chỉ số đọc: 0, chỉ số ghi: 0 tăng lên 1
- Danh sách: PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006
- Tổng số lần gán: 0

Bước đọc 1 (PC1002, HUY):
- Chỉ số đọc: 1, chỉ số ghi: giữ nguyên 1
- Danh sách: PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006
- Tổng số lần gán: 0

Bước đọc 2 (PC1003, MOI):
- Chỉ số đọc: 2, chỉ số ghi: đổi chỗ vị trí 1 và 2, tăng lên 2
- Danh sách: PC1001, PC1003, PC1002, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006
- Tổng số lần gán: 2

Bước đọc 3 (PC1003, MOI):
- Chỉ số đọc: 3, chỉ số ghi: đổi chỗ vị trí 2 và 3, tăng lên 3
- Danh sách: PC1001, PC1003, PC1003, PC1002, PC1004, PC1005, PC1005, PC1005, PC1006
- Tổng số lần gán: 4

Bước đọc 4 (PC1004, HUY):
- Chỉ số đọc: 4, chỉ số ghi: giữ nguyên 3
- Danh sách: PC1001, PC1003, PC1003, PC1002, PC1004, PC1005, PC1005, PC1005, PC1006
- Tổng số lần gán: 4

Bước đọc 5 (PC1005, MOI):
- Chỉ số đọc: 5, chỉ số ghi: đổi chỗ vị trí 3 và 5, tăng lên 4
- Danh sách: PC1001, PC1003, PC1003, PC1005, PC1004, PC1002, PC1005, PC1005, PC1006
- Tổng số lần gán: 6

Bước đọc 6 (PC1005, MOI):
- Chỉ số đọc: 6, chỉ số ghi: đổi chỗ vị trí 4 và 6, tăng lên 5
- Danh sách: PC1001, PC1003, PC1003, PC1005, PC1005, PC1002, PC1004, PC1005, PC1006
- Tổng số lần gán: 8

Bước đọc 7 (PC1005, MOI):
- Chỉ số đọc: 7, chỉ số ghi: đổi chỗ vị trí 5 và 7, tăng lên 6
- Danh sách: PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1004, PC1002, PC1006
- Tổng số lần gán: 10

Bước đọc 8 (PC1006, MOI):
- Chỉ số đọc: 8, chỉ số ghi: đổi chỗ vị trí 6 và 8, tăng lên 7
- Danh sách: PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006, PC1002, PC1004
- Tổng số lần gán: 12

Kết quả cuối: giữ 7 đơn MOI ở đầu theo đúng thứ tự, 2 đơn HUY ở cuối, tổng cộng 12 lần gán.


4. So sánh remove trong vòng lặp và dồn tại chỗ

Cách 1: Dùng remove trong vòng lặp
- Số phần tử bị dịch: mỗi lần xóa 1 đơn ở giữa, toàn bộ các đơn phía sau phải dịch sang trái 1 ô. Khi có 200.000 đơn và bỏ 100.000 đơn hủy xen kẽ, tổng số lượt dịch lên tới khoảng 5 tỉ lần.
- Độ phức tạp Big-O: O(n bình phương).

Cách 2: Dồn tại chỗ bằng 2 chỉ số
- Số phần tử bị dịch: không phải dịch dây chuyền; mỗi đơn chỉ đổi chỗ tối đa 1 lần, tổng số lần gán tối đa là 2n.
- Độ phức tạp Big-O: O(n).

Vì sao cắt đuôi 1 lần ở cuối (del orders[k:] hoặc gán None phần đuôi) là chấp nhận được?
- Vì phần bị cắt nằm ở cuối danh sách, phía sau không còn phần tử nào cần giữ lại để phải dịch chuyển sang trái.
- Thao tác cắt chỉ chạy đúng 1 lần sau khi duyệt xong, mất thêm tối đa O(n - k) để thu hồi các ô thừa, nên tổng thời gian vẫn giữ nguyên là O(n).
