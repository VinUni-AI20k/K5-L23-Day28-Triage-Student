# Cắt lát — Nhóm T012

Đã tính trên toàn bộ 6816 lượt hộp nhãn của 5 sequence. v1/v2 dùng đúng cùng tập nhãn; đã so khớp frame, ID, hộp và class trước khi so sánh.

## Cách tính và định nghĩa

- Mỗi ô là recall và a/b: a đếm hộp nhãn trong lát có `lab_match >= 0`, b đếm toàn bộ hộp nhãn trong lát. Gộp tử số/mẫu số qua các sequence.
- Khớp BEV IoU ≥0.3, tham lam, không xét class. Khoảng cách tính từ tâm hộp nhãn. Số điểm lấy `src=label` trong support.csv và ghép theo frame/track_id.
- g là frame ngay sau khoảng đứt theo `seq["gaps"]`; cửa sổ [g−2,g+1] bám cờ near_gap của episode. Đây là phân tích theo frame nhãn; không đếm lặp hộp khi cửa sổ chồng nhau.
- Các chiều khoảng cách/class/số điểm/thời gian chồng lấn; không cộng mẫu số toàn bộ bảng. Mỗi chiều phân hoạch riêng đủ 6816 hộp. Không coi dòng support thiếu là 0 điểm.
- Mẫu số 0 được ghi không có mẫu; mẫu số 1–29 phải ghi ít mẫu. Các lát có mẫu trong bảng chính đều có ít nhất 30 hộp; không có dòng support bị thiếu.

## Recall theo lát

| Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Δ v2−v1 (điểm %) | Mất / có thêm lượt khớp |
| --- | --- | --- | --- | --- | --- |
| Khoảng cách <10 m | 0 ≤ hypot(x,y) < 10 m | 92,31% (492/533) | 91,18% (486/533) | -1,13 | 6 / 0 |
| Khoảng cách 10–<30 m | 10 ≤ hypot(x,y) < 30 m | 86,89% (2121/2441) | 79,89% (1950/2441) | -7,01 | 171 / 0 |
| Khoảng cách ≥30 m | hypot(x,y) ≥ 30 m | 79,91% (3070/3842) | 78,14% (3002/3842) | -1,77 | 68 / 0 |
| Class 1 | cls nhãn = 1 | 82,84% (3808/4597) | 82,38% (3787/4597) | -0,46 | 21 / 0 |
| Class 2 | cls nhãn = 2 | 90,99% (202/222) | 90,99% (202/222) | +0,00 | 0 / 0 |
| Class 3 | cls nhãn = 3 | 80,65% (125/155) | 80,65% (125/155) | +0,00 | 0 / 0 |
| Class 4 | cls nhãn = 4 | 83,86% (1107/1320) | 82,80% (1093/1320) | -1,06 | 14 / 0 |
| Class 5 | cls nhãn = 5 | 84,48% (441/522) | 44,25% (231/522) | -40,23 | 210 / 0 |
| 0–7 điểm LiDAR | 0 ≤ n_points < 8, src=label | 8,22% (73/888) | 8,00% (71/888) | -0,23 | 2 / 0 |
| 8–19 điểm LiDAR | 8 ≤ n_points < 20, src=label | 93,78% (1010/1077) | 91,46% (985/1077) | -2,32 | 25 / 0 |
| ≥20 điểm LiDAR | n_points ≥ 20, src=label | 94,83% (4600/4851) | 90,33% (4382/4851) | -4,49 | 218 / 0 |
| Thiếu dòng support | Không có khóa (label, frame, track_id) | Không có mẫu (0/0) | Không có mẫu (0/0) | — | 0 / 0 |
| Đầu sequence | frame 0–19 | 88,00% (2427/2758) | 83,76% (2310/2758) | -4,24 | 117 / 0 |
| Giữa sequence | frame 20–39 | 83,16% (1808/2174) | 79,21% (1722/2174) | -3,96 | 86 / 0 |
| Cuối sequence | frame 40–59 | 76,86% (1448/1884) | 74,63% (1406/1884) | -2,23 | 42 / 0 |
| Gần khoảng đứt | f thuộc [g−2,g+1], giới hạn trong 0–59 | 89,88% (968/1077) | 85,70% (923/1077) | -4,18 | 45 / 0 |
| Ngoài cửa sổ khoảng đứt | Mọi frame còn lại; seq01 không có khoảng đứt | 82,16% (4715/5739) | 78,67% (4515/5739) | -3,48 | 200 / 0 |
| Gần xe, đủ điểm, ngoài cửa sổ đứt | Khoảng cách <10 m, ≥20 điểm, ngoài [g−2,g+1] | 97,20% (417/429) | 95,80% (411/429) | -1,40 | 6 / 0 |

