# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | (Tên công cụ AI đã dùng, ví dụ: ChatGPT / Gemini) | (Dán link chia sẻ cuộc trò chuyện) | Phần 2 (FR-05 – FR-11) và rà soát tài liệu |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | `[{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "30A-222.22", "kwh": 25, "trang_thai": "dang_sac"}]` → `35`; `[]` → `0` | Đúng hoàn toàn với yêu cầu, độ phức tạp $O(n)$, ngắn gọn và không sửa danh sách đầu vào. |
| ai_bo_phien_xong | Sửa (thay bằng `bo_phien_xong`) | `ds = [{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 15, "trang_thai": "xong"}, {"bien_so": "30A-333.33", "kwh": 20, "trang_thai": "dang_sac"}]` → `ai_bo_phien_xong(ds)` trả về 2 phần tử (bỏ sót `"51K-222.22"` có `trang_thai == "xong"`) và làm thay đổi luôn `ds` gốc | Sai logic do vừa duyệt vừa `remove` trên cùng list, vi phạm yêu cầu không sửa đầu vào, và chạy $O(n^2)$. Bản sửa `bo_phien_xong` tạo list mới, duyệt một lần $O(n)$, giữ nguyên thứ tự và không sửa đầu vào. |
| ai_dem_luot | Giữ (lưu ý hiệu năng $O(n^2)$) | `["51K-111.11", "30A-222.22", "51K-111.11", "51K-111.11"]` → `[("51K-111.11", 3), ("30A-222.22", 1)]`; `[]` → `[]` | Trả về kết quả chính xác và giữ đúng thứ tự xuất hiện đầu tiên; tuy độ phức tạp là $O(n^2)$ nhưng chấp nhận được với quy mô lượt sạc trong ngày tại một trạm và phù hợp ràng buộc C-03 (không dùng `dict`/`set`). |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

- **Trường hợp phát hiện lỗi ở `ai_bo_phien_xong` (`ai_thong_ke.py`):**
  - **Đoạn mã AI viết:** Duyệt `for phien in ds_phien:` và gọi trực tiếp `ds_phien.remove(phien)` khi `phien["trang_thai"] == "xong"`.
  - **Lỗi:** Khi xoá phần tử tại chỉ số `i`, các phần tử phía sau bị dịch sang trái nhưng bộ lặp vẫn tăng chỉ số lên `i + 1`, dẫn đến bỏ sót phần tử ngay sau phần tử vừa xoá; đồng thời làm biến đổi danh sách gốc `ds_phien` và gây độ phức tạp $O(n^2)$.
  - **Dữ liệu thử làm lộ lỗi:** Danh sách có 2 phiên `"xong"` đứng liền nhau (`[{"trang_thai": "xong"}, {"trang_thai": "xong"}, {"trang_thai": "dang_sac"}]`). Kết quả vẫn còn sót 1 phiên `"xong"` và độ dài danh sách gốc bị giảm từ 3 xuống 2.
  - **Cách sửa:** Viết hàm `bo_phien_xong(ds_phien)` tạo một list mới `ket_qua = []`, duyệt một lần qua `ds_phien` và chỉ `append` các phiên có `phien["trang_thai"] != "xong"` ($O(n)$, không sửa đầu vào).

- **Các trường hợp biên đã dùng để kiểm chứng Phần 2:**
  - `TramSac.xe_den`: pin ở biên `0`, `19` (vào ưu tiên), `20`, `100` (vào thường); dữ liệu lỗi `-1`, `101`, `"abc"`, `""`, biển số sai định dạng, xe đã có trong hàng chờ.
  - `TramSac.goi_xe`: gọi 3 xe ưu tiên liên tiếp rồi gọi 1 xe thường; trường hợp đã gọi 3 xe ưu tiên nhưng hàng thường rỗng thì vẫn gọi tiếp xe ưu tiên; cả hai hàng rỗng trả `None`; kiểm tra `gan_day` chỉ giữ tối đa 5 xe gần nhất theo thứ tự cũ trước.
  - `tien_sac`: kiểm tra đúng các mốc ranh giới bậc `1`, `10`, `30`, `35` kWh (`tien_sac(35) == 137500`) và thử với bảng giá tuỳ chỉnh khác bảng mặc định.
