# Tái lập số liệu — Nhóm 01 · N01

Lệnh đã chạy:

```text
.\local\python\python.exe -X utf8 scripts/quang_reports.py --overwrite
```

Đối chiếu bằng evalkit:

```powershell
.\local\python\python.exe -X utf8 -m evalkit --metrics all --v1
.\local\python\python.exe -X utf8 -m evalkit --metrics all
```

Kết quả theo sequence và gộp 5 sequence khớp với evalkit.

## Gộp 5 sequence

| Chỉ số | Bản | Công bố | Nhóm đo | Chênh lệch đo − công bố |
| --- | --- | --- | --- | --- |
| Recall | v1 | 83.38% | 83.38% (5683/6816) | -0.0027 đpt |
| Recall | v2 | 79.78% | 79.78% (5438/6816) | +0.0029 đpt |
| Precision | v1 | 96.83% | 96.83% (5683/5869) | +0.0008 đpt |
| Precision | v2 | 95.86% | 95.86% (5438/5673) | -0.0024 đpt |
| IDSW | v1 | 49 | 49 | +0 sự kiện |
| IDSW | v2 | 94 | 94 | +0 sự kiện |
| Frag | v1 | 207 | 207 | +0 sự kiện |
| Frag | v2 | 225 | 225 | +0 sự kiện |

## Theo sequence (v1)

| Sequence | GT | Pred | TP | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 1450 | 1431 | 86.10% (1431/1662) | 98.69% (1431/1450) | 18 | 57 |
| sequence_02 | 1079 | 987 | 987 | 91.47% (987/1079) | 100.00% (987/987) | 0 | 26 |
| sequence_03 | 1155 | 1006 | 869 | 75.24% (869/1155) | 86.38% (869/1006) | 12 | 33 |
| sequence_04 | 1422 | 1125 | 1110 | 78.06% (1110/1422) | 98.67% (1110/1125) | 10 | 50 |
| sequence_05 | 1498 | 1301 | 1286 | 85.85% (1286/1498) | 98.85% (1286/1301) | 9 | 41 |

## Theo sequence (v2)

| Sequence | GT | Pred | TP | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 1378 | 1350 | 81.23% (1350/1662) | 97.97% (1350/1378) | 25 | 62 |
| sequence_02 | 1079 | 941 | 931 | 86.28% (931/1079) | 98.94% (931/941) | 11 | 32 |
| sequence_03 | 1155 | 969 | 825 | 71.43% (825/1155) | 85.14% (825/969) | 22 | 34 |
| sequence_04 | 1422 | 1099 | 1071 | 75.32% (1071/1422) | 97.45% (1071/1099) | 20 | 54 |
| sequence_05 | 1498 | 1286 | 1261 | 84.18% (1261/1498) | 98.06% (1261/1286) | 16 | 43 |

## Giao thức và kiểm độ nhạy

- BEV IoU ≥0,3; khớp tham lam theo IoU, không xét class, không thêm ngưỡng score.
- Gộp bằng tổng TP / tổng GT hoặc tổng Pred; không trung bình tỉ lệ sequence.
- IDSW: pred ID thay đổi giữa hai lần khớp của cùng track nhãn, kể cả qua frame bị bỏ sót.
- Frag: tổng số đoạn dòng nhãn liên tiếp được khớp trừ 1, trên mỗi track từng được khớp.
- Mỗi phép thử dưới đây chỉ thay một yếu tố so với mặc định.

| Bản | Giao thức | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- |
| v1 | IoU 0,3 mặc định | 83.38% (5683/6816) | 96.83% (5683/5869) | 49 | 207 |
| v1 | IoU 0,5 | 82.13% (5598/6816) | 95.38% (5598/5869) | 48 | 221 |
| v1 | IoU 0,3; IDSW chỉ frame liền kề | 83.38% (5683/6816) | 96.83% (5683/5869) | 27 | 207 |
| v2 | IoU 0,3 mặc định | 79.78% (5438/6816) | 95.86% (5438/5673) | 94 | 225 |
| v2 | IoU 0,5 | 78.62% (5359/6816) | 94.47% (5359/5673) | 92 | 233 |
| v2 | IoU 0,3; IDSW chỉ frame liền kề | 79.78% (5438/6816) | 95.86% (5438/5673) | 51 | 225 |

## Kết luận tái lập

Recall và precision khớp công bố trong sai số làm tròn 0,005 điểm phần trăm; IDSW và Frag khớp chính xác. Chênh lệch nhỏ ở bảng đầu là do độ chính xác số công bố.
Recall v2−v1 = -3.59 đpt; TP thay đổi -245 trên cùng 6816 hộp nhãn; IDSW thay đổi +45, Frag thay đổi +18.
Đổi IoU hoặc định nghĩa IDSW làm thay đổi số đo, do đó phải ghi giao thức khi so các bản. Mức giảm recall chưa tự xác định nguyên nhân gốc.
