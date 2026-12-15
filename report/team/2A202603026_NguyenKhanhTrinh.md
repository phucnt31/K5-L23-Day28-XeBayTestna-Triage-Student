# Báo cáo cá nhân · Day 28

- **MSSV:** `2A202603026`
- **Họ và tên:** Nguyễn Khánh Trình
- **Mã nhóm và vai trò:** `XEBAYTESTNA` (Nhóm XeBayTestna) · P4 — Trưởng báo cáo

## Việc đã thực hiện

- **Chặng T4 (45–90′):** Tham gia phân loại 8 episode chính và phản biện chéo 5 episode trong mẫu 40 episode (`XEBAYTESTNA`), phối hợp cùng Trưởng phân loại (P2) và Trưởng sửa nhãn (P3) rà soát thống nhất các mục giao thoa với `fixes.csv`.
- **Chặng T6 (110–135′):**
  - Tổng hợp số liệu từ T2–T5, tính **Recall có trọng số theo class** (`w = 2` cho Class 4–5, `w = 1` cho Class 1–3) và hoàn thiện báo cáo một trang gửi đội mô hình tại [report/team/group_report.md](group_report.md).
  - Xây dựng bảng quyết định `Release / Hold / Rework` kèm số liệu và điều kiện chuyển trạng thái tại [ket-qua/decision.md](../../ket-qua/decision.md).
  - Biên soạn bộ slide trình bày (5 slide chính + 1 slide nâng cao cho công cụ `label_health.py`) tại [ket-qua/present.pdf](../../ket-qua/present.pdf), chỉ dùng số liệu và biểu đồ tổng hợp theo quy định bảo mật.

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm và cách kiểm:**
  - Đối chiếu chéo toàn bộ tử số và mẫu số từ [ket-qua/metrics_repro.md](../../ket-qua/metrics_repro.md), [ket-qua/slices.md](../../ket-qua/slices.md), [ket-qua/triage.json](../../ket-qua/triage.json) (`MDL: 28, LBL: 7, SNS: 2, PRC: 3`) và [ket-qua/fixes.csv](../../ket-qua/fixes.csv) (`30` thao tác) trước khi đưa vào báo cáo nhóm và slide.
  - Tính lại Recall có trọng số trên cùng 6816 hộp nhãn và cùng giao thức `BEV IoU ≥ 0,3`: v1 đạt **83,5% (7231/8658)**, v2 đạt **78,1% (6762/8658)** — giảm **−5,4 điểm** (so với −3,6 điểm của recall thường), trong khi IDSW báo riêng tăng từ **49 → 94**.
  - Kiểm tra kỹ không để ảnh chụp BEV/bản đồ nhiệt hay dữ liệu thô VinFast xuất hiện trong `group_report.md`, `decision.md` và `present.pdf`.
- **Điều đã học:**
  - Chỉ số có trọng số theo mức độ nghiêm trọng (VRU Class 4–5) làm thay đổi đáng kể mức độ khẩn cấp của quyết định phát hành: một mức tụt tưởng nhẹ (−3,6 điểm thường) thực chất tương đương −5,4 điểm có trọng số vì tụt tập trung vào Class 5 (−40,2 điểm).
  - Nêu rõ giới hạn suy luận (không lấy tỉ lệ mẫu 40 ưu tiên cấu trúc để nhân trực tiếp cho mức giảm recall toàn cục) và tách quyết định theo từng đối tượng (**Rework** mô hình v2, **Rework có phạm vi** bộ nhãn, **Rework/Hold** quy trình `sequence_03`, **Hold** vùng `< 8` điểm) giúp lập luận trước đội mô hình chặt chẽ và khó bị phản bác.
