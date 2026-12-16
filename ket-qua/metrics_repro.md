# Tái lập số liệu — Nhóm T012

Đã đo trên gói `student_pack.zip` do người dùng cung cấp; `check_setup.py` báo “Sẵn sàng.”, đủ 5 sequence × 60 frame. Chỉ dùng số tổng hợp trong báo cáo.

## Lệnh đã chạy

```bash
.venv/bin/python -m evalkit --metrics all --v1
.venv/bin/python -m evalkit --metrics all
.venv/bin/python -m evalkit --metrics all --v1 --iou 0.5
.venv/bin/python -m evalkit --metrics all --iou 0.5
.venv/bin/python -m evalkit --metrics all --v1 --consecutive-idsw
.venv/bin/python -m evalkit --metrics all --consecutive-idsw
```

## Giao thức đã đối chiếu

- BEV IoU ≥ 0.3, khớp tham lam theo IoU giảm dần trong từng frame, không xét class và không thêm ngưỡng score.
- Gộp bằng cộng TP, tổng hộp nhãn và tổng hộp dự đoán rồi mới chia; không lấy trung bình recall của các sequence.
- Recall = TP / tổng hộp nhãn; precision = TP / tổng hộp dự đoán.
- IDSW: đổi pred ID giữa hai lần khớp của cùng track nhãn, kể cả khi có frame bỏ sót ở giữa. Frag: số đoạn dòng nhãn khớp liên tiếp trừ một, cộng trên các track có khớp.
- Giao thức trùng `student_pack/model_report.json`; các đếm TP, hộp nhãn, hộp dự đoán, IDSW, Frag khớp chính xác. Tỉ lệ công bố làm tròn 4 chữ số sau dấu phẩy ở dạng 0–1.

## Gộp 5 sequence

| Chỉ số | Bản | Công bố trong gói | Nhóm đo | Chênh lệch đo − công bố | Tử số / mẫu số hoặc cách đếm |
| --- | --- | --- | --- | --- | --- |
| Recall | v1 | 83,3800% | 83,3773% | -0,0027 điểm % | 5683/6816 |
| Precision | v1 | 96,8300% | 96,8308% | +0,0008 điểm % | 5683/5869 |
| IDSW | v1 | 49 | 49 | +0 | 49 sự kiện; không có mẫu số |
| Frag | v1 | 207 | 207 | +0 | 207 sự kiện; không có mẫu số |
| Recall | v2 | 79,7800% | 79,7829% | +0,0029 điểm % | 5438/6816 |
| Precision | v2 | 95,8600% | 95,8576% | -0,0024 điểm % | 5438/5673 |
| IDSW | v2 | 94 | 94 | +0 | 94 sự kiện; không có mẫu số |
| Frag | v2 | 225 | 225 | +0 | 225 sự kiện; không có mẫu số |

Sai số các tỉ lệ dưới 0,005 điểm phần trăm, phù hợp việc làm tròn trong gói. Khi hiển thị một chữ số thập phân, recall là 83,4% → 79,8% và precision là 96,8% → 95,9%. Không có chênh lệch đếm chưa giải thích được.

Recall giảm 3,5945 điểm phần trăm; TP giảm 245, IDSW tăng 45, Frag tăng 18. Các TP là lượt hộp nhãn theo frame, không phải số vật thể duy nhất.

## Theo sequence (v1)

| Sequence | Hộp nhãn | Hộp dự đoán | TP | Recall (a/b) | Precision (a/b) | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 1450 | 1431 | 86,10% (1431/1662) | 98,69% (1431/1450) | 18 | 57 |
| sequence_02 | 1079 | 987 | 987 | 91,47% (987/1079) | 100,00% (987/987) | 0 | 26 |
| sequence_03 | 1155 | 1006 | 869 | 75,24% (869/1155) | 86,38% (869/1006) | 12 | 33 |
| sequence_04 | 1422 | 1125 | 1110 | 78,06% (1110/1422) | 98,67% (1110/1125) | 10 | 50 |
| sequence_05 | 1498 | 1301 | 1286 | 85,85% (1286/1498) | 98,85% (1286/1301) | 9 | 41 |

## Theo sequence (v2)

