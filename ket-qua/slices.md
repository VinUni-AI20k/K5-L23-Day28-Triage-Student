# Cắt lát và phân tích theo thời gian — Nhóm 01 · N01

Lệnh đã chạy:

```text
.\local\python\python.exe -X utf8 scripts/quang_reports.py --overwrite
```

Khoảng cách = hypot(x,y) của tâm nhãn; điểm LiDAR ghép src=label theo frame và track ID. Thiếu support được tách riêng, không coi là 0 điểm. Đầu/giữa/cuối chia theo chỉ số frame thành ba phần. Gần khoảng đứt khi |frame − g| ≤2 với g>0 và ego.T[g]=null; frame 0 không phải khoảng đứt.

Các nhóm lát có thể chồng lấp; không cộng mẫu số giữa khoảng cách, class, số điểm và thời gian.

| Lát | Recall v1 | Recall v2 | Δ v2−v1 (đpt) | Lưu ý |
| --- | --- | --- | --- | --- |
| Tất cả | 83.38% (5683/6816) | 79.78% (5438/6816) | -3.59 |  |
| Khoảng cách [0,10) m | 92.31% (492/533) | 91.18% (486/533) | -1.13 |  |
| Khoảng cách [10,30) m | 86.89% (2121/2441) | 79.89% (1950/2441) | -7.01 |  |
| Khoảng cách ≥30 m | 79.91% (3070/3842) | 78.14% (3002/3842) | -1.77 |  |
| Class 1 | 82.84% (3808/4597) | 82.38% (3787/4597) | -0.46 |  |
| Class 2 | 90.99% (202/222) | 90.99% (202/222) | +0.00 |  |
| Class 3 | 80.65% (125/155) | 80.65% (125/155) | +0.00 |  |
| Class 4 | 83.86% (1107/1320) | 82.80% (1093/1320) | -1.06 |  |
| Class 5 | 84.48% (441/522) | 44.25% (231/522) | -40.23 |  |
| LiDAR <8 điểm | 8.22% (73/888) | 8.00% (71/888) | -0.23 |  |
| LiDAR ≥8 điểm | 94.64% (5610/5928) | 90.54% (5367/5928) | -4.10 |  |
| Thiếu support nhãn | N/A (0/0; không có mẫu) | N/A (0/0; không có mẫu) | N/A | Ít mẫu (<30) |
| Đầu sequence | 88.00% (2427/2758) | 83.76% (2310/2758) | -4.24 |  |
| Giữa sequence | 83.16% (1808/2174) | 79.21% (1722/2174) | -3.96 |  |
| Cuối sequence | 76.86% (1448/1884) | 74.63% (1406/1884) | -2.23 |  |
| Gần khoảng đứt ±2 frame | 88.46% (1127/1274) | 84.77% (1080/1274) | -3.69 |  |
| Xa khoảng đứt | 82.21% (4556/5542) | 78.64% (4358/5542) | -3.57 |  |

## Kết quả cắt lát

Recall gộp giảm **3,59 điểm phần trăm**. Class 5 giảm mạnh nhất, từ **441/522 = 84,48%** xuống **231/522 = 44,25%**, tương ứng **40,23 điểm phần trăm**. Dải khoảng cách 10–30 m giảm **7,01 điểm phần trăm**.

Lát <8 điểm LiDAR có recall thấp ở cả hai bản (73/888 → 71/888), chỉ mất thêm 2 TP. Lát ≥8 điểm giảm 5610/5928 → 5367/5928, mất 243 TP. Vì vậy, mức giảm recall không chỉ nằm ở các hộp ít điểm.

## Lỗi theo thời gian và gần khoảng đứt

- Phần đầu sequence giảm **88,00% → 83,76%** (2427/2758 → 2310/2758), tức **4,24 điểm phần trăm**, lớn nhất trong ba phần thời gian.
- Phần giữa giảm **83,16% → 79,21%** (1808/2174 → 1722/2174), tức **3,96 điểm phần trăm**.
- Phần cuối có recall thấp nhất: **76,86% → 74,63%** (1448/1884 → 1406/1884), giảm **2,23 điểm phần trăm**.
- Trong cửa sổ ±2 frame quanh khoảng đứt, recall giảm **88,46% → 84,77%** (1127/1274 → 1080/1274), tức **3,69 điểm phần trăm**.
- Ngoài cửa sổ khoảng đứt, recall giảm **82,21% → 78,64%** (4556/5542 → 4358/5542), tức **3,57 điểm phần trăm**.
- Hai mức giảm gần/xa khoảng đứt gần nhau; thống kê gộp chưa chứng minh khoảng đứt là nguyên nhân của toàn bộ mức suy giảm.
- Tại sequence_03, frame 22 gần khoảng đứt, cả v1 và v2 đều bỏ sót **33/35 hộp**, thuộc **33 track**. Đây là hiện tượng lỗi đồng thời có ở cả hai phiên bản.

