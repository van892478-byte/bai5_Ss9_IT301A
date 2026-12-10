"""Nghiệp vụ bảng thông báo đơn hàng của ứng dụng Tiki.

Thông báo mới nhất đứng đầu. Bảng thông báo là danh sách liên kết đơn có head và size. Không dùng list Python để lưu bảng.
Các hàm đo so sánh với list Python bằng timeit.
"""
import timeit


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class NoticeFeed:
    """Danh sách liên kết đơn có head và size."""

    def __init__(self):
        self.head = None
        self.size = 0

    def add_first(self, value):
        """Thêm value trước head, tăng size."""
        node_moi = Node(value, self.head)
        self.head = node_moi
        self.size += 1

    def get(self, index):
        """Giá trị ở chỉ số index (0 là head); ngoài 0..size-1 báo IndexError("Chỉ số ngoài phạm vi")."""
        if index < 0 or index >= self.size:
            raise IndexError("Chỉ số ngoài phạm vi")

        vi_tri = 0
        hien_tai = self.head
        while hien_tai is not None:
            if vi_tri == index:
                return hien_tai.value
            hien_tai = hien_tai.next
            vi_tri += 1

        raise IndexError("Chỉ số ngoài phạm vi")


def make_feed():
    """Có sẵn. Bảng mẫu: thêm lần lượt 5 thông báo, thông báo thêm sau cùng đứng đầu."""
    feed = NoticeFeed()
    for text in ["TK1001 đã xác nhận", "TK1001 đang giao", "TK1002 đã xác nhận", "TK1001 đã giao", "TK1003 đã xác nhận"]:
        feed.add_first(text)
    return feed


def push(feed, text):
    """Thêm thông báo mới (bỏ khoảng trắng hai đầu, 1 đến 60 ký tự, sai báo ValueError("Thông báo phải có từ 1 đến 60 ký tự")).
    Trả về nội dung đã thêm."""
    noi_dung = str(text).strip()
    if not (1 <= len(noi_dung) <= 60):
        raise ValueError("Thông báo phải có từ 1 đến 60 ký tự")

    feed.add_first(noi_dung)
    return noi_dung


def parse_count(text, low, high, message):
    """Có sẵn. Số nguyên trong [low, high], sai báo ValueError(message)."""
    text = text.strip()
    if not text.isdigit() or not low <= int(text) <= high:
        raise ValueError(message)
    return int(text)


def latest(feed, k_text):
    """k thông báo mới nhất (k là số nguyên dương; k lớn hơn size thì lấy tất cả) dưới dạng list, duyệt một lần từ head.
    k sai báo ValueError("Số thông báo phải là số nguyên dương")."""
    chuoi = str(k_text).strip()
    if not chuoi.isdigit() or int(chuoi) <= 0:
        raise ValueError("Số thông báo phải là số nguyên dương")

    k = int(chuoi)
    ket_qua = []
    hien_tai = feed.head
    while hien_tai is not None and len(ket_qua) < k:
        ket_qua.append(hien_tai.value)
        hien_tai = hien_tai.next

    return ket_qua


def notice_at(feed, i_text):
    """Thông báo thứ i (đếm từ 1, mới nhất là 1); ngoài 1..size báo ValueError("Thứ tự phải từ 1 đến <size>")."""
    vi_tri = parse_count(str(i_text), 1, feed.size, f"Thứ tự phải từ 1 đến {feed.size}")
    return feed.get(vi_tri - 1)


def bench_front(sizes, number=1):
    """Với từng n: thời gian (ms) thêm n thông báo vào đầu một list rỗng bằng insert(0, ...) và vào một NoticeFeed rỗng.
    Trả về list bộ (n, ms list, ms danh sách liên kết)."""
    def them_dau_list(n):
        ds = []
        for i in range(n):
            ds.insert(0, i)

    def them_dau_linked(n):
        feed = NoticeFeed()
        for i in range(n):
            feed.add_first(i)

    ket_qua = []
    for n in sizes:
        ms_list = (timeit.timeit(lambda n=n: them_dau_list(n), number=number) / number) * 1000
        ms_linked = (timeit.timeit(lambda n=n: them_dau_linked(n), number=number) / number) * 1000
        ket_qua.append((n, ms_list, ms_linked))

    return ket_qua


def bench_index(sizes, probes=200, number=1):
    """Với từng n: dựng list và NoticeFeed n phần tử (không tính giờ), rồi đo (ms) đọc probes vị trí rải đều 0..n-1
    bằng items[i] và bằng feed.get(i). Trả về list bộ (n, ms list, ms danh sách liên kết)."""
    ket_qua = []

    for n in sizes:
        # Dựng dữ liệu trước khi đo để chỉ tính thời gian truy cập theo vị trí
        items = list(range(n))
        feed = NoticeFeed()
        for i in range(n):
            feed.add_first(i)

        if probes <= 1 or n <= 1:
            cac_vi_tri = [0]
        else:
            cac_vi_tri = [(j * (n - 1)) // (probes - 1) for j in range(probes)]

        def doc_list():
            for idx in cac_vi_tri:
                _ = items[idx]

        def doc_linked():
            for idx in cac_vi_tri:
                _ = feed.get(idx)

        ms_list = (timeit.timeit(doc_list, number=number) / number) * 1000
        ms_linked = (timeit.timeit(doc_linked, number=number) / number) * 1000
        ket_qua.append((n, ms_list, ms_linked))

    return ket_qua
