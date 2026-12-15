"""Điều phối hai hàng xe tại một trạm sạc."""
import re
from collections import deque
from ctdl import LinkedQueue

NGUONG_UU_TIEN = 20
TOI_DA_UU_TIEN_LIEN_TIEP = 3
SO_XE_GAN_DAY = 5


def chuan_hoa_bien_so(bien_so_text):
    """Chuẩn hóa biển số Việt Nam dạng 2 số, chữ, 3 số.2 số."""
    if not isinstance(bien_so_text, str):
        raise ValueError("Biển số không hợp lệ")
    bien_so = bien_so_text.strip().upper()
    if re.fullmatch(r"\d{2}[A-Z]-\d{3}\.\d{2}", bien_so) is None:
        raise ValueError("Biển số không hợp lệ")
    return bien_so


class TramSac:
    def __init__(self):
        self.hang_uu_tien = LinkedQueue()
        self.hang_thuong = LinkedQueue()
        self._lien_tiep = 0
        self.gan_day = deque(maxlen=SO_XE_GAN_DAY)

    def xe_den(self, bien_so_text, pin_text):
        bien_so = chuan_hoa_bien_so(bien_so_text)

        try:
            if isinstance(pin_text, bool) or (isinstance(pin_text, float) and not pin_text.is_integer()):
                raise ValueError
            pin = int(pin_text)
        except (ValueError, TypeError):
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")

        if pin < 0 or pin > 100:
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")

        if (bien_so in self.hang_uu_tien.to_list()
                or bien_so in self.hang_thuong.to_list()):
            raise ValueError("Xe đã có trong hàng chờ")

        if pin < NGUONG_UU_TIEN:
            self.hang_uu_tien.enqueue(bien_so)
            return ("uu_tien", bien_so)

        self.hang_thuong.enqueue(bien_so)
        return ("thuong", bien_so)

    def goi_xe(self):
        if self.hang_uu_tien.is_empty() and self.hang_thuong.is_empty():
            return None

        if not self.hang_uu_tien.is_empty() and (
            self._lien_tiep < TOI_DA_UU_TIEN_LIEN_TIEP
            or self.hang_thuong.is_empty()
        ):
            bien_so = self.hang_uu_tien.dequeue()
            self._lien_tiep += 1
        else:
            bien_so = self.hang_thuong.dequeue()
            self._lien_tiep = 0

        self.gan_day.append(bien_so)
        return bien_so

    def roi_hang(self, bien_so_text):
        bien_so = chuan_hoa_bien_so(bien_so_text)

        if self.hang_uu_tien.roi_hang(bien_so):
            return True

        if self.hang_thuong.roi_hang(bien_so):
            return True

        return False

    def so_xe_cho(self):
        return (
            self.hang_uu_tien.size(),
            self.hang_thuong.size()
        )
