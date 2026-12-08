class DonThuocData:
    def __init__(self, capacity):
        self._size = 0
        self._capacity = capacity
        self._data = [None] * capacity

    def __size__(self):
        return self._size

    def _money(self, amount):
        return f"{amount:,}".replace(",", ".") + "đ"

    def _add_order(self, code, amount_text):
        code = str(code).strip().upper()
        if self._size == self._capacity:
            print("Danh sách đã đầy")
        elif len(code) != 6 or code[:2] != "PC" or not code[2:].isdigit():
            print("Lỗi: Mã đơn phải có dạng PC và 4 chữ số")
        else:
            try:
                amount = int(str(amount_text).strip())
            except ValueError:
                print("Lỗi: Số tiền phải là số nguyên dương")
                return

            if amount <= 0:
                print("Lỗi: Số tiền phải là số nguyên dương")
            else:
                self._data[self._size] = [code, "MOI", amount]
                self._size += 1
                print(f"Đã nhận đơn {code} ({self._money(amount)}).")

    def _cancel_order(self, code):
        code = str(code).strip().upper()
        if self._size == 0:
            print("Danh sách rỗng")
        else:
            count = 0
            for i in range(0, self._size):
                if self._data[i][0] == code and self._data[i][1] == "MOI":
                    self._data[i][1] = "HUY"
                    count += 1
            if count == 0:
                print(f"Lỗi: Không có đơn {code} đang chờ")
            else:
                print(f"Đã hủy {count} đơn.")

    def _compact(self):
        write = 0
        assigns = 0
        for read in range(0, self._size):
            if self._data[read][1] == "MOI":
                if read != write:
                    # Đổi chỗ để dồn đơn MOI lên đầu và giữ nguyên thứ tự
                    temp = self._data[write]
                    self._data[write] = self._data[read]
                    self._data[read] = temp
                    assigns += 2
                write += 1
        return write, assigns

    def _drop_cancelled(self):
        if self._size == 0:
            print("Đã bỏ 0 đơn hủy. Còn 0 đơn.")
        else:
            kept, _ = self._compact()
            removed = self._size - kept
            for i in range(kept, self._size):
                self._data[i] = None
            self._size = kept
            print(f"Đã bỏ {removed} đơn hủy. Còn {self._size} đơn.")

    def _merge_duplicates(self):
        if self._size == 0:
            print("Đã gộp 0 đơn trùng. Còn 0 đơn.")
        else:
            write = 1
            for read in range(1, self._size):
                # Chỉ giữ lại đơn khi mã khác với đơn cuối cùng trong phần đã giữ
                if self._data[read][0] != self._data[write - 1][0]:
                    if write != read:
                        self._data[write] = self._data[read]
                    write += 1
            removed = self._size - write
            for i in range(write, self._size):
                self._data[i] = None
            self._size = write
            print(f"Đã gộp {removed} đơn trùng. Còn {self._size} đơn.")

    def _reverse(self):
        if self._size == 0:
            print("Danh sách rỗng")
        else:
            left = 0
            right = self._size - 1
            while left < right:
                temp = self._data[left]
                self._data[left] = self._data[right]
                self._data[right] = temp
                left += 1
                right -= 1
            print("Đã đảo thứ tự danh sách.")

    def _viewlist(self):
        if self._size == 0:
            print("Chưa có đơn nào.")
        else:
            for i in range(0, self._size):
                order = self._data[i]
                print(f"{i + 1}. {order[0]} | {order[1]} | {self._money(order[2])}")
            print(f"Tổng: {self._size} đơn")


# Nạp 9 đơn mẫu trong ngày của Pharmacity
SAMPLE = [
    ["PC1001", "MOI", 120000], ["PC1002", "HUY", 45000], ["PC1003", "MOI", 89000], ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1006", "MOI", 310000],
]

orders = DonThuocData(100)  # Quản lý tối đa 100 đơn trong ngày
for i in range(0, len(SAMPLE)):
    orders._data[orders._size] = SAMPLE[i][:]
    orders._size += 1

print("Danh sách đơn ban đầu:")
orders._viewlist()
print(f"Có tổng số {orders.__size__()} đơn trong danh sách\n")

# Thử các thao tác dọn danh sách giống màn hình mẫu
orders._merge_duplicates()
orders._cancel_order("pc1005")
orders._drop_cancelled()
orders._viewlist()
print()

# Thử nhập dữ liệu sai và nhận thêm đơn mới
orders._add_order("PC12", "1000")
orders._add_order("PC1007", "0")
orders._add_order(" pc1007", "75000")

# Đảo thứ tự để xem đơn mới nhất lên đầu
orders._reverse()
print("Danh sách sau khi đảo thứ tự:")
orders._viewlist()