## Theo thời gian của từng sequence

Số frame hiển thị là chỉ số bắt đầu từ 0. GT và FN là số hộp; lỗi đồng thời đếm track nhãn khác nhau có FN. Mỗi phiên bản chọn frame có FN cao nhất, hòa thì chọn frame sớm nhất. Đây chỉ là lỗi miss, không bao gồm id/cls/yaw/size/fp.

| Sequence | Bản | Phần | Recall |
| --- | --- | --- | --- |
| sequence_01 | v1 | Đầu sequence | 91.78% (458/499) |
| sequence_01 | v1 | Giữa sequence | 92.42% (427/462) |
| sequence_01 | v1 | Cuối sequence | 77.89% (546/701) |
| sequence_01 | v1 | Gần khoảng đứt ±2 frame | N/A (0/0; không có mẫu) |
| sequence_01 | v1 | Xa khoảng đứt | 86.10% (1431/1662) |
| sequence_02 | v1 | Đầu sequence | 90.83% (505/556) |
| sequence_02 | v1 | Giữa sequence | 92.57% (299/323) |
| sequence_02 | v1 | Cuối sequence | 91.50% (183/200) |
| sequence_02 | v1 | Gần khoảng đứt ±2 frame | 93.38% (141/151) |
| sequence_02 | v1 | Xa khoảng đứt | 91.16% (846/928) |
| sequence_03 | v1 | Đầu sequence | 93.47% (458/490) |
| sequence_03 | v1 | Giữa sequence | 59.34% (181/305) |
| sequence_03 | v1 | Cuối sequence | 63.89% (230/360) |
| sequence_03 | v1 | Gần khoảng đứt ±2 frame | 77.60% (239/308) |
| sequence_03 | v1 | Xa khoảng đứt | 74.38% (630/847) |
| sequence_04 | v1 | Đầu sequence | 74.12% (401/541) |
| sequence_04 | v1 | Giữa sequence | 74.74% (426/570) |
| sequence_04 | v1 | Cuối sequence | 91.00% (283/311) |
| sequence_04 | v1 | Gần khoảng đứt ±2 frame | 89.71% (183/204) |
| sequence_04 | v1 | Xa khoảng đứt | 76.11% (927/1218) |
| sequence_05 | v1 | Đầu sequence | 90.03% (605/672) |
| sequence_05 | v1 | Giữa sequence | 92.41% (475/514) |
| sequence_05 | v1 | Cuối sequence | 66.03% (206/312) |
| sequence_05 | v1 | Gần khoảng đứt ±2 frame | 92.31% (564/611) |
| sequence_05 | v1 | Xa khoảng đứt | 81.40% (722/887) |
| sequence_01 | v2 | Đầu sequence | 87.17% (435/499) |
| sequence_01 | v2 | Giữa sequence | 85.71% (396/462) |
| sequence_01 | v2 | Cuối sequence | 74.04% (519/701) |
| sequence_01 | v2 | Gần khoảng đứt ±2 frame | N/A (0/0; không có mẫu) |
| sequence_01 | v2 | Xa khoảng đứt | 81.23% (1350/1662) |
| sequence_02 | v2 | Đầu sequence | 84.89% (472/556) |
| sequence_02 | v2 | Giữa sequence | 88.24% (285/323) |
| sequence_02 | v2 | Cuối sequence | 87.00% (174/200) |
| sequence_02 | v2 | Gần khoảng đứt ±2 frame | 90.73% (137/151) |
| sequence_02 | v2 | Xa khoảng đứt | 85.56% (794/928) |
| sequence_03 | v2 | Đầu sequence | 87.96% (431/490) |
| sequence_03 | v2 | Giữa sequence | 54.43% (166/305) |
| sequence_03 | v2 | Cuối sequence | 63.33% (228/360) |
| sequence_03 | v2 | Gần khoảng đứt ±2 frame | 71.43% (220/308) |
| sequence_03 | v2 | Xa khoảng đứt | 71.43% (605/847) |
| sequence_04 | v2 | Đầu sequence | 70.06% (379/541) |
| sequence_04 | v2 | Giữa sequence | 72.28% (412/570) |
| sequence_04 | v2 | Cuối sequence | 90.03% (280/311) |
| sequence_04 | v2 | Gần khoảng đứt ±2 frame | 83.33% (170/204) |
| sequence_04 | v2 | Xa khoảng đứt | 73.97% (901/1218) |
| sequence_05 | v2 | Đầu sequence | 88.24% (593/672) |
| sequence_05 | v2 | Giữa sequence | 90.08% (463/514) |
| sequence_05 | v2 | Cuối sequence | 65.71% (205/312) |
| sequence_05 | v2 | Gần khoảng đứt ±2 frame | 90.51% (553/611) |
| sequence_05 | v2 | Xa khoảng đứt | 79.82% (708/887) |

