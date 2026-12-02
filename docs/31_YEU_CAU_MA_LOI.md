# 31. YÊU CẦU: Mã lỗi theo ID Python – đánh giá lỗi sai học sinh

> Cô Lan giao 02/12/2026. CHƯA làm: đọc tệp này, gửi đề xuất, CHỜ CÔ DUYỆT rồi mới sửa mã.

## Bối cảnh
Phát triển Ngân hàng đề để ĐÁNH GIÁ LỖI SAI của học sinh sau mỗi lần làm bài, phục vụ "Mô hình 2 – AI hỗ trợ đánh giá chẩn đoán và phản hồi theo lỗi sai" (KH 376/KH-THPTCHV, CV 8148; tổ Toán thí điểm khối 10–11; vận hành 06–20/12/2026, báo cáo đợt 1 trước 22/12/2026).

Đọc trước: docs/04_ID_STANDARD.md, 10_PYTHON_GENERATOR.md, 03_DATA_STRUCTURE.md, 12_DATABASE.md; data/python_bank/math_type.py (MC_SA_answer_text, _chon_ba_nhieu, TL/TF); data/python_bank/toan10/L10_C4.py (ví dụ _c4_do_dai + L10_C4_B7_TH037_MC_A_01); app/services/answer_parser_service.py (trich_dap_an_choice/shortans/tf), diem_service.py, history_service.py (exam_history.chi_tiet_bai_lam), exam_assembler_service.py (tim_dang_ngoai_yccd); data/curriculum/*.json (dang_luyen_tap_them, ngoai_yccd).

## Nguyên tắc mã lỗi (bắt buộc)
1. Mã lỗi đi theo ID của Ngân hàng đề, KHÔNG tạo hệ ID riêng: `<mã năng lực curriculum>.<KHÓA LỖI>`, ví dụ `L10_C4_B7_TH037.CONG_HAI_CANH`.
   - Gốc là mã năng lực (L10_C4_B7_TH037) để truy ngược content, Dang, mức độ, ngoai_yccd. Biết generator_id (…_MC_A_01) thì biết cách hỏi cụ thể.
   - KHÓA LỖI viết hoa không dấu, mô tả bản chất lỗi; mỗi khóa thuộc một LOẠI: KN (khái niệm), CT (công thức), TT (quy trình giải), TD (tính toán/biến đổi/dấu), DK (điều kiện/trường hợp), DC (đọc đề/mô hình hóa), TB (trình bày/lập luận).
   - Mã chung cho mọi năng lực: `<mã năng lực>.KHAC` (sai, chưa xác định), `<mã năng lực>.BO_TRONG` (không làm).
2. KHÔNG gắn lỗi theo chữ A/B/C/D (đề xuất `…_OPT_B` là sai): MC_SA_answer_text xáo phương án mỗi lần sinh; chữ "A" trong MC_A là phiên bản. Lỗi gắn vào CHÍNH PHƯƠNG ÁN NHIỄU ngay lúc Python tạo ra nó.
3. Bảng mã lỗi lưu ở data/ma_loi/L10_C4.json …, mỗi mã có: loai, ten, mo_ta, vi_du_sai, nguyen_nhan, cach_sua, bai_bo_tro (generator_id/mapping_id có sẵn để luyện lại), ngoai_yccd (lấy từ curriculum/mapping).

## Thay đổi kỹ thuật (tương thích ngược – câu cũ chưa có mã vẫn chạy)
- **A.** math_type.py: hàm MC/SA/TF nhận nhiễu dạng (giá_trị, khóa_lỗi) bên cạnh dạng cũ; bỏ trùng vẫn giữ đúng khóa; ghi khóa vào LaTeX dạng ẨN, không in ra đề/PDF/Word (vd chú thích `%%loi:KHOA` trong từng {…} của \choice, hoặc macro rỗng). Kiểm tra pdf_service, word_service, latex_service.
- **B.** answer_parser_service: trich_dap_an_choice trả thêm `{"ma_loi": {"B": "...", ...}}` theo chữ SAU KHI XÁO; trả lời ngắn: so với giá trị nhiễu đã biết → mã lỗi, không khớp → .KHAC; TF: mỗi ý có khóa lỗi riêng; TL: giáo viên chọn mã khi chấm, hoặc AI gợi ý rồi giáo viên duyệt.
- **C.** Khi chấm, exam_history.chi_tiet_bai_lam lưu thêm cho từng câu: generator_id, ma_nang_luc, lua_chon, ma_loi, ngoai_yccd. Không đổi cột cũ; sao lưu trước khi đổi.
- **D.** Python sinh câu: bổ sung khóa lỗi cho nhiễu, LÀM TRƯỚC L10_C4 (vd _c4_do_dai: p+q → CONG_HAI_CANH, cheo/2 ↔ cheo → NHAM_NUA_DUONG_CHEO, |q−p| → TRU_THAY_CONG, a√3 → NHAM_DUONG_CAO_TAM_GIAC_DEU …). Lập báo cáo các hàm chưa có khóa lỗi để làm dần. Không đổi nội dung toán đã duyệt; nhiễu/khóa mới ghi "CLAUDE THEM <ngày> – cô Lan duyệt lại".
- **E.** Thống kê trên web (trang giáo viên, hiện họ tên theo tài khoản học sinh như hiện nay): theo lớp — mã lỗi nhiều nhất, nhóm học sinh theo mã lỗi, câu gây nhiều lỗi; theo học sinh — lỗi lặp lại, tiến bộ trước/sau. Tách riêng lỗi ở dạng ngoai_yccd: "chưa đạt phần mở rộng", không kết luận hổng YCCĐ.
- **F.** Học sinh xem sau khi nộp (trong tài khoản của mình): câu sai → tên lỗi, cách sửa, bài bổ trợ (sinh từ bai_bo_tro).
- **G.** Minh chứng Mô hình 2, xuất .docx (công thức Equation OMML): bảng mã lỗi + bộ câu chẩn đoán; bảng trước – sau can thiệp (đánh dấu bài "chẩn đoán đầu vào" và "kiểm tra lại" sau 3–4 tuần); mẫu nhận xét/bài bổ trợ đã duyệt; biên bản mức độ tiến bộ.
  - GIAI ĐOẠN SAU (chỉ chừa chỗ trong thiết kế): báo cáo xuất ĐỂ NỘP thay họ tên bằng MÃ HỌC SINH; mã do giáo viên bổ sung, ghép theo tài khoản (trường ma_hoc_sinh, nhập tay/Excel). Báo cáo trên web giữ nguyên tên.

## Ràng buộc
- Bảo mật: báo cáo trên web giữ nguyên (học sinh dùng tài khoản riêng); chỉ báo cáo xuất để nộp mới ẩn danh (giai đoạn sau). Gửi bài làm cho AI thì chỉ gửi nội dung, không kèm họ tên/tài khoản; gợi ý AI phải được giáo viên duyệt trước khi tới học sinh.
- Không phát sinh chi phí: gắn mã, chấm, thống kê bằng quy tắc thuần. Việc cần AI trả phí thì báo giá và hỏi cô trước.
- Không làm hỏng tạo đề, chấm, xuất PDF/Word; chạy bộ thử hiện có; thử trên máy rồi mới hỏi cô đưa lên VPS.
- Đọc SGK/SGV ở Desktop/Sach/THPT khi cần, không tra web.

## Quy trình
1. Gửi cô đề xuất ngắn: định dạng khóa lỗi trong LaTeX, cấu trúc data/ma_loi, thay đổi chi_tiet_bai_lam, bảng mã lỗi mẫu cho L10_C4.
2. CHỜ CÔ DUYỆT.
3. Làm theo thứ tự: A → B → C → D (L10_C4) → E → F → G (phần ẩn danh khi xuất để sau).

## Mã lỗi chung `.98` — "Đọc đề chưa kĩ" (CLAUDE THEM 02/12/2026 — cô Lan duyệt lại)
- Gặp khi câu hỏi yêu cầu chọn khẳng định SAI / "không" mà học sinh chọn nhầm một khẳng định ĐÚNG (nhiễu của câu là khẳng định đúng). Chỉ gắn từ đơn vị 038 trở đi (037 giữ nguyên).
- KHÔNG thuộc đơn vị kiến thức nào: thuộc năng lực giao tiếp toán học (đọc hiểu thông tin toán học trong văn bản viết, Chương trình môn Toán 2018, cấp THPT) và phẩm chất trách nhiệm (Thông tư 32/2018/TT-BGDĐT). Lưu ở `data/ma_loi/<chương>.json` → `_meta.ma_chung["98"]`; mã đầy đủ vẫn là `<mã năng lực>.98` để biết sai ở câu nào.
- Phân tích (`phan_tich_service.py`): vẫn tính SAI khi chấm; KHÔNG tính vào tỉ lệ đúng của đơn vị (không làm đơn vị thành Yếu / Cần củng cố) và không vào "lỗi hay gặp" của đơn vị. Báo riêng "thói quen ẩu" (`phan_tich_hoc_sinh()["doc_de"]`, `thong_ke_lop()["hs_thoi_quen_au"]`, một dòng trong `goi_y_giao_vien`) khi có ≥ 2 câu `.98` trong MỘT lần làm bài, hoặc `.98` ≥ 1/3 số câu sai. Gợi ý: đọc kĩ yêu cầu, gạch chân từ khoá đúng / sai / không / khác vectơ đã cho.
- Câu trả lời ngắn "đếm số khẳng định đúng" cho `.00` (không có phương án nhiễu mang nghĩa).
