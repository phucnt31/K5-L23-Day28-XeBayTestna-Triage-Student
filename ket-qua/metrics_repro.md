# Tái lập số liệu — Nhóm Xe bay testna (`XEBAYTESTNA`)

Lệnh đã chạy (dán nguyên văn):

```
python -m evalkit --metrics all --v1
python -m evalkit --metrics all
python -m evalkit --metrics all --v1 --iou 0.1
python -m evalkit --metrics all --iou 0.1
python -m evalkit --metrics all --v1 --iou 0.5
python -m evalkit --metrics all --iou 0.5
python -m evalkit --metrics all --v1 --consecutive-idsw
python -m evalkit --metrics all --consecutive-idsw
```

## Gộp 5 sequence

| Chỉ số | Bản | Đội mô hình công bố | Nhóm đo | Chênh lệch | Tử số / mẫu số | Giải thích chênh lệch |
| --- | --- | --- | --- | --- | --- | --- |
| Recall | v1 | 83,4% | 83,4% | 0,0 điểm | 5683 / 6816 (83,38%) | Khớp hoàn toàn với giao thức công bố |
| Recall | v2 | 79,8% | 79,8% | 0,0 điểm | 5438 / 6816 (79,78%) | Khớp hoàn toàn với giao thức công bố |
| Precision | v1 | 96,8% | 96,8% | 0,0 điểm | 5683 / 5869 (96,83%) | Khớp hoàn toàn với giao thức công bố |
| Precision | v2 | 95,9% | 95,9% | 0,0 điểm | 5438 / 5673 (95,86%) | Khớp hoàn toàn với giao thức công bố |
| IDSW | v1 | 49 | 49 | 0 | 49 lần đổi ID (gồm 27 liên tiếp + 22 qua khoảng bỏ sót/đứt) | Khớp hoàn toàn; đếm mọi lần đổi `pred_id` giữa 2 lần khớp gần nhất trên cùng track nhãn |
| IDSW | v2 | 94 | 94 | 0 | 94 lần đổi ID (gồm 51 liên tiếp + 43 qua khoảng bỏ sót/đứt) | Khớp hoàn toàn; tăng +45 lần (+91,8%) so với v1 |
| Frag | v1 | 207 | 207 | 0 | 207 đoạn đứt (tổng `max(0, số_đoạn_khớp - 1)` trên từng track nhãn) | Khớp hoàn toàn |
| Frag | v2 | 225 | 225 | 0 | 225 đoạn đứt (tổng `max(0, số_đoạn_khớp - 1)` trên từng track nhãn) | Khớp hoàn toàn; tăng +18 lần (+8,7%) so với v1 |

Recall = TP / số hộp nhãn. Precision = TP / số hộp dự đoán. IDSW và Frag là số đếm sự kiện: IDSW đếm số lần `pred_id` của lần khớp hiện tại khác `pred_id` của lần khớp gần nhất trước đó trên cùng track nhãn; Frag cộng `(số đoạn khớp liên tiếp − 1)` trên mỗi track nhãn có ít nhất một lần khớp.

> **Nhận xét gộp (so từng hộp nhãn v1 → v2 trên cùng 6816 hộp):**
> - Khớp cả v1 và v2: **5438 / 6816** (79,8%)
> - v1 khớp nhưng v2 bỏ sót (`v1 → miss`): **245 / 6816** (3,6%)
> - v1 bỏ sót nhưng v2 khớp (`miss → v2`): **0 / 6816** (0,0%)
> - Cả v1 và v2 cùng bỏ sót: **1133 / 6816** (16,6%)
> - Toàn bộ mức giảm recall −3,6 điểm (245 hộp) là suy giảm một chiều từ v1 sang v2; v2 không khôi phục thêm hộp nào mà v1 bỏ sót.

## Theo sequence (v1)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| sequence_01 | 1662 | 1450 | 1431 | 86,1% (1431/1662) | 98,7% (1431/1450) | 18 | 57 |
| sequence_02 | 1079 | 987 | 987 | 91,5% (987/1079) | 100,0% (987/987) | 0 | 26 |
| sequence_03 | 1155 | 1006 | 869 | 75,2% (869/1155) | 86,4% (869/1006) | 12 | 33 |
| sequence_04 | 1422 | 1125 | 1110 | 78,1% (1110/1422) | 98,7% (1110/1125) | 10 | 50 |
| sequence_05 | 1498 | 1301 | 1286 | 85,8% (1286/1498) | 98,8% (1286/1301) | 9 | 41 |
| **Gộp (micro)** | **6816** | **5869** | **5683** | **83,4% (5683/6816)** | **96,8% (5683/5869)** | **49** | **207** |

