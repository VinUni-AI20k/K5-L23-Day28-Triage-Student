# Kế hoạch thực hiện Day 28 · Nhóm T012

Đánh dấu `[x]` sau khi đã làm và kiểm tra kết quả. Thời gian bên dưới tính từ lúc bắt đầu lab. Kế hoạch bám theo [README](README.md), [bài lab đầy đủ](docs/lab-day28.html), [CHECKPOINTS](CHECKPOINTS.md), [SUBMISSION](SUBMISSION.md), [RUBRIC](RUBRIC.md), [RULES](RULES.md) và [phân công T012](PHAN_CONG_LAB_T012.md). Mục `[x]` có bằng chứng từ file hoặc lệnh kiểm; việc xác nhận với coach, thao tác trình duyệt và nộp ngoài repo vẫn để `[ ]` khi chưa có bằng chứng.

**Nhánh làm việc:** `2A202603056`. Đây là nhánh lưu tiến độ; chưa tạo các tag nộp `fixes-d28` hoặc `nop-d28`.

**Trạng thái thực hiện mới nhất:** T2–T3 và mẫu T012 đã xong; đã nhận **bản triage tạm 40/40 của Khôi/P2 trên main** trong `ket-qua/triage.json`, giữ đủ mã mẫu và bằng chứng có số; bản này thay bản nháp AI cũ khi hợp nhất PR #1. HTML đã được cập nhật để tự nạp bản nháp T012 vào các mục trống khi tải trang, giữ mục đã lưu; đã kiểm trên Chrome headless cả mở mới, tải lại và đổi nhóm. **P1 đã rà số liệu 8 ca của mình, phản biện số liệu 8 ca của Khôi và hoàn thiện báo cáo cá nhân. Các mã còn là đề xuất, chưa xác minh trực quan hoặc thống nhất với Khôi/coach.** Đã nhận `fixes.csv` và báo cáo P3 từ main sau PR #2; 30 thao tác qua bộ kiểm HTML, còn chờ nhóm/coach xác nhận mốc nộp và kết quả chất lượng nhãn.

| Hạng mục | Trạng thái đã kiểm | Bằng chứng / phần còn lại |
| --- | --- | --- |
| Nhóm và phân công | Đã chốt trong tài liệu | T012, 5 thành viên, vai trò P1–P5 và phương án chia 8 episode/người |
| Gói tải về | Đã nhận, giải nén và kiểm đạt | `student_pack.zip` ở gốc repo; đủ 32 file bắt buộc + 5 tùy chọn, không có tệp lạ; 5 sequence × 60 frame; `check_setup.py`: “Sẵn sàng.” |
| Môi trường và kiểm thử | Đạt | `.venv/` dùng NumPy sẵn có; CLI chạy được; `python -m pytest -q tests`: **9 passed**, không còn test bỏ qua |
| Quy tắc Git dữ liệu | Đã kiểm trên gói thật | Cả 37 file dữ liệu, file nén và helper trong `local/` được bỏ qua, không được Git theo dõi |
| T1: giao diện | Kiểm chức năng đạt trên Chrome headless | Mở file HTML tự vào T012/thẻ 3, có 40 mã/bằng chứng; tải lại giữ chỉnh tay và fixes; nhóm khác không nhận nhầm bản T012. Việc đánh giá LiDAR để chốt nguyên nhân vẫn chưa hoàn tất |
| T2: tái lập | Hoàn thành tính toán và báo cáo | `ket-qua/metrics_repro.md`: 5683/6816 → 5438/6816; IDSW 49 → 94; số đếm khớp công bố, tỉ lệ khớp sau làm tròn |
| T3: cắt lát/thời gian | Hoàn thành tính toán và báo cáo | `ket-qua/slices.md`: 18 dòng phân lát (17 có mẫu), thời gian từng sequence, khoảng đứt và cụm track miss |
| T4: mẫu 40 | Đã tạo và kiểm bằng mã | `ket-qua/sample40.json`: T012, v2, IoU 0.3, đúng 40 mã/thứ tự của hàm HTML; 16 id, 14 miss, 4 cls, 4 size, 2 fp |
| T4: nguyên nhân | Bản nhóm 40/40; P1 đã rà/phản biện số liệu phần mình | MDL 18, LBL 7, SNS 12, PRC 3 theo bản nhóm. P1 có 5 đề xuất đổi mã riêng và phản biện 8 ca của Khôi; chờ thống nhất và kiểm trực quan |
| T5: sửa nhãn | Đã nhận bản P3 từ main, kiểm định dạng đạt | `fixes.csv` có 30/30 thao tác hợp lệ theo đúng thứ tự bằng bộ kiểm HTML; căn cứ được P3 nêu trong báo cáo cá nhân. Chưa xác nhận tag nộp hoặc điểm coach |
| T6: báo cáo/trọng số/quyết định | Đã có số liệu và tổng hợp triage tạm | Báo cáo đã thêm đếm mã tạm/mẫu số 40, giới hạn và cách kiểm gợi ý AI; còn xác minh nguyên nhân, rà căn cứ sửa với P3, slide, đóng góp cá nhân của các thành viên còn lại và quyết định cuối |
| Git/LMS/coach | Chưa nộp, chưa xác minh bên ngoài | Chưa tạo tag nộp; chưa kiểm quyền coach, xác nhận thành viên, gửi tệp và nộp LMS |

**HTML đã tự nạp bản nháp T012.** Mở lại `error_triage.html` hoặc bấm **Ctrl+Shift+R** trên trang đang mở. Khi chưa chọn nhóm, trang dùng T012 và mở thẻ 3/episode đầu; nếu đã chọn nhóm khác, trang giữ nhóm đó, bạn chọn T012 để xem bản nháp.

1. Bản nháp bổ sung những mục trống và lưu vào trình duyệt; các mục đã có nguyên nhân hoặc bằng chứng được giữ nguyên. Banner ở thẻ 3 cho biết số mục bổ sung và số mục giữ lại. Câu trả lời đang làm dở vẫn cần tự hoàn thiện nếu thiếu mã/số liệu.
2. Nguồn bản nháp là `ket-qua/triage.json`; dữ liệu cho trình duyệt nằm trong `local/triage_draft.js`, được Git bỏ qua. Sau khi sửa JSON trên máy, chạy `.venv/bin/python local/sync_triage_browser.py` rồi tải lại trang; các mục đã lưu trong trình duyệt vẫn được bảo toàn.
3. Nút **Nhập triage.json** vẫn dùng được; khi nhập thủ công, công cụ giữ mục cũ nếu xung đột và báo danh sách để rà. Các chức năng này đều đã được kiểm bằng mã.
4. Cả 40 mã hiện theo bản Khôi/P2 trên main và vẫn là đề xuất. P1 đã rà số liệu #1–8, phản biện số liệu #9–16; Khôi chưa xác nhận hợp nhất và chưa kiểm BEV để chốt nguyên nhân. Danh sách mức hỗ trợ trong `local/triage_review.md` thuộc bản nháp AI cũ, không dùng làm đánh giá cho bản mới; cần rà lại 40 mục trước khi xuất bản cuối.
5. Với LBL đã xác minh LiDAR, làm T5 theo phần 6. Việc gửi coach, mốc nộp và tag chưa được xác nhận.

