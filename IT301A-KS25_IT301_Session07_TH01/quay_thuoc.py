"""Nghiệp vụ quầy thuốc Long Châu: danh sách thuốc trên quầy lưu bằng mảng động tự cài.

Mỗi phần tử là một list [mã thuốc, tên thuốc, số hộp]. Lớp DrugArray dùng _data = [None] * capacity như vùng lưu trữ
có số ô cố định: chỉ đọc, gán theo chỉ số; đầy thì tạo vùng gấp đôi và chép sang (đếm vào copies).
"""


class DrugArray:
    """Mảng động chứa thuốc trên quầy: capacity ban đầu 1, gấp đôi khi đầy, không thu gọn."""

    def __init__(self):
        self._capacity = 1
        self._size = 0
        self._data = [None] * self._capacity
        self.copies = 0                          # số phần tử đã chép khi đổi vùng lưu trữ
        self.checks = 0                          # số lần so sánh mã khi tìm

    def size(self):
        """Có sẵn. Số thuốc đang lưu."""
        return self._size

    def capacity(self):
        """Có sẵn. Số ô của vùng lưu trữ hiện tại."""
        return self._capacity

    def get(self, i):
        """Có sẵn. Phần tử tại chỉ số i (0 đến size() - 1); sai báo IndexError("Chỉ số ngoài phạm vi phần tử")."""
        if type(i) is not int or not 0 <= i < self._size:
            raise IndexError("Chỉ số ngoài phạm vi phần tử")
        return self._data[i]

    def _resize(self, new_capacity):
        """Tạo vùng lưu trữ mới kích thước new_capacity và chép toàn bộ phần tử sang."""
        new_data = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[i]
            self.copies += 1
        self._data = new_data
        self._capacity = new_capacity

    def append(self, item):
        """Thêm item vào cuối; đầy thì gấp đôi số ô (dùng hàm phụ đổi vùng lưu trữ, đếm copies). Không dùng list.append trên _data."""
        if self._size == self._capacity:
            self._resize(self._capacity * 2)
        self._data[self._size] = item
        self._size += 1

    def find(self, code):
        """Chỉ số đầu tiên của thuốc có mã code (không phân biệt hoa thường) hoặc None; mỗi lần so sánh mã tăng checks 1."""
        target = code.strip().upper()
        for i in range(self._size):
            self.checks += 1
            if self._data[i][0].upper() == target:
                return i
        return None

    def items(self):
        """List các thuốc theo thứ tự (chỉ lấy size phần tử đầu, không lấy ô trống)."""
        return [self._data[i] for i in range(self._size)]


SAMPLE = [["LC101", "Panadol Extra", 24], ["LC102", "Berberin", 15], ["LC103", "Vitamin C 500mg", 40]]


def make_shelf():
    """Có sẵn. DrugArray chứa 3 thuốc mẫu (đã đặt lại copies, checks về 0)."""
    shelf = DrugArray()
    for row in SAMPLE:
        shelf.append(row[:])
    shelf.copies = shelf.checks = 0
    return shelf


def _parse_positive_qty(qty_text):
    """Kiểm tra chuỗi số hộp là số nguyên dương."""
    clean_qty = qty_text.strip()
    if not clean_qty.isascii() or not clean_qty.isdigit() or int(clean_qty) <= 0:
        raise ValueError("Số hộp phải là số nguyên dương")
    return int(clean_qty)


def _normalize_drug_code(code):
    """Chuẩn hóa mã thuốc và kiểm tra định dạng LC + 3 chữ số."""
    clean_code = code.strip().upper()
    if len(clean_code) != 5 or not clean_code.startswith("LC") or not (clean_code[2:].isascii() and clean_code[2:].isdigit()):
        raise ValueError("Mã thuốc phải có dạng LC và 3 chữ số")
    return clean_code


def receive(shelf, code, name, qty_text):
    """Nhập thuốc: mã đã có thì cộng số hộp (bỏ qua tên), mã mới thì thêm vào cuối. Trả về ("cộng", thuốc) hoặc ("thêm", thuốc).
    Lỗi (quầy giữ nguyên): "Mã thuốc phải có dạng LC và 3 chữ số", "Số hộp phải là số nguyên dương", "Tên thuốc không được để trống"."""
    clean_code = _normalize_drug_code(code)
    idx = shelf.find(clean_code)
    if idx is not None:
        qty = _parse_positive_qty(qty_text)
        drug = shelf.get(idx)
        drug[2] += qty
        return "cộng", drug
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên thuốc không được để trống")
    qty = _parse_positive_qty(qty_text)
    new_drug = [clean_code, clean_name, qty]
    shelf.append(new_drug)
    return "thêm", new_drug


def sell(shelf, code, qty_text):
    """Bán thuốc, trả về thuốc sau khi bán. Lỗi (quầy giữ nguyên): "Không có thuốc <MÃ>",
    "Số hộp phải là số nguyên dương", "Không đủ hàng: còn <n> hộp"."""
    clean_code = code.strip().upper()
    idx = shelf.find(clean_code)
    if idx is None:
        raise ValueError(f"Không có thuốc {clean_code}")
    qty = _parse_positive_qty(qty_text)
    drug = shelf.get(idx)
    if qty > drug[2]:
        raise ValueError(f"Không đủ hàng: còn {drug[2]} hộp")
    drug[2] -= qty
    return drug
