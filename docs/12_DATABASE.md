# DATABASE

Version: 2.0

Trạng thái

🟢 Chuẩn chính thức

---

# Mục tiêu

Database lưu trữ toàn bộ dữ liệu của hệ thống. Không lưu dữ liệu
tạm, không lưu dữ liệu sinh trong Python.

---

# Database

Supabase (PostgreSQL)

---

# Danh sách bảng

profiles
classes
students
teachers
student_classes
exam_history
exam_files
learning_history
chat_history
system_logs

---

# profiles

Lưu thông tin người dùng.

---

# classes / students / teachers / student_classes

Quản lý lớp học, học sinh, giáo viên, liên kết học sinh–lớp.

---

# exam_history

- user_id
- exam_id
- blueprint
- created_at

---

# exam_files

Lưu thông tin file (PDF, LaTeX, JSON). Chỉ lưu đường dẫn, không
lưu nội dung file.

---

# learning_history

Lưu lịch sử học tập và kết quả chấm bài.

- diem
- thoi_gian_lam_bai
- ket_qua_theo_cau (JSON: question_id, loai_cau, dung_sai_hoac_diem,
  chuong, bai, tags — theo Grade Result ở doc 03)
- diem_tu_luan_chi_tiet (JSON: nhan_xet, loi_sai — từ CHV_Grader)
- weak_points, strong_points (JSON — từ CN_AnalyzeResults)

---

# chat_history

Lưu lịch sử hội thoại AI (CHV_Fun, CHV_Analyzer).

---

# system_logs

Lưu log hệ thống.

---

# Quan hệ

Teacher → Class → Student → Exam History → Learning History

---

# Không lưu

PPCT, Curriculum, Mapping, Python Bank — các dữ liệu này lưu
dưới dạng file JSON trong thư mục data.

---

# Quy tắc

- Mỗi bảng chỉ lưu một loại dữ liệu.
- Không lưu file PDF/LaTeX trong Database.
- Database chỉ lưu metadata và đường dẫn.
- Dữ liệu chương trình học không đưa vào Database.


===============================================================================

# Trạng thái triển khai thực tế (cập nhật 2026-08-06)

Xem chi tiết đầy đủ ở docs/16_CHANGELOG.md, Version 2.4.

- exam_history (bảng có sẵn từ trước) đang đóng vai trò của
  learning_history trong doc này (lưu kết quả chấm bài: diem,
  chi_tiet_bai_lam), KHÔNG phải nơi lưu đề đã sinh.
- Đề đã sinh (mục tiêu ban đầu đặt tên exam_history/exam_files)
  thực tế lưu ở 2 bảng mới: de_da_sinh (metadata mỗi lần sinh đề:
  user_id, conversation_id, lop, role, loai_he_so, ki_thi,
  pham_vi_chuong) và file_de (đường dẫn file, gắn de_id, loai_file
  thuộc {de, tex, loigiai}).
- chat_history đã triển khai đúng như doc mô tả: mỗi dòng là 1 tin
  nhắn, gắn user_id + conversation_id.
