# Báo cáo cá nhân · Day 28

- **MSSV:** 2A202603244
- **Họ và tên:** Hoàng Sỹ Khiêm
- **Mã nhóm và vai trò:** SONGDAI (nhóm SongDai) — P1 · Trưởng đánh giá

## Việc đã thực hiện

- **T2 — Tái lập số liệu:** Chạy `evalkit` cho cả v1 và v2 (gộp 5 sequence và từng sequence), kiểm tra độ nhạy với `--iou 0.5` và `--consecutive-idsw`, lập hồ sơ tại `ket-qua/metrics_repro.md`.
- **T3 — Cắt lát và phân tích theo thời gian:** Tính recall theo 5 lát khoảng cách, 5 lát class, 5 lát mật độ điểm LiDAR, lát quanh khoảng đứt dữ liệu (`ego.json`), phân tích theo 3 khung thời gian trong sequence và phân bố IDSW quanh khoảng đứt; lập hồ sơ tại `ket-qua/slices.md`.
- **T4 — Phân loại nguyên nhân gốc (mẫu `SONGDAI`):** Phân tích và gán nguyên nhân gốc có bằng chứng số cho 8 episode phụ trách `#1–#8` (5 MDL, 2 LBL, 1 SNS), gửi P2 hợp nhất vào `ket-qua/triage.json`, đồng thời báo 2 ca nhãn trùng (`05-id-P20369-40`, `05-id-P20327-33`) cho P3 xem xét trong `ket-qua/fixes.csv`, và thực hiện phản biện chéo 5 episode đầu của P2 (`#9–#13`).

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm:** Tái lập chỉ số cho thấy recall gộp v2 giảm 3,6 đpt (từ 83,4% = 5683/6816 xuống 79,8% = 5438/6816) và IDSW tăng từ 49 lên 94. Tuy nhiên, khi cắt lát theo class và khoảng cách, phát hiện **Class 5 tụt từ 84,5% (441/522) xuống 44,3% (231/522)** (−40,2 đpt), chiếm **210/245 (85,7%)** tổng số hộp nhãn bị mất ở v2; đồng thời ở các episode `size` của Class 3 (`03-size-L1363-50`, `04-size-L1172-4`), v2 co chiều dài xe lớn từ ~12 m xuống ~7,5 m dù có hàng trăm điểm LiDAR và v1 dự đoán đúng.
- **Điều đã học:** Không bao giờ kết luận dựa trên một chỉ số gộp duy nhất. Một mức giảm nhẹ ở recall tổng (−3,6 đpt) có thể che giấu lỗi sụp đổ nghiêm trọng trên một class thiểu số (Class 5 chỉ chiếm 7,7% mẫu nhưng chiếm 85,7% lỗi mới), và việc đối chiếu song song `v1 vs v2` cùng mật độ điểm LiDAR giúp tách rạch ròi lỗi mô hình (`MDL`) khỏi lỗi nhãn trùng (`LBL`) hay bị che khuất (`SNS`).
