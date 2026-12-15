# Báo cáo gửi đội mô hình — Nhóm XeBayTestna (`XEBAYTESTNA`)

Một trang. Chỉ ghi số tổng hợp; không dán ảnh, nhãn hay số liệu từng hộp của dữ liệu VinFast.

## Kết luận ngắn (2 câu)

Chúng tôi **bác bỏ kết luận quy toàn bộ suy giảm v2 cho nhãn dữ liệu**: tái lập khớp 100% số công bố (`83,4% → 79,8%`, IDSW `49 → 94`), nhưng cắt lát cho thấy **85,7%** lượng tụt recall (`210/245` hộp) dồn vào **Class 5** (`−40,2` điểm), **99,2%** (`243/245`) rơi vào vật đủ điểm LiDAR (`≥ 8` điểm) và **93,3%** lượng IDSW tăng thêm (`42/45`) xảy ra ngoài khoảng đứt. Đề nghị **Rework** mô hình v2 (khắc phục detector Class 5 và tracker) trước khi phát hành, đồng thời đội nhãn xử lý 30 lỗi nhãn trong `fixes.csv` và kiểm tra lệch `±1` frame tại `sequence_03`.

## Suy giảm recall và phân loại nguyên nhân

Recall gộp v1 = **83,4% (5683/6816)**, v2 = **79,8% (5438/6816)**. Chênh lệch = **−3,6 điểm phần trăm** (`245` hộp `v1 khớp → v2 miss`, `0` hộp `v1 miss → v2 khớp`, `1133` hộp cả hai bản cùng bỏ sót). Precision: v1 **96,8% (5683/5869)** → v2 **95,9% (5438/5673)**.

| Nguyên nhân | Số episode trong mẫu v2 | Số đã phân loại dùng làm mẫu số | Tỉ lệ trong mẫu |
| --- | ---: | ---: | ---: |
| **MDL** | 28 | 40 | 70,0% |
| **LBL** | 7 | 40 | 17,5% |
| **SNS** | 2 | 40 | 5,0% |
| **PRC** | 3 | 40 | 7,5% |

**Giới hạn khi quy phần suy giảm recall cho từng nguyên nhân:** Chưa đủ chứng cứ để chia trực tiếp mức giảm `−3,6` điểm phần trăm theo tỉ lệ `70/17,5/5/7,5%`, vì mẫu 40 episode (`XEBAYTESTNA`) lấy trên tổng `1009` episode của v2 theo tầng ưu tiên (tối đa 24 episode loại `id/cls/yaw/size`), không phải mẫu ngẫu nhiên theo hộp nhãn hay tập hiệu `v1 − v2`. Để đánh giá riêng phần tụt `v1 → v2`, nhóm so trực tiếp trên cùng `6816` hộp nhãn giữa hai bản: `210/245` hộp (`85,7%`) thuộc Class 5, `243/245` hộp (`99,2%`) có `≥ 8` điểm LiDAR, và trong lát sạch nhất (`< 30 m`, `≥ 8` điểm, ngoài khoảng đứt) recall vẫn giảm **−6,8 điểm** (`2065/2137 → 1919/2137`). Trong khi đó, `815/1133 (71,9%)` số hộp cả v1 và v2 cùng bỏ sót nằm ở nhóm `< 8` điểm LiDAR (lỗi nền `SNS/LBL`, không phải suy giảm của v2).

## Căn cứ sửa nhãn

`ket-qua/fixes.csv` có 30 thao tác: 9 `delete_label`, 6 `set_class`, 9 `set_size`, 6 `merge`. Ứng viên được lọc bằng `src/tinh-nang/label_health.py`, chỉ từ nhãn và số điểm LiDAR (`support.csv`), không dùng dự đoán v1/v2. Giá trị sửa lấy từ chính track: trung vị kích thước của các frame có đủ điểm, class có kích thước gần trung vị class nhất. Dòng 2 và 4 được xác nhận thêm bằng phân tích episode ở T4. Một dòng `merge` (seq01, 1314←1389) bị loại vì mâu thuẫn với dòng 2.