| Sequence | Hộp nhãn | Hộp dự đoán | TP | Recall (a/b) | Precision (a/b) | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 1378 | 1350 | 81,23% (1350/1662) | 97,97% (1350/1378) | 25 | 62 |
| sequence_02 | 1079 | 941 | 931 | 86,28% (931/1079) | 98,94% (931/941) | 11 | 32 |
| sequence_03 | 1155 | 969 | 825 | 71,43% (825/1155) | 85,14% (825/969) | 22 | 34 |
| sequence_04 | 1422 | 1099 | 1071 | 75,32% (1071/1422) | 97,45% (1071/1099) | 20 | 54 |
| sequence_05 | 1498 | 1286 | 1261 | 84,18% (1261/1498) | 98,06% (1261/1286) | 16 | 43 |

## Kiểm độ nhạy: mỗi lần chỉ đổi một yếu tố

| Cấu hình | Bản | Recall (a/b) | Precision (a/b) | IDSW | Frag |
| --- | --- | --- | --- | --- | --- |
| IoU 0.3, IDSW qua lần khớp trước | v1 | 83,38% (5683/6816) | 96,83% (5683/5869) | 49 | 207 |
| IoU 0.3, IDSW qua lần khớp trước | v2 | 79,78% (5438/6816) | 95,86% (5438/5673) | 94 | 225 |
| IoU 0.5, cùng cách đếm IDSW | v1 | 82,13% (5598/6816) | 95,38% (5598/5869) | 48 | 221 |
| IoU 0.5, cùng cách đếm IDSW | v2 | 78,62% (5359/6816) | 94,47% (5359/5673) | 92 | 233 |
| IoU 0.3, IDSW chỉ frame liền kề | v1 | 83,38% (5683/6816) | 96,83% (5683/5869) | 27 | 207 |
| IoU 0.3, IDSW chỉ frame liền kề | v2 | 79,78% (5438/6816) | 95,86% (5438/5673) | 51 | 225 |

IoU 0.5 vẫn cho recall v2 thấp hơn v1 (5598/6816 → 5359/6816). Chỉ đếm IDSW ở hai frame liền kề làm số đếm đổi từ 49 → 94 thành 27 → 51, nhưng vẫn tăng. Đây là kiểm độ nhạy; cấu hình chính vẫn giữ IoU 0.3 và cách đếm công bố.

## Kiểm chứng

- `.venv/bin/python -m pytest -q tests`: 9 passed; gồm kiểm tái lập số công bố và tính ổn định của mẫu khi có gói dữ liệu.
- Phân tích tổng hợp bổ sung chạy bằng `.venv/bin/python local/measure_day28.py`; helper và JSON trung gian giữ trong `local/`, không đưa dữ liệu từng hộp vào báo cáo.
- Các bảng số liệu đã sẵn trong repo để dùng cho báo cáo nhóm; việc người phụ trách nhận bàn giao ngoài repo chưa được xác nhận.


## P1 kiểm độc lập tác động bản sửa P3

Áp lần lượt 30 thao tác trong `fixes.csv` vào bản sao nhãn trong RAM, rồi khớp lại cùng dự đoán/giao thức IoU 0.3. Không thay dữ liệu đầu vào. ID split theo số dòng toàn file; kiểm những dòng sau trên ID đã sửa. Đây là kiểm tác động của đề xuất P3, không phải điểm chất lượng nhãn coach.

| Chỉ số | Nhãn ban đầu v1 / v2 | Sau thử sửa P3 v1 / v2 |
| --- | --- | --- |
| Tổng hộp nhãn | 6816 / 6816 | 6771 / 6771 |
| TP | 5683 / 5438 | 5683 / 5438 |
| Recall | 83,38% (5683/6816) / 79,78% (5438/6816) | 83,93% (5683/6771) / 80,31% (5438/6771) |
| IDSW | 49 / 94 | 44 / 89 |
| Frag | 207 / 225 | 207 / 225 |

Kết quả khớp số tổng hợp trong báo cáo P3. Recall tăng do mẫu số giảm 45 lượt nhãn trong khi TP giữ nguyên; không coi đây là mô hình được cải thiện hoặc bằng chứng nhãn đã đúng. Hai bản vẫn chênh 245 TP; phần kết luận chính và các lát ở trên giữ nhãn gốc làm mốc. Chạy lại bằng `.venv/bin/python -B local/audit_quang.py`; helper và kết quả chi tiết `local/audit_quang.json` không commit.
