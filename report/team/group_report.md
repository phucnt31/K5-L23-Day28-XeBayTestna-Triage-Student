# Báo cáo gửi đội mô hình — Nhóm <tên>

Một trang. Chỉ ghi số tổng hợp; không dán ảnh, nhãn hay số liệu từng hộp của dữ liệu VinFast.

## Kết luận ngắn (2 câu)

…

## Suy giảm recall và phân loại nguyên nhân

Recall gộp v1 = … (TP / số hộp nhãn), v2 = … (TP / số hộp nhãn). Chênh lệch = … điểm phần trăm.

| Nguyên nhân | Số episode trong mẫu v2 | Số đã phân loại dùng làm mẫu số |
| --- | --- | --- |
| MDL | | |
| LBL | | |
| SNS | | |
| PRC | | |

Nếu ước lượng phần chênh lệch recall theo nguyên nhân, ghi cách so cùng hộp và frame giữa hai bản, cách xử lý mẫu ưu tiên loại lỗi và giả định còn lại. Ghi “chưa đủ chứng cứ để quy phần chênh lệch” khi dữ liệu chỉ hỗ trợ mô tả mẫu v2.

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
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |

## Recall có trọng số theo class

Ghi trọng số dương của từng class nhãn và lý do chọn. Dùng cùng bộ trọng số cho v1 và v2.

| Phiên bản | Tổng trọng số hộp nhãn đã khớp | Tổng trọng số mọi hộp nhãn | Recall có trọng số |
| --- | --- | --- | --- |
| v1 | | | |
| v2 | | | |

So với recall thường, mức chênh lệch v1 → v2 thay đổi thế nào? Báo IDSW riêng theo số lần đổi ID.

## Quyết định: Release / Hold / Rework — điều kiện: …

Chi tiết trong `ket-qua/decision.md`.
