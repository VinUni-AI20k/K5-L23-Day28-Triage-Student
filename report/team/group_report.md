# Báo cáo gửi đội mô hình — Nhóm T012

> **Bản báo cáo đang hoàn thiện.** T2–T3, phép tính trọng số và bản triage tạm 40/40 đã có; P1 đã rà số liệu #1–8 và phản biện số liệu #9–16, các mã nguyên nhân còn chờ xác minh trực quan/thống nhất; sửa nhãn và quyết định cuối còn chờ xác nhận.

## Kết luận ngắn

Đã tái lập recall v1 83,38% (5683/6816) → v2 79,78% (5438/6816), giảm 3,59 điểm phần trăm; IDSW 49 → 94. Đề xuất Hold trong lúc kiểm class 5 và phân loại mẫu: class 5 mất 210/245 lượt khớp, nhưng chưa đủ chứng cứ quy suy giảm cho lỗi nhãn hay mô hình.

## Nguyên nhân trong mẫu v2

| Mã nguyên nhân tạm | Số episode | Mẫu số bản nháp |
| --- | --- | --- |
| MDL | 18 | 40 |
| LBL | 7 | 40 |
| SNS | 12 | 40 |
| PRC | 3 | 40 |

40 mã trên giữ theo bản tạm Khôi/P2 đã đưa vào main; P1 đã phản biện số liệu 8 ca của Khôi và có 5 đề xuất đổi mã trong 8 ca của mình; còn chờ Khôi xử lý bất đồng và nhóm kiểm BEV; chưa có xác nhận đúng nguyên nhân từ coach. Chưa đánh giá xác suất đúng cho các mã này. Mẫu ưu tiên loại lỗi, có thể chồng hộp/frame; chưa quy phần giảm recall theo các tỉ lệ nguyên nhân này.

## Căn cứ sửa nhãn

Đã nhận `ket-qua/fixes.csv` gồm 30 thao tác từ P3/main (PR #2). Bộ kiểm HTML xác nhận 30/30 dòng hợp lệ theo thứ tự, gồm các ID mới sau split. Căn cứ LiDAR và phép đo trước/sau do P3 ghi trong [báo cáo cá nhân](2A202603073_NguyenTruongGiang.md); nhóm cần đối chiếu phần căn cứ và cập nhật kết quả chất lượng nhãn khi coach trả. P1 kiểm độc lập trên bản sao RAM: mẫu số 6816→6771, TP giữ 5683/5438, recall thành 83,93%/80,31%, IDSW 44/89; chi tiết trong `ket-qua/metrics_repro.md`. Recall tăng do giảm mẫu số, chưa phải điểm chất lượng nhãn từ coach. Không dùng mức khớp dự đoán làm căn cứ sửa.

## Phát hiện và khuyến nghị

| # | Nguyên nhân / trạng thái | Bằng chứng số | Khuyến nghị | Ưu tiên |
| --- | --- | --- | --- | --- |
| 1 | MDL/LBL chưa tách | Class 5: 441/522 → 231/522, giảm 40,23 điểm | Kiểm class, nhãn và LiDAR/v1 của episode liên quan | P0 |
| 2 | SNS/LBL là giả thuyết | <8 điểm: 73/888 → 71/888; chỉ mất 2 lượt khớp | Kiểm độ hỗ trợ LiDAR; không quy suy giảm mới chủ yếu cho lát này | P1 |
| 3 | PRC cần kiểm theo sequence | Seq04 gần đứt giảm 7,26 điểm; ngoài cửa sổ giảm 2,09 | Kiểm frame trước/sau khoảng đứt và nhiều track đồng thời | P1 |

## Recall có trọng số theo class

Chọn w1=w2=w3=w4=1, w5=2 để kiểm độ nhạy khi ưu tiên class suy giảm mạnh nhất trên 522 hộp (210/245 lượt khớp bị mất). Trọng số chọn sau khi xem lát, chỉ là ưu tiên phân tích; chưa đại diện mức nguy hại sản phẩm hay ý nghĩa class chưa được đối chiếu hướng dẫn Ngày 24. Dùng đúng cùng trọng số và khớp cho v1/v2.

| Bản | Tổng trọng số nhãn khớp | Tổng trọng số mọi nhãn | Recall trọng số |
| --- | --- | --- | --- |
| v1 | 6124 | 7338 | 83,46% |
| v2 | 5669 | 7338 | 77,26% |

Giảm 6,20 điểm có trọng số, so với 3,59 điểm thường. IDSW báo riêng: 49 → 94.

## Quyết định đề xuất: Hold

Điều kiện xem lại: hoàn tất bằng chứng 40 episode, kiểm sửa nhãn có căn cứ và đo lại các lát ưu tiên. Nhóm xác nhận quyết định cuối trong `ket-qua/decision.md`; chưa nộp tag fixes hay hồ sơ cuối.

Cách kiểm gợi ý AI: đã đối chiếu mẫu T012, số đo thực tế, giả thuyết thay thế và phép kiểm cần làm; đã kiểm schema và hàm nhập HTML. Kiểm đúng nguyên nhân bằng trực quan/phản biện và xác nhận phạm vi AI với coach vẫn chưa hoàn tất.