Phép đo đã dùng: v1/v2 trên cùng hộp-frame, đối chiếu ID ở hai lần khớp, số điểm/khoảng cách, biến động kích thước/hướng/chuyển động sau bù ego, mức chồng hình học v1/v2 của fp và cụm lỗi quanh khoảng đứt. Không dùng nhãn chuẩn hoặc nguồn dữ liệu khác. Trọng số/ngưỡng mô tả trong helper là quy tắc lập giả thuyết, chưa được hiệu chỉnh bằng đáp án coach.

Bằng chứng kiểm định dạng/nhập: `node local/check_triage_import.cjs`; kiểm trình duyệt thật: `.venv/bin/python local/check_auto_triage_browser.py` (đã chạy đạt bằng Chrome headless). Mã đo/sinh bản nháp: `local/draft_triage.py`, `local/build_triage_draft.py`; các helper và hồ sơ rà giữ trong `local/`, được Git bỏ qua; bộ sinh nháp cũ không được dùng để ghi đè bản triage của Khôi trên main. File xuất theo đúng schema của UI; độ đúng mã nguyên nhân chưa được xác nhận. Giữ ảnh và dữ liệu từng hộp trong phạm vi được lớp duyệt theo `RULES.md`.


## Phần Quang/P1 · tiến độ và việc tiếp theo

- [x] T2–T3: đủ báo cáo, tử số/mẫu số, giao thức, độ nhạy, lát/thời gian và số liệu trọng số. Sửa cách làm tròn ngoài khoảng đứt thành 200/5739 = 3,48 điểm phần trăm.
- [x] Rà số liệu đủ #1–8, xuất `local/triage_quang_1_8.json` và `local/ra_soat_quang_1_8.md`; đề xuất MDL 6/8, LBL 1/8, PRC 1/8. Có 5 bất đồng so bản nhóm, mỗi ca có giả thuyết/phép kiểm. File nhóm giữ để Khôi xử lý.
- [x] Phản biện số liệu 8 ca #9–16 của Khôi, ghi từng ý kiến/bằng chứng/phép kiểm tại `local/phan_bien_khoi_9_16.md`; chưa ghi nhận trao đổi trực tiếp hoặc Khôi chấp nhận.
- [x] Kiểm độc lập tác động 30 sửa P3 trong RAM: TP giữ 5683/5438, nhãn 6816→6771, recall 83,93%/80,31%, IDSW 44/89; không sửa gói đầu vào và không coi là điểm coach. Kết quả tổng hợp trong `ket-qua/metrics_repro.md`, helper/kết quả chi tiết ở `local/audit_quang.py` và `local/audit_quang.json`.
- [x] Hoàn thiện `report/team/2A202603056_NguyenVietQuang.md` từ số liệu thực đo, nêu AI hỗ trợ và giới hạn; chuẩn bị `local/ban_giao_quang_cho_manh.md`.
- [x] Soạn đủ 3 câu trong `local/exit_ticket_2A202603056.md`; ví dụ đếm episode so với lượt episode-frame lấy từ bản triage nhóm hiện tại, chưa gửi.
- [ ] Khôi đối chiếu 5 bất đồng, xử lý phản biện và xác minh các ca thiếu chứng cứ; Manh xác nhận nhận số liệu. Các file `local/` chỉ có trên máy này, được Git bỏ qua; chia sẻ qua kênh nội bộ lớp đã duyệt khi cần.
- [ ] Quang đọc lại báo cáo/exit ticket, tham gia trình bày/chất vấn, gửi exit ticket và tự nộp URL repo trên LMS theo mục/hạn lớp xác nhận.

PR #1 đã được hợp nhất vào main tại `8f9d41a`; phần bổ sung P1 tiếp tục trên nhánh `2A202603056`, không tự coi là đã được nhập vào main hay đã nộp coach.

## 0. Chốt mục tiêu, người phụ trách và mốc giờ

- [ ] Cả nhóm đọc quy định dữ liệu trong `RULES.md` và yêu cầu nộp trong `SUBMISSION.md`.
- [x] Đã ghi thống nhất mã **T012** trong `TEAM.md`, `PHAN_CONG_LAB_T012.md` và kế hoạch này.
- [ ] Dùng cùng mã T012 trong lệnh lấy mẫu và giao diện; giữ nguyên đến cuối buổi.
- [x] Đã ghi mục tiêu theo đề bài: tái lập v1/v2, phân tích lát, phân loại 40 episode theo bằng chứng, sửa tối đa 30 thao tác, rồi quyết định Release / Hold / Rework.
- [x] Đã có danh sách 5 thành viên, vai trò, người dẫn và mốc giờ trong `TEAM.md`, `PHAN_CONG_LAB_T012.md`; đã đối chiếu hai file khớp nhau.
- [ ] Thường theo dõi các mốc trong bảng; người dẫn chịu trách nhiệm bàn giao đúng đường dẫn.

| Phần / thời gian | Người dẫn | Đầu ra / điều kiện hoàn thành |
| --- | --- | --- |
| Chuẩn bị trước buổi; T1, phút 0–10 | Thường, cả nhóm | Dữ liệu và môi trường sẵn sàng, `TEAM.md` đúng |
| T2, phút 10–30 | Quang | `ket-qua/metrics_repro.md` |
| T3, phút 30–45 | Quang | `ket-qua/slices.md` |
| T4, phút 45–90 | Khôi, cả nhóm | `ket-qua/triage.json`, `ket-qua/sample40.json`; gửi qua kênh coach quy định |
| T5, phút 90–110 | Giang; Thường phối hợp nộp | `ket-qua/fixes.csv`, tag `fixes-d28` đã push |
| T6, phút 110–135 | Manh; từng người viết báo cáo cá nhân | Báo cáo, quyết định, slide, đủ báo cáo cá nhân; tag `nop-d28` và nhánh nộp đã push |
| Trình bày, phút 135–175 | Cả nhóm | 6 phút trình bày + 2 phút chất vấn nếu lớp có 5 nhóm |
| Exit ticket, phút 175–180 | Từng thành viên | Gửi 3 câu trả lời theo kênh coach thông báo |

## 1. Riêng phần Lapcoat: lấy file gì, đặt ở đâu, kiểm thế nào

- [x] Đã đối chiếu mã nguồn và kiểm gói thực tế: đủ 32 file bắt buộc, 5 file tùy chọn, nạp dữ liệu đúng đường dẫn; không có tệp ngoài danh sách.

### 1.1. Xác định đúng gói cần tải

**Gói đã nhận là `student_pack.zip` do người dùng cung cấp ở gốc repo (6.587.900 byte).** Đã giải nén đúng cấu trúc và kiểm đạt. Repo vẫn không ghi URL Lapcoat hoặc mã phiên bản do coach công bố; nguồn/phiên bản dùng chung của cả nhóm cần người trong nhóm xác nhận.

- [ ] Trên máy nhóm được lớp cho phép, đăng nhập Lapcoat và mở tài nguyên của bài **Day 28 / T12 · Triage** theo thông báo của coach.
- [x] Đã xác minh file `student_pack.zip` chứa student pack với 5 sequence, dự đoán v1/v2 và dữ liệu trình duyệt đúng đặc tả.
- [ ] Kiểm đúng phiên bản gói được coach giao cho lớp; mọi thành viên dùng cùng một bản.
- [ ] Nếu không thấy gói hoặc có nhiều bản không rõ dùng bản nào, hỏi coach tên/link chính xác; không dùng một gói khác để thay thế.
- [x] Người dùng đã tải gói; đã tìm thấy `student_pack.zip` ở gốc repo và xác nhận file nén được Git bỏ qua.
Gói hiện tại là ZIP đầy đủ nên không áp dụng nhánh tải file rời; bảng 1.3 vẫn là danh sách đối chiếu cấu trúc.

