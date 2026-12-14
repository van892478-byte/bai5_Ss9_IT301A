"""Chương trình menu dòng lệnh bảng thông báo Tiki. Chạy: python main.py"""
from thong_bao import make_feed, push, latest, notice_at, bench_front, bench_index

FRONT_SIZES = (10000, 20000, 40000)
INDEX_SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TIKI - THÔNG BÁO ĐƠN HÀNG =====")
    print("1. Xem các thông báo mới nhất")
    print("2. Thêm thông báo")
    print("3. Xem thông báo theo thứ tự")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    feed = make_feed()

    while True:
        show_menu()
        chon = input("Chọn chức năng (1-5): ").strip()

        if chon == "1":
            so_luong_nhap = input("Số thông báo: ")
            try:
                ds_thong_bao = latest(feed, so_luong_nhap)
                if not ds_thong_bao:
                    print("Chưa có thông báo nào.")
                else:
                    for stt, noi_dung in enumerate(ds_thong_bao, start=1):
                        print(f"{stt}. {noi_dung}")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif chon == "2":
            noi_dung_nhap = input("Nội dung: ")
            try:
                push(feed, noi_dung_nhap)
                print(f"Đã thêm. Có {feed.size} thông báo.")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif chon == "3":
            thu_tu_nhap = input("Thứ tự: ")
            try:
                print(notice_at(feed, thu_tu_nhap))
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif chon == "4":
            print("1. Thêm vào đầu  2. Đọc theo vị trí")
            thao_tac = input("Chọn phép đo: ").strip()
            if thao_tac == "1":
                print("n | list (ms) | danh sách liên kết (ms)")
                for n, ms_list, ms_linked in bench_front(FRONT_SIZES):
                    print(f"{n} | {ms_list:.2f} | {ms_linked:.2f}")
            elif thao_tac == "2":
                print("n | list (ms) | danh sách liên kết (ms)")
                for n, ms_list, ms_linked in bench_index(INDEX_SIZES):
                    print(f"{n} | {ms_list:.2f} | {ms_linked:.2f}")
            else:
                print("Lựa chọn không hợp lệ.")
        elif chon == "5":
            print("Cảm ơn bạn đã mua sắm trên Tiki!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