## Theo sequence (v2)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| sequence_01 | 1662 | 1378 | 1350 | 81,2% (1350/1662) | 98,0% (1350/1378) | 25 | 62 |
| sequence_02 | 1079 | 941 | 931 | 86,3% (931/1079) | 98,9% (931/941) | 11 | 32 |
| sequence_03 | 1155 | 969 | 825 | 71,4% (825/1155) | 85,1% (825/969) | 22 | 34 |
| sequence_04 | 1422 | 1099 | 1071 | 75,3% (1071/1422) | 97,5% (1071/1099) | 20 | 54 |
| sequence_05 | 1498 | 1286 | 1261 | 84,2% (1261/1498) | 98,1% (1261/1286) | 16 | 43 |
| **Gộp (micro)** | **6816** | **5673** | **5438** | **79,8% (5438/6816)** | **95,9% (5438/5673)** | **94** | **225** |

**Điểm đáng chú ý theo từng sequence:**
- Cả 5 sequence đều giảm recall và tăng IDSW ở v2; giảm recall mạnh nhất là `sequence_02` (−5,2 điểm, từ 91,5% xuống 86,3%; IDSW tăng từ 0 lên 11) và `sequence_01` (−4,9 điểm, từ 86,1% xuống 81,2%).
- `sequence_03` có Precision thấp bất thường ở **cả hai bản** (v1: 86,4%, v2: 85,1%, trong khi 4 sequence còn lại đều đạt 97,5%–100,0%) và Recall thấp nhất ở cả hai bản (v1: 75,2%, v2: 71,4%) → dấu hiệu bất thường cục bộ của dữ liệu/nhãn/quy trình tại `sequence_03`, không chỉ riêng mô hình v2.

## Giao thức đã kiểm và kiểm tra độ nhạy

- **Ngưỡng IoU:** BEV IoU ≥ 0,3 (bỏ qua `z` và `h`).
- **Cách khớp:** Tham lam (greedy) theo IoU giảm dần trong từng frame (cặp IoU cao nhất nhận trước; hòa thì theo chỉ số dòng).
- **Có xét class không:** Không (class-agnostic). Khi kiểm tra tỷ lệ trùng class trong số các cặp đã khớp: v1 trùng **5642 / 5683 (99,3%)**, v2 trùng **5357 / 5438 (98,5%)** — nếu bật lọc theo class, chênh lệch recall giữa v1 và v2 sẽ nới rộng thêm (từ 82,8% xuống 78,6%, giảm −4,2 điểm).
- **Cách gộp sequence:** Micro-average (cộng tử số và mẫu số 5 sequence rồi mới chia). Nếu tính trung bình đơn giản (macro-average) theo 5 sequence thì recall v1 là 83,3% và v2 là 79,7% (chênh 0,1 điểm so với micro-average).
- **Kiểm tra độ nhạy theo ngưỡng IoU và cách đếm IDSW:**

| Biến thể giao thức | Recall v1 (TP/GT) | Recall v2 (TP/GT) | Chênh v1→v2 | Prec v1 | Prec v2 | IDSW v1 | IDSW v2 | Frag v1 | Frag v2 |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Mặc định (`IoU ≥ 0,3`) | 83,4% (5683/6816) | 79,8% (5438/6816) | −3,6 điểm | 96,8% | 95,9% | 49 | 94 | 207 | 225 |
| Nới lỏng (`IoU ≥ 0,1`) | 83,7% (5704/6816) | 80,1% (5459/6816) | −3,6 điểm | 97,2% | 96,2% | 51 | 96 | 204 | 222 |
| Siết chặt (`IoU ≥ 0,5`) | 82,1% (5598/6816) | 78,6% (5359/6816) | −3,5 điểm | 95,4% | 94,5% | 48 | 92 | 221 | 233 |
| Chỉ đếm IDSW liên tiếp (`--consecutive-idsw`) | 83,4% (5683/6816) | 79,8% (5438/6816) | −3,6 điểm | 96,8% | 95,9% | 27 | 51 | 207 | 225 |

**Kết luận kiểm tra độ nhạy:**
1. Đổi ngưỡng IoU từ `0,1` → `0,3` → `0,5` hầu như không làm đổi kết luận suy giảm của v2 (recall luôn giảm 3,5–3,6 điểm; IDSW luôn tăng gần gấp đôi). Điều này chứng tỏ suy giảm recall của v2 là **bỏ sót hộp thật sự**, không phải do hộp lệch nhẹ quanh ngưỡng IoU 0,3.
2. Khi hạ IoU xuống `0,1`, riêng `sequence_03` tăng thêm **+17 TP** ở cả v1 (869→886) và v2 (825→842), trong khi các sequence khác tăng 0–3 TP → gợi ý `sequence_03` có một số hộp lệch vị trí/kích thước (IoU nằm trong khoảng `[0,1; 0,3)`).
3. Với `--consecutive-idsw`, IDSW vẫn tăng gần gấp đôi từ **27 → 51** (+24 lần, +88,9%); đồng thời IDSW không liên tiếp (sau khoảng bỏ sót/đứt) cũng tăng từ **22 → 43** (+21 lần, +95,5%). Như vậy v2 suy giảm cả độ ổn định tracking liên tiếp lẫn khả năng nối lại ID.
