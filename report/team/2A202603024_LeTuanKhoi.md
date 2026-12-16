# Báo cáo cá nhân · Day 28

- MSSV: 2A202603024
- Họ và tên: Lê Tuấn Khôi
- Mã nhóm: T012
- Vai trò: P2 — Trưởng phân loại

## Việc đã thực hiện

- Chuẩn bị môi trường và gói thực hành; kiểm tra thiết lập báo sẵn sàng.
- Tạo mẫu T012 trong `ket-qua/sample40.json`; đối chiếu danh sách trong giao diện và dòng lệnh.
- Dùng trợ lý AI để tính lại chỉ số và chuẩn bị bản nháp ở `ket-qua/metrics_repro.md`, `ket-qua/slices.md`; trợ lý cũng chuẩn bị bản nháp phân loại cục bộ. Các mã phân loại chưa được kiểm BEV hoặc phản biện nên chưa phải kết quả cuối.
- Chưa hoàn thành hợp nhất 40 episode, phản biện chéo, bàn giao hay nộp bài. Cập nhật mục này sau khi tự kiểm tra và thực hiện các bước còn lại.

## Kiểm chứng và điều đã học

Mẫu T012 có 40 mã episode khác nhau; đã so thứ tự danh sách trong giao diện với danh sách do Python đọc từ `sample40.json`. Kết quả đánh giá do trợ lý chạy cho thấy recall v1 là 5.683/6.816 và v2 là 5.438/6.816; cần nhóm kiểm lại bằng `python -X utf8 -m evalkit --metrics all --v1` và `python -X utf8 -m evalkit --metrics all` trước khi dùng làm kết luận cuối.

Điều rút ra: loại lỗi được công cụ phát hiện không tự chứng minh nguyên nhân gốc. Cần đối chiếu các giả thuyết bằng điểm LiDAR, frame lân cận và phản biện; chênh lệch số đo tổng hợp không tự chứng minh quan hệ nhân quả.

Ghi nhận sử dụng AI: trợ lý đã tính toán và soạn bản nháp. Nhóm cần đối chiếu số liệu với `evalkit` và kiểm từng giả thuyết trong môi trường được phép; xác nhận cách sử dụng với coach trước khi nộp.