### 1.2. Nơi giải nén chính xác

Gốc repo hiện tại là:

```text
/data/Home/AI20K/lab/lab28/K5-L2A-Day28-T12-Triage-Student/
```

Thư mục dữ liệu cần nằm tại:

```text
/data/Home/AI20K/lab/lab28/K5-L2A-Day28-T12-Triage-Student/student_pack/
```

- [x] Đã kiểm danh sách và đường dẫn trong ZIP trước khi giải nén: có thư mục gốc `student_pack/`, không có đường dẫn vượt thư mục hoặc liên kết tượng trưng.
- [x] ZIP chứa sẵn `student_pack/`; đã giải nén vào **gốc repo**, không ghi đè thư mục có sẵn.
Trường hợp ZIP không có thư mục gốc không áp dụng cho gói đã nhận. Với gói khác, chỉ tạo `student_pack/` trước nếu file nén chứa các file dữ liệu ngay ở cấp đầu.
- [x] Đã kiểm `student_pack/` nằm cùng cấp với `error_triage.html`, `check_setup.py` và `evalkit/`.
- [x] Đã kiểm không bị lồng `student_pack/student_pack/` và không đặt dữ liệu vào `docs/`, `evalkit/`, `templates/`, `ket-qua/`.
- [x] Giữ nguyên tên/đuôi file từ gói; các sequence có đúng tên `sequence_01` đến `sequence_05`.

Cấu trúc đích; các sequence 02–05 cần cùng bộ file như sequence 01:

```text
K5-L2A-Day28-T12-Triage-Student/
├── error_triage.html
├── check_setup.py
├── evalkit/
├── local/                         # bản nén / bản xuất tạm nội bộ, nếu cần
├── student_pack/                  # dữ liệu tải từ Lapcoat, không commit
│   ├── model_report.json
│   ├── triage_data.js
│   ├── sequence_01/
│   │   ├── labels.csv
│   │   ├── predictions.csv
│   │   ├── predictions_v1.csv
│   │   ├── support.csv
│   │   ├── ego.json
│   │   ├── bev_points.js
│   │   └── bev_points.json        # tùy chọn theo mã kiểm gói
│   ├── sequence_02/              # cùng 6 file bắt buộc; JSON BEV nếu được phát
│   ├── sequence_03/              # như sequence_02
│   ├── sequence_04/              # như sequence_02
│   └── sequence_05/              # như sequence_02
├── ket-qua/                       # kết quả do nhóm tự tạo
└── report/team/                   # báo cáo nhóm và cá nhân
```

### 1.3. Danh sách từng file cần có

Trong bảng, `sequence_0N` phải thay bằng lần lượt `sequence_01`, `sequence_02`, `sequence_03`, `sequence_04`, `sequence_05`. Ví dụ, `labels.csv` của sequence 03 phải ở `student_pack/sequence_03/labels.csv`, không gom CSV của cả 5 sequence vào một thư mục.

| File từ gói Lapcoat | Số lượng | Đường dẫn đích tính từ gốc repo | Dùng để / nội dung cần có |
| --- | ---: | --- | --- |
| `model_report.json` | 1, bắt buộc | `student_pack/model_report.json` | Thẻ báo cáo v1/v2, giao thức và số liệu công bố để đối chiếu |
| `triage_data.js` | 1, bắt buộc | `student_pack/triage_data.js` | Dữ liệu trình duyệt: báo cáo, 5 sequence, episode; khai báo `window.D28` |
| `labels.csv` | 5, bắt buộc | `student_pack/sequence_0N/labels.csv` | Nhãn đang được đánh giá; cột `frame,timestamp,track_id,x,y,z,l,w,h,yaw,cls` |
| `predictions.csv` | 5, bắt buộc | `student_pack/sequence_0N/predictions.csv` | Dự đoán **v2**; cột `frame,timestamp,pred_id,x,y,z,l,w,h,yaw,cls,score` |
| `predictions_v1.csv` | 5, bắt buộc | `student_pack/sequence_0N/predictions_v1.csv` | Dự đoán **v1**, cùng bộ cột với dự đoán v2 |
| `support.csv` | 5, bắt buộc | `student_pack/sequence_0N/support.csv` | Cột `src,frame,id,n_points,dist`; số điểm và khoảng cách của nhãn/dự đoán |
| `ego.json` | 5, bắt buộc | `student_pack/sequence_0N/ego.json` | Mốc thời gian `timestamps_ms`, biến đổi `T`; `null` giữa sequence thể hiện khoảng đứt |
| `bev_points.js` | 5, bắt buộc | `student_pack/sequence_0N/bev_points.js` | Điểm LiDAR cho trình xem; khai báo `window.D28_PTS` theo sequence |
| `bev_points.json` | Tối đa 5, tùy chọn | `student_pack/sequence_0N/bev_points.json` | Bản JSON của điểm BEV; lấy kèm nếu coach phát, không thay thế file `.js` |

Theo `PACK_REQUIRED_FILES` và `PACK_OPTIONAL_FILES` trong [evalkit/core.py](evalkit/core.py), bộ tối thiểu là **32 file bắt buộc**: 2 file ở gốc gói + 6 file × 5 sequence. Nếu có đủ 5 file `bev_points.json` thì tổng là **37 file**. [check_setup.py](check_setup.py) kiểm cấu trúc này và tính đồng bộ của dữ liệu.

- [x] Có đủ hai file gốc `model_report.json`, `triage_data.js`, đã kiểm đồng bộ báo cáo.
- [x] `sequence_01/` có đủ 6 file bắt buộc và file `bev_points.json` tùy chọn.
- [x] `sequence_02/` có đủ 6 file bắt buộc và file `bev_points.json` tùy chọn.
- [x] `sequence_03/` có đủ 6 file bắt buộc và file `bev_points.json` tùy chọn.
- [x] `sequence_04/` có đủ 6 file bắt buộc và file `bev_points.json` tùy chọn.
- [x] `sequence_05/` có đủ 6 file bắt buộc và file `bev_points.json` tùy chọn.
- [x] Đã giữ cả 5 file `bev_points.json` từ gói, cùng 5 file `bev_points.js`; không đổi đuôi hay tạo dữ liệu thay thế.
- [x] Đã kiểm 5 sequence × 60 frame, frame CSV nằm trong 0–59, số frame ego/BEV/giao diện đồng bộ.
- [x] Kết quả ở `ket-qua/`, helper/số tổng hợp trung gian ở `local/`; bộ kiểm xác nhận không có tệp hoặc thư mục lạ trong `student_pack/`.
- [ ] Nếu bộ kiểm báo tệp lạ, dừng và báo coach theo `RULES.md`; không tự xóa tệp lạ để bỏ qua cảnh báo, không dùng nhãn chuẩn từ nguồn khác.

### 1.4. Kiểm sau khi tải và cách xử lý lỗi

Chạy từ **gốc repo**, sau khi cài phụ thuộc ở phần 2:

```bash
python check_setup.py
python -m evalkit --metrics sequence_01
```

