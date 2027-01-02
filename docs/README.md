# Technical Handbook

Version: 1.0

## QUY TẮC ĐÃ CHỐT, ĐỌC TRƯỚC KHI LÀM (cập nhật 31/12/2026)

Cuộc trò chuyện mới đọc mục này trước tiên. Khi mục này khác một ghi chép cũ trong bộ tài liệu thì theo mục này. Cô Lan chốt điều gì mới thì sửa ngay dòng tương ứng ở đây và ghi thêm vào `16_CHANGELOG.md`.

| Việc | Đã chốt | Nơi trong code |
| --- | --- | --- |
| Thời gian làm bài | Hệ số 1: 45 phút. Hệ số 2, 3 và đề chẩn đoán: 90 phút. Giáo viên đổi được khi giao bài. Bài tự luyện cũng đếm ngược. | `app/services/thoi_gian_logic.py` |
| Làm lại khi còn lượt | Lượt trước ĐÃ NỘP (kể cả hết giờ web tự nộp): đủ thời gian gốc. Lượt trước CHƯA NỘP: thời gian còn lại + 5 phút, không vượt thời gian gốc, chỉ cộng một lần. | như trên |
| Thang điểm | Đủ bốn dạng: trắc nghiệm 3, Đúng/Sai 2, trả lời ngắn 2, tự luận 3. Thiếu dạng: chia đều 10 điểm theo câu, một câu Đúng/Sai tính bằng 4 câu. | changelog 13/12/2026 |
| Lượt hỏi AI của học sinh | 30 lượt mỗi ngày, tính chung thầy/cô AI và khung chat. "Hỏi thêm": 3 lượt. Đề luyện tập: 3 đề mỗi ngày, mỗi đề 20 câu. | `app/core/config.py` |
| Đồng ý chia sẻ | Học sinh chưa đồng ý thì khoá mọi chỗ hỏi AI; tạo đề, làm bài, xem điểm vẫn bình thường. | `profile_service.py` |
| Ngưỡng năng lực | Dưới 50% là Yếu, 50% đến dưới 75% là Cần củng cố, từ 75% là Vững; mỗi đơn vị ít nhất 3 câu. Quy tắc cố định, không dùng AI. | `phan_tich_service.py` |
| Mã lỗi | Chỉ giáo viên thấy. Học sinh chỉ biết mình yếu chương, bài, đơn vị nào. Lớp 10 đã gộp bớt mã (31/12/2026): không tách nhỏ lại, không xoá số mã cũ. | `data/ma_loi/`, changelog 31/12/2026 |
| Bỏ trống bất thường | Không tính vào số liệu chung của lớp, nhưng vẫn đánh giá em đó trên các câu đã làm. | `phan_tich_service.py` |
| Giao bài | Cả lớp chung một đề. Khoá bài thì học sinh không vào làm và không mở đề được. Chọn lớp trên web là thuộc lớp; Google Classroom không bắt buộc. | `bai_giao_service.py` |
| Phạm vi AI | AI không tự nghĩ ra đề, không tự tính đáp án; chỉ giảng theo tài liệu và ngân hàng của cô. Xin học lí thuyết thì hướng về làm đề rồi hỏi câu. | `07_AI_AGENTS.md`, changelog 23 và 30/10/2026 |
| Tiếng Anh | Tiếng Việt là bản gốc, thuật ngữ Anh theo Mỹ. Ngân hàng tiếng Anh: Lớp 10, Chương 1 đến 9. Đề không có bản Anh thì để nguyên tiếng Việt, không trộn. | `28_DA_NGON_NGU.md` |
| Menu giáo viên | Trang chính, Ra đề, Lớp, Giáo viên, Hướng dẫn, Cài đặt. Trang Thống kê cũ không còn trong menu. | `teacher/_base_gv.html` |
| Dọn dữ liệu | Chat 10 ngày; tệp PDF, Word 10 ngày; .tex 1 ngày; hỏi đáp gia sư và lượt làm bài 30 ngày; điểm và bài giao 183 ngày. Đề giáo viên mất hết tệp thì xoá luôn khỏi Đề đã tạo, trừ đề đang giao hoặc đã có bài làm (chỉ ẩn). Không xoá danh sách lớp. | `scripts/cleanup_*.py` |
| Chấm tự luận bằng ảnh | Chưa dùng được. Không viết trong hướng dẫn như đã có. | `chat/lam_bai.html` |

Cách làm việc:

- Sửa trên máy Mac, ghi sổ tay, rồi cô Lan tự chạy `day web`. Claude không đẩy lên GitHub hay VPS, không sửa thẳng trên VPS.
- Tính năng mới phải hỏi cô trước.
- Đổi một quy tắc ở bảng trên thì sửa đủ bốn nơi: code, trang `app/templates/huong_dan.html`, `30_HUONG_DAN_SU_DUNG.md`, bảng này. Chạy `tests/test_huong_dan_khop_code.py` để biết còn sót.
- Thêm chữ Việt trên giao diện thì thêm bản Anh vào `data/i18n/en_ui.json`. `scripts/i18n_trich_chuoi.py --chua-dich` KHÔNG quét được thanh menu `teacher/_base_gv.html`: chữ mới ở đó phải tự thêm.

---

## Đọc theo thứ tự

00_PROJECT_OVERVIEW.md

01_ARCHITECTURE.md

02_FOLDER_STRUCTURE.md

03_DATA_STRUCTURE.md

04_ID_STANDARD.md

05_API_SPECIFICATION.md

06_N8N_WORKFLOW.md

07_AI_AGENTS.md

08_CODE_NODES.md

09_EXAM_GENERATION.md

10_PYTHON_GENERATOR.md

11_LATEX_ENGINE.md

12_DATABASE.md

13_FRONTEND.md

14_DEPLOYMENT.md

15_DEVELOPMENT_ROADMAP.md

16_CHANGELOG.md

17_NAMING_CONVENTIONS.md

18_PROMPT_LIBRARY.md

26_CHAY_NHAP_VA_SUA_CAU.md  (so tay: tim ham tu cau tren web, chay nhap ra PDF, sua, doi ID)

27_DANG_BIEN_THE_VA_NHAP_BAI.md  (so tay: dang A/B/C va bien the _01/_02 khac nhau the nao; quy trinh nhap bai tu giao an; hinh trong phuong an; xuat Word)

28_DA_NGON_NGU.md  (so tay: web va de Viet/Anh; nut ngon ngu; dich ngan hang sang tieng Anh bang scripts/dich_ngan_hang.py; kiem tuong duong Viet/Anh; trang lam bai va gia su AI bang tieng Anh)

30_HUONG_DAN_SU_DUNG.md  (huong dan su dung web cho giao vien va hoc sinh; anh minh hoa o docs/hinh_huong_dan/)

---

Quy tắc:

- Luôn đọc toàn bộ trước khi lập trình.
- Không thay đổi kiến trúc.
- Không đổi tên Workflow.
- Không đổi AI.
- Không đổi Code Node.
- Không đổi ID.
- Chỉ lập trình theo Sổ tay kỹ thuật.
phieu_duyet/  (minh chứng GV duyệt sản phẩm AI: PHIEU_DUYET_<ngày>.html bấm mở đúng dòng + KET_QUA_DUYET.md lưu kết quả duyệt)
