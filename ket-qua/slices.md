# Cắt lát và phân tích theo thời gian — Nhóm Xe bay testna (`XEBAYTESTNA`)

Mọi ô recall ghi cả tỉ lệ và tử số / mẫu số (`a/b`), dùng cùng tập hộp nhãn cho v1 và v2 (`BEV IoU ≥ 0,3`, `lab_match >= 0`). Toàn bộ 5 sequence gồm **6816** hộp nhãn; không có lát nào dưới 30 mẫu (mẫu số nhỏ nhất là Class 3 với 155 hộp).

## 1. Bảng cắt lát tổng hợp (gộp 5 sequence)

| Nhóm lát | Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Chênh (v2 − v1) | Nhận xét |
| --- | --- | --- | --- | --- | ---: | --- |
| **Khoảng cách** | 0–10 m | `hypot(x, y) < 10` từ tâm hộp nhãn tới xe ego | 92,3% (492/533) | 91,2% (486/533) | −1,1 điểm | Cả hai bản cao; v2 chỉ giảm nhẹ (−6 hộp) |
| **Khoảng cách** | 10–20 m | `10 ≤ hypot(x, y) < 20` | 89,2% (1044/1171) | 80,8% (946/1171) | **−8,4 điểm** | **Giảm mạnh nhất theo khoảng cách** (−98 hộp; 40,0% tổng mức tụt) |
| **Khoảng cách** | 20–30 m | `20 ≤ hypot(x, y) < 30` | 84,8% (1077/1270) | 79,1% (1004/1270) | **−5,7 điểm** | Giảm mạnh thứ hai (−73 hộp) |
| **Khoảng cách** | 30–40 m | `30 ≤ hypot(x, y) < 40` | 83,2% (1157/1390) | 78,9% (1097/1390) | −4,3 điểm | Giảm rõ (−60 hộp) |
| **Khoảng cách** | 40–50 m | `40 ≤ hypot(x, y) < 50` | 83,1% (828/996) | 82,5% (822/996) | −0,6 điểm | Gần như không đổi (−6 hộp) |
| **Khoảng cách** | ≥ 50 m | `hypot(x, y) ≥ 50` | 74,5% (1085/1456) | 74,4% (1083/1456) | −0,1 điểm | Thấp ở **cả hai bản** (371 hộp cả hai cùng bỏ sót); không do v2 |
| **Class** | Class 1 | `cls == 1` | 82,8% (3808/4597) | 82,4% (3787/4597) | −0,5 điểm | Chiếm 67,4% số hộp; hầu như không đổi (−21 hộp) |
| **Class** | Class 2 | `cls == 2` | 91,0% (202/222) | 91,0% (202/222) | 0,0 điểm | Không thay đổi |
| **Class** | Class 3 | `cls == 3` | 80,6% (125/155) | 80,6% (125/155) | 0,0 điểm | Không thay đổi |
| **Class** | Class 4 | `cls == 4` | 83,9% (1107/1320) | 82,8% (1093/1320) | −1,1 điểm | Giảm nhẹ (−14 hộp) |
| **Class** | **Class 5** | `cls == 5` | **84,5% (441/522)** | **44,3% (231/522)** | **−40,2 điểm** | **Lát thay đổi kết luận:** riêng Class 5 chiếm **210/245 (85,7%)** tổng số hộp bị tụt của v2 |
| **Điểm LiDAR** | 0 điểm | `n_points == 0` (`src=label`, `support.csv`) | 7,1% (46/649) | 6,9% (45/649) | −0,2 điểm | Thấp cực độ ở cả 2 bản (603 hộp cùng miss) → nghi **LBL/SNS** |
| **Điểm LiDAR** | 1–7 điểm | `1 ≤ n_points < 8` | 11,3% (27/239) | 10,9% (26/239) | −0,4 điểm | Thấp cực độ ở cả 2 bản (212 hộp cùng miss) → nghi **SNS** |
| **Điểm LiDAR** | **< 8 điểm (tổng)** | `n_points < 8` | **8,2% (73/888)** | **8,0% (71/888)** | −0,2 điểm | Chiếm **815/1133 (71,9%)** tổng số hộp cả v1 & v2 cùng bỏ sót |
| **Điểm LiDAR** | 8–19 điểm | `8 ≤ n_points < 20` | 93,8% (1010/1077) | 91,5% (985/1077) | −2,3 điểm | Bắt đầu thấy tụt ở v2 (−25 hộp) |
| **Điểm LiDAR** | 20–49 điểm | `20 ≤ n_points < 50` | 91,5% (1353/1479) | 85,3% (1262/1479) | **−6,2 điểm** | Tụt mạnh dù đủ điểm LiDAR (−91 hộp) |
| **Điểm LiDAR** | ≥ 50 điểm | `n_points ≥ 50` | 96,3% (3247/3372) | 92,5% (3120/3372) | −3,8 điểm | Tụt rõ ngay cả trên vật dày điểm (−127 hộp) |
| **Điểm LiDAR** | ≥ 8 điểm (tổng) | `n_points ≥ 8` | 94,6% (5610/5928) | 90,5% (5367/5928) | **−4,1 điểm** | Chiếm **243/245 (99,2%)** toàn bộ số hộp tụt recall của v2 |
| **Vị trí thời gian** | Đầu sequence | Frame 0–19 | 88,0% (2427/2758) | 83,8% (2310/2758) | −4,2 điểm | Tụt mạnh ở v2 (−117 hộp) |
| **Vị trí thời gian** | Giữa sequence | Frame 20–39 | 83,2% (1808/2174) | 79,2% (1722/2174) | −4,0 điểm | Tụt mạnh ở v2 (−86 hộp) |
| **Vị trí thời gian** | Cuối sequence | Frame 40–59 | 76,9% (1448/1884) | 74,6% (1406/1884) | −2,2 điểm | Thấp ở cả hai bản (436 hộp cả 2 cùng miss) |
| **Khoảng đứt** | Gần khoảng đứt | Trong vòng `±2` frame quanh `ego[k] = null` | 88,5% (1127/1274) | 84,8% (1080/1274) | −3,7 điểm | Tụt v1→v2 tương đương ngoài khoảng đứt |
| **Khoảng đứt** | Ngoài khoảng đứt | Cách mọi khoảng đứt `> 2` frame | 82,2% (4556/5542) | 78,6% (4358/5542) | −3,6 điểm | Tụt v1→v2 gần như y hệt (−198 hộp) |
| **Lát tự chọn** | **Gần & đủ điểm & ngoài gap** | `dist < 30 m`, `n_points ≥ 8`, ngoài `±2` frame gap | **96,6% (2065/2137)** | **89,8% (1919/2137)** | **−6,8 điểm** | Điều kiện sạch nhất nhưng v2 vẫn tụt −146 hộp → **bác bỏ lập luận chỉ do nhãn/cảm biến/gap** |
| **Lát tự chọn** | Xa & ít điểm | `dist ≥ 30 m` và `n_points < 8` | 8,8% (53/599) | 8,8% (53/599) | 0,0 điểm | Cả v1 và v2 đều bất lực (546/599 cùng miss) → điển hình **SNS/LBL** |

## 2. Phân tích theo vị trí trong sequence và khoảng đứt dữ liệu

Các khoảng đứt (`ego.json` có `T[k] = null`): `sequence_01` không có; `sequence_02` tại frame `[28, 49, 52]`; `sequence_03` tại `[5, 21]`; `sequence_04` tại `[4, 7]`; `sequence_05` tại `[3, 20, 26, 29, 36]` (tổng cộng 12 khoảng đứt).

### 2.1 Recall theo đoạn đầu / giữa / cuối và khoảng đứt của từng sequence

| Sequence | Đầu (0–19) v1 → v2 | Giữa (20–39) v1 → v2 | Cuối (40–59) v1 → v2 | Gần gap (`±2`) v1 → v2 | Ngoài gap v1 → v2 |
| --- | --- | --- | --- | --- | --- |
| `sequence_01` | 91,8% (458/499) → 87,2% (435/499) | 92,4% (427/462) → 85,7% (396/462) | 77,9% (546/701) → 74,0% (519/701) | Không có gap | 86,1% → 81,2% (−4,9đ) |
| `sequence_02` | 90,8% (505/556) → 84,9% (472/556) | 92,6% (299/323) → 88,2% (285/323) | 91,5% (183/200) → 87,0% (174/200) | 93,4% (141/151) → 90,7% (137/151) | 91,2% (846/928) → 85,6% (794/928) |
| `sequence_03` | 93,5% (458/490) → 88,0% (431/490) | **59,3% (181/305) → 54,4% (166/305)** | 63,9% (230/360) → 63,3% (228/360) | 77,6% (239/308) → 71,4% (220/308) | 74,4% (630/847) → 71,4% (605/847) |
| `sequence_04` | 74,1% (401/541) → 70,1% (379/541) | 74,7% (426/570) → 72,3% (412/570) | 91,0% (283/311) → 90,0% (280/311) | 89,7% (183/204) → 83,3% (170/204) | 76,1% (927/1218) → 74,0% (901/1218) |
| `sequence_05` | 90,0% (605/672) → 88,2% (593/672) | 92,4% (475/514) → 90,1% (463/514) | **66,0% (206/312) → 65,7% (205/312)** | 92,3% (564/611) → 90,5% (553/611) | 81,4% (722/887) → 79,8% (708/887) |