- [x] Đã chạy `check_setup.py` và `--metrics sequence_01`: bộ kiểm in **Sẵn sàng.**, CLI in được chỉ số sequence 01.
- [ ] Mở `error_triage.html` tại gốc repo bằng trình duyệt; thẻ 1 có báo cáo, thẻ 2 có bản đồ nhiệt, thẻ 3 xem được điểm LiDAR.
- [ ] Nhập **T012**, bấm **Lấy mẫu 40 episode** và kiểm giao diện có đủ 40 mục.
- [x] Đã kiểm Git bỏ qua cả 37 file dữ liệu, `student_pack.zip` và helper trong `local/`; các mục này không được Git theo dõi. Lệnh mẫu dưới cũng kiểm đạt:

```bash
git check-ignore student_pack/model_report.json student_pack/triage_data.js student_pack/sequence_01/labels.csv
```

| Hiện tượng | Cần kiểm / xử lý |
| --- | --- |
| `không thấy thư mục student_pack` | Kiểm đường dẫn ở phần 1.2; thường do chưa giải nén hoặc lồng thêm một cấp thư mục |
| `Chưa thấy dữ liệu` / thiếu `triage_data.js` | Kiểm `student_pack/triage_data.js` nằm cạnh đúng trang HTML đang mở, tải lại trang |
| Có bảng lỗi nhưng không có điểm LiDAR | Kiểm `bev_points.js` của sequence đang xem và ô bật hiển thị điểm; chỉ có `.json` là chưa đủ |
| Báo thiếu file, sai cột CSV hoặc frame không đồng bộ | Kiểm gói tải có đầy đủ/đúng phiên bản; báo coach nếu gói chính thức vẫn lỗi |
| Python đọc được dữ liệu nhưng HTML không đọc được | `--pack` và `D28_PACK` chỉ điều khiển Python; HTML luôn đọc đường dẫn tương đối `student_pack/` cạnh nó |
| Mẫu Python và giao diện khác nhau | Kiểm cùng gói, mã T012, v2, IoU 0.3; nếu vẫn lệch, báo coach về sự không đồng bộ của gói |

**Phân biệt file tải và file tự làm:** `triage.json`, `sample40.json`, `fixes.csv`, báo cáo, quyết định và slide là **đầu ra nhóm tạo trong buổi lab**, đặt ở phần 10; không phải file cần xin trên Lapcoat. Công cụ `error_triage.html`, `evalkit/`, template và hướng dẫn đã có trong repo. Phần bắt buộc không yêu cầu tải PandaSet, dữ liệu LiDAR thô `.bin`/`.pcd` hay xuất annotation từ CVAT; phần nâng cao được mô tả riêng ở phần 9.

## 2. Chuẩn bị môi trường và hồ sơ · T1, hoàn tất trước phút 10

Người dẫn: **Thường**. Cả nhóm kiểm trên máy sẽ dùng làm bài.

- [ ] Xác nhận repo nhóm, owner và quyền truy cập theo phương án Key Coach đã công bố; kiểm coach đọc được repo trước mốc nộp.
- [x] Đã kiểm `TEAM.md` có đúng 5 thành viên, MSSV, vai trò và mã T012; các thông tin khớp `PHAN_CONG_LAB_T012.md`.
- [x] Môi trường hiện tại có Python **3.11.18** và NumPy **2.4.6**, đáp ứng `requirements.txt`; import `evalkit` và `python -m evalkit --help` chạy thành công.
- [x] Đã tạo `.venv/` bằng `--system-site-packages`, dùng NumPy sẵn có; `pip install --no-index -r requirements.txt` xác nhận phụ thuộc đã đáp ứng và CLI chạy được trong môi trường này. Các lệnh đã thực hiện trên Bash/Linux:

```bash
python --version
python -m venv --system-site-packages .venv
source .venv/bin/activate
python -m pip install --no-index -r requirements.txt
python -m evalkit --help
```

- [x] Đã chạy `.venv/bin/python -m pytest -q tests` sau khi có dữ liệu: **9 passed**, không bỏ qua test; gồm kiểm tái lập công bố và tính ổn định của mẫu.
- [x] Đã chạy `.venv/bin/python check_setup.py` sau giải nén: trả mã 0, in **Sẵn sàng.**
- [x] Đã hoàn thành giải nén/kiểm gói bằng Python trong `.venv/`; phụ thuộc hiện có đáp ứng `numpy>=1.24`. Phần xem giao diện bằng trình duyệt vẫn chờ người thao tác.
- [ ] Mở `docs/lab-day28.html` để đọc bài; mở **`error_triage.html` ở gốc repo** để làm bài.
- [x] Đã sao chép các template theo bảng thành bản nháp cho T012, tạo đủ 5 báo cáo cá nhân với họ tên/MSSV/vai trò/phân công, điền mã nhóm trong báo cáo nhóm. Template gốc giữ nguyên; số đo, đóng góp cá nhân và kết luận thực hành chưa được điền.

| Nguồn trong repo | Bản làm việc / nộp |
| --- | --- |
| `templates/metrics_repro.md` | `ket-qua/metrics_repro.md` |
| `templates/slices.md` | `ket-qua/slices.md` |
| `templates/decision.md` | `ket-qua/decision.md` |
| `templates/individual_report.md` | Mỗi người một file trong `report/team/`, theo phần 7.3 |
| `report/team/group_report.md` | Điền ngay tại chỗ |

- [ ] Dùng `templates/triage.json` và `templates/fixes.csv` để hiểu định dạng; tạo bản nộp bằng chức năng xuất của công cụ. Xóa/thay mọi dòng minh họa nếu tự soạn file.
- [ ] Chốt cách chuyển các bản xuất nội bộ cho Khôi và Giang; xuất tệp thường xuyên vì localStorage chỉ nằm trong trình duyệt/máy đang dùng.

**Hoàn thành T1 khi:** mã nhóm và vai trò đúng, bộ kiểm báo sẵn sàng, Python và trình duyệt đều đọc được gói.

## 3. Tái lập chỉ số v1/v2 · T2, phút 10–30

Người dẫn: **Quang**. Đầu ra: `ket-qua/metrics_repro.md`.

- [x] Đã chạy hai lệnh gốc v1/v2 và ghi nguyên văn lệnh, số đo vào `ket-qua/metrics_repro.md`:

```bash
python -m evalkit --metrics all --v1
python -m evalkit --metrics all
```

- [x] Đã ghi bảng gộp và từng sequence cho cả v1/v2, gồm TP, tổng hộp nhãn/dự đoán, recall, precision, IDSW, Frag.
- [x] Đã đối chiếu giao thức với gói thật và ghi vào báo cáo: BEV IoU ≥0.3, khớp tham lam không xét class, cộng tử số/mẫu số; không thêm ngưỡng score.
- [x] Đã ghi tử số/mẫu số: recall 5683/6816 → 5438/6816, precision 5683/5869 → 5438/5673; đủ số đếm theo sequence.
- [x] Đã báo IDSW 49 → 94 và Frag 207 → 225 bằng số đếm, nêu đúng cách đếm trong báo cáo.
- [x] Đã đối chiếu model_report của gói: TP, hộp nhãn/dự đoán, IDSW, Frag khớp chính xác; tỉ lệ chỉ lệch phần làm tròn, dưới 0,005 điểm phần trăm.
- [x] Đã tính chênh lệch theo điểm phần trăm; recall giảm 3,5945 điểm, TP giảm 245, IDSW tăng 45, Frag tăng 18; bảng báo cáo có chênh với công bố.
- [x] Đã chạy IoU 0.5 và cách đếm IDSW liền kề cho cả v1/v2, ghi riêng kết quả; mỗi thử nghiệm chỉ đổi một yếu tố:

