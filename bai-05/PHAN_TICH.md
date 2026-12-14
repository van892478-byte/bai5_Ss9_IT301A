# Phân tích và thiết kế: thông báo Tiki

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem các thông báo mới nhất | `k` (`str`, số nguyên dương) | Danh sách đánh số từ `1.` (`<stt>. <nội dung>`); Bẫy 2: `k > size` in tất cả; bảng rỗng in `Chưa có thông báo nào.` | Bẫy 4: `k <= 0` hoặc không phải số nguyên $\rightarrow$ `Lỗi: Số thông báo phải là số nguyên dương` |
| 2. Thêm thông báo | `nội dung` (`str`, `strip()` còn 1..60 ký tự) | `Đã thêm. Có <size> thông báo.` (đưa lên đầu ở `head`) | Bẫy 4: trống hoặc dài quá 60 ký tự $\rightarrow$ `Lỗi: Thông báo phải có từ 1 đến 60 ký tự` |
| 3. Xem thông báo theo thứ tự | `i` (`str`, số nguyên `1..size`) | In đúng nội dung thông báo thứ `i` (Bẫy 1: `1` là `head` mới nhất, `size` là cũ nhất) | Bẫy 4: không phải số nguyên hoặc ngoài `1..size` $\rightarrow$ `Lỗi: Thứ tự phải từ 1 đến <size>` |
| 4. Đo so sánh với list | Menu phụ `1` hoặc `2` (`str`) | Bảng `n \| list (ms) \| danh sách liên kết (ms)` cho thêm vào đầu (`10000, 20000, 40000`) hoặc đọc 200 vị trí (`2000, 4000, 8000`) | Bẫy 3: dựng dữ liệu ngoài phần tính giờ. Bẫy 4: menu phụ sai $\rightarrow$ `Lựa chọn không hợp lệ.` |
| 5. Thoát / menu sai | Lựa chọn menu chính `1..5` (`str`) | `5`: `Cảm ơn bạn đã mua sắm trên Tiki!` và dừng | Bẫy 4: ngoài `1..5` $\rightarrow$ `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```text
1. Khởi tạo feed = make_feed() (5 thông báo mẫu, mới nhất đứng ở head).
2. Lặp vô hạn:
   a. In menu chính (show_menu) và đọc lựa chọn (1-5).
   b. Chọn 1: đọc số thông báo k -> gọi latest(feed, k) trong try/except -> in từng dòng 1..m hoặc "Lỗi: ...".
   c. Chọn 2: đọc nội dung -> gọi push(feed, noi_dung) trong try/except -> in "Đã thêm. Có <size> thông báo." hoặc "Lỗi: ...".
   d. Chọn 3: đọc thứ tự i -> gọi notice_at(feed, i) trong try/except -> in nội dung hoặc "Lỗi: ...".
   e. Chọn 4: in menu phụ; chọn 1 -> gọi bench_front(FRONT_SIZES); chọn 2 -> gọi bench_index(INDEX_SIZES); khác -> báo không hợp lệ.
   f. Chọn 5: in lời chào Tiki và thoát vòng lặp.
   g. Khác: báo lựa chọn không hợp lệ (1 đến 5).
```

## 3. Big-O

| Thao tác | `list` | Danh sách liên kết (`NoticeFeed`) | Lý do |
|---|---|---|---|
| Thêm vào đầu (1 lần / n lần) | $O(n)$ mỗi lần / $O(n^2)$ cho $n$ lần | $O(1)$ mỗi lần / $O(n)$ cho $n$ lần | `list.insert(0, x)` phải dịch toàn bộ các phần tử hiện có sang phải 1 ô; `NoticeFeed.add_first(x)` chỉ tạo `Node` mới trỏ tới `head` và đổi `head`, không dịch phần tử |
| Đọc vị trí `i` (1 lần) | $O(1)$ | $O(n)$ | `list` lưu liên tiếp trong bộ nhớ nên tính thẳng địa chỉ ô thứ `i`; `NoticeFeed.get(i)` phải đi tuần tự qua từng node `next` từ `head` (tối đa $i$ bước) |

## 4. Số đo trên máy bạn

Phiên bản Python, máy đo: Python 3.13.13 trên Windows.

| Phép đo | n | list (ms) | Danh sách liên kết (ms) |
|---|---|---|---|
| Thêm vào đầu (`bench_front`) | 10000 | 21.65 | 3.33 |
| Thêm vào đầu (`bench_front`) | 20000 | 84.11 | 5.81 |
| Thêm vào đầu (`bench_front`) | 40000 | 332.42 | 12.30 |
| Đọc 200 vị trí (`bench_index`) | 2000 | 0.01 | 11.28 |
| Đọc 200 vị trí (`bench_index`) | 4000 | 0.01 | 24.09 |
| Đọc 200 vị trí (`bench_index`) | 8000 | 0.01 | 50.96 |

- **Nhận xét khi `n` gấp đôi:**
  - **Thêm vào đầu:** `list` tăng khoảng **3.88x – 3.95x** (~4 lần, khớp với độ phức tạp $O(n^2)$ cho $n$ lần `insert(0, ...)`). Danh sách liên kết tăng khoảng **1.74x – 2.12x** (~2 lần, khớp với $O(n)$ cho $n$ lần `add_first`).
  - **Đọc 200 vị trí:** `list` gần như giữ nguyên ở **0.01 ms** (khớp $O(1)$ mỗi lần đọc). Danh sách liên kết tăng **2.12x – 2.14x** (~2 lần, khớp với $O(n)$ mỗi lần `get(i)`).

## 5. Kết luận

Dựa trên số đo thực nghiệm:
- **Màn hình nhận luồng thông báo mới liên tục và xem $k$ thông báo mới nhất ở đầu bảng:** Nên dùng **danh sách liên kết đơn** (hoặc `deque`), vì thao tác đẩy thông báo mới lên đầu chỉ mất $O(1)$ và duyệt lấy $k$ thông báo đầu trang chỉ tốn $O(k)$, tránh hiện tượng treo khi hàng chục nghìn thông báo liên tục được đẩy vào đầu như `list.insert(0, ...)`.
- **Màn hình tra cứu ngẫu nhiên theo thứ tự thứ `i` (nhảy thẳng tới một vị trí bất kỳ ở sâu trong lịch sử):** Nên dùng **`list`** (hoặc mảng động), vì truy cập chỉ số mất $O(1)$ (0.01 ms) thay vì phải đi qua hàng nghìn node ($O(n)$) như danh sách liên kết.
