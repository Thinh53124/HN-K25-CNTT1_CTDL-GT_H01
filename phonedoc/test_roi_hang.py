"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục phonedoc: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_may_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("BH001")
    q.enqueue("BH002")
    q.enqueue("BH003")

    assert q.roi_hang("BH003") is True

    q.enqueue("BH004")

    assert q.to_list() == ["BH001", "BH002", "BH004"]


def test_roi_may_dau_hang():
    q = LinkedQueue()
    q.enqueue("BH001")
    q.enqueue("BH002")

    ket_qua = q.roi_hang("BH001")

    assert ket_qua is True
    assert q.dequeue() == "BH002"