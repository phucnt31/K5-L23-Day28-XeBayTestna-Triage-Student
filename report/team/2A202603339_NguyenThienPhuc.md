# Báo cáo cá nhân · Day 28

- **MSSV:** `2A202603339`
- **Họ và tên:** Nguyễn Thiên Phúc
- **Mã nhóm và vai trò:** `XEBAYTESTNA` (Nhóm Xe bay testna) · P2 — Trưởng phân loại

## Việc đã thực hiện

- **Chặng T1 (0–10′):** Thiết lập repo nhóm, chốt phân công trong [TEAM.md](../../TEAM.md) và mã nhóm cố định `XEBAYTESTNA`.
- **Chặng T4 (45–90′):**
  - Sinh mẫu cố định 40 episode bằng `python -m evalkit --sample XEBAYTESTNA` lưu tại [ket-qua/sample40.json](../../ket-qua/sample40.json) (`id: 13`, `miss: 10`, `size: 7`, `fp: 6`, `cls: 3`, `yaw: 1` trên tổng 1009 episode).
  - Chia đều 40 episode cho 5 thành viên (8 episode chính cân bằng theo loại lỗi + 5 episode phản biện chéo mỗi người) và điều phối soi BEV + đồ thị điểm LiDAR trên `error_triage.html`.
  - Hợp nhất kết quả phân loại cho cả 40 episode mẫu, đối chiếu đồng bộ với `ket-qua/fixes.csv` và phần phản biện của các thành viên, chạy kiểm tra đạt chuẩn `40/40` khớp `sample40.json` và `40/40` `evidence` có số, xuất [ket-qua/triage.json](../../ket-qua/triage.json) (gồm `MDL: 28`, `LBL: 7`, `SNS: 2`, `PRC: 3`).
  - Đối chiếu chéo các lỗi nhãn (`LBL`) và sự cố khoảng đứt (`PRC`) phát hiện ở T4 với `ket-qua/fixes.csv` của Trưởng sửa nhãn (P3) (đồng bộ các mục như `T4 #20`, `T4 #28`, `05-fp-P20034-7`, `05-cls-L1471-39`).

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm và cách kiểm:**
  - Đối chiếu [ket-qua/sample40.json](../../ket-qua/sample40.json) do `evalkit` xuất với danh sách 40 episode hiển thị trong `error_triage.html` cho cùng mã `XEBAYTESTNA` để đảm bảo trùng khớp 100%.
  - Kiểm tra tệp [ket-qua/triage.json](../../ket-qua/triage.json) bằng script kiểm chuẩn cục bộ: xác nhận đủ `40/40` episode khớp `sample40.json`, `40/40` `evidence` chứa số đo định lượng (đối chiếu v1/v2, điểm LiDAR BEV, khoảng cách, độ ổn định kích thước/yaw, kiểm tra dịch `±1` frame và che khuất tia), không bị gán hàng loạt theo loại lỗi. Kết quả tổng hợp mẫu 40 episode: **`MDL = 28` (70,0%), `LBL = 7` (17,5%), `SNS = 2` (5,0%), `PRC = 3` (7,5%)** (theo loại: `miss` 9 MDL / 1 LBL; `fp` 2 MDL / 2 LBL / 2 PRC; `id` 11 MDL / 2 SNS; `cls` 1 MDL / 2 LBL; `yaw` 1 MDL; `size` 4 MDL / 2 LBL / 1 PRC).
  - Rà soát lại các kết quả trọng yếu (đặc biệt 7 mục `LBL`, 2 mục `PRC` và các mục biên) trực tiếp trên trình xem BEV của `error_triage.html` để kiểm chứng gợi ý đo tự động trước mốc nộp.
- **Điều đã học:**
  - Không thể suy ra nguyên nhân gốc chỉ từ loại episode (ví dụ cùng là `miss` nhưng có episode do v2 tụt trên Class 5 đủ điểm LiDAR — `MDL`, có episode do `< 8` điểm LiDAR ở cả v1 & v2 — `SNS`, có episode hộp rỗng `0` điểm — `LBL`, và có cụm bỏ sót đồng loạt sau khoảng đứt — `PRC`).
  - Việc kết hợp phân tích tổng hợp ở T2–T3 (như mức tụt −40,2 điểm của Class 5 hay 815/1133 hộp cùng miss có `< 8` điểm) với soi BEV từng episode và phản biện chéo giúp tránh cảm tính và chuẩn bị căn cứ sạch cho bước sửa nhãn T5.
