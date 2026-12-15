# Báo cáo cá nhân · Day 28

- **MSSV:** 2A202603073
- **Họ và tên:** Nguyễn Trường Giang
- **Mã nhóm và vai trò:** T012 · P3 · Trưởng sửa nhãn

## Việc đã thực hiện

- **T1 · Chuẩn bị môi trường:** Kiểm tra gói dữ liệu cục bộ bằng `check_setup.py` (kết quả “Sẵn sàng.”) và đối chiếu chỉ số tái lập v1/v2 bằng `evalkit` trên đủ 5 sequence × 60 frame (`6816` lượt hộp nhãn).
- **T4 · Phân loại 8 episode (#17–#24 trong `ket-qua/sample40.json`) và phản biện chéo:**
  - Hoàn thiện phân loại 8 episode được giao kèm bằng chứng định lượng từ mật độ điểm LiDAR, khoảng cách, cung góc cảm biến và đối chiếu v1/v2: kết quả gồm `5 MDL`, `2 SNS`, `1 LBL`, `0 PRC` (đủ `8/8` có số trong bằng chứng; xuất tệp bàn giao nội bộ cho Trưởng phân loại Khôi nhập vào `ket-qua/triage.json` tại `local/triage_giang_17_24.json`, giữ ngoài Git theo quy định).
  - Phản biện chéo đủ `8/8` episode của Phạm Đức Manh (#25–#32, vượt mốc tối thiểu 5 episode) và trao đổi điều chỉnh 2 ca bị gán tạm `LBL` sang `SNS` (bản ghi phản biện nội bộ tại `local/phan_bien_manh_25_32.md`).
- **T5 · Trưởng sửa nhãn (`ket-qua/fixes.csv`):**
  - Rà soát toàn bộ 5 sequence dựa trên số điểm LiDAR, biên chùm điểm BEV và tính liên tục động học bù chuyển động xe thu (`ego.json`), lập đủ **30 thao tác hợp lệ** trong [`ket-qua/fixes.csv`](../../ket-qua/fixes.csv): `9 delete_label` (45 hộp ma 0 điểm), `6 set_size` (26 frame phình kích thước ~1,35×), `3 set_class` (19 frame sai class), `1 merge` (nối track đứt ID), `1 split` (tách track gộp 2 xe), `8` thao tác `split`+`merge` (sửa 2 cặp hoán đổi ID, dùng đúng ID sinh `30000 + số dòng`), và `2 set_yaw` (2 frame lật hướng 180° có mật độ LiDAR cao nhất).
  - Lập bảng tổng hợp căn cứ LiDAR và danh sách lỗi nhãn ngoài giới hạn 30 thao tác (thiếu nhãn, 20 frame lật hướng còn lại, khối lệch 1 frame quy trình) tại `local/fixes_rationale_for_group_report.md` để bàn giao cho Phạm Đức Manh tổng hợp vào [`report/team/group_report.md`](group_report.md).
- **T6–T7 · Báo cáo cá nhân và Exit ticket:** Hoàn thiện tệp báo cáo cá nhân này tại [`report/team/2A202603073_NguyenTruongGiang.md`](2A202603073_NguyenTruongGiang.md) và chuẩn bị 3 câu trả lời exit ticket tại `local/exit_ticket_2A202603073_NguyenTruongGiang.md` để gửi theo kênh coach thông báo.

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm:** Toàn bộ `30/30` dòng trong `ket-qua/fixes.csv` được kiểm theo đúng thứ tự trên-xuống bằng bộ kiểm định tương đương `error_triage.html` (`0/30` dòng lỗi, xác nhận các ID mới `30020`, `30021`, `30022`, `30025`, `30026` khớp chính xác ở các dòng `merge` phía sau). Khi áp thử `30` thao tác lên dữ liệu cục bộ và đo lại bằng `evalkit` (BEV IoU ≥ 0,3):
  - Tổng hộp nhãn giảm đúng `45` hộp ma (`6816 → 6771`), TP giữ nguyên (`v1: 5683`, `v2: 5438`).
  - Recall tăng đồng đều ở cả hai phiên bản (`v1: 83,38% → 83,93%`, `+0,55` điểm %; `v2: 79,78% → 80,31%`, `+0,53` điểm %), chênh lệch `v2 − v1` gần như không đổi (`-3,59` → `-3,62` điểm %).
  - IDSW giảm đều `5` sự kiện ở cả hai phiên bản (`v1: 49 → 44`; `v2: 94 → 89`; hiệu giữ nguyên `+45`), số episode `size` của v1 giảm từ `6 → 0` trong khi toàn bộ `30` episode `size` riêng của v2 được giữ nguyên.
  - Cách kiểm lại gợi ý công cụ hỗ trợ (nếu dùng theo phạm vi coach cho phép): mọi con số tổng hợp, độ hợp lệ CSV, mật độ điểm theo cung góc và chỉ số `evalkit` trước/sau đều được chạy lại độc lập bằng script cục bộ trên `student_pack/` và đối chiếu ngược với logic JS của `error_triage.html`.
- **Điều đã học:** Không thể kết luận lỗi nhãn (`LBL`) chỉ vì thấy một hộp nhãn ở khoảng cách gần có `0` điểm LiDAR hoặc bị bỏ sót trên cả v1 lẫn v2. Khi kiểm tra phân bố điểm LiDAR theo góc phương vị và chuỗi thời gian trước/sau, nhóm phát hiện 4 cửa sổ mất cung góc cảm biến (`SNS`) dài `13–15` frame (gây ra 0 điểm đồng loạt rồi hồi phục đột ngột hàng trăm đến hàng nghìn điểm ngay frame kế tiếp) và 1 khối lệch đồng bộ 1 frame (`PRC`). Nếu vội xóa các hộp nhãn ở vùng mất cung góc sẽ phá hủy nhãn thật; chỉ khi kết hợp đồng thời mật độ điểm LiDAR, động học bù ego và tính bất biến hình học của hộp ma mới tách sạch được lỗi nhãn cần sửa khỏi lỗi cảm biến và lỗi mô hình.
