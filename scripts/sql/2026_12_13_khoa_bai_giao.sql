-- Khoá bài giao (13/12/2026). Chạy trong Supabase > SQL Editor TRƯỚC khi đưa code lên VPS.
-- An toàn: chỉ THÊM 2 cột vào bai_giao; code cũ không bị ảnh hưởng. Chưa chạy file này thì nút Khoá báo lỗi, web vẫn chạy như cũ.
-- Khoá = học sinh của lớp không mở được đề, không làm, không nộp; vẫn thấy bài trong "Bài được giao" kèm thông báo hết thời gian.
alter table bai_giao add column if not exists da_khoa boolean not null default false;
alter table bai_giao add column if not exists khoa_luc timestamptz;