### 2.2 Cụm frame nhiều track cùng bỏ sót đồng thời và IDSW quanh khoảng đứt

- **IDSW theo vị trí khoảng đứt:**
  - Gần hoặc bắc qua khoảng đứt: v1 = **7**, v2 = **10** (+3 lần).
  - Ngoài khoảng đứt: v1 = **42**, v2 = **84** (**+42 lần**, chiếm **42/45 = 93,3%** tổng lượng IDSW tăng thêm ở v2).
  - Kết luận: khoảng đứt dữ liệu **không phải** nguyên nhân chính khiến IDSW của v2 tăng gấp đôi.
- **Các đoạn có nhiều track cùng bỏ sót đồng thời (nghi ngờ sự cố cục bộ của dữ liệu/quy trình/cảm biến ở cả hai bản):**
  - **`sequence_03` (ngay sau khoảng đứt frame 21):** frame 22 bỏ sót **33/35 (94%)**, frame 23 bỏ sót **23/24 (96%)**, frame 24 bỏ sót **15/16 (94%)**, frame 25 bỏ sót **9/10 (90%)**, frame 26 bỏ sót **5/6 (83%)** — **v1 và v2 bỏ sót giống hệt nhau**. Khi chạy kiểm tra dịch chỉ số frame `±1` trên toàn bộ 5 sequence, riêng `sequence_03` có **9 frame** có dấu hiệu lệch `±1` frame rõ rệt (tăng số cặp khớp `≥ +4` và `≥ +25%` khi so khớp với frame lân cận), trong khi 4 sequence còn lại đều có `0` frame. Kết hợp với Precision thấp nhất nhóm (`86,4%` ở v1 và `85,1%` ở v2), đây là bằng chứng định lượng mạnh cho lỗi quy trình đồng bộ (**PRC**) tại `sequence_03`.
  - **`sequence_04` (đoạn frame 10–24):** frame 10–12 cả v1 và v2 cùng bỏ sót 52%–58% (12/23 đến 15/26); frame 21–24 v1 bỏ sót 37%–52% còn v2 tăng lên 41%–56% (22/54 đến 31/55) — cho thấy có nền lỗi chung của cả 2 bản chồng thêm suy giảm riêng của v2.
  - **`sequence_05` (đoạn cuối frame 45–47):** cả v1 và v2 cùng bỏ sót 56%–62% (22/37, 15/24, 9/16), dù không nằm sát khoảng đứt → kéo recall đoạn cuối `sequence_05` tụt xuống ~66% ở cả hai bản.
  - **`sequence_01` (frame 47–48):** mật độ miss tăng lên 41%–42% ở v2 (11/26 và 16/39) so với 31%–36% ở v1. `sequence_02` không có cụm frame nào vượt 40% miss dù recall tụt −5,2 điểm (suy giảm rải đều theo track).

