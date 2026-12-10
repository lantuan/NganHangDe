-- Giao bài chung cho cả lớp (12/2026). Chạy trong Supabase > SQL Editor TRƯỚC khi đưa code lên VPS.
-- An toàn: chỉ THÊM bảng mới và 2 cột (để trống được) vào exam_history; code cũ không bị ảnh hưởng.
-- Khuyến nghị: sao lưu exam_history trước (Table Editor > Export CSV).

create table if not exists bai_giao (
  id uuid primary key default gen_random_uuid(),
  giao_vien_id uuid not null references profiles(id) on delete cascade,
  de_id uuid not null references de_da_sinh(id) on delete restrict,   -- đề đã giao không xoá được (nút Xoá đề tự giữ lại)
  tieu_de text not null,
  khoi text not null,
  lop text not null,
  mo_luc timestamptz not null default now(),
  han_nop timestamptz,
  so_lan_toi_da int not null default 2 check (so_lan_toi_da between 1 and 10),
  cach_tinh_diem text not null default 'cao_nhat' check (cach_tinh_diem in ('cao_nhat', 'lan_cuoi')),
  thu_muc text,
  tao_luc timestamptz not null default now()
);
create index if not exists bai_giao_lop_idx on bai_giao (khoi, lop);
create index if not exists bai_giao_de_idx on bai_giao (de_id);
alter table bai_giao disable row level security;   -- cùng nguyên tắc các bảng khác: chỉ FastAPI đọc/ghi

alter table exam_history add column if not exists bai_giao_id uuid references bai_giao(id) on delete set null;
alter table exam_history add column if not exists lan_lam int;
create index if not exists exam_history_bai_giao_idx on exam_history (bai_giao_id);