## Lát làm thay đổi kết luận

- **Class 5 là điểm suy giảm chính:** 441/522 → 231/522, giảm 40,23 điểm phần trăm; 210/245 = 85,71% lượt khớp bị mất thuộc class này. Class 2 và 3 không giảm. Mức gộp giảm 3,59 điểm phần trăm che khuất chênh lệch theo class; chưa thể tách MDL khỏi LBL chỉ từ chỉ số này.
- **Khoảng cách 10–<30 m** giảm 171/2441 = 7,01 điểm phần trăm, lớn hơn <10 m (6/533 = 1,13 điểm) và ≥30 m (68/3842 = 1,77 điểm). Không có căn cứ quy toàn bộ suy giảm mới cho vật ở xa.
- **0–7 điểm LiDAR thấp ở cả hai bản:** 73/888 = 8,22% và 71/888 = 8,00%; lát này chỉ có 2/245 lượt khớp bị mất. Đây là lát cần kiểm cảm biến/nhãn, nhưng không giải thích phần lớn suy giảm v2. Ngay lát ≥20 điểm cũng mất 218 lượt khớp.
- **Vị trí thời gian:** đầu sequence mất 117/2758 (4,24 điểm), giữa mất 86/2174 (3,96 điểm), cuối mất 42/1884 (2,23 điểm). Cuối sequence có recall thấp ở cả hai bản, nhưng không phải đoạn suy giảm mạnh nhất.

## Đầu / giữa / cuối của từng sequence

| Sequence | Đoạn frame | Recall v1 (a/b) | Recall v2 (a/b) | Δ (điểm %) |
| --- | --- | --- | --- | --- |
| sequence_01 | frame 0–19 | 91,78% (458/499) | 87,17% (435/499) | -4,61 |
| sequence_01 | frame 20–39 | 92,42% (427/462) | 85,71% (396/462) | -6,71 |
| sequence_01 | frame 40–59 | 77,89% (546/701) | 74,04% (519/701) | -3,85 |
| sequence_02 | frame 0–19 | 90,83% (505/556) | 84,89% (472/556) | -5,94 |
| sequence_02 | frame 20–39 | 92,57% (299/323) | 88,24% (285/323) | -4,33 |
| sequence_02 | frame 40–59 | 91,50% (183/200) | 87,00% (174/200) | -4,50 |
| sequence_03 | frame 0–19 | 93,47% (458/490) | 87,96% (431/490) | -5,51 |
| sequence_03 | frame 20–39 | 59,34% (181/305) | 54,43% (166/305) | -4,92 |
| sequence_03 | frame 40–59 | 63,89% (230/360) | 63,33% (228/360) | -0,56 |
| sequence_04 | frame 0–19 | 74,12% (401/541) | 70,06% (379/541) | -4,07 |
| sequence_04 | frame 20–39 | 74,74% (426/570) | 72,28% (412/570) | -2,46 |
| sequence_04 | frame 40–59 | 91,00% (283/311) | 90,03% (280/311) | -0,96 |
| sequence_05 | frame 0–19 | 90,03% (605/672) | 88,24% (593/672) | -1,79 |
| sequence_05 | frame 20–39 | 92,41% (475/514) | 90,08% (463/514) | -2,33 |
| sequence_05 | frame 40–59 | 66,03% (206/312) | 65,71% (205/312) | -0,32 |

## Khoảng đứt: gộp và theo từng sequence

