-- =====================================================================
--  TÀI KHOẢN QUẢN TRỊ (18/12/2026)
--  Cột profiles.vai_tro đã có 3 giá trị: hoc_sinh / giao_vien / quan_tri
--  (docs/21). Chỉ cần nâng tài khoản của cô lên 'quan_tri'.
--  Chạy trong Supabase -> SQL Editor. Sau đó ĐĂNG XUẤT rồi đăng nhập lại
--  (hoặc đợi tối đa 5 phút vì vai trò được nhớ tạm).
-- =====================================================================
update profiles set vai_tro = 'quan_tri' where email = 'lantuan2605@gmail.com';

-- Kiểm tra: phải thấy đúng 1 dòng quan_tri
select email, ho_ten, vai_tro from profiles where vai_tro in ('giao_vien', 'quan_tri') order by vai_tro, email;

-- Bảng lop_giao_vien phải có RLS (docs/12): nếu chưa bật thì chạy dòng dưới
-- alter table lop_giao_vien enable row level security;