| Sequence | Bản | Frame FN cao nhất | FN/GT | Track có FN đồng thời | Gần gap ±2 |
| --- | --- | --- | --- | --- | --- |
| sequence_01 | v1 | 48 | 14/39 | 14 | Không |
| sequence_02 | v1 | 8 | 6/31 | 6 | Không |
| sequence_03 | v1 | 22 | 33/35 | 33 | Có |
| sequence_04 | v1 | 23 | 27/55 | 27 | Không |
| sequence_05 | v1 | 45 | 22/37 | 22 | Không |
| sequence_01 | v2 | 48 | 16/39 | 16 | Không |
| sequence_02 | v2 | 10 | 10/36 | 10 | Không |
| sequence_03 | v2 | 22 | 33/35 | 33 | Có |
| sequence_04 | v2 | 23 | 31/55 | 31 | Không |
| sequence_05 | v2 | 45 | 22/37 | 22 | Không |

## Recall có trọng số theo class

Recall có trọng số = tổng trọng số hộp nhãn đã khớp / tổng trọng số mọi hộp nhãn. Dùng cùng phép khớp và bộ trọng số cho v1/v2.

Bộ cơ sở có trọng số (1,1,1,1,1). Bộ khảo sát (1,1,1,2,2) tăng ảnh hưởng của class 4–5 để đánh giá độ nhạy của kết luận theo lựa chọn trọng số. Bộ khảo sát chưa xác lập mức độ nguy hiểm thực tế của các mã class.

| Bộ trọng số class 1,2,3,4,5 | Bản | TP có trọng số / GT có trọng số | IDSW riêng |
| --- | --- | --- | --- |
| 1,1,1,1,1 | v1 | 83.38% (5683/6816) | 49 |
| 1,1,1,1,1 | v2 | 79.78% (5438/6816) | 94 |
| 1,1,1,2,2 | v1 | 83.52% (7231/8658) | 49 |
| 1,1,1,2,2 | v2 | 78.10% (6762/8658) | 94 |

Với trọng số (1,1,1,2,2), recall giảm **83,52% → 78,10%**, tương ứng **5,42 điểm phần trăm**. Mức giảm lớn hơn recall thường **1,82 điểm phần trăm**; các chênh lệch tính từ phân số chưa làm tròn. IDSW được báo riêng: **49 → 94**.

## Đối chiếu cùng hộp nhãn và frame giữa hai bản

| Lát | Cả hai khớp | Chỉ v1 khớp (v2 mất) | Chỉ v2 khớp (v2 thêm) | Cả hai bỏ sót |
| --- | --- | --- | --- | --- |
| Tất cả | 5438 | 245 | 0 | 1133 |
| Class 5 | 231 | 210 | 0 | 81 |

Class 5 đóng góp 210/245 = 85.71% mức giảm TP ròng; đây là phân rã theo class, chưa phải phân rã theo nguyên nhân gốc.

## Episode so với lượt frame lỗi (toàn bộ v2, không phải mẫu 40)

Lượt frame lỗi đếm theo track và loại lỗi; không phải số frame thời gian duy nhất. Một frame có thể chứa nhiều track và nhiều loại lỗi.

| Loại lỗi | Episode | Lượt frame lỗi |
| --- | --- | --- |
| miss | 724 | 1378 |
| fp | 94 | 235 |
| id | 124 | 143 |
| cls | 18 | 81 |
| yaw | 13 | 47 |
| size | 36 | 149 |

Các bảng mô tả phép đo, chưa gán nguyên nhân gốc. Không quy phần suy giảm recall cho MDL/LBL/SNS/PRC chỉ từ tương quan hoặc tỉ lệ nguyên nhân trong mẫu 40 episode v2.
