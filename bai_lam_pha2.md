# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 10
- **Họ tên:** Lê Tiến Thịnh
- **Lớp:** CNTT1
- **Link repository:** https://github.com/Thinh53124/HN-K25-CNTT1_CTDL-GT_H01
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** ChatGPT
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:**
**https://chatgpt.com/c/6b234a77-b518-83ec-b63e-4669881e517b**

## 4.6. Máy rời hàng chờ

> Chấm trực tiếp trên file phonedoc/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file phonedoc/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
..                                                                       [100%]
2 passed in 0.02s
```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("BH-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có BH-111, máy đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng BH-111, BH-222, BH-333; máy cuối rời hàng, sau đó thêm BH-444
   roi_hang trả True; to_list() = ['BH-111', 'BH-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm BH-444: to_list() = ['BH-111', 'BH-222', 'BH-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng BH-111, BH-222; gọi roi_hang("BH-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['BH-111', 'BH-222']; size() = 2; head is None: False; tail is None: False
```

| Trường hợp                                    | Đúng/Sai| Nếu Sai: chỗ sai |
|-----------------------------------------------|---------|------------------|
| TH1. Hàng rỗng                                | Đúng    | —                |
| TH2. Hàng chỉ có 1 máy, máy đó rời hàng       | Đúng    | —                |
| TH3. Máy cuối rời hàng, sau đó thêm 1 máy mới | Đúng    | —                |
| TH4. Mã bảo hành không có trong hàng          | Đúng    | —                |

### b) Độ phức tạp của roi_hang

| Bước                          | Độ phức tạp (xấu nhất) | Lý do (một câu)                                     |
|-------------------------------|------------------------|-----------------------------------------------------|
| Tìm node theo `value`         | O(n)                   | Có thể phải duyệt cả hàng.                          |
| Gỡ node đã biết và node trước | O(1)                   | Chỉ cần cập nhật liên kết, `head`/`tail` và `size`. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?
- Không, toàn bộ roi_hang vẫn là O(n) vì tìm node theo value vẫn cần duyệt hàng trong trường hợp xấu nhất. Danh sách liên kết đôi chỉ giúp thao tác gỡ node đã tìm thấy là O(1), vốn đã là O(1) khi đã biết node đứng trước ở danh sách liên kết đơn.