| Dòng | Thao tác | Sequence · track | Căn cứ LiDAR (số) |
| --- | --- | --- | --- |
| 1 | `delete_label` | 01 · 1174 | cả track 5 frame (frame 7–11) đều 0 điểm LiDAR trong hộp; 5 frame ở gần hơn 40 m, khoảng cách 20.4–37.0 m |
| 2 | `delete_label` | 01 · 1389 | T4 #28: 0 điểm LiDAR ở cả 6 frame 46–51 dù tầm chỉ 10,1–20,1 m; không có hộp nhãn nào chắn phía trước (cùng góc ±6°); vật thật xuất hiện từ frame 52 với 208 rồi 492 điểm; v1 và v2 cùng miss đúng 46–51 |
| 3 | `delete_label` | 01 · 1414 | cả track 5 frame (frame 50–54) đều 0 điểm LiDAR trong hộp; 5 frame ở gần hơn 40 m, khoảng cách 21.3–21.3 m |
| 4 | `delete_label` | 03 · 1272 | T4 #20: frame 22 hộp nhảy 41 m so với frame 21 trong 1 s (y 21,6→62,5 m), 0 điểm LiDAR ở 65,7 m; frame 21 là khoảng đứt dữ liệu, nhãn ghép sai qua khoảng đứt |
| 5 | `delete_label` | 04 · 1201 | cả track 5 frame (frame 8–12) đều 0 điểm LiDAR trong hộp; 5 frame ở gần hơn 40 m, khoảng cách 15.1–28.9 m |
| 6 | `delete_label` | 04 · 1347 | cả track 5 frame (frame 28–32) đều 0 điểm LiDAR trong hộp; 5 frame ở gần hơn 40 m, khoảng cách 12.1–27.6 m |
| 7 | `delete_label` | 04 · 1365 | cả track 5 frame (frame 34–38) đều 0 điểm LiDAR trong hộp; 4 frame ở gần hơn 40 m, khoảng cách 24.4–40.6 m |
| 8 | `delete_label` | 05 · 1215 | cả track 5 frame (frame 9–13) đều 0 điểm LiDAR trong hộp; 5 frame ở gần hơn 40 m, khoảng cách 19.8–31.6 m |
| 9 | `delete_label` | 05 · 1488 | cả track 8 frame (frame 39–46) đều 0 điểm LiDAR trong hộp; 4 frame ở gần hơn 40 m, khoảng cách 32.5–68.8 m |
| 10 | `set_class` | 01 · 1101 | class đổi trong track: {3: 6, 2: 1}; đặt class 3 (6/7 frame) vì kích thước trung vị 12.6x3.2x3.1 m gần trung vị class 3 nhất (lệch 11%) |
| 11 | `set_class` | 01 · 1182 | class đổi trong track: {3: 19, 2: 1}; đặt class 3 (19/20 frame) vì kích thước trung vị 12.5x2.9x3.2 m gần trung vị class 3 nhất (lệch 1%) |
| 12 | `set_class` | 01 · 1339 | class đổi trong track: {2: 9, 1: 1}; đặt class 2 (9/10 frame) vì kích thước trung vị 4.5x2.0x2.2 m gần trung vị class 2 nhất (lệch 14%) |
| 13 | `set_class` | 03 · 1130 | class đổi trong track: {1: 14, 2: 2}; đặt class 1 (14/16 frame) vì kích thước trung vị 3.9x1.8x1.8 m gần trung vị class 1 nhất (lệch 18%) |
| 14 | `set_class` | 05 · 1187 | class đổi trong track: {3: 1, 1: 4}; đặt class 1 (4/5 frame) vì kích thước trung vị 4.5x2.0x1.6 m gần trung vị class 1 nhất (lệch 9%) |
| 15 | `set_class` | 05 · 1471 | class đổi trong track: {1: 12, 2: 3}; đặt class 1 (12/15 frame) vì kích thước trung vị 4.7x2.3x2.3 m gần trung vị class 1 nhất (lệch 52%) |
| 16 | `set_size` | 01 · 1104 | 5/8 frame có l*w lệch >25% so với trung vị; l*w từ 0.37 đến 0.64 m2; giá trị đặt = trung vị 5 frame có >= 23 điểm LiDAR |
| 17 | `set_size` | 01 · 1214 | 4/9 frame có l*w lệch >25% so với trung vị; l*w từ 0.11 đến 0.32 m2; giá trị đặt = trung vị 8 frame có >= 12 điểm LiDAR |
| 18 | `set_size` | 01 · 1281 | 4/6 frame có l*w lệch >25% so với trung vị; l*w từ 0.21 đến 0.64 m2; giá trị đặt = trung vị 5 frame có >= 14 điểm LiDAR |
| 19 | `set_size` | 01 · 1324 | 7/13 frame có l*w lệch >25% so với trung vị; l*w từ 0.37 đến 1.84 m2; giá trị đặt = trung vị 11 frame có >= 12 điểm LiDAR |
| 20 | `set_size` | 01 · 1329 | 5/12 frame có l*w lệch >25% so với trung vị; l*w từ 0.76 đến 1.84 m2; giá trị đặt = trung vị 9 frame có >= 29 điểm LiDAR |
| 21 | `set_size` | 01 · 1330 | 5/12 frame có l*w lệch >25% so với trung vị; l*w từ 0.37 đến 1.84 m2; giá trị đặt = trung vị 9 frame có >= 46 điểm LiDAR |
| 22 | `set_size` | 01 · 1331 | 6/16 frame có l*w lệch >25% so với trung vị; l*w từ 0.34 đến 2.01 m2; giá trị đặt = trung vị 10 frame có >= 68 điểm LiDAR |
| 23 | `set_size` | 01 · 1347 | 7/16 frame có l*w lệch >25% so với trung vị; l*w từ 0.14 đến 0.45 m2; giá trị đặt = trung vị 12 frame có >= 43 điểm LiDAR |
| 24 | `set_size` | 01 · 1369 | 7/13 frame có l*w lệch >25% so với trung vị; l*w từ 0.16 đến 0.49 m2; giá trị đặt = trung vị 12 frame có >= 18 điểm LiDAR |
| 25 | `merge` | 01 · 1326 | track 1326 kết thúc frame 45, track 1393 bắt đầu sau 1 frame trống, lệch 0.48 m so với vị trí dự báo; cùng class; l*w 1.29 vs 0.93 m2 |
| 26 | `merge` | 01 · 1350 | track 1350 kết thúc frame 43, track 1385 bắt đầu sau 1 frame trống, lệch 0.14 m so với vị trí dự báo; cùng class; l*w 8.68 vs 8.18 m2 |
| 27 | `merge` | 01 · 1379 | track 1379 kết thúc frame 51, track 1434 bắt đầu sau 1 frame trống, lệch 0.06 m so với vị trí dự báo; cùng class; l*w 8.11 vs 8.12 m2 |
| 28 | `merge` | 03 · 1307 | track 1307 kết thúc frame 40, track 1341 bắt đầu sau 1 frame trống, lệch 0.56 m so với vị trí dự báo; cùng class; l*w 1.76 vs 1.75 m2 |
| 29 | `merge` | 03 · 1325 | track 1325 kết thúc frame 41, track 1347 bắt đầu sau 1 frame trống, lệch 0.41 m so với vị trí dự báo; cùng class; l*w 1.49 vs 1.52 m2 |
| 30 | `merge` | 04 · 1183 | track 1183 kết thúc frame 31, track 1358 bắt đầu sau 1 frame trống, lệch 0.63 m so với vị trí dự báo; cùng class; l*w 9.00 vs 8.69 m2 |