- Row Level Security (RLS) tắt trên cả 3 bảng mới — chủ đích, vì
  chỉ FastAPI được đọc/ghi (đúng nguyên tắc "Frontend không đọc
  Database trực tiếp" ở doc 13), không cần policy theo từng user.
- Khi triển khai WF007 (chấm bài) cần rà soát lại tên bảng để không
  trùng lần nữa: exam_history đã bị dùng cho mục đích khác so với
  doc này.


===============================================================================

# Trạng thái triển khai thực tế — file_de (cập nhật 2026-08-06)

Xem chi tiết ở docs/16_CHANGELOG.md, Version 2.5.

file_de.loai_file hiện có 4 giá trị: de, tex, loigiai, dapan_json (thêm
dapan_json cho bước chuẩn bị chấm bài — WF007). Đã sửa CHECK constraint
file_de_loai_file_check trên Supabase để cho phép giá trị mới này.


===============================================================================

# Cập nhật 2026-08-07 — exam_history dùng thật cho chấm bài

exam_history đã xác nhận hoạt động đúng vai trò lưu kết quả chấm bài (không
phải lưu đề — xem cập nhật Version 2.4 ở trên). Đã tắt RLS cho bảng này
(trước đó bị bỏ sót, không nằm trong nhóm 3 bảng tắt RLS ở Version 2.4).

Lưu ý vận hành: bảng profiles chỉ được tự động tạo dòng mới nhờ trigger
on_auth_user_created (hàm handle_new_user) — trigger này được thêm sau một
số tài khoản đã đăng ký từ trước, nên các tài khoản đó thiếu dòng profiles
và sẽ lỗi khóa ngoại khi ghi vào các bảng tham chiếu profiles.id (exam_history,
de_da_sinh...). Nếu phát sinh lỗi 23503 tương tự, chạy lại đoạn backfill ở
Version 2.6 (docs/16_CHANGELOG.md) cho tài khoản còn thiếu.



===============================================================================

# Cập nhật 2026-08-16 — Lớp học + Google Classroom (Version 2.17 → 2.22)

Chi tiết đầy đủ xem docs/16_CHANGELOG.md. Bảng/cột THẬT đang dùng:

- profiles — thêm 2 cột khoi, lop (text) từ Version 2.17. Học sinh tự
  chọn ở /chon-lop, hoặc tự động khớp qua email đồng bộ từ Classroom
  (classroom_roster, xem dưới).
- classroom_oauth (mới, Version 2.20) — chỉ 1 dòng (id=1 cố định), lưu
  refresh_token OAuth của giáo viên kết nối Google Classroom lúc
  /gv/classroom/connect. updated_at.
- classroom_roster (mới, Version 2.20) — email (khóa chính), khoi, lop,
  ho_ten, synced_at. Kết quả đồng bộ từ Google Classroom qua
  /gv/classroom/sync — dùng để tự động khớp lớp theo email đăng nhập
  (classroom_service.tim_lop_theo_email), KHÔNG dùng để chấm điểm hay
  quản lý học sinh (việc đó vẫn làm trên Google Classroom thật).

RLS tắt trên cả classroom_oauth và classroom_roster — cùng nguyên tắc
"chỉ FastAPI được đọc/ghi" đã áp dụng cho chat_history, de_da_sinh,
file_de, exam_history, profiles.khoi/lop.


===============================================================================

# Cập nhật 2026-08-17 — exam_history dùng thêm cho thống kê GV (Version 2.23)

Xem chi tiết ở docs/16_CHANGELOG.md, Version 2.23.

exam_history (đã xác nhận vai trò lưu kết quả chấm bài từ Version 2.4)
nay được đọc thêm bởi trang /gv/thong-ke (history_service.
lay_thong_ke_nang_luc) — join Python-side với profiles (ho_ten/khoi/
lop) để tổng hợp điểm trung bình + chương/bài hay sai theo học sinh và
theo cả lớp. Không thêm bảng mới, không đổi cấu trúc exam_history.


===============================================================================

# Cập nhật 2026-09-13 — Bảng cho tài khoản giáo viên (Version 2.46)

## profiles — thêm cột

    vai_tro text not null default 'hoc_sinh'
        check (vai_tro in ('hoc_sinh', 'giao_vien', 'quan_tri'))

Mặc định `hoc_sinh` nên mọi tài khoản cũ đều thành học sinh — đúng ý, nhưng
phải nâng tài khoản giáo viên lên bằng tay bằng câu `update`.

## classroom_oauth_gv (MỚI) — thay cho classroom_oauth

    user_id       uuid primary key references profiles(id) on delete cascade
    refresh_token text not null
    email_google  text
    updated_at    timestamptz default now()

Bảng cũ `classroom_oauth` chỉ có **một dòng id=1** dùng chung cho cả hệ
thống, nên giáo viên thứ hai kết nối là ghi đè token của người thứ nhất.
Bảng mới mỗi giáo viên một dòng.

**BẢO MẬT:** `refresh_token` là chìa khóa vào tài khoản Google của giáo viên.
Bảng này phải bật Row Level Security và chỉ đọc bằng service key ở phía máy
chủ, tuyệt đối không để lộ ra Frontend.

## lop_giao_vien (MỚI)

    khoi    text not null
    lop     text not null
    user_id uuid not null references profiles(id) on delete cascade
    primary key (khoi, lop)

Dùng để biết khi học sinh nộp bài thì lấy kết nối Classroom của giáo viên
nào. Lớp chưa gán → `classroom_service` tự lui về bảng `classroom_oauth` cũ.


===============================================================================

# Cập nhật 2026-09-13 — Row Level Security (Version 2.47)

Trước đây mọi bảng trong schema `public` đều TẮT RLS (nhãn đỏ
`UNRESTRICTED` trong Supabase). Cộng với việc máy chủ dùng chung khoá anon
với trình duyệt, bất kỳ ai cũng đọc/ghi được mọi bảng. Chi tiết lỗ hổng và
cách vá: **docs/22_BAO_MAT_RLS.md**.

Nay: **mọi bảng đều bật RLS và không có policy nào**. Khoá anon không truy
cập được bảng nào; máy chủ dùng khoá `service_role` (bỏ qua RLS).

Quy tắc từ nay: **bảng mới tạo ra phải bật RLS ngay lúc tạo.**

    alter table <tên bảng> enable row level security;

Câu kiểm tra nhanh xem có bảng nào sót:

    select tablename, rowsecurity from pg_tables
    where schemaname = 'public' order by rowsecurity, tablename;

## profiles.role — cột thừa

Không mã nào đọc. Trigger `handle_new_user` cũng không ghi (chỉ ghi `id`,
`email`, `ho_ten`) — giá trị `"student"` là do DEFAULT của cột. Đã đổi tên
thành `role_cu_khong_dung`, sẽ xoá hẳn sau khi chạy thử một tuần.

Ba chữ `role` trong hệ thống mang ba nghĩa khác nhau, đừng nhầm:

| Cột | Giá trị | Nghĩa |
|---|---|---|
| `profiles.role` | `student` | Thừa, không dùng (đã đổi tên) |
| `de_da_sinh.role` | `student` / `teacher` | Sinh đề có kèm lời giải hay không |
| `chat_history.role` | `user` / `assistant` | Ai nói câu đó |

Vai trò người dùng thật nằm ở **`profiles.vai_tro`**.

---

## profiles: cột đồng ý chia sẻ (16/12/2026)

`dong_y_chia_se boolean` (true / false / null = chưa trả lời) và `ngay_dong_y timestamptz`. SQL: `scripts/sql/2026_12_16_dong_y_chia_se.sql`. Dùng để khoá/mở chức năng hỏi thầy/cô AI của học sinh.
