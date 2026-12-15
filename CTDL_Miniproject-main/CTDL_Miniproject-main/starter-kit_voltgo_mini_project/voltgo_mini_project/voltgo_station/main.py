"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    tram = TramSac()
    lich = LichSac()
    print(MENU)
    while True:
        lua_chon = input("Chọn chức năng (0-10): ").strip()
        try:
            if lua_chon == "0":
                print("Tạm biệt!")
                print()
                return
            if lua_chon not in {str(i) for i in range(1, 11)}:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
            elif lua_chon == "1":
                bien_so = input("Biển số: ")
                pin = input("Phần trăm pin: ")
                loai, bs = tram.xe_den(bien_so, pin)
                ten_hang = "ưu tiên" if loai == "uu_tien" else "thường"
                print(f"Đã xếp {bs} vào hàng {ten_hang}.")
            elif lua_chon == "2":
                bs = tram.goi_xe()
                print(f"Mời xe {bs} vào trụ sạc." if bs else "Không có xe đang chờ.")
            elif lua_chon == "3":
                bs = chuan_hoa_bien_so(input("Biển số: "))
                if tram.roi_hang(bs):
                    print(f"Xe {bs} đã rời hàng chờ.")
                else:
                    print("Lỗi: Không tìm thấy xe trong hàng chờ")
            elif lua_chon == "4":
                uu_tien = tram.hang_uu_tien.to_list()
                thuong = tram.hang_thuong.to_list()
                print(f"Ưu tiên ({len(uu_tien)}): {noi(uu_tien)}")
                print(f"Thường ({len(thuong)}): {noi(thuong)}")
                print(f"Vừa gọi: {noi(list(reversed(tram.gan_day)))}")
            elif lua_chon in {"5", "6"}:
                bs = chuan_hoa_bien_so(input("Biển số: "))
                if lua_chon == "5":
                    lich.dat_lich(bs)
                    print(f"Đã đặt lịch cho {bs}.")
                elif lich.huy_lich(bs):
                    print(f"Đã huỷ lịch của {bs}.")
                else:
                    print("Lỗi: Không có lịch của xe này")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
            elif lua_chon in {"7", "8"}:
                bs = lich.hoan_tac() if lua_chon == "7" else lich.lam_lai()
                if bs is None:
                    print("Không có thao tác để hoàn tác." if lua_chon == "7" else "Không có thao tác để làm lại.")
                else:
                    hanh_dong = "hoàn tác" if lua_chon == "7" else "làm lại"
                    print(f"Đã {hanh_dong} thao tác của {bs}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
            elif lua_chon == "9":
                text_kwh = input("Số kWh: ")
                try:
                    kwh = int(text_kwh)
                    if str(kwh) != text_kwh.strip() or not 1 <= kwh <= 200:
                        raise ValueError
                except (ValueError, TypeError):
                    raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
                print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien_sac(kwh))}")
            elif lua_chon == "10":
                print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
                for dong in do_goi_het([20000, 40000, 80000]):
                    print(" | ".join(str(gia_tri) for gia_tri in dong))
        except ValueError as loi:
            print(f"Lỗi: {loi}")
        print()


if __name__ == "__main__":
    main()