Lỗi nhãn không sửa được bằng 6 thao tác (khuyến nghị cho đội nhãn):

- seq05, track 1141 thiếu nhãn ở frame 7–11, dù vật có 1643–5043 điểm LiDAR ở 4,8–10,2 m (episode 05-fp-P20034-7). Cần thêm hộp nhãn.
- Còn 141 ứng viên hướng lật > 150° ở một frame (`set_yaw`) và 127 ứng viên gộp track chưa dùng, vì giới hạn 30 thao tác.

Chất lượng nhãn do coach trả (trước / sau / phần khôi phục): chưa có.

## Phát hiện

| # | Nguyên nhân gốc | Bằng chứng (số) | Khuyến nghị | Ưu tiên |
| --- | --- | --- | --- | --- |
| 1 | **MDL** (Detector Class 5 & Tracker v2) | Class 5 tụt **−40,2 điểm** (`441/522 → 231/522`, chiếm `210/245 = 85,7%` tổng mức tụt recall); `243/245 (99,2%)` hộp tụt có `≥ 8` điểm LiDAR; IDSW tăng `49 → 94` (`42 → 84` ngoài khoảng đứt; `--consecutive-idsw`: `27 → 51`); `28/40 (70,0%)` episode mẫu là `MDL`. | Kiểm tra lại pipeline huấn luyện/ngưỡng điểm Class 5 và bộ liên kết dữ liệu (data association) của tracker v2 trước khi phát hành. | **P0 (Cao nhất)** |
| 2 | **LBL** (Nhãn ma, trôi kích thước, sai class, đứt ID, thiếu nhãn) | `7/40 (17,5%)` episode mẫu là `LBL`; công cụ `label_health.py` phát hiện `75` đoạn nhãn ma 0 điểm ở `< 40 m`, `60` track trôi `l·w > 25%`, `133` cặp ID đứt và `12` track đổi class; nhóm đã sửa 30 thao tác sạch nhất trong `fixes.csv`. | Đội nhãn áp dụng `fixes.csv`, bổ sung hộp thiếu (như `seq05` f7–11), tích hợp kiểm tra tự động `label_health.py` trước khi đóng job CVAT. | **P1 (Cao)** |
| 3 | **PRC** (Đồng bộ frame & xử lý khoảng đứt `sequence_03`) | `3/40 (7,5%)` episode mẫu là `PRC`; riêng `sequence_03` có **9 frame** lệch `±1` frame rõ rệt (4 sequence khác: `0`), Precision thấp nhất ở cả 2 bản (`86,4%` v1 / `85,1%` v2), và cụm miss đồng loạt `83%–96%` ở f22–26 ngay sau khoảng đứt 21 trên cả v1 & v2. | Kỹ sư dữ liệu rà soát đồng bộ timestamp/index frame và chặn nội suy qua khoảng đứt `ego.json = null` tại `sequence_03`; tạm không dùng `seq03` làm mốc chấm release đến khi sửa xong. | **P1 (Cao)** |
| 4 | **SNS** (Thưa điểm LiDAR & tầm xa) | Lát `< 8` điểm LiDAR có recall cực thấp ở **cả hai bản**: v1 `8,2% (73/888)` vs v2 `8,0% (71/888)` (`815/1133 = 71,9%` tổng số hộp cùng miss); tầm `≥ 50 m` chỉ đạt `74,5% → 74,4%`; `2/40 (5,0%)` episode mẫu là `SNS`. | Tách vùng `< 8` điểm LiDAR ra lát đánh giá riêng khi benchmark mô hình LiDAR-only; kết hợp ảnh camera 2D đồng bộ để phân tách dứt khoát `SNS` (bị che) với `LBL` (nhãn ảo). | **P2 (Trung bình)** |

