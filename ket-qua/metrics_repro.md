# Tái lập số liệu — Nhóm SongDai (SONGDAI)

Người thực hiện: Hoàng Sỹ Khiêm (P1 – Trưởng đánh giá)

Lệnh đã chạy (dán nguyên văn):

```sh
python -m evalkit --metrics all --v1
python -m evalkit --metrics all
python -m evalkit --metrics all --iou 0.5
python -m evalkit --metrics all --consecutive-idsw
```

## Gộp 5 sequence

| Chỉ số | Bản | Đội mô hình công bố | Nhóm đo | Chênh lệch | Tử số / mẫu số | Giải thích chênh lệch |
| --- | --- | --- | --- | --- | --- | --- |
| Recall | v1 | 83,4% | 83,4% | 0,0 đpt | 5683 / 6816 | Khớp hoàn toàn với giao thức công bố |
| Recall | v2 | 79,8% | 79,8% | 0,0 đpt | 5438 / 6816 | Khớp hoàn toàn (−245 TP so với v1, −3,6 đpt) |
| Precision | v1 | 96,8% | 96,8% | 0,0 đpt | 5683 / 5869 | Khớp hoàn toàn |
| Precision | v2 | 95,9% | 95,9% | 0,0 đpt | 5438 / 5673 | Khớp hoàn toàn (−1,0 đpt so với v1) |
| IDSW | v1 | 49 | 49 | 0 | 49 sự kiện (không yêu cầu liền frame) | Khớp hoàn toàn |
| IDSW | v2 | 94 | 94 | 0 | 94 sự kiện (không yêu cầu liền frame) | Khớp hoàn toàn (tăng +45 sự kiện, gần gấp đôi v1) |
| Frag | v1 | 207 | 207 | 0 | 207 đoạn đứt ghép trên toàn bộ track nhãn | Khớp hoàn toàn |
| Frag | v2 | 225 | 225 | 0 | 225 đoạn đứt ghép trên toàn bộ track nhãn | Khớp hoàn toàn (+18 so với v1) |

Recall = TP / số hộp nhãn. Precision = TP / số hộp dự đoán. IDSW và Frag là số đếm sự kiện trên toàn bộ các track nhãn gộp qua 5 sequence.

## Theo sequence (v1)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| sequence_01 | 1662 | 1450 | 1431 | 86,1% | 98,7% | 18 | 57 |
| sequence_02 | 1079 | 987 | 987 | 91,5% | 100,0% | 0 | 26 |
| sequence_03 | 1155 | 1006 | 869 | 75,2% | 86,4% | 12 | 33 |
| sequence_04 | 1422 | 1125 | 1110 | 78,1% | 98,7% | 10 | 50 |
| sequence_05 | 1498 | 1301 | 1286 | 85,8% | 98,8% | 9 | 41 |
| **Gộp** | **6816** | **5869** | **5683** | **83,4%** | **96,8%** | **49** | **207** |

## Theo sequence (v2)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| sequence_01 | 1662 | 1378 | 1350 | 81,2% | 98,0% | 25 | 62 |
| sequence_02 | 1079 | 941 | 931 | 86,3% | 98,9% | 11 | 32 |
| sequence_03 | 1155 | 969 | 825 | 71,4% | 85,1% | 22 | 34 |
| sequence_04 | 1422 | 1099 | 1071 | 75,3% | 97,5% | 20 | 54 |
| sequence_05 | 1498 | 1286 | 1261 | 84,2% | 98,1% | 16 | 43 |
| **Gộp** | **6816** | **5673** | **5438** | **79,8%** | **95,9%** | **94** | **225** |

## Giao thức đã kiểm

- **Ngưỡng IoU:** BEV IoU ≥ 0,3 (mặc định).
- **Cách khớp:** Tham lam (greedy) theo IoU giảm dần trong từng frame.
- **Có xét class không:** Không (`class_agnostic = true`). Điều này có nghĩa các cặp khớp lệch class vẫn được tính là TP trong recall/precision tổng.
- **Cách gộp sequence:** Cộng tổng tử số và mẫu số của cả 5 sequence rồi mới chia (micro-average).
- **Kiểm tra độ nhạy giao thức (v2):**
  - **Đổi `--iou 0.5`:** Recall v2 giảm từ **79,8% (5438/6816)** xuống **78,6% (5359/6816)** (−79 TP), Precision giảm từ **95,9% (5438/5673)** xuống **94,5% (5359/5673)**, IDSW = 92, Frag = 233.
  - **Bật `--consecutive-idsw`:** IDSW v2 giảm mạnh từ **94** xuống **51** (−43 sự kiện). Như vậy **43/94 (45,7%)** lần đổi ID ở v2 xảy ra sau một khoảng trống không khớp (mất phát hiện/bị che rồi xuất hiện lại với ID mới), trong khi **51/94 (54,3%)** là đổi ID ngay trên hai frame liên tiếp.
  - **Kết luận tái lập:** Số liệu công bố của đội mô hình tái lập chính xác 100% dưới giao thức mặc định. Tuy nhiên, cả 5 sequence đều giảm recall và tăng IDSW ở v2 (đặc biệt `sequence_02` tăng IDSW từ 0 lên 11 và giảm −5,2 đpt recall; `sequence_01` giảm −4,9 đpt recall).
