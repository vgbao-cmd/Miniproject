# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** (Điền họ tên sinh viên)
- **Lớp:** (Điền tên lớp)
- **Link repository:** (Điền link GitHub repository)
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** 12th Gen Intel(R) Core(TM) i7-12700H, Windows 11, Python 3.12.2

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | Hai `LinkedQueue` (`hang_uu_tien`, `hang_thuong`) cài bằng `Node` | `enqueue` $O(1)$, `dequeue` $O(1)$, kiểm tra xe trùng $O(n)$ | Đảm bảo đúng thứ tự FIFO trong từng nhóm, thêm cuối và lấy đầu đều $O(1)$, tuân thủ ràng buộc C-02 tự cài bằng Node | Loại `list` vì `pop(0)` tốn $O(n)$ do dịch chuyển phần tử; loại `dict`/`set` vì vi phạm ràng buộc C-03 |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` kết hợp biến đếm `_dem_uu_tien` (`int`) | `goi_xe` $O(1)$, `so_xe_cho` $O(1)$ | Chỉ cần kiểm tra rỗng, so sánh `_dem_uu_tien >= 3` và `dequeue` từ hàng phù hợp trong $O(1)$, tránh bỏ quên (starvation) xe thường | Loại 1 hàng đợi ưu tiên (heap) vì `push`/`pop` tốn $O(\log n)$ và khó áp đặt luật "tối đa 3 xe ưu tiên liên tiếp" |
| Xe rời hàng chờ (FR-07) | Duyệt tuyến tính trên `LinkedQueue` (`roi_hang`) | `roi_hang` $O(n)$ | Khi tìm thấy node chỉ cần nối lại con trỏ `next` và cập nhật `head`/`tail`/`_size`, không phải dịch chuyển mảng | Loại `list.remove` vì vừa tìm kiếm $O(n)$ vừa phải dịch các phần tử phía sau $O(n)$; loại `dict` ánh xạ tới node vì vi phạm C-03 |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | `list` (`ds_lich`) + hai `LinkedStack` (`_lich_su`, `_lam_lai`) | `push`/`pop`/`clear` $O(1)$; `dat_lich`, `huy_lich` $O(n)$; `hoan_tac`/`lam_lai` $O(1)$ (đặt) hoặc $O(n)$ (huỷ) | Ngăn xếp LIFO khớp tự nhiên với Hoàn tác/Làm lại (thao tác gần nhất xử lý trước); lưu kèm `vi_tri` khi huỷ để khôi phục đúng vị trí cũ | Loại cách sao chép toàn bộ `ds_lich` mỗi thao tác vì tốn bộ nhớ $O(n)$ cho mỗi bước; loại dùng `list` làm stack vì C-02 yêu cầu `LinkedStack` |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` (`gan_day`) | `append` $O(1)$ | Tự động đẩy bỏ xe cũ nhất khi vượt quá 5 phần tử trong $O(1)$, giữ đúng thứ tự cũ trước – mới sau | Loại `list` vì phải tự kiểm tra độ dài và gọi `pop(0)` tốn chi phí dịch mảng |
| Tính tiền theo bậc (FR-08) | Danh sách tuple `BANG_GIA` + đệ quy `tien_sac` | Thời gian $O(k)$, không gian ngăn xếp $O(k)$ ($k$ là số bậc giá; mặc định $k = 3 \Rightarrow O(1)$) | Đáp ứng yêu cầu dùng đệ quy (FR-08) và hoạt động tổng quát cho mọi bảng giá dạng `[(so_kwh, don_gia), ..., (None, don_gia)]` | Loại vòng lặp `for`/`while`, comprehension, `sum`, `map`, `reduce` vì bị cấm theo FR-08; loại `if/elif` cứng vì không tổng quát khi đổi bảng giá |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | $O(1)$ | Chỉ tạo một `Node` mới, gắn vào sau `tail` rồi cập nhật `tail` và `_size`. |
| LinkedQueue.dequeue | $O(1)$ | Chỉ lấy dữ liệu tại `head`, dịch `head = head.next` (đặt `tail = None` nếu rỗng) và giảm `_size`. |
| LinkedQueue.roi_hang | $O(n)$ | Trường hợp xấu nhất (phần tử ở cuối hàng hoặc không tồn tại) phải duyệt qua toàn bộ $n$ node. |
| LichSac.huy_lich | $O(n)$ | Phải duyệt tìm vị trí biển số trong `ds_lich` và xoá phần tử (dịch các phần tử phía sau sang trái). |
| LichSac.hoan_tac (thao tác huỷ) | $O(n)$ | Phải chèn lại biển số vào đúng `vi_tri` cũ trong `ds_lich`, trường hợp xấu nhất ở đầu danh sách cần dịch $n$ phần tử. |
| TramSac.xe_den | $O(n)$ | Phải duyệt qua cả hai hàng chờ để kiểm tra biển số đã tồn tại hay chưa trước khi `enqueue` $O(1)$. |
| TramSac.goi_xe | $O(1)$ | Chỉ kiểm tra rỗng, cập nhật biến đếm ưu tiên, gọi `dequeue()` $O(1)$ và `gan_day.append()` $O(1)$. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 339.5 | 6.7 | 0.4
40000 | 1480.2 | 11.2 | 0.9
80000 | 3481.0 | 42.6 | 2.8
```

Nhận xét:
Khi $n$ gấp đôi (từ 20.000 lên 40.000 và 80.000), thời gian của `list.pop(0)` tăng rất nhanh (gấp ~4.4 lần ở bước đầu và gấp ~10.3 lần khi $n$ gấp 4) vì mỗi lần `pop(0)` phải dịch toàn bộ các phần tử còn lại sang trái ($O(n)$), nên lấy hết $n$ phần tử tốn $O(n^2)$. Trong khi đó, `LinkedQueue` và `deque` đều lấy đầu trong $O(1)$ nên tổng thời gian lấy hết là $O(n)$, tăng gần tuyến tính theo $n$ (có sai số nhỏ do bộ nhớ đệm và cơ chế thu gom rác của Python). `deque` nhanh hơn `LinkedQueue` nhiều lần vì được cài đặt bằng C với cấu trúc mảng khối liên tiếp, còn `LinkedQueue` tốn chi phí cấp phát từng đối tượng `Node` trong Python. Với VoltGo Station, tuyệt đối không dùng `list.pop(0)`; ta dùng `LinkedQueue` cho hai hàng chờ chính theo yêu cầu tự cài đặt (C-02) và dùng `deque(maxlen=5)` cho danh sách 5 xe vừa gọi.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | $O(n)$ | Duyệt một lần qua `ds_phien` để cộng dồn `phien["kwh"]`, xử lý đúng danh sách rỗng (trả `0`) và không làm thay đổi đầu vào. |
| ai_bo_phien_xong | Sai | $O(n^2)$ | Vừa duyệt vừa gọi `ds_phien.remove(phien)` làm thay đổi trực tiếp danh sách đầu vào (vi phạm yêu cầu), bỏ sót phần tử khi có hai phiên `"xong"` đứng liền nhau, và mỗi lần `remove` tốn $O(n)$ nên tổng là $O(n^2)$. |
| ai_dem_luot | Đúng (chưa tối ưu) | $O(n^2)$ | Trả về đúng `(bien_so, so_luot)` theo thứ tự xuất hiện đầu tiên, nhưng mỗi vòng lặp lại tạo list `[cap[0] for cap in ket_qua]` ($O(n)$) và gọi `ds_bien_so.count(bs)` ($O(n)$) nên độ phức tạp là $O(n^2)$. |
