"""Biên cho cấu trúc dữ liệu và lịch sạc (FR-01 đến FR-03)."""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong_va_lay_het_roi_them_lai():
    q = LinkedQueue()
    try:
        q.dequeue()
        assert False
    except IndexError as loi:
        assert str(loi) == "hàng đợi rỗng"
    q.enqueue("A")
    assert q.dequeue() == "A"
    assert q.head is None and q.tail is None and q.size() == 0
    q.enqueue("B")
    assert q.peek() == "B" and q.dequeue() == "B"


def test_queue_roi_dau_cuoi_va_node_duy_nhat():
    q = LinkedQueue()
    for item in ("A", "B", "C"):
        q.enqueue(item)
    assert q.roi_hang("A") is True
    assert q.roi_hang("C") is True
    assert q.to_list() == ["B"] and q.tail.value == "B" and q.size() == 1
    assert q.roi_hang("B") is True
    assert q.head is None and q.tail is None and q.size() == 0
    assert q.roi_hang("missing") is False


def test_stack_rong_clear_va_dung_thong_bao():
    s = LinkedStack()
    for method in (s.pop, s.peek):
        try:
            method()
            assert False
        except IndexError as loi:
            assert str(loi) == "ngăn xếp rỗng"
    s.push(1)
    s.push(2)
    assert s.peek() == 2 and s.size() == 2
    s.clear()
    assert s.is_empty() and s.size() == 0


def test_lich_huy_dau_cuoi_va_undo_redo():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    lich.dat_lich("C")
    assert lich.huy_lich("A") is True
    assert lich.hoan_tac() == "A" and lich.ds_lich == ["A", "B", "C"]
    assert lich.lam_lai() == "A" and lich.ds_lich == ["B", "C"]
    assert lich.huy_lich("C") is True
    assert lich.ds_lich == ["B"]


def test_thao_tac_moi_xoa_nhanh_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    lich.hoan_tac()
    lich.dat_lich("B")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["B"]


def test_lich_huy_giua_va_hoan_tac_giu_vi_tri():
    lich = LichSac()
    for bs in ("A", "B", "C"):
        lich.dat_lich(bs)
    assert lich.huy_lich("B") is True
    assert lich.ds_lich == ["A", "C"]
    assert lich.hoan_tac() == "B"
    assert lich.ds_lich == ["A", "B", "C"]