## 3. Lát nào suy giảm nhiều nhất từ v1 sang v2? (Làm thay đổi kết luận)

1. **Class 5 (−40,2 điểm, từ 84,5% [441/522] xuống 44,3% [231/522]):** Chiếm tới **210 / 245 (85,7%)** tổng số hộp nhãn bị v2 bỏ sót thêm so với v1. Nếu chỉ nhìn số gộp (−3,6 điểm), nhóm có thể nghĩ lỗi rải đều hoặc do nhãn; cắt lát cho thấy vấn đề suy giảm từ v1→v2 tập trung rất mạnh vào **Class 5** (khả năng rất cao là **lỗi mô hình MDL** ở bản v2).
2. **Dải khoảng cách trung-gần 10–30 m và vùng đủ điểm LiDAR (`≥ 8 điểm`):**
   - `10–20 m`: giảm **−8,4 điểm** (1044/1171 → 946/1171); `20–30 m`: giảm **−5,7 điểm** (1077/1270 → 1004/1270).
   - `≥ 8 điểm LiDAR`: chiếm **243 / 245 (99,2%)** toàn bộ số hộp bị tụt recall của v2 (`20–49 điểm` giảm −6,2 điểm; `≥ 50 điểm` giảm −3,8 điểm).
   - Ngay trong lát sạch nhất (**gần < 30 m, ≥ 8 điểm, ngoài khoảng đứt**), recall vẫn giảm **−6,8 điểm** (96,6% → 89,8%, mất 146 hộp).
3. **IDSW ngoài khoảng đứt tăng gấp đôi (42 → 84):** cho thấy tracker v2 bất ổn ngay trên các đoạn dữ liệu liên tục.

→ **Thay đổi kết luận so với đội mô hình:** Không thể quy toàn bộ mức tụt recall (−3,6 điểm) và tăng IDSW (+45) của v2 cho "nhãn dữ liệu". Phần lớn suy giảm v1 → v2 rơi vào **Class 5** trên các vật **gần và dày điểm LiDAR** ngoài khoảng đứt.

## 4. Lát nào có recall thấp ở cả hai bản (khả năng không phải do mô hình v2)?

1. **Hộp nhãn có `< 8 điểm LiDAR` (v1: 8,2% [73/888], v2: 8,0% [71/888], chênh −0,2 điểm):**
   - Đặc biệt nhóm **0 điểm LiDAR** chỉ đạt **7,1% (46/649)** ở v1 và **6,9% (45/649)** ở v2.
   - Nhóm `< 8 điểm` tạo ra **815 / 1133 (71,9%)** tổng số hộp bị **cả hai bản cùng bỏ sót**. Đây là nguồn lỗi nền lớn nhất có khả năng xuất phát từ **cảm biến thưa điểm/che khuất (SNS)** hoặc **nhãn hộp rỗng/ngoại suy quá đà (LBL)** — cần phân biệt rõ trong T4 và cân nhắc xử lý ở T5.
2. **Vật ở xa `≥ 50 m` (v1: 74,5% [1085/1456], v2: 74,4% [1083/1456], chênh −0,1 điểm):** Thấp ở cả hai bản với 371 hộp cùng bị bỏ sót (liên quan mật độ tia LiDAR giảm theo khoảng cách — SNS).
3. **Các cụm frame bỏ sót đồng loạt trên cả v1 và v2:** Đặc biệt `sequence_03` đoạn giữa (frame 22–26 ngay sau gap 21, miss 83%–96% giống hệt nhau ở v1 và v2; kèm precision thấp 85–86%), `sequence_04` đoạn frame 10–12 (miss 52%–58% ở cả hai bản) và `sequence_05` đoạn cuối frame 45–47 (miss 56%–62% ở cả hai bản). Đây là các ứng viên ưu tiên kiểm tra **PRC / LBL / SNS** ở chặng T4.
