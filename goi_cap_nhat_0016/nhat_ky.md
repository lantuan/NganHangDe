## 15–16/12/2026 — Mã lỗi và cách phân tích học sinh, lớp (ghi chép vấn đề + quy tắc đã chốt)

### 1. Mã lỗi: quy ước và vấn đề đã gặp
- Dạng mã: `<mã năng lực có mức>.<NN>`, ví dụ `L10_C4_B7_NB037.02`. NN là số thứ tự lỗi RIÊNG của đơn vị (`data/ma_loi/L10_C4.json`, L11_C4.json). Gắn theo ĐÚNG PHƯƠNG ÁN SAI (không theo chữ A/B/C/D vì phương án bị xáo mỗi lần sinh đề).
- NN đặc biệt dùng chung mọi đơn vị: `.80`–`.96` lỗi chung của toán (`data/ma_loi/CHUNG_TOAN.json`: nhầm dấu, quên nhân hệ số, sai biến đổi đại số, nhầm tỉ số...); `.97` hiếm gặp; `.98` đọc đề chưa kĩ; `.99` bỏ trống; `.00` sai nhưng chưa phân loại.
- Câu Đúng/Sai: mỗi ý một mã (`ma_loi_hai_chieu`): chọn ngược đáp án đúng của ý nào thì ghi mã lỗi của ý đó; `don_vi_y` cho biết ý đó thuộc đơn vị nào. Vì vậy một câu Đ/S được tính thành 4 "mục đánh giá" riêng.
- Vấn đề 1 (sai mức trong mã): cùng một lỗi của đơn vị có thể xuất hiện ở câu mức NB lẫn TH; mã đầy đủ lấy mức CỦA CÂU đang làm (`B7_037.02` ở câu TH là `L10_C4_B7_TH037.02`). Khi thống kê lớp thì gộp theo `<đơn vị>.<NN>`, không tách theo mức.
- Vấn đề 2 (mã không có ở đơn vị): một số phương án nhiễu lấy mã chung `.8x/.9x` thay vì mã đơn vị; thống kê phải xếp riêng nhóm "lỗi chung của toán", không cộng vào lỗi của một đơn vị.
- Vấn đề 3 (lệch bộ mã giữa các đợt): bộ mã lỗi và đáp án của đề chẩn đoán được sửa nhiều lần (07/12 rồi 12–13/12). Bài đã làm trước khi sửa vẫn mang mã cũ; chỉ đối chiếu lại bằng `data/chan_doan/L10_C4_dapan.json` hiện hành. Nếu phát hiện đáp án đúng một câu bị sai (ví dụ tỉ lệ đúng của một câu chỉ vài %) thì sửa đáp án trước rồi mới kết luận về đơn vị.
- Quy tắc hiển thị: MÃ LỖI VÀ TÊN LỖI CHỈ XUẤT HIỆN Ở KHU GIÁO VIÊN. Học sinh KHÔNG thấy mã lỗi, tên lỗi, cách sửa (xem mục 4).

### 2. Cách phân tích HỌC SINH (một em)
- Nguồn: các lượt làm bài đã chấm; mỗi câu (hoặc mỗi ý của câu Đ/S) là một sự kiện gắn với một đơn vị kiến thức.
- Mỗi đơn vị: tỉ lệ đúng = số sự kiện đúng / tổng. Cần ít nhất 3 sự kiện mới kết luận, ít hơn là "Chưa đủ dữ liệu".
- Nhóm: dưới 50% = Yếu; từ 50% đến dưới 75% = Cần củng cố; từ 75% trở lên = Vững. Một ngưỡng duy nhất cho học sinh và cho lớp.
- Tổng hợp mọi chương (trang giáo viên Phân tích học sinh): gom theo CHƯƠNG, không tách từng đơn vị; lỗi chung của toán gộp chung một nhóm vì thuộc năng lực chung.
- Giáo viên xem thêm: mã lỗi hay gặp (tối đa 5), lộ trình ôn, so sánh lần 1 – lần 2.

### 3. Cách phân tích LỚP và định hướng ra đề
- Gộp mọi học sinh của lớp theo đơn vị: đúng/tổng, tỉ lệ, nhóm, số học sinh Yếu trên tổng, danh sách các bạn Yếu (hiển thị bằng mã `<khối><lớp>_<STT>` khi xuất Excel, ví dụ `10C3B_03`; STT lấy từ tiền tố email tài khoản `NN_hovaten_c3b@...`; bạn không làm bài thì bỏ qua).
- Mã lỗi của lớp: số học sinh mắc, số lần, đơn vị chính; `.99` và `.00` ghi riêng.
- Định hướng ra đề giao cho lớp: chỉ xét đơn vị Yếu và Cần củng cố; mức gợi ý NB nếu Yếu, TH nếu Cần củng cố; trọng số = (3 nếu Yếu, 2 nếu Cần củng cố) × (0,5 + số HS yếu / số HS); chia mặc định 10 câu theo trọng số, mỗi đơn vị ít nhất 1 câu; mỗi đơn vị nhắm tối đa 3 mã lỗi nhiều nhất (bỏ `.99`, `.00`).
- Xuất Excel (Phân tích lớp / Phân tích học sinh): các sheet theo đúng thứ tự các bước trên web, có biểu đồ Excel gốc, không để họ tên (dùng mã học sinh); sheet "Phương án chọn" = hàng là học sinh, cột là câu (`1`…`18`, `19a`…`22d`), có dòng "Đáp án đúng", ô xanh đúng, ô hồng sai.
- Việc kiểm: dùng dữ liệu giả và LibreOffice để xem sheet; CHƯA kiểm trên Excel thật với dữ liệu 10C3B trước khi đẩy.

### 4. Phía học sinh: chỉ cho biết YẾU Ở ĐÂU, không có mã lỗi (16/12/2026, cô Lan yêu cầu)
- Học sinh cần biết: mình yếu CHƯƠNG nào, BÀI nào, ĐƠN VỊ KIẾN THỨC nào. Không hiện mã lỗi, tên lỗi, "cách sửa" (mã lỗi chỉ là công cụ của giáo viên).
- `app/routers/phan_tich.py`: `GET /api/phan-tich/hoc-sinh` loại `ma_loi_hay_gap` và `chi_ngoai_yccd` khỏi từng đơn vị TRƯỚC khi trả về; `_van_ban_hoc_sinh` (dùng cho "Hỏi thêm") chỉ còn tên đơn vị + nhóm + tỉ lệ; lời dặn AI bỏ ý "vì sao hay sai/cách sửa", đổi thành gợi ý cách ôn lại; trang `/ly-thuyet/{don_vi}` không còn hộp "Lỗi em hay gặp" (tham số `?ma=` vẫn chọn đúng khối lý thuyết).
- `app/templates/student/hoc_luc.html`: trang "Đánh giá học lực" gom Chương → Bài → Đơn vị, có % đúng của chương (trung bình có trọng số theo số lần làm), nhóm Yếu/Cần củng cố/Vững, liên kết "Ôn lý thuyết"; nút luyện tập đổi tên "Luyện tập phần em còn yếu". Chọn câu luyện tập vẫn dùng mã lỗi ở phía máy chủ (`ma_loi_uu_tien`), học sinh không nhìn thấy.
- `app/templates/chat/lam_bai.html`: mục "Em cần ôn thêm phần nào?" sau khi nộp bài hiện "Lớp · Chương · Bài · Đơn vị" thay cho mã thô, bỏ dòng "Hay mắc lỗi/Cách sửa".
- Chưa kiểm trên web (sandbox thiếu fastapi): chỉ kiểm cú pháp Python, Jinja và JS (`node --check`). Cần: `day web`, Cmd+Shift+R, đăng nhập tài khoản học sinh thử vào `/hoc-luc` và nộp một bài để xem mục "Em cần ôn thêm".
