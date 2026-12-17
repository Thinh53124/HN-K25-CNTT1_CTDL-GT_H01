"""Mục 4.3 và 4.4: danh sách lịch bảo hành trong ngày, có nút Hoàn tác và Làm lại."""


class ArrayStack:
    """Có sẵn. Ngăn xếp cài bằng list (thêm, lấy ở cuối list)."""

    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


class LichBaoHanh:
    def __init__(self):
        self.ds_bao_hanh = []
        self._lich_su = ArrayStack()
        self._lam_lai = ArrayStack()

    def dat_bao_hanh(self, ma_bao_hanh):
        self.ds_bao_hanh.append(ma_bao_hanh)
        self._lich_su.push(("dat", ma_bao_hanh))
        self._lam_lai = ArrayStack()

    def huy_bao_hanh(self, ma_bao_hanh):
        if ma_bao_hanh not in self.ds_bao_hanh:
            return False

        vi_tri = self.ds_bao_hanh.index(ma_bao_hanh)
        self.ds_bao_hanh.pop(vi_tri)
        self._lich_su.push(("huy", ma_bao_hanh, vi_tri))
        self._lam_lai = ArrayStack()
        return True

    def hoan_tac(self):
        if self._lich_su.is_empty():
            return None

        thao_tac = self._lich_su.pop()

        if thao_tac[0] == "dat":
            self.ds_bao_hanh.pop()
        else:
            self.ds_bao_hanh.insert(thao_tac[2], thao_tac[1])

        self._lam_lai.push(thao_tac)
        return thao_tac[1]

    def lam_lai(self):
        if self._lam_lai.is_empty():
            return None

        thao_tac = self._lam_lai.pop()

        if thao_tac[0] == "dat":
            self.ds_bao_hanh.append(thao_tac[1])
        else:
            self.ds_bao_hanh.pop(thao_tac[2])

        self._lich_su.push(thao_tac)
        return thao_tac[1]