# Báo cáo cá nhân · Day 28

- **MSSV:** `2A202603220`
- **Họ và tên:** Trịnh Vinh Khánh
- **Mã nhóm và vai trò:** `XEBAYTESTNA` (Nhóm Xe bay testna) · P1 — Trưởng đánh giá

## Việc đã thực hiện

- **Chặng T1 (0–10′):** Kiểm tra môi trường `python check_setup.py` (kết quả `Sẵn sàng.`), xác nhận giao thức đo BEV IoU ≥ 0,3, khớp tham lam, không xét class, gộp micro 5 sequence.
- **Chặng T2 (10–30′):** Chạy `evalkit` tái lập số liệu v1 và v2 gộp và theo từng sequence, kiểm tra độ nhạy theo ngưỡng IoU (`0,1`, `0,3`, `0,5`), `--consecutive-idsw` và tỷ lệ trùng class. Kết quả ghi tại [ket-qua/metrics_repro.md](../../ket-qua/metrics_repro.md).
- **Chặng T3 (30–45′):** Thực hiện cắt lát recall v1/v2 theo khoảng cách BEV, class 1–5, số điểm LiDAR (`src=label`), vị trí đầu/giữa/cuối sequence, khoảng đứt dữ liệu (`ego.json`) và lát kết hợp (gần & đủ điểm & ngoài gap); phân tích IDSW quanh/ngoài khoảng đứt và các cụm frame bỏ sót đồng loạt. Kết quả ghi tại [ket-qua/slices.md](../../ket-qua/slices.md).
- **Chặng T4 (45–90′):** Tham gia đối chiếu số liệu v1/v2, phân loại 8 episode chính và phản biện chéo 5 episode trong mẫu 40 episode (`XEBAYTESTNA`), đóng góp vào kết quả gộp tại [ket-qua/triage.json](../../ket-qua/triage.json) (`MDL: 28`, `LBL: 7`, `SNS: 2`, `PRC: 3`).

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm và cách kiểm:**
  - Chạy trực tiếp `python -m evalkit --metrics all --v1` và `python -m evalkit --metrics all` cho kết quả khớp hoàn toàn số đội mô hình công bố: Recall v1 `83,4% (5683/6816)` → v2 `79,8% (5438/6816)` (−3,6 điểm), Precision `96,8% (5683/5869)` → `95,9% (5438/5673)`, IDSW `49 → 94`, Frag `207 → 225`.
  - Thử thay đổi ngưỡng IoU từ `0,3` sang `0,1` và `0,5` cùng `--consecutive-idsw` để kiểm tra độ nhạy; đồng thời cắt lát cùng tập 6816 hộp nhãn cho cả v1 và v2 để đối chiếu từng hộp (`245` hộp `v1 khớp → v2 bỏ sót`, `0` hộp `v1 bỏ sót → v2 khớp`).
  - *(Nếu nhóm có dùng công cụ hỗ trợ trên số liệu tổng hợp, ghi rõ đã tự chạy lại lệnh `evalkit` và đối chiếu tay từng tử số/mẫu số trong bảng.)*
- **Điều đã học:**
  - Nếu chỉ nhìn con số gộp recall giảm −3,6 điểm rất dễ bị dẫn dắt theo kết luận "lỗi do nhãn" của đội mô hình. Khi cắt lát có đủ tử số và mẫu số, bức tranh đảo ngược hoàn toàn: riêng **Class 5** giảm tới **−40,2 điểm** (`441/522` → `231/522`), chiếm **210/245 (85,7%)** toàn bộ mức tụt của v2; và **243/245 (99,2%)** số hộp tụt recall nằm ở nhóm đủ điểm LiDAR (`≥ 8 điểm`).
  - Ngược lại, nhóm recall cực thấp ở cả hai bản (`< 8 điểm LiDAR`: `73/888` ở v1 vs `71/888` ở v2, chiếm `815/1133 = 71,9%` tổng số hộp cả hai bản cùng bỏ sót) cho thấy cần tách bạch rõ lỗi nền của cảm biến/nhãn với suy giảm mới phát sinh của mô hình v2.