## Recall có trọng số theo class

Chọn trọng số dương theo mức độ rủi ro an toàn và kích thước vật thể (theo hướng dẫn cuboid Day 24 & mục 5 T6): **trọng số `2`** cho **Class 4 và Class 5** (đối tượng nhỏ / dễ bị tổn thương — VRU, bỏ sót gây rủi ro cao hơn) và **trọng số `1`** cho **Class 1, Class 2, Class 3**. Dùng cùng bộ trọng số và giao thức khớp (`BEV IoU ≥ 0,3`, không xét class) cho v1 và v2.

- Tổng trọng số mẫu số: `4597×1 + 222×1 + 155×1 + 1320×2 + 522×2 = 8658`.
- Tử số v1: `3808×1 + 202×1 + 125×1 + 1107×2 + 441×2 = 7231`.
- Tử số v2: `3787×1 + 202×1 + 125×1 + 1093×2 + 231×2 = 6762`.

| Phiên bản | Tổng trọng số hộp nhãn đã khớp | Tổng trọng số mọi hộp nhãn | Recall có trọng số | Recall thường (đối chiếu) | IDSW (báo riêng) |
| --- | ---: | ---: | ---: | ---: | ---: |
| **v1** | 7231 | 8658 | **83,5%** (83,52%) | 83,4% (5683/6816) | **49** (42 ngoài gap) |
| **v2** | 6762 | 8658 | **78,1%** (78,10%) | 79,8% (5438/6816) | **94** (84 ngoài gap) |
| **Chênh lệch (v2 − v1)** | −469 | 0 | **−5,4 điểm** (−5,42đ) | −3,6 điểm | **+45 lần (+91,8%)** |

**So sánh với recall thường:** Khi gán trọng số an toàn cho Class 4–5, mức suy giảm của v2 nới rộng từ **−3,6 điểm** lên **−5,4 điểm** (nặng gấp **1,5 lần**), làm lộ rõ hơn tác hại nghiêm trọng của việc bỏ sót Class 5 (`−40,2` điểm). Báo riêng **IDSW**: tăng gần gấp đôi từ **49 → 94** (`+45` lần), trong đó **93,3% (`42/45`)** nằm ngoài khoảng đứt dữ liệu.

## Quyết định: **Rework** (Mô hình v2) — điều kiện: phục hồi Class 5 recall `≥ 84%`, weighted recall `≥ 83,5%` và IDSW `≤ 50`

Chi tiết từng đối tượng (mô hình v2, bộ nhãn, quy trình `sequence_03`, vùng `< 8` điểm LiDAR) trong [ket-qua/decision.md](../../ket-qua/decision.md).
