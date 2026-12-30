# FRONTEND

Version: 2.0

Trạng thái

🟢 Chuẩn chính thức

---

# Mục tiêu

Frontend là giao diện người dùng. Chỉ giao tiếp với FastAPI.
Không gọi trực tiếp n8n hoặc Python.

---

# Kiến trúc

Frontend → FastAPI → n8n → Python

---

# Chức năng

Đăng nhập, Đăng ký, Chat AI, Sinh đề, Làm bài Online, Chấm bài,
Phân tích học tập, Tải PDF, Quản lý lớp học, Quản lý tài khoản.

---

# Trang

Trang chủ → Đăng nhập → Đăng ký → Dashboard → Chat AI → Sinh đề
→ Làm bài → Nộp bài → Kết quả → Phân tích học tập → Quản lý tài khoản

---

# Dashboard học sinh

Thông tin cá nhân, lịch sử học tập, đề đã tạo, điểm số, thống kê,
nhận xét từ CHV_Analyzer, nút "Luyện tập ngay" theo gợi ý.

---

# Dashboard giáo viên

Danh sách lớp, danh sách học sinh, thống kê, quản lý đề.

---

# Chat AI

Frontend → FastAPI → WF000_Gateway → CHV_Fun → Workflow phù hợp
→ Response

---

# Sinh đề

Frontend → FastAPI → WF001_GenerateExam → Exam Object → PDF/Web Test
→ Frontend

---

# Làm bài Online → Nộp bài → Chấm điểm

Frontend → FastAPI → Web Test → Nộp bài → WF007_GradeExam
→ Kết quả chấm + Nhận xét (CHV_Analyzer)

---

# Nút gợi ý luyện tập tiếp theo

Sau khi nhận Learning Report, Frontend hiển thị nút bấm với
tham số đã có sẵn từ goi_y_lenh_tiep_theo/tham_so_goi_y của
CHV_Analyzer. Bấm nút này gọi thẳng WF001_GenerateExam,
KHÔNG cần gọi lại CHV_Fun để phân tích ngôn ngữ tự nhiên.

---

# Tải file

Frontend → FastAPI → Download → PDF / LaTeX / JSON

---

# Không được

- Gọi n8n trực tiếp.
- Gọi Python trực tiếp.
- Đọc file JSON trực tiếp.
- Đọc Database trực tiếp.

---

# Quy tắc

- Mọi dữ liệu đều đi qua FastAPI.
- Frontend không xử lý nghiệp vụ, chỉ hiển thị dữ liệu.
- Frontend không sinh đề, không xử lý AI.


===============================================================================

# Trạng thái triển khai thực tế (cập nhật 2026-08-06)

Xem chi tiết ở docs/16_CHANGELOG.md, Version 2.4.

Đã có

- Đăng nhập / Đăng ký (Supabase Auth, cookie HttpOnly).
- /chat bắt buộc đăng nhập, chưa đăng nhập thì chuyển hướng /login.
- Chat AI: sinh đề qua hội thoại tự nhiên, giữ đúng 1
  conversation_id trong suốt phiên chat (không tạo lại khi gửi tin
  nhắn tiếp theo).
- Xuất đáp án: hỏi tiếp trong cùng hội thoại, tái sử dụng đề vừa
  tạo, không sinh lại đề.
- Lịch sử hội thoại thật ở sidebar (đọc từ chat_history qua
  GET /api/chat/history), bấm vào 1 mục sẽ mở lại đúng nội dung.
- Nút "Về trang chủ".

Chưa có (theo đúng mục tiêu doc này, để làm ở giai đoạn sau)

- Dashboard học sinh / giáo viên.
- Làm bài Online / Nộp bài / Chấm bài (WF007 chưa triển khai).
- Phân tích học tập (CHV_Analyzer, WF003 chưa triển khai).
- Nút "Luyện tập ngay".
- Quản lý lớp học / quản lý tài khoản.



===============================================================================

# Cập nhật 2026-08-16 — Chọn lớp + tham gia Classroom (Version 2.17 → 2.22)

