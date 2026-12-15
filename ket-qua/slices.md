# Cắt lát và phân tích theo thời gian — Nhóm SongDai (SONGDAI)

Người thực hiện: Hoàng Sỹ Khiêm (P1 – Trưởng đánh giá)

Mỗi ô recall ghi cả tỉ lệ và tử số / mẫu số (`a/b`), tính trên cùng tập lọc hộp nhãn cho v1 và v2 (`lab_match >= 0`, BEV IoU ≥ 0,3). Không có lát nào trong bảng dưới đây có mẫu số dưới 30.

## 1. Bảng cắt lát recall (v1 vs v2)

| Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Chênh lệch (v2 − v1) | Nhận xét |
| --- | --- | ---: | ---: | ---: | --- |
| Khoảng cách 0–10 m | khoảng cách BEV từ tâm hộp nhãn tới xe ego (`support.csv`) | 92,3% (492/533) | 91,2% (486/533) | −1,1 đpt | Giảm nhẹ ở cự ly rất gần |
| Khoảng cách 10–20 m | 10 m ≤ dist < 20 m | 89,2% (1044/1171) | 80,8% (946/1171) | **−8,4 đpt** | **Suy giảm mạnh ở vùng gần** (−98 TP) |
| Khoảng cách 20–35 m | 20 m ≤ dist < 35 m | 84,8% (1699/2003) | 78,3% (1569/2003) | **−6,5 đpt** | **Suy giảm mạnh ở vùng trung bình** (−130 TP) |
| Khoảng cách 35–50 m | 35 m ≤ dist < 50 m | 82,5% (1363/1653) | 81,9% (1354/1653) | −0,5 đpt | Gần như không đổi |
| Khoảng cách ≥ 50 m | dist ≥ 50 m | 74,5% (1085/1456) | 74,4% (1083/1456) | −0,1 đpt | Thấp ở cả hai bản do xa/thưa điểm, không do v2 |
| Class 1 | `cls == 1` | 82,8% (3808/4597) | 82,4% (3787/4597) | −0,5 đpt | Ổn định (−21 TP) |
| Class 2 | `cls == 2` | 91,0% (202/222) | 91,0% (202/222) | 0,0 đpt | Không đổi |
| Class 3 | `cls == 3` | 80,6% (125/155) | 80,6% (125/155) | 0,0 đpt | Recall không đổi nhưng có lỗi co kích thước ở v2 (xem T4) |
| Class 4 | `cls == 4` | 83,9% (1107/1320) | 82,8% (1093/1320) | −1,1 đpt | Giảm nhẹ (−14 TP) |
| **Class 5** | `cls == 5` | **84,5% (441/522)** | **44,3% (231/522)** | **−40,2 đpt** | **Suy giảm nghiêm trọng nhất (−210 TP = 85,7% tổng TP mất)** |
| 0 điểm LiDAR | `n_points == 0` (`src=label`) | 7,1% (46/649) | 6,9% (45/649) | −0,2 đpt | Rất thấp ở cả 2 bản (bị che hoàn toàn hoặc hộp nhãn rỗng) |
| < 8 điểm LiDAR trong hộp | `n_points < 8` (`src=label`) | 8,2% (73/888) | 8,0% (71/888) | −0,2 đpt | Rất thấp ở cả 2 bản (SNS/LBL), không phải suy giảm của v2 |
| 8–19 điểm LiDAR | `8 <= n_points < 20` | 93,8% (1010/1077) | 91,5% (985/1077) | −2,3 đpt | Giảm vừa |
| 20–49 điểm LiDAR | `20 <= n_points < 50` | 91,5% (1353/1479) | 85,3% (1262/1479) | **−6,2 đpt** | Suy giảm rõ dù đủ điểm LiDAR (−91 TP) |
| ≥ 50 điểm LiDAR | `n_points >= 50` | 96,3% (3247/3372) | 92,5% (3120/3372) | −3,8 đpt | Mất tới 127 TP trên các vật thể rất rõ nét (≥ 50 điểm) |
| Gần khoảng đứt dữ liệu (±2 frame) | `|frame - gap| <= 2` theo `ego.json` | 88,5% (1127/1274) | 84,8% (1080/1274) | −3,7 đpt | Mức giảm tương đương ngoài khoảng đứt (−3,6 đpt) |
| Ngoài khoảng đứt dữ liệu (>2 frame) | `|frame - gap| > 2` | 82,2% (4556/5542) | 78,6% (4358/5542) | −3,6 đpt | Không có bằng chứng recall v2 tụt riêng quanh khoảng đứt |