Gộp gần đứt giảm 45/1077 = 4,18 điểm, ngoài cửa sổ giảm 200/5739 = 3,48 điểm. Recall tuyệt đối gần đứt vẫn cao hơn ngoài cửa sổ; cần xét từng sequence và thành phần class, không kết luận mọi lỗi gần đứt đều là PRC.

| Sequence | Vùng | Recall v1 (a/b) | Recall v2 (a/b) | Δ (điểm %) |
| --- | --- | --- | --- | --- |
| sequence_01 | Gần đứt | Không có mẫu (0/0) | Không có mẫu (0/0) | — |
| sequence_01 | Ngoài cửa sổ | 86,10% (1431/1662) | 81,23% (1350/1662) | -4,87 |
| sequence_02 | Gần đứt | 91,94% (114/124) | 88,71% (110/124) | -3,23 |
| sequence_02 | Ngoài cửa sổ | 91,41% (873/955) | 85,97% (821/955) | -5,45 |
| sequence_03 | Gần đứt | 82,89% (218/263) | 76,05% (200/263) | -6,84 |
| sequence_03 | Ngoài cửa sổ | 72,98% (651/892) | 70,07% (625/892) | -2,91 |
| sequence_04 | Gần đứt | 89,94% (161/179) | 82,68% (148/179) | -7,26 |
| sequence_04 | Ngoài cửa sổ | 76,35% (949/1243) | 74,26% (923/1243) | -2,09 |
| sequence_05 | Gần đứt | 92,95% (475/511) | 91,00% (465/511) | -1,96 |
| sequence_05 | Ngoài cửa sổ | 82,17% (811/987) | 80,65% (796/987) | -1,52 |

Sequence 03 và 04 cần ưu tiên kiểm PRC: giảm gần đứt lần lượt 6,84 và 7,26 điểm, so với 2,91 và 2,09 điểm ngoài cửa sổ. Đây là tương quan; cần xem đồng thời LiDAR, nhãn và v1/v2 để phân biệt nguyên nhân.

## Nhiều track cùng miss

Đếm số track nhãn duy nhất không được khớp ở mỗi frame; ngưỡng mô tả cụm là ≥5 track/frame. Mẫu số là số frame, khác mẫu số hộp nhãn trong các bảng recall.

| Vùng | Bản | Frame có ≥5 track miss / tổng frame | Tỉ lệ | Số track miss đồng thời lớn nhất |
| --- | --- | --- | --- | --- |
| Gần đứt | v1 | 4/45 | 8,89% | 33 |
| Gần đứt | v2 | 10/45 | 22,22% | 33 |
| Ngoài cửa sổ | v1 | 68/255 | 26,67% | 27 |
| Ngoài cửa sổ | v2 | 93/255 | 36,47% | 31 |

Cụm miss tăng cả gần đứt (4/45 → 10/45 frame) và ngoài cửa sổ (68/255 → 93/255). Đếm gộp này chưa xác định PRC; T4 cần kiểm từng episode và các track cùng thời điểm.

## So cùng hộp/frame và giới hạn suy luận

Có 5438 lượt hộp nhãn khớp ở cả hai bản, 245 lượt khớp v1 nhưng mất ở v2, 0 lượt có thêm ở v2 và 1133 lượt không khớp ở cả hai. Tổng là 6816; chênh lệch TP được tái lập từ cùng tập nhãn. Đây là số lượt hộp-frame, không phải số track hoặc episode.

Các số trên chưa phân bổ 245 lượt suy giảm cho MDL/LBL/SNS/PRC. Mẫu 40 episode v2 ưu tiên loại lỗi và có thể chồng hộp/frame; không dùng tỉ lệ nguyên nhân trong mẫu để nhân thẳng với suy giảm recall.

## Cách chạy lại

`.venv/bin/python local/measure_day28.py` tính lại số tổng hợp bằng API `load_seq`, `match_all`, `summarize`. Dữ liệu trung gian và helper ở `local/` được Git bỏ qua. Kết quả đã sẵn trong repo để Khôi dùng chọn phép kiểm T4 và Manh tổng hợp; chưa xác nhận bàn giao ngoài repo.