```bash
python -m evalkit --metrics all --v1 --iou 0.5
python -m evalkit --metrics all --iou 0.5
python -m evalkit --metrics all --v1 --consecutive-idsw
python -m evalkit --metrics all --consecutive-idsw
```

- [x] Đã giữ IoU 0.3/cách đếm công bố làm mốc chính; IoU 0.5 và IDSW liền kề chỉ là phép kiểm độ nhạy.
- [x] Đã giải thích sai khác làm tròn và độ nhạy; không còn chênh lệch đếm chưa giải thích được. Số liệu đã có trong báo cáo để Manh sử dụng.
- [ ] Manh/người phụ trách xác nhận đã nhận số liệu; chưa xác minh việc bàn giao ngoài repo.

**Hoàn thành T2 khi:** đủ v1/v2, gộp/từng sequence, tử số/mẫu số, giao thức và giải thích chênh lệch.

## 4. Cắt lát và phân tích theo thời gian · T3, phút 30–45

Người dẫn: **Quang**. Đầu ra: `ket-qua/slices.md`.

- [x] Đã tính bằng API `load_seq`, `match_all`, `summarize` qua helper nội bộ `local/measure_day28.py`; chỉ xuất số tổng hợp.
- [x] Đã tính 18 dòng phân lát, trong đó 17 có mẫu, bao phủ khoảng cách, class, số điểm, thời gian và khoảng đứt trong `ket-qua/slices.md`:

| Chiều phân tích | Cách làm / lưu ý |
| --- | --- |
| Khoảng cách | Dùng tâm **hộp nhãn**, khoảng cách BEV `hypot(x, y)`; có thể chia `<10 m`, `10–<30 m`, `≥30 m`, ghi rõ biên |
| Class | Dùng class nhãn 1–5; có ít nhất lát class 5 như template; ý nghĩa mã class theo hướng dẫn Ngày 24 |
| Số điểm LiDAR | Ghép `support.csv` theo `src=label`, `frame`, `track_id`; có lát `<8 điểm`; không coi dòng thiếu hỗ trợ là 0 điểm |
| Vị trí trong sequence | Có thể chia đầu 0–19, giữa 20–39, cuối 40–59; dùng cùng định nghĩa cho v1/v2 |
| Gần khoảng đứt | Lấy từ `ego.json`/`seq["gaps"]`, so với vùng xa khoảng đứt và các track lỗi đồng thời |

- [x] Đã kiểm v1/v2 dùng cùng nhãn/frame/ID/hộp/class; tử số dùng `lab_match >= 0`, mẫu số là hộp nhãn trong lát. Năm chiều phân hoạch đều cộng đúng TP/mẫu số gộp.
- [x] Đã ghi tỉ lệ (a/b) cho cả hai bản; hàng thiếu support có 0/0 được ghi không có mẫu, không coi là 0% recall; mọi lát có mẫu ở bảng chính đều có ít nhất 30 hộp.
- [x] Đã tính lát gần đứt theo [g−2,g+1], giới hạn 0–59: v1 968/1077, v2 923/1077; có so sánh vùng ngoài cửa sổ và từng sequence.
- [x] Đã chỉ ra class 5 giảm mạnh nhất (441/522 → 231/522, −40,23 điểm); lát <8 điểm thấp ở cả hai bản (73/888 → 71/888), chỉ mất 2 lượt khớp.
- [x] Đã tính đầu/giữa/cuối, khoảng đứt và cụm ≥5 track miss đồng thời theo frame; mọi tỉ lệ có mẫu số, có phân tích từng sequence và giới hạn suy luận.
- [x] Đã ghi phát hiện, khuyến nghị kiểm T4 và giới hạn trong `slices.md`/báo cáo nhóm; chưa quy nguyên nhân cuối chỉ từ một lát.
- [ ] Khôi và Manh xác nhận nhận các phát hiện để làm T4/T6; chưa xác minh việc bàn giao ngoài repo.

**Hoàn thành T3 khi:** có đủ lát với a/b, so sánh v1/v2, phân tích thời gian và lát làm thay đổi kết luận chung.

## 5. Phân loại 40 episode · T4, phút 45–90

Người dẫn: **Khôi**. Đầu ra: `ket-qua/sample40.json`, `ket-qua/triage.json`.

### 5.1. Tạo và chia mẫu cố định

- [x] Đã chạy từ gốc repo, giữ mặc định v2/IoU 0.3 và mã T012:

```bash
python -m evalkit --sample T012
```

- [x] Đã kiểm `ket-qua/sample40.json`: group_code T012, version v2, iou 0.3, 40 mã không trùng trong 1009 episode toàn gói.
- [x] Đã dùng Node chạy đúng hàm lấy mẫu trích từ `error_triage.html`: toàn bộ 40 mã và thứ tự trùng Python. Kiểm giải mã đủ 300 frame BEV; hiển thị và thao tác trình duyệt còn chờ kiểm.
- [ ] Trên giao diện nhập T012, lấy mẫu, xuất `sample40.json`; đối chiếu **đủ mã và đúng thứ tự** với Python trước khi chia việc.
- [x] Đã kiểm phân bố mẫu: 16 id + 4 cls + 4 size = 24 episode cấu trúc, còn 14 miss + 2 fp; mẫu ưu tiên loại lỗi, không suy rộng như mẫu ngẫu nhiên đều.
- [x] Đã ghi phương án chia mỗi người 8 episode và vòng phản biện trong `TEAM.md`, `PHAN_CONG_LAB_T012.md`, khớp bảng dưới.
- [ ] Sau khi tạo/đối chiếu mẫu thật, xác nhận mỗi người đã nhận đúng phần theo **thứ tự trong mẫu T012**, không theo thứ tự sau khi tự lọc/sắp xếp:

| Thành viên | Episode phụ trách | Phản biện ít nhất 5 episode của |
| --- | --- | --- |
| Nguyễn Viết Quang | 1–8 | Khôi |
| Lê Tuấn Khôi | 9–16 | Giang |
| Nguyễn Trường Giang | 17–24 | Manh |
| Phạm Đức Manh | 25–32 | Thường |
| Bùi Thị Thường | 33–40 | Quang |

### 5.2. Checklist cho từng episode

- [x] Đã xác định đúng sequence, phía L/P, track, loại lỗi và danh sách frame cho 40 mục theo sample T012 bằng API; số đo điểm lấy đúng phía của episode.
- [x] Bộ sinh dùng miss/fp/id/cls/yaw/size làm hiện tượng lỗi và chọn MDL/LBL/SNS/PRC bằng nhiều phép đo, không gán nguyên nhân chỉ theo loại lỗi.
- [x] Đã dùng đúng danh sách frame lỗi và khoảng trống ≤2 khi đối chiếu; số frame lỗi được giữ riêng với chiều dài khoảng f0–f1.
- [ ] Xem BEV và các frame trước/sau; kiểm số điểm trung vị/nhỏ nhất, khoảng cách, độ ổn định kích thước/hướng/class, tốc độ đã bù ego, khoảng đứt, score, IoU và episode đồng thời khi có.
- [x] Đã đối chiếu v1/v2 cho 40 mục: khớp trên cùng hộp-frame, ID ở hai lần qua ranh giới, class, kích thước và độ chồng hình học fp; các số thực tế nằm trong evidence. Lệnh tham khảo:

```bash
python -m evalkit --episodes sequence_01
python -m evalkit --episodes sequence_01 --v1
```

- [ ] Thay `sequence_01` bằng sequence của episode đang xét. Nếu thiếu chỉ số trên CLI, xem trường bằng chứng trong giao diện hoặc dùng API; không suy đoán số.
- [x] Đã chọn một mã tạm hợp lệ cho mỗi mục: MDL 18, LBL 7, SNS 12, PRC 3. Chưa coi đây là nguyên nhân đã xác minh.
- [x] Đã viết evidence cho đủ 40 mục, có số đo theo episode, lập luận, nguyên nhân còn có thể xảy ra và phép kiểm tiếp; mỗi câu ghi rõ chưa kiểm trực quan.
- [ ] Nếu dùng nút **Chèn số liệu**, biên tập lại thành lập luận; số đo tự chèn chưa phải kết luận.
- [x] Đã ghi mã tạm và giả thuyết/phép kiểm cho cả 40 mục; các đánh giá mức hỗ trợ của bản nháp AI cũ không áp dụng cho bản nhận từ main, không tạo mã ngoài bốn mã quy định.
- [ ] Chuyển trường hợp nghi LBL có căn cứ cho Giang; phản biện chéo theo bảng và thống nhất với Khôi khi bất đồng.

### 5.3. Hợp nhất và nộp phút 90

- [x] Quang đã xuất riêng #1–8 tại `local/triage_quang_1_8.json`, có hồ sơ rà; chưa ghi đè file cuối nhóm.
- [ ] Các thành viên còn lại xuất phần riêng; chuyển qua kênh nội bộ được lớp duyệt, Khôi hợp nhất và xử lý bất đồng.
- [ ] Khôi nhập lần lượt các bản bằng **Nhập triage.json**. Giao diện giữ mục cũ khi xung đột; đọc danh sách trùng, giải quyết từng mục thủ công.
- [x] Đã kiểm bằng mã: đủ 40 mục, không ngoài mẫu/trùng/sai mã, tất cả evidence có số. Thử đúng hàm nhập HTML nhận đủ 40 và bảo toàn câu trả lời cũ khi xung đột.
- [x] Đã kiểm Chrome headless mở file HTML tự nạp bản nháp, hiển thị “Đã gán 40/40”, “có số 40/40”; giữ chỉnh sửa và fixes khi tải lại, không áp nhầm nhóm.
- [ ] Người dùng tải lại trang đang mở, rà các mục giữ từ trạng thái cũ và xác minh nguyên nhân bằng LiDAR/phản biện.
- [x] Đã tạo bản nháp `ket-qua/triage.json`: mảng 40 đối tượng ep/root_cause/evidence, đúng thứ tự mẫu, các mã đều được ghi rõ là tạm.
- [ ] Sau kiểm trực quan/phản biện, xuất và lưu bản triage cuối; chưa đánh dấu bản nháp là đã nghiệm thu.
- [x] `ket-qua/sample40.json` đã đối chiếu; toàn bộ mã và thứ tự trùng với bản triage nháp.
- [ ] Gửi hai tệp cuối qua kênh nội bộ coach quy định trước phút 90; giữ bản trong repo nhóm theo quyền đã xác nhận.
- [x] Đã đưa bảng đếm mã tạm/mẫu số 40 và giới hạn vào báo cáo nhóm; hồ sơ rà có phép kiểm từng mục.
- [ ] Manh/Khôi xác nhận nhận kết quả, phản biện và xuất bản cuối; việc bàn giao/gửi ngoài repo chưa được xác nhận.

**Hoàn thành T4 khi:** đúng mẫu T012, đủ 40 mục hợp lệ có số, đã phản biện và đã gửi hai tệp đúng kênh.

## 6. Sửa nhãn có bằng chứng · T5, phút 90–110

Người dẫn: **Giang**. Thường phối hợp người có quyền Git để nộp. Đầu ra: `ket-qua/fixes.csv`.

