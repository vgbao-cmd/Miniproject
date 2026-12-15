"""Phần 2 (AI-1): tính tiền sạc theo bậc, bằng đệ quy."""

# Mỗi bậc: (số kWh của bậc, đơn giá đồng/kWh); bậc cuối không giới hạn (None).
BANG_GIA = [(10, 3500), (20, 4000), (None, 4500)]


def tien_sac(kwh, bang_gia=BANG_GIA):
    """Tiền sạc kwh (số nguyên >= 0) theo bảng giá bậc thang, tính bằng đệ quy trên bang_gia.
    Không dùng for, while, comprehension, sum(), map(), reduce().
    Ví dụ: tien_sac(35) = 10*3500 + 20*4000 + 5*4500 = 137500; tien_sac(0) = 0."""
    if isinstance(kwh, bool) or not isinstance(kwh, int) or kwh < 0:
        raise ValueError("Số kWh phải là số nguyên không âm")
    if not bang_gia:
        return 0
    return _tien_theo_bac(kwh, bang_gia, 0)


def _tien_theo_bac(con_lai, bang_gia, vi_tri):
    gioi_han, don_gia = bang_gia[vi_tri]
    if gioi_han is None:
        return con_lai * don_gia
    dung_luong = min(con_lai, gioi_han)
    tien_bac = dung_luong * don_gia
    if con_lai <= gioi_han:
        return tien_bac
    return tien_bac + _tien_theo_bac(con_lai - gioi_han, bang_gia, vi_tri + 1)


def dinh_dang_tien(so_tien):
    """Có sẵn. 137500 -> "137.500đ"."""
    return f"{so_tien:,}".replace(",", ".") + "đ"
