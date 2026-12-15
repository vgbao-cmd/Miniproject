# Phân tích cấu trúc và thuật toán

## Cấu trúc dữ liệu

| Nghiệp vụ | Cấu trúc | Big-O | Lý do và phương án không chọn |
|---|---|---:|---|
| Hàng xe ưu tiên/thường | Hai `LinkedQueue` | enqueue/dequeue O(1); tìm xe rời hàng O(n) | Node liên kết cho phép thêm/lấy đầu-cuối ổn định. List cần dịch phần tử khi lấy đầu; tìm hủy vốn phải quét. |
| Lịch sạc | List giữ thứ tự; hai `LinkedStack` lưu lịch sử và làm lại | đặt/hủy/undo/redo O(n); stack push/pop/clear O(1) | List hỗ trợ chỉ số để hoàn tác đúng vị trí hủy. Không dùng dict/set vì cấm làm tra cứu nhanh và cần giữ thứ tự. |
| 5 xe vừa gọi | `deque(maxlen=5)` | append O(1) | Tự loại xe cũ khi vượt giới hạn. List phải tự xóa đầu. |
| Đo hàng đợi | list, `LinkedQueue`, `deque` | pop(0) O(n), dequeue O(1), popleft O(1) | Ba biểu diễn được yêu cầu đo trực tiếp. |
| Báo cáo phiên chưa xong | List mới | O(n) thời gian, O(n) bộ nhớ | Quét một lần và giữ tham chiếu theo thứ tự; lọc tại chỗ dễ bỏ sót phần tử liền kề. |

## Độ phức tạp các phương thức chính

- `LinkedQueue.enqueue`, `dequeue`, `size`, `LinkedStack.push`, `pop`, `peek`, `size`, `clear`, và `TramSac.goi_xe`: O(1).
- `LinkedQueue.roi_hang`, `TramSac.xe_den`, `TramSac.roi_hang`, `LichSac.huy_lich`: O(n) do tìm kiếm.
- `LichSac.hoan_tac`/`lam_lai`: O(n) trong trường hợp chèn/xóa ở giữa list.
- `tien_sac`: O(b) thời gian và O(b) ngăn xếp gọi, với b là số bậc giá.

## Đo hiệu năng FR-09

Chạy `python -c "from do_hieu_nang import do_goi_het; print(do_goi_het([20000, 40000, 80000]))"` trên máy nộp bài để ghi số đo. Thời gian phụ thuộc máy và tải hệ thống; kỳ vọng list `pop(0)` tăng xấp xấp bốn lần khi n gấp đôi, trong khi queue liên kết và deque tăng xấp xấp hai lần. Chưa ghi số cố định ở đây vì chưa đo trên máy sinh viên.

## Phản biện ba hàm AI

- `ai_tong_kwh`: giữ nếu đầu vào đúng schema, nhưng không kiểm tra khóa `kwh` thiếu hoặc dữ liệu sai kiểu. Thử với danh sách rỗng, một phiên, và thiếu khóa.
- `ai_bo_phien_xong`: loại bỏ bản gốc vì xóa phần tử khỏi list đang duyệt làm bỏ qua phiên hoàn tất liền kề và sửa đầu vào. Thử hai phiên `xong` liên tiếp, đầu vào rỗng, và xác nhận list nguồn không đổi. Bản sửa là `bo_phien_xong`.
- `ai_dem_luot`: giữ cho dữ liệu nhỏ đúng kiểu; cách tạo list khóa mỗi vòng và gọi `count` nhiều lần có thể tốn O(n²), đồng thời không xác thực dữ liệu. Thử phần tử lặp, thứ tự xuất hiện, và list rỗng.
