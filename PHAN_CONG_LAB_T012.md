# Phân công và checklist bài lab Day 28 · Nhóm T012

Tài liệu theo dõi công việc của nhóm. Đánh dấu `[x]` khi đã hoàn thành và kiểm tra. Thời gian tính từ lúc bắt đầu lab; các yêu cầu chính thức nằm trong [CHECKPOINTS.md](CHECKPOINTS.md), [SUBMISSION.md](SUBMISSION.md), [RUBRIC.md](RUBRIC.md) và [RULES.md](RULES.md).

## Mốc công việc

| Phút | Công việc | Người dẫn | Kết quả cần có |
| --- | --- | --- | --- |
| 0–10 | Chuẩn bị, kiểm tra dữ liệu và phân vai | Thường | `TEAM.md`, môi trường sẵn sàng |
| 10–30 | Tái lập chỉ số v1 và v2 | Quang | `ket-qua/metrics_repro.md` |
| 30–45 | Phân tích theo lát và thời gian | Quang | `ket-qua/slices.md` |
| 45–90 | Phân loại và phản biện 40 episode | Khôi | `ket-qua/triage.json`, `ket-qua/sample40.json` |
| 90–110 | Sửa nhãn và nộp một lần | Giang | `ket-qua/fixes.csv`, tag `fixes-d28` |
| 110–135 | Hoàn thiện hồ sơ và nộp | Manh | Báo cáo, quyết định, slide, báo cáo cá nhân, tag `nop-d28` |
| 135–175 | Trình bày và trả lời chất vấn | Cả nhóm | Trình bày bằng `present.pdf` |
| 175–180 | Exit ticket | Mỗi thành viên | Ba câu trả lời gửi theo kênh coach thông báo |

## Checklist chung cho mỗi thành viên

- [ ] Xác nhận quyền truy cập repo, đọc [hướng dẫn lab](docs/lab-day28.html) và [quy định dữ liệu](RULES.md).
- [ ] Dùng mã nhóm **T012** thống nhất; kiểm tra môi trường bằng `python check_setup.py`.
- [ ] Phân loại 8 episode được giao trong mẫu 40; mỗi bằng chứng có ít nhất một con số. Khi chưa chắc, ghi giả thuyết còn lại và phép đo phân biệt.
- [ ] Phản biện ít nhất 5 episode của người được chỉ định ở bảng dưới; trao đổi với Khôi khi có bất đồng.
- [ ] Tạo và hoàn thành báo cáo cá nhân từ [mẫu](templates/individual_report.md), ghi việc đã làm, đường dẫn kết quả, một kết quả đã kiểm, cách kiểm và điều đã học.
- [ ] Tham gia chuẩn bị trình bày, trả lời câu hỏi có căn cứ; làm và gửi [exit ticket](templates/exit_ticket.md) theo kênh coach thông báo.
- [ ] Tự nộp URL repo nhóm trên LMS theo thời hạn và mục nộp được lớp xác nhận.

Thứ tự episode là thứ tự hiển thị trong mẫu T012. Mỗi người phản biện phần của người tiếp theo; người cuối phản biện phần của người đầu.

| Thành viên | Episode phụ trách | Phản biện ít nhất 5 episode của | Báo cáo cá nhân |
| --- | --- | --- | --- |
| Nguyễn Viết Quang | 1–8 | Khôi | `report/team/2A202603056_NguyenVietQuang.md` |
| Lê Tuấn Khôi | 9–16 | Giang | `report/team/2A202603024_LeTuanKhoi.md` |
| Nguyễn Trường Giang | 17–24 | Manh | `report/team/2A202603073_NguyenTruongGiang.md` |
| Phạm Đức Manh | 25–32 | Thường | `report/team/2A202603079_PhamDucManh.md` |
| Bùi Thị Thường | 33–40 | Quang | `report/team/2A202603136_BuiThiThuong.md` |

## P1 · Nguyễn Viết Quang — Trưởng đánh giá

**Phụ trách:** dẫn T2–T3, tái lập chỉ số và phân tích lát; bàn giao số liệu cho Manh.

