# Báo cáo cá nhân · Day 28

- MSSV: **2A202603146**
- Họ và tên: **Ngô Thị Minh Quang**
- Mã nhóm: **N01** · Nhóm 01 · K5-L23
- Vai trò: **P1 — Trưởng đánh giá**

## Việc đã thực hiện

**T2 — Tái lập số liệu.** Tính recall, precision, IDSW và Frag cho v1/v2 trên từng sequence và gộp 5 sequence. Đối chiếu số đo với công bố, ghi tử số/mẫu số và giải thích sai số làm tròn. Kiểm tra độ nhạy bằng ngưỡng IoU 0,5 và cách đếm IDSW chỉ ở frame liền kề. Kết quả lưu tại [ket-qua/metrics_repro.md](../../ket-qua/metrics_repro.md).

**T3 — Cắt lát và phân tích theo thời gian.** So sánh recall theo dải khoảng cách, class 1–5, số điểm LiDAR, phần đầu–giữa–cuối sequence và vùng ±2 frame quanh khoảng đứt. Mỗi lát có tử số/mẫu số cho cả hai phiên bản. Phân tích các frame có nhiều track cùng bị bỏ sót; tính recall có trọng số theo class và chuẩn bị số tổng hợp cho báo cáo nhóm, Slide 2–3. Kết quả lưu tại [ket-qua/slices.md](../../ket-qua/slices.md).

**T4 — Phần phân loại cá nhân.** Phân loại 8 episode vị trí 9–16 của mẫu N01, đối chiếu cùng hộp nhãn/frame giữa v1 và v2 để kiểm lại bằng chứng. Bản xuất cuối gồm 7 MDL và 1 PRC, lưu riêng để hợp nhất qua kênh nội bộ. Mẫu chung được đối chiếu đủ 40/40 mục giữa CLI và dữ liệu giao diện tại [ket-qua/sample40.json](../../ket-qua/sample40.json).

Phần Metrics/Slices, mã tính toán và kiểm thử được đưa lên nhánh Quang và đã merge vào main qua [PR #1](https://github.com/dt2576/K5-L23-Day28-NguyenTanDung-2A202603031-Triage-Student/pull/1).

## Kiểm chứng và điều đã học

**Kết quả tái lập.** Với BEV IoU ≥0,3, khớp tham lam không xét class, recall v1 là **5683/6816 = 83,38%**, v2 là **5438/6816 = 79,78%**, giảm **3,59 điểm phần trăm**. Precision giảm **5683/5869 = 96,83% → 5438/5673 = 95,86%**; IDSW tăng **49 → 94**, Frag tăng **207 → 225**. Các số đếm khớp công bố; recall và precision khớp trong sai số làm tròn.

**Cách kiểm.** Chạy độc lập `python -m evalkit --metrics all --v1` và `python -m evalkit --metrics all`, so với báo cáo được tạo bởi [scripts/quang_reports.py](../../scripts/quang_reports.py). Kiểm gói bằng `check_setup.py` đạt trạng thái sẵn sàng; bộ kiểm thử đạt **14/14**. Khi tăng IoU lên 0,5, recall thành **82,13% → 78,62%**. Khi chỉ đếm IDSW giữa frame liền kề, kết quả thành **27 → 51**; do đó cần giữ cùng giao thức khi so sánh các phiên bản.

**Phát hiện từ các lát.** Class 5 giảm **441/522 = 84,48% → 231/522 = 44,25%**, tương ứng **40,23 điểm phần trăm**. Class này đóng góp **210/245 = 85,71%** mức mất TP ròng. Phần đầu sequence giảm nhiều nhất (**4,24 điểm phần trăm**), trong khi phần cuối có recall v2 thấp nhất (**74,63%**). Gần khoảng đứt giảm **3,69 điểm phần trăm**, ngoài vùng đó giảm **3,57 điểm phần trăm**; riêng một frame gần khoảng đứt có **33/35 hộp** bị bỏ sót ở cả hai bản. Các kết quả này phân biệt suy giảm riêng v2 với vấn đề xuất hiện chung trong dữ liệu, chưa tự xác định nguyên nhân gốc.

**Recall có trọng số.** Với trọng số class 1–5 là **(1,1,1,2,2)**, recall v1 là **7231/8658 = 83,52%**, v2 là **6762/8658 = 78,10%**, giảm **5,42 điểm phần trăm**, lớn hơn mức giảm recall thường **1,82 điểm phần trăm**. Bộ khảo sát tăng ảnh hưởng của class 4–5 để đánh giá độ nhạy của kết luận; ý nghĩa mức độ nghiêm trọng cần thống nhất theo mục tiêu đánh giá của nhóm.

**Điều rút ra.** Recall gộp phải cộng TP và GT trước khi chia. Một chỉ số toàn gói có thể che khuất suy giảm lớn ở một class; lát có recall thấp chưa chắc là lát suy giảm nhiều nhất. Không quy phần suy giảm recall cho từng nguyên nhân chỉ từ tỷ lệ nguyên nhân trong mẫu episode; cần đối chiếu cùng dữ liệu giữa hai phiên bản và nêu giới hạn của bằng chứng.
