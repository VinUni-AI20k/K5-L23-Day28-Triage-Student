# Báo cáo cá nhân · Day 28 · Nguyễn Viết Quang

- MSSV: 2A202603056
- Họ và tên: Nguyễn Viết Quang
- Mã nhóm: T012
- Vai trò: P1 · Trưởng đánh giá

## Việc đã thực hiện

Hồ sơ phần P1 được hoàn thiện với AI hỗ trợ chạy mã, tổng hợp số liệu và soạn văn bản. Các phép đo được kiểm bằng công cụ repo trên máy nhóm; báo cáo chỉ ghi số tổng hợp. Chưa ghi nhận xác nhận trực quan, trao đổi phản biện trực tiếp hoặc nộp ngoài repo của cá nhân.

| Chặng | Việc đã làm và kết quả | Đường dẫn |
| --- | --- | --- |
| T2 | Tái lập v1/v2, gộp và từng sequence, đối chiếu công bố/giao thức, giải thích làm tròn; kiểm độ nhạy IoU 0.5 và IDSW liền kề | [metrics_repro.md](../../ket-qua/metrics_repro.md) |
| T3 | Tính 18 dòng phân lát (17 có mẫu), có tử số/mẫu số, thời gian từng sequence và khoảng đứt; đối chiếu cùng 6816 quan sát nhãn | [slices.md](../../ket-qua/slices.md) |
| T4 · phần mình | Rà số liệu đủ 8 episode #1–8, viết mã đề xuất, bằng chứng số, giả thuyết còn lại và phép kiểm phân biệt; có 5 đề xuất đổi mã so với bản nhóm | `local/triage_quang_1_8.json`, `local/ra_soat_quang_1_8.md` |
| T4 · phản biện | Rà đủ 8 episode #9–16 của Khôi, ghi giới hạn và phép kiểm tiếp cho từng ca; vượt yêu cầu tối thiểu 5 | `local/phan_bien_khoi_9_16.md` |
| T5 · kiểm tác động | Áp thử 30 thao tác P3 vào bản sao RAM, đo lại cả hai phiên bản; dữ liệu gốc giữ nguyên, kết quả khớp số tổng hợp P3 công bố | `local/audit_quang.py`, `local/audit_quang.json`; kết quả tổng hợp trong `metrics_repro.md` |
| T6 · số liệu báo cáo | Chuẩn bị số class/trọng số, khuyến nghị Hold và giới hạn suy luận, ghi bản bàn giao để Manh dùng | [group_report.md](group_report.md), `local/ban_giao_quang_cho_manh.md` |
| Exit ticket | Chuẩn bị đủ 3 câu trả lời theo mẫu, có ví dụ tác động của đếm episode so với lượt frame lỗi | `local/exit_ticket_2A202603056.md` |

Hồ sơ theo episode, bản xuất riêng và helper ở `local/` được Git bỏ qua, giữ trong phạm vi nội bộ theo [RULES.md](../../RULES.md). File triage chung tiếp tục theo bản Khôi: MDL/LBL/SNS/PRC = 18/7/12/3. Đề xuất riêng P1 là MDL 6/8, LBL 1/8, PRC 1/8, SNS 0/8; Khôi cần xử lý bất đồng trước khi đổi bản nhóm. Các mã đều có bất định, chưa được coach chấm đúng.

## Kiểm chứng và điều đã học

**Kết quả chính đã kiểm:** recall v1 5683/6816 = 83,38% → v2 5438/6816 = 79,78%, giảm 3,59 điểm phần trăm; IDSW 49→94, Frag 207→225. Số đếm khớp công bố, tỉ lệ chỉ lệch làm tròn dưới 0,005 điểm. Đối chiếu cùng quan sát có 5438 lượt khớp cả hai bản, 245 mất ở v2, 0 có thêm, 1133 không khớp cả hai; tổng đúng 6816.

**Cách kiểm:** dùng CLI evalkit và helper nội bộ với BEV IoU≥0.3, khớp tham lam không xét class; cộng tử số/mẫu số trước khi chia. Bộ test repo đạt **9 passed**. Khi đổi IoU lên 0.5, recall vẫn giảm 5598/6816→5359/6816; chỉ đếm IDSW liền kề cho 27→51 thay vì 49→94, nên phải công bố rõ giao thức.

**Lát làm đổi kết luận:** class 5 giảm 441/522→231/522, mất 210/245 lượt khớp. Lát <8 điểm chỉ mất 2 lượt; ≥20 điểm mất 218 lượt. Vì vậy mức giảm gộp che khuất class suy giảm mạnh, còn ít điểm LiDAR chưa giải thích phần lớn suy giảm mới. Với w1–w4=1,w5=2, recall 6124/7338→5669/7338 = 83,46%→77,26%; trọng số là kiểm độ nhạy sau khi xem lát, chưa mang ý nghĩa rủi ro sản phẩm.

**Kiểm sửa nhãn:** thử 30 thao tác P3 làm mẫu số 6816→6771, TP giữ nguyên 5683/5438, recall thành 83,93%/80,31%, IDSW thành 44/89, Frag giữ 207/225. Tăng recall xuất phát từ mẫu số giảm 45, chưa chứng minh mô hình tốt hơn hoặc nhãn đúng; kết quả này không thay điểm chất lượng từ coach.

**Điều đã học:** cần giữ cùng đơn vị và mẫu số trước khi so sánh. Bản triage tạm có MDL 18/40 episode và SNS 12/40, nhưng cộng số frame lỗi mỗi episode cho MDL 35/143 và SNS 80/143 lượt episode-frame. Đơn vị đếm làm đổi nhóm đứng đầu; 143 lượt có thể trùng frame/quan sát và không dùng để quy 245 lượt suy giảm recall cho nguyên nhân.

## Phần còn cần cá nhân và nhóm thực hiện

- Khôi đối chiếu 5 bất đồng của P1 và phản biện #9–16; xác minh LiDAR/đồng bộ ở các ca chưa đủ chứng cứ rồi chốt triage. Hồ sơ đã sẵn, chưa ghi nhận trao đổi hoặc chấp nhận ngoài repo.
- Quang đọc lại báo cáo và exit ticket, tham gia trình bày/chất vấn và gửi 3 câu theo kênh coach thông báo.
- Quang tự nộp URL repo bằng tài khoản LMS của mình theo mục/hạn lớp xác nhận; chưa có bằng chứng đã nộp.
- Quyền coach, tag nộp, slide và các báo cáo của thành viên khác do người phụ trách nhóm hoàn tất. Cần xác nhận phạm vi AI được coach cho phép theo quy định lớp.