- [x] Chạy `python -m evalkit --metrics all --v1` và `python -m evalkit --metrics all`.
- [x] Ghi kết quả v1 và v2, gộp và theo sequence, vào `ket-qua/metrics_repro.md`; ghi tử số, mẫu số và giao thức đo.
- [x] Đối chiếu số công bố; giải thích chênh lệch nếu có, thay vì tự giả định kết quả khớp.
- [x] Phân tích ít nhất 4 lát trong `ket-qua/slices.md`, ghi tử số/mẫu số từng ô và chỉ ra lát làm thay đổi kết luận.
- [x] Phân tích theo vị trí trong sequence và khoảng đứt dữ liệu; chuyển phát hiện có bằng chứng cho nhóm.
- [x] Cung cấp số liệu theo class để nhóm tính recall có trọng số, dùng cùng bộ trọng số cho v1 và v2; báo IDSW riêng.
- [x] Đã rà số liệu và xuất 8 đề xuất #1–8 tại `local/triage_quang_1_8.json`, lập hồ sơ căn cứ/phép kiểm; có 5 bất đồng chờ Khôi.
- [x] Đã phản biện số liệu đủ 8 ca #9–16 của Khôi tại `local/phan_bien_khoi_9_16.md`; chưa ghi nhận trao đổi/thống nhất trực tiếp.
- [x] Đã hoàn thiện [báo cáo cá nhân Quang](report/team/2A202603056_NguyenVietQuang.md), kiểm độc lập tác động sửa P3, chuẩn bị bản bàn giao số liệu và exit ticket trong `local/`.
- [ ] Khôi/Manh xác nhận nhận và xử lý hồ sơ; xác minh các mã còn bất định, chốt bản nhóm.
- [ ] Quang đọc lại, trình bày/chất vấn, gửi exit ticket và tự nộp URL repo trên LMS theo kênh/hạn lớp xác nhận.

## P2 · Lê Tuấn Khôi — Trưởng phân loại

**Phụ trách:** dẫn T4, quản lý mẫu và hợp nhất kết quả phân loại.

- [ ] Lấy mẫu bằng mã T012; dùng `python -m evalkit --sample T012` và đối chiếu `sample40.json` với mẫu trong `error_triage.html`.
- [ ] Giao episode theo bảng trên, hướng dẫn mọi người xuất kết quả và phản biện chéo.
- [ ] Hợp nhất kết quả, kiểm tra cảnh báo trùng khi nhập và xử lý trường hợp chưa thống nhất.
- [ ] Kiểm đủ 40 episode, mỗi episode có mã nguyên nhân và `evidence` chứa số; kiểm trạng thái “Đã gán 40/40” và “có số 40/40”.
- [ ] Không gán hàng loạt chỉ theo loại lỗi; ghi giả thuyết và phép đo bổ sung khi chưa đủ chứng cứ.
- [ ] Xuất `ket-qua/triage.json`, `ket-qua/sample40.json`; gửi hai tệp qua kênh nội bộ coach thông báo trước phút 90.
- [ ] Bàn giao tổng hợp nguyên nhân và giới hạn của mẫu cho Manh; chuyển trường hợp nghi lỗi nhãn cho Giang.
- [ ] Hoàn thành checklist chung, episode 9–16 và phản biện phần của Giang.

## P3 · Nguyễn Trường Giang — Trưởng sửa nhãn

**Phụ trách:** dẫn T5, chọn và kiểm tra các thao tác sửa nhãn.

- [ ] Xem các trường hợp nghi lỗi nhãn và xác nhận căn cứ bằng điểm LiDAR.
- [ ] Đề xuất tối đa 30 thao tác; ghi lý do và số đo hỗ trợ từng thao tác để đưa vào báo cáo nhóm.
- [ ] Kiểm lỗi từng dòng trong giao diện; nếu tách hoặc gộp track, kiểm lại ID trong các dòng phía sau.
- [ ] Xuất `ket-qua/fixes.csv`, rà lại định dạng, số thao tác và căn cứ trước khi bàn giao.
- [ ] Phối hợp người phụ trách nộp để commit và push tag `fixes-d28` trước phút 110; đây là lần nộp để coach chấm.
- [ ] Chuyển căn cứ sửa nhãn và kết quả tổng hợp từ coach khi có cho Manh.
- [ ] Hoàn thành checklist chung, episode 17–24 và phản biện phần của Manh.

## P4 · Phạm Đức Manh — Trưởng báo cáo

**Phụ trách:** dẫn T6, tổng hợp báo cáo và chuẩn bị trình bày.

- [ ] Hoàn thiện `report/team/group_report.md`: kết luận ngắn, recall v1/v2 và tử số/mẫu số, tổng hợp mẫu nguyên nhân và căn cứ sửa nhãn.
- [ ] Với mỗi phát hiện, ghi nguyên nhân, số liệu, khuyến nghị và mức ưu tiên; nêu giới hạn khi quy phần suy giảm recall cho từng nguyên nhân.
- [ ] Chọn và giải thích trọng số class; dùng cùng bộ trọng số cho v1/v2, ghi tử số/mẫu số có trọng số, so với recall thường và báo IDSW riêng.
- [ ] Hoàn thiện `ket-qua/decision.md` với quyết định Release / Hold / Rework, căn cứ và điều kiện cụ thể.
- [ ] Chuẩn bị `ket-qua/present.pdf` gồm 5 slide theo hướng dẫn lab; phân chia nội dung trình bày và luyện trả lời chất vấn.
- [ ] Kiểm báo cáo và slide chỉ chứa số liệu tổng hợp, không chứa dữ liệu hoặc ảnh bị cấm.
- [ ] Hoàn thành checklist chung, episode 25–32 và phản biện phần của Thường.

