# Báo cáo cá nhân · Day 28

- **MSSV:** 2A202603136
- **Họ và tên:** Bùi Thị Thường
- **Mã nhóm và vai trò:** T012 · P5 · Điều phối

## Việc đã thực hiện

- **T1 · Chuẩn bị và kiểm tra dữ liệu:** Giải nén gói thực hành `student_pack/` vào thư mục gốc repo, kiểm tra môi trường Python chung bằng `check_setup.py` (kết quả `Sẵn sàng.`), chạy bộ kiểm thử `pytest -q tests` (`9 passed`), và đối chiếu [`ket-qua/sample40.json`](../../ket-qua/sample40.json) khớp `40/40` với `python -m evalkit --sample T012` trên tổng `1.009` episode của bản v2.
- **T4 · Phân loại 8 episode (#33–#40 trong `ket-qua/sample40.json`) và phản biện chéo:**
  - Hoàn thành phân loại đủ `8/8` episode được giao kèm bằng chứng có số liệu từ `support.csv`, điểm LiDAR BEV (`bev_points.json`), chuyển động xe thu (`ego.json`) và đối chiếu v1/v2: kết quả gồm **`6 SNS`, `1 MDL`, `1 PRC`, `0 LBL`** (`8/8` có con số đo trong bằng chứng; xuất tệp bàn giao nội bộ cho Trưởng phân loại Lê Tuấn Khôi tại `local/triage_thuong_33_40.json`, giữ ngoài Git theo quy định).
  - Phản biện chéo đủ `8/8` episode của Nguyễn Viết Quang (#1–#8, vượt mốc tối thiểu 5 episode) trên bản nháp nhánh `origin/2A202603056` (`497f4c5`), đối chiếu trực tiếp với `student_pack/` và [`ket-qua/fixes.csv`](../../ket-qua/fixes.csv): đồng thuận `3/8` (`2 MDL`, `1 PRC`) và đề xuất điều chỉnh `5/8` (`4` ca `MDL` bị nháp gán nhầm thành `LBL` do v2 tráo ID giữa 2 xe tách biệt hoặc co ngắn chiều dài xe trên 60–9.007 điểm LiDAR trong khi v1 khớp sát; `1` ca `LBL` khớp với thao tác `set_class` trong `ket-qua/fixes.csv`). Bản ghi phản biện chi tiết lưu nội bộ tại `local/phan_bien_quang_1_8.md`.
- **P5 · Điều phối tiến độ và kiểm tra hồ sơ:** Rà soát trạng thái thực tế giữa nhánh `main` (`b60693a`) và nhánh `origin/2A202603056` (`497f4c5`), cập nhật tiến độ trong [`PHAN_CONG_LAB_T012.md`](../../PHAN_CONG_LAB_T012.md) và tổng hợp danh sách các đầu mục nhóm còn cần hoàn tất trước khi tạo tag `fixes-d28` và `nop-d28` theo [`SUBMISSION.md`](../../SUBMISSION.md).
- **T6–T7 · Báo cáo cá nhân và Exit ticket:** Hoàn thiện tệp báo cáo cá nhân này tại [`report/team/2A202603136_BuiThiThuong.md`](2A202603136_BuiThiThuong.md) và chuẩn bị 3 câu trả lời exit ticket tại `local/exit_ticket_2A202603136_BuiThiThuong.md` (giữ ngoài Git) để nộp theo kênh coach thông báo.

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm:** Chạy lại độc lập `python -X utf8 -m evalkit --metrics all --v1` và `python -X utf8 -m evalkit --metrics all` trên toàn bộ `5` sequence × `60` frame (`6.816` lượt hộp nhãn): tái lập đúng `v1` recall `83,4%` (`5.683/6.816`), precision `96,8%` (`5.683/5.869`), IDSW `49`, Frag `207`; `v2` recall `79,8%` (`5.438/6.816`), precision `95,9%` (`5.438/5.673`), IDSW `94`, Frag `225` (recall giảm `3,6` điểm %; mất `245` lượt TP). Ngoài ra đã kiểm tra chéo nhóm `miss` `0` điểm LiDAR ở cự ly `6,8–23,3 m` trong phần `#33–#40` (`3` episode đều nằm trong cửa sổ mất hoàn toàn điểm theo cung góc cảm biến, hồi phục ngay sau đó và không bị xóa trong `ket-qua/fixes.csv`) và kiểm định phép khớp theo frame quanh khoảng đứt dữ liệu frame `21` của `sequence_03` (`48/48` pred khớp tại frame `21`, rơi xuống `2/36` ở frame `22`, nhưng khớp `30/30` và `20/20` khi dịch `1` frame ở các frame `23–24`).
- **Điều đã học:** Không thể kết luận lỗi nhãn (`LBL`) chỉ vì thấy hộp nhãn ở gần có `0` điểm LiDAR mà chưa kiểm mật độ điểm theo cung góc phương vị và frame lân cận (dễ nhầm với mất cung góc cảm biến `SNS`). Tương tự, với các episode `id` hay `size`, cần kiểm song song quỹ đạo hai phía nhãn/dự đoán và đối chiếu `v1` với `v2` trên cùng cụm điểm LiDAR để không quy nhầm lỗi tracking/ước lượng kích thước của mô hình (`MDL`) sang lỗi nhãn.
