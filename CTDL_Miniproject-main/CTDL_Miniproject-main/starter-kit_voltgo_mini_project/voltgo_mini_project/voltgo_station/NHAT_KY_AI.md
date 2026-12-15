# Nhật ký AI

Nhóm AI-1 được dùng theo phạm vi bài tập. Nhóm AI-0 (cấu trúc dữ liệu và lịch) được tự triển khai và kiểm chứng bằng `test_cua_toi.py`.

| Hàm | Quyết định | Lý do / dữ liệu kiểm chứng |
|---|---|---|
| `ai_tong_kwh` | Giữ có điều kiện | Cộng đúng khi mọi phiên có `kwh` số. Biên cần kiểm: `[]` cho 0; phiên thiếu khóa gây `KeyError`. |
| `ai_bo_phien_xong` | Loại bỏ | Xóa khỏi list đang lặp có thể bỏ qua phần tử hoàn tất kế tiếp và làm thay đổi dữ liệu vào. Ví dụ `[xong, xong, dang_sac]` để lộ lỗi. |
| `ai_dem_luot` | Sửa nếu dữ liệu lớn | Đúng thứ tự xuất hiện đầu tiên với dữ liệu hợp lệ, nhưng quét/count lặp lại O(n²). Thử `['A','B','A']` mong ` [('A',2),('B',1)]`. |

Bản `bo_phien_xong` duyệt đầu vào một lần, tạo list mới, giữ thứ tự và không sửa list nguồn. Đã kiểm tra phiên xong liền nhau, phiên chưa xong, list rỗng và định danh list đầu vào.