## 2. Phân tích theo vị trí thời gian trong sequence và khoảng đứt dữ liệu

Các khoảng đứt `ego.json` (`T[k] = None`) theo từng sequence:
- `sequence_01`: không có (`[]`)
- `sequence_02`: frame `[28, 49, 52]`
- `sequence_03`: frame `[5, 21]`
- `sequence_04`: frame `[4, 7]`
- `sequence_05`: frame `[3, 20, 26, 29, 36]`

| Khung thời gian | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Chênh lệch | Nhận xét |
| --- | --- | ---: | ---: | ---: | --- |
| Đầu sequence | Frame 0–19 | 88,0% (2427/2758) | 83,8% (2310/2758) | −4,2 đpt | Giảm mạnh nhất ở 2/3 đầu sequence |
| Giữa sequence | Frame 20–39 | 83,2% (1808/2174) | 79,2% (1722/2174) | −4,0 đpt | Giảm mạnh tương đương đầu sequence |
| Cuối sequence | Frame 40–59 | 76,9% (1448/1884) | 74,6% (1406/1884) | −2,2 đpt | Recall thấp hơn ở cả hai bản (nhiều vật ở xa/thưa điểm) |

Kiểm tra riêng **IDSW quanh khoảng đứt (±2 frame)**:
- **v1:** 7/49 (14,3%) nằm trong ±2 frame quanh khoảng đứt; 42/49 nằm ngoài khoảng đứt.
- **v2:** 10/94 (10,6%) nằm trong ±2 frame quanh khoảng đứt; **84/94 (89,4%)** nằm ngoài khoảng đứt.
- Trong **+45 IDSW tăng thêm** từ v1 sang v2, chỉ có **3 ca** xảy ra quanh khoảng đứt và tới **42 ca** xảy ra ngoài khoảng đứt.

## Lát nào suy giảm nhiều nhất từ v1 sang v2? (Lát làm thay đổi kết luận)

- **Class 5** suy giảm mạnh nhất: từ **84,5% (441/522)** xuống **44,3% (231/522)**, tức giảm **−40,2 đpt (−210 TP)**.
- Riêng Class 5 chiếm **210/245 (85,7%)** tổng số hộp nhãn bị v2 bỏ sót thêm trên toàn bộ 5 sequence, dù Class 5 chỉ chiếm **7,7% (522/6816)** tổng số nhãn.
- **Thay đổi kết luận:** Nhìn recall gộp (−3,6 đpt), đội mô hình cho rằng v2 chỉ "giảm nhẹ recall". Nhưng khi cắt lát, v2 thực chất bị **sụp đổ recall trên Class 5** và bỏ sót chủ yếu ở cự ly gần–trung bình (**10–35 m**, mất 228 TP) trên các hộp **có đủ điểm LiDAR (≥ 20 điểm, mất 218 TP)**. Đây là dấu hiệu rõ của lỗi mô hình (**MDL**), bác bỏ đề xuất phát hành v2.

## Lát nào có recall thấp ở cả hai bản (khả năng không phải do mô hình)?

- **`< 8` điểm LiDAR trong hộp:** v1 chỉ đạt **8,2% (73/888)** và v2 đạt **8,0% (71/888)** (chênh lệch chỉ −0,2 đpt). Riêng lát **`0` điểm LiDAR** còn thấp hơn: **7,1% (46/649)** ở v1 và **6,9% (45/649)** ở v2.
- **Khoảng cách ≥ 50 m:** v1 đạt **74,5% (1085/1456)** và v2 đạt **74,4% (1083/1456)** (chênh −0,1 đpt).
- Các lát này phản ánh giới hạn cảm biến / bị che khuất (**SNS**) hoặc hộp nhãn suy diễn không có điểm LiDAR (**LBL**), không phải lỗi suy giảm của bản v2.