## P5 · Bùi Thị Thường — Điều phối

**Phụ trách:** theo dõi tiến độ, hồ sơ, quyền truy cập và các mốc nộp.

- [ ] Xác nhận `TEAM.md`, mã T012, phân công và môi trường sẵn sàng trước phút 10.
- [ ] Kiểm phương án repo và quyền đọc của coach theo xác nhận của lớp trước phút 110.
- [ ] Nhắc từng mốc trong bảng; kiểm tra người phụ trách đã bàn giao tệp và phản biện chéo.
- [ ] Kiểm việc gửi `triage.json` và `sample40.json` trước phút 90.
- [ ] Phối hợp người có quyền Git kiểm tra, commit và push `fixes-d28` trước phút 110; xác nhận tag trên GitHub.
- [ ] Đối chiếu checklist hồ sơ cuối; phối hợp commit, push `nop-d28` và nhánh nộp trước phút 135, rồi kiểm tra tag và quyền đọc.
- [ ] Nhắc cả nhóm trình bày, gửi exit ticket và nộp URL repo trên LMS đúng hướng dẫn.
- [ ] Hoàn thành checklist chung, episode 33–40 và phản biện phần của Quang.

## Checklist kết quả đầu ra và hoàn thành

### Hồ sơ bắt buộc

- [ ] `TEAM.md`: mã T012, đủ thành viên và phân công.
- [x] `ket-qua/metrics_repro.md`: kết quả v1/v2, gộp và theo sequence, có tử số/mẫu số và đối chiếu số công bố.
- [x] `ket-qua/slices.md`: ít nhất 4 lát có tử số/mẫu số; có phân tích theo thời gian và khoảng đứt.
- [ ] `ket-qua/sample40.json`: đúng mẫu T012 và khớp giao diện.
- [ ] `ket-qua/triage.json`: đủ 40 episode, không trùng, bằng chứng mỗi mục có số.
- [ ] `ket-qua/fixes.csv`: tối đa 30 thao tác, đã kiểm lỗi và nộp tại tag `fixes-d28`.
- [ ] `report/team/group_report.md`: hoàn chỉnh, gồm phát hiện, căn cứ sửa nhãn, recall có trọng số và giới hạn kết luận.
- [ ] `ket-qua/decision.md`: quyết định có căn cứ và điều kiện.
- [ ] `ket-qua/present.pdf`: 5 slide trình bày.
- [ ] Đủ 5 báo cáo cá nhân theo tên tệp trong bảng phân công.

### Kiểm tra nộp và hoàn tất buổi lab

- [ ] Hai tệp phân loại đã gửi qua kênh coach quy định tại mốc phút 90.
- [ ] Tag `fixes-d28` trỏ tới commit nộp `fixes.csv`, đã push và kiểm tra tại mốc phút 110.
- [ ] Hồ sơ cuối đã commit trên cùng nhánh, tag `nop-d28` và nhánh nộp đã push, đã kiểm tag và quyền đọc tại mốc phút 135.
- [ ] Trước commit, kiểm `git status --short` và `git diff --cached --name-only`; chỉ stage các đường dẫn hồ sơ được phép theo [SUBMISSION.md](SUBMISSION.md).
- [ ] Không commit hoặc chia sẻ `student_pack/`, ảnh, nhãn đầu vào và bản xuất tạm; tuân thủ các quy định trong [RULES.md](RULES.md), kể cả giới hạn sử dụng AI.
- [ ] Nhóm đã trình bày, trả lời chất vấn; từng người đã gửi exit ticket và nộp URL repo trên LMS theo hướng dẫn.

Checklist này giúp nhóm kiểm tra độ đầy đủ; điểm và chất lượng kết quả do coach đánh giá theo [rubric](RUBRIC.md).

### Nâng cao tùy chọn

- [ ] Nếu làm phần A: `ket-qua/cvat_features.md` có ít nhất 5 tính năng, mỗi tính năng có vấn đề cụ thể kèm số, hành vi mong muốn, ưu tiên và cách đo trước/sau.
- [ ] Nếu làm phần B: triển khai ít nhất một tính năng trong A tại `src/tinh-nang/`, demo tối đa 2 phút, hướng dẫn chạy tối đa 5 dòng, có số đo hiệu quả và thêm một slide.