Chi tiết đầy đủ xem docs/16_CHANGELOG.md. "Quản lý lớp học" ở danh sách
"Chưa có" phía trên nay có bản tối giản (KHÔNG phải dashboard đầy đủ):

- app/templates/chat/chon_lop.html — học sinh chọn lớp (dropdown nhóm
  theo Khối 10/11) khi chưa có profiles.lop. Có thể quay lại đổi lớp
  bất cứ lúc nào.
- app/templates/chat/tham_gia_lop_classroom.html — hiện sau khi chọn
  lớp (nếu giáo viên đã kết nối Classroom): hướng dẫn 3 bước + mã lớp
  (enrollment code) để học sinh tự tham gia lớp thật trên Google
  Classroom. Có link "Bỏ qua, vào Chat AI ngay" — không bắt buộc.

Vẫn CHƯA có: dashboard học sinh/giáo viên, làm bài online, chấm bài,
phân tích học tập, quản lý tài khoản — đúng như danh sách "Chưa có" ở
trên, không đổi.


===============================================================================

# Cập nhật 2026-08-17 — Làm bài Online đã triển khai (Version 2.23)

Chi tiết đầy đủ xem docs/16_CHANGELOG.md, Version 2.23.

ĐÍNH CHÍNH mục "Chưa có" ở phần "Trạng thái triển khai thực tế" phía
trên: "Làm bài Online / Nộp bài / Chấm bài (WF007 chưa triển khai)" —
KHÔNG còn đúng nữa. Đã có:

- app/templates/chat/lam_bai.html (route GET /lam-bai/{de_id}) — làm
  MC/TF/SA trực tiếp trên web, chấm điểm ngay khi nộp (không qua n8n/
  AI, không tốn token). Câu tự luận có thể đính kèm ảnh chấm qua
  CHV_Grader (/api/exam/grade-photo có sẵn).
- app/templates/teacher/thong_ke.html (route GET /gv/thong-ke) — bản
  tối giản của "Dashboard giáo viên" (mục ở trên): điểm trung bình,
  chương/bài hay sai, theo từng học sinh và cả lớp. KHÔNG phải dashboard
  đầy đủ (chưa có quản lý đề, danh sách lớp dạng bảng...).

Vẫn CHƯA có: Phân tích học tập (CHV_Analyzer, WF003), nút "Luyện tập
ngay", Dashboard học sinh, quản lý tài khoản.


===============================================================================

# Cập nhật 2026-09-13 — Khu làm việc giáo viên (Version 2.46)

Mục "Dashboard giáo viên" ở đầu tài liệu này (Danh sách lớp, danh sách học
sinh, thống kê, quản lý đề) trước đây mới có đúng một mảnh là `/gv/thong-ke`.
Nay đã có khu làm việc thật:

- `app/templates/teacher/_base_gv.html` — khung chung, thanh điều hướng
  Trang chính / Ra đề / Đề đã tạo / Lớp / Thống kê / Chat AI.
- `khu_lam_viec.html` (`/gv`) — ba thẻ lối tắt, cảnh báo nếu chưa kết nối
  Google Classroom, bảng 5 đề tạo gần đây.
- `ra_de.html` (`/gv/ra-de`) — biểu mẫu ra đề: lớp, loại bài kiểm tra,
  chương (chỉ hiện khi chọn kiểm tra thường xuyên), **số mã đề**, chế độ
  nháp. Danh sách chương nạp động từ `/api/exam/danh-sach-chuong` và ghi chú
  chương nào chưa có ngân hàng câu hỏi. Nút bấm tự khoá sau lần bấm đầu
  (mỗi lần bấm là một lần biên dịch LaTeX).
- `de_da_tao.html` (`/gv/de-da-tao`) — bảng đề đã tạo, tải PDF đề / PDF lời
  giải / mã nguồn `.tex`.
- `lop.html` (`/gv/lop`) — lớp nào đã có mã Classroom, lớp nào của mình.

