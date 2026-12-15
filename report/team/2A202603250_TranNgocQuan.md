# Báo cáo cá nhân · Day 28

- **MSSV:** `2A202603250`
- **Họ và tên:** Trần Ngọc Quân
- **Mã nhóm và vai trò:** `XEBAYTESTNA` (Nhóm XeBayTestna) · P5 — Điều phối

## Việc đã thực hiện

- **Chặng T1 (0–10′):** Điều phối phân công vai trò P1–P5, thống nhất mã nhóm cố định `XEBAYTESTNA` trong [TEAM.md](../../TEAM.md), kiểm tra quyền truy cập repo cho coach và điều kiện chạy `python check_setup.py` (`Sẵn sàng.`).
- **Chặng T4 (45–90′):** Giữ nhịp chia mẫu 40 episode (8 chính + 5 phản biện chéo/người), tham gia phân loại và phản biện chéo trên `error_triage.html`, kiểm tra khớp [ket-qua/sample40.json](../../ket-qua/sample40.json) và [ket-qua/triage.json](../../ket-qua/triage.json) (`40/40` đạt chuẩn nộp trước phút 90).
- **Chặng T5–T6 (90–135′):** Kiểm mốc cứng phút 110 (xác nhận 30/30 dòng hợp lệ của [ket-qua/fixes.csv](../../ket-qua/fixes.csv) và tag `fixes-d28`), rà soát danh sách tệp nộp đầy đủ T1–T6 theo [SUBMISSION.md](../../SUBMISSION.md), giữ quy định bảo mật dữ liệu VinFast (không commit `student_pack/`, không đưa ảnh BEV/heatmap vào báo cáo và slide), chuẩn bị tag cuối `nop-d28` và điều phối phần trình bày 6′ + chất vấn 2′.

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm và cách kiểm:**
  - Dùng `git status --short`, `git diff --cached --name-only` và đối chiếu trực tiếp với bảng hồ sơ trong [SUBMISSION.md](../../SUBMISSION.md) để đảm bảo đủ mọi tệp bắt buộc (`TEAM.md`, `ket-qua/metrics_repro.md`, `ket-qua/slices.md`, `ket-qua/sample40.json`, `ket-qua/triage.json`, `ket-qua/fixes.csv`, `ket-qua/decision.md`, `ket-qua/present.pdf`, `report/team/group_report.md`, đủ 5 báo cáo cá nhân) cùng phần nâng cao (`ket-qua/cvat_features.md`, `src/tinh-nang/label_health.py`), đồng thời giữ sạch `student_pack/` ngoài Git và giữ nguyên `RULES.md`.
  - Đối chiếu tính nhất quán số liệu tổng hợp xuyên suốt 5 chặng: recall gộp `83,4% → 79,8%`, weighted recall `83,5% → 78,1%`, IDSW `49 → 94`, mẫu T4 `MDL 28 / LBL 7 / SNS 2 / PRC 3` và `30` thao tác T5 không mâu thuẫn nhau.
- **Điều đã học:**
  - Trong bài đánh giá đa vai trò có hai mốc cứng (`fixes-d28` phút 110 và `nop-d28` phút 135), chốt sớm mã nhóm cố định và kiểm tra chéo giữa T4 (`triage.json`) với T5 (`fixes.csv`) giúp tránh mâu thuẫn lập luận giữa các thành viên (ví dụ đồng bộ lại 2 mục chồng track giữa T4 và T5 trước khi đóng báo cáo nhóm).
  - Quản lý chặt danh sách stage Git và nguyên tắc chỉ đưa số tổng hợp vào tài liệu vừa bảo đảm tuân thủ bảo mật dữ liệu vừa giúp bài trình bày gọn và tập trung vào quyết định kỹ thuật.
