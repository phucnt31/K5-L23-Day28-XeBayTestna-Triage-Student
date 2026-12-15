# Báo cáo cá nhân · Day 28

- MSSV: 2A202603189
- Họ và tên: Hoàng Hải Đăng
- Mã nhóm và vai trò: `XEBAYTESTNA` (tạm) · P3 · Trưởng sửa nhãn

## Việc đã thực hiện

- **T4:** phân loại episode 17–24 (6 MDL, 1 PRC, 1 SNS); phản biện episode 25–29 của P4 (3 MDL, 2 LBL). Phát hiện: recall class 5 seq01 của v2 là 59/151, của v1 là 132/151.
- **T5:** giữ `ket-qua/fixes.csv`, 30 dòng (9 `delete_label`, 9 `set_size`, 6 `set_class`, 6 `merge`). Ứng viên lọc bằng `src/tinh-nang/label_health.py`, chỉ dùng nhãn và số điểm LiDAR, không dùng dự đoán. Loại 1 dòng `merge` vì mâu thuẫn bằng chứng LiDAR. Chưa kiểm trực quan từng dòng trên trình xem BEV.

## Kiểm chứng và điều đã học

- Luật "nhảy vị trí" ban đầu cho 1718 ứng viên `split`, vì frame cách nhau 1 s chứ không phải 0,1 s. Đổi sang sai số so với dự báo vận tốc (ngưỡng 8 m, p99,5 = 9,2 m) thì còn 1 ứng viên.
- Bản nháp `fixes.csv` hợp lệ 30/30 dòng theo luật của `error_triage.html`.
- Bài học: kiểm tần số lấy mẫu trước khi đặt ngưỡng; giá trị sửa lấy từ nhãn và LiDAR, không lấy từ dự đoán v2.
- Điểm chất lượng nhãn do coach trả: chưa có.
