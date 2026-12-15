# Báo cáo cá nhân · Day 28

- MSSV: **2A202603176**
- Họ và tên: **Bùi Kim Trại**
- Mã nhóm và vai trò: **N01** · Nhóm 01 · K5-L23 · **P3 — Trưởng sửa nhãn và kiểm soát `fixes.csv`**

## Việc đã thực hiện

- **T1 — Chuẩn bị môi trường và mẫu nhóm:** Kiểm tra gói dữ liệu `student_pack/` bằng [check_setup.py](../../check_setup.py) đạt trạng thái `"Sẵn sàng."`, thống nhất mã nhóm `N01` trong [TEAM.md](../../TEAM.md) và đối chiếu mẫu 40 episode trên `error_triage.html` khớp với [ket-qua/sample40.json](../../ket-qua/sample40.json) (40 episode trích từ tổng 1009 episode của bản v2).
- **T4 — Phân loại nguyên nhân gốc và phản biện chéo:** Trực tiếp phân loại **8/40 episode** (vị trí `25–32` trong mẫu `N01`, gồm `7` episode `miss` và `1` episode `fp`), đối chiếu cả hình BEV, đồ thị số điểm LiDAR, bản đồ nhiệt quanh khoảng đứt và kết quả bản v1 qua `evalkit`. Đã xuất tệp phân loại cá nhân gửi P2 tổng hợp vào `ket-qua/triage.json` và phối hợp phản biện chéo cho phần phân loại của đồng đội.
- **T5 — Chuẩn bị kiểm soát sửa nhãn (`ket-qua/fixes.csv`):** Đảm nhận vai trò P3 kiểm soát sửa nhãn cho nhóm; đã rà sẵn các phát hiện lỗi nhãn từ phần T4 và quy trình kiểm tra tính hợp lệ tuần tự theo bằng chứng LiDAR (tối đa 30 thao tác, không sửa cho khớp dự đoán v2) để tổng hợp `ket-qua/fixes.csv` ngay khi nhận danh sách lỗi `LBL` đã chốt từ P2, rồi bàn giao P5 gắn tag `fixes-d28` và chuyển căn cứ sang P4 hoàn thiện [report/team/group_report.md](group_report.md).

## Kiểm chứng và điều đã học

- **Kết quả kiểm chứng tổng hợp:** Đối chiếu chỉ số toàn cục do `evalkit` đo lại với giao thức BEV IoU ≥ `0,3`, khớp tham lam, không xét class trong [ket-qua/metrics_repro.md](../../ket-qua/metrics_repro.md): recall gộp giảm từ **83,38% (5683/6816)** ở v1 xuống **79,78% (5438/6816)** ở v2 (giảm **3,59 điểm phần trăm**), precision giảm **96,83% → 95,86%**, IDSW tăng **49 → 94**, Frag tăng **207 → 225**. Trên bảng đối chiếu cùng hộp nhãn giữa hai phiên bản ở [ket-qua/slices.md](../../ket-qua/slices.md), riêng **Class 5** giảm từ **84,48% (441/522)** xuống **44,25% (231/522)**, chiếm **210/245 (85,71%)** mức suy giảm TP ròng của v2.
- **Cách kiểm:** Chạy `python check_setup.py` và dùng `python -m evalkit --episodes ... --v1` đối chiếu trực tiếp tỷ lệ khớp của v1 trên cùng track/frame với v2 kết hợp trình xem BEV, đồ thị số điểm LiDAR và bản đồ nhiệt của `error_triage.html`. Với phần sửa nhãn T5, áp dụng kiểm tra tuần tự từng dòng trong thẻ sửa nhãn của `error_triage.html` để bảo đảm không vượt quá 30 dòng và không phát sinh lỗi ID/frame sau các thao tác thay đổi cấu trúc track.
- **Điều đã học:**
  1. Một chỉ số `miss` hay `fp` đơn lẻ chưa đủ để kết luận lỗi nhãn hay lỗi mô hình: cùng một `miss` có thể do thiếu điểm cảm biến (`SNS`), lỗi đồng bộ sau khoảng đứt (`PRC`), mô hình v2 tụt chất lượng trên một class dù v1 khớp tốt (`MDL`), hoặc nhãn sai (`LBL`).
  2. Việc sửa nhãn bắt buộc phải dựa trên bằng chứng điểm LiDAR và tính liên tục của track, tuyệt đối không chỉnh nhãn cho khớp dự đoán v2 vì sẽ làm sai lệch thước đo đánh giá độc lập.
  3. Khi tổng hợp `fixes.csv`, thứ tự các thao tác rất quan trọng vì `delete_label`, `merge` hoặc `split` ở dòng trên có thể làm đổi tập frame hoặc sinh track ID mới cho các dòng phía sau.
