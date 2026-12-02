-- ======================================================
-- HAN MUC "HOI THEM AI" va "LUYEN TAP TIEP" (docs/31, buoc 4-5) - 02/12/2026
-- Chay 1 lan trong Supabase > SQL Editor.
-- Moi nguoi dung (hoc sinh hoac giao vien) moi ngay moi loai dung 1 dong.
--   loai = 'hoi_ai'    : bam "Hoi them" de AI dien dat lai nhan xet (co ton token)
--   loai = 'luyen_tap' : bam "Luyen tap tiep" de sinh de tu pho kien thuc sai
-- gioi_han NULL = dung han muc mac dinh trong app/core/config.py (theo vai tro).
-- ======================================================
create table if not exists public.phan_tich_luot (
    user_id    uuid not null references auth.users(id) on delete cascade,
    ngay       date not null default (now() at time zone 'Asia/Ho_Chi_Minh')::date,
    loai       text not null check (loai in ('hoi_ai', 'luyen_tap')),
    so_luot    integer not null default 0,
    gioi_han   integer,
    updated_at timestamptz not null default now(),
    primary key (user_id, ngay, loai)
);
alter table public.phan_tich_luot enable row level security;   -- chi service key cua may chu doc/ghi
