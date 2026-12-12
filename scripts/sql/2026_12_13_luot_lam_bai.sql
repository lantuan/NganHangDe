-- Thời gian làm bài theo từng lượt (13/12/2026). Chạy trong Supabase > SQL Editor TRƯỚC khi đưa code lên VPS.
-- An toàn: chỉ THÊM bảng mới, không đụng bảng cũ. Quy tắc: claude/quyet_dinh_thoi_gian_lam_bai.md.
-- Mỗi lượt khoảng 0,3 KB. Mốc bắt đầu và hạn nộp do SERVER giữ, trình duyệt chỉ hiển thị.

create table if not exists luot_lam_bai (
  id uuid primary key default gen_random_uuid(),
  student_id uuid not null references profiles(id) on delete cascade,
  de_id uuid not null references de_da_sinh(id) on delete cascade,
  bai_giao_id uuid references bai_giao(id) on delete set null,   -- trống = bài tự luyện
  thoi_gian_goc_phut int not null check (thoi_gian_goc_phut between 5 and 300),
  bat_dau timestamptz not null default now(),
  han_nop timestamptz not null,
  trang_thai text not null default 'dang_lam' check (trang_thai in ('dang_lam', 'da_nop', 'bi_gian_doan')),
  con_lai_luc_ngat_giay int,        -- ghi khi chuyển sang bi_gian_doan; dùng để tính lượt làm lại
  cong_them boolean not null default false,
  nop_luc timestamptz
);
create index if not exists luot_lam_bai_hs_de_idx on luot_lam_bai (student_id, de_id, bat_dau desc);
alter table luot_lam_bai enable row level security;   -- bảng mới phải bật RLS ngay (docs/12); chỉ khoá service_role của máy chủ truy cập

-- Giáo viên ghi đè thời gian làm bài khi giao bài (trống = tự tính theo hệ số / chẩn đoán)
alter table bai_giao add column if not exists thoi_gian_phut int check (thoi_gian_phut is null or thoi_gian_phut between 5 and 300);