- [x] Đã nhận `fixes.csv` và báo cáo P3 hoàn thiện từ main (PR #2); kiểm đủ 30 thao tác, 0 dòng lỗi bằng chính `checkFixRows`/`parseFixCsv` của HTML. Giữ nguyên báo cáo P3; việc nộp một lần/tag và chấm chất lượng vẫn chờ xác nhận.

- [ ] Chọn các lỗi nhãn đã xác nhận bằng điểm LiDAR; ưu tiên thao tác có căn cứ rõ trong giới hạn 30, không cần dùng hết 30 dòng.
- [ ] Thực hiện ở thẻ 4 của `error_triage.html`; chọn **track nhãn**, không dùng ID dự đoán thay cho nhãn.
- [ ] Ghi căn cứ bằng số cho từng thao tác và chuyển sang phần **Căn cứ sửa nhãn** trong báo cáo nhóm. Cột ghi chú của giao diện **không được xuất vào CSV**.
- [ ] Dùng đúng header `op,seq,track,a1,a2,a3,a4`; mọi thao tác hiện có đều để `a4` trống. Chọn tham số theo bảng:

| `op` | `track` | `a1` | `a2` | `a3` | Phạm vi / điều kiện |
| --- | --- | --- | --- | --- | --- |
| `delete_label` | Track nhãn | Frame từ | Frame đến | Trống | Xóa các hộp của track trong khoảng, gồm hai đầu |
| `set_size` | Track nhãn | l | w | h | Đơn vị m; áp dụng toàn track |
| `set_yaw` | Track nhãn | Frame | Yaw radian | Trống | Chỉ frame đó; không nhập độ thay radian |
| `set_class` | Track nhãn | Class 1–5 | Trống | Trống | Áp dụng toàn track |
| `merge` | Track giữ | Track gộp vào | Trống | Trống | Hai track tồn tại và không có frame chung |
| `split` | Track cần tách | Frame tách | Trống | Trống | Phải còn hộp ở cả trước và từ frame tách trở đi |

- [ ] Kiểm các dòng từ trên xuống: frame nguyên 0–59 và có hộp phù hợp; l/w/h >0 và ≤25 m; yaw trong ±2π radian; class nguyên 1–5.
- [ ] Với `split`, ID mới là **30000 + số thứ tự dòng**, tính từ 1. Thêm, xóa hoặc đổi thứ tự dòng trước đó có thể đổi ID mới; kiểm lại mọi dòng sau.
- [ ] Với `merge` hoặc xóa hết track, kiểm các dòng sau không còn tham chiếu ID đã mất.
- [ ] Sửa hết dòng báo lỗi trước khi xuất; không bấm tiếp qua cảnh báo để nộp dòng không hợp lệ.
- [ ] Kiểm tối đa **30 dòng thao tác, không tính header**; không sửa nhãn để ép khớp dự đoán v2, không ghi đè CSV đầu vào.
- [ ] Xuất đúng `ket-qua/fixes.csv`; lỗi không sửa được bằng sáu thao tác thì ghi khuyến nghị trong báo cáo.
- [ ] Thực hiện mốc Git phút 110 ở phần 8.1; đây là **một lần nộp/chấm**, coach chỉ trả kết quả tổng hợp.

**Hoàn thành T5 khi:** CSV đúng định dạng, ≤30 thao tác hợp lệ có căn cứ, tag `fixes-d28` đã push và kiểm trên repo.

## 7. Báo cáo, quyết định và slide · T6, phút 110–135

Người dẫn: **Manh**. Đầu ra: báo cáo nhóm, 5 báo cáo cá nhân, `decision.md`, `present.pdf`.

### 7.1. Báo cáo nhóm và recall có trọng số

- [x] Đã cập nhật báo cáo nhóm với recall, phát hiện T2–T3, phép tính trọng số và đề xuất Hold tạm; phần nguyên nhân và căn cứ sửa còn chờ T4–T5.
- [ ] Điền `report/team/group_report.md` tại chỗ, thay tên nhóm bằng T012; giữ báo cáo khoảng một trang theo yêu cầu.
- [x] Đã ghi kết luận số liệu: recall 83,38% → 79,78%, 245 lượt khớp bị mất, IDSW 49 → 94; chưa khẳng định nguyên nhân gốc.
- [x] Đã đếm mã tạm MDL/LBL/SNS/PRC = 18/7/12/3, tổng 40, ghi rõ đây là bản nháp chưa kiểm trực quan hoặc chấm đúng.
- [ ] Cập nhật bảng đếm theo bản cuối sau xác minh/phản biện, giữ rõ mẫu số và giới hạn.
- [x] Đã nêu mẫu v2 ưu tiên loại lỗi, có thể chồng hộp/frame; chưa đủ chứng cứ quy 245 lượt suy giảm cho MDL/LBL/SNS/PRC.
- [ ] Mỗi phát hiện có nguyên nhân, bằng chứng số, khuyến nghị và ưu tiên; đưa căn cứ sửa nhãn theo số thứ tự dòng CSV vào báo cáo.
- [x] Đã chọn rõ w1=w2=w3=w4=1, w5=2 để kiểm độ nhạy khi ưu tiên class giảm mạnh nhất; ghi lý do chọn sau khi xem lát và giới hạn về ý nghĩa mức nguy hại sản phẩm. Cùng trọng số/nhãn/khớp cho v1/v2.
- [x] Đã tính recall trọng số: v1 6124/7338 = 83,46%, v2 5669/7338 = 77,26%; giảm 6,20 điểm so với 3,59 điểm thường. IDSW báo riêng 49 → 94. Công thức:

```text
Recall_trong_so = tổng w[class_nhãn] của các hộp nhãn đã khớp
                 / tổng w[class_nhãn] của mọi hộp nhãn
```

- [x] Báo cáo hiện chỉ có số tổng hợp; chưa có điểm chất lượng nhãn coach trả nên không tự khẳng định mức cải thiện sau sửa.

### 7.2. Quyết định và trình bày

- [x] Đã ghi đề xuất **Hold tạm** từ T2–T3 trong `ket-qua/decision.md`, có lý do số liệu và điều kiện xem lại; quyết định cuối và tiêu chí chấp nhận còn cần nhóm xác nhận sau T4–T5.

- [ ] Hoàn thiện `ket-qua/decision.md`: chọn Release / Hold / Rework cho v2 và đối tượng dữ liệu liên quan; mỗi quyết định có số liệu, điều kiện và việc tiếp theo/người phụ trách.
- [ ] Kiểm quyết định nhất quán với các lát, mẫu nguyên nhân và giới hạn bằng chứng; Hold hợp lệ khi cần thêm phép đo.
- [ ] Tạo **`ket-qua/present.pdf` gồm 5 slide**: (1) giả thuyết/phương pháp; (2) tái lập số liệu; (3) các lát; (4) kết quả phân loại và bằng chứng tổng hợp; (5) quyết định/điều kiện.
- [ ] Kiểm PDF mở được, đọc rõ, thống nhất số giữa báo cáo–quyết định–slide; không đưa ảnh chụp BEV/bản đồ nhiệt của dữ liệu lab vào hồ sơ. Nếu cần minh họa, mở công cụ trực tiếp theo quy định lớp.

### 7.3. Báo cáo cá nhân

- [x] Đã tạo đủ 5 bản nháp từ `templates/individual_report.md`, điền họ tên, MSSV, mã T012, vai trò, phần việc và episode được giao theo phân công.
- [ ] Mỗi người xác nhận và bổ sung phần thực tế đã làm, đường dẫn kết quả của mình; phần được giao trong bản nháp chưa chứng minh đã thực hiện.
- [ ] Mỗi báo cáo có một kết quả đã kiểm, cách kiểm và điều đã học; dùng số liệu tổng hợp, không chỉ liệt kê đầu việc.
- [x] Đã có đủ năm file với tên chính xác dưới đây. Báo cáo Quang đã hoàn thiện từ số liệu thực đo; báo cáo Giang đã nhận từ main, các phần khác theo trạng thái trong từng file.
- [x] Quang đã bổ sung việc đã làm, đường dẫn, kết quả đã kiểm, cách kiểm, điều đã học và giới hạn AI; phần thao tác/nộp cá nhân còn để mở.

| Thành viên | Đường dẫn báo cáo cá nhân |
| --- | --- |
| Nguyễn Viết Quang | `report/team/2A202603056_NguyenVietQuang.md` |
| Lê Tuấn Khôi | `report/team/2A202603024_LeTuanKhoi.md` |
| Nguyễn Trường Giang | `report/team/2A202603073_NguyenTruongGiang.md` |
| Phạm Đức Manh | `report/team/2A202603079_PhamDucManh.md` |
| Bùi Thị Thường | `report/team/2A202603136_BuiThiThuong.md` |

- [ ] Thường đối chiếu danh sách hồ sơ ở phần 10, rồi thực hiện mốc phút 135 theo phần 8.2.

**Hoàn thành T6 khi:** đủ báo cáo, trọng số có giải thích, quyết định có điều kiện, PDF và 5 báo cáo cá nhân; tag cuối và nhánh nộp đã push.

## 8. Hai mốc Git và nộp bài

Các lệnh dưới là việc nhóm cần thực hiện khi có hồ sơ thật, trên **cùng nhánh dùng để nộp**. Chỉ stage đường dẫn bài nộp theo `SUBMISSION.md`; `plan.md` là tài liệu theo dõi, không thay cho hồ sơ chấm bài.

### 8.1. Phút 110: nộp fixes một lần

- [ ] Giang và người phụ trách Git kiểm CSV cuối, căn cứ sửa, quyền đọc của coach và nhánh đang dùng.
- [ ] Kiểm trạng thái, stage đúng file; xem cả danh sách và nội dung đã stage để không kèm dữ liệu/tệp ngoài phạm vi:

```bash
git status --short
git add ket-qua/fixes.csv
git diff --cached --name-only
git diff --cached -- ket-qua/fixes.csv
```

- [ ] Khi đã kiểm xong, commit và tạo/push tag; không ghi đè tag đã nộp:

```bash
git commit -m "Submit Day 28 label fixes for T012"
git tag fixes-d28
git push origin fixes-d28
```

- [ ] Mở tag `fixes-d28` trên repo để xác nhận đúng commit/file và coach đọc được. Không nộp lại bản sửa khác dưới cùng tag.

### 8.2. Phút 135: nộp hồ sơ cuối

- [ ] Kiểm đủ file ở phần 10; mọi số đã đối chiếu, không còn nội dung mẫu thay cho kết quả.
- [ ] Stage đúng đường dẫn, tránh `git add .` hoặc ép thêm dữ liệu bị ignore:

```bash
git status --short
git add TEAM.md ket-qua/metrics_repro.md ket-qua/slices.md
git add ket-qua/triage.json ket-qua/sample40.json ket-qua/fixes.csv
git add ket-qua/decision.md ket-qua/present.pdf report/team/group_report.md
git add report/team/2A202603056_NguyenVietQuang.md report/team/2A202603024_LeTuanKhoi.md
git add report/team/2A202603073_NguyenTruongGiang.md report/team/2A202603079_PhamDucManh.md
git add report/team/2A202603136_BuiThiThuong.md
git diff --cached --name-only
```

- [ ] Nếu có phần nâng cao, thêm riêng các file được phép ở phần 9 rồi kiểm lại danh sách stage.
- [ ] Commit, tạo/push tag cuối và push nhánh nộp:

```bash
git commit -m "Submit final Day 28 deliverables for T012"
git tag nop-d28
git push origin nop-d28
git push origin HEAD
```

- [ ] Mở tag `nop-d28` và trang nhánh nộp; kiểm đủ T1–T6, PDF và quyền đọc của coach.
- [ ] Từng thành viên tự nộp URL repo nhóm trên tài khoản LMS/Lapcoat theo mục và hạn giờ GMT+7 do Key Coach xác nhận; repo chỉ ghi quy trình LMS, chưa có link nộp cụ thể.

## 9. Trình bày, exit ticket và nâng cao

### 9.1. Phần bắt buộc, phút 135–180

- [ ] Phân chia người trình bày, luyện trong 6 phút; chuẩn bị 2 phút trả lời nếu lớp dùng lịch 5 nhóm.
- [ ] Trình bày bằng `present.pdf` đã nộp; câu hỏi chất vấn trích ít nhất một con số của nhóm được hỏi. Nếu chưa kiểm, nói rõ và đề xuất phép đo.
- [x] Đã chuẩn bị bản nháp 3 câu cho Quang tại `local/exit_ticket_2A202603056.md`; Quang cần đọc lại và gửi.
- [ ] Mỗi người trả lời đủ 3 câu trong `templates/exit_ticket.md`: phép đo phân biệt LBL/MDL; vì sao dùng episode thay frame kèm ví dụ; kết luận chưa chắc và phép đo bổ sung.
- [ ] Gửi exit ticket qua kênh coach thông báo trong phút 175–180; không mặc định đây là file phải commit.
- [ ] Sau buổi, xử lý bản dữ liệu giải nén theo yêu cầu coach, bao gồm xóa nếu được yêu cầu.

### 9.2. Nâng cao tùy chọn, chỉ làm khi bảo đảm các mốc bắt buộc

- [ ] Phần A (+4): sao chép `templates/cvat_features.md` thành `ket-qua/cvat_features.md`; nêu ít nhất 5 tính năng, mỗi tính năng có vấn đề thực tế kèm số, hành vi mong muốn, ưu tiên/lý do và cách đo trước/sau.
- [ ] Phần B (+6): làm ít nhất 1 tính năng trong A ở `src/tinh-nang/`, chạy trên dữ liệu được giao, có hướng dẫn chạy ≤5 dòng và một số đo hiệu quả.
- [ ] Kiểm chức năng bằng đầu vào/tình huống có ý nghĩa; nếu mở rộng `evalkit`, chạy các kiểm thử phù hợp. Bộ test có sẵn chạy bằng `python -m pytest -q tests` sau khi cài thêm pytest; các test cần dữ liệu sẽ bỏ qua nếu chưa có gói.
- [ ] Thêm slide thứ 6 và demo trực tiếp ≤2 phút trong thời lượng trình bày; nêu rõ phạm vi chạy được.
- [ ] Chỉ stage `ket-qua/cvat_features.md` và mã được phép trong `src/tinh-nang/`; tuân thủ quy định dữ liệu khi làm/demo.

## 10. Checklist kiểm hồ sơ cuối

- [x] `TEAM.md`: đã đối chiếu đúng T012, đủ 5 thành viên, MSSV và vai trò theo phân công hiện có.
- [x] `ket-qua/metrics_repro.md`: đã đủ v1/v2, gộp/từng sequence, tử số/mẫu số, giao thức, chênh lệch công bố và kiểm độ nhạy.
- [x] `ket-qua/slices.md`: đã có 18 dòng phân lát, a/b, thời gian từng sequence, khoảng đứt, cụm track miss và giới hạn suy luận.
- [x] `ket-qua/sample40.json`: đã kiểm đúng T012/v2/IoU 0.3, đủ 40 mã/thứ tự khớp hàm HTML; còn kiểm hiển thị bằng trình duyệt ở T1/T4.
- [x] `ket-qua/triage.json` bản nháp: đủ 40 mã đúng mẫu, không trùng, root_cause hợp lệ, số liệu/lập luận/giả thuyết khác đầy đủ; hàm nhập HTML kiểm đạt.
- [ ] Bản triage cuối: hoàn tất kiểm trực quan/phản biện và xác nhận nguyên nhân trước khi nộp; 40 mã tạm chưa chứng minh độ đúng.
- [ ] `ket-qua/fixes.csv`: ≤30 thao tác hợp lệ, có căn cứ trong báo cáo, đúng bản nộp tại tag `fixes-d28`.
- [ ] `report/team/group_report.md`: kết luận, phát hiện, đếm nguyên nhân/mẫu số, giới hạn suy luận, căn cứ sửa và recall có trọng số.
- [ ] `ket-qua/decision.md`: quyết định có số liệu, điều kiện và việc tiếp theo.
- [ ] `ket-qua/present.pdf`: 5 slide; 6 nếu làm nâng cao; mở được và số thống nhất.
- [x] `report/team/2A202603056_NguyenVietQuang.md` đã hoàn thiện nội dung, nêu rõ việc còn chờ cá nhân/nhóm xác nhận.
- [ ] `report/team/2A202603024_LeTuanKhoi.md` hoàn chỉnh.
- [ ] `report/team/2A202603073_NguyenTruongGiang.md` hoàn chỉnh.
- [ ] `report/team/2A202603079_PhamDucManh.md` hoàn chỉnh.
- [ ] `report/team/2A202603136_BuiThiThuong.md` hoàn chỉnh.
- [ ] Nếu làm nâng cao: đủ `ket-qua/cvat_features.md`, mã ở `src/tinh-nang/` và bằng chứng chạy/đo.
- [ ] Đã gửi triage và mẫu phút 90; push/kiểm tag `fixes-d28` phút 110; push/kiểm tag `nop-d28` và nhánh nộp phút 135.
- [ ] Danh sách stage đúng `SUBMISSION.md`; không kèm `student_pack/`, bản nén, ảnh chụp, nhãn đầu vào hoặc bản xuất tạm. Báo cáo và slide chỉ dùng số tổng hợp.
- [ ] Việc dùng AI, nếu có, đúng phạm vi coach cho phép theo `RULES.md`, không tải gói/ảnh/số liệu từng hộp lên công cụ bên ngoài và có ghi cách kiểm lại gợi ý.
- [ ] Đã trình bày/chất vấn; từng thành viên đã gửi exit ticket và tự nộp URL repo theo hướng dẫn lớp.

Đối chiếu chất lượng với `RUBRIC.md`: tái lập 12 điểm, lát/thời gian 15, phân loại 30, sửa nhãn 15, recall có trọng số 8, báo cáo/quyết định 12, trình bày/exit ticket 8; nâng cao tối đa +10 theo xác nhận của coach.