Thêm `app/templates/layouts/tailwind_head.html`: khối `<head>` dùng chung
(Tailwind CDN + bảng màu + font), để trang mới không phải chép lại ~120 dòng
cấu hình. Các trang cũ giữ nguyên, không đụng tới.

VẪN CHƯA CÓ: màn hình tự gán lớp cho giáo viên (hiện làm bằng SQL), dashboard
học sinh, phân tích học tập (CHV_Analyzer), nút "Luyện tập ngay".

---

# Cập nhật 2026-10-28 — PWA (cài web như ứng dụng)

- Mọi trang HTML được `app/main.py::_chen_pwa` chèn `<link rel="manifest">`, `theme-color`, `apple-touch-icon` và đoạn đăng kí `/sw.js`. Không sửa từng template.
- `app/static/sw.js`: chỉ GET; HTML lấy mạng trước; chỉ lưu trang làm bài, dữ liệu đề, ảnh hình vẽ, tệp tĩnh, thư viện CDN có phiên bản, font. Sửa sw.js thì tăng `PHIEN_BAN`.
- Tắt khẩn cấp: `TAT_PWA=1` trong `.env` -> `/sw.js` tự gỡ trên máy đã cài.
- `lam_bai.html`: `luuNhapBaiLam` / `khoiPhucBaiLam` / `xoaNhapBaiLam` (localStorage, theo đề + tài khoản), `choMangRoiNop` (mất mạng lúc nộp -> chờ sự kiện `online` rồi tự nộp).
- Nút "← Quay lại" (`#chv-lui`, trong cụm nút Việt/Anh của `i18n_service.NUT_CHUYEN`): chỉ hiện khi chạy như ứng dụng đã cài.


===============================================================================

# Cập nhật 2026-11-22 — Trang Hướng dẫn sử dụng

- `GET /huong-dan` (công khai) → `app/templates/huong_dan.html`. Nội dung đồng bộ với `docs/30_HUONG_DAN_SU_DUNG.md`; ảnh `app/static/images/huong_dan/`.
- Lối vào: tab ở trang chủ (từ xl), nút ở phần đầu trang chủ, chân trang chủ; tab "Hướng dẫn" trong menu khu giáo viên; mục "Hướng dẫn sử dụng" ở thanh bên trang Chat.
- Sửa nội dung: giữ mỗi đoạn chữ trên một dòng, không dùng dấu nháy thẳng trong chữ hiển thị, chạy `python3 scripts/i18n_trich_chuoi.py --chua-dich` rồi dịch vào `data/i18n/en_ui.json`.


===============================================================================

# Cập nhật 2026-12-03 — Giao diện "Vũ trụ tri thức"

Chi tiết xem docs/16_CHANGELOG.md (2026-12-03).

- Trang chủ (`index.html`) và cột trái `auth/login.html`: nền vũ trụ tối + hoạt cảnh hệ Mặt Trời (`static/js/vu_tru.js`, khối `.vt-sky[data-vu-tru]`).
- Các trang còn lại: nền ivory (#faf8f4), chữ mực (#1a1c22), màu chính navy (#1b2a49), điểm nhấn vàng champagne (#b08d57 / #d9b872).
- Dùng chung: `static/css/giao_dien.css` (nạp cuối `<head>`), font Be Vietnam Pro, tiêu đề lớn Playfair Display.
- Mẫu mới nên dùng đúng tên token Tailwind có sẵn (primary, surface, on-surface…), không viết màu cứng.


===============================================================================

# Cập nhật 2026-12-30 — Bảng mã lỗi trong mục Lớp

- `teacher/ma_loi.html` (`/gv/lop/ma-loi`): tra mã lỗi theo chương, có ô tìm. Dữ liệu từ `bang_ma_loi_service`.
- `static/js/ma_loi.js`: dùng chung cho các trang giáo viên. `MaLoi.the(ma, chu)` tạo mã bấm được, `MaLoi.ten(ten)` in tên lỗi có công thức. Trang dùng phải nạp `student/mathjax.html` trước.
