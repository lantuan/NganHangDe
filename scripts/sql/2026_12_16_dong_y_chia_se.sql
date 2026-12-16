-- =====================================================================
--  ĐỒNG Ý CHIA SẺ HỌ TÊN VÀ KẾT QUẢ BÀI LÀM (16/12/2026)
--  CHẠY TRƯỚC KHI DEPLOY (Supabase -> SQL Editor).
--
--  dong_y_chia_se: true  = đã đồng ý  -> được dùng "Hỏi thầy/cô AI"
--                  false = không đồng ý -> dùng web bình thường, KHOÁ hỏi AI
--                  null  = chưa trả lời (tài khoản cũ, đăng ký Google chưa chọn)
--                          -> coi như CHƯA đồng ý, hỏi AI bị khoá cho tới khi
--                          em vào Cài đặt tài khoản (/cai-dat) bấm đồng ý.
--  ngay_dong_y:    thời điểm em chọn lần gần nhất (để có minh chứng).
-- =====================================================================
alter table profiles add column if not exists dong_y_chia_se boolean;
alter table profiles add column if not exists ngay_dong_y timestamptz;

select dong_y_chia_se, count(*) as so_tai_khoan
from profiles group by dong_y_chia_se order by 1;

-- TUỲ CHỌN (chỉ chạy nếu cô muốn các em ĐANG học khỏi bị khoá chờ bấm đồng ý;
-- khi đó chưa có sự đồng ý rõ ràng của từng em nên cân nhắc kỹ):
--   update profiles set dong_y_chia_se = true, ngay_dong_y = now()
--   where vai_tro = 'hoc_sinh' and dong_y_chia_se is null;
