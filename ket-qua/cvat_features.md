# Tính năng CVAT cần có — Nhóm XeBayTestna (nâng cao)

| # | Vấn đề (sequence / track / episode, kèm số) | Hành vi mong muốn | Ưu tiên và lý do | Đo trước / sau bằng gì |
| --- | --- | --- | --- | --- |
| 1 | Nhãn ma: 75 đoạn hộp nhãn 0 điểm LiDAR ở < 40 m trên 5 sequence. Ví dụ seq01 track 1389 có 0 điểm ở frame 46–51 (10–20 m), làm cả v1 và v2 cùng "miss" | Cảnh báo ngay trên hộp khi số điểm trong hộp = 0 và tầm < 40 m; lọc danh sách track theo cảnh báo | **Cao**: tạo miss giả cho mọi mô hình, làm sai recall và sai kết luận so sánh v1/v2 | Số hộp 0 điểm ở < 40 m trong job, trước và sau khi đóng job (mục tiêu 0) |
| 2 | Kích thước trôi: 60 track có ≥ 15% frame lệch l·w > 25% so với trung vị track. Ví dụ seq01 track 1324 có l·w từ 0,37 đến 1,84 m² | Khóa l, w, h theo track: sửa một keyframe thì hỏi có áp cho cả track không; vẽ đồ thị l·w theo frame | **Cao**: một thao tác sửa được nhiều hộp; lỗi size làm hỏng episode `size` | Số track có l·w max/min > 1,5 |
| 3 | ID đứt: 133 cặp track nhãn nối tiếp (cách 0–3 frame, lệch < 2,5 m so với vị trí dự báo, cùng class). Ví dụ seq01 track 1379→1434 lệch 0,06 m | Gợi ý gộp track khi một track kết thúc và track khác bắt đầu gần vị trí dự báo; một nút để gộp | **Trung bình**: làm tăng IDSW giả của tracker | Số cặp gợi ý gộp còn lại; IDSW đo bằng `evalkit` trước/sau |
| 4 | Nhãn ghép sai qua khoảng đứt dữ liệu: seq03 track 1272 nhảy 41 m trong 1 s (frame 21→22), ngay sau khoảng đứt frame 21. Quanh khoảng đứt seq03 có 15,2 frame-episode/frame, so với 8,2 ở phần còn lại | Vẽ vạch khoảng đứt trên thanh frame; chặn nội suy và giữ ID qua khoảng đứt nếu chưa xác nhận | **Trung bình**: lỗi dồn quanh khoảng đứt, dễ bị quy nhầm cho mô hình | Tỉ lệ episode quanh khoảng đứt so với phần còn lại (mục tiêu ≈ 1) |
| 5 | Class đổi trong track: 12 track, ví dụ seq01 track 1182 có class 3 ở 19 frame và class 2 ở 1 frame. Hướng lật: 141 frame lệch > 150° so với cả frame lân cận | Bảng sức khỏe track: class không nhất quán, hướng nhảy > 150°, kèm nút nhảy tới frame lỗi | **Trung bình**: lỗi ít nhưng tạo episode `cls`/`yaw` giả | Số track có > 1 class; số frame hướng lật |

## Tính năng đã làm

- **Tên tính năng:** Bảng sức khỏe track nhãn (`src/tinh-nang/label_health.py`). Gom các tính năng 1, 2, 3 và 5 thành một lần chạy, chỉ dùng nhãn và số điểm LiDAR, rồi xuất bản nháp `fixes.csv` nhập được vào thẻ 4 của `error_triage.html`.
- **Cách chạy:**

```
python src/tinh-nang/label_health.py
# kết quả (không commit): local/ung_vien_sua_nhan.csv, local/fixes_draft.csv, local/can_cu_sua_nhan.md
# tùy chọn: local/xac_nhan_tay.csv để ép các dòng đã xác nhận lên đầu
```

- **Một con số cho thấy tác dụng:** một lần chạy (~4 s) quét 5 sequence × 60 frame và tìm 422 ứng viên kèm bằng chứng số. Bản nháp 30 dòng hợp lệ 30/30 theo luật kiểm của `error_triage.html`. Ở 13 episode mà nhóm phân tích tay, công cụ đã báo trước 2 lỗi nhãn của track trong mẫu: seq01 track 1389 (0 điểm) và track 1369 (size).
- **Giới hạn:** chưa phát hiện được nhãn thiếu, vì cần dự đoán hoặc phân cụm điểm. Hướng lật kéo dài nhiều frame cũng chưa bắt được.
- **Video demo ≤ 2 phút:** chạy trực tiếp khi trình bày.
