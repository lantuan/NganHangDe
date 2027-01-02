# CHANGELOG

Version: 2.0

Trạng thái

🟢 Chuẩn chính thức

---

# Mục tiêu

Theo dõi các thay đổi lớn của dự án. Không ghi thay đổi nhỏ như
sửa chính tả hoặc định dạng.

---

===============================================================================

Version 2.0

Ngày

2026-07

Trạng thái

LOCKED

Nội dung

- Chuẩn hóa lại toàn bộ sổ tay kỹ thuật theo đúng luồng thực tế
  đã triển khai và kiểm chứng cùng người phát triển.
- Sửa mã loại câu: DS → TF (Đúng/Sai).
- Thêm ngoại lệ ID: câu TF ra theo chương, không theo bài, ID rút
  gọn L<khối>_C<chương>_TF_<phiên bản>.
- Thêm quy tắc: Curriculum không có mức VDC; mọi câu VDC dùng
  chung curriculum_id mức VD; quyết định VD/VDC nằm ở
  CN_QuestionSelector.
- Rút gọn AI Agent từ nhiều AI dự kiến (RequestParser, ExamPlanner,
  ExamScopeResolver, BlueprintBuilder, PythonSelector...) xuống
  còn đúng 3 AI: CHV_Fun, CHV_Grader, CHV_Analyzer.
- Chuyển toàn bộ bước xác định phạm vi PPCT, xây Blueprint, chọn
  Generator ID sang Code Node (CN_LoadExamScope, CN_BuildBlueprint,
  CN_QuestionSelector) — không dùng AI.
- Thêm CHV_Grader: chấm câu tự luận dựa trên answer/solution có
  sẵn trong Question Object do Python Generator sinh ra.
- Thêm CN_GradeAnswer, CN_MergeGradeResult, CN_AnalyzeResults.
- Thêm WF007_GradeExam.
- Chuẩn hóa Response API theo doc 05 cho toàn bộ endpoint.
- Cập nhật toàn bộ sơ đồ kiến trúc (doc 01), N8N Workflow (doc 06),
  Exam Generation (doc 09), Data Structure (doc 03), Database
  (doc 12), Frontend (doc 13) cho khớp với luồng 3 AI này.
- Cập nhật Prompt Library (doc 18) và System Map (doc 19) tương ứng.

Người thực hiện

Mai Hà Lan

---

# Quy tắc

- Chỉ ghi các thay đổi lớn.
- Không xóa lịch sử phiên bản kể từ Version 2.0 trở đi.
- Phiên bản mới luôn thêm xuống cuối.
- Sau khi phát hành Version 2.0, mọi thay đổi đều phải cập nhật
  Changelog.


===============================================================================

Version 2.1

Ngày

2026-07-19

Nội dung

- Thêm API /api/data/exam-scope/{lop}/{ki_thi}.
- Thêm app/services/exam_scope_service.py:
  - load_scope_heso1: phạm vi bài cho kiểm tra thường xuyên (HeSo1).
  - load_scope_heso23: phạm vi bài cho giữa kỳ/cuối kỳ (HeSo2_HeSo3),
    có chia tỷ lệ 30/70 cho cuối kỳ.
  - load_exam_scope: hàm điều phối (dispatcher) giữa hai case trên.

Người thực hiện

Mai Hà Lan



===== FILE: docs/16_CHANGELOG.md (thêm vào cuối, sau Version 1.1 đã có) =====

===============================================================================

Version 2.2

Ngày

2026-07-19

Nội dung

- Cập nhật 10_PYTHON_GENERATOR.md: chính thức hoá mô hình Generator Function
  nhận tham số (socau, socot/dong) để sinh nhiều mã đề cùng cấu trúc, khác số liệu.
- Cập nhật 03_DATA_STRUCTURE.md: Question Object có thể là chuỗi LaTeX
  (latex_block) thay vì object tách rời field, khi dùng Generator dạng mã đề.
- Ghi nhận math_type.py là thư viện định dạng LaTeX dùng chung cho toàn bộ
  python_bank, không phải Generator Function.
- Quy định: số mã đề (socau) mặc định = 1 cho tài khoản học sinh,
  do tầng FastAPI/n8n quyết định, không đặt cứng trong Generator Function.
- Cập nhật 04_ID_STANDARD.md: chính thức hoá cơ chế "Biến thể nội dung"
  (Content Variant) — một Generator ID có thể có nhiều hàm Python
  (_01, _02, ...) để bổ sung dần độ phong phú ngân hàng đề. Hậu tố _NN
  chỉ tồn tại trong python_bank, không xuất hiện ở Mapping/Curriculum/
  PPCT/Database/API. Bổ sung quy tắc Function Resolution.

Người thực hiện

Mai Hà Lan

===============================================================================

Version 2.3

Ngày

2026-07-28

Nội dung

- Viết app/services/curriculum_service.py (CN_LoadCurriculum):
  load_curriculum, load_curriculum_for_scope, group_by_muc_do.
- Viết lại app/services/exam_blueprint_service.py: build_blueprint
  chọn câu theo curriculum_id (đúng chuẩn doc 04), thêm
  _chon_curriculum_id (round-robin theo bài/mức độ), giới hạn số
  câu tra_loi_ngan/tu_luan tối đa mỗi chương.
- Viết lại app/services/question_selector_service.py: select_questions
  khớp Mapping theo curriculum_id + Loại câu, có cơ chế xoay vòng
  biến thể nội dung (_xoay_vong_bien_the).
- Thêm chế độ nháp `cho_phep_thieu` xuyên suốt build_blueprint,
  select_questions, generate_exam_pdf_auto: khi Mapping/Generator
  còn thiếu, chèn khung "[THIẾU CÂU HỎI: ...]" vào đúng vị trí
  trong PDF thay vì dừng cả đề. Mặc định false (nghiêm ngặt).
- Cập nhật app/services/exam_assembler_service.py: thêm
  _escape_latex (escape ký tự đặc biệt LaTeX: _ % & # $ { } ~ ^ \)
  cho mọi text thô chèn vào tài liệu (curriculum_id, ghi chú lỗi).
- Cập nhật app/services/pdf_service.py: đặt TEXINPUTS trỏ tới
  data/config để pdflatex luôn tìm thấy ex_test.sty bất kể thư mục
  làm việc của subprocess; bắt lỗi FileNotFoundError (thiếu
  pdflatex) và TimeoutExpired rõ ràng.
- Bổ sung data/config/ex_test.sty (bản chính thức "Ex_test v3.3.4",
  Trần Anh Tuấn & Dương Phước Sang) — thay bản dựng tạm trước đó.
- Cập nhật app/routers/exam.py: endpoint /api/exam/generate-pdf-auto
  thêm tham số `dinh_dang` ("pdf" | "tex" | "zip") — Switch_OutputFormat
  rút gọn thành 1 API, trả PDF/TEX/ZIP của CÙNG một lần sinh đề
  (không sinh lại nên không lệch câu hỏi giữa các định dạng).
- Sửa lỗi cài đặt hệ thống trên VPS: PATH thiếu trong systemd
  service khiến không gọi được pdflatex; cài texlive-lang-other
  cho font tiếng Việt.
- Xác nhận: các file app/core/security.py, app/core/supabase.py,
  app/models/user.py, app/routers/auth.py, app/routers/chat.py,
  app/routers/home.py, app/services/supabase_service.py là công
  việc của Mai Hà Lan làm song song (đăng nhập/đăng ký qua
  Supabase, trang Chat AI nối n8n) — chưa có trong sổ tay trước
  Version 2.3, nay được ghi nhận chính thức.
- Ghi nhận: app/routers/ai.py, app/routers/api.py, app/services/
  ai_service.py, app/services/exam_service.py, app/services/
  request_parser.py hiện đang RỖNG (file trống, chưa triển khai) —
  vai trò dự kiến của các file này (phân tích ngôn ngữ tự nhiên,
  cầu nối Chat → API sinh đề) đang tạm thời đảm nhiệm bởi n8n
  (CHV_Fun) theo doc 06 Version 2.3.
- Xác nhận sai lệch giữa doc 05 (API_SPECIFICATION) và API thực tế
  đang chạy: các route thực tế nằm dưới /api/exam/... (scope,
  generator, resolve-rules, blueprint, blueprint-and-select,
  select-questions, generate-pdf, generate-pdf-auto) khác với
  route dự kiến ban đầu (/api/exam/generate, /api/exam/pdf,
  /api/exam/latex...). Xem mục "Hiện trạng triển khai" trong
  doc 05 Version 2.3.

Người thực hiện

Mai Hà Lan


===============================================================================

Version 2.4

Ngày

2026-08-06

Nội dung

- Sửa lỗi frontend/backend không khớp response (chat.html kỳ vọng
  data.reply nhưng backend trả shape khác) — nguyên nhân chính khiến
  chat báo "Lỗi kết nối" dù n8n đã xử lý thành công.
- Thêm phiên đăng nhập thật: app/core/deps.py (get_current_user đọc
  cookie sb_access_token, xác thực qua Supabase); /chat bắt buộc
  đăng nhập, chưa đăng nhập thì chuyển hướng /login; /login set
  cookie HttpOnly sb_access_token + sb_refresh_token; thêm /logout.
- Thêm lưu lịch sử hội thoại: bảng chat_history (mỗi dòng 1 tin
  nhắn, gắn user_id + conversation_id do frontend sinh bằng
  crypto.randomUUID() và giữ nguyên trong suốt 1 cuộc chat).
- Thêm lưu đề đã sinh: bảng de_da_sinh (metadata mỗi lần sinh đề:
  user_id, conversation_id, lop, role, loai_he_so, ki_thi,
  pham_vi_chuong) và file_de (đường dẫn file: de/loigiai/tex, gắn
  de_id).
  ĐỘ LỆCH SO VỚI DOC 12: doc 12 đặt tên 2 bảng này là exam_history/
  exam_files, nhưng exam_history đã tồn tại sẵn trong DB với vai trò
  khác (lưu kết quả chấm bài: diem, chi_tiet_bai_lam — tương ứng
  learning_history trong doc 12). Để tránh xung đột, dùng tên mới
  de_da_sinh/file_de. Cần rà soát lại khi triển khai WF007 (chấm bài)
  để không đặt trùng tên lần nữa.
- RLS (Row Level Security) tắt trên cả 3 bảng mới (chat_history,
  de_da_sinh, file_de) — chủ đích: chỉ FastAPI được đọc/ghi các bảng
  này, đúng nguyên tắc "Frontend không đọc Database trực tiếp"
  (doc 13), nên không cần RLS theo policy của từng user.
- Thêm tính năng "xuất đáp án": endpoint POST /api/exam/export-loigiai
  nhận conversation_id, lấy đề đã sinh gần nhất trong hội thoại đó
  từ de_da_sinh/file_de, đổi \usepackage[dethi]{ex_test} thành
  \usepackage[loigiai]{ex_test} trong file .tex đã lưu rồi biên dịch
  lại — KHÔNG chọn lại câu hỏi, không sinh lại đề. Nếu đề đã bị dọn
  (quá 1 ngày) thì trả lỗi 410 yêu cầu tạo đề mới.
- n8n: thêm nhánh nhận diện "xuất đáp án" — CHV_Fun đã có sẵn task
  download_file, thêm Switch rule 6 (task == "download_file"), thêm
  node Goi_API_XuatDapAn (nhân bản từ Goi_API_Sinh_De, gọi
  /api/exam/export-loigiai) nối vào Respond to Webhook.
- Thêm cron dọn file cũ: scripts/cleanup_old_files.py, chạy 3h sáng
  mỗi ngày, xoá file trong data/exports, data/temp,
  app/static/downloads cũ hơn 1 ngày. Đánh đổi đã thống nhất với
  người dùng: yêu cầu "xuất đáp án" cho đề tạo hơn 1 ngày trước sẽ
  không tái sử dụng được, phải tạo đề mới.
- Frontend chat.html: thêm nút "Về trang chủ"; thêm 2 hàm
  taiDanhSachLichSu()/moHoiThoai() đọc GET /api/chat/history và
  GET /api/chat/history/{conversation_id} để hiện lịch sử hội thoại
  thật ở sidebar (thay 3 mục giả cứng), bấm vào 1 mục sẽ nạp lại
  đúng conversation_id và toàn bộ tin nhắn cũ để tiếp tục hội thoại.
- Backend: thêm GET /api/chat/history, GET /api/chat/history/
  {conversation_id} (app/routers/chat.py) và app/services/
  history_service.py (toàn bộ hàm đọc/ghi chat_history, de_da_sinh,
  file_de — có try/except, lỗi Supabase không làm crash chat).

Ghi nhận còn thiếu / để sau

- Switch trong n8n còn 4 rule cũ (analyze_result, study_advice,
  history, general_chat) không khớp với bất kỳ giá trị task nào
  CHV_Fun thực tế trả về — code chết, cần dọn khi làm WF002/WF003.
- WF001-WF007 trong doc 06 vẫn là mục tiêu kiến trúc, thực tế mới
  triển khai 2 nhánh (sinh đề, xuất đáp án) trong 1 workflow gộp,
  chưa tách thành các Workflow độc lập như doc 06 mô tả.
- Chưa cập nhật nginx config vào git (deploy/nginx/).

Người thực hiện

Mai Hà Lan (cùng Claude)


===============================================================================

Version 2.5

Ngày

2026-08-06

Nội dung

- Bắt đầu Giai đoạn A hướng tới WF007_GradeExam (chấm bài), theo lộ trình
  đã thống nhất: WF007 (chấm bài) -> WF003 (phân tích học lực) -> WF002
  (sinh đề theo năng lực), vì WF003/WF002 đều cần dữ liệu điểm số có được
  từ WF007 trước.
- Phát hiện quan trọng: hệ thống hiện tại không có "Question Object" tách
  field (generator_id, answer, solution...) như doc 03 mô tả cho Generator
  dạng mã đề — mỗi câu chỉ là 1 chuỗi LaTeX (latex_block). Tuy nhiên đáp án
  ĐÃ có sẵn trong chuỗi đó dưới dạng macro của ex_test.sty (\True đánh dấu
  đáp án đúng trong \choice, \shortans chứa đáp án tự luận ngắn, \loigiai
  chứa lời giải) — không cần sửa từng hàm sinh câu trong ngân hàng đề.
- Thêm app/services/answer_parser_service.py (CN_GradeAnswer — bước chuẩn
  bị): đọc latex_block bằng cách đếm ngoặc {} lồng nhau (không dùng regex
  đơn giản, vì nội dung LaTeX bên trong có thể chứa {} lồng như \frac{a}{b}),
  trích được: loai_cau (MC/SA/TL), dap_an_dung, phuong_an (4 lựa chọn A-D
  cho MC), loi_giai. Đã kiểm chứng bằng dữ liệu thật qua endpoint debug
  POST /api/exam/debug-parse-answer.
- Hạn chế đã biết: câu tự luận nhiều ý nhỏ dùng lệnh \SA{...} (bí danh của
  \shortans, xem TL_answer_const trong math_type.py) cho đáp số TỪNG Ý —
  bộ trích hiện tại chưa tách được đáp số riêng từng ý, chỉ lấy được lời
  giải chung. Cần tinh chỉnh thêm khi làm chấm câu tự luận nhiều ý.
- Sửa app/services/exam_assembler_service.py: trong lúc sinh đề (đúng 1
  lần gọi generate_exam_pdf_auto, KHÔNG sinh lại câu hỏi), trích đáp án
  của từng câu ngay từ latex_block vừa dùng để ghép PDF, lưu thành 1 file
  JSON (data/temp/{filename}_dapan.json) — đảm bảo JSON này luôn khớp
  100% với đúng đề PDF đã phát cho học sinh trong lần sinh đó.
- Lưu đường dẫn JSON đáp án vào bảng file_de với loai_file = "dapan_json".
  Phải sửa lại CHECK constraint file_de_loai_file_check trên Supabase
  (trước đó chỉ cho phép de/tex/loigiai) để thêm giá trị dapan_json.

Ghi nhận lỗi phát hiện thêm (chưa sửa, để sau)

- Khi yêu cầu tạo đề bằng tên chủ đề (vd "chương mệnh đề") thay vì số
  chương (vd "chương 1"), pham_vi_chuong bị CHV_Fun/n8n trả về sai định
  dạng (vd "menh_de" thay vì "chuong_1"), làm crash
  exam_scope_service.load_scope_heso1 (int("menh_de") lỗi ValueError).
  Không liên quan tới Version 2.5, phát hiện tình cờ khi test.

Người thực hiện

Mai Hà Lan (cùng Claude)


===============================================================================

Version 2.3

Ngày

2026-07-28

Nội dung

- Gộp CN_LoadCurriculum, CN_BuildBlueprint, CN_LoadMapping,
  CN_QuestionSelector, CN_CallPythonGenerator, CN_ExamAssembler thành 1 hàm
  generate_exam_pdf_auto() trong app/services/exam_assembler_service.py,
  chạy trong tiến trình FastAPI (không còn là Code Node riêng trong n8n).
- n8n WF001 chỉ còn 2 việc: CHV_Fun (suy ra tham số JSON) + HTTP Request
  gọi thẳng POST /api/exam/generate-pdf-auto, nhận file nhị phân trả về.
- Thêm API POST /api/exam/generate-pdf-auto (lop, tieu_de, role, loai_he_so,
  ki_thi, pham_vi_chuong, cau_truc_tu_hoc_sinh, socau_ma_de, cho_phep_thieu,
  dinh_dang) — trả file PDF/TEX/ZIP.
- CN_QuestionValidator chưa triển khai; thay bằng cơ chế cho_phep_thieu
  (chế độ nháp, hiện khung "[THIẾU CÂU HỎI: ...]" thay vì lỗi dừng cả đề).
- Đăng nhập/Đăng ký triển khai thực tế bằng Supabase Auth + trang HTML
  (Jinja2), không phải API JSON /api/auth/* như dự kiến ban đầu.

Người thực hiện

Mai Hà Lan

===============================================================================

Version 2.4

Ngày

2026-08-06

Nội dung

- /chat bắt buộc đăng nhập, nhận {message, conversation_id}, giữ đúng 1
  conversation_id trong suốt phiên chat (không tạo lại khi gửi tin tiếp).
- Thêm GET /api/chat/history và GET /api/chat/history/{conversation_id}.
- Thêm POST /api/exam/export-loigiai (tái sử dụng đề vừa sinh gần nhất
  trong hội thoại để xuất PDF lời giải, không sinh lại đề).
- Login/Register dùng Supabase Auth, set cookie sb_access_token,
  sb_refresh_token.
- Database: đề đã sinh lưu ở 2 bảng mới — de_da_sinh (metadata mỗi lần
  sinh đề) và file_de (đường dẫn file, loai_file ∈ {de, tex, loigiai}).
  exam_history (bảng có sẵn từ trước) đổi vai trò sang lưu kết quả chấm
  bài thay vì lưu đề. RLS tắt trên de_da_sinh, file_de, chat_history
  (chủ đích — chỉ FastAPI được đọc/ghi).
- Frontend: đã có chat AI sinh đề qua hội thoại, xuất đáp án, lịch sử hội
  thoại thật ở sidebar, nút "Về trang chủ". Chưa có: dashboard, làm bài
  online, phân tích học tập, nút "Luyện tập ngay", quản lý lớp/tài khoản.

Người thực hiện

Mai Hà Lan

===============================================================================

Version 2.5

Ngày

2026-08-06

Nội dung

- file_de.loai_file bổ sung giá trị thứ 4: dapan_json (chuẩn bị dữ liệu
  cho bước chấm bài — WF007). Sửa CHECK constraint file_de_loai_file_check
  trên Supabase để cho phép giá trị mới.

Người thực hiện

Mai Hà Lan

===============================================================================

Version 2.6

Ngày

2026-08-07

Nội dung

- Giai đoạn A (chấm bài tự động MC/SA) hoàn tất A1-A4:
  - A1: app/services/answer_parser_service.py — trích đáp án đúng và lời
    giải từ latex_block do Generator Function trả về.
  - A2: Mỗi lần sinh đề tự động lưu đáp án từng câu thành JSON
    (data/temp/{ten_file}_dapan.json), đăng ký vào file_de với
    loai_file = dapan_json.
  - A3: Thêm POST /api/exam/grade — chấm tự động câu MC/SA bằng so khớp
    trực tiếp với JSON đáp án đã lưu ở A2; câu TL trả về trạng thái
    can_cham_tay kèm loi_giai (chờ CHV_Grader).
  - A4: Kết quả chấm được lưu vào bảng exam_history (student_id,
    de_thi_id, diem, created_at).
- Bugfix: trigger on_auth_user_created (hàm handle_new_user) chỉ có hiệu
  lực cho tài khoản đăng ký SAU khi trigger được tạo; các tài khoản đăng
  ký trước đó bị thiếu dòng profiles tương ứng, gây lỗi khóa ngoại khi
  ghi exam_history. Đã backfill thủ công cho các tài khoản đang thiếu.
- RLS: tắt row level security cho bảng exam_history (bảng có từ trước
  Version 2.0, không nằm trong nhóm 3 bảng đã tắt RLS ở Version 2.4).
- Ghi chú tồn đọng: format Grade Result thực tế trả về từ /api/exam/grade
  (so_thu_tu, loai_cau, dung, dap_an_hoc_sinh, dap_an_dung, trang_thai,
  loi_giai) CHƯA khớp hoàn toàn với schema Grade Result mô tả ở
  docs/03_DATA_STRUCTURE.md (question_id, dung_sai_hoac_diem, diem_toi_da,
  nhan_xet, tags). Cần quyết định trước khi xây CHV_Grader.

Người thực hiện

Mai Hà Lan


===============================================================================

Version 2.7

Ngày

2026-08-07

Nội dung

- Sửa /api/exam/grade để trả đúng schema Grade Result theo
  docs/03_DATA_STRUCTURE.md: mỗi câu trong chi_tiet nay có đủ question_id,
  loai_cau, dung_sai_hoac_diem, diem_toi_da, nhan_xet, chuong, bai, tags
  (bên cạnh các field hiển thị cũ: so_thu_tu, dap_an_hoc_sinh, dap_an_dung,
  loi_giai, trang_thai — giữ lại vì doc 03 dùng "Gồm" chứ không giới hạn
  chỉ đúng các field liệt kê).
- Thêm app/services/mapping_service.py::trich_chuong_bai(generator_id) —
  suy ra (chuong, bai) từ Generator ID theo quy tắc ID Standard (doc 04).
- tags hiện luôn là [] (chưa nối với trường "Dang" trong Mapping) — cần bổ
  sung khi làm CN_AnalyzeResults nếu muốn phân tích điểm yếu theo dạng bài.
- Đã kiểm chứng full: gọi /api/exam/grade với dữ liệu thật, xác nhận
  exam_history.chi_tiet_bai_lam lưu đúng field mới, điểm tổng không đổi
  (7.5, không có regression so với Version 2.6).

Người thực hiện

Mai Hà Lan

===============================================================================

Version 2.8

Ngày

2026-08-12

Nội dung

- Quyết định luồng chấm bài chính thức: học sinh làm bài trên giấy in
  (đề PDF + Phiếu trả lời trắc nghiệm CHUẨN của Bộ GD&ĐT, không tự thiết
  kế phiếu riêng), chụp ảnh gửi lên để AI chấm — thay cho phương án làm
  bài online/quét bài tự động ban đầu dự kiến.
- n8n: thêm 2 nhánh Webhook độc lập trong CÙNG workflow NganHangDe (không
  đi qua CHV_Fun/Switch — đây là các lệnh gọi máy-tới-máy, không phải hội
  thoại tự nhiên):
  - doc-phieu-tra-loi -> Convert to File (Move Base64 String to File,
    chuyển field anh_base64 thành binary thật) -> DocPhieuTraLoi (AI
    Agent, model google/gemini-2.0-flash-001, bật "Automatically
    Passthrough Binary Images") -> Respond to Webhook. Đọc ảnh Phiếu
    TLTN đã tô (MC/TF/SA theo so_luong yêu cầu), trả JSON
    {mc, tf, sa} theo vị trí thứ tự trong từng phần.
  - cham-tu-luan -> Convert to File (cùng cơ chế) -> CHV_Grader (AI
    Agent, model google/gemini-2.5-flash) -> Respond to Webhook. Đọc
    ảnh bài làm Tự luận viết tay, chấm theo danh_sach_cau (dap_an_mau =
    loi_giai của từng câu), trả thẳng mảng Grade Result đúng schema
    doc 03.
  - Cả 2 node Respond to Webhook đều phải strip rào markdown
    (```json ... ```) trước JSON.parse vì model đôi khi tự thêm dù đã
    yêu cầu "chỉ trả JSON" trong System Message — dùng
    .replace(/```json/g,'').replace(/```/g,'').trim() trong expression.
  - Đã kiểm chứng: cả 2 node đọc ảnh THẬT (không bịa dữ liệu) — xác nhận
    qua test model text-only vs vision (báo lỗi rõ ràng "No endpoints
    found that support image input" khi chọn nhầm model không hỗ trợ
    ảnh) và test ảnh trắng/không khớp nội dung (model trả null/báo
    "không có nội dung để chấm" thay vì bịa đáp án).
- FastAPI: thêm app/services/grade_photo_service.py + POST
  /api/exam/grade-photo (app/routers/exam.py). Nhận de_id hoặc
  conversation_id, user_id, anh_phieu_base64, anh_tuluan_base64. Tách
  danh_sach_dap_an (đã lưu từ lúc sinh đề, xem Version 2.5) thành 4 nhóm
  MC/SA/TF/TL, gọi 2 webhook n8n ở trên, so khớp MC/SA với dap_an_dung để
  ra đúng/sai, nhận thẳng kết quả TL từ CHV_Grader, gộp thành 1 mảng
  Grade Result (doc 03), lưu vào exam_history nếu có user_id.
- Thêm 2 biến môi trường N8N_WEBHOOK_DOC_PHIEU, N8N_WEBHOOK_CHAM_TU_LUAN
  (app/core/config.py, .env) — trỏ tới URL Production của 2 webhook trên
  (không dùng URL Test).
- HẠN CHẾ ĐÃ BIẾT (chưa xử lý, để sau theo yêu cầu): answer_parser_service
  chưa trích được đáp án đúng cho câu Đúng/Sai (TF, \choiceTFn/\choiceTFt)
  -> mọi câu TF hiện bị lưu nhầm loai_cau="TL" trong *_dapan.json (không
  có dap_an_dung). grade_photo_service dùng generator_id (chứa "_TF_") để
  tách riêng câu TF ra khỏi câu TL thật khi định tuyến ảnh, nhưng CHƯA
  thể tự chấm đúng/sai cho TF (không có đáp án đúng để so sánh) — câu TF
  luôn trả trang_thai="can_cham_tay". Cần sửa answer_parser_service
  trước khi TF chấm tự động được.
- Đã kiểm chứng end-to-end trên production (sinh đề thật qua web, gọi
  POST /api/exam/grade-photo thật, cả 2 webhook n8n Production URL) —
  không lỗi 500/502, đúng schema Grade Result. Ảnh dùng để test là ảnh
  giả (không phải phiếu đã tô/bài làm thật) nên điểm ra 0 — CHƯA kiểm
  chứng độ chính xác đọc ảnh thật (cần bản in để tô/viết tay thật, để
  sau khi có điều kiện in ấn).

Người thực hiện

Mai Hà Lan (cùng Claude)


===============================================================================

Version 2.9

Ngày

2026-08-13

Nội dung

- Đơn giản hoá trang đăng nhập (app/templates/auth/login.html): xoá 4
  link nav placeholder (Tính năng/Giải pháp/Bảng giá/Tài liệu) không dẫn
  đi đâu, chỉ giữ logo + Đăng ký.
- "Ghi nhớ đăng nhập" chuyển từ checkbox trang trí sang có tác dụng thật:
  app/routers/auth.py::login() nhận thêm tham số remember (Form); nếu
  tick thì cookie sb_access_token/sb_refresh_token sống lâu như cũ (7/30
  ngày), không tick thì set session cookie (không truyền max_age — tự
  hết khi đóng trình duyệt).
- "Đăng nhập bằng Google" chuyển từ nút trang trí sang OAuth thật qua
  Supabase, theo mô hình client-side.
- CẦN NGƯỜI DÙNG TỰ CẤU HÌNH: bật Google provider trong Supabase
  Dashboard, tạo OAuth Client ID/Secret ở Google Cloud Console, khai báo
  Redirect URL https://nganhangdechv.tech/auth/callback trong Supabase
  Dashboard. Xác nhận SUPABASE_KEY trong .env là khoá "anon public".
- CHƯA kiểm chứng end-to-end (cần cấu hình Dashboard xong mới bấm thử
  được nút Google thật trên production).

Người thực hiện

Mai Hà Lan (cùng Claude)


===============================================================================

Version 2.10

Ngày

2026-08-14

Nội dung

- Xac nhan: nguoi dung da tu cau hinh xong Google Cloud Console + Supabase
  Dashboard (Version 2.9) - da bat Google provider, tao OAuth Client
  ID/Secret, dang nhap Google hoat dong that tren production.
- login.html: logo "Ngan Hang De" tren header gio bam vao ve trang chu
  "/" (truoc do la <div> tinh, khong bam duoc).
- "Quen mat khau?" chuyen tu link chet (href="#") sang tro toi trang that
  /forgot-password.
- Them app/templates/auth/forgot_password.html: form nhap email, goi
  supabaseClient.auth.resetPasswordForEmail(email, {redirectTo:
  origin + "/reset-password"}) - Supabase gui email chua link dat lai
  mat khau (hoan toan client-side, khong qua backend).
- Them app/templates/auth/reset_password.html: trang nguoi dung mo tu
  link trong email, Supabase JS tu doc token khoi phuc (recovery) trong
  URL fragment va tu thiet lap phien lam viec khi createClient() chay,
  form nhap mat khau moi 2 lan goi supabaseClient.auth.updateUser({
  password}) de doi mat khau that.
- Them GET /forgot-password va GET /reset-password (app/routers/auth.py)
  - deu truyen supabase_url/supabase_anon_key qua Jinja2 context giong
  /login, de Supabase JS o 2 trang nay hoat dong.
- CAN NGUOI DUNG TU CAU HINH THEM: Supabase Dashboard > Authentication >
  URL Configuration > Redirect URLs - them
  https://nganhangdechv.tech/reset-password vao danh sach cho phep (neu
  chua co thi link trong email dat lai mat khau se bi Supabase tu choi
  redirect).
- CHUA kiem chung end-to-end (can nguoi dung tu bam thu gui email that
  tren production sau khi da them Redirect URL o tren).

Người thực hiện

Mai Hà Lan (cùng Claude)


===============================================================================

Version 2.11

Ngày

2026-08-14

Nội dung

- register.html: logo "Ngan Hang De" o ca ben trai (desktop) va o giao
  dien mobile gio bam vao ve trang chu "/" (truoc do la <div>/<span>
  tinh, khong bam duoc); doi ten hien thi thanh "Ngan Hang De AI" cho
  dung ten that cua website.
- Dong bo ten thuong hieu "Ngan Hang De AI" (thay vi "Ngan Hang De" cut
  ngan) o tat ca cac trang xac thuc con lai: login.html (title, logo
  header, loi chao, footer ban quyen), forgot_password.html,
  reset_password.html, callback.html (title + logo/loi chao).
- register.html: link "Dang nhap" o footer chuyen tu link chet (href="#")
  sang tro toi trang that /login.
- Sua loi trang /register/teacher bao loi khi bam nut "Giao vien": route
  nay truoc do render template auth/register_teacher.html (khong ton
  tai trong repo) gay TemplateNotFound. Doi sang render lai template
  auth/teacher_coming_soon.html co san (trang "Sap ra mat" voi icon
  cong truong 🚧), dong thoi viet lai doan gioi thieu cho di dom hon va
  sua nut "Quay lai" tro dung ve /register (truoc do la href="#").
- register.html: bo nut "Tiep tuc" (id="next-btn") vi khong con tac
  dung — 2 the Hoc sinh/Giao vien da dieu huong thang toi
  /register/student, /register/teacher ngay khi bam, khong con di qua
  buoc chon-vai-tro-roi-bam-tiep-tuc (selectRole()/nextStep()) nhu
  thiet ke cu.
- register.html: them hieu ung hover cho thanh chi bao 2 doan ngay tren
  2 the Hoc sinh/Giao vien (truoc do la thanh tinh, khong doi mau) — di
  chuot vao the Hoc sinh thi doan trai chuyen xanh (bg-primary), di
  chuot vao the Giao vien thi doan phai chuyen xanh, dung
  document.getElementById('role-student'/'role-teacher').addEventListener
  ('mouseenter', ...) doi class Tailwind cua step-indicator-1/2.

Người thực hiện

Mai Hà Lan (cùng Claude)


===============================================================================

Version 2.12

Ngày

2026-08-14

Nội dung

- teacher_coming_soon.html (trang "Sap ra mat" khi bam the Giao vien o
  /register/teacher): bo nav "Tinh nang / Bang gia / Huong dan" o header
  vi ca 3 deu la link chet (href="#") khong dan di dau.
- teacher_coming_soon.html: nut "Dang nhap" / "Dang ky" o header truoc
  do la <button> khong co tac dung, doi thanh <a href="/login">,
  <a href="/register"> tro dung ve 2 trang that.
- teacher_coming_soon.html: logo "Ngan Hang De AI" goc trai header gio
  bam vao ve trang chu "/" (truoc do la <div> tinh, khong bam duoc).

Người thực hiện

Mai Hà Lan (cùng Claude)


===============================================================================

Version 2.13

Ngày

2026-08-14

Nội dung

- register_student.html: logo "Ngan Hang De AI" goc trai header gio bam
  vao ve trang chu "/" (truoc do la <div> tinh, khong bam duoc).
- register_student.html: bo nav "Tinh nang / Ve chung toi" o header vi
  ca 2 deu la link chet (href="#") khong dan di dau.
- register_student.html: nut "Login" o header doi thanh "Dang nhap" (dung
  tieng Viet giong cac trang khac), tu <button> khong co tac dung doi
  thanh <a href="/login"> tro dung ve trang dang nhap that.
- SUA LOI QUAN TRONG: URL Google Fonts nap icon Material Symbols
  Outlined trong register_student.html bi sai cu phap (chi khai bao 1
  truc "wght@100..700,0..1" nhung dua vao 2 khoang gia tri, thieu khai
  bao truc "FILL") - da kiem chung Google Fonts API tra ve RONG cho URL
  loi nay. He qua: font icon khong tai duoc, trinh duyet hien chu that
  "person"/"mail"/"lock"/"lock_reset" (Inter, roi vao dung 1 vung dem
  danh cho icon 24px) de chong len chu vi du (placeholder) trong 4 o
  nhap Ho ten/Email/Mat khau/Xac nhan mat khau - day chinh la nguyen
  nhan bao loi "chu huong dan va vi du chong len nhau". Sua URL thanh
  "wght,FILL@100..700,0..1" (giong dung mau da dung o cac trang
  login.html, register.html, teacher_coming_soon.html).
- title trang doi tu "QuizAI" (ten sot lai tu ban mau) sang
  "Ngan Hang De AI" cho dung thuong hieu; placeholder o Email cung doi
  tu "hocsinh@quizai.vn" sang "hocsinh@email.com".

Người thực hiện

Mai Hà Lan (cùng Claude)


===============================================================================

Version 2.14

Ngày

2026-08-14

Nội dung

- register_student.html: them nut "Dang ky bang Google" (thanh chia
  "Hoac" + nut, ngay duoi nut "Dang ky" thuong) - dung chung 1 luong
  OAuth voi trang /login: signInWithOAuth (client-side, Supabase JS)
  -> redirect /auth/callback (trang trung chuyen co san) -> POST
  /auth/set-session (endpoint co san) -> set cookie -> /chat. Khong
  them route/endpoint moi, tai su dung toan bo ha tang OAuth da xay o
  Version 2.9.
- app/routers/auth.py: GET /register/student gio truyen them
  supabase_url/supabase_anon_key qua Jinja2 context (truoc do khong
  truyen gi ca) de Supabase JS tren trang nay chay duoc; ca nhanh loi
  cua POST /register/student (dang ky email/mat khau that bai, render
  lai chinh trang nay kem thong bao loi) cung duoc bo sung 2 gia tri
  nay de nut Google khong bi vo tac dung khi dang hien loi.
- Ghi chu ky thuat: khong can phan biet "vai tro" (hoc sinh/giao vien)
  khi dang ky bang Google, vi luong dang ky bang email/mat khau hien
  tai (supabase_service.sign_up) cung KHONG luu truong role nao vao
  user_metadata (chi luu fullname) - he thong hien chua co co che phan
  quyen theo role o buoc dang ky, nen nut Google o day an toan, khong
  lam lech logic sẵn co.

Người thực hiện

Mai Hà Lan (cùng Claude)


===============================================================================

Version 2.15

Ngày

2026-08-14

Nội dung

- Sua Supabase Dashboard > Authentication > URL Configuration: Site URL
  doi tu localhost:3000 sang https://nganhangdechv.tech; Redirect URLs
  bo sung https://nganhangdechv.tech/auth/callback - truoc do thieu nen
  OAuth luon redirect ve localhost:3000 sau khi dang nhap/dang ky bang
  Google tren production.
- Sua ham handle_new_user (Supabase Database Function, trigger
  on_auth_user_created - da ghi nhan lan dau o Version 2.6): truoc do
  chi doc new.raw_user_meta_data ->> 'fullname', dung cho luong dang ky
  email/mat khau (co gui key fullname tu supabase_service.sign_up) nhung
  KHONG dung cho luong Google OAuth (Google tra ve key full_name/name,
  khong phai fullname) -> ho_ten bi NULL -> insert vao public.profiles
  that bai vi cot ho_ten NOT NULL -> loi "Database error saving new
  user" khi dang ky tai khoan Google moi. Sua thanh coalesce lan luot
  fullname -> full_name -> name -> phan truoc @ cua email, dam bao
  ho_ten khong bao gio NULL du dang ky bang duong nao.
- Da kiem chung end-to-end tren production: dang ky tai khoan Google
  moi thanh cong, vao duoc /chat.

Người thực hiện

Mai Hà Lan (cùng Claude)

===============================================================================

Version 2.16

Ngày

2026-08-14

Nội dung

- chat.html: sua font-size nut Gui / + Chat moi / Danh gia hoc luc -
  truoc do CSS chi reset font-family cho button/input/textarea, khong
  reset font-size, nen cac nut nay dung font-size mac dinh cua trinh
  duyet cho form control (nho hon han text thuong), khac voi cac trang
  khac dung Tailwind (da co san text-base/text-lg). Them font-size:
  16px mac dinh cho button/input/textarea, rieng #new-chat-btn/#send-btn
  len 18px cho dong bo voi cac nut CTA o trang dang nhap/dang ky.
- chat.html: logo "Ngan Hang De AI" o sidebar gio bam vao ve trang chu
  "/" (truoc do la <div> tinh, khong bam duoc).
- chat.html: bo nut Home rieng o goc phai header (da thua viec vi logo
  da lam duoc); thay bang the "account-badge" hien ten hien thi + email
  cua tai khoan dang dang nhap, giup nguoi dung phan biet dang dung tai
  khoan nao khi lam bai (hay gap khi mot nguoi dung nhieu tai khoan
  Google/email khac nhau).
- app/routers/chat.py: GET /chat gio truyen them user_email +
  user_display_name qua Jinja2 context. user_display_name uu tien
  user_metadata['fullname'] (dang ky email/mat khau) -> 'full_name'/
  'name' (Google OAuth) -> fallback ve chinh email neu khong co field
  nao.

Người thực hiện

Mai Hà Lan (cùng Claude)


===============================================================================

Version 2.17

Ngày

2026-08-15

Nội dung

- Quyet dinh kien truc quan ly lop (thay cho phuong an dong bo Google
  Classroom API da can nhac o Version 2.16 - qua phuc tap, khong lam):
  hoc sinh TU CHON lop cua minh khi dang nhap lan dau (khong doi chieu
  email tu dong), diem so/cham bai van thuc hien tren Google Classroom
  nhu giao vien dang lam, web nay chi can biet "em nay lop nao" de gom
  du lieu (sinh de/thong ke) theo lop sau nay.
- Them app/core/lop_config.py: DANH_SACH_LOP (dict khoi -> danh sach
  ten lop), hien tai co khoi 10 va 11 (13 lop moi khoi: C1A, C1B, C2A,
  C2B, C3A, C3B, C4, C5A, C5B, C6, C7, C8, C9 - dung ten that tren
  Google Classroom). Khoi 12 se them sau khi giao vien tao xong lop
  tren Classroom - chi can them 1 dong vao file nay, khong phai sua
  code cho nao khac.
- Them app/services/supabase_service.py::lay_lop_hoc_sinh(user_id) va
  cap_nhat_lop_hoc_sinh(user_id, khoi, lop) - doc/ghi 2 cot khoi, lop
  moi trong bang public.profiles.
- Them GET/POST /chon-lop (app/routers/chat.py) va template moi
  app/templates/chat/chon_lop.html: hoc sinh chon 1 trong danh sach
  lop (dropdown co nhom theo Khoi 10/Khoi 11), luu vao profiles.khoi/
  profiles.lop, quay ve /chat. Hoc sinh co the tu quay lai trang nay
  doi lop bat cu luc nao (khong khoa sau khi chon).
- GET /chat gio kiem tra profiles.lop truoc khi cho vao chat: chua
  chon thi chuyen huong /chon-lop, da chon thi truyen them user_khoi/
  user_lop vao context, hien them 1 dong "Khoi X - Lop Y" trong
  account-badge o header (canh ten/email) de hoc sinh biet dang o
  lop nao.
- CAN NGUOI DUNG TU CHAY SQL TREN SUPABASE (SQL Editor) TRUOC KHI
  DUNG TINH NANG NAY - bang public.profiles chua co 2 cot khoi, lop:
      alter table public.profiles
        add column if not exists khoi text,
        add column if not exists lop text;
      alter table public.profiles disable row level security;
  Dong disable RLS de dam bao FastAPI (dung anon key, khong phai JWT
  rieng tung user) doc/ghi duoc 2 cot nay - dung nguyen tac da ap dung
  cho chat_history, de_da_sinh, file_de, exam_history tu Version 2.4/
  2.6 ("chi FastAPI duoc doc/ghi cac bang du lieu app tu quan ly").
- CHUA kiem chung end-to-end tren production (can nguoi dung chay SQL
  o tren truoc, roi thu dang nhap/dang ky moi de xac nhan trang
  /chon-lop hien ra dung luc, chon lop xong vao duoc /chat binh
  thuong).

Người thực hiện

Mai Hà Lan (cùng Claude)



===============================================================================

Version 2.18

Ngày

2026-08-15

Nội dung

- Sua loi giao dien: bam logo/ve trang chu ("/") lam nguoi dung tuong
  nham la bi dang xuat, du phien (cookie sb_access_token) van con hop
  le. Nguyen nhan: app/routers/home.py truoc day khong doc cookie/kiem
  tra dang nhap nhu /chat, luon render index.html voi nut header/CTA
  cung "Dang nhap" bat ke da dang nhap hay chua.
- app/routers/home.py: GET "/" gio goi get_current_user(request) (dung
  ham co san trong app/core/deps.py, cung co che voi /chat), truyen
  da_dang_nhap + user_display_name qua Jinja2 context.
- app/templates/index.html: nut "Dang nhap" o header va nut CTA lon
  "Dang nhap ngay" o Hero deu doi thanh dieu kien {% if da_dang_nhap %}
  - da dang nhap thi hien "Vao Chat" (tro toi /chat) kem loi chao ten
  hien thi o header, chua dang nhap thi giu nguyen nhu cu.
- app/templates/chat/chat.html: them nut "Dang xuat" that trong sidebar
  (duoi nut "Danh gia hoc luc"), tro toi GET /logout (route nay da co
  san tu Version 2.4, xoa cookie sb_access_token/sb_refresh_token va
  chuyen huong ve /login) - truoc do khong co bat ky nut/link nao dan
  toi /logout tren giao dien, chi vao duoc bang cach go thang URL.
- Xac nhan: co che phien lam viec (cookie) khong doi - van giu dang
  nhap xuyen suot cac trang cho toi khi nguoi dung tu bam "Dang xuat"
  hoac cookie het han tu nhien (7/30 ngay neu tick "Ghi nho dang nhap"
  hoac dang nhap Google, session-only neu khong tick). Day la loi hien
  thi/UX o trang chu, khong phai loi mat phien thuc su.
- CHUA kiem chung end-to-end tren production (can nguoi dung tu dang
  nhap, bam logo ve trang chu de xac nhan van thay "Vao Chat" + ten
  hien thi thay vi "Dang nhap", bam "Dang xuat" trong sidebar chat de
  xac nhan ve dung /login va mat phien that).

Người thực hiện

Mai Hà Lan (cùng Claude)


===============================================================================

Version 2.19

Ngày

2026-08-15

Nội dung

- Sua loi goc re: "Ghi nho dang nhap" (checkbox o /login, xem Version 2.9)
  tich hay khong tich deu nhu nhau - nguoi dung van bi dang xuat giua
  chung khi dang dung web. Nguyen nhan that su: access_token (JWT) cua
  Supabase mac dinh het han sau ~1 gio KE CA KHI cookie sb_access_token
  con song toi 7 ngay (da tick "Ghi nho dang nhap") - truoc gio khong co
  co che lam moi access_token bang refresh_token, nen sau ~1 gio la
  get_current_user() luon that bai bat ke cookie con han hay khong.
  Checkbox "Ghi nho dang nhap" chi quyet dinh cookie song bao lau qua
  cac lan DONG/MO LAI trinh duyet, khong lien quan gi toi viec tu dang
  xuat giua chung nay - do la 2 co che khac nhau, va truoc gio co che
  thu 2 (lam moi access_token) chua ton tai.
- app/core/deps.py: them ham _thu_lam_moi_phien(refresh_token) - goi
  supabase.auth.refresh_session(refresh_token) de xin access_token moi.
  get_current_user() gio thu get_user(access_token) truoc, neu loi (het
  han) thi tu dong thu lam moi bang refresh_token trong cookie
  sb_refresh_token; neu lam moi thanh cong, luu phien moi vao
  request.state.new_session va tra ve user (khong bat dang nhap lai);
  neu ca 2 token deu khong hop le, tra ve None nhu cu (that su can dang
  nhap lai).
- app/main.py: them middleware HTTP lam_moi_cookie_phien - sau moi
  request, neu request.state.new_session vua duoc get_current_user() dat
  (tuc la vua tu lam moi phien), ghi lai 2 cookie sb_access_token/
  sb_refresh_token moi (7/30 ngay) vao response. Ap dung cho MOI route co
  goi get_current_user() (/chat, /chon-lop, /api/chat/..., trang chu "/"
  tu Version 2.18...), khong phai sua tung route rieng le.
- Da kiem chung logic bang test doc lap (FastAPI TestClient + supabase
  gia lap mo phong dung 4 tinh huong): (1) access_token con han -> tra ve
  dung user, khong dong cookie moi; (2) access_token het han nhung
  refresh_token con hop le -> tu dong lam moi, tra ve dung user, dong
  dung 2 cookie moi; (3) ca 2 token deu het han/khong hop le -> tra ve
  None (bat dang nhap lai), khong dong cookie; (4) khong co cookie nao ->
  tra ve None. Ca 4 truong hop deu dung ky vong.
- CHUA kiem chung end-to-end voi Supabase that tren production (test o
  tren dung supabase gia lap, chua goi refresh_session that qua mang -
  can nguoi dung dang nhap that, doi qua ~1 gio (hoac sua tam thoi JWT
  expiry trong Supabase Dashboard xuong vai phut de test nhanh) roi thao
  tac tiep tren web de xac nhan khong bi vang ra /login).

Người thực hiện

Mai Hà Lan (cùng Claude)


===============================================================================

Version 2.20

Ngày

2026-08-15

Nội dung

- Bat dau xay tinh nang tu dong ghep hoc sinh vao lop bang email dong bo
  tu Google Classroom (quyet dinh o Version 2.17 la lam sau, gio lam
  tiep theo yeu cau "hoc sinh dang ky thi tu nhay vao lop, khong can gv
  xac thuc"). Giu nguyen /chon-lop tu chon lam phuong an du phong khi
  khong khop duoc email.
- CAN NGUOI DUNG TU LAM TRUOC TREN GOOGLE CLOUD CONSOLE (da lam xong
  luc viet Version nay): tao OAuth Client ID rieng (khac Client dang
  dung cho dang nhap Google qua Supabase) trong cung project, bat
  Google Classroom API, xin 2 scope classroom.rosters.readonly (doc
  danh sach lop) va classroom.profile.emails (xem email hoc sinh - mac
  dinh Google an email, phai xin rieng scope nay moi thay), them Client
  ID/Secret moi vao .env tren VPS voi 2 ten bien GOOGLE_CLASSROOM_
  CLIENT_ID / GOOGLE_CLASSROOM_CLIENT_SECRET, them chinh email giao
  vien lam Test user (app dang o che do Testing, chua verify voi
  Google) va Authorized redirect URI
  https://nganhangdechv.tech/gv/classroom/callback.
- Them app/core/config.py: doc GOOGLE_CLASSROOM_CLIENT_ID/SECRET tu
  .env (giong cach doc SUPABASE_URL/KEY co san).
- Them app/services/classroom_service.py: tron bo ham xu ly OAuth rieng
  cho Classroom (tao_url_xac_thuc, doi_code_lay_token,
  lam_moi_access_token - goi thang REST API cua Google qua thu vien
  requests, khong dung them SDK google-api-python-client de do phu
  thuoc), luu/doc refresh_token (luu_refresh_token, lay_refresh_token),
  dong_bo_toan_bo (lap qua MA_LOP_CLASSROOM co san tu Version 2.16, goi
  Classroom API courses.students.list cho tung lop, co xu ly phan
  trang, ghi vao bang moi classroom_roster), tim_lop_theo_email (tra
  cuu 1 email, dung boi GET /chat), lay_toan_bo_roster (dung de debug).
- Them app/routers/classroom.py: GET /gv/classroom/connect (chuyen
  huong sang man hinh dong y cua Google), GET /gv/classroom/callback
  (nhan code, doi lay refresh_token, luu lai), GET /gv/classroom/sync
  (dong bo toan bo, tra ve so luong email lay duoc moi lop de kiem tra
  bang mat), GET /gv/classroom/debug-roster (xem toan bo du lieu da
  dong bo). Ca 4 route yeu cau da dang nhap; rieng buoc dang nhap Google
  o /gv/classroom/connect con duoc chinh Google chan them 1 lop nua vi
  app dang "Testing" - chi tai khoan da them lam Test user moi hoan tat
  duoc, tai khoan khac se bi Google bao loi tu man hinh dong y quyen.
- Sua app/routers/chat.py: GET /chat, khi hoc sinh chua co profiles.lop,
  gio thu classroom_service.tim_lop_theo_email(user.email) TRUOC khi
  chuyen huong /chon-lop - khop thi tu dong ghi khoi/lop (giong het
  duong di cua /chon-lop tu chon, chi khac la tu dong), khong khop thi
  roi ve /chon-lop nhu cu (hoc sinh chua duoc dong bo, hoac dang nhap
  bang email khac email tren Classroom).
- CAN NGUOI DUNG TU CHAY SQL TREN SUPABASE (SQL Editor) TRUOC KHI DUNG
  TINH NANG NAY - tao 2 bang moi va tat RLS (dung nguyen tac da ap
  dung cho cac bang app tu quan ly tu Version 2.4):
      create table if not exists public.classroom_oauth (
        id int primary key default 1,
        refresh_token text not null,
        updated_at timestamptz not null default now(),
        constraint classroom_oauth_chi_1_dong check (id = 1)
      );
      alter table public.classroom_oauth disable row level security;

      create table if not exists public.classroom_roster (
        email text primary key,
        khoi text not null,
        lop text not null,
        ho_ten text,
        synced_at timestamptz not null default now()
      );
      alter table public.classroom_roster disable row level security;
- CHUA kiem chung end-to-end tren production (can nguoi dung: (1) chay
  SQL tao 2 bang o tren, (2) them GOOGLE_CLASSROOM_CLIENT_ID/SECRET vao
  .env tren VPS, (3) vao /gv/classroom/connect dang nhap Google that,
  (4) vao /gv/classroom/sync xem thong ke so email moi lop co dung
  khong, (5) vao /gv/classroom/debug-roster xem thu du lieu that -
  DAC BIET kiem tra cot email co dung khong bi rong (neu rong tuc la
  scope classroom.profile.emails chua duoc cap dung), (6) dang ky/dang
  nhap bang 1 email hoc sinh co that trong danh sach de xac nhan tu
  dong vao duoc /chat, khong bi roi ve /chon-lop).

Người thực hiện

Mai Hà Lan (cùng Claude)


===============================================================================

Version 2.21

Ngày

2026-08-15

Nội dung

- Lam chieu NGUOC LAI voi Version 2.20 (doc email tu Classroom ve web):
  gio hoc sinh dang ky/chon lop TREN WEB se tu dong duoc GHI DANH (join)
  vao dung lop that tren Google Classroom, khong can giao vien moi tay
  tung em hoac hoc sinh tu nhap ma lop.
- CAN NGUOI DUNG TU LAM TRUOC TREN GOOGLE CLOUD CONSOLE: vao Data Access,
  them 2 scope MOI (ngoai 2 scope da xin o Version 2.20):
      https://www.googleapis.com/auth/classroom.rosters
      (thay cho classroom.rosters.readonly cu - can quyen GHI de them
      hoc sinh, khong chi doc duoc nua)
      https://www.googleapis.com/auth/classroom.courses.readonly
      (de doc duoc ma dang ky/enrollmentCode cua tung lop, bat buoc phai
      co de goi API them hoc sinh)
- CAN NGUOI DUNG LAM LAI /gv/classroom/connect (ket noi lai tu dau) SAU
  KHI da them 2 scope o tren - refresh_token cu chi mang quyen doc, PHAI
  xin lai moi co quyen ghi. Lam lai khong anh huong du lieu classroom_
  roster da dong bo truoc do.
- Sua app/services/classroom_service.py: doi SCOPES (chi tiet o tren),
  them lay_enrollment_code (doc ma dang ky cua 1 lop qua GET /courses/
  {courseId}), them them_hoc_sinh_vao_lop (goi POST /courses/{courseId}/
  students?enrollmentCode=... voi userId=email - coi ma 409 "da la
  thanh vien" la thanh cong, khong phai loi that), them ham cap cao
  tu_dong_ghi_danh_classroom(email, khoi, lop) - KHONG bao gio raise
  loi ra ngoai (chi tra ve {"success": bool, "message": str}), vi day
  la tien ich them, khong duoc phep chan hoc sinh vao /chat cua web du
  Classroom co loi gi (vd email khong phai tai khoan Google that thi
  chi ghi log, hoc sinh van vao /chat binh thuong).
- Sua app/routers/chat.py: POST /chon-lop, ngay sau khi luu lop vao
  profiles, goi them classroom_service.tu_dong_ghi_danh_classroom() -
  khong kiem tra ket qua (theo dung nguyen tac o tren, khong chan luong
  chinh cua hoc sinh).
- Da test logic trong sandbox (gia lap Google tra ve: them hoc sinh moi
  thanh cong, hoc sinh da la thanh vien san (409), email khong phai tai
  khoan Google that (400), lop khong co trong MA_LOP_CLASSROOM) - ca 4
  truong hop deu dung nhu thiet ke, khong co truong hop nao lam crash
  luong /chon-lop.
- CHUA kiem chung end-to-end tren production (can nguoi dung: (1) them
  2 scope moi tren Google Cloud Console, (2) lam lai /gv/classroom/
  connect de xin refresh_token co quyen ghi, (3) dang ky/dang nhap bang
  1 tai khoan Google that, chon 1 lop bat ky o /chon-lop, (4) vao
  Google Classroom lop do (tab Moi nguoi) kiem tra hoc sinh da tu xuat
  hien trong danh sach chua).

Người thực hiện

Mai Hà Lan (cùng Claude)


===============================================================================

Version 2.22

Ngày

2026-08-16

Nội dung

- Test thuc te Version 2.21 tren production: hoc sinh chon lai lop o
  /chon-lop, web goi Google them thang hoc sinh vao lop (courses.
  students.create voi enrollmentCode) - Google tra ve LOI 403
  PERMISSION_DENIED. Nguyen nhan: cach them thang hoc sinh qua API nay
  CHI duoc phep khi nguoi goi la quan tri vien domain Google Workspace
  for Education - khong ap dung duoc voi Classroom tao boi tai khoan
  Gmail ca nhan (nhu nganhangdetoanchv@gmail.com dang dung). Day la gioi
  han cua Google, khong sua duoc bang cach xin them scope.
- SUA LAI CACH LAM (thay Version 2.21): thay vi tu dong them thang hoc
  sinh (khong the lam duoc), sau khi hoc sinh chon lop o /chon-lop, web
  tao san 1 link "Tham gia lop" (dung ma dang ky/enrollment code cua
  lop, dang https://classroom.google.com/c/<course_id ma hoa base64>
  ?cjc=<ma_dang_ky>) va hien thi mot trang xac nhan - hoc sinh chi can
  bam 1 nut, dang nhap dung tai khoan Google, bam "Tham gia" la xong.
  Khong con can tu tim lop hay tu nhap ma tay.
- Them app/services/classroom_service.py: ham tao_link_gia_nhap_lop
  (thay the them_hoc_sinh_vao_lop/tu_dong_ghi_danh_classroom cu - van
  giu lai code cu, khong xoa, phong khi sau nay chuyen sang Google
  Workspace for Education thi dung lai duoc). Them import base64.
- Them app/templates/chat/tham_gia_lop_classroom.html: trang xac nhan
  sau khi chon lop, co nut "Mo Google Classroom & Tham gia" (mo tab moi
  toi link tren), khung hien ma dang ky de nhap tay neu nut khong tu
  nhan dung, va link "Bo qua, vao Chat AI ngay" (khong bat buoc hoc
  sinh phai lam buoc nay).
- Sua app/routers/chat.py: POST /chon-lop, sau khi luu lop, goi
  tao_link_gia_nhap_lop() thay vi tu_dong_ghi_danh_classroom() - neu
  thanh cong thi render trang tham_gia_lop_classroom.html, neu khong
  (vd giao vien chua ket noi Classroom) thi ve /chat nhu binh thuong,
  khong chan hoc sinh.
- Da test logic trong sandbox (mock Google tra ve enrollmentCode, kiem
  tra dung dinh dang link + slug base64 tu course_id, truong hop lop
  khong ton tai, truong hop Google loi khi lay enrollment code) - deu
  dung nhu thiet ke.
- CHUA kiem chung end-to-end tren production (can nguoi dung: (1) dang
  nhap lai bang 1 tai khoan da tung chon lop truoc do - hoac xoa lop cu
  trong Supabase de bi day ve /chon-lop lai, (2) chon 1 lop, (3) kiem
  tra trang xac nhan hien dung link + ma dang ky, (4) bam nut, xac nhan
  Google Classroom tu dong nhan dung lop va ma, chi can bam Tham gia,
  (5) kiem tra lai trong Classroom (tab Moi nguoi) hoc sinh da vao lop
  thanh cong).

Người thực hiện

Mai Hà Lan (cùng Claude))
===============================================================================

Version 2.23

Ngay

2026-08-17

Noi dung

TINH NANG CHINH: "Lam bai truc tiep tren web" (WF007 nhanh WEB, khong
qua chup anh, khong ton token AI) - hoc sinh lam MC/TF/SA ngay tren
trinh duyet, duoc cham diem tu dong ngay lap tuc, cau tu luan van co
the dinh kem anh de CHV_Grader cham qua /grade-photo co san.

1. answer_parser_service.py - trich dap an day du hon
- Them trich_dap_an_tf(): trich dap an cau Dung/Sai (\choiceTFn[N] /
  \choiceTFt, 4 y a/b/c/d doc lap, moi y danh dau \True rieng - khac
  \choice chi co dung 1 dap an). Da kiem chung voi generator that
  L10_C1_TF_A_01.
- Them trich_de_bai(): tach rieng phan "de bai" (hien thi cho hoc
  sinh, AN dap an) tu latex_block, dung cho trang lam bai web. Moc
  chan gom \choiceTFn/\choiceTFt/\shortans/\choice VA \loigiai (them
  \loigiai de chan an toan cho ca cau TL khong co marker nao ca -
  BUG THAT: neu khong co moc nay, toan bo phan loi giai/dap an bi
  lo nguyen vao de bai hien thi cho hoc sinh, phat hien qua test
  thuc te tren production ngay 17/08).
- Them _xoa_khoi_dap_an_an(): don dep cau TL nhieu y ngan dang
  \begin{listEX}...\item... \SA[n]{...}/\shortans[n]{...}...\end{listEX}
  (xem TL_answer_const/TL_answer_text trong math_type.py) - thay moi
  dap an con bang cho trong "......", tranh lo dap an VA tranh loi
  MathJax "Unknown environment listEX" (\SA la bi danh cua \shortans,
  nam LONG trong listEX nen khong bi cac moc tren chan truoc).
- Them _rut_gon_immini(): \immini{TEXT}{HINH_TIKZ} (cau co hinh ve)
  chi giu lai TEXT, bo phan tikzpicture khong the render bang MathJax
  (truoc do gay loi "Unknown environment tikzpicture" y het loi
  listEX o tren).
- Da test lai toan bo 45 ham sinh cau that trong L10_C1.py sau moi
  lan sua, khong con leak loigiai/listEX/immini/tikzpicture trong
  bat ky de bai nao.

2. API moi - GET /api/exam/quiz/{de_id} (app/routers/exam.py)
- Tra ve danh sach cau hoi cua 1 de da sinh, DA AN dap an dung (chi
  co de_bai, phuong_an voi MC, phat_bieu voi TF, khong co gi them
  voi SA, ghi_chu voi TL). Doc tu file dapan_json da luu luc sinh de
  (dung chung nguon voi /grade, /grade-photo, /export-loigiai).
- Tra loi 410 neu khong con file dapan_json (dep sau 1 ngay theo
  cron cleanup_old_files.py co san) - hoc sinh duoc bao ro rang can
  tao de moi, khong loi 500 mo ho.

3. Trang lam bai - GET /lam-bai/{de_id} (app/routers/chat.py) +
   app/templates/chat/lam_bai.html (file moi)
- Goi GET /api/exam/quiz/{de_id} de lay cau hoi, render MC (radio
  4 phuong an)/TF (Dung/Sai cho tung y a/b/c/d)/SA (o nhap text)
  tuong tac duoc; cau TL/co_hinh_ve hien ghi chu "lam ra giay".
  renderLatexText/xuLyDanhSach (JS thuan, khong AI) chuyen doi cac
  macro LaTeX thuong gap (\textbf, \\, \begin{enumerate}...) sang
  HTML, giu nguyen $...$ cho MathJax tu render.
- Nut "Nop bai" goi POST /api/exam/grade (cham MC/TF/SA tu dong).
- Neu de co cau tu luan: hien them 1 o chon/chup anh (khong bat
  buoc). Neu co dinh kem, goi THEM POST /api/exam/grade-photo (chi
  voi anh_tuluan_base64, khong anh_phieu_base64) de cham rieng phan
  tu luan qua CHV_Grader (endpoint nay DA CO SAN va hoat dong that
  tu Version 2.8, chi la chua duoc noi voi trang lam bai web truoc
  gio). Gop ket qua 2 nguon (ham gopKetQua trong JS) thanh 1 diem
  tren 10 duy nhat - tinh lai tu dau dua tren TOAN BO cau da cham
  duoc o ca 2 nguon (khong cong truc tiep 2 diem_tren_10_tam_tinh
  vi moi ben tu chuan hoa /10 tren tap con rieng cua no). Cau TF uu
  tien dung diem_dat_duoc (ty le so_y_dung/4), khong coi la
  true/false toan phan.
- Doc tham so ?cid=<conversation_id> tu URL (do chat.html gan vao
  khi tao link "Bat dau lam bai") de nut "Ve Chat AI" quay lai DUNG
  hoi thoai cu thay vi mo hoi thoai moi rong khong (BUG THAT phat
  hien qua test production: chat.html truoc gio luon tao
  conversationId = crypto.randomUUID() moi hoan toan moi load trang).

4. Cham TF trong /api/exam/grade (app/routers/exam.py) - diem tuyen
   tinh theo ty le
- Truoc gio TF luon tra ve trang_thai=can_cham_tay (answer_parser_service
  chua trich duoc dap an TF). Nay tinh diem = diem_toi_da * so_y_dung/4
  (linear proportional - QUYET DINH RO RANG cua nguoi dung, KHONG
  dung thang diem bac cua Bo GD&DT 0.1/0.25/0.5/1 nhu de xuat ban dau).
  Tra them so_y_dung, chi_tiet_tung_y (dung/sai tung y a/b/c/d) ngoai
  cac field chuan cua Grade Result (doc 03).
- Sua 2 chuoi thong bao khong dau con sot lai tu truoc (nhan_xet cau
  TL, ghi_chu tong ket) - loi khong lien quan TF nhung phat hien cung
  luc khi test.

5. Cau dan vui nhon + luong hoi "lam bai truc tiep" (app/routers/chat.py,
   app/templates/chat/chat.html)
- CAU_DAN_DE (12 bien the), CAU_DAN_LOIGIAI (8 bien the) - random.choice
  thuan Python, KHONG tinh token AI - thay the 2 dong co dinh "Da tao
  de xong."/khong dau truoc do.
- Sau khi tao de (khong phai xin loi giai), chat.py tra them field
  data.de_id (tim qua history_service.lay_de_gan_nhat(conversation_id),
  null neu khong tim thay - khong chan viec tra PDF cho hoc sinh).
- chat.html: neu co de_id, hien 2 nut "Co, lam luon!"/"Khong, de lam
  tren giay" duoi file PDF. Bam Co: doi thanh 1 trong 6 cau giai thich
  (GIAI_THICH_LAM_BAI) + nut "Bat dau lam bai" (mang theo ?cid=...).
  Bam Khong: doi thanh 1 trong 6 cau OK (Y_KHONG_LAM_BAI). Toan bo xu
  ly o JS phia trinh duyet, KHONG goi them n8n/API nao - dung y tuong
  ban dau da duyet ("hoi Co/Khong day du" thay vi ban rut gon truoc do
  chi noi link truc tiep, da bi nguoi dung phat hien va yeu cau quay
  lai dung ban day du).
- Phong cach tra loi cua CHV_Fun (n8n, ngoai repo) cung duoc doi tu
  xung ho "em/anh" sang "ban" (ngang hang) va bo sung chi dan chi
  dung tieng Viet co dau, khong cheo tieng Trung/Anh - xem file rieng
  CHV_Fun_phong_cach_ban_be.txt da gui, khong nam trong repo.

6. Tu dong xoa chat_history sau 10 ngay (scripts/cleanup_chat_history.py,
   file moi) - cron 3h sang, dung SO_NGAY_GIU = 10, doc dung nguyen tac
   "code hon AI" cua doc 00. Ap dung CHUNG 1 con so 10 ngay cho ca noi
   dung chat LAN du lieu cau hoi lam bai web (dapan_json, dung chung
   co che don dep 1 ngay co san cua cleanup_old_files.py - KHONG doi,
   nghia la trang lam bai chi dung duoc ~1 ngay sau khi tao de, ngan
   hon nhieu so voi 10 ngay cua lich su chat - da bao truoc trong cau
   dan giai thich hien cho hoc sinh).

7. Sua tham so "dang" khong duoc ap dung dung khi sinh cau (BUG THAT,
   anh huong tat ca cau SA/MC trong L10_C1.py tu truoc gio)
- Goc bug: data/python_bank/toan10/L10_C1.py co 31 ham dung tham so
  thu 2 ten "dang" (1=MC, 2/3=SA - xem math_type.py) nhung 29/31 ham
  KHONG co gia tri mac dinh (bat buoc phai truyen), va
  app/services/generator_service.py._call_generator_function() khi
  gap tham so ten "dang" ma khong biet gia tri gi thi LUON goi
  func(socau, 1) - tuc LUON ep thanh MC (dang=1) bat ke ham do ten la
  _SA_ hay _MC_. Ket qua: nhung cau du dinh la "tra loi ngan" (SA) bi
  sinh nham thanh trac nghiem (MC) trong moi de da tung sinh ra.
- CACH SUA (theo quyet dinh cua nguoi dung - uu tien sua tan goc trong
  python_bank thay vi truyen dang qua Mapping/exam_assembler_service):
  them dang=1 vao 29 ham _MC_ con thieu mac dinh (2 ham con lai da
  dung san). 2 ham _TL_ (L10_C1_B1_TH003_TL_A_01/02) dung nham ten
  tham so "dang" nhung thuc chat la "dong" (tham so so cot cua
  \begin{listEX}, KHAC nghia voi "dang" cua MC/SA) - doi ten cho dung
  ban chat, giong cac ham TL khac trong file (vd
  L10_C1_B2_VD021_TL_A_01(socau, dong=1)).
- generator_service.py: _call_generator_function them nhanh rieng cho
  second_param == "dang" -> chi goi func(socau) (KHONG truyen gia tri
  cung), de Python tu ap dung dung mac dinh cua tung ham (da sua o
  buoc tren). KHONG con them tham so "dang" rieng vao chu ky ham
  call_generator/exam_assembler_service (thu lam roi bo, theo dung
  yeu cau "it dinh nghia moi nhat co the" cua nguoi dung).
- Da test qua call_generator() that: goi khong truyen gi them cho ca
  3 loai (MC/SA/TL that trong L10_C1.py) deu ra dung loai cau nhu ten
  ham the hien.

8. Trang thong ke nang luc cho GV - GET /gv/thong-ke (trang) + GET
   /gv/thong-ke/data (API JSON), app/routers/classroom.py + ham moi
   history_service.lay_thong_ke_nang_luc() + file moi
   app/templates/teacher/thong_ke.html.
- KHONG can bang moi: doc thang tu exam_history (diem + chi_tiet_bai_lam
  da luu san moi lan cham bai qua /grade hoac /grade-photo), join voi
  profiles (ho_ten/khoi/lop, xem doc 12) o tang Python.
- Hien: 3 the tong quan (so hoc sinh, so luot cham, diem trung binh
  ca lop), bang "chuong/bai ca lop hay sai nhat" (xep theo ty le sai,
  can >=2 luot lam de tranh mau qua nho), bang theo tung hoc sinh
  (diem trung binh, top 3 chuong/bai hay sai). Loc theo khoi/lop qua
  DANH_SACH_LOP (app/core/lop_config.py) co san.
- Cau "sai" tinh thong nhat cho ca cau MC/SA (dung_sai_hoac_diem ===
  false) va cau cham theo diem so (TF/TL tu CHV_Grader) - duoi 50%
  diem toi da tinh la "chua vung", dong vai tro nhu sai trong thong ke.
- Khong co he thong phan quyen giao vien/hoc sinh chinh thuc (dung
  chung nguyen tac "chi can dang nhap" nhu /gv/classroom/* tu Version
  2.20 - he thong hien la 1-giao-vien-ngam-dinh, chua phai da nguoi
  dung).
- Them link "Thong ke nang luc (GV)" vao sidebar app/templates/chat/chat.html.
- Da test logic tong hop bang du lieu gia lap VA goi thang ham route
  that (mock Supabase) - dung nhu thiet ke.

CHUA kiem chung end-to-end tren production

- Nut chup/tai anh cau tu luan tren trang lam bai (muc 3) - da test
  logic gop diem bang Node, CHUA thu tren production voi anh that.
- Trang thong ke nang luc (muc 8) - CHUA mo thu /gv/thong-ke tren
  production voi du lieu that.
- Sua tham so "dang" (muc 7) - da xac nhan code dung tren GitHub/VPS
  (hash khop nhau), CHUA tao thu 1 de co cau SA that de kiem tra PDF
  in ra dung dang tra loi ngan.

Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

Version 2.24

Ngày

2026-08-17

Nội dung

1. Sua text khong dau trong thong bao loi chat/classroom/auth
- app/routers/chat.py (4 cho): thong bao "Ban chua dang nhap...",
  "Khong ket noi duoc voi AI sau 2 lan thu...", "AI chua xu ly duoc
  yeu cau nay...", "Khong hieu phan hoi tu n8n." - doi sang co dau
  chuan. Day chinh la nguyen nhan man hinh chat hien chu khong dau
  "AI chua xu ly duoc yeu cau nay..." ma giao vien bao loi.
- app/services/classroom_service.py (12 cho), app/routers/auth.py
  (2 cho): sua tuong tu, du hien chua hien thi truc tiep len UI nhung
  sua truoc cho nhat quan (tranh lo khi sau nay hien thi).

2. Phat hien va sua loi prompt CHV_Fun bi dan nham doan huong dan
   chinh sua vao System Message
- Nguyen nhan sau khi giao vien bao "AI tra loi kem di", kiem tra
  n8n thi phat hien: doan ghi chu huong dan thao tac ("THAY THE doan
  'PHONG CACH CHO FIELD tra_loi' hien tai... bang doan duoi day. Chi
  doi dung doan nay...") da bi dan nguyen van vao GIUA prompt that cua
  CHV_Fun (nam giua rule 4 va doan phong cach tra loi), thay vi chi
  dung lam huong dan roi xoa di. Doan van tu noi ve chinh no nay lam
  nhieu prompt, co the la nguyen nhan AI phan loai/tra loi kem chinh
  xac hon.
- Da gui giao vien toan van System Message da sua (bo dung doan thua,
  giu nguyen moi phan con lai) de dan de vao n8n. KHONG the tu sua
  truc tiep trong n8n (khong co quyen truy cap).

3. Them loi chao mo dau khi vao chat moi
- app/templates/chat/chat.html: bank LOI_CHAO_MO_DAU (4 bien the,
  random.choice thuan JS, khong ton AI token) - tu dong hien khi vao
  /chat lan dau (khong co ?cid=) hoac bam "+ Chat moi". Noi dung: chao
  hoi + tom tat AI lam duoc gi (tao de, xin loi giai, lam bai truc
  tiep tren web, danh gia hoc luc dang phat trien) + hoi hoc sinh muon
  tao de luon hay con thac mac gi. Thay the khoi HTML tinh cu (chi co
  logo + 1 dong text, khong tuong tac).

4. Phat hien them 1 AI node chua duoc ghi vao so tay: GenerateExam_RequestParser
- Node nay chay khi CHV_Fun phan loai task="generate_exam", doc yeu
  cau hoc sinh, neu thieu cau truc de (so cau/ty le muc do) thi tra
  Table Tool "QuyDinhSoLuongCauTrongDe" de lay cau truc chuan:
  + HeSo1 (kiem tra thuong xuyen/15 phut/mieng): 12 cau = 6 TN + 1
    Dung/Sai + 2 Tra loi ngan + 3 Tu luan, ty le muc do NB 40% -
    TH 30% - VD 20% - VDC 10%.
  + HeSo2_HeSo3 (giua ky/cuoi ky/hoc ky): 20 cau = 12 TN + 2 Dung/Sai
    + 3 Tra loi ngan + 3 Tu luan, cung ty le muc do nhu tren.
  Neu hoc sinh da tu quy dinh 1 phan/toan bo cau truc thi uu tien
  dung yeu cau do, khong ghi de bang du lieu bang.
- Da cap nhat doc 06/07/08 (xem cac muc "Cap nhat 2026-08-17"/"DINH
  CHINH 2026-08-17" tuong ung) de ghi lai dung kien truc thuc te dang
  chay, bao gom ca 2 Code Node ho tro: Parse_RequestParserOutput
  (JSON.parse output cua GenerateExam_RequestParser, throw loi neu
  JSON hong) va "Code in JavaScript" (build cau tra loi chat cho cac
  nhanh help/reject_math_solution/reject_out_of_scope/Fallback, dung
  ngan hang 8 cau "chua xong" vui nhon khi CHV_Fun khong co tra_loi).

5. Dang thiet ke (CHUA trien khai): tinh nang "hoi xac nhan cau truc
   de truoc khi tao" - khi hoc sinh khong noi ro so cau/ty le muc do,
   AI se de xuat san cau truc theo bang chuan roi hoi xac nhan ("dong
   y thi minh lam luon, hoac ban noi cu the muon doi gi") thay vi tu
   dien lang le nhu hien tai. Can sua them prompt CHV_Fun (nhan dien
   luot "dong y" tiep theo van la generate_exam) + GenerateExam_RequestParser
   (them nhanh hoi xac nhan) + 1 node dieu huong moi trong n8n (IF
   kiem tra can_xac_nhan). Dang cho giao vien quyet dinh phuong an cu
   the (van ban "dong y" hay nut bam) truoc khi trien khai, de tranh
   lap lai loi dan nham prompt nhu muc 2.

Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

Version 2.25

Ngày

2026-08-17

Nội dung

1. Trien khai tinh nang "hoi xac nhan cau truc de truoc khi tao" (da
   thiet ke o Version 2.24, muc 5)
- Phat hien bug quan trong o node Ghep_Tham_So (n8n): code cu luon gan
  cung "cau_truc_tu_hoc_sinh: null" va "socau_ma_de: null" khi goi API
  /api/exam/generate-pdf-auto - nghia la du GenerateExam_RequestParser
  co tinh dung so cau (tu bang QuyDinhSoLuongCauTrongDe hoac tu chinh
  yeu cau hoc sinh), so lieu do bi VUT BO truoc khi toi backend. Hoc
  sinh tu noi ro so cau ("30 cau", "20 cau trac nghiem"...) bi lo di,
  backend luon dung mac dinh rieng cua no (data/config/exam_rules.json).
  Da sua Ghep_Tham_So de forward dung so cau moi loai tu p.cau_truc_
  tong_quat (AN TOAN vi khi nguon_cau_truc="table" so lieu nay von
  giong het mac dinh backend - da doi chieu 2 bang khop nhau). KHONG
  forward ty_le_muc_do_goc (1 ty le CHUNG cho ca de) vi backend can ty
  le RIENG cho tung loai cau (data/config/exam_rules.json), ap chung
  se lam hong cau dung/sai va tu luan - phan nay van de backend tu
  dung bang chuan rieng.
- GenerateExam_RequestParser (n8n): them field can_xac_nhan. Khi
  nguon_cau_truc = "table" hoac "mixed" (co it nhat 1 phan so lieu tu
  Table Tool, khong phai hoc sinh tu noi) -> KHONG ra de ngay, xuat
  JSON hoi xac nhan (can_xac_nhan=true, tra_loi = cau hoi neu ro so
  lieu se dung) kem theo de_xuat (cau_truc_tong_quat, ty_le_muc_do_goc,
  lop, loai_he_so, ki_thi, pham_vi_chuong). Khi nguon_cau_truc="user"
  (hoc sinh da noi ro toan bo) -> ra de ngay nhu cu, khong hoi.
- Them 1 node IF moi (kiem tra can_xac_nhan) + 1 node Code moi (build
  cau tra loi {success,message,data:{type:"xac_nhan_de",de_xuat}}) giua
  Parse_RequestParserOutput va Ghep_Tham_So, noi nhanh true vao lai
  "Respond to Webhook1" co san (dung chung dinh dang JSON voi nhanh
  help/reject_*/Fallback cua CHV_Fun).
- QUAN TRONG: luot "dong y" tiep theo cua hoc sinh KHONG di qua CHV_Fun/
  GenerateExam_RequestParser nua (khong ton them token AI) - chat.html
  hien 2 nut "Dong y, tao de" / "De minh noi cu the hon" ngay duoi cau
  hoi xac nhan; bam "Dong y" goi THANG /api/exam/generate-pdf-auto tu
  JS (dung lai dung nguyen de_xuat da nhan duoc), khong goi lai webhook
  n8n. Day la ly do chon phuong an nut bam thay vi hoc sinh go chu
  "dong y" (phuong an do se can AI phan loai lai, ton them token va
  rui ro nham giong loi dan prompt tung gap o Version 2.24).
- app/routers/exam.py: them API moi GET /api/exam/de-gan-nhat?
  conversation_id=... - tra ve de_id cua de moi nhat trong 1 hoi thoai,
  dung de hien nut Co/Khong lam bai truc tiep SAU KHI tao de qua duong
  goi thang nay (vi FileResponse cua generate-pdf-auto khong tra ve
  de_id, chi tra file PDF thuan tuy).
- app/routers/chat.py: them user_id vao context Jinja2 cua GET /chat
  (truoc chi co user_email/user_display_name/user_khoi/user_lop) - de
  JS o chat.html biet duoc user hien tai khi goi thang generate-pdf-auto.
- app/templates/chat/chat.html: them CURRENT_USER_ID, nhanh xu ly
  data.data.type==="xac_nhan_de" trong sendMessage(), 2 ham moi
  doiYeuCauDe() va xacNhanTaoDe() (fetch generate-pdf-auto, nhan blob
  PDF, tao download link, goi tiep /de-gan-nhat de lay de_id hien nut
  Co/Khong lam bai truc tiep - tai su dung dung UI/logic cua chonLamBai()
  da co).
- Da test: py_compile app/routers/exam.py + chat.py, node --check +
  Jinja2 render chat.html (kiem tra CURRENT_USER_ID duoc dien dung tu
  context). CHUA test duoc phan n8n (IF node moi, Ghep_Tham_So sua) vi
  khong co quyen truy cap n8n - giao vien tu them/noi node theo huong
  dan rieng (file n8n_HUONG_DAN_va_noi_dung.txt) roi tu kiem tra tren
  production.

2. Kiem tra lai tieu de PDF (task ton dong tu Version 2.16/#16)
- Doc lai dung code Ghep_Tham_So hien tai: dong xay tieu_de
  (`Đề ${loai_he_so === "HeSo1" ? "kiểm tra" : "thi"} - Toán ${p.lop}`)
  DA CO DAU DUNG CHUAN san, khong co cho nao lam mat dau trong _escape_
  latex (app/services/exam_assembler_service.py) hay latex_service.py.
  Chua xac dinh duoc nguyen nhan thuc su cua loi "tieu de khong dau" -
  can giao vien gui 1 vi du PDF moi tao + tieu de thuc te hien ra de
  dieu tra tiep (co the la file PDF cu tao truoc khi sua, hoac loi o
  buoc khac chua ro).

CHUA kiem chung end-to-end tren production

- Toan bo tinh nang "hoi xac nhan cau truc de" (muc 1) - CHUA test that
  tren n8n/production (can giao vien tu ap dung 3 buoc trong file
  n8n_HUONG_DAN_va_noi_dung.txt roi thu tao 1 de khong ro cau truc).
- Loi tieu de PDF khong dau (muc 2) - van CHUA xac dinh duoc nguyen
  nhan that su, dang cho vi du cu the tu giao vien.

Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

Version 2.26

Ngày

2026-08-18

Nội dung

1. Sua bug AI nham so trong "chuong X" thanh "lop"
- Test thuc te tren n8n (giao vien gui anh Executions log): yeu cau
  "tao de chuong 1" (hoc sinh Khoi 10) bi GenerateExam_RequestParser
  trich nham thanh lop=1 (lop 1 tieu hoc!) thay vi lop=10 mac dinh,
  khien Goi_API_Sinh_De loi 500 Internal Server Error (khong co du
  lieu THPT cho lop 1).
- Sua prompt GenerateExam_RequestParser (BUOC 1): them quy tac ro rang
  - lop CHI duoc la 10/11/12, CHI gan gia tri khi so do di lien voi
  chu "lop" trong cau, tuyet doi khong suy luan tu so trong "chuong
  X"/"bai X"/"cau X". Khong noi ro lop kem chu "lop" o dau -> mac dinh
  lop=10.
- app/routers/exam.py, generate_exam_pdf_auto_endpoint: them kiem tra
  som "payload.lop not in (10, 11, 12)" -> HTTPException 400 ro rang,
  thay vi de cac ham ben duoi crash 500 kho hieu neu lan sau AI van
  lo trich sai (phong thu them, khong thay the cho viec sua prompt).
- Da test: py_compile app/routers/exam.py sach. CHUA test lai tren
  n8n voi prompt moi (giao vien tu dan va thu lai).

Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

Version 2.27

Ngày

2026-08-18

Nội dung

1. Sua bug NGHIEM TRONG: cau Dung/Sai (TF) mat dinh dang khi xuat PDF
- Giao vien bao: cau TF tren trang lam bai online (quiz web) hien dung
  dinh dang, nhung ban PDF ("ban giay") lai in 4 y a/b/c/d thanh 1 doan
  van chay lien, khong con khung Dung/Sai nhu ban giao vien tu soan.
- Nguyen nhan: data/python_bank/math_type.py (ham phatbieu_giai va
  TF_baitoan_du, dung chung cho TOAN BO cau TF trong ngan hang de) chon
  lenh LaTeX theo tham so "socot": socot in {1,2,3,4} -> dung
  "\choiceTFn[N]"; con lai -> "\choiceTFt". NHUNG "\choiceTFn" KHONG
  HE TON TAI trong data/config/ex_test.sty - chi co "\choiceTFt" duoc
  dinh nghia that (\newcommand{\choiceTFt}...). generator_service.py
  mac dinh socot=4 khi khong truyen gi them, nen MOI cau TF khi xuat
  PDF deu roi vao nhanh "\choiceTFn[4]" khong ton tai - LaTeX bo qua
  lenh khong xac dinh nay va in thang noi dung 4 khoi {...} thanh doan
  van thuong, mat toan bo dinh dang bang Dung/Sai. Day la loi co san
  tu truoc, anh huong TOAN BO cau TF trong ca ngan hang de khi xuat
  PDF (khong phai loi moi phat sinh tu cac sua doi trong session nay).
  Trang lam bai online khong bi anh huong vi answer_parser_service.py
  trich dap an bang regex tren chinh van ban LaTeX (khong qua bien
  dich PDF nen khong bi anh huong boi loi \choiceTFn).
- Da xac nhan bang cach chay truc tiep L10_C1_TF_B_01() va doc lai
  data/config/ex_test.sty: grep "choiceTFn" trong file .sty tra ve 0
  ket qua dinh nghia that (chi xuat hien trong \choiceTFt/\choiceTFn
  o vai dong tham chieu chu khong phai \newcommand).
- Sua: math_type.py, bo hoan toan nhanh "\choiceTFn[N]", LUON dung
  "\choiceTFt" (macro duy nhat co that trong ex_test.sty). Khong sua
  ex_test.sty (file .sty phuc tap, khong ro co con noi nao khac dung
  \choiceTFn hay khong, sua o Python an toan hon vi la 1 diem duy nhat
  dung chung).
- Da test: chay lai L10_C1_TF_B_01(1, 4) sau khi sua, xac nhan output
  dung "\choiceTFt", khong con "\choiceTFn". answer_parser_service.py
  van trich dap an dung binh thuong (regex da ho tro san ca 2 dang tu
  truoc). CHUA test bien dich PDF that tren VPS (can giao vien tu build
  lai 1 de co cau TF va xem PDF).

2. Hien chi tiet dung/sai tung y (a/b/c/d) o trang ket qua lam bai
- Truoc: trang /lam-bai chi hien "Dung X/4 y - Y diem" cho cau TF,
  khong ro y nao dung y nao sai.
- Backend (app/routers/exam.py) tu truoc da tinh san "chi_tiet_tung_y"
  (dict {a:true/false, b:..., c:..., d:...}) nhung frontend chua dung
  toi.
- app/templates/chat/lam_bai.html, veKetQua(): them dong hien 4 the
  "✅/❌ y A/B/C/D" ngay duoi dong diem, mau xanh/do tuong ung, doc
  truc tiep tu chi_tiet_tung_y co san (khong can sua backend).
- Da test: node --check + Jinja2 render sach.

Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

Version 2.28

Ngày

2026-08-18

Nội dung

1. Sua bug: nut "Lam bai truc tiep" bien mat khi quay lai chat qua ?cid=
- Giao vien bao: lam bai online xong, quay lai tab chat (link "Ve Chat
  AI" o /lam-bai co ?cid=...) thi khung "Lam bai truc tiep" duoi de vua
  tao khong con nua.
- Nguyen nhan: moHoiThoai() (ham nap lai lich su that tu Supabase) chi
  ve lai duoc caption + link tai file cho tin nhan loai "file", nhung
  KHONG tu dong hien lai nut Co/Khong lam bai (vi de_id khong duoc luu
  kem trong bang chat_history, chi luu o bang de_da_sinh).
- Sua: app/templates/chat/chat.html, moHoiThoai() - sau khi nap xong
  toan bo lich su, neu tin nhan CUOI CUNG la loai "file", goi them
  GET /api/exam/de-gan-nhat?conversation_id=... (endpoint moi, xem muc
  3) de lay lai de_id va hien lai dung khung "Lam bai truc tiep" nhu
  luc vua tao xong.

2. Sua bug NGHIEM TRONG khac phat hien cung luc: luong "xac nhan cau
   truc de" (nut Dong y tao de, Version 2.25) va form tao de nhanh
   (muc 4 duoi day) goi thang /api/exam/generate-pdf-auto tu trinh
   duyet, KHONG qua /chat, nen truoc day KHONG duoc luu vao chat_history
   - toan bo doan trao doi nay se "bien mat" khi quay lai hoi thoai.
- Them API moi: POST /api/chat/luu-de-truc-tiep (app/routers/chat.py) -
  luu lai 1 cap tin nhan user/assistant vao chat_history cho cac luong
  tao de KHONG qua CHV_Fun. Luu y: PDF trong cac luong nay la blob tai
  truc tiep tren trinh duyet (khong qua DOWNLOAD_DIR nhu luong n8n) nen
  KHONG co URL server on dinh de luu duong_dan_file - luu nhu tin nhan
  van ban thuong. Khi quay lai hoi thoai se thay lai NOI DUNG da trao
  doi (khong bi mat/bien mat nua), nhung khong co lai nut tai file cu
  (can tao lai neu muon file) - han che con lai, ghi nhan de lam sau
  neu can.
- Da noi lai xacNhanTaoDe() (luong Version 2.25) de goi API nay sau
  khi tao de thanh cong.

3. API moi: GET /api/exam/danh-sach-chuong?lop=N
- Tra ve danh sach chuong theo dung phan phoi chuong trinh that
  (data/ppct/toan{lop}.json - da co san tu truoc, chua tung dung toi),
  kem "co_du_cau": true/false dua vao viec da co Mapping that hay chua
  (data/mapping/toan{lop}/L{lop}_C{chuong_so}.json). Hien tai CHI Lop
  10 - Chuong 1 (Menh de va tap hop) la co_du_cau=true, tat ca lop/
  chuong con lai deu false (chua co ngan hang cau hoi).
- Dung cho form tao de nhanh (muc 4).

4. TINH NANG MOI: Form "Tao de nhanh" - chon lop/chuong thay vi go
   van ban tu do
- Boi canh: giao vien phan anh AI (chay tren model qwen/qwen3-8b, xem
  trao doi truoc do) hay hieu sai cac truong hop ro rang (vd "chuong 1"
  thanh "lop 1"), muon co huong khoa san lua chon cho hoc sinh thay vi
  phu thuoc hoan toan vao AI doan y.
- app/templates/chat/chat.html: them nut "Tao de nhanh" ngay duoi loi
  chao mo dau (moFormTaoDe()). Form gom: Lop (nut bam 10/11/12, mac
  dinh theo khoi cua hoc sinh dang nhap neu co), Loai kiem tra (dropdown:
  kiem tra thuong xuyen/15 phut/mieng - can chon Chuong; giua ky/cuoi
  ky/hoc ky - khong can chon Chuong, tu dong theo pham vi ky thi), So
  cau (khong bat buoc), Ghi chu them (khong bat buoc, vd ty le muc do).
- Logic xu ly khi bam "Tao de":
  + Neu KHONG dien So cau va Ghi chu: goi THANG /api/exam/generate-pdf-
    auto (khong qua CHV_Fun/n8n) - 0 token AI, khong the hieu sai vi
    lop/chuong/loai kiem tra da duoc khoa san tu form.
  + Neu CO dien So cau hoac Ghi chu (can AI hieu ngon ngu tu nhien,
    vd chia ty le muc do theo tung loai cau khong the ep may moc):
    van gui qua kenh chat binh thuong (sendMessage(), co qua CHV_Fun/
    GenerateExam_RequestParser nhu cu), NHUNG cau chu da "khoa" san
    lop/chuong/loai kiem tra ro rang trong cau (vd: "Tạo đề lớp 10,
    kiểm tra thường xuyên, chương 1 (Mệnh đề và tập hợp), 20 câu. 40%
    NB 30% TH 30% VD"), giam toi da rui ro AI doan nham cac gia tri co
    the xac dinh chac chan duoc.
- Da test: py_compile exam.py + chat.py sach, node --check + Jinja2
  render chat.html sach (2 truong hop user_khoi co gia tri va None -
  phat hien va sua luon 1 loi nho: Jinja2 "default()" khong ap dung
  cho gia tri None tuong minh, phai dung "or" thay the).
- CHUA test tren production (can build lai giao dien va thu bam nut).

Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

Version 2.28

Ngày

2026-08-18

Nội dung

1. Sua bug: nut "Lam bai truc tiep" bien mat khi quay lai chat qua ?cid=
- Giao vien bao: lam bai online xong, quay lai tab chat (link "Ve Chat
  AI" o /lam-bai co ?cid=...) thi khung "Lam bai truc tiep" duoi de vua
  tao khong con nua.
- Nguyen nhan: moHoiThoai() (ham nap lai lich su that tu Supabase) chi
  ve lai duoc caption + link tai file cho tin nhan loai "file", nhung
  KHONG tu dong hien lai nut Co/Khong lam bai (vi de_id khong duoc luu
  kem trong bang chat_history, chi luu o bang de_da_sinh).
- Sua: app/templates/chat/chat.html, moHoiThoai() - sau khi nap xong
  toan bo lich su, neu tin nhan CUOI CUNG la loai "file", goi them
  GET /api/exam/de-gan-nhat?conversation_id=... (endpoint moi, xem muc
  3) de lay lai de_id va hien lai dung khung "Lam bai truc tiep" nhu
  luc vua tao xong.

2. Sua bug NGHIEM TRONG khac phat hien cung luc: luong "xac nhan cau
   truc de" (nut Dong y tao de, Version 2.25) va form tao de nhanh
   (muc 4 duoi day) goi thang /api/exam/generate-pdf-auto tu trinh
   duyet, KHONG qua /chat, nen truoc day KHONG duoc luu vao chat_history
   - toan bo doan trao doi nay se "bien mat" khi quay lai hoi thoai.
- Them API moi: POST /api/chat/luu-de-truc-tiep (app/routers/chat.py) -
  luu lai 1 cap tin nhan user/assistant vao chat_history cho cac luong
  tao de KHONG qua CHV_Fun. Luu y: PDF trong cac luong nay la blob tai
  truc tiep tren trinh duyet (khong qua DOWNLOAD_DIR nhu luong n8n) nen
  KHONG co URL server on dinh de luu duong_dan_file - luu nhu tin nhan
  van ban thuong. Khi quay lai hoi thoai se thay lai NOI DUNG da trao
  doi (khong bi mat/bien mat nua), nhung khong co lai nut tai file cu
  (can tao lai neu muon file) - han che con lai, ghi nhan de lam sau
  neu can.
- Da noi lai xacNhanTaoDe() (luong Version 2.25) de goi API nay sau
  khi tao de thanh cong.

3. API moi: GET /api/exam/danh-sach-chuong?lop=N
- Tra ve danh sach chuong theo dung phan phoi chuong trinh that
  (data/ppct/toan{lop}.json - da co san tu truoc, chua tung dung toi),
  kem "co_du_cau": true/false dua vao viec da co Mapping that hay chua
  (data/mapping/toan{lop}/L{lop}_C{chuong_so}.json). Hien tai CHI Lop
  10 - Chuong 1 (Menh de va tap hop) la co_du_cau=true, tat ca lop/
  chuong con lai deu false (chua co ngan hang cau hoi).
- Dung cho form tao de nhanh (muc 4).

4. TINH NANG MOI: Form "Tao de nhanh" - chon lop/chuong thay vi go
   van ban tu do
- Boi canh: giao vien phan anh AI (chay tren model qwen/qwen3-8b, xem
  trao doi truoc do) hay hieu sai cac truong hop ro rang (vd "chuong 1"
  thanh "lop 1"), muon co huong khoa san lua chon cho hoc sinh thay vi
  phu thuoc hoan toan vao AI doan y.
- app/templates/chat/chat.html: them nut "Tao de nhanh" ngay duoi loi
  chao mo dau (moFormTaoDe()). Form gom: Lop (nut bam 10/11/12, mac
  dinh theo khoi cua hoc sinh dang nhap neu co), Loai kiem tra (dropdown:
  kiem tra thuong xuyen/15 phut/mieng - can chon Chuong; giua ky/cuoi
  ky/hoc ky - khong can chon Chuong, tu dong theo pham vi ky thi), So
  cau (khong bat buoc), Ghi chu them (khong bat buoc, vd ty le muc do).
- Logic xu ly khi bam "Tao de":
  + Neu KHONG dien So cau va Ghi chu: goi THANG /api/exam/generate-pdf-
    auto (khong qua CHV_Fun/n8n) - 0 token AI, khong the hieu sai vi
    lop/chuong/loai kiem tra da duoc khoa san tu form.
  + Neu CO dien So cau hoac Ghi chu (can AI hieu ngon ngu tu nhien,
    vd chia ty le muc do theo tung loai cau khong the ep may moc):
    van gui qua kenh chat binh thuong (sendMessage(), co qua CHV_Fun/
    GenerateExam_RequestParser nhu cu), NHUNG cau chu da "khoa" san
    lop/chuong/loai kiem tra ro rang trong cau (vd: "Tạo đề lớp 10,
    kiểm tra thường xuyên, chương 1 (Mệnh đề và tập hợp), 20 câu. 40%
    NB 30% TH 30% VD"), giam toi da rui ro AI doan nham cac gia tri co
    the xac dinh chac chan duoc.
- Da test: py_compile exam.py + chat.py sach, node --check + Jinja2
  render chat.html sach (2 truong hop user_khoi co gia tri va None -
  phat hien va sua luon 1 loi nho: Jinja2 "default()" khong ap dung
  cho gia tri None tuong minh, phai dung "or" thay the).
- CHUA test tren production (can build lai giao dien va thu bam nut).

Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

Version 2.29

Ngày

2026-08-18

Nội dung

1. Sua thiet ke: hoi lai LOP khi hoc sinh khong noi ro, thay vi tu
   mac dinh lop = 10
- Giao vien phat hien: hoc sinh nhan "tao de chuong 1" (khong noi lop
  may), he thong ra de NGAY cho lop 10 ma khong hoi lai gi ca - day la
  hanh vi CHU DINH tu ban truoc (Version 2.26, de tranh loi AI nham
  "chuong 1" thanh "lop 1"), nhung xet ve trai nghiem la sai: hoc sinh
  lop 11/12 go "tao de chuong 1" se bi ra nham de lop 10 ma khong duoc
  bao truoc.
- Sua prompt n8n GenerateExam_RequestParser (v3): khi khong xac dinh
  duoc lop tu cau noi (khong co chu "lop" di kem so), AI PHAI de
  "lop": null va hoi lai HOC SINH LOP MAY truoc, CHUA voi tinh cau truc
  de/ty le muc do (hoi tung thu mot, tranh don dap). Neu hoc sinh da
  tra loi lop o tin nhan truoc do trong cung hoi thoai (dung Memory
  node co san), khong hoi lai nua.
- app/templates/chat/chat.html, sendMessage(): tach nhanh xu ly khi
  data.data.type === "xac_nhan_de": neu data.data.lop la null/rong,
  CHI hien cau hoi bang van ban thuong (KHONG co nut "Dong y" - vi hoc
  sinh chua tra loi lop thi chua co gi de dong y ca), hoc sinh go lai
  lop se di qua kenh chat binh thuong nhu cu. Neu lop da ro, giu
  nguyen luong nut "Dong y tao de" nhu Version 2.25.
- File dinh kem: GenerateExam_RequestParser_SystemMessage_v3.txt (dan
  toan bo vao System Message cua node GenerateExam_RequestParser
  trong n8n, thay the ban v2 cu).

2. Luu y quan trong: giao vien test tren production cho thay luong
   "hoi xac nhan cau truc de" (Version 2.25) hoan toan CHUA hoat dong
   - bam gui la ra file PDF ngay, khong hoi gi ca. Nhieu kha nang 3
   buoc thu cong ben n8n (dan prompt GenerateExam_RequestParser, sua
   code Ghep_Tham_So, noi node IF Can_Xac_Nhan_Cau_Truc - xem file
   n8n_HUONG_DAN_va_noi_dung.txt da giao truoc do) CHUA duoc ap dung
   hoac chua ap dung dung. Version 2.29 nay dong thoi la co hoi de lam
   lai dung 3 buoc do (thay prompt bang ban v3 moi nay), giao vien can
   kiem tra lai tung buoc truoc khi test lai.

Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

Version 2.29

Ngày

2026-08-18

Nội dung

1. Sua thiet ke: hoi lai LOP khi hoc sinh khong noi ro, thay vi tu
   mac dinh lop = 10
- Giao vien phat hien: hoc sinh nhan "tao de chuong 1" (khong noi lop
  may), he thong ra de NGAY cho lop 10 ma khong hoi lai gi ca - day la
  hanh vi CHU DINH tu ban truoc (Version 2.26, de tranh loi AI nham
  "chuong 1" thanh "lop 1"), nhung xet ve trai nghiem la sai: hoc sinh
  lop 11/12 go "tao de chuong 1" se bi ra nham de lop 10 ma khong duoc
  bao truoc.
- Sua prompt n8n GenerateExam_RequestParser (v3): khi khong xac dinh
  duoc lop tu cau noi (khong co chu "lop" di kem so), AI PHAI de
  "lop": null va hoi lai HOC SINH LOP MAY truoc, CHUA voi tinh cau truc
  de/ty le muc do (hoi tung thu mot, tranh don dap). Neu hoc sinh da
  tra loi lop o tin nhan truoc do trong cung hoi thoai (dung Memory
  node co san), khong hoi lai nua.
- app/templates/chat/chat.html, sendMessage(): tach nhanh xu ly khi
  data.data.type === "xac_nhan_de": neu data.data.lop la null/rong,
  CHI hien cau hoi bang van ban thuong (KHONG co nut "Dong y" - vi hoc
  sinh chua tra loi lop thi chua co gi de dong y ca), hoc sinh go lai
  lop se di qua kenh chat binh thuong nhu cu. Neu lop da ro, giu
  nguyen luong nut "Dong y tao de" nhu Version 2.25.
- File dinh kem: GenerateExam_RequestParser_SystemMessage_v3.txt (dan
  toan bo vao System Message cua node GenerateExam_RequestParser
  trong n8n, thay the ban v2 cu).

2. Luu y quan trong: giao vien test tren production cho thay luong
   "hoi xac nhan cau truc de" (Version 2.25) hoan toan CHUA hoat dong
   - bam gui la ra file PDF ngay, khong hoi gi ca. Nhieu kha nang 3
   buoc thu cong ben n8n (dan prompt GenerateExam_RequestParser, sua
   code Ghep_Tham_So, noi node IF Can_Xac_Nhan_Cau_Truc - xem file
   n8n_HUONG_DAN_va_noi_dung.txt da giao truoc do) CHUA duoc ap dung
   hoac chua ap dung dung. Version 2.29 nay dong thoi la co hoi de lam
   lai dung 3 buoc do (thay prompt bang ban v3 moi nay), giao vien can
   kiem tra lai tung buoc truoc khi test lai.

Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

Version 2.30

Ngày

2026-08-22

Nội dung

Cai thien UX form "Tao de nhanh" theo phan hoi truc tiep cua giao vien
khi test tren production.

1. Gop 3 loai kiem tra he so 1 (kiem tra mieng / kiem tra 15 phut /
   kiem tra thuong xuyen) thanh 1 lua chon duy nhat trong DROPDOWN cua
   form ("Kiem tra thuong xuyen (mieng / 15 phut / thuong xuyen)") -
   ve ban chat ca 3 deu ra de theo 1 chuong cu the, khong can tach 3
   dong rieng gay roi mat cho hoc sinh chon. Kenh chat go van ban tu do
   van hieu duoc ca 3 cach noi rieng le nhu cu (khong doi prompt AI).
2. Them ghi chu ngay duoi dropdown "Loai kiem tra": "Kiem tra thuong
   xuyen: ra de theo 1 chuong cu the (chon Chuong ben duoi). Giua ky /
   Cuoi ky: ra de theo pham vi rong hon, khong chon rieng 1 chuong." -
   giup hoc sinh hieu ngay tai sao co luc form hien o Chuong, co luc
   khong.
3. Sua loi UX nghiem trong: truoc day khi tao de qua form/nut "Dong y
   tao de" bi loi (vi du sai du lieu, thieu ngan hang cau hoi...), toan
   bo form/khung bi XOA TRANG chi con lai 1 dong "Co loi khi tao de,
   ban thu lai nhe" - khong co each nao thu lai, khong biet ly do that.
   Sua: hien THANG noi dung loi that (doc tu field "detail" trong JSON
   loi cua backend) va them nut "Mo lai form, thu lan nua" / "Nhan lai
   yeu cau khac" de thao tac tiep duoc ngay, khong phai bam "+ Chat
   moi" lam lai tu dau.

===============================================================================

Version 2.31

Ngày

2026-08-22

Nội dung

Sua bug: form "Tao de nhanh" va nut "Dong y tao de" bao loi cung
"Loi chon cau hoi: <ID> (SA): khong co Generator nao khop trong
Mapping" thay vi ra de kem canh bao "THIEU" nhu ban PDF sinh qua kenh
chat binh thuong.

Nguyen nhan: 2 luong nay goi THANG toi /api/exam/generate-pdf-auto tu
trinh duyet (khong qua n8n/Ghep_Tham_So), va quen khong bat co
"cho_phep_thieu: true" trong payload gui len - trong khi luong chat
binh thuong qua n8n LUON bat co nay (xac nhan qua man hinh n8n
Goi_API_Sinh_De). Pydantic model GenerateExamAutoRequest mac dinh
cho_phep_thieu=False (che do nghiem ngat), nen thieu du lieu la bao
loi cung 400 thay vi chen "THIEU" nhu thiet ke goc.

Sua: them "cho_phep_thieu: true" vao ca 2 noi goi
/api/exam/generate-pdf-auto trong app/templates/chat/chat.html
(xacNhanTaoDe() va submitFormTaoDe()) - dung hanh vi voi luong chat
qua n8n. Giao vien xac nhan day la hanh vi mong muon: "cu ra de, cai
nao chua co thi hien thong bao thieu la duoc, nhu trong file pdf".

===============================================================================

Version 2.32

Ngày

2026-08-22

Nội dung

1. Sua bug NGHIEM TRONG: route GET /chat thieu "user_id" trong context
   Jinja2
- Phat hien qua qua trinh debug: hang loat trieu chung tuong nhu khong
  lien quan (form tao de nhanh khong hien nut "Lam bai truc tiep" sau
  khi tao xong, "cho toi loi giai" bao loi "AI chua xu ly duoc yeu cau
  nay", GET /api/exam/de-gan-nhat luon tra ve 404) deu bat nguon TU
  CUNG 1 CHO: route GET /chat (ham chat() trong app/routers/chat.py)
  dung templates.TemplateResponse voi context CHUA CO field "user_id"
  (cac route khac nhu /lam-bai/{de_id} da co san field nay, rieng
  route chinh /chat thi thieu). Frontend doc
  const CURRENT_USER_ID = "{{ user_id | default('') }}"; - vi context
  thieu key nay nen Jinja2 default() kich hoat, CURRENT_USER_ID LUON
  la chuoi rong.
- He qua day chuyen: form tao de nhanh/nut "Dong y tao de" goi
  /api/exam/generate-pdf-auto voi user_id="" (rong) -> backend kiem
  tra "if payload.user_id and payload.conversation_id" luon FALSE voi
  chuoi rong -> BO QUA hoan toan buoc luu de vao bang de_da_sinh (va
  file vao file_de) -> moi truy van sau do (de-gan-nhat de hien nut
  "Lam bai truc tiep", export-loigiai de xuat dap an...) deu khong tim
  thay de, bao loi hoac im lang khong hien gi.
- Cach debug: xac nhan tung lop mot bang du lieu that (khong doan) -
  test tu request that qua Network/backend log, phat hien
  /api/exam/de-gan-nhat luon tra ve 404 du backend da tra 200 OK cho
  generate-pdf-auto; roi dung Safari "View Page Source" doc dung dong
  "const CURRENT_USER_ID = "";" trong HTML that su duoc server render
  ra - xac nhan chinh xac gia tri rong ngay tai nguon, khong con nghi
  ngo o dau khac.
- Sua: them "user_id": user.id, vao context cua ham chat() trong
  app/routers/chat.py (1 dong).

2. Tinh nang moi: URL tai file DE on dinh theo de_id, khong con dung
   blob tam thoi
- Boi canh: xacNhanTaoDe()/submitFormTaoDe() (luong tao de KHONG qua
  n8n) truoc day dung URL.createObjectURL(blob) de tao link tai file -
  link nay CHI song trong phien trinh duyet hien tai, mat ngay khi tai
  lai trang. Giao vien phan anh: "quay ve chat thi no bien mat het cac
  phan chat truoc do... nut tao de thi se chuyen thanh cau chat cua
  ban theo lua chon nguoi dung" - muon de tao qua 2 luong nay hien lai
  y het de tao qua chat thuong khi quay lai hoi thoai.
- API moi: GET /api/exam/tai-de/{de_id} (app/routers/exam.py) - tra ve
  truc tiep file PDF da luu (doc duong dan tu bang file_de qua
  history_service.lay_de_theo_id(de_id), ham nay da co san tu truoc,
  chi la chua tung dung toi). URL dang "/api/exam/tai-de/<uuid>", song
  vinh vien (den khi file bi xoa sau 10 ngay theo co che don dep co
  san), khong phu thuoc phien trinh duyet.
- xacNhanTaoDe() va submitFormTaoDe(): sau khi lay duoc de_id (qua
  /api/exam/de-gan-nhat), dung URL on dinh /api/exam/tai-de/{de_id}
  thay cho blob. Chi fall back ve blob (khong song lai duoc sau
  reload) trong truong hop hiem gap khong lay duoc de_id.
- Model LuuDeTrucTiepRequest (app/routers/chat.py) them field tuy chon
  "file_url". Khi co gia tri nay, endpoint POST /api/chat/luu-de-truc-
  tiep luu tin nhan AI vao chat_history voi loai_phan_hoi="file",
  duong_dan_file=file_url - GIONG HET dinh dang tin nhan cua luong
  chat binh thuong qua n8n. Nho vay ham moHoiThoai() (da co san tu
  Version 2.28, xu ly loai_phan_hoi === "file") tu dong hien lai dung
  link tai file + nut "Lam bai truc tiep" khi quay lai hoi thoai, y
  het luong chat thuong - khong can sua them gi o moHoiThoai().
- xacNhanTaoDe(): sua cau user_message luu vao lich su tu cau chung
  chung "Dong y, tao de theo de xuat." thanh cau co day du thong tin
  da chon: "Dong y, tao de: lop <X>, <loai kiem tra>, chuong <Y>." -
  dung yeu cau cua giao vien "nut tao de thi se chuyen thanh cau chat
  cua ban theo lua chon nguoi dung".

Nguoi thuc hien (ca 3 Version 2.30, 2.31, 2.32)

Mai Ha Lan (cung Claude)


===============================================================================

Version 2.33

Ngày

2026-08-23

Nội dung

Sua UX: nut "Bat dau lam bai" (hien sau khi hoc sinh bam "Co, lam
luon!" trong khung hoi lam bai truc tiep) dang mo trang /lam-bai
trong TAB/CUA SO MOI (target="_blank"), khien hoc sinh bam "Ve Chat
AI" tu trang lam bai chi dong duoc tab do, con tab chat ban dau van
mo song song rieng - giao vien phan anh gay roi ("toi muon chi 1 cua
so thoi, tranh roi loan").

Sua: bo target="_blank" (va rel="noopener" di kem) o the <a> nay
trong app/templates/chat/chat.html (ham chonLamBai()) - gio bam vao
se dieu huong ngay trong cung 1 tab/cua so, "Ve Chat AI" quay lai
dung cho cu, khong con tab thua.

===============================================================================

Version 2.34

Ngày

2026-08-23

Nội dung

Tinh nang moi: sau khi hoc sinh nop bai lam truc tiep tren web, DE +
LOI GIAI (PDF) + DIEM cua lan lam bai do duoc tu dong dang len "Bai
tap tren lop" (courseWorkMaterial) cua Google Classroom, RIENG cho
dung hoc sinh vua lam bai (khong ban nao khac trong lop thay duoc),
tu dong xoa sau 10 ngay - dung yeu cau cua giao vien va khop voi thoi
gian da thong bao truoc cho hoc sinh.

1. app/services/classroom_service.py:
   - Them 2 scope OAuth moi vao SCOPES: classroom.coursework.students
     (tao/xoa courseWorkMaterial) va drive.file (tai file len Drive
     cua giao vien, app chi thay duoc file no tu tao ra). QUAN TRONG:
     doi scope nghia la phai vao lai Google Cloud Console > Data
     Access them 2 scope nay, ROI lam lai /gv/classroom/connect de
     xin refresh_token moi (refresh_token cu chi mang quyen cu, khong
     tu nhien co them quyen moi).
   - Ham moi _tai_len_drive(): upload 1 file PDF len Drive qua Drive
     API v3 (multipart), tra ve file id.
   - Ham moi _tao_coursework_material(): tao 1 courseWorkMaterial tren
     dung course_id, dung assigneeMode=INDIVIDUAL_STUDENTS +
     individualStudentsOptions.studentIds=[email hoc sinh] de CHI hoc
     sinh do thay duoc bai dang (Classroom API chap nhan email lam
     studentId, khong can tra numeric user id rieng).
   - Ham cap cao moi dang_ket_qua_len_classroom(de_id, student_email,
     khoi, lop, diem_html, diem_so): tra course_id qua MA_LOP_CLASSROOM,
     doc duong dan file "de"/"loigiai" da luu san qua
     history_service.lay_de_theo_id(), upload len Drive, tao
     courseWorkMaterial voi tieu de dat theo ngay gio + ghi chu
     "Đề, bài giải, điểm", mo ta la diem so + ban tom tat dung/sai (doi
     tu HTML sang text qua _html_sang_text()). Ghi 1 dong vao bang moi
     classroom_coursework de biet duong ma don dep sau nay. KHONG raise
     loi ra ngoai o bat ky buoc nao - luon tra ve {"success": bool,
     "message": str}, vi day la tien ich them, khong duoc phep chan
     hoc sinh xem ket qua bai lam du Classroom co loi gi.

2. app/routers/chat.py: them POST /api/chat/dang-classroom - doc
   user hien tai qua get_current_user(), lay khoi/lop qua
   supabase_service.lay_lop_hoc_sinh(), goi
   classroom_service.dang_ket_qua_len_classroom().

3. app/templates/chat/lam_bai.html: ham moi dangKetQuaLenClassroom(),
   goi ngay sau luuKetQuaVaoChat() trong nopBai() - chay am tham
   (try/catch, khong alert/khong chan giao dien) ngay khi hoc sinh
   nop bai xong.

4. Bang moi public.classroom_coursework (Supabase) - luu de_id,
   student_email, course_id, coursework_id, drive_file_ids (mang id
   file Drive), created_at. Xem huong dan tao bang trong ghi chu trien
   khai kem theo diff nay.

5. scripts/cleanup_classroom_coursework.py (moi, hoan thanh Task #12
   con treo tu truoc): doc cac dong classroom_coursework cu hon 10
   ngay, xoa courseWorkMaterial tren Classroom + tung file tren Drive,
   roi xoa dong tuong ung trong Supabase. Cung mau voi
   cleanup_chat_history.py/cleanup_old_files.py da co - chay hang
   ngay qua cron tren VPS (khuyen nghi cung 3h sang).

Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

Version 2.35

Ngày

2026-09-04

Nội dung

Thang diem 10 theo quy dinh cua giao vien, thay cho cach chia deu 10
diem cho tong so cau nhu truoc.

Truoc day: diem_moi_cau = 10 / tong_so_cau - moi cau bang diem nhau du
la trac nghiem 1 lua chon hay tu luan. Gio chia theo PHAN:

   Trac nghiem nhieu lua chon (MC): 3 diem
   Dung/Sai (TF):                   2 diem
   Tra loi ngan (SA):               2 diem
   Tu luan (TL):                    3 diem
   -----------------------------------------
   Tong:                            10 diem

Diem cua moi phan chia DEU cho so cau co that trong de o phan do; cau
TF chia tiep DEU cho 4 y. Vi du de HeSo2 (12 MC, 2 TF, 3 SA, 3 TL):
moi cau MC 0.25d, moi cau TF 1d (moi y 0.25d), moi cau SA 0.67d, moi
cau TL 1d.

Trong so la CO DINH: de thieu phan nao thi diem toi da giam dung phan
do, KHONG chia lai cho cac phan con lai (de chi co MC + TF thi toi da
5 diem). Quyet dinh cua giao vien.

1. data/config/diem_rules.json (MOI): noi khai bao trong so, ten phan,
   so y moi cau TF, so chu so lam tron. Doi thang diem chi can sua file
   nay, khong dong vao code.

2. app/services/diem_service.py (MOI):
   - tinh_thang_diem(danh_sach_dap_an): dem so cau tung phan roi tra ve
     diem moi cau / moi y, diem_toi_da_tong (chi tinh cac phan CO trong
     de) va diem_toi_da_tu_dong (MC + TF + SA).
   - loai_cau_chuan(cau): nhan ra ca cau TF dang bi answer_parser_service
     luu nham thanh loai_cau="TL" (phan biet qua "_TF_" trong
     generator_id) - neu khong se tinh nham cau TF vao diem phan Tu luan.
     Dung CHUNG cho ca /grade va /grade-photo de hai ben khong lech nhau.
   - diem_cau_tf(thang, so_y_dung): tra ve (diem_goc, diem_lam_tron).
   - so_dep(): bo duoi .0 khi hien thi (3.0d -> 3d).

3. app/routers/exam.py (POST /api/exam/grade):
   - Bo diem_moi_cau = 10/tong_so_cau, dung diem_service.
   - Cong don bang so THUC chua lam tron, chi lam tron o buoc cuoi -
     tranh lech kieu 3 cau SA x 0.67 = 2.01 diem (test da phu).
   - diem_tren_10_tam_tinh gio la diem CONG DON tren thang 10 chung
     (khong con chuan hoa lai ve 10 tren tap con da cham).
   - Response them: thang_diem, diem_toi_da_tu_dong, diem_toi_da_tong,
     diem_phan_tu_luan, mo_ta_thang_diem.
   - Cau TL: trang_thai doi tu "can_cham_tay" thanh "dang_xay_dung",
     nhan xet "Phần tự luận (3đ) — đang xây dựng." theo dung yeu cau
     cua giao vien (phan cham tu luan qua anh dang lam do).

4. app/services/grade_photo_service.py: dung chung thang diem tren; bo
   buoc chuan hoa lai ve 10 (tong_diem_dat / tong_toi_da * 10) vi
   diem_toi_da tung cau da nam san tren thang 10 chung.

5. app/templates/chat/lam_bai.html:
   - Diem hien thi la X / diem_toi_da_tu_dong (vd 5.33/7) chu khong
     con /10, kem 1 dong mo ta thang diem va ghi chu "Phần tự luận
     (3đ): đang xây dựng" - de hoc sinh khong hieu nham la bi mat diem.
   - Cau TF hien them "moi y 0.25d".
   - gopKetQua() chi con CONG DON, khong chuan hoa lai ve 10.

6. app/routers/chat.py + app/services/classroom_service.py: bai dang len
   Classroom ghi "Điểm: 5.33/7" thay vi luon "/10" (them truong
   diem_toi_da, mac dinh 10 neu thieu - tuong thich nguoc).

7. tests/test_diem_service.py (MOI): 5 test - de du 4 phan (tong 10, tu
   dong 7), de thieu phan (giu trong so, toi da 5), cau TF chia 4 y,
   de HeSo1, va test lam tron (lam dung het phan trac nghiem phai ra
   dung 7.0).

8. data/config/exam_rules.json: HeSo2_HeSo3 tra_loi_ngan 3 -> 4 cau
   (theo ma tran moi cua giao vien). LUU Y: diem_service KHONG gia dinh
   so cau cua bat ky phan nao - no DEM so cau co that trong de roi moi
   chia diem, nen sau nay sua ma tran trong exam_rules.json thi diem tu
   dong chia lai, khong phai dong vao code diem. Vi du phan Tra loi ngan
   luon 2 diem: 2 cau -> 1d/cau, 4 cau -> 0.5d/cau.

HAN CHE DA BIET (giu nguyen tu Version 2.8): answer_parser_service chua
trich duoc dap an dung cua cau TF (\choiceTFn/\choiceTFt) khi sinh de,
nen o nhanh cham bang ANH cau TF van phai cham tay. Nhanh lam bai truc
tiep tren web khong bi anh huong (dap an TF duoc luu du).

Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

Version 2.36

Ngày

2026-09-04

Nội dung

(1) Xac minh lai "HAN CHE DA BIET" ve cau Dung/Sai o Version 2.8 - GHI
CHU DO DA LOI THOI, khong con bug. (2) Sua 1 bug that trong ngan hang
de tim ra khi kiem tra. (3) Tam an o tai anh cham tu luan, thay bang
thong bao "dang xay dung".

--- (1) Cau Dung/Sai: parser DA doc dung tu Version 2.27 ---

Ghi chu tu Version 2.8 noi answer_parser_service chua trich duoc dap an
cau TF (\choiceTFn/\choiceTFt) nen cau TF bi luu nham loai_cau="TL".
Kiem tra lai 2026-09-04: KHONG con dung. Nguyen nhan goc la generator
sinh \choiceTFn[N] - macro khong ton tai trong data/config/ex_test.sty;
Version 2.27 da doi math_type.py sang \choiceTFt (macro co that) va
answer_parser_service.trich_dap_an_tf() doc duoc dinh dang nay. Tu do
cau TF duoc luu dung loai_cau="TF" kem dap_an_dung {a,b,c,d}, va
POST /api/exam/grade van cham TF binh thuong tu luc do den nay.

Da cap nhat lai cac cho ghi chu sai: docstring dau
app/services/grade_photo_service.py, docstring loai_cau_chuan() trong
app/services/diem_service.py, docs/05_API_SPECIFICATION.md,
docs/15_DEVELOPMENT_ROADMAP.md.

loai_cau_chuan() trong diem_service KHONG bo di, nhung doi vai tro:
tu "va bug parser" thanh "luoi an toan cho file *_dapan.json CU sinh
truoc Version 2.27". File dap an chi song 1 ngay (cleanup_old_files.py)
nen co the bo ham nay sau vai thang.

Rieng nhanh cham bang ANH: cau TF van tra ve can_cham_tay, nhung LY DO
gio la chua viet phan so khop ket qua DocPhieuTraLoi voi dap_an_dung -
lam cung luc voi viec hoan thien cham tu luan bang anh.

--- (2) tests/test_answer_parser_bank.py (MOI) ---

Chay TOAN BO generator trong data/python_bank/toan*/L*.py mot lan, dua
latex_block ra trich_dap_an() roi doi chieu loai cau parser doc duoc voi
loai cau ghi trong TEN HAM (_MC_/_TF_/_SA_/_TL_), kiem them: cau TF phai
du 4 y, cau MC/SA phai co dap an dung, generator khong duoc tra ve rong.

Ket qua tren L10_C1.py: 46/46 ham dat (37 MC, 2 TF, 2 SA, 5 TL).

Luu y khi goi generator trong test: chi truyen socau=1, GIU NGUYEN gia
tri mac dinh cua tham so con lai. Vai ham SA co dang=2 lam mac dinh
(vd L10_C1_B1_VD014_SA_A_01, L10_C1_B2_NB017_SA_C) - truyen dang=1 se
sinh ra dang MC va lam test bao sai oan.

BUG THAT DA BAT DUOC:
data/python_bank/toan10/L10_C1.py dong 6250, ham
L10_C1_B2_NB017_MC_B_02 ket thuc bang `return` thay vi `return cauTN`
-> generator tra ve None -> de sinh ra 1 cau RONG, va cau rong do bi
trich_dap_an doc thanh loai_cau="TL". Voi thang diem moi (Version 2.35)
loi nay con nguy hiem hon truoc: cau rong se an vao phan Tu luan 3 diem.
Da sua thanh `return cauTN` (giong ham anh em MC_B_01 o dong 5921).

--- (3) Tam dung nhanh cham tu luan bang anh ---

Theo yeu cau cua giao vien: phan cham tu luan bang anh (CHV_Grader) con
dang xay dung, khong nen de hoc sinh chup anh roi cho vo ich.

- app/templates/chat/lam_bai.html: o tai anh (#anh-tuluan) duoc boc
  trong `if (false) { ... } else { ... }`, nhanh else hien khung mau
  vang: "Chức năng chấm tự luận đang được xây dựng - em chưa cần chụp
  ảnh bài làm gửi lên... Bấm Nộp bài để được chấm ngay phần trắc
  nghiệm (7 điểm)". Lam xong CHV_Grader thi doi `if (false)` thanh
  `if (true)` la khoi phuc.
- Luong goi /grade-photo trong nopBai() GIU NGUYEN, tu dong bo qua khi
  khong tim thay #anh-tuluan - khong phai sua gi them khi bat lai.
- app/routers/exam.py (GET /quiz/{de_id}): ghi chu o tung cau tu luan
  doi thanh "Câu tự luận — em làm ra giấy và nộp cho thầy/cô. Chức năng
  chấm tự luận tự động đang được xây dựng."

Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

Version 2.37

Ngày

2026-09-06

Nội dung

Hoc sinh lam xong 1 de, muon lam tiep de nua thi go "cho toi them de
nua" trong chat -> CHV_Fun phan loai nham thanh reject_out_of_scope va
tra loi "he thong minh chi ho tro tao de, xem hoc luc hoac tai loi giai
thoi nha" (buon cuoi vi day DUNG la yeu cau tao de). Nguyen nhan:
app/routers/chat.py::_goi_n8n() chi gui `message` + `user_id` +
`conversation_id`, KHONG gui lich su hoi thoai - CHV_Fun nhan mot cau
cut lui khong co ngu canh, khong biet truoc do da tao de gi.

Cach xu ly (theo dung nguyen tac doc 00 "Uu tien Code hon AI"): khong
sua prompt CHV_Fun, ma them mot duong di KHONG QUA AI.

1. POST /api/exam/lam-de-khac (MOI) - body {de_id, user_id?,
   conversation_id?}:
   - Doc lai chinh tham so cua de cu trong bang de_da_sinh (lop, role,
     loai_he_so, ki_thi, pham_vi_chuong, blueprint).
   - Goi thang generate_exam_pdf_auto voi dung bo tham so do -> de moi
     CUNG cau truc, chi khac so lieu (generator random lai).
   - Luu de moi + 4 file (de/tex/loigiai/dapan_json) y het duong di cua
     /generate-pdf-auto. Bat buoc phai co dapan_json thi trang lam bai
     va POST /grade moi cham duoc.
   - Tra ve {de_id, url_lam_bai, so_cau_da_sinh}.

2. /generate-pdf-auto: gio luu them vao cot blueprint cua de_da_sinh
   {tieu_de, cau_truc_tu_hoc_sinh, socau_ma_de}. Truoc day cot nay luon
   la null nen neu nguoi dung tu quy dinh cau truc (vd "20 cau MC, 70%
   NB") thi tai tao se roi ve cau truc mac dinh trong exam_rules.json.

3. history_service.luu_de_da_sinh(): neu insert that bai vi cot
   blueprint (vd cot dang la text chu khong phai jsonb), thu lai lan 2
   voi blueprint=None thay vi bo luon. Mat de nghia la mat duong dan
   file dap an -> hoc sinh khong cham bai duoc, khong danh doi duoc.

4. app/templates/chat/lam_bai.html: cuoi trang ket qua them nut
   "🔄 Làm đề khác cùng cấu trúc" -> goi endpoint tren roi chuyen thang
   sang /lam-bai/{de_id_moi}, giu nguyen ?cid= de nut "Ve Chat AI" va
   viec luu ket qua vao chat van chay nhu cu. Loi (neu co) hien ngay
   duoi nut, khong dung alert.

CON TON DONG: neu hoc sinh van go "cho toi them de nua" trong KHUNG
CHAT (khong phai o trang ket qua) thi van bi CHV_Fun tra loi nham nhu
cu. Hai cach xu ly sau nay, chua lam:
  a) Nhan dien cau dan o backend truoc khi goi n8n (regex "them de",
     "de khac", "lam bai tiep"...) + da co de trong hoi thoai -> goi
     thang /api/exam/lam-de-khac.
  b) Gui kem lich su hoi thoai sang n8n va sua prompt CHV_Fun (ton
     token moi luot, va van co the doan sai).

Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

Version 2.38

Ngày

2026-09-12

Nội dung

Thuc hien dung quy dinh phan bo de cua giao vien. Truoc day quy dinh nay
DA GHI trong docs/08 (muc CN_BuildBlueprint, y 2) nhung CHUA duoc viet
vao code - khong phai bi xoa, xem git log cua
app/services/exam_blueprint_service.py (chi co 3 commit e776e31 /
8fc3950 / 2041215, khong commit nao dong vao y 2 nay).

QUY DINH (giao vien chot 2026-09-12):
1. Cau Dung/Sai luon tinh la 4 cau: 1 NB + 1 TH + 1 VD + 1 VDC.
2. Chon bai cho cau Dung/Sai TRUOC TIEN, roi TRU 1 cau o moi muc ngay
   tai bai do truoc khi chia cac phan con lai.
3. Chia so cau ve tung bai theo TI LE SO TIET cua bai (truoc day chia
   deu theo SO BAI).
4. VD:VDC giu nguyen theo bang exam_rules.json, khong ep cung 2:1.
5. De dat ti le VDC = 0 thi y VDC cua cau Dung/Sai khong tru di dau ca
   (kep o 0), cau Dung/Sai van giu du 4 y.

1. app/services/exam_scope_service.py:
   - dem_so_tiet(): doc truong "tiet" cua PPCT ("23, 25-26" -> 3 tiet).
     Bai thieu du lieu tinh 1 tiet de khong bi loai khoi pham vi.
   - load_scope_heso1()/load_scope_heso23() tra them so_tiet_theo_bai.
     De o day vi CN_BuildBlueprint KHONG duoc doc PPCT (doc 08).

2. app/services/exam_blueprint_service.py:
   - _chia_theo_so_tiet(): chia so cau ve tung BAI theo ti le so tiet,
     lam tron xuong, phan du RAI LAN LUOT cho bai nhieu tiet nhat truoc
     (khong don het vao 1 bai).
   - _chon_bai_dung_sai(): chon BAI cho cau Dung/Sai theo so tiet giam
     dan (truoc day _chon_chuong_dung_sai chon theo CHUONG).
   - _tru_phan_dung_sai(): tru phan cau Dung/Sai da chiem, ngay tai bai
     do. Neu bai do von khong duoc chia cau nao o muc dang xet thi bo
     qua, KHONG day sang bai khac.
   - Curriculum gio group theo (bai, MucDo) thay vi (chuong, MucDo).
   - _phan_bo_vd_vdc() chay tren danh sach BAI thay vi danh sach CHUONG
     -> "moi don vi kien thuc toi da 1 cau VDC" dung nhu quy dinh.
   - Muc VD/VDC dung MOT ngan sach tru chung cho ca 3 phan MC/SA/TL,
     tru theo thu tu MC -> SA -> TL. Neu khong lam vay, 1 cau Dung/Sai
     se bi tru 3 lan (moi phan 1 lan).
   - Blueprint item gio co them "bai_so"; item dung_sai co them
     "bai_id" + "bai_so" (van giu "chuong_so" de CN_QuestionSelector
     chay nhu cu, khong pha tuong thich).
   - Tra ve them so_tiet_theo_bai de tien doi chieu khi debug.

VI DU KIEM CHUNG (de HeSo1 chuong 1 lop 10, 2 bai deu 4 tiet;
dat hang 6 TN + 1 DS + 2 TLN):
   Chi tieu TN: NB 4, TH 1, VD 1, VDC 0
   DS chon bai L10_C1_B1
   NB: chia theo tiet B1=2, B2=2 -> tru 1 o B1 -> B1=1, B2=2 (con 3)
   TH: chia theo tiet B1=1       -> tru 1 o B1 -> con 0
   VD: TN co 1 -> DS lay het     -> TN het cau VD
   TLN: VD 1 / VDC 1 -> DS lay VDC -> con dung 1 cau VD

HAM CU CON GIU LAI (khong con duoc goi, giu de doi chieu va phong khi
can quay ve cach cu): _chia_theo_so_bai(), _chon_chuong_dung_sai().

Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

Version 2.39

Ngày

2026-09-12

Nội dung

Sua sot cua nut "Lam de khac cung cau truc" (them o Version 2.37): nut
nay sinh de moi roi NHAY THANG sang trang lam bai, khong ghi gi vao hoi
thoai. Hau qua: de thu 2 co that trong he thong, cham diem duoc, nhung
KHONG de lai dau vet nao trong chat - khong co link tai file, quay lai
hoi thoai cung khong thay.

app/templates/chat/lam_bai.html, ham lamDeKhac(): sau khi co de_id moi,
goi /api/chat/luu-de-truc-tiep voi file_url = /api/exam/tai-de/{de_id}
truoc khi chuyen trang - dung chung duong di voi form tao de nhanh, de
moHoiThoai() ve lai duoc link tai file khi tai lai trang. Loi khi luu
chat KHONG chan viec sang de moi (try/catch, chi console.error).

Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

Version 2.40

Ngày

2026-09-12

Nội dung

Nut "Loi giai cua de nay" gan duoi TUNG de trong hoi thoai.

VAN DE: hoc sinh lam 2 de lien tiep roi go "cho toi dap an cua ca 2 de"
-> chi ra loi giai cua DE MOI NHAT. Khong phai bug: luong xin loi giai
goi history_service.lay_de_gan_nhat(), von chi lay 1 de
(.order("created_at", desc=True).limit(1)). He thong khong co khai niem
"nhieu de cung luc".

CACH XU LY (giao vien chon 2026-09-12): khong day viec doan y cho AI,
cung khong lam tinh nang "xuat nhieu de cung luc". Moi de hien san 1 nut
"Loi giai" ngay duoi no - bam la ra dung loi giai cua de do.

1. app/routers/exam.py:
   - Tach phan sinh loi giai ra ham dung chung _xuat_loigiai(de).
   - GET /api/exam/tai-loigiai/{de_id} (MOI): loi giai cua DUNG 1 de
     theo de_id. POST /api/exam/export-loigiai giu nguyen (theo
     conversation_id - de moi nhat) de n8n va luong chat cu khong gay.

2. app/routers/chat.py: URL file de luu vao chat_history duoc gan them
   "?de=<de_id>". May chu file bo qua query string nen link tai file
   chay y nhu cu, nhung khi tai lai lich su thi Frontend van biet tin
   nhan do thuoc de nao. Chi gan cho DE, khong gan cho file loi giai.

3. app/templates/chat/chat.html:
   - layDeIdTuUrl(): boc de_id tu URL, ho tro ca 2 dang -
     "...pdf?de=<id>" (luong chat) va "/api/exam/tai-de/<id>" (nut
     "Lam de khac", Version 2.37).
   - htmlNutLoiGiai(): sinh link "📄 Lời giải của đề này".
   - Gan vao ca 2 cho: luc de vua duoc tao, va luc tai lai lich su
     hoi thoai.

LUU Y: de sinh TRUOC ban nay khong co "?de=" trong lich su nen khong co
nut. De tao tu bay gio tro di moi co.

Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

Version 2.41

Ngày

2026-09-12

Nội dung

Sua loi "Loi chon cau hoi: L10_C1_B2_VD021 (SA): khong co Generator nao
khop trong Mapping" khi bam nut "Lam de khac cung cau truc".

NGUYEN NHAN 1 (sot cua Version 2.37): /api/exam/lam-de-khac de cung
cho_phep_thieu=False, trong khi form tao de nhanh o chat.html (dong 782,
998) gui cho_phep_thieu=true. Cung mot cau truc de, tao qua chat thi ra,
bam nut thi bao loi - nut KHAT KHE HON ca luong chinh.

Sua: /generate-pdf-auto luu them "cho_phep_thieu" vao cot blueprint;
/lam-de-khac doc lai gia tri do. De sinh truoc ban nay khong co truong
nay -> mac dinh True cho giong luong chat.

NGUYEN NHAN 2 (goc re, giao vien quyet GIU NGUYEN 2026-09-12): ngan
hang chuong 1 thieu cau Tra loi ngan. Toan bo
data/mapping/toan10/L10_C1.json chi co DUNG 1 cau SA:
    L10_C1_B1_VD014_SA_A   (bai 1)
Bai 2 muc VD chi co VD020 (MC, TL) va VD021 (MC) - khong co SA nao.
De can 2 cau SA muc VD; tu Version 2.38 VD/VDC duoc rai tren tung BAI
nen bai 2 buoc phai lay VD020/VD021 -> khong co generator SA -> loi.
Truoc 2.38 rai theo CHUONG nen hay chon trung VD014 hai lan, che mat lo
hong nay. Thay doi 2.38 khong tao ra van de, chi LAM LO RA.

Quyet dinh: KHONG sua logic chon cau de tranh don vi thieu generator.
Giai doan nay van dang xay ngan hang de, nen de o "THIEU CAU HOI" hien
ra cho biet cho nao con thieu ma bo sung generator, hon la am tham chon
cau khac lam sai ti le theo tiet.

Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

Version 2.42

Ngày

2026-09-12

Nội dung

Moi tin nhan BAO LOI trong chat gio hien kem nut "📝 Tạo đề nhanh (chọn
lớp/chương)" - dung cai nut o loi chao mo dau.

Ly do (yeu cau cua giao vien): khi AI khong hieu yeu cau (vd hoc sinh go
"làm đề tiếp theo"), truoc day chat chi bao "AI chua xu ly duoc yeu cau
nay, vui long thu lai voi yeu cau tao de cu the (lop/chuong/so cau...)"
roi de hoc sinh tu nghi ra cau lenh dung cu phap. Gio co san duong di
thu hai: bam nut chon lop/chuong -> goi thang /api/exam/generate-pdf-auto,
KHONG qua AI nen luon chay.

app/templates/chat/chat.html:
- htmlNutTaoDeNhanh(): tach rieng phan HTML cua nut, dung chung cho loi
  chao mo dau va cac tin nhan loi (truoc day viet thang trong
  hienChaoMoDau).
- addAIMessageLoi(): hien tin nhan loi + 1 dong goi y + nut tao de nhanh.
- Ap dung o CA 3 cho bao loi: loi tu server (data.success = false), loi
  ket noi (khoi catch), va loi cu khi tai lai lich su hoi thoai.

Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

Version 2.43

Ngày

2026-09-12

Nội dung

Hien LY DO khi khong dang duoc de/bai giai/diem len Google Classroom.

VAN DE: dang_ket_qua_len_classroom() (app/services/classroom_service.py)
luon tra ve {"success": bool, "message": str} va KHONG BAO GIO raise -
dung y do, vi day la tien ich them, khong duoc chan hoc sinh xem diem.
Nhung app/templates/chat/lam_bai.html goi API roi VUT BO hoan toan phan
hoi (chi await fetch(), khong doc res). Hau qua: dang that bai thi im
lang tuyet doi, phai SSH vao VPS doc log moi biet ly do.

app/templates/chat/lam_bai.html:
- Them o #trang-thai-classroom ngay duoi khoi diem o trang ket qua.
- dangKetQuaLenClassroom() gio doc res.json() va hien:
  "⏳ Đang đăng..." -> "✅ Đã đăng..." hoac "📤 Chưa đăng được lên
  Classroom: <message>".
- Luon kem cau "Điểm của em vẫn được lưu bình thường, không ảnh hưởng
  gì" - dang Classroom that bai KHONG lam mat diem da cham.
- Doc ca data.detail (FastAPI tra 401 dang {"detail": ...} khi phien
  dang nhap het han) chu khong chi data.message.

CAC NGUYEN NHAN CO THE GAP (de doi chieu khi thay thong bao):
- "Chưa kết nối Classroom (vào /gv/classroom/connect)": chua co
  refresh_token trong DB.
- "Không tải được file lên Drive." / "Không tạo được bài đăng trên
  Classroom.": NGHI NHIEU NHAT - refresh_token cu xin TRUOC khi them 2
  scope classroom.coursework.students + drive.file (Version 2.34), nen
  khong mang quyen moi. Phai vao Google Cloud Console > Data Access them
  2 scope, ROI lam lai /gv/classroom/connect de xin refresh_token MOI.
  Log VPS se in "LOI TAI FILE LEN DRIVE: 403 ..." hoac "LOI TAO
  COURSEWORK MATERIAL: 403 ...".
- "Chưa có mã lớp Classroom cho <khoi>-<lop>.": thieu trong
  MA_LOP_CLASSROOM (app/core/lop_config.py). Da kiem tra: ("10","Tự do")
  CO san (course_id 874602361962) nen khong phai nguyen nhan hien tai.
- "Chưa xác định được lớp của học sinh.": hoc sinh chua chon lop.

Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

Version 2.44

Ngày

2026-09-13

Nội dung

Sua loi 403 khi dang de/bai giai/diem len Google Classroom. Log VPS:

    LOI TAO COURSEWORK MATERIAL: 403
    "message": "Request had insufficient authentication scopes."
    "reason": "ACCESS_TOKEN_SCOPE_INSUFFICIENT"

NGUYEN NHAN: Google tach RIENG 2 scope cho 2 loai bai dang khac nhau,
ten gan giong nhau nen rat de nham:

    classroom.coursework.students  -> courses.courseWork
                                      (BAI TAP, co han nop, cham diem)
    classroom.courseworkmaterials  -> courses.courseWorkMaterials
                                      (TAI LIEU, khong han nop)

_tao_coursework_material() goi .../courses/{id}/courseWorkMaterials (tai
lieu) nhung SCOPES chi khai classroom.coursework.students (bai tap). Xin
dung 1 scope, goi sang API kia -> 403.

Sua: them "https://www.googleapis.com/auth/classroom.courseworkmaterials"
vao SCOPES trong app/services/classroom_service.py.

CAC BUOC DA LAM TRUOC DO trong cung phien go loi nay (deu can, deu
KHONG du mot minh):
1. Version 2.43: hien ly do ra man hinh thay vi im lang - truoc do
   Frontend vut bo phan hoi cua /api/chat/dang-classroom nen khong ai
   biet tai sao that bai.
2. Bat Google Drive API trong project 299388243103. Loi truoc do:
   "Google Drive API has not been used in project ... or it is
   disabled". Xin scope va BAT API la 2 viec khac nhau: scope cho phep
   app XIN QUYEN, con API phai duoc bat thi project moi GOI DUOC.
3. Them scope courseworkmaterials (ban nay).

SAU KHI DEPLOY BAN NAY, BAT BUOC:
- Vao Google Cloud Console > Data Access, them scope
  classroom.courseworkmaterials.
- Vao lai /gv/classroom/connect de xin refresh_token MOI. Token cu
  khong tu nhien co them quyen moi.

Nguoi thuc hien

Mai Ha Lan (cung Claude)


===============================================================================

# Version 2.45 - 2026-09-13

## Bo sung so tay: tim kiem vecto va tai khoan giao vien

Them 2 tai lieu moi (chua trien khai code, moi la danh gia + ke hoach):

- docs/20_TIM_KIEM_VECTO.md - danh gia y tuong dua ngan hang de sang
  "lap trinh vecto" (embedding). KET LUAN: KHONG tiet kiem token vi
  luong chon cau hien tai khong goi AI lan nao; va KHONG duoc thay tra
  ID bang tim vecto vi ma tran de doi hoi DUNG chu khong phai GAN DUNG.
  Vecto chi dung duoc o 3 cho: o tim kiem cau hoi cho giao vien, do cau
  trung nghia khi nhieu nguoi cung dong gop, va gia su AI (RAG).
  Viec "de quan ly khi ngan hang lon" giai bang CHI MUC + bo do trung
  (Giai doan 0, khong can vecto). Neu lam vecto thi dung pgvector co san
  trong Supabase, va PHAI giu cac cot loc cung (lop/chuong/muc_do/
  loai_cau) de vecto khong bao gio tra ve cau sai muc do.

- docs/21_TAI_KHOAN_GIAO_VIEN.md - thiet ke + ke hoach 5 buoc.
  Hai van de da kiem tra duoc trong ma nguon:
  1. Cac route /gv/* chi kiem tra DA DANG NHAP, KHONG kiem tra vai tro
     -> bat ky hoc sinh nao biet duong dan /gv/thong-ke deu xem duoc
     diem ca lop. LO DU LIEU, phai sua truoc tien.
  2. classroom_service.luu_refresh_token() ghi vao bang classroom_oauth
     CHI 1 DONG (id=1) -> he thong chi phuc vu duoc DUNG 1 giao vien;
     giao vien thu hai ket noi se ghi de token cua nguoi thu nhat.

Khong sua code nao trong ban nay.

## Sua tai lieu (cung ngay)

Buoc 2 trong docs/23 ban dau viet "tao workflow n8n moi" - SAI. Workflow
NganHangDe da co san nhieu webhook trong cung mot canvas (doc-phieu-tra-loi,
cham-tu-luan). Gia su chi can them webhook thu 4 vao day, di thang
Webhook -> AI node -> Respond, KHONG qua CHV_Fun/Switch.

Ly do khong cho qua Switch (Switch nam SAU CHV_Fun):
- ton gap doi luot goi mo hinh (CHV_Fun phan loai roi node sau moi tra loi)
- system prompt cua CHV_Fun tron voi lenh_he_thong -> PHA LOP KHOA 1
- khong co gi de doan: Python da biet chac hoi cau so may, de nao

## Nguoi thuc hien

Mai Ha Lan (cung Claude)


===============================================================================

# Version 2.46 - 2026-09-13

## Tai khoan giao vien + va lo hong phan quyen /gv/*

Trien khai ca 5 buoc trong docs/21_TAI_KHOAN_GIAO_VIEN.md.

### BUOC 1 - Vai tro va chan cua (VA LO HONG)

VAN DE: moi route /gv/* chi goi get_current_user() - tuc chi kiem tra DA
DANG NHAP. Bat ky hoc sinh nao biet duong dan /gv/thong-ke deu xem duoc
diem va thong ke ca lop. Repo lai dang cong khai tren GitHub nen duong
dan nay khong he kho doan.

SUA:
- app/services/profile_service.py (MOI): lay_vai_tro / la_giao_vien /
  dat_vai_tro / lay_ho_so, doc cot profiles.vai_tro.
- app/core/deps.py: them lay_vai_tro(request, user) va
  yeu_cau_giao_vien(request, user). Chan o TANG SERVER, khong chi an nut.
- app/routers/classroom.py: ca 6 route /gv/* deu goi yeu_cau_giao_vien().
- Chua dang nhap -> ve /login. Da dang nhap ma khong phai giao vien -> 403.
- Neu chua chay SQL them cot vai_tro -> tra 500 kem loi noi ro phai chay
  SQL nao, KHONG im lang va cung KHONG mo cua.

### BUOC 2 - Dang ky tai khoan giao vien

- Xoa route GET /register/teacher CU (tro ve trang "Coming soon"). Route
  cu nam o dau file auth.py nen neu chi them route moi o cuoi thi FastAPI
  van dung route cu - da kiem tra bang cach liet ke router.routes.
- GET/POST /register/teacher that + app/templates/auth/register_teacher.html.
- Phai nhap dung MA_MOI_GIAO_VIEN (bien moi truong trong .env). De trong
  bien nay thi KHONG ai dang ky duoc giao vien (an toan mac dinh).
- Khong co nut "Dang ky bang Google" o trang nay: luong Google khong mang
  theo duoc ma moi.
- supabase_service.sign_up() them tham so vai_tro + **them (truong,
  to_chuyen_mon) ghi vao user_metadata; sau do router con goi
  profile_service.dat_vai_tro() mot lan nua de khong phu thuoc trigger.
- /teacher-coming-soon giu lai, chuyen huong sang /register/teacher.

### BUOC 3 - Moi giao vien mot ket noi Classroom

VAN DE: luu_refresh_token() ghi vao bang classroom_oauth CHI 1 DONG
(id=1). Giao vien thu hai bam ket noi la ghi de token cua nguoi thu nhat,
tu do bai cua hoc sinh dang nham sang Classroom cua nguoi kia.

SUA (classroom_service.py):
- luu_refresh_token(refresh_token, user_id=None, email_google=None)
- lay_refresh_token(user_id=None)
- lay_giao_vien_cua_lop(khoi, lop)  - doc bang lop_giao_vien
- lay_refresh_token_theo_lop(khoi, lop) - dung cho 3 ham chay trong ngu
  canh HOC SINH: tu_dong_ghi_danh_classroom, dang_ket_qua_len_classroom,
  tao_link_gia_nhap_lop.
- dong_bo_toan_bo(user_id=None)

TUONG THICH NGUOC: moi ham deu tu dong lui ve bang classroom_oauth cu khi
bang moi chua ton tai hoac lop chua gan giao vien. Nghia la deploy ban
nay TRUOC khi chay SQL cung khong lam hong gi.

### BUOC 4 - Khu lam viec giao vien

app/routers/teacher.py (truoc day rong) + 4 template moi:
- GET  /gv            - trang chinh, canh bao neu chua ket noi Classroom
- GET  /gv/ra-de      - bieu mau ra de, co o SO MA DE (1-8)
- POST /gv/ra-de      - goi generate_exam_pdf_auto role="teacher"
- GET  /gv/de-da-tao  - danh sach de, tai PDF de / PDF loi giai / .tex
- GET  /gv/lop        - danh sach lop, ma Classroom, giao vien phu trach

Them app/templates/layouts/tailwind_head.html - khoi <head> dung chung
(Tailwind CDN + bang mau), trich tu teacher_coming_soon.html de moi trang
moi khong phai chep lai ~120 dong cau hinh.

history_service.lay_de_cua_giao_vien(user_id, limit) - MOI.

### BUOC 5 - Tai ma nguon LaTeX

GET /api/exam/tai-tex/{de_id} - CHI giao vien. Tra ve file .tex da luu
san luc sinh de (file_de, loai_file="tex"), khong sinh lai de nen .tex
luon khop voi ban PDF da phat. 410 neu file da bi cron don sau 1 ngay.
Hoc sinh khong duoc tai vi file .tex chua ca \loigiai va cac dau \True.

### SQL PHAI CHAY (chay TRUOC khi deploy, xem docs/21 muc 3)

alter table profiles
  add column if not exists vai_tro text not null default 'hoc_sinh'
  check (vai_tro in ('hoc_sinh','giao_vien','quan_tri'));

update profiles set vai_tro='giao_vien' where email='lantuan2605@gmail.com';

create table if not exists classroom_oauth_gv (
  user_id uuid primary key references profiles(id) on delete cascade,
  refresh_token text not null,
  email_google text,
  updated_at timestamptz default now()
);

create table if not exists lop_giao_vien (
  khoi text not null, lop text not null,
  user_id uuid not null references profiles(id) on delete cascade,
  primary key (khoi, lop)
);

### BIEN MOI TRUONG MOI (.env tren VPS, khong qua git)

MA_MOI_GIAO_VIEN=<chuoi tu dat>

### DON DEP

Xoa 2 tep va cu con sot trong repo cong khai:
patch_classroom_service_link.py.b64, patch_classroom_service_write.py.b64.
Con 12 tep *.b64 cung loai chua xoa - cho giao vien xac nhan.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)


===============================================================================

# Version 2.47 - 2026-09-13

## VA LO HONG BAO MAT: khoa Supabase dung chung + tat RLS

Phat hien khi doc trigger handle_new_user (dang tim xem cot profiles.role
thua duoc ghi tu dau).

VAN DE - hai diem ghep lai:
1. app/core/supabase.py tao client bang SUPABASE_KEY, va CHINH bien do
   duoc nhung vao trang dang nhap/dang ky duoi ten supabase_anon_key
   (app/routers/auth.py). Ai xem ma nguon trang cung lay duoc.
2. Moi bang trong schema public deu TAT Row Level Security (nhan do
   UNRESTRICTED trong Supabase).

HAU QUA: bat ky ai cung co the doc/ghi thang vao cac bang qua PostgREST:
- Tu dat profiles.vai_tro = 'giao_vien' -> di vong qua ma moi, vao duoc
  het /gv/* (lam hong luon hang rao vua dung o Version 2.46).
- DOC refresh_token Google Classroom trong classroom_oauth /
  classroom_oauth_gv - chia khoa vao tai khoan Google cua giao vien.
- Doc diem moi hoc sinh (exam_history), sua diem cua chinh minh.
- Doc email toan bo hoc sinh (classroom_roster).

Lo hong co tu Version 2.4 (tat RLS cho nhanh) nhung chi thanh van de ro
rang khi co phan quyen giao vien.

SUA:
- app/core/config.py: them SUPABASE_SERVICE_KEY.
- app/core/supabase.py: tach LAM HAI client.
    supabase       = khoa anon  -> CHI xac thuc
    supabase_admin = khoa service_role -> MOI thao tac bang
  Chua dat SUPABASE_SERVICE_KEY thi tam lui ve khoa anon + in canh bao
  that to, de deploy khong lam chet web ngay.
- Doi sang supabase_admin: profile_service.py, history_service.py,
  classroom_service.py (ca file), supabase_service.py (2 ham doc/ghi
  profiles; phan sign_in/sign_up/get_user giu khoa anon).
- app/routers/auth.py va app/core/deps.py giu khoa anon - chi goi
  supabase.auth.*, khong dung .table().
- sql/22_bat_rls.sql (MOI): bat RLS cho MOI bang trong schema public
  bang vong lap, khong tao policy nao.
- docs/22_BAO_MAT_RLS.md (MOI): mo ta lo hong, cach va, thu tu thuc hien.

VI SAO KHONG CAN VIET POLICY CHI TIET: da kiem tra toan bo
app/templates/ - trinh duyet KHONG co mot lenh .from() hay .rpc() nao,
supabase-js phia trinh duyet chi dung de XAC THUC. Moi nghiep vu deu di
qua FastAPI dung nhu quy tac trong docs/13. Nen bat RLS khong policy la
du, va it rui ro nhat.

THU TU BAT BUOC (lam sai thu tu la web chet):
  1. Lay khoa service_role o Supabase > Project Settings > API Keys
  2. Them SUPABASE_SERVICE_KEY vao .env tren VPS
  3. git pull + systemctl restart nganhangde
  4. Thu web: dang nhap, tao de, /gv/thong-ke - phai chay
  5. Chay sql/22_bat_rls.sql
  6. Thu web lai lan nua
  7. DOI refresh_token Classroom (xem docs/22 muc 4) - khoa anon da cong
     khai lau nay nen phai coi nhu token da lo.

## Don dep kem theo

Cot profiles.role la cot THUA - khong mot dong code nao doc no. Trigger
handle_new_user cung KHONG ghi no (chi ghi id, email, ho_ten); gia tri
"student" la do DEFAULT cua cot. Doi ten thanh role_cu_khong_dung, mot
tuan sau khong gay gi thi drop han. Phan biet 3 chu "role" khac nghia:
  profiles.role      -> thua, khong dung
  de_da_sinh.role    -> student/teacher, quyet dinh xuat kem loi giai
  chat_history.role  -> user/assistant, ai noi cau do

## Nguoi thuc hien

Mai Ha Lan (cung Claude)


===============================================================================

# Version 2.48 - 2026-09-15

## Sua 2 loi o trang dang nhap

### 1. Go sai email/mat khau -> trang trang "Internal Server Error" (500)

NGUYEN NHAN: khoi try/except trong POST /login ket thuc bang "raise":

    except Exception as e:
        print("LOI LOGIN:", e)
        raise

In log xong nem lai loi -> FastAPI tra 500. Supabase nem AuthApiError khi
sai mat khau HOAC email chua dang ky, nen ca hai truong hop deu ra 500.

SUA: bat AuthApiError, hien lai trang dang nhap kem thong bao tieng Viet
(HTTP 401), giu lai email vua go de khoi nhap lai. Them ham
_trang_login_loi() dung chung. Them khoi {% if error %} vao
app/templates/auth/login.html (truoc do template KHONG co cho hien loi).

Rieng loi "Email not confirmed" co thong bao rieng: nhac kiem tra hop thu
va muc Thu rac.

LUU Y QUAN TRONG: KHONG the chuyen thang sang trang dang ky khi "tai khoan
khong ton tai" - Supabase CO Y tra ve cung mot loi "Invalid login
credentials" cho ca sai mat khau lan email chua dang ky, de nguoi ngoai
khong do duoc email nao da co tai khoan tren he thong. He thong khong
phan biet duoc 2 truong hop nay.

Vi vay thong bao gop ca hai kha nang lam mot:
    "Tai khoan khong ton tai hoac mat khau khong dung."
O bao loi KHONG them nut dang ky: trang dang nhap von da co 2 cho dan
sang /register (nut o thanh tren cung, va dong "Chua co tai khoan?" o
duoi form).

### 2. Nut "Ghi nho dang nhap" khong co tac dung

NGUYEN NHAN: login() dat cookie dung theo lua chon (co tick = 7/30 ngay,
khong tick = cookie phien), NHUNG middleware lam_moi_cookie_phien trong
app/main.py moi lan lam moi phien lai ghi de cookie voi han CO DINH 7/30
ngay, bat ke nguoi dung tick hay khong. Vi access_token het han sau ~1 gio
nen lan lam moi dau tien la lua chon bi xoa sach.

SUA: login() ghi them cookie sb_ghi_nho ("1"/"0"); middleware doc cookie
do va giu dung han nguoi dung chon.

Khong doi gi ve bao mat: sb_ghi_nho la httponly, chi chua "1" hoac "0".

## Nguoi thuc hien

Mai Ha Lan (cung Claude)


===============================================================================

# Version 2.49 - 2026-09-15

## Trang dang nhap VAN ra 500 sau khi da sua o Version 2.48

Ban 2.48 sua dung nguyen nhan thu nhat (khoi except ket thuc bang "raise")
nhung lai them nguyen nhan thu hai ngay trong cach sua, nen nguoi dung
khong thay khac gi: van trang trang.

NGUYEN NHAN THU HAI - traceback tren VPS noi ro:

    File "app/routers/auth.py", line 64, in _trang_login_loi
        return templates.TemplateResponse(
    File "starlette/templating.py", line 148, in TemplateResponse
        template = self.get_template(name)
    TypeError: unhashable type: 'dict'

Ban Starlette dang chay (1.6.0) da BO cach goi cu:

    templates.TemplateResponse("ten.html", {...})        # KIEU CU - HONG

No coi tham so vi tri dau la REQUEST va tham so thu hai la TEN TEP, nen
cai dict lot vao cho ten tep -> get_template(dict) -> unhashable.

Cach goi DUNG (tham so co ten):

    templates.TemplateResponse(
        request=request,
        name="ten.html",
        context={...},
    )

SUA: doi ca 3 cho con dung kieu cu trong app/routers/auth.py:
  - _trang_login_loi()                     (dong 64)
  - nhanh bao loi cua register_student()   (dong 285)
  - nhanh bao loi cua register_teacher()   (dong 333)

Ca 3 deu la NHANH BAO LOI - chi chay khi nguoi dung go sai - nen truoc
gio khong ai phat hien. Cac route GET von da dung kieu moi nen van chay
binh thuong.

Da quet lai toan bo app/: khong con cho nao dung kieu cu.

## Them bai kiem tra tu dong: tests/test_login_loi.py

Hai loi noi tiep o cung mot cho ma khong bai kiem tra nao bat duoc, vi
truoc gio chi kiem tra "import co chay khong". Bai moi dung TestClient
gia lap DUNG tinh huong go sai mat khau (monkeypatch supabase_service.
sign_in, KHONG can mang, KHONG can Supabase):

  - test_sai_mat_khau_khong_ra_500      : phai tra 401 + dung thong bao,
                                          va giu lai email vua go
  - test_loi_la_cung_khong_ra_500       : loi bat ngo cung khong duoc 500
  - test_trang_dang_nhap_binh_thuong    : GET /login van 200, khong hien
                                          o bao loi khi khong co loi

Da kiem chung bai test co "rang": goi kieu cu tren may cua giao vien cung
nem dung "TypeError: unhashable type: 'dict'", nen neu ai lo tay quay lai
kieu cu thi test do ngay.

## Bai hoc

Sua loi o nhanh bao loi thi PHAI thu chay that vao nhanh do. Import duoc
va test cu xanh khong chung minh duoc gi ve mot nhanh chi chay khi co loi.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)


===============================================================================

# Version 2.50 - 2026-09-15

## Trang "Toi la giao vien" + 1 loi do chinh ban 2.48 gay ra

### 1. Dang nhap bang Google khong chon duoc vai tro giao vien

VAN DE (giao vien bao): bam "Dang nhap bang Google" la vao thang, tu tao
tai khoan luon, nhung bi hoi CHON LOP ngay - khong co cho nao noi minh la
giao vien. Ly do: luong Google di duong rieng (supabase-js -> POST
/auth/set-session), KHONG qua /register/teacher nen khong co o nhap ma
moi va khong co buoc hoi vai tro -> moi tai khoan Google deu la hoc sinh.

SUA: them trang nang cap vai tro cho nguoi DA dang nhap:

    GET  /toi-la-giao-vien   - form nhap ma moi
    POST /toi-la-giao-vien   - dung ma -> dat vai_tro='giao_vien' -> /gv

- Dat o app/routers/auth.py, KHONG phai teacher.py: teacher.py chan het
  nguoi chua phai giao vien, ma trang nay danh cho dung nhung nguoi do.
- Da la giao vien roi thi GET tu chuyen thang sang /gv.
- Ma sai: tra 400, ghi log kem email nguoi thu (de biet neu co ai do do
  ma), va TUYET DOI khong dong vao vai_tro.
- Them template app/templates/auth/toi_la_giao_vien.html.
- Them loi ra o cuoi trang Chon lop (app/templates/chat/chon_lop.html):
  "Thay/co dang nhap nham vao day? Toi la giao vien".

Cach nay dung duoc ca cho tai khoan CU da tro thanh hoc sinh - khong phai
xoa di dang ky lai. Da can nhac 2 cach khac (hoi vai tro ngay sau khi
dang nhap Google; cam giao vien dung Google) - giao vien chon cach nay.

### 2. Dang nhap bang Google bi dang xuat khi dong trinh duyet

Loi NAY DO BAN 2.48 GAY RA, phat hien khi ra soat lai vi cau hoi tren.

Ban 2.48 cho middleware lam_moi_cookie_phien doc cookie sb_ghi_nho de
biet nguoi dung co tick "Ghi nho dang nhap" khong. Nhung /auth/set-session
(luong Google) khong he ghi cookie do -> middleware thay thieu, hieu la
"khong ghi nho", va bien 2 cookie phien thanh cookie tam ngay lan lam moi
dau tien -> dong trinh duyet la mat phien.

SUA: /auth/set-session ghi them sb_ghi_nho="1" cho khop voi han 7/30 ngay
ma chinh no dang dat.

BAI HOC: them mot cookie dieu khien thi phai ra soat MOI cho dat cookie
phien, khong chi cho vua sua.

## Them bai kiem tra

tests/test_login_loi.py them 3 bai cho trang moi:
  - chua dang nhap -> 303 ve /login
  - ma sai -> 400, va KIEM CHUNG dat_vai_tro() khong he duoc goi
  - ma dung (ke ca co khoang trang thua) -> 303 ve /gv, dat_vai_tro()
    duoc goi dung (user_id, 'giao_vien')

Tong: 17 bai, deu xanh.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)


===============================================================================

# Version 2.51 - 2026-09-15

## Man hinh CHON VAI TRO sau khi dang nhap lan dau

Ban 2.50 moi chi them mot dong chu nho o cuoi trang Chon lop ("Thay/co
dang nhap nham vao day? Toi la giao vien"). Giao vien phan hoi dung va
thang: KHONG AI doc dong chu nho do, va cung khong ai biet trang web nay
CO phan vai tro. Phai la mot man hinh chon hai o to, giong het trang
dang ky.

SUA:

    GET  /chon-vai-tro   - 2 o to "Hoc sinh" / "Giao vien"
    POST /chon-vai-tro   - hoc_sinh  -> luu vai tro -> /chon-lop
                         - giao_vien -> /toi-la-giao-vien (nhap ma moi)

Man hinh nay hien NGAY sau khi dang nhap lan dau, truoc ca buoc chon lop.
Them chan o 2 cho trong app/routers/chat.py: GET /chat va GET /chon-lop
deu chuyen sang /chon-vai-tro neu tai khoan chua chon vai tro.

QUAN TRONG - bam "Giao vien" thoi thi CHUA duoc nang vai tro. Phai nhap
dung ma moi o /toi-la-giao-vien roi moi duoc. Trong luc do tai khoan van
giu 'chua_chon' de ai bo ngang giua chung thi lan sau vao van duoc hoi
lai, khong bi ket o vai tro hoc sinh. Co bai kiem tra rieng cho diem nay.

## Trang thai vai_tro moi: 'chua_chon'

Neu tai khoan moi mac dinh la 'hoc_sinh' thi he thong KHONG phan biet
duoc "da chon hoc sinh" voi "chua duoc hoi bao gio" -> khong biet luc nao
nen hien man hinh chon vai tro. Nen them gia tri thu tu:

    chua_chon | hoc_sinh | giao_vien | quan_tri

sql/23_chon_vai_tro.sql: noi rong rang buoc check + doi DEFAULT cua cot
sang 'chua_chon'. Tai khoan CU giu nguyen vai tro dang co, chi tai khoan
tao moi tu luc chay SQL moi mang 'chua_chon'.

'chua_chon' KHONG nam trong VAI_TRO_GIAO_VIEN nen van bi chan o /gv/* nhu
moi vai tro khac ngoai giao_vien - khong ho them duong nao.

## Them 5 bai kiem tra (tong 22, deu xanh)

  - chua chon        -> hien man hinh 2 o
  - da la hoc sinh   -> khong hoi lai, sang /chon-lop
  - da la giao vien  -> vao thang /gv
  - chon hoc sinh    -> luu dung ('hoc_sinh') roi sang /chon-lop
  - chon giao vien   -> sang /toi-la-giao-vien va KIEM CHUNG dat_vai_tro()
                        chua he duoc goi

## Nguoi thuc hien

Mai Ha Lan (cung Claude)


===============================================================================

# Version 2.52 - 2026-09-15

## 1. Giao vien bam "Chat AI" bi hoi chon lop nhu hoc sinh

NGUYEN NHAN: route GET /chat bat MOI nguoi phai co profiles.lop moi vao
duoc, khong thi day sang /chon-lop. Giao vien day nhieu lop, khong co
"lop cua minh" theo nghia hoc sinh, nen luon bi day sang do.

SUA (app/routers/chat.py):
- GET /chat : giao vien vao thang, KHONG kiem tra lop. Van dung Chat AI
  de ra de binh thuong.
- GET /chon-lop : giao vien vao nham thi day ve /gv.
- Them co la_giao_vien vao context cua chat.html.

## 2. Lay ma lop Google Classroom ngay trong /gv/lop

Giao vien can ma lop de phat cho hoc sinh (chinh cai ma hoc sinh nhap o
buoc "Tham gia lop"), truoc day khong co cho nao lay.

SUA: moi dong lop trong /gv/lop co nut "Lay ma"; bam thi goi
GET /gv/lop/ma?khoi=..&lop=.. -> tra ve ma dang ky + link tham gia lop,
hien ngay tai dong do kem nut "Mo lop".

Goi rieng tung lop khi bam, KHONG lay ca loat luc mo trang: moi lop la
mot luot goi sang Google, mo trang ma goi ca chuc lan thi rat lau.

## 3. Loi 403 tra ve JSON kho hieu -> hien trang ro rang

Giao vien bao "vao duoc /gv mot lan roi gio khong vao lai duoc" nhung
man hinh chi hien mot dong JSON {"detail": ...}, khong biet tai sao.

SUA (app/main.py): them exception handler cho 403. Neu trinh duyet xin
HTML thi hien trang auth/khong_du_quyen.html, GHI RO:
- dang dang nhap bang tai khoan nao
- VAI TRO HIEN TAI cua tai khoan do
- nut di tiep dung cho: chua_chon -> /chon-vai-tro; hoc_sinh ->
  /toi-la-giao-vien; chua_cau_hinh -> nhac chay SQL.
Cac ma loi khac giu nguyen hanh vi cu.

Trang nay chinh la cong cu tu chan doan: nhin mot cai la biet tai khoan
dang o vai tro nao va phai bam di dau.

## Mot loi tu gay ra trong luc sua, da bat duoc nho bai kiem tra

Lan sua dau tien dat nham doan "giao vien -> /gv" vao GET /chat thay vi
GET /chon-lop (hai ham co doan ma giong het nhau, replace trung cho dau
tien). Ket qua nguoc han y muon: giao vien bi day RA KHOI Chat AI. Bai
test test_giao_vien_vao_chat_KHONG_bi_hoi_chon_lop do ngay.

## Them 3 bai kiem tra (tong 25, deu xanh)

  - giao vien vao /chon-lop  -> 303 ve /gv
  - giao vien vao /chat      -> 200, KHONG co chu "Chon lop cua em"
  - hoc sinh vao /gv/thong-ke -> 403 va la TRANG HTML co huong dan,
    khong phai JSON

## Nguoi thuc hien

Mai Ha Lan (cung Claude)


===============================================================================

# Version 2.53 - 2026-09-15

## Trang "De da tao" chi tai duoc DE, khong co dap an va khong co .tex

Hai nguyen nhan doc lap, cong lai thanh mot trieu chung.

### Nguyen nhan 1 - giao dien GIAU nut khi chua co san dong trong file_de

de_da_tao.html va khu_lam_viec.html chi hien lien ket khi
de.files.get("loigiai") / .get("tex") co gia tri. De tao qua Chat AI di
theo role="student" -> assembler KHONG sinh san PDF loi giai
(pdf_loigiai_path = None) -> khong co dong "loigiai" -> nut bi giau.
Giao vien nhin vao tuong he thong khong ho tro.

Thuc ra GET /api/exam/tai-loigiai/{de_id} TU BIEN DICH loi giai tu file
.tex da luu neu chua co san (xem _xuat_loigiai, Version 2.40). Tuc la
chuc nang VAN CHAY, chi co cai nut la khong hien.

SUA: LUON hien ca 3 lien ket (PDF de / PDF loi giai / .tex). File nao
that su khong con thi endpoint bao loi ro rang (404/410) - van hon la
giau nut di khong noi gi.

### Nguyen nhan 2 - ban .tex luu cho giao vien la ban LOI GIAI

Trong exam_assembler_service.py nhanh role == "teacher":

    "tex_path": str(loigiai_tex_path),     # SAI

Ban de (dethi_tex_path) duoc tao ra roi VUT DI, chi giu ban loi giai.
Giao vien bam "tai .tex" tuong lay ma nguon DE, hoa ra ra ban da co san
loi giai - khong dung de in cho hoc sinh duoc.

SUA (ban dau lam phuc tap - xem ghi chu cuoi muc):
- Giu "tex_path" = ban LOI GIAI (nhu cu), CHI luu MOT tep .tex.
- GET /api/exam/tai-tex/{de_id} tra ve dung mot tep do.

GHI CHU - da lam thua roi rut lai: ban dau em sua thanh luu CA HAI ban
.tex (de + loi giai) va tai ve dang tep nen. Giao vien chi ra ngay la
thua: hai ban chi khac nhau dung mot tham so cua goi ex_test, doi
[loigiai] thanh [dethi] o dong \usepackage la an het loi giai - giao
vien nao dung LaTeX cung biet. Luu ban loi giai la du, vi tu do suy ra
ban de duoc, nguoc lai thi khong. Da bo phan zip va cot "tex_loigiai".

## Nguoi thuc hien

Mai Ha Lan (cung Claude)


===============================================================================

# Version 2.54 - 2026-09-15

## 1. Chon 4 ma de nhung chi ra 1 - SUA TAN GOC

Loi da ghi nhan tu Version 2.46 (muc "chua lam"), nay sua that.

NGUYEN NHAN: socau_ma_de duoc TRUYEN XUONG ham sinh cau
(call_generator(socau_yeu_cau=socau_ma_de)). Ham sinh tra ve mot chuoi
chua N khoi \begin{ex}, roi tat ca duoc noi vao CUNG MOT de. Ket qua la
mot de ma moi cau lap lai N lan - khong phai N de.

SUA: dao nguoc cach lam. Vong lap N MA DE nam o NGOAI; moi vong goi lai
toan bo ham sinh voi socau_yeu_cau=1 -> moi ma de co bo so lieu rieng.
Ket qua: N ma de that su, cung cau truc, cung don vi kien thuc, chi khac
so lieu - dung nhu giao vien can de in kiem tra.

- Ma de danh so 1001, 1002, 1003... (tinh_ma_de(lop, thu_tu)).
- used_variants rieng cho tung ma de: trong CUNG mot ma de khong lap lai
  bien the, nhung giua cac ma de thi duoc - cac ma de von phai tuong
  duong nhau ve dang toan.
- File dap an: ma de > 1 thi moi ban ghi them truong "ma_de". Van la mot
  danh sach phang nen cho nao dang doc file nay khong bi vo.

## 2. Cau truc de theo dung 4 PHAN cua Bo

Truoc day cac cau noi duoi nhau thanh mot mach, khong co tieu de phan.
Nay gom theo DANG CAU va xuat dung thu tu de cua Bo (QD 764/QD-BGDDT):

    PHAN I.   MC - Thi sinh tra loi tu cau 1 den cau {n}. Moi cau hoi
                   thi sinh chi chon mot phuong an.
    PHAN II.  TF - ... Trong moi y a), b), c), d) o moi cau, thi sinh
                   chon dung hoac sai.
    PHAN III. SA - Thi sinh tra loi tu cau 1 den cau {n}.
    PHAN IV.  TL - Thi sinh trinh bay tu luan tu bai 1 den bai {n}.

- \setcounter{ex}{0} truoc MOI phan -> moi phan danh so lai tu 1.
- So cau trong loi dan lay tu so cau THAT cua phan do, khong ghi cung.
- Phan nao khong co cau nao thi BO HAN va khong chiem so La Ma (khong bi
  nhay coc "PHAN I" roi "PHAN III").

## 3. Moi ma de mot khoi day du, tu sang trang

Moi ma de gio co: \tieude + o "Ho ten thi sinh / Ma de" + \chantrang +
than 4 phan + \hetde\label{made<ma>}, cac ma de cach nhau bang \newpage.
Moi ma de co NHAN RIENG nen \pageref dem dung so trang cua chinh no, va
\setcounter{page}{1} de moi de danh so trang lai tu 1 - giong het cach
lam trong bo de mau cua giao vien.

VIET LAI data/config/latex_template.tex: phan than tai lieu gio chi con
__NOI_DUNG__. Toan bo tieu de / o ho ten / chan trang / het de chuyen
sang Python (exam_assembler_service._khung_mot_ma_de), vi mot tep .tex
nay co the chua nhieu ma de, moi ma de can mot bo day du rieng.
build_latex_document() chi con thay bien o PHAN DAU tai lieu (goi
ex_test, nam hoc).

KHONG dung \input nhu bo de mau cua giao vien: tat ca noi dung nam trong
MOT tep duy nhat, dung yeu cau "chi xuat 1 file".

## 4. Kiem chung

tests/test_cau_truc_de.py (MOI, 8 bai): du 4 phan dung thu tu; moi phan
\setcounter{ex}{0}; so cau trong loi dan khop thuc te; phan rong bi bo
han khong nhay so La Ma; suy loai cau tu Generator ID; mot ma de du tieu
de/o ho ten/chan trang/het de; hoc sinh KHONG co o ho ten va ma de;
4 ma de -> 4 khoi rieng, 3 lan \newpage, noi dung khac nhau.

Tong 33 bai, deu xanh.

CHUA KIEM CHUNG DUOC O DAY: bien dich PDF that. May cua giao vien thieu
tabvar.sty, bclogo.sty... nen pdflatex khong chay het duoc; VPS co ban
TeX day du. Phai xem PDF that tren web sau khi deploy.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)


===============================================================================

# Version 2.55 - 2026-09-15

## Chat AI phan biet vai tro giao vien / hoc sinh

VAN DE: luong chat luon gui role="student" xuong
/api/exam/generate-pdf-auto (gan cung trong Code Node cua n8n), nen giao
vien dung Chat AI cung chi nhan DE TRAN: khong loi giai, khong o "Ho ten
thi sinh / Ma de".

SUA - dat quyet dinh o MAY CHU, khong sua n8n:

    role_that = payload.role
    if payload.user_id and profile_service.la_giao_vien(payload.user_id):
        role_that = "teacher"

May chu tu tra profiles.vai_tro theo user_id va EP role="teacher" neu
dung la giao vien, bat ke n8n gui gi. Dung nguyen tac docs/00: nghiep vu
thuoc ve Code, AI/n8n khong duoc quyet dinh. Sua trong n8n cung duoc
nhung ai lo tay doi prompt la hong, con cho nay thi chac chan.

Ket qua: giao vien chat mot cau la nhan DU de + loi giai, de co san o ho
ten va ma de. Hoc sinh giu nguyen nhu cu (chi de tran) - da co bai kiem
tra rieng cho ca hai chieu.

role THAT cung duoc luu vao de_da_sinh, nen nut "Lam de khac cung cau
truc" giu dung vai tro.

## Gui them vai_tro sang n8n

_goi_n8n() gui kem truong "vai_tro" de CHV_Fun xung ho cho dung ("em"
voi hoc sinh, "thay/co" voi giao vien) va hieu duoc yeu cau rieng cua
giao vien (vi du "cho 4 ma de"). Log chat cung ghi kem vai tro.

LUU Y: truong nay CHI de AI noi nang cho dung. Viec co xuat loi giai hay
khong KHONG phu thuoc no - da do may chu quyet dinh o tren.

VIEC CON LAI THUOC VE n8n (khong sua duoc tu code): muon giao vien go
"cho toi 4 ma de" trong chat ma ra 4 ma de thi prompt CHV_Fun phai doc
duoc so do va dat vao truong socau_ma_de. Hien chat luon ra 1 ma de;
muon nhieu ma de thi dung bieu mau /gv/ra-de.

## Them 2 bai kiem tra (tong 35, deu xanh)

  - giao vien chat -> may chu ep role=teacher du n8n gui "student"
  - hoc sinh chat  -> van la "student", KHONG duoc nhan loi giai

## Nguoi thuc hien

Mai Ha Lan (cung Claude)


===============================================================================

# Version 2.56 - 2026-09-15

## /gv/ra-de chan ca may chu, nhieu ma de thi khong ra de nao

TRIEU CHUNG: giao vien chon 4 ma de, bam Tao de, cho mai roi bang "De da
tao" van y nguyen - khong co dong moi nao. Chay thang ham sinh de tren
VPS thi RA DUNG 4 ma de, nen loi khong nam o bo sinh de.

NGUYEN NHAN: app/routers/teacher.py::ra_de_submit khai la "async def"
nhung goi THANG generate_exam_pdf_auto() - mot ham DONG BO va rat lau
(moi ma de mot lan bien dich LaTeX, khoang 30-60 giay). Goi dong bo
trong "async def" CHAN han event loop cua uvicorn:

  - Ca web dung hinh trong suot luc sinh de (nguoi khac khong vao duoc).
  - Voi nhieu ma de thi vuot thoi gian cho cua nginx -> ket noi bi cat
    truoc khi sinh xong -> khong luu duoc de nao.

Endpoint /api/exam/generate-pdf-auto (luong chat/n8n) KHONG dinh loi nay
vi no khai bang "def" - FastAPI tu day ham dong bo sang threadpool.
Chinh vi the chat van ra de binh thuong con /gv/ra-de thi khong.

SUA: goi qua run_in_threadpool(). Them log ro rang cho moi lan ra de
(lop / ki thi / chuong / so ma de) va canh bao rieng khi sinh de xong
nhung KHONG luu duoc de_da_sinh - truong hop do de cung khong hien
trong bang "De da tao", truoc day im lang hoan toan.

BAI HOC: trong FastAPI, ham xu ly viec NANG va DONG BO thi hoac khai
bang "def" (de FastAPI tu dua sang threadpool), hoac neu da tro thanh
"async def" thi phai boc qua run_in_threadpool. Khong duoc goi thang.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)


===============================================================================

# Version 2.57 - 2026-09-15

## /gv/ra-de: de sinh xong nhung KHONG BAO GIO luu duoc

Log tren VPS chi dung thu pham:

    LOI LUU DE_DA_SINH: invalid input syntax for type uuid:
    "gv-1e07cdec-2185-4483-879e-1dfca2d3430c"  (code 22P02)

NGUYEN NHAN: khi lam khu lam viec giao vien (Version 2.46) da dat

    conversation_id = f"gv-{uuid.uuid4()}"

de phan biet de do giao vien tao voi de tu luong chat. Nhung cot
conversation_id trong bang de_da_sinh co kieu UUID - them tien to "gv-"
vao la chuoi khong con la UUID hop le, Postgres tu choi ca 2 lan ghi
(lan 2 bo blueprint cung the). de_id tra ve None -> khong luu file nao,
bang "De da tao" khong bao gio co dong moi.

Loi nay dinh tu 16:13 ngay 15/09 - tuc la MOI lan bam "Tao de" o
/gv/ra-de tu luc co trang do den gio deu that bai. Giao vien tuong la
"khong co gi thay doi", thuc ra de sinh ra dung het roi bi vut di.

SUA: bo tien to, dung str(uuid.uuid4()). Khong can tien to that: cot
role da ghi "teacher" de biet de do giao vien tao.

## Sinh de xong ma luu hong thi PHAI bao ra man hinh

Truoc day chi ghi log roi van chuyen sang bang "De da tao" - bang trong
tron, khong mot chu nao giai thich. Chinh cho nay lam mat ca buoi do
tim. Nay chuyen ve /gv/ra-de kem thong bao ro rang va chi luon cau lenh
xem log.

Cac thong bao loi khac cung duoc quote() cho dung: truoc day noi thang
chuoi loi vao URL nen tieng Viet co dau bi vo.

## Them bai kiem tra

tests/test_cau_truc_de.py: gui POST /gv/ra-de that (monkeypatch cac ham
cham), roi PARSE conversation_id bang uuid.UUID() - co tien to la hong
ngay. Kiem them role="teacher" va blueprint.socau_ma_de dung bang so
nguoi dung nhap.

Tong 36 bai, deu xanh.

## Bai hoc

Ghi log "khong luu duoc" la dung, nhung CHUA DU: phai bao ra man hinh.
Nguoi dung khong doc log may chu, va im lang thi ho se bao "khong co gi
thay doi" - dung nhu da xay ra.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.58 - 2026-09-16

## GIA SU AI - MUC A

Hoc sinh nop bai xong, o moi cau trong trang ket qua co them nut
"Hoi thay/co AI ve cau nay". Bam vao la mo mot khung hoi dap ngay tai
cho, giang lai DUNG cau do.

Rang buoc goc cua co Lan: "khong ra ngoai bat ki cai nao. Dap an thi
phai lay ngay dap an Python toi da chuan bi theo de. Khong duoc de AI tu
tinh toan." Toan bo thiet ke phuc vu cau nay.

## Ba lop khoa

1. CAU LENH (gia_su_service.LENH_HE_THONG): de bai, dap an dung va loi
   giai chuan duoc nhet SAN vao lenh. Mo hinh chi duoc dien dat lai, cam
   tinh toan, cam ra so khac loi giai mau, cam noi sang cau khac. Co san
   mot cau tu choi de mo hinh dung lai khi bi hoi ra ngoai.
2. HIEN THI: API luon tra ve dap_an_python + loi_giai_python nguyen van,
   giao dien ve chung NGAY CANH cau tra loi cua AI. Lech la thay ngay.
3. NHAT KI: bang gia_su_hoi_dap luu ca cau tra loi cua AI lan dap an
   Python da dua vao lenh. Co doc lai o /gv/gia-su, doi chieu 2 cot.

Quy tac bao trum: KHONG CO LOI GIAI CHUAN THI KHONG GOI MO HINH. Thieu
du lieu -> bao loi va dung, vi luc do AI bat buoc phai tu nghi ra.

## Han muc luot

20 luot/em/ngay (GIA_SU_LUOT_MOI_NGAY trong .env). Ngay chot theo gio
Viet Nam, khong theo UTC - theo UTC thi 7h sang da bi tinh sang ngay hom
sau, hoc sinh mat luot giua buoi hoc. Chi tru luot KHI DA CO cau tra
loi: mat mang, n8n hong, het du lieu deu khong tru. Co nang rieng cho
tung em o /gv/gia-su (chi co hieu luc trong ngay).

## Chay duoc ngay ca khi chua bat AI

N8N_WEBHOOK_GIA_SU de trong -> nut chay o "che do khong AI": bam vao la
hien loi giai chuan cua co. Khong bao gio vo trang hoc sinh. Nho vay
deploy ban nay truoc, tao workflow n8n sau cung duoc.

## Tep

Moi: sql/24_gia_su.sql, app/services/gia_su_service.py,
app/routers/gia_su.py, app/templates/teacher/gia_su.html,
tests/test_gia_su.py, docs/23_GIA_SU_AI.md
Sua: app/core/config.py, app/main.py, app/routers/teacher.py,
app/templates/teacher/_base_gv.html, app/templates/chat/lam_bai.html

## Bai kiem tra

tests/test_gia_su.py - 27 bai, soi dung 3 lop khoa:
- cau lenh co du de bai/dap an/loi giai va du cac cau cam
- thieu ngu canh / het luot / cau hoi rong -> KHONG goi mo hinh (kiem
  bang cach dem so lan _goi_mo_hinh duoc goi, phai bang 0)
- ket qua luon kem dap_an_python + loi_giai_python
- mo hinh loi thi khong tru luot
- user_id lay tu cookie, gui them user_id trong body bi bo qua

Tong 58 bai (36 cu + 22 moi o tang nghiep vu + 5 o tang API), deu xanh.
(tests/test_supabase.py can mang that nen khong tinh o day.)

## Con lai

Muc B (chi dung cho trong tai lieu li thuyet .tex khi hoc sinh van chua
hieu) CHUA LAM - dang cho mot tep .tex mau de xem cau truc. Huong da
chot: tra theo ID truoc (moi cau da co san L10_C1_B2...), vecto tinh sau.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.59 - 2026-09-16

## Ghi lai TUNG NODE cua workflow n8n vao doc 06

Co Lan nhac: da co yeu cau tu truoc la moi lan dong vao n8n phai ghi vao
so tay ki thuat, ghi lai tung node de sau con hieu n8n dang lam gi. Ban
v2.58 chi ghi vao docs/23 cach tao webhook gia su, khong cap nhat
docs/06_N8N_WORKFLOW.md - thieu sot.

Nay doc 06 co them muc "Cap nhat 2026-09-16" ghi day du:

- Toan canh: MOT workflow NganHangDe, BON webhook doc lap
  (/chat, /doc-phieu-tra-loi, /cham-tu-luan, /gia-su). Chi /chat co
  CHV_Fun + Switch; ba cai con lai di thang.
- Bang tung node cho ca 4 nhanh: ten node, loai node, vao gi ra gi,
  va VI SAO no ton tai. Gom ca cac node truoc day chua duoc ghi:
  Sua_Lop_Bang_Regex, Can_Xac_Nhan_Cau_Truc, Tra_Loi_Xac_Nhan.
- Payload vao/ra cua tung webhook, doc chac tu ma nguon Python.
- Bon quy tac rut ra: viec nao Python xac dinh duoc thi dung de AI
  doan; AI nhan san dap an chuan, khong tu tinh; webhook nao viec da
  ro thi di thang, dung nhet vao Switch; toan bo cau lenh dung o
  Python, n8n chi goi mo hinh.
- Bang viec ton dong o n8n (4 rule chet trong Switch, Ghep_Tham_So mat
  dau tieng Viet, CHV_Fun chua hieu "4 ma de", cac cho con danh dau (?)).

## Phan biet nguon

Phan giao tiep (URL, payload) doc CHAC tu ma nguon Python. Phan cau hinh
ben trong tung node doc tu so do canvas - cho nao chua chac danh dau (?)
de sau mo node xac nhan, khong ghi bua thanh su that.

## Quy tac tu nay

Ghi ngay luc dong vao n8n, khong de don. So do n8n nhin thi dep nhung 3
thang sau mo ra khong ai nho node Sua_Lop_Bang_Regex sua cai gi.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.60 - 2026-09-17

## CHV_Fun tu choi giai bai thi phai CHI DUONG sang gia su

Hoc sinh go "giai cho toi bai 3" trong Chat AI. CHV_Fun tra loi "minh
khong co chuc nang giai dau nha" roi dung.

Tu choi la DUNG: bai le ngoai web khong co dap an Python nao de bam,
giang la phai tu tinh, ma mo hinh tinh so hoc rat hay sai. Nhung tu choi
xong thi BO EM AY GIUA DUONG - he thong gio DA CO gia su AI (v2.58)
giang lai tung buoc, chi la em ay khong biet loi vao.

## Da sua

data/prompts/CHV_Fun.md them muc "Cach tu choi": message cua
reject_math_solution phai co du 3 y - tu choi (GIU GIONG VUI, co Lan co
y lam vui), noi ro minh giang duoc voi cau trong de vua lam, chi dung 3
buoc tao de -> nop bai -> bam nut "Hoi thay/co AI ve cau nay".

Sua kem o giao dien (khong phu thuoc AI, luon chay):
- chat.html loi chao mo dau: them dong "Chua hieu bai? Lam xong de roi
  bam Hoi thay/co AI ve cau nay".
- chat.html addAIMessageLoi(): moi tin nhan loi gio chi CA HAI duong -
  nut "Tao de nhanh" va cach hoi bai.
- chat.py: thong bao khi n8n tra JSON hong cung chi duong tuong tu.

## Phat hien them: prompt trong repo LECH voi n8n

data/prompts/*.md la BAN GHI, khong phai ban dang chay. CHV_Fun.md trong
repo (62 dong) NGAN HON ban chay that - ban that co them phan giong dieu,
cach xung ho (nhin cau tra loi tren web la thay). Da ghi canh bao vao
dau tep va vao docs/18 + bang ton dong docs/06.

## Con lai

PHAI DAN prompt moi sang node CHV_Fun tren n8n thi moi co tac dung. Ban
sua o giao dien thi chay ngay sau khi deploy.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.61 - 2026-09-17

## Nut "Hoi lai de cu" trong Chat AI + sua prompt CHV_Fun

Co Lan chi ra dung goc van de: hoc sinh vua tao de xong thi trong dau da
co ngu canh roi, go "giai bai 3" la du voi cac em. Bat mo hinh doan "bai
3 cua de nao" la SAI TU GOC - no khong co cach nao biet. Bam nut thi may
chu BIET CHAC de_id va so_thu_tu, khong phai doan, khong ton mot luot goi
mo hinh nao de phan loai. Dung nguyen tac "Uu tien Code hon AI".

## Giao dien

Hai nut co dinh duoi o nhap chat: [Tao de moi] [Hoi lai de cu].
Bam "Hoi lai de cu" -> hien de gan nhat trong hoi thoai, chia PHAN I/II/
III/IV, moi phan mot hang nut so cau. Bam so cau -> giang lai ngay trong
khung chat, KEM loi giai chuan do Python sinh (lop khoa 2 giu nguyen).

## PHAI NOP BAI ROI MOI HOI DUOC

Cau chua nop bai thi nut MO, khong bam duoc. Ly do co Lan chot: giang lai
luon kem dap an chuan, cho hoi tu do thi hoc sinh bam luot ca de de lay
loi giai ma khong chiu nghi.

Chan o HAI TANG, khong chi lam mo nut:
- giao dien: veBangHoiDeCu() dat disabled khi hoi_duoc = false
- may chu: gia_su_service.hoi() goi _cac_cau_da_lam(), chua lam thi
  GiaSuError va KHONG goi mo hinh, KHONG tru luot

Chan o giao dien thoi la vo nghia: ai cung goi thang API duoc.

Cau da lam nhung khong co loi giai mau (vd cau tu luan) cung mo.

## Prompt CHV_Fun - 4 cho sua

Co Lan gui nguyen ban dang chay tren n8n. Da kiem tra va tim ra LOI THAT:

1. THU TU XET (loi that): chu "bai" nam trong tu khoa Rule 1 (tao de),
   nhung "giai cho toi BAI 3" cung chua chu do. Prompt khong noi rule nao
   xet truoc -> mo hinh tu quyet moi lan mot kieu, co lan tra JSON hong ->
   roi vao fallback. Day chinh la hien tuong "bai cho toi bai 3" co Lan
   thay. Nay them muc THU TU XET tuong minh: Rule 4 > 6 > 7 > 5 > 2 > 3 > 1.
2. XUNG HO THEO VAI TRO: chat.py gui vai_tro tu v2.55 nhung prompt khong
   dung -> giao vien vao chat van bi goi la "ban".
3. Quy tac ki thuat cho tra_loi: xuong dong that lam vo JSON -> phai \n.
4. Rule 5 + Rule 6 chi duong sang gia su AI (ca 2 duong vao).

data/prompts/CHV_Fun.md nay la BAN CHINH THUC, khong con lech voi n8n.

## Viec co Lan phai lam tren n8n

- Dan prompt moi vao node CHV_Fun.
- Sua o Prompt (User Message) cua node CHV_Fun thanh 2 dong:
  "Vai tro nguoi hoi: {{ $json.body.vai_tro }}" + "Tin nhan: {{ $json.body.message }}"
  Khong sua thi muc "Xung ho theo vai tro" vo tac dung.

## Tep

Moi: (khong)
Sua: app/services/gia_su_service.py (liet_ke_cau_de_gan_nhat, TEN_PHAN,
_cac_cau_da_lam, chan trong hoi()), app/routers/gia_su.py
(GET /api/giasu/de-gan-nhat), app/templates/chat/chat.html (2 nut, bang
chon cau, renderLatexText), data/prompts/CHV_Fun.md (viet lai toan bo),
docs/05, docs/06, docs/23

## Hai loi tu bat duoc luc viet giao dien

- chat.html KHONG co ham renderLatexText (lam_bai.html moi co) - loi giai
  chuan co \textbf{} se hien ra chu tho neu khong them.
- addAIMessage() KHONG tra ve element nen khong the .remove() de go tin
  nhan "dang cho" - phai dung addTyping()/removeTyping() co san.

## Bai kiem tra

tests/test_gia_su.py len 36 bai (them 9):
- chua nop bai -> khong hoi duoc, KHONG goi mo hinh, KHONG tru luot
- da nop cau khac nhung chua nop cau nay -> van bi chan
- liet ke chia dung 4 phan, dung thu tu, bo phan rong
- cau chua lam -> hoi_duoc = false
- cau da lam nhung khong co loi giai -> hoi_duoc = false
- GET /api/giasu/de-gan-nhat can dang nhap

Tong 72 bai, deu xanh.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.62 - 2026-09-18

## Go hoi bai trong chat -> mo bang chon cau, khong goi n8n

Hoc sinh vua NOP BAI xong (ket qua cham con hien ngay phia tren trong
cung hoi thoai), go "toi khong hieu bai 1". He thong tra loi: hay TAO DE,
lam xong nop bai, roi bam nut hoi. Trong khi em ay vua lam xong.

Loi cua TA chu khong phai cua prompt: CHV_Fun khong co cach nao biet hoi
thoai nay da co de - no chi doc moi cau chu. May chu thi biet chac:
conversation_id -> de gan nhat -> da nop bai chua.

## Chan ngay o chat.py TRUOC khi goi n8n

Hai dieu kien, phai du ca hai:
1. gia_su_service.la_y_dinh_hoi_bai(message) - bieu thuc chinh quy
2. gia_su_service.co_de_da_nop_bai(user_id, conversation_id)

Du ca hai -> tra {"type": "mo_bang_gia_su"}, KHONG goi n8n (tiet kiem
tron mot luot goi mo hinh). Frontend mo bang PHAN I/II/III/IV de hoc sinh
bam dung cau.

## CO Y KHONG DOAN SO CAU

Co Lan chot. "Bai 1" co the la cau 1 cua de, cung co the la bai 1 trong
sach. Doan sai thi GIANG NHAM CAU - te hon nhieu so voi bat hoc sinh bam
them mot nut. Nhan ra y dinh thi mo bang, de chinh em ay chi dung cau.

## Khong duoc chan nham

la_y_dinh_hoi_bai loai san "huong dan SU DUNG", "cach TAO DE", "TINH
NANG" - nhung cau do thuoc Rule 5 (help) cua CHV_Fun.
co_de_da_nop_bai NUOT MOI LOI: Supabase hong thi tra False de di duong
cu, khong bao gio chan nham vi mot loi doc du lieu.
Hoi thoai chua co de nao -> van de CHV_Fun tu choi nhu cu, luc do dung.

## Bai kiem tra

tests/test_gia_su.py len 60 bai (them 24):
- 9 cau PHAI nhan ra (gom 2 cau that cua hoc sinh trong anh co Lan gui)
- 8 cau KHONG duoc nhan nham (help, tao de, xin loi giai...)
- co_de_da_nop_bai: chua co de / co de chua nop / da nop / Supabase hong
- POST /chat: mo bang va KHONG goi n8n (dem so lan _goi_n8n, phai = 0)
- POST /chat: hoi thoai chua co de -> VAN goi n8n
- POST /chat: "tao de lop 10 chuong 1" -> VAN goi n8n (khong chan nham)

Tong 96 bai, deu xanh.

## Van con: loi tu choi lap nguyen van 2 lan

Prompt yeu cau "moi lan doi cach dien dat" nhung mo hinh mien phi bam
khuon mau. Chua sua, khong gap - va sau ban nay thi truong hop do it xay
ra han vi da chan truoc khi toi CHV_Fun.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.64 - 2026-09-19

## Bang anh xa bai <-> tep ly thuyet (chuan bi cho gia su muc B)

Co Lan da dua 87 tep .tex ly thuyet vao data/ly_thuyet/ (3,1 MB, khong
co .git long nhau, khong tep nang). Cau truc ben trong RAT nhat quan:
\section{TEN BAI} -> \subsection{LY THUYET CAN NHO} -> \subsubsection.

## Vi sao phai viet tay bang anh xa

Khop tu dong theo ten bai chi duoc 11/28 tep lop 10. KHONG phai tep dat
sai - ma cach chia bai cua tai lieu khac cach chia cua chuong trinh, va
quan he la NHIEU-NHIEU:
- L10_C1_B2 "Tap hop va cac phep toan tren tap hop" = 0D1-CD2 + 0D1-CD3
- L10_C4_B8 "Cac phep toan tren vecto"  = 0H4-B2 + 0H4-B3 + 0H4-B5
- L10_C7_B18 "Duong thang trong mp toa do" = 0H7-B1 + 0H7-B2
Vai cho chi khac chu: "NHI THUC NIU-TON" / "Nhi thuc Newton".

-> data/ly_thuyet/anh_xa.json, viet mot lan, canh bang bai kiem tra.

## PHAT HIEN QUAN TRONG: curriculum lop 11 va 12 con RONG

data/curriculum/toan11/ va toan12/ khong co tep nao. Toan he thong moi
co 23 bai LOP 10.

  Khoi 10: 28 tep ly thuyet - 23 bai curriculum -> anh xa DU CA 23 BAI
  Khoi 11: 33 tep ly thuyet - 0 bai            -> chua gan vao dau duoc
  Khoi 12: 26 tep ly thuyet - 0 bai            -> chua gan vao dau duoc

59/87 tep chua dung duoc, KHONG phai vi tep sai ma vi chua co cau hoi
nao de gan. Lam ngan hang 11/12 xong thi bo sung vao anh_xa.json la chay.

## Cat phan nao cua tep - DA DO, khong doan

Do that tren 23 bai lop 10:
  Ca tep, trung binh            : 34.079 ki tu (~8.500 token)
  CHI muc ly thuyet, trung binh :  4.534 ki tu (~1.130 token)
  Chi ly thuyet, dai nhat       : 14.576 (L10_C4_B8, gop 3 tep)
  Chi ly thuyet, ngan nhat      :    914 (L10_C2_B4)

-> Nap ca tep la KHONG DUOC voi tai khoan mo hinh mien phi. Cat lay dung
muc ly thuyet thi duoc, va chi nap khi hoc sinh bam "Em van chua hieu".
Muc A giu nguyen nhe nhu cu.

## Bai kiem tra

tests/test_anh_xa_ly_thuyet.py - 7 bai, canh dung nhung cho de hong am
tham (doi ten tep, go nham ma bai, them bai moi vao curriculum ma quen
bo sung ly thuyet). Khong can mang, khong can chay web.

Tong 103 bai, deu xanh.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.65 - 2026-09-24

## Loc lenh LaTeX rieng cua ex_test truoc khi dua ra web

Co Lan gap: khoi "LOI GIAI CHUAN CUA THAY/CO" in ra dong chu vang
    Unknown environment 'itemchoice'
ngay giua man hinh hoc sinh.

Nguyen nhan: loi giai do Python sinh la LaTeX danh cho goi ex_test (de
bien dich PDF). MathJax tren web khong biet cac moi truong rieng cua goi
do nen in thang loi ra. Dua nguyen van sang mo hinh cung khong hay: no
tuong \begin{itemchoice} la mot phan cua de bai.

## Sua o NGUON, khong sua o giao dien

gia_su_service._lam_sach_latex(): giu DANH SACH TRANG cac moi truong
MathJax that su hieu (align, cases, array, pmatrix, equation...); moi
thu khac thi BO CAP \begin{}/\end{} nhung GIU NGUYEN RUOT. Bo han cac
lenh chi co nghia khi bien dich PDF: \loigiai \choice \choiceTFt \True
\shortans \immini \hetde \tieude \chantrang.

Sua o Python (mot cho) thay vi o renderLatexText (hai cho: chat.html va
lam_bai.html) - va nho vay CAU LENH gui sang mo hinh cung sach theo.

## Bai kiem tra

Them 11 bai: bo dung cac lenh ex_test, GIU nguyen 7 moi truong MathJax
hieu, ruot khong duoc mat, cong thuc thuong khong bi dung den, va mot
bai di duong day du (dapan_json -> lay_ngu_canh_cau -> phai sach).

Tong 114 bai, deu xanh.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.66 - 2026-09-24

## Nut "Kiem tra ket noi n8n" - tra loi mot loi KHONG NHIN THAY DUOC

Co Lan mat nhieu ngay vi node CHV_GiaSu khong nap lenh_he_thong: mo hinh
khong co de bai nen TU BIA ngu canh (tam li hoc hanh vi, phan doan thi
truong, phan phoi ngan sach cho cac tinh). Nhin tu ngoai chi thay "AI tra
loi lung tung", muon biet hong o dau phai mo Executions cua n8n doc JSON.

/gv/gia-su nay co nut "Kiem tra ket noi n8n": gui sang n8n mot cau lenh
chua MA NGAU NHIEN 6 ki tu, bao mo hinh doc lai ma do.
  Ma quay ve     -> lenh_he_thong CO toi mo hinh
  Khong quay ve  -> KHONG toi -> chi thang ra o System Message phai sua

Ma phai NGAU NHIEN moi lan: ma co dinh thi mo hinh co the nho tu luot
truoc va tra dung du lenh khong toi (co bai kiem tra canh diem nay).

Bon ket luan: ok | khong_nap_lenh | khong_goi_duoc | chua_cau_hinh, moi
cai kem mot cau tieng Viet noi ro sua o dau.

Phep thu KHONG tru luot cua hoc sinh nao va KHONG ghi vao nhat ki.

## Sua \itemch -> xuong dong

Cau Dung/Sai dung \itemch danh dau tung y a) b) c) d). Ban v2.65 chua loc
lenh nay nen no hien ra chu tho giua man hinh. Xoa han thi 4 y dinh lien
thanh mot doan dai kho doc -> doi thanh XUONG DONG: vua sach vua de doc.

## Bai kiem tra

Them 7 bai: itemch thanh xuong dong va giu nguyen cong thuc; 4 ket luan
cua tu_kiem_tra (gom dung cau tra loi that co Lan gap lam du lieu thu);
khong tru luot; ma khac nhau moi lan.

Tong 127 bai, deu xanh.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.67 - 2026-09-24

## Khoi "Loi giai chuan" nay co ca DE BAI

Co Lan: "gio nhin giai ma ko the nho de". Dung - khoi do ban dau chi co
dap an va loi giai, hoc sinh doc ma khong biet dang giai cai gi, nhat la
khi hoi lai mot de da lam tu luc nao.

API tra them de_bai_python. Giao dien ve theo dung thu tu trong tep .tex
cua co:
    DE BAI   <- than cau + cac phuong an A/B/C/D (hoac 4 y a,b,c,d)
    DAP AN
    LOI GIAI
De bai dat trong khung nen trang rieng o tren cung, tach khoi loi giai.

Du lieu DA CO SAN tu dau: _mo_ta_de_bai() van dung no de dua vao cau lenh
cho mo hinh, chi la chua tra ra cho giao dien. Khong phai doc them gi.

## renderXuongDong() - dung nham voi renderLatexText()

Loi giai chuan co xuong dong THAT (\n): de bai nhieu dong, va 4 y Dung/Sai
sau khi \itemch doi thanh xuong dong. renderLatexText() chi doi \\ cua
LaTeX thanh <br>, KHONG doi \n - dung no thi tat ca dinh lien mot doan.
renderXuongDong() boc ngoai va lam not viec do. Sua o ca 2 trang.

## Bai kiem tra

Them 4 bai: hoi() tra ve de bai kem phuong an; che do khong AI cung co de
bai; duong du phong (het luot/AI hong) VAN co de bai; cau Dung/Sai liet ke
du 4 y a) b) c) d).

Tong 131 bai, deu xanh.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.68 - 2026-09-25

## Duong di quay lai khu giao vien + hien email dang dang nhap

Co Lan dang nhap tai khoan giao vien, vao thang Chat AI roi MAC KET:
thanh ben khong co muc nao dan sang /gv. Tu /gv thi co muc "Chat AI" de
di sang, nhung chieu nguoc lai khong co gi - muon quay lai phai tu biet
ma go dia chi.

Co Lan: "chi la khong co duong dan quay lai khu quan ly cua gv".

## Da sua

- Thanh ben Chat AI them muc "Khu giao vien" -> /gv, dat tren Dang xuat.
- LOI PHAT HIEN KEM: muc "Thong ke nang luc (GV)" truoc day hien cho CA
  HOC SINH - bam vao la bi chan 403. Vua kho hieu vua lo ra co khu rieng.
  Nay ca 2 muc deu boc trong {% if la_giao_vien %}.
  la_giao_vien da co san trong context cua /chat tu v2.55.
- _base_gv.html hien EMAIL canh nut Dang xuat: profiles co 2 tai khoan
  trung ten "Lan Mai" cung lop C9 (mot giao_vien, mot hoc_sinh), nhin ten
  khong biet dang la ai - ma do chinh la cau hoi dau tien khi bi chan.

## _ngu_canh_chung(user)

Gom thu phai co o MOI trang /gv, moi route trai vao context cua minh.
test_moi_trang_gv_deu_truyen_email DOC CHINH MA NGUON va bat loi neu co
trang nao quen - de lan sau them trang moi khong sot.

## Bai kiem tra

Them 4 bai: giao vien thay loi quay lai; hoc sinh KHONG thay muc nao cua
giao vien; thanh GV hien email; moi trang /gv deu truyen email.

Tong 135 bai, deu xanh.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.69 - 2026-09-26

## Cap nhat SKKN theo he thong da thay doi (13/09 -> 26/09)

Ban SKKN viet ngay 13/09, tu do den nay he thong da di rat xa (v2.45 ->
v2.68). Cap nhat lai cho khop.

## Diem moi thu 6 (02_mo_dau)

"Tro giang tri tue nhan tao bi khoa vao loi giai cua giao vien" - day la
dong gop co gia tri chia se nhat, vi no tra loi cau hoi ma nhieu thay co
e ngai: lam sao chac chan may khong day sai cho hoc sinh.

## Hai giai phap moi (05_giai_phap)

Giai phap 7 - Khu lam viec rieng cho giao vien: ra de nhieu ma theo cau
truc 4 phan cua Bo, tai ma nguon .tex, quan li lop, thong ke. Nhan manh
bai hoc "an nut tren giao dien khong phai la phan quyen".

Giai phap 8 - Tro giang bi khoa vao loi giai: van de dat ra (mo hinh tinh
so hoc hay sai va sai tu tin), loi the cua he thong (dap an da co san tu
truoc), BA LOP KHOA (Bang 8 moi), quy tac bao trum "khong co loi giai
chuan thi khong goi may", dieu kien phai nop bai roi moi duoc hoi, han
muc luot.

## Bang 6 - them 6 lan cai tien (15-20)

Lo hong phan quyen /gv/*; khoa co so du lieu dung chung; chon 4 ma de chi
ra 1; de giao vien khong luu duoc suot 8 tieng ma khong ai biet; tro giang
tra loi lac de vi o nap cau lenh bo trong; hoc sinh vua nop bai go "khong
hieu bai 1" lai bi bao di tao de.

Doan ket luan sau bang viet lai: tu 2 nhom loi thanh 3 nhom, them nhom
"nham viec an di voi viec chan lai". Nhan manh bai hoc ve loi HONG AM
THAM - loai ton thoi gian nhat.

## 08_huong_phat_trien - viet lai

Bo muc "Khu lam viec rieng cho giao vien" va "Hoan thien tai khoan giao
vien" (DA XONG, chuyen sang Giai phap 7). Them muc "Tro giang muc B" kem
so lieu that da do (87 tep li thuyet, bang anh xa nhieu-nhieu, ca tep
34 nghin ki tu vs rieng li thuyet 4,5 nghin).

## 06_huong_dan - them buoc moi

Hoc sinh: Buoc 8 hoi lai thay/co AI (3 dieu can biet, trong do co "neu 2
phan noi khac nhau thi TIN KHUNG XANH").
Giao vien: Buoc 7 doc nhat ki tro giang + nut Kiem tra ket noi n8n.
Bang 7 them 4 dong loi thuong gap moi.

## Anh

Them 4 anh: 20-khu-lam-viec-giao-vien, 21-gia-su-ai, 22-nhat-ki-gia-su,
23-nut-hoi-lai-de-cu. Ban dau danh so 16-19 bi TRUNG voi anh da co, da
doi lai. Tong 19 anh can chup.

## Bien dich thu

latexmk -xelatex chay duoc, ra 52 trang. Loi duy nhat la thieu font Times
New Roman - do may ao Linux khong co font do, may Mac cua co Lan co san.
Da them skkn/skkn.pdf vao .gitignore (co tu bien dich tren may).

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.70 - 2026-09-27

## SKKN: thiet ke thuc nghiem su pham, tinh cap thiet, phieu khao sat

Co Lan se khao sat diem 2 lop truoc/sau khi dung web:
  Lop doi chung  : 10C9 nam hoc 2025-2026
  Lop thuc nghiem: 10C9 nam hoc 2026-2027
Ly do: khoi 10 co chi day 2 lop la chuyen Toan va chuyen Dia, khong the
lay lop nay lam doi chung cho lop kia (khac han ve dinh huong va nang
luc), nen phai so cung mot lop chuyen Dia o hai nam hoc lien ke.

## DIEM YEU PHAI VA - da noi thang trong bai viet

Day la DOI CHUNG LICH SU: hai nhom hoc sinh khac nhau, khong cung thoi
diem. Hoi dong se hoi "lam sao biet chenh lech la do web chu khong phai
do lua nay gioi hon". Ba cach khac phuc, viet ro trong muc moi:
1. Chung minh 2 lua tuong duong dau vao bang DIEM THI VAO 10 MON TOAN
   (de chung toan tinh, cham tap trung, khong phu thuoc co Lan).
2. So dau ra SAU KHI DA KHU anh huong dau vao (ANCOVA).
3. Chay song song thiet ke thu hai: TRUOC-SAU trong chinh lop thuc
   nghiem - khong dinh van de khac lua.

VIEC GAP da bao co Lan: lay diem thi vao 10 cua lua 2025-2026 ngay khi
con tra duoc trong ho so cu.

## Da viet

07_hieu_qua: muc "Thiet ke thuc nghiem su pham" - 2 nhom so sanh, ly do
chon 2 lop khac nam (noi thang rang buoc thuc te), diem yeu + 3 cach
khac phuc, Bang 12 cac phep kiem dinh, Bang 13 ket qua xu li thong ke
(bang trong de co dien).

Phep kiem dinh: Shapiro-Wilk (n<50), t-test doc lap, Mann-Whitney U,
t-test ghep cap, ANCOVA, Cohen's d, Cronbach's alpha. Nhac co Lan BAO CA
p LAN d: voi si so ~30, p co the khong dat 0,05 du chenh lech co y nghia
thuc tien.

02_mo_dau: muc "Tinh cap thiet" (3 ly do) + "Tinh kha thi". Ly do cap
thiet nhat: tri tue nhan tao DA VAO LOP HOC ROI du nha truong co chuan bi
hay khong - van de khong phai "co nen dung hay khong" ma "dung loai co
kiem soat hay de cac em tu dung loai khong kiem soat".

04_thuc_trang: Bang 3 them 4 tieu chi (nhieu ma cung don vi kien thuc,
lay duoc ma nguon .tex, giang lai cau lam sai, LOI GIANG BI KHOA VAO DAP
AN DA KIEM CHUNG) + doan binh luan 3 khac biet ro nhat.

skkn/phieu_khao_sat.tex: tep DOC LAP, 3 trang (2 trang phat cho HS + 1
trang huong dan cho GV). Likert 5 muc, 4 nhom (thai do, tu tin, thoi quen
tu luyen, cam nhan ve he thong) + 4 cau tra loi ngan. Dung 2 lan: dau nam
va cuoi dot.

## Danh lai SO BANG

Bang "Ba lop khoa" (v2.69) chen giua Bang 4 va 5 nhung danh nham la 8 ->
danh lai toan bo: nay lien mach 1-14, tham chieu trong van da khop.

## Bien dich thu

Ca 2 tep sach loi (thu voi font thay the TeX Gyre Termes vi may ao khong
co Times New Roman): skkn 66 trang, phieu_khao_sat 3 trang.

## Loi cua Claude trong luc lam

Xoa nham phieu_khao_sat.tex bang ky tu dai dien "phieu_khao_sat.*" khi
don tep tam. Da viet lai ngay va bien dich kiem chung. Bai hoc: khong
dung dai dien de xoa khi trong thu muc co ca tep nguon lan tep tam.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.71 - 2026-09-27

## SKKN: cat ngan, dan link + QR thay cho in day du

Co Lan yeu cau: bo diem thi vao 10; SKKN ngan gon, tam 50 trang; tap trung vao
phan cot loi la tao web; code Python / json / diff chi neu vai cai co ban roi
dan link + QR len GitHub cho giam khao tu vao coi.

## Ket qua do (tat ghi chu do, la ban se in nop)

  Truoc      : 66 trang
  Sau        : 55 trang  (14pt, gian dong 1,5 - dung quy dinh)
  Neu 13pt   : 35 trang

LUU Y QUAN TRONG: 22/23 cho chen anh hien con la O DO (chua chup). Khi dan anh
that vao, tai lieu se DAI THEM khoang 2,5-3 trang -> ban 14pt se ra ~58 trang.
Muon ve dung ~50 thi phai giam so anh xuong khoang 12 cho.

## Da cat gi

Qua trinh cai tien: 20 dong -> 7 dong tieu bieu, dan QR sang docs/16_CHANGELOG.md
Loi thuong gap    : 14 dong -> 6 dong, dan QR sang docs/
Huong phat trien  : 6 muc con -> 6 doan van ngan gon
Don yeu cau 5.1-5.2: gon lai (than bai da trinh bay day du)
Co so li luan     : gon can cu phap li, bo muc (e) trung voi Mo dau
Thuc trang        : gon ba doan phan tich nhom 1/2/3
Vai tro tro li AI : 3 doan -> 2 doan
Muc tieu cu the   : bo 4 tieu de nhom rieng, gop thanh 1 danh sach 7 muc

## KHONG cat (dung y co Lan)

Huong dan su dung giu day du - co Lan noi "noi dung van phai neu ro, y dinh cua
toi phai co du (doi voi ban hoan chinh)".
Giai phap 1-8 giu nguyen - day la phan cot loi tao web.

## Ma QR

Them goi qrcode. Lenh moi \linkqr{duong-dan}{mo ta}: o co ma QR ben trai,
duong dan ben phai. QR do LaTeX sinh ra TU CHINH duong dan in ben canh nen ma
va duong dan khong the lech nhau - khong con phai dan anh QR thu cong.

5 cho co QR: dia chi web (muc Huong dan), ma nguon + so tay (Giai phap 9),
nhat ki cai tien (Qua trinh cai tien), bang loi day du (Huong dan), va Phu luc
muc B (4 ma QR: he thong dang chay, ma nguon, ngan hang cau hoi Python, so tay).

## Phu luc viet lai

Phan A: 4 phu luc in kem (phieu khao sat, 1 de hoan chinh + loi giai, 2 ma de
cung cau truc, ma tran chi tiet).
Phan B: 4 ma QR de hoi dong quet dien thoai xem truc tiep + bang tai khoan dung
thu cho hoi dong. KHONG in code Python vao bao cao (L10_C1.py co 7855 dong).

## Thiet ke thuc nghiem - viet lai theo huong co Lan chon

Bo hoan toan phan dua vao diem thi vao 10 va ANCOVA. Thay bang 4 co so bao dam
tuong dong: cung la lop chuyen Dia, cung mot giao vien day, cung don vi kien
thuc + cung ma tran trong de, cung thoi diem trong nam hoc.

Van giu mot cau noi thang rang day la doi chung lich su nen khong loai tru het
duoc khac biet giua hai lua - va khac phuc bang thiet ke thu hai chay song song:
so TRUOC-SAU ngay trong lop thuc nghiem (so chinh cac em voi chinh minh, khong
ai bat loi duoc ve chuyen khac lua). Bang 12 rut tu 7 xuong 5 phep kiem dinh
(bo ANCOVA va dong kiem dinh dau vao). Bang 13 rut con 3 dong.

## Sua loi phat hien trong luc lam

1. Loi danh may trong 05: mot cho viet "extit" (thieu dau gach cheo) - da sua.
2. 02_mo_dau con ghi "khu lam viec rieng cho giao vien" o muc DANG XAY DUNG,
   nhung Giai phap 7 lai noi da xong -> mau thuan, hoi dong doc se bat. Da
   chuyen sang muc DA HOAN THANH.
3. Bon anh bi chen HAI LAN trong cung bao cao (01, 02, 07, 15). Da bo ban lap
   trong muc Huong dan, thay bang dan chieu \ref den hinh goc. Them nhan tu
   dong cho moi hinh de dan chieu duoc.
4. Do rong anh khong nhat quan (0.92 / 0.9 / 0.85 / 0.75 / 0.7) - chuan hoa ve
   0.68 het.
5. Bo ngat trang giua cac muc con trong Phan II (tiet kiem 3 trang, khong mat
   chu nao).

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.72 - 2026-09-27

## Lenh got tat day code: scripts/day.sh

Ly do: Claude commit duoc nhung KHONG day len GitHub duoc - thong tin dang nhap
GitHub nam trong Keychain cua may Mac, may ao Claude lam viec khong voi toi
(da thu: "could not read Username for https://github.com"). Nen phan vai la
Claude sua tep + commit + ghi so tay, co Lan day len.

Viet script de co Lan khoi phai nho chuoi lenh:

    day          -> day len GitHub
    day web      -> day len GitHub + cap nhat VPS + kiem tra web

Chi tiet tung buoc: xem docs/14_DEPLOYMENT.md

## Diem quan trong nhat cua script

Truoc khi day, script fetch roi so may nay voi GitHub. Neu GITHUB MOI HON thi
DUNG LAI va nhac pull truoc, khong co day de. Truoc day co Lan tung gap tinh
huong nay va mat thoi gian go xung dot.

Va: script chi bao "xong" sau khi curl that su thay web tra ve 200/302/307.
Restart dich vu thanh cong ma web loi van la loi - khong duoc bao xong.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.73 - 2026-09-27

## Soat curriculum + mapping lop 10, va 5 loi

Doi chieu voi Chuong trinh GDPT mon Toan 2018 (Thong tu 32/2018/TT-BGDDT),
phan lop 10 (tr.79-88).

## Loi 1 (NANG NHAT) - 4 ham da viet xong ma he thong khong dung duoc

question_selector_service chi chon cau TU MAPPING. Ham Python khong co ten
trong mapping thi may khong bao gio nhin thay. Bon ham sau da viet xong, chay
duoc, nhung quen khai vao mapping nen la ma chet:

    L10_C1_B1_TH003_TL_A     Tu luan
    L10_C1_B2_NB017_SA_C     Tra loi ngan
    L10_C1_B2_TH019_TL_A     Tu luan
    L10_C1_B2_VD021_TL_A     Tu luan

Dang chu y: ca bon deu la SA va TL - dung cai o co Lan than la mong nhat trong
SKKN. Da khai vao mapping, dung duoc ngay, khong phai viet them gi.

## Loi 2 - ham L10_C1_B2_NB017_SA_C thieu duoi _01

generator_service._find_variant_functions tim theo mau ^<id>_\d{2}$ nen ham
khong co duoi _01 se khong bao gio duoc tim thay. Da doi ten thanh
L10_C1_B2_NB017_SA_C_01. Neu chi khai vao mapping ma khong sua ten thi van
hong - phai sua ca hai.

## Loi 3 - mot chu A thua trong mapping

L10_C1_B2_NB017A_MC_A -> L10_C1_B2_NB017_MC_A. Dong nay dang tro vao mot ma
curriculum khong ton tai va mot ham Python khong ton tai.

## Loi 4 - curriculum thieu VD014

Mapping da co VD014_MC_A va VD014_SA_A (co Lan chuyen tu TH sang VD vi muc TH
kho ra de) nhung quen them ban ghi ben curriculum. Da them L10_C1_B1_VD014.

## Loi 5 (NANG) - thuat toan chua chan trung don vi kien thuc

Quy uoc cua co Lan: cung don vi kien thuc thi cung so, de ma tran khong lay ca
hai muc ma de bi trung dang. Nhung _chon_curriculum_id dang ghi nho theo ID
DAY DU, ma TH021 va VD021 la hai ID khac nhau -> van lay ca hai duoc. Y dinh
cua co Lan chua he duoc thuc hien.

Da them ham _don_vi_kien_thuc() bo phan muc do khoi ma de lay khoa, va doi
da_dung sang dung khoa do. Chi tiet: docs/04_ID_STANDARD.md.

## Ngoai ra

- NB017 bi mat phan trong ngoac cua van ban Bo ("tap con, hai tap hop bang
  nhau, tap rong va biet su dung cac ki hieu con, chua, rong"). TH018 ngay
  duoi lai giu nguyen ngoac. Da lay lai cho NB017 va ghi vao scope. Phan trong
  ngoac chinh la hang rao pham vi - mat no thi hang sinh cau hoi khong biet
  duoc phep hoi toi dau.
- Bo hau to chu cai o 3 cho dung sai quy uoc: VD084A -> VD084, VD099A -> VD099,
  VD100A -> VD100.
- VD099A con sai them: id ghi VD nhung truong MucDo lai ghi TH, thanh ra trung
  y het TH099. Da sua MucDo thanh VD.

## Kiem thu

142 bai test qua (them tests/test_don_vi_kien_thuc.py, 7 bai).
test_supabase.py khong chay duoc tren may ao (can mang ra Supabase).

Ba lop du lieu cua chuong 1 gio khop het: 17 yeu cau can dat <-> 34 dang cau
hoi <-> 46 ham Python, khong con mo coi chieu nao.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.74 - 2026-09-27

## Soat xong curriculum lop 10 voi van ban Bo

Doi chieu tung dong 126 yeu cau can dat trong data/curriculum/toan10/ voi
Thong tu 32/2018/TT-BGDDT phan lop 10 (tr.79-88).

Ket qua: 24 cho THIEU, 9 cho LECH. Chi tiet tung dong kem muc do de xuat:
docs/24_SOAT_CURRICULUM_L10.md

CHUA them dong nao vao curriculum - cho co Lan duyet, vi viec dat muc do cho
tung yeu cau la chuyen mon cua giao vien.

## Mot so cho dang chu y

C8: Bo tach HAI gach dau dong - "Tinh duoc so cac hoan vi, chinh hop, to hop"
va "... bang may tinh cam tay". Curriculum chi co ban may tinh cam tay. Ban
tinh bang cong thuc moi la ban ra de duoc.

C7: khong co ban ghi nao cho "Mo ta duoc phuong trinh tong quat va phuong
trinh tham so cua duong thang" - day la cau nhan biet ra de nhieu nhat cua
bai 18.

C3: "Mo ta duoc cach giai tam giac" bi bo. Bo viet chung mot gach dau dong voi
ve "van dung vao bai toan thuc tien"; co Lan moi tach ve sau.

C6 thieu nhieu nhat (11 cho), gom ca "tinh xac suat cua bien co doi" va "cac
tinh chat co ban cua xac suat".

C7 dang ghi hoc_phan la "Dai so va Mot so yeu to giai tich" trong khi Bo xep
"Phuong phap toa do trong mat phang" vao HINH HOC VA DO LUONG.

## Viec phai quyet truoc khi them

Them 25 ban ghi moi vao giua se pha tinh lien tuc cua so theo chuong. Day la
CO HOI CUOI CUNG de danh lai so re: C2-C8 hien chua co mapping va chua co ham
Python nao tro vao. Khi da viet ham Python roi thi danh lai se lam mo coi toan
bo. Xem muc C trong docs/24_SOAT_CURRICULUM_L10.md.

## Dinh chinh mot cau Claude noi sai

Claude tung noi voi co Lan rang bai so "nhay B12, B16, B20 vi do la bai tap
cuoi chuong". SAI. Ca 23 bai deu co ban ghi: B12 Phuong trinh quy ve phuong
trinh bac hai, B16 Bien co va dinh nghia co dien cua xac suat, B20 Ba duong
conic. Claude doc nham vi luc do chi xem 14 ban ghi dau moi tep.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.75 - 2026-09-27

## Curriculum lop 10: bo sung 28 yeu cau, danh lai so C2-C8

Co Lan chot: curriculum la nen, phai dung va du truoc; mapping va ham Python
bo sung dan sau.

    Truoc: 126 yeu cau can dat
    Sau  : 154 yeu cau can dat, so lien mach 001-155

## 28 ban ghi moi (theo dung van ban Bo)

C3 +1   Mo ta duoc cach giai tam giac
C4 +1   Su dung vecto giai thich hien tuong Vat li, Hoa hoc
C5 +4   mo hinh thuc te dan den khai niem ham so; VD ham so vao bai toan thuc
        tien; lap bang bien thien; tinh chat co ban cua Parabola (dinh, truc
        doi xung)
C6 +12  xac dinh so gan dung voi do chinh xac cho truoc; xac dinh sai so tuong
        doi; may tinh cam tay voi so gan dung; phat hien so lieu khong chinh
        xac; hai cho "chi ra ket luan nho y nghia so dac trung"; moi lien he
        thong ke voi mon khac; dinh nghia co dien cua xac suat; nguyen li xac
        suat be; so do hinh cay cho thi nghiem lap; tinh chat co ban cua xac
        suat; xac suat cua bien co doi
C7 +8   do dai vecto tu toa do hai dau mut; giai tam giac bang toa do; toa do
        vecto vao bai toan thuc tien; MO TA phuong trinh tong quat va tham so;
        lien he do thi ham bac nhat va duong thang; duong tron vao bai toan
        thuc tien; nhan biet phuong trinh chinh tac ba duong conic; van de
        thuc tien gan voi conic
C8 +2   van dung quy tac cong/nhan trong tinh huong thuc tien; TINH SO HOAN VI,
        CHINH HOP, TO HOP BANG CONG THUC (truoc do chi co ban may tinh cam tay)

## Sua cho lech

- C7 hoc_phan: "Dai so va Mot so yeu to giai tich" -> "Hinh hoc va Do luong".
  Bo xep Phuong phap toa do trong mat phang vao HINH HOC VA DO LUONG (tr.83).
- C5 TH057: "bang bien thien" -> "bang gia tri" theo dung chu cua Bo, va them
  mot ban ghi rieng cho bang bien thien (la cach trinh bay cua SGK, van ra de).
- C2 VD028: lay lai chu "thuc tien"; scope sua thanh "cuc tri" (Bo noi cuc tri,
  truoc do thu hep con "gia tri lon nhat").
- C5 TH066/TH067: cong thuc viet lai bang LaTeX thay vi ta bang loi.
- C7 VD104A: scope bi chep nham tu VD104, da sua.

## Danh lai so C2-C8

C1 GIU NGUYEN 001-021 (dang co mapping va 46 ham Python tro vao - danh lai la
mo coi het). Tu C2 danh lai lien mach:

    C2 022-028   C3 029-036   C4 037-053   C5 054-073
    C6 074-111   C7 112-138   C8 139-155

Cac cap cung don vi kien thuc van giu chung mot so: 014, 021 (C1), 095 (C6),
121, 122 (C7).

Lam duoc vi C2-C8 chua co mapping va chua co ham Python nao tro vao. Sau nay
co roi thi khong danh lai duoc nua.

Bang doi chieu ma cu -> ma moi: 137 ma (khong luu vao kho, chi dung trong lan
sua nay vi khong co gi tro vao cac ma do).

## Kiem tra sau khi sua

Khong trung ID; du 15 truong; so lien mach va tang dan theo tung chuong; thu
tu bai tang dan; cac cap cung don vi kien thuc con nguyen; ba lop cua C1 van
khop; 142 test qua.

## CHUA lam mapping C2-C8 - ly do

/danh-sach-chuong tinh co_du_cau BANG CACH DEM SO DONG MAPPING. Neu them
mapping cho C2-C8 ma chua co ham Python thi web se bao voi hoc sinh la cac
chuong do DA SAN SANG, hoc sinh chon vao, va vi ra de that chay voi
cho_phep_thieu=False nen se VO CA DE chu khong phai thieu vai cau.

Phai sua co_du_cau thanh "co it nhat mot dang DA CO HAM PYTHON" truoc, roi moi
them mapping duoc. Xem version sau.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.76 - 2026-09-27

## Mapping lop 10 day du + sua cho co the lam vo de

    Truoc: mapping chi co C1 (34 dang)
    Sau  : ca 8 chuong, 259 dang cho 154 yeu cau can dat

C1 34 | C2 13 | C3 17 | C4 25 | C5 31 | C6 61 | C7 51 | C8 27

Moi yeu cau can dat deu co it nhat mot dang. Moi chuong deu co cau Dung/Sai.
Phan bo: 167 trac nghiem, 49 tra loi ngan, 27 tu luan, 16 dung/sai.

## SUA MOT CHO CO THE LAM VO DE THAT

/danh-sach-chuong tinh co_du_cau = "co dong mapping nao khong". Mapping la BAN
KE HOACH, co ca dang chua viet ham. Nen ngay khi them mapping cho C2-C8, web se
bao voi hoc sinh la 8 chuong deu da san sang - hoc sinh chon vao chuong 5, ra
de that chay voi cho_phep_thieu=False, va VO CA DE chu khong phai thieu vai cau.

Da them mapping_service.dem_dang_co_ham(lop, chuong): dem so dong mapping ma
THUC SU co ham sinh trong ngan hang Python. Doc thang tep .py bang van ban,
khong import module (khong keo theo sympy/numpy chi de dem).

/danh-sach-chuong gio tra ve:
    co_du_cau            = so_dang_co_cau_hoi > 0
    so_dang_co_cau_hoi   = so dang da co ham (truong moi, FE dung de hien
                           "da co 34/34 dang" neu muon)

Hien tai: C1 = 34 dang co ham; C2-C8 = 0. Dung su that.

## Y nghia cua thay doi nay

Gio ba lop co vai tro ro rang:
    curriculum  Bo yeu cau gi           154 dong
    mapping     can nhung dang nao      259 dong  <- ban ke hoach
    Python      dang nao da co that      46 ham   <- hang co that

Mapping tro thanh DANH SACH VIEC nhin thay duoc: con 225 dang chua co ham.
Co Lan viet ham den dau, chuong tu mo den do, khong phai sua code.

## Kiem thu

Them tests/test_mapping_curriculum.py (41 bai): moi dong mapping phai tro vao
mot yeu cau co that; content phai khop curriculum; khong trung id; moi yeu cau
co it nhat mot dang; moi chuong co cau Dung/Sai; va co_du_cau phai dem theo ham
Python chu khong phai dong mapping.

Tong 183 bai test qua (truoc: 142).

Bai test cuoi la bay chan hoi quy: neu sau nay ai do doi co_du_cau ve dem dong
mapping thi test do hong ngay.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.77 - 2026-09-27

## Bao THIEU thay vi bao loi

Theo y co Lan: cho nao chua co thi ghi ro THIEU O DAU va MA NAO, roi van ra de
tiep - khong dung ca de lai.

Dong bao trong de gio ghi:
    [THIEU O MAPPING --- ID: L10_C5_B11_TH069_SA_A]
    [THIEU O PYTHON  --- ID: L10_C5_B11_TH069_MC_A]

"Thieu o Mapping" = chua khai dang cau hoi nao cho yeu cau can dat do.
"Thieu o Python"  = da khai dang trong Mapping nhung chua viet ham sinh.

Ket qua chon cau cung mang them hai truong thieu_o va ma_thieu de man hinh
giao vien liet ke duoc danh sach can bo sung.

Mac dinh cho_phep_thieu doi tu False sang True o moi cho (selector, assembler,
blueprint, endpoint /exam) nen khong con truong hop vo ca de nua.

## Curriculum + Mapping lop 11 va lop 12

    Lop 11: 148 yeu cau can dat / 9 chuong / 33 bai | 238 dang mapping
    Lop 12:  58 yeu cau can dat / 6 chuong / 18 bai | 113 dang mapping

Doi chieu tung dong voi Thong tu 32/2018 (lop 11 tr.89-102, lop 12 tr.105-110).
Moi yeu cau deu co it nhat mot dang; moi chuong deu co cau Dung/Sai.

Tong ca ba khoi: 360 yeu cau can dat, 610 dang mapping, 46 ham Python.

## PHAT HIEN QUAN TRONG: PPCT va Curriculum danh so khac nhau

He thong noi PPCT voi Curriculum bang chuoi ma L{lop}_C{chuong}_B{bai}. Hai ben
dang danh so khac nhau nen ma VAN KHOP CHUOI nhung tro vao BAI KHAC - may khong
bao loi, chi lang le lay sai yeu cau can dat.

    L10_C5_B12  PPCT: So gan dung va sai so
                Curriculum: Phuong trinh quy ve phuong trinh bac hai
    L10_C6_B15  PPCT: Ham so
                Curriculum: Cac so dac trung do do phan tan

Hoc sinh chon on den bai "So gan dung" se nhan de "Phuong trinh bac hai".

Chua gay hau qua vi moi chuong 1 lop 10 co ham Python, ma chuong 1 thi hai ben
trung nhau. Nhung ngay khi viet ham cho chuong khac la loi hien ra.

Chua sua gi - can co Lan quyet ben nao la chuan. Phan tich day du:
docs/25_LECH_PPCT_CURRICULUM.md

## Sua bai test ly thuyet

test_moi_bai_trong_curriculum_deu_co_ly_thuyet truoc doi hoi MOI bai trong
curriculum phai co tep ly thuyet - them lop 11, 12 vao la hong ngay. Sua lai:
chi doi hoi voi KHOI DA BAT DAU co tep ly thuyet. Khoi chua co tep nao thi in
ra cho biet, khong bao loi. Dung tinh than "chua lam thi bao thieu".

259 bai test qua.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.78 - 2026-09-27

## Lenh xem con thieu gi: scripts/thieu.py

Theo y co Lan: cho nao chua co thi chi can bao thieu, ghi ro thieu o Mapping
hay thieu o Python va MA la gi, de bo sung dan.

    python3 scripts/thieu.py              tom tat ca ba khoi
    python3 scripts/thieu.py 10 2         chi tiet lop 10 chuong 2

In ra tung ma kem loai cau va ten dang, vi du:

    L10_C2_B3_TH024_MC_A    trac nghiem   Chon hinh ve dung cua mien nghiem
    L10_C2_B4_VD028_SA_A    tra loi ngan  Gia tri lon nhat cua F tren mien nghiem

Doc thang tep .py bang van ban de tim ham da co, khong import module, nen chay
nhanh va khong keo theo sympy.

Huong dan day du: docs/14_DEPLOYMENT.md

## Tinh trang ngan hang de

    Lop 10: 154 yeu cau can dat | 259 dang | 34 dang da co ham
    Lop 11: 148 yeu cau can dat | 238 dang | 0
    Lop 12:  58 yeu cau can dat | 113 dang | 0
    -------------------------------------------------------
    Tong  : 360 yeu cau can dat | 610 dang | 34 dang da co ham

Khong con cho nao thieu o Mapping. Con 576 dang cho viet ham Python.

Chuong nho nhat de lam truoc: lop 10 chuong 2 (13 dang), lop 12 chuong 2 (10),
lop 12 chuong 6 (12).

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.79 - 2026-09-27

## Curriculum da chay theo PPCT

Co Lan chot PPCT la chuan (PPCT la ke hoach day that, quyet dinh "den tuan nay
da day den bai nao"). Da dua toan bo Curriculum ba khoi ve dung so chuong/bai
cua PPCT.

    Lop 10: 27/27 bai khop PPCT | 8 chuong -> 9 chuong
    Lop 11: 18/34 bai khop PPCT (PPCT moi co het hoc ki I)
    Lop 12: 16/16 bai khop PPCT

Khong con bai nao lech ten. Khong con bai nao cua PPCT bi bo quen.

## Khong chi doi so - phai tach lai theo tung yeu cau

PPCT chia bai khac Curriculum nen phai dinh tuyen TUNG yeu cau can dat:

  L10 C4_B8  "Cac phep toan tren vecto" 14 yeu cau -> tach lam 3 bai:
             B8 tong/hieu, B9 tich voi mot so, B11 tich vo huong
  L10 C6_B16 "Bien co va xac suat" 14 yeu cau -> tach lam 2:
             C9_B26 bien co va dinh nghia, C9_B27 thuc hanh tinh xac suat
  L10 C7_B18 "Duong thang" 8 yeu cau -> tach lam 2:
             B19 phuong trinh, B20 vi tri tuong doi / goc / khoang cach
  L11 C1_B1  9 yeu cau -> tach lam 2: B1 Goc luong giac, B2 Gia tri luong giac
  L12 C2_B7 va C5_B15 -> gop vao B6 va B13

Hai cho doi han chuong: "Toa do cua vecto" tu C7 sang C4 (PPCT xep vao chuong
Vecto); lop 10 Thong ke va Ham so dao cho nhau (C5 <-> C6); lop 11 Gioi han va
Thong ke dao cho nhau (C3 <-> C5).

## Lop 10 chuong 1 khong bi dung den

Dang co 46 ham Python + 34 dong mapping tro vao, va PPCT cung ghi dung B1
Menh de, B2 Tap hop nen von da khop. Giu nguyen toan bo ma.

## Mot loi Claude tu gay ra va da sua

Lan dung lai mapping dau tien, Claude danh lai chu cai dang tu dau -> 
NB017_SA_C thanh NB017_SA_A, mat khop voi ham Python (34 xuong 33). Chu cai
A/B/C co nghia (SA_C di voi MC_C cung mot ho dang), khong duoc danh lai. Da
sua: giu nguyen chu cai cu, chi doi khi that su dung do. Ket qua 0 cho phai doi.

## Bang anh xa ly thuyet doi theo

data/ly_thuyet/anh_xa.json khoa theo ma bai: 23 bai -> 27 bai. Bai cu tach lam
nhieu bai moi thi moi bai moi nhan danh sach tep cua bai cu.

## PPCT con thieu hoc ki II lop 11

16 bai (C6_B19 den C9_B34) Curriculum da co ma PPCT chua co. So bai la Claude
danh noi tiep sau B18 - hop li nhung chua duoc PPCT xac nhan. Khi co Lan bo
sung PPCT hoc ki II, neu truong day thu tu khac thi bao de doi lai (luc do van
con re vi chua co ham Python nao tro vao).

## Canh khong cho lech lai

tests/test_ppct_curriculum.py (9 bai). Bai quan trong nhat: cung mot ma
chuong/bai thi PPCT va Curriculum phai la CUNG MOT BAI. Lech kieu nay nguy hiem
vi ma van khop chuoi nen may khong bao loi, chi lang le lay sai bai.

273 bai test qua (truoc: 264).

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.80 - 2026-09-27

## Dung lai PPCT tu KE HOACH DAY HOC THAT cua to

Co Lan gui "Ke hoach giang day toan chung nam hoc 2026-2027.docx" (kem quyet
dinh 97/QD-THPTCHV ngay 29/08/2026). Doi chieu thi PPCT trong kho SAI:

    data/ppct/toan11.json  chi co 18 bai (het HK I) va LECH MOT BAI:
        ghi B1 "Goc luong giac", B2 "Gia tri luong giac..."
        that ra B1 la "Gia tri luong giac cua goc luong giac" (mot bai)
    data/ppct/toan12.json  chi co 16 bai, thieu 3 bai va lech so tu B5 tro di

Da dung lai ca ba tep tu van ban that:

    toan10.json  27 bai / 9 chuong  (HK1 14 bai, HK2 13 bai)  - trung voi ban cu
    toan11.json  33 bai / 9 chuong  (HK1 17 bai, HK2 16 bai)  - truoc chi co 18
    toan12.json  19 bai / 6 chuong  (HK1 10 bai, HK2  9 bai)  - truoc chi co 16

Kem tuan bat dau / tuan ket thuc / tiet / hoc ky lay tu chinh ke hoach.
Keywords cua lop 10 giu nguyen tu ban cu.

## Hau qua: phai chinh lai curriculum lop 11 va 12

Version 2.79 da chinh curriculum theo PPCT SAI, nay chinh lai theo PPCT dung.

Lop 11: bo phan tach C1_B1 lam hai (PPCT that chi co MOT bai "Gia tri luong
giac cua goc luong giac"); Gioi han ve lai chuong V bai 15-17; Thong ke ve lai
chuong III bai 8-9. Ket qua bai 1-33 dung nhu SGK Ket noi tri thuc - tinh co
la trung voi ban Claude dung ban dau.

Lop 12: PPCT that co 19 bai chu khong phai 16. Ba bai truoc bi gop nham nay
tach ra dung:
    B5  Ung dung dao ham de giai quyet mot so van de lien quan den thuc tien
    B8  Bieu thuc toa do cua cac phep toan vecto
    B16 Cong thuc tinh goc trong khong gian

## Ket qua doi chieu

    Lop 10: PPCT 27 bai | Curriculum 154 yeu cau tren 27 bai | 261 dang
    Lop 11: PPCT 33 bai | Curriculum 148 yeu cau tren 33 bai | 238 dang
    Lop 12: PPCT 19 bai | Curriculum  58 yeu cau tren 19 bai | 113 dang

KHONG con bai nao cua PPCT thieu yeu cau can dat. Khong con bai nao lech ten.
Chu cai dang A/B/C giu nguyen het (0 cho phai doi).

## THIEU: chuyen de hoc tap

Ke hoach co ca chuyen de hoc tap ma he thong CHUA co gi:

    Lop 10  8 bai   CD1 He phuong trinh bac nhat ba an (b1-2)
                    CD2 Quy nap toan hoc, Nhi thuc Newton (b3-4)
                    CD3 Elip, Hypebol, Parabol, Su thong nhat ba duong conic (b5-8)
    Lop 11 12 bai   CD1 Phep bien hinh (b1-7)
                    CD2 Graph, Euler, Hamilton, duong di toi uu (b8-10)
                    CD3 Hinh chieu vuong goc, Ban ve ki thuat (b11-12)
    Lop 12  7 bai   CD1 Bien ngau nhien roi rac (b1-2)
                    CD2 He bat phuong trinh, dao ham toi uu (b3-4)
                    CD3 Tien te, tin dung, dau tu tai chinh (b5-7)

Da ghi lai o data/ppct/chuyen_de.json de biet con thieu gi. CHUA dua vao
curriculum/mapping - he thong chua ra de duoc phan chuyen de.

273 bai test qua.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.81 - 2026-09-27

## Khoi phuc moc ki thi trong PPCT (loi Claude tu gay ra)

Khi dung lai PPCT o v2.80, Claude de boundary_after = null cho MOI bai. Do la
moc de exam_scope_service biet de giua ki / cuoi ki dung o bai nao. Mat moc
thi moi loi goi load_scope_heso23 deu tra ve loi KHONG_TIM_THAY_MOC_DUNG -
tuc la KHONG RA DUOC de dinh ki nao ca.

Da suy lai moc tu chinh ke hoach day hoc: bai duoc day ngay TRUOC tuan "On
tap kiem tra giua ky / cuoi ky" chinh la moc.

    Lop 10  GK1 sau B8   CK1 sau B14  GK2 sau B22  CK2 sau B27
    Lop 11  GK1 sau B10  CK1 sau B17  GK2 sau B24  CK2 sau B33
    Lop 12  GK1 sau B5   CK1 sau B10  GK2 sau B13  CK2 sau B19

Lop 10 suy ra TRUNG KHIT ban cu trong git (B8, B14, B22, B27) - xac nhan cach
suy dung. Da thu ca 12 pham vi (3 khoi x 4 ki thi), chay dung het.

## scripts/thieu.py: loc theo ki thi

    python3 scripts/thieu.py 10 --giuaki1

Chi liet ke nhung dang nam trong pham vi ki thi do, lay tu PPCT. De biet phai
viet ham nao TRUOC cho kip ky kiem tra sap toi.

Cac tuy chon: --giuaki1  --cuoiki1  --giuaki2  --cuoiki2

## Can bao nhieu cho kiem tra giua ki I

    Lop 10  chuong 1-4, 8 bai   73 dang   da co 34   con thieu 39
    Lop 11  chuong 1-4, 10 bai  88 dang   da co  0   con thieu 88
    Lop 12  chuong 1, 5 bai     22 dang   da co  0   con thieu 22

273 bai test qua.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.82 - 2026-09-27

## Ngan hang cau hoi chuong 3 lop 10 (He thuc luong trong tam giac)

Co Lan chon lam chuong nay truoc vi can cho lop 10C9 lam de hoan thanh sang
kien kinh nghiem. Chuong 3 roi vao tuan 6-7 nen con khoang hai tuan.

    data/python_bank/toan10/L10_C3.py   18 ham sinh cau hoi
    18/18 dang trong Mapping da co ham -> chuong 3 mo cho hoc sinh chon

Truoc do chuong 3 chua co ham nao.

## Cac dang da viet

Bai 5 (4 dang)  gia tri luong giac goc dac biet; dung may tinh cam tay;
                quan he hai goc bu nhau (MC + SA rut gon bieu thuc)
Bai 6 (12 dang) dinh li cosin tinh canh (MC + SA); dinh li sin tinh canh (MC);
                ban kinh duong tron ngoai tiep (SA); chon cong thuc dien tich
                (MC); tinh dien tich (SA); giai tam giac c-g-c (MC) va g-c-g
                (MC); giai tam giac (SA); do khoang cach khi gap vat can
                (MC + SA); tinh chieu cao vat khong do truc tiep (TL 3 y)
Dung/Sai (2)    gia tri luong giac 0-180 do; he thuc luong trong tam giac

## Lam sao so lieu luon "dep"

Tinh san CAP_COSIN: cac cap canh (b,c) ma voi goc 60 hoac 120 do thi canh thu
ba ra SO NGUYEN (vi du 3-5 goc 120 -> 7; 7-8 goc 120 -> 13). Hoc sinh khong
phai bam may ra so le.

Dinh li sin: chon cap goc dac biet kem san he so k = sinB/sinA da rut gon
(vi du 45-60 -> can6/2) nen canh con lai luon la bieu thuc can rut gon duoc.

Dien tich: chon goc 30 hoac 150 do (sin = 1/2) va bc chia het 4 -> S nguyen.

Chieu cao vat: goc nang 30 roi 60 do, tam giac ABC can tai B nen BC = AB = d,
suy ra CH = d.can3/2 - chon d chan de ket qua gon.

## Da kiem chung the nao

1. 18/18 ham chay duoc, moi ham sinh dung so cau yeu cau.
2. Soat cau truc 51 cau: can ngoac {}, so dau $ chan, moi truong dong mo khop,
   khong co moi truong la, cau nao cung co loi giai.
3. Bien dich THAT ra PDF 5 trang, 0 loi (dich rieng phan toan bang XeLaTeX vi
   may ao thieu tabvar.sty, bclogo.sty, esvect.sty, vietnam.sty ma khung de
   cua co Lan can - VPS co du).
4. Doc lai PDF, doi chieu tung ket qua: 5^2+16^2+5.16 = 361 -> 19; 7^2+8^2+56
   = 169 -> 13; CH = 10.can3/2 = 5can3; cot150 = -can3; sin136 = 0,69. Dung het.
5. Chay CA DAY CHUYEN ra de 6 lan (blueprint -> chon cau -> sinh cau):
   24 cau, 0 loi, 0 cho thieu.

## Hai loi tu phat hien khi soat

- Ham TL viet "chieu cao CH cua mot TOA NHA" nhung cau sau lai ghi "chan THAP".
  Da gan danh tu di lien voi nhau (thap/chan thap, cot/chan cot, toa nha/chan
  toa nha).
- Ma tran doi mot cau TRA LOI NGAN muc van dung ma Mapping chua khai dang nao
  -> he thong bao "THIEU O MAPPING: L10_C3_B6_VD036_SA_A". Da them dang do va
  viet ham. Chinh co che bao thieu (v2.77) chi ra cho nay.

## Viet lai mot bai test

test_co_du_cau_dem_theo_ham_python... truoc ghim cung "moi chuong tru (10,1)
deu phai co 0 ham" - them ham cho chuong 3 la hong ngay. Viet lai theo QUAN HE
(so dang co ham khong vuot so dong Mapping; chuong khong co tep .py thi phai
dem ra 0) nen van dung khi co Lan them ham dan. Them mot bai test nua cho
truong hop chua co tep Python.

274 bai test qua.

## Con lai

    Lop 10: con 210 dang cho viet ham (chuong 1, 3 da xong)
    Lop 11: con 238
    Lop 12: con 113

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.83 - 2026-09-27

## Khoa loai cau ngay trong TEN HAM

Yeu cau cua co Lan: "TLN: khong co cac bai a,b duoc. chi co 1 cau hoi de ra 1
dap an tra loi ngan thoi. cau tu luan moi can 2 y. chot, khoa luon trong ten
ham cho toi."

Tu nay TEN HAM la loi hua, va he thong bat ham giu loi hua do. Khoa hai lop.

## Lop 1 - chan ngay luc viet ham (data/python_bank/math_type.py)

    _khoa_loai_cau_TLN(debai, dang)   dang 2/3 (tra loi ngan) ma de bai co
                                      listEX / item / SA[  -> bao loi ngay
    _khoa_loai_cau_TL(ds_abcd)        cau tu luan ma ds_abcd duoi 2 y

Goi ngay dong dau cua MC_SA_answer_const, MC_SA_answer_text, TL_answer_const,
TL_answer_text. Loi bao kem cau nhac nen doi sang loai nao.

## Lop 2 - chan theo ten ham (app/services/generator_service.py)

kiem_tra_dung_loai_cau(generator_id, latex_block) soi khoi LaTeX sinh ra so
voi ten ham, chay trong ca call_generator va call_locked_variant:

    _SA_   dung 1 shortans, khong duoc co listEX
    _TL_   tu 2 item tro len
    _TF_   phai co choiceTFt
    _MC_   phai co choice, khong duoc co shortans

Sai thi nem LoaiCauSaiError.

## Mot loai loi dung chung cho ca hai lop

LoaiCauSaiError dinh nghia MOT lan trong math_type.py (ke thua ValueError),
generator_service import lai dung lop do. Neu de hai lop khoa nem hai loai loi
khac nhau thi bo rap de chi bat duoc mot nua, nua con lai van lam vo ca de -
da thu that va gap dung loi nay truoc khi gop.

## De khong vo

exam_assembler_service bat LoaiCauSaiError giong nhu bat GeneratorNotFoundError
- cau sai loai KHONG vao de cua hoc sinh, thay vao do de in dong bao thieu kem
ID de sua. Dung nguyen tac "cu bao thieu, khong can bao loi".

## Vong quet tim ra 1 ham cu chua dung quy uoc

L10_C1_B2_VD021_TL_A_01 - ten la tu luan nhung ca 4 kieu deu chi sinh MOT y
("So gia tri nguyen cua tham so m de A hop B = A"). Theo quy uoc moi thi mot
cau hoi ra mot dap an la TRA LOI NGAN.

Hai cach sua, cho co Lan quyet:
  (1) Them y thu hai vao ca 4 kieu, giu nguyen ten _TL_ va Mapping.
  (2) Doi ham sang _SA_ , phai sua ca dong trong Mapping.

Trong luc cho: ham nay bi chan khi ra de va he thong bao thieu, nen khong co
cau sai loai nao den tay hoc sinh. Ten ham ghi trong CHUA_DUNG_QUY_UOC o
tests/test_loai_cau.py; sua xong thi xoa khoi do, bai test se tu doi hoi lai.

## Da kiem chung the nao

1. Thu that ca hai lop: TLN chia y -> bi chan; tu luan 1 y -> bi chan; trac
   nghiem co shortans -> bi chan; TLN dung quy uoc -> qua.
2. tests/test_loai_cau.py (23 test) trong do co vong quet chay THAT moi ham
   _SA_ / _TL_ dang co trong ngan hang va soi theo dung ten no.
3. Quet CA 3 KHOI qua duong ra de that (call_generator tren moi dong Mapping):
   51 ham chay dung loai, 1 ham bi chan (VD021), 561 dang chua co ham. Khong
   ham nao nem loi la lam vo de.
4. 296 bai test qua, 1 bo qua (dung ham VD021 dang cho quyet).

## Con lai

    Lop 10: con 210 dang cho viet ham (chuong 1, 3 da xong)
    Lop 11: con 238
    Lop 12: con 113

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.84 - 2026-09-27

## Dang VD021 lop 10: doi cau tu luan mot y thanh cau TRA LOI NGAN

Co Lan chot: "doi sang TLN".

    L10_C1_B2_VD021_TL_A   Tu luan       ->  L10_C1_B2_VD021_SA_A   Tra loi ngan
    (Mapping doi ca id lan cot Loai; Dang giu nguyen)

Ham L10_C1_B2_VD021_TL_A_01 doi ten thanh L10_C1_B2_VD021_SA_A_01 (dang=2).
Sau buoc nay khong con ham nao vi pham quy uoc loai cau; danh sach ngoai le
CHUA_DUNG_QUY_UOC trong tests/test_loai_cau.py da xoa han, moi ham _SA_/_TL_
deu bi soi that.

## Nhan tien phat hien SAI TOAN trong ca dang nay

Doc ky de sua loai cau thi thay dap so cua dang VD021 SAI o hai cho, dinh ca
cau trac nghiem L10_C1_B2_VD021_MC_A_01 chu khong rieng cau vua doi.

De cu: "Cho A = [a;b] va B = (n;m]. Co bao nhieu gia tri nguyen cua m de ...?"

  (1) De KHONG noi B khac rong. Ma voi m <= n thi B = rong, va tap rong la
      tap con cua moi tap, nen:
        - kieu 1 (A hop B = A): van dung -> co VO SO gia tri nguyen cua m
        - kieu 3 (A giao B = rong): cung van dung -> cung VO SO
      Dap so cu b - n va a - n - 1 la thieu truong hop.

  (2) Kieu 2 (A hop B = B) dan toi m >= b; kieu 4 (A giao B khac rong) dan
      toi m >= a. Deu co VO SO gia tri nguyen cua m. Loi giai cu viet "theo
      cach sinh du lieu ta co m <= 15" roi dem tu b (hoac a) den 15 - nhung
      DE BAI KHONG HE NOI m <= 15, hoc sinh khong the nao biet duoc.

Da chung minh bang may: giu nguyen de cu roi dem m trong cac khoang rong dan
[-33;42], [-63;72], [-123;132] thi so gia tri dem duoc la 46, 76, 136 - tang
theo khoang do, dung nghia VO SO.

## Cach sua

  - De bai them dieu kien: "trong do m la so nguyen sao cho B khac rong".
    Cai nay chan het truong hop B = rong, kieu 1 va kieu 3 tro lai dung.
  - Kieu 2 va kieu 4 doi cau hoi: khong hoi "co bao nhieu gia tri" nua ma hoi
    "TIM GIA TRI NGUYEN NHO NHAT cua m" - luon ton tai, duy nhat, va dung
    tinh than mot cau mot dap so cua tra loi ngan.
  - Gop chung phan sinh de/loi giai cua hai ham (_VD021_de_giai, _VD021_nhieu,
    _VD021_sinh) de cau trac nghiem va cau tra loi ngan khong bao gio lech
    nhau; hai ham cong khai chi con goi lai phan chung do.

## Hai loi trinh bay tu phat hien khi doc PDF

  - Phep tru ra hai dau tru lien nhau: "10 - -1 = 11". Da boc ngoac so am
    (_VD021_ngoac) -> "10 - (-1) = 11".
  - Khi dap so nho, dong liet ke thanh vo li: "m thuoc {-9; -8; ...; -8}".
    Da sua (_VD021_liet_ke): tu 4 gia tri tro xuong thi ghi ra het, nhieu hon
    moi dung dau ba cham.

## Da kiem chung the nao

1. Doi chieu DOC LAP: khong dung lai cong thuc trong ham, ma rai diem cach
   nhau 1/4 de xet that quan he tap hop, roi do m nguyen trong mot khoang
   rong. Quet 3000 bo so lieu ngau nhien va 1491 bo quet co he thong:
   0 truong hop lech.
2. Soi TOAN BO 11800 truong hop co the co cua dong liet ke: 0 dong vo li.
3. Bien dich THAT ra PDF 16 cau (8 trac nghiem + 8 tra loi ngan), 5 trang,
   0 loi; doc lai PDF doi chieu tung dong tinh.
4. Ra de that 8 lan cho chuong 1: 64 cau, 0 loi.
5. Quet ca 3 khoi qua duong ra de: 52 ham chay dung loai, 0 ham bi chan.
6. 297 bai test qua, khong con bai nao bi bo qua.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.85 - 2026-09-27

## Ba viec: bac do kho cau Dung/Sai, don vi met, va nhap tep 10-3.py

## 1. Cau Dung/Sai phai tang dan NB -> TH -> VD -> VDC

Co Lan bao: "cau d) ko dung chuan. vi theo dung cau dung sai thi a: NB,
b: TH, c: VD, d: VDC."

Dung vay - y d) cu cua L10_C3_TF_B_01 chi la PHAT BIEU dinh li sin
("BC/sin A = 2R"), tuc muc nhan biet, dat o cho van dung cao. Da viet lai
ca hai ham Dung/Sai cua chuong 3:

    L10_C3_TF_A_01 (gia tri luong giac)
      a) NB   sin cua hai goc bu nhau bang nhau
      b) TH   cos cua goc bu, thay so cu the
      c) VD   tinh P = sin(180-a) + cos(180-a) theo dung goc alpha cua de
      d) VDC  cho sin(beta) va beta tu -> tim cos(beta) (he thuc co ban +
              xet dau cosin cua goc tu)

    L10_C3_TF_B_01 (he thuc luong trong tam giac)
      a) NB   phat bieu dinh li cosin
      b) TH   thay so tinh BC
      c) VD   phai co BC cua y b) moi dung duoc dinh li sin de tinh R
      d) VDC  do dai duong phan giac trong AD - khong co cong thuc san
              trong sach, phai tu tach dien tich tam giac lam hai phan

Kiem chung hai y moi bang TOA DO (dung ban kinh ngoai tiep tu ba dinh, va
giao diem phan giac voi BC): 11 tam giac, 0 lech.

tests/test_cau_dung_sai.py (moi): soi moi ham _TF_ phai co DUNG BON y, va
than ham phai ghi ro bon moc "# a) NB", "# b) TH", "# c) VD", "# d) VDC"
theo thu tu.

CON LAI, cho co Lan quyet: L10_C1_TF_A_01 va L10_C1_TF_B_01 (ham cu cua co)
rut bon y tu cung mot kho menh de nen khong phan bac do kho. Chua sua vi do
la noi dung cua co. Ten ghi trong CHUA_XEP_BAC o tep test.

## 2. Loi don vi tren web

De hien tren web la "CA = 8\,m" - chu "\,m" hien nguyen xi. Ly do: don vi
dat NGOAI cap $...$, ma trinh render cua web chi dich phan trong $...$.
Da dua don vi vao trong cong thuc: "$CA = 8\,\text{m}$" - dung ca trong PDF
lan tren web. Sua 7 cho trong L10_C3.py.

## 3. Nhap 10 dang tu tep 10-3.py cua co Lan

Tep cu ghi thang ra latex\data\de.tex, de \loigiai{} RONG va goi
DefChung.UCLN / DefChung.check. Da chuyen sang chuan ngan hang: moi ham
TRA VE chuoi LaTeX, co loi giai day du, dung math_type.py.

    K10_2_3_1_1_NB   -> L10_C3_B5_NB029_MC_B_01   toa do M -> gia tri luong giac
    K10_2_3_1_2_NB   -> L10_C3_B5_NB029_MC_C_01   gia tri luong giac -> toa do M
    K10_2_3_1_3_NB   -> L10_C3_B5_NB029_MC_D_01   gia tri nao co the xay ra
    K10_2_3_1_4_NB   -> L10_C3_B5_TH031_MC_B_01   doi xung qua Oy (co hinh)
    K10_2_3_2_1_TH   -> L10_C3_B5_TH030_MC_A_02   may tinh cam tay (bien the)
    K10_2_3_3_1_TH   -> L10_C3_B6_TH032_MC_A_02   dinh li cosin gan dung (bien the)
    K10_2_3_3_2_TH   -> L10_C3_B6_TH033_MC_B_01   ban kinh duong tron ngoai tiep
    K10_2_3_4_1_VD   -> L10_C3_B6_VD036_MC_B_01   dam lay, dinh li sin (co hinh)
    K10_2_3_4_2_VD   -> L10_C3_B6_VD036_TL_B_01   cu lao, tu luan (co hinh)
    K10_2_3_4_3_VDC  -> L10_C3_B6_VD036_MC_C_01   tau chay hai chang

Them 8 dang vao Mapping. Chuong 3 lop 10: 26/26 dang da co ham.

## Cac loi trong tep cu, da va khi chuyen

1. K10_2_3_1_2_NB nhanh choice==2: DE BAI truyen sai thu tu tham so nen
   ghi "sin = can(p)/q, cos = -(q^2-p^2)/q", trong khi dap an lai theo
   cach doc dung. De va dap an khong khop.
2. 7/10 ham de \loigiai{} RONG. Tro giang AI chi duoc lay dap an tu day
   nen bat buoc phai co loi giai - da viet day du cho ca 10 dang.
3. Lay hai so ngau nhien roi chia cho UCLN: khi hai so BANG NHAU thi ra
   p = q = 1, diem M(1;0), can bang 0 - cau hoi vo nghia. Da ep p < q.
4. K10_2_3_2_1_TH nhanh cos: mang phuong an nhieu chua -sin HAI LAN, nen
   cau hoi co hai phuong an trung nhau. Da bat buoc bon phuong an phan biet.
5. K10_2_3_4_3_VDC goi input() de hoi tu luan hay trac nghiem, va GOI LUON
   ham o cuoi tep. Ca hai deu lam TREO ngan hang luc nap mo-dun. Da bo.
6. Can bac hai so chinh phuong van de nguyen dang "can 16" thay vi "4".
   Nay dung sympy nen tu rut gon.
7. Cau tu luan cu lao chi co MOT y - trai quy uoc da chot. Da tach dung
   theo hai buoc cua chinh loi giai cu: (a) tinh goc ACB, (b) tinh AC.

## Mot loi CHINH CLAUDE tu tao ra roi tu bat duoc

Khi viet lai dang "gia tri nao co the xay ra", Claude mo rong phuong an
nhieu sang \tan va \cot: "$\tan\alpha = 2$". Nhung tan cua goc khoang
63 do DUNG BANG 2 - thanh ra cau hoi co hai dap an dung. Ban cua co Lan
chi dung sin/cos nen khong vuong. Da tra lai dung nhu ban cua co va ghi
chu canh bao ngay trong ham.

## Da kiem chung the nao

1. Diem tren nua duong tron don vi: 1600 truong hop, deu that su nam tren
   duong tron (x^2 + y^2 = 1) va o nua tren.
2. Soi TUNG PHUONG AN cua hai dang de sai nhat: dang may tinh cam tay
   (1200 phuong an) va dang "gia tri co the xay ra" (1200 phuong an) -
   moi cau dung mot phuong an dung, 0 sai.
3. Doi chieu DOC LAP bang toa do / vecto: dinh li cosin (300 bo), ban kinh
   ngoai tiep (300 bo), dinh li sin (400 bo), va bai toan tau chay - dung
   VECTO HUONG DI THAT (N goc E roi S goc E) de kiem lai goc ABC = goc1 +
   goc2 (500 bo). Tat ca 0 lech.
4. Bien dich THAT 20 cau cua 10 dang moi ra PDF 7 trang, 0 loi; doc lai
   PDF va XEM ANH ba trang co hinh ve - ca ba hinh (nua duong tron, dam
   lay, cu lao) deu ve ra dung.
5. Ra de that 8 lan cho chuong 3: 36 cau, 0 cho thieu, 0 loi.
6. 304 bai test qua, 2 bo qua (hai ham Dung/Sai cua chuong 1 dang cho).

## Mot viec can co Lan quyet: HINH VE va WEB

answer_parser_service danh dau co_hinh_ve = True cho cau co tikzpicture,
va cau do KHONG duoc dua vao phan lam bai truc tiep tren web (chi ra PDF).
Trong 8 de chuong 3 vua ra thu co 7 cau co hinh. Nghia la them hinh thi de
PDF dep hon nhung cau do bien mat khoi trang lam bai cua hoc sinh. Ba huong:
  (a) giu nguyen - hinh chi phuc vu PDF;
  (b) bo hinh o nhung dang van du du kien de giai;
  (c) dung LaTeX dich TikZ ra anh SVG/PNG roi luu lai cho web hien - viec
      nay la tinh nang moi, phai co Lan dong y truoc.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.86 - 2026-09-27

## 1. Y d) cau Dung/Sai: bo cong thuc ngoai sach giao khoa

Co Lan bat duoc: "do dai duong phan giac phai qua bai hinh hoc... ko su dung
cac cai khong co trong sach giao khoa. Neu tach dien tich thanh 2 phan, hoc
sinh co the su dung cac cong thuc thuoc chuong tinh duoc ko. neu duoc thi de lai."

Co dung. Loi giai cu viet "Ma sin A = 2 sin(A/2) cos(A/2)" - do la CONG THUC
NHAN DOI, lop 11 moi hoc. Hoc sinh lop 10 khong theo duoc.

Nhung cach tach dien tich thi CUU DUOC, vi goc A o day chi la 60 hoac 120 do
nen ca sin A lan sin(A/2) deu TRA THANG BANG:

    A = 120 -> nua goc 60,  sin 60 = can3/2,  sin 120 = can3/2  -> AD = bc/(b+c)
    A = 60  -> nua goc 30,  sin 30 = 1/2,     sin 60  = can3/2  -> AD = can3.bc/(b+c)

Loi giai moi chi dung ba thu, deu trong tam tay hoc sinh:
  - S = 1/2 . canh . canh . sin(goc xen giua)   -> cong thuc dien tich, bai 6
  - bang gia tri luong giac goc dac biet         -> bai 5
  - phan giac chia goc A thanh hai goc bang nhau -> hinh hoc lop 7
KHONG con cong thuc nhan doi, KHONG con cong thuc do dai phan giac.

Phuong an sai doi lai cho co y nghia: lay nham sin cua NUA goc.
Da kiem chung lai bang toa do (tim giao diem phan giac voi BC): 11 tam giac,
0 lech. Dong thoi doi het \frac sang \dfrac trong hai ham Dung/Sai.

## 2. HINH VE HIEN DUOC TREN WEB

Co Lan: "phai co hinh ca tren web. ko the ko co hinh. se bi sai muc do cua
cau. co hinh muc do se de hon. hoac phuc tap hon (vi du bai ham bac 2 - ko co
hinh sao lam cac muc do nhin hinh ra dinh, truc doi xung)".

Truoc day cau co TikZ bi danh dau co_hinh_ve va BI LOAI khoi phan lam bai
truc tiep, chi con trong PDF. Trong 8 de chuong 3 ra thu co 7 cau nhu vay.

Nay dich hinh ra anh:

    app/services/hinh_ve_service.py   (moi)
      - tim moi doan \begin{tikzpicture}...\end{tikzpicture} trong de bai
      - ghep vao DUNG phan dau cua khung de (latex_template.tex) roi dich
        bang xelatex -> PDF -> anh, nen hinh tren web giong het trong PDF
      - may nao thieu goi (tabvar, bclogo, esvect...) thi tu lui ve mot
        phan dau RUT GON chi co tikz/tkz-euclide/pgfplots
      - dich ra moi dinh dang lam duoc roi GIU CAI NHE NHAT: hinh con song
        ve bang plot[smooth] cho ra SVG 2,2 MB tu pdftocairo nhung chi 20 KB
        tu dvisvgm; trang lam bai cua hoc sinh hay mo bang 3G nen chon nhe
      - luu theo ma bam sha1 cua doan TikZ: mot hinh chi dich mot lan

    answer_parser_service   giu lai hinh_tikz thay vi vut di
    exam_assembler_service  dich hinh NGAY LUC SINH DE (may dang chay LaTeX
                            san roi) nen hoc sinh mo trang khong phai cho
    exam.py                 duong moi GET /hinh/{ma} tra anh, cache 1 nam
    lam_bai.html            hien <img>, va cau co hinh nay DUOC LAM binh
                            thuong (truoc day bi bo qua khi thu bai lam)

Hinh hong thi khong lam vo de: cau van ra, chi la khong co anh, va luc do
web moi hien ghi chu "xem trong PDF" nhu cu.

    scripts/kiem_tra_hinh.sh (moi)  chay tren VPS de xem may co du do nghe
    data/hinh_cache/  da cho vao .gitignore (tu sinh lai duoc)

## Da kiem chung the nao

1. Dich that ba hinh cua chuong 3 (nua duong tron don vi, dam lay, cu lao):
   6 KB PNG / 5 KB SVG / 20 KB SVG, moi hinh 1,5s lan dau, 0,000s lan sau.
2. XEM ANH hinh cu lao sau khi dich - song, cu lao, cay, tam giac ABC va
   nhan 65 do, 85 do, 40 deu dung.
3. Chay CA DUONG DAY: sinh cau -> trich de bai -> dich hinh -> tra duong
   dan anh, ca ba dang deu ra anh va phan CHU cua de bai van con nguyen.
4. tests/test_hinh_ve.py (4 bai): tim dung doan TikZ, ma bam on dinh va
   phan biet, de bai giu chu nhung khong lot ma TikZ ra cho hoc sinh.
5. 308 bai test qua, 2 bo qua.

## Con phai lam tren VPS

Chay "bash scripts/kiem_tra_hinh.sh". Neu bao thieu cong cu doi PDF sang
anh thi cai: apt-get install -y poppler-utils (va texlive-extra-utils neu
muon co pdfcrop cat vien cho sat). Khong ssh duoc tu may ao cua Claude nen
chua tu kiem tra duoc cho nay.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.87 - 2026-09-27

## Va loi canh bao ky tu thoat, va sua lai script kiem tra

Co Lan chay scripts/kiem_tra_hinh.sh thi Python in ra giua man hinh:

    hinh_ve_service.py:10: SyntaxWarning: "\e" is an invalid escape sequence

Docstring co viet \end{tikzpicture} nhung khong phai chuoi tho (raw string)
nen Python hieu "\e" la ky tu thoat khong hop le. Python 3.12 tro len bao
SyntaxWarning; ban 3.10 tren may ao cua Claude chi bao DeprecationWarning
nen KHONG THAY - phai co may cua co Lan moi lo ra.

Da va 5 cho (1 trong hinh_ve_service.py, 4 trong L10_C3.py).

tests/test_ma_nguon_sach.py (moi): chay tren MOI tep .py cua du an, bat loi
nay ngay. Ngan hang de day chuoi LaTeX nen chuyen nay chac chan con lap lai.
64 tep, 0 canh bao.

## Script kiem tra: noi ro dang kiem tra MAY NAO

Co Lan chay tren may Mac chu khong phai VPS - ma web chay tren VPS. Script
cu khong noi gi nen khong biet. Nay script:
  - in ten may va thu muc, va noi thang neu khong phai VPS, kem san lenh
    ssh de chay lai cho dung cho
  - canh bao khi chi co MOT cong cu doi PDF sang anh: van chay duoc nhung
    khong co cai du phong, va khong chon duoc dinh dang nhe nhat
  - ket luan ro mot dong o cuoi: du do nghe hay chua

Ket qua tren may Mac cua co Lan: chi co dvisvgm (thieu pdftocairo, pdftoppm).
Van dich duoc hinh, nhung nen cai them: brew install poppler

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.88 - 2026-09-28

## Loi chi xay ra TREN VPS: hinh lot thom giua trang A4

Tim ra khi dung nghi vi sao may ao cua Claude khong gap loi nay duoc.

hinh_ve_service dich hinh bang chinh phan dau (preamble) cua khung de, de
hinh tren web giong het trong PDF. Nhung khung de la \documentclass{book}
kho A4 co goi geometry - dich MOT hinh ra se duoc ca mot trang giay A4 voi
hinh be ti o goc. Da do that:

    preamble nguyen goc (book + geometry) -> trang 595 x 842 pt  (A4)
    sau khi sua                           -> trang  65 x  69 pt  (vua hinh)

Vi sao truoc khong thay: may ao cua Claude THIEU tabvar, bclogo, esvect nen
duong "preamble day du" luon hong va tu lui ve preamble rut gon, ma preamble
rut gon dung \documentclass{standalone} - tu cat sat vien. VPS co du goi nen
se di duong day du, va do moi la duong bi loi. Da gia lap VPS bang cach tao
bon tep .sty rong roi cho vao TEXINPUTS de di dung duong do ma thu.

Cach sua: khi dung preamble day du thi doi \documentclass thanh
standalone[preview,border=4pt] va bo goi geometry. Khong phu thuoc pdfcrop
co hay khong (may ao thieu pdfcrop, may co Lan co).

Da do lai sau khi sua, di duong preamble DAY DU: SVG 166 x 143 pt,
PNG 350 x 238 px - vua khit hinh.

## TEXINPUTS: noi them chu khong de len

dich_hinh dat TEXINPUTS de tim ex_test.sty trong repo, nhung dat de len
TEXINPUTS san co cua may. Nay noi them vao sau.

## 'day web' tu kiem tra do nghe ve hinh

Co Lan chay kiem_tra_hinh.sh o /root nen bao "No such file or directory" -
phai cd vao /root/NganHangDe moi thay. Khong bat ai phai nho duong dan:
day.sh nay tu chay buoc kiem tra tren VPS sau khi cap nhat xong, va in mot
dong ket luan; neu thieu do nghe thi in luon lenh cai dat.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.89 - 2026-09-28

## Nhap chuong 9 lop 10 (Xac suat) tu tep LopXChuong9.py cua co Lan

Co Lan gui 9 tep chuong cua lop 10 (124 ham). Lam theo thu tu co chon:
chuong da theo form moi truoc. Dot nay la CHUONG 9.

    data/python_bank/toan10/L10_C9.py   13 ham
    data/python_bank/DefChung.py        dung lai mo-dun dem dung chung

13/13 dang chay duoc va DUNG LOAI cau. Chuong 9: 13/27 dang da co ham.

## Doi ten theo ID ngan hang

    K10_9_TN_1_H                    -> L10_C9_B27_TH154_MC_A_01
    K10_9_TN_2_VD                   -> L10_C9_B27_VD155_MC_A_01
    K10_9_TN_3_VD                   -> L10_C9_B27_VD155_MC_B_01  (dang moi)
    K10_9_TN_4_B                    -> L10_C9_B26_NB144_MC_A_01
    K10_C9_B26_XacSuatBienCo_MC_VD  -> L10_C9_B27_TH152_MC_A_01
    K10_9_Ngan_1_VD                 -> L10_C9_B27_VD155_SA_A_01  (dang moi)
    K10_9_Ngan_3_VD                 -> L10_C9_B27_TH151_SA_A_01
    K10_9_Ngan_4_VD                 -> L10_C9_B27_TH154_SA_A_01
    K10_9_DS_1_VD                   -> L10_C9_TF_A_01
    K10_9_DS_2_VD                   -> L10_C9_TF_B_01
    K10_9_DS_3_VDC                  -> L10_C9_TF_C_01            (dang moi)
    K10_9_DS_4_VD                   -> L10_C9_TF_D_01            (dang moi)
    K10_9_DS_5_VD                   -> L10_C9_TF_E_01            (dang moi)

Them 5 dang vao Mapping.

## Kiem chung noi dung KHONG bi lam sai lech

Chay ham goc cua co Lan va ham da doi ten voi CUNG MOT HAT NGAU NHIEN roi
so tung ky tu: 12/13 ham ra ket qua GIONG HET. Ham thu 13 khong so duoc vi
ban goc bi loi (xem duoi).

## Cac loi da va

1. K10_C9_B26_XacSuatBienCo_MC_VD goi np.random.randint(...) - nhung trong
   tep nay np CHINH LA numpy.random, nen np.random la ham random(), khong co
   .randint. Ham nem AttributeError, KHONG ra duoc cau nao. Doi thanh
   np.randint(...). Da do lai dap an: gieo 9 lan, xac suat co it nhat mot
   lan mat 2 cham = 1 - (5/6)^9 = 0,81 - dung.

2. K10_9_TN_4_B de \loigiai{} RONG. Tro giang AI chi duoc lay dap an tu day
   nen bat buoc phai co loi giai; da viet phan giai thich cho ca bon phuong
   an (hai bien co xung khac, hop hai bien co khac khong gian mau...).
   Dong thoi doi ID: de hoi ve QUAN HE GIUA HAI BIEN CO chu khong phai tinh
   xac suat, nen thuoc NB144 chu khong phai TH151.

3. Nam ham trac nghiem khai bao (socau, dang) KHONG co gia tri mac dinh.
   Ngan hang goi func(socau) va dua vao mac dinh nen nem TypeError. Da dat
   dang=1 theo dung quy uoc (MC -> 1, SA -> 2/3).

4. Loi goi ham o muc mo-dun (print(...)) - nap mo-dun la chay ngay. Da bo.

5. Nam canh bao ky tu thoat (\Omega, \dfrac). Sua bang cach nhan doi dau
   gach cheo, KHONG doi sang chuoi tho, vi trong cung chuoi con co "\\ \\"
   ma doi sang raw se lam doi ket qua in ra.

## Mot ham KHONG nhap

K11_9_TN_2_H - chinh co Lan ghi chu "danh cho lop 11". Ngoai ra ham nay con
hai loi: (a) v = [mat, xac_suat_mat] chi co HAI phan tu nhung dong sau lai
lay v[0] den v[3] -> IndexError; (b) de hoi "xac suat xuat hien mat a HOAC
mat b" thi phai CONG hai xac suat, nhung dap an lai lay TICH, con tong thi
de lam phuong an nhieu - tuc dap an va nhieu bi doi cho.

## Phu thuoc moi

num2words (viet so bang chu tieng Viet) - da them vao requirements.txt.
VPS phai cai: pip install num2words

## Sua hai bai test

- test_loai_cau goi ham bang hai tham so cung; nay goi qua chinh
  _call_generator_function nhu ngan hang goi that (soi chu ky ham), vi co
  ham cua co Lan chi nhan mot tham so socau.
- Nam ham Dung/Sai chuong 9 chua xep bon y theo bac NB -> TH -> VD -> VDC,
  da ghi vao CHUA_XEP_BAC cho co Lan xem lai.

## Da kiem chung the nao

1. So tung ky tu voi ban goc: 12/13 ham giong het.
2. 13/13 dang chay qua duong ra de that, dung loai cau, 0 loi.
3. Bien dich THAT 26 cau (13 dang x 2) ra PDF 10 trang, 0 loi.
4. Soi loi giai tung dang: sau khi va, ca 13 dang deu co loi giai.
5. 382 bai test qua, 7 bo qua.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.90 - 2026-09-28

## Chan mot loi TREO trong math_type (anh huong ca ngan hang)

Do thu ham K10_3_3_1_1_H cua co Lan thi thay no TREO 4/5 lan. Lan theo thi
loi nam trong chinh math_type.py:

    nhieuda = random.sample(dsnhieu, 3)
    while len(set([dapso, nhieuda[0], nhieuda[1], nhieuda[2]])) < 4:
        nhieuda = random.sample(dsnhieu, 3)      # KHONG CO LOI THOAT

Neu danh sach nhieu chi co dung ba phan tu ma trong do co hai phan tu trung
nhau (hoac trung dap so) thi random.sample luon tra ve dung ba phan tu ay -
vong lap quay mai khong dung, TREO ca lan ra de, khong bao gi het.

Nay thay bang _chon_ba_nhieu(dapso, dsnhieu): loc trung mot lan, du thi
lay, khong du thi nem NhieuTrungError kem danh sach nhieu de con sua.

Gom luon cac loi "cau hong nhung de van phai ra" ve mot lop CauHongError;
LoaiCauSaiError va NhieuTrungError deu ke thua no, bo rap de chi phai bat
mot loai - cau hong thi BAO THIEU chu khong lam vo de.

## Nhap 6 dang chuong 3 co Lan da tu chuyen form

Co Lan chot: ban cua co lam goc, bo ban Claude viet hom qua.

    K10_3_3_1_1_H   -> L10_C3_B5_NB029_MC_B_01   (thay ban Claude)
    K10_3_3_1_2_H   -> L10_C3_B5_NB029_MC_C_01   (thay ban Claude)
    K10_3_3_3_1_H   -> L10_C3_B6_TH032_MC_A_02   (thay ban Claude)
    K10_3_3_4_1_H   -> L10_C3_B6_VD036_MC_B_01   (thay ban Claude; hinh
                                                  dam lay cua co co nhan
                                                  canh va hai goc, dep hon)
    K10_3_3_4_3_H   -> L10_C3_B6_VD036_MC_C_01   (thay ban Claude)
    K10_3_3_4_3_TF  -> L10_C3_TF_C_01            (DANG MOI)

Chuong 3 lop 10: 27/27 dang da co ham, 0 loi.

## Cac loi da va khi nhap

1. K10_3_3_1_1_H: gom nhieu roi moi loc trung TRONG vong lap, nen neu danh
   sach da du ba phan tu ma co hai cai giong nhau thi vong lap khong chay,
   va math_type nhan [x, y, y] -> treo. Nay dung _ba_nhieu, bao dam ba
   phuong an doi mot khac nhau. Do lai: 40/40 lan chay tron.
   Loc luon phuong an co mau bang 1 (\dfrac{...}{1}) - nhin rat vo li.
2. Bo lenh goi ham o muc mo-dun.
3. Va 9 chuoi co ky tu thoat hong. Dung bo phan tich cu phap (tokenize) de
   CHI sua chuoi thuong, khong dung den chuoi tho fr"""...""" - neu sua bua
   bang regex ca tep se lam hong cac chuoi tho von da dung.
4. Dat mac dinh dang=1 cho cac ham trac nghiem.

## Con lai o chuong 3 (chua lam)

Hai ham Dung/Sai con o form cu - K10_3_3_3_2_TH_DS va K10_3_3_3_4_VD_DS.
Chua nhap vi ca hai deu goi dc.GiaiTamGiac_Goc() (hoac _Canh()) SAU LAN,
moi lan tra ve mot tam giac ngau nhien KHAC NHAU, nen sau so A, B, C, a, b,
c khong thuoc cung mot tam giac - de bai khong khop nhau. Muon nhap thi
phai goi mot lan roi lay ca sau so, va viet lai loi giai (ban cu de
\loigiai{} rong). De dot sau, lam cung luc voi cac ham can DefChung.

## Danh dau dang do Claude tu them vao Mapping

Theo yeu cau cua co Lan: moi dong Mapping do Claude dat ID deu co them
truong "ghi_chu" ghi ro. Da danh dau nguoc lai cho 15 dong da them truoc do
(chuong 3: 10 dong, chuong 9: 5 dong). Quy uoc ghi trong docs/04_ID_STANDARD.md.
Tim nhanh:  grep -rn "CLAUDE THEM" data/mapping/

## Da kiem chung the nao

1. Ham NB029_MC_B_01 sau khi va: 40/40 lan chay tron (truoc do treo 4/8).
2. 27/27 dang chuong 3 chay qua duong ra de that, dung loai cau, 0 loi.
3. Bien dich THAT 12 cau cua 6 dang moi nhap ra PDF 9 trang, 0 loi.
4. Soi lai: 0 phuong an co mau bang 1 trong 120 cau.
5. 383 bai test qua, 8 bo qua.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.91 - 2026-09-28

## Them 11 dang cho chuong 3, de ra de da dang hon

Co Lan: "moi dang can nhieu ID de... vao dang chon 1 bai, nhung moi lan vao
no ra khac de chu ko chi khac so. de se da dang hon."

Dung quy uoc: chu cai A, B, C sau loai cau la cac DANG DE KHAC NHAU cua
cung mot yeu cau can dat (hoi cai khac, cho du kien khac); con _01 _02 moi
la cung mot de doi so.

Truoc dot nay co yeu cau chi co mot dang duy nhat:

    TH030  1 dang  ->  3 dang
    TH032  2 dang  ->  4 dang
    TH034  2 dang  ->  4 dang

Chuong 3 lop 10: 27 -> 38 dang, ca 38 deu da co ham.

## Muoi mot dang moi

    Bai 5
      TH030_MC_B  biet mot gia tri luong giac + khoang cua goc -> gia tri con lai
      TH030_SA_A  biet cosin (so thap phan) -> tim sin
      TH031_SA_B  rut gon bieu thuc bang he thuc co ban va quan he hai goc bu
    Bai 6
      TH032_MC_B  biet BA CANH -> tinh cosin mot goc (dinh li cosin dung nguoc)
      TH032_SA_B  biet ba canh -> so do goc (60, 90 hoac 120 do)
      TH033_SA_B  dinh li sin: biet mot canh va hai goc -> canh con lai
      TH034_MC_B  cong thuc Heron -> dien tich
      TH034_SA_B  ban kinh duong tron noi tiep, dung S = p.r
      TH035_MC_C  nhan dang tam giac nhon / vuong / tu
      VD036_SA_B  thuc te: dien tich manh dat tam giac (Heron)
      VD036_TL_C  thuc te (tu luan 2 y): tinh canh con lai va dien tich

Moi dong Mapping deu co "ghi_chu" danh dau Claude dat ID.

## Lam sao so lieu luon dep

BANG_HERON: quet toan bo tam giac ba canh nguyen (canh <= 30) giu lai
nhung tam giac vua co DIEN TICH NGUYEN vua co BAN KINH NOI TIEP NGUYEN -
duoc 24 tam giac. Nho vay dang Heron va dang duong tron noi tiep khong bao
gio ra so le.

BO_BA_PYTAGO cho cac dang "biet sin tim cos": ket qua luon la phan so dep.
BO_BA_THAP_PHAN rieng cho dang tra loi ngan: chi lay bo ba ma thuong so co
so thap phan huu han (3-4-5 va 7-24-25), nen dap an go vao o tra loi duoc.

## Mot loi tu phat hien khi bien dich

TH033_SA_B ban dau tra dap an la can thuc: \shortans{ \dfrac{10\sqrt{3}}{3}}
- vua thieu dau $ (LaTeX bao 18 loi), vua SAI VE BAN CHAT: cau tra loi ngan
thi hoc sinh go MOT SO vao o tra loi, khong go duoc can thuc. Da doi sang
dap an lam tron hai chu so thap phan, va de bai noi ro "lam tron den hang
phan tram"; loi giai van giu ca gia tri dung lan gia tri gan dung.

## Da kiem chung the nao

1. BANG_HERON: do lai ca 24 tam giac bang cong thuc Heron va S = p.r, dung het.
2. BO_BA_PYTAGO va BO_BA_THAP_PHAN: kiem a^2 + b^2 = c^2, dung het.
3. Dang nhan dang tam giac: 200 cau, DOC LAP tinh lai cosin goc lon nhat roi
   doi chieu - 0 sai. Phan bo: 92 tu, 70 vuong, 38 nhon.
4. Dang cosin tu ba canh: 120 cau, doi chieu bang toa do - 0 lech.
5. Dang dinh li sin: 120 cau - 0 lech.
6. 38/38 dang chay qua duong ra de that, dung loai cau, 0 loi.
7. Bien dich THAT 22 cau cua 11 dang moi ra PDF 6 trang, 0 loi; doc lai
   doi chieu (5-12-13 -> p=15, S=30; 20-24-... -> S=96).
8. Ra de that 12 lan: 49 cau, dung 12 dang khac nhau.
9. 390 bai test qua, 8 bo qua.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.92 - 2026-09-29

## 'day web' mo ket noi ssh thu hai - bi hoi mat khau roi dut

Co Lan chay day web thi thay:

    Dang kiem tra do nghe ve hinh tren VPS...
    root@nganhangdechv.tech's password:
    Connection closed by 103.82.27.226 port 22

Buoc truoc do (git pull + restart) vao bang khoa binh thuong, chi buoc kiem
tra hinh moi bi hoi mat khau - vi no MO MOT KET NOI SSH THU HAI.

Da gop: mot ket noi ssh duy nhat lam het moi viec tren VPS (keo ma nguon,
khoi dong lai dich vu, kiem tra thu vien, kiem tra do nghe ve hinh), roi
doc ket qua o may cua co Lan. Vua nhanh vua khong dinh chuyen xac thuc lan hai.

Them mot buoc kiem tra nua trong cung ket noi do: VPS co thu vien num2words
khong (chuong 9 can). Thieu thi in ro lenh cai.

Dong ket luan cuoi khong con bao "XONG" khi VPS van con viec phai lam.

## Loi nap mo-dun lam VO CA DE - nay chi bao thieu

VPS da keo ma nguon chuong 9 nhung co the chua co num2words. Khi do
_load_chapter_module goi exec_module se nem ImportError, va loi nay BAY
THANG RA NGOAI, lam vo ca de - ke ca de cua chuong khac.

Nay bat lai va doi thanh GeneratorNotFoundError: he thong bao thieu dung
cho, con cac chuong khac van ra de binh thuong. Da thu that bang cach ep
import num2words that bai: bao thieu dung, khong vo de.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.93 - 2026-09-29

## Cai thu vien tren VPS: pip bi Ubuntu chan, va phai dung DUNG con python

Co Lan chay pip tren VPS thi gap:

    error: externally-managed-environment   (PEP 668)

Ubuntu 24.04 tro len khong cho pip cai thang vao Python he thong.

Nay day.sh tu tim con python ma dich vu dang chay:

    systemctl show -p ExecStart --value nganhangde

roi kiem num2words bang CHINH con python do (neu dich vu chay trong venv
thi python3 he thong va python cua dich vu la hai con khac han - kiem nham
con se ra ket luan sai), va in ra dung lenh can go:

    venv        -> <python cua venv> -m pip install -r requirements.txt
    he thong    -> python3 -m pip install --break-system-packages -r requirements.txt

Ghi them muc huong dan vao docs/14_DEPLOYMENT.md, kem luu y: "day" la lenh
tat tren MAY MAC, khong co tren VPS - dang trong ssh thi phai exit ra da.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.94 - 2026-09-29

## Nhap chuong 2 lop 10 (Bat phuong trinh bac nhat hai an)

    data/python_bank/toan10/L10_C2.py   8 ham / 6 dang
    Chuong 2: 6/14 dang da co ham.

    K10_2_3_1_1_H       -> L10_C2_B3_NB022_MC_A_01
    K10_2_3_1_1_NB      -> L10_C2_B3_NB022_MC_A_02   (bien the cung dang)
    K10_CheckDiemBPT_H  -> L10_C2_B3_NB023_MC_A_01
    K10_2_3_2_1_H       -> L10_C2_B3_TH024_MC_A_01   (co hinh)
    K10_2_3_2_1_TH      -> L10_C2_B3_TH024_MC_A_02   (co hinh, bien the)
    K10_2_3_2_2_TH      -> L10_C2_B4_TH027_MC_A_01   (co hinh)
    K10_2_3_3_2_VD      -> L10_C2_B4_TH027_MC_B_01   (DANG MOI)
    K10_2_3_3_1_H       -> L10_C2_B4_VD028_MC_A_01

## Bon loi da va

1. d0.is_integer() (5 cho) - int.is_integer() chi co tu Python 3.12, ma may
   co Lan dang chay Python 3.10 nen HAI HAM NEM LOI NGAY TREN MAY CO. Doi
   thanh (int(d0) == d0), chay duoc moi ban Python.
2. latex(bien_ngau_nhien ^ 3) - trong Python dau ^ la phep XOR chu khong
   phai luy thua, nen sympy Symbol nem TypeError. Doi thanh ** 3.
3. while N == M ... dung bien N khi N CHUA duoc gan -> UnboundLocalError.
   Da gan N truoc vong lap va rut gon dieu kien (hai ve cua dieu kien cu
   von la mot).
4. Bo lenh goi ham o muc mo-dun; va 2 chuoi ky tu thoat.

## Hai ham KHONG nhap

K10_2_3_1_2_NB - de hoi "Bat phuong trinh nao sau day LA bat phuong trinh
bac nhat hai an?" nhung CA BON PHUONG AN DEU KHONG PHAI. Vi du mot cau:

    dap an danh dau:  343(x-4)^2 y <= -3     (bac ba)
    cac phuong an:    -5xy + 6y >= -7        (co xy)
                      -5x^2 - 2y >= -3       (co x binh phuong)
                      4x - 9y - z <= 9       (ba an)

Loi giai con tu mau thuan: "Bien doi phuong an dung, ta thay cac an x va y
deu chi co bac lon nhat la 1" - sai hien nhien voi (x-4)^2 y. Soi 40 cau,
40 cau deu khong co phuong an nao dung. Can co Lan sua lai phan sinh dap an.

K10_2_4_1_1_VDC_TL - goi TL_answer(debai, giai, "0,5 diem", dang), nhung
math_type.py KHONG CO ham ten TL_answer. Ngoai ra day la cau tu luan chi co
MOT y, trai voi quy uoc da chot (tu luan phai tu hai y tro len). Muon nhap
thi phai tach thanh hai y, vi du: (a) lap he bat phuong trinh va tim toa do
cac dinh cua mien nghiem; (b) tim gia tri lon nhat cua F.

## Kiem chung noi dung KHONG bi lam sai lech

Chay ham goc va ham da doi ten voi CUNG hat ngau nhien (ca random lan
numpy.random) roi so tung ky tu: 8/8 ham GIONG HET.

## Kiem chung doc lap dang "mien nghiem la da giac gi"

Tu giai he bat phuong trinh bang phan so huu ti: lay giao diem tung cap
duong bien, giu lai diem nao thoa man CA HE, roi dem so dinh. Soi 120 cau:
0 lech. Ghi nhan them: phan bo chi ra "tam giac" (55) va "ngu giac" (65) -
khong bao gio ra tu giac hay luc giac, nen hai phuong an do khong bao gio
la dap an. Khong sai, nhung co Lan co the noi rong khoang tham so cho da dang.

## Da kiem chung the nao

1. So tung ky tu voi ban goc: 8/8 ham giong het.
2. 120 cau dang "da giac gi" doi chieu bang cach tu dem dinh: 0 lech.
3. Soi tay dang "nhan ra BPT bac nhat hai an": dap an luon dung.
4. 6/6 dang chay qua duong ra de that, dung loai cau, 0 loi.
5. Bien dich THAT 16 cau ra PDF 9 trang, 0 loi (co ca cau co hinh TikZ).
6. 391 bai test qua, 8 bo qua.

## Tong ket lop 10 sau dot nay

    chuong 1   34 dang,  34 co ham
    chuong 2   14 dang,   6 co ham
    chuong 3   38 dang,  38 co ham
    chuong 9   27 dang,  13 co ham
    con lai (4, 5, 6, 7, 8) chua co ham
    LOP 10: 288 dang, 91 da co ham (32%)

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.95 - 2026-09-29

## Chuong 3: them 9 dang, phu cac LOAI CAU con trong (38 -> 47 dang)

Co Lan: "cung 1 dang co the ra 3 den 4 loai, tu nhieu lua chon, dung sai,
tra loi ngan, tham chi ca tu luan... 1 ID mapping da co rat nhieu ID ham roi."

Soi lai bang loai cau cua chuong 3 thi thay lo ro:

    KHONG CO CAU TU LUAN NAO ngoai VD036, va NB029 chi toan trac nghiem.

Dot nay lap cac o trong do:

    NB029   MC A,B,C,D                     -> them SA_A
    TH030   MC A,B  SA A                   -> them TL_A
    TH032   MC A,B  SA A,B                 -> them TL_A
    TH033   MC A,B  SA A,B                 -> them TL_A
    TH034   MC A,B  SA A,B                 -> them TL_A
    TH035   MC A,B,C  SA A                 -> them SA_B, TL_A
    Dung/Sai theo chuong: A,B,C            -> them D, E

Chuong 3: 47/47 dang deu da co ham.

## Chin dang moi

    NB029_SA_A  doc sin / cosin tu toa do diem tren nua duong tron don vi
    TH030_TL_A  biet sin va khoang goc -> tinh cosin, roi tinh gia tri bieu thuc
    TH032_TL_A  dinh li cosin: tinh canh thu ba, roi tinh cosin mot goc khac
    TH033_TL_A  dinh li sin: tinh ban kinh ngoai tiep, roi tinh mot canh
    TH034_TL_A  Heron: tinh dien tich, roi tinh ban kinh duong tron noi tiep
    TH035_SA_B  giai tam giac c-g-c: so do goc con lai (lam tron)
    TH035_TL_A  giai tam giac khi biet mot canh va hai goc ke
    TF_D        gia tri luong giac doc tu toa do diem tren nua duong tron
    TF_E        dinh li sin, cong thuc dien tich va quan he giua chung

Hai ham Dung/Sai moi deu xep bon y theo bac NB -> TH -> VD -> VDC, nen qua
duoc tests/test_cau_dung_sai.py ma khong can ghi vao danh sach cho.

## De so lieu dep va dap an tra loi ngan la MOT SO

Cau tu luan TH030_TL_A: he so cua bieu thuc P duoc chon la boi cua mau so
(huyen cua bo ba Pythagore), nen P luon ra SO NGUYEN.
Cau tra loi ngan NB029_SA_A: chi lay bo ba co thuong so thap phan huu han.
Cau tra loi ngan TH035_SA_B: dap an la so do goc lam tron hai chu so.

## Da kiem chung the nao

1. TH033_TL_A: 72 truong hop, doi chieu DOC LAP bang toa do (dung ban kinh
   ngoai tiep tu ba dinh, va canh tu dinh li sin) - 0 lech.
2. Heron / r = S/p / R = abc/(4S): do lai ca 24 tam giac trong BANG_HERON - 0 lech.
3. TH035_SA_B: 80 cau, tu tinh lai goc B bang arccos - 0 lech.
4. TF_D: 60 cau, kiem diem co THUC SU nam tren duong tron don vi (x^2+y^2=1) - dung het.
5. Chin ham deu chay 15/15 lan, dung so cau yeu cau.
6. 47/47 dang chay qua duong ra de that, dung loai cau, 0 loi.
7. Bien dich THAT 18 cau ra PDF 7 trang, 0 loi; doc lai doi chieu
   (6-8-10 -> p=12, S=24, r=2).
8. 402 bai test qua, 8 bo qua.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.96 - 2026-09-29

## Chuong 2: viet ham cho 8 dang con trong + 1 dang moi (6 -> 15 dang co ham)

Truoc dot nay chuong 2 co 14 dang nhung chi 6 dang co ham, va TOAN LA trac
nghiem: khong co cau tra loi ngan, tu luan hay dung/sai nao. Nay 15/15 dang
deu da co ham.

    NB023   MC_A          -> them SA_A (dang moi)
    NB025   (chua co ham) -> MC_A
    TH024   MC_A, MC_B    -> them TL_A
    NB026   (chua co ham) -> MC_A
    TH027   MC_A, MC_B    -> them TL_A
    VD028   MC_A          -> them SA_A, TL_A
    TF      (chua co ham) -> TF_A, TF_B

## Chin dang moi

    NB023_SA_A  tinh gia tri ve trai cua bat phuong trinh tai mot diem
    NB025_MC_A  chon bat phuong trinh mo ta dung tinh huong thuc te
                (mua but, gio cong xuong may, khoi luong hang tren xe)
    TH024_TL_A  cac buoc ve mien nghiem: tim hai giao diem cua duong bo voi hai truc
    NB026_MC_A  nhan ra he bat phuong trinh bac nhat hai an
    TH027_TL_A  mien nghiem la tam giac vuong: tim ba dinh, tinh dien tich
    VD028_SA_A  gia tri lon nhat cua F = px + qy tren mien nghiem
    VD028_TL_A  bai toan toi uu thuc tien (xuong san xuat hai loai san pham)
    TF_A        bat phuong trinh bac nhat hai an
    TF_B        he bat phuong trinh va bai toan toi uu

Hai ham Dung/Sai deu xep bon y theo bac NB -> TH -> VD -> VDC.

## De so lieu luon dep: chon DINH truoc, viet bat phuong trinh sau

_mien_tu_giac() khong sinh bat phuong trinh roi moi giai tim dinh (lam nhu
the giao diem hay ra phan so xau). Nguoc lai: chon truoc ba dinh nguyen
P(m;0), Q(u;v), R(0;n) roi moi viet hai duong thang di qua chung, nen bon
dinh cua mien nghiem CHAC CHAN nguyen. Con loc them dieu kien Q nam ngoai
doan PR (de thanh tu giac loi) va F dat gia tri lon nhat tai DUY NHAT mot
dinh (de dap an khong nhap nhang).

TH024_TL_A: chon c = a.b.k nen hai giao diem voi hai truc deu nguyen.
TH027_TL_A: chon m.n chan nen dien tich m.n/2 la so nguyen.

## Da kiem chung the nao

1. Mien tu giac: 400 truong hop. TU TIM dinh bang cach lay giao tung cap
   trong bon duong bo (dung phan so huu ti) roi giu diem thoa CA HE -
   khop 100% voi bon dinh ham khai. 0 lech.
2. Gia tri lon nhat cua F: voi ca 400 mien do, QUET LUOI buoc 1/4 tren
   toan mien roi so voi gia tri lon nhat tinh tai cac dinh - 0 lech.
3. TF_A: 120 cau. Y d) dem cap so nguyen: tu dem lai - 0 sai. Y b) xet mot
   cap so co la nghiem khong: tu thay so - 0 sai.
4. Chin ham deu chay 15/15 lan, dung so cau yeu cau.
5. 15/15 dang chay qua duong ra de that, dung loai cau, 0 loi.
6. Bien dich THAT 18 cau ra PDF 8 trang, 0 loi; doc lai doi chieu
   (F(9;1) = 5.9 + 7.1 = 52 la gia tri lon nhat).
7. 411 bai test qua, 8 bo qua.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.97 - 2026-09-29

## Da ra duoc DE HE SO 1 tron ven cho bon chuong: 1, 2, 3, 9

Co Lan hoi: "lam sao de du so cau ra duoc de he so 1".

Cach do: chay CA DUONG RA DE that (blueprint -> chon cau -> goi ham sinh)
cho tung pham vi chuong, dem xem bao nhieu cho khong ra duoc cau va thieu o
dau. Luu y: chi nhin select_questions thoi thi KHONG DU, vi no mo i bao
thieu o Mapping; thieu HAM chi lo ra khi that su goi call_generator.

Truoc dot nay:

    chuong 1   6/8 cau   thieu 3 dong Mapping
    chuong 2   du cau
    chuong 3   du cau
    chuong 9   1/6 cau   thieu 9 ham

Sau dot nay, chay 20 de moi chuong:

    chuong 1   160/160 cau   DU CAU
    chuong 2   121/121 cau   DU CAU
    chuong 3    79/79  cau   DU CAU
    chuong 9   123/123 cau   DU CAU
    chuong 4, 5, 6, 7, 8: chua co ham (4 den 18 cho thieu moi chuong)

## Chuong 1: them ba dang ma tran doi nhung Mapping chua khai

    VD014_TL_A  tu luan: xet tinh dung sai cua menh de keo theo va menh de dao
    VD020_SA_A  tra loi ngan: dem phan tu tap hop trong bai toan thuc te
                (dung n(A hop B) = n(A) + n(B) - n(A giao B))
    VD021_TL_A  tu luan: phep toan tap hop chua tham so tren truc so

VD021_TL_A dung lai dung phan sinh de va loi giai da kiem chung cua dang
VD021 (_VD021_de_giai): y (a) dem so gia tri m de giao bang rong, y (b) tim
m nho nhat de giao khac rong - hai cau hoi bo sung cho nhau va cung can
n < a nen dung chung mot bo so lieu.

## Chuong 9: them tam cau NHAN BIET va mot cau tu luan

Ngan hang chuong 9 truoc do chi toan cau tinh toan muc TH/VD, khong co cau
nhan biet khai niem nao - ma ma tran de he so 1 lai doi nhung cau do.

    NB142_MC_A  nhan biet phep thu ngau nhien
    NB143_MC_A  khong gian mau (xuc xac / dong xu / rut the)
    NB145_MC_A  bien co khong the
    NB146_MC_A  bien co chac chan
    NB147_MC_A  bien co doi
    NB148_MC_A  nguyen li xac suat be
    NB149_MC_A  dinh nghia co dien cua xac suat
    NB153_MC_A  cac tinh chat co ban cua xac suat
    VD155_TL_A  tu luan: gieo hai xuc xac, mo ta khong gian mau va tinh xac suat

Cau NB148 co ghi ro trong loi giai hai cho hoc sinh hay nham: xac suat be
KHONG co nghia la "khong bao gio xay ra", va neu P(A) rat be thi
P(A ngang) = 1 - P(A) lai rat GAN 1 chu khong he be.

## Da kiem chung the nao

1. Chay 20 de he so 1 cho MOI chuong, goi ham sinh that tung cau:
   chuong 1, 2, 3, 9 ra du 100% so cau, 0 loi.
2. Quet ca lop 10 qua duong ra de: 121 dang chay dung loai cau, 0 loi.
3. Ra DE THAT cho ba chuong 1, 3, 9 roi bien dich: 17 cau, PDF 6 trang, 0 loi.
4. Muoi hai ham moi deu chay 12-15/15 lan, dung so cau yeu cau.
5. 415 bai test qua, 8 bo qua.

## Con lai de ra duoc de he so 1 cho ca lop 10

    chuong 4    4 cho thieu
    chuong 5   17 cho thieu
    chuong 6   13 cho thieu
    chuong 7   18 cho thieu
    chuong 8   11 cho thieu

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.98 - 2026-09-28

## De he so 1 ra THIEU CAU ma KHONG BAO GI - da sua

Co Lan hoi: "chuong 3 con it. co the lam them duoc khong". Do lai thi
KHONG phai do thieu dang: de he so 1 chuong 3 chi ra 5/12 cau, va nam cau
kia BIEN MAT lang le - khong ra cau, cung khong co dong
[THIEU O PYTHON --- ID: xxx] nao. Day la dieu trai voi nguyen tac "bao
thieu chu khong vo de" da chot tu truoc.

Hai nguyen nhan, deu nam o buoc CHIA CAU chu khong nam o ngan hang ham.

### 1. Chia cau cho bai KHONG CO yeu cau o muc do do

So cau duoc chia ve tung bai theo TI LE SO TIET, hoan toan khong kiem tra
bai ay trong Curriculum co yeu cau nao o muc do dang xet hay khong.
Chuong 3 chi co DUNG MOT yeu cau muc NB (bai 5) va DUNG MOT yeu cau muc VD
(bai 6), nhung bo chia van rai:

    trac nghiem NB    B5: 1, B6: 2    B6 khong co NB nao   -> mat 2 cau
    tra loi ngan VD   B5: 1           B5 khong co VD nao   -> mat 1 cau
    tu luan VD        B5: 2, B6: 1    B5 khong co VD nao   -> mat 2 cau

_chon_curriculum_id tra ve rong, va so cau ay roi mat khong dau vet.

Nay them hai ham _don_ve_bai_co_cau (muc NB/TH) va _don_vd_ve_bai_co_cau
(muc VD/VDC): phan cua bai khong co yeu cau duoc don sang bai co, uu tien
bai dang duoc chia nhieu cau nhat, van giu quy uoc moi bai toi da 1 cau
VDC. Neu trong phan bo khong con bai nao nhan duoc thi mo rong ra MOI BAI
thuoc pham vi de - bai co yeu cau nhung khong duoc chia cau nao van la cho
don hop le. (Thieu buoc mo rong nay thi chuong 3 van mat cau trac nghiem
muc VD, vi ca suat VD roi vao bai 5 trong khi yeu cau VD duy nhat o bai 6.)

Neu ca chuong that su khong co yeu cau nao o muc do do thi ghi vao
bao_cao_phan_bo["khong_du_yeu_cau"] de co Lan nhin thay, khong im lang nua.

### 2. Cau Dung/Sai an suat muc do cua cac phan khac

Thiet ke cu: moi cau Dung/Sai da chua san 4 y NB/TH/VD/VDC nen tru 1 suat
NB + 1 TH cua trac nghiem (_tru_phan_dung_sai) va 1 suat VD + 1 VDC cua
phan dung truoc (ngan_sach_ds). Voi chuong 3 dieu nay an sach ca cau trac
nghiem muc VD.

Co Lan chot 28/09/2026: "cu lam theo dung muc do la duoc. vi quan trong
muc do se anh huong diem so. muc do khac di se lam diem so ko phan anh dung
cai ma nguoi kiem tra mong muon."

Nay BO ca hai phep tru. Moi phan ra dung so cau tung muc do ma tran ghi,
khong bu tru cheo giua cac phan. Ham _tru_phan_dung_sai giu lai de tham
khao nhung khong con duoc goi.

### 3. Them ham con thieu: L10_C9_B27_TH151_MC_A_01

Mapping da co tu truoc nhung chua co ham. Gieo hai xuc xac, tinh xac suat
tong so cham bang mot so cho - thi nghiem don gian nhat ma hoc sinh lap
duoc khong gian mau day du (36 ket qua), dung muc Thong hieu. Ba phuong an
nhieu la ba loi hay gap: dem thua mot cap, dem thieu mot cap, va chia nham
cho 6 thay vi 36.
GHI CHU: ham nay CLAUDE THEM 28/09/2026 - co Lan kiem tra lai noi dung.

## Ket qua

Truoc:

    chuong 1    8/12 cau
    chuong 2    6/12 cau
    chuong 3    5/12 cau
    chuong 9    6/12 cau

Sau, chay 5 lan bat de moi chuong (ma tran he so 1 doi 12 cau:
trac nghiem 6, dung/sai 1, tra loi ngan 2, tu luan 3):

    chuong 1   5/5 de du ma tran   60/60 cau sinh duoc
    chuong 2   5/5 de du ma tran   60/60 cau sinh duoc
    chuong 3   5/5 de du ma tran   60/60 cau sinh duoc
    chuong 9   5/5 de du ma tran   60/60 cau sinh duoc

Muc do ra dung ma tran: NB 4, TH 1, VD 6, cong 1 cau Dung/Sai cau lon.

## Da kiem chung the nao

1. Chay 5 seed x 4 chuong, dem theo TUNG PHAN: du ca 4 phan, khong phan
   nao hut.
2. Goi ham sinh THAT cho tung cau (khong chi nhin select_questions):
   240/240 cau ra duoc, 0 loi.
3. Them tests/test_du_cau_he_so_1.py - 29 bai test khoa lai: de phai du
   cau, va neu co cau khong xep duoc vao bai nao thi PHAI bao, khong duoc
   bien mat.
4. 445 bai test qua, 8 bo qua (truoc dot nay la 415).

Luu y moi truong: khong bien dich duoc PDF tren may co Lan vi thieu
tabvar.sty; VPS co du bo TeX Live nen van dich binh thuong. Da kiem tra
khau SINH CAU rieng, khong qua PDF.

## Con lai de ra duoc de he so 1 cho ca lop 10

    chuong 4    4 cho thieu
    chuong 5   17 cho thieu
    chuong 6   13 cho thieu
    chuong 7   18 cho thieu
    chuong 8   11 cho thieu

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 2.99 - 2026-09-28

## Mot yeu cau NB co the co NHIEU DANG - them ba dang cho L10_C3_B5_NB029

Co Lan chi ra: khong can bo sung yeu cau vao Curriculum, vi MOT yeu cau
Nhan biet von da de ra duoc nhieu dang khac nhau. Co neu ba vi du cho bai
"Gia tri luong giac cua mot goc tu 0 do den 180 do":

    1. Xet dau: goc alpha tu 0 den 90 thi cos alpha > hay < 0; de tu sinh
       ra sin, tan, cot.
    2. Ve goc alpha tren he truc, diem M, hoi ve toa do x_M, y_M,
       x_M/y_M... la sin, cos, tan hay cot.
    3. Ve goc va he truc: voi cos > 0 thi goc tu dau den dau.

Da kiem chung truoc khi viet: bo chon cau CO xoay vong cac chu cai. Khi
NB029 duoc chon 4 lan trong mot de thi ra 4 dang KHAC NHAU, va thu tu doi
theo tung de. Nen them dang la co tac dung ngay, khong can sua gi them.

Ba dang moi (deu la CLAUDE THEM 28/09/2026, co Lan kiem tra lai):

    NB029_MC_E  Xet dau gia tri luong giac khi biet khoang cua goc
    NB029_MC_F  Doc gia tri luong giac theo toa do diem M TREN HINH VE
    NB029_MC_G  Biet dau gia tri luong giac, suy ra khoang cua goc

Truoc: 4 dang trac nghiem duoi NB029. Nay: 7 dang.

## Hai cho phai can than khi viet ba dang nay

### Hinh ve khong duoc mau thuan voi de

Ban dau dang MC_G ve san mot goc cu the. Nhung de cho dau
(vi du cos alpha < 0) roi hoi goc nam trong khoang nao - neu hinh ve san
goc thoa man gia thiet thi hoc sinh doc thang dap an tren hinh, cau hoi
mat het y nghia; tram trong hon, ban chay thu dau tien ra hinh goc NHON
trong khi de cho cos alpha < 0, tuc la hinh SAI so voi de.

Nay MC_G dung hinh rieng _hinh_nua_duong_tron_hai_phia(): ve HAI vi tri
mau cua M, mot ben phai va mot ben trai truc Oy, kem hoanh do x_M va x_N.
Hoc sinh thay duoc dau cua hoanh do doi ra sao ma van phai tu chon khoang.

### Hai dau mut cua khoang

Cac khoang ghi trong MC_G la khoang DUNG BANG tap nghiem, da xet ca hai
dau mut:

    cos alpha > 0   <=>   0 <= alpha < 90
    cos alpha < 0   <=>   90 < alpha <= 180   (vi cos 180 = -1 < 0)
    tan alpha > 0   <=>   0 < alpha < 90      (vi tan 0 = 0)
    tan alpha < 0   <=>   90 < alpha < 180    (vi tan 180 = 0)

Phuong an nhieu deu la khang dinh SAI, khong dung
"0 <= alpha <= 180" lam nhieu vi cai do gia thiet da cho, tuc la DUNG.

## Da kiem chung the nao

1. Chay 40 lan moi dang: khong loi, moi cau dung MOT dap an dung, bon
   phuong an doi mot khac nhau, ra 23-26 bo phuong an khac nhau.
2. Hai hinh moi dich qua duong ra hinh cho web (dich_hinh) deu ra anh,
   va da XEM TAN MAT anh de kiem tra. Lan dau nhan y_M cham vao cung tron
   khi goc lon nen da ha goc toi da xuong 60 do.
3. Chay 8 de chuong 3: ca bay dang NB029 deu duoc dung
   (MC_A 3, MC_B 3, MC_C 7, MC_D 4, MC_E 6, MC_F 5, MC_G 4).
4. 445 bai test qua, 8 bo qua.

## Ap dung tiep

Cach nay dung cho MOI chuong, khong rieng chuong 3: chuong nao it yeu cau
trong Curriculum thi them DANG duoi yeu cau san co, khong phai them yeu
cau moi.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 3.00 - 2026-09-28

## Van dung cung nhieu phien ban: them ba dang cho L10_C3_B6_VD036

Co Lan: "Van dung cung co the lam nhieu phien ban khac nhau: cac bai ve do
chieu cao, ngay ca bai do nui kinh dien cua luong giac, do ban kinh trai
dat... do cay, do toa nha, di chuyen tren bien. Kiem tra tren mang, cac
bai toan van dung cua sach giao khoa, sach bai tap. Rat nhieu."

Va co dan them: "luu y co nh cach giai, co cach giai su dung kien thuc lop
11, khong duoc dung. chi dung pp ma don vi kien thuc nam trong lop 10 dang
hoc."

Da tra cuu cac dang bai thuc te cua chuong nay truoc khi viet (do chieu
cao, do khoang cach khong toi duoc, tau thuyen doi huong, dien tich manh
dat). Truoc dot nay VD036 da co 8 dang; nay 11 dang.

    VD036_MC_D  Do chieu cao vat cao bang HAI GOC NANG bat ki
    VD036_TL_D  Tau doi huong tren bien: dinh li cosin roi dinh li sin
    VD036_TL_E  Do ban kinh Trai Dat bang goc ha toi duong chan troi

## Da giu dung rang buoc "khong dung kien thuc lop 11"

Bai do ban kinh Trai Dat quen thuoc nhat la cach cua Eratosthenes, dung
DO DAI CUNG TRON l = R.alpha voi alpha tinh bang radian - day la chuong
trinh LOP 11, da KHONG dung.

Cach dung o day chi can tam giac vuong, nam tron trong lop 10: tu dinh nui
M cao h, tia nhin toi duong chan troi tiep xuc mat bien tai T nen
OT vuong goc MT. Goi theta la goc ha so voi phuong nam ngang thi
goc OMT = 90 - theta, suy ra cos(theta) = R/(R+h) va
R = h.cos(theta)/(1 - cos(theta)).

Dang MC_D cung vay: chi dung dinh li sin trong tam giac ABD roi ti so
luong giac trong tam giac vuong BDH, khong dung cong thuc cong hay nhan
doi.

## Hai cho da phai sua giua chung

### Bai ban kinh Trai Dat KHONG lam trac nghiem duoc

Ban dau viet thanh trac nghiem. Nhung vi cos(theta) rat gan 1 nen phuong
an nhieu "quen nhan cos(theta)", tuc la h/(1 - cos theta), ra 6311 km
trong khi dap an dung la 6310 km - hai dap an deu dung, cau hoi hong.
Con moi bien the sai khac thi lai lech han ve co h (vai ki-lo-met), nhin
la loai duoc ngay, khong phai phuong an nhieu tu te.

Ket luan: bai nay khong co bo phuong an nhieu dung nghia. Da chuyen thanh
TU LUAN ba y - chung to tam giac OTM vuong, chung minh cos(theta) =
R/(R+h), roi tinh R. Cho phai danh gia la lap duoc he thuc, dung cho do.

### Phuong an trac nghiem phai cung dang so

Dang MC_D hoi "lam tron den hang phan muoi" nhung ham _xx cat duoi so 0,
nen co phuong an ra so nguyen (90 m, 61 m) ben canh phuong an co thap
phan (76,3 m). Hoc sinh nhin DANG SO cung doan duoc dap an. Nay ep moi
phuong an dung MOT chu so thap phan.

## Da kiem chung the nao

1. Dung TOA DO dung lai hinh de kiem cong thuc, khong tin cong thuc minh
   vua viet: chieu cao do bang hai goc nang lech 1e-14; AC va goc BAC cua
   bai tau bien khop tuyet doi; bai Trai Dat chay vong kin tu R = 6371 ra
   theta roi tu theta ra lai R, lech 0,2 den 1,0 phan tram do lam tron
   theta ve hai chu so.
2. Chay 30 lan moi dang: 30/30 ra cau, khong loi, cau trac nghiem luon
   dung MOT dap an dung.
3. Chay 10 de chuong 3: 120/120 cau sinh duoc, ca 11 dang VD036 deu duoc
   dung.
4. 447 bai test qua, 8 bo qua.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 3.01 - 2026-09-28

## Chuong 9 da du ham cho MOI dang trong Mapping (23/27 -> 27/27)

Bon dang con lai da duoc khai trong Mapping tu truoc nhung chua co ham:

    L10_C9_B26_NB143_SA_A  So phan tu cua khong gian mau
    L10_C9_B26_TH150_MC_A  Mo ta khong gian mau va bien co (dong xu, xuc xac)
    L10_C9_B26_TH150_SA_A  So phan tu cua bien co
    L10_C9_B27_TH152_SA_A  Xac suat cua bien co doi

Deu la CLAUDE THEM 28/09/2026 - co Lan kiem tra lai noi dung.

## Hai cho da phai sua

### Cau TRA LOI NGAN van phai truyen ba phuong an nhieu

Lan dau viet ba ham SA voi dsnhieu rong, chay 0/30 lan ra cau, bao
NhieuTrungError. Doc lai math_type.py thay MC_SA_answer_text va
MC_SA_answer_const goi _chon_ba_nhieu NGAY TU DAU, roi moi bo phan
\choice di khi dang=2. Tuc la du cau tra loi ngan khong in phuong an
nhieu, van phai truyen du ba cai. Da bo sung, dung _ba_nhieu9 de bao dam
ba phuong an doi mot khac nhau.

### Dap so cau tra loi ngan phai la so thap phan HUU HAN

Cau xac suat bien co doi neu lay "gieo mot con xuc xac" thi dap so hay
ra 5/6 = 0,8333... Cau tra loi ngan cham bang so khop dung chuoi nen hoc
sinh lam dung van co the go ra so khac. Da doi sang "chon mot so nguyen
duong khong vuot qua N, chia het cho k" va chi giu nhung cap (N; k) cho
ket qua thap phan huu han.

## Da kiem chung the nao

1. Chay 30 lan moi dang: 30/30 ra cau, khong loi; cau trac nghiem dung
   MOT dap an dung, cau tra loi ngan dung MOT \shortans.
2. 450 bai test qua, 8 bo qua.

## Hien trang toan lop 10 - so dang CO HAM tren tong so dang Mapping

    C1   37/37   xong
    C2   15/15   xong
    C3   53/53   xong
    C4    0/39
    C5    0/41
    C6    0/31
    C7    0/37
    C8    0/27
    C9   27/27   xong

Bon chuong 1, 2, 3, 9 deu ra duoc de he so 1 tron ven. Nam chuong
4, 5, 6, 7, 8 CHUA CO MOT HAM NAO - moi chi co Curriculum va Mapping.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 3.02 - 2026-09-28

## Chuong 8 (Dai so to hop): tu 0 len 30/30 dang co ham

Co Lan gui lai nam tep LopXChuong4/5/6/7/8.py. Rieng tep chuong 8 da viet
theo FORM MOI (goi MC_SA_answer_*, TF_baitoan_du cua math_type) nen chuyen
duoc; bon tep con lai van la form cu (tu mo tep de.tex roi de.write).

Co Lan dan: KHONG duoc sua math_type.py, chi viet lai HAM CUA TUNG CHUONG
cho dung khuon cua math_type. Da lam dung the - math_type.py giu nguyen,
khong mot dong nao thay doi.

Nay data/python_bank/toan10/L10_C8.py co 30 ham, phu kin 30 dong Mapping:

    Bai 23  quy tac dem          10 dang
    Bai 24  hoan vi, chinh hop, to hop  11 dang
    Bai 25  nhi thuc Newton       7 dang
    Dung/Sai                      2 dang

## Ba dang phai them de de he so 1 du cau

Lan chay thu dau tien: 5/5 de du ma tran nhung chi sinh duoc 48/60 cau.
Bo chon can TRA LOI NGAN cho VD130 va VD138, can TU LUAN cho VD141, ma
Mapping chua khai. Da them ba dang:

    L10_C8_B23_VD130_SA_A  dem thuc tien dung quy tac cong va nhan
    L10_C8_B24_VD138_SA_A  dem so cach chon nhom co dieu kien thanh phan
    L10_C8_B25_VD141_TL_A  khai trien nhi thuc Newton va cac he so

## Loi trong tep cua co - da sua khi chuyen

1. K10_8_25_1_B dinh nghia HAI LAN (dong 292 va 363), ban sau de ban
   truoc. Khi chuyen chi giu mot.
2. K10_8_DS_1_TH co vong "while l > n: k = np.randint([1, n-1])" - truyen
   mot LIST cho randint va khong cap nhat l, roi vao la treo may. Da bo.
3. K10_8_DS_1_TH co bon y ngang muc nhau. Da xep lai theo dung thang
   NB - TH - VD - VDC nhu quy uoc chot 27/09/2026 (nay la L10_C8_TF_B).
4. K10_8_23_2_Ngan_1_NB viet $C_{blue}^{2}$ bang f-string nen ra "C_9^2"
   khong co ngoac nhon; so hai chu so se hien sai (C_10^2 thanh C_1 roi
   0^2). Da viet lai co ngoac day du (nay la L10_C8_B23_TH127_SA_A).

## Da kiem chung the nao

1. Chay 10 lan moi dang cho ca 30 dang: 30/30 khong loi; cau trac nghiem
   dung MOT dap an dung, tra loi ngan dung MOT shortans, Dung/Sai dung
   BON y.
2. Doi chieu ket qua dem bang VET CAN chu khong tin cong thuc:
   - chon 2 vien bi cung mau: khop
   - so co d chu so tu tap 1..k: khop
   - xep n nguoi sao cho hai ban canh nhau / khong canh nhau: khop
   - chon 2 hoc sinh cung gioi tinh: khop
   - he so khai trien (a+bx)^n voi n = 4, 5: khop sympy o MOI truong hop
   - tong cac he so = (1+a)^n: khop
3. De he so 1 chuong 8: 5/5 de du ma tran, 60/60 cau sinh duoc.
4. Them chuong 8 vao tests/test_du_cau_he_so_1.py. 472 bai test qua,
   8 bo qua (truoc dot nay la 450).

## Hien trang toan lop 10

    C1   37/37   xong        C6    0/31
    C2   15/15   xong        C7    0/37  (chua co nguon)
    C3   53/53   xong        C8   30/30   xong
    C4    0/39               C9   27/27   xong
    C5    0/41

Nam chuong 1, 2, 3, 8, 9 deu ra duoc de he so 1 tron ven.

## Con lai

Tep LopXChuong7.py co Lan gui LAI LA NOI DUNG CHUONG 9 (toan ham
K10_9_*, xac suat), khong phai phuong phap toa do trong mat phang. Chuong
7 van chua co nguon.

Bon tep chuong 4, 5, 6 o form cu, phai viet lai ham cho dung khuon
math_type. Da doc va ghi nhan cac loi can sua khi chuyen - xem muc duoi.

## Loi da ghi nhan trong tep chuong 4, 5, 6 (chua sua, de doi chuyen)

    C6 K10_6_15_1_1   \True dat vao bang X1 - ma X1 chinh la bang co chu
                      thich "KHONG phai ham so" (co mot gia tri x lap
                      lai). DAP AN DUNG DANG DAT NHAM VAO PHUONG AN SAI.
    C5 K10_5_13_2_1   co input() nen treo khi sinh de tu dong; de hoi
                      TRUNG VI nhung lai tinh numpy.mean; loi giai dung
                      bien "median" chua he duoc gan -> NameError.
    C5 K10_5_14_1_1   de ghi can nang tre so sinh "don vi kg" nhung so
                      lieu la 2700-4200 (gam).
    C5 K10_5_14_1_3   numpy.delete(X, i) voi i la GIA TRI chu khong phai
                      chi so.
    C6 K10_6_18_1_1   nghiem_hq[1] se IndexError khi phuong trinh co it
                      hon hai nghiem; {$\True S = \varnothing$} dat \True
                      BEN TRONG $...$ nen LaTeX hong.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 3.03 - 2026-09-28

## Chuong 4 (Vecto): tu 0 len 40/40 dang co ham

Tep LopXChuong4.py cua co Lan o FORM CU (tu mo tep de.tex roi de.write),
chi co 6 ham. Da viet lai toan bo cho dung khuon math_type -
math_type.py GIU NGUYEN, khong sua mot dong nao, dung nhu co Lan dan.

Noi dung toan cua co duoc giu o cac dang:

    NB038_MC_A  hinh chu nhat, hai trung diem, hoi khang dinh nao SAI
                (tu K10_2_3_1_2_NB)
    TH041_MC_B  hinh vuong, tam O, tong hai vecto doi
                (tu K10_2_3_1_3_TH)
    TH048_MC_A  trong tam tam giac (tu K10_2_3_1_4_TH)
    VD060       ba luc can bang (tu K10_2_3_2_1_VD)
    VD061       phan tich mot vecto theo hai vecto khong cung phuong
                (y cua K10_2_3_3_1_VD)

Da kiem lai bang toa do: noi dung toan cua co o NB038, TH041, TH048 DUNG.
Rieng NB038 ban cu hong LaTeX - phuong an thu tu thua mot dau }, va khoi
tikzpicture dat sau \choice nen hinh roi ra ngoai o hinh; da sua.

Them dang TH041_MC_B (Mapping chua khai) de giu bai hinh vuong cua co.

## CO HINH VE - dung yeu cau co Lan chot

Sau dang co hinh, deu da dich thu qua duong ra hinh cho web:
NB037 (hinh binh hanh), NB038 (hinh chu nhat + hai trung diem),
TH040_MC_B (hinh binh hanh), TH041_MC_B (hinh vuong + hai duong cheo),
TH048 (tam giac + trong tam), NB057 (tam giac deu),
VD061 (tam giac + diem M tren canh), TF_A (hinh binh hanh + tam O).

## Ba loi da vap phai va da sua

### 1. Dau phay thap phan lam HONG toa do TikZ

Ham _xx4 doi dau cham thanh dau PHAY theo cach viet so cua Viet Nam. Lan
dau dung luon _xx4 de viet toa do TikZ, nen (4.4, 2.2) thanh (4,4, 2,2) -
TikZ doc thanh bon so, hinh ve meo hoan toan. Da XEM TAN MAT anh moi phat
hien. Nay them ham rieng _toa() luon dung dau CHAM cho toa do.

### 2. Bang cap luc go tay bi SAI mot dong

CAP_LUC_60 (cac cap p, q lam cho p^2 + pq + q^2 chinh phuong, dung cho
bai ba luc can bang goc 60 do) ban go tay co cap (16; 19; 31) - nhung
16^2 + 16*19 + 19^2 = 921 chu khong phai 31^2 = 961. De nguyen thi bai ba
luc ra DAP SO SAI. Nay tinh bang may thay vi go tay, duoc 26 cap, da kiem
lai tat ca deu dung.

### 3. Ba dang trung phuong an nhieu

TH053_MC_A, TH058_MC_A, VD061_MC_A co luc sinh ra hai phuong an nhieu
giong het nhau (vi du goc 90 do thi tich vo huong bang 0 va so doi cua no
cung bang 0; hoac k = 1/2 thi hai he so bang nhau). Da loc qua _ba_nhieu4.

## Da kiem chung the nao

1. Chay 25 lan moi dang cho ca 40 dang: 40/40 khong loi; trac nghiem dung
   MOT dap an dung, tra loi ngan dung MOT shortans, Dung/Sai dung BON y.
2. Dung TOA DO kiem lai toan, doc lap voi cong thuc trong ham:
   - hinh chu nhat: DA = -MN (nen "DA = MN" dung la khang dinh SAI), ba
     khang dinh con lai deu dung
   - hinh binh hanh: AB = DC, AD = BC
   - ba luc goc 60 do: moi cap deu cho |F3| nguyen
   - tam giac vuong can dung tu bo ba Pytago: AB.AC = 0 va |AB| = |AC|
   - AM = (1-k)AB + k.AC: khop voi toa do
   - dien tich |x1y2 - x2y1|/2: khop cong thuc Heron qua 300 bo so
3. 488 bai test qua, 8 bo qua (truoc dot nay la 472).

## CAN CO LAN QUYET: de he so 1 chuong 4 chi ra duoc 6 cau

Khong phai loi. load_scope_heso1 lay bai trong chuong cho den khi gap bai
co boundary_after, ma bai 8 CO boundary_after, nen de he so 1 chuong 4
chi gom BAI 7 va BAI 8 - dung PPCT cua co.

Nhung trong Curriculum, bai 7 va bai 8 KHONG co yeu cau nao muc VD (bai 7
co 2 NB + 1 TH, bai 8 co 3 TH). Ma ma tran he so 1 doi 6 cau muc VD. Nen
de chi ra duoc 6 cau: 5 trac nghiem + 1 Dung/Sai, va bao_cao_phan_bo ghi
ro mat 6 cau o muc VD/VDC.

Muon de chuong 4 du 12 cau thi phai bo sung yeu cau muc VD cho bai 7
hoac bai 8 trong data/curriculum/toan10/L10_C4.json - day la SUA CHUONG
TRINH nen khong tu lam, cho co Lan quyet.

(Cac bai 9, 10, 11 deu da co du ham va deu co yeu cau muc VD, nen khi ra
de giua ky / cuoi ky co pham vi rong hon thi dung duoc ngay.)

## Hien trang toan lop 10

    C1   37/37   xong        C6    0/31
    C2   15/15   xong        C7    0/37  (chua co nguon)
    C3   53/53   xong        C8   30/30   xong
    C4   40/40   xong*       C9   27/27   xong
    C5    0/41

(*) chuong 4 du ham cho MOI dang, nhung de he so 1 chi ra 6 cau vi ly do
o tren.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 3.04 - 2026-09-28

## SUA PHAM VI DE HE SO 1: chay HET CHUONG, khong dung o moc thi

Co Lan chot 28/09/2026: "he so 2 - de giua ky moi quan tam pham vi nay.
con he so 1 se chay theo chuong."

load_scope_heso1 truoc day lay bai trong chuong cho den khi gap bai co
boundary_after roi DUNG. Nhung boundary_after la moc cua cac KY THI
(GK1_EXAM, CK1_EXAM, GK2_EXAM, CK2_EXAM) - no danh cho de giua ky /
cuoi ky, khong danh cho bai kiem tra thuong xuyen.

Bon cho bi cat trong PPCT lop 10:

    L10_C4_B8  -> GK1_EXAM
    L10_C5_B14 -> CK1_EXAM
    L10_C7_B22 -> GK2_EXAM
    L10_C9_B27 -> CK2_EXAM

Hau qua do duoc: de he so 1 chuong 4 chi gom bai 7 va bai 8, ma hai bai
ay khong co yeu cau nao muc Van dung, nen de chi ra 6/12 cau. Chuong 5 va
chuong 7 cung bi cat tuong tu (chua lo ra vi hai chuong ay chua co ham).
Chuong 9 khong anh huong vi moc nam o bai cuoi cung.

Nay lay TOAN BO cac bai cua chuong. Pham vi moi:

    chuong 4  bai 7, 8, 9, 10, 11   (truoc: chi 7, 8)
    chuong 5  bai 12, 13, 14
    chuong 7  bai 19, 20, 21, 22
    cac chuong khac: khong doi

## Sau khi sua, chuong 4 thieu 6 dang nen da bo sung

Pham vi rong ra thi bo chon cau voi toi cac yeu cau muc Van dung o bai
10 va bai 11, nhung Mapping chua khai du loai cau, de mat 12/60 cau. Da
them:

    VD054_SA_A  do dai trung tuyen theo toa do
    VD055_SA_A  vi tri cua vat sau mot khoang thoi gian
    VD055_TL_A  toc do, vi tri va quang duong cua vat chuyen dong deu
    VD056_SA_A  dien tich tam giac theo toa do
    VD060_SA_A  do lon luc thu ba khi vat can bang
    VD061_SA_A  he so trong phan tich vecto theo trung diem, trong tam

Chuong 4 nay co 46 dang, deu co ham.

## Da kiem chung the nao

1. 46/46 dang chuong 4 chay tron 10/10 lan, khong loi.
2. De he so 1, chay 8 lan bat de moi chuong:

       chuong 1   8/8 du ma tran   96/96 cau sinh duoc
       chuong 2   8/8 du ma tran   96/96
       chuong 3   8/8 du ma tran   96/96
       chuong 4   8/8 du ma tran   96/96   (truoc dot nay: 0/5, 30/60)
       chuong 8   8/8 du ma tran   96/96
       chuong 9   8/8 du ma tran   96/96

3. Them chuong 4 vao tests/test_du_cau_he_so_1.py va ghi ro ly do sua
   pham vi ngay trong tep test. 500 bai test qua, 8 bo qua (truoc: 488).

## Hien trang toan lop 10

    C1   37/37   xong        C6    0/31
    C2   15/15   xong        C7    0/37  (chua co nguon)
    C3   53/53   xong        C8   30/30   xong
    C4   46/46   xong        C9   27/27   xong
    C5    0/41

Sau chuong 1, 2, 3, 4, 8, 9 deu ra duoc de he so 1 tron ven.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 3.05 - 2026-09-28

## Kiem tra duong ra DE HE SO 2 (giua ky) - bat duoc BON loi

Co Lan: "gio da xong chuong 1,2,3,4. da toi duoc he so 2. hay ra de he so
2. kiem tra hoat dong he so 2 truoc cho toi. de xem co loi gi ko de chinh
sua luon."

Pham vi de giua ky 1 lop 10 = chuong 1, 2, 3 va bai 7-8 cua chuong 4 -
dung phan da lam xong. Ma tran he so 2: trac nghiem 12, dung/sai 2,
tra loi ngan 4, tu luan 3 = 21 cau.

### Loi 1: de giua ky chi ra cau cua CHUONG 1 va CHUONG 2

Nang nhat. Pham vi 8 bai thuoc 4 chuong nhung 20 cau roi het vao chuong 1
va chuong 2; chuong 3 va chuong 4 KHONG co cau nao.

Nguyen nhan: _chia_theo_so_tiet lam tron xuong roi rai phan du theo thu
tu (-so tiet, ten) - lan nao cung DUNG MOT THU TU. De giua ky chia rieng
cho tung loai cau, nen hai bai nhieu tiet nhat thang o MOI loai cau, cac
bai con lai khong bao gio toi luot.

Da doi sang chia theo PHAN DU LON NHAT (largest remainder): bai bi lam
tron xuong nhieu nhat duoc uu tien, bai bang phan du thi boc ngau nhien
de cac loai cau khac nhau khong cung chon mot bai.

### Loi 2: buoc don cau lam chuong dau phinh ra

_don_ve_bai_co_cau don phan cua bai khong co yeu cau cho bai dang NHIEU
CAU NHAT - ma bai ay gan nhu luon la bai cua chuong dau. Do duoc: chuong
1 chiem 62% so cau du chi chiem 36% so tiet.

Da doi sang chia lai toan bo so cau cua muc do ay theo ti le so tiet,
chi tren nhung bai that su co yeu cau o muc do do.

### Loi 3: mat mot cau tra loi ngan

Khoi VD/VDC chi don trong dam bai DA CO trong phan bo. De giua ky 1 co
bon bai mang yeu cau muc VD (B1, B2, B4, B6) nhung phan bo ban dau chi
cham toi B1, nen ca bon cau tra loi ngan don het ve B1; quy uoc moi bai
toi da MOT cau VDC nen cau thu tu roi mat. Do duoc: 3/20 de chi ra 20 cau
thay vi 21.

Da doi sang chia lai tren MOI bai thuoc pham vi de co yeu cau muc VD.

### Loi 4: cau L10_C1_B1_TH014_MC_A co HAI DAP AN DUNG

Loi TOAN, nang. Ca hai bien the _01 va _02 deu lay
b = random.choice([u for u in range(1, a+1) if a % u == 0])
nen b CO THE BANG a.

Ham _01 (hoi "khang dinh nao DUNG"): khi b = a, dap so thanh
"a|n => a|n" va phuong an nhieu thu nhat cung the - trung nhau.
Rieng phuong an nhieu "ton tai n, a|n => b khong chia het n" la menh de
DUNG chu khong sai: chi can lay mot n khong chia het cho a thi gia thiet
sai nen phep keo theo dung, va menh de ton tai duoc thoa man. Nhu vay cau
hoi co HAI dap an dung. Da thay bang menh de sai that.

Ham _02 (hoi "khang dinh nao SAI"): khi b = a, dap so "a|n => a|n" la
menh de DUNG - dap an bi sai han. Ham nay chinh co Lan da ghi chu
"kiem tra lai noi dung cau hoi, cac phuong an".

Nay b la uoc THUC SU cua a, 1 < b < a, o ca hai ham.

## Ket qua sau khi sua

De giua ky 1, chay 20 lan bat de:

    truoc: 3/20 de thieu cau, 20 cau roi het vao chuong 1 va 2
    sau  : 20/20 de du ma tran (21 cau), 420/420 cau sinh duoc, 0 loi

Phan bo chuong sau khi sua (20 de, 420 cau):

    chuong 1   251 cau   (ti le so tiet 36%)
    chuong 2    85 cau   (23%)
    chuong 3    73 cau   (23%)
    chuong 4    11 cau   (18%)

Chuong 1 van cao hon ti le so tiet va chuong 4 van thap - day la chuyen
cua CURRICULUM chu khong phai cua bo chia: trong pham vi giua ky, bai 7
va bai 8 cua chuong 4 KHONG co yeu cau nao muc Van dung, ma ma tran doi
toi 9 cau muc VD; con bon yeu cau muc VD trong ca pham vi thi chuong 1
giu ba.

## Da kiem chung the nao

1. De giua ky 1: 20/20 de du ma tran, 420/420 cau sinh duoc, khong loi.
2. Kiem lai HE SO 1 sau khi sua bo chia - khong lam hong cai da chay:
   chuong 1, 2, 3, 4, 8, 9 deu 8/8 de du ma tran, 96/96 cau sinh duoc.
3. Ham L10_C1_B1_TH014_MC_A chay 1500 lan qua call_generator: 1500/1500
   ra cau, moi cau dung MOT dap an dung.
4. Them tests/test_du_cau_giua_ky.py - khoa lai ba dieu: de du cau, KHONG
   chuong nao trong pham vi bi bo trang, va cau khong xep duoc thi phai
   bao chu khong duoc bien mat. 511 bai test qua, 8 bo qua (truoc: 500).

## Chua kiem duoc

De cuoi ky 1 con thieu ham chuong 5 nen chua chay tron ven (172/210 cau).
Se xong khi lam chuong 5.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 3.06 - 2026-09-28

## Chuong 5 (Thong ke): tu 0 len 48/48 dang co ham

Tep LopXChuong5.py cua co Lan o FORM CU va chi co 3 ham. Da viet lai
toan bo cho dung khuon math_type - math_type.py GIU NGUYEN.

    Bai 12  so gan dung va sai so        16 dang
    Bai 13  do xu the trung tam          15 dang
    Bai 14  do do phan tan               15 dang
    Dung/Sai                              2 dang

Trong do 7 dang la bo sung vi bo chon cau can ma Mapping chua khai (de
he so 1 chuong 5 luc dau mat 26/96 cau): VD070_SA_A, VD077_SA_A,
VD078_SA_A, VD078_TL_A, VD083_SA_A, VD083_TL_A, VD084_SA_A.

## Ba loi trong tep cua co - da tranh khi viet lai

1. K10_5_13_2_1_TH co input() nen TREO khi sinh de tu dong; de hoi TRUNG
   VI nhung lai tinh numpy.mean (so trung binh); loi giai dung bien
   "median" chua he duoc gan -> NameError.
2. K10_5_14_1_1_TH ghi can nang tre so sinh "don vi kg" nhung so lieu la
   2700-4200, tuc la GAM.
3. K10_5_14_1_3_VD goi numpy.delete(X, i) voi i la GIA TRI chu khong
   phai chi so.

## Quy uoc SGK KNTT lop 10 da bam dung

    Tu phan vi   sap xep tang dan; Q2 la trung vi; Q1 la trung vi nua
                 ben trai, Q3 la trung vi nua ben phai; neu n LE thi Q2
                 KHONG thuoc nua nao.
    Phuong sai   s^2 = (1/n) * tong (x_i - x_tb)^2 - chia cho n, KHONG
                 phai n-1.
    Ngoai le     x < Q1 - 1,5*delta_Q hoac x > Q3 + 1,5*delta_Q.

## Cho phai can than: dap so cau TRA LOI NGAN

Cau tra loi ngan cham bang SO KHOP CHUOI nen dap so phai la so thap phan
HUU HAN. Thong ke rat de ra so le vo han:

  - so trung binh, trung vi, tu phan vi: loc bang _dep(x, 2);
  - DO LECH CHUAN la CAN cua phuong sai nen hau het bo so cho ket qua vo
    ti - phai loc rieng bang _mau_phuong_sai_dep(can_do_lech=True).

## Mot loi da vap phai

VD084 (tim gia tri ngoai le) tinh nguong tren MAU GOC roi moi them gia
tri la vao. Nhung them mot so lieu lam ba tu phan vi DICH DI, nen so vua
them co the khong con vuot nguong - danh sach ngoai le rong, lay
ngoai[0] thi IndexError. Hong 4/10 lan. Nay kiem tra lai SAU KHI them,
chi nhan mau co dung MOT ngoai le.

## Da kiem chung the nao

1. 48/48 dang chay tron 20/20 lan, khong loi; trac nghiem dung MOT dap
   an dung, tra loi ngan dung MOT shortans, Dung/Sai dung BON y.
2. Doi chieu voi thu vien chuan va vi du SGK:
   - so trung binh khop statistics.fmean
   - phuong sai khop statistics.pvariance (chia n)
   - trung vi khop statistics.median
   - tu phan vi khop bon vi du SGK, ca truong hop n chan va n le
   - 200 mau sinh ra deu co do lech chuan huu han
3. Bieu do hop ve bang TikZ, da dich thu qua duong ra hinh cho web va
   XEM TAN MAT anh - nam moc va diem ngoai le hien dung cho.
4. De he so 1 chuong 5: 8/8 de du ma tran, 96/96 cau sinh duoc.
5. 543 bai test qua, 8 bo qua (truoc: 511).

## DE CUOI KY 1 nay chay tron ven

Truoc dot nay cuoi ky 1 chi sinh duoc 172/210 cau vi thieu ham chuong 5.

    giua ky 1   10/10 de du ma tran   210/210 cau sinh duoc
    cuoi ky 1   10/10 de du ma tran   210/210 cau sinh duoc

Phan bo chuong cua de cuoi ky 1: C1 87, C2 21, C3 14, C4 41, C5 47 -
deu co mat.

## Hien trang toan lop 10

    C1   37/37   xong        C6    0/31
    C2   15/15   xong        C7    0/37  (chua co nguon)
    C3   53/53   xong        C8   30/30   xong
    C4   46/46   xong        C9   27/27   xong
    C5   48/48   xong

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 3.07 - 2026-09-28

## Chuong 6 (Ham so, do thi va ung dung): tu 0 len 34/34 dang co ham

Tep LopXChuong6.py cua co Lan o FORM CU va co 13 ham. Da viet lai toan
bo cho dung khuon math_type - math_type.py GIU NGUYEN.

    Bai 15  Ham so                          11 dang
    Bai 16  Ham so bac hai                    9 dang
    Bai 17  Dau cua tam thuc bac hai          8 dang
    Bai 18  Phuong trinh quy ve bac hai        4 dang
    Dung/Sai                                   2 dang

Trong do 3 dang la bo sung vi bo chon cau can ma Mapping chua khai (de
mat 16/96 cau): VD092_SA_A, VD098_SA_A, VD103_SA_A.

## Hai loi trong tep cua co - da sua khi chuyen

1. K10_6_15_1_1 hoi "dai luong y nao LA ham so cua x" nhung dat \True
   vao bang X1 - dung bang co chu thich "# KHONG phai ham so" (co mot
   gia tri x lap lai). DAP AN DAT NHAM VAO PHUONG AN SAI. Nay
   L10_C6_B15_NB089_MC_A dung bang co cac gia tri x DOI MOT KHAC NHAU
   lam dap an, ba bang nhieu deu co mot gia tri x lap lai.

2. K10_6_18_1_1 lay nghiem_hq[1] nen IndexError khi phuong trinh he qua
   co it hon hai nghiem; va viet {$\True S = \varnothing$} - dat \True
   BEN TRONG $...$ nen LaTeX hong. Nay sinh NGUOC tu nghiem (ham
   _pt_hai_can va _pt_can_bang_nhi_thuc) nen luon biet truoc nghiem nao
   nhan, nghiem nao loai; khong con phai giai roi do chi so.

Rieng K10_6_15_1_2 (doc dong bien / nghich bien tu do thi) ghi cung ket
luan theo dau cua mot he so ma khong doi chieu voi cac diem that, nen
ket luan co the sai. Nay L10_C6_B15_TH090_MC_A sinh do thi gap khuc roi
DOC CHIEU TU CHINH HAI DIEM dau mut cua doan.

## Hinh ve - ve bang TikZ THUAN, khong dung tkz-tab

Bang xet dau va bang bien thien deu ve bang TikZ thuan. Ly do: tkz-tab
can tabvar.sty, may co Lan khong co goi nay (da gap khi dich PDF), con
TikZ thuan thi chay o moi noi.

Da XEM TAN MAT anh va sua hai cho:
  - ban dau dat moc dau va moc cuoi DUNG TAI vien nen $-\infty$ chong
    len khung; nay chua le hai ben;
  - so 0 tai nghiem va gia tri cuc tri bi duong net dut gach ngang qua;
    nay cho nen trang.

## Da kiem chung the nao

1. 34/34 dang chay tron 15/15 lan, khong loi.
2. Kiem toan doc lap, khong tin cong thuc trong ham:
   - 400 bo phuong trinh hai can: nghiem duoc bao deu THOA MAN that su,
     nghiem bi loai deu that su vi pham dieu kien - 0 cho sai;
   - 400 bo phuong trinh can = nhi thuc: 0 cho sai;
   - 500 bo he so bac hai: hai nghiem dung, hoanh do dinh dung bang
     trung binh cong hai nghiem va luon nguyen - 0 cho sai.
3. De he so 1 chuong 6: 8/8 de du ma tran, 96/96 cau sinh duoc.
4. 566 bai test qua, 8 bo qua (truoc: 543).

## Mot loi CHINH BAI TEST DA BAT DUOC

Lan chay test dau tien bao FAILED o test_ma_nguon_sach: docstring cua
_hinh_bang_xet_dau quen tien to r nen "\\infty" thanh ky tu thoat hong
'\\i' - Python 3.12 tren VPS bao SyntaxWarning. Da them tien to r cho
moi docstring co dau gach cheo nguoc.

Luu y cho lan sau: script sua hang loat cua minh ban dau qua tay, no
them ca tien to r vao dong DONG docstring (dong chi co ba dau nhay), lam
chu r lot vao trong van ban. Da ra soat va tra lai dung.

## Hien trang toan lop 10

    C1   37/37   xong        C6   34/34   xong
    C2   15/15   xong        C7    0/37  (chua co nguon)
    C3   53/53   xong        C8   30/30   xong
    C4   46/46   xong        C9   27/27   xong
    C5   48/48   xong

Chi con chuong 7.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

# Version 3.08 - 2026-09-28

Trang thai: DA KIEM CHUNG

## Viec da lam

Viet xong chuong 7 lop 10 - Phuong phap toa do trong mat phang:
37/37 dang trong mapping deu co ham Python.

    Bai 19  Phuong trinh duong thang            8 dang
    Bai 20  Vi tri tuong doi, goc, khoang cach   7 dang
    Bai 21  Duong tron trong mat phang toa do   10 dang
    Bai 22  Ba duong conic                      10 dang
    Cau Dung/Sai cua chuong                      2 dang

Nguon: viet MOI hoan toan. Tep LopXChuong7.py co Lan gui lai la noi
dung chuong 9 (xac suat, toan bo ID K10_9_*), khong co gi de chuyen doi.

## Nguyen tac chon so de dap so ra DEP

- Khoang cach tu diem den duong thang: vecto phap tuyen lay tu bo ba
  Pytago (PYTAGO7) nen mau $\sqrt{a^2+b^2}$ luon la SO NGUYEN.
- Goc giua hai duong thang: chi dung cac cap cho goc 0, 45, 90 do.
  Voi vecto phap tuyen NGUYEN thi goc 30 va 60 do KHONG dung duoc
  (can $b^2 = 3a^2$, vo nghiem nguyen) - da kiem lai bang tay.
  Loi giai viet gia tri cos CHINH XAC ($\dfrac{\sqrt{2}}{2}$), khong
  lay so thap phan gan dung.
- Duong tron: tam nguyen, ban kinh nguyen. Diem tiep xuc M lay theo
  bo ba Pytago nen M chac chan nam tren duong tron.
- Elip/hypebol: bo (a, b, c) co tieu cu NGUYEN.

## Cac loi da TU BAT va da sua trong chuong 7

1. Bay dang cho nhieu bi TRUNG dap so khi bo so roi vao truong hop
   suy bien (tam o goc toa do, c = 0, a = b, k = 1...). Da dua het
   qua _ba_nhieu7 co buoc du phong.
2. VD109_MC_A: dieu kien chia het dat NHAM trong vong lap in cau,
   gap so khong chia het thi "continue" lam MAT cau - de ra thieu
   lang le. Da chuyen dieu kien len khau sinh so.
3. VD109_MC_A: c2 co the bang c1, khi do hai duong THUNG nhau chu
   khong song song - cau sai dap an. Da buoc c2 khac c1 va them
   dong kiem lai hang so trong loi giai.
4. TH109_MC_A: truong hop "cat nhau" co the DONG THOI vuong goc,
   ma "Vuong goc voi nhau" lai la mot phuong an - cau co HAI dap an
   dung. Da loai bo cac bo so do.
5. TH109_MC_A: a1, b1 hoac c1 bang 0 lam loi giai in ra ti so
   \dfrac{0}{0}. Da buoc ba he so deu khac 0.
6. Loi DAU khi in cong thuc: "$+ -7$", "$-4 + -2$", "$0\cdot -1$",
   "$\sqrt{-4^2 + 0^2}$" (doc thanh $-16$!), "$1x$", "$1y$",
   "$- 0y$", "$1 m$", "$y^2 = 1x$". Da them nam ham phu tro
   _so7, _tich7, _tong7, _don_thuc7, _khai_trien7 va _tron_khai_trien.
7. Phuong trinh dap an bat dau bang dau tru ("$-4x + 3y - 40 = 0$")
   va he so chua rut gon ("$2x - 2y + 8 = 0$"). Da them _rut_gon7
   (chia uoc chung + chuan hoa dau he so dau) cho tiep tuyen, trung
   truc va duong thang vuong goc.
8. VD113_TL_A y a) truoc day hoi "lap he phuong trinh" - dap so ghi
   "He ba phuong trinh bac nhat", khong cham duoc. Da doi thanh
   "tim toa do tam I" va tach y b) thanh "tinh ban kinh R".
9. VD124_TL_A y c) hoi phuong trinh duong tron nhung dap so lai ghi
   "R = 3". Da sua dap so thanh phuong trinh duong tron.
10. VD117_TL_A y c) so sanh $IN = 6,32$ voi $R$ - so vo ti lam tron.
    Da doi sang so sanh BINH PHUONG: $IN^2 = 40 < 169 = R^2$, chinh
    xac tuyet doi.
11. NB106_MC_B in phuong trinh tham so thanh "$x = 0 + 1t$". Da them
    _pt_tham_so bo he so 1 va bo hang tu 0.

## Da kiem chung the nao

1. 37/37 ham chay sach 400/400 seed - khong loi, khong cau rong,
   so dau $ chan, ngoac { } can.
2. Kiem toan DOC LAP: doc lai de va dap an tu LaTeX roi tu tinh lai,
   khong tin cong thuc trong ham - 1500 cau, 0 cho sai:
   - 300 cau tiep tuyen: M that su nam tren (C), tiep tuyen that su
     di qua M, va khoang cach tu tam toi tiep tuyen dung bang R;
   - 300 cau duong tron qua ba diem: ca ba diem deu cach tam dung
     bang R, va ba diem khong thang hang;
   - 300 cau duong thang qua hai diem: ca hai diem deu thoa phuong
     trinh dap an;
   - 300 cau trung truc: cach deu A va B, va vuong goc voi AB;
   - 300 cau duong tron tiep xuc duong thang: dung tam, va khoang
     cach tu tam toi duong thang dung bang ban kinh.
3. DICH THU LATEX: 444 cau (37 ham x 6 seed x 2 cau) dich ra PDF
   153 trang, KHONG MOT LOI nao. Da xem tan mat trang PDF.
   (Dich bang macro gia lap ex_test vi may co Lan thieu tabvar.sty
   va bclogo.sty - hai goi nay VPS co du.)
4. De he so 1 chuong 7: 20/20 de du ma tran.
5. 616 bai test qua, 8 bo qua (truoc: 566).

## LOP 10 DA XONG - ca bon ky thi deu ra duoc de

    C1   37/37      C4   46/46      C7   37/37
    C2   15/15      C5   48/48      C8   30/30
    C3   53/53      C6   34/34      C9   27/27

Chay thu 20 de moi ky, moi de 21 cau:

    giua ky 1  (C1-C4)        20/20 du ma tran   420/420 cau
    cuoi ky 1  (C1-C5)        20/20 du ma tran   420/420 cau
    giua ky 2  (C6-C7)        20/20 du ma tran   420/420 cau
    cuoi ky 2  (C6-C9)        20/20 du ma tran   420/420 cau

Da mo test cho ca bon ky trong tests/test_du_cau_giua_ky.py
(truoc day chi bat giua_ky_1) va them chuong 7 vao
tests/test_du_cau_he_so_1.py.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

# Version 3.09 - 2026-09-28

Trang thai: DA KIEM CHUNG

## Vi sao co ban nay

Co Lan tao de he so 1 chuong 3 tren web (tai khoan hoc sinh), mo trang
"Lam bai truc tiep" roi doi chieu voi file PDF tai ve, thay BON cho sai.
Da truy ra tan goc tung cai.

## 1. De chi ra 3 cau, thieu han phan Tra loi ngan - VPS CHAY CODE CU

KHONG PHAI loi cua ban code hien tai. Chay lai dung yeu cau do tren may
co Lan: ra DU 12 cau (6 TN, 1 DS, 2 TLN, 3 TL).

Bung ban code TRUOC cac ban sua 28/09 (commit 01bd144^) ra chay thu:

    seed 0 -> 3 cau  {TN 1, DS 1, TLN 0, TL 1}   <- khop y het PDF co gui
    seed 1 -> 5 cau  {TN 1, DS 1, TLN 1, TL 2}
    seed 4 -> 4 cau  {TN 1, DS 1, TLN 1, TL 1}
    seed 5 -> 3 cau  {TN 1, DS 1, TLN 0, TL 1}

Vay VPS chua keo ve cac ban sua: 01bd144 (buoc chia cau lam mat cau
lang le), b21241f (de he so 1 chay het chuong), 98f9776 (bon loi he so
2). Cach chua: chay "day web" (khong phai "day") - xem docs/14.

GHI NHO: day  = day len GitHub.
         day web = day len GitHub + ssh VPS git pull + restart dich vu.

## 2. PDF ghi "PHAN III" cho tu luan, web ghi "PHAN IV" - DA SUA

_ghep_4_phan (exam_assembler_service) don so La Ma lien tuc: phan nao
rong thi khong chiem so. De thieu Tra loi ngan nen tu luan tut tu IV
xuong III. Trong khi trang web dung bang TEN_PHAN (gia_su_service) gan
so CO DINH theo loai cau -> hai ben goi ten khac nhau cho CUNG mot cau.

Co Lan chot: so La Ma GAN CHET vao loai cau, dung khuon de cua Bo
(QD 764/QD-BGDDT):

    PHAN I   Trac nghiem nhieu phuong an
    PHAN II  Dung/Sai
    PHAN III Tra loi ngan
    PHAN IV  Tu luan

Phan nao khong co cau nao thi bo han, nhung KHONG don so cua phan sau
len. CAC_PHAN_DE nay giu luon so La Ma, bo bien SO_LA_MA.

Da doi luon bai test cu test_phan_rong_thi_bo_han_va_khong_nhay_so_la_ma
- no dang khoa dung luat cu.

## 3. Cau co hinh: PDF co hinh, web khong co gi - SAI DUONG DAN ANH

app/routers/exam.py tra ve "hinh": ["/hinh/<ma>"], nhung router khai
prefix="/api/exam" nen dia chi that la "/api/exam/hinh/<ma>". Trinh
duyet goi "/hinh/..." -> 404.

Vi hinh coi nhu "da dich duoc" (mang hinh khac rong) nen frontend KHONG
hien dong nhac "cau nay co hinh, xem trong PDF" - hoc sinh chi thay o
vuong dau hoi (icon anh hong cua Safari). Dung la cai o vuong trong anh
chup man hinh co gui.

Cau co hinh ma mat hinh la DOI LUON MUC DO cua cau (co Lan chot
27/09/2026), nen them ca luoi an toan: <img onerror="baoHinhHong(this)">
- anh tai khong duoc vi bat ki li do gi (sai duong dan, file bi don dep
sau 1 ngay...) thi thay bang dong chu bao ro, khong de im lang nua.

Da kiem: hinh con song/cu lao (L10_C3_B6_VD036_TL_B) dich ra anh binh
thuong, file co that tren dia - chi la web goi sai dia chi.

## 4. Trang lam bai khong ghi PHAN I/II/... - DA THEM

Truoc day /api/exam/quiz/<de_id> chi tra so_thu_tu + loai_cau, va
lam_bai.html chi in "Cau 1, Cau 2, ... Cau 12" lien mach. Nay:

- API them ba truong: ma_phan, ten_phan, so_trong_phan.
- Trang lam bai in tieu de phan moi khi sang phan moi, va danh so cau
  LAI TU 1 trong moi phan - y het file PDF (co Lan chot), de hoc sinh
  cam de giay doi chieu voi man hinh la khop tung cau.
- Man hinh ket qua va bang chon cau cua Gia su AI cung danh so kieu do.

QUAN TRONG: so_thu_tu (1 mach) VAN la khoa nop bai / cham diem / hoi
gia su. Chi doi so HIEN THI. Neu doi ca khoa thi hai cau khac phan se
trung ten o input (cau_1 cua phan I va cau_1 cua phan II).

De cu sinh truoc ban sua nay khong co so_trong_phan -> frontend tu lui
ve so_thu_tu, khong vo.

## Da kiem chung the nao

1. Them tests/test_trang_lam_bai.py (10 bai) khoa ca bon cho:
   - so La Ma trong PDF phai TRUNG KHOP voi bang TEN_PHAN cua web;
   - phan rong khong keo so cua phan sau tut xuong;
   - URL anh hinh ve phai dung dia chi that cua route (so voi bang
     dinh tuyen cua FastAPI, khong phai so voi chuoi viet tay);
   - trang lam bai co in tieu de phan va co danh so theo phan;
   - khoa nop bai van la so_thu_tu.
2. Kiem tra NGUOC: dung lai hanh vi cu -> bai test do that su bao sai.
   (Bai test URL anh cung da bao sai mot lan khi viet nham prefix.)
3. Chay that ca luong tren may co Lan: sinh de he so 1 chuong 3 ->
   12 cau, dung ten phan, danh so 1..6 / 1 / 1..2 / 1..3, URL anh
   /api/exam/hinh/<ma> va file anh co that tren dia.
4. 627 bai test qua, 8 bo qua (truoc: 616).

## Con lai, chua sua (cho co Lan quyet)

Cau tu luan tren web hien in de bai lien mot mach:
"- Tinh so do goc ACB. ...... - Tinh khoang cach tu A den goc cay C."
trong khi PDF in thanh hai y danh so 1, 2 kem o KQ. Do la do
listEX/\\SA trong LaTeX bi ep phang khi doi sang HTML. Sua duoc, nhung
la doi cach hien thi nen doi co Lan chot.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

# Version 3.10 - 2026-09-29

Trang thai: DA KIEM CHUNG

## Loi: "day web" dut ngay o buoc cap nhat VPS

    day.sh: line 123: syntax error near unexpected token `('
    day.sh: line 123: `  */uvicorn) PY="\$(dirname "\$PY")/python" ;;'

Ma nguon da len GitHub roi nhung VPS KHONG duoc cap nhat - dung luc
dang can day ban sua de he so 1 len (xem Version 3.09 muc 1).

## Nguyen nhan

Ca khoi lenh gui sang VPS nam trong mot lenh thay the:

    KQ_VPS="$(ssh ... bash -s <<VPSEOF 2>&1
    ...
    VPSEOF
    )"

Bash 3.2 - ban di kem macOS, /bin/bash, tu nam 2007 - DOC CA THAN
heredoc de di tim dau ) dong lai. Dem dau ngoac trong than:

    dong 120  PY="\$(systemctl ...            can = +2
    dong 121         | grep -E '(python|uvicorn)\$' ...   can = +1
    dong 122  case "\$PY" in                   can = +1
    dong 123    */uvicorn) PY="\$(dirname ...  can =  0   <-- tuong het lenh

Nhan cua case "*/uvicorn)" la mot dau ) LE. Den do bash 3.2 tuong lenh
thay the da dong, doc tiep phan con lai nhu ma lenh binh thuong va bao
loi. Bash 5 (Linux, may chu, CI) doc dung nen KHONG he bao gi - loi chi
lo ra tren may Mac.

Vi sao truoc do van chay: khoi $( ... heredoc ... ) co tu c399edf
(28/09 04:51), nhung luc ay trong than chua co dau ) le nao. Ba phut
sau, 7bbe5f6 them nhanh case "*/uvicorn)" - tu do hong.

## Da sua

Ghi lenh ra TEP TAM roi moi ssh, khong boc heredoc trong $( ) nua:

    TEP_LENH_VPS="$(mktemp "${TMPDIR:-/tmp}/nhd_lenh_vps.XXXXXX")"
    TEP_KQ_VPS="$(mktemp "${TMPDIR:-/tmp}/nhd_kq_vps.XXXXXX")"
    cat > "$TEP_LENH_VPS" <<VPSEOF
    ...
    VPSEOF
    ssh ... bash -s < "$TEP_LENH_VPS" > "$TEP_KQ_VPS" 2>&1
    KQ=$?
    KQ_VPS="$(cat "$TEP_KQ_VPS")"
    rm -f "$TEP_LENH_VPS" "$TEP_KQ_VPS"

NOI DUNG lenh gui sang VPS giu NGUYEN TUNG CHU (da diff: 0 dong khac).

## Da kiem chung the nao

1. Than heredoc ban cu va ban moi: diff ra 0 dong khac.
2. Chay thu ca doan voi ssh GIA LAP:
   - duong binh thuong: lenh sang VPS dung nhu mong doi (bien cua may
     Mac da the san: /root/NganHangDe, nganhangde; bien cua VPS giu
     nguyen: \$PY, \$(dirname "\$PY"));
   - duong loi (ssh tra ma 255): in dung loi canh bao, thoat ma 1;
   - ca hai duong deu don sach tep tam.
3. Them tests/test_kich_ban_day.py (5 bai) cam han hai thu:
   - heredoc nam trong $( ) - dung cai vua lam hong;
   - cu phap chi co tu bash 4 tro len (declare -A, ${x^^}, mapfile,
     |&, &>>...) vi may Mac chi co bash 3.2.
   Da kiem nguoc: cho bai test doc ban day.sh CU thi no bao sai dung
   dong 109.
4. Quet ca hai kich ban trong scripts/: khong con cho nao dung cu phap
   bash 4. bash -n qua ca hai.
5. 633 bai test qua, 8 bo qua (truoc: 627).

## Bai hoc

Kich ban chay tren MAY MAC phai theo bash 3.2, du may chu va CI deu
chay bash 5 va khong bao gi. Nay da co bai test khoa.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

# Version 3.11 - 2026-09-29

Trang thai: DA KIEM CHUNG

## Loi: hai cau Dung/Sai roi vao CUNG MOT CHUONG

Co Lan mo de tren web, thay cau 3 (tap hop) va cau 4 (menh de) deu
thuoc chuong 1, va nhac: "toi co chot de cau dung sai phai o 2 chuong
khac nhau co ma".

Do duoc tren may co Lan, 30 de moi ky:

    giua ky 1  30/30 de CA HAI cau Dung/Sai o chuong 1
    cuoi ky 1  30/30 de CA HAI cau Dung/Sai o chuong 1
    giua ky 2   0/30  (chuong 6 va 7 co so tiet gan nhau nen may man)
    cuoi ky 2   0/30

Khong nhung trung chuong ma con TRUNG Y HET NHAU: de nao cung ra dung
L10_C1_TF_A + L10_C1_TF_B (menh de + tap hop), khong de nao khac de nao.

## Nguyen nhan: luat chuong bi mat tu ban 2.38 (12/09/2026)

Truoc 2.38 co ham _chon_chuong_dung_sai() - chon dung N CHUONG khac
nhau. Ban 2.38 doi sang _chon_bai_dung_sai() de lam dung quy dinh moi
"chia cau ve tung bai theo ti le so tiet". Nhung ham moi xep TAT CA cac
bai trong pham vi chung MOT HANG theo so tiet giam dan roi lay N bai
dau - khong con biet gi den chuong nua.

Lop 10: bai 1 (Menh de) va bai 2 (Tap hop) cua chuong 1 nhieu tiet nhat
trong ca pham vi giua ky 1, nen hai cau Dung/Sai luon roi ca vao do.

_chon_chuong_dung_sai() van nam trong tep nhung TU 12/09 DEN NAY KHONG
HE DUOC GOI - da kiem bang grep ca ma nguon. Changelog 2.38 co ghi ro
"ham cu con giu lai (khong con duoc goi)".

LUU Y quan trong: CN_QuestionSelector chon cau Dung/Sai theo CHUONG chu
khong theo bai (Ngoai le 1, docs/04) - nen chuong moi la thu quyet dinh
cau nao ra de, con bai chi dung de tru suat o cac phan khac. Vi vay
chon bai ma khong nhin chuong la hong dung cho quan trong nhat.

## Da sua

_chon_bai_dung_sai() nay chia CHUONG truoc, trong chuong moi chon bai:

- Xep cac chuong theo bai nhieu tiet nhat cua chuong do, giam dan (van
  giu tinh than "bai day nhieu tiet hon thi duoc nhieu cau hon" ma co
  Lan chot 12/09).
- Rai lan luot moi chuong MOT cau.
- Chi khi so cau Dung/Sai NHIEU HON so chuong trong pham vi moi quay
  lai chuong da dung - va luc ay lay BAI KHAC trong chuong do, khong
  lap lai dung bai cu.

De he so 1 khong doi gi (pham vi chi co 1 chuong, 1 cau Dung/Sai).

## Da kiem chung the nao

1. Sau khi sua: 0/30 de trung chuong o CA BON ky thi.
   Chon ra that su: L10_C1_TF_* + L10_C2_TF_* (truoc: C1_TF_A + C1_TF_B).
2. Kiem nguoc: dung lai hanh vi cu roi chay chinh bai test -> bao sai
   dung nhu mong doi.
3. Them tests/test_dung_sai_khac_chuong.py (27 bai) khoa:
   - bon ky thi x 6 seed: khong ky nao co hai cau Dung/Sai cung chuong;
   - rai moi chuong mot cau truoc khi quay vong, quay vong thi phai
     sang bai khac;
   - VAN uu tien bai nhieu tiet trong moi chuong (khong duoc sua luat
     chuong ma bo mat quy dinh so tiet);
   - bai_id khong doc duoc chuong thi chay nhu cu (khong vo).
4. De van ra DU ma tran sau khi sua:
   he so 1: chuong 1..9 deu 20/20 de;
   he so 2: bon ky deu 20/20 de, 420/420 cau moi ky.
5. 661 bai test qua, 8 bo qua (truoc: 633).

## Con lai, cho co Lan quyet

Cap chuong cua hai cau Dung/Sai hien CO DINH: giua ky 1 va cuoi ky 1
luon ra chuong 1 + chuong 2, khong bao gio ra chuong 3 hay 4. Vi cach
xep chuong theo so tiet la tinh (khong co ngau nhien). Muon moi de moi
khac, co the boc ngau nhien trong so cac chuong cua pham vi (van uu
tien chuong nhieu tiet). Doi co Lan chot roi lam.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

# Version 3.12 - 2026-09-29

Trang thai: DA KIEM CHUNG

## Loi: cai thu vien tren VPS dut giua chung

Co Lan ssh vao VPS, chay dung lenh ma day.sh goi y:

    python3 -m pip install --break-system-packages -r requirements.txt
    ...
    Installing collected packages: urllib3, typing_extensions, sympy, ...
      Attempting uninstall: urllib3
        Found existing installation: urllib3 2.0.7
    ERROR: Cannot uninstall urllib3 2.0.7, RECORD file not found.
           Hint: The package was installed by debian.

urllib3 la goi DAU TIEN trong danh sach cai, nen lenh dut ngay tu dau:
43 goi con lai KHONG duoc cai goi nao.

## Nguyen nhan

Ubuntu cai san urllib3 bang APT (goi python3-urllib3). Goi do khong co
tep RECORD nen pip khong biet no gom nhung tep gi -> khong go duoc.
requirements.txt lai ghim urllib3==2.7.0 trong khi he thong co 2.0.7,
nen pip BUOC phai go ban cu truoc khi cai ban moi -> dut.

Cai sai nam o chinh loi goi y cua day.sh: bao chay CA requirements.txt
tren python HE THONG. Tren may chu Ubuntu thi khong duoc lam vay.

Them nua: ma nguon cua minh KHONG he import urllib3 truc tiep - no chi
la goi phu cua requests, va requests chay binh thuong voi 2.0.7. Ep cho
bang ban ghim vua vo ich vua co the lam hong cac cong cu he thong khac
cung dung goi do.

## Da sua

1. Them scripts/thu_vien_thieu.py: doc requirements.txt roi chia lam
   hai loai:
   - THIEU HAN (chua cai bao gio)  -> in san lenh cai DUNG nhung goi ay;
   - LECH BAN (da co, khac ban)    -> BAO DE YEN, khong dong vao.
   Nhan ca ten co gach ngang lan gach duoi (typing_extensions ~
   typing-extensions). Ma thoat 1 neu con goi thieu han.

2. day.sh khong con goi y "-r requirements.txt" nua. Buoc kiem thu vien
   trong ssh gio goi thang tep soat bang DUNG con python cua dich vu:

       "$PY" /root/NganHangDe/scripts/thu_vien_thieu.py

   Ban ma nguon cu (chua co tep soat) thi lui ve kiem tam num2words.

3. docs/14_DEPLOYMENT.md: thay muc huong dan cai thu vien, ghi ro vi sao
   tuyet doi khong chay ca requirements.txt tren python he thong.

## Da kiem chung the nao

1. Chay tep soat that: bao dung goi thieu, va 21 goi lech ban deu duoc
   xep vao muc "de yen".
2. Them tests/test_thu_vien_thieu.py (8 bai), trong do bai then chot:
   goi DA CAI nhung lech ban thi KHONG duoc coi la thieu - dung cho
   urllib3 vap phai.
3. Bai test test_day_sh_KHONG_con_xui_chay_ca_requirements: quet day.sh,
   thay dong "pip install ... requirements.txt" nao ngoai chu thich la
   bao sai. Da kiem nguoc: ban day.sh CU co dong do o dong 141 va 143.
4. Chay thu ca doan cap nhat VPS voi ssh gia lap: lenh gui sang may chu
   dung nhu mong doi.
5. 671 bai test qua, 8 bo qua (truoc: 661).

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

# Version 3.13 - 2026-09-29

Trang thai: CHO CO LAN DUYET NOI DUNG YEU CAU

## Lop 10 DA XONG - bat dau lop 11

Chot lai lop 10: 327/327 dang deu co ham; ca bon ky thi ra de du ma tran.

    C1 37  C2 15  C3 53  C4 46  C5 48  C6 34  C7 37  C8 30  C9 27

## Da soat du lieu lop 11 truoc khi viet ham

    PPCT lop 11                 33 bai, 9 chuong, du 4 moc thi
                                (GK1 o B10, CK1 o B17, GK2 o B24, CK2 o B33)
    Curriculum -> PPCT          0 cho lech
    Mapping -> Curriculum       0 ID sai khuon, 0 ID khong co yeu cau
    Moi chuong 2 dang Dung/Sai  du ca 9 chuong
    Blueprint lop 11            chay duoc 9 chuong he so 1 + ca 4 ky thi

Nghia la curriculum, ppct, mapping cua lop 11 DA CO VA SACH. Chi thieu
dung phan ham Python: 238 dang, data/python_bank/toan11/ dang trong.

    C1 39  C2 22  C3 15  C4 32  C5 21  C6 27  C7 45  C8 14  C9 23

## Lo hong DUY NHAT tim duoc: chuong 8 khong co yeu cau muc Van dung

Curriculum chuong 8 (Cac quy tac tinh xac suat) chi co NB 3 + TH 4,
khong co yeu cau nao muc Van dung. Do duoc: de he so 1 chuong 8 mat 6
cau (1 TN + 2 TLN + 3 TL deu o muc VD/VDC). Doi chieu: moi chuong khac
cua lop 11 va lop 10 deu co dang muc VD.

Co Lan chot 29/09/2026: bo sung yeu cau muc Van dung.

Da them 3 yeu cau vao data/curriculum/toan11/L11_C8.json:

    L11_C8_B28_VD149  Van dung duoc bien co doi va tinh doc lap de tinh
                      xac suat cua bien co "co it nhat mot" trong mot so
                      bai toan thuc tien.
    L11_C8_B29_VD150  Van dung duoc cong thuc cong xac suat de giai quyet
                      mot so bai toan thuc tien voi hai bien co khong
                      xung khac.
    L11_C8_B30_VD151  Van dung duoc cong thuc nhan xac suat va so do hinh
                      cay de giai quyet bai toan thuc tien gom nhieu giai
                      doan doc lap.

So thu tu 149-151 noi tiep sau so lon nhat dang dung cua lop 11 (148),
KHONG danh chen vao khoang 130-136 cua chuong 8 - danh chen se phai
danh so lai chuong 9 va lam hong cac ID mapping da co.

Va 8 dang vao data/mapping/toan11/L11_C8.json (VD-MC 3, VD-SA 2,
VD-TL 3) - dung bang nhu cau cua ma tran he so 1, co du mot chut de
xoay vong bien the. Chuong 8 tu 14 -> 22 dang.

Moi dong them deu mang ghi_chu "CLAUDE THEM 29/09/2026 - co Lan duyet
lai noi dung yeu cau can dat".

LUU Y khi duyet: van ban Chuong trinh GDPT 2018 cua chuong nay dung dong
tu cao nhat la "Tinh duoc", khong co "Van dung duoc". Ba yeu cau them
vao KHONG dua them kien thuc moi - van chi dung cong thuc cong, cong
thuc nhan cho bien co doc lap, bien co doi, to hop va so do hinh cay
(KHONG dung xac suat co dieu kien - do la lop 12). Chung chi nang mu'c
do van dung cua chinh nhung kien thuc ay len bai toan thuc tien.

## Da kiem chung the nao

1. De he so 1 chuong 8 lop 11: truoc khi sua mat 6 cau, sau khi sua
   5/5 seed deu "KHONG THIEU CAU NAO".
2. Bon ky thi lop 11 van dung blueprint duoc binh thuong.
3. 131 bai test ve tinh nhat quan cua ba lop du lieu deu qua, trong do
   co bai soi "content cua mapping phai khop curriculum" va bai soi
   "ten bai phai khop PPCT".
4. 671 bai test qua, 8 bo qua.

## Viec tiep theo (co Lan chot 29/09/2026)

- Hai chuong hinh khong gian C4 (32 dang) va C7 (45 dang) DE SAU CUNG,
  vi phai dung hinh TikZ 3D.
- Bay chuong dai so lam truoc: C1 39, C2 22, C3 15, C5 21, C6 27,
  C8 22, C9 23 - tong 169 dang.
- Co Lan co tep Python san cho MOT SO chuong; chuong nao co thi chuyen
  doi theo khuon math_type, chuong nao khong thi viet moi.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

# Version 3.14 - 2026-09-29

Trang thai: DA KIEM CHUNG

## Lam sach lop 10 TRUOC khi sang lop 11 (co Lan chot)

Co Lan mo trang "Lam bai truc tiep" va thay bon kieu hong, tat ca deu
KHONG lo ra trong file PDF - vi PDF va web dung hai bo may khac nhau.
"Truoc khi lam tiep phai chinh sua loi lop 10 da, de cac lop tiep theo
khong loi nua."

## 1. O do "Misplaced &" o cau co he bat phuong trinh

\heva (he va) va \hoac (he hoac) KHONG phai lenh chuan - chinh
data/config/latex_template.tex tu dinh nghia:

    \newcommand{\heva}[1]{\left\{\begin{aligned}#1\end{aligned}\right.}

PDF dich duoc vi co dinh nghia ay. MathJax tren web khong biet, nen
\begin{aligned} khong bao gio mo ra va dau & tro thanh & tran ->
"Misplaced &".

Sua: khai bao lai \heva, \hoac, \vv trong phan macros cua MathJax o CA
HAI trang lam_bai.html va chat.html. Sua o day thi MOI cau dung cac
lenh ay deu hien dung, khong phai sua tung ham trong ngan hang.

## 2. He phuong trinh hien ra MOT MACH

renderLatexText doi MOI "\\" thanh <br>, ke ca "\\" nam TRONG cong
thuc - ma o do no la dau xuong dong CUA cong thuc (aligned, cases,
array). Ket qua: "{x >= -6x <= 34x - 9y <= 12x + 9y <= 39".

Sua: them ham tachDoanToan() cat chuoi thanh cac doan TOAN ($...$,
$$...$$, \( \), \[ \]) va cac doan CHU; chi doi \\ va xuong dong that
o doan CHU, doan toan giu nguyen tung ky tu cho MathJax.

## 3. Cac y cua cau tu luan dinh lien nhau, va co "......" o sau

Hai nguyen nhan:
- renderLatexText khong doi xuong dong THAT (\n) thanh <br>. Bo phan
  tich de bai da doi \item thanh "\n- " roi nhung web nuot het.
- _xoa_khoi_dap_an_an thay \SA[4]{..} bang chuoi "......" cho giong o
  dien dap an trong PDF. Tren web hoc sinh lam ra GIAY, khong go vao
  dau ca, nen day cham chi lam de bai roi rac.

Sua: doi \n thanh <br> ngay trong doan CHU (khong dong vao cong thuc),
gop nhieu dong trong lien nhau con nhieu nhat mot dong, va xoa han
"......". Them xu ly moi truong listEX (truong danh sach ma ngan hang
de dung that - truoc chi xu ly enumerate/itemize) va bo doi so tuy chon
\begin{listEX}[1] - chinh doi so nay truoc day hien ra thanh dong "1."
thua o dau danh sach.

## 4. Phuong an tra loi bang chu hien thanh "Mienngugiac"

L10_C2_B4_TH027_MC_B goi MC_SA_answer_const, ma ham nay boc MOI phuong
an trong $...$. "Mien ngu giac" bi doc nhu cong thuc -> mat het dau
cach, in nghieng kieu toan. Sua: dung MC_SA_answer_text.

## Soat CA NGAN HANG, tim them ba ho loi cung kieu

Viet may soat chay tren ket qua THAT cua tung ham:

    chu tieng Viet nam tran trong $...$     1 ham   (da sua)
    chu dam kieu Markdown **dam**          6 ham   (24 cho, da sua)
    dau \ le cuoi dong                     12 ham  (31 dong, da sua)

Loi dau gach cheo: trong f-string KHONG co tien to r, "\\" chi ra MOT
dau gach cheo, nen LaTeX nhan duoc "\" + xuong dong = mot dau cach,
MAT luon dau xuong dong. Ca loi giai bi don thanh mot khoi. Da doi
thanh "\\\\" o 31 dong cuoi dong cua cac f-string do.

## Va sau chot: 6 ham co the HONG khi ra de

Chay thu 343 ham x 3 muc socau x 40 seed (truoc day chi chay 1 muc
socau) tim ra 6 ham sinh ra phuong an nhieu TRUNG NHAU -> NhieuTrungError
-> cau bien thanh o "[THIEU O PYTHON]" trong de:

    L10_C3_B5_TH031_MC_A    bu phuong an ngau nhien ma khong so lai voi
                            dap so; lai dung set() nen khong tai lap duoc
    L10_C3_B6_TH033_MC_A    danh sach nhieu tu ghep, khong chong trung
    L10_C3_B6_TH034_SA_A    2*S va b*c//2 LUON bang nhau (vi S = bc/4)
    L10_C4_B10_TH050_MC_A   bo so suy bien lam hai phuong an trung nhau
    L10_C4_B10_TH052_MC_A   nhu tren
    L10_C4_B10_VD056_MC_A   nhu tren

Da cho ca sau di qua _ba_nhieu/_ba_nhieu4 (ham chong trung co buoc du
phong) - dung khuon da dung cho chuong 5, 6, 7.

## Da kiem chung the nao

1. 343/343 ham lop 10 chay sach 3 muc socau x 40 seed - truoc: 6 ham hong.
2. Nap Y NGUYEN ham render cua trang web bang node roi chay tren 343 de
   bai THAT: 0 cau con <br> lot vao cong thuc, 0 cau con listEX/\item
   tho, 0 cau con "......", 0 cau lo \SA/\shortans.
3. Them tests/test_hien_thi_web.py (1035 bai) khoa ca sau ho loi:
   - chu tieng Viet khong duoc nam tran trong $...$;
   - khong duoc dung **dam** kieu Markdown;
   - khong duoc co dau \ le cuoi dong;
   - lenh rieng cua template ma ngan hang CO DUNG thi MathJax phai biet
     (bai test tu doc latex_template.tex roi doi chieu - hai ben khong
     the lech nhau nua);
   - renderLatexText phai goi tachDoanToan;
   - phai xu ly moi truong listEX;
   - va mot bai chay that ham render bang node tren de bai that.
   Bai test cuoi tu bo qua neu may khong co node.
4. De he so 1 lop 10 van du ma tran: chuong 1..9 deu 10/10 de.
5. 1707 bai test qua, 8 bo qua (truoc: 671).

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

# Version 3.15 - 2026-09-29

Trang thai: DA KIEM CHUNG

## Lop 11 chuong 3: 15/15 dang co ham

Cac so dac trung do xu the trung tam cua mau so lieu GHEP NHOM.
Viet moi hoan toan theo Curriculum + Mapping da co.

    B8  Mau so lieu ghep nhom                1 dang
    B9  Cac so dac trung do xu the trung tam 12 dang
    Cau Dung/Sai cua chuong                   2 dang

## Quy uoc SGK KNTT lop 11 dung trong tep

  * Nhom la nua khoang [u_i; u_{i+1}), gia tri dai dien la TRUNG DIEM.
  * Trung vi: tim nhom chua gia tri thu n/2 (KHONG phai (n+1)/2 nhu mau
    khong ghep nhom o lop 10), roi noi suy theo tan so tich luy.
  * Tu phan vi: CUNG cong thuc, thay n/2 bang n/4 va 3n/4.
  * Mot: nhom co tan so lon nhat, noi suy theo hai nhom ke ben.

## Bang so lieu ve bang TikZ, KHONG dung tabular

Day la cho quan trong nhat cua chuong nay: de bai chinh la CAI BANG -
mat bang thi cau khong con lam duoc nua.

MathJax tren trang lam bai KHONG dung duoc moi truong tabular, nen bang
viet bang tabular se BIEN MAT tren web. Vi vay bang tan so duoc ve bang
TikZ thuan (chi \draw va \node) roi truyen qua duong dothi_de - hinh
TikZ duoc dich san ra anh luc sinh de nen hien dung o CA PDF LAN WEB.
Da xem tan mat anh dich ra.

Loi giai thi khong dung bang nua ma liet ke mot dong
("$c_1 = 42,5$ (tan so $6$); $c_2 = ...$") - vua du ro vua hien duoc
o moi noi.

Cung KHONG dung tkz-tab (may co Lan thieu goi tabvar).

## So lieu chon de dap so DEP

Co mau n chia het cho 4; ba vi tri n/4, n/2, 3n/4 deu roi HAN vao trong
mot nhom (khong roi dung dau mut); mot duy nhat va khong o hai dau
(de cong thuc mot dung duoc ca hai nhom ke ben); va moi so dac trung
deu LAM TRON duoc dut khoat den hang phan tram - tranh cac gia tri roi
sat mep .xx5 vi luc ay hoc sinh lam tron len hay xuong deu co ly, ma
cau tra loi ngan cham bang SO KHOP CHUOI nen se cham oan.

## Da ap dung het bai hoc cua lop 10 (Version 3.14)

  * chu tieng Viet KHONG bao gio nam tran trong $...$;
  * khong dung chu dam kieu Markdown;
  * moi chuoi co dau gach cheo deu la chuoi r"...";
  * moi danh sach phuong an nhieu deu di qua _ba_nhieu11;
  * so dung lam toa do TikZ luon dung dau CHAM (ham _toa rieng).

Mot cho da tu bat: boi canh "diem kiem tra mon Toan" ban dau bat dau tu
4, bon nhom rong 2 -> nhom cuoi thanh [10; 12), khong co diem nao nhu
vay. Da doi thanh bat dau tu 2.

## Da kiem chung the nao

1. 15/15 ham chay sach 3 muc socau x 60 seed; moi ket qua deu: so dau $
   chan, ngoac can, khong con tabular, khong co **dam**, khong co dau
   gach cheo le.
2. Kiem toan DOC LAP 960 cau: doc lai bang tan so TU CHINH HINH TIKZ
   cua de roi tu tinh lai so trung binh, trung vi, tu phan vi va mot
   bang cong thuc viet tay - 0 cho sai.
3. De he so 1 chuong 3 lop 11: 20/20 de du ma tran.
4. 1762 bai test qua, 8 bo qua (truoc: 1707). Bo test
   test_hien_thi_web.py tu dong soi ca cac ham lop 11 moi viet.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

# Version 3.16 - 2026-09-29

Trang thai: DA KIEM CHUNG

## Lop 11 chuong 2: 22/22 dang co ham

Day so. Cap so cong va cap so nhan. Viet moi theo Curriculum + Mapping.

    B5  Day so                4 dang
    B6  Cap so cong           8 dang
    B7  Cap so nhan           8 dang
    Cau Dung/Sai cua chuong   2 dang

## So lieu chon de dap so DEP

u_1, d, q deu NGUYEN; cap so nhan chi dung q nguyen (2, 3, -2, -3) nen
moi so hang va moi tong deu la SO NGUYEN, viet duoc chinh xac - cau
tra loi ngan cham bang so khop chuoi nen khong duoc co so thap phan vo
han. Da chan cac bo so lam |u_n| hoac |S_n| vuot qua 10^6 (de bai se
kho doc, va hoc sinh khong bam may kip).

## Mot cho lech nhan trong Mapping - da ghi chu de co Lan xem

L11_C2_B7_NB036_TL_A co nhan Dang ghi "Bai toan thuc tien ve cap so
CONG", nhung yeu cau can dat cua chinh L11_C2_B7_NB036 la "Nhan biet
duoc mot day so la cap so NHAN". Da viet ham theo YEU CAU CAN DAT
(cap so nhan) va ghi chu ngay trong docstring cua ham. Nhan Dang chi la
chu de doc, khong anh huong viec chon cau; co Lan sua lai luc nao cung
duoc.

## Da kiem chung the nao

1. 22/22 ham chay sach 3 muc socau x 60 seed; moi ket qua deu: so dau $
   chan, ngoac can, khong co tabular, khong co **dam**, khong co dau
   gach cheo le.
2. Kiem toan DOC LAP 1050 cau: doc lai u_1, d, q va chi so n TU CHINH
   DE BAI bang bieu thuc chinh quy, roi tu tinh lai u_n, S_n va cong
   sai bang cong thuc viet tay - 0 cho sai.
3. De he so 1 chuong 2 lop 11: 20/20 de du ma tran.
4. 1842 bai test qua, 8 bo qua (truoc: 1762).

## Hien trang lop 11

    C1  0/39   C4  0/32 (hinh)   C7  0/45 (hinh)
    C2 22/22   C5  0/21          C8  0/22
    C3 15/15   C6  0/27          C9  0/23

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

# Version 3.17 - 2026-09-29

Trang thai: DA KIEM CHUNG

## Lop 11 chuong 9: 23/23 dang co ham

Dao ham. Viet moi theo Curriculum + Mapping.

    B31 Dinh nghia va y nghia cua dao ham   9 dang
    B32 Cac quy tac tinh dao ham            6 dang
    B33 Dao ham cap hai                     5 dang
    Cau Dung/Sai cua chuong                 2 dang

Bao gom: dinh nghia dao ham bang gioi han, y nghia hinh hoc (he so goc
tiep tuyen) va y nghia co hoc (van toc, gia toc), so e, cac cong thuc
dao ham so cap, quy tac tich va ham hop, dao ham cap hai.

## So lieu chon de dap so DEP

He so nguyen, diem x_0 nguyen nho (|f(x_0)| va |f'(x_0)| deu khong qua
60) nen moi gia tri dao ham va moi he so cua tiep tuyen deu NGUYEN -
cau tra loi ngan cham bang so khop chuoi.

Cau tu luan "giai phuong trinh f'(x) = 0" dung khuon
f(x) = 2x^3 - 3(p+q)x^2 + 6pq x + r, khi do f'(x) = 6(x-p)(x-q) nen hai
nghiem luon NGUYEN va hoc sinh nham duoc ngay - khong phai dung cong
thuc nghiem.

## Da kiem chung the nao

1. 23/23 ham chay sach 3 muc socau x 60 seed; moi ket qua deu: so dau $
   chan, ngoac can, khong co tabular, khong co **dam**, khong co dau
   gach cheo le.
2. Kiem toan DOC LAP 450 cau: doc lai da thuc TU CHINH DE BAI bang bieu
   thuc chinh quy, tu dao ham bang quy tac he so - so mu roi doi chieu
   voi dap an cua ham - 0 cho sai.
3. De he so 1 chuong 9 lop 11: 20/20 de du ma tran.
4. 1925 bai test qua, 8 bo qua (truoc: 1842).

## Hien trang lop 11

    C1  0/39   C4  0/32 (hinh)   C7  0/45 (hinh)
    C2 22/22   C5  0/21          C8  0/22
    C3 15/15   C6  0/27          C9 23/23

Da xong 60/238 dang.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 3.18 - 2026-09-29

## Lop 11 chuong 5 (Gioi han. Ham so lien tuc): 23/23 dang co ham

Viet moi data/python_bank/toan11/L11_C5.py.

Bai 15 (gioi han day so): nhan biet gioi han co ban, gioi han day phan
thuc, tong cap so nhan lui vo han (MC + SA + TL).
Bai 16 (gioi han ham so): gioi han tai mot diem, gioi han tai vo cuc,
gioi han vo cuc mot phia, dang vo dinh 0/0, bai toan thuc tien.
Bai 17 (ham so lien tuc): ham so cap co ban, diem gian doan, tim tham so
de lien tuc, xet tinh lien tuc (tu luan), tong - hieu - tich - thuong.
Hai cau Dung/Sai cap chuong theo thang a) NB - b) TH - c) VD - d) VDC.

So lieu chon de DAP SO DEP: moi gioi han deu ra so nguyen hoac phan so
toi gian; cap so nhan lui vo han chon q = 1/k de tong ra phan so dep;
cau SA deu co dap so NGUYEN nen cham bang so khop chuoi khong lech.

## Bit lo hong ma tran he so 1 (quan trong)

Phat hien: mot so YEU CAU CAN DAT muc Van dung duoc Blueprint goi den
nhung Mapping chua khai dang SA hoac TL, nen de he so 1 bi chen o trong
(placeholder) thay cho cau that. Kiem tra 25 de x 9 chuong x 2 lop.

LOP 10 - chuong 7 thieu 7 dang, nay da bo sung DU:
  VD107 SA (he so tu do duong thang song song)
  VD109 TL (vi tri tuong doi, duong song song, khoang cach)
  VD113 SA (tam va ban kinh duong tron qua ba diem)
  VD114 TL (duong tron tiep xuc duong thang)
  VD117 SA (vung phu song dang duong tron)
  VD123 SA (cong vom nua elip)
  VD124 SA (khoang cach ngan nhat den duong di thang)

LOP 11 - bo sung cho cac chuong da co ham:
  C3 VD046 SA (chenh lech so trung binh hai mau ghep nhom)
  C5 VD080 SA + TL (bai toan thuc tien gan voi gioi han ham so)
  C9 VD145 SA (van toc tuc thoi) va VD148 SA (gia toc tuc thoi)

Sau khi bo sung: LOP 10 sach hoan toan - 9/9 chuong ra du 12 cau, khong
con o trong nao. Lop 11 chi con thieu o cac chuong CHUA viet ham
(C1, C4, C6, C7, C8) - se bo sung ngay khi viet ham cho tung chuong do.

Cac dong Mapping moi deu co ghi_chu "CLAUDE THEM 29/09/2026 - co Lan
duyet lai noi dung yeu cau can dat".

## Cac loi hien thi da sua trong dot nay

1. "x - -1" trong loi giai gioi han mot phia - nay dung _nhi_thuc.
2. "3.(-4) + -2.(-1)" khi thay toa do - them helper _cong_tich7 viet
   hang tu cong mot tich cho dung dau.
3. "3/2 = 3/2" thua khi phan so da toi gian - chi viet buoc rut gon khi
   that su co rut gon.
4. "dfrac{-5}{n}" - them helper _hang_chia viet dau truoc phan so.
5. Cau SA "chenh lech hai so trung binh": lay hieu cua HAI SO DA LAM
   TRON de dap so khop voi cach hoc sinh tinh (tranh lech 0,01).

## Da kiem chung the nao

1. 23/23 ham chuong 5 chay sach 3 muc socau x 60 seed; 7 ham moi cua
   lop 10 chuong 7 va 5 ham moi cua lop 11 chay sach 60-80 seed.
2. De he so 1 chuong 5 lop 11: 20/20 de du ma tran 6-1-2-3.
3. Quet lai toan bo: 25 de x 9 chuong x 2 lop = 450 de. Lop 10 khong
   con o trong; lop 11 chi con o cac chuong chua viet ham.
4. 2048 bai test qua, 8 bo qua (truoc: 1925).

## Hien trang lop 11

    C1  0/39   C4  0/32 (hinh)   C7  0/45 (hinh)
    C2 22/22   C5 23/23          C8  0/22
    C3 16/16   C6  0/27          C9 25/25

Da xong 86/251 dang.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 3.19 - 2026-09-29

## Lop 11 chuong 6 (Ham so mu va ham so logarit): 33/33 dang co ham

Viet moi data/python_bank/toan11/L11_C6.py.

Bai 18 (luy thua so mu thuc): nhan biet luy thua so mu huu ti, tinh chat
phep tinh luy thua, gia tri bieu thuc so, lai kep (MC + SA + TL).
Bai 19 (logarit): dinh nghia, tinh chat, doi co so, bai toan tang truong
vi khuan, do Richter cua dong dat (MC + SA + TL).
Bai 20 (ham so mu, ham so logarit): nhan biet, do pH, NHAN DANG DO THI
(co hinh), tinh chat qua do thi (co hinh), phan ra phong xa.
Bai 21 (PT, BPT mu va logarit): giai PT mu, PT logarit, BPT mu, bai toan
lai kep tim so nam.
Hai cau Dung/Sai cap chuong theo thang a) NB - b) TH - c) VD - d) VDC.

Hai do thi ham so mu va ham so logarit ve bang TIKZ THUAN
(plot(\x,{pow(a,\x)}) va plot(\x,{ln(\x)/ln(a)})), KHONG dung pgfplots -
da dich thu tren may va qua luon hinh_ve_service nen web cung co hinh.

So lieu chon de DAP SO DEP:
  - luy thua huu ti: co so luon la luy thua dung (8^(2/3), 16^(3/4)...)
    nen ket qua NGUYEN;
  - logarit: doi so luon la luy thua dung cua co so;
  - lai kep: lai suat chon trong {5,10,20,25,50}% nen (1+r)^n la so thap
    phan HUU HAN; bai "tim so nam" dung r = 1/4 (P = c.4^n, Q = c.5^n)
    hoac r = 1/2 (P = c.2^n, Q = c.3^n) nen so nam NGUYEN;
  - phan ra phong xa: khoi luong dau chia het cho 2^k.

## Bo sung 6 dang con thieu cua chuong 6

VD088 TL (lai kep), VD093 SA + TL (do Richter), VD097 SA + TL (phan ra
phong xa), VD099 SA (so nam gui tiet kiem). Nho vay de he so 1 chuong 6
khong con o trong nao.

## Da kiem chung the nao

1. 33/33 ham chay sach 3 muc socau x 60 seed.
2. Kiem toan DOC LAP 2880 cau: doc lai so lieu TU CHINH DE BAI bang bieu
   thuc chinh quy roi tu tinh lai dap so (luy thua, logarit, lai kep,
   Richter, phan ra, PT logarit) - 0 cho sai.
3. Hai do thi moi da dich thanh anh PNG qua dung hinh_ve_service (duong
   di that cua web), xem lai anh bang mat: dung dang, dung diem dac biet.
4. De he so 1 chuong 6 lop 11: 20/20 de du ma tran 6-1-2-3.
5. Quet 25 de x 9 chuong x 2 lop: lop 10 sach; lop 11 chi con thieu o
   C1, C4, C7, C8 la cac chuong CHUA viet ham.
6. 2167 bai test qua, 8 bo qua (truoc: 2048).

## Hien trang lop 11

    C1  0/39   C4  0/32 (hinh)   C7  0/45 (hinh)
    C2 22/22   C5 23/23          C8  0/22
    C3 16/16   C6 33/33          C9 25/25

Da xong 119/257 dang.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 3.20 - 2026-09-29

## Lop 11 chuong 8 (Cac quy tac tinh xac suat): 23/23 dang co ham

Viet moi data/python_bank/toan11/L11_C8.py.

Bai 28 (bien co hop, giao, doc lap): nhan biet ba khai niem; bai toan
"co it nhat mot" qua BIEN CO DOI (MC + SA + TL).
Bai 29 (cong thuc cong): khao sat lop/cau lac bo/to dan pho, bai toan
thuc tien hai bien co KHONG xung khac (MC + SA + TL).
Bai 30 (cong thuc nhan, to hop, so do hinh cay): bien co giao cua hai
bien co doc lap, xac suat bang to hop (hop bi), SO DO HINH CAY (co hinh),
bai toan ba giai doan doc lap (MC + SA + TL).
Hai cau Dung/Sai cap chuong theo thang a) NB - b) TH - c) VD - d) VDC.

So do hinh cay hai tang ve bang TIKZ THUAN, da dich thu ra anh PNG qua
hinh_ve_service nen web cung co hinh.

So lieu chon de DAP SO DEP:
  - moi xac suat cho truoc co DUNG mot chu so thap phan, nen tich hai
    xac suat luon co dung hai chu so thap phan (khong phai lam tron);
  - bai ba giai doan duoc loc lai sao cho tich ba so van viet duoc dung
    hai chu so thap phan;
  - bai dung to hop loc bo cac truong hop roi dung vao moc lam tron
    0,xx5 (ham _an_toan_lam_tron) nen dap so lam tron khong gay tranh cai;
  - bai to hop luon hoi "dung j vien do" voi 1 <= j <= k-1 de loi giai
    khong phai viet C_x^0.

## Bo sung dang con thieu cua chuong 8

VD149 SA (xac suat "co it nhat mot"). Nho vay de he so 1 chuong 8 khong
con o trong nao.

## Da kiem chung the nao

1. 23/23 ham chay sach 3 muc socau x 60 seed.
2. Kiem toan DOC LAP 3150 cau: doc lai so lieu TU CHINH DE BAI (va tu
   chinh nhan cua so do hinh cay) bang bieu thuc chinh quy roi tu tinh
   lai xac suat bang phan so huu ti - 0 cho sai.
3. So do hinh cay da dich thanh anh PNG qua dung hinh_ve_service, xem
   lai anh bang mat: du 4 nhanh, du nhan xac suat.
4. De he so 1 chuong 8 lop 11: 20/20 de du ma tran 6-1-2-3.
5. Quet 25 de x 9 chuong x 2 lop: chi con thieu o C1, C4, C7 lop 11 -
   la cac chuong CHUA viet ham.
6. 2252 bai test qua, 8 bo qua (truoc: 2167).

## Hien trang lop 11

    C1  0/39   C4  0/32 (hinh)   C7  0/45 (hinh)
    C2 22/22   C5 23/23          C8 23/23
    C3 16/16   C6 33/33          C9 25/25

Da xong 142/258 dang.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 3.21 - 2026-09-29

## Lop 11 chuong 1 (Ham so luong giac va PT luong giac): 42/42 dang

Viet moi data/python_bank/toan11/L11_C1.py.

Bai 1 (gia tri luong giac cua goc luong giac): khai niem goc luong giac,
doi do - radian, duong tron luong giac, dau cua sin/cos, bang gia tri dac
biet, he thuc Chasles, he thuc co ban, goc lien quan dac biet, may tinh
cam tay.
Bai 2 (cong thuc luong giac): cong thuc cong, cong thuc nhan doi, tich
thanh tong, tong thanh tich, bai toan guong nuoc (MC + SA + TL).
Bai 3 (ham so luong giac): ham chan - le - tuan hoan, tap xac dinh,
bang gia tri, NHAN DANG DO THI sin/cos/tan (co hinh), tap gia tri va chu
ki, bai toan dao dong dieu hoa (MC + SA + TL).
Bai 4 (PT luong giac co ban): bon cong thuc nghiem, giai PT voi gia tri
dac biet, so nghiem tren mot khoang, giai PT (tu luan), PT dang cos(mx),
bai toan thuc tien (MC + SA + TL).
Hai cau Dung/Sai cap chuong theo thang a) NB - b) TH - c) VD - d) VDC.

BANG GIA TRI LUONG GIAC DAC BIET DUOC DUNG TU DONG khi nap tep: chuong
trinh tu tinh sin/cos/tan cua moi boi cua pi/12 roi doi chieu voi bang
{0; 1/2; can2/2; can3/2; 1} - khong go tay nen khong the chep nham.

Ba do thi y = sin x, y = cos x, y = tan x ve bang TIKZ THUAN (co ca tiem
can dung cho tan), da dich thu ra anh qua hinh_ve_service.

So lieu chon de DAP SO DEP: moi goc deu la boi cua pi/6 hoac pi/4; cac
cau SA dung bo ba Pytago mau 5 hoac 25 nen ket quaviet duoc dung hai chu
so thap phan (khong phai lam tron).

## Bo sung 3 dang con thieu cua chuong 1

VD014 SA, VD021 SA, VD028 SA. De he so 1 chuong 1 khong con o trong nao.

## Sua mot lop loi CHUNG: vong lap vo han khi socau > so mau co dinh

Nhung ham dung danh sach mau CO DINH (vi du chi co 2 hoac 3 tinh huong)
ma lai doi "khong duoc trung" se quay vong mai mai neu goi voi socau lon
hon so mau. Da quet CA NGAN HANG bang dong ho bao gio va sua 7 ham:

  L11_C1_B1_TH008_SA_A_01, L11_C1_B3_NB016 (va cac ham cung kieu),
  L11_C5_B15_NB072_MC_A_01, L11_C6_B19_VD093_MC_A_01,
  L11_C6_B20_TH095_MC_A_01, L11_C6_B20_TH096_MC_A_01,
  L11_C9_B31_NB138_MC_A_01, L10_C7_B22_TH121_MC_A_01.

Cach sua: them ham _chon_chi_muc (va _chon_chi_muc7 cho lop 10) - chon
khong trung chung nao con du mau, het mau thi quay vong.

## Da kiem chung the nao

1. 42/42 ham chay sach 3 muc socau x 40 seed.
2. Quet CA NGAN HANG (lop 10 + lop 11) voi socau = 1, 8 va dong ho bao
   gio 10 giay moi lan goi - khong con ham nao treo.
3. Kiem toan DOC LAP 2700 cau: doc lai so lieu TU CHINH DE BAI bang bieu
   thuc chinh quy roi tu tinh lai bang phan so huu ti - 0 cho sai.
4. Ba do thi luong giac da dich thanh anh PNG qua dung hinh_ve_service,
   xem lai bang mat: dung dang, dung diem dac biet, tan co tiem can.
5. De he so 1 chuong 1 lop 11: 20/20 de du ma tran 6-1-2-3.
6. Quet 20 de x 9 chuong x 2 lop: chi con thieu o C4 va C7 lop 11 - hai
   chuong HINH HOC KHONG GIAN chua viet ham.
7. 2395 bai test qua, 8 bo qua (truoc: 2252).

## Hien trang lop 11

    C1 42/42   C4  0/32 (hinh)   C7  0/45 (hinh)
    C2 22/22   C5 23/23          C8 23/23
    C3 16/16   C6 33/33          C9 25/25

Da xong 184/261 dang.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 3.22 - 2026-09-29

## Lop 11 chuong 4 (Quan he song song trong khong gian): 43/43 dang

Viet moi data/python_bank/toan11/L11_C4.py.

Bai 10 (duong thang va mat phang): quan he lien thuoc, hinh chop - tu
dien, ba cach xac dinh mat phang, giao tuyen, giao diem, thiet dien,
dem mat phang qua ba trong n diem (MC + SA + TL).
Bai 11 (hai duong thang song song): vi tri tuong doi, tinh chat bac
cau, duong trung binh trong tu dien (MC + SA + TL).
Bai 12 (duong thang song song mat phang): dinh nghia, dieu kien du,
tinh chat giao tuyen, do dai giao tuyen (MC + SA + TL).
Bai 13 (hai mat phang song song): dinh nghia, dieu kien du, tinh chat,
DINH LI THALES trong khong gian, lang tru va hinh hop, thiet dien song
song day (MC + SA + TL).
Bai 14 (phep chieu song song): tinh chat bao toan, anh cua diem - doan
thang - tam giac, hinh bieu dien, ti so do dai (MC + SA + TL).
Hai cau Dung/Sai cap chuong theo thang a) NB - b) TH - c) VD - d) VDC.

BA HINH KHONG GIAN VE BANG TIKZ THUAN, dung chung cho ca chuong:
  _hinh_chop_tu_giac()  - hinh chop S.ABCD day hinh binh hanh
  _hinh_tu_dien()       - tu dien ABCD
  _hinh_hop()           - hinh hop ABCD.A'B'C'D'
Quy uoc: canh nhin thay net lien, canh khuat net dut (AD, DC, SD o hinh
chop; cac canh qua C o tu dien; cac canh qua D o hinh hop). Da dich thu
ca ba ra anh PNG va xem lai bang mat.

So lieu chon de DAP SO DEP: moi cau SA deu la do dai duong trung binh
(nua canh) hoac ti so Thales voi mau nho, nen ket qua luon viet duoc
dung hai chu so thap phan.

## Bo sung 11 dang con thieu cua chuong 4

VD052 SA; VD054 SA + TL; VD057 SA + TL; VD061 SA + TL; VD067 SA + TL;
VD071 SA + TL. Nho vay de he so 1 chuong 4 khong con o trong nao.

## Da kiem chung the nao

1. 43/43 ham chay sach 3 muc socau x 40 seed.
2. Kiem toan DOC LAP 2700 cau: doc lai so lieu TU CHINH DE BAI bang bieu
   thuc chinh quy roi tu tinh lai bang phan so huu ti - 0 cho sai.
3. Ba hinh khong gian da dich thanh anh PNG, xem lai bang mat: dung net
   lien - net dut, du nhan dinh.
4. De he so 1 chuong 4 lop 11: 20/20 de du ma tran 6-1-2-3.
5. Quet 20 de x 9 chuong x 2 lop: CHI CON THIEU O CHUONG 7 LOP 11.
6. 2546 bai test qua, 8 bo qua (truoc: 2395).

## Hien trang lop 11

    C1 42/42   C4 43/43          C7  0/45 (hinh)
    C2 22/22   C5 23/23          C8 23/23
    C3 16/16   C6 33/33          C9 25/25

Da xong 227/272 dang. Chi con chuong 7.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 3.23 - 2026-09-29

## Lop 11 chuong 7 (Quan he vuong goc trong khong gian): 57/57 dang

Viet moi data/python_bank/toan11/L11_C7.py. DAY LA CHUONG CUOI CUNG CUA
LOP 11 - tu ban nay LOP 10 VA LOP 11 DEU DAY DU.

Bai 22 (hai duong thang vuong goc): goc giua hai duong thang, hai duong
thang vuong goc, goc trong hinh lap phuong (MC + SA + TL).
Bai 23 (duong thang vuong goc mat phang): dinh nghia, dieu kien du,
DINH LI BA DUONG VUONG GOC, lien he song song - vuong goc (MC + SA + TL).
Bai 24 (phep chieu vuong goc): hinh chieu cua diem - duong thang, goc
giua duong thang va mat phang.
Bai 25 (hai mat phang vuong goc): dieu kien du, tinh chat, lang tru dung
- lang tru deu - hinh hop, GOC NHI DIEN va goc phang nhi dien
(MC + SA + TL).
Bai 26 (khoang cach): tu diem den duong thang, giua hai duong song song,
duong vuong goc chung, tu diem den mat phang, giua hai duong cheo nhau
(MC + SA + TL).
Bai 27 (the tich): cong thuc khoi chop - lang tru - hinh hop, hinh chop
cut deu va the tich khoi chop cut deu (MC + SA + TL).
Hai cau Dung/Sai cap chuong theo thang a) NB - b) TH - c) VD - d) VDC.

BA HINH KHONG GIAN VE BANG TIKZ THUAN dung chung ca chuong:
  _hinh_chop_vuong()  - hinh chop S.ABCD co SA vuong goc day (co ki hieu
                        goc vuong tai A)
  _hinh_lap_phuong()  - hinh lap phuong / hinh hop chu nhat
  _hinh_chop_deu()    - hinh chop tam giac deu co duong cao SO

So lieu chon de DAP SO DEP: moi goc deu roi vao 0, 30, 45, 60 hoac 90 do;
moi khoang cach dung bo ba Pytago va con LOC THEM dieu kien
(SA.AB/SB).100 nguyen nen ket qua la so thap phan huu han; moi the tich
deu nguyen hoac thap phan huu han. Da kiem chung dang thuc
V_lon - V_nho = V_chop_cut cho moi bo so.

## Bo sung 12 dang con thieu cua chuong 7

VD103 SA + TL, VD108 SA + TL, VD119 SA + TL, VD123 SA + TL,
VD124 SA + TL, VD129 SA + TL.

## Da kiem chung the nao

1. 57/57 ham chay sach 3 muc socau x 30 seed.
2. Kiem toan DOC LAP 2160 cau: doc lai so lieu TU CHINH DE BAI bang bieu
   thuc chinh quy roi tu tinh lai (Pytago, he thuc luong, the tich chop
   cut) - 0 cho sai.
3. Ba hinh khong gian da dich thanh anh PNG, xem lai bang mat.
4. De he so 1 chuong 7 lop 11: 20/20 de du ma tran 6-1-2-3.
5. QUET TOAN BO: 20 de x 9 chuong x 2 lop - KHONG CON CHO NAO THIEU.
6. QUET DE GIUA KY / CUOI KY: 10 de x 4 ki thi x 2 lop = 80 de, tat ca
   dung ma tran 12-2-4-3 va khong thieu cho nao.
7. 2747 bai test qua, 8 bo qua (truoc: 2546).

## Hien trang

    LOP 10: 9/9 chuong - DAY DU
    LOP 11: 9/9 chuong - DAY DU

    C1 42/42   C4 43/43   C7 57/57
    C2 22/22   C5 23/23   C8 23/23
    C3 16/16   C6 33/33   C9 25/25

Lop 11 da xong 284/284 dang.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 3.24 - 2026-09-29

## Sua dau phay thap phan (co Lan duyet)

Trong che do toan, dau phay la DAU NGAN CACH nen $0,7$ bi in ra thanh
"0, 7" - sai kieu viet so thap phan Viet Nam. Loi nay anh huong MOI so
thap phan cua ca ngan hang, ca lop 10 lan lop 11, ca PDF lan web.

Da sua o ba cho:

1. `data/config/latex_template.tex` - nap goi `icomma` (bo 'was' cua TeX
   Live), boc trong `\IfFileExists` nen may nao thieu goi van dich duoc
   de binh thuong.
2. `app/services/hinh_ve_service.py` - phan dau RUT GON (dung khi may
   thieu goi cua khung de, nhu may cua co) cung nap icomma, de hinh tren
   web giong het hinh trong PDF. Doi `PHIEN_BAN` tu "v1" sang "v2" nen
   moi anh cu trong `data/hinh_cache/` deu duoc dich lai.
3. `app/templates/chat/lam_bai.html` - MathJax khong co icomma nen boc
   dau phay thanh `{,}`: `(\d),(?=\d)` -> `$1{,}`. CHI doi cach hien thi,
   khong dong den chuoi dap an hoc sinh go nen cham diem khong doi.

Da xem lai bang mat: anh so do hinh cay truoc khi sua in ra "0, 7", sau
khi sua in ra "0,7".

## Cat 4 tep SGK cu cho ngan hang de CHUYEN DE HOC TAP

Theo y co Lan: phan phep bien hinh khong bi bo han ma nam trong CHUYEN
DE HOC TAP, nen giu lai lam nguon.

Da cat 4 tep nguyen ban vao `data/chuyen_de_hoc_tap/nguon_sgk_cu/` kem
README giai thich: H11.py (13 ham, phep bien hinh), D11.py (48 ham,
luong giac), D12.py (67 ham, to hop - xac suat), H12.py (4 ham, quan he
song song).

CHUA NOI VAO HE THONG - khong tep nao duoc import, khong dong Mapping
nao tro toi. 2748 test van qua binh thuong.

README co ghi ro 4 cap ham TRUNG TEN trong D12.py (ham sau ghi de ham
truoc) de sau nay viet lai khong bi mat cau.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

# Version 3.25 - 2026-09-29

## Bo sung 9 dang cho lop 10 chuong 8 (Dai so to hop)

Rut tu tep `D12.py` (SGK cu) co Lan gui. Nguyen tac: CHI lay dang nam
trong yeu cau can dat DA CO, dang nao trung voi dang san co thi bo qua.
Moi dang moi gan vao mot Curriculum ID DA TON TAI nen khong phai them
yeu cau can dat nao.

Bai 23 (quy tac dem):
  TH128_MC_B  Dem so tu nhien co n chu so (bat ki / chan / le)
  TH128_SA_B  Lap so tu nhien tu mot tap chu so (co / khong lap lai)
  VD130_MC_B  So ba chu so doi mot khac nhau va chia het cho 5
  VD130_SA_B  So doi xung dang abcba; hang chuc lon hon hang don vi

Bai 24 (hoan vi - chinh hop - to hop):
  TH134_MC_B  Dung tinh chat C(n,k) = C(n,n-k) de tim n roi tinh
  VD138_MC_B  So duong cheo cua da giac loi n canh
  VD138_SA_B  Dem tam giac tu tap diem co diem thang hang
  VD138_TL_B  Giai dau vong tron hai luot (to hop thuc tien)

Bai 25 (nhi thuc Newton):
  TH139_MC_B  So so hang va so hang dung giua cua (a+b)^4, (a+b)^5
              - VAN GIU RANG BUOC n = 4 hoac n = 5 cua SGK lop 10

Mapping L10_C8: 30 -> 39 dong. Moi dong moi co ghi_chu ghi ro lay tu
tep D12.py de co Lan duyet lai.

## Nhung dang DA BO QUA (va ly do)

- Trung voi dang san co: quy tac cong / nhan thuc tien, xep n cuon sach,
  chon but chi, phan cong truc nhat, xep be trai - be gai.
- Ngoai yeu cau can dat lop 10: giai phuong trinh chua C(n,k) va A(n,k);
  xep quanh BAN TRON; tim he so trong khai trien voi n = 20, 21, 2009
  (SGK lop 10 chi khai trien toi n = 5); tinh tong cac C(n,k) co dau.
- Thuoc chuong 9 (xac suat) chu khong phai chuong 8: rut bai tu lo kho,
  chon so nguyen to.

## Da kiem chung the nao

1. 9 ham moi chay sach 3 muc socau x 40 seed.
2. Kiem toan DOC LAP 2250 cau: doc lai so lieu TU CHINH DE BAI roi DEM
   TRUC TIEP bang vong lap (vi du duyet het cac bo ba chu so de dem so
   chia het cho 5) - 0 cho sai. Cau dem tam giac con doi chieu hai cach
   tinh khac nhau.
3. De he so 1 chuong 8 lop 10: 20/20 de du ma tran.
4. Quet lai 15 de x 9 chuong x 2 lop: khong con cho nao thieu.
5. 2779 bai test qua, 8 bo qua (truoc: 2748).

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

# Version 3.26 - 2026-09-29

## Trang chat ra TRANG TRON - da sua

Trieu chung: vao trang chu thi duoc, bam vao Chat AI thi ra mot trang
trang hoan toan. Nhat ky may chu KHONG he bao loi: `GET /chat 200 OK`.

Nguyen nhan: trong khoi cau hinh MathJax them hom 29/09 co dong

    vv: ['\\overrightarrow{#1}', 1]

Hai ky tu `{#` viet lien nhau chinh la DAU MO CHU THICH cua Jinja. Jinja
nuot sach tu cho do cho toi dau dong chu thich gan nhat (mai tan trong
thanh ben) - mat luon `</script>`, mat ca khoi `<style>`, mat `<body>`,
mat toan bo thanh ben. Trinh duyet nhan ve mot the `<script>` khong bao
gio dong nen nuot not phan con lai cua trang thanh ma JS -> khong ve
duoc gi ca. Tep `lam_bai.html` con nang hon: Jinja khong dich noi
(TemplateSyntaxError).

Cach sua: boc khoi cau hinh MathJax trong `{% raw %}...{% endraw %}` o ca
`chat/chat.html` va `chat/lam_bai.html`.

Chong tai phat: `tests/test_template_khong_bi_nuot.py` - dung Jinja dich
THAT moi template roi dem the mo/the dong, va kiem `<body>`, `</head>`
con nguyen sau khi dich. 26 bai.

## Cau tu luan khong con o dien dap an

`math_type.py` gan `\SA[4]{...}` vao sau moi y cua cau tu luan;
`ex_test.sty` dinh nghia `\SA = \shortans` nen cau tu luan moc ra o vuong
"KQ: [][][][]" - thu von chi danh cho cau TRA LOI NGAN. Hoc sinh lam tu
luan tren giay, khong dien vao o; hon nua dap an tu luan hay la chu
("Dung", "Sai", mot tap hop) ma o vuong thi chi vua may chu so.

KHONG sua `math_type.py` (quy tac cua co Lan). Chi them mot dong vao
`data/config/latex_template.tex`:

    \renewcommand{\SA}[2][]{}

- `\shortans` van nguyen ven -> PHAN III (tra loi ngan) van co o nhu cu.
- Chuoi `\SA[4]{...}` van con trong tep .tex nen web va bo cham bai
  (`answer_parser_service.py`) van doc duoc dap an.
- Dap an tu luan van hien day du trong phan `\loigiai`.

## Moi ID mapping chi ung voi MOT dang cau hoi

Co Lan soi de that va phat hien: sau ma de cua cung mot bai thi ma cau 3
ra BA kieu khac han nhau, lech han muc do.

Truy ra: `exam_assembler_service.py` cap cho MOI MA DE mot bo
`used_variants` rieng, nen hai ma de cua cung mot bai co the roi vao hai
ham Python khac nhau. Dieu do chi dung neu cac ham duoi cung mot ID deu
ra CUNG MOT DANG. Thuc te ID `L10_C1_B2_NB017_MC_B` co ba ham ba dang:

  _01  dem khang dinh sai tren tap SO            -> dung de
  _02  dem khang dinh sai nhung viet bang CHU z, w, v ma de KHONG he
       dinh nghia -> HOC SINH KHONG THE LAM DUOC, chi loi giai moi lo ra
       "Ta gan z = -9"
  _03  hoi quan he phan tu - tap con giua hai tap long nhau -> dang khac

Da xu ly:

1. Sua `L10_C1_B2_NB017_MC_B_02` theo nguyen tac co Lan chot - DE CHU
   THI CHU HET, DE SO THI SO HET: tap A cung la tap ki hieu chu, moi
   khang dinh doc thang tren A, khong con phep gan ngam nao.

2. Tach 11 ham lech dang ra ID rieng, giu het cau, khong bo cau nao:

   L10_C1_B1_NB001_MC_A_02 -> L10_C1_B1_NB001_MC_B_01
   L10_C1_B1_NB007_MC_A_02 -> L10_C1_B1_NB007_MC_C_01
   L10_C1_B1_NB007_MC_B_02 -> L10_C1_B1_NB007_MC_D_01
   L10_C1_B1_TH003_MC_A_02 -> L10_C1_B1_TH003_MC_B_01
   L10_C1_B1_TH003_TL_A_02 -> L10_C1_B1_TH003_TL_B_01
   L10_C1_B1_TH014_MC_A_02 -> L10_C1_B1_TH014_MC_B_01
   L10_C1_B1_VD014_MC_A_02 -> L10_C1_B1_VD014_MC_B_01
   L10_C1_B2_NB017_MC_A_02 -> L10_C1_B2_NB017_MC_D_01
   L10_C1_B2_NB017_MC_B_02 -> L10_C1_B2_NB017_MC_E_01
   L10_C1_B2_NB017_MC_B_03 -> L10_C1_B2_NB017_MC_F_01
   L10_C3_B5_TH030_MC_A_02 -> L10_C3_B5_TH030_MC_C_01

   Mapping L10_C1: +10 dong, L10_C3: +1 dong. Moi dong deu co ghi_chu
   "CLAUDE THEM 29/09/2026 - tach tu ID goc vi khac dang" de co Lan
   duyet lai mo ta dang va muc do.

3. Con dung 5 ID co hai ham, deu da soi tay va CUNG dang (chi khac ngu
   lieu): NB010_MC_A, NB015_MC_A (lop 10 C1), NB022_MC_A, TH024_MC_A
   (C2), TH032_MC_A (C3).

Chong tai phat: `tests/test_mot_id_mot_dang.py` giu danh sach trang 5 ID
ay. Them ham thu hai cho bat ki ID nao khac la bai test do ngay, buoc
nguoi sua phai can nhac: tach ID rieng hay giu chung.

## Hai loi trong bo cong cu trien khai

- `scripts/day.sh` bao "Thu vien THIEU HAN 33 goi" moi lan chay `day web`,
  ke ca fastapi va uvicorn - trong khi web van tra 200. Bao dong nham:
  `systemctl show -p ExecStart --value` in ra dang `path=/duong/dan/uvicorn`
  chu khong phai duong dan tran, nen `test -x` luon that bai va roi ve
  python3 HE THONG thay vi python trong venv. Da them `PY="${PY##*=}"`.
  Lenh pip ma no in ra truoc day la NGUY HIEM: cai len python he thong
  co the lam hong cong cu Ubuntu.
- Goi y sua thieu xelatex ghi `apt-get install -y poppler-utils` - sai,
  poppler khong cai xelatex. Nay tro sang `scripts/cai_xelatex_vps.sh`.

## Them scripts/cai_xelatex_vps.sh

Cai ban GON (khoang 2,5 GB, khong phai texlive-full 5,5 GB) du cho
`latex_template.tex` va `ex_test.sty`. Co hoi truoc khi cai va in cho
trong o dia. Chay tren VPS:

    bash /root/NganHangDe/scripts/cai_xelatex_vps.sh

Chua cai thi cau co hinh se hien trong tron tren web.

## Da kiem chung the nao

1. Dung lai loi trang trang bang Chromium khong nuoc doi:
   `document.body` rong hoan toan, kem loi "Invalid or unexpected token".
   Sau khi sua: trang hien day du, khong con loi JS.
2. 12 lan ra de giua ky 1 lop 10: chi con 1 ID ra khac bien the giua cac
   ma de, va hai bien the do cung mot dang.
3. Doi chieu mapping <-> ham 1:1 ca hai lop: khong thieu, khong thua.
4. 2811 bai test qua, 8 bo qua (truoc: 2779).

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

# Version 3.27 - 2026-09-29

## Them scripts/ma_moi.sh - tim ma moi giao vien dat tren VPS

Co Lan quen ma moi dang ky tai khoan giao vien. Ma nay CO Y khong nam
trong kho ma nguon, khong nam trong tai lieu, va cung khong nam trong
.env tren may ca nhan - no chi nam trong .env TREN VPS (bien
MA_MOI_GIAO_VIEN, doc o app/core/config.py, dung o app/routers/auth.py).
De trong thi /register/teacher chan het, khong ai dang ky duoc giao vien.

Nay co lenh xem nhanh, chay tren may ca nhan:

    mamoi          # hoac:  bash scripts/ma_moi.sh

Script mo MOT ket noi ssh, lan luot tim trong:
  1. Environment= cua unit systemd,
  2. cac tep EnvironmentFile= ma systemd dang doc,
  3. /root/NganHangDe/.env.
Chi DOC, khong sua gi. Khong thay thi in ra dung cho da tim de do tiep.

Dat loi tat mot lan tren may ca nhan:

    echo 'alias mamoi="bash /Users/mailan/Desktop/NganHangDe_Lan/web/NganHangDe/scripts/ma_moi.sh"' >> ~/.zshrc
    source ~/.zshrc

Da bo sung muc "Quen ma moi thi tim o dau" vao
docs/21_TAI_KHOAN_GIAO_VIEN.md.

Doi ma moi: sua dong MA_MOI_GIAO_VIEN trong .env tren VPS roi
systemctl restart nganhangde - khong can day ma nguon.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

# Version 3.28 - 2026-09-29

## day.sh: kiem tra web phai thu lai, khong ket luan ngay

Lan chay `day web` dau tien sau khi sua doan do python, ket qua:
"Web tra ve 502 -- co the dang loi". Kiem lai thi web hoan toan binh
thuong (trang chu 200, /chat chuyen huong ve /login dung nhu thiet ke).

Nguyen nhan: vua `systemctl restart` xong, uvicorn phai nap ca ngan hang
de moi nhan cong. Kiem dung mot phat la co luc bat trung dung khoang do
-> nginx tra 502 -> script bao do om trong khi khong co gi hong. Nay thu
toi 6 lan, moi lan cach nhau 5 giay, co ket qua tot la dung ngay.

## Xac nhan ban va day.sh 3.26 chay dung

Truoc: "Thu vien THIEU HAN 33 goi" (ke ca fastapi, uvicorn - bao dong
nham, vi do nham python he thong).
Nay:   "python cua dich vu: /root/NganHangDe/venv/bin/python"
       "Thu vien THIEU HAN 1 goi: num2words==0.5.14"

Mot goi ay la THAT. `data/python_bank/toan10/L10_C8.py` va `L10_C9.py`
`import num2words` ngay dau tep (viet so bang chu tieng Viet). Thieu no
thi hai chuong 8 va 9 cua lop 10 KHONG ra de duoc - `generator_service`
se bao khong nap duoc tep chuong. Cac chuong khac khong anh huong, va
web van chay binh thuong vi tep chuong chi duoc nap khi can den.

Cai tren VPS:

    ssh root@nganhangdechv.tech
    /root/NganHangDe/venv/bin/python -m pip install num2words==0.5.14
    systemctl restart nganhangde

Bon goi "lech ban" (cffi, charset-normalizer, numpy, uvicorn) chenh nhau
ban vá, DE YEN.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

# Version 3.29 - 2026-09-29

## Ve hinh guong nuoc bang TikZ (lop 11 chuong 1)

Co Lan: "can phai ve cai guong nuoc nay, chu ko se rat kho hinh dung".

Them ham `_hinh_guong_nuoc(a, b, goc=40)` trong
`data/python_bank/toan11/L11_C1.py`. Hinh ve dung ba thu hoc sinh can
nhin thay de DOC RA cong thuc:

  - truc guong cach mat nuoc `a` met  -> so hang tu do,
  - ban kinh guong `b` met            -> bien do,
  - goc alpha tinh tu DUONG NGANG qua truc -> `b sin(alpha)` la phan gau
    nho len so voi truc.

Nho vay `h = a + b sin(alpha)` doc thang duoc tren hinh, chu khong phai
hoc thuoc.

Chi tiet ve: mat nuoc co gach song, hai cot do o hai ben (khong cat
ngang mat guong cho khoi roi), vanh guong + 8 nan hoa + 8 gau, mui ten
chieu quay, gau duoc hoi to mau do, cung ghi goc alpha, cot do `a` ben
trai va cot do `h(t)` ben phai. Co chu tu dieu chinh theo `a` va `b` nen
hinh nao cung cao chung chung 4,5 cm.

Gan hinh vao DE (khong phai loi giai) cua ca 5 ham guong nuoc:
`L11_C1_B2_VD014_MC_A_01`, `_SA_A_01`, `_TL_A_01`,
`L11_C1_B4_VD028_MC_A_01`, `_TL_A_01`.

## Sua mot loi THAT phat hien luc ve hinh: "khoang cach" am

Bo so cho `a` thuoc {2,3,4,5}, `b` thuoc {2,4,6} nen rat hay gap
`b > a`. Khi do `h = a + b sin` CO THE AM - vi du `a=2, b=6, sin=-1`
cho `h = -4`. Ma de lai goi `h` la "KHOANG CACH tu gau den mat nuoc":
khong co khoang cach nao am ca, va ham tu luan con in ra "khoang cach
nho nhat la -4 met".

Cai sai nam o CHU chu khong o so: guong nuoc that thi banh guong PHAI
ngap mot phan xuong nuoc moi muc duoc nuoc, nen `b > a` moi dung thuc
te (SGK KNTT lay ban kinh 2,5 m, truc cach mat nuoc 2 m). Ve hinh ra la
thay ngay.

Nay ca 5 ham doi sang:

    "Mot chiec guong nuoc quay deu, truc cua guong cach mat nuoc <a>
     met, ban kinh guong bang <b> met (xem hinh). DO CAO cua mot chiec
     gau so voi mat nuoc (tinh bang met, quy uoc am khi gau o duoi mat
     nuoc) tai thoi diem t phut duoc cho boi h(t) = ..."

De cung neu ro `a` va `b` - vua dung voi hinh, vua cho hoc sinh hieu
hai so trong cong thuc tu dau ma ra. Rieng cau tu luan, khi `a - b < 0`
loi giai noi them: "So am o day co nghia la gau chim xuong duoi mat
nuoc, sau nhat la <b-a> met."

## Da kiem chung the nao

1. Dich that bang xelatex cho ca truong hop `b <= a` (guong nam han
   tren nuoc) va `b > a` (guong ngap mot phan) - ra hinh dung.
2. 5 ham x 40 seed x 2 cau: 400/400 cau deu trich duoc hinh TikZ qua
   `answer_parser_service.trich_dap_an` -> web se hien duoc hinh.
3. 2815 bai test qua, 8 bo qua (truoc: 2813).

LUU Y: hinh chi hien tren web sau khi VPS co xelatex
(`bash scripts/cai_xelatex_vps.sh`).

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

# Version 3.30 - 2026-09-29

## Trang chu: tach nut "Dang ky" ra khoi nut "Dang nhap"

Co Lan: "nhieu nguoi vao khong biet nut dang ky o dau".

Truoc day goc phai thanh tieu de chi co MOT nut "Dang nhap". Nguoi chua
co tai khoan khong thay loi vao nao: phai doan ra la bam "Dang nhap",
roi tim dong chu nho "Chua co tai khoan? Dang ky ngay" o cuoi trang
dang nhap moi vao duoc. Trang /register (chon Hoc sinh / Giao vien) da
co san nhung khong co duong nao dan toi tu trang chu.

Nay thanh tieu de co hai nut ro rang khi CHUA dang nhap:

    [ Dang ky ]  ->  /register     (nut vien, mau chu xanh)
    [ Dang nhap ] ->  /login       (nut nen xanh nhu cu)

Dang nhap roi thi van chi mot nut "Vao Chat" nhu truoc, khong moi dang
ky nua. Khoang cach giua cac nut thu gon tu gap-4 xuong gap-2/gap-3 cho
vua man hinh dien thoai.

Chong tai phat: `tests/test_trang_chu_nut_dang_ky.py` - soi nut
/register con do, dung truoc nut /login, va khong hien khi da dang nhap.

## Ca nut to giua trang cung doi

Nut xanh to giua trang - thu bat mat nhat, nguoi moi nhin vao do truoc -
truoc day ghi "Dang nhap ngay", dan nham nguoi chua co tai khoan. Nay:

    [ Dang ky ngay ] -> /register   (nen xanh, noi bat nhat)
    [ Dang nhap ]    -> /login      (nut vien)
    [ Gioi thieu chi tiet ]         (giu nguyen)

Man hinh hep thi ba nut xep doc (flex-col sm:flex-row co san).

Co Lan xem xong, chot lam hai tang ro rang:

  - GOC PHAI tren cung: hai nut "Dang ky" va "Dang nhap" deu NEN XANH,
    cung co chu, cung padding.
  - HANG GIUA TRANG: ca ba nut "Dang ky ngay", "Dang nhap",
    "Gioi thieu chi tiet" di CUNG MOT KIEU - nen nhat, chu xanh, vien
    mo ("2 nut duoi cung hang voi nut gioi thieu chi tiet thi kieu nhu
    gioi thieu chi tiet di"). Mot hang ba nut cung kieu nhin gon, khong
    con canh mot nut xanh dam ben canh hai nut nhat.

Khi DA dang nhap thi hang giua trang van la nut "Vao Chat" nen xanh -
luc do no la viec duy nhat can lam nen de noi bat.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

# Version 3.31 - 2026-09-29

## Trang dang ky GIAO VIEN co nut "Dang ky bang Google"

Co Lan: "toi can trang dang ky cua giao vien cung co nut dang ky bang
gmail nhu ben hoc sinh".

Truoc day co y KHONG lam, ly do ghi ngay trong auth.py: luong Google
khong mang theo duoc ma moi. Nhung khong lam thi giao vien phai tu doan
ra duong vong (dang nhap Google -> /chon-vai-tro -> chon Giao vien ->
/toi-la-giao-vien), ma khong ai doan ra ca.

Nay lam, van giu nguyen cho chan: ma moi TUYET DOI khong lot ra trinh
duyet, chi may chu duoc kiem.

Luong moi:

1. Bam nut -> trang ghi vao sessionStorage MOT DUONG DAN
   `nhd_sau_dang_nhap = "/toi-la-giao-vien"`. Chi duong dan, khong bao
   gio la ma moi.
2. Dang nhap Google xong -> `auth/callback.html` doc duong dan do. No
   chi nhan duong dan trong DANH SACH CHO PHEP (/toi-la-giao-vien,
   /chon-vai-tro, /chat) - de khong ai sua sessionStorage thanh trang
   ngoai roi lua nguoi khac bam vao.
3. Sang /toi-la-giao-vien, nhap ma moi MOT lan, may chu kiem, dung thi
   nang vai_tro = 'giao_vien'.

Trinh duyet chan sessionStorage thi van dang ky duoc: vao /chat se bi
hoi chon vai tro roi cung ra dung cho do.

Sua kem:
- `register_teacher_page` truoc day KHONG truyen supabase_url /
  supabase_anon_key xuong trang. Nhanh bao loi cua `POST /register/
  teacher` cung khong truyen. Thieu hai khoa nay thi nut Google chet
  lang, bam khong an. Da them vao ca hai cho.
- Khoi chu thich trong auth.py noi "Khong co nut Dang ky bang Google"
  da lac hau - viet lai cho dung.
- docs/21_TAI_KHOAN_GIAO_VIEN.md them muc "Dang ky giao vien bang
  Google".

Chong tai phat: `tests/test_dang_ky_gv_bang_google.py` - soi nut con do,
trang duoc cap khoa Supabase, callback loc duong dan, va KHONG cho nao
ghi ma moi vao bo nho trinh duyet.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

# Version 3.32 - 2026-09-29

## LOP 12 - CHUONG 2 (Vecto va he truc toa do trong khong gian): 11/11 dang

Bat dau ngan hang de LOP 12. Co Lan chot lam CHUONG NHO TRUOC:
C2 (10 dong) -> C6 (12) -> C3 (14) -> C4 (21) -> C1 (22) -> C5 (34).
Va lam DAY DU tung tang mot: PPCT -> curriculum -> mapping -> ham.

### Tang PPCT va curriculum: da khop san

PPCT lop 12 co 19 bai / 6 chuong; curriculum lop 12 danh so theo dung
PPCT tu Version 2.79 (xem docs/25_LECH_PPCT_CURRICULUM.md). Chay
tests/test_ppct_curriculum.py va test_mapping_curriculum.py: 131 bai
qua, khong co cho nao lech. Chuong 2 ung voi ba bai:

    B6 Vecto trong khong gian
    B7 He truc toa do trong khong gian
    B8 Bieu thuc toa do cua cac phep toan vecto

### Tang mapping: bit mot lo ma tran

Chuong 2 co 10 dong nhung O TRA LOI NGAN MUC VD BO TRONG, nen ra de he
so 1 chuong nay LUON hut cau. Da them:

    L12_C2_B8_VD017_SA_A  Do lon hop luc trong bai toan thuc tien

kem ghi_chu de co Lan duyet lai. Mapping: 10 -> 11 dong.

### Tang ham Python: 11/11

    B6_NB013_MC_A   Quy tac hinh hop (co HINH VE)
    B7_NB014_MC_A   Toa do vecto tu a1.i + a2.j + a3.k (co HINH VE)
    B7_TH015_MC_A   Do dai doan thang khi biet toa do hai dau mut
    B7_TH015_SA_A   Do dai doan thang - tra loi ngan
    B8_TH016_MC_A   Toa do cua m.a + n.b
    B8_TH016_SA_A   Mot thanh phan toa do sau phep toan
    B8_VD017_MC_A   Do lon hop luc ba day cap keo (thuc tien)
    B8_VD017_SA_A   Do lon hop luc - tra loi ngan  (MOI)
    B8_VD017_TL_A   Tu luan 3 y: hop luc -> do lon -> luc can bang
    TF_A            Dung/Sai: toa do vecto, do dai, tich vo huong,
                    quy tac hinh binh hanh trong khong gian
    TF_B            Dung/Sai: cong, nhan voi mot so, tich vo huong,
                    do dai cua 2a - b

### Bao dam DAP SO DEP

Tra loi ngan cham bang SO KHOP CHUOI nen dap so phai viet duoc chinh
xac. Moi cau hoi do dai deu lay HIEU toa do tu BO_PYTAGO3 - 15 bo ba
(a,b,c) co a^2+b^2+c^2 la so chinh phuong - nen can ra so NGUYEN,
khong phai lam tron, khong co can thuc xau. Bai hop luc dung NGUOC:
chon truoc vector tong roi moi chia ra ba luc thanh phan.

### Hinh ve

Hai ham ve bang TikZ thuan:
  _hinh_hop()   hinh hop ABCD.A'B'C'D', ba canh qua dinh D ve net dut
                (dinh khuat) - dung cach nhin hinh khong gian cua SGK
  _hinh_oxyz()  he truc Oxyz
Ca hai da dich that bang xelatex, ra anh dung.

### Da kiem chung the nao

1. 11 ham x 3 muc socau x 12 seed: chay sach, khong treo, dung loai cau.
2. KIEM TOAN DOC LAP 1740 cau: doc lai so lieu TU CHINH DE BAI bang
   bieu thuc chinh quy roi tinh lai tu dau bang Python thuan, doi chieu
   voi dap an da danh dau. Phan Dung/Sai soi ca 1760 y - kiem CA y dung
   LAN y sai (y sai phai that su sai). 0 cho sai.
3. 20 de he so 1 chuong 2: du 12 cau, KHONG CON CHO NAO THIEU, sinh cau
   that khong loi.
4. 2868 bai test qua, 8 bo qua (truoc: 2820).

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

# Version 3.33 - 2026-09-29

## Trang chat chay duoc tren dien thoai

chat.html truoc day KHONG co mot quy tac @media nao: thanh ben rong co
dinh 280px chiem gan het man hinh dien thoai (~390px), khung chat con
~110px, chu bi bop thanh tung chu mot, o nhap lieu bi day ra ngoai. Ham
toggleSidebar() co san nhung khong co nut nao goi toi. Nay man hinh hep
hon 768px: thanh ben thanh ngan keo ra (mac dinh an), nut ba gach o dau
trang, man che mo phia sau; thu gon khoang dem; 100dvh thay 100vh de
iPhone khong lam mat o nhap lieu. Da gia lap 390px soi 12 trang: khong
trang nao tran ngang. tests/test_chat_dien_thoai.py.

Phat hien kem (CHUA SUA - cho co Lan quyet): teacher/thong_ke.html tu
luc tao chi la tep 268 byte, khong co giao dien.

## Web: cau Dung/Sai co hinh khong con bi mat hinh

Hinh cua cau Dung/Sai nam SAU \choiceTFt (kieu xep cua TF_baitoan_du),
ma answer_parser_service cat de bai ngay tai \choiceTFt -> 9 cau Dung/Sai
co hinh trong ca ngan hang deu mat hinh tren trang lam bai. Nay tim hinh
trong ca phan cau hoi (truoc \loigiai). tests/test_hinh_cau_dung_sai_len_web.py.

## LOP 12 - CHUONG 6 (Xac suat co dieu kien): 13/13 dang

PPCT: B18 Xac suat co dieu kien; B19 Cong thuc xac suat toan phan va
cong thuc Bayes. Curriculum khop san.

Mapping: 12 -> 13 dong. O tra loi ngan muc VD chi co mot dong nen de he
so 1 van hut cau; them L12_C6_B19_VD058_SA_A (doc so do hinh cay) kem
ghi_chu de co Lan duyet.

### Bai toan luon dung tu SO DEM, khong tu so thap phan

Tra loi ngan cham bang so khop chuoi va o tra loi chi 4 ky tu. Tha so
thap phan tuy y vao so do cay thi Bayes hay ra so vo han tuan hoan.
  - Bang 2x2: dung sao cho CA BON tong le va tong chung deu la UOC CUA
    1000 -> moi xac suat doc tu bang toi da 3 chu so thap phan.
  - Bai hai nguon: dung NGUOC tu tong so san pham dac biet, roi KIEM
    tung xac suat se xuat hien (tren cay, trong de, trong loi giai).
  - Cau tra loi ngan: dai luong duoc hoi toi da 2 chu so thap phan.
    Soi 1800 dap so: tat ca dai 3-4 ky tu, vua o.
  - _ps() chia bang so hoc so nguyen, KHONG qua float; can qua 3 chu so
    thi vang loi ngay luc sinh cau.

### Hinh ve (TikZ, co ca tren web)

  _hinh_bang2x2  bang so lieu 2x2 - ve bang TikZ vi MathJax tren web
                 KHONG dung duoc tabular
  _hinh_cay      so do hinh cay hai tang, ghi xac suat tren nhanh
Loi gap khi ve thu: bo ten tieng Viet trong $...$ lam mat dau ("Phan
xuong" thanh "Phn xng") - da sua, nhan de ngoai che do toan.

### Kiem toan doc lap bat duoc 4 loi THAT (da sua)

1. Mau so 128: 15/128 = 0,1171875 bi in thanh 0,117188 - LAM TRON NGAM.
   Da bo 16, 32, 64, 80, 128... khoi MAU_DEP, _ps() chia chinh xac.
2. Hai nguon trung ti le (16/160 va 34/340): A va B doc lap, bai Bayes
   tam thuong. Nay bat buoc hai ti le khac nhau.
3. Menh de SAI co y "P(B) = ti le loi" o cau Dung/Sai hoa DUNG khi
   P(B) tinh co bang P(A|B) - 3 cau. Nay loai bo so lieu do.
4. Menh de sai co y "P(B|A) = P(A|B)" hoa dung khi b = c (bang) hoac
   T = n1 (hai nguon). Nay loai bo so lieu do.

Sau khi sua: soi 10750 dap an + 4000 y Dung/Sai (250 seed) - doc so lieu
TU CHINH DE BAI va TU HINH VE (so trong bang, so tren nhanh cay), tinh lai
bang Fraction. 0 cho sai.

20 de he so 1 chuong 6: du 12 cau, khong con cho nao thieu.
2925 bai test qua, 8 bo qua (truoc: 2868).

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

# Version 3.34 - 2026-09-29

## Bo loc chung lam dep bieu thuc (co Lan chon "Mot bo loc chung")

Truoc day de tu sinh con in "1x", "2x + -3", "5 - -3", "2\cdot -3",
"x^2 + 0x + 1". Quet ca ngan hang (moi ham x 20 seed): 56 ham dinh.

Moi: app/services/lam_dep_bieu_thuc.py - ham lam_dep(latex), goi trong
generator_service NGAY SAU moi lan goi ham sinh cau (ca 2 cho).
  - Chi sua TRONG $...$, khong dung vao tikzpicture, khong dung chu
    ngoai cong thuc.
  - 1x -> x ; -1x -> -x ; + -3 -> - 3 ; - -3 -> + 3 ;
    \cdot -3 -> \cdot \left(-3\right) ; bo hang "+ 0x" o giua.
  - GIU NGUYEN: hon so 1\dfrac{1}{2}, "1\cdot x" (co y viet), 21x, 0{,}1x,
    x_1x_2, va moi so am dang lam CO SO luy thua (khong doan thay nguon).
  - Khong viet lai math_type; dap an van la dap an python (bo loc chi
    doi cach VIET, khong doi gia tri).

DefChung.py them ham tien ich cho ham moi: bt_hang, bt, ngoac, cong,
tru, thay_so, luy_thua (luy_thua(-3, 8) -> \left(-3\right)^{8}).

### Sau bo loc con 7 ham - deu la loi SAI TOAN o nguon (da sua)

Co so am thieu ngoac: "-3^{8}" nghia la -(3^8) = -6561, KHONG phai
(-3)^8 = 6561. Loi giai in "1\cdot -2^{\,8} = 256" la sai.
  - L11_C2_B7_NB036_TL_A_01, B7_TH037_MC_A_01, B7_TH038_MC_A_01,
    B7_TH038_SA_A_01, L11_C2_TF_B_01 (cap so nhan, cong boi am)
  - L11_C9_B32_TH144_SA_A_01 (dao ham ham hop; bo luon "^{1}")
  - L10_C6_TF_A_01: "\Delta = -10^2 - ..." -> "\left(-10\right)^2"
L11_C9_B31_NB137_MC_A_01 ("+ 1 t") do bo loc xu ly.
Ham y = -2^{x} o L11_C6 la phuong an nhieu CO Y (ham -(2^x)) - giu nguyen.

Quet lai 20 seed: 0 ham. tests/test_lam_dep_bieu_thuc.py (quy tac +
quet ca ngan hang, gom ca mau "co so am thieu ngoac").
2949 bai test qua, 8 bo qua.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

# Version 3.35 - 2026-09-29

## Thong diep tren web: AI KHONG ra de

Co Lan chot: de sinh bang Python tu ngan hang de; AI chi la nguoi dan
duong. De do AI tu nghi rat de vuot khung chuong trinh va ngo nhan sai
kien thuc, nen phai noi ro cho nguoi dung.

  - Trang chu: nhan dau trang "Tri Tue Nhan Tao Dong Hanh" -> "De chuan
    chuong trinh · AI dan duong"; doan "Ngan Hang De AI la gi?" viet lai
    (de, dap an, loi giai sinh tu ngan hang de Python theo PPCT va yeu
    cau can dat; AI chon dung de, giai thich, ho tro cham tu luan theo
    dap an co san); them o "Vi sao AI khong ra de?"; the "AI - Sinh de &
    cham bai tu dong" tach thanh "Python - Sinh de & dap an" va "AI - Dan
    duong & giai thich"; buoc "AI cham bai" -> "Cham bai". Bo cau "phan
    tich nang luc ngay trong khung chat" (chuc nang chua co).
  - Dang nhap / Dang ky: bo "Toan hoc thong minh hon voi AI", "toi uu hoa
    boi tri tue nhan tao", "Nang tam tri tue voi AI", "cham bai AI".
  - Chat: dong chao "AI tao de" -> "AI se lay de phu hop tu ngan hang de";
    ca 4 loi chao mo dau them dong "Minh KHONG tu nghi ra de...".
Tro giang AI (gia_su_service) tu truoc da chi DIEN DAT LAI loi giai co
san - khong doi.

tests/test_thong_diep_ai_khong_ra_de.py: khong trang nao duoc noi "AI
sinh de / AI tao de". 2953 bai test qua, 8 bo qua.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

# Version 3.36 - 2026-09-29

## L10_C1_B2_NB017_MC_A_01: cau hoi vo nghia (co Lan bao)

Ham co 4 cach hoi; 2 cach "Tim phuong an sai trong cac khang dinh sau" va
"Trong cac phuong an sau, phuong an nao khong dung?" lai dua ra cac TAP
HOP tran ({2}, {-10, 5}, rong, {-11}) - tap hop khong phai khang dinh nen
cau khong co nghia. Nay ca 3 cach hoi deu cung mot y "phuong an nao
KHONG la tap con cua A" (dung dang cua ID, dung dap an cu).

Dau ngan cach phan tu: tap A in "; " nhung phuong an in ", " -> thong
nhat "; " (dau phay la dau thap phan). Sua o NB017_MC_A_01 (tap 2 phan
tu, xep tang dan), NB017_MC_D_01, TH018_MC_B_01 (loi giai). Quet ca ngan
hang: khong con ham nao in tap liet ke bang dau phay.
tests/test_tap_hop_dau_cham_phay.py. 2956 bai test qua, 8 bo qua.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

# Version 3.37 - 2026-09-29

## L10_C5_B14_NB085_MC_A_01: phuong an nhieu lech cau dan (co Lan bao)

Cau dan hoi ve UNG DUNG thong ke trong mon hoc khac va thuc tien, nhung
4 phuong an nhieu la cau LI THUYET thuan ("Phuong sai co the nhan gia tri
am"...). Chi dap an dung noi ve ung dung -> loai tru la ra.

Nay 5 phuong an nhieu deu la tinh huong ung dung (san xuat, Sinh hoc,
Dia li, ban sung, thu nhap khu pho) nhung dung SAI so dac trung hoac hieu
sai y nghia. Moi cau rut ngau nhien 3 nhieu; loi giai giai thich dung 3
phuong an nhieu co mat trong cau. Cau dan viet gon lai: "Khang dinh nao
sau day ve ung dung cua thong ke trong thuc tien va trong cac mon hoc
khac la dung?". Dap an dung (3 cau DUNG) giu nguyen.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

# Version 3.38 - 2026-09-29

## Cong cu chay nhap mot ham: scripts/nhap.py

    python3 scripts/nhap.py L10_C1_B2_NB017_SA_C_01            (5 cau)
    python3 scripts/nhap.py L10_C1_B2_NB017_SA_C_01 -n 10 --seed 7
    python3 scripts/nhap.py L10_C1_B2_NB017_SA_C               (moi bien the)

Ghi nhap/<TEN>_dethi.tex|pdf va nhap/<TEN>_loigiai.tex|pdf. Sinh cau y
nhu tren web (cung cach goi ham, bo loc lam_dep, khung latex_template.tex,
ex_test.sty, pdflatex 2 lan). Chi doc, khong sua ngan hang. nhap/ nam
trong .gitignore.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

# Version 3.39 - 2026-09-29

## L10_C1_B2_NB017_SA_C_01 -> L10_C1_B2_VD021_SA_B_01 (co Lan chot)

"Tim so nguyen m de khoang (a;m] chua dung k so nguyen duong/am/..." phai
liet ke theo kieu ngoac, loc theo loai roi suy nguoc ra tham so -> KHONG
phai NB. Chuyen sang L10_C1_B2_VD021 (khoang, doan, nua khoang tren truc
so): doi ten ham, dong mapping doi id + content (ghi_chu de co Lan duyet).
Tra loi ngan trong de chi lay VD/VDC (exam_rules) nen dong NB cu thuc ra
chua bao gio duoc rut vao de.

Loi giai cu viet "(-23;-19] = {-22; -21; -20; -19}" - SAI (nua khoang la
tap so thuc). Nay: liet ke cac so cung loai ke tu dau mut trai, tap chua
dung k so khi chua so thu k ma khong chua so thu k+1 -> bat dang thuc cho
m -> m nguyen duy nhat. De bai them "(voi m > a)". Dap so khong doi.
500 seed khong loi. 2957 bai test qua, 8 bo qua.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

# Version 3.40 - 2026-09-29

## So tay docs/26_CHAY_NHAP_VA_SUA_CAU.md (co Lan de nghi)

Huong dan tung buoc de sau nay tu lam: tim ham tu mot cau tren web (grep
cum chu), doc ten ham, chay nhap scripts/nhap.py ra .tex/.pdf, bang loi
LaTeX hay gap, danh sach soi cau, sua noi dung, doi ID khi sai muc do
(vi du that NB017_SA_C -> VD021_SA_B), kiem tra va day len web; loi tat
"nhap" tuy chon. Them vao docs/README.md.

tests/test_mapping_co_ham.py: moi dong mapping phai co ham <id>_01... -
bat loi doi ID ma quen doi ten ham. 2959 bai test qua, 8 bo qua.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

# Version 3.41 - 2026-09-29

## Nhan cac y: tu luan a), b); trac nghiem liet ke 1., 2. - bo gach dau dong

Co Lan: "gach dau hang cac y van khong dat. Cac y thi tung y la 1., 2.,
... con tu luan thi cac cau la a), b)".

Ba cho gay loi:
1. answer_parser_service.trich_de_bai xoa \begin{listEX} va doi MOI \item
   thanh "- " -> web: y tu luan hien "- Tim toa do...", cau trac nghiem
   (enumerate) hien "1. - P(3). - P(1/5)..." dinh mot muc. Nay GIU
   NGUYEN moi truong danh sach (van xoa \SA de khong lo dap an).
2. lam_bai.html xuLyDanhSach: listEX -> <ol class="ds-chu"> nhan a) b)
   dam; enumerate -> <ol class="ds-so"> nhan 1. 2. dam; itemize -> cham
   tron. Ap dung ca de bai lan loi giai.
3. PDF: ex_test.sty hieu \begin{listEX}[1] la "danh so 1, 2" (so khac la
   so cot, nhan a)) - ma math_type viet [dong] voi dong=1 -> tu luan 1 cot
   bi danh 1, 2. Dinh nghia lai listEX trong latex_template.tex: doi so =
   so cot, nhan luon a), b) in dam. Khong sua math_type, khong sua
   ex_test.sty. Chi math_type dung listEX nen khong dung cau khac.
   Da bien dich thu va xem PDF: "a) Tim toa do...", "b) Hoi moi ngay...",
   loi giai cung a), b).

L10_C1_B1_VD014_MC_B_01: loi giai cu "- P(3) la Sai. - P(1/2) la Dung..."
dinh mot mach, khong co ly do. Nay \begin{enumerate} danh so 1-4, moi y
mot dong kem phep thu (vd "P(3): 3 >= 3^2 = 9 la menh de sai"; y "moi x"
chi ra phan vi du nho nhat). 300 seed khong loi.

tests/test_nhan_cac_y.py. 2963 bai test qua, 8 bo qua.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

# Version 3.42 - 2026-09-29

## Bien the _02, _03 - dot 1 (4 ID ra day nhat o de giua/cuoi ky lop 10)

Co Lan: moi Generator ID can nhieu bien the de khong lap; bien the phai
CUNG dang theo mapping, KHAC loi dan / kieu cau; "don vi kien thuc nao ra
duoc nhieu bien the thi lam nhieu, it thi lam it" - khong ep so luong.

Xep hang do lap (mo phong 60 de moi ki thi + 40 de moi chuong he so 1):
84 ID co mat trong >= 50% so de, 27 ID co mat trong 100% so de.

Dot 1 (moi ID them _02, _03):
  L10_C2_B4_NB026_MC_A  _01 he nao LA; _02 he nao KHONG PHAI (nhieu co ca
                        he khuyet an); _03 ghep bpt khuyet an voi bpt nao
                        (nhieu: 1/x, can y, x^2, xy, z)
  L10_C4_B10_NB049_MC_A _01 xi+yj -> toa do; _02 toa do -> xi+yj; _03 vecto
                        thieu mot thanh phan (3j, -2i) hoac viet dao hang tu
  L10_C4_B11_NB057_MC_A _01 tam giac deu; _02 hinh vuong (0/45/90/135/180
                        do, goc tinh tu toa do); _03 cung/nguoc huong (a = kb,
                        trung diem)
  L10_C5_B14_NB085_MC_A _01 khang dinh dung; _02 khang dinh SAI; _03 tinh
                        huong nao can dung thong ke (phuong an nhieu viet dai
                        tuong duong de khong doan theo do dai)
Sua kem: NB049_MC_A_01 in "-5i - 1j" (he so 1) -> them _bt_ij.
Kiem: 300 seed moi ham, bien dich PDF (0 loi), xem hinh hinh vuong.
tests/test_mot_id_mot_dang.py: them 4 ID vao danh sach duoc phep nhieu ham.
2987 bai test qua, 8 bo qua.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

# Version 3.43 - 2026-09-29

## Sua theo anh chup de cuoi ky 1 cua co Lan

### 1. De cuoi ky: 30/70 va cau Dung/Sai
exam_scope_service da tach phan_bo_ty_le (truoc giua ky 30%, sau 70%) tu
lau, nhung exam_blueprint_service BO QUA - chia theo so tiet ca hoc ky.
Do duoc: cuoi ky 1 lop 10 lay 60% so cau o phan truoc giua ky (toan chuong
1, 2). Nay moi phan (trac nghiem NB/TH, VD/VDC cua trac nghiem - tra loi
ngan - tu luan) chia cho hai nhom theo ti le (lam tron ngau nhien de trung
binh dung ti le), trong nhom chia theo so tiet nhu cu. Cau Dung/Sai nam
het o phan sau nen ti le cac phan con lai duoc nang nhe de CA DE dung 30/70.
Do lai 80 de: lop 10 CK1 29%, CK2 30%; lop 11 CK1 30%.
Cau Dung/Sai de cuoi ky (co Lan chot): chi o CHUONG CHUA KIEM TRA giua ky;
khong du chuong (hai cau Dung/Sai phai khac chuong) thi lay them chuong co
mot phan sau giua ky, chi cac bai sau giua ky. Lop 10 CK1: chuong 4 (bai
9-11) va chuong 5; CK2: chuong 8, 9.

### 2. Web: dau < > trong cong thuc
"$\forall x\in\mathbb R,\ x^2+1<0$" - trinh duyet hieu "<0..." la mo the
HTML, nuot mat cong thuc va ca phuong an sau (cau 7 co Lan bao). Nay doi
< > thanh &lt; &gt; trong vung toan (MathJax van hien dung).

### 3. Goc giua hai vecto tach muc do (co Lan chot)
  NB057_MC_A  chung diem dau (_01 tam giac deu co H, _02 hinh vuong co O,
              _03 cung/nguoc huong)
  TH057_MC_A  MOI: khong chung diem dau (_01 tam giac deu, _02 hinh vuong)
  TH057_MC_B  MOI: chung diem cuoi (_01, _02) - muc TH, co Lan duyet lai
Curriculum them L10_C4_B11_TH057 (cung don vi voi NB057). Goc tinh tu toa
do; loi giai sinh theo loai cap (chung goc / chung ngon / noi duoi / doi
vecto cung phuong / vuong goc).

### 4. L10_C1_B1_VD014_MC_A_01, VD014_SA_A_01
Bien thuc goi la x (n danh cho so tu nhien). Dau < va <= truoc day LUON ra
0 gia tri (x^2 - 2ax + k < 0 khong the dung voi moi x) - nay dung
-x^2 + 2ax + k. Khoang cua k viet trong che do toan. Loi giai giai thich vi
sao dem duoc (k nguyen trong khoang bi chan). Doi chieu dem vet can 312 bo
tham so: 0 sai.

### 5. So lieu bat thuong tach muc do
  L10_C5_B12_NB070_MC_A_01  = ham VD070_MC_A_01 cu (chieu cao 15 cm... nhin
                              la thay) - curriculum them NB070
  L10_C5_B12_VD070_MC_A_01  VIET MOI: bang Nam/Nu/Si so (hoac Dat/Khong
                              dat/Tong...) - mot dong tong sai, phai cong
                              lai moi thay (dung "moi lien he toan hoc don gian")
  L10_C5_B14_TH080_MC_B_01  MOI: gia tri bat thuong vuot nguong
                              Q1-1,5DQ / Q3+1,5DQ chi 1-2 don vi, kem mot
                              gia tri SAT nguong nhung khong bat thuong (bay)
                              -> buoc phai tinh.

Kiem: bien dich PDF 6 bo nhap (0 loi), xem hinh tam giac deu co H va bang.
tests/test_sua_29_09_dot2.py. 3011 bai test qua, 8 bo qua.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

===============================================================================

# Version 3.44 - 2026-09-29

## Chia cau xong phai chon NGAU NHIEN (co Lan chot)

Co Lan: "neu da chia xong thi phai chon ngau nhien. toi cam giac cu lay
cai dau tien". Dung vay, hai cho khong ngau nhien:
1. _chia_theo_so_tiet: phan du chia theo PHAN DU LON NHAT - bai phan le
   lon thang MOI lan, bai phan le nho khong bao gio duoc chia. Do duoc: de
   giua ky 1 lop 10, bai 7-8 khong co cau trac nghiem TH nao o 80/80 de.
   Nay _lam_tron_ngau_nhien: moi bai duoc lam tron len voi xac suat DUNG
   BANG phan le cua no (lay mau he thong). Trung binh 4000 de: bai 4 tiet
   0,72 cau (ky vong 0,727), bai 2 tiet 0,36 (ky vong 0,364).
2. _chon_bai_dung_sai: xep theo so tiet roi lay dau danh sach -> de nao
   cung mot chuong mot bai. Nay boc ngau nhien co trong so = so tiet, van
   giu hai cau Dung/Sai khac chuong, het chuong moi quay vong.
Ket qua de giua ky 1 lop 10: cau trac nghiem TH chuong 4 tu 0 -> 47/80 de;
cau Dung/Sai rai du 4 chuong (57/32/46/25) thay vi luon chuong 1, 2.
Van con ID co mat 100% de he so 1 vi CHUONG DO chi co mot yeu cau cap do
ay (vd chuong 2 chi co VD028) - cach duy nhat la them bien the _02, _03.

Test cap nhat theo quy tac moi (kiem bang nhieu seed): test_blueprint_
dung_sai, test_dung_sai_khac_chuong. 3011 bai test qua, 8 bo qua.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

## VD070 (so lieu khong chinh xac): muc van dung hoi "CO BAO NHIEU"

Co Lan: "la dang van dung. vay khong hoi kieu so nao, ma phai la co bao
nhieu so". VD070_MC_A_01, VD070_SA_A_01, VD070_TL_A_01 viet lai tren cung
mot kieu bang: 5-6 dong, moi dong hai thanh phan va cot tong (Nam/Nu/Si so,
Dat/Khong dat/Tong, ve nguoi lon/tre em/Tong), mot so dong tong ghi sai ->
phai kiem tra tung dong moi dem duoc. TL them y b) tinh lai tong dung cua
ca bang. Ban cu cua SA/TL (chieu cao 15 cm, 1700 cm) bo, vi nhin la thay -
kieu de thay da co o NB070_MC_A_01.

===============================================================================

# Version 3.45 - 2026-09-29

## Bien the dot 2 - chuong 1 (VD014) va chuong 2 (VD028)

Hai ID nay co mat trong 100% de he so 1 cua chuong (chuong 2 chi co mot
yeu cau muc VD la VD028) nen can nhieu bien the nhat.

  L10_C1_B1_VD014_MC_A / SA_A (tham so k, menh de chua bien co luong tu)
    _01 "voi moi x" dung; _02 "ton tai x" dung; _03 "voi moi x" SAI (qua
    menh de phu dinh). Doi chieu dem vet can 624 bo tham so: 0 sai.
  L10_C1_B1_VD014_TL_A (keo theo va menh de dao)
    _01 chia het; _02 hinh hoc (8 cap: hinh chu nhat - duong cheo bang nhau,
    Pythagore, hinh thoi - duong cheo vuong goc...); _03 so thuc (x > a va
    x^2 > a^2, |x| < a va x < a, x = a va phuong trinh bac hai...), co phan
    vi du cu the khi sai.
  L10_C2_B4_VD028_MC_A: _02 hoi DIEM dat GTLN; _03 mien nghiem cho bang
    HINH VE (tu giac to dam, luoi, ghi toa do dinh), F co he so am.
  L10_C2_B4_VD028_SA_A: _02 GTLN tu hinh ve; _03 GTNN tren mien KHONG BI
    CHAN (dieu kien >=).
  L10_C2_B4_VD028_TL_A: _02 hoc sinh TU LAP he tu boi canh (xuong may, trong
    ngo-khoai, tiem banh) roi tim lai lon nhat; _03 bai toan CHI PHI NHO
    NHAT (thuc an chan nuoi, bep an) - mien khong bi chan.

Kiem: 200 seed moi ham, bien dich PDF 5 bo nhap (0 loi), xem hinh mien
nghiem. 3055 bai test qua, 8 bo qua.

Ghi chu cho co Lan: loi giai cua VD028_MC_A_01 (ham goc) liet ke ca bon
truong hop "Neu tim GTLN/GTNN/Tong/Tich" thay vi chi dung cai de hoi - em
chua sua, cho co quyet.

## Nguoi thuc hien

Mai Ha Lan (cung Claude)

## Bien the dot 2 (tiep) - chuong 3 (VD036 tra loi ngan)

Chuong 3 he so 1 co dung hai cau tra loi ngan VD nen VD036_SA_A va SA_B co
mat 100% de:
  VD036_SA_A  _02 dinh li cosin, boi canh duong ham / ho nuoc / nha che
              khuat (so do x10, x20, x30); _03 dinh li sin: diem ben kia song,
              biet AC va hai goc, lam tron hang phan muoi (toi da 4 ki tu).
  VD036_SA_B  _02 hai canh va goc xen giua (goc 30/150 -> so nguyen, goc
              45/60/120/135 -> lam tron); _03 manh dat TU GIAC: duong cheo
              chia hai tam giac Heron, cong hai dien tich.

===============================================================================

# Version 3.46 - 2026-09-29

## Bien the lay tu giao an Bai 5 (Gia tri luong giac 0-180 do) cua co Lan

Doi chieu tung cau trong giao an voi mapping L10_C3_B5 (curriculum Bai 5
chi co NB029, TH030, TH031 - KHONG co muc VD). Cac cau khop dang san co
thanh bien the moi (so lieu tu sinh, dap an sympy chinh xac):
  NB029_MC_A_02  bieu thuc 3-4 gia tri luong giac goc dac biet (huu ti)
  NB029_MC_E_02  goc tu: tich/thuong hai gia tri nao luon am (duong)
  NB029_MC_G_02  dau cua tich (sin.cos < 0...) -> goc nhon / tu
  TH031_MC_A_02  trong tam giac: sin(B+C) = sin A, cos(B+C) = -cos A...
  TH031_SA_A_02  tam giac biet hai goc, T = cos C . tan(A+B)... (dap so
                 thap phan huu han <= 4 ki tu)
  TH031_SA_B_02  tong binh phuong sin/cos cac goc cach deu, ghep cap phu nhau
  L10_C3_TF_A_02 sin alpha = bo ba Pythagore, goc nhon/tu: sin(180-a), cos,
                 tan, (sin+cos)/(sin-cos)
Kiem: 200 seed moi ham, bien dich PDF 4 bo nhap (0 loi). 3096 bai test qua.

CHUA LAM - cho co Lan quyet (cac cau co danh dau [VD]/[VDC]): biet tan tinh
bieu thuc dang cap, sin - cos = k, tan + cot = k, phuong trinh bac hai theo
sin/cos, dem so goc thoa sin = k, hop luc. Bai 5 khong co yeu cau cap do VD
nen can them dong curriculum (vd L10_C3_B5_VD030 cung don vi voi TH030).

# Version 3.47 - 2026-09-29

## Bien the lay tu giao an Bai 6 (He thuc luong trong tam giac) - dot 1

Nguyen tac cua co Lan: curriculum la cua Bo, chi duoc de muc do THAP hon,
khong nang len. Bai tap dang VD thuc te -> VD036; bai 1-2 buoc cong thuc
-> TH032..TH035.
Bien the moi (cung Dang voi _01, khac loi dan/so lieu):
  TH032_MC_A_03  cos A cho bang phan so, tinh canh con lai
  TH033_MC_A_02  biet R va hai goc, tinh canh doi goc thu ba
  TH033_SA_A_02  tam giac vuong (bo Pythagore): R = canh huyen / 2
  TH034_TL_A_02  Heron -> S, R, h_a
  TH035_MC_C_02  tam giac vuong tai dinh nao (a^2 = b^2 + c^2)
  TF_B_02        b, c, cos A phan so: sin A, BC, S, R
  TF_E_02        tam giac vuong tai B co goc 30/60: goc C, R, AB, S
  VD036_TL_C_02  rao manh dat: canh BC, chi phi (trieu dong), dien tich
Dang MOI (mapping ghi_chu "CLAUDE THEM ... co Lan duyet lai"):
  TH032_MC_C_01  do dai trung tuyen tu ba canh
  TH032_SA_C_01  do dai trung tuyen (so nguyen)
  TH034_MC_C_01  biet S va hai canh, tim goc xen giua (nhon / tu)

# Version 3.48 - 2026-09-29

## Bien the lay tu giao an Bai 6 - dot 2 (ban "He thuc luong. Giai tam giac")

Bien the moi (cung Dang voi _01):
  TH032_TL_A_02  b, c, cos A phan so -> a, cos B, cos C
  TH032_MC_B_02  ba canh -> cosin cua goc LON NHAT
  TH033_TL_A_02  cho BC, B, C (tu tinh A) -> AC, R
  TH034_MC_A_02  cong thuc dien tich nao dung / nao sai
  TF_C_02        tau hai chang theo huong la ban (cho quang duong): goc B, AC,
                 goc BAC, huong A -> C
  TF_E_03        hai canh + goc xen giua: S, h_a, canh thu ba, R
  VD036_MC_C_02  hai may bay / hai tau cung xuat phat, hai huong la ban
  VD036_TL_D_02  tau hai chang (van toc, thoi gian), hoi huong A -> C
  VD036_TL_A_02  cot ang-ten tren noc nha: goc tam giac, AC, chieu cao nha
  VD036_MC_D_02  thap tren dinh doi: chieu cao ngon doi
  VD036_MC_D_03  chiec dieu (nho cong tam mat 1,5 m)
  VD036_SA_A_04  duong ham xuyen nui: duong moi ngan hon bao nhieu km
Dang MOI (ha muc tu cau bien doi he thuc VD trong giao an):
  TH032_MC_D_01/_02  he thuc giua cac canh -> so do goc (dang khai trien /
                     dang tich (b + c + a)(b + c - a) = k.bc)
Helper: _huong_sang_phuong_vi, _hai_chang, _giai_goc_doi_huong, _cong_goc,
_chon_hai_chang, _mot_le_m.
Khong dua vao: cau chung minh dang thuc, bien doi he thuc bac ba (muc VD/VDC,
curriculum Bai 6 khong co).

# Version 3.49 - 2026-09-29

## Bien the lay tu giao an Bai 1 (Menh de) cua co Lan

Chan tri moi menh de do Python tinh (chia het, so nguyen to, delta, nghiem
nguyen...). Helper moi: _md_so(loai) (9 kieu menh de ve so, kem phu dinh va
li do), _keo_theo, _tex_so, _tex_bac2, _la_nguyen_to, _ba_nhieu_so.
Bien the moi (cung Dang voi _01):
  NB001_MC_A_02  cau nao la / khong la menh de - co menh de chua bien
  TH003_MC_A_02  menh de ve so nao dung / sai
  TH003_TL_A_02  viet bang ki hieu forall/exists roi xet dung sai (3 y)
  TH003_TL_B_02  lap phu dinh ba menh de ve so, xet dung sai phu dinh
  VD014_MC_B_02  dem n trong [1; N] de "2^n + k" / "n^2 + n + k" nguyen to
  TF_A_02        P: "forall x, x^2 + 2px + q > 0": phu dinh, dung sai,
                 dem so nguyen, dem tham so m
Dang MOI (mapping co ghi chu): TH014_MC_C_01 - chon menh de keo theo dung/sai.

# Version 3.50 - 2026-09-30

## Bien the lay tu giao an Bai 2 (Tap hop) cua co Lan

Helper moi: _tex_gt, _tap (liet ke, dau ";"), _tap_dac_trung, _tap_rong_hay_khong.
Bien the moi (cung Dang voi _01):
  TH018_MC_B_02  M nhieu phan tu nhat thoa M con A va M con B (= A giao B)
  VD021_SA_A_02  dem so nguyen m de A giao B = A, A = [m; m + k] (dau mo /
                 dong ngau nhien), B cho truoc
  TF_B_02        A = {x thuoc Z | (x + k)/(x - c) nguyen}: phan tu, liet ke,
                 so tap con 2^n, so m nguyen de B = {r; m} con A
Dang MOI (mapping co ghi chu, muc NB - khong dung Delta, khong giai phuong
trinh):
  NB017_MC_G_01  liet ke phan tu tap cho boi tinh chat dac trung
  NB017_MC_H_01  nhan biet tap rong
Khong dua vao NB017: cau liet ke tu phuong trinh tich tren N/Z/Q/R (giao an
ghi muc B - thong hieu, curriculum Bai 2 khong co muc TH cho "xac dinh tap
hop").

# Version 3.51 - 2026-09-30

## Bien the lay tu giao an Bai 3 (Cac phep toan tren tap hop) cua co Lan

Bo may khoang nho (_k_thuoc, _k_dung, _k_phep, _k_tex, _k_lat): ket qua giao,
hop, hieu, phan bu cua cac khoang / doan / nua khoang duoc tinh bang cach xet
tung diem mut va tung khoang giua hai diem mut - khong suy tay. Dap an cau
tham so (VD021_MC_A_02) duoc doi chieu voi bo may tren luoi m buoc 1/4.
Bien the moi (cung Dang voi _01):
  TH018_MC_B_03  phan bu trong E: C_E A, C_E(A hop B), C_E A giao C_E B...
  TH018_MC_B_04  biet A \ B, B \ A, A giao B -> tim A, B, A hop B
  TH021_MC_A_02  giao / hop / hieu / phan bu hai khoang, co cho dang
                 {x | a <= x < b}, {x | |x - c| <= k}
  VD021_MC_A_02  dieu kien cua m: A hop B = R; A giao B rong (B = [km + a;
                 km + b]); A giao B khac rong
  VD020_SA_A_02  ba tap: biet so thuoc DUNG hai tap -> so thuoc ca ba tap
  VD020_MC_A_02  hai tap co nhom "khong thuoc tap nao": tim ca hai / tong so

# Version 3.52 - 2026-09-30

## Bien the lay tu de trac nghiem on tap cuoi chuong 1 cua co Lan

Bien the moi (cung Dang voi _01):
  TH003_MC_A_03  P(x): "x + k <= x^2" (dau ngau nhien) - thay gia tri, chon
                 P(a) dung / sai
  TH014_MC_A_02  menh de forall / exists tren N, N*, Z, R, tham so do Python chon
  VD020_MC_A_03  ba tap: biet n(A), n(B), n(C), cac giao -> n(A hop B hop C)
  VD021_MC_A_02  them kieu 4: hai tap khac rong A = (m + p; a], B = (b; km + q),
                 tim m de A giao B khac rong (doi chieu bo may tren luoi m)
  TH014_MC_C_01  them 3 menh de ve hai tam giac bang nhau / dong dang
Dang MOI (mapping co ghi chu):
  NB017_MC_I_01  viet {x thuoc R | ...} thanh khoang, doan, nua khoang va nguoc lai
  VD014_MC_C_01  dung sai cua P => Q, P <=> Q giua hai bat dang thuc so (can, pi;
                 nhan so am, so duong, binh phuong) - chan tri tinh bang so
  VD021_MC_B_01  phep toan ket hop tren ba khoang: (A giao B) hop (A giao C),
                 A giao B giao C, (A hop B) giao C...

# Version 3.53 - 2026-09-30

## Bien the lay tu phan bai tap trac nghiem Bai 3 chuong 2 (BPT bac nhat hai an)

Bien the moi (cung Dang voi _01):
  NB022_MC_A_03  BPT nao KHONG phai bac nhat hai an (co dang khuyet y, dang
                 phai khai trien / chuyen ve)
  NB023_MC_A_02  cho diem M, chon BPT nhan (khong nhan) M lam nghiem
  NB025_MC_A_02  viet BPT tu tinh huong: protein, cuoc goi, lam them, thue xe
                 co phi co dinh; rut gon he so
  TF_A_02        ax + by + c (dau bat ki): vo so nghiem, diem O, diem NAM
                 TREN BO, mo ta mien nghiem ke / khong ke bo
  TF_A_03        mien nghiem cho bang loi (bo d qua A(p; 0), B(0; q), chua /
                 khong chua O): phuong trinh d, BPT, diem thuoc mien
Luu y: ten _DAU_BPT da co san trong L10_C2 (list dau) - bang dau moi dat ten
_DAU_KT de khong de ten cu.

# Version 3.54 - 2026-09-30

## Giao vien tai de / loi giai dang Word (.docx), cong thuc la phuong trinh Word

- app/services/word_service.py (moi): doi tep .tex da luu -> .docx bang pandoc.
  Cong thuc -> Office Math (OMML), hinh TikZ -> anh PNG, Times New Roman 12,
  ngat trang giua cac ma de, cau hong thay bang dong bao "xem ban PDF".
  KHONG goi AI, khong ton token.
- app/routers/exam.py: GET /api/exam/tai-word/{de_id}?ban=de|loigiai (chi giao vien).
- Templates teacher/khu_lam_viec.html, teacher/de_da_tao.html: them "Word de",
  "Word loi giai".
- hinh_ve_service.dich_hinh(tikz, chi_png=True): bat buoc ra PNG cho Word.
- scripts/cai_xelatex_vps.sh + docs/14: them pandoc.
- docs/21 Buoc 6.
- Sua 3 loi go o ham sinh cau (lo ra khi chay thu xuat Word ca ngan hang,
  PDF cung bi anh huong):
    L10_C5 TH080_MC_A_01: "$50\%%$" (dau % thu hai la chu thich, nuot mat dau
      $ dong -> ca doan sau thanh cong thuc) -> "$50\%$".
    L10_C8 VD141_TL_A_01: "$P(x) = $16x^4...$$" (boc $ hai lan) -> bo $ thua.
    L11_C9 TH143_MC_A_01: phuong an nhieu "%dx^{%d}" chua dien so -> loai mau
      luy thua khoi danh sach nhieu cua cac ham khac.
- tests/test_xuat_word.py: cong thuc la <m:oMath>, ban de khong lo dap an,
  cau hong khong lam hong file, chi giao vien tai duoc, quet moi ham khong
  sot "%d"/"%s"/"\%%".

# Version 3.55 - 2026-09-30

## TH024 (ve mien nghiem BPT bac nhat hai an): hinh theo SGK + hinh hien o tung phuong an

- data/python_bank/toan10/L10_C2.py: viet lai TH024_MC_A_01, TH024_MC_A_02
  (giu nguyen dang, chi sua hinh va loi dan).
  - Theo SGK hien hanh: mien nghiem la phan KHONG bi gach; phan bi gach phu HET
    khung hinh o nua mat phang bi loai (cat khung bang Sutherland-Hodgman,
    ham _cat_nua_mat_phang). Bo net lien voi <=, >=; net dut voi <, >.
  - Nhan truc va O co nen trang de khong bi net gach de len.
  - Phuong an nhieu: gach nguoc phia, sai kieu net bo, sai duong thang.
  - Loi dan ghi ro "mien nghiem la phan khong bi gach".
- app/services/answer_parser_service.py: hinh nam trong tung phuong an / tung y
  Dung-Sai duoc tach rieng -> hinh_phuong_an_tikz {A..D}, hinh_phat_bieu_tikz
  {a..d}; hinh_tikz cua de bai khong con chua hinh phuong an.
- app/services/exam_assembler_service.py: dich cac hinh do -> dap_an["hinh_phuong_an"],
  dap_an["hinh_phat_bieu"].
- app/routers/exam.py (API lam bai) + app/templates/chat/lam_bai.html: hien anh
  ngay trong o phuong an A-D / y a-d.
- app/services/word_service.py: Word cung chen anh vao tung phuong an.
- tests/test_hinh_phuong_an_len_web.py (moi).
- Luu y: de DA TAO truoc ban nay van giu hinh cu (hinh luu theo de); tao de moi
  de thay hinh moi.

# Version 3.56 - 2026-09-30

## Word: so lieu thong ke khong con dinh nhau; PDF: phuong an trac nghiem het ".."

- app/services/word_service.py: _khoang_trang_ngoai_toan - \quad, \qquad,
  \enspace, \; \, o NGOAI cong thuc doi thanh khoang trang Unicode (pandoc 2.9
  bo mat \quad o ngoai cong thuc -> mau "$5$\quad $8$\quad $9$" ra "589").
  Trong cong thuc giu nguyen.
- word_service: phuong an A-D them dau "." o cuoi giong goi ex_test tren PDF.
- Goi ex_test TU THEM "." sau moi phuong an \choice. 21 ham trac nghiem co
  phuong an la cau van tu cham cuoi -> PDF ra "..". Them _bo_cham_cuoi,
  _MC_khong_cham (goi MC_SA_answer_text sau khi bo dau "." cuoi; math_type giu
  nguyen) o L10_C1, L10_C4, L10_C5, L10_C6, L10_C8, L11_C2, L11_C3, L11_C4,
  L11_C6, L11_C8.
- tests/test_xuat_word.py: quad khong lam dinh so; quet moi ham _MC_ khong co
  phuong an tu cham cuoi.

# Version 3.57 - 2026-09-30

## Bai 5 (GTLG goc 0-180): bai tap trac nghiem cua co Lan -> bien the va dang moi

- data/python_bank/toan10/L10_C3.py - bien the (cung dang voi ID da co):
  NB029_MC_A_03 (tong/hieu hai GTLG co can), TH031_MC_B_02 (xOM cho bang so do),
  TF_A_03 (sin hoac cos co can thuc: goc phu, gia tri con lai, tan, goc bu),
  TF_D_02 (xOM goc tu, N doi xung qua Oy, dien tich MAN, co hinh).
- Dang moi (dong mapping moi, "CLAUDE THEM 30/09/2026 ... co Lan duyet lai"):
  NB029_MC_H (dang thuc dung/sai cua mot goc dac biet), NB029_SA_B (biet xOM,
  tinh bieu thuc toa do M), TH030_MC_D (sin + cos = so -> sin.cos; giao an muc
  VD, ha xuong TH vi Bai 5 khong co VD), TH030_SA_B (cos xOM -> dien tich AOM,
  co hinh), TH031_MC_C (tich sin, cos hai goc phu/bu), TH031_SA_C
  (alpha + beta = 90/180, tinh bieu thuc), TH031_MC_D (dang thuc giua hai goc
  dac biet phu/bu), TH031_MC_E (cong thuc tong quat goc phu/bu), TH031_MC_F
  (tam giac vuong biet mot goc nhon), TF_F (tam giac biet goc tu/nhon).
- Cau 6 (alpha tu, xet dau) va cau 10 (biet sin, tim cos) da co san:
  NB029_MC_E_01, TH030_MC_B_01 - khong them.
- Sua TH030_MC_A_01: so thap phan viet dau phay (0,34) theo SGK, truoc la dau cham.
- tests/test_mot_id_mot_dang.py: them TH031_MC_B, TF_D vao danh sach cho phep.

# Version 3.58 - 2026-09-30

## Bai 5: bien the _02 cho 10 dang moi - HOI THEO CACH KHAC, cung don vi kien thuc

Co Lan: "_02 phai la cach hoi khac di, nhung cung ve mot don vi kien thuc".
- NB029_MC_H_02: gia tri nao bang mot so cho truoc (hoi nguoc _01).
- NB029_SA_B_02: biet hoanh do / tung do cua M, tim so do goc xOM.
- TH030_MC_D_02: biet sin.cos, tinh (sin +- cos)^2 hoac sin^4 + cos^4.
- TH030_SA_B_02: biet dien tich AOM va phia cua M, tim cos xOM (co hinh).
- TH031_MC_C_02: goc KHONG dac biet, bat buoc dung quan he phu/bu.
- TH031_SA_C_02: trong tam giac (A va B + C bu nhau).
- TH031_MC_D_02: biet gia tri gan dung, suy ra gia tri cua goc phu/bu.
- TH031_MC_E_02: rut gon bieu thuc bang cong thuc goc phu/bu.
- TH031_MC_F_02: tam giac vuong biet sin/cos (phan so) mot goc, tinh cua goc kia.
- TF_F_02: tam giac cho so do mot goc, tinh gia tri cu the.
- Mapping: mo ta "Dang" cua 10 ID viet lai theo don vi kien thuc (bao ca _01, _02).
- tests/test_mot_id_mot_dang.py: them 10 ID vao danh sach cho phep nhieu ham.

# Version 3.59 - 2026-09-30

## So tay: dang (A, B...) va bien the (_01, _02...), quy trinh nhap bai

- docs/27_DANG_BIEN_THE_VA_NHAP_BAI.md (moi): ba tang don vi kien thuc -> dang
  -> bien the; "_02 phai hoi theo cach khac, cung don vi kien thuc" (co Lan
  30/09/2026); quy trinh nhap bai tu giao an; quy uoc viet ham (phuong an
  khong cham cuoi, SA <= 4 ki tu, mien nghiem theo SGK...); hinh trong tung
  phuong an (3.55); xuat Word (3.54 - 3.56).
- docs/README.md, 04_ID_STANDARD.md, 10_PYTHON_GENERATOR.md: tro sang tai lieu moi.

# Version 3.60 - 2026-09-30

## Bai 6 (He thuc luong): bai tap trac nghiem cua co Lan

Theo docs/27: moi dang moi co _01 (theo cau giao an) va _02 (hoi theo cach khac).
- Bien the cua ID da co: TH032_MC_B_03 (biet ba canh hoi SO DO goc),
  TH033_MC_A_03 (phai tinh goc thu ba truoc khi dung dinh li sin),
  VD036_MC_B_02 (ve tinh, hai tram quan sat, co hinh), TF_E_04 (ba canh: goc tu,
  cos, Heron, R), TF_E_05 (cong thuc S, S, h_b, tru dien cach deu ba ho dan).
- Dang moi: TH032_MC_E (he thuc dinh li cosin: bang chu / da thay so),
  TH033_MC_C (he thuc dinh li sin / ti so hai canh), TH034_MC_D (S biet hai canh va
  goc xen / cos goc xen), TH034_MC_E (Heron roi r / R), TH034_MC_F (duong cao: hai
  canh + goc / ba canh), VD036_SA_C (hai tau: khoang cach / thoi gian),
  VD036_SA_D (hai dang, cay, ang-ten - co hinh), VD036_SA_E (hai ban di hai huong:
  quang duong con lai / dien tich tu giac - co hinh), TF_G (con doc), TF_H (manh dat
  tu giac, chi phi).
- Da co san, khong them: cau 1 (TH034_MC_A_02), cau 4 (TH033_MC_A_01), cau 6
  (TH033_SA_A_01), cau 9 (TH034_MC_B_01), Phan III cau 1 (VD036_SA_A_01).
- Lam tron theo SGK: _lt (0,5 lam tron len, round() cua Python lam tron ve so chan),
  _x1 giu chu so 0 cuoi; bo cac bo so sat ranh gioi lam tron.

# Version 3.61 - 2026-09-30

## Chon cau ra de: khong de na na nhau (quy tac co Lan)

- exam_blueprint_service: tap "da dung" don vi kien thuc DUNG CHUNG cho MC / SA / TL
  (truoc tach rieng nen SA hay lay lai dung don vi cua MC); vong 2 lay don vi dung
  it nhat thay vi random.
- exam_blueprint_service: SUA LOI ma tran co SA / TL o muc NB, TH bi BO MAT (chi
  truoc nghiem duoc chia o NB, TH). Nay chia ca ba loai, thu tu MC -> SA -> TL.
- question_selector_service: het dang chua dung thi lay dang dung it nhat; don vi
  duoc chia chua co dang cho loai cau do thi doi sang don vi khac cung bai, cung
  muc (_thay_don_vi_khac).
- generator_service._chon_bien_the: het bien the chua dung thi lay bien the dung it nhat.
- docs/27 muc 7; tests/test_chon_cau_khong_na_na.py.

# Version 3.62 - 2026-09-30

## Them dang VD cho bai 1 chuong 1 (chi co mot don vi VD014)

- L10_C1: VD014_SA_B_01/_02 (dem so menh de dung; dem n lam keo theo sai),
  VD014_MC_D_01/_02 (tham so de keo theo chua voi moi dung: tren R / chia het),
  VD014_TL_B_01/_02 (phu dinh menh de chua voi moi / ton tai va xet dung sai).
  3 dong mapping moi.
- Phat hien: VD014_SA_A_02/_03 ra CUNG bai toan voi VD014_MC_A_02/_03 (chi khac
  so) -> mot de co the co hai cau giong nhau. question_selector_service: hai dang
  cung don vi, cung mo ta "Dang" thi khong lay ca hai neu con dang khac.
- docs/27 muc 7.5; test moi trong tests/test_chon_cau_khong_na_na.py.

# Version 3.63 - 2026-09-30

## VD020_TL_A_01: loi dan tu chon ngau nhien nhieu linh vuc (co Lan)

- L10_C1_B2_VD020_TL_A_01 viet lai: _BOI_CANH_HAI_TAP gom (1) so thich doc sach cua
  mot lop THPT chuyen Hung Vuong (13 lop 10C1A ... 10C9, co dinh 35 hoc sinh;
  truyen tranh/tieu thuyet, khoa hoc vien tuong/trinh tham, lich su/doanh nhan,
  tho/truyen ngan), (2) phu nu tren pho di bo Gia Lai thich duoc tang hoa (hong/cam
  chuong, tuoi/kho, lan/huong duong), (3) quan li tai chinh ca nhan (tiet kiem/co
  phieu, tai khoan ngan hang/chung chi quy, trai phieu/co phieu).
- So lieu hop li theo boi canh (_so_lieu_hai_tap): ti le moi tap, ti le phan giao
  (vd nguoi dau tu chung chi quy phan lon da co tai khoan ngan hang), it nhat 2 nguoi
  khong thuoc tap nao. So viet trong $...$.

# Version 3.64 - 2026-09-30

## Bai toan thuc te hai tap hop: kho 14 boi canh, khong trung boi canh trong mot de

- L10_C1: kho _BOI_CANH_HAI_TAP (14 linh vuc, so lieu hop li theo boi canh) dung chung
  cho VD020_TL_A_01, VD020_SA_A_01, VD020_MC_A_01, VD020_MC_A_02 (viet lai: truoc
  moi ham mot boi canh co dinh "lop 10A") va bien the moi VD020_TL_A_02 (biet so
  khong thuoc nao: tinh it nhat mot, ca hai, chi A), VD020_SA_A_03 (chi thuoc A),
  VD020_MC_A_04 (tinh so thuoc ca hai).
- generator_service: gan tap boi canh da dung cua ma de cho tep chuong
  (_DE_HIEN_TAI) -> cac cau cung kho khong trung boi canh trong mot de.
- docs/27 muc 8; test trong tests/test_chon_cau_khong_na_na.py.

# Version 3.65 - 2026-09-30

## Bo bai toan BA tap hop khoi ngan hang (SGK chi den hai tap hop); them boi canh mon hoc

- Chuyen VD020_MC_A_03, VD020_SA_A_02, TH019_TL_A_01 (va _BOI_CANH_BA_MON,
  _BOI_CANH_BA_TAP) sang data/chuyen_de_hoc_tap/ba_tap_hop_L10_C1.py de danh cho
  ngan hang chuyen de hoc tap; go dong Mapping L10_C1_B2_TH019_TL_A (ghi lai trong
  tep chuyen de). data/chuyen_de_hoc_tap/README.md.
- Kho _BOI_CANH_HAI_TAP them boi canh "mon_hoc" cho lop: thich hoc Toan/Ngu van,
  Vat li/Hoa hoc, Sinh hoc/Dia li, Lich su/Tieng Anh, Tin hoc/Cong nghe, Toan/Vat li.

# Version 3.66 - 2026-09-30

## Hai tap hop: bo bot mot tap (khong chuyen di), chon dap an truoc, noi dung hoi ngau nhien

- Theo co Lan: VD020_MC_A_03, VD020_SA_A_02 viet lai thanh HAI tap hop (ban ba tap van de
  danh o data/chuyen_de_hoc_tap); TH019_TL_A_01 (bieu do Ven ba tap, tu luan) tra lai ngan
  hang nguyen ban, khoi phuc dong Mapping.
- Kho boi canh them: thoi tiet (dai khi tuong thuy van Gia Lai: mua, gio manh, suong mu, lanh),
  CLB Am nhac/Hoi hoa/Tin hoc, Facebook/TikTok, Zalo/TikTok, diem Toan/Tieng Anh,
  bong da/boi loi.
- _vung_hai_tap: chon truoc so phan tu tung vung theo ti le boi canh roi suy ra du kien.
  _hoi_hai_tap / _cau_hai_tap: moi cau chon ngau nhien noi dung hoi (ca hai, khong thuoc
  nao, it nhat mot, chi A, chi B). Ap dung cho VD020_SA_A_01/_02/_03, VD020_MC_A_01/_03/_04.

# Version 3.67 - 2026-09-30

## Liet ke tap hop <-> tinh chat dac trung (NB017), theo bai Sach bai tap

- Them loai tap cho _tap_dac_trung (qua _chon_tap_dac_trung): phuong trinh tich tren
  N, Z, Q, R (_pt_tich_bo: chi nhan tu bac nhat co nghiem nguyen duong, nguyen am,
  phan so va x^2 - k, x^2 + k; KHONG dung Delta de giu muc NB) va tap tren N cho boi
  hai dieu kien (x^2 > a va x < b ...).
- NB017_MC_G_01 (tinh chat -> liet ke) dung them hai loai tren.
- NB017_MC_G_02 (moi, hoi nguoc): cho tap liet ke, chon cach viet bang tinh chat dac
  trung (cung phuong trinh tren N/Z/Q/R, cung dieu kien voi dau < / <= khac nhau).
- NB017_SA_A (dang moi, Mapping co ghi chu): _01 dem so phan tu, _02 tinh tong cac
  phan tu (dap so thap phan huu han, toi da 4 ki tu).

# Version 3.68 - 2026-09-30

## NB017 liet ke: ha ve dung muc NB, them tu luan (theo co Lan)

- _pt_tich_bo: phuong trinh tich chi 2 hoac 3 nhan tu, moi nhan tu BAC NHAT (bo x^2 - k,
  x^2 + k). NB017_MC_G_02 khong dua R vao phuong an (nghiem huu ti nen Q va R la mot tap),
  phuong an thu tu la phuong trinh doi dau mot nhan tu.
- NB017_TL_A_01 (dang moi, Mapping co ghi chu): liet ke ba tap - a), b) cung phuong trinh
  tich tren hai tap so khac nhau, c) tap tren N cho boi hai dieu kien.

# Version 3.69 - 2026-09-30

## Tu luan liet ke chuyen sang TH018; SA tong khong con dap so 0 doan duoc (theo co Lan)

- Bo NB017_TL_A (hai y cung mot don vi kien thuc). Thay bang TH018_TL_A_01: y a) liet ke
  tap A cho boi phuong trinh tich 2-3 nhan tu bac nhat (noi dung NB017), y b) cho B liet ke
  don gian, tim giao / hop / A \ B / B \ A (noi dung TH018). ID o TH018 - muc cao hon cua
  hai y - de khong vuot muc khi ma tran chon TL.
- NB017_SA_A_02: tap doi xung (x^2 < k, khoang doi xung...) co tong luon bang 0 nen doi
  sang hoi tich cac phan tu khac 0 hoac hieu phan tu lon nhat - nho nhat.

# Version 3.70 - 2026-09-30

## NB017 liet ke: them tap luy thua, nghiem nguyen khong lien tiep, hoi a thuoc A (theo co Lan)

- _pt_tich_bo: them kieu chi co 2-3 nghiem nguyen khong can lien tiep (-3; 1; 2 <->
  (x + 3)(x - 1)(x - 2) = 0); khong co cap nghiem doi nhau (doi dau nhan tu khong trung).
- Tap luy thua moi (_luy_thua_bo): {x | x = a^n, n thuoc N, ...} voi a = 2, 3, -2, -3;
  phuong an nhieu: n < thay n <=, lech n bat dau tu 0/1, doi dau co so, thua mot phan tu.
  Dung cho MC_G_01, MC_G_02, SA_A_01/_02 va y a) cua TH018_TL_A_01.
- MC_G_02: phuong trinh tich co them phuong an doi dau tat ca nhan tu; tap A dua ra luon
  co it nhat hai phan tu.
- NB017_MC_G_03 (moi): cho A bang tinh chat dac trung, hoi khang dinh "a thuoc A" /
  "a khong thuoc A" nao dung (sai); khong dua ca hai khang dinh ve cung mot so vao mot cau.

# Version 3.71 - 2026-09-30

## TH031 (goc phu nhau, bu nhau): them dang G, H, I theo phan dang cua co Lan

- Kho gia tri "dep" khong phai cua goc dac biet (_SC_DEP cho sin/cos, _TC_DEP cho tan/cot):
  phan so, can bac hai ghi ra duoc (1/5, sqrt(2)/4, 2sqrt(5)/5, ...). Bo 1/2, sqrt2/2, sqrt3/2,
  1, sqrt3, sqrt3/3.
- TH031_MC_G: _01 biet GTLG cua alpha tim GTLG cung ten cua 180 - alpha; _02 nguoc lai.
- TH031_MC_H: _01 goc nhon alpha, tim GTLG cua 90 - alpha (cos(90 - a) = sin a ...); _02 nguoc lai.
- TH031_MC_I (co hinh): _01 goc bet AOB, tia OC chia thanh alpha, beta ke bu; _02 goc vuong
  xOy, tia Oz chia thanh alpha, beta phu nhau. Gia tri chon truoc, so do goc tinh nguoc de ve.
- Nhieu: sai dau, nghich dao, nham sang GTLG con lai (can(1 - v^2)).

# Version 3.72 - 2026-09-30

## TH031: ban tra loi ngan va tu luan cho cac dang goc phu, goc bu moi (theo co Lan)

- SA_D (~MC_G, goc bu), SA_E (~MC_H, goc phu), SA_F (~MC_I, co hinh): so thap phan
  (_TP_SC, _TP_TC), dap so toi da 4 ki tu; _01 xuoi, _02 nguoc (SA_F: _01 goc bet, _02 goc
  vuong). Mo ta dang trong Mapping trung voi MC tuong ung de bo chon cau khong dua ca hai
  vao mot de.
- TL_A (_01 goc bu, _02 goc phu) va TL_B co hinh (_01 goc bet, _02 goc vuong): y a) quan he
  goc phu/bu (TH031), y b) tinh GTLG con lai bang sin^2 + cos^2 = 1 (TH030), y c) ket hop.

# Version 3.73 - 2026-09-30

## TH031: bien the trong tam giac cho goc bu, goc phu (theo co Lan)

- MC_G_03 / SA_D_03: tam giac ABC biet GTLG cua (A + B) (cap goc ngau nhien, so dep / so
  thap phan), tim GTLG cung ten cua C (hoac nguoc lai).
- MC_H_03 / SA_E_03: tam giac ABC vuong tai A, biet GTLG cua B hoac C, tim GTLG cua goc con
  lai (cos C = sin B, cot C = tan B...). Khac MC_F_02 (bo ba Py-ta-go, co cau can them
  sin^2 + cos^2 = 1).
- Mapping: mo ta dang MC_G/SA_D, MC_H/SA_E them phan "trong tam giac".

# Version 3.74 - 2026-09-30

## Tu luan goc bu/phu chuyen sang tam giac: y a) TH031, y b) Bai 6 (theo co Lan)

- Bo TH031_TL_A, TH031_TL_B (y b dung sin^2 + cos^2 = 1, khong phai Bai 6).
- Them TH032_TL_B_01 (cos(A + B) -> cos C, roi dinh li cosin; bo so _BO_COSIN_TL chon
  san de canh thu ba nguyen), TH033_TL_B_01 (sin(A + B) -> sin C, roi R = a / (2 sin A)),
  TH033_TL_B_02 (tam giac vuong tai A: cos C -> sin B, roi dinh li sin tinh canh),
  TH034_TL_B_01 (sin(A + B) -> sin C, roi S = ab sin C / 2). Dap so y b) la so nguyen.
- ID dat o don vi cua y b) (Bai 6) de cau khong ra trong de chi kiem tra Bai 5. Muc TH:
  moi y mot buoc; giai tam giac (nhieu buoc) de danh cho muc VD.

# Version 3.75 - 2026-09-30

## Tu luan hai don vi kien thuc: ID ghi ca hai don vi, ma tran tinh theo tung y (theo co Lan)

- Ngoai le 3 (docs/04): ID L<khoi>_C<chuong>_<y a>_<y b>_TL_<X>, vd L10_C3_TH031_TH032_TL_A;
  dong Mapping co cac_y [{y, curriculum_id, muc_do}], content noi bang " | ".
- Doi ten: L10_C3_B6_TH032_TL_B -> L10_C3_TH031_TH032_TL_A, TH033_TL_B -> L10_C3_TH031_TH033_TL_A,
  TH034_TL_B -> L10_C3_TH031_TH034_TL_A.
- mapping_service: cac_y_tu_luan, so_suat_tu_luan. question_selector_service:
  _ghep_tu_luan_nhieu_y - ghep cac suat tu luan (cung chuong, dung muc do) vao cau nhieu
  y truoc; hai don vi phai trong pham vi bai; uu tien cau chua dung, don vi dung it nhat.
- diem_service: diem phan Tu luan chia theo SUAT (cau hai y = hai suat);
  diem_toi_da_cua_cau_theo_id dung o cham bai (exam.py, grade_photo_service).
- Test: tests/test_tu_luan_nhieu_y.py; test_mapping_curriculum kiem ID nhieu y khop curriculum.

# Version 3.76 - 2026-09-30

## Thu tu chon cau TF -> TL -> MC -> SA; moi cau tu luan hai y (VD: y a VD, y b VDC)

- exam_blueprint_service.build_blueprint: tach _lam_nb_th / _lam_vd_vdc, goi theo thu tu
  tu_luan -> trac_nghiem -> tra_loi_ngan (sau Dung/Sai). Tu luan muc VD: ghep cap suat
  VD + VDC tren cung curriculum (mot cau). question_selector_service cung thu tu do.
- exam_rules.json: tu_luan them so_y_moi_cau = 2, ty_le VD 0,5 / VDC 0,5 (3 cau = 6 y);
  exam_rules_service chia ty le tren so y.
- _ghep_tu_luan_nhieu_y: sau cau nhieu don vi, cac suat con lai ghep cap thanh cau mot
  don vi (NB/TH: hai y cung muc; VD + VDC). so_suat_tu_luan: cau mot don vi = 2.
- Diem tu luan chia theo y: de mac dinh 3 cau x 2 y -> 0,5 diem/y, 1 diem/cau.

# Version 3.77 - 2026-09-30

## VD036: bai toan suon doi do doc p% va tau doi huong theo huong la ban (theo co Lan)

- Suon doi do doc p% (tang goc doc), cay moc thang dung, tu chan doi cach goc cay d m nhin
  ngon cay duoi goc beta (co hinh): MC_E_01, SA_G_01 (chieu cao cay), TL_F_01 (a goc doc -
  VD, b chieu cao - VDC). Bai goc 12%, 30 m, 45 do: alpha ~ 6,8 do, cay ~ 26 m.
- Tau chay d1 km ve mot phuong roi doi sang huong X theta Y chay d2 km: MC_C_03, SA_F_01
  (hoi ngau nhien AC hoac huong), TL_D_03 (a AC, b huong). Bai goc dong 15 km, E30S 20 km:
  AC ~ 34 km, huong E17S. Phuong dau, huong doi, quang duong ngau nhien.
- So lieu chon truoc (_bo_suon_doi, _bo_tau_doi_huong): dap so khong sat ranh gioi lam tron.

# Version 3.78 - 2026-09-30

## Danh dau dang van dung cao ("muc_do_dang": "VDC"); bai khinh khi cau tren suon doi

- Mapping: truong "muc_do_dang": "VDC" cho dang van dung cao (ID van mang VD - Ngoai le 2).
  question_selector_service._chon_theo_muc_vdc: muc VD co so_cau_VDC > 0 (MC, SA) lay
  suat VDC trong dang VDC truoc, suat VD trong dang con lai; moi cau co "muc_do_cau".
- VD036 (VDC): hai nguoi o P, Q tren suon doi nghieng s do cung nhin khinh khi cau O
  (goc a tai P, b tai Q, PQ = d): MC_F_01, SA_H_01 (khoang cach tu P hoac Q, ngau nhien),
  TL_G_01 (a goc tam giac OPQ - tien de, b khoang cach). Bai goc 32, 62, 71 do, 50 m:
  OP ~ 201 m, OQ ~ 160 m. Ba dong Mapping cung mo ta "Dang".
- Test: tests/test_dang_vdc.py.

# Version 3.79 - 2026-09-30

## Bai 6: cong thuc, dien tich, ban kinh, trung tuyen, phan giac (theo co Lan)

- Li thuyet: TH032_MC_F (cong thuc trung tuyen: chon dung / chon sai), TH034_MC_G (S = abc/4R,
  S = pr, Heron, R = abc/4S, r = S/p: chon dung / chon sai).
- TH: TH035_MC_D, SA_C (tam giac nho: trung tuyen AM, phan giac AD cua goc 120 do - dinh li
  cosin, dap so nguyen); TH034_MC_H, SA_C (dien tich khi du kien ung dung mot cong thuc: duong
  cao, R, r, Heron); TH034_MC_I, SA_D (ban kinh r, R khi da cho dien tich - "nhin la thay").
- VD036 (boi canh thuc tien vi curriculum Bai 6 chi co VD o day): MC_G, SA_I (manh vuon biet ba
  canh: Heron roi r, R hoac duong cao); MC_H, SA_J (VDC, danh dau muc_do_dang: hai canh + goc ->
  canh thu ba -> dien tich -> r).
- Tu luan hai y: L10_C3_TH032_VD036_TL_A (a canh bang dinh li cosin, b R hoac r),
  L10_C3_TH034_VD036_TL_A (a dien tich Heron, b r, R hoac duong cao). Cung mo ta dang voi
  MC/SA cung boi canh; _khoa_mo_ta cua cau nhieu y tinh theo don vi y cuoi.
- Sua trung ten: _bo_trung_tuyen moi doi thanh _bo_tt_tam_giac_nho (khong de ham cu).

# Version 3.80 - 2026-10-01

## VD036 (VDC): thap tren dinh doi, hai goc so voi phuong thang dung (theo co Lan)

- Thap BC cao h tren dinh doi; dinh B va chan C nhin diem A o chan doi duoi goc beta, gamma so
  voi phuong thang dung: MC_I_01, SA_K_01 (hoi ngau nhien chieu cao CH hoac khoang cach AH),
  TL_H_01 (a cac goc tam giac ABC va AC - tien de, b CH hoac AH). Co hinh ve theo so lieu.
  Bai goc 100 m, 30 va 60 do: AC = 100 m, CH = 50 m. Mapping danh dau VDC, cung mo ta dang.

# Version 3.81 - 2026-10-01

## Cong Troi - xa Dan Hoa (de giua ki I 2025-2026 cua co Lan, Phan II cau 2)

- L10_C3_TF_I_01: vung dat tu giac ABCD chia boi duong cheo BD (so do ve theo so lieu, bo hinh
  Google Maps): a) NB he qua dinh li cosin, b) TH dinh li sin, c) VD sin qua dien tich,
  d) VDC uoc luong dien tich (Heron hai lan). Bai goc 15, 20, 20, 11, 10 km -> ~171 km^2.
- VD036_MC_J_01, SA_L_01 (uoc luong dien tich), TL_I_01 (a dien tich mot tam giac, b ca vung);
  cung mo ta dang.
- Doan dan sua theo dia gioi hanh chinh moi: "thuoc xa Dan Hoa, tinh Quang Tri" (tu 01/7/2025
  Quang Binh hop nhat vao Quang Tri, bo cap huyen); "sat nhap" -> "sap xep don vi hanh chinh".

# Version 3.82 - 2026-10-01

## Cong Troi: so do bam sat thuc te (theo co Lan)

- _bo_cong_troi: lay dung so do thuc te (15, 20, 20, 11, 10 km), moi doan chi lech toi da 1 km;
  dien tich uoc luong nam trong khoang 171 +- 15 km^2 (de khong khac xa thuc te).

# Version 3.83 - 2026-10-01

## Web hien nguyen chu "\immini[thm]{" o cau Dung/Sai co hinh (co Lan bao)

- answer_parser_service._rut_gon_immini: bo qua tham so tuy chon [thm] cua \immini (cau Dung/Sai
  co hinh do math_type.TF_dothi_de sinh ra \immini[thm]{de ... \choiceTFt...}{HINH}); de bai bi
  cat giua \immini (dung tai \choiceTFt) thi bo lenh, giu phan chu. Truoc day "[thm]" lam ham
  dung lai nen MOI cau Dung/Sai co hinh deu hien "\immini[thm]{" tren web.
- loi_giai_cho_web (moi): chi o tang web (exam.py, gia_su_service) - loi giai co \immini[thm]{CHU}{HINH} giu phan chu, hinh TikZ thay bang
  "(Hinh ve: xem ban PDF)".
- Test: tests/test_hinh_cau_dung_sai_len_web.py (TF_G, TF_H, TF_I; loi giai co hinh).
- (bo sung) trich_loi_giai GIU NGUYEN hinh vi word_service dung no de ve hinh loi giai vao file Word;
  da kiem: TF_H, TF_I, TL_H, MC_I xuat Word khong con "\immini", hinh van co.

# Version 3.84 - 2026-10-01

- Mọi câu tự luận chỉ đưa ra đúng 2 ý: `app/services/tu_luan_hai_y.py` (`giu_hai_y`) rút các câu TL có 3+ ý về 2 ý, chọn ngẫu nhiên theo từng bài, giữ thứ tự a) < b). TL mức VD luôn giữ ý cuối (VDC); TL NB/TH chọn cặp bất kỳ. Không xoá ý trong ngân hàng, không đổi ID (ID đã thể hiện mức độ).
- Lời giải của ý bị bỏ (đứng trước ý được giữ) được ghép vào đầu lời giải ý đó; bỏ tham chiếu "(câu a)", "Theo câu a)".
- Gắn vào generator_service (call_generator, call_locked_variant) và scripts/nhap.py. PDF và Word dùng chung latex_block nên đều 2 ý.
- L10_C3_B6_VD036_TL_E_01 (bán kính Trái Đất): thêm hình `_hinh_trai_dat()` gồm Trái Đất, ngọn núi, tia nhìn tiếp tuyến tới đường chân trời, góc θ.
- Test: tests/test_tu_luan_hai_y.py (125 hàm TL đều ra 2 ý).

# Version 3.85 - 2026-10-01

- Bài bán kính Trái Đất (đường chân trời) thêm MC, SA, tách mức VD và VDC (cô Lan duyệt cách hỏi). Curriculum vẫn VD036, dạng VDC ghi `muc_do_dang: "VDC"` ở mapping để bộ chọn lấy suất VDC trước:
  - L10_C3_B6_VD036_MC_K (VD): biết R = 6371 km, h, tính góc hạ θ.
  - L10_C3_B6_VD036_SA_M (VD): biết R, h, tính khoảng cách MT tới đường chân trời.
  - L10_C3_B6_VD036_MC_L (VDC): biết h, θ, chọn công thức R = h·cosθ/(1 − cosθ).
  - L10_C3_B6_VD036_SA_N (VDC): biết h, θ, tính R.
- Cùng mô tả "Dang" với TL_E nên không ra chung một đề. Độ cao 10 ngọn núi lấy xấp xỉ số liệu thực tế; cả 4 hàm có hình `_hinh_trai_dat()`.

# Version 3.86 - 2026-10-01

- Đánh dấu `muc_do_dang: "VDC"` cho các dạng làm mới: VD036_MC_E, SA_G (sườn đồi - chiều cao cây), VD036_MC_J, SA_L (Cổng Trời - Heron hai lần).
- Tách câu hỏi lẫn VD/VDC: VD036_MC_C_03 và VD036_SA_F_01 chỉ còn hỏi khoảng cách AC (VD); câu hỏi hướng từ A tới C chuyển sang dạng mới VD036_MC_M, VD036_SA_O (VDC, cùng mô tả "Dang" với SA_F/TL_D).
- docs/04: quy tắc mỗi dạng MC/SA mức VD làm mới phải đánh giá và đánh dấu VDC ngay khi tạo; không để một hàm hỏi lẫn VD và VDC. bang_duyet_VD_VDC.xlsx ghi chú các dòng đã xử lý.

# Version 3.87 - 2026-10-01

- Sửa lỗi L10_C6_B15_VD092_SA_A (cước điện thoại): đáp số 52000 quá 4 kí tự, đổi sang đơn vị nghìn đồng (ví dụ 52; 32,5).
- Thêm dạng VDC (`muc_do_dang: "VDC"`) cho bối cảnh cước điện thoại, tối đa 3 mức giá (cô Lan):
  - VD092_MC_B / SA_B: _01 biết tiền tìm số phút, _02 so sánh hai gói (số phút để bằng tiền, khoảng đầu cho nghiệm loại), _03 giá bậc thang 3 mức.
  - VD092_TL_B: a) (VD) viết hàm trên một khoảng, b) (VDC) buộc dùng hàm trên từng khoảng; _01 hai gói, _02 bậc thang.
- Thống nhất mô tả "Dang" của MC_A, SA_A, TL_A, MC_B, SA_B, TL_B (cùng bối cảnh) để không ra chung một đề.

# Version 3.88 - 2026-10-01

- Hình cù lao (L10_C3_B6_VD036_TL_B_01, `_hinh_cu_lao`): nhãn số đo góc A, B đặt trên đường phân giác nên luôn nằm giữa góc khi đổi số liệu (trước đây dùng độ lệch cố định nên bị lệch). Tam giác vẽ theo góc "thu nhỏ" 47 + 0,5(góc − 60) độ: góc lớn hơn thì vẽ lớn hơn, nhưng không quá hẹp để còn chỗ ghi nhãn (hình minh hoạ).

# Version 3.89 - 2026-10-01

Bổ sung chương 3 lớp 10 theo hai tài liệu cô Lan gửi (C3-B1 Giá trị lượng giác, C3-B2 Hệ thức lượng).

## Cơ chế "luyện tập thêm, ngoài YCCĐ" (docs/04 Ngoại lệ 4)
- Mapping "ngoai_yccd": true + ghi_chu "LUYEN TAP THEM ..."; Curriculum "dang_luyen_tap_them" (không tạo ID mới, ma trận không đổi).
- mapping_service.la_ngoai_yccd / tim_dang_ngoai_yccd; question_selector gắn cờ ngoai_yccd; exam_assembler trả "canh_bao_ngoai_yccd" và chèn chú thích % vào .tex bản giáo viên.
- Lưu cảnh báo vào blueprint de_da_sinh (generate-pdf-auto, lam-de-khac, /gv/ra-de); /api/exam/de-gan-nhat trả cảnh báo cho đề giáo viên; trang "Đề đã tạo" và chat hiện cảnh báo.
- Test: tests/test_ngoai_yccd.py.

## Bài 5 - luyện tập thêm (ngoai_yccd)
- TH030_MC_E (_01 tan, _02 cot) / SA_C: biểu thức đồng bậc. TH030_MC_F (_01, _02 hỏi ngược) / SA_D: tan ± cot -> tan² + cot². TH030_MC_G / SA_E: a.sin² + b.cos². TH031_MC_J (_01 tích tan, _02 tổng cos) / SA_G.

## Bài 6 - mức TH (trong YCCĐ, số liệu đơn giản)
- TH032_MC_G / SA_D ngược trung tuyến; TH033_MC_D (_01 a và R, _02 k.a.sinB = b.√n) / SA_C ngược định lí sin; TH035_MC_E / SA_D côsin ra phương trình bậc hai; TH033_MC_E (_01 chu vi, _02 h_a/h_b) / SA_D tỉ lệ sin; TH032_MC_I (_01 đường chéo, _02 cạnh từ hai đường chéo) / SA_F hình bình hành; TH034_MC_J / SA_E diện tích hình bình hành, hình thoi.

## VD036 - thực tiễn (tách VD / VDC, có hình)
- Núi nhìn từ chân và nóc toà nhà: MC_N, SA_P (VD), MC_O, SA_Q (VDC), TL_J.
- Đường tròn qua ba điểm (đĩa cổ, hồ nước): MC_P, SA_R (VD), MC_Q, SA_S (VDC), TL_K (_01 đĩa, _02 hồ).
- Cây bị gãy: MC_R, SA_T (VD), MC_S, SA_U (VDC), TL_L.
- Cây cao nhìn từ điểm cao: MC_T, SA_V (VDC), TL_M.
- Tháp chính Pô Klông Garai (cao thật 20,5 m - vietnamplus.vn): biến thể MC_D_04, SA_D_04 (có chiều cao giác kế).

## Lỗi trong tài liệu gốc (đã báo cô Lan)
- C3-B1 câu 35: cot α = -1/2 với 0° < α < 180° thì α tù, cos α = -√5/5 (tài liệu chọn ±√5/5). Câu 36: tan α = 3 thì α nhọn, cos α = √10/10 (tài liệu chọn ±).
- C3-B1 câu 18: đáp án đúng là tan α < 0 (A), tài liệu chọn C. Câu 12, 15, 22: lời giải mâu thuẫn với đáp án đã chọn.
- C3-B1 phần Đúng/Sai: "cos α = -3/4 (0° < α < 90°)" giả thiết mâu thuẫn; câu C = √(sin²+cos⁴)+... lời giải ra √193/8 nhưng mệnh đề ghi /9.
- C3-B2 câu 4: đề C = 153° nhưng lời giải dùng 135°. Câu 20: lời giải viết -2ab.cosA (đúng là -2bc.cosA).
- C3-B2 phần III, tháp CD (AB = 24 m, 63°, 48°): kết quả đúng ≈ 61,4 m, lời giải ghi 68,91 m (lấy nhầm AD). Phân giác AB = 2, AC = 3, A = 60°: AD = 6√3/5, tài liệu ghi √3/5. Trạm nước sạch: hai lời giải (MC và TLN) cho hai số khác nhau (15,56 và 20,12 km).
- C3-B2 phần Đúng/Sai: lẫn đơn vị (a = 6 m nhưng p = 16 cm; a = 8 dm nhưng b ≈ 5,26 cm).

# Version 3.90 - 2026-10-01

## Đúng/Sai chương 3 lớp 10: thêm 9 dạng (a NB, b TH, c VD, d VDC)
- TF_J biết tan/cot -> dấu cos, cos, sin, số đo góc (máy tính). TF_K ngược định lí sin (góc A, cạnh, diện tích). TF_L biết ba cạnh: trung tuyến, đường cao, r hoặc R. TF_M hình bình hành: góc kề bù, hai đường chéo, cos góc giữa hai đường chéo.
- Thực tiễn (có hình): TF_N núi - toà nhà; TF_O (_01 đĩa cổ, _02 hồ tròn); TF_P cây gãy; TF_Q tháp Chăm Pô Klông Garai; TF_R hai tàu cùng xuất phát (thời gian cách nhau d hải lí).
- Chương 3 nay có 18 dạng Đúng/Sai (TF_A -> TF_R).

## Lọc trùng bối cảnh trong một đề (mọi chương, mọi loại câu)
- Mapping "boi_canh" (docs/04 - Quy tắc bối cảnh). question_selector: _khoa_boi_canh, _trung_boi_canh; TF chọn trước đưa bối cảnh vào tập đã dùng, TL/MC/SA tránh theo; câu tự luận nhiều ý cũng xét.
- Đã gắn boi_canh: chương 3 (tàu đổi hướng, hai tàu, Trái Đất, sườn đồi, khinh khí cầu, mảnh vườn, tháp trên đồi, Cổng Trời, núi - toà nhà, đường tròn qua ba điểm, cây gãy, cây cao, tháp Chăm, con dốc, mảnh đất tứ giác), chương 6 (cước điện thoại), chương 9 (quay bánh xe).
- Test: tests/test_boi_canh.py.

# Version 3.91 - 2026-10-01

- L10_C3_TF_J làm lại theo ý cô Lan: cho MỘT giá trị lượng giác (sin, cos, tan hoặc cot) và góc nhọn/tù; a) (NB) dấu; b) (TH) đổi một bước: cos -> sin, sin -> cos, tan -> cot, cot -> tan; c) (VD) giá trị còn lại hai bước (tan = sin/cos, 1 + tan² = 1/cos², 1 + cot² = 1/sin² - ý b cũ); d) (VDC) biểu thức chứa ba góc bù/phụ của α (giữ trong YCCĐ, không dùng biểu thức đồng bậc vì dạng đó đánh dấu ngoài YCCĐ). Mapping chuyển sang curriculum TH031.

# Version 3.92 - 2026-10-01

- L10_C3_TF_L làm lại theo ý cô Lan: bỏ công thức trung tuyến (chỉ có trong SBT, không có trong SGK). a) (NB) nhận ra một công thức của Bài 6, chọn ngẫu nhiên trong 8 nhóm (định lí côsin, hệ quả, định lí sin, S = ½bc sinA, S = abc/4R, S = pr, Heron, S = ½a.h_a), đỉnh hoán vị ngẫu nhiên, phương án sai là biến dạng hay gặp; b) (TH) rất đơn giản: nửa chu vi hoặc côsin một góc; c) (VD) diện tích Heron; d) (VDC) h_a, r hoặc R.

# Version 3.93 - 2026-10-01

- Thêm L10_C3_TF_S_01 (curriculum NB029, boi_canh nua_duong_tron_don_vi): điểm M trên nửa đường tròn đơn vị, góc xOM = α, A(1; 0), A'(-1; 0), có hình. Câu dẫn cho ngẫu nhiên: số đo góc α (góc đặc biệt), hoành độ, tung độ (kèm nhọn/tù), cos, sin (kèm nhọn/tù), tan hoặc cot.
- Kiểu mới cho Đúng/Sai (theo ý cô Lan): mỗi ý là danh sách NHIỀU phát biểu đúng và NHIỀU phát biểu sai (lỗi khác nhau), mỗi lần chạy chọn ngẫu nhiên một phát biểu - helper _phat_bieu(dung_ds, sai_ds).
- a) (NB) 9 phát biểu đúng / 9 sai về định nghĩa, dấu, miền giá trị; b) (TH) đổi một bước; c) (VD) 3 trong 6 dạng biểu thức (a sin + b cos, a tan + b cot, sin.cos, sin² - cos², 2sin² + cos², (sin + cos)/(sin - cos)); d) (VDC) giải tam giác OAM, OA'M, AMA' (AM, A'M theo định lí côsin, chu vi, đường cao, R, r) - không hỏi các yếu tố có sẵn từ đường tròn đơn vị.

# Version 3.94 - 2026-10-01

## Đúng/Sai chương 3: mỗi ý NHIỀU phát biểu đúng + NHIỀU phát biểu sai (ý cô Lan)
- Làm lại 26 hàm Đúng/Sai chương 3 do Claude viết: TF_A_02, A_03, B_02, C_02, D_02, E_02 -> E_05, F_01, F_02, G_01, G_02, H_01, H_02, I_01, J_01 -> R_01 (giữ nguyên câu dẫn, hình, số liệu, mức a) NB b) TH c) VD d) VDC). Các hàm gốc của cô (TF_A_01 -> E_01) giữ nguyên.
- Mỗi lần chạy, mỗi ý có ít nhất 2 phát biểu đúng khác nhau và ít nhất 2 phát biểu sai khác nhau; phát biểu sai là lỗi hay gặp (sai dấu, đảo tử mẫu, quên hệ số 1/2 hoặc 2, quên căn, nhầm sin/cos, nhầm góc bù/phụ, nhầm cạnh đối, cộng/quên chiều cao giác kế, làm tròn sai...), lời giải ghi rõ lỗi.
- Tiện ích mới (L10_C3.py, cạnh _y_ds): _tf_so (giá trị gần đúng: làm tròn hai mức, so sánh với ngưỡng tròn, lỗi làm tròn), _tf_ct (giá trị chính xác), _tf_bdt, _tf_gop, _tf_nguong; dùng chung _phat_bieu của TF_S.
- TF_S_01: ý b) thêm phát biểu đúng khi câu dẫn cho toạ độ (sin²/cos², góc bù); c) thêm lỗi cho góc 45°; d) luôn đủ 3 đại lượng.
- Kiểm thử: 300 lần chạy mỗi hàm, mọi ý đều đủ >= 2 đúng và >= 2 sai; PDF nháp 27 hàm không lỗi LaTeX; tests/test_cau_dung_sai.py và các test liên quan đạt.

# Version 3.95 - 2026-10-01

## Dạng dùng công thức trung tuyến: đánh dấu "luyện tập thêm" (cô Lan: đánh dấu cho GV biết)
- Công thức đường trung tuyến chỉ có trong SBT, không có trong SGK và YCCĐ. Mapping L10_C3_B6_TH032_MC_C, SA_C, MC_F, MC_G, SA_D: "ngoai_yccd": true, ghi_chu "LUYEN TAP THEM ..."; curriculum TH032 có dang_luyen_tap_them + ghi_chu_luyen_tap_them. Khi vào đề, hệ thống cảnh báo giáo viên (docs/04 Ngoại lệ 4).
- L10_C3_B6_TH032_MC_I_02 (hình bình hành biết một cạnh và hai đường chéo, giải bằng công thức trung tuyến) tách sang dạng mới L10_C3_B6_TH032_MC_J_01 (ngoai_yccd). TH032_MC_I chỉ còn _01 (biết hai cạnh và góc, tính đường chéo); bỏ khỏi CHO_PHEP_NHIEU_HAM.
- TH035_MC_D/SA_C (trung tuyến AM tính bằng định lí côsin trong tam giác ABM) vẫn trong YCCĐ, giữ nguyên.

## Đánh mức VDC theo bảng duyệt (cô Lan: "cứ đánh, cô coi lại sau")
- muc_do_dang = "VDC": L10_C3_B6_VD036_MC_D, SA_D, SA_E; L10_C9_B27_VD155_MC_A, MC_B; L11_C4_B10_VD052_MC_A; L11_C7_B27_VD129_MC_A.
- Không đánh VDC cho VD036_MC_C, SA_F (bảng đề xuất VDC nhưng ngày 01/10 phần hỏi hướng đã tách sang MC_M, SA_O mức VDC; MC_C, SA_F chỉ còn hỏi khoảng cách - giữ VD).
- MC_E, SA_G, MC_F, SA_H đã là VDC từ trước.

## Bối cảnh
- VD036_MC_D: boi_canh ["thap_cham", "thap_doi"] (biến thể _02 là tháp trên đỉnh đồi, cùng bối cảnh với VD036_MC_I/SA_K/TL_H - trước đây có thể vào cùng một đề).

# Version 3.96 - 2026-10-01

## Đúng/Sai chương 3: mỗi ý ít nhất 3 phát biểu đúng + 3 phát biểu sai (cô Lan: tránh học sinh học thuộc)
- Áp dụng cho TẤT CẢ 32 hàm TF chương 3, kể cả các hàm gốc của cô (TF_A_01, B_01, C_01, D_01, E_01): giữ nguyên các phát biểu cũ của cô, chỉ BỔ SUNG phát biểu đúng/sai mới (helper _tf_them).
- _tf_ct, _tf_so tự thêm phát biểu so sánh với số tròn (">", "<", "lớn hơn", "nhỏ hơn", "hơn", "chưa đến") và phát biểu gần đúng (khi giá trị là căn thức / phân số không viết gọn được); helper _tf_mau_bdt suy mẫu so sánh từ mẫu phát biểu.
- Bổ sung riêng cho các ý còn ít phát biểu (lý thuyết, nhận dạng góc, quan hệ góc bù/phụ, vị trí đông/tây/bắc/nam...).
- Test mới tests/test_tf_nhieu_dung_sai.py: 25 lần chạy mỗi hàm, mỗi ý phải có >= 3 phát biểu đúng và >= 3 phát biểu sai khác nhau, không phát biểu nào vừa đúng vừa sai.

## Tháp trên đồi: số liệu hợp lí (cô Lan: "đề phải hợp lí")
- _bo_thap_doi (VD036_MC_I, SA_K, TL_H): sườn đồi dốc không quá 30° (góc so với phương thẳng đứng tại chân tháp từ 60° đến 75°), đồi cao ít nhất nửa tháp, chân đồi cách chân đường thẳng đứng qua tháp ít nhất 50 m. Trước đây có thể ra tháp 25 m trên "đồi" 12 m, chân đồi cách 13 m (dốc 43°).
- VD036_MC_D_02: góc nâng tới chân tháp 15°-30°, đồi cao ít nhất nửa tháp, chân đồi cách ít nhất 50 m.

# Version 3.97 - 2026-10-01

## Chương 1 lớp 10: L10_C1_B1_TH014 - tính đúng sai của mệnh đề trong trường hợp đơn giản (chỉ mức TH)
Cô Lan: YCCĐ "Xác định được tính đúng/sai của một mệnh đề toán học trong những trường hợp đơn giản" -> chỉ dừng ở TH; ba dạng lớn, đủ MC, SA, TL:
- Dạng 1 - kéo theo, mệnh đề đảo, tương đương, phủ định của định lí, tính chất đã học (kho 28 cặp P, Q: hình học THCS, chia hết, phương trình, bất đẳng thức; có tham số): TH014_MC_D (_01 mệnh đề và mệnh đề đảo, _02 mệnh đề tương đương), MC_E, SA_A, TL L10_C1_NB010_TH014_TL_A (a phát biểu mệnh đề đảo, b xét đúng sai).
- Dạng 2 - mệnh đề chứa ∀, ∃ mức đơn giản (kho 21 mệnh đề có sẵn phủ định): TH014_MC_F (_01 tính đúng sai của P và của mệnh đề phủ định, _02 chọn mệnh đề đúng/sai), SA_B, TL L10_C1_NB013_TH014_TL_A (a phát biểu bằng lời, b xét đúng sai).
- Dạng 3 - biết A, B, C đúng/sai, xét mệnh đề kéo theo, tương đương (có phủ định) ghép từ A, B, C: TH014_MC_G, SA_C (_01 cho sẵn đúng/sai, _02 A, B, C là mệnh đề cụ thể về số), TL L10_C1_TH003_TH014_TL_A (a xét A, B, C - TH003; b xét mệnh đề ghép - TH014).
- Mỗi dạng lớn dùng chung một mô tả "Dang" ở MC, SA, TL nên một đề không ra hai câu cùng dạng lớn (trừ khi hết dạng khác).
- Hạn chế trùng ngữ cảnh: các kho mệnh đề lấy XOAY VÒNG (_c1_xoay) - một mệnh đề chỉ ra lại khi cả kho đã ra hết; sổ xoay vòng giữ trong sys.modules nên còn qua các lần nạp lại tệp chương trên máy chủ.

## Kiểm tra các hàm cũ của TH003 / TH014
- TH014_MC_A_01, MC_B_01: lời giải chỉ ghi "Khẳng định đúng là phương án đã chọn" (MC_B hỏi khẳng định SAI mà vẫn ghi vậy) -> nay có lời giải theo từng nhóm (_c1_ly_th014_dung / _c1_ly_th014_sai).
- TH003_TL_A_01, TL_B_01: TL_answer_const đưa chuỗi qua vlatex nên đáp án in thành \mathtt{\text{\$...}} (rác trên web) -> dùng TL_answer_text với đáp án đã làm sạch (_c1_ds_tl). TL_A_01: ngoặc kép đặt trong $...$ in thành dấu phẩy trên -> đưa ra ngoài.

# Version 3.98 - 2026-10-01

## Chương 1 TH014: một câu chỉ hỏi MỘT chủ đề (cô Lan)
"Trong một câu chỉ hỏi về một chủ đề duy nhất, biến thể của nó thôi... các đơn vị kiến thức khác nhau sẽ là các dạng A, B... khác nhau."
- Kho mệnh đề kéo theo/tương đương chia theo chủ đề: tứ giác (MC_E, SA_A), tam giác (MC_H, SA_D), chia hết - chẵn lẻ (MC_C, SA_E), đẳng thức - bất đẳng thức - phương trình với số thực (MC_I, SA_F). MC và SA cùng chủ đề ghi cùng "Dang".
- Kho mệnh đề chứa ∀, ∃ chia theo chủ đề: chẵn lẻ (MC_J, SA_B), bất đẳng thức trên R (MC_K, SA_G), nghiệm của phương trình trên tập số (MC_L, SA_H).
- Dạng biết A, B, C đúng/sai bản mệnh đề cụ thể (MC_G_02, SA_C_02, TL TH003_TH014): A, B, C cùng một loại mệnh đề về số.
- Bỏ các biến thể trộn chủ đề: TH014_MC_A_02, TH014_MC_F_02; TH014_MC_C_01 làm lại (chỉ chia hết, chẵn lẻ).
- TH003_MC_A_02: bốn phương án cùng một loại mệnh đề về số.
- Các câu chỉ có MỘT mệnh đề (MC_D, MC_F_01, TL NB010_TH014, TL NB013_TH014) lấy xoay vòng trên cả kho.

# Version 3.99 - 2026-10-01

## Khoá quy tắc "chọn mệnh đề này rồi thì câu khác không chọn nữa, hết mới quay lại" (chương 1, cô Lan)
- Mỗi chủ đề có một sổ xoay vòng (_C1_XV.da_dung, giữ trong sys.modules nên còn qua các lần nạp lại tệp chương trên máy chủ). Câu bốn mệnh đề (MC, SA theo chủ đề) và câu một mệnh đề (MC_D, MC_F_01, tự luận NB010_TH014, NB013_TH014) dùng CHUNG sổ của chủ đề -> không lấy trùng mệnh đề của nhau.
- _c1_bac_chon: chỉ lấy mệnh đề chưa dùng (đổi chiều câu hỏi "đúng/sai" nếu cần); chỉ khi phần còn lại không đủ ghép một câu mới lấy lại mệnh đề đã dùng. Câu ∀, ∃ chọn chiều câu hỏi theo số mệnh đề đúng/sai còn lại.
- TH014_MC_A_01, MC_B_01 (hàm gốc của cô): nhóm lấy xoay vòng thay cho random.randint(1, 17).
- Test mới tests/test_xoay_vong_c1.py: trong một vòng, mỗi câu phải lấy 4 mệnh đề mới (chỉ câu cuối vòng được dùng lại); câu một mệnh đề và câu theo chủ đề dùng chung sổ.

# Version 4.00 - 2026-10-01

## Chương 1 Bài 1 (Mệnh đề): bổ sung từ tài liệu CĐ dạy thêm Toán 10 (file docx cô Lan gửi)
- Đối chiếu từng bài trong tài liệu với YCCĐ của Bộ; chỉ lấy dạng nằm trong YCCĐ, mỗi câu một chủ đề, mệnh đề xoay vòng như các hàm TH014 đã khoá.
- TH014: biến thể hỏi khác _02 (mệnh đề nào có mệnh đề ĐẢO đúng/sai) và _03 (mệnh đề nào là ĐỊNH LÍ) cho MC_C (chia hết), MC_E (tứ giác), MC_H (tam giác), MC_I (số thực); bổ sung mệnh đề vào kho từng chủ đề (hình thang nội tiếp, hình vuông, góc bằng tổng hai góc còn lại, a + b > 2...).
- TH014 chủ đề mới "∀, ∃ về chia hết" (13 mệnh đề): MC_M_01, SA_I_01 (cùng Dang).
- TH003: MC_A_04 (``P(a) đúng và P(b) sai''), MC_C_01 (a = √m + k, b = √m − k).
- Tự luận hai ý hai đơn vị: NB001_TH003_TL_A_01, NB015_TH014_TL_A_01, NB013_NB005_TL_A_01 (có cac_y).
- Đúng/Sai mới (a NB, b TH, c VD, d VDC): TF_C (hai mệnh đề P, Q), TF_D (∀, ∃ về chia hết, d đếm số n), TF_E (mệnh đề chứa biến P(x)), TF_F (P(n) = n² − an + b), TF_G (số hoàn hảo).
- Đúng/Sai cũ nâng lên mỗi ý ≥ 3 phát biểu đúng, ≥ 3 phát biểu sai: TF_A_02, TF_B_02, TF_B_01 ý d (đếm m không âm, m thuộc [−5; 20]).
- SỬA LỖI TF_A_01 nhóm C: phát biểu ``∃n ∈ N, n(n + 1) là số chính phương'' bị đánh SAI (thực ra đúng, n = 0); lời giải các ý ``∀ ... không là số chính phương'' dẫn sai ví dụ; câu ``∀n ∈ N sao cho'' sai ngữ pháp. Nhóm C nay do Python tự xác định chân trị (4 đúng, 4 sai); nhóm hợp số trước chỉ có 3 phát biểu.
- TF_B_01: lời giải ý d viết ``k·m'' -> thay bằng hệ số cụ thể.
- tests/test_tf_nhieu_dung_sai.py mở rộng cho chương 1; whitelist TH014 MC_C, MC_E, MC_H, MC_I (_01 - _03).
- Không đưa vào ngân hàng (vượt YCCĐ hoặc sai bài): mệnh đề hai lượng từ (∀x∃y...), câu đố thang máy, nguyên lí Dirichlet; các bài tập hợp nằm ở Bài 2 (đã có).

# Version 4.01 - 2026-10-01

## Chương 1 Bài 2 (Tập hợp): bổ sung từ tài liệu CĐ dạy thêm Toán 10 Bài 2 (file docx cô Lan gửi)
- Đối chiếu khoảng 190 câu với YCCĐ; chỉ lấy dạng chưa có, mỗi câu một chủ đề, kho mệnh đề / bối cảnh xoay vòng, không lặp bối cảnh trong đề.
- NB017: MC_J (_01 đếm tập con, _02 đếm X với A ⊂ X ⊂ B; lời giải liệt kê hết) + SA_B; MC_K (_01 chọn cặp tập bằng nhau, _02 tìm x, y, m để bằng nhau) + SA_D; MC_M (_01 chuỗi bao hàm tập số, _02 tập hình học); MC_G_04 ({f(k) | k ∈ Z, ...}, bẫy giá trị trùng), MC_G_05 (phương trình tích có nhân tử bậc hai trên N, Z, Q, R), SA_A_03; MC_H_02 (tập rỗng mô tả bằng lời, kho 22 tập xoay vòng).
- TH018: MC_C (_01 tập bội: giao = bội BCNN, _02 tập ước) + SA_A (đếm phần tử nhỏ hơn N); MC_D (đọc bảng kết quả thực tế -> giao, hợp, hiệu).
- TH021: SA_A (đếm số nguyên / số tự nhiên thuộc kết quả phép toán khoảng).
- VD021: MC_C (biết phần bù từng tập, tìm giao, hợp, phần bù của giao, hợp); MC_A_03 (điều kiện m hỏi qua phần bù, hiệu); SA_A_03 (đếm m nguyên để A ⊂ B, A có độ dài thay đổi - phải kèm A khác rỗng); SA_C (A ∩ B có đúng một phần tử); TL_B (a VD: B ⊂ A; b VDC: giao khác rỗng nhưng không là tập con).
- Đúng/Sai mới TF_H .. TF_N (tập con; phép toán liệt kê; phép toán khoảng; khoảng chứa tham số; tập bội; tập nghiệm chứa tham số; thực tế hai tập), mỗi ý ≥ 3 đúng, ≥ 3 sai.
- Tự luận hai đơn vị: NB017_TH021_TL_A, TH019_VD020_TL_A (biểu đồ Ven TikZ).
- Sửa hiển thị "1m" trong lời giải _vd021_tham_so (VD021_MC_A_02).
- Không đưa vào: ba tập hợp (đã để ở chuyên đề), tổng ba phần tử phân biệt (ngoài YCCĐ), đếm cặp tập con có ràng buộc lực lượng (SA 24, vượt YCCĐ); các câu trả lời ngắn có đáp án là khoảng đã đổi sang hỏi "có bao nhiêu giá trị nguyên".

# Version 4.02 - 2026-10-02

## Chương 4 Bài 1 (Khái niệm vectơ, L10_C4_B7): bổ sung từ tài liệu CĐ dạy thêm Toán 10 (file docx cô Lan gửi)
- Đối chiếu từng câu với YCCĐ của Bộ: Bài 7 chỉ có NB037, NB038, TH039 (vectơ đối thuộc Bài 8, không đưa vào). Mỗi câu một chủ đề, kho hình / khẳng định xoay vòng, hình vẽ TikZ hiển thị cả trên web.
- NB037: MC_A_02 (chọn khẳng định cùng phương / cùng hướng theo kho hình xoay vòng); MC_B + SA_A (đếm vectơ khác vectơ-không tạo từ n điểm); MC_C + SA_B (đếm vectơ cùng phương, cùng hướng, ngược hướng với vectơ cho trước trong hình); MC_D (kho 19 khẳng định về khái niệm vectơ).
- NB037 MC_E + SA_C (độ dài vectơ trong hình chữ nhật, vuông, thoi, lục giác đều, tam giác đều): dùng Pythagore / đường cao tam giác đều nên đánh dấu ngoai_yccd (LUYỆN TẬP THÊM), thêm dang_luyen_tap_them vào Curriculum NB037.
- NB038: MC_A_02 (đẳng thức vectơ bằng nhau theo kho hình); MC_B + SA_A (đếm vectơ bằng vectơ cho trước); MC_C (kho 18 khẳng định); MC_D (tìm điểm D từ đẳng thức vectơ).
- TH039: MC_B (các lực trên lưới ô vuông), MC_C (vận tốc theo hướng đông, tây, nam, bắc trên lưới), MC_D (thuyền xuôi / ngược dòng, xe trên đường thẳng).
- Tự luận hai đơn vị: NB037_NB038_TL_A (a NB037, b NB038), NB037_TH039_TL_A (a NB037, b TH039).
- Không làm Đúng/Sai theo lựa chọn của cô. Whitelist NB037_MC_A, NB038_MC_A (_01, _02).
- Lỗi trong tài liệu nguồn đã báo cô: TF 3c sai đáp án, TF 20 PQ ∥ SR, MC 1/23/25/34 hai đáp án đúng, MC 3 hai phương án giống nhau, SA 1 - 8 đáp án không phải số, SA 9 sai hướng "đông bắc", hình câu C15/C16.

# Version 4.03 - 2026-10-03

## Ma trận mức độ do người dùng đặt (MC, SA, TL)
- LỖI (cô Lan test chương 3): chọn đề 100% NB, TH vẫn ra VD, nhất là SA và TL. Nguyên nhân: form giáo viên /gv/ra-de không có ô mức độ (truyền cau_truc_tu_hoc_sinh=None), nút "Đồng ý, tạo đề" của chat chỉ gửi số câu, bỏ tỉ lệ mức độ -> đề luôn theo bảng mặc định exam_rules.json (SA, TL mặc định 50% VD + 50% VDC). Bộ chọn câu (question_selector_service) đúng sẵn: có tỉ lệ thì ra đúng mức.
- Form /gv/ra-de: ô "Tự đặt ma trận mức độ" - bảng số câu và % NB, TH, VD, VDC cho trắc nghiệm, trả lời ngắn, tự luận (điền sẵn theo bảng mặc định; hàng có số câu > 0 phải tổng 100%). API GET /api/exam/ma-tran-mac-dinh. Ma trận lưu trong blueprint nên "Làm đề khác" giữ đúng ma trận.
- Chat: nút "Đồng ý, tạo đề" gửi kèm ty_le_muc_do nếu đề xuất của AI có (ty_le_muc_do_goc hoặc ty_le_muc_do; n8n không nằm trong repo nên chưa kiểm tra được khoá thật).
- exam_rules_service: chuan_hoa_ty_le (nhận phân số hoặc %, tổng phải 100%); ma trận người dùng chia câu theo phần dư lớn nhất - mức tỉ lệ 0% không bao giờ nhận câu (bảng mặc định giữ cách làm tròn cũ). Service mới ma_tran_service.py.
- Câu Đúng/Sai GIỮ NGUYÊN cấu trúc 4 ý NB-TH-VD-VDC (theo cô Lan); số câu Đúng/Sai theo bảng mặc định.
- Test mới tests/test_ma_tran_muc_do.py.
- Ghi chú: bảng mặc định HeSo1 chia 6 MC theo 40/30/20/10 ra 4 NB, 1 TH, 1 VD, 0 VDC do quy tắc "làm tròn xuống, dư vào mức cao nhất" (chưa đổi, chờ cô quyết định).

# Version 4.04 - 2026-10-03

## Việt / Anh: nút chuyển ngôn ngữ và dịch giao diện web (giai đoạn 1)
- Nút "Tiếng Việt | English" cố định ở góc phải trên mọi trang HTML; ngôn ngữ nhớ trong cookie `lang`.
- Dịch theo từ điển (không sửa từng template): data/i18n/en_ui.json (569 đoạn chữ giao diện), en_curriculum.json (24 tên chương); app/services/i18n_service.py; middleware ngon_ngu_viet_anh trong app/main.py dịch trang HTML và các khoá thông báo JSON (message, detail, tra_loi, loi, error, thong_bao, ten_chuong). Chữ chưa có trong từ điển giữ tiếng Việt.
- scripts/i18n_trich_chuoi.py: trích chữ Việt trong template, liệt kê đoạn chưa dịch (--chua-dich).
- tests/test_i18n.py: mọi chữ Việt trong template phải có bản dịch; bản dịch không chứa ký tự phá HTML/JS.
- Thuật ngữ Toán Mỹ (SAT); xem docs/28_DA_NGON_NGU.md. Chưa làm: Chat AI (n8n) trả lời tiếng Anh, tên bài, đề PDF/Word tiếng Anh, ngân hàng câu hỏi.

# Version 4.05 - 2026-10-03

## Việt / Anh giai đoạn 2: nút chuyển ngôn ngữ không che tài khoản + ngân hàng Chương 1 tiếng Anh + đề tiếng Anh ghép cùng đề tiếng Việt
- Nút "Tiếng Việt | English": tài khoản (góc phải trên) nằm NGOÀI CÙNG, nút ngôn ngữ xích sang trái ngay cạnh; tự đo vị trí các phần tử cố định ở góc phải trên (kể cả trang chat), hết chỗ thì xuống ngay dưới thanh đầu trang (i18n_service.NUT_CHUYEN, hàm datViTri).
- Ngân hàng câu hỏi TIẾNG ANH nằm thư mục riêng `data/python_bank_en/toan10/L10_C1.py` (166 hàm, 2476 đoạn chữ; cùng tên hàm, cùng tham số với bản Việt). Sinh bằng `scripts/dich_ngan_hang.py` từ bản Việt (KHÔNG sửa tay): từ điển `data/i18n/bank/en_L10_C1.json` (nguồn Việt -> nguồn Anh, dịch theo đơn vị chuỗi trong cây cú pháp, giữ nguyên toán, %s/%d, {biểu thức}) + sửa tay `patch_L10_C1*.json` cho chỗ MÃ phụ thuộc chữ Việt (so sánh "sai", cắt chuỗi "cho } ", dấu thập phân...). Thuật ngữ Toán Mỹ (SAT).
- Đảm bảo cùng hạt giống thì bản Anh ra CÙNG số liệu, cùng biến thể, cùng vị trí đáp án với bản Việt: `scripts/kiem_tuong_duong.py L10_C1 [số_seed] [tiền_tố]` so từng hàm (cấu trúc \item, \True, toàn bộ công thức $...$). Kết quả: 166/166 hàm khớp (ngoại lệ có ghi chú trong tests/test_ngan_hang_anh.py: vị trí \text{} cuối câu của NB015_TH014_TL_A).
- generator_service: tham số `lang` ("vi" | "en") cho call_generator / call_locked_variant / resolve_variant; bản Anh đổi `{,}` thành dấu chấm thập phân; dat_hat_giong, chup_trang_thai_xoay / khoi_phuc_trang_thai_xoay (bộ nhớ xoay vòng ngữ cảnh `_ngan_hang_xoay_vong` dùng chung hai bản nên bản Anh phải bắt đầu từ đúng trạng thái của bản Việt).
- Đề tiếng Anh: `generate_exam_pdf_auto(..., kem_tieng_anh=True, tieu_de_en=...)` sinh đề Việt (seed ngẫu nhiên, trả về trong kết quả["seed"]) rồi đề Anh với CÙNG seed, cùng danh sách câu: kết quả["tieng_anh"] (cùng khoá như bản Việt) hoặc kết quả["tieng_anh_loi"]; bản Anh lỗi không làm hỏng đề Việt. Mỗi mã đề dùng seed + chỉ_số * 104729.
- Thư mục tiếng Anh RIÊNG: tệp .tex ở `data/temp_en/`, PDF ở `data/exports_en/` (cron cleanup_old_files.py dọn cả hai). Khung tiếng Anh `data/config/ex_test_en.sty` + `latex_template_en.tex` sinh từ khung Việt bằng `scripts/tao_ex_test_en.py` (Question / Solution. / Answer: / PART I-IV / Exam code / HUNG VUONG GIFTED HIGH SCHOOL...). Chương chưa có bản Anh: đề Anh hiện dòng [MISSING IN PYTHON], đề Việt vẫn bình thường.
- Form giáo viên: ô "Tạo kèm đề tiếng Anh tương ứng"; trang "Đề đã tạo" có hàng liên kết Tiếng Anh (PDF đề, PDF lời giải, .tex); API GET /api/exam/tai-de-en | tai-loigiai-en | tai-tex-en /{de_id} (chỉ giáo viên); file_de ghi loai_file de_en / loigiai_en / tex_en; blueprint lưu seed, kem_tieng_anh, tieng_anh_loi.
- Chưa làm: Word tiếng Anh; các chương khác (2 trở đi); tên bài, YCCĐ; Chat AI (n8n) trả lời tiếng Anh; chương trình LaTeX trên máy chủ cần có gói `vietnam` như bản Việt (khung Anh dùng cùng gói ex_test). Đã thử biên dịch khung Anh với gói giả thay cho tabvar, bclogo, esvect, vietnam, fontawesome (máy thử thiếu): 0 lỗi, nhãn đúng.
- Test mới tests/test_ngan_hang_anh.py (tương đương Việt/Anh, bản Anh khớp kết quả dịch, không còn chữ Việt, khung Anh khớp bản sinh, đề Anh ghép đề Việt, chương chưa dịch).

- Sửa bản Việt NB015_MC_B: phương án nhiễu dùng Q.lower() hạ chữ thường cả công thức ($ABCD$ -> $abcd$); nay dùng _c1_thuong (chỉ hạ chữ đầu câu).

# Version 4.06 - 2026-10-03

## Ngân hàng tiếng Anh: Lớp 10 Chương 2
- Thêm `data/python_bank_en/toan10/L10_C2.py` (30 hàm, 231 đoạn chữ) sinh từ bản Việt bằng `scripts/dich_ngan_hang.py`: từ điển `data/i18n/bank/en_L10_C2.json`, patch `patch_L10_C2.json` ("sai" -> "false" mọi chỗ mã so sánh) và `patch_L10_C2_2.json` (40 sửa sau rà soát: số ít/số nhiều, "The number of ... is N", cách diễn đạt).
- dich_ngan_hang.tai_dien nạp `patch_<tệp>.json` rồi `patch_<tệp>_*.json` theo thứ tự tên.
- Kiểm: `python3 scripts/kiem_tuong_duong.py L10_C2 12` -> 30 hàm, 0 lệch.
- tests/test_ngan_hang_anh.py chạy theo từng chương có thư mục tiếng Anh (tương đương Việt/Anh, khớp kết quả dịch, không còn chữ Việt).

# Version 4.07 - 2026-10-03

## Trang làm bài của học sinh ra ĐỀ tiếng Anh khi trang ở English
- Đề vẫn chọn/sinh trên bản Việt; thêm bản Anh cùng ID + seed (chỉ đáp án, không PDF): exam_assembler_service.generate_exam_pdf_auto(dapan_tieng_anh=True), duong_dapan_en(), _sinh_pdf_tu_danh_sach(chi_dap_an=True).
- /api/exam/quiz/{de_id} và /api/exam/grade chọn bản Anh theo cookie lang; tên phần và ghi chú tự luận có bản Anh. Không có bản Anh (đề cũ, chương chưa dịch) thì dùng bản Việt.
- 2 test mới trong tests/test_ngan_hang_anh.py.

- Sửa nút Việt/Anh ở khu giáo viên (03/10/2026): body của _base_gv.html có data-chv-lang="duoi" -> nút đặt NGAY DƯỚI thanh đầu trang, sát mép phải (không che menu Thống kê / Gia sư AI).

# Version 4.08 - 2026-10-03

## Thầy/cô AI (gia sư) và lời giải mẫu bằng tiếng Anh khi trang ở English
- gia_su_service: tham số `lang` cho lay_ngu_canh_cau / dung_lenh / hoi / liet_ke_cau_de_gan_nhat; đề bài, đáp án, LỜI GIẢI MẪU lấy từ tệp đáp án BẢN ANH của đúng đề đó (cạnh tệp Việt trong data/temp_en/); lệnh hệ thống tiếng Anh LENH_HE_THONG_EN (cùng quy tắc: không tự tính, chỉ diễn đạt lại lời giải mẫu, trả lời bằng tiếng Anh); thông báo lỗi, tên phần, "True/False" đều có bản Anh. Đề chưa có bản Anh thì rơi về tiếng Việt.
- app/routers/gia_su.py truyền lay_ngon_ngu(request); answer_parser_service.loi_giai_cho_web(lang) ("(Figure: see the PDF version)").
- Test mới: test_gia_su_ai_giang_bang_tieng_anh_tu_de_goc_tieng_anh.

# Version 4.09 - 2026-10-03

## Cập nhật sáng kiến kinh nghiệm và sổ tay kĩ thuật cho chế độ song ngữ
- skkn/noidung/05_giai_phap.tex: thêm Giải pháp 9 (song ngữ Việt--Anh: tiếng Việt làm nền, bản Anh song sinh, dịch ở mức chương trình sinh câu hỏi, kiểm tương đương bằng máy, trang web / trợ giảng / giáo viên, hạn chế còn lại); 02_mo_dau.tex điểm mới thứ bảy; 06_huong_dan.tex mục "Chuyển sang tiếng Anh"; 08_huong_phat_trien.tex mục (7). Ảnh cần chụp thêm: 24, 25 (hinhanh/DANH_MUC_ANH_CAN_CHUP.md). Không điền số liệu thực nghiệm.
- Sổ tay: docs/28 thêm bản đồ tệp + bảng chỗ dễ sai + gia sư tiếng Anh; docs/23 mục 8b; docs/02, 19, README cập nhật thư mục python_bank_en, i18n, temp_en, exports_en.

- Sửa 03/10/2026 (trang làm bài tiếng Anh): nút Đúng/Sai ở câu Đúng/Sai hiện 'True / False' (từ không dấu 'Sai' nay được dịch khi cả đoạn khớp từ điển — i18n_service.dich_doan), kết quả từng ý hiện 'Part A, Part B...' thay vì 'ý A'.
- Chốt lại 03/10/2026: nút ở câu Đúng/Sai hiện True / False (khớp đề bài "true or false"); kết quả từng câu vẫn 'Correct'. Nút Đúng có 1 ký tự rỗng U+200B ở cuối trong lam_bai.html để từ điển dịch riêng thành True.

# Version 4.10 - 2026-10-03

## PDF đề / lời giải tải về bằng tiếng Anh khi trang ở English
- Trước đó nút tải PDF luôn trả bản tiếng Việt vì đề trực tuyến chỉ có bản Anh của đáp án. Nay `.tex` tiếng Anh cũng được ghi cạnh `.tex` tiếng Việt (cùng tên, data/temp_en/), và các đường dẫn /api/exam/tai-de, /tai-loigiai, /export-loigiai chọn bản Anh theo cookie `lang`, biên dịch PDF khi bấm tải lần đầu (không làm chậm lúc tạo đề). Đề cũ / chương chưa dịch: vẫn trả PDF tiếng Việt.
- Test: test_tai_de_pdf_hoc_sinh_ra_ban_tieng_anh_khi_trang_english.

# Version 4.11 - 2026-10-03

## Tải Word bằng tiếng Anh khi trang ở English
- word_service.xuat_word có tham số `lang`; bảng nhãn `_CHU` cho khung Việt và khung Anh (tên trường, năm học, mã đề, PART/PHẦN, Question/Câu, Problem/Bài, True/False, Correct answer, Answer, Solution). /api/exam/tai-word chọn bản Anh theo cookie `lang` khi đề có .tex tiếng Anh; không có thì xuất bản Việt như cũ.
- Test: test_word_tieng_anh_khi_trang_english.

- Sửa tên trường trên khung / Word tiếng Anh: HUNG VUONG GIFTED HIGH SCHOOL (trước đó ghi SPECIALIZED HIGH SCHOOL, sai).

## Học sinh tải kèm cả hai thứ tiếng (03/10/2026)
- Tên trường trên khung/Word/giao diện tiếng Anh theo Lan: HUNG VUONG GIFTED HIGH SCHOOL (thay cho cách ghi "HIGH SCHOOL FOR THE GIFTED").
- /tai-de, /tai-loigiai nhận `ngon_ngu=vi|en|ca-hai`; ca-hai trả .zip Việt + Anh. Chat có ô tick "Tải kèm cả bản tiếng Anh và tiếng Việt (.zip)". Làm bài vẫn theo ngôn ngữ trang.

## Bản Anh/Việt cho giáo viên, sửa công thức AI, giới thiệu trang (03/10/2026)
- Đổi tên tham số tải đề thành `ngon_ngu=vi|en|ca-hai` (tránh trùng `ban=de|loigiai` của Word). Giáo viên có ô tick "Tải kèm bản tiếng Anh": Word, .tex, PDF đề/lời giải ra .zip có cả Việt và Anh.
- Sửa lỗi "Missing or unrecognized delimiter for \left" trong câu trả lời AI: cắt công thức trước khi qua marked (`markdownGiuCongThuc`).
- Trang chủ: thêm mục tiêu "tiếng Anh là ngôn ngữ thứ hai trong nhà trường" (Quyết định 2371/QĐ-TTg) + dòng "Dành cho ai?".
- Trang làm bài ở English mà đề không có bản Anh: hiện chú thích vàng (`thong_bao_ban_anh`).
- data/prompts/CHV_Fun.md rule 5: kiến thức về bản Anh/Việt, khi nào đề có bản Anh, tải cả hai thứ tiếng. PHẢI dán sang n8n.

## Ô tick "Kèm bản tiếng Anh" ở chỗ tạo đề (03/10/2026)
- Bản Anh chỉ sinh khi tick lúc tạo đề (Chat AI, form nhanh, thẻ xác nhận, "Làm đề khác", Ra đề của giáo viên); không tick thì chỉ có bản Việt. Trước đó học sinh luôn sinh bản Anh ngầm và có ô tick lúc tải: bỏ cả hai.
- `/generate-pdf-auto` và `/lam-de-khac` nhận `kem_tieng_anh`; chat tự do qua n8n dùng `tuy_chon_de_service` (n8n không sửa).
- Đề học sinh có bản Anh: `/tai-de`, `/tai-loigiai` mặc định ra .zip Việt + Anh. Link tải không còn `download="…pdf"`.
- `/quiz` trả `co_ban_tieng_anh`. CHV_Fun.md rule 5 viết lại theo quy tắc này (PHẢI dán sang n8n).

## Sửa 3 liên kết tiếng Anh của giáo viên báo "không có bản tiếng Anh" (03/10/2026)
- Nguyên nhân: file_de.loai_file có CHECK constraint, các dòng de_en/loigiai_en/tex_en bị từ chối âm thầm. Nay bản Anh tìm theo tên cạnh bản Việt (data/temp_en, data/exports_en), không dùng file_de. Bảng "Đề đã tạo" và Trang chính đều có 3 liên kết Anh cho đề tick tiếng Anh.

## PDF lời giải tiếng Anh đúng bản, tạo đề đỡ chậm, đủ 5 file tiếng Anh (03/10/2026)
- Sửa: PDF "lời giải" tiếng Anh thực ra là PDF đề (tên lưu thừa đuôi `_loigiai`).
- Tạo đề kèm tiếng Anh không còn biên dịch 2 PDF Anh trong lúc chờ: chỉ ghi .tex Anh, PDF Anh biên dịch ở luồng nền ngay sau khi tạo (hoặc khi bấm tải lần đầu, có khoá chống biên dịch đè).
- Bảng giáo viên: bản Anh đủ 5 liên kết (PDF đề, PDF lời giải, Word đề, Word lời giải, .tex).

## Mệnh đề chứa biến đủ bốn mức NB / TH / VD / VDC, khoảng k theo năm thực (04/10/2026)
- Từ câu "đếm k thuộc [-2026; 2027] để tồn tại x, -x² + 42x + k ≥ 0" (VD014_MC_A/SA_A) cô Lan yêu cầu thêm nhiều dạng cùng chủ đề. Mọi dạng dùng ĐƠN VỊ CÓ SẴN của Bài 1 (Curriculum không thêm đơn vị, không có mức VDC riêng): NB001_MC_C, TH003_MC_D, VD014 (VD) và VD014 + `muc_do_dang: "VDC"` (VDC).
- NB001_MC_C_01: "Với giá trị nào của x thì mệnh đề x ⋈ c là mệnh đề đúng (sai)" (dấu >, <, ≥, ≤, =, ≠ và số ngẫu nhiên; "=" chỉ hỏi đúng, "≠" chỉ hỏi sai để luôn có một đáp án).
- TH003_MC_D_01: x², |x|, (x ± a)², x³ so với một số; _02: sin x, cos x, tan x của góc từ 0° đến 90°.
- VD014_MC_E_01 / SA_C_01 (VD, không tham số): phương trình bậc hai (nghiệm nguyên hoặc phân số), |px + q| = r, |x − a| = sx + t (loại nghiệm ngoại lai); MC hỏi tập nghiệm, SA hỏi tổng hoặc tích.
- VDC (đếm số nguyên k thuộc [−năm; năm+1], năm = `datetime.datetime.now().year` nên TỰ ĐỔI theo năm thực): MC_F/SA_D (|px+q| = mk+c có nghiệm / hai nghiệm / vô nghiệm), MC_H/SA_F (|x−a| = k−c có hai nghiệm dương), MC_G/SA_E (x²+bx+k=0, dùng Δ), MC_I/SA_G (kx²−2ax+c=0 hai nghiệm phân biệt, nhớ k ≠ 0), MC_J/SA_H (x²−2kx+c=0, k² so với c). Bất phương trình giữ ở VD014_MC_A/SA_A (nay đánh dấu VDC).
- Test mới: tests/test_menh_de_bon_muc.py (đáp số tính lại bằng vét cạn / sympy, giả lập năm 2026-2040, đúng một đáp án MC cho NB/TH). Bản Anh dịch xong, kiem_tuong_duong 0 hàm lệch.

## Biểu đồ Ven bốn mức NB / VD / VDC - cùng số 019, ID đúng mức độ (04/10/2026)
- Cô Lan chốt: ID phải ĐÚNG MỨC ĐỘ để ma trận chọn đúng; cùng một đơn vị kiến thức thì GIỮ NGUYÊN số (019) và đổi mức ở đầu (NB019 / TH019 / VD019), như TH021 / VD021. Dạng lệch mức LÊN so với YCCĐ (TH019) thì ghi chú vào mapping (`ngoai_yccd`), lệch xuống thì không cần.
- Curriculum thêm `L10_C1_B2_NB019` và `L10_C1_B2_VD019` (cùng nội dung YCCĐ với TH019, khác MucDo và difficulty_rank). TH019 chỉ còn TL_A.
- NB `L10_C1_B2_NB019_MC_A_01`: hai tập A, B - giao, hợp, A\B, B\A, phần bù C_E A (A ⊂ E), C_B A (A ⊂ B). Thấp hơn YCCĐ nên không ghi chú.
- VD: `VD019_MC_A_01` (trước đây `TH019_MC_A_01`, ba tập kết hợp giao / hợp / hiệu; cô Lan chốt là mức VD), `VD019_MC_B_01` (chỉ có A / B / C, giao cả ba, hợp cả ba, phần bù của hợp) và `VD019_SA_A_01` (hình ghi số phần tử từng vùng, tính n(...)): `"ngoai_yccd": true`.
- VDC: `VD019_MC_C_01` ((A∪B)∩C, (A∪B)\C, (A∩B)∪C, A\(B∩C), A∪(B∩C), (A∪B∪C)\(A∩B∩C) và hoán vị) và `VD019_SA_B_01`: `"muc_do_dang": "VDC"` + `"ngoai_yccd": true`.
- VD019 trong Curriculum có `dang_luyen_tap_them` cho hai nhóm dạng VD / VDC; khi vào đề giáo viên được cảnh báo "câu luyện tập thêm".
- Đổi hẳn, không giữ ID cũ (NB017_MC_N, VD020_MC_B/C, VD020_SA_B/C, TH019_MC_A) theo ý cô Lan.
- Hình TikZ do hàm sinh; đáp án và nhiễu tính theo TẬP CÁC VÙNG của ba tập (không bao giờ có hai phương án cùng đúng); tên tập đổi (A,B,C) / (M,N,P) / (X,Y,Z). Test: tests/test_ven_bon_muc.py đọc lại hình TikZ và tính độc lập. Bản Anh đã dịch lại.

## Chuyển ID đúng mức độ cho 16 dạng luyện tập thêm lớp 10 chương 3, 4 (04/10/2026)
- Theo quy ước cô Lan (cùng số đơn vị, đổi mức ở đầu): thêm mục Curriculum `L10_C3_B5_VD030`, `L10_C3_B5_VD031`, `L10_C3_B6_VD032`, `L10_C4_B7_TH037` (cùng nội dung YCCĐ với mục gốc, khác MucDo và difficulty_rank). Mọi dạng chuyển vẫn giữ `ngoai_yccd`; `dang_luyen_tap_them` chuyển theo.
- TH030_MC_E/F/G -> VD030_MC_A/B/C; TH030_SA_C/D/E -> VD030_SA_A/B/C (biểu thức đồng bậc tan/cot, tan² + cot², a·sin² + b·cos²). TH031_MC_J -> VD031_MC_A, TH031_SA_G -> VD031_SA_A (ghép cặp góc phụ nhau, bù nhau). TH032_MC_J -> VD032_MC_A (hình bình hành, công thức trung tuyến). NB037_MC_E / SA_C -> TH037_MC_A / SA_A (độ dài vectơ qua Pythagore). Giữ nguyên các biến thể _01, _02.
- Các dạng trung tuyến còn lại của TH032 (MC_C, F, G, SA_C, D) giữ mức TH vì chỉ ngoài YCCĐ chứ không cao hơn mức.
- Đổi hẳn, không giữ ID cũ. Chương khác và lớp 11, 12 không có dạng nào lệch mức kiểu này. Ghi chú đổi ID nằm trong ghi_chu của từng dòng mapping. Bản Anh chương 3, 4 chưa dịch nên chưa có file để đổi.
- Ma trận (exam_blueprint_service.py): mỗi loại câu MC / SA / TL chỉ chọn đơn vị kiến thức thật sự có dạng loại đó trong Mapping (`_don_vi_co_loai`, `_theo_bai_cho_loai`). Trước đây chọn theo Curriculum nên đơn vị chỉ có MC/SA (VD030, VD031, VD032) có thể bị chọn cho câu tự luận và đề bị thiếu câu. Chương không đọc được Mapping thì không lọc (giữ cách cũ). Câu tự luận nhiều ý tính cho các đơn vị trong cac_y.
- Word tiếng Anh (word_service.py `_lam_sach`): khi không dựng được hình TikZ thành PNG, dòng thay thế nay là "[Figure: see the PDF version]" thay vì chữ tiếng Việt "[Hình vẽ: xem bản PDF]" lọt vào đề Anh (test test_word_tieng_anh_khi_trang_english hay đỏ khi bốc phải câu có hình).

## Bộ chọn đổi đơn vị khi hết dạng chưa dùng; báo cáo điểm nghẽn đa dạng lớp 10 (08/10/2026)
- Cô Lan báo đề ra luôn na ná nhau. Kiểm tra 150 lần ra đề cuối kì 1 lớp 10: random KHÔNG lỗi (hạt giống `secrets` mỗi lần, 259/575 ID xuất hiện) nhưng ngân hàng còn mỏng: 222/280 cặp (đơn vị, loại câu) chỉ có 1 dạng, 445/575 ID chỉ có 1 hàm biến thể, đúng/sai chương 4 đến 8 mỗi chương chỉ 2 ID x 1 biến thể.
- question_selector_service.py: khi đơn vị kiến thức của mục Blueprint hết dạng CHƯA dùng trong đề (vd chỉ có 1 dạng mà đã ra rồi), bộ chọn đổi sang đơn vị khác CÙNG bài, CÙNG mức độ còn nhiều dạng chưa dùng hơn (ưu tiên đơn vị dùng ít nhất trong đề) thay vì ra lại chính câu đó. `_thay_don_vi_khac` thêm tham số `bo_qua_cid`, `da_dung_id`, `toi_thieu`. Trước đây chỉ đổi khi đơn vị KHÔNG CÓ dạng nào.
- Giới hạn: bài chỉ có đúng 1 đơn vị cho mức đó thì vẫn lặp (vd C4B10, C4B11, C5B14 chỉ có 1 đơn vị NB, 1 dạng MC; đề cuối kì 1 cần 2 câu NB nên ra 2 lần). Chỉ khắc phục được bằng viết thêm dạng.
- Báo cáo nhap/bao_cao_thieu_dang_L10.md: 51/144 nhóm (bài, mức độ, loại) chỉ có 1 dạng và số ID đúng/sai từng chương, để ưu tiên viết thêm dạng. Không phải tài liệu chính thức.
- Test: các test bộ chọn (test_chon_cau_khong_na_na.py, test_blueprint_dung_sai.py) qua.

## L10_C2 đúng/sai TF_A, TF_B làm lại; xoá đề đã tạo; hộp thoại lỗi tải; L10_C3 TF_H (09/10/2026)
- Đúng/sai theo CHƯƠNG, mỗi ý có ÍT NHẤT 3 phát biểu đúng và 3 phát biểu sai (cô Lan). Đo bằng bắt `TF_baitoan_du` qua nhiều lần sinh; test mới `tests/test_l10_c2_tf_a_he_bpt.py` và `tests/test_l10_c2_tf_b_he_bpt.py` kiểm lại đúng/sai ĐỘC LẬP (đọc hệ ngay trong câu, vét lưới số nguyên, đỉnh, diện tích, F tại các đỉnh), không tin nhãn gán tay.
- `L10_C2_TF_A_02` BỎ. `TF_A_01`, `TF_A_03` (giữ, nâng cấp), `TF_A_04`: ý d) là HỆ bất phương trình gồm bất phương trình đã cho cùng x ⋈ 0, y ⋈ 0 (dùng chung `_tfa_y_d`); dấu và ngặt/không ngặt ngẫu nhiên. Bản cũ A_02 và A_03 lưu ở `nhap/TF_A_02_03_ban_cu.py`.
- `L10_C2_TF_B_01`: trước đây mỗi ý 1 đúng + 1 sai, nay ý a) 4/5, b) 5/5, c) 5/6, d) 5/6 (nhận dạng hệ; điểm thuộc / không thuộc; hình dạng, đỉnh, diện tích tứ giác; max / min của F).
- `L10_C3` TF_H_01, TF_H_02: ý d) luôn hỏi về chi phí, mỗi ý có ít nhất 3 đúng + 3 sai (`_n3_chi_phi` mở rộng).
- Bản Anh L10_C2 sinh lại từ từ điển `data/i18n/bank/en_L10_C2.json` (bỏ mục và patch cũ của A_02, A_03 cũ, TF_B cũ).
- Bộ chọn câu: khi hết dạng chưa dùng thì đổi đơn vị khác (đã ghi mục 08/10/2026); báo cáo thiếu dạng: nhap/bao_cao_thieu_dang_L10.md.
- Giao diện giáo viên: hộp thoại giữa màn hình khi tải tệp đã bị dọn (không nhảy sang trang JSON); trang "Đề đã tạo" có nút xoá từng đề và "Xoá tất cả" (cần gõ XOA), `history_service.xoa_de_cua_giao_vien`, `POST /gv/de-da-tao/xoa`. Chữ mới đã thêm vào `data/i18n/en_ui.json` (27 đoạn).
- Quản trị: `scripts/xoa_hoc_sinh.py` xoá sạch dữ liệu và tài khoản học sinh đã ra trường, chọn theo khối (và lớp), mặc định chỉ xem trước, `--xoa-that` phải gõ lại số lượng để xác nhận, không động vào giáo viên / quản trị.

## L10_C2 bài toán thực tiễn: 4 tình huống tối ưu (pha chế, thức ăn gia súc, phân xưởng hai máy, đồ uống ăn kiêng) (09/10/2026)
- Theo yêu cầu cô Lan, bốn tình huống thực tiễn của chương 2, mỗi tình huống giữ cấu trúc và ĐỔI SỐ NGẪU NHIÊN (tối ưu luôn duy nhất, tại một đỉnh): 1 pha chế nước giải khát (max, 3 điều kiện ≤), 2 thức ăn gia súc (min, 3 điều kiện dinh dưỡng ≥, chi phí hiển thị triệu đồng), 3 phân xưởng hai máy (max, 2 điều kiện ≤, lãi hiển thị triệu đồng), 4 đồ uống ăn kiêng (min, calo + vitamin A, C ≥, chi phí nghìn đồng).
- Mỗi tình huống có `boi_canh` riêng (`pha_che`, `thuc_an_gia_suc`, `phan_xuong_hai_may`, `do_uong_an_kieng`) nên một đề chỉ có tối đa một câu thực tiễn trong cùng bối cảnh; cùng `Dang` cho mọi dòng của tình huống.
- ID (bắt đầu `L10_C2_`): NB025_MC (A..E cũ + B pha chế, C thức ăn, D phân xưởng, E đồ uống; biến thể _01.. hỏi bất phương trình của từng điều kiện), VD028_MC / VD028_SA mức VD (B, D, F, H: chọn hệ, chọn phương án thoả mãn, giá trị F của một phương án; SA: số đỉnh, giới hạn khi chỉ dùng một loại) và mức VDC (C, E, G, I; `muc_do_dang: VDC`: giá trị tối ưu, số lượng loại thứ nhất / thứ hai ở phương án tối ưu), VD028_TL (B, C, D, E: 2 ý, a) lập hệ, b) F, tìm tối ưu), `TF_C`, `TF_D`, `TF_E`, `TF_F` (mỗi ý ≥ 3 đúng + 3 sai).
- Khung chung `_kb_*` (thức ăn, phân xưởng, đồ uống dùng chung; pha chế có hàm riêng `_pc_*`). Các hàm `def` chỉ gọi khung nên chỉ cần thêm dòng mapping.
- Sàng lọc toàn bộ câu thực tiễn chương 2: không có câu phi thực tế; thêm `boi_canh` cho NB025_MC_A và VD028_TL_A. Lưu ý các đơn vị lạ "trăm nghìn / chục nghìn đồng" trong `_BOI_CANH_SAN_XUAT` chưa đổi.
- Test: `tests/test_l10_c2_pha_che.py` (16), `tests/test_l10_c2_tinh_huong_kb.py` (27): vét lưới số nguyên độc lập để kiểm tối ưu, đáp án MC/SA, đúng/sai TF. Bản Anh sinh lại từ `data/i18n/bank/en_L10_C2.json` (+ một patch "calo" -> "calories").

## L10_C2 VD028: diện tích miền nghiệm là tam giác, hệ 3 bất phương trình có 1 bất phương trình song song Ox/Oy (09/10/2026)
- Luyện tập thêm (`"ngoai_yccd": true`, gắn vào `L10_C2_B4_VD028`; Curriculum ghi `dang_luyen_tap_them` hai nhóm). Hệ gồm hai bất phương trình xiên và MỘT bất phương trình `y ⋈ k` hoặc `x ⋈ k` (ngẫu nhiên song song Ox hoặc Oy); đỉnh nguyên, diện tích nguyên (chọn trước 3 đỉnh rồi mới viết các đường thẳng).
- VD (không tham số): `VD028_MC_J` (_01 diện tích, _02 toạ độ đỉnh không nằm trên đường song song, _03 độ dài cạnh trên đường song song), `VD028_SA_J` (_01 diện tích, _02 tổng các toạ độ ba đỉnh), `VD028_TL_F` (a) toạ độ các đỉnh, b) diện tích).
- VDC (bất phương trình song song chứa tham số m, cho diện tích, tìm m): `VD028_MC_K` (_01 tìm m, _02 tập các giá trị m), `VD028_SA_K` (_01 tìm m, _02 độ dài cạnh trên đường song song), `muc_do_dang: VDC`; `VD028_TL_G` (a) S theo m kèm điều kiện, b) tìm m; ý b mức VDC). Phương trình (m − m0)² = h² có hai nghiệm nhưng chỉ một nghiệm cho tam giác, nghiệm còn lại làm miền nghiệm rỗng.
- Test: `tests/test_l10_c2_dien_tich_tam_giac.py` (9): đọc lại chính hệ trong đề, tự giao các đường thẳng (phân số), tính diện tích bằng công thức đa giác, vét m nguyên để kiểm đáp án. Bản Anh sinh lại từ từ điển.

## Ghi chu quy trinh tu lam ngan hang va ban tieng Anh (09/10/2026)
- Chép chu trình vào `docs/26_CHAY_NHAP_VA_SUA_CAU.md` ("Chu trình tổng", bản Việt) và `docs/28_DA_NGON_NGU.md` ("Chu trình tự làm bản tiếng Anh", bảng lỗi thường gặp, cảnh báo chương chưa dịch). Theo yêu cầu cô Lan: tiếng Anh chỉ làm chương 1, 2 trước, chương 3, 4 làm khi có kinh phí.

## L10_C3 đúng/sai "giải tam giác" phủ cả Bài 5 và Bài 6: MỘT ID TF_T với 15 biến thể (10/10/2026)
- Theo yêu cầu cô Lan: mỗi câu đúng/sai CHƯƠNG 3 phải theo nguyên chương, tức là phủ cả giá trị lượng giác (Bài 5) lẫn hệ thức lượng (Bài 6); mỗi ý có ít nhất 3 phát biểu đúng và 3 phát biểu sai. Các hàm TF_A..TF_S cũ (mỗi hàm chỉ một bài) GIỮ NGUYÊN, chưa gỡ, chờ cô quyết định.
- Cấu trúc chung: a) NB và b) TH dùng giá trị lượng giác (góc bù nhau, hệ thức cơ bản, tính sin/cos/tan còn lại); c) VD và d) VDC dùng hệ thức lượng (định lí côsin, sin, Heron, bán kính, đường cao, trung tuyến, phân giác).
- MỘT ID `L10_C3_TF_T` ("Giải tam giác"), 15 biến thể khác nhau ở cách cho và cách hỏi: `_01`..`_03` biết 2 cạnh + 1 góc (cho bằng cos / sin kèm nhọn-tù / tan); `_04`..`_06` biết 2 góc (số đo độ) + 1 cạnh (AAS, ASA, AAS đỉnh khác; kết quả gần đúng); `_07`..`_09` biết 3 cạnh; `_10`, `_11` biết 1 cạnh, cos B và 1 đường cao (AH / CK); `_12`, `_13` biết 2 cạnh + trung tuyến AM; `_14`, `_15` biết 3 cạnh + phân giác AD (tính qua góc B / góc C). Lúc đầu làm thành 6 ID T..Y, sau gộp lại theo ý cô (tránh nhiều ID mà dạng lặp nhau); ID `L10_C3_TF_A..S` cũ không đổi.
- Mọi biến thể trừ `_04`..`_06` dùng tam giác Heron (cạnh nguyên, diện tích nguyên, không vuông, không quá dẹt) nên mọi sin, cos, S, R, r, h đều hữu tỉ; biến thể trung tuyến (`_12`, `_13`) và phân giác (`_14`, `_15`) có ít tam giác hơn nên ít đề khác nhau hơn (khoảng 16 và 20 bộ cạnh).
- Mapping: 1 dòng `L10_C3_TF_T` (Loai "Đúng sai", yccd "Mô tả được cách giải tam giác."); `tests/test_mot_id_mot_dang.py` cho phép ID này có nhiều hàm.
- Sửa nhỏ: `L10_C3_TF_L_01` ý a không còn hai phát biểu trùng nhau (lấy đủ 6 công thức khác nhau). `L10_C3_TF_C_01` (hàm cô tự viết) vẫn có lúc hai phát biểu sai trùng ở ý b, chưa sửa vì là hàm của cô.
- Test mới `tests/test_l10_c3_tf_giai_tam_giac.py` (125): dựng lại tam giác từ TOẠ ĐỘ, so với engine (S, R, r, cos, sin, h, trung tuyến, phân giác, cos/sin góc tại M, cạnh tính từ đường cao và từ trung tuyến); đọc số liệu trong đề rồi kiểm các phát biểu đúng dạng "cạnh = số nguyên"; đo mỗi ý >= 3 đúng + >= 3 sai.
- Bản mẫu cho cô duyệt: `nhap/TF_C3_giai_tam_giac_mau.txt` (mỗi hàm một đề mẫu, liệt kê toàn bộ phát biểu đúng/sai của từng ý). Chưa có bản tiếng Anh cho chương 3.
- Tinh gọn mã (cùng ngày, theo yêu cầu cô Lan): phần mã 6 dạng TF_T..TF_Y ở cuối `L10_C3.py` rút từ khoảng 790 xuống còn khoảng 650 dòng. Gộp các cặp hàm đối xứng (phân giác qua B / C, cạnh từ đường cao h_a / h_c, góc AMB / AMC, cạnh từ trung tuyến), một bộ khung `_gt_cau` chung cho mọi dạng, bỏ tham số và biến thừa, chú thích 4 mốc NB-TH-VD-VDC còn một dòng. KẾT QUẢ ĐỀ KHÔNG ĐỔI: so 120 đề mẫu (15 hàm x 8 seed) trước và sau, giống từng ký tự; test và bản mẫu `nhap/TF_C3_giai_tam_giac_mau.txt` giữ nguyên.

## L10_C3 trắc nghiệm, trả lời ngắn, tự luận "giải tam giác" theo câu dẫn của TF_T (10/10/2026)
- Theo bảng ID cô Lan đã duyệt (`nhap/MC_SA_TL_C3_de_xuat_ID.md`): cùng câu dẫn với TF_T, chia theo đơn vị kiến thức (NB029, TH030, TH031, TH032, TH033, TH034, TH035, VD032). Mỗi ID là MỘT CÁCH CHO (dạng), các biến thể `_01`.. khác cách cho / cách hỏi: A = 2 cạnh + 1 góc (`_01` cos A, `_02` sin A kèm nhọn/tù, `_03` tan A); B = 2 góc (độ) + 1 cạnh (`_01` AAS BC, `_02` ASA, `_03` AAS AB); C = 3 cạnh (`_01`..`_03` hỏi theo đỉnh A, B, C); D = 1 cạnh, cos B, 1 đường cao (`_01` BC-AH, `_02` AB-CK); E = 2 cạnh + trung tuyến AM; F = 3 cạnh + phân giác AD.
- 60 ID mới, 177 hàm; chữ cái là chữ kế tiếp trong từng (đơn vị, loại), KHÔNG dùng lại chữ cái đã đổi ID (vd TH030_MC_E..G, TH032_MC_J đã chuyển sang VD030, VD032). TH035: cách cho A, B đã có chữ cũ nên thêm biến thể vào chữ cũ (MC_A, MC_B, SA_B, SA_A, TL_A), chỉ cách cho A ở tự luận lấy chữ mới TL_B; cách cho C lấy chữ mới (MC_F, SA_E, TL_C).
- Tự luận đúng 2 ý, ngẫu nhiên các ý khác nhau trong kho của đơn vị; trả lời ngắn: số nguyên, thập phân hữu hạn hoặc nêu yêu cầu làm tròn (bỏ đuôi 0 như mọi SA khác); gần đúng chỉ lấy khi cách làm tròn không sát ranh giới.
- Ngoài yêu cầu cần đạt (trung tuyến, phân giác): cách cho E, F ở TH032 (MC, SA) và VD032 (MC, SA, TL): mapping `ngoai_yccd: true`, ghi_chu "LUYEN TAP THEM - ..."; riêng VD032 E, F thêm `muc_do_dang: "VDC"`. Curriculum TH032 và VD032 thêm hai nhóm `dang_luyen_tap_them` (E, F).
- Mã nguồn: phần cuối `L10_C3.py` (từ dòng `MS_BEGIN`): lớp mỏng `_ms_sinh(loai, don_vi, cach_cho, bien_the, socau, dang)`, dùng lại `_gt_chon`, `_gt_q`, `_gt_chon_med`, `_gu_dung` của TF_T. Đại lượng = (câu hỏi, giá trị, lời giải, các giá trị sai hay gặp); câu = chuỗi đại lượng (bước trung gian ... đại lượng hỏi), lời giải ghép các bước. Chỉnh nhỏ `_gt_q`: bình phương phân số trong dòng tính sin có ngoặc.
- Hai điểm tôi tự chọn (cô xem lại): (1) VD032 cách cho F hỏi diện tích tam giác ABD / ACD (BD, DC từ tính chất phân giác, diện tích từ Heron) để khác TH032 cách cho F (độ dài AD); (2) TH034 cách cho C: `_01` diện tích (Heron), `_02` bán kính nội tiếp r, `_03` một đường cao.
- Test mới `tests/test_l10_c3_mc_sa_tl_giai_tam_giac.py` (181): mỗi hàm đọc số liệu trong đề, dựng lại tam giác từ TOẠ ĐỘ, tự tính đại lượng được hỏi rồi so với đáp án (MC: đúng một phương án đúng, ba phương án sai; SA: đáp số khớp, có yêu cầu làm tròn nếu cần; TL: đúng 2 ý). Chạy sâu hơn: `MS_SEEDS=60 python3 -m pytest tests/test_l10_c3_mc_sa_tl_giai_tam_giac.py`. NB029 kiểm phương án đúng là khẳng định ĐÚNG và ba phương án còn lại SAI theo toạ độ.
- `tests/test_mot_id_mot_dang.py`: cho phép 65 ID mới (nhiều biến thể cùng dạng). `tests/test_tu_luan_nhieu_y.py`: lượt đầu của blueprint chương 3 có thể là VD032 hoặc VD036 (chương 3 giờ có tự luận ở cả hai đơn vị).
- Chưa có bản tiếng Anh cho chương 3 (làm khi có kinh phí). Bản mẫu cô duyệt: `nhap/MC_SA_TL_C3_giai_tam_giac_mau_day_du.md`.

## Sửa lỗi hình Ven chương 1 mất khi xuất Word + chặn lỗi cùng loại (10/10/2026)

Cô Lan báo: câu "Cho $A$ là tập con của tập hợp $E$ … phần gạch sọc minh hoạ cho tập hợp nào" ra dòng "[Hình vẽ: xem bản PDF]" trong file Word, còn PDF thì có hình.
- Nguyên nhân: `_ven_tikz` (`L10_C1.py`) viết `\clip[even odd rule] …`. TikZ cũ (pgf 3.1.9, TeX Live 2021 — VPS, máy ảo) báo "Extra options not allowed for clipping path command" nên `hinh_ve_service.dich_hinh` không dịch được PNG; `word_service._lam_sach` bắt lỗi và thay bằng dòng chữ. Máy cô dùng TeX mới nên PDF vẫn ra hình. Chỉ các hình có vùng gạch sọc nằm NGOÀI một vòng tròn (phần bù, hiệu, "chỉ nằm trong A") bị lỗi; hình chỉ gạch trong vòng tròn không bị.
- Sửa tận gốc: `_ven_tikz` đặt `[even odd rule]` ở `\begin{scope}[even odd rule]` và dùng `\clip` thường (kết quả hình giống hệt, chạy ở mọi bản TikZ). Đã kiểm hình phần bù: trong vòng tròn trắng, ngoài vòng tròn gạch sọc.
- Chặn lỗi cùng loại về sau (`app/services/hinh_ve_service.py`): hàm mới `tuong_thich_tikz` tự đổi `\clip[tuỳ chọn] …` thành `\path[clip,tuỳ chọn] …` ở bước dịch ảnh (mã băm hình `ma_hinh` vẫn tính trên TikZ gốc nên ảnh đã cache không bị dịch lại; hình lỗi trước đây chưa từng được cache nên không cần đổi `PHIEN_BAN`). Thông báo lỗi `HinhVeError` nay ghi lỗi của CẢ HAI phần đầu (đầy đủ và rút gọn), trước đây chỉ ghi lỗi thiếu `tabvar.sty` của phần đầu đầy đủ nên che mất lỗi thật của hình.
- Test mới `tests/test_hinh_ve_tuong_thich_tikz.py`: (1) mã nguồn bộ đề không được viết `\clip[` ; (2) `tuong_thich_tikz` đổi đúng; (3) dịch THẬT các hình Ven chương 1 (NB/TH/VD019) bằng phần đầu rút gọn mô phỏng TeX cũ (bỏ qua nếu máy không có xelatex). `tests/test_ven_bon_muc.py` đọc lại cấu trúc scope theo cách viết mới.

## L10_C3 MC/SA/TL giải tam giác: câu dẫn không nêu dữ kiện không dùng (10/10/2026)

Cô Lan góp ý từ câu `L10_C3_B5_NB029_MC_I` (chỉ hỏi loại góc A mà câu dẫn vẫn cho AB, AC): "không đưa các dữ liệu không sử dụng trong quá trình giải bài vào câu dẫn".
- Rà soát mọi (đơn vị, cách cho) trong phần MC/SA/TL giải tam giác. Câu dẫn nay chỉ nêu dữ kiện lời giải thật sự dùng:
  - cách cho A ở **NB029, TH031, TH030**: chỉ cho một giá trị lượng giác của góc A ("Cho tam giác $ABC$ có $\cos A = …$." / "$\sin A = …$ và góc $A$ là góc nhọn/tù" / "$\tan A = …$"), bỏ AB, AC;
  - cách cho B ở **TH031, TH030**: chỉ cho hai góc, bỏ độ dài cạnh;
  - cách cho D ở **TH034**: chỉ cho một cạnh và đường cao tương ứng (S = ½·a·h_a), bỏ cos B.
  Các dạng còn lại (TH032, TH033, TH034 A/B/C, TH035, VD032) đã dùng hết dữ kiện nên giữ nguyên.
- Code: `_MS_DE_GON` và tham số `dv` của `_ms_ctx`. Các câu dẫn rút gọn không cần tam giác thường (ba cạnh khác nhau) nữa; số câu dẫn khác nhau: NB029 ≈ 36, TH031/TH030 cách A ≈ 65–100, cách B ≈ 100, TH034 cách D ≈ 98 (trước đó TH034-D chỉ 10).
- Mapping: cột `Dang` của các ID này đổi theo (ví dụ "Biết một giá trị lượng giác của góc A: …", "Biết hai góc: …", "Biết một cạnh và đường cao tương ứng: …"), `ghi_chu` thêm "cau dan RUT GON …"; docstring các hàm đổi tương ứng. ID không đổi.
- Test `tests/test_l10_c3_mc_sa_tl_giai_tam_giac.py` (nay 212): đọc được câu dẫn rút gọn (dựng tam giác bất kỳ có góc A đó / hai góc đó / cạnh và đường cao đó) và thêm `test_cau_dan_khong_co_du_kien_thua` kiểm câu dẫn của 31 hàm trên không còn nhắc cạnh / cos B.

## Sửa nhãn hình `L10_C3_B5_NB029_MC_G_01` (11/10/2026)

Cô Lan góp ý: câu dẫn gọi điểm là $M$ nhưng hình vẽ hai vị trí nên đặt tên $N$ không hợp lý. Đổi hai vị trí thành $M_1$, $M_2$ (hoành độ $x_{M_1}$, $x_{M_2}$) trong `_hinh_nua_duong_tron_hai_phia`, câu dẫn nay ghi "hai vị trí có thể có của $M$ là $M_1$ và $M_2$". Lời giải giữ nguyên ($M$ là điểm ứng với góc $\alpha$ nói chung).

## L10_C3 Bài 5: NB029_MC_I viết lại + dạng "từ MỘT giá trị lượng giác tìm MỘT giá trị lượng giác khác" (11/10/2026)

Cô Lan góp ý: câu "cho sin A = 24/25, góc A nhọn, hỏi dấu của sin A" quá lộ liễu; chưa thấy dạng "từ giá trị lượng giác này tìm giá trị lượng giác kia" (chỉ thấy dạng tìm giá trị biểu thức); MC thì cả bốn phương án phải cùng là giá trị của MỘT đại lượng.
- **`L10_C3_B5_NB029_MC_I` viết lại** (2 biến thể, thay cho 3 biến thể cos/sin/tan cũ): `_01` "Cho tam giác $ABC$ nhọn.", `_02` "Cho tam giác $ABC$ có góc $A$ tù." Bốn phương án là dấu của sin, côsin, tang, côtang của CÙNG MỘT góc (A, B hoặc C ngẫu nhiên); hỏi khẳng định đúng hoặc sai (ngẫu nhiên). 24 câu khác nhau mỗi biến thể. Bỏ NB029 khỏi quy tắc "câu dẫn rút gọn" (câu dẫn mới không có dữ kiện số).
- **Đã có sẵn** (không làm lại): TH030_MC_B / SA_A / TL_A (góc $\alpha$: biết sin hoặc cos và khoảng của góc, tìm cos hoặc sin), TH030_MC_H / SA_F (tam giác $ABC$: biết cos A, sin A hoặc tan A, tìm giá trị còn lại). **Còn thiếu** nên bổ sung: tìm tan, cot; biết tan hoặc cot.
- **Bổ sung 12 ID mới ở TH030 (MC_J..M, SA_H..K, TL_B..E), 36 hàm.** Mỗi ID một cách cho của góc $\alpha$ (G cho sin, H cho cos, I cho tan, J cho cot); ba biến thể `_01.._03` là ba giá trị cần tìm (G: cos, tan, cot; H: sin, tan, cot; I: cot, cos, sin; J: tan, sin, cos). Mỗi câu chỉ tìm MỘT giá trị lượng giác; bốn phương án MC cùng là giá trị của đại lượng đó (nhiễu: đổi dấu, nghịch đảo, nhầm hàm). Chỉ cho khoảng của góc khi giá trị cho trước là sin (vì sin luôn dương nên không cho biết nhọn hay tù); cos, tan, cot đã có dấu nên chỉ cho $0^{\circ} < \alpha < 180^{\circ}$ (không nêu dữ kiện thừa). Tự luận gồm hai ý a), b) là hai giá trị khác nhau; ý b) dùng lại kết quả ý a) nếu cần. Số liệu từ các bộ ba Pytago (3-4-5, 5-12-13, 8-15-17, 7-24-25, 20-21-29, 12-35-37, 9-40-41): mỗi cách cho có 28 câu dẫn khác nhau.
- Mức độ: TH030, không ghi chú ngoài YCCĐ (cùng mức với TH030_MC_B / MC_H đã duyệt: dùng sin² + cos² = 1, tan = sin/cos, tan.cot = 1, 1 + tan² = 1/cos²).
- Test: `tests/test_l10_c3_mc_sa_tl_giai_tam_giac.py` (nay 244): `test_nb029` đọc lại bằng tam giác dựng từ toạ độ (nhọn / tù tại A), kiểm đúng / sai và bốn phương án cùng một góc; `test_alpha` dựng $\alpha$ từ giá trị cho trước + khoảng góc rồi tự tính giá trị cần tìm, kiểm MC (bốn phương án, một đúng, không ghép nhiều giá trị), SA, TL. 12 ID mới đã thêm vào `CHO_PHEP_NHIEU_HAM`.

## 11/10/2026 - Phương án nhiễu TH030_MC_D_01 / _02 phải nằm trong miền giá trị

- Lỗi (cô Lan chỉ ra): câu hỏi $(\sin\alpha-\cos\alpha)^2$ mà có phương án nhiễu âm (hoặc $\sin^4\alpha+\cos^4\alpha>1$) → học sinh loại ngay, không cần tính.
- Sửa: thêm hàm `_nhieu_trong_mien(dung, ung, thap, cao, buoc)` trong `L10_C3.py`; mọi phương án nhiễu bị lọc theo miền: $\sin\alpha\cos\alpha\in[-\tfrac12,\tfrac12]$, $(\sin\alpha\pm\cos\alpha)^2\in[0,2]$, $\sin^4\alpha+\cos^4\alpha\in[\tfrac12,1]$. Thiếu thì bù bằng giá trị lệch nhỏ quanh đáp số nhưng vẫn trong miền. Đáp án đúng không đổi.
- Test mới: `tests/test_th030_mc_d_mien_gia_tri.py` (4 phương án khác nhau, đúng 1 đáp án, mọi phương án trong miền).
- Chưa làm (chờ cô duyệt): SA và TL cho dạng sin±cos ↔ sin·cos (cả hai chiều).

## 11/10/2026 - Bổ sung SA và TL cho dạng sin ± cos ↔ sin·cos; đồng bộ bản Anh chương 1; cho phép nhiều hàm cùng ID ở chương 2

- Dạng sin ± cos ↔ sin·cos trước đây chỉ có MC (`TH030_MC_D_01/_02`). Nay có đủ cả hai chiều ở SA và TL (mức độ giữ như MC_D, không ghi chú LUYEN TAP THEM):
  - `L10_C3_B5_TH030_SA_L_01`: biết sinα ± cosα = a (số thập phân) → sinα·cosα. a chọn trong [−1; √2] để góc tồn tại, đáp số thập phân ≤ 4 kí tự.
  - `L10_C3_B5_TH030_SA_M_01/_02/_03`: biết sinα·cosα = p (thập phân) → (sinα+cosα)² / (sinα−cosα)² / sin⁴α+cos⁴α.
  - `L10_C3_B5_TH030_TL_F_01`: biết sinα ± cosα = a (phân số, từ bộ ba Pythagore) → a) sinα·cosα; b) |sinα ∓ cosα| hoặc sin⁴α+cos⁴α (dùng kết quả ý a).
  - `L10_C3_B5_TH030_TL_G_01`: biết sinα·cosα < 0 (góc tù) → a) (sinα−cosα)² rồi b) sinα−cosα (xét dấu: sin>0>cos), hoặc a) (sinα+cosα)² rồi b) sin⁴α+cos⁴α.
  - Mapping: 4 dòng mới; `SA_M` vào `CHO_PHEP_NHIEU_HAM` (ba hàm cùng dạng, khác đại lượng được hỏi).
- Test mới (trong `tests/test_th030_mc_d_mien_gia_tri.py`): với mỗi câu SA/TL, tìm MỌI góc α∈[0°;180°] thoả giả thiết rồi kiểm đáp số của từng ý ở mọi góc đó (bắt luôn lỗi dấu mơ hồ); SA ≤ 4 kí tự.
- Bản Anh chương 1 (`data/python_bank_en/toan10/L10_C1.py`) được dịch lại bằng `scripts/dich_ngan_hang.py dich` vì sửa hình Ven 10/10 làm lệch bản Việt.
- `tests/test_mot_id_mot_dang.py`: cho phép nhiều hàm cùng ID với `L10_C2_B3_NB025_MC_B..E` và `L10_C2_B4_VD028_MC/SA_B..K` (mapping đã mô tả "dạng" là cả kịch bản thực tiễn; các hàm chỉ khác đại lượng được hỏi) - cô Lan duyệt 11/10/2026.

## 12/10/2026 - Giao diện English: "Đánh giá học lực" vẫn là tiếng Việt

- Nguyên nhân: `scripts/i18n_trich_chuoi.py` bỏ chú thích Jinja bằng `\{#.*?#\}`; cấu hình MathJax trong `chat.html` có `{#1}` nên bị tính là mở chú thích, nuốt ~19KB template (cả sidebar). Các chữ "+ Chat mới", "Lịch sử", "Đánh giá học lực", "Về trang chủ" không được trích nên không có trong `data/i18n/en_ui.json` và test `test_moi_chu_trong_template_co_ban_dich` không báo thiếu.
- Sửa: regex chú thích Jinja chỉ khớp `{#` + khoảng trắng; thêm 4 mục vào `en_ui.json` (New chat / History / Back to home / Performance assessment); test mới `test_bo_trich_khong_bo_sot_sidebar_chat`.
- Lưu ý: tiêu đề các cuộc hội thoại trong "Lịch sử" (vd "Tạo đề nhanh: lớp 10, ...") là dữ liệu đã lưu, không phải chữ giao diện nên không tự dịch.

## 12/10/2026 - Chương 2: câu dẫn chỉ chứa dữ kiện dùng để giải; ghi chú miền nghiệm ở câu hình hệ bất phương trình

- Cô Lan: "câu hỏi ko có tiền thì đưa tiền vào làm gì. chỉ đưa dữ liệu có sử dụng để giải bài". Bốn tình huống thực tế (pha chế, thức ăn gia súc, phân xưởng hai máy, đồ uống ăn kiêng) nay dựng câu dẫn bằng `_pc_de(t, dk, gia)` / `t["de_fn"](dk, gia)` (`_de_dung`): `dk` = các điều kiện được dùng, `gia` = có giá / lãi / điểm thưởng hay không.
  - NB025 (bất phương trình của MỘT điều kiện): chỉ còn đúng điều kiện đó (3 số: hệ số x, hệ số y, giới hạn), không có giá / lãi / điểm thưởng / điều kiện khác.
  - Lập hệ, chọn phương án khả thi, số đỉnh, giới hạn khi chỉ dùng một loại: đủ các điều kiện, bỏ giá / lãi / điểm thưởng.
  - Tính chi phí / tiền lãi / điểm thưởng của MỘT phương án cho sẵn (`VD028_MC_B_03`, `MC_x_03`...): chỉ còn giá + phương án, bỏ điều kiện và bỏ "Gọi x, y" (không dùng đến). Dạng này nay rất dễ - cần cô xem lại mức độ.
  - Tối ưu, tự luận, đúng/sai: giữ nguyên câu dẫn đầy đủ.
- Câu hình "Hình bên là biểu diễn miền nghiệm của hệ bất phương trình nào sau đây" (`TH027_MC_A_01`): thêm "(miền nghiệm là phần **không bị gạch**, kể cả bờ nếu bờ vẽ nét liền)" như câu hình nửa mặt phẳng (phần ", kể cả bờ..." chỉ có khi có dấu bằng).
- Sửa lỗi treo bộ sinh: `_kb_mc_vd` (kiểu "pa") lặp vô hạn khi số cặp vi phạm ít hơn 3; nay chọn từ các cặp chưa dùng, thiếu thì sinh lại tình huống. Bản cũ treo ~1/4 lần chạy test.
- Test: `tests/test_l10_c2_du_kien_thua.py` (59 test: không có dữ kiện thừa); `tests/test_l10_c2_pha_che.py` đọc được câu dẫn rút gọn.
- Bản Anh: bổ sung bản dịch các cụm mới vào `data/i18n/bank/en_L10_C2.json`, dịch lại `data/python_bank_en/toan10/L10_C2.py`.
- Còn tồn tại (không do thay đổi này): `tests/test_l10_c2_tinh_huong_kb.py::test_tf_it_nhat_3_dung_3_sai` thỉnh thoảng báo một ý chỉ có 2 mệnh đề đúng hoặc sai (tình huống 2, 3) - bộ sinh đúng/sai cần đảm bảo ít nhất 3 đúng và 3 sai.

## 12/10/2026 - NB023_SA_A_01: F chỉ có dạng ax + by, M là nghiệm nguyên thuộc miền nghiệm

- Cô Lan: (1) F(x; y) chỉ được phép có dạng ax + by; (2) kiểm tra điểm M có nằm trong miền nghiệm không; (3) sau khi có miền nghiệm, chọn ngẫu nhiên nghiệm nguyên trong đó.
- Bản cũ: F = ax + by + c (có hằng số) và M ngẫu nhiên trong [−5; 5]², có khi KHÔNG thuộc miền nghiệm (lời giải còn nói "không thuộc").
- Nay: chọn a, b, c và dấu (≤, ≥, <, >) ngẫu nhiên; liệt kê các điểm nguyên trong [−5; 5]² thoả bất phương trình (miền nghiệm, cần ≥ 10 điểm); chọn ngẫu nhiên M trong đó. Đề: "Cho bất phương trình ax + by ⋚ c. Điểm M là một nghiệm của bất phương trình đã cho. Tính giá trị của F(x; y) = ax + by tại M" (F cùng a, b với vế trái). Lời giải có dòng kiểm tra M thuộc miền nghiệm.
- Mapping `NB023_SA_A` cập nhật mô tả dạng; test mới `tests/test_l10_c2_nb023_sa_a.py` (F đúng dạng ax + by, M thoả bất phương trình, đáp số đúng); bản dịch Anh cập nhật, bỏ một "patch" dịch tay đã hết đối tượng (`patch_L10_C2_2.json`).

## 12/10/2026 - Ô "Ghi nhớ đăng nhập": nhớ email, Google tôn trọng lựa chọn, thêm chú thích

- Cô Lan báo ô "Ghi nhớ đăng nhập" ở màn hình đăng nhập "hình như chưa có tác dụng". Kiểm tra: `POST /login` đã đặt cookie đúng (tick → 7/30 ngày + `sb_ghi_nho=1`; không tick → cookie phiên + `sb_ghi_nho=0`), middleware `lam_moi_cookie_phien` giữ đúng lựa chọn. Cái "thiếu" là: (1) ô này không nhớ email; (2) đăng nhập Google luôn ghi nhớ 7/30 ngày, bỏ qua ô tick; (3) không có chú thích nên không biết ô làm gì.
- `app/templates/auth/login.html`: thêm chú thích "Lưu email và giữ đăng nhập 7 ngày trên thiết bị này."; khi gửi form, nếu tick thì lưu email vào `localStorage` (khóa `nhd_email_ghi_nho`), không tick thì xóa; vào lại trang thì tự điền email và tick sẵn. KHÔNG bao giờ lưu mật khẩu. Bấm nút Google thì ghi lựa chọn vào `sessionStorage` (`nhd_gg_ghi_nho`).
- `app/templates/auth/callback.html`: đọc `nhd_gg_ghi_nho`, gửi `remember` lên `/auth/set-session` (không có → ghi nhớ như cũ, vd. đăng ký bằng Google).
- `app/routers/auth.py`: `SetSessionRequest.remember` (mặc định True); `/auth/set-session` đặt cookie 7/30 ngày hoặc cookie phiên + `sb_ghi_nho` theo lựa chọn; `/logout` xóa thêm `sb_ghi_nho`.
- `data/i18n/en_ui.json`: +1 khóa cho chú thích mới.
- Test mới `tests/test_ghi_nho_dang_nhap.py` (cookie /login có/không tick, Google 3 trường hợp, logout, trang login có chú thích + không lưu mật khẩu); `test_login_loi.py`, `test_i18n.py` vẫn đạt.
- Lưu ý: không tick vẫn có thể "còn đăng nhập" sau khi tắt trình duyệt nếu Chrome/Edge bật "Tiếp tục từ nơi bạn đã dừng" hoặc "Chạy ứng dụng nền" — do trình duyệt giữ cookie phiên, code không can thiệp được.

## 12/10/2026 - Bộ công cụ chuyển sang VPS mới (sao lưu riêng + một nút dựng lại)

- Cô Lan hỏi: VPS hết hạn, mua VPS mới thì lấy nguồn ở đâu; yêu cầu lưu những gì thiếu, ghi chú để tự làm lại, có "nút bấm" đẩy toàn bộ lên VPS mới, và lưu riêng những gì không đưa lên GitHub.
- Nguồn code: GitHub `lantuan/NganHangDe` (kho công khai). Không có trên GitHub: `.env`, file systemd `nganhangde.service`, cấu hình nginx thật, workflow n8n (thư mục `n8n/` đang trống), `output/`, `logs/`.
- Mới: `scripts/sao_luu_rieng.sh` (kéo `.env`, service, nginx, crontab, danh sách tệp chưa có trên GitHub từ VPS về `~/NganHangDe_SaoLuu/<ngày>/`, KHÔNG lên GitHub); `scripts/chuyen_vps.sh` (cài phần mềm, clone, khôi phục `.env`, venv, systemd, nginx, xelatex, đợi DNS, xin HTTPS, kiểm tra); `1_SAO_LUU_VPS.command` và `2_CHUYEN_VPS.command` (bấm đúp trên Mac); `deploy/nganhangde.service` (mẫu, cổng 8000); `.env.example` (chỉ tên biến); `docs/29_CHUYEN_VPS.md` (hướng dẫn từng bước).
- Đã thử bằng `ssh`/`apt`/`systemctl` giả: bản sao lưu đúng cấu trúc, chuyển VPS chạy hết các bước, nhận đúng venv `.venv` từ file service sao lưu; `shellcheck` sạch. CHƯA thử trên VPS thật.
- Còn tồn tại: export workflow n8n vào `n8n/` (làm tay, xem docs/29 mục 4); thay IP cũ trong `docs/14_DEPLOYMENT.md` sau khi chuyển.

## 13/10/2026 - Nút Xoá ngay ở "Đề tạo gần đây" trên trang chính

- Cô Lan báo: phải bấm "Xem tất cả" mới thấy nút Xoá. Trang chính (`/gv`) nay có cột Xoá cho từng đề trong bảng "Đề tạo gần đây", cùng hộp xác nhận giữa màn hình và cùng endpoint `POST /gv/de-da-tao/xoa` như trang "Đề đã tạo".
- Tách hộp xác nhận + script xoá của `teacher/de_da_tao.html` ra `teacher/_hop_xoa_de.html`; hai trang cùng `include` (một nơi sửa duy nhất).
- Chỉ xoá từng đề ở trang chính; nút "Xoá tất cả đề đã tạo" vẫn chỉ có ở trang "Đề đã tạo" (bảng ở trang chính chỉ hiện 5 đề gần nhất, đặt nút xoá hết ở đó dễ bấm nhầm).
- Test mới `tests/test_nut_xoa_de_trang_chinh.py` (3 test).

## 13/10/2026 - Sửa hình "đĩa cổ bị vỡ" (L10_C3 B6 VD036): ba điểm A, B, C phải nằm trên phần đĩa còn nguyên

- Cô Lan báo: hình đĩa cổ bị vỡ vẽ điểm C trên phần bị mất (nét đứt) trong khi đề nói ba điểm lấy trên mép đĩa còn lại.
- Nguyên nhân: `_hinh_duong_tron_ba_diem` (data/python_bank/toan10/L10_C3.py) vẽ cung liền cố định từ 0° đến 250°, còn ba điểm đặt ở 100°, 220°, 330° → điểm 330° rơi vào phần nét đứt.
- Sửa: phần bị mất (nét đứt) nay được tính từ vị trí ba điểm — đặt vào khe rộng nhất giữa hai điểm liền kề, chừa mép 15° mỗi bên; cung còn lại vẽ nét liền, nên A, B, C luôn nằm trên phần nguyên. Hình hồ nước (ho=True) không đổi. Sửa một chỗ, ảnh hưởng mọi dạng đĩa cổ (MC, SA, TL, TF).
- Chưa làm (chờ cô Lan duyệt): vị trí ba điểm vẫn cố định (100°, 220°, 330°), chưa khớp độ dài ba cạnh của từng đề.

## 13/10/2026 - Viết lại câu dẫn dạng `L10_C3_B5_VD031_SA_A_01` (tổng cos / tích tan các góc cách đều)

- Cô Lan báo câu "Tính giá trị của biểu thức $P = 3(\cos 1^\circ + \cdots + \cos 179^\circ) + 2$ (các góc tăng đều $1^\circ$)" đọc không hiểu. Câu dẫn cũ viết cụt, cụm "các góc tăng đều" không nói rõ tổng gồm những góc nào.
- Sửa `L10_C3_B5_VD031_SA_A_01` (cả nhánh cos và nhánh tan): "Cho biểu thức $P = \dots$, trong đó tổng gồm côsin của các góc $1^\circ, 2^\circ, \ldots, 179^\circ$ (hai góc liên tiếp hơn kém nhau $1^\circ$). Tính giá trị của $P$." Số liệu, đáp án, lời giải giữ nguyên.
- Chưa sửa (chờ cô Lan duyệt): cùng cụm "các góc tăng đều" còn ở `L10_C3_B5_VD031_MC_A_01`, `..._MC_A_02` và một dạng tự luận (khoảng dòng 4063).
- (13/10, cô Lan duyệt) Áp dụng cùng cách viết cho 3 dạng còn lại có cụm "các góc tăng đều": `L10_C3_B5_VD031_MC_A_01` (tích tang), `L10_C3_B5_VD031_MC_A_02` (tổng côsin), `L10_C3_B5_TH031_SA_B_02` (tổng bình phương sin/côsin). Câu dẫn mới: "Cho biểu thức …, trong đó tổng/tích gồm … của các góc $a^\circ, b^\circ, \ldots, z^\circ$ (hai góc liên tiếp hơn kém nhau $d^\circ$). …". Số liệu, đáp án, lời giải giữ nguyên; trong `L10_C3.py` không còn cụm "tăng đều".
- (13/10, cô Lan duyệt) `L10_C3_B5_VD031_SA_A_01`, nhánh tổng côsin: (1) chỉ lấy dãy góc có tổng khác 0 (tức dãy từ $d^\circ$ đến $180^\circ$, tổng $= -1$), vì tổng $= 0$ thì $P$ bằng đúng số cộng thêm, hệ số nhân vô tác dụng; (2) lời giải nay nêu rõ các số hạng không ghép được cặp bù (vd. $\cos 90^\circ = 0$, $\cos 180^\circ = -1$) rồi kết luận tổng trong ngoặc. Dạng MC_A_02 giữ nguyên (đã có lời giải đầy đủ). Kiểm tra 259 câu sinh ngẫu nhiên: đáp án khớp tính trực tiếp; 7 dãy góc ($d = 1, 2, 5, 10, 15, 20, 30$).

## 13/10/2026 - Màn hình điểm: bỏ câu lỗi kỹ thuật "Không làm mới được access token" khỏi mắt học sinh

- Cô Lan báo: sau khi nộp bài, học sinh thấy "Chưa đăng được lên Classroom: Không làm mới được access token." — chữ kỹ thuật, học sinh không hiểu và không làm gì được.
- `app/templates/chat/lam_bai.html` (`dangKetQuaLenClassroom`): khi đăng Classroom thất bại, hiện câu cố định "📤 Chưa đăng được lên Classroom lần này (thầy/cô cần kiểm tra lại kết nối Classroom của lớp)." + dòng "Điểm của em vẫn được lưu bình thường, không ảnh hưởng gì."; thông báo chi tiết từ máy chủ chỉ ghi vào console trình duyệt (`console.warn`) để giáo viên soi khi cần. Mọi câu lỗi máy chủ trả về (chưa kết nối Classroom, chưa có mã lớp, Google từ chối, không làm mới được token) đều là việc phía giáo viên nên dùng chung một câu.
- `data/i18n/en_ui.json`: +1 khóa cho câu mới. `test_i18n.py` và các test trang làm bài vẫn đạt.
- Nguyên nhân gốc chưa xử lý: máy chủ không làm mới được token Classroom của lớp (thường do refresh token hết hạn/bị thu hồi — vd. ứng dụng OAuth Google đang ở chế độ "Testing" thì token hết hạn sau 7 ngày). Cách khắc phục: giáo viên vào `/gv/classroom/connect` kết nối lại; xem log `LOI LAM MOI ACCESS TOKEN` trên VPS để biết lý do chính xác.

## 13/10/2026 - Hình "hồ nước hình tròn" (L10_C3 B6 VD036): vẽ góc BAC và tỉ lệ AB : AC đúng số liệu

- Cô Lan báo: đề cho $\widehat{BAC} = 125^\circ$ nhưng hình vẽ góc không đúng.
- Nguyên nhân: `_goc_ve_ho(A)` coi cung $BC$ không chứa $A$ là $360^\circ - 2A$ (thực ra đó là cung CHỨA $A$) và đặt $A$ chính giữa, nên $B$, $C$ nằm sai chỗ và $AB = AC$ trên hình dù đề cho $AB \neq AC$.
- Sửa: `_goc_ve_ho(A, AB, AC)` tính góc $B$, $C$ của tam giác rồi đặt $A$, $B$, $C$ theo góc nội tiếp (cung $AB = 2C$, cung $AC = 2B$, cung $BC$ không chứa $A$ $= 2A$). Hình nay có $\widehat{BAC}$ đúng bằng $A$ và $AB : AC$ đúng như đề. Cả 6 chỗ gọi (MC, SA, TL, TF) đã đổi theo.
- Kiểm tra: 162 hình hồ sinh ngẫu nhiên, đo lại từ toạ độ TikZ: góc $BAC$ lệch dưới $0{,}3^\circ$ và tỉ lệ $AB : AC$ lệch dưới $0{,}01$ so với đề.
- Còn mở: hình "đĩa cổ bị vỡ" vẫn đặt ba điểm ở góc cố định (100°, 220°, 330°), chưa khớp ba cạnh của từng đề — chờ cô Lan duyệt.

## 13/10/2026 - Bài Cổng Trời (L10_C3 B6 VD036 / TF_I_01): đường chéo cho sẵn có thể là BD hoặc AC

- Cô Lan yêu cầu: giữ khung ABCD "lỏng" (mỗi cạnh xê dịch ±1 km như trước), chỉ đổi dữ kiện đường chéo cho sẵn từ BD sang AC; giữ NGUYÊN các dạng câu hỏi, không thêm câu mới, không dữ kiện góc, không phần cảm xúc.
- `L10_C3.py`: `_bo_cong_troi(ph)` (ph = "BD" hoặc "AC"; AC suy ra từ hình thật ≈ 17,8 ≈ 18 km, bốn cạnh gốc (11, 15, 18, 10, 20) theo vai trò, cùng ràng buộc lồi/không dẹt/diện tích 171±15). `_dich_ten_ct(ph)` đổi tên đỉnh theo vai trò về tên thật (ABD→ACD, BCD→ABC, góc giữ đỉnh ở giữa). `_hinh_cong_troi_ph(ph, ...)` vẽ hình theo tên thật cho cả hai trường hợp. Bốn hàm `L10_C3_TF_I_01`, `L10_C3_B6_VD036_MC_J_01`, `..._SA_L_01`, `..._TL_I_01` chọn ngẫu nhiên BD/AC (khoảng 50/50), giữ nguyên câu hỏi.
- Kiểm tra: 385 test chương 3, hình vẽ, i18n đạt; sinh 200 đề mỗi dạng, cả hai trường hợp BD/AC đều xuất hiện, hình AC vẽ đúng chữ cái.

## 13/10/2026 - Bài toán thực tiễn gắn với đường Trường Sơn (L10_C3, VD036): 5 bối cảnh = 5 biến thể của cùng một dạng

- Cô Lan: ra ở MC, SA, TL, mức VD và VDC; các đề thực tế là BIẾN THỂ của cùng một dạng trong ID (chọn bối cảnh này thì không chọn bối cảnh kia); một đề không ra cùng một dữ kiện. Số liệu thật chỉ ở phần dẫn (báo chí), mọi số đo trong đề là giả sử; không dùng dữ kiện góc đo bằng Google Maps; câu cảm thán nằm ở phần dẫn, phần học sinh làm chỉ có toán. Bỏ bài "đo độ cao bằng hai điểm quan sát" (không có chứng thực bộ đội làm việc này).
- ID mới (mỗi ID có `_01.._05` = 5 bối cảnh): `L10_C3_B6_VD036_MC_U` (hỏi như ý a, VD), `MC_V` (hỏi như ý b, `muc_do_dang` VDC), `SA_W` (VD), `SA_X` (VDC), `TL_N` (ý a VD + ý b VDC). Tất cả cùng "Dang" và `boi_canh: "truong_son"` nên một đề chỉ ra tối đa một bài Trường Sơn. Đã thêm vào `CHO_PHEP_NHIEU_HAM`.
- Năm bối cảnh (`_01.._05`): trạm bơm tiếp sức vượt đèo (a: số trạm, b: độ dài tối thiểu ống AC = H / sin α); bản đồ cố ý dịch vị trí >= 10 km (a: OK' bằng côsin, b: góc KOK' bằng sin); tổ khảo sát đi theo phương vị (a: AC bằng côsin, b: phương vị của AC); kéo ống vòng sau trận đánh phá (a: AB, b: số mét ống kéo thêm); rừng cháy sau trận B-52 ở suối Ra Vơ (a: diện tích Heron, b: đường ngắn nhất từ A ra ống BC = đường cao).
- `L10_C3.py`: `_ts_bom`, `_ts_ban_do`, `_ts_phuong_vi`, `_ts_ong_vong`, `_ts_rung_chay` (mỗi hàm sinh số liệu, hình TikZ theo đúng số liệu, lời giải, nhiễu theo lỗi hay gặp) + `_ts_mc_sa`, `_ts_tl` + 25 hàm mỏng; mapping +5 dòng trong `data/mapping/toan10/L10_C3.json`.
- Test: `tests/test_l10_c3_truong_son.py` (17 test: đọc số trong đề, tự tính lại bằng toạ độ, so với SA / MC / TL; mapping; mỗi đề tối đa một bài Trường Sơn).

## 13/10/2026 - Phần dẫn bài Trường Sơn: "huyền thoại trong huyền thoại", sứ mệnh, hy sinh, trân trọng hoà bình

- Cô Lan: câu dẫn thêm ý đường Trường Sơn là con đường huyền thoại, đường ống xăng dầu là "huyền thoại trong huyền thoại" (tìm xác thực), nêu sứ mệnh lịch sử, tầm quan trọng, hy sinh, để học sinh yêu dân tộc và trân trọng hoà bình.
- Nguồn xác thực: lời Tư lệnh (Trung tướng) Đồng Sỹ Nguyên "Nếu đường Trường Sơn là huyền thoại thì đường ống xăng dầu là huyền thoại trong huyền thoại đó"; "hàng trăm cán bộ, chiến sĩ đã ngã xuống"; xăng dầu phục vụ Chiến dịch Đường 9 - Nam Lào và Chiến dịch Hồ Chí Minh: Hiệp hội Xăng dầu Việt Nam (VINPA), bài "Đường ống xăng dầu Trường Sơn - một dòng sông mang lửa" (lời kể Thiếu tướng Hồ Sỹ Hậu). Đường Trường Sơn gần 20 000 km, 1959-1975, lời Đại tướng Võ Nguyên Giáp "một trong những nhân tố chiến lược có ý nghĩa quyết định": Báo Pháp Luật Việt Nam 18/5/2009 (diễn văn kỉ niệm 50 năm Bộ đội Trường Sơn).
- `L10_C3.py`: hằng `_TS_DAN_ONG` (bối cảnh 1, 3, 4, 5) và `_TS_DAN_DUONG` (bối cảnh 2, bản đồ) đặt ở đầu phần dẫn; đã bỏ mốc "6/1968 - 2/1975" ở bối cảnh trạm bơm (các nguồn ghi mốc khác nhau) và thay bằng "từ cuối năm 1968 đến năm 1975". Chỉ là chữ trong phần dẫn, không phải dữ kiện để tính. Test liên quan đạt (276).

## 13/10/2026 - Pác Bó: hành trình về nước của Bác (L10_C3, VD036): 2 biến thể của cùng một dạng

- Cô Lan chọn Pác Bó (thơ cách mạng, địa danh lịch sử) và gửi toạ độ: mốc 675 (cạnh mốc 108 cũ) 22,991135; 106,047854 - hang Cốc Bó 22,9875; 106,0503 - lán Khuổi Nặm 22,9841; 106,0435. Khoảng cách THẬT tính bằng haversine: AB (mốc 108 - hang Cốc Bó) = 475 m, BC (hang Cốc Bó - lán Khuổi Nặm) = 792 m, CA (lán Khuổi Nặm - mốc 108) = 900 m. Đề giữ khung "lỏng": mỗi cạnh làm tròn chục mét (480, 790, 900) rồi xê dịch -10, 0, +10 m; không dữ kiện góc.
- Phần dẫn chung (có nguồn: Báo Nhân Dân 30/1/2025 - Bác về nước 28/1/1941 cùng 5 đồng chí qua mốc 108, Hội nghị Trung ương 8 họp 10-19/5/1941 tại Pác Bó): nêu tự hào về Bác, về một vùng đất nhỏ bé nhưng đầy ý nghĩa lịch sử.
- ID mới (mỗi ID có `_01`, `_02`): `MC_W` (hỏi như ý a, VD), `MC_X` (như ý b, VDC), `SA_Y` (VD), `SA_Z` (VDC), `TL_O` (ý a VD + ý b VDC). Cùng "Dang", `boi_canh: "pac_bo"`, đã thêm vào `CHO_PHEP_NHIEU_HAM`. `_01`: a) diện tích tam giác (Heron, héc-ta); b) khoảng cách ngắn nhất từ hang Cốc Bó đến đường thẳng nối mốc 108 và lán Khuổi Nặm (đường cao). `_02`: a) góc lớn nhất (hệ quả côsin); b) khoảng cách từ hang Cốc Bó đến trung điểm M của AC (trung tuyến).
- `L10_C3.py`: `_PB_DAN`, `_pb_bo`, `_pb_hinh`, `_pb_de`, `_pb_1`, `_pb_2`, `_pb_mc_sa`, `_pb_tl` + 15 hàm mỏng; mapping +5 dòng. Test: `tests/test_l10_c3_pac_bo.py` (đọc ba cạnh trong đề, dựng tam giác bằng toạ độ, tự tính lại; kiểm khoảng cách thật từ toạ độ).
- CHƯA dùng: toạ độ Km 0 đường Hồ Chí Minh cô gửi (19,011681; 105,253018) nằm cách khu di tích Pác Bó khoảng 450 km nên không phải Km 0 ở Pác Bó (Báo Nhân Dân ghi Km 0 ở khu di tích); chờ cô lấy lại toạ độ chuột phải trên cột mốc Km 0 ở Pác Bó. Hang Cốc Bó (22,9875; 106,0503) cô ghi là "xấp xỉ vị trí cửa hang" nên cần kiểm lại trên Google Maps.

## 13/10/2026 - GỠ bài Pác Bó khỏi ngân hàng (chưa kiểm chứng được toạ độ)

- Cô Lan: cái nào không kiểm chứng được thì phải bỏ qua. Toạ độ hang Cốc Bó (22,9875; 106,0503, cô ghi "xấp xỉ vị trí cửa hang") và lán Khuổi Nặm (22,9841; 106,0435) không kiểm chứng được bằng nguồn nào ở đây (các bài báo không ghi toạ độ, không tra được bản đồ); toạ độ Km 0 (19,011681; 105,253018) cách Pác Bó khoảng 450 km nên sai.
- Đã gỡ khỏi `data/python_bank/toan10/L10_C3.py` khối Pác Bó (15 hàm `L10_C3_B6_VD036_{MC_W,MC_X,SA_Y,SA_Z,TL_O}_0{1,2}`), 5 dòng mapping `boi_canh: "pac_bo"` và 5 ID trong `CHO_PHEP_NHIEU_HAM`. Mã và test cất ở `nhap/pac_bo_cho_kiem_toa_do.py`, `nhap/test_l10_c3_pac_bo_cho_kiem_toa_do.py` để dán lại khi có toạ độ chuẩn (mặc định 3 điểm mốc 108, hang Cốc Bó, lán Khuổi Nặm). Ngân hàng trở về như trước bài Pác Bó (414 test chương 3, ID, bối cảnh đạt).
- Câu dẫn cần sửa khi dùng lại: bỏ ý "hoạch định đường lối" (chưa kiểm chứng), đổi "dưới chân núi Các Mác" thành "trong khu vực núi Các Mác" (theo Wikipedia).

## 13/10/2026 (tối) - Bài Pác Bó trở lại ngân hàng với toạ độ đã kiểm chứng (cô Lan duyệt)

- Cô Lan gửi ảnh Google Maps có Plus Code: Km 0 đường Hồ Chí Minh `X3H2+4F8`, Khu di tích `X3H2+44X`, lán Khuổi Nặm `X2MV+9PF` (tiền tố khu vực `7PJ8`). Giải mã Plus Code: Km 0 = 22,97779; 106,05120; lán Khuổi Nặm = 22,98344; 106,04430 (các toạ độ gõ tay trước đó lệch 80-400 m nên bỏ). Hang Cốc Bó dùng 22,98728; 106,05027 (showcaves.com, lệch toạ độ cô gửi ~25 m). Mốc 675 bỏ vì chưa có nguồn.
- Tam giác thật: A = Km 0, B = hang Cốc Bó, C = lán Khuổi Nặm; AB ≈ 1060 m, BC ≈ 750 m, CA ≈ 950 m (haversine, đường chim bay), khung lỏng ±10 m.
- Thêm vào `L10_C3.py` (trước mục ĐÚNG/SAI GIẢI TAM GIÁC): `L10_C3_B6_VD036_MC_W/MC_X/SA_Y/SA_Z/TL_O` (mỗi ID 2 biến thể `_01`, `_02`): _01 = diện tích Heron (ha) + khoảng cách ngắn nhất từ B đến AC; _02 = góc lớn nhất (góc C) + trung tuyến BM. Mapping `boi_canh: "pac_bo"`, a) VD, b) VDC; 5 ID đã vào `CHO_PHEP_NHIEU_HAM`.
- Phần dẫn (đều có nguồn): Bác về nước 28/1/1941 qua mốc 108 sau 30 năm; ở hang Cốc Bó bên suối Lê-nin; bài thơ *Tức cảnh Pác Bó* (tháng 2/1941, thất ngôn tứ tuyệt); Hội nghị Trung ương 8 (10-19/5/1941) tại lán Khuổi Nặm, thành lập Mặt trận Việt Minh; Km 0 đường Hồ Chí Minh đặt ở Pác Bó. KHÔNG chép lời thơ: hằng `_PB_THO` (đầu khối) để trống, cô dán câu thơ muốn trích vào đó.
- Test mới `tests/test_l10_c3_pac_bo.py` (giải mã Plus Code bằng bộ giải tự viết, kiểm với ví dụ chuẩn của đặc tả; dựng tam giác bằng toạ độ để tính lại đáp số SA/MC/TL; kiểm khoảng cách thật 1060/750/950; mapping).
- Dọn: `nhap/pac_bo_cu_kiem_thu.py` (test cũ, toạ độ cũ) và `nhap/pac_bo_cho_kiem_toa_do.py`, `nhap/pac_bo_block_moi.py`, `nhap/pb_mau_ra.tex` là file nháp, cô xoá được.

## 13/10/2026 (khuya) - Bài Pác Bó nâng từ tam giác lên TỨ GIÁC, 4 trong 5 địa danh (cô Lan duyệt)

- Cô Lan gửi thêm Plus Code mốc 675 (= mốc 108 cũ, `X3H3+P8`, ô ~14 m) và liên kết Google Maps "suối Lê Nin" (ghim ở 22,97267; 106,04680 - lấy từ địa chỉ chuyển hướng của liên kết; ghim là MỘT điểm trên dòng suối, cách hang Cốc Bó ~1,7 km, nên đề ghi "một điểm trên suối Lê-nin"). Năm địa danh: Km 0, hang Cốc Bó, lán Khuổi Nặm, mốc 675, suối Lê-nin.
- Thay khối tam giác trong `L10_C3.py` bằng khối tứ giác (cùng 5 ID `VD036_MC_W/MC_X/SA_Y/SA_Z/TL_O`, 2 biến thể `_01`, `_02`): mỗi đề chọn ngẫu nhiên một trong 3 bộ bốn địa danh tạo tứ giác LỒI (hai bộ còn lại lõm nên bỏ), nhãn A, B, C, D quay vòng; cho 4 cạnh và đường chéo AC (khung lỏng ±10 m, BD giữ trong 12 m so với khoảng cách thật).
  - `_01`: a) diện tích tứ giác (hai tam giác, Heron, ha) - VD; b) khoảng cách giữa B và D (hai côsin, cộng góc, côsin) - VDC.
  - `_02`: a) góc ABC (côsin) - VD; b) khoảng cách từ D đến đường thẳng AB (hai côsin, cộng góc, sin) - VDC.
- Toạ độ năm địa danh nằm trong `_PB_TOA_DO` (có chú thích nguồn). `tests/test_l10_c3_pac_bo.py` được viết lại: giải mã Plus Code độc lập, dựng tứ giác bằng toạ độ để tính lại đáp số, so từng số đo trong đề với khoảng cách thật của ĐÚNG bốn địa danh nêu tên (lệch ≤ 15 m), kiểm tứ giác lồi, ba bộ đều xuất hiện, mapping, dẫn.
- Bản tam giác cũ còn ở `nhap/pac_bo_block_moi.py` (file nháp, cô xoá được cùng `nhap/pac_bo_tu_giac.py`, `nhap/pb_mau_ra.tex`).

## 13/10/2026 (khuya, lần 2) - Pác Bó tứ giác: câu hỏi chọn NGẪU NHIÊN, có câu tìm diện tích (cô Lan yêu cầu)

- Mỗi ID `VD036_MC_W/MC_X/SA_Y/SA_Z/TL_O` nay chỉ còn MỘT hàm `_01` (bỏ `_02`), mỗi lần sinh chọn ngẫu nhiên câu hỏi: ý a) (VD) = diện tích tứ giác HOẶC góc ABC; ý b) (VDC) = BD HOẶC khoảng cách từ D đến AB HOẶC diện tích tam giác ABD (thêm để câu VDC cũng có thể hỏi diện tích). Bỏ 5 ID khỏi `CHO_PHEP_NHIEU_HAM` (mỗi ID một hàm).
- `tests/test_l10_c3_pac_bo.py` nhận dạng câu hỏi trong đề rồi tính lại bằng toạ độ để so (SA, MC, TL, 120 seed mỗi loại) + test bắt buộc câu hỏi diện tích xuất hiện ở cả ý a) lẫn ý b).

## 13/10/2026 (khuya, lần 3) - Công viên Lê Thị Riêng: HAI biến thể của dạng Cổng Trời (cô Lan duyệt)

- Sự kiện năm nay (quy tập hài cốt liệt sĩ tại Công viên Văn hóa Lê Thị Riêng, lễ viếng - truy điệu - an táng 14/10/2026). Theo ý cô: đây là CÙNG MỘT DẠNG "tính diện tích vùng đất thực tế từ các cạnh" với Cổng Trời, chỉ khác cách hỏi, nên KHÔNG tạo chữ cái dạng mới mà thêm biến thể vào chính `L10_C3_B6_VD036_MC_J`, `SA_L`, `TL_I` (mỗi ID thêm `_02`, `_03`; `_01` vẫn là Cổng Trời).
  - `_02`: tìm diện tích CÔNG VIÊN (đáp số ha, làm tròn 1 chữ số thập phân; dẫn nêu ba khu vực rãnh mộ chỉ khoảng 2 500 m²).
  - `_03`: tìm diện tích KHU VỰC rãnh mộ - mỗi câu ngẫu nhiên một trong bốn khu vực (Khu vực 1 ≈ 800 m², Khu vực 2 ≈ 1 200 m², Khu vực 3 ≈ 500 m², khu vực tìm kiếm mở rộng ≈ 5 800 m²; đáp số m²; dẫn nêu công viên khoảng 7,5 ha).
  - Tứ giác ABCD chia bởi BD, Heron hai lần; SỐ ĐO CÁC CẠNH LÀ GIẢ ĐỊNH (đề ghi rõ), chọn ngẫu nhiên sao cho diện tích lệch số thật ≤ 3%, tứ giác lồi, góc nhỏ nhất ≥ 15°. Đề không nêu diện tích của chính đối tượng được hỏi. TL: a) (VD) diện tích một tam giác, b) (VDC) diện tích cả vùng.
- Số liệu thật dùng trong đề (chỉ những điều đã kiểm chứng): Tết Mậu Thân 1968, bắt đầu quy tập 6/7/2026, 731 bộ hài cốt đến 11/10/2026, ước tính hơn 900 liệt sĩ, lễ viếng - truy điệu - an táng 14/10/2026; diện tích các khu vực và công viên theo sơ đồ cô gửi (công viên ghi ≈ 75 000 m², báo ghi ≈ 8 ha). Nguồn của sơ đồ: cô Lan cho biết tên nguồn để ghi vào đây. Không dùng toạ độ, không nêu tên phường (chưa kiểm chứng).
- `L10_C3.py`: `_hinh_cong_troi` thêm tham số `don_vi` (mặc định "km", Cổng Trời không đổi; Lê Thị Riêng ghi "m"). Khối mới đặt trước mục "BÀI TOÁN THỰC TIỄN GẮN VỚI ĐƯỜNG TRƯỜNG SƠN".
- Mapping 3 dòng giữ cùng `Dang` (đã viết lại bao cả Cổng Trời và Lê Thị Riêng), `boi_canh` vẫn `cong_troi` (một đề chỉ có tối đa một câu thuộc dạng này). 3 ID thêm vào `CHO_PHEP_NHIEU_HAM`.
- Test mới `tests/test_l10_c3_le_thi_rieng.py` (tính lại diện tích từ toạ độ dựng theo 5 số đo trong đề, so SA/MC/TL, diện tích sát số thật, đề không lộ đáp số, 4 phương án khác nhau, cả bốn khu vực xuất hiện, hình ghi m, Cổng Trời vẫn km, mapping).

## 13/10/2026 (khuya, lần 4) - Pác Bó gộp vào CÙNG DẠNG diện tích; nguồn sơ đồ Lê Thị Riêng (cô Lan chốt)

- Nguồn sơ đồ diện tích các khu vực / công viên Lê Thị Riêng: Cổng thông tin Chính phủ (baochinhphu.vn), bài "Thông tin mới về việc tìm kiếm, xác định rãnh mộ tập thể liệt sĩ tại Công viên Lê Thị Riêng": https://baochinhphu.vn/thong-tin-moi-ve-viec-tim-kiem-xac-dinh-ranh-mo-tap-the-liet-si-tai-cong-vien-le-thi-rieng-102260703163252822.htm
- Cô Lan: đề thực tế chỉ tính chiều dài trên bản đồ, KHÔNG tính góc tam giác; diện tích Pác Bó cũng từ các cạnh nên cùng một dạng với Cổng Trời và Lê Thị Riêng. Đã làm:
  - Pác Bó thành biến thể `_04` của `L10_C3_B6_VD036_MC_J`, `SA_L`, `TL_I` (hỏi diện tích tứ giác ABCD bằng Heron hai lần, đáp số ha; TL: a) diện tích một tam giác ABC hoặc ACD, b) cả tứ giác). Bốn địa danh, số đo, khung ±10 m giữ nguyên như bản đã duyệt.
  - GỠ 5 ID riêng `VD036_MC_W`, `MC_X`, `SA_Y`, `SA_Z`, `TL_O` (hàm, dòng mapping, `boi_canh: "pac_bo"`) và các câu hỏi góc / khoảng cách / diện tích tam giác ABD. Bản cũ cất ở `nhap/pac_bo_nhieu_cau_hoi_cu.py` (file nháp, cô xoá được).
  - Từ nay MC_J / SA_L / TL_I có: `_01` Cổng Trời, `_02` công viên Lê Thị Riêng, `_03` khu vực rãnh mộ, `_04` Pác Bó; `Dang` của 3 dòng bao cả bốn; `boi_canh` vẫn `cong_troi` (một đề tối đa một câu dạng này).
  - `tests/test_l10_c3_pac_bo.py` viết lại cho `_04` (tính lại diện tích từ toạ độ, đề không có góc, số đo khớp khoảng cách thật ≤ 15 m, ba bộ tứ giác xuất hiện, mapping không còn ID Pác Bó riêng).

## 13/10/2026 (đêm) - Lời dẫn phần chỉ có 1 câu; tự luận hiển thị "Bài" (cô Lan yêu cầu)

- `exam_assembler_service.py`: phần chỉ có MỘT câu không còn ghi "từ câu 1 đến câu 1" / "từ bài 1 đến bài 1" mà ghi "Thí sinh trả lời câu 1." (Trắc nghiệm thêm "Thí sinh chỉ chọn một phương án."; Đúng/Sai: "Trong mỗi ý a), b), c), d), thí sinh chọn đúng hoặc sai."; Tự luận: "Thí sinh trình bày tự luận bài 1."). Bản tiếng Anh: "Answer question 1." / "Write out the full solution for problem 1.". Phần nhiều câu giữ nguyên "từ ... đến ...". Word đọc lời dẫn từ chính tệp .tex nên tự khớp, không cần sửa riêng.
- Tự luận dùng môi trường `bt` thay `ex` ở bước ghép đề cuối (`_ghep_4_phan`): ex_test in "Bài 1." (tiếng Anh "Problem 1."), `\setcounter{bt}{0}` đầu phần IV. Ngân hàng, bộ phân tích đáp án, `tu_luan_hai_y` vẫn thấy `\begin{ex}` như cũ (chỉ đổi ở tệp .tex ghép cuối).
- `data/config/ex_test.sty` và `ex_test_en.sty`: thêm `\newtheorem{bt}{\namebt}` (gói trong repo chưa định nghĩa `bt`; `\namebt` = "Bài" / "Problem" đã có sẵn). Đã biên dịch thử cả hai tuỳ chọn `[dethi]` và `[loigiai]`: "Bài 1.", lời giải ẩn/hiện đúng.
- `word_service.py` (`_CAU`) và `answer_parser_service.py` nhận cả khối `bt`. Test mới trong `tests/test_cau_truc_de.py`.

## 13/10/2026 (đêm, lần 2) - ID hàm sinh câu ghi vào dòng chú thích sau \begin{ex} / \begin{bt} (cô Lan yêu cầu)

- `generator_service.call_generator` thay dấu `?` trong `\begin{ex}%%[?]` bằng TÊN HÀM đã sinh ra câu đó (có số biến thể), ví dụ `\begin{ex}%%[L10_C3_B6_VD036_MC_J_02]`. Tự luận: `\begin{bt}%%[L10_C3_B6_VD036_TL_I_03]` (ID đi theo qua bước đổi `ex` -> `bt` khi ghép đề). Là chú thích LaTeX nên không hiện trong PDF; khối chưa có dòng chú thích thì được thêm vào.
- `answer_parser_service.trich_de_bai` bỏ dòng `%%[...]` với bất kỳ nội dung (trước chỉ bỏ `%%[?]`) để trang làm bài trên web không lẫn ID vào đề.
- Test mới `tests/test_gan_id_vao_khoi.py` (ID đúng tên hàm cho MC_J / SA_L / TL_I, tự luận `bt` giữ ID, web vẫn cắt đúng đề bài).

## 13/10/2026 (đêm, lần 3) - Dạng mới "Vầng trăng kháng chiến" (Cảnh khuya, Rằm tháng Giêng) (cô Lan duyệt)

- Một DẠNG MỚI, hai biến thể, dùng các chữ cái đã trống sau khi gỡ Pác Bó: `L10_C3_B6_VD036_MC_W`, `SA_Y`, `TL_O` (mapping `boi_canh: "trang_viet_bac"`, mỗi đề tối đa một câu thuộc bối cảnh này; 3 ID đã vào `CHO_PHEP_NHIEU_HAM`).
  - `_01`: tính ĐƯỜNG KÍNH MẶT TRĂNG từ khoảng cách Trái Đất - Mặt Trăng d (ngẫu nhiên từ 363 300 đến 405 500 km, bước 100) và góc nhìn θ (tính từ đường kính thật 3 476 km, làm tròn 0,01 độ): tam giác cân, nửa góc, AB = 2d·sin(θ/2); đáp số làm tròn hàng chục km. TL: a) đường kính, b) góc nhìn khi Mặt Trăng ở khoảng cách khác (dùng kết quả a).
  - `_02`: tính CHIỀU CAO CÂY CỔ THỤ từ bóng trăng đổ trên sườn đồi dốc (định lí sin; α, β, độ dài bóng là số đo GIẢ SỬ, ghi rõ trong đề). TL: a) chiều cao AB, b) khoảng cách từ ngọn cây đến đầu bóng BC.
- Số liệu thật (đã kiểm chứng): khoảng cách trung bình 384 400 km, cận điểm 363 300 km, viễn điểm 405 500 km, đường kính ≈ 3 474-3 476 km (bảng số liệu Mặt Trăng của NASA qua sites.uni.edu, space.fm). Đề không nêu đường kính thật (là đáp số). Hình sơ đồ ghi "không đúng tỉ lệ" (góc thật chỉ khoảng nửa độ).
- Phần dẫn: hai bài thơ viết thời kháng chiến chống Pháp ở chiến khu Việt Bắc (theo cô Lan; luatminhkhue.vn ghi Cảnh khuya 1947 ở Việt Bắc, Rằm tháng Giêng đêm rằm năm Mậu Tý 1948, các nguồn không thống nhất nên KHÔNG ghi năm), không chép lời thơ.
- Test mới `tests/test_l10_c3_trang_viet_bac.py` (tính lại bằng định lí côsin và bằng toạ độ giao điểm tia sáng - mặt dốc, đường kính nằm trong khoảng thực tế, dẫn không có năm, mapping). `tests/test_l10_c3_pac_bo.py` bỏ ý "không còn ID W/Y/O" vì các chữ cái này đã dùng lại.

## 13/10/2026 (đêm, lần 4) - Dạng vầng trăng đổi sang bài thơ "Đồng chí"; bỏ "Địa dư nước ta"; khe dán thơ (cô Lan chốt)

- Cô Lan: không tìm ra bài thơ "Cảnh khuya"/"Rằm tháng Giêng" để dùng, đổi sang bài thơ của người lính (hình ảnh vầng trăng nơi đầu mũi súng, bài \textit{Đồng chí} của Chính Hữu); ý chính: chiến tranh khốc liệt nhưng người lính Cụ Hồ vẫn yêu đời, yêu thiên nhiên. Bỏ bài "Địa dư nước ta" (nước ta không phải hình tứ giác; tứ giác bốn cực diện tích gấp đôi lãnh thổ thật).
- Phần dẫn dạng `L10_C3_B6_VD036_MC_W / SA_Y / TL_O` (`_01` đường kính Mặt Trăng, `_02` cây cổ thụ trên sườn đồi) viết lại: Đồng chí (Chính Hữu) viết đầu năm 1948, sau chiến dịch Việt Bắc thu đông 1947, ca ngợi tình đồng đội trong kháng chiến chống Pháp (hoatieu.vn, luatminhkhue.vn); thêm ý khốc liệt - yêu đời - yêu thiên nhiên. `boi_canh` đổi `trang_viet_bac` -> `trang_dong_chi`; mapping `Dang` / `ghi_chu` cập nhật.
- KHÔNG chép lời thơ vào mã (Claude không chép thơ): thêm hằng `_TR_THO` (bài Đồng chí) và dùng hằng `_PB_THO` có sẵn (bài Tức cảnh Pác Bó). Cô dán các câu thơ vào hằng; nhiều dòng được, các khổ cách nhau MỘT DÒNG TRỐNG; hàm `_tho_khoi` đổi thành khối trích căn giữa, nghiêng, mỗi dòng một dòng thơ (tự ngắt % và &). Để trống thì phần dẫn chỉ nêu tên bài thơ. Pác Bó: câu thơ nay nằm thành khối riêng sau câu "theo thể thất ngôn tứ tuyệt".
- Test: `tests/test_l10_c3_trang_viet_bac.py` (dẫn mới, khe thơ), `tests/test_l10_c3_pac_bo.py` (khe thơ).

## 2026-10-13 - Bỏ phần thơ, rút gọn phần dẫn Pác Bó, hình chỉ ghi tên điểm (cô Lan)
- Đề quá dài nên bỏ hẳn phần thơ: xóa `_tho_khoi`, `_PB_THO`, `_TR_THO` (không còn chỗ dán thơ). Đồng chí vẫn giữ dẫn ngắn (tên bài, tác giả, năm viết, ý chính).
- `_pb_dan` (MC_J/SA_L/TL_I `_04`): bỏ đoạn "hang Cốc Bó - suối Lê-nin - núi Các Mác - bài Tức cảnh Pác Bó - Hội nghị TW 8 - Việt Minh"; thay bằng một câu: "Sự kiện Người về nước mở ra thời kỳ mới của cách mạng Việt Nam." (thay câu "đưa cuộc kháng chiến đi đến thành công" vì không kiểm chứng được; ý lấy theo nhan đề bài Báo Văn hóa "Bác Hồ trở về Tổ quốc, mở ra thời kỳ mới của cách mạng", baovanhoa.vn/chinh-tri/bac-ho-tro-ve-to-quoc-mo-ra-thoi-ky-moi-cua-cach-mang-200739.html). Giữ câu Km 0 và câu kết.
- Hình: điểm đã đặt tên A, B, C, D, E thì chỉ ghi tên điểm, bỏ chú thích kèm (Pác Bó: bỏ "(hang Cốc Bó)"...; Mặt Trăng: bỏ "(Trái Đất)").
- Test: `tests/test_l10_c3_pac_bo.py`, `tests/test_l10_c3_trang_viet_bac.py` cập nhật.

## 2026-10-13 - Pác Bó: bỏ nhiễu ±10 m, thêm đường chéo BD, điểm suối dịch ≤30 m (cô Lan)
- Lán Khuổi Nặm, hang Cốc Bó, mốc 675, Km 0 giữ nguyên toạ độ; độ dài = khoảng cách thật làm tròn đến chục mét (bỏ cộng ngẫu nhiên ±10 m).
- Điểm trên suối Lê-nin dịch ngẫu nhiên không quá 30 m (`_pb_toa_do`); đề ghi "một điểm gần suối Lê-nin" vì không kiểm chứng được điểm dịch vẫn nằm trên suối.
- Mỗi đề ngẫu nhiên cho đường chéo AC (Heron: ABC + ACD) hoặc BD (Heron: ABD + BCD); lời giải, hình, đáp án đổi theo. Kiểm tứ giác lồi và đường chéo còn lại dựng từ số liệu lệch <15 m so với toạ độ thật.
- Test `tests/test_l10_c3_pac_bo.py` viết lại phần đọc đề cho AC/BD và kiểm làm tròn thật.

## 2026-10-13 - Hình cây cổ thụ: nhãn độ dài không đè nhãn góc (cô Lan)
- `_tr_hinh2`: nhãn độ dài bóng cây (AC) đặt PHÍA TRÊN cạnh AC thay vì phía dưới, tránh trùng nhãn góc nghiêng sườn đồi ở A.

## 2026-10-14 - Tiếng Anh Lớp 10 Chương 3 + lưu ý phạm vi tiếng Anh (cô Lan)
- Dừng làm đề mới; chỉ hoàn thiện sản phẩm nộp. Cô chốt DỪNG bản tiếng Anh ở Chương 3 (không dịch Chương 4).
- Bản Anh `data/python_bank_en/toan10/L10_C3.py` (534 hàm) sinh bằng `scripts/dich_ngan_hang.py` từ từ điển `data/i18n/bank/en_L10_C3.json` + `patch_L10_C3.json` (dấu thập phân ".", "Sai"/"nam"/"sai" không dấu, cắt chuỗi "hướng "/"bằng", bảng mẫu so sánh `_tf_mau_bdt`/`_tf_ct`, chuỗi Việt không dấu). Ngày tháng giữ dạng `$d/m/yyyy$` (kèm "day/month/year") để toán khớp bản Việt.
- `scripts/kiem_tuong_duong.py L10_C3 4`: 534 hàm, 0 hàm lệch.
- Lưu ý "tiếng Anh mới có đến Lớp 10: Chương 1-3" cạnh mọi ô "Kèm bản tiếng Anh" (chat.html, lam_bai.html, ra_de.html); tự cập nhật theo thư mục `python_bank_en`: `GET /api/exam/pham-vi-tieng-anh`, `app/static/js/luu_y_tieng_anh.js`, `i18n_service.luu_y_pham_vi_tieng_anh`.
- Test mới `tests/test_pham_vi_tieng_anh.py`; `test_chuong_chua_dich_thanh_dong_thieu_tieng_anh` đổi ví dụ "chương chưa dịch" từ Chương 3 sang Chương 4. Cập nhật `docs/28`, `docs/26`, `data/prompts/CHV_Fun.md`.

## 2026-10-14 - Tiếng Anh Lớp 10 Chương 4 (cô Lan)
- Lý do: phạm vi Giữa kỳ 1 / Cuối kỳ 1 lớp 10 gồm Chương 1-3 và Chương 4 (bài 7, 8), mà Chương 4 chưa có bản Anh nên đề tick "Kèm bản tiếng Anh" không ra bản Anh. Cô chốt thêm Chương 4 (dùng tạm để ra được bản tiếng Anh; cô chưa xem lại toàn bộ bản dịch).
- `data/python_bank_en/toan10/L10_C4.py` (72 hàm) sinh từ từ điển `data/i18n/bank/en_L10_C4.json` (458 đoạn, 12 đoạn dùng lại từ C1-C3) + `patch_L10_C4.json` ("sai"/`\textbf{sai}` thành "false", "nam" thành "south"). Mã Việt có chỗ phụ thuộc chữ: `"dời" not in phu` nên bản Anh dùng "move" đúng một câu ("move $%s$ to the initial point").
- `scripts/kiem_tuong_duong.py L10_C4 3`: 72 hàm, 0 lệch. Lưu ý "tiếng Anh mới có đến Lớp 10: Chương 1-4" tự cập nhật. Test "chương chưa dịch" đổi ví dụ sang Chương 5.


## 2026-10-14 - Ma trận cụ thể THEO BÀI ở trang Ra đề giáo viên (cô Lan)
- Thêm chế độ "Đặt số câu cụ thể theo bài" (checkbox `ma_tran_bai`, loại trừ với ô tự đặt tỉ lệ %). Chỉ áp dụng trang `/gv/ra-de`; luồng chat/n8n giữ nguyên.
- Cách khai báo: GV nhập TỔNG NB, TH, VD của đề (VD gồm cả VDC; mapping không có mức VDC riêng, VDC là suất của câu VD). Mỗi câu Đúng/Sai (chọn theo CHƯƠNG) tự trừ 1 NB + 1 TH + 2 VD; mỗi câu Tự luận (chọn theo CHƯƠNG) tự trừ 2 VD (ý VD + ý VDC). Phần còn lại GV chia vào từng bài cho trắc nghiệm và trả lời ngắn (bảng bài x MC/SA x NB/TH/VD).
- VD của MC + SA chia 2 VD : 1 VDC (VDC = round(VD / 3), rải mỗi bài tối đa 1 trước); Tự luận giữ nguyên 1 VD + 1 VDC mỗi câu, không chia lại.
- Chặn tạo đề khi các số còn lại khác 0 hoặc ô đặt câu mà ngân hàng Python chưa có hàm sinh nào, báo rõ ô nào lệch (cả ở trình duyệt lẫn ở server qua `ExamRulesError`).
- Số "có sẵn" của mỗi ô = số HÀM thật trong ngân hàng Python (dạng x biến thể `_01`, `_02`...), KHÔNG đếm dòng Mapping (Mapping chỉ khai dạng, biến thể chỉ có trong Python). Dạng chỉ có trong Mapping mà chưa viết hàm thì không tính. Đặt nhiều hơn số hàm thì VẪN tạo được đề (hết hàm thì bộ chọn dùng lại biến thể với số liệu khác, theo quy định của cô), giao diện chỉ tô vàng và ghi "sẽ lặp lại dạng" (`canh_bao_ma_tran_bai`).
- Code: `app/services/ma_tran_bai_service.py` (đọc form, trừ TF/TL, kiểm tra, dựng blueprint); `build_blueprint(..., ma_tran_bai=)` và `generate_exam_pdf_auto(..., ma_tran_bai=)`; `GET /api/exam/ma-tran-bai-khung`; giao diện `app/templates/teacher/ra_de.html`; chuỗi tiếng Anh trong `data/i18n/en_ui.json`; test `tests/test_ma_tran_bai.py`.

## 2026-10-14 - Ma trận theo bài: đổi sang bảng kiểu ma trận đề, bỏ khai tổng (cô Lan)
- Lý do: khai tổng NB/TH/VD rồi nhẩm "còn lại" khó dùng. Chuyển sang bảng giống mẫu ma trận đề của cô (cột: TNKQ nhiều lựa chọn, Đúng-Sai, Trả lời ngắn, Tự luận, mỗi loại Biết/Hiểu/VD; cột Tổng; hàng Tổng số câu).
- Mỗi chương có một hàng riêng: cô chọn số câu Đúng-Sai và Tự luận ngay ở hàng chương; các cột Biết/Hiểu/VD của hai loại này tự nhảy (mỗi câu Đúng-Sai = 1 Biết + 1 Hiểu + 2 VD, VDC tính vào VD; mỗi câu Tự luận = 2 VD, gồm ý VD và ý VDC). Trắc nghiệm và Trả lời ngắn nhập Biết/Hiểu/VD từng bài. Tổng theo hàng bài, hàng chương, cột và hàng cuối tự tính; dòng ghi VD của MC+SA chia ra bao nhiêu VD và VDC (2:1).
- Backend: khi form không có `mtb_tong_*`, `doc_ma_tran_bai_tu_form` đặt tổng = đúng số đã điền (hết lỗi thiếu/dư). Server chỉ chặn khi bảng trống hoặc ô có 0 hàm sinh; vượt số hàm thì báo vàng.
- Đã chạy thử JS bằng jsdom với khung thật (giữa kỳ 1 lớp 10): số nhảy và tổng khớp. Chưa thử trên trình duyệt thật.

## 2026-10-14 - Bấm tải Word lúc hết phiên đăng nhập ra tệp "de_tai_ve.html" (cô Lan)
- Nguyên nhân (tái hiện được): route `/api/exam/tai-word/...` có kiểm tra giáo viên; khi không còn phiên đăng nhập thì `yeu_cau_giao_vien` chuyển hướng 303 về `/login`, `fetch()` trong `_base_gv.html` theo chuyển hướng, nhận trang đăng nhập (HTML, không có Content-Disposition) rồi lưu với tên mặc định `de_tai_ve` + đuôi `.html`. `.tex` vẫn tải bình thường vì route `.tex` không kiểm tra đăng nhập.
- Sửa: `app/core/deps.py` `yeu_cau_giao_vien` trả 401 JSON cho đường `/api/*` (trang `/gv/*` vẫn chuyển hướng); `_base_gv.html` không lưu khi bị chuyển hướng hoặc nhận `text/html`, hiện hộp thông báo "phiên đăng nhập đã hết". Test `tests/test_tai_tep_het_phien.py`.
- Chưa rõ vì sao phiên của cô hết khi trang vẫn đang mở (nghi access_token Supabase hết hạn và làm mới phiên thất bại); cần xem log VPS (`LOI LAM MOI PHIEN`) nếu đăng nhập lại vẫn bị.

## 2026-10-14 - Bảng ma trận theo bài: cột Tổng cùng màu xanh, thêm cột Tỉ lệ % điểm theo chương (cô Lan)
- Bốn cột Tổng (Biết, Hiểu, VD, Cộng) và cột mới "Tỉ lệ % điểm" tô cùng màu xanh với hàng "Tổng số câu", ở mọi hàng.
- % điểm tính cho từng CHƯƠNG (không tính theo bài vì Đúng/Sai và Tự luận chọn theo chương): với mỗi loại câu, trọng số loại x (số câu loại đó của chương / số câu loại đó trong đề), cộng bốn loại, chia thang điểm. Trọng số và thang lấy từ `data/config/diem_rules.json` (MC 3, TF 2, SA 2, TL 3; thang 10; điểm mỗi phần chia đều cho các câu cùng phần; phần nào đề không có thì điểm tối đa giảm, không chia lại), do `khung_ma_tran_bai` gửi kèm khung (`trong_so`, `thang_diem`). Hàng "Tổng số câu" ghi tổng % (100% khi đề đủ bốn phần).

## 2026-10-14 - Ma trận theo bài: số Tự luận "có N" chỉ đếm bài trong phạm vi đề (cô Lan)
- Lỗi: bảng ghi Chương 4 Tự luận "có 5" ở Giữa kỳ 1, nhưng 5 dạng đó là VD054-VD061 (Chương 4 bài 10, 11) nằm NGOÀI phạm vi (Chương 4 chỉ có bài 7, 8), nên bấm tạo đề báo "Chương 4 không có dạng Tự luận mức VD trong ngân hàng". Nay `so_cau_ngan_hang` chỉ tính dòng Tự luận có ý mức VD ở bài thuộc phạm vi (`_tl_co_vd_trong_pham_vi`): Giữa kỳ 1 Chương 4 Tự luận = 0 (ô bị khóa). Muốn chọn Tự luận ở Chương 4 cho Giữa kỳ 1 thì phải bổ sung dạng Tự luận mức VD cho bài 7 hoặc bài 8.

## 2026-10-14 - Ghi quy ước "mỗi dạng có cả MC và SA cùng kiểu" vào docs/27 (cô Lan)
- Quy ước của cô: cùng một ý NB, cùng một dạng thì ra cả MC lẫn SA cùng kiểu bài toán VÀ CÙNG CHỮ CÁI (MC_A đi với SA_A; trừ khi vô lý); bộ chọn ra bản này thì tránh bản kia, hết câu mới chọn lại. Cơ chế tránh đã có sẵn (`_khoa_mo_ta`, cùng chữ "Dang"); docs/27 mục 7.5 trước đó khuyên "SA làm bài toán khác MC" là ngược quy ước nên đã sửa.
- Thực trạng lớp 10 (so theo chữ "Dang", đếm sơ): nhiều dạng mới chỉ có MC (vd C4: 35 dạng chỉ MC, 11 dạng chỉ SA); chờ cô duyệt cách bổ sung.

## 2026-10-14 - Chương 4 Bài 7 (YCCĐ 037): đổi ID và thêm SA cùng chữ với MC (cô Lan duyệt)
- Theo quy ước "MC_x đi với SA_x" (docs/27 mục 7.5), NB037 nay có đủ bốn cặp cùng chữ: `MC_A`/`SA_A` (cho hình, xét bốn cặp vectơ, đếm cặp cùng hướng hoặc ngược hướng), `MC_B`/`SA_B` (đếm vectơ từ n điểm), `MC_C`/`SA_C` (đếm vectơ cùng phương, cùng hướng, ngược hướng với một vectơ cho trước), `MC_D`/`SA_D` (bốn khẳng định, đếm số khẳng định đúng; lấy từ kho 19 khẳng định của MC_D, xoay vòng riêng).
- ĐỔI ID (chỉ đổi chữ cái, thân hàm giữ nguyên): `NB037_SA_B_01` -> `NB037_SA_C_01`, rồi `NB037_SA_A_01` -> `NB037_SA_B_01`. Hàm mới: `NB037_SA_A_01`, `NB037_SA_D_01`. Đã chạy 300 hạt giống cho cả bốn hàm SA, dịch tiếng Anh (`en_L10_C4.json`) và `kiem_tuong_duong.py L10_C4 3` lệch 0.
- Mapping `data/mapping/toan10/L10_C4.json`: bỏ dấu phẩy thừa cuối tệp (lỗi JSON), đổi hai ID SA cũ và thêm hai dòng SA_A, SA_D có cùng chữ "Dang" với MC_A, MC_D (giữ nguyên thứ tự và định dạng các dòng khác).

## 2026-10-14 - Kiểm ID MC/SA theo chữ cái và thêm test chặn lỗi mới (cô Lan)
- Cô Lan yêu cầu: chữ cái là danh tính của dạng, MC_x và SA_x cùng dạng thì cùng chữ, không được chéo (vd MC_G với SA_D); mỗi dạng có đủ MC và SA (trừ khi vô lý). Kiểm Mapping toàn bộ lớp 10, 11, 12: chương 1-3 lớp 10 còn nhiều lỗi (C1: chéo 18, lệch 27, chỉ MC 42; C2: chéo 8, lệch 2, chỉ MC 10; C3: chéo 67, lệch 75, chỉ MC 25, chỉ SA 6); các chương khác chủ yếu "lệch" và "chỉ MC".
- Bộ chọn câu KHÔNG hỏng vì chéo: nó so nguyên văn chữ "Dang" (`_khoa_mo_ta`), không so chữ cái; mô phỏng 300 đề TH032 (4 MC + 2 SA, đang chéo) không đề nào có hai câu cùng "Dang". Ba quy ước chọn (khác dạng, khác bối cảnh, khác biến thể) đã có trong code và `tests/test_chon_cau_khong_na_na.py` (9/9 qua).
- Thêm `scripts/kiem_id_mc_sa.py` (báo cáo, chỉ đọc), `tests/test_id_mc_sa_cung_chu.py` và `tests/id_mc_sa_ton_dong.json` (các lỗi cũ chờ cô duyệt cách sửa): test FAIL nếu có lỗi MỚI hoặc nếu lỗi cũ đã sửa mà chưa xoá khỏi tệp tồn đọng. Chưa sửa ID nào ở chương 1-3.

## 2026-10-14 - ĐỔI ID hàng loạt: chữ SA khớp chữ MC cùng "Dang" ở chương 1, 3, 4 lớp 10 (cô Lan duyệt)
- Quy ước: MC_x và SA_x cùng dạng thì cùng chữ. Bộ kiểm `scripts/kiem_id_mc_sa.py` nhóm theo chữ "Dang" trong từng đơn vị; nhóm nào có MC và SA mà tập chữ khác nhau là lỗi (LECH, gồm cả chéo MC_G/SA_D). Đổi bằng `scripts/doi_id_sa_theo_mc.py`: chỉ đổi TÊN ID của SA (hai pha qua thẻ tạm để hoán vị không đè nhau), KHÔNG đổi thân hàm, không đổi chữ "Dang".
- Đổi 79 ID SA: Chương 1 = 18 (TH014 9 ID, VD014 6 ID...), Chương 3 = 60 (TH030, TH031, TH032, TH033, TH034, TH035, VD032, VD036...), Chương 4 = 1 (NB038_SA_A -> SA_B). Chương 2 không có chỗ chéo. Bảng cũ -> mới: `data/mapping/doi_id/<chương>_20261014.json` (tra ID cũ trong đề đã lưu).
- Nơi đã đổi: Mapping, curriculum (L10_C1, L10_C3), ngân hàng Python vi và en, các test dùng ID, `app/`. Không đổi: changelog, các tệp .diff/.patch, đề đã xuất, thư mục `skkn/` (ghi chú lịch sử).
- Chứng minh chỉ đổi tên: áp dụng ngược bảng đổi lên các tệp mới thì ra đúng từng chữ tệp cũ (mapping, curriculum, ngân hàng vi, ngân hàng en); dựng lại bản tiếng Anh từ bản Việt bằng `dich_ngan_hang.py` khớp bản en hiện có, chưa dịch 0, lỗi 0. Test: 8149 qua; 1 test C2 (`test_tf_it_nhat_3_dung_3_sai[3]`) chạy lúc qua lúc hỏng, không thuộc phần đã đổi; test Word/gia sư/supabase không chạy được trong môi trường này.
- Test trong `tests/` dùng tên rút gọn (vd `SA_L`, `VD014_SA_C`) phải sửa tay theo bảng mới: test_menh_de_bon_muc (cặp MC/SA của VD014 nay cùng chữ E-J), test_th030_mc_d_mien_gia_tri, test_l10_c3_le_thi_rieng, test_l10_c3_pac_bo, test_l10_c3_truong_son.
- Còn lại (chưa sửa, chờ cô xem): 1 nhóm lệch ở C3 VD036 (MC_M có hai SA cùng "Dang": SA_Y và SA_Z); các dạng "chỉ MC" / "chỉ SA" (C1: 51 / 9, C2: 12 / 2, C3: 44 / 24, C4: 33 / 11, lớp 11, 12 còn nhiều) - có thể là cùng dạng nhưng ghi "Dang" khác chữ, hoặc thiếu thật cần viết thêm. Danh sách: `python scripts/kiem_id_mc_sa.py`, tệp tồn đọng `tests/id_mc_sa_ton_dong.json`.
- LƯU Ý khi chạy `day`: đề/blueprint đã lưu trên Supabase hoặc đề đã xuất còn ID SA cũ của 79 ID này; tạo lại đề từ blueprint cũ có thể ra dạng khác. Tra bằng bảng `data/mapping/doi_id/`.
- Bổ sung cùng ngày (cô Lan xác nhận): C3 VD036 SA_Y và SA_Z cùng ngữ cảnh (tàu đổi hướng, cùng chữ "Dang") nhưng KHÁC dạng: SA_Y hỏi AC (VD), SA_Z hỏi hướng (VDC) giống MC_M (VDC, hỏi hướng). Đổi `VD036_SA_Z` -> `VD036_SA_M` để cùng chữ với MC_M; `VD036_SA_Y` giữ nguyên, tính là dạng chỉ có SA (chờ có MC cùng dạng). Bảng đổi: `data/mapping/doi_id/L10_C3_20261014_b.json`. Bộ kiểm `kiem_id_mc_sa.py` nay coi chữ có ở cả MC và SA trong một nhóm "Dang" là đúng, phần dư mới là lỗi.

## 2026-10-15 - Duyệt ID MC/SA Chương 1 lớp 10 theo bảng cô Lan (đợt 1: các mục rõ ràng)
- Nguồn: `docs/bang_duyet_ID_MC_SA_L10_C1.xlsx` (cột "Cô chọn"). Đợt 1 chỉ làm các mục không mơ hồ.
- 18 dòng "Vô lý: không cần" (NB005 A-C, NB008 A-B, NB011 A, NB013 A-B, NB015 A-B, TH003 A, TH014 A/B/D, NB019_MC_A, TH018_MC_A, B2_NB017 F/M) + NB010_MC_A (phát biểu mệnh đề đảo, không cần SA) + NB007_MC_A: ghi vào `data/mapping/id_mc_sa_ngoai_le.json`; bộ kiểm `scripts/kiem_id_mc_sa.py` miễn các ID này.
- NB010_MC_A: sửa "Dang" từ "Mệnh đề kéo theo toan" thành "Phát biểu mệnh đề đảo của mệnh đề kéo theo".
- NB007: gộp theo yêu cầu của cô. `NB007_MC_B_01` (thực tế) -> `NB007_MC_A_02`; `NB007_MC_D_01` (thực tế) -> `NB007_MC_C_02`; bỏ hai dòng Mapping B, D; sửa "Dang" của A và C thành "(toán học và thực tế)". Thêm `NB007_SA_C_01` và `NB007_SA_C_02` (bản trả lời ngắn của MC_C_01/_02, gọi lại hàm MC với dang=2 rồi đưa đáp số vào $...$). `tests/test_mot_id_mot_dang.py`: thêm 3 ID vào danh sách cho phép nhiều hàm.
- Ghép (hai bên cùng đánh dấu Ghép và chỉ vào nhau): TH021 MC_A/SA_A, VD020 MC_A/SA_A thống nhất "Dang"; VD019: `SA_A` -> `SA_B` (cùng dạng MC_B), `SA_B` -> `SA_C` (cùng dạng MC_C, VDC), "Dang" thống nhất. Bảng đổi: `data/mapping/doi_id/L10_C1_20261015.json`. `tests/test_ven_bon_muc.py` sửa theo ID mới (khớp đúng ghi chú đầu tệp của cô 04/10).
- Kết quả bộ kiểm C1: chỉ MC 51 -> 24, chỉ SA 9 -> 5, lệch/chéo 0. Bản tiếng Anh dựng lại, chưa dịch 0, lỗi 0. Test: 1 lỗi cũ không liên quan ở EN (`NB015_TH014_TL_A_01`, có từ trước, kiểm trên bản HEAD) và 1 test C2 chập chờn.
- CHƯA làm (chờ cô): 7 dòng "Ghép" chưa rõ ghép với ai, "Để sau", dòng trống VD019_MC_A, và 22 dòng "Thiếu: viết thêm".

## 2026-10-15 - Chương 1 YCCĐ 017: hoán đổi `NB017_MC_A` và `NB017_MC_G` (cô Lan duyệt)
- Lý do (cô Lan): `NB017_MC_G` (5 biến thể 01-05: liệt kê phần tử của tập cho bởi tính chất đặc trưng, hỏi ngược, a thuộc A không) và `NB017_SA_A` (đếm số phần tử / tính tổng) là cùng một dạng, chỉ khác biến thể. Nên dạng này lấy chữ A để MC và SA cùng chữ.
- Đổi: `L10_C1_B2_NB017_MC_G` -> `L10_C1_B2_NB017_MC_A` (MC_G_01..05 thành MC_A_01..05), và ngược lại `MC_A` cũ ("Tập hợp cho ở dạng liệt kê, tìm tập con") -> `MC_G`. Dùng bộ đổi ID hai pha toàn dự án; bảng đổi: `data/mapping/doi_id/L10_C1_20261015_b.json`.
- Mapping: `NB017_MC_A` và `NB017_SA_A` dùng chung một "Dang" (kèm ghi chú). `NB017_MC_G` (mới, dạng tìm tập con) hiện chỉ có MC, chờ cô duyệt có viết SA đi cùng không.
- Các ví dụ chung chung trong `docs/04`, `docs/26`, `app/services/mapping_service.py` được giữ nguyên là `NB017_MC_A`. `tests/test_tap_hop_dau_cham_phay.py` đi theo hàm "tìm tập con" (nay là MC_G_01). Bản tiếng Anh dựng lại (chưa dịch 0, lỗi 0); bộ kiểm C1: chỉ MC 24 -> 23, chỉ SA 5 -> 4, lệch/chéo 0. Test: toàn bộ đạt (trừ 1 test C2 chập chờn đã biết).

## 2026-10-15 - Chương 1 lớp 10: viết thêm câu trả lời ngắn (SA) cùng dạng với MC (đợt 2, cô Lan: "bạn cứ làm hết đi, cái nào hợp lý thì làm")
- Làm theo bảng duyệt `docs/bang_duyet_ID_MC_SA_L10_C1.xlsx` (cột "Cô chọn"). Quy ước: SA cùng chữ, cùng "Dang" với MC. MC đã là câu ĐẾM thì SA gọi lại đúng hàm MC với `dang=2` (NB001_SA_B, TH003_SA_B, VD014_SA_D_01/02, NB017_SA_B, NB017_SA_E, TH018_SA_B_01); MC là câu CHỌN thì SA đổi thành câu ĐẾM "có bao nhiêu ...".
- Hàm mới (25 hàm): `NB001_SA_C` (đếm giá trị x làm P(x) đúng/sai), `TH003_SA_C` (đếm khẳng định về a = √m + k, b = √m − k; tách kho khẳng định thành `_th003_c_kho` dùng chung với MC_C, không đổi MC_C), `TH003_SA_D_01/02` (x², |x|, ... / sin, cos, tan), `VD014_SA_C` (đếm mệnh đề đúng giữa hai bất đẳng thức số), `NB017_SA_C` (đếm tập là tập con của khoảng/đoạn/nửa khoảng), `NB017_SA_G` (số tập con của tập liệt kê), `NB017_SA_H_01/02` (đếm tập rỗng), `NB017_SA_I` (đếm đẳng thức đúng giữa tính chất đặc trưng và khoảng), `TH018_SA_B_02/03/04` (số phần tử của kết quả phép toán, phần bù, xác định lại tập), `TH018_SA_D` (đọc bảng, số phần tử), `VD021_SA_B` (số nguyên của kết quả phép toán trên ba khoảng), `VD021_SA_C` (số nguyên của A giao B, A hợp B khi biết phần bù), `VD021_MC_D`, `VD021_MC_E`.
- ĐỔI ID: `VD021_SA_B` (tìm m để khoảng chứa đúng k số nguyên) -> `VD021_SA_D`, `VD021_SA_C` (tìm m để A giao B có một phần tử) -> `VD021_SA_E`, để chữ B, C dành cho bản SA của MC_B, MC_C (đúng dạng) và có thêm MC_D, MC_E là bản trắc nghiệm của hai dạng này. Bảng đổi: `data/mapping/doi_id/L10_C1_20261015_c.json`. Đề/ma trận đã lưu dùng ID cũ có thể ra khác.
- Mapping: thêm 19 dòng SA/MC mới; thống nhất "Dang" cho VD014 MC_B/SA_B và VD021 MC_A/SA_A (theo cô: ghép cùng dạng).
- KIỂM CHỨNG (`tests/test_l10_c1_sa_bo_sung.py`, 65 test): mọi câu mới đúng loại SA; đáp số được tính lại độc lập từ chính đề (đọc đề bằng regex, brute force, sympy chính xác) cho các câu đếm giá trị, đếm khẳng định, đếm tập rỗng, tập con của khoảng, số tập con, phép toán tập hợp, đọc bảng, đếm số nguyên; kiểm lại bộ sinh cũ `_md_bdt`, `_tap_rong_hay_khong`, `_th003_c_kho` bằng sympy/brute force.
- Allowlist `tests/test_mot_id_mot_dang.py` thêm TH003_SA_D, VD014_SA_D, NB017_SA_H, TH018_SA_B (nhiều hàm cùng dạng như MC tương ứng). Bản tiếng Anh dựng lại (chưa dịch 0, lỗi 0); `kiem_tuong_duong.py L10_C1 3` chỉ còn lỗi cũ `NB015_TH014_TL_A_01`.
- BỎ QUA (không kiểm chứng được hoặc cô chưa chốt): `NB001_MC_A` (câu chọn 1 câu là mệnh đề: dạng SA tự nhiên trùng hẳn `NB001_SA_B`), `NB017_MC_D` (cô ghi "Ghép" nhưng không rõ ghép với dạng nào), `TH014_MC_F` (cô: "Để sau"), `VD019_MC_A` (ô duyệt trống). Bộ kiểm C1: chỉ MC 4, chỉ SA 0, lệch/chéo 0 (trước đợt này: chỉ MC 23, chỉ SA 4).

## 2026-10-15 - Chương 2 lớp 10: ghép dạng MC/SA và viết thêm câu còn thiếu (cô Lan: "ghép các dạng đã thấy giống, cùng dạng; các dạng thiếu làm bổ sung luôn")
- GHÉP (chỉ sửa Mapping): `VD028_SA_A` dùng chung "Dang" với `VD028_MC_A` (tìm giá trị lớn nhất/nhỏ nhất của F = ax + by trên miền đa giác).
- ĐỔI ID: `NB023_SA_A` (cho bất phương trình và một nghiệm nguyên M, tính F = ax + by tại M) -> `NB023_SA_B`, vì dạng này KHÁC dạng của `NB023_MC_A` (kiểm tra cặp số có phải nghiệm). Hàm `NB023_SA_A_01` cũ thành `NB023_SA_B_01` (thân hàm giữ nguyên). Bảng đổi: `data/mapping/doi_id/L10_C2_20261015.json`. Đề/ma trận đã lưu dùng ID cũ có thể ra khác. Tệp `tests/test_l10_c2_nb023_sa_a.py` giữ tên cũ nhưng nay kiểm `NB023_SA_B_01`.
- Hàm mới (4, sau khi cô loại hai dạng đếm bất phương trình): `NB023_SA_A_01` (cho bất phương trình và 5 cặp số, đếm số cặp là nghiệm), `NB023_MC_B_01` (bản trắc nghiệm của SA_B, gọi lại hàm SA với dang=1), `TH027_SA_B_01` (hệ gồm hình chữ nhật cắt bởi một nửa mặt phẳng: miền nghiệm là đa giác có bao nhiêu đỉnh/cạnh; đáp số 3, 4, 5).
- Mapping: thêm 3 dòng (NB023_SA_A, NB023_MC_B, TH027_SA_B), cùng "Dang" với MC tương ứng.
- KIỂM CHỨNG (`tests/test_l10_c2_sa_bo_sung.py`): đáp số tính lại độc lập từ chính đề bài. Đếm nghiệm: brute force. Số đỉnh: vét cạn các ứng viên (4 đỉnh hình chữ nhật + giao điểm đường thẳng với 4 cạnh, số học phân số) rồi lọc theo cả 5 bất phương trình. 300 hạt giống mỗi hàm, kiểm đủ các đáp số có thể ra.
- Bản tiếng Anh dựng lại (thêm 9 đoạn dịch, chưa dịch 0, lỗi 0); `kiem_tuong_duong.py L10_C2 3`: 113 hàm, lệch 0. Test đầy đủ đạt (trừ 1 test C2 chập chờn đã biết).
- ĐÃ BỎ theo cô Lan (15/10/2026): `NB022_SA_A_01` và `NB026_SA_A_01` (đếm số bất phương trình/hệ bậc nhất hai ẩn trong danh sách) vì quá dở; đã xoá hàm, dòng Mapping và bản dịch. Nguyên tắc: không viết các câu đếm số bất phương trình.
- BỎ QUA (SA không tự nhiên / không kiểm chứng được): `NB025_MC_A`-`E` (đáp án là một bất phương trình mô tả tình huống), `TH024_MC_A` và `TH027_MC_A` (đáp án là hình vẽ). Bộ kiểm C2: chỉ MC 12 -> 9 (thêm `NB022_MC_A`, `NB026_MC_A` giữ chỉ MC), chỉ SA 2 -> 0, lệch/chéo 0.


## 2026-10-15 - Chương 3, 4 lớp 10: ghép dạng MC/SA, đổi ID chéo, viết thêm câu còn thiếu (để ra đề giữa kỳ 1; cô Lan: "ghép các dạng đã thấy giống, cùng dạng; các dạng thiếu làm bổ sung luôn")
- Kết quả bộ kiểm `scripts/kiem_id_mc_sa.py`: C3 chỉ MC 44 -> 3, chỉ SA 25 -> 0; C4 chỉ MC 33 -> 8, chỉ SA 11 -> 0; lệch/chéo 0. Tệp tồn đọng `tests/id_mc_sa_ton_dong.json` đã làm mới (`--ghi-ton-dong`), các chương khác không đổi.
- ĐỔI ID (làm TRƯỚC khi thêm hàm; chỉ đổi tên, thân hàm giữ nguyên; bảng đổi `data/mapping/doi_id/L10_C3_20261015.json`, `L10_C4_20261015.json`):
  - C3 NB029: `SA_B` (góc xOM <-> toạ độ) -> `SA_J`; `SA_A` (đọc sin/cos từ toạ độ M, cùng dạng MC_B) -> `SA_B`.
  - C3 TH030: `SA_B` (diện tích AOM) -> `SA_N`; `SA_A` (biết cos tìm sin, cùng dạng MC_B) -> `SA_B`; `SA_E_01` -> `SA_D_01`, `SA_F_01..03` -> `SA_D_02..04` (cùng dạng MC_D: sin ± cos <-> sin.cos).
  - C3 TH031: `SA_A_01`, `SA_A_02` -> `SA_C_03`, `SA_C_04` (tính biểu thức nhờ góc bù/phụ, cùng dạng MC_C); `SA_B` -> `SA_E` (rút gọn, cùng dạng MC_E).
  - C3 TH032: `SA_F` (đường chéo hình bình hành) -> `SA_I` (cùng dạng MC_I). TH033: `SA_A` <-> `SA_B` (hoán đổi cho khớp MC_A định lí sin tính cạnh, MC_B bán kính R). TH034: `SA_A` -> `SA_D` (hai cạnh và góc xen giữa), `SA_B` -> `SA_E` (Heron rồi r). TH035: `SA_A` <-> `SA_B` (c-g-c / g-c-g).
  - C3 VD036: `SA_B` (diện tích thửa ruộng) -> `SA_Z`; `SA_Y_01` -> `SA_C_03` (y hệt đề MC_C_03: tàu đổi hướng, hỏi AC).
  - C4: `TH050_SA_A` (đỉnh thứ tư hình bình hành) -> `TH050_SA_B`; `VD054_SA_A` (độ dài trung tuyến) -> `VD054_SA_B`.
  - Dòng Mapping cũ không còn hàm đã bỏ: TH030_SA_E, TH030_SA_F (gộp thành SA_D), TH031_SA_A cũ, VD036_SA_Y. Đề/ma trận đã lưu dùng ID cũ có thể sinh lại khác: tra bảng đổi.
- GHÉP (chỉ thống nhất "Dang" của SA theo MC, ghi chú "15/10/2026 ghep cung Dang..."): C3 TH032 A, B, C, I; TH033 A, B; TH034 D, E; TH035 A, B; VD036 A, C (thêm boi_canh của MC_C), D; C4 TH051, TH052, TH053, VD055, VD056, TH058, VD060, VD061, TH048.
- HÀM MỚI C3 (33): SA_A, SA_C, SA_D, SA_E, SA_H, SA_I của NB029; MC_J_01/_02 (gọi lại SA_J với dang=1); TH030 SA_A (máy tính cầm tay), SA_C (đếm khẳng định tra máy tính), MC_N_01/_02; TH031 SA_A (đếm khẳng định góc bù/phụ), SA_B (đối xứng qua Oy, số thập phân), SA_D (giá trị gần đúng), SA_F (tam giác vuông); TH032 SA_D_01/_02, SA_E (đếm hệ thức định lí côsin), SA_F (đếm công thức trung tuyến - luyện tập thêm); TH033 SA_C (đếm hệ thức định lí sin); TH034 SA_B (Heron), SA_C (góc từ diện tích), SA_F (đường cao), SA_G (đếm công thức diện tích); TH035 SA_C (đếm tam giác nhọn/vuông/tù); VD032 SA_A (luyện tập thêm); VD036 SA_B (đầm lầy, định lí sin), MC_Z_01..03, MC_X_01/_02 (gọi lại SA với dang=1).
- HÀM MỚI C4 (21): NB038 SA_A; TH040 SA_A, SA_B; TH041 SA_A, SA_B; TH042 SA_A; TH043 SA_A; TH044 SA_A; TH046 SA_A; TH047 SA_A; NB049 SA_A; TH050 SA_A, MC_B; VD054 MC_B; NB057 SA_A_01/_02; TH057 SA_A_01/_02, SA_B_01/_02; TH059 SA_A.
- Cách làm: MC "chọn khẳng định đúng/sai" -> SA "có bao nhiêu khẳng định đúng (sai)" (như C1); chân trị mỗi khẳng định do Python TÍNH (sympy, thử số trên tam giác ngẫu nhiên, toạ độ hình), không gõ tay; hai khẳng định cùng vế trái / cùng biểu thức không cùng xuất hiện (khẳng định này không làm lộ khẳng định kia). Hàm cũ chỉ thêm tham số không đổi kết quả: `_cau_goc_vecto(..., tra_loi_ngan=False)` (C4), `_cau_he_thuc_goc(..., tra_loi_ngan=False)` (C3, đã so 60 hạt giống: bản MC y hệt trước), `TH050_SA_B_01`, `VD054_SA_B_01` thêm `dang=2`.
- Mapping: thêm 28 dòng C3 (27 dòng mới + dòng TH030_SA_D gộp), 18 dòng C4 (cùng "Dang", content, mức, boi_canh với dòng gốc; ghi chú "CLAUDE THEM 15/10/2026 ... co Lan duyet lai"). TH032_SA_F, VD032_SA_A: ngoai_yccd, ghi chú "LUYEN TAP THEM", đã thêm vào nhóm `dang_luyen_tap_them` trong curriculum L10_C3.
- KIỂM CHỨNG ĐỘC LẬP: `tests/test_l10_c3_sa_bo_sung.py` (57 test), `tests/test_l10_c4_sa_bo_sung.py` (40 test), bộ đọc LaTeX `tests/_tinh_tex.py` (không cần thư viện ngoài): đọc lại đề, tính lại đáp số bằng toạ độ / tam giác dựng riêng trong test, 200 hạt giống mỗi hàm; MC gọi lại SA: cùng đề, cùng đáp án. Allowlist `tests/test_mot_id_mot_dang.py`: thêm NB029_MC_J, TH030_MC_N, TH032_SA_D, VD036_MC_Z, VD036_MC_X, NB057_SA_A, TH057_SA_A, TH057_SA_B; TH030_SA_F -> TH030_SA_D; bỏ TH031_SA_A. `tests/test_th030_mc_d_mien_gia_tri.py` đổi theo tên mới.
- Tiếng Anh: thêm 88 đoạn dịch `en_L10_C3.json`, 57 đoạn `en_L10_C4.json`, sửa tay `patch_L10_C3_2.json` (`\textbf{sai}`); dựng lại bản Anh: chưa dịch 0, lỗi 0; `kiem_tuong_duong.py` L10_C3 (567 hàm) và L10_C4 (95 hàm) lệch 0.
- Test toàn bộ (hai nửa): đạt, trừ `test_xuat_word.py::test_cau_hong_khong_lam_hong_ca_file` (hỏng sẵn trên bản HEAD trong môi trường này), `test_supabase.py` (cần mạng), test C2 chập chờn đã biết (bỏ qua).
- CÒN LẠI (chưa làm, chờ cô): C3 `NB029_MC_F` (đọc giá trị trên hình), `NB029_MC_G` (biết dấu suy ra khoảng), `TH034_MC_A` (gần trùng MC_G - nên gộp?); C4 `NB038_MC_C`, `TH045_MC_A` (khẳng định bằng lời, máy không kiểm chứng được), `NB038_MC_D` (tìm điểm, SA không tự nhiên), `VD054_MC_A` (đáp án là loại tam giác), `TH039_MC_A..D` (toán thực tế ở mức TH - theo quy tắc cần cô xem nâng mức hay giữ).
- PHÁT HIỆN, CHƯA SỬA: `L10_C4_B9_TH048_SA_A_01` luôn đáp số 3, `VD061_SA_A_01` chỉ 2 hoặc 3 (đoán được); C3 VD036 các cặp K/L, N/O, P/Q, R/S, U/V chỉ khác mức (VD/VDC) mà khác chữ (quy tắc: khác mức chỉ đổi muc_do_dang); `TH032_MC_A_02` viết số thập phân bằng dấu chấm ("23.37"); `VD036_SA_Q_01` hạt giống 83 báo lỗi thiếu phương án nhiễu (có từ trước).
- Chương 2: bảng đối chiếu ID `docs/bang_ID_L10_C2.xlsx` (52 ID: mã YCCĐ, loại, chữ, mức, số hàm, muc_do_dang, bối cảnh, Dang, nhận xét) - CHƯA sửa gì. Mô phỏng bộ chọn câu: đề có TF + TL + 2 câu NB025 + 2 MC + 1 SA VD028 thì 0/1000 đề trùng bối cảnh (bộ chọn đã tránh); đề có 3 NB025 + 3 MC + 2 SA VD028 + TL + TF thì 1000/1000 đề trùng (chỉ 4 bối cảnh chung) - cần cô chọn tách kho bối cảnh hay giới hạn số câu thực tế.

## 2026-10-15 - Bài 6 (Chương 3 lớp 10) có thêm mức NHẬN BIẾT: nhận ra công thức (cô Lan duyệt; ghi chú ngoài YCCĐ)
- Lý do (cô Lan): ma trận theo bài báo Bài 6 thiếu câu mức Biết vì Curriculum của Bộ cho Bài 6 chỉ có Thông hiểu (032-035) và Vận dụng (032, 036). Cô yêu cầu: ra câu nhận biết các công thức của Bài 6, MC tìm công thức đúng/sai, SA đếm số công thức đúng/sai; nhớ ghi lưu ý ngoài YCCĐ để giáo viên biết.
- Curriculum `data/curriculum/toan10/L10_C3.json`: thêm `L10_C3_B6_NB032` (định lí côsin), `NB033` (định lí sin), `NB034` (công thức diện tích), cùng mã YCCĐ với TH, chỉ đổi mức. Mỗi đơn vị có `dang_luyen_tap_them` và `ghi_chu_luyen_tap_them`: "Mức NHẬN BIẾT của Bài 6 KHÔNG có trong yêu cầu cần đạt của Bộ...".
- Mapping: mọi dòng NB032-NB034 ghi `"ngoai_yccd": true`, "Dang" thêm đuôi " - mức Nhận biết, ngoài YCCĐ", ghi chú bắt đầu "LUYEN TAP THEM - MUC NHAN BIET CUA BAI 6 KHONG CO TRONG YCCD CUA BO". Khi vào đề, hệ thống cảnh báo giáo viên (dòng `% LUU Y GIAO VIEN` trong .tex và danh sách cảnh báo trên web) như các dạng luyện tập thêm khác.
- ĐỔI ID (chuyển dạng "nhận ra công thức" từ TH xuống NB; bảng đổi `data/mapping/doi_id/L10_C3_20261015_b.json`): `TH032_MC_E`/`SA_E` -> `NB032_MC_A`/`SA_A` (hệ thức định lí côsin); `TH032_MC_F`/`SA_F` -> `NB032_MC_B`/`SA_B` (công thức trung tuyến, vẫn luyện tập thêm); `TH033_MC_C_01` -> `NB033_MC_A_01`, `TH033_SA_C` -> `NB033_SA_A` (hệ thức định lí sin); `TH033_MC_C_02` (tỉ số hai cạnh, phải tính) ở lại TH, đánh số lại thành `TH033_MC_C_01`; `TH034_MC_G`/`SA_G` -> `NB034_MC_A`/`SA_A` (công thức S, R, r); `TH034_MC_A` -> `NB034_MC_B` (chọn công thức hợp dữ kiện). Nhóm "Nhận ra công thức độ dài đường trung tuyến" chuyển từ curriculum TH032 sang NB032.
- Hàm mới: `NB034_SA_B_01` (đếm khẳng định "Biết <dữ kiện> thì S = ...": đúng khi công thức đúng và chỉ dùng đại lượng đã biết), `TH033_SA_C_01` (tỉ số BC/CA, làm tròn hàng phần trăm; bản SA của TH033_MC_C).
- Ngân hàng Bài 6 mức NB nay có: MC 9 hàm, SA 5 hàm. Bộ kiểm C3: chỉ MC 3 -> 2 (còn NB029_MC_F, NB029_MC_G), chỉ SA 0.
- Test: `tests/test_l10_c3_sa_bo_sung.py` thêm kiểm chứng độc lập TH033_SA_C (dựng tam giác bằng toạ độ) và NB034_SA_B (thử số công thức + đối chiếu đại lượng cần dùng với dữ kiện đề cho); `tests/test_ma_tran_bai.py` đổi ví dụ "bài chưa có NB" sang L10_C4_B8; `tests/test_l10_c3_truong_son.py` đếm đúng khi `boi_canh` là danh sách. Tiếng Anh: thêm 15 đoạn dịch, `kiem_tuong_duong.py L10_C3 3`: 569 hàm lệch 0. Test toàn bộ đạt (trừ test Word hỏng sẵn, test supabase cần mạng, test C2 chập chờn).
- LƯU Ý khi `day`: đề/ma trận đã lưu dùng ID cũ TH032_MC_E/F, TH033_MC_C, TH034_MC_A/G có thể sinh lại khác; tra bảng đổi.

## 2026-10-15 - Nút "Phạm vi câu hỏi" ở trang Ra đề giáo viên: chỉ theo YCCĐ hoặc cho thêm câu ngoài YCCĐ (cô Lan)
- Cô Lan: "tạo thêm nút để GV chọn theo YCCĐ hay cho thêm câu ngoài YCCĐ. Nếu GV chọn theo YCCĐ thì ma trận đề sẽ trừ những câu có đó ra, không tính vào".
- Giao diện `app/templates/teacher/ra_de.html`: khối "Phạm vi câu hỏi" (hai nút chọn, tên `chi_yccd`): "Cho thêm câu luyện tập ngoài YCCĐ" (mặc định, giữ cách cũ, câu ngoài YCCĐ có ghi chú cảnh báo) / "Chỉ theo YCCĐ của Bộ". Đổi lựa chọn thì bảng ma trận theo bài tải lại số câu có sẵn; số câu cô đã nhập được giữ (ô bị khóa thì về 0).
- Máy chủ: `ma_tran_bai_service.so_cau_ngan_hang / kiem_tra_ma_tran_bai / canh_bao_ma_tran_bai / khung_ma_tran_bai` thêm `chi_yccd` (không đếm dạng `ngoai_yccd`, báo lỗi rõ "chỉ có dạng luyện tập thêm"); API `/api/exam/ma-tran-bai-khung` nhận `chi_yccd=1`; `build_blueprint(chi_yccd)` bỏ đơn vị chỉ có dạng luyện tập thêm và ghi `blueprint["chi_yccd"]`; `select_questions` lọc dòng Mapping `ngoai_yccd` khi cờ bật; `generate_exam_pdf_auto(chi_yccd)`; `/gv/ra-de` đọc ô `chi_yccd` và lưu vào `de_da_sinh.blueprint`. Ghi vào docs/04 (Ngoại lệ 4).
- Theo YCCĐ, lớp 10 Chương 3 hiện: Bài 6 mức Biết không có câu (NB032-NB034 đều là luyện tập thêm), Bài 5 mức VD không có câu (VD030, VD031 đều là luyện tập thêm).
- Test `tests/test_chi_yccd.py` (12 test): bảng ma trận bỏ câu ngoài YCCĐ, API, ô chỉ có câu ngoài YCCĐ bị chặn, 25 hạt giống x (kiểm tra thường xuyên Chương 3, giữa kỳ 1) không ra câu ngoài YCCĐ khi bật cờ và vẫn ra được khi tắt, ma trận theo bài đúng số câu từng mức, form giáo viên truyền đúng cờ, trang có hai nút.

## 2026-10-15 - Chương 2 lớp 10: dạng "điểm thuộc miền nghiệm" theo mức độ cô Lan chốt (Bài 3, Bài 4)
- Cô Lan: "Biểu diễn được miền nghiệm thì chắc bổ vào điểm thuộc miền nghiệm được đấy nhỉ"; mức độ: "nếu dùng hình thì điểm thuộc miền nghiệm chỉ là NB, cho bất pt thì là TH, còn hệ bất phương trình là VD"; ID do cô đặt: chữ B là dạng "điểm thuộc miền nghiệm", 023 dành cho tính F(x; y). MC hỏi điểm nào thuộc, SA đếm số điểm thuộc trong 5 điểm.
- ĐỔI ID (bảng `data/mapping/doi_id/L10_C2_20261015_b.json`; chỉ đổi tên, thân hàm giữ nguyên): `NB023_MC_A` (_01 điểm nào thuộc, _02 bất phương trình nào nhận cặp số) -> `TH024_MC_B`; `NB023_SA_A` -> `TH024_SA_B`; `TH027_MC_B`/`SA_B` (miền nghiệm là đa giác gì) -> `TH027_MC_C`/`SA_C` để nhường chữ B.
- HÀM MỚI: `L10_C2_B3_NB024_MC_B_01`, `NB024_SA_B_01` (cho HÌNH miền nghiệm một bất phương trình, không cho bất phương trình); `L10_C2_B4_TH027_MC_B_01`, `TH027_SA_B_01` (cho HÌNH miền nghiệm của hệ hai bất phương trình); `L10_C2_B4_VD027_MC_B_01`, `VD027_SA_B_01` (cho hệ 2-3 bất phương trình). Bờ nét liền thì điểm trên bờ thuộc, nét đứt thì không (có nhiễu là điểm trên bờ nét đứt); nhiễu của câu hệ ưu tiên điểm chỉ sai một bất phương trình. Lời giải: đọc phương trình bờ từ hai giao điểm với trục (hoặc bờ song song trục), xét nét, thử gốc O suy ra bất phương trình / hệ, rồi thay toạ độ từng điểm.
- Curriculum `L10_C2.json`: thêm `L10_C2_B3_NB024` (mức NB, thấp hơn YCCĐ TH024 nên không ghi ngoài YCCĐ) và `L10_C2_B4_VD027` (mức VD, CAO hơn YCCĐ TH027 của Bộ nên là luyện tập thêm: `dang_luyen_tap_them`, Mapping `ngoai_yccd: true`, ghi chú "LUYEN TAP THEM"; GV chọn "Chỉ theo YCCĐ" thì không tính).
- Ma trận theo bài (số hàm): Bài 3 MC NB 19 -> 18, TH 2 -> 4; SA NB 2 -> 2, TH 0 -> 1. Bài 4 MC TH 2 -> 3, VD +1; SA TH 1 -> 2, VD +1.
- Test `tests/test_l10_c2_diem_mien_nghiem.py` (9 test, 300 hạt giống): câu hình tính lại đáp số bằng HÌNH HỌC từ chính hình TikZ (đa giác bị gạch, bờ liền/đứt), không dùng bất phương trình; đối chiếu hình với bất phương trình / hệ kết luận trong lời giải trên mọi điểm nguyên của khung; câu hệ đọc hệ trong đề (sympy) rồi thay toạ độ. `test_l10_c2_sa_bo_sung.py`, allowlist `test_mot_id_mot_dang.py` theo tên mới. Tiếng Anh: thêm 26 đoạn dịch `en_L10_C2.json`, chưa dịch 0, `kiem_tuong_duong.py L10_C2 10`: 117 hàm lệch 0. Test toàn bộ (hai nửa) đạt (trừ test Word hỏng sẵn, test supabase cần mạng, test C2 chập chờn đã biết).
- `docs/bang_ID_L10_C2.xlsx` đã cập nhật theo ID mới (58 ID theo thứ tự Mapping; cột "Em nhận xét" ghi "Đổi ID 15/10/2026 từ ..." hoặc "Mới 15/10/2026"; giữ nguyên các ghi chú cũ). Cô Lan xác nhận VD027 để ngoài YCCĐ: "cứ vượt là để vượt". Đề/ma trận đã lưu dùng ID cũ có thể sinh lại khác: tra bảng đổi.

## 2026-10-15 - Bài 3 (Chương 2 lớp 10) có mức VẬN DỤNG: `L10_C2_B3_VD025` toán thực tế một bất phương trình (cô Lan duyệt)
- Lý do: ma trận theo bài báo Bài 3 không có VD, vì Curriculum đặt cả dòng YCCĐ Vận dụng của Bộ ("Vận dụng được kiến thức về bất phương trình, hệ bất phương trình bậc nhất hai ẩn vào giải quyết bài toán thực tiễn") vào Bài 4 (VD028). Cô Lan chọn "Thêm VD025, câu mới", "làm bài VD theo đề thực tế ấy". Dòng YCCĐ của Bộ có nhắc bất phương trình nên đây là TRONG YCCĐ (không ghi ngoai_yccd).
- Curriculum `L10_C2.json`: thêm `L10_C2_B3_VD025` (cùng mã 025 với NB025 "ý nghĩa của bất phương trình qua ví dụ thực tiễn", mức VD).
- Hàm mới `L10_C2_B3_VD025_SA_A_01`, `VD025_MC_A_01` (MC gọi lại SA với dang=1): lập một bất phương trình bậc nhất hai ẩn từ tình huống, kết hợp điều kiện thêm (biết một ẩn / mỗi người mang k thùng / tổng số) để tìm giá trị nguyên lớn nhất. Đáp số chọn trước, số liệu suy ngược nên luôn hợp lí. Bối cảnh MỚI (Mapping `boi_canh` danh sách, không trùng bối cảnh nào của ngân hàng lớp 10): `thang_may`, `ve_xem_phim`, `quy_lop_lien_hoan` (lớp của trường, 35 học sinh), `thu_vien_mua_sach`. Nhiễu MC: lệch 1, 2 đơn vị và kết quả khi quên điều kiện thêm.
- Test `tests/test_l10_c2_vd025_thuc_te.py`: đọc số liệu từ đề, vét cạn số tự nhiên để tìm đáp số (400 hạt giống, đủ 4 bối cảnh); MC cùng đề với SA; bối cảnh không trùng ngân hàng. Tiếng Anh: 11 đoạn dịch + sửa tay "hai" -> "two" (`patch_L10_C2_2.json`); `kiem_tuong_duong.py L10_C2 10`: 119 hàm lệch 0. Bảng `docs/bang_ID_L10_C2.xlsx` thêm 2 dòng (60 ID). Test toàn bộ đạt (trừ test Word hỏng sẵn, test supabase cần mạng, test C2 chập chờn).

## 2026-10-16 - Bài 5 (Chương 3 lớp 10) mức VẬN DỤNG: thêm VD030 D, E, F, G (MC + SA), phát triển SGK 3.3, 3.4*, 3.5 (cô Lan duyệt kế hoạch ID)
- Cô Lan: "bài 5, mức độ vận dụng chưa có. ra đề mức độ vận dụng MC, SA cho bài 5" theo bộ đề mẫu biểu thức lượng giác; "phải để python tự sinh, không được để đề chết". YCCĐ của Bộ cho Bài 5 chỉ có NB/TH nên mọi dạng VD là LUYỆN TẬP THÊM (`ngoai_yccd: true`, nằm trong `dang_luyen_tap_them` của `L10_C3_B5_VD030`), đúng nguyên tắc cô chốt "cứ vượt là để vượt". Khi GV chọn "Chỉ theo YCCĐ", Bài 5 mức VD vẫn không có câu.
- `VD030_MC_D_01` (cho tan), `MC_D_02` (cho cot), `SA_D_01` (VD): biểu thức thuần nhất bậc hai của sin, cos, có mẫu (chia cos² / sin²) hoặc không mẫu (viết 1 = sin² + cos²). Lời giải nhân tử, mẫu với q² để ra phân số nguyên.
- `VD030_MC_E_01`, `SA_E_01` (VDC): đưa về k = sinα.cosα (cho sin.cos, tan + cot hoặc tan) rồi tính sin⁴ + cos⁴, sin⁶ + cos⁶, (sin³ + cos³)/(sin + cos).
- `VD030_MC_F_01`, `SA_F_01` (VDC): cho 0° < α < 180° và sin ± cos (hoặc tan + cot): tính sin ∓ cos có XÉT DẤU (chỉ hỏi khi dấu xác định duy nhất), sin³ ± cos³, sin⁴ + cos⁴. Số liệu từ bộ ba Pythagore hoặc phân số nhỏ; bỏ đáp số mẫu > 1000. SA làm tròn hàng phần trăm khi không phải số thập phân gọn (đề ghi rõ).
- `VD030_MC_G_01`, `SA_G_01` (VDC): biểu thức không phụ thuộc α (3k(sin⁴ + cos⁴) - 2k(sin⁶ + cos⁶) + d, đổi thứ tự hai nhóm) và biểu thức chứa căn sinh theo họ tổng quát √(X⁴ + (2r + 2)Y² + r² - 1) = Y² + r, √(X⁴ + 2rY² + r² - 2r) = r - X² (sin/cos hoán đổi ngẫu nhiên), chỉ giữ tổ hợp làm phần chứa α triệt tiêu.
- Mọi số liệu ngẫu nhiên (300 hạt giống: D ~ 295 đề khác nhau, E ~ 66-124, F ~ 71-76, G ~ 75); SA tối đa 4 kí tự.
- Mapping: 8 dòng (muc_do_dang VDC cho E, F, G; ghi chú "LUYEN TAP THEM ... CLAUDE THEM 16/10/2026"); curriculum VD030 thêm 4 nhóm luyện tập thêm; allowlist `test_mot_id_mot_dang.py` thêm `VD030_MC_D`; `test_ngoai_yccd.py::test_bo_chon_gan_co` nhận cả chữ D-G.
- KIỂM CHỨNG ĐỘC LẬP `tests/test_l10_c3_b5_vd030_bo_sung.py` (10 test): đọc điều kiện trong đề, TÌM GÓC α bằng quét số trên (0°; 180°) + chia đôi (không dùng công thức của hàm sinh), tính biểu thức hỏi bằng số; câu F kiểm thêm MỌI góc thoả điều kiện cho cùng một giá trị (đề không mơ hồ về dấu); câu G thử 6 góc ngẫu nhiên, biểu thức phải là hằng số; MC chỉ đúng một phương án; SA đúng cách làm tròn. Tiếng Anh: 27 đoạn dịch, `kiem_tuong_duong.py L10_C3 5`: 578 hàm lệch 0. Bộ kiểm C3: chỉ MC 2, chỉ SA 0. Test toàn bộ đạt (trừ test Word hỏng sẵn, test supabase cần mạng, test C2 chập chờn).

## 2026-10-16 - Bài 5 mức VD: thêm `VD030_MC_H`, `SA_H` (biết cos hoặc sin, tính biểu thức chứa tan, cot) từ ví dụ cô Lan đưa
- Cô Lan đưa "Ví dụ 2: Cho 0° < α < 180°, cos α = -1/3. a) Tính tan α. b) Tính P = tan α + 2cot α", hỏi ngân hàng đã có chưa, chuyển thành MC, SA mức VD. Kiểm tra: ý a) đã có ở `TH030_MC_K`/`SA_K` (biết cos, tìm một giá trị lượng giác khác - mức TH); ý b) (tính biểu thức chứa tan, cot, phải xét dấu) CHƯA có câu MC/SA. Gần nhất là `VD030_C` (a.sin² + b.cos², không cần xét dấu) - khác cách làm nên đặt chữ mới H thay vì biến thể của C.
- `VD030_MC_H_01` (cho cos, 0° < α < 180°), `MC_H_02` (cho sin, α nhọn hoặc tù), `SA_H_01` (ngẫu nhiên một trong hai): tìm sin/cos có xét dấu, rồi tan, cot, tính P = a.f + b.g (f, g khác giá trị đã cho, luôn có tan hoặc cot). Số liệu: bộ ba Pythagore (đáp số hữu tỉ) hoặc phân số nhỏ như -1/3 (đáp số có căn, như mẫu). Nhiễu: sai dấu sin/cos, đổi tan <-> cot, -P, đổi dấu một hạng tử. Lời giải có bước thay số. Khoảng 380/400 đề khác nhau. Mức VD, luyện tập thêm như mọi dạng VD030.
- Sửa làm tròn SA của VD030 (D-H): làm tròn hàng phần trăm theo kiểu "năm lên" từ giá trị CHÍNH XÁC (0,595 -> 0,6; 7,225 -> 7,23), không qua số thực máy tính.
- Test: `tests/test_l10_c3_b5_vd030_bo_sung.py` thêm `test_h_dap_so_doc_lap` (dò góc α duy nhất thoả điều kiện, tính P bằng số; MC chỉ một phương án đúng; SA đúng làm tròn). Mapping 2 dòng, curriculum VD030 thêm nhóm H, allowlist thêm `VD030_MC_H`, `test_ngoai_yccd.py` nhận chữ H. Tiếng Anh: 8 đoạn dịch, `kiem_tuong_duong.py L10_C3 5`: 581 hàm lệch 0. Test toàn bộ đạt (trừ các test đã biết).

## 2026-10-16 - Bài 7 (Chương 4 lớp 10): bổ sung dạng theo câu mẫu cô Lan gửi (cô Lan duyệt kế hoạch)
- Đối chiếu 6 câu mẫu: (3) đếm vectơ từ đỉnh tam giác đã có `NB037_MC_B`/`SA_B`; (5) đếm vectơ cùng phương với AC trong hình bình hành tâm O đã có `NB037_MC_C`/`SA_C`; (1) "Vectơ là một đoạn thẳng ..." chỉ có dưới dạng khẳng định đúng/sai trong `NB037_MC_D`/`SA_D`; (2), (4), (6) chưa có.
- `NB037_MC_E_01` (điền khuyết định nghĩa: vectơ là đoạn thẳng có hướng, giá, độ dài, cùng phương, cùng hướng, vectơ-không, ba điểm thẳng hàng, hai vectơ đối...; tên điểm và nhiễu ngẫu nhiên), `NB037_MC_E_02` (kí hiệu vectơ có điểm đầu/điểm cuối cho trước, điểm đầu/cuối của vectơ, kí hiệu độ dài). Chỉ MC: bản SA đáp số luôn 1, vô lý - ghi ngoại lệ `data/mapping/id_mc_sa_ngoai_le.json` (khoá L10_C4).
- Biến thể của dạng có sẵn `NB037_A` (nhận ra cùng phương/cùng hướng): `NB037_MC_A_03` (ba, bốn điểm thẳng hàng theo thứ tự đó, chọn cặp cùng hướng/ngược hướng; nhiễu đều cùng phương), `NB037_SA_A_02` (cho bốn cặp, đếm cặp cùng/ngược hướng, đáp số 1-3). "Dang" của NB037_MC_A/SA_A mở rộng thêm "hoặc với các điểm thẳng hàng theo thứ tự".
- Dạng mới `NB037_MC_F_01`/`SA_F_01`: đếm số điểm D thoả một điều kiện vectơ (12 loại: bằng nhau, cùng độ dài - đường tròn, trung trực, cùng phương, cùng phương và cùng độ dài - 2 điểm, cùng hướng và |CD| = k|AB|, cùng phương và D thuộc đường thẳng AB - 0 điểm, DA = DB - 0 điểm, AD = DB - trung điểm...). MC luôn bốn phương án Vô số / 0 / 1 / 2; SA chỉ dùng trường hợp hữu hạn. Câu dẫn chỉ nêu điểm mà điều kiện dùng ("C không thuộc đường thẳng AB" chỉ khi cần).
- Test `tests/test_l10_c4_b7_bo_sung.py`: điểm thẳng hàng đặt lên trục số theo thứ tự đọc từ đề rồi so hướng; câu đếm điểm D dịch điều kiện thành hệ phương trình/bất phương trình với D = (x; y), A, B, C toạ độ ngẫu nhiên, giải bằng sympy (vô số khi còn ẩn tự do); kiểm câu dẫn không có dữ kiện thừa; đáp án điền khuyết/kí hiệu; độ đa dạng (python tự sinh). Allowlist thêm NB037_SA_A, NB037_MC_E. Tiếng Anh: 88 đoạn dịch, `kiem_tuong_duong.py L10_C4 5`: 101 hàm lệch 0. Bộ kiểm C4: chỉ MC 8 (MC_E là ngoại lệ), chỉ SA 0. Test toàn bộ đạt (trừ các test đã biết).

## 2026-10-16 - Chương 4 lớp 10: câu Đúng/Sai `L10_C4_TF_C` theo ba câu mẫu cô Lan gửi
- Cô Lan gửi ba câu Đúng/Sai mẫu (hình bình hành tâm O; lục giác đều tâm O cạnh a; tam giác có ba trung điểm). Chương 4 trước đó chỉ có `TF_A` (một hình bình hành cố định, mỗi ý 1 đúng + 1 sai - chưa đạt quy tắc >= 3 đúng, >= 3 sai) và `TF_B` (toạ độ, tích vô hướng).
- `L10_C4_TF_C_01`: câu dẫn ngẫu nhiên một trong ba hình (tên điểm đổi: ABCD/MNPQ/EFGH, ABCDEF/MNPQRS, tâm O/I, trung điểm MNP/DEF/IJK). Bốn ý TĂNG DẦN: a) NB vectơ bằng nhau, cùng/ngược hướng; b) TH cùng phương, hai vectơ đối nhau, tỉ số độ dài (lục giác: độ dài theo a: a, a√3, 2a); c) VD tổng/hiệu - phải thay một vectơ bằng vectơ bằng nó rồi dùng quy tắc ba điểm (loại bỏ trường hợp dùng thẳng quy tắc ba điểm/hình bình hành/hiệu); d) VDC độ dài của tổng/hiệu. Ý c, d lấy Bài 8 để đủ bốn mức. Mỗi ý chọn ngẫu nhiên tối đa 4 đúng + 4 sai từ kho sinh tự động; chân trị tính từ toạ độ hình, chỉ dùng quan hệ đúng với MỌI hình bình hành/tam giác (bằng nhau, cùng phương, tỉ số độ dài hai vectơ cùng phương). Lời giải từng ý có lí do (tính chất hình bình hành, đường trung bình, lục giác đều).
- Test `tests/test_l10_c4_tf_c.py`: đọc toạ độ từ chính hình TikZ, đọc từng phát biểu trong kho của cả bốn ý bằng `tests/_tinh_tex.py` và tính lại đúng/sai (a đo từ hình); mỗi ý >= 3 đúng, >= 3 sai; ý a, b không có tổng hiệu, ý c, d có; đủ ba loại hình; 60 lần chạy >= 55 đề khác nhau. `test_cau_dung_sai.py` (mốc a) NB ... d) VDC) đạt. Mapping thêm dòng `L10_C4_TF_C`. Tiếng Anh: 24 đoạn dịch + sửa tay "Sai. " -> "False. " (`patch_L10_C4.json`), `kiem_tuong_duong.py L10_C4 5`: 102 hàm lệch 0. Test toàn bộ đạt (trừ các test đã biết).
- CHƯA SỬA: `TF_A` vẫn mỗi ý 1 đúng + 1 sai (chờ cô quyết bỏ hay viết lại).

## 2026-10-16 - Bài 7 (Chương 4 lớp 10) mức VẬN DỤNG: `L10_C4_B7_VD039_MC_A`, `SA_A` (vật chuyển động theo hướng N α° E)
- Cô Lan đưa câu "Trên biển Đông, một tàu chuyển động đều từ A theo hướng N20°E với vận tốc 20 km/h. Sau 2 giờ tàu đến B. Hỏi A cách B bao nhiêu km và về hướng nào so với B?" - câu VD của Bài 7, làm cả MC và SA.
- Curriculum `L10_C4.json`: thêm `L10_C4_B7_VD039` (mức VD của 039 "biểu diễn đại lượng thực tiễn bằng vectơ"); cao hơn YCCĐ TH039 của Bộ nên là LUYỆN TẬP THÊM (`dang_luyen_tap_them`, Mapping `ngoai_yccd: true`).
- `VD039_MC_A_01`: hỏi khoảng cách và hướng của A so với B (vectơ độ dời ngược hướng: đổi N/S, E/W, giữ góc). Nhiễu: giữ nguyên hướng AB, đổi một chữ, góc phụ, quãng đường sai (lấy vận tốc, gấp đôi). `VD039_SA_A_01`: chỉ hỏi khoảng cách (không hỏi góc vì chép lại được từ đề). Bối cảnh ngẫu nhiên mới: tàu trên biển Đông, ca nô trên hồ, máy bay (`boi_canh` danh sách); góc 10°-80°, bốn hướng NE/NW/SE/SW; thời gian giờ hoặc giờ-phút/phút (phải đổi ra giờ), quãng đường số gọn ≤ 4 kí tự.
- Test `tests/test_l10_c4_b7_vd039.py`: đọc hướng, vận tốc, thời gian từ đề, dựng vectơ độ dời bằng toạ độ (Bắc = Oy, Đông = Ox), tính |AB| và hướng của BA; MC chỉ một phương án đúng; đủ ba bối cảnh. Tiếng Anh: 15 đoạn dịch, `kiem_tuong_duong.py L10_C4 5`: 104 hàm lệch 0. Test toàn bộ đạt (trừ các test đã biết).

## 2026-10-16 - Bài 7 (Chương 4 lớp 10) mức VẬN DỤNG: `L10_C4_B7_VD039_MC_B`, `SA_B` (lực đẩy Archimedes và trọng lực)
- Cô Lan đưa Ví dụ 4 SGK (vật A trong cốc chất lỏng, lực đẩy Archimedes $\overrightarrow{F}$ và trọng lực $\overrightarrow{P}$) - làm câu VD, chỉ MC và SA. Cùng đơn vị `L10_C4_B7_VD039` (luyện tập thêm, `ngoai_yccd: true`), dạng mới chữ B; `boi_canh` "luc_day_archimedes" (không trùng bối cảnh tàu/ca nô/máy bay của dạng A).
- `VD039_MC_B_01`: hình TikZ lưới ô vuông (cốc, vật A, hai vectơ cùng giá ngược hướng, độ dài 1-6 ô), hỏi tỉ số $d_A/d_\ell$ hoặc $d_\ell/d_A$ (= tỉ số độ dài $|\overrightarrow{P}|/|\overrightarrow{F}|$ hay ngược lại). Ba tình huống ngẫu nhiên: vật chìm ở đáy, lơ lửng, đang nổi lên. Nhiễu: tỉ số đảo ngược, hiệu/tổng số ô, ... (có phương án dự phòng khi trùng).
- `VD039_MC_B_02`: chọn hình biểu diễn đúng hai lực theo tình huống (chìm: $|P| > |F|$, lơ lửng: bằng nhau, nổi: $|F| > |P|$); bốn hình cùng khung, hình sai thì sai hướng hoặc sai quan hệ độ dài.
- `VD039_SA_B_01`: như MC_B_01, đáp số thập phân ≤ 4 kí tự (khi hỏi ngược có thể đảo tỉ số).
- Test `tests/test_l10_c4_b7_vd039_b.py`: đọc toạ độ hai vectơ trong chính hình TikZ, tính lại tỉ số và kiểm tra hướng/tình huống; MC chỉ một đáp án đúng, MC_B_02 đúng một hình hợp lệ. `kiem_id_mc_sa.py L10_C4` đạt. Tiếng Anh: 14 đoạn dịch, `kiem_tuong_duong.py L10_C4 5`: 107 hàm lệch 0. Test toàn bộ đạt (trừ các test đã biết).

## 2026-10-16 - Bài 8 (Chương 4 lớp 10): biến thể và dạng mới theo 8 câu mẫu của cô Lan
- Cô Lan gửi 8 câu mẫu Bài 8 ("ra dạng của bài 8, MC, SA tương đồng"); cô duyệt kế hoạch ID: câu đã có dạng thì thêm biến thể `_02`, câu chưa có thì dạng mới chữ C. Câu 1 (trung điểm ⇔ $\overrightarrow{IA} + \overrightarrow{IB} = \overrightarrow{0}$) đã có ở `L10_C4_B9_TH047_MC_A` - cô chọn bỏ qua.
- Biến thể (cùng dạng, thêm vào danh sách trắng `tests/test_mot_id_mot_dang.py`): `TH040_MC_A_02` (ba điểm phân biệt bất kì, $\overrightarrow{UV} = \overrightarrow{UW} + \overrightarrow{WV}$ luôn đúng), `TH041_MC_A_02` ($\overrightarrow{UV} = \overrightarrow{WV} - \overrightarrow{WU}$, hai vectơ chung điểm đầu), `TH040_MC_B_02` (hình bình hành, đỉnh ngẫu nhiên, bốn phương án cùng vế phải là vectơ đường chéo). Nhiễu chỉ lấy khẳng định sai mà rút gọn được (về vectơ đối, hai lần một vectơ, vectơ-không, đường chéo kia) để lời giải nêu rõ vì sao sai; chân trị kiểm bằng ba bộ toạ độ ngẫu nhiên. Ghi chú: câu mẫu 2 của cô có phương án C $\overrightarrow{AB} = \overrightarrow{CB} - \overrightarrow{CA}$ cũng ĐÚNG (quy tắc trừ) - hàm sinh loại mọi phương án đúng khỏi nhiễu.
- Dạng mới `L10_C4_B8_TH040_MC_C`, `SA_C` (độ dài vectơ tổng) và `TH041_MC_C`, `SA_C` (độ dài vectơ hiệu): hình vuông, hình chữ nhật, hình thoi góc 60°, tam giác đều, tam giác vuông (xoay vòng), có thể có tâm $O$ (chỉ nêu khi dùng). Đưa tổng/hiệu về một vectơ (quy tắc ba điểm, hình bình hành, quy tắc trừ, vectơ đối, thay vectơ bằng nhau; tam giác: dựng hình bình hành/hình chữ nhật) rồi tính độ dài (Pythagore, tam giác đều, trung điểm đường chéo). MC theo cạnh $a$, nhiễu luôn có lỗi $\left|\vec u\right| + \left|\vec v\right|$; SA số cụ thể, đáp số nguyên hoặc làm tròn (hàng phần trăm nếu < 10, hàng phần mười nếu không), ≤ 4 kí tự. Toạ độ chính xác bằng sympy, so khớp bằng số thực (nhanh).
- Biến thể `L10_C4_B11_VD060_MC_A_02`, `SA_A_02` (câu 5, 6): hợp lực hai lực, góc 0°, 30°, ..., 180° (cùng chiều, ngược chiều, vuông góc, ...), hỏi độ lớn hợp lực hoặc lực thứ ba giữ vật đứng yên; quy tắc hình bình hành + định lí côsin; kết quả nguyên hoặc làm tròn hàng phần mười. Nhiễu: cộng độ lớn, hiệu độ lớn, nhầm dấu côsin, bỏ góc.
- Mapping thêm 4 dòng `TH040_MC_C`, `TH040_SA_C`, `TH041_MC_C`, `TH041_SA_C`. Test `tests/test_l10_c4_b8_bo_sung.py`: đọc từng phương án bằng `tests/_tinh_tex.py`, tính lại bằng toạ độ tự dựng (điểm ngẫu nhiên; hình dựng lại từ văn bản đề rồi xoay + tịnh tiến ngẫu nhiên; MC đúng với mọi $a$; lực đặt trên trục), mỗi câu đúng một phương án; đủ 5 loại hình, đủ hai loại câu lực, ≥ 8 kiểu góc; đề do Python sinh, không trùng lặp. Tiếng Anh: 50 đoạn dịch, `kiem_tuong_duong.py L10_C4 5`: 116 hàm lệch 0. Test toàn bộ đạt (trừ các test đã biết).

## 2026-10-16 - Bài 8 đợt 2 (Chương 4 lớp 10): vận tốc thực, hợp lực thực tế, hai đường chéo, tập hợp điểm
- Cô Lan gửi tiếp 5 câu mẫu (kéo thuyền 55 N, 60 N, góc 50°; tàu 40 km/h vuông góc dòng nước 5 km/h; hình chữ nhật $|\overrightarrow{AC} - \overrightarrow{BD}|$; hình thoi $|\overrightarrow{DA} + \overrightarrow{DC}|$; tự luận tập hợp điểm trong hình bình hành) và duyệt kế hoạch. Câu hình thoi đã có trong `TH040_SA_C`.
- `L10_C4_B11_VD060_MC_B`, `SA_B` (dạng mới): vận tốc thực = tổng hai vectơ vận tốc; bối cảnh ngẫu nhiên mới (`boi_canh`): ca nô qua sông (mũi vuông góc bờ hoặc chếch xuôi/ngược dòng; có câu hỏi quãng đường sau $t$ phút), người bơi qua sông, flycam gặp gió (Bắc/Nam, Đông Bắc, Tây Bắc...). Không trùng bối cảnh tàu/ca nô trên hồ/máy bay của VD039_A.
- `L10_C4_B11_VD060_MC_C`, `SA_C` (dạng mới, theo ý cô: bài thực tế tách chữ riêng với VD060_A không thực tế): hai người kéo thuyền, hai tàu kéo sà lan, hai công nhân kéo kiện hàng; góc bất kì 20°-140° (máy tính cầm tay); hỏi hợp lực hoặc lực cản/ma sát khi vật chuyển động thẳng đều; làm tròn hàng đơn vị.
- Dạng `TH040_C`, `TH041_C` thêm trường hợp tổng/hiệu HAI ĐƯỜNG CHÉO (hình vuông, hình chữ nhật, hình thoi): tách mỗi đường chéo qua một đỉnh để hai vectơ đối nhau triệt tiêu, còn hai cạnh đối bằng nhau, độ dài bằng hai lần cạnh (không dùng toạ độ, không dùng tích số với vectơ).
- `L10_C4_B8_VD040_MC_A`, `TL_A` (luyện tập thêm, `ngoai_yccd: true`; curriculum thêm `L10_C4_B8_VD040`): tập hợp điểm $M$ thoả một đẳng thức độ dài vectơ trong hình bình hành (thay vectơ bằng cạnh đối, quy tắc ba điểm, quy tắc trừ) -> đường trung trực hoặc đường tròn. Không có SA (đáp án không phải số) - ghi vào `id_mc_sa_ngoai_le.json`. TL: a) rút gọn, b) tìm tập hợp.
- Test `tests/test_l10_c4_b8_bo_sung.py` (thêm 7 test): vận tốc dựng lại bằng toạ độ (dòng nước theo $Ox$, la bàn Đông/Bắc), lực đặt trên trục, kiểm mức làm tròn ghi trong đề; tập hợp điểm: lấy điểm trên tập hợp đáp án luôn thoả điều kiện, mỗi nhiễu có điểm không thoả (hình bình hành ngẫu nhiên). Bỏ `nsimplify` ở các hàm thực tế (góc lẻ làm chậm). Tiếng Anh: 57 đoạn dịch, `kiem_tuong_duong.py L10_C4 5`: 122 hàm lệch 0. Test toàn bộ đạt (trừ các test đã biết).

## 2026-10-17 - `L10_C4_B8_VD040_MC_A`: tách _01 đường trung trực, _02 đường tròn; biểu thức phức tạp hơn
- Cô Lan: dạng A tìm tập hợp điểm $M$ có _01 ra đường trung trực, _02 ra đường tròn (ví dụ $\left|\overrightarrow{MA}\right| = \left|\overrightarrow{BC}\right|$ -> đường tròn tâm $A$, bán kính $BC$); đi từ kết quả rồi biến đổi vectơ thành biểu thức phức tạp hơn để làm đề, hình bình hành hoặc tam giác có trọng tâm $G$..., tâm và bán kính thay đổi.
- Viết lại bộ sinh: chọn kết quả ($\overrightarrow{MP}$, $\overrightarrow{MQ}$ hoặc vectơ cố định $\overrightarrow{ZW}$), tách theo quy tắc ba điểm qua 1-2 điểm trung gian rồi "che" từng vectơ bằng: vectơ bằng nó (cạnh đối hình bình hành, $O$ là trung điểm hai đường chéo, $I$ là trung điểm cạnh), vectơ đối (dấu trừ), tính chất trọng tâm ($\overrightarrow{GB} + \overrightarrow{GC} = \overrightarrow{AG}$); vế cố định có thể là $\overrightarrow{MW} - \overrightarrow{MZ}$ (quy tắc trừ). Mỗi câu có ít nhất một bước thay vectơ bằng nhau / trọng tâm. Lời giải là các bước ngược lại. Câu dẫn chỉ nêu $O$, $G$, $I$ khi có dùng. Tâm: đỉnh, $O$, $G$, $I$; bán kính: cạnh hoặc đường chéo.
- `VD040_MC_A_01` (trung trực), `VD040_MC_A_02` (đường tròn) - thêm vào danh sách trắng `test_mot_id_mot_dang.py`; `VD040_TL_A_01` dùng chung bộ sinh (ngẫu nhiên một trong hai). Mapping/curriculum cập nhật mô tả dạng.
- Test `tests/test_l10_c4_b8_bo_sung.py`: dựng hình ngẫu nhiên từ câu dẫn (hình bình hành + $O$; tam giác + $G$ + $I$), lấy điểm trên tập hợp đáp án -> điều kiện đúng; mỗi nhiễu có điểm sai; câu dẫn không thừa điểm phụ; đủ hai loại hình, đủ $O$, $G$, $I$. Tiếng Anh 15 đoạn, `kiem_tuong_duong.py L10_C4 5`: 123 hàm lệch 0. Test toàn bộ đạt (trừ các test đã biết).

## 2026-10-17 - Bài 8 (Chương 4 lớp 10) mức NHẬN BIẾT: `NB040`, `NB041`, `NB042`
- Cô Lan: "NB tổng hiệu bài 8 chưa có - nhận biết các khái niệm tổng hiệu vectơ cơ bản"; cô duyệt kế hoạch ID. YCCĐ của Bộ cho Bài 8 đều ở mức TH nên đây là các đơn vị NB DƯỚI YCCĐ (không phải ngoài YCCĐ, như `L10_C2_B3_NB024`). Curriculum thêm `L10_C4_B8_NB040` (tổng, quy tắc ba điểm, hình bình hành), `NB041` (vectơ đối, hiệu, quy tắc trừ), `NB042` (tính chất phép cộng), mỗi đơn vị đứng trước TH cùng số.
- `NB040_MC_A`, `NB041_MC_A`, `NB042_MC_A` (chỉ MC, ghi vào `id_mc_sa_ngoai_le.json`): điền khuyết định nghĩa tổng, vectơ đối, hiệu; gọi tên quy tắc từ đẳng thức (ba điểm / hình bình hành / trừ / giao hoán); gọi tên tính chất hoặc chọn đẳng thức thể hiện tính chất (giao hoán, kết hợp, vectơ-không). Kho xoay vòng, tên điểm và tên vectơ ngẫu nhiên.
- `NB040_MC_B` + `SA_B`, `NB041_MC_B` + `SA_B`: chọn khẳng định đúng (sai) / đếm số khẳng định đúng trong bốn khẳng định (kho 12 khẳng định mỗi đơn vị, tên ngẫu nhiên, có lí do từng khẳng định).
- Test `tests/test_l10_c4_b8_nb.py`: mọi khẳng định dạng đẳng thức vectơ tính lại bằng toạ độ ngẫu nhiên (điểm bất kì, hình bình hành ngẫu nhiên, vectơ tự do), khẳng định bằng lời đối chiếu bảng chân trị viết tay; tên quy tắc xác định độc lập từ dạng đẳng thức. `tests/test_ma_tran_bai.py`: ví dụ "bài chưa có hàm NB" chuyển từ `L10_C4_B8` sang `L10_C4_B9`. Tiếng Anh 102 đoạn, `kiem_tuong_duong.py L10_C4 5`: 130 hàm lệch 0. Test toàn bộ đạt (trừ các test đã biết).

## 2026-10-17 - Bài 8 luyện tập thêm: `VD040_MC_B`, `SA_B` (bài 4.9, VD) và `VD040_MC_C`, `SA_C` (kéo pháo lên dốc, VDC)
- Cô Lan gửi ảnh SGK: bài Vận dụng (kéo khẩu pháo 22 148 N lên dốc 30°, mỗi người kéo 100 N, cần tối thiểu bao nhiêu người) là VẬN DỤNG CAO, bài 4.9 (hai lực 3 N, 2 N, góc 120° trên hình, tính hợp lực) là VẬN DỤNG; ra đề ở Bài 8 cả MC, SA. Thêm vào đơn vị luyện tập thêm `L10_C4_B8_VD040` (`ngoai_yccd: true`), dạng B (VD) và C (VDC, Mapping `"muc_do_dang": "VDC"` theo `docs/04_ID_STANDARD.md`).
- `VD040_MC_B`, `SA_B`: hình TikZ hai vectơ lực chung gốc $O$ (độ dài tỉ lệ độ lớn, cung góc), hỏi độ lớn hợp lực, lực $\overrightarrow{F_3}$ giữ vật đứng yên, hoặc $\left|\overrightarrow{F_1} - \overrightarrow{F_2}\right|$ (quy tắc trừ). MC góc 60°/90°/120°, đáp số căn chính xác ($\sqrt{7}$ N...); SA góc 30°-150°, làm tròn (≤ 4 kí tự). Nhiễu: nhầm dấu côsin, cộng/trừ độ lớn, bỏ góc, quên căn. (Biến thể không có hình, không thực tế vẫn là `B11_VD060_A`.)
- `VD040_MC_C`, `SA_C` (VDC): bối cảnh mới `keo_phao_len_doc`, `keo_xe_hang_len_doc`, `toi_keo_go_len_doc`; hình mặt dốc như Hình 4.18 (trọng lực, phản lực, lực kéo). Góc dốc 10°-45°; hỏi số người tối thiểu ($\lceil P\sin\alpha / f\rceil$), lực kéo tối thiểu hoặc phản lực mặt dốc (kN với khẩu pháo). Lời giải bằng vectơ: $\overrightarrow{P} + \overrightarrow{w} = \overrightarrow{OC}$ dọc mặt dốc, $OC = P\sin\alpha$, $\overrightarrow{F} = -\overrightarrow{OC}$. Nhiễu: dùng cos thay sin, quên làm tròn lên, dùng $\tan$, bỏ góc dốc.
- Test `tests/test_l10_c4_b8_vd040_bc.py`: B đọc cả hình TikZ (góc, tỉ lệ độ dài khớp số liệu) rồi tính bằng toạ độ; C dựng mặt dốc bằng toạ độ, phản lực bằng phép chiếu, số người vét cạn; Mapping VDC / ngoài YCCĐ / bối cảnh không trùng. Tiếng Anh 26 đoạn, `kiem_tuong_duong.py L10_C4 5`: 134 hàm lệch 0. Test toàn bộ đạt (trừ các test đã biết).

## 2026-10-17 - Bài 7: bản trả lời ngắn `TH039_SA_B`, `SA_C`, `SA_D`
- Cô Lan hỏi vì sao ô SA TH của Bài 7 trên bảng ma trận báo 0: dạng SA TH duy nhất là `TH037_SA_A` (luyện tập thêm), nên khi chọn "Chỉ theo YCCĐ" ô này trống; còn MC TH có 4 dạng `TH039_MC_A`-`D` (trong YCCĐ) nhưng chưa có bản SA. Cô duyệt làm bản SA.
- `TH039_SA_B` (cùng Dang MC_B): bốn lực trên lưới ô vuông, đếm số cặp lực cùng hướng / ngược hướng / bằng nhau / cùng phương (1-4 cặp). `TH039_SA_C` (cùng Dang MC_C): lưới có la bàn, mỗi cạnh ô 10 km/h, đọc tốc độ của vật đi theo một hướng cho trước (kể cả hướng chéo: $10k\sqrt{2}$, làm tròn hàng đơn vị). `TH039_SA_D` (cùng Dang MC_D): dòng sông / ba xe trên đường thẳng, đếm số khẳng định đúng trong bốn khẳng định. `TH039_MC_A` (chọn đại lượng là vectơ) ghi vào `id_mc_sa_ngoai_le.json` (chỉ MC); bỏ 4 mục TH039 khỏi `tests/id_mc_sa_ton_dong.json`.
- Bảng ma trận Bài 7 ô SA TH: chỉ theo YCCĐ 0 -> 3, cho thêm luyện tập thêm 1 -> 4.
- Test `tests/test_l10_c4_b7_th039_sa.py`: đọc toạ độ mũi tên từ chính hình TikZ, xét quan hệ bằng toạ độ; bài sông/xe dựng vectơ vận tốc từ câu dẫn rồi xét từng khẳng định. Tiếng Anh: câu hỏi mỗi quan hệ tách thành câu riêng để dịch đúng ngữ pháp; `kiem_tuong_duong.py L10_C4 5`: 137 hàm lệch 0. Test toàn bộ đạt (trừ các test đã biết).

## 2026-10-17 - `L10_C3_B5_NB029_MC_E_01`: bốn phương án đủ sin, cos, tan, cot
- Cô Lan: câu xét dấu có hai phương án cùng về $\tan\alpha$ ("$\tan\alpha < 0$", "$\tan\alpha > 0$") nên học sinh chỉ cần chọn một trong hai - quá dễ; yêu cầu đủ sin, cos, tan, cot. Nguyên nhân: nhiễu rút ngẫu nhiên từ mọi khẳng định sai của khoảng góc.
- Nay mỗi giá trị chiếm đúng một phương án. Hỏi "đúng" (đáp án là khẳng định đúng về một giá trị, ba nhiễu là khẳng định sai về ba giá trị còn lại) hoặc "sai" (ngược lại). Chỉ dùng góc tù: với góc nhọn bốn giá trị cùng dương nên đáp án sẽ là phương án duy nhất khác dấu, nhìn dấu là chọn được. Với góc tù không trường hợp nào lộ đáp án qua dấu. Lời giải nêu dấu cả bốn giá trị rồi chỉ ra đáp án. 8 kiểu câu (4 giá trị × đúng/sai). Bản trả lời ngắn `SA_E_01` (đếm khẳng định đúng, có cả góc nhọn) giữ nguyên.
- Test `tests/test_l10_c3_nb029_mc_e.py`: dấu tính bằng `math` với nhiều góc trong khoảng, đủ bốn giá trị, đúng một đáp án, không có phương án duy nhất khác dấu, đủ 8 kiểu. Tiếng Anh 4 đoạn (bỏ 2 mục từ điển cũ), `kiem_tuong_duong.py L10_C3 8`: 581 hàm lệch 0. Test toàn bộ đạt (trừ các test đã biết).

## 2026-10-19 - Dạng mới `L10_C2_B4_TH027_MC_D`, `SA_D`: đếm nghiệm nguyên nhờ hình có lưới ô vuông (có bờ nét đứt)
- Cô Lan (ghi chú trong đề kiểm tra lớp 10): "Vẽ cho tôi hình có cả ô ly để HS nhìn ra được. Bổ sung vào ngân hàng đề luôn. Mức độ thông hiểu."; sau đó: "cho biên không lấy nữa, để đánh lừa học sinh". Câu cô viết tay mang ID `TH027_SA_C` nhưng `TH027_C` là dạng "miền nghiệm là đa giác có bao nhiêu đỉnh" nên tách chữ mới D.
- Hệ ba bất phương trình (miền nghiệm nằm trong một tam giác, khoảng 60% câu có một bờ là trục toạ độ) kèm hình TikZ: lưới ô vuông, phần bị loại gạch chéo, bờ dấu $\le$, $\ge$ nét liền, bờ dấu $<$, $>$ nét đứt (lót trắng để vẫn thấy đứt khi trùng trục). Khoảng 60% câu có bờ nét đứt đi qua điểm nút của tam giác (bẫy). 3 đến 12 nghiệm; không có điểm nút nào nằm sát bờ mà không nằm trên bờ.
- Lời giải: bờ nào lấy, bờ nào không; các đỉnh tam giác; xét từng giá trị nguyên của $x$ với cận của $y$ ($\le$ hoặc $<$), cột bị loại bởi bờ thẳng đứng nét đứt; liệt kê nghiệm; nêu đáp số sai khi đếm cả điểm trên bờ nét đứt. MC: nhiễu là số đếm cả điểm trên bờ nét đứt, số điểm nằm hẳn bên trong, lệch 1, 2.
- Test `tests/test_l10_c2_th027_d.py`: đọc hệ từ chính văn bản đề, vét cạn điểm nguyên; đọc tam giác trong hình: mọi nghiệm nằm trong tam giác vẽ, mọi điểm nút trong tam giác thoả bao đóng của hệ, đỉnh vẽ thoả hệ, nét đứt đúng các bờ dấu $<$, $>$, bẫy có tác dụng; MC đúng một đáp án. Tiếng Anh 7 đoạn, `kiem_tuong_duong.py L10_C2 8`: 121 hàm lệch 0. Test toàn bộ đạt (trừ các test đã biết).

## 2026-10-20 - Đưa bài "đo bán kính Trái Đất" vào lưu trữ (`data/luu_tru/`)
- Cô Lan: `L10_C3_B6_VD036_TL_E_01` chỉ sử dụng tam giác vuông, không dùng hệ thức lượng trong tam giác thường; để vào lưu trữ, cô xem xét sau để đưa thành câu dùng được. Cô chọn rút cả 5 dạng cùng bài: `VD036_TL_E` (tự luận), `VD036_MC_K`, `SA_K` (VD: biết $R$, $h$ tính góc hạ / khoảng cách $MT$), `VD036_MC_L`, `SA_L` (VDC: tính $R$).
- Thư mục mới `data/luu_tru/` (ngoài `python_bank`, web và test không đọc): `L10_C3_luu_tru.py` (5 hàm + hàm phụ `_hinh_trai_dat`, `_chon_nui`, `_mo_dau_chan_troi`, `_giai_tim_R`...; chạy thẳng được để xem câu), `L10_C3_mapping_luu_tru.json` (5 dòng Mapping cũ, thêm trường `luu_tru`), `en_L10_C3_luu_tru.json` (24 mục từ điển tiếng Anh). Bỏ khỏi `L10_C3.py`, Mapping, từ điển và bản tiếng Anh. Quy trình ghi ở `docs/26_CHAY_NHAP_VA_SUA_CAU.md` mục 4c. Các tệp `data/mapping/doi_id/` (lịch sử đổi ID) giữ nguyên.
- `kiem_tuong_duong.py L10_C3 5`: 576 hàm lệch 0; `kiem_id_mc_sa.py L10_C3`: lệch/chéo 0. Test toàn bộ đạt (trừ các test đã biết).

## 2026-10-21 - Câu hỏi có ẢNH CHỤP thật (`data/hinh_anh/`) + câu đầu tiên `L10_C3_B6_VD036_TL_P` (công viên Lê Thị Riêng)
- Cô Lan muốn đưa phần bản đồ vệ tinh (khu vực tìm kiếm rãnh mộ ở công viên Lê Thị Riêng) vào đề, tìm diện tích khu vực tìm kiếm mở rộng; cô chọn dùng ảnh chụp thật, chia 4 tam giác, tự luận; rồi duyệt cách làm chung cho câu có ảnh ("đồng ý, làm luôn").
- Cách làm: ảnh nằm TRONG hình TikZ (`\includegraphics` làm nền, vẽ chồng bằng toạ độ điểm ảnh) nên đi qua đúng đường của hình TikZ: PDF đề, hình cho web (SVG/PNG, giữ tệp nhẹ hơn), Word (PNG). Thư mục ảnh `data/hinh_anh/` (ảnh đầu tiên `ltr_ban_do.jpg`, 1000 x 1080, khoảng 270 KB, cắt từ sơ đồ cô gửi); hàm `anh_nen`, `kich_thuoc` trong `data/python_bank/hinh_anh.py` (không sửa `math_type.py`).
- `app/services/pdf_service.py`, `app/services/hinh_ve_service.py`, `scripts/nhap.py`: thêm `data/hinh_anh` vào `TEXINPUTS`. `hinh_ve_service.ma_hinh` băm thêm nội dung các tệp ảnh mà hình chèn (`anh_trong`), để thay ảnh giữ tên thì web/Word không dùng ảnh cũ trong `data/hinh_cache`. `app/routers/exam.py`: tải `.tex` (Việt, Anh, cả hai) của đề có ảnh thì trả `.zip` gồm `.tex` và ảnh (`_anh_kem_tex`).
- `L10_C3_B6_VD036_TL_P_01` (dạng mới, `boi_canh` `cong_troi` như các câu Lê Thị Riêng, Cổng Trời, Pác Bó): phần dẫn rãnh mộ liệt sĩ Mậu Thân dùng lại `_LTR_DAN`; ảnh bản đồ rộng 14 cm, che dòng "Diện tích: khoảng 5.800m2" (thay "Diện tích: ?"), ghi 6 đỉnh $M, N, P, Q, R, S$ của lục giác, kẻ nét đứt ba đường chéo từ một đỉnh (đổi ngẫu nhiên). Số đo đo trên ảnh, quy theo tỉ lệ diện tích $5\,800\ \text{m}^{2}$, lệch ngẫu nhiên ±1 m, làm tròn đến mét (giả định, ghi trong đề); tổng diện tích lệch số trên bản đồ không quá 2,5%; cộng bốn diện tích đã làm tròn ra đúng đáp số. a) (VD) diện tích một tam giác; b) (VDC) diện tích lục giác (Heron bốn lần).
- Quy trình ghi ở `docs/26_CHAY_NHAP_VA_SUA_CAU.md` mục 4d; `docs/17` ghi chỗ đặt ảnh. Test `tests/test_hinh_anh.py`: kích thước JPEG/PNG; `anh_nen`; mọi nơi dịch LaTeX tìm thấy ảnh; dịch hình có ảnh ra SVG và PNG; mã băm đổi khi đổi ảnh; tải `.tex` kèm ảnh; mọi ảnh dùng trong ngân hàng có thật, nhẹ, tên snake_case; TL_P tính lại Heron độc lập từ số đo trong đề, ba nét đứt khớp ba đường chéo nêu trong đề, đủ 6 đỉnh, đề không lộ $5\,800$. Tiếng Anh 5 đoạn, `kiem_tuong_duong.py L10_C3 5`: 577 hàm lệch 0. Test toàn bộ đạt (trừ các test đã biết).

## 2026-10-21 - Trang chủ trên điện thoại: hết tràn màn hình
- Cô Lan gửi ảnh chụp điện thoại: đầu trang tràn màn hình (tiêu đề xuống ba dòng, nút "Đăng ký", "Đăng nhập" lọt ra ngoài mép phải, nút "Tiếng Việt | English" bị cắt). Nguyên nhân: header `fixed` cao cố định `h-20`, không cho xuống dòng, lề 40px cả trên điện thoại; trang rộng hơn màn hình nên nút chọn ngôn ngữ (đặt `position:fixed`) lệch ra ngoài.
- `app/templates/index.html`: header `sticky` + `flex-wrap` (màn hình hẹp hoặc điện thoại đặt chữ to thì hai nút xuống hàng dưới), bỏ `pt-20` của `main`; lề `px-margin-mobile` (16px) trên điện thoại cho mọi khối; tiêu đề 20px trên điện thoại, không ngắt chữ; nút gọn hơn, không ngắt chữ; tiêu đề lớn 34px trên điện thoại; khung "Dành cho ai?" đệm 20px; địa chỉ email được ngắt dòng; `html, body { overflow-x: clip }` để trang không bao giờ cuộn ngang.
- Kiểm bằng Chromium chế độ điện thoại ở bề rộng 300, 320, 360, 412 px (dựng CSS Tailwind tại chỗ vì máy ảo không tải được CDN): `scrollWidth` bằng bề rộng màn hình, không phần tử nào vượt mép phải. Các trang `/login`, `/register/student`, `/register/teacher` không tràn. Test `tests/test_trang_chu_dien_thoai.py`.

## 2026-10-21 - Sổ tay prompt: chép prompt thật của `GenerateExam_RequestParser`, `DocPhieuTraLoi`, `CHV_Grader`; kiểm tính ngẫu nhiên của đề
- Cô Lan gửi ảnh chụp workflow `NganHangDe` trên n8n và nguyên văn prompt của các node AI, hỏi các prompt có làm đề bớt ngẫu nhiên không; nếu ổn thì đưa vào sổ tay prompt.
- Kết luận: không ảnh hưởng. `GenerateExam_RequestParser` chỉ xuất cấu trúc đề (lớp, chương, kỳ thi, số câu, tỉ lệ mức độ); ma trận, chọn ID và số liệu do Python rút, hạt giống `secrets.randbelow` rút trên máy chủ mỗi đề; `GenerateExamAutoRequest` không có trường hạt giống (gửi thừa `seed` bị bỏ qua). Mô phỏng 6 lần cùng một JSON (lớp 10, HeSo1, chương 1 và chương 3): 6/6 bộ ID khác nhau, 6/6 bộ số liệu khác nhau.
- Tệp mới `data/prompts/GenerateExam_RequestParser.md`, `DocPhieuTraLoi.md`, `CHV_Grader.md` (nguyên văn, khối "ĐÂY LÀ BẢN CHÍNH THỨC" ghi node, webhook, ai gọi). `CHV_GiaSu` không có tệp riêng: System Message là `{{ $json.body.lenh_he_thong }}`, do `gia_su_service.py` dựng. `docs/18_PROMPT_LIBRARY.md`: bảng 5 AI đang chạy, phần giải thích vì sao prompt không chạm tới ngẫu nhiên, quy tắc "prompt không bao giờ xuất hạt giống, ID câu hay số liệu", hai chỗ lệch prompt - mã nguồn ghi lại chưa sửa (dấu thập phân Phần III khi chấm ảnh phiếu; tên khoá `diem` trong `CHV_Grader`). `docs/06`: xong tồn đọng #6.
- Test `tests/test_ngau_nhien_khong_qua_ai.py`: API không nhận hạt giống từ ngoài; cùng một JSON cấu trúc gửi 5 lần ra 5 bộ số liệu khác nhau (chương 1, chương 3); mỗi AI trên n8n có bản ghi prompt. Test toàn bộ đạt (trừ các test đã biết).

## 2026-10-21 - Đồng nhất các trường giữa prompt n8n và Python (chấm bằng ảnh, kỳ thi, chương)
- Cô Lan: "đồng nhất các trường với nhau, không để mâu thuẫn xảy ra". Nguyên tắc: trường nào Python biết thì Python đặt; từ AI chỉ lấy phần AI đọc / chấm được, rồi chuẩn hoá. Bảng đối chiếu đầy đủ: `docs/18_PROMPT_LIBRARY.md` mục "21/10/2026 (lần 2)".
- `answer_parser_service.chuan_hoa_dap_an_ngan`: dấu chấm và dấu phẩy thập phân như nhau, `{,}` là phẩy, `−` là `-` (dùng cho cả `/grade` trên web và chấm bằng ảnh phiếu).
- `grade_photo_service.py`: trả lời ngắn so bằng `chuan_hoa_dap_an_ngan` (trước so nguyên chuỗi, không bỏ `$` → `$-5,5$` không bao giờ khớp); câu Đúng/Sai nay CHẤM từ phiếu (`"D"`/`"S"`) theo số ý đúng như `/grade`; tự luận: `loai_cau`, `diem_toi_da`, `chuong`, `bai` do Python đặt, điểm AI (khoá `dung_sai_hoac_diem`, nhận cả `diem`) ép số, chặn `[0; diem_toi_da]`, làm tròn 0,25, không đọc được thì `loi_cham`; `_boc_json` đọc được `{"output": "..."}` và ```` ```json ````; tổng điểm câu Đ/S theo `diem_dat_duoc`.
- `exam_scope_service.KI_THI_BI_DANH`: `hoc_ky_1/2` (slug prompt RequestParser được phép trả) = `cuoi_ky_1/2`; trước đây đề "học kỳ" hỏng. `exam_blueprint_service.build_blueprint`: `pham_vi_chuong` không phải `chuong_x` hay một số (RequestParser trả `chua_xac_dinh`) báo lỗi 400 rõ ràng thay vì lỗi 500; kỳ thi lạ báo phải chọn giữa kỳ / cuối kỳ.
- `data/prompts/DocPhieuTraLoi.md` (ví dụ `"-12,5"`), `data/prompts/CHV_Grader.md` (`dung_sai_hoac_diem`, `"TL"`): khối đầu tệp có bảng trường phải khớp. Cô Lan dán đúng các dòng đó sang n8n (chưa dán vẫn chấm đúng).
- Test `tests/test_cham_anh_dong_nhat.py` (giả lập hai webhook n8n), `tests/test_dong_nhat_request_parser.py` (đọc thẳng tệp prompt: mọi slug kỳ thi máy chủ đều nhận, tên trường khớp `exam_rules.json` và API). Test toàn bộ đạt (trừ các test đã biết).

## 2026-10-21 - Đưa dạng "Vầng trăng của người lính" (bài thơ Đồng chí) vào lưu trữ
- Cô Lan: "bài thơ Đồng chí tôi thấy không hay, chuyển vào nháp, sau này tôi chỉnh lí lấy lại sau".
- Rút 6 hàm `L10_C3_B6_VD036_MC_W_01/_02`, `SA_W_01/_02`, `TL_O_01/_02` cùng hàm phụ `_TR_DAN`, `_tr_ng`, `_tr_d_th`, `_tr_bo1`, `_tr_hinh1`, `_tr_cau1`, `_tr_bo2`, `_tr_hinh2`, `_tr_cau2`, `_tr_mc_sa`, `_tr_tl` khỏi `L10_C3.py` sang `data/luu_tru/L10_C3_luu_tru.py` (chạy thẳng tệp này xem được cả 11 hàm lưu trữ); 3 dòng Mapping (bối cảnh `trang_dong_chi`) sang `L10_C3_mapping_luu_tru.json` (trường `luu_tru`); 19 mục từ điển tiếng Anh sang `en_L10_C3_luu_tru.json`; dịch lại bản tiếng Anh. Test riêng của dạng chuyển thành `data/luu_tru/kiem_L10_C3_trang_dong_chi.py` (bộ test chung không chạy; chạy riêng: 9 đạt). Bỏ ba ID khỏi `CHO_PHEP_NHIEU_HAM`. Quy trình: `docs/26` mục 4c (thêm ví dụ thứ hai).
- `kiem_tuong_duong.py L10_C3 5`: 571 hàm lệch 0; `kiem_id_mc_sa.py L10_C3`: lệch/chéo 0. Test toàn bộ đạt (trừ các test đã biết).

## 2026-10-21 - `L10_C3_B6_NB034_MC_A`: phương án "khác thì khác hết, giống thì giống hết"; gộp `NB034_MC_B_02` vào
- Cô Lan (xem một đề lớp 10): câu "công thức nào sai" có hai phương án cùng một nội dung ($S = \dfrac{1}{2}a\cdot h_a$ và $S = a\cdot h_a$ - nhìn là đoán được) trong khi các câu khác bốn phương án khác hẳn nhau: "đã khác thì khác hết, đã giống là giống hết, hỏi một đơn vị kiến thức duy nhất". Cùng đề có hai câu cùng hỏi công thức diện tích đúng/sai (`NB034_MC_A_02` và `NB034_MC_B_02`) vì hai ID khác nhau: "cùng hỏi công thức diện tích thì phải cùng một". Cô chọn gộp; câu định lí sin `NB033` vẫn được ra cùng đề (đơn vị kiến thức khác).
- `L10_C3.py`: bảng họ công thức `_C3_HO_CT` (năm đơn vị: hai cạnh và góc xen giữa, cạnh và đường cao, $R$, $r$, Heron; mỗi họ ít nhất 3 dạng đúng, 4 dạng sai, kèm hàm thử số). `_c3_nb034_phuong_an`: một nửa số câu bốn phương án thuộc bốn họ khác nhau, một nửa cả bốn phương án cùng một họ. `NB034_MC_A_01` (chọn đúng), `_02` (chọn sai) dùng chung; ký hiệu đầu đề thêm $h_b$, $h_c$. Bỏ hàm `NB034_MC_B_02` (nội dung gộp vào `MC_A`); `NB034_MC_B` chỉ còn `_01` (chọn công thức phù hợp với dữ kiện) nên bỏ khỏi `CHO_PHEP_NHIEU_HAM`. Mapping: Dang của `NB034_MC_A`, `SA_A` ghi đủ các họ công thức (bản trả lời ngắn `SA_A_01` vốn đã có đủ).
- Tiếng Anh: 15 mục từ điển mới, bỏ 14 mục chỉ bản cũ dùng; `kiem_tuong_duong.py L10_C3 5`: lệch 0; `kiem_id_mc_sa.py L10_C3`: lệch/chéo 0.
- Test `tests/test_l10_c3_nb034_phuong_an.py`: mọi công thức đúng/sai kiểm bằng số trên 40 tam giác ngẫu nhiên; 300 câu mỗi hàm: bốn phương án thuộc 1 họ hoặc 4 họ (có cả hai kiểu), đáp án đúng kiểu hỏi, ba nhiễu ngược lại, không trùng; `NB034_MC_B` chỉ còn một hàm. Test toàn bộ đạt (trừ các test đã biết).
## 2026-10-21 - Nút "📘 Đúng chương trình" / "🚀 Nâng cao thêm" cho học sinh ở khung chat
- Cô Lan: học sinh nhiều khi chỉ muốn đề đúng yêu cầu cần đạt, nhiều khi muốn vượt; cần nút bấm nhanh như lựa chọn "Chỉ theo YCCĐ" của giáo viên nhưng nói đơn giản hơn vì học sinh không hiểu "YCCĐ".
- `app/templates/chat/chat.html`: hàng nút "Mức luyện tập: 📘 Đúng chương trình | 🚀 Nâng cao thêm" kèm một dòng giải thích ngắn, đặt dưới ô nhập tin nhắn, trong form "Tạo đề mới" và trong khung xác nhận cấu trúc đề. Mặc định "Đúng chương trình"; lựa chọn nhớ trong trình duyệt (localStorage `chv_muc_luyen`). Gửi `chi_yccd` ở cả hai lời gọi thẳng `/api/exam/generate-pdf-auto` và ở tin nhắn `/chat`. Chữ tiếng Anh thêm vào `data/i18n/en_ui.json` (Standard curriculum / Extra challenge).
- Máy chủ: `GenerateExamAutoRequest.chi_yccd` (`null` thì tra theo hội thoại); `/chat` nhận trường `chi_yccd` và ghi theo `conversation_id` (`tuy_chon_de_service.dat_chi_yccd`, ghi gộp, không xoá lựa chọn "Kèm bản tiếng Anh") nên đề tạo bằng tin nhắn qua n8n cũng theo đúng nút, n8n không phải sửa; `blueprint.chi_yccd` lưu theo đề, "Làm đề khác" giữ lựa chọn của đề gốc. Đã kiểm mọi chương lớp 10, 11, 12 (hệ số 1 và giữa kỳ / cuối kỳ): chế độ "Đúng chương trình" không thiếu câu nào.
- `docs/05` ghi trường mới. Test `tests/test_muc_luyen_hoc_sinh.py`. Chụp màn hình trang chat ở 360 px và 1280 px: không tràn ngang. Test toàn bộ đạt (trừ các test đã biết).

## 2026-10-21 - `L10_C4_B8_VD040_C` (kéo vật lên dốc): khoá góc nghiêng theo thực tế
- Cô Lan: "độ nghiêng không hợp lý, độ nghiêng của một dốc chỉ từ khoảng nào đến khoảng nào thôi, khoá độ dốc cho hợp lý" (đề ra "xe chở hàng lên dốc $40^\circ$"). Trước đây mọi bối cảnh rút góc 10 đến 45 độ.
- `_B8_DOC_NGHIENG`: người kéo xe chở hàng 8 đến 15 độ; bộ đội kéo pháo qua đường núi 15 đến 30 độ (bài SGK dùng $30^\circ$); tời kéo khúc gỗ 10 đến 30 độ. Mốc so sánh: đường ô tô miền núi (TCVN 4054) dốc dọc chỉ khoảng 10 % (khoảng 6 độ), con phố dốc nhất thế giới khoảng 35 % (khoảng 19 độ). Góc vẫn ngẫu nhiên (số nguyên) trong khoảng.
- Hình `_b8_hinh_doc` cho dốc thoải: vật đặt cao hơn trên dốc (dưới 20 độ), mũi tên $\overrightarrow{F}$ dài tối thiểu 1 (theo tỉ lệ thì lọt dưới vật), nhãn góc đặt xa đỉnh để không đè lên hai cạnh. Đã dịch hình ở 8, 10, 12, 13, 15, 22, 30 độ để xem.
- Test `tests/test_l10_c4_b8_vd040_bc.py` thêm: góc nằm đúng khoảng của từng bối cảnh và vẫn đổi ngẫu nhiên. Bản tiếng Anh dịch lại, `kiem_tuong_duong.py L10_C4 5`: lệch 0. Test toàn bộ đạt (trừ các test đã biết).
- Bổ sung cùng ngày (cô Lan: "toạ độ điểm O phải là tâm của hình chữ nhật chứ"): trong hình `_b8_hinh_doc`, $O$ nay là TÂM của vật hình chữ nhật (trước là trung điểm cạnh đáy, chỗ chạm mặt dốc); ba lực $\overrightarrow{P}$, $\overrightarrow{w}$, $\overrightarrow{F}$ đặt tại tâm, chữ $O$ ghi trong vật. Mũi tên trọng lực kéo dài cho ngọn xuống hẳn dưới mặt đất (chữ $P$ không đè đường nằm ngang); $\overrightarrow{w}$, $\overrightarrow{F}$ vẽ cùng tỉ lệ nên tam giác lực vẫn đúng hình dạng.

## 2026-10-22 - `L10_C1_TF_B_02`: ý b) hỏi phần tử của $B$, ý c) hỏi số phần tử của $B$
- Cô Lan (xem đề trên web): ý a) ($-3 \in A$) và ý b) ($8 \in A$ và $-4 \in A$) giống nhau quá; ý c) (tập $A$ có đúng 256 tập con) quá khó. Cô muốn b) hỏi phần tử của tập $B$ ($0 \in B$, $m \in B$, $m \notin B$...), c) hỏi tập $B$ có 1 hay 2 phần tử.
- `L10_C1.py`, hàm `L10_C1_TF_B_02`: $B = \{r; m\}$ ($r$ là nghiệm cố định, thuộc $A$).
  - Ý b) (TH): đúng $r \in B$, $m \in B$, "$r \in B$ và $m \in B$"; sai $r \notin B$, $m \notin B$, $B = \varnothing$. Đề dạng $x(x - m) = 0$ thì $r = 0$, ra đúng "$0 \in B$".
  - Ý c) (VD): số phần tử của $B$ phụ thuộc $m$ nên phát biểu LUÔN kèm điều kiện của $m$ (không kèm thì không xét được đúng sai). Đúng: "Khi $m = r$, $B$ có đúng 1 phần tử", "Khi $m = v$, $B$ có đúng 2 phần tử" ($v \ne r$, rút ngẫu nhiên trong $[-6; 6]$), "$B$ có đúng 1 phần tử khi và chỉ khi $m = r$"; sai: đổi ngược số phần tử ở hai câu đầu, "Với mọi $m$, $B$ luôn có đúng 2 phần tử".
  - Ý a), d) giữ nguyên. Bước tìm $A$ (trước nằm ở lời giải ý b) cũ) chuyển vào lời giải ý d). Bỏ các phát biểu liệt kê $A$, tổng các phần tử, số tập con.
- Tiếng Anh: 12 mục từ điển mới trong `data/i18n/bank/en_L10_C1.json`, dịch lại bằng `scripts/dich_ngan_hang.py dich` (chưa dịch 0, lỗi 0); 200 hạt giống: bản Việt và bản Anh cùng số liệu. `kiem_tuong_duong.py L10_C1 5`: lệch 1, là `L10_C1_NB015_TH014_TL_A_01` có từ trước (bản gốc trước khi sửa cũng lệch đúng chỗ này), không liên quan.
- Test `test_cau_dung_sai.py`, `test_tf_nhieu_dung_sai.py`, các test ngân hàng trong `test_ngan_hang_anh.py`: đạt (221 đạt, 3 bỏ qua). Sinh thử 300 câu: chạy được, mỗi ý có ít nhất 3 phát biểu đúng và 3 phát biểu sai.

## 2026-10-22 - Trang Chat AI: năm lỗi cô Lan báo (lời giải lẫn vào đề, Classroom, hỏi lại đề cũ, lẫn Anh - Việt, mất cuộc chat khi đổi ngôn ngữ)
- **Lời giải lẫn vào chỗ đề** ("có lúc xuất đề ra cả lời giải"): khi CHV_Fun hiểu nhầm yêu cầu tạo đề thành tải lời giải, n8n trả về tệp LỜI GIẢI của đề gần nhất mà `chat.py` vẫn chào "Xong đề rồi đó!" và hỏi "Làm bài trực tiếp". Nay `_la_tep_loi_giai_de_gan_nhat` so từng byte tệp n8n trả với tệp lời giải của đề gần nhất: trùng mà tin nhắn không xin lời giải thì nói rõ "Đây là LỜI GIẢI của đề gần nhất... muốn đề mới bấm Tạo đề mới", không hiện nút làm bài, ghi cảnh báo vào log máy chủ (để soát lại prompt CHV_Fun khi gặp).
- **Chưa đẩy được lên lớp (Classroom)**: lí do thất bại trước chỉ ghi ở console trình duyệt. `/api/chat/dang-classroom` nay ghi log máy chủ và trả `la_giao_vien`; `lam_bai.html` hiện lí do cho giáo viên, kèm giải thích: tài khoản giáo viên không phải học sinh trong lớp Classroom nên Classroom không giao bài riêng được, muốn thử hãy làm bài bằng tài khoản học sinh. Học sinh vẫn chỉ thấy câu nhẹ nhàng như cũ.
- **"Hỏi lại đề cũ" không thấy ô chọn câu**: bảng chọn câu nằm dưới ô nhập (chân trang), ở màn hình laptop bị đẩy ra ngoài khung nhìn. Nay bảng tạo động ở CUỐI khung chat như một tin nhắn và tự cuộn tới (`layBangHoiDeCu`).
- **Lẫn Anh - Việt**: trang tiếng Anh, hỏi tiếng Việt thì câu trả lời ra "Bạn muốn ask about the lesson trong đề vừa làm correct không?" do bộ dịch theo cụm từ. `i18n_service.dich_json` nay dịch TRỌN VẸN hoặc giữ nguyên (`_dich_tron_ven`: dịch xong còn chữ Việt thì giữ câu gốc); câu mở bảng hỏi bài viết sẵn bản tiếng Anh theo ngôn ngữ trang. **Chữ "quả" rớt lại trong ô chat**: bấm Enter khi bộ gõ tiếng Việt chưa chốt chữ cuối; nay Enter lúc đang ghép chữ (`isComposing`, mã 229) không gửi.
- **Đổi Tiếng Việt / English mất cuộc chat**: (a) phần hỏi gia sư không được lưu - `/api/giasu/hoi` nhận `conversation_id`, lưu câu hỏi và gói trả lời (`loai_phan_hoi` "gia_su") vào `chat_history`, mở lại hội thoại vẽ lại y hệt (`htmlTraLoiGiaSu`); (b) địa chỉ trang không có `?cid=` nên tải lại là chat mới - nay ghi `?cid=` ngay khi gửi tin, tạo đề, hỏi gia sư (`ganCidVaoUrl`), chat mới thì xoá. Nội dung đã lưu giữ nguyên ngôn ngữ lúc hỏi (không dịch lại).
- Kiểm bằng Chromium (máy chủ chạy tại chỗ, giả lập dữ liệu): bảng chọn câu nằm trong khung chat, trong khung nhìn; bấm câu 3 thì máy chủ lưu hai dòng (hỏi, đáp gia sư). Test `tests/test_chat_loi_22_10.py`. Test toàn bộ đạt (trừ các test đã biết).

## 2026-10-22 - Khung nhập chat gọn hơn (điện thoại)
- Cô Lan (ảnh, khoanh đỏ): bỏ phần "(đề có cả Việt và Anh, tải về là .zip; không tick thì chỉ có bản tiếng Việt)" và phần đuôi lưu ý "Các chương khác chưa có tiếng Anh (bản tiếng Việt của đề vẫn được tạo đầy đủ)" - mở trên điện thoại quá tốn chỗ, vào "Hỏi lại đề cũ" nhìn chật chội.
- Ô tick nay chỉ ghi "Kèm bản tiếng Anh" (khung nhập và form tạo đề). `i18n_service.luu_y_pham_vi_tieng_anh` rút còn "Lưu ý: bản tiếng Anh hiện mới có đến Lớp 10: Chương 1-4." (giữ phạm vi chương, bỏ câu giải thích; dùng chung ở chat, trang làm bài, trang ra đề giáo viên). Trên điện thoại (dưới 640 px) ẩn dòng giải thích dưới hai nút mức luyện tập ở khung nhập (vẫn hiện trong form; giữ ngón tay lên nút thấy giải thích qua `title`).
- Chụp ở 390 px: bảng "Hỏi lại đề cũ" nằm trong khung chat, đủ các câu; khung nhập gọn, không tràn ngang.

## 2026-10-22 - Trang Chat AI: hỏi toán trong chat, ô hỏi tiếp, không đưa lời giải lúc vừa tạo đề, bản tiếng Anh qua n8n
- **Hỏi toán trong chat bị từ chối** ("hỏi về toán nhưng không biết toán"): chỉ câu kiểu "không hiểu / giảng lại" VÀ đề đã nộp bài mới được máy chủ chặn trước n8n; câu khác (vd "câu 3 sao ra 5 vậy", "cos 60 bằng bao nhiêu") rơi xuống CHV_Fun - AI chỉ lo tạo đề - nên bị từ chối. Thêm `gia_su_service.la_cau_hoi_toan` (nhận rộng: nhắc số câu/bài, từ ngữ toán học; không cướp yêu cầu tạo đề, xin lời giải, hỏi cách dùng web). Hội thoại có đề -> mở bảng chọn câu (chưa nộp bài thì bảng nhắc nộp bài trước), bấm câu nào thì gửi CHÍNH câu học sinh đã gõ (`cau_hoi_goc`) cho thầy/cô AI, vẫn không đoán số câu. Chưa có đề -> máy chủ nói rõ cách hỏi bài (tạo đề, làm và nộp, bấm câu), không gọi n8n. Không làm phần AI tự giải bài toán bất kì (giữ nguyên tắc: thầy/cô AI giảng dựa trên lời giải chuẩn do Python sinh).
- **Ô hỏi tiếp ngay dưới câu trả lời của gia sư** (như trang kết quả `lam_bai.html`): `htmlHoiTiep` / `guiHoiTiep`, gửi kèm 6 lượt gần nhất (`lich_su`) và `conversation_id`; Enter khi đang gõ tiếng Việt không gửi. Máy chủ lưu thêm `hoi` (de_id, so_thu_tu, nhãn "PHẦN I câu 2") trong gói trả lời nên mở lại hội thoại vẫn có ô hỏi tiếp đúng câu. Nhãn câu theo phần như trên đề (trước ghi số thứ tự liền mạch, vd "câu 13").
- **Tạo đề trong chat có luôn liên kết "Lời giải của đề này"**: bỏ liên kết lúc vừa tạo đề (n8n). Chọn "Không, để làm trên giấy" (hoặc mở lại hội thoại cũ) chỉ có nút "📖 Mình làm xong rồi, xem lời giải", bấm mới hiện liên kết. Làm trên web thì lời giải từng câu có ở trang kết quả sau khi nộp. Gõ "cho tôi lời giải" vẫn ra tệp như cũ.
- **Tick "Kèm bản tiếng Anh" mà chỉ có bản Việt**: máy chủ đã sinh bản Anh song sinh, nhưng chat (đường n8n) đưa thẳng tệp PDF tiếng Việt n8n chuyển lại. Nay đề có `de_id` thì liên kết là `/api/exam/tai-de/<id>?ngon_ngu=ca-hai` (.zip Việt + Anh) khi có bản Anh (`exam.thong_tin_tai_de`, cho cả học sinh và giáo viên vì chính họ vừa tick), giống form tạo đề nhanh và khung xác nhận (`/api/exam/de-gan-nhat` trả thêm `url_tai`, `co_ban_tieng_anh`, `chi_yccd`).
- **Nút "Đúng chương trình / Nâng cao thêm" có tác dụng khi chat không?** Có: `/chat` ghi lựa chọn theo hội thoại, `/generate-pdf-auto` tra lại (test `test_api_tu_n8n_tra_theo_hoi_thoai`). Để thấy được, câu báo đề xong nay ghi rõ "Mức: 📘 Đúng chương trình / 🚀 Nâng cao thêm" và tình trạng bản tiếng Anh (có .zip, hoặc "chương này chưa có bản tiếng Anh") ở cả ba đường tạo đề.
- Kiểm bằng Chromium (máy chủ chạy tại chỗ, giả lập n8n và gia sư) ở 1280 px và 390 px: gõ "câu 2 sao ra 5 vậy" -> bảng chọn câu nhắc "Câu hỏi của bạn là về câu nào?" -> bấm câu 2 -> trả lời có ô hỏi tiếp -> hỏi tiếp ra bong bóng trong khung; tạo đề không có liên kết lời giải, chọn làm trên giấy -> nút -> liên kết. Không tràn ngang. Test `tests/test_chat_loi_22_10_b.py`; sửa `test_gia_su.py` (chưa có đề: không gọi n8n nữa) và `test_chat_loi_22_10.py`. Test toàn bộ đạt (trừ các test đã biết).

## 2026-10-22 - Gia sư AI Mức B: dùng thêm tài liệu lí thuyết của cô để giải thích khái niệm
- Cô Lan (ảnh): ở câu giải phương trình chứa căn, học sinh hỏi tiếp "tập rỗng là tập gì" thì gia sư từ chối "nằm ngoài phần thầy/cô đã chuẩn bị". Đúng quy tắc Mức A (AI chỉ được dùng đề, đáp án, lời giải mẫu do Python sinh; lời giải mẫu dùng kí hiệu $\varnothing$ mà không định nghĩa), nhưng quá chặt: khái niệm đó có trong tài liệu lí thuyết của cô. Cô chốt "làm Mức B luôn" (nằm trong kế hoạch, docs/23 mục 8b).
- `app/services/ly_thuyet_service.py` (mới): cắt mục lí thuyết của 28 tệp lớp 10 (`data/ly_thuyet`, tra qua `anh_xa.json`), làm sạch LaTeX (bỏ TikZ, khung; giữ công thức), tìm đúng đoạn theo từ khoá câu hỏi trong mọi bài của lớp (khái niệm như tập rỗng dùng ở mọi chương), ưu tiên bài của câu đang hỏi; bài khác chỉ lấy khi trùng cụm hai từ. Tối đa 3 đoạn khoảng 700 token. Không gọi thêm mô hình, không vectơ. Chi tiết docs/23 mục 8d.
- `gia_su_service`: có đoạn tài liệu thì câu lệnh là Mức B - giải thích khái niệm theo ĐÚNG tài liệu, chỉ từ chối khi cả lời giải mẫu lẫn tài liệu đều không nói tới, kết bằng "Em xem lại: bài …, mục …"; vẫn cấm tự tính, cấm số khác lời giải mẫu, cấm kiến thức ngoài hai nguồn. Không có đoạn tài liệu (vd "Giảng lại câu 2") thì câu lệnh Mức A giữ nguyên văn. Bản tiếng Anh tương ứng.
- Giao diện (khung chat và trang kết quả): dưới câu trả lời có khung thu gọn "📚 Tài liệu lí thuyết thầy/cô đã dùng - chỗ cần học lại" (bài, mục, đoạn trích) - học sinh biết chỗ học lại, cô thấy ngay nếu AI nói lệch tài liệu.
- Kiểm: "tập rỗng là tập gì" ở câu L10_C6_B18 ra đoạn "Tập rỗng: là tập hợp không chứa phần tử nào" (bài Tập hợp); "định lý sin", "tổ hợp chập k", "vectơ pháp tuyến", "tập con", "vì sao phải thử lại nghiệm" ra đúng bài, đúng mục. Chụp khung chat bằng Chromium (máy chủ chạy tại chỗ, giả lập câu trả lời của n8n). Test `tests/test_gia_su_muc_b.py` (47); test toàn bộ đạt (trừ các test đã biết). Chưa thử với mô hình thật trên n8n.
- Giới hạn: chỉ lớp 10 (lớp 11, 12 chưa ánh xạ tệp lí thuyết); câu hỏi gõ tiếng Anh không khớp từ khoá tiếng Việt.

## 2026-10-22 - Gia sư AI Mức B: chỉ tìm tài liệu trong các chương đã học
- Cô Lan (ảnh): câu Chương 6 (phương trình chứa căn), hỏi "tập rỗng là tập gì" thì ngoài đoạn định nghĩa tập rỗng (Chương 1) còn kéo thêm đoạn "Tổ hợp" (Chương 8, chưa học) - "chạy ra kiến thức khác". Cô chọn: chỉ tìm trong các chương ĐÃ HỌC (Chương 1 đến chương của câu đang hỏi), không chỉ đúng một chương vì định nghĩa tập rỗng nằm ở Chương 1.
- `ly_thuyet_service.tim_doan`: lọc kho tài liệu theo số chương (`_so_chuong`) trước khi tính điểm. Câu Chương 6 hỏi "tập rỗng" nay chỉ còn đoạn bài Tập hợp. Test `test_gia_su_muc_b.py` thêm 4 trường hợp (không lấy chương chưa học).

## 2026-10-22 - `L10_C3_B6_VD036_TL_I`: biến thể Lê Thị Riêng dùng ẢNH CHỤP bản đồ thật (gộp TL_P)
- Cô Lan: "không thấy bài công viên Lê Thị Riêng `L10_C3_B6_VD036_TL_I` có ảnh thực tế, vẫn chỉ có ảnh vẽ TikZ". Câu ảnh thật làm ngày 21/10 nằm ở ID RIÊNG `TL_P_01`, còn hai biến thể Lê Thị Riêng của `TL_I` (_02 công viên, _03 khu vực rãnh mộ) vẫn vẽ TikZ. Cô chọn: để ảnh thật THAY hình TikZ của Lê Thị Riêng.
- `L10_C3.py`: câu ảnh thật (lục giác $MNPQRS$ khu vực tìm kiếm mở rộng, Heron bốn lần) nay là `L10_C3_B6_VD036_TL_I_02`; bỏ `TL_I_02`, `TL_I_03` vẽ TikZ cũ và hàm `_ltr_tl`; bỏ ID `TL_P`. `TL_I` còn `_01` Cổng Trời, `_02` Lê Thị Riêng ảnh thật, `_04` Pác Bó (giữ số `_04` để không đổi ID của câu Pác Bó). Chọn `TL_I` thì mỗi bối cảnh 1/3. Trắc nghiệm `MC_J`, trả lời ngắn `SA_J` biến thể Lê Thị Riêng vẫn vẽ TikZ như cũ.
- `data/mapping/toan10/L10_C3.json`: xoá dòng `TL_P`; mô tả dạng của `MC_J`, `SA_J`, `TL_I` (giữ giống nhau) thành "… chia thành các tam giác biết ba cạnh (Heron)", ghi chú biến thể ảnh thật. Bản tiếng Anh dịch lại (chưa dịch 0, lỗi 0); `kiem_tuong_duong.py L10_C3 5`: 566 hàm lệch 0; `kiem_id_mc_sa.py L10_C3`: lệch 0.
- Test: `test_hinh_anh.py`, `test_cham_anh_dong_nhat.py` đổi sang `TL_I_02`; `test_l10_c3_le_thi_rieng.py` thay test hai biến thể TikZ bằng test "biến thể Lê Thị Riêng của TL_I là câu ảnh thật, không còn TL_P". `docs/26` mục 4d đổi ví dụ. Test toàn bộ đạt (trừ các test đã biết).

## 2026-10-22 - `L10_C3_B6_VD036_MC_J`, `SA_J`: biến thể Lê Thị Riêng cũng dùng ẢNH CHỤP bản đồ thật
- Cô Lan: "`L10_C3_B6_VD036_MC_J` vẫn không ra được map của Lê Thị Riêng". Sau khi `TL_I_02` dùng ảnh thật, trắc nghiệm `MC_J` và trả lời ngắn `SA_J` biến thể Lê Thị Riêng (_02 công viên, _03 khu vực) vẫn vẽ TikZ.
- `L10_C3.py`: `MC_J_02`, `SA_J_02` nay là câu trên ảnh bản đồ thật như `TL_I_02`: diện tích lục giác $MNPQRS$ khu vực tìm kiếm mở rộng (Heron bốn lần, VDC). Nhiễu trắc nghiệm: quên tam giác lớn nhất / nhỏ nhất, cộng trùng tam giác nhỏ nhất. Trả lời ngắn 4 chữ số. Bỏ `MC_J_03`, `SA_J_03` và các hàm vẽ TikZ cũ (`_ltr_bo`, `_ltr_cau`, `_ltr_mc_sa`); phần đề bài và lời giải tổng dùng chung `_ltr_anh_de_bai`, `_ltr_anh_giai_tong` (TL_I_02 sinh ra y hệt trước, kiểm 100 hạt giống). Ba ID còn `_01` Cổng Trời, `_02` Lê Thị Riêng ảnh thật, `_04` Pác Bó.
- Trang làm bài: hình nằm NGAY TRONG đề bài (giữa phần dẫn và câu hỏi, không bọc `\immini`) trước đây sẽ in nguyên mã TikZ ra chữ; `answer_parser_service.de_bai_cho_web` bỏ mã TikZ và khối center rỗng (ảnh vẫn hiện từ trường `hinh`); gia sư nhận "(Hình vẽ: xem bản PDF)" thay cho mã TikZ. PDF, Word giữ nguyên.
- Tiếng Anh: 5 đoạn dùng lại bản dịch cũ (chỉ khác xuống dòng), 1 đoạn mới; chưa dịch 0, lỗi 0; `kiem_tuong_duong.py L10_C3 5`: 564 hàm lệch 0; `kiem_id_mc_sa.py L10_C3`: lệch 0. `tests/test_l10_c3_le_thi_rieng.py` viết lại cho câu ảnh thật (tính lại Heron độc lập, MC 4 phương án khác nhau, SA ≤ 4 kí tự, web không in mã TikZ). Test toàn bộ đạt (trừ các test đã biết).
## 2026-10-22 - Chat: n8n hỏng thì máy chủ tự đọc yêu cầu tạo đề rõ ràng
- Cô Lan (ảnh): gõ "Lớp 10, thi giữa kỳ 1" thì chat báo "AI chưa xử lý được yêu cầu này" - n8n trả về JSON rỗng/hỏng (log máy chủ ghi `LOI CHAT: n8n tra ve JSON rong/khong hop le. Body: ...`). Từ máy của Claude không gọi được tới n8n để xem Execution, nên chưa biết node nào hỏng; cần mở tab Executions của workflow chat trên n8n để xem.
- Trong lúc đó, theo "Ưu tiên Code hơn AI" (docs/00): `app/services/yeu_cau_de_service.py` đọc yêu cầu RÕ RÀNG bằng biểu thức chính quy - lớp 10/11/12 + giữa kỳ / cuối kỳ / học kỳ 1, 2 (HeSo2_HeSo3), hoặc lớp + chương N (HeSo1, kiểm tra thường xuyên). Không đọc số câu, tỉ lệ: cấu trúc mặc định của `exam_rules.json` (nói rõ trong câu xác nhận). Thiếu lớp hoặc thiếu kỳ thi/chương thì không đoán.
- `chat.py` `_du_phong_tao_de`: chỉ dùng khi n8n hỏng (JSON rỗng/hỏng, mất kết nối sau 2 lần thử, phản hồi lạ) - trả khung "xac_nhan_de" như RequestParser, người dùng vẫn bấm "Đồng ý, tạo đề" (nút mức luyện tập, ô tiếng Anh đi kèm như thường). Đọc không được thì báo lỗi như cũ. Tiếng Anh: câu xác nhận viết sẵn bản Anh. Test `tests/test_chat_du_phong_tao_de.py`.

## 2026-10-23 - Chat: dự phòng khi n8n hỏng đọc thêm lớp trong hồ sơ, loại câu, câu hỏi cách dùng; gửi đủ số 0 của cấu trúc đề
- Cô Lan (ảnh): "tôi cần đề chuyện tập thêm chương 3, phần tự luận" và "tôi không biết cách tạo đề" đều báo "AI chưa xử lý được" - n8n trả phản hồi rỗng/hỏng ngay cả với câu hỏi cách dùng, nên lỗi nằm ở chặng CHV_Fun → Edit Fields (`{{ JSON.parse($json.output) }}` hỏng khi mô hình trả lệch định dạng) hoặc mô hình OpenRouter; cần xem tab Executions để chốt. Cô chọn giữ nguyên luồng n8n (sắp nộp sản phẩm, tiết kiệm token).
- `yeu_cau_de_service`: không nói lớp thì lấy lớp trong hồ sơ học sinh (`chat.lop_trong_ho_so`, `profiles.khoi`); đọc loại câu - "phần / chỉ / riêng <loại>" chỉ ra loại đó (loại khác 0), "<n> câu <loại>" đúng n câu; câu xác nhận ghi đúng số câu từng loại. `tra_loi_cach_dung`: câu hỏi cách dùng ("không biết cách tạo đề", "hướng dẫn", "làm sao để tạo đề") được trả lời bằng hướng dẫn soạn sẵn (Việt / Anh). Cả hai chỉ dùng khi n8n hỏng.
- `chat.html` `xacNhanTaoDe`: gửi cả số câu bằng 0 (trước đây `if (ct.trac_nghiem)` bỏ số 0 nên máy chủ lấy số mặc định - yêu cầu "chỉ tự luận" của RequestParser vẫn ra cả trắc nghiệm). Đã kiểm `build_blueprint` + `select_questions` với cấu trúc chỉ 3 tự luận: ra đúng 3 câu tự luận.
- Test `tests/test_chat_du_phong_tao_de.py` thêm 4 trường hợp.

## 2026-10-23 - Khung chat: trò chuyện bình thường + hỏi kiến thức Toán theo tài liệu lí thuyết
- Cô Lan: "tôi cần chat được bình thường như chatbox bình thường khác. Chỉ là các nội dung bên ngoài thì không giải quyết mà hướng người dùng về tạo đề và nội dung toán. Nếu hỏi về kiến thức toán thì AI có thể đọc ngay phần lý thuyết có sẵn để trả lời, chỉ trả lời trong đó." (ảnh: tháng trước CHV_Fun đáp "bạn biết tôi là ai không" rất dễ thương; nay n8n trả rỗng, web báo lỗi).
- `app/services/tro_chuyen_service.py` (mới), gọi mô hình qua webhook GIA SƯ đã có (n8n `gia-su`: `lenh_he_thong` + `cau_hoi`) - không sửa n8n, không thêm node, không trừ lượt hỏi gia sư:
  - `tra_loi_kien_thuc`: câu hỏi kiến thức ("là gì", "định nghĩa", "công thức", "tính chất", "định lý", "thế nào là"..., không nhắc câu nào của đề, không xin tạo đề/lời giải) -> `ly_thuyet_service.tim_doan_tu_do` tìm đúng đoạn trong tài liệu của cô (mọi bài của lớp trong hồ sơ, không có thì lớp 10) -> mô hình CHỈ được trả lời theo đoạn đó, dẫn nguyên văn, không tự tính, không giải bài cụ thể, kết bằng "Xem lại: bài …, mục …". Không thấy đoạn nào thì không gọi mô hình, đi đường cũ. Web hiện câu trả lời + khung "📚 Tài liệu lí thuyết thầy/cô đã dùng" (lưu như gói gia sư, mở lại hội thoại vẫn còn).
  - `tro_chuyen`: khi CHV_Fun (n8n) hỏng mà tin nhắn không phải yêu cầu tạo đề / hỏi cách dùng -> trả lời trò chuyện tự nhiên (kèm 4 tin nhắn gần nhất làm ngữ cảnh); chuyện ngoài Toán thì đáp vui một câu rồi hướng về tạo đề / ôn Toán; không giải bài, không bịa tính năng. CHV_Fun chạy được thì vẫn do CHV_Fun trả lời như cũ.
- `ly_thuyet_service`: tách phần chấm điểm thành `_tim_trong_kho`; `tim_doan_tu_do` (mọi bài ngang nhau, trùng một từ hiếm như "tan", "trung vị" cũng lấy); bỏ "sai", "đúng" khỏi danh sách từ đệm (để "phương sai" tìm được).
- `chat.py`: `_du_phong_tao_de` chạy trong threadpool (có gọi mạng). Test `tests/test_tro_chuyen.py`.

## 2026-10-23 - Prompt CHV_Fun v2.7: trò chuyện tự nhiên, khớp tính năng mới, chỉ dán phần lệnh
- `data/prompts/CHV_Fun.md`: Rule 7 thành "TRÒ CHUYỆN / NGOÀI PHẠM VI" (trò chuyện như người bạn, chuyện ngoài Toán đáp vui một câu rồi hướng về tạo đề / ôn Toán); bỏ "Không trả lời như chatbot"; NHIỆM VỤ + Rule 6 nói rõ câu hỏi kiến thức do máy chủ trả lời theo tài liệu lí thuyết, câu nào vẫn tới CHV_Fun là tài liệu chưa có; Rule 5 thêm hỏi kiến thức, nút mức luyện tập, ô hỏi tiếp, nút xem lời giải. JSON và tên `task` giữ nguyên nên Switch, Code in JavaScript không phải sửa.
- Ô System Message trên n8n đang chứa cả phần ghi chú đầu/cuối tệp `.md` (khoảng 15 KB): bản dán mới chỉ phần lệnh (khoảng 12,5 KB) - đỡ token mỗi lượt dù thêm nội dung. Cô dán lại vào node CHV_Fun.

## 2026-10-23 - 30 lượt hỏi AI mỗi ngày, tính chung thầy/cô AI và khung chat
- Cô Lan: "giới hạn lại số lần hỏi luôn. mỗi ngày hỏi 30 lượt cả đề và chatbox ngoài".
- Dùng chung bảng `gia_su_luot` (đã có cho thầy/cô AI): mặc định `GIA_SU_LUOT_MOI_NGAY` = 30 (trước 20). Trên VPS nếu `.env` đang ghi `GIA_SU_LUOT_MOI_NGAY=20` thì phải sửa thành 30 (hoặc xoá dòng). Giáo viên nâng riêng cho một em ở `/gv/gia-su` như cũ.
- `chat.py`: mọi tin nhắn phải gọi mô hình (gửi n8n, hỏi kiến thức theo tài liệu, trò chuyện dự phòng) kiểm lượt TRƯỚC khi gọi (`_het_luot`) và trừ 1 lượt SAU khi mô hình đã trả lời (`_tru_luot`; n8n hỏng / mất kết nối không mất lượt). Hết lượt: câu báo thân thiện (Việt / Anh), không gọi mô hình; vẫn tạo đề bằng nút "📝 Tạo đề mới" / "Đồng ý, tạo đề" và làm bài bình thường (không tính lượt). Câu máy chủ tự xử lí (mở bảng chọn câu, hướng dẫn soạn sẵn, khung xác nhận dự phòng) không tính lượt.
- Giáo viên / quản trị không giới hạn ở cả khung chat và thầy/cô AI (`gia_su_service.hoi(..., mien_luot=True)`).
- Test `tests/test_luot_hoi_chung.py`; test toàn bộ đạt (trừ các test đã biết).

## 2026-10-23 - Trang Ra đề (tiếng Anh): dịch loại kiểm tra, tên bài, cột "Vận dụng"
- Cô Lan (ảnh `/gv/ra-de` ở English): tên chương đã sang tiếng Anh nhưng tên bài ("Lesson 1. Mệnh đề"), ô chọn loại kiểm tra ("Giữa kỳ 1 (hệ số 2)") và cột "VD" vẫn tiếng Việt - "sao phần có phần không".
- Nguyên nhân: tên chương có trong `data/i18n/en_curriculum.json` và khoá JSON `ten_chuong` được dịch, còn tên bài chưa có từ điển và khoá `ten_bai` không được dịch; nhãn loại kiểm tra nằm trong mã Python (`teacher.KI_THI_HIEN_THI`) nên bộ kiểm tra từ điển (chỉ quét template) không bắt được; "VD" là chữ viết tắt, không dịch riêng được vì chuỗi "VD" còn dùng làm khoá trong JS (chat.html).
- Sửa: `data/i18n/ten_bai_en.json` (82 tên bài lớp 10, 11, 12, cả tên trong `ly_thuyet/anh_xa.json`), `i18n_service.ten_bai_dich` + `dich_json` dịch khoá `ten_bai` theo NGUYÊN TÊN (tệp riêng, không gộp từ điển chung để tên ngắn như "Hàm số" không dịch nửa vời chỗ khác) - áp dụng cả bảng ma trận theo bài và khung tài liệu lí thuyết của gia sư. `en_ui.json` thêm 5 loại kiểm tra (Regular test / Midterm / Final exam, weight) và "Vận dụng" -> "Apply"; `ra_de.html` đổi tiêu đề cột "VD" thành "Vận dụng" (bản Việt), bản Anh là "Apply".
- Test `tests/test_i18n_ra_de.py` (mọi tên bài lớp 10-12 có bản dịch, mọi loại kiểm tra có bản dịch). Test toàn bộ đạt (trừ các test đã biết).

## 2026-10-23 - Khung chat: chốt PHẠM VI - đề theo ngân hàng của GV, kiến thức theo tài liệu của GV
- Cô Lan (ảnh): chat tự tính "7 x 7 bằng 49" rồi rủ "tạo vài đề ôn bảng cửu chương"; học sinh đồng ý ("vâng. tạo cho tôi", "bảng cửu chương mà", "mấy cũng được. miễn tôi rèn luyện được") thì AI hỏi lại số câu, phép nhân mấy đến mấy... mãi mà không làm được (ngân hàng không có bảng cửu chương). Cô chốt: kiến thức ngoài tài liệu lí thuyết GV đưa thì AI không dạy; đề phải theo ngân hàng đề GV đưa, đơn vị kiến thức Toán THPT lớp 10-12.
- `app/services/pham_vi_service.py` (mới), gọi ở `chat.py` TRƯỚC n8n, trả câu soạn sẵn (không gọi mô hình, không tính lượt): `ngoai_pham_vi` (bảng cửu chương; lớp 1-9, tiểu học, THCS khi xin đề / học; môn khác khi xin đề / học; nhờ tính một phép tính như "7x7=?", "7 nhân 7 bằng mấy") -> nói rõ không làm được + danh sách chương; `muon_de_chung_chung` (muốn đề / luyện tập mà không có chương, kỳ thi, tên chủ đề - nhận tên chủ đề bằng cặp âm tiết trong tên chương / bài lớp 10-12 của `data/ppct/`, bản Anh bằng từ trong tên đã dịch) -> danh sách chương của lớp (trong tin nhắn, không có thì hồ sơ; không biết lớp thì hỏi lớp) + cách gõ. Danh sách chỉ gồm chương đã có tệp `data/python_bank/toan<lop>/L<lop>_C<n>.py` (lớp 12 hiện chương 2, 6). Việt / Anh.
- Hỏi kiến thức mà tài liệu lí thuyết không có đoạn nào: trả "Phần này chưa có trong tài liệu lí thuyết của thầy/cô..." (trước đây đi tiếp xuống CHV_Fun).
- `tro_chuyen_service.LENH_TRO_CHUYEN` / `_EN`: thêm PHẠM VI kèm danh sách chương lớp của học sinh, cấm rủ đề ngoài danh sách, cấm tự tính kể cả 7 x 7, không hỏi lại số câu / chủ đề.
- `data/prompts/CHV_Fun.md` v2.8: mục PHẠM VI, Rule 6 thêm nhờ tính phép tính, Rule 7 chỉ gợi ý đề trong phạm vi; bản dán `nhap/CHV_Fun_dan_vao_n8n.txt`. Sổ tay docs/18 thêm mục.
- Test `tests/test_pham_vi_chat.py`.

## 2026-10-23 - Trang English: AI trả lời bằng tiếng Anh; hỏi kiến thức chỉ lấy đúng một bài
- Cô Lan (ảnh, trang English): gõ "mệnh đề rỗng là gì" thì AI trả lời tiếng Việt ("Chào bạn! Dựa trên lý thuyết...") và kéo cả kiến thức tổ hợp vào; trước đó "mệnh đề là gì" báo "chưa có trong tài liệu".
- Tiếng Anh: mô hình nhỏ trả lời theo ngôn ngữ câu hỏi, bỏ qua lệnh "Reply in ENGLISH" trong phần hệ thống. `gia_su_service.goi_mo_hinh_theo_ngon_ngu`: trang English thì gắn lời nhắc "[Reply in ENGLISH only...]" vào cuối câu hỏi; câu trả lời vẫn đa phần tiếng Việt (`la_tieng_viet`: > 8% chữ có dấu) thì gọi lại MỘT lần với lời nhắc mạnh hơn ở đầu phần hệ thống. Dùng cho thầy/cô AI giảng câu, hỏi kiến thức, trò chuyện dự phòng. Trang tiếng Việt không đổi.
- Tìm tài liệu (`ly_thuyet_service`): "mệnh đề" bị cắt còn "mệnh" (vì "đề" nằm trong danh sách từ đệm do "đề bài") nên không tìm được bài Mệnh đề; thêm `_CUM_GIU` (mệnh đề, khoảng cách, tính chất, phần tử, phần bù, bằng nhau...). Hỏi kiến thức tự do: chỉ lấy đoạn của MỘT bài (điểm cao nhất; bằng điểm thì bài học trước, nơi khái niệm được định nghĩa), tên mục chứa đúng thuật ngữ được cộng điểm - "tập rỗng" không còn kéo bài Tổ hợp ("tổ hợp chập 0 là tập rỗng"). Lệnh hỏi kiến thức thêm: chỉ dùng câu nói đúng điều được hỏi.
- Test `tests/test_pham_vi_chat.py` thêm 8 trường hợp.

## 2026-10-23 - Cả lớp tạo đề cùng lúc: không chờ PDF khi làm trên web, xếp hàng biên dịch, khoá sinh câu
- Cô Lan: "36 máy vào một lúc và web không thể tạo ra đề đồng loạt được".
- Nguyên nhân: (1) mỗi đề phải biên dịch LaTeX ra PDF trước khi trả về (mỗi PDF vài chục giây CPU, giáo viên hai PDF). VPS 2 nhân mà 36 em cùng bấm thì 36 tiến trình pdflatex / xelatex tranh nhau 2 nhân - bản nào cũng chậm gấp nhiều lần, vượt giới hạn 60 giây của `compile_pdf` (hoặc 320 giây của nginx) nên bị cắt, cả lớp báo lỗi. (2) Hạt giống `random` / `numpy` và bộ nhớ xoay vòng ngữ cảnh là CHUNG cho cả tiến trình: nhiều luồng sinh đề cùng lúc thì các lần rút số đan xen - đề không tái tạo được từ seed, bản Anh song sinh có thể lệch số liệu bản Việt.
- `pdf_service.luot_bien_dich` (hàng chờ): mỗi lúc chỉ biên dịch tối đa `SO_BIEN_DICH_CUNG_LUC` bản (mặc định = số nhân CPU; đặt được trong `.env`), bản khác chờ đến lượt. Dùng cho PDF đề / lời giải (`compile_pdf`) và ảnh hình vẽ (`hinh_ve_service`).
- `generator_service.KHOA_SINH` (RLock): `exam_assembler_service` giữ khoá suốt phần xây blueprint + chọn câu + sinh câu của một đề (Python thuần, nhanh); dịch hình và biên dịch PDF làm SAU, ngoài khoá (`_sinh_cac_ma_de`, `_dich_hinh_cua_dap_an`, `_ghep_va_bien_dich`). Bản Anh song sinh nhận đúng trạng thái xoay vòng lúc bản Việt bắt đầu (`nhan_xoay_dau` / `trang_thai_xoay`) thay vì chụp / khôi phục ngoài khoá. `call_generator` gọi lẻ cũng giữ khoá.
- Học sinh tạo đề trong khung chat (nút "📝 Tạo đề mới", "Đồng ý, tạo đề") và "Làm đề khác": gửi `bien_dich_sau: true` -> máy chủ sinh câu + đáp án, lưu đề, trả `{de_id}` NGAY (vài giây), PDF đề biên dịch ở luồng nền; bấm tải trước khi xong thì `bien_dich_pdf_de_hoc_sinh` chờ / biên dịch rồi đưa (khoá theo tệp, không biên dịch hai lần). Trang làm bài, chấm điểm dùng tệp đáp án nên không cần PDF. Giáo viên và n8n (không gửi trường này) vẫn chờ PDF như cũ, nay xếp hàng.
- Test `tests/test_tao_de_dong_thoi.py` (hàng chờ không vượt giới hạn; 6 đề cùng seed sinh song song xen đề khác vẫn ra y hệt - bỏ khoá thì test hỏng; học sinh không biên dịch PDF; endpoint trả de_id rồi dịch nền). Đã kiểm bản Anh song sinh vẫn khớp đáp án bản Việt (chỉ khác dấu thập phân).

## 2026-10-23 - Đề theo chương kèm kỳ thi chỉ lấy bài trong kỳ; hình hai lực góc vuông dùng kí hiệu ô vuông
- Cô Lan (ảnh phòng máy): "tại sao bài diện tích [toạ độ, `L10_C4_B10_VD056_SA_A`] lại ra trong đề thi giữa kỳ. Giữa kì chỉ tới bài 8 mà".
- Đề giữa kỳ / cuối kỳ (HeSo2_HeSo3) vẫn đúng phạm vi (giữa kỳ 1 lớp 10: tới Bài 8; đã thử nhiều lần không ra Bài 9-11). Lỗ hổng ở đề THEO CHƯƠNG (HeSo1) kèm kỳ thi - ví dụ "ôn thi giữa kỳ 1 chương 4" (RequestParser trả HeSo1 + chương 4 + giữa kỳ 1): trước đây lấy CẢ chương 4 (Bài 7-11). `exam_blueprint_service.build_blueprint`: HeSo1 có ki_thi là giữa / cuối kỳ thì chỉ lấy các bài của chương nằm trong phạm vi kỳ đó (chương 4 + giữa kỳ 1 -> Bài 7, 8); chương chưa tới kỳ đó -> báo lỗi rõ. Không kèm kỳ thi / "kiem_tra_thuong_xuyen" -> cả chương như cũ. Chưa xác định được đề trong ảnh tạo theo đường nào (máy Claude không đọc được Supabase): xem dòng `de_da_sinh` id `34cb701e-5412-4d34-8c1b-4311717bc6b3` (cột loai_he_so, ki_thi, pham_vi_chuong).
- `L10_C4.py` `_b8_hinh_hai_luc` (hai lực trên hình, `L10_C4_B8_VD040_MC_B`, `SA_B`): góc $90^\circ$ vẽ kí hiệu góc vuông (ô vuông nhỏ ở $O$) thay cho cung + "$90^\circ$" (cô Lan: "góc vuông vẽ sai kí hiệu"). Bản Anh dịch lại (chưa dịch 0, lỗi 0); `kiem_tuong_duong.py L10_C4 3`: lệch 0.
- Test `tests/test_tao_de_dong_thoi.py` thêm 2 trường hợp.
## 2026-10-23 - Đăng kết quả lên Classroom: nói rõ lí do, không chặn máy chủ, đề chưa có PDF vẫn đăng điểm
- Cô Lan (ảnh trang kết quả): "vẫn không tải được lên Classroom, cần kiểm tra lại". Trang học sinh chỉ hiện câu chung chung; lí do thật chỉ ghi log VPS (`DANG CLASSROOM THAT BAI`) - máy Claude không đọc được log VPS nên chưa biết lần này hỏng ở bước nào.
- Trang làm bài (`lam_bai.html`): dưới câu báo, thêm dòng chữ nhỏ "Lí do: ..." (lí do máy chủ trả) - thầy/cô nhìn màn hình học sinh là biết sửa ở đâu.
- `classroom_service.dang_ket_qua_len_classroom`: lí do cụ thể hơn - lớp chưa có giáo viên kết nối; kết nối Google hết hạn / bị thu hồi (`invalid_grant`, hay gặp khi ứng dụng OAuth trên Google Cloud còn ở chế độ Testing: token hết hạn sau 7 ngày) -> giáo viên bấm Kết nối Google Classroom lại; Google từ chối tạo bài (403 PERMISSION_DENIED: tài khoản học sinh chưa trong lớp Classroom, hoặc giáo viên kết nối không phải giáo viên lớp đó; 404: mã lớp sai).
- Đề làm trên web nay biên dịch PDF ở nền (mục trên): em nộp bài trước khi PDF xong thì trước đây sẽ báo "Không tìm thấy file đề". Nay biên dịch / chờ ngay lúc đăng; vẫn không có tệp thì vẫn đăng bài có ĐIỂM (không đính kèm), không bỏ cả lần đăng.
- `chat.py` `/api/chat/dang-classroom`: hàm async trước đây gọi thẳng Google (Drive, Classroom, mỗi lần tới vài chục giây) nên cả lớp nộp bài cùng lúc thì cả máy chủ đứng chờ; nay chạy trong threadpool.
- Test `tests/test_dang_classroom_23_10.py`.

## 2026-10-23 - Đăng Classroom: học sinh chưa tham gia lớp trên Classroom -> đưa link tham gia + nút đăng lại
- Cô Lan: "có khi nào vì các HS đó đều chỉ đăng kí lớp nhưng không vào bằng link tham gia lớp. Hiện tại trong lớp trên Class vẫn chưa có bạn đó". Đúng: lớp Classroom tạo bằng Gmail cá nhân không cho web tự thêm học sinh (`courses.students.create` trả 403 - xem `tao_link_gia_nhap_lop`), học sinh phải tự bấm link tham gia; chưa vào lớp thì Google không cho giao bài riêng (`individualStudentsOptions`) nên đăng kết quả thất bại.
- `classroom_service.dang_ket_qua_len_classroom`: trước khi tải tệp, hỏi Google em này có trong lớp chưa (`GET courses/{id}/students/{email}`); 404 -> trả `chua_vao_lop` + `link_tham_gia` (link có mã tham gia lớp, `_link_tham_gia`), không tải tệp lên Drive vô ích.
- `lam_bai.html`: "Em chưa tham gia lớp trên Google Classroom..." + link "👉 Bấm vào đây để tham gia lớp" + nút "🔁 Tham gia xong, đăng lại lên Classroom" (đăng lại kết quả vừa chấm, không phải làm lại bài). Bản Anh trong `en_ui.json`.
- Test `tests/test_dang_classroom_23_10.py` thêm trường hợp.

## 2026-10-23 - Kéo pháo ở Điện Biên Phủ (VDC, đủ 4 thể) + câu Đúng/Sai chỉ lấy bài trong phạm vi đề
- Cô Lan (ảnh bài Vận dụng SGK kéo pháo lên dốc 30°): "trận Điện Biên Phủ, bộ đội ta không chỉ kéo lên mà còn kéo pháo xuống. Ra bài này với mức độ VDC, ở cả 4 thể trắc nghiệm, tự luận... nếu có thông tin thật thì càng tốt, không thì giả sử". Cô duyệt kế hoạch ID; "dốc nới rộng khoảng từ 30 đến ??, kiểm tra lại thực tế".
- Thông tin thật (chỉ ở câu dẫn, nguồn ghi trong `L10_C4.py`): Báo Nhân Dân (Thiếu tướng Đỗ Quốc Ân) - pháo 105 ly "nặng gần hai tấn", "có những đoạn đường có độ dốc 40° - 50°", "cả trăm người kết hợp với tời quay"; hồi ức Chính ủy Đại đoàn 351 Phạm Ngọc Mậu - "mỗi khẩu 30 người", "Dốc Bảy Tời ... nhả dây dòng pháo xuống"; Thương hiệu & Công luận - "dốc, độ dài lên tới 7 tời (mỗi tời dài 50 m)", "ghìm cỗ pháo nặng 2,5 tấn, lao xuống dốc 50 - 60 độ"; Báo Tiền Phong - đêm 1/2/1954 dây tời đứt ở dốc Chuối, Tô Vĩnh Diện hy sinh cứu pháo. Góc dốc theo nguồn: kéo lên 30° (SGK) - 50°, ghìm xuống tới 60° (đèo Pha Đin trên đường hành quân chỉ dốc 10-19 %, không phải đường kéo pháo). Khối lượng 2 000 - 2 500 kg (nguồn ghi gần 2 tấn đến 2,5 tấn). Lực mỗi người, sức chịu của dây, góc dây: ghi "giả sử".
- `L10_C4.py`: biến thể `L10_C4_B8_VD040_MC_C_02/_03/_04`, `SA_C_02/_03/_04` (kéo pháo vào - phải bổ sung bao nhiêu người so với 30 người ban đầu; dây kéo xiên góc β - tam giác lực không vuông, định lí sin |F| = |P|sinα/cosβ; kéo pháo ra - số sợi dây ghìm tối thiểu, hoặc lực căng mỗi sợi khi một sợi đứt); tự luận hai đơn vị `L10_C4_VD040_VD060_TL_A_01` (Dốc Bảy Tời 350 m: a) số người, b) công của lực kéo khi dây xiên A = F·d - không phụ thuộc β); Đúng/Sai `L10_C4_TF_D_01` (a NB phương hướng ba lực, b TH F = -(P + w), c VD độ lớn, d VDC số người, dây xiên; mỗi ý ≥ 3 đúng, ≥ 3 sai). `_b8_hinh_doc` vẽ được dây xiên (cung góc β). Mapping: MC_C/SA_C viết lại Dang, thêm bối cảnh `keo_phao_dien_bien_phu` (cả 4 thể cùng bối cảnh -> một đề chỉ một câu), TL và TF_D mới; luyện tập thêm, VDC. Bản Anh dịch xong (chưa dịch 0, lỗi 0); `kiem_tuong_duong.py L10_C4 3` lệch 0; `kiem_id_mc_sa.py L10_C4` lệch 0.
- Bộ chọn câu (`question_selector_service`): câu Đúng/Sai trước đây chọn theo cả chương, nên đề giữa kỳ 1 lớp 10 (chương 4 tới Bài 8) vẫn có thể ra `L10_C4_TF_B` (toạ độ, tích vô hướng - Bài 10, 11). Nay `_bai_cua_tf` đọc tên bài trong "Dang" (theo data/ppct), bỏ câu nhắc bài ngoài phạm vi đề; không còn câu nào thì giữ như cũ.
- Test `tests/test_l10_c4_dien_bien_phu.py` (tính lại đáp số độc lập từ số liệu trong đề; góc dốc trong khoảng có nguồn; Mapping; TF giữa kỳ).

## 2026-10-24 - Kéo pháo Điện Biên Phủ: bỏ câu Đúng/Sai, thêm ba dạng (hai nhóm dây, đổi đường dốc, công khi hạ pháo)
- Cô Lan: "quên vụ TF chỉ có chương. Bỏ ý TF. Bạn làm các bài dạng khác đi" - chọn cả ba dạng em đề xuất; "nhớ kiểm tra xem có vượt kiến thức sách giáo khoa và sách bài tập Kết nối tri thức 10 không".
- Bỏ `L10_C4_TF_D_01` (hàm, dòng Mapping). Bộ lọc Đúng/Sai theo phạm vi bài (mục 23/10) giữ nguyên.
- Thêm (đều VDC, MC và SA cùng chữ, cùng bối cảnh `keo_phao_dien_bien_phu` nên một đề chỉ một câu kéo pháo):
  - `L10_C4_B8_VD040_MC_D/SA_D` - hai nhóm dây: hai dây trên mặt dốc đối xứng qua phương dốc, hợp nhau góc θ (giả sử); |F| cần = |P|sin α, hợp lực hai lực bằng nhau bằng quy tắc hình bình hành (hình thoi) + định lí côsin, cos(180° − θ) = −cos θ; tổng số người tối thiểu. Câu dẫn: Báo Lào Cai - "80 đến 100 người đứng thành 4 hàng dây phía trước kết hợp với tời quay tay".
  - `L10_C4_B8_VD040_MC_E/SA_E` - đổi đường dốc: đường mới thoải hơn cần ít hơn bao nhiêu người; hoặc với k người (giả sử) thì góc dốc lớn nhất bao nhiêu độ (sin α ≤ kf/P, dùng máy tính cầm tay tìm góc - Bài 5); câu dẫn: Thương hiệu & Công luận - "mở rộng thêm cua cho đoạn đường kéo, hạ bớt độ dốc". Câu này không kèm hình (hình sẽ lộ góc).
  - `L10_C4_B11_VD060_MC_D/SA_D` - công khi hạ pháo xuống Dốc Bảy Tời (350 m): công của trọng lực P·d = |P|·d·cos(90° − α) > 0, hoặc của lực ghìm F·d = −|F|·d (góc 180°), đơn vị MJ. Trong YCCĐ VD060 (vectơ trong Vật lí; SGK Bài 11 có công A = F·d) nên không ghi ngoài YCCĐ.
- Kiểm kiến thức: chỉ dùng quy tắc ba điểm, hình bình hành (Bài 8), giá trị lượng giác góc bù và máy tính cầm tay (Bài 5), định lí côsin, định lí sin (Bài 6), tích vô hướng và công (Bài 11); không dùng phép chiếu lực, ma sát, mômen. Phần "dây kéo xiên" (_03, tự luận) dùng định lí sin và sin(90° + β) = cos β (góc bù).
- Mapping + Curriculum (dạng luyện tập thêm của VD040). Bản Anh dịch xong (chưa dịch 0, lỗi 0); `kiem_tuong_duong.py L10_C4 3` lệch 0; `kiem_id_mc_sa.py L10_C4` lệch 0. Test `tests/test_l10_c4_dien_bien_phu.py` tính lại đáp số độc lập cho cả ba dạng mới.

## 2026-10-24 - Sửa lỗi: mọi câu có hình vẽ không hiện trên trang làm bài (lỗi từ bản 23/10)
- Cô Lan (ảnh): cả bài kiểm tra không câu nào hiện hình, chỉ báo "Câu này có hình vẽ, web chưa hiển thị được — xem trong file PDF đề nhé!" và mất luôn các phương án A-D; trước đó vẫn hiện đủ.
- Nguyên nhân: bản "khoá sinh câu" 23/10 dời bước dịch hình ra sau khoá, nhưng đưa vào hàng chờ `cho_dich_hinh` dict `dap_an`, trong khi tệp đáp án ghi `ban_ghi = {..., **dap_an}` là một dict KHÁC. Ảnh vẫn được dịch vào `data/hinh_cache` nhưng tệp `*_dapan.json` không có trường `hinh` -> `lam_bai.html` coi là chưa có ảnh. Ngân hàng đề (Việt và Anh) không sai gì.
- `exam_assembler_service._sinh_cac_ma_de`: đưa CHÍNH `ban_ghi` vào hàng chờ dịch hình (áp dụng cả bản Việt và bản Anh).
- Đề đã tạo trong lúc lỗi: `routers/exam._bu_anh_tu_kho` - tệp đáp án vẫn giữ mã TikZ (`hinh_tikz`, `hinh_phuong_an_tikz`, `hinh_phat_bieu_tikz`), tính lại mã băm và lấy ảnh đã có trong kho (không dịch lại) -> đề cũ hiện lại hình, không cần tạo lại.
- Test `tests/test_dap_an_co_anh_hinh.py` (bỏ bản sửa thì test hỏng).

## 2026-10-24 - Câu chưa hiện được hình: không tính điểm, vẫn hỏi được thầy/cô AI
- Cô Lan (ảnh): cũng đề đó, bảng kết quả mất câu MC 1 và câu Đúng/Sai (hai câu có hình), điểm 0/7 mà điểm tối đa vẫn tính cả hai câu - học sinh mất điểm oan, cũng không có nút hỏi thầy/cô AI cho hai câu đó. Cô muốn: không mất điểm oan VÀ học sinh vẫn hỏi lại được phần mình không biết.
- `lam_bai.html` `thuThapBaiLam`: câu có hình mà web chưa hiện được (không có ảnh) KHÔNG còn bị bỏ qua; gửi `{so_thu_tu, cau_tra_loi: null, chua_hien_hinh: true}`.
- `exam.py /grade`: `CauTraLoiHocSinh.chua_hien_hinh`; máy chủ kiểm lại bằng `_cau_chua_hien_hinh` (câu thật có hình VÀ không có ảnh nào, kể cả ảnh lấy lại từ kho) - không tin cờ của trình duyệt. Câu đó: dòng kết quả `trang_thai: "chua_hien_hinh"`, `diem_toi_da: 0`, điểm của câu bị trừ khỏi `diem_toi_da_tu_dong` / `diem_toi_da_tong` (không cộng, không trừ). Câu khác giữ nguyên trọng số.
- Trang kết quả: câu đó ghi "không tính điểm (em không bị trừ điểm)", có liên kết mở file PDF đề để xem hình, và nút "Hỏi thầy/cô AI về câu này" (gia sư đọc đề + phương án + lời giải từ tệp đáp án như mọi câu). Bản tóm tắt lưu vào chat ghi "Không tính điểm — web chưa hiện được hình". Bản Anh: thêm 7 mục `en_ui.json`.
- Test `tests/test_dap_an_co_anh_hinh.py` thêm 2 trường hợp (không tính điểm; cờ giả bị bỏ qua).
## 2026-10-24 - Tăng tốc web an toàn (trước ngày nộp sản phẩm)
- Cô Lan: "tôi muốn tốc độ của web nhanh hơn" rồi "làm cho tôi. Mai tôi nộp và họ chấm rồi. Đừng để bị chết web. Sửa sao cho an toàn". Chỉ làm các việc ít rủi ro, không đổi giao diện, không đổi luồng n8n, không đổi cấu hình VPS.
- Bộ nhớ tạm ngắn hạn `app/core/bo_nho_tam.py` (khoá luồng, hết hạn, đầy thì bỏ bớt, chỉ nhớ kết quả thành công, tắt khi chạy test): `get_current_user` nhớ token -> user 2 phút (trước đây gọi `supabase.auth.get_user` ở MỌI yêu cầu); `profile_service.lay_vai_tro` nhớ 5 phút (`dat_vai_tro` xoá ngay); `supabase_service.lay_lop_hoc_sinh` nhớ 5 phút khi đã chọn lớp (`cap_nhat_lop_hoc_sinh` xoá ngay).
- 36 trang / API viết `async def` mà không có `await` (auth, chat, classroom, home, teacher) đổi thành `def`: FastAPI chạy chúng trong threadpool, chờ Supabase không còn chặn cả máy chủ. `/chat`: xác thực, đọc vai trò, 10 lần lưu tin nhắn (`_luu_tin_nhan`), đọc đề gần nhất khi n8n trả tệp đều chạy trong threadpool.
- Nén gzip (`app/main.py`, `_NenGzip`, mức 5, từ 1 KB): HTML, JSON, JS. Không nén đường trả tệp (`/api/exam/tai*`, `generate-pdf*`, `export-loigiai`, `hinh`, `/static/downloads`) - n8n vẫn nhận tệp như cũ. Ảnh hình vẽ đã có Cache-Control 1 năm từ trước.
- `chat.html`, `lam_bai.html`: marked ghi rõ phiên bản `marked@15.0.12` (đường không ghi phiên bản lấy bản mới nhất, mà gói npm marked từ bản 16 không còn tệp `marked.min.js` - đã kiểm gói 16.0.0 và 18.1.1); bỏ highlight.js (không dùng, và gói npm cũng không có `lib/highlight.min.js`). Khung xác nhận tạo đề dùng `mdMotDong` (marked chưa tải được thì hiện chữ thường, không làm hỏng khung).
- Kiểm: toàn bộ test đạt; chạy thử uvicorn thật với 80 yêu cầu đồng thời (40 luồng) - 80/80 trả 200 có gzip, chậm nhất 0,65 s. Test `tests/test_toc_do_24_10.py`.
- CHƯA làm (để sau ngày nộp, cần thử kĩ): chạy 2 tiến trình uvicorn; bỏ bớt một lượt AI trong n8n; HTTP/2 và phục vụ tệp tĩnh bằng nginx; MathJax tải muộn.

## 2026-10-24 - n8n: mọi node Chat Model dùng google/gemini-2.5-flash
- Cô Lan đổi trên n8n: tất cả node Chat Model (CHV_Fun, GenerateExam_RequestParser, DocPhieuTraLoi, CHV_Grader, CHV_GiaSu) sang `google/gemini-2.5-flash` qua OpenRouter. Trước đó CHV_Fun dùng `qwen/qwen3-8b`, dự phòng `google/gemini-2.0-flash-001`.
- Không sửa mã Python, không sửa câu lệnh. Chỉ cập nhật sổ tay: `docs/06_N8N_WORKFLOW.md` (mục mới "Mô hình đang dùng", dòng node `OpenRouter Chat Model`), `docs/18_PROMPT_LIBRARY.md` (ghi chú mô hình ở mục CHV_Fun).
## 2026-10-28 - Cài web như ứng dụng (PWA), tự lưu bài làm, mất mạng vẫn nộp được
- Cô Lan: "tôi có thể tạo app để giảm sự phụ thuộc vào mạng không" rồi chốt "PWA trước, chatbox sau". Không đổi luồng n8n, không đổi API, không đổi cấu hình VPS.
- `app/static/manifest.webmanifest`, `app/static/icons/icon-192.png`, `icon-512.png`, `app/static/offline.html` (trang báo mất kết nối, hai thứ tiếng). Điện thoại / máy tính bấm "Thêm vào màn hình chính" / "Cài đặt ứng dụng" là có biểu tượng "Đề AI", mở toàn màn hình vào `/chat`.
- `app/static/sw.js` (phục vụ ở `/sw.js` để phạm vi là cả trang, `Cache-Control: no-cache`): CHỈ xử lí GET. Trang HTML lấy mạng trước (có mạng là luôn bản mới nhất), chỉ lưu trang `/lam-bai/...`; dữ liệu đề `/api/exam/quiz/` lấy mạng trước, có lưu; ảnh hình vẽ `/api/exam/hinh/` và thư viện CDN có ghi phiên bản lấy bộ nhớ trước; tệp tĩnh, font Google dùng bộ nhớ rồi cập nhật ngầm. Không lưu `/api/*` khác, tệp tải về, phản hồi lỗi / chuyển hướng. Đổi `PHIEN_BAN` là xoá bộ nhớ cũ.
- `app/main.py`: `_chen_pwa` chèn manifest + đăng kí service worker vào mọi trang HTML (trong middleware ngôn ngữ). CÔNG TẮC AN TOÀN: `TAT_PWA=1` trong `.env` rồi khởi động lại -> không chèn nữa và `/sw.js` trả bản tự gỡ (xoá bộ nhớ, huỷ đăng kí) trên mọi máy đã cài.
- `lam_bai.html`: tự lưu bài đang làm vào máy (`localStorage`, khoá `bai_lam_<de_id>_<user_id>`) mỗi lần chọn / gõ; tải lại trang thì khôi phục (MC, Đúng/Sai, trả lời ngắn) và báo "Đã khôi phục"; nộp thành công thì xoá. Mất mạng lúc nộp: không báo lỗi bắt làm lại mà giữ bài, hiện "Mất mạng... có mạng lại sẽ tự nộp", có mạng thì tự nộp một lần. MathJax chưa tải được (mất mạng) vẫn hiện đề. Bản Anh: thêm 3 mục `en_ui.json`.
- Kiểm: chạy thử Chromium (Playwright) với uvicorn thật: service worker đăng kí và điều khiển trang; máy chủ sập -> hiện trang báo mất kết nối; chọn đáp án rồi tải lại -> khôi phục đủ; mất mạng bấm nộp -> chờ, có mạng -> gửi đúng bài làm. Test `tests/test_pwa_28_10.py`.
- Giới hạn: lần đầu phải có mạng để mở đề (máy mới lưu được); chấm điểm vẫn ở máy chủ nên mất mạng thì CHƯA có điểm ngay, chỉ là không mất bài. Chat / tạo đề vẫn cần mạng.

## 2026-10-28 - Nút "← Quay lại" trong ứng dụng đã cài
- Cô Lan: "tôi cần nút quay ngược, vì đâu phải ai cũng biết vuốt chuột máy tính là được". Ứng dụng đã cài (PWA) mở toàn màn hình nên không có nút lùi của trình duyệt.
- `i18n_service.NUT_CHUYEN`: thêm nút `#chv-lui` "← Quay lại" / "← Back" ở đầu cụm Tiếng Việt | English (cụm này đã tự tránh che tài khoản, menu ở mọi trang). Chỉ hiện khi chạy như ứng dụng (`display-mode: standalone` / `fullscreen`, iPhone `navigator.standalone`); trong trình duyệt thường vẫn ẩn, web y như cũ. Bấm: có trang trước thì lùi (`history.back()`), mở thẳng một trang thì về `/chat`; vừa mở app ở `/chat` thì không hiện. Bấm nút này không đổi ngôn ngữ (chỉ gắn sự kiện cho `a[data-lang]`).
- Kiểm: Chromium (Playwright) giả chế độ ứng dụng: /login -> /register hiện nút, bấm về /login; trình duyệt thường không hiện. Test thêm trong `tests/test_pwa_28_10.py`.

## 2026-10-28 - Gem "Soạn dạng" + trang Gửi dạng / Duyệt dạng
- Cô Lan: giáo viên đưa đề Toán bình thường cho một Gem Gemini cô chia sẻ, Gem viết hàm Python đúng chuẩn ngân hàng; giáo viên dán vào web; cô tải về máy chạy thử, duyệt và đẩy đi từ máy như mọi lần. Web không gọi AI (không tốn lượt), không chạy code gửi lên.
- `docs/gem_soan_dang/`: `chi_dan_gem.md` (dán vào ô Hướng dẫn của Gem; khuôn trả lời PHIẾU GỬI DUYỆT + code), `chuan_ham_sinh.md` (chuẩn ID, tham số các hàm math_type, quy tắc nội dung đã chốt), `ham_mau.py` (4 hàm mẫu MC, SA, Đúng/Sai, Tự luận - chạy được, đạt kiểm tra), `danh_muc_ID_lop10/11/12.md` (đơn vị kiến thức + dạng đang có + biến thể; sinh bằng `scripts/xuat_tai_lieu_gem.py`), `README.md` (cách tạo Gem, quy trình duyệt).
- `app/services/gui_dang_service.py` + `teacher.py`: `/gv/gui-dang` (giáo viên gửi, xem trạng thái + lời nhắn), `/gv/duyet-dang` (chỉ email trong `EMAIL_DUYET_DANG`, mặc định maihalan2605@gmail.com): xem, tải .py / .zip, Đã duyệt / Trả lại / Đưa về chờ. Chỉ `ast.parse` (lấy tên hàm theo ID, cảnh báo `open(`, `os.`, lệnh ngoài hàm…), không chạy code. Lưu `data/gui_dang/<mã>.json` (gitignore). Tối đa 30 bài/giáo viên/ngày. `GEM_SOAN_DANG_URL` hiện nút mở Gem. Menu khu giáo viên thêm "Gửi dạng". Bản Anh: 42 mục `en_ui.json`.
- `scripts/thu_dang_gui.py`: chạy thử tệp tải về trên máy cô (30 bộ số, đúng loại câu, tham số thứ hai, SA ≤ 4 kí tự, Đúng/Sai ≥ 3 đúng/≥ 3 sai mỗi ý + bốn mốc, cảnh báo "đề chết"), ghi bản nháp .tex/.pdf vào `nhap/gui_dang/`.
- Test `tests/test_gui_dang_28_10.py`.

- Sửa cùng ngày (cô Lan): người duyệt mặc định là tài khoản liên hệ của web `nganhangdetoanchv@gmail.com` (không phải tài khoản cá nhân). Tài khoản này phải đăng kí vai trò giáo viên mới vào được /gv/duyet-dang. Đổi bằng `EMAIL_DUYET_DANG`.

## 2026-10-28 - Tài khoản thiếu dòng profiles không còn kẹt ở trang Chọn lớp
- Cô Lan: "cứ vào bằng tài khoản nganhangdetoanchv là bị thế này, chọn lớp không được, không làm gì được hết; các tài khoản khác bình thường". Nguyên nhân: tài khoản đăng kí trước khi có trigger `handle_new_user` không có dòng `profiles` (docs/12_DATABASE.md). `lay_vai_tro` gặp lỗi PGRST116 (0 dòng) -> trả 'chua_cau_hinh' -> hiện trang Chọn lớp; chọn lớp / "Tôi là giáo viên" đều ghi vào 0 dòng -> /chat lại đẩy về /chon-lop, lặp mãi.
- `profile_service.lay_vai_tro`: gặp đúng lỗi 0 dòng thì `tao_ho_so_thieu` (đọc email, tên từ auth bằng khoá service role, `upsert(..., on_conflict="id", ignore_duplicates=True)` - không ghi đè dòng đã có), trả 'chua_chon' -> người dùng được hỏi Học sinh / Giáo viên như tài khoản mới. Lỗi khác giữ nguyên 'chua_cau_hinh'. Test `tests/test_ho_so_thieu_28_10.py`.

## 2026-10-28 - Gửi dạng: chặn code sai chuẩn ngay lúc gửi; Gem chỉ dẫn chặt hơn
- Cô Lan gửi thử đề "a : b : c = 3 : 5 : 7, số đo góc lớn nhất"; code Gem xuất sai: ID `L10_C2_B2_MC_A_01` (không có đơn vị kiến thức, sai chương - định lí côsin là L10_C3_B6), hàm không có `socau`/`dang`, gọi `MC_SA_answer_const(question=..., options=..., correct_index=...)` (tham số không tồn tại), `import math_type` đầu tệp, bộ số chép cứng sai (2 : 3 : 4 không cho 120°).
- `gui_dang_service.kiem_chuan` (đọc cây cú pháp + data/, KHÔNG chạy code): tên hàm đúng mẫu ID (bài / Đúng-Sai / Tự luận hai đơn vị); đơn vị kiến thức có trong data/curriculum; tên hàm chưa có trong ngân hàng; khai báo `(socau, dang=1)` MC, `(socau, dang=2|3)` SA, `(socau, socot=...)` TF, `(socau, dong=...)` TL; gọi MC_SA_answer_* đủ 7, TF_baitoan_du / TL_answer_* đủ 5 tham số theo thứ tự, không dùng tên=giá trị; không import ở đầu tệp; có dùng `socau`. Sai thì không lưu, trả danh sách lỗi để giáo viên chép lại cho Gem.
- `docs/gem_soan_dang/chi_dan_gem.md`: thêm KHUÔN CODE BẮT BUỘC ngay trong chỉ dẫn và mục "LỖI ĐÃ GẶP" (đúng các lỗi trên).
- Bản đúng của đề cô gửi (để cô xem/đưa vào ngân hàng nếu duyệt): `L10_C3_B6_TH032_MC_D_03` / `SA_D_03` - biến thể _03 của dạng D (hệ quả định lí côsin), cho tỉ lệ ba cạnh, cạnh lớn nhất đặt ngẫu nhiên ở a/b/c, góc 120° hoặc 90°; chạy `scripts/thu_dang_gui.py` ĐẠT. Chưa đưa vào ngân hàng.
- Test thêm trong `tests/test_gui_dang_28_10.py`.

## 2026-10-28 - Thêm L10_C3_B6_TH032_MC_D_03 / SA_D_03 (tỉ lệ ba cạnh → góc lớn nhất)
- Cô Lan duyệt bản đúng của bài gửi thử qua Gem ("a : b : c = 3 : 5 : 7. Số đo góc lớn nhất") và bảo đưa vào ngân hàng.
- Biến thể _03 của dạng D (TH032, hệ quả định lí côsin): cho tỉ lệ ba cạnh, cạnh lớn nhất đặt ngẫu nhiên ở a/b/c (học sinh tự nhận ra góc lớn nhất), góc lớn nhất 120° (bộ z² = x² + y² + xy: 3-5-7, 7-8-13, 5-16-19, 11-24-31, 7-33-37) hoặc 90° (bộ Pythagore). MC: nhiễu 150°, 135°, 90°/120°, 60°; SA: đáp số 120 hoặc 90 (độ).
- Mapping MC_D, SA_D: Dang thành "Từ hệ thức hoặc tỉ lệ giữa các cạnh, tính số đo một góc (hệ quả định lí côsin)". Bản Anh: 3 mục `en_L10_C3.json`, dịch lại `python_bank_en/toan10/L10_C3.py`. Danh mục Gem `danh_muc_ID_lop10.md` cập nhật.

## 2026-10-28 - Trả lời ngắn: mọi đáp số tối đa 4 kí tự
- Cô Lan: "vẫn áp dụng 4 kí tự, chỉnh sửa lại hết cho tôi". Khảo sát 200 bộ số mỗi hàm SA của cả ngân hàng: 90 hàm có lúc ra đáp số 5 kí tự trở lên (L10_C3: 70; L10_C2, C5, C6, C7, C8; L11_C1, C2, C3, C4, C6), ví dụ -0,96; 21,79; 1083,2; 10300.
- `data/python_bank/sa_bon_ki_tu.py` (mới, dùng chung, không sửa math_type): `@sa_bon_ki_tu` bọc hàm SA, gọi hàm gốc từng câu và chỉ giữ câu có đáp số vừa 4 ô (không sửa toán, không sửa câu dẫn); không ra nổi thì báo `DapSoQuaDaiError` (kế thừa CauHongError: bộ ráp đề báo thiếu, không vỡ đề). Bọc 90 hàm trên.
- L10_C3 bộ sinh chung `_ms_chon_n` (≈ 60 hàm SA): đáp số gần đúng dài quá thì làm tròn ít chữ số hơn (câu dẫn "làm tròn đến hàng phần mười / hàng đơn vị" và lời giải đổi theo); giá trị chính xác dài quá thì chọn bộ số khác.
- Đổi hàng làm tròn cho vừa 4 ô: L10_C3_B6_VD036_SA_B_01, TH035_SA_A_01, TH033_SA_A_01 (phần trăm -> phần mười); L11_C3_B9_TH041..TH044_SA_A_01 (phần trăm -> phần mười, lời giải thêm câu làm tròn); L11_C6_B18_VD088_SA_A_01 (tiền lãi kép, triệu đồng: phần trăm -> hàng đơn vị). L10_C5_B12_TH066_SA_A_01: số đo và sai số chỉ có phần thập phân 0 hoặc 0,5. L11_C1_B2_TH011_SA_A_01: hỏi $T = 25\sin 2\alpha$ / $25\cos 2\alpha$ (số nguyên, vẫn phải xét dấu) thay cho $\sin 2\alpha$ (−0,96 có 5 kí tự). Bản Anh: 3 mục `en_L10_C3.json`, dịch lại L10_C2, L10_C3.
- Còn ít bản khác nhau do chính bộ số (bộ Pythagore thập phân): L10_C3_B5_NB029_SA_B/C, TH031_SA_F, L11_C1_B2_TH010 - không đổi.
- Test `tests/test_sa_bon_ki_tu_28_10.py` chạy MỌI hàm SA (Việt + Anh), 12 bộ số mỗi hàm.

## 2026-10-28 - Câu Đúng/Sai: đủ bốn mốc độ khó cho mọi hàm; viết lại năm câu chương 9 lớp 10
- Cô Lan: "cần, bổ sung luôn cho tôi" (8 hàm Đúng/Sai còn nằm trong danh sách chờ `CHUA_XEP_BAC` của `tests/test_cau_dung_sai.py`).
- L10_C1_TF_A_01, L10_C1_TF_B_01, L10_C3_TF_C_01: bốn ý vốn đã tăng dần (C1_TF_A: số tự nhiên không âm -> tích hai số liên tiếp chẵn -> lượng từ tồn tại/với mọi -> 6 | n³ − n; C1_TF_B: nhận ra mệnh đề -> giao/hiệu -> tham số m -> tập con nhiều phép toán; C3_TF_C: quãng đường -> góc ABC -> định lí côsin -> hướng đi), chỉ thêm mốc `# a) NB ... # d) VDC`. Bản Anh L10_C1, L10_C3 dịch lại (chỉ đổi chú thích).
- L10_C9_TF_A..E_01 viết lại (cùng ID, cùng bối cảnh: hai con xúc xắc, dãy nhị phân, quay bánh xe ba lần / hai lần, lọ dung dịch và giấy quỳ): bốn ý NB (khái niệm: biến cố không thể, chắc chắn, biến cố đối, tính chất xác suất) -> TH (một bước đếm) -> VD (định nghĩa cổ điển) -> VDC (biến cố đối, đếm có điều kiện); mỗi ý ≥ 3 phát biểu đúng, ≥ 3 sai, đủ lời giải, phân số chính xác. Bản cũ có ý chỉ 1 đúng + 1 sai, ý chỉ có phát biểu đúng, lời giải "Đúng."/"Sai." trống, TF_E ghi sai mẫu số trong lời giải; đã lưu ở `data/luu_tru/L10_C9_luu_tru.py`. Mapping TF_A, TF_B: sửa mô tả dạng bị cắt cụt.
- `CHUA_XEP_BAC` nay rỗng: mọi hàm Đúng/Sai đều phải có đủ bốn mốc theo thứ tự. Test mới `tests/test_l10_c9_tf_28_10.py` (≥ 3 đúng/≥ 3 sai mỗi ý; liệt kê không gian mẫu kiểm từng phát biểu xác suất).
- CHƯA làm (chờ cô quyết): 32 hàm Đúng/Sai khác (L10_C4..C8, L11_C1..C9, L12_C2, C6 - mỗi chương TF_A, TF_B) mỗi ý mới có 1 phát biểu đúng + 1 phát biểu sai, chưa đạt quy ước "mỗi ý ≥ 3 đúng, ≥ 3 sai" (01/10/2026).

## 2026-10-30 - Chat: "lớp 11 mà" không còn bị trả lời "chỉ hỗ trợ Lớp 10"
- Cô Lan (ảnh): tài khoản hồ sơ "Khối 10 - C9" xin đề chưa nói chương -> máy chủ liệt kê 9 chương lớp 10 (đúng, lớp lấy từ hồ sơ). Gõ tiếp "lớp 11 mà" -> bot: "Hiện tại em chỉ hỗ trợ đề Toán Lớp 10 thôi ạ", trong khi ngân hàng có lớp 11 (C1-C9), lớp 12 (C2, C6).
- Nguyên nhân: "lớp 11 mà" không có chữ "tạo / đề / luyện tập" nên `pham_vi_service.muon_de_chung_chung` không bắt -> xuống n8n -> CHV_Fun không đọc được -> `_du_phong_tao_de` -> `tro_chuyen_service.tro_chuyen(..., lop=hồ sơ)`; `chuong_cho_lenh(10)` CHỈ đưa danh sách chương LỚP 10 vào lệnh (kèm "TUYỆT ĐỐI KHÔNG rủ đề ngoài danh sách" và "có bản tiếng Anh cho Lớp 10 Chương 1-4") nên mô hình kết luận trang chỉ có lớp 10.
- `pham_vi_service.chi_noi_lop` (mới): tin nhắn ngắn CHỈ nêu một lớp THPT ("lớp 11", "lớp 11 mà", "khối 12 ạ", "còn lớp 12 thì sao", "toán 11 nhé", "grade 11") -> số lớp; `muon_de_chung_chung` trả True cho các câu này -> máy chủ trả ngay danh sách chương của ĐÚNG lớp đó (`tra_loi_chon_chuong` đọc lớp trong tin nhắn trước hồ sơ). Không gọi mô hình, không tính lượt. Câu kể "tôi học lớp 10", câu có chương / kỳ thi / chủ đề ("lớp 11 giữa kỳ 1") vẫn như cũ.
- `pham_vi_service.chuong_cho_lenh`: luôn đưa đủ lớp 10, 11, 12 (chỉ lớp đã có tệp ngân hàng), lớp trong hồ sơ đứng đầu - hồ sơ chỉ là mặc định, không phải giới hạn.
- `tro_chuyen_service.LENH_TRO_CHUYEN` / `_EN`: tách rõ "đề tiếng Việt có lớp 10, 11, 12" với "bản dịch tiếng Anh mới có Lớp 10 Chương 1-4"; thêm quy tắc: người dùng nói lớp nào thì dùng chương của lớp đó, KHÔNG BAO GIỜ nói trang chỉ hỗ trợ một lớp.
- Không sửa n8n, không sửa `chat.py`. Test thêm trong `tests/test_pham_vi_chat.py` (sửa kiểm cũ "Lớp 11 không có trong lệnh" thành "đủ ba lớp, lớp hồ sơ đứng đầu").

## 2026-10-30 - Chat: xin học lý thuyết -> hướng về làm đề rồi hỏi câu
- Cô Lan (ảnh): "tôi muốn hỏi về lý thuyết lớp 11" -> AI: "việc hỏi đáp lý thuyết thì hiện tại em chưa thể thực hiện chi tiết được. Các kiến thức này được máy chủ tổng hợp...". Cô chốt: "đây là web ngân hàng đề, nên nếu muốn học lý thuyết phải làm đề thì AI mới giảng lý thuyết của đúng đề đó".
- `pham_vi_service.muon_hoc_ly_thuyet` (mới): có "lý thuyết", "kiến thức", "dạy / giảng (cho) tôi / em", "học bài", "theory", "teach me", "lesson"; KHÔNG nhắc "đề", "kiểm tra", "luyện", "câu / bài <số>", exam / test / quiz / practice. `tra_loi_hoc_ly_thuyet`: câu soạn sẵn "Đây là web ngân hàng đề nên lý thuyết được giảng theo đúng đề bạn làm: tạo đề, làm bài, nộp, bấm "💬 Hỏi thầy/cô AI về câu này"; thầy/cô AI giảng lời giải và lý thuyết dùng trong đúng câu đó" + danh sách chương của lớp (trong tin nhắn, không có thì hồ sơ). Việt / Anh.
- `chat.py`: chặn ngay đầu khối phạm vi (trước n8n, không gọi mô hình, không tính lượt), `data.type = "hoc_ly_thuyet"`. Câu hỏi khái niệm cụ thể ("tập rỗng là gì", `la_cau_hoi_kien_thuc`) vẫn đi `tra_loi_kien_thuc` như cũ.
- `tro_chuyen_service.LENH_TRO_CHUYEN` / `_EN`: bỏ gợi ý "hỏi kiểu tập rỗng là gì"; thêm quy tắc muốn học lý thuyết thì hướng về làm đề -> nộp -> bấm hỏi câu, KHÔNG nói "chưa hỏi đáp lý thuyết được".
- Test thêm trong `tests/test_pham_vi_chat.py`.


## 2026-11-19 - Lớp 10 Chương 4, Bài 9 (Tích của một vectơ với một số): NB ngoài YCCĐ, TH chữ B, đổi ID
- Cô Lan: "kiểm tra lại YCCĐ, mapping và hàm python đang có; bắt đầu ra đề với bài 9". Cô duyệt kế hoạch ID; chọn đổi ba câu nhận biết sang NB, chuyển câu toạ độ sang Bài 10; tự luận cô ra sau (chưa làm).
- Kiểm tra trước khi làm: Bài 9 chỉ có YCCĐ mức TH (043-048), không thêm VD. Lỗi tìm thấy: `TH048_SA_A_01` luôn ra 3 (3 đề khác nhau); `TH045_MC_A_01` đề cố định; `TH046_MC_A/SA_A/TL_A` dùng toạ độ (kiến thức Bài 10); `TH046_TL_A` một đơn vị kiến thức, ID theo bài (sai quy tắc tự luận - để cô xử lý khi ra tự luận); `TH043/044/045_MC_A` thực chất là câu nhận biết.
- Đổi ID (bảng `data/mapping/doi_id/L10_C4_20261119.json`): `B9_TH043_MC_A -> B9_NB043_MC_A`, `B9_TH044_MC_A -> B9_NB044_MC_A`, `B9_TH045_MC_A -> B9_NB045_MC_A`, `B9_TH046_MC_A -> B10_TH052_MC_B`, `B9_TH046_SA_A -> B10_TH052_SA_B` (Dang "Ba điểm thẳng hàng theo toạ độ"). Đề đã lưu dùng ID cũ sinh lại khác.
- Curriculum: thêm `L10_C4_B9_NB043, NB044, NB045, NB047, NB048` (NGOÀI YCCĐ, `dang_luyen_tap_them`), Mapping ghi `ngoai_yccd: true`, ghi_chu "LUYEN TAP THEM ...".
- Hàm mới (đều CLAUDE THEM 19/11/2026, chân trị / đáp số TÍNH bằng toạ độ ngẫu nhiên):
  - NB: `NB043_SA_A` (định nghĩa k.a), `NB044_SA_A` (tính chất dạng chữ k, l - "luôn đúng"), `NB045_SA_A` + viết lại `NB045_MC_A` (b = k.a: cùng phương, hướng, độ dài; kho ≥ 7 đúng / 7 sai, giữ câu "khi và chỉ khi" cũ làm một kiểu), `NB047_MC_A/SA_A`, `NB048_MC_A/SA_A` (điều kiện cần và đủ để I là trung điểm / G là trọng tâm; nhiễu IA = IB chỉ độ dài, GA = GB = GC).
  - TH: `TH043_MC_A` (bản MC của SA_A - độ dài k.a số cụ thể), `TH044_MC_A` (bản MC của SA_A - k, l số cụ thể), `TH043_MC_B/SA_B` (điểm chia đều đoạn thẳng, có hình, tìm k), `TH044_MC_B/SA_B` (rút gọn về m.a + n.b; SA hỏi m + n, m − n, mn), `TH045_MC_B/SA_B` (a, b không cùng phương: vectơ cùng phương với u / tìm m), `TH046_MC_B/SA_B` (ba điểm thẳng hàng không toạ độ: AB, AC theo a, b hoặc x.AB + y.AC = 0), `TH047_MC_B/SA_B`, `TH048_MC_B/SA_B` (tìm k trong hệ thức trung điểm / trọng tâm).
  - Viết lại `TH048_SA_A_01`: câu đếm đẳng thức đúng/sai về trọng tâm (cùng dạng với MC_A).
  - Câu dẫn chỉ nêu điểm có dùng (M bất kì, trung điểm I) - helper `_b9_dem` nhận câu dẫn là hàm của bốn mục đã chọn.
- Bộ kiểm MC/SA: C4 "chỉ MC" 4 -> 3 (`tests/id_mc_sa_ton_dong.json` làm mới). `docs/gem_soan_dang/danh_muc_ID_lop10.md` xuất lại.
- Test: `tests/test_l10_c4_b9_bo_sung.py` (tính lại độc lập từ văn bản đề bằng `tests/_tinh_tex.py`); `tests/test_l10_c4_sa_bo_sung.py` đổi tên hàm `B10_TH052_SA_B_01`.
- CHƯA làm: bản tiếng Anh các hàm mới (cô tự dịch: `python3 scripts/dich_ngan_hang.py dich data/python_bank/toan10/L10_C4.py` sau khi bổ sung `data/i18n/bank/en_L10_C4.json`; còn 168 đoạn) - đến lúc đó `tests/test_ngan_hang_anh.py` [L10_C4] báo lệch. Tự luận Bài 9.

## 2026-11-22 - Trang Hướng dẫn sử dụng trên web (`/huong-dan`)
- Cô Lan: "kiểm tra hướng dẫn sử dụng ... rồi đẩy lên web ngân hàng đề, để ở tab hướng dẫn sử dụng, làm như các web trên mạng". Nguồn: `Hướng dẫn sử dụng Ngân Hàng Đề AI-1.docx` (bản mới hơn bản không số: thêm khuyến nghị tạo đề Lớp 10 / KT thường xuyên Chương 1-3 / Giữa kỳ 1, mục 3.6 quay về Khu giáo viên, ảnh mới).
- Trang mới `app/templates/huong_dan.html`, route `GET /huong-dan` trong `app/routers/home.py`: CÔNG KHAI (không cần đăng nhập). Kiểu trang tài liệu: mục lục dính bên trái (tô đậm mục đang xem; điện thoại là hộp gập), ô tìm kiếm không phân biệt dấu, thẻ lối tắt (học sinh / giáo viên / cài ứng dụng / hỏi đáp), các bước đánh số, hộp lưu ý, bảng, ảnh bấm để phóng to, hỏi đáp dạng gập mở, nút lên đầu trang. Nút Việt/Anh đặt dưới thanh đầu trang (`data-chv-lang="duoi"`).
- Tab/lối vào: trang chủ (tab "Hướng dẫn" từ màn hình xl, nút "Hướng dẫn sử dụng" cạnh "Giới thiệu chi tiết", liên kết chân trang), khu giáo viên (`_base_gv.html`, mở thẳng phần giáo viên), thanh bên trang Chat (mọi tài khoản).
- KHÔNG ghi mã mời giáo viên trên trang (docx có ghi) - chỉ ghi "xin mã qua email". Ảnh 05 (Gia sư AI) đã làm mờ tên học sinh thật.
- Ảnh: 11 ảnh + mã QR từ docx, nén WebP rộng tối đa 1400 px (~580 KB tổng, docx gốc 4,4 MB) ở `app/static/images/huong_dan/`, bản sao ở `docs/hinh_huong_dan/`.
- Song ngữ: 337 đoạn mới dịch vào `data/i18n/en_ui.json`. Mỗi đoạn chữ Việt trong template nằm trên một dòng, không dùng dấu nháy thẳng (bộ dịch cắt đoạn ở đó). `tests/test_i18n.py` qua.
- Ghi chú bộ trích chuỗi: `scripts/i18n_trich_chuoi.py` bỏ qua cả thanh menu `_base_gv.html` (chú thích Jinja dòng 1 chứa "/gv/*" bị regex "/* ... */" nuốt) - chữ mới ở menu khu giáo viên phải tự thêm vào `en_ui.json` (đã thêm "Hướng dẫn").
- `docs/30_HUONG_DAN_SU_DUNG.md` viết lại theo docx-1 (đủ mục 3.5 Gửi dạng, 3.6 Chat AI, 5 Cài ứng dụng), ảnh đổi tên theo bản web.

## 2026-11-22 - Lớp 10 Chương 4: bổ sung 15 dạng MC/SA còn thiếu so với ngân hàng đề cố định
- Cô Lan: "kiểm tra ở ngân hàng đề cố định, đã có liệt kê cái nào có python, câu nào không có; giờ hãy bổ sung các câu chưa có vào ngân hàng python" rồi "Claude làm cho tôi, xong chương 4". Bản do AI khác viết (giao việc `nhap/giao_viec/`, kết quả `nhap/giao_viec/ra/`) sai toán / hỏng LaTeX / đề chết nên KHÔNG dùng (danh sách lỗi: `nhap/giao_viec/ra/LOI_KIEM_TRA.md`); Claude viết lại toàn bộ.
- Hàm mới (CLAUDE THEM 22/11/2026, đều có MC và SA cùng chữ, cùng Dang; đáp số / chân trị TÍNH bằng toạ độ, kiểm bằng assert trong hàm):
  - NB: `B7_NB038_E` (đếm vectơ-không / số vectơ kể cả vectơ-không), `B7_NB038_F` (tứ giác có hai vectơ bằng nhau: khẳng định luôn đúng, nhận dạng hình), `B8_NB041_C` (vectơ đối trong hình, có hình; `_c4_loc` thêm quan hệ "doi").
  - TH: `B9_TH043_C` (xác định điểm thoả đẳng thức vectơ có hệ số), `B9_TH043_D` (độ dài h.u + k.v với u ⊥ v; ngân hàng cố định gán chữ B, web dùng D vì TH043_B đã là "điểm chia đều"), `B9_TH046_MC_B_02/SA_B_02` (biến thể: tìm tham số m để ba điểm thẳng hàng), `B10_TH052_C` (cùng phương / bằng nhau bằng toạ độ, tìm tham số), `B10_TH052_D` (phân tích vectơ theo hai vectơ), `B10_TH053_B` (góc giữa hai vectơ, vuông góc).
  - VD: `B10_VD054_SA_A` (bản SA của MC_A: tam giác vuông bằng toạ độ, diện tích), `B10_VD054_C` (MA + MB, |MA + MB| nhỏ nhất trên Ox - LUYỆN TẬP THÊM, VDC), `B11_VD060_E` (công của lực, VD), `B11_VD060_F` (vectơ phân cực phân tử, số liệu giả sử, không nêu tên phân tử thật), `B11_VD061_B` (hệ thức Euler G, H, O; hình chiếu trong tam giác đều - VDC), `B11_VD061_C` (tập hợp điểm - LUYỆN TẬP THÊM), `B11_VD061_D` (giá trị nhỏ nhất MA² + MB², |xMA + yMB| - LUYỆN TẬP THÊM).
- Mapping: 29 dòng mới + Dang TH046_B ghi cả _02; Curriculum VD054, VD061 thêm `dang_luyen_tap_them`. `tests/test_mot_id_mot_dang.py`: thêm TH046_MC_B/SA_B vào CHO_PHEP_NHIEU_HAM. Bộ kiểm MC/SA C4: chỉ MC 3 -> 2 (baseline làm mới).
- Test `tests/test_l10_c4_bo_sung_22_11.py` (24 test, 150 bộ số mỗi hàm): tính lại đáp số độc lập từ văn bản đề (toạ độ đọc từ hình TikZ, giải điểm từ đẳng thức vectơ, tìm cực tiểu bằng số, kiểm hệ thức Euler trên tam giác ngẫu nhiên).
- Ngân hàng đề cố định (thư mục riêng NganHangDe_CoDinh, không thuộc web): C4 đổi ID 8 câu (TH043_MC_B/SA_B -> TH043_MC_D/SA_D; TH046_MC_A/SA_A -> TH046_MC_B/SA_B), làm mới `co_trong_mapping` (C4 còn 79 câu chưa có Python: 78 tự luận + TH039_SA_A cô đã duyệt chỉ làm MC), dựng lại ChonDe_L10_C4.html và ChonDe_NganHangCoDinh.html.
- CHƯA làm: tự luận (cô ra sau); C5 (2 bản SA), C6 (6 bản SA); bản tiếng Anh các hàm mới.

---

## 2026-12-01 — Chuẩn hoá tên chương/bài theo SGK KNTT

Sửa 7 tên chương/bài cho khớp sách giáo khoa "Kết nối tri thức với cuộc sống"
(L10 B3, B5, B24, chương 5; L11 B21; L12 chương 1, B2). Áp dụng đồng bộ ở
curriculum, ppct, mapping (content/Dang), i18n (khoá tiếng Việt), ly_thuyet/anh_xa.
YCCĐ giữ nguyên theo CT GDPT 2018.

## 2026-12-01 — Ngân hàng tiếng Anh Lớp 10 Chương 5–9

Dịch L10_C5..C9 bằng `scripts/dich_ngan_hang.py` (từ điển `data/i18n/bank/en_L10_C5..C9.json`, patch cho
chuỗi không dấu phụ thuộc logic, dấu thập phân "."). `kiem_tuong_duong` 0 lệch. Test "chương chưa dịch" đổi sang Lớp 11 Chương 1.

## 2026-12-02 — Mã lỗi theo ID Python (docs/31, bước A–D, L10_C4 đợt đầu)

CLAUDE THEM 02/12/2026 — cô Lan duyệt lại. Mã lỗi đầy đủ `<mã năng lực>.<KHÓA>` (vd `L10_C4_B7_TH037.CONG_HAI_CANH`), khóa đi theo CHÍNH phương án nhiễu.
- **A. `math_type.py`**: `loi(khoa, giá_trị)` (str kèm khóa) hoặc cặp `(giá_trị, khóa)` trong danh sách nhiễu; `gan_loi(khoa, "{ý sai}")` cho Đúng/Sai. `_chon_ba_nhieu` bỏ trùng giữ cái có khóa, số lần gọi random không đổi. Khóa ghi bằng macro RỖNG `\khoaloi{K}` (MC, TF) và `\khoaloiSA{giá trị}{K}` (trả lời ngắn); `ex_test.sty` (+ bản `_en`) định nghĩa rỗng; `word_service` bỏ macro. Khóa sai khuôn (không HOA, có dấu, KHAC/BO_TRONG) -> `CauHongError`. Câu cũ không khóa chạy y hệt (so 378 đầu ra L10_C4 trước/sau: chỉ 2 hàm đã gắn khóa khác, và chỉ khác macro).
- **B. `answer_parser_service`**: `trich_dap_an_choice/tf` trả thêm `ma_loi` (theo chữ SAU KHI XÁO), `trich_dap_an` SA trả `ma_loi_sa`; `xac_dinh_ma_loi_sa` (trùng nhiễu -> khóa, không trùng -> KHAC, bỏ trống -> BO_TRONG; hiểu `\dfrac{a}{b}` = `a/b`). Macro không lọt vào đề bài/phương án hiển thị.
- **C. Chấm bài** (`exam.py`, `ma_loi_service.py`): mỗi phần tử `chi_tiet_bai_lam` thêm `generator_id`, `ma_nang_luc`, `lua_chon`, `ma_loi` (MC/SA: chuỗi hoặc None; TF: {ý: mã} cho từng ý sai), `ngoai_yccd`; tệp đáp án của đề ghi thêm `ma_nang_luc`, `ngoai_yccd`. Không đổi trường cũ. Chấm bằng ảnh chưa ghi mã lỗi.
- **D. L10_C4**: `data/ma_loi/L10_C4.json` (mã TH037: CONG_HAI_CANH, TRU_THAY_CONG, CHIA_DOI_THUA, QUEN_CHIA_DOI, LAY_CANH_LAM_DAP_SO + KHAC, BO_TRONG); gắn khóa cho `_c4_do_dai` (nhánh hình chữ nhật, hình vuông) -> `L10_C4_B7_TH037_MC_A_01`, `L10_C4_B7_TH037_SA_A_01`. `scripts/bao_cao_khoa_loi.py L10_C4` liệt kê hàm chưa có khóa (`data/ma_loi/bao_cao_L10_C4.txt`: 190/192 hàm MC/SA/TF còn chưa có; chưa gắn khóa thì ra `.KHAC`).
- Test `tests/test_ma_loi.py` (69 test). Toàn bộ test: 9806 đạt; 3 lỗi có sẵn trên bản gốc (test_ma_tran_bai::test_kiem_tra_bao_dung_o_lech, 2 test bản Anh L10_C4 — thiếu hàm/đoạn chưa dịch), không do thay đổi này.
- CHƯA làm: E (thống kê giáo viên), F (học sinh xem lỗi sau nộp), G (xuất .docx); khóa cho các hàm còn lại của C4; bản tiếng Anh của khóa lỗi.

## 2026-12-02 (tối) — Mã lỗi số theo đơn vị + phân tích sau chấm + "Hỏi thêm" + "Luyện tập tiếp"

CLAUDE THEM 02/12/2026 — cô Lan duyệt lại. Cô đã chốt: ngưỡng Yếu <50% / Cần củng cố 50–75% / Vững ≥75% (mỗi đơn vị ≥3 câu); luyện tập 60/25/15; lần đầu luôn bằng QUY TẮC CỐ ĐỊNH, AI chỉ khi bấm "Hỏi thêm"; khoá số lần hỏi AI và số lần ra đề của GV và HS.
- **Mã lỗi SỐ**: `loi(1, "$7$")` / `("$7$", 1)`; mã đầy đủ `<mã năng lực CÓ mức>.<NN>` (vd `L10_C4_B7_TH037.01`), NN đếm riêng từng đơn vị; `.00` sai chưa xác định, `.99` bỏ trống. `data/ma_loi/L10_C4.json` đổi sang cấu trúc theo đơn vị (`L10_C4_B7_037` → `ma` → `01..05`).
- **TF theo ý**: `y_dung(mã_nl, "{\True ..}")` / `y_sai(mã_nl, NN, "{..}")` — mỗi ý mang đơn vị + mức riêng (mức do người viết hàm khai báo, đơn vị phải có thật). Đáp án lưu thêm `don_vi_y`; `chi_tiet_bai_lam` TF thêm `don_vi_y`, `ket_qua_y`. Đã gắn cho `L10_C4_TF_A/B/C_01` (đề xuất, cô duyệt lại).
- **`phan_tich_service.py`** (quy tắc cố định): tách sự kiện (TF theo ý), phân tích học sinh (đơn vị × mức, trọng số lần gần nhất), thống kê lớp, gợi ý GVBM, kế hoạch luyện tập.
- **`han_muc_service.py` + `sql/25_phan_tich_luot.sql`**: khoá lượt/ngày (`hoi_ai` HS 3, GV 5; `luyen_tap` HS 3, GV 10 — đổi bằng biến môi trường `HOI_AI_*`, `LUYEN_TAP_*`). Không đọc được bảng → KHÔNG gọi AI.
- **Routes** (`routers/phan_tich.py`): `GET /api/phan-tich/hoc-sinh`, `GET /gv/phan-tich` (+ `/data`), `POST /api/phan-tich/hoi-them` (webhook n8n `N8N_WEBHOOK_DIEN_DAT`, chỉ trừ lượt khi AI trả lời thành công), `POST /api/luyen-tap-tiep` (`luyen_tap_service` chọn câu MC/SA theo đơn vị/mức/mã lỗi, tránh dạng vừa làm; `generate_exam_tu_danh_sach`).
- **Giao diện**: khung "Em cần ôn thêm phần nào?" + 2 nút ở `lam_bai.html`; trang `teacher/phan_tich.html` + liên kết trong `_base_gv.html`.
- Lưu ý: `app/templates/teacher/thong_ke.html` trên GitHub chỉ còn 268 byte (mất hết thẻ HTML) — trang `/gv/thong-ke` cũ đang hỏng, chưa sửa.
- CẦN LÀM Ở NGOÀI CODE: chạy `sql/25_phan_tich_luot.sql` trên Supabase; KHÔNG cần tạo workflow n8n mới: "Hỏi thêm" dùng lại webhook gia sư `N8N_WEBHOOK_GIA_SU` (nhánh CHV_GiaSu nhận `cau_hoi` + `lenh_he_thong`); `N8N_WEBHOOK_DIEN_DAT` chỉ dùng nếu muốn tách riêng.
- Test: `tests/test_ma_loi.py` (71), `tests/test_phan_tich.py` (11).
- Toàn bộ test: 9808+ đạt; 4 lỗi có sẵn trên bản gốc (test_ma_tran_bai::test_kiem_tra_bao_dung_o_lech, test_xuat_word::test_cau_hong..., 2 test bản Anh L10_C4). `tests/test_l10_c4_tf_c.py` được sửa để bỏ macro ẩn trước khi so nội dung ý.

## 2026-12-02 (đêm) — Mã lỗi L10_C4: đơn vị 038–042 + mã chung `.98` "Đọc đề chưa kĩ"

CLAUDE THEM 02/12/2026 — cô Lan duyệt lại (bảng mã đã được cô duyệt: `nhap/de_xuat_ma_loi_L10_C4_038_042.md`).
- **`data/ma_loi/L10_C4.json`**: thêm đơn vị 038 (11 mã), 039 (16), 040 (18), 041 (12), 042 (7); NN dùng chung các mức trong một đơn vị. `_meta.ma_chung["98"]` = "Đọc đề chưa kĩ" (năng lực giao tiếp toán học, phẩm chất trách nhiệm).
- **`data/python_bank/toan10/L10_C4.py`** (chỉ thêm khoá vào phương án nhiễu, KHÔNG đổi nội dung toán): 038 (MC_A_01/02, B, C, D, E, F + SA_B/E), 039 (TH_A/B/C/D, SA_C, VD_A/B), 040–042 (TH_A/B/C, NB_A/B/C, VD040_B/C/D/E, các biến thể Điện Biên Phủ `_dbp_*`). Sửa `_MC_khong_cham` (không còn làm mất khoá), thêm `_lk`, `_bo_cham_giu_loi`, `_c4_nhieu_so_k`; `_c4_mc_kho(..., khoa, ma98)`. Câu "chọn khẳng định SAI" gắn `.98` cho các khẳng định đúng (chỉ từ 038). Câu trả lời ngắn dạng "đếm số khẳng định đúng", tập hợp điểm (VD040_A) và hai nhiễu `_dbp_03` ngoài bảng mã để `.00`.
- **`phan_tich_service.py`**: xử lý `.98` (xem docs/31): tính sai nhưng không vào tỉ lệ đơn vị / lỗi hay gặp; `thoi_quen_au()`; `tra_ma_loi` hiểu mã chung; lớp có `hs_thoi_quen_au` + dòng gợi ý cho GVBM.
- `scripts/bao_cao_khoa_loi.py`: so khoá theo giá trị số, nhận mã chung 98. `data/ma_loi/bao_cao_L10_C4.txt` làm lại: 64/192 hàm có khoá.
- Test: `tests/test_ma_loi.py::test_khoa_loi_038_042_deu_co_trong_bang_json` (chạy 12 seed mỗi hàm 038–042, mọi khoá có trong bảng hoặc là 98), `tests/test_phan_tich.py` thêm 4 test `.98`.
- Toàn bộ test (chạy máy phụ, python 3.10): chỉ còn các lỗi đã có sẵn trên bản gốc (test_ma_tran_bai, test_xuat_word, test_ngan_hang_anh ×6 gồm bản Anh L10_C4, test_i18n, test_template phan_tich.html do jinja cũ); `test_l10_c2_tinh_huong_kb[3]` chập chờn do ngẫu nhiên, không liên quan.
- CHƯA làm: khoá cho các hàm còn lại của L10_C4 (đơn vị 043 trở đi, NB049…); bản tiếng Anh của khoá lỗi; E–G của docs/31.

### 2026-12-03 — Mã lỗi L10_C4: đơn vị 043–048 (Bài 9)
- `data/ma_loi/L10_C4.json`: thêm 6 đơn vị (043: 7 mã, 044: 8, 045: 8, 046: 5, 047: 6, 048: 6). Đề xuất gốc: `nhap/de_xuat_ma_loi_L10_C4_043_048.md`.
- Gắn khoá vào 16 hàm MC (NB043/044/045/047/048, TH043_B, TH044_A/B, TH045_B, TH046_B, TH047_B, TH048_B); `_b9_nhieu_k(k, dang, kh)` và `_b9_kho_cd(..., khoas, thu_khoas)` nhận mã.
- Cô Lan duyệt bảng mã SAU (ngủ trước khi duyệt) — cần xem lại tên/ví dụ từng mã.
- Chưa gắn: các hàm SA dạng đếm (để `.00`), TH043 SA_A/C/D, TH044_SA_A, TH046_TL.

### 2026-12-03 (sáng) — Mã lỗi L10_C4: đơn vị 049–056 (Bài 10, toạ độ vectơ)
- `data/ma_loi/L10_C4.json`: thêm 8 đơn vị (049: 5 mã, 050: 4, 051: 4, 052: 9, 053: 4, 054: 4, 055: 4, 056: 4). Chưa được cô Lan duyệt (làm khi cô ngủ) — duyệt lại tên/ví dụ.
- Gắn khoá vào 12 hàm MC (NB049 A_01/02/03, TH050_A, TH051_A, TH052 A/B/D, TH053_A, VD054_A, VD055_A, VD056_A). Chưa gắn: TH052_C, TH053_B, VD054_B/C (hàm phụ `_c4m_*`), các SA.

### 2026-12-03 (sáng) — Mã lỗi L10_C4: đơn vị 057–061 (Bài 11, tích vô hướng) — hết chương 4 lớp 10
- Thêm 5 đơn vị (057: 4 mã, 058: 5, 059: 4, 060: 4, 061: 4) vào `data/ma_loi/L10_C4.json`; gắn khoá vào NB057_MC_A_03, `_cau_goc_vecto`, TH058_A, TH059_A, VD060_A_01, VD061_A_01. Chưa duyệt (cô Lan duyệt sau).

### 2026-12-03 (sáng) — Mã lỗi L11_C4 (Quan hệ song song trong không gian)
- Mới `data/ma_loi/L11_C4.json`: 21 đơn vị (048–053, 055–064, 066–070), 3–5 mã mỗi đơn vị. Chưa duyệt (cô Lan duyệt sau). Chưa mã hoá: 054, 065, 071 (hàm dùng `_ba_nhieu4`/TL) và các hàm SA.
- `data/python_bank/toan11/L11_C4.py`: thêm `_KHOA_MAU` + `_gan_khoa()` gắn khoá theo thứ tự phương án nhiễu của từng mẫu MAU; `_MC_khong_cham` giữ khoá. 20/24 hàm MC có khoá. Thêm test `test_khoa_loi_l11_c4_deu_co_trong_bang_json`.

### 2026-12-03 — Chuyển L11_C4 từ Ngân hàng đề cố định sang Python; môi trường LaTeX
CLAUDE THEM 03/12/2026 — cô Lan duyệt lại. (Minh chứng AI tạo sinh: ai làm gì, kiểm bằng gì, chờ GV kiểm chứng gì.)
- **Yêu cầu của GV**: lấy bài L11 Chương 4 trong "Ngân hàng đề cố định" đẩy sang Python.
- **AI làm**: `NganHangDe_CoDinh/python_web/tao_python_CD_L11_C4.py` → sinh `L11_C4_CD_bosung.py` (26 hàm `_02`, từ 132 câu: MC 85, SA 47) + `L11_C4_CD_bosung_mapping.json`; dán cuối `data/python_bank/toan11/L11_C4.py`. Giữ hình TikZ và lời giải gốc; nhiễu số do AI sinh (`_cd_nhieu_so`). Sửa lỗi nguồn: stem `VD057_MC_CD003` cụt `\immini[thm]{`, lời giải `TH051` thừa `}`, `S_{\triangle ONN}`→`OMN`.
- **AI tự kiểm**: 26 hàm × 25 seed không lỗi; cân ngoặc `{}` 26/26. **Chưa biên dịch LaTeX** (máy AI thiếu `fontawesome.sty`, `vietnam.sty`). Không đẩy Git.
- **Hạn chế**: chưa gắn khoá mã lỗi (nhiễu → `.00`); dạng chỉ 1 câu thì lặp lại; TF (41 câu) và TL (1) chưa chuyển; 19 câu "CẦN DUYỆT" đã đưa vào.
- **`scripts/cai_latex.sh`** (mới): kiểm tra/cài gói LaTeX theo `data/config/ex_test.sty` (Ubuntu `apt`, Mac `tlmgr`). AI không SSH được VPS (103.82.27.226 không tới được) nên chưa biết VPS đủ gói chưa, chưa cài gì.
- **n8n**: mới chỉ viết thiết kế (docs/06, mục "Chuẩn hoá n8n…"); chưa thao tác trên n8n vì cần GV đăng nhập.
- **GV kiểm chứng (điền khi xong)**: ☐ duyệt bảng mã L10_C4 (038–061) ☐ duyệt bảng mã L11_C4 ☐ đối chiếu đáp án/hình 26 hàm `_02` + biên dịch ☐ chạy toàn bộ test trước khi push ☐ cài đủ gói LaTeX ☐ áp dụng thiết kế n8n.

### 2026-12-03 — Dịch tiếng Anh nốt L10_C4 + công cụ theo dõi đã dịch/chưa dịch
CLAUDE THEM 03/12/2026 — cô Lan duyệt lại.
- Mới `scripts/dich_trang_thai.py` (không dùng AI): đếm đoạn đã/chưa dịch mỗi tệp; xuất `cho_dich_<tệp>.json` chỉ chứa đoạn chưa dịch; ghi `data/i18n/bank/TRANG_THAI_DICH.json`. Ghi chú ở docs/28.
- AI dịch 306 đoạn còn thiếu của L10_C4 (vào `data/i18n/bank/en_L10_C4.json`, sinh lại `data/python_bank_en/toan10/L10_C4.py`); thêm 2 patch chữ không dấu. Kiểm: `chưa dịch 0 | lỗi 0`; kiểm tương đương 202 hàm lệch 0; test_ngan_hang_anh còn đúng 4 lỗi môi trường có sẵn. GV cần đọc thử vài câu tiếng Anh.
- Chưa dịch: lớp 11 (C1–C9), lớp 12 (C2, C6). Phiên bản lưu trước khi sửa: `$HOME/tmp_ml/en_L10_C4.json.bak`.


- 2026-12-03: mới `docs/phieu_duyet/PHIEU_DUYET_2026-12-03.html` — phiếu duyệt 78 hạng mục (mã lỗi L10_C4/L11_C4, 26 hàm `_02`, bản Anh L10_C4…), bấm tên mở đúng dòng trong VS Code (`vscode://file/...`), có ô Đạt/Cần sửa + ghi chú.
- 2026-12-03: phiếu duyệt chuyển vào sổ tay: `docs/phieu_duyet/` (phiếu HTML + `KET_QUA_DUYET.md` để GV dán kết quả duyệt làm minh chứng).

### 2026-12-03 — Quy tắc bỏ mã lỗi không ai mắc (cô Lan)
CLAUDE THEM 03/12/2026 — cô Lan duyệt lại.
- Quy tắc cô chốt: mã lỗi nào qua >= 30 lần làm câu của đơn vị mà không học sinh nào mắc thì bỏ. Mới `phan_tich_service.ma_loi_khong_gap(su_kien, nguong=30)` (hàm thuần, có test) + `scripts/ma_loi_khong_gap.py` (mặc định chỉ in đề xuất; `--ap-dung` đánh dấu `"ngung": true` trong `data/ma_loi/<chương>.json`; `tra_ma_loi` trả None cho mã ngưng). Chạy trên máy có Supabase (VPS). Mã chung 00/98/99 không bao giờ bỏ. Hàm Python sinh đề KHÔNG bị sửa tự động.
- Phiếu duyệt 03/12: GV chỉ đạo chọn Đạt toàn bộ 78 mục; ghi ở `docs/phieu_duyet/KET_QUA_DUYET.md` là duyệt gộp theo chỉ đạo.


### 2026-12-03 — Mã chung `.97` (đã phân loại nhưng hiếm gặp) — cô Lan chốt
CLAUDE THEM 03/12/2026 — cô Lan duyệt lại.
- Mã bị ngưng theo quy tắc 30 lần KHÔNG gộp vào `.00`: `.00` = sai CHƯA phân loại; `.97` = ĐÃ phân loại nhưng hiếm gặp. Thêm `97` vào `_meta.ma_chung` của `data/ma_loi/L10_C4.json`, `L11_C4.json`.
- `phan_tich_service`: hằng `MA_HIEM = "97"`; `chuan_ma_loi()` đổi mã có `"ngung": true` thành `<mã năng lực>.97` khi tách sự kiện (nên thống kê vẫn đếm riêng, không lẫn `.00`); `tra_ma_loi` trả mục chung 97 cho mã ngưng. 00/97/98/99 không bao giờ bị đề xuất bỏ.
- Khi bỏ hẳn khoá khỏi hàm Python sinh đề: đổi khoá của phương án nhiễu đó thành `97` (math_type nhận 1..98), không để `.00`.
- Test: `tests/test_phan_tich.py::test_ma_ngung_doi_thanh_97_khong_lan_voi_00`; 90 test (phan_tich + ma_loi) đạt.

### 2026-12-03 — Cột "gặp ở mức" trong bảng mã lỗi (cô Lan đồng ý)
CLAUDE THEM 03/12/2026 — cô Lan duyệt lại.
- Mới `scripts/them_cot_muc_ma_loi.py <chương>`: quét hàm sinh đề (nhiều hạt giống), đọc macro ẩn `\khoaloi{NN}`, ghi vào mỗi mã của `data/ma_loi/<chương>.json` hai khoá `gap_o_muc` (NB/TH/VD/VDC) và `gap_o_ham` (số hàm gắn khoá). KHÔNG đổi đánh số/nội dung mã.
- Kết quả: L11_C4: 62 mã, đều có hàm (NB 19, TH 34, VD 9). L10_C4: 168 mã, 16 mã chưa thấy hàm nào gắn khi chạy 3 hạt giống (vd 037.03, 038.06, 040.05, 040.11, 041.11, 042.06/07, 043.01/04, 044.08, 045.08, 046.04) — cần xem lại: mã có thể chỉ xuất hiện ở nhánh hiếm của hàm, hoặc chưa gắn.
- Sao lưu bảng trước khi ghi: `$HOME/tmp_ml/L10_C4.ml.bak2`, `L11_C4.ml.bak`. Link dòng trong `PHIEU_DUYET_2026-12-03.html` đã cập nhật.

### 2026-12-03 — Chốt L10 Chương 4 và L11 Chương IV để ra đề cho học sinh
CLAUDE THEM 03/12/2026 — cô Lan duyệt lại (phiếu duyệt: Đạt gộp theo chỉ đạo, xem docs/phieu_duyet/KET_QUA_DUYET.md).
- Dán 26 hàm `_02` (từ Ngân hàng đề cố định) vào cuối `data/python_bank/toan11/L11_C4.py` (bản trước khi dán: `$HOME/tmp_ml/L11_C4.py.truoc_dan`); thêm 26 ID vào `CHO_PHEP_NHIEU_HAM` của `tests/test_mot_id_mot_dang.py` (cùng dạng với `_01`).
- `data/ma_loi/L10_C4.json`: 13 mã chưa gắn vào hàm nào (chạy 40 hạt giống vẫn không thấy) được đánh dấu `"chua_gan_ham": true` (038.06, 040.05, 041.11, 042.06/07, 043.01/04, 044.08, 045.08, 046.04/05, 052.05, 061.04); 3 mã tìm thấy (037.03, 040.11, 050.04) đã ghi mức.
- Toàn bộ test (máy phụ, python 3.10): 9916 đạt, 11 lỗi — đều lỗi môi trường có sẵn (test_ma_tran_bai, test_i18n, test_ngan_hang_anh×4, test_xuat_word×4, test_template_dich_ra_du_the[teacher/phan_tich.html]); không lỗi mới.
- Chưa làm: biên dịch LaTeX thử (máy AI thiếu fontawesome.sty / vietnam.sty — GV chạy `bash scripts/cai_latex.sh --cai`), TF 41 câu + TL 1 câu của L11_C4 từ ngân hàng cố định, bản tiếng Anh lớp 11.

### 2026-12-03 — Giao diện mới "Vũ trụ tri thức" (cô Lan chốt qua bản demo)
CLAUDE THEM 03/12/2026 — cô Lan duyệt lại.
- Hướng thiết kế: trang chủ + cột trái trang đăng nhập dùng nền vũ trụ tối (sao lấp lánh, hệ Mặt Trời chuyển động); mọi trang làm việc (chat, làm bài, giáo viên, đăng ký, hướng dẫn) dùng nền giấy ivory + navy + vàng champagne để đọc công thức không mỏi mắt.
- Mới `app/static/css/giao_dien.css` (nạp cuối `<head>` mọi trang, có `?v=` để đổi phiên bản) và `app/static/js/vu_tru.js` (canvas nền: khối `<div class="vt-sky" data-vu-tru data-sun-dx=".." data-sun-top="..">`). Mặt Trời đứng yên, sao trôi về dưới-trái, vết hành tinh/vệ tinh là sóng sin, sao chổi chạy theo conic. Tôn trọng `prefers-reduced-motion`; tạm dừng khi tab ẩn / khối ra khỏi màn hình. ĐÂY LÀ MINH HOẠ, không đúng tỉ lệ thật.
- Bảng màu Tailwind (cùng tên token) và font (Be Vietnam Pro + Playfair Display cho tiêu đề lớn) đổi đồng loạt ở mọi mẫu; màu cứng (hex) trong chat/làm bài đổi theo bảng mới. `index.html` dùng bộ token TỐI riêng + lớp `trang-vu-tru`.
- Không đổi logic, đường dẫn hay dữ liệu: chỉ HTML/CSS/JS giao diện. Màu `theme-color` PWA và `manifest` đổi sang navy.
- Cách quay về giao diện cũ: `git revert` commit giao diện (toàn bộ nằm trong `app/templates`, `app/static/css`, `app/static/js/vu_tru.js`, `app/main.py` dòng theme-color).

### 2026-12-03 (chiều) — Chỉnh giao diện sau khi xem bản thật (cô Lan)
CLAUDE THEM 03/12/2026 — cô Lan duyệt lại.
- Trang chủ: hệ Mặt Trời xích hẳn sang phải và xuống dưới hàng tiêu đề, to hơn (`data-sun-dx/top`, công thức `k` trong `vu_tru.js`); bỏ dòng e^{iπ}+1=0.
- Đăng nhập: hệ Mặt Trời xích sang phải khỏi tấm ảnh; thêm thuộc tính `data-scale` cho `vu_tru.js` (nhân độ to cả hệ, mặc định 1).
- Nút Tiếng Việt | English (chèn ở `app/services/i18n_service.py::NUT_CHUYEN`) đổi thành hai lá cờ tròn Việt Nam / Anh; cờ đang chọn viền vàng. Giữ nguyên `data-lang`, `#chv-lang`, `#chv-lui` nên mã định vị và nút Quay lại không đổi.
- Chưa chạy được `tests/test_pwa_28_10.py` trên máy này (thiếu pytest); cô chạy trong venv: `pytest tests/test_pwa_28_10.py`.

### 2026-12-03 (tối) — Trang chủ: Mặt Trời xích thêm sang phải (cô Lan)
CLAUDE THEM 03/12/2026 — cô Lan duyệt lại.
- Khoảng cách từ Mặt Trời tới mép phải rút còn 2/3 (xích thêm 1/3 khoảng cách cũ về phía phải). `vu_tru.js` thêm thuộc tính `data-sun-x` (tỉ lệ bề ngang, ưu tiên hơn `data-sun-dx`); trang chủ dùng `data-sun-x=".84"` nên giữ đúng tỉ lệ ở mọi bề ngang màn hình.

### 2026-12-03 (tối) — Phần Giới thiệu trang chủ gọn trong một màn hình (cô Lan)
CLAUDE THEM 03/12/2026 — cô Lan duyệt lại.
- `index.html` mục `#gioi-thieu`: khung "Dành cho ai?" căn lên trên (items-start), 3 ô 100% / Python / AI chuyển sang cột phải ngay dưới khung đó; giảm padding và khoảng cách để cả phần giới thiệu hiện trong một lần nhìn. Nội dung chữ không đổi.

### 2026-12-03 — Nút chuyển ngôn ngữ: cờ tròn, sao cờ VN chính giữa
- `app/services/i18n_service.py`: cờ Việt Nam/Anh giữ khung HÌNH TRÒN 28×28 (SVG co theo khung 100%, không bị viền 2px làm lệch tâm); ngôi sao vàng 5 cánh có tâm trùng tâm hình tròn (12,12), bán kính 7.2 — không còn lệch/giống cờ Trung Quốc.
CLAUDE THEM 03/12/2026 — cô Lan duyệt lại.

### 2026-12-03 — Trang chat: nền sao nhẹ (không canvas)
- `app/templates/chat/chat.html`: `<main class="chat-vu-tru">` + `<div class="vt-sky nen-vu-tru" data-vu-tru data-chi-sao>`; nạp `vu_tru.js`.
- `app/static/js/vu_tru.js`: thêm chế độ `data-chi-sao` (chỉ sao, ~60% số sao, trôi chậm về dưới-trái bằng CSS `vt-troi`, không canvas/rAF).
- `app/static/css/giao_dien.css`: nền chat tối, header/footer trắng mờ, bong bóng người dùng navy viền vàng, chữ chào mừng sáng; tắt trôi khi `prefers-reduced-motion`.
CLAUDE THEM 03/12/2026 — cô Lan duyệt lại.

### 2026-12-03 — Nền sao cho khung quanh trang chat và trang làm bài
- `giao_dien.css`: header/footer trang chat trong suốt (thấy sao xung quanh); thêm `body.bai-vu-tru` (nền sao cố định, header kính tối, tiêu đề phần/ghi chú chữ sáng, thẻ câu hỏi vẫn trắng).
- `templates/chat/lam_bai.html`: `body.bai-vu-tru` + `<div class="vt-sky nen-vu-tru" data-chi-sao>` + nạp `vu_tru.js`.
CLAUDE THEM 03/12/2026 — cô Lan duyệt lại.

### 2026-12-03 — Lời chào đầu chat rút gọn
- `app/templates/chat/chat.html`: 4 lời chào `LOI_CHAO_MO_DAU` rút còn ~3 dòng: chào + hỏi làm đề luôn + dòng "Mình KHÔNG tự nghĩ ra đề" (giữ theo `tests/test_thong_diep_ai_khong_ra_de.py`) + liên kết `/huong-dan`; bỏ phần liệt kê tính năng (đã có trang Hướng dẫn).
CLAUDE THEM 03/12/2026 — cô Lan duyệt lại.

### 2026-12-03 — Sidebar trang chat chuyển nền tối
- `giao_dien.css`: `.app > .sidebar` nền navy-vũ trụ, viền vàng mảnh, chữ sáng; nút "+ Chat mới" vàng chữ navy; thẻ lịch sử kính mờ.
CLAUDE THEM 03/12/2026 — cô Lan duyệt lại.

### 2026-12-03 — Lời chào bản tiếng Anh + căn trái nhãn sidebar
- `data/i18n/en_chat_loi_chao.json` (mới): bản dịch các dòng lời chào mới (từ điển dịch theo nguyên đoạn nên chữ mới phải có mục riêng). Bỏ dấu nháy kép trong ví dụ để đoạn không bị tách.
- `giao_dien.css`: nhãn sidebar căn trái (bản tiếng Anh dài như "Performance assessment" không còn xuống dòng bị thụt/căn giữa).
CLAUDE THEM 03/12/2026 — cô Lan duyệt lại.

### 2026-12-03 — Trang Hướng dẫn sử dụng chuyển giao diện tối
- `templates/huong_dan.html`: `body.hd-vu-tru` + nền sao nhẹ `data-chi-sao` + nạp `vu_tru.js`; chỉ thêm lớp/khối, không đổi nội dung chữ (nên không cần đổi từ điển i18n).
- `giao_dien.css`: khối `body.hd-vu-tru ...` (header, hero, thẻ lối tắt, mục lục, tiêu đề, hộp chú thích, bảng, hỏi đáp, footer). Ảnh chụp cũ giữ nền sáng — cô Lan sẽ thay ảnh sau.
CLAUDE THEM 03/12/2026 — cô Lan duyệt lại.

### 2026-12-03 — Khu giáo viên chuyển giao diện tối
- `templates/teacher/_base_gv.html`: `body.gv-vu-tru` + nền sao nhẹ `data-chi-sao` + nạp `vu_tru.js` (mọi trang /gv/* kế thừa khung này).
- `giao_dien.css`: khối `body.gv-vu-tru ...` ghi đè token Material (bg-surface-*, text-on-surface-*, border-outline-variant, nút chính vàng, ô nhập liệu tối). Chỉ dùng lớp, không đổi chữ/từ điển i18n.
CLAUDE THEM 03/12/2026 — cô Lan duyệt lại.

### 2026-12-03 — Khu giáo viên: nút về trang chủ web
- `teacher/_base_gv.html`: thêm liên kết "Trang chủ" (icon home, viên thuốc vàng) → `/` (trang hệ Mặt Trời) ở đầu thanh điều hướng; "Trang chính" và tên web vẫn về `/gv`. `Trang chủ` đã có trong từ điển en_ui.json.
CLAUDE THEM 03/12/2026 — cô Lan duyệt lại.

### 2026-12-03 — Chat: dựng lại bảng chọn câu hỏi khi mở lại hội thoại (đổi ngôn ngữ)
- Lỗi: bảng chọn câu (PHAN I/II/III/IV, `moBangHoiDeCu`) chỉ dựng lúc nhận phản hồi `mo_bang_gia_su`, không lưu trong lịch sử; đổi ngôn ngữ làm trang tải lại và mở lại hội thoại từ lịch sử nên chỉ còn dòng chữ.
- `chat/chat.html` (`moHoiThoai`): nếu tin CUỐI của hội thoại là câu mời chọn câu hỏi (nhận qua cụm đặc trưng Việt/Anh) thì gọi lại `moBangHoiDeCu(true)`. Không đổi CSDL/back-end.
CLAUDE THEM 03/12/2026 — cô Lan duyệt lại.

### 2026-12-03 — Đổi ngôn ngữ giữ nguyên nội dung chat; log khi n8n gia sư trả rỗng
- Yêu cầu: đổi Việt/Anh thì những gì đã chat phải giữ nguyên (trước đó mất bảng chọn câu, ô hỏi tiếp... và nội dung bị dịch).
- `chat/chat.html`: `chvLuuChat()` lưu khung chat vào `sessionStorage` (công thức MathJax đổi về mã TeX gốc, kèm `HOI_TIEP`, trạng thái bảng chọn câu); `khoiPhucChat()` dựng lại y nguyên khi tải lại, chỉ dùng nếu <120 giây và cùng `cid`. Không có ảnh chụp thì mở lại từ lịch sử như cũ.
- `services/i18n_service.py`: nút cờ gọi `window.chvLuuChat()` trước khi đổi cookie và tải lại.
- `services/gia_su_service.py` (`_goi_mo_hinh`): ghi log khi webhook n8n gia sư trả thân RỘNG (nguyên nhân thông báo "Chưa nhận được câu trả lời") để tra Executions của n8n. Không đổi hành vi.
CLAUDE THEM 03/12/2026 — cô Lan duyệt lại.

### 2026-12-03 — Thống nhất giao diện tối kiểu trang Hướng dẫn (kính mờ + nền sao); sửa lỗi chữ ẩn ở Hướng dẫn
- Lỗi: ở Hướng dẫn, ba thẻ 5.1/5.2/5.3 và vài khối `bg-white` vẫn trắng trong khi chữ đã sáng nên không đọc được → đổi thành kính mờ tối (trừ khung ảnh `p-1`).
- Chat, bảng chọn câu, ô hỏi tiếp, khung nhập, trang Làm bài: khối trắng đặc thành kính mờ `rgba(20,28,66,.72)` viền vàng, chữ sáng; nút chính vàng, nút phụ kính; lời giải chuẩn nền xanh lá mờ. Chỉ CSS (`giao_dien.css`), không đổi chữ/từ điển.
CLAUDE THEM 03/12/2026 — cô Lan duyệt lại.

### 2026-12-03 — Trang chủ: nền sao lấp lánh cho toàn trang
- `templates/index.html`: thêm `<div class="vt-sky nen-sao-trang" data-chi-sao>` cố định phía sau toàn trang (hero vẫn giữ hệ Mặt Trời riêng).
- `giao_dien.css`: các khối Giới thiệu / Hướng dẫn nhanh / Liên hệ / footer trong suốt hoặc kính mờ để thấy sao.
CLAUDE THEM 03/12/2026 — cô Lan duyệt lại.

### 2026-12-03 — Chat: liên kết "Hướng dẫn sử dụng" trong lời chào bị tối
- Lỗi: màu navy viết thẳng trong HTML (inline) thắng CSS chung. Sửa: lời chào dùng màu vàng nhạt `#efdcab`; thêm quy tắc `!important` cho mọi chữ navy inline trong khung AI.
CLAUDE THEM 03/12/2026 — cô Lan duyệt lại.

### 2026-12-03 — Chat: bỏ dòng giải thích mức luyện tập; lưu ý bản tiếng Anh đặt ngay sau "Kèm bản tiếng Anh"
- `chat/chat.html`: `htmlMucLuyen()` không còn dòng `.muc-luyen-goi-y` (ý nghĩa hai nút vẫn xem được qua `title` khi rê chuột/giữ ngón tay); lưu ý "bản tiếng Anh hiện mới có đến…" đổi từ `<div>` xuống dòng sang `<span>` cùng dòng với ô tick (ở khung nhập và trong form tạo đề). Trang Ra đề giáo viên/lam_bai không đổi.
CLAUDE THEM 03/12/2026 — cô Lan duyệt lại.

### 2026-12-03 — Thống kê năng lực (GV): dựng lại trang /gv/thong-ke
Template teacher/thong_ke.html bị hỏng (còn 268 byte) nên viết lại: lọc khối/lớp, thẻ tổng hợp, bảng học sinh, bảng dạng cả lớp hay sai (dùng /gv/thong-ke/data có sẵn); thêm data/i18n/en_thong_ke_gv.json. CLAUDE THEM 03/12/2026 — cô Lan duyệt lại.

### 2026-12-03 — Thống kê (GV): thêm phần theo đơn vị kiến thức và mã lỗi (Mô hình 2, KH 376/KH-THPTCHV)
- `teacher/thong_ke.html`: thêm ô Chương (mặc định L10_C4) và mục "Theo đơn vị kiến thức và mã lỗi": đơn vị yếu/cần củng cố/vững, mã lỗi phổ biến (kèm tên), học sinh cần chú ý, thói quen ẩu .98, đề xuất cho GVBM. Dùng lại `/gv/phan-tich/data` (quy tắc cố định, không AI, không tốn token). Không đổi back-end.
CLAUDE THEM 03/12/2026 — cô Lan duyệt lại.

### 2026-12-03 — Đề xuất đề chẩn đoán Chương 4 (L10, L11) phủ mọi mã lỗi
- `docs/phieu_duyet/DE_CHAN_DOAN_C4_L10_L11.md`: danh sách hàm sinh câu chọn bằng cách chạy thật từng hàm (40 lần) rồi chọn bộ ít câu nhất phủ mọi mã lỗi từng đơn vị. L10: 52 câu, phủ 155/168 mã (13 mã chưa có hàm nào tạo ra); L11: 21 câu, phủ 62/62. Chưa đổi mã nguồn.
CLAUDE THEM 03/12/2026 — cô Lan duyệt lại.

### 2026-12-03 — Đề chẩn đoán C4: bản 3 chỉ trắc nghiệm MC (bỏ SA/TF)
- Cập nhật `docs/phieu_duyet/DE_CHAN_DOAN_C4_L10_L11.md` theo yêu cầu cô Lan. Chưa đổi mã nguồn.
CLAUDE THEM 03/12/2026 — cô Lan duyệt lại.

### 2026-12-03 — Đúng/Sai L10_C4: gắn mã lỗi cụ thể cho ý sai (thay .00)
- `data/python_bank/toan10/L10_C4.py`: TF_A ý a→.01, ý b→.03; TF_B ý a→.04, ý b→.02; TF_C: ý a sai→.01/.03, ý c sai (tổng đảo chiều)→.02, ý d sai→.09 (qua `_TFC_NN`). Ý còn .00 chưa có mã phù hợp trong bảng, chờ cô Lan duyệt mã mới. ID đơn vị/mức từng ý giữ theo mapping đã gắn từ 02/12. Đã chạy thử 60 lần mỗi hàm, không lỗi. Chưa chạy pytest.
CLAUDE THEM 03/12/2026 — cô Lan duyệt lại.

### 2026-12-03 — Đúng/Sai C4 (L10, L11): viết lại ≥3 đúng/≥3 sai mỗi ý, gắn đơn vị + mã lỗi; thêm mã mới CHỜ DUYỆT
- `toan10/L10_C4.py`: viết lại `L10_C4_TF_A_01`, `L10_C4_TF_B_01` (mỗi ý 4-5 đúng, 4-5 sai; chân trị kiểm bằng toạ độ); `L10_C4_TF_C_01` gắn mã theo loại phát biểu qua `_TFC_NN`; thêm `_tf_pool` (chặn nếu thiếu 3 đúng/3 sai).
- `toan11/L11_C4.py`: viết lại `L11_C4_TF_A_01`, `L11_C4_TF_B_01`; gắn đơn vị + mức (053/056/057/055 và 062/059/063/067) và mã lỗi cho ý sai.
- `data/ma_loi/L10_C4.json`, `L11_C4.json`: thêm mã mới đánh dấu `cho_duyet: true` (danh sách trong docs/phieu_duyet/DE_CHAN_DOAN_C4_L10_L11.md).
- Chạy thử 100-150 lần/hàm không lỗi; pytest: tests/test_ma_loi.py và test_l10_c4_tf_c.py đạt (chưa chạy hết toàn bộ tests: thiếu thư viện web trên máy ảo).
- Chưa làm: hàm MC/SA cho 13 mã L10 chưa có hàm tạo ra, bổ sung từ Ngân hàng đề cố định, nút Đề chẩn đoán, xuất Excel.
CLAUDE THEM 03/12/2026 — cô Lan duyệt lại.

### 2026-12-09 — L10_C4, L10_C5: thêm biến thể _02 (đổi số) cho 16 câu của đề kiểm tra 45 phút chưa có trong web
- `toan10/L10_C4.py` (8 hàm) và `toan10/L10_C5.py` (6 hàm): `<dang_id>_02`, mỗi lần gọi đổi số liệu/loại hình nhưng giữ cấu trúc và độ khó của câu trong Ngân hàng đề cố định; kèm helper `_cd10_*`. Mã nguồn: `python_web/L10_C4_CD_chuan.py`, `L10_C5_CD_chuan.py`.
- Đáp số kiểm độc lập (toạ độ/numpy, phương sai, tứ phân vị KNTT) 300 lần/hàm; chạy thử ráp đề 80 lần/hàm; đáp số trả lời ngắn ≤ 4 ký tự. Chưa gắn mã lỗi (`loi()`) cho phương án nhiễu.
- `tests/test_mot_id_mot_dang.py`: thêm 14 dạng vào danh sách cho phép (cùng dạng _01/_02).
- Ngân hàng đề cố định: sửa 3 lỗi dữ liệu (L10_C4_B10_VD054_SA_A_CD003: đề A(3;4); L10_C5_TF_A_CD012: thêm số 5 vào mẫu; L10_C5_B14_TH081_SA_A_CD005: đáp số 464).
- Câu Đúng/Sai (4 câu C4, 6 câu C5) chưa dán: còn chờ duyệt ở `python_web/L10_C4_TF_CD_bosung.py`, `L10_C5_TF_bosung.py`.
CLAUDE THEM 09/12/2026 — cô Lan duyệt lại.

### 2026-12-11 — Giao đề chung cho cả lớp (bài giao) — nền cho Mô hình 2 (đề chẩn đoán)
- **Chạy SQL trước khi deploy:** `scripts/sql/2026_12_11_bai_giao.sql` (bảng `bai_giao`; thêm cột `exam_history.bai_giao_id`, `lan_lam`). Nên sao lưu `exam_history` trước.
- Mới: `app/services/bai_giao_logic.py` (hàm thuần: hạn/lượt làm, chọn lần tính điểm, tổng hợp lớp, xuất CSV), `app/services/bai_giao_service.py` (DB, tạo bài giao, chốt kiểm tra trước khi chấm), `app/routers/bai_giao.py` (`POST /api/bai-giao/tao`, `/gv/bai-giao`, `/gv/bai-giao/{id}`, `/gv/bai-giao/{id}/xuat.csv`, `/bai-giao` cho học sinh), 3 template (`teacher/bai_giao*.html`, `student/bai_duoc_giao.html`), `tests/test_bai_giao_logic.py`.
- Sửa: `app/main.py` (đăng ký router); `exam.py::grade_endpoint` (chỉ khi đề là bài giao: kiểm tra lớp/hạn/số lần, lấy user từ phiên đăng nhập, ghi `bai_giao_id`, `lan_lam`; đề thường không đổi); `history_service.luu_ket_qua_cham_bai` (2 tham số tùy chọn); `teacher/de_da_tao.html` (nút “Giao cho lớp” + hộp thoại); `teacher/_base_gv.html` (liên kết “Bài giao”).
- Đề giao được sao chép sang `data/bai_giao/<id>/` (cron dọn file không đụng tới). Đề đã giao không xoá được (khoá ngoại restrict).
- Số lần làm mặc định 2, tính điểm cao nhất (GV đổi được). Lần chấm chỉ tính khi lưu thành công (mất mạng không mất lượt).
- Xuất CSV: từng học sinh × lần × câu/ý, có mã năng lực + mã lỗi.
- Chưa làm: nhập đề chẩn đoán L10/L11 C4 vào dạng `dapan_json`; mã lỗi chung `.80–.96` (chờ duyệt bản vá mã lỗi mới); luyện tập theo mã lỗi của lớp; đề từ máy giáo viên (PDF + bảng đáp án/mã).
CLAUDE THEM 11/12/2026 — cô Lan duyệt lại.

### 2026-12-11 — Nút chuyển giao diện Vũ trụ ↔ Sang trọng (học sinh + giáo viên)
- Mới: `app/static/js/chu_de.js` (nút chuyển, lưu lựa chọn trong localStorage của từng trình duyệt, đổi ngay không tải lại trang), `app/static/css/chu_de.css` (giao diện Sang trọng: nền sáng ngà, vàng đồng, tắt nền sao).
- Cách làm: gỡ/trả các lớp `trang-vu-tru`, `chat-vu-tru`, `bai-vu-tru`, `hd-vu-tru`, `gv-vu-tru`; `giao_dien.css` KHÔNG sửa. Mặc định vẫn là Vũ trụ.
- Gắn vào: `index.html`, `huong_dan.html`, `chat/chat.html` (nút nằm cuối thanh bên), `chat/lam_bai.html`, `teacher/_base_gv.html` (nút nổi góc phải dưới ở các trang không có thanh bên). Không cần SQL.
- Chưa gắn: các trang đăng nhập/đăng ký, `chat/chon_lop.html`, `student/bai_duoc_giao.html` (vốn là nền sáng).
CLAUDE THEM 11/12/2026 — cô Lan duyệt lại.

## 12/12/2026 — Đề chẩn đoán chương IV (L10, L11) lên web + bảng mã lỗi mới (CLAUDE THEM 12/12/2026 — cô Lan duyệt lại)

Mục đích: Mô hình 2 (KH 376/KH-THPTCHV) — giao đề chẩn đoán chung cho cả lớp, HS làm trên web, hệ thống bắt mã lỗi và cho biết đơn vị nào yếu, hổng gốc ở đâu, nên ôn gì trước.

- **Dữ liệu đề**: `data/chan_doan/de_L10_C4.py`, `de_L11_C4.py` (22 câu mỗi đề, đúng đề cô đưa; mỗi phương án nhiễu / mỗi ý Đ–S gắn 1 mã lỗi). `data/chan_doan/xay_dung.py` dựng tệp đáp án `L10_C4_dapan.json`, `L11_C4_dapan.json` (cùng định dạng tệp đáp án của đề sinh từ ngân hàng) và bảng mã `bang_ma_loi_L10_C4.md`, `bang_ma_loi_L11_C4.md` để cô duyệt.
- **Mã lỗi**: dạng `<mã năng lực của câu>.<NN>`. Mã theo đơn vị mang mã ĐẦY ĐỦ của đơn vị gốc (vd câu tích vô hướng sai vì nhầm quy tắc hình bình hành → `L10_C4_B8_NB040.01`); lỗi chung của toán `.80`–`.90` (file mới `data/ma_loi/CHUNG_TOAN.json`); `.98` đọc đề chưa kĩ, `.99` bỏ trống, `.00` chưa phân loại. Số thứ tự NN đếm riêng theo ĐƠN VỊ (bỏ mức NB/TH): sửa lỗi trùng `.01` giữa `B11_NB057` và `B11_TH057` trong gen2.
- **Bảng mã cũ bị thay** (cô đã duyệt xoá): `data/ma_loi/L10_C4.json`, `L11_C4.json` làm lại theo đề chẩn đoán; đơn vị chưa có mã để `chua_ma_hoa`. Mã cũ trong ngân hàng (`loi(...)` ở `data/python_bank/toan10/L10_C4.py`, `toan11/L11_C4.py`) tạm vô hiệu bằng một hàm `loi()` trả nguyên phương án (HS sai chấm `.00`); mã hoá lại thì xoá hàm đó. `tests/test_ma_loi.py`: bỏ 3 điều kiện đòi số hàm có mã cũ.
- **Chấm**: `ma_loi_service.truong_loi` — đề có cờ `ma_loi_hai_chieu` thì ý Đ/S chọn sai ở CẢ hai hướng đều gắn mã của ý (đề cũ không đổi). `phan_tich_service`: `_ma_chung_toan`/`tra_ma_loi` đọc `.80–.96`; thêm `goc_loi` (đơn vị gốc của mã lỗi) vào phân tích từng HS và cả lớp.
- **Web**: `/gv/de-chan-doan` (GV bấm “Nạp đề” → hai đề vào “Đề đã tạo”, giao cho lớp như thường); `app/services/chan_doan_service.py`; `routers/bai_giao.py` thêm 2 đường dẫn; `/gv/phan-tich` thêm khối “Gốc lỗi — nên ôn trước”.
- **Hình vẽ**: đặt ảnh PNG vào `data/chan_doan/hinh/<chương>_c<số câu 2 chữ số>.png` (vd `L10_C4_c17.png`) rồi bấm “Nạp đề” lại. Còn thiếu: L10 câu 17, 18; L11 câu 11, 17, 18.

### 12/12/2026 — Rà soát mã lỗi theo quy ước mới (CLAUDE THEM 12/12/2026 — cô Lan duyệt lại)
- Kiểm tự động toàn bộ `data/ma_loi/*.json` và 2 tệp đáp án chẩn đoán: khoá đơn vị đúng khuôn; NN liên tục từ 01 trong từng đơn vị; đủ 8 trường mỗi mã; `trạng_thái` khớp nội dung; không còn chữ “đề gốc / Đề 1 / Đề 2”; lỗi chung chỉ `.80–.96` (`CHUNG_TOAN.json`); mỗi phương án nhiễu / mỗi ý Đ–S đều có mã, phương án đúng không có mã; mọi mã dùng trong đề đều tồn tại trong bảng. Kết quả: 0 lỗi.
- Còn lệch quy ước, CHƯA sửa (cần cô quyết): (1) `docs/31_YEU_CAU_MA_LOI.md` dòng 14 còn ghi mã chung kiểu cũ `.KHAC` / `.BO_TRONG` — quy ước hiện hành là `.00` / `.99`; (2) `data/ma_loi/bao_cao_L10_C4.txt` và `scripts/bao_cao_khoa_loi.py` là báo cáo tĩnh theo mã cũ, kết quả không còn đúng; (3) ĐÃ SỬA theo ý cô: bảng mã chỉ còn `loai`, `ten`, `mo_ta` (giải thích sai gì), `cach_sua`, `bai_bo_tro`, `ngoai_yccd`; bỏ `vi_du_sai`, `nguyen_nhan` ở `L10_C4.json`, `L11_C4.json`, `CHUNG_TOAN.json`, `xay_dung.py`, `tests/test_ma_loi.py`.

### 12/12/2026 — Bảng mã lỗi ĐẦY ĐỦ chương IV (mọi đơn vị kiến thức) (CLAUDE THEM 12/12/2026 — cô Lan duyệt lại)
- `data/ma_loi/L10_C4.json`: 25 đơn vị (037–061), 80 mã; `L11_C4.json`: 24 đơn vị (048–071), 68 mã. Tên đơn vị lấy theo YCCĐ trong `data/curriculum`. Đơn vị nào cũng có mã.
- Mã của đề chẩn đoán GIỮ NGUYÊN số thứ tự (để đề đã nạp vẫn đúng); mã mới nối tiếp phía sau trong từng đơn vị. Mỗi mã: `loai`, `ten`, `mo_ta` (sai gì), `cach_sua`; `bai_bo_tro` để trống chờ mã hoá ngân hàng.
- Nguồn để sửa: `data/chan_doan/ma_loi_bo_sung_L10_C4.py`, `ma_loi_bo_sung_L11_C4.py`; dựng lại JSON bằng `python3 data/chan_doan/dung_bang_ma_loi.py`. Bản đọc cho cô duyệt: `data/chan_doan/bang_ma_loi_day_du_L10_C4.md`, `..._L11_C4.md`.
- Nội dung các mã bổ sung do Claude soạn từ kiến thức chương trình KNTT, CẦN cô duyệt từng mã trước khi dùng chính thức.

### 12/12/2026 — Giáo viên tự đưa đề lên bằng Excel (CLAUDE THEM 12/12/2026 — cô Lan duyệt lại)
- Trang `/gv/nap-de-excel` (liên kết trong "Bài đã giao"): tải file mẫu theo chương (L10_C4, L11_C4; có sheet "Bảng mã lỗi" đối chiếu), điền đề, tải lên. Không dùng AI, không động tới n8n.
- `app/services/de_excel_service.py`: `tao_mau`, `doc_file` (kiểm từng ô: số câu, đáp án, đơn vị, mã lỗi có trong bảng chương; báo lỗi theo từng câu), `nap` (tạo dòng `de_da_sinh` + tệp đáp án `data/de_tai_len/<de_id>_dapan.json`, cùng định dạng đề từ ngân hàng nên giao bài, làm bài, chấm, phân tích dùng nguyên).
- Ghi mã lỗi trong ô: `037.02` (đơn vị.số lỗi), `86` (lỗi chung), hoặc mã đầy đủ. Phương án sai để trống thì chấm `.00`.
- Router `app/routers/bai_giao.py` thêm 3 đường: GET `/gv/nap-de-excel`, GET `/gv/nap-de-excel/mau/{chuong}`, POST `/gv/nap-de-excel`. Template `teacher/nap_de_excel.html`.
- `requirements.txt` thêm `openpyxl==3.1.5`, `et_xmlfile==2.0.0` → trên VPS cần `pip install -r requirements.txt` khi triển khai.
- Chưa làm: hình vẽ trong đề Excel; máy tạo đề theo mã lỗi (cần mã hoá lại ngân hàng).

### 12/12/2026 — Đưa đề lên: Word → Excel điền sẵn → nạp (CLAUDE THEM 12/12/2026 — cô Lan duyệt lại)
- `/gv/nap-de-excel` có Bước 1: tải đề Word (.docx) → nhận file Excel điền sẵn đề bài, A–D, 4 ý Đúng/Sai, hình, đáp án (nếu Word có mục "ĐÁP ÁN"). Bước 2: cô chỉ điền cột Đơn vị + Mã lỗi (ô vàng). Bước 3: tải Excel lên (như mục trước).
- `de_excel_service.doc_word` / `word_sang_excel`: công thức Word → LaTeX `$...$` bằng `pandoc -f docx -t latex` (pandoc đã có trên VPS, dùng chung với xuất Word); tách "PHẦN I/II", "Câu N.", A–D, a)–d); hình trong Word lưu vào `data/hinh_cache/<sha1[:20]>.png`, ghi mã vào cột "Hình" của Excel và vào tệp đáp án.
- Router: POST `/gv/nap-de-excel/tu-word`. Sheet Excel thêm cột "Hình" (không xoá). Phần III (trả lời ngắn) chưa hỗ trợ, bỏ qua và báo.
- Đã thử trên 2 đề chẩn đoán L10 (18+4 câu) và L11 (19+3 câu): tách đúng, đáp án và hình gắn đúng.

### 12/12/2026 — Thêm lối vào "Bài được giao" cho học sinh (CLAUDE THEM 12/12/2026 — cô Lan duyệt lại)
- `app/templates/chat/chat.html`: thanh bên có mục "Bài được giao" (→ `/bai-giao`). Trước đó học sinh không có đường bấm vào trang làm bài giao cho lớp.

### 12/12/2026 — Sửa màu chữ cột "Đơn vị" ở Phân tích lớp (CLAUDE THEM 12/12/2026 — cô Lan duyệt lại)
- `app/templates/teacher/phan_tich.html`: ô đơn vị tô nền đỏ/vàng/xanh nhạt nay có chữ tối đậm; trước đó chữ sáng của giao diện vũ trụ nằm trên nền sáng nên không đọc được.

### 12/12/2026 — Sửa chữ mờ ở khu "Em cần ôn thêm phần nào?" sau khi làm bài (CLAUDE THEM 12/12/2026 — cô Lan duyệt lại)
- `app/templates/chat/lam_bai.html`: thêm lớp `pt-hs`, `pt-loi` cho khu phân tích; `app/static/css/giao_dien.css`: ép chữ sáng, rõ trên nền vũ trụ (tiêu đề vàng nhạt). Giao diện sang trọng giữ nguyên.

### 12/12/2026 — Trang "Đánh giá học lực" của học sinh (CLAUDE THEM 12/12/2026 — cô Lan duyệt lại)
- Mục "Đánh giá học lực" ở thanh bên Chat AI trước đây là nút không làm gì. Nay dẫn tới `/hoc-luc` (`app/routers/phan_tich.py` thêm GET `/hoc-luc`, template `student/hoc_luc.html`).
- Trang gọi `/api/phan-tich/hoc-sinh` (không lọc chương): tổng số đơn vị Yếu / Cần củng cố / Vững; từng đơn vị có tên đọc được (lấy `ten_don_vi` trong `data/ma_loi`), % đúng, lỗi hay mắc + cách sửa. Không AI, không động tới dữ liệu.

### 12/12/2026 — Công thức đẹp trong mã lỗi + nút "Ôn lý thuyết" theo đơn vị / mã lỗi (CLAUDE THEM 12/12/2026 — cô Lan duyệt lại)
- Chữ mô tả / cách sửa / tên của các mã có công thức nay viết LaTeX (`$\overrightarrow{AB}+\overrightarrow{BC}=\overrightarrow{AC}$`…): nguồn `data/chan_doan/cong_thuc_latex.py` (viết tắt `@AB@`, `~a~`), áp bởi `dung_bang_ma_loi.py` vào `data/ma_loi/L10_C4.json`, `L11_C4.json`, `CHUNG_TOAN.json`. MathJax nạp ở trang `/hoc-luc`, `/ly-thuyet`, khu "Em cần ôn thêm" (lam_bai) và `/gv/phan-tich` (`templates/student/mathjax.html`).
- Ôn lý thuyết không AI: `data/ly_thuyet/ma_loi_ly_thuyet.json` nối đơn vị (hoặc từng mã `đơn_vị.NN`) với các khối lý thuyết CÓ SẴN của cô (tệp .tex không bị sửa). `ly_thuyet_service.khoi_cho_don_vi`, trang `GET /ly-thuyet/{don_vi}?ma=NN`, nút "📖 Ôn lý thuyết" ở `/hoc-luc`. Hiện có lớp 10 chương IV (25 đơn vị); lớp 11 chưa có tài liệu lý thuyết.

### 12/12/2026 — Gắn ID mã lỗi vào các tệp lý thuyết (CLAUDE THEM 12/12/2026 — cô Lan duyệt lại)
- `data/ly_thuyet/0H4-B1..B5.tex` (chương IV lớp 10, vectơ): thêm 19 dòng ghi chú `% MA_LOI: L10_C4_B8_040.01 …` đặt ngay trước từng khối lý thuyết, liệt kê các mã lỗi ứng với khối đó. Dòng `%` không ảnh hưởng biên dịch LaTeX; nội dung web đọc không đổi; kiểu xuống dòng gốc (CRLF) giữ nguyên, tệp chỉ thêm đúng 19 dòng.
- Nguồn sự thật: `data/ly_thuyet/ma_loi_ly_thuyet.json` (đơn vị → khối; nay có thêm khai báo riêng cho 32 mã ở các đơn vị có nhiều khối). Muốn đổi, sửa JSON rồi chạy `python3 data/ly_thuyet/gan_ma_loi.py` (tự xoá dòng cũ và ghi lại).
- Lớp 11 chưa có tài liệu lý thuyết nên chưa gắn.

### 12/12/2026 — Gắn lý thuyết lớp 11 chương IV (bài 10–14) vào đơn vị kiến thức và mã lỗi (CLAUDE THEM 12/12/2026 — cô Lan duyệt lại)
- `data/ly_thuyet/anh_xa.json`: thêm 5 bài `L11_C4_B10..B14` → `1-1H4LT-B1`, `4-1H4LT-B2`, `7-1H4LT-B3`, `10-1H4LT-B4`, `13-1H4LT-B5` (tệp lý thuyết cô đã đưa). Trợ giảng mục B nay tìm được lý thuyết cho câu hỏi chương 4 lớp 11.
- `data/ly_thuyet/ma_loi_ly_thuyet.json`: 24 đơn vị 048–071 → khối lý thuyết; 16 mã ở các đơn vị nhiều khối nối riêng (048, 054, 057, 061, 067, 068, 071).
- `.tex`: thêm 14 dòng ghi chú `% MA_LOI: L11_C4_…` trước từng khối (chỉ thêm dòng, kiểu xuống dòng CRLF giữ nguyên, nội dung web đọc không đổi).
- `gan_ma_loi.py`: nay đọc mọi bảng `data/ma_loi/L*_C*.json`, không chỉ L10_C4. Chạy lại: `python3 data/ly_thuyet/gan_ma_loi.py`.
- Chỉ chương 4 lớp 11; các chương khác gắn dần khi làm tới.

### 12/12/2026 — Sửa trình bày lý thuyết/công thức bị nhảy dòng (CLAUDE THEM 12/12/2026 — cô Lan duyệt lại)
- Nguyên nhân: Tailwind đặt `svg{display:block}` nên mỗi công thức MathJax (xuất SVG) tự xuống dòng riêng. `student/mathjax.html` thêm CSS trả công thức về nội tuyến (`mjx-container svg{display:inline-block}`), công thức `$$…$$` căn giữa; áp dụng cho mọi trang dùng chung (hoc_luc, phan_tich, lam_bai nếu include).
- `student/ly_thuyet.html`: thay `white-space:pre-wrap` bằng bố cục từng dòng: gạch đầu dòng thụt lề treo, công thức đứng riêng căn giữa, đoạn văn bình thường.

### 12/12/2026 — Nền vũ trụ + ô chữ nền ngà cho trang học sinh (CLAUDE THEM 12/12/2026 — cô Lan duyệt lại)
- `/hoc-luc`, `/ly-thuyet/…`: dùng lớp `bai-vu-tru` + nền sao (`vt-sky`) như trang làm bài, nút đổi giao diện vũ trụ/sang trọng hoạt động; mỗi ô có chữ/công thức là thẻ nền ngà đặc (`.vt-the`, `#fbf7ea`) chữ đậm để nổi rõ. Giao diện "sang trọng" vẫn dùng được (lớp bị gỡ → trang sáng như cũ).
- Khối "Em cần ôn thêm phần nào?" sau khi làm bài (`.pt-hs` trong `lam_bai.html`): đổi từ chữ sáng trên nền tối sang thẻ nền ngà, chữ tối.
- CSS ở cuối `app/static/css/giao_dien.css`; tăng `?v=` của giao_dien.css trong `lam_bai.html`.

### 12/12/2026 — Nút đổi giao diện: đổi tên "Giao diện sáng/tối"; giao diện sáng chữ đậm hơn (CLAUDE THEM 12/12/2026 — cô Lan duyệt lại)
- `chu_de.js`: nhãn nút thành "☀ Giao diện sáng" / "☾ Giao diện tối".
- `chu_de.css`: giao diện sáng dùng chữ gần đen, độ đậm 500 (khối lý thuyết 600), chữ xám nhạt (slate-400/500/600, secondary…) đậm lên để tăng tương phản. Tăng `?v=` của chu_de.css/js ở các trang.

### 12/12/2026 — Trang "Bài được giao" (/bai-giao) dùng nền vũ trụ + nút đổi giao diện sáng/tối (CLAUDE THEM 12/12/2026 — cô Lan duyệt lại)
- `student/bai_duoc_giao.html`: cùng cách làm `/hoc-luc` (lớp `bai-vu-tru`, `vt-sky`, thẻ `.vt-the` nền ngà).

### 12/12/2026 — Đề ôn theo lỗi: học sinh tự luyện + giáo viên tạo đề ôn cho cả lớp (CLAUDE THEM 12/12/2026 — cô Lan duyệt lại)
- Học sinh: `/hoc-luc` có thẻ "🎯 Luyện tập theo lỗi của em" (mỗi chương một nút) gọi lại `POST /api/luyen-tap-tiep` đã có (trước đây chỉ hiện sau khi làm bài). Không AI; vẫn bị khoá số lần/ngày.
- Giáo viên: `/gv/phan-tich` có nút "🎯 Tạo đề ôn cho lớp" → `POST /api/gv/de-on-lop` (`app/routers/phan_tich.py`): lấy tối đa 5 đơn vị có nhiều học sinh yếu nhất của lớp/chương, chia đều số câu (mặc định 10), chọn câu bằng `luyen_tap_service.chon_cau_luyen_tap` (ưu tiên dạng ứng với mã lỗi phổ biến), sinh đề, lưu vào "Đề đã tạo" của giáo viên (role teacher, loai_he_so LuyenTap) để bấm "Giao cho lớp" như đề thường. Không AI.
- Giới hạn: ngân hàng chọn được câu theo đơn vị cho lớp 10 chương 4; lớp 11 chương 4 chưa có câu mã hoá theo đơn vị nên báo "chưa đủ câu" (cần mã hoá lại ngân hàng).
- `/bai-giao`: nền vũ trụ + nút đổi giao diện sáng/tối (như `/hoc-luc`).

### 12/12/2026 — Trang Thống kê: mỗi mã lỗi một dòng, công thức hiển thị đẹp (CLAUDE THEM 12/12/2026 — cô Lan duyệt lại)
- `teacher/thong_ke.html` (bảng thống kê theo đơn vị kiến thức): cột "Mã lỗi phổ biến" bỏ cách nối bằng dấu `;`, mỗi mã lỗi một dòng (mã in đậm, dòng dài thụt lề treo); phần "Đề xuất cho giáo viên bộ môn" nạp MathJax để công thức `$…$` hiển thị đúng.
- Kiểm tra ngân hàng lớp 10 chương 4: cả 25 đơn vị đều có câu MC/SA chọn được theo đơn vị (dùng cho đề ôn theo lỗi).

### 12/12/2026 — Đề ôn theo lỗi: đúng thứ tự phần (CLAUDE THEM 12/12/2026 — cô Lan duyệt lại)
- `luyen_tap_service.chon_cau_luyen_tap`: sắp câu theo phần của đề (trắc nghiệm → trả lời ngắn), sort ổn định; trước đây câu trả lời ngắn có thể đứng trước nên trang làm bài in "PHẦN III" trước "PHẦN I". Áp dụng cho cả "Luyện tập tiếp", luyện tập từ trang Học lực và "Tạo đề ôn cho lớp". Đề đã sinh trước đó vẫn giữ thứ tự cũ (tạo đề mới là đúng).

### 13/12/2026 — Chấm điểm: đề thiếu dạng thì chia đều 10 điểm (CLAUDE THEM 13/12/2026 — cô Lan duyệt lại)
- `diem_service.tinh_thang_diem`: đề có ĐỦ 4 dạng (MC, Đúng/Sai, Trả lời ngắn, Tự luận) giữ tỉ lệ chốt 3/2/2/3. Đề KHÔNG đủ 4 dạng: dạng nào không có thì không ghi điểm, tổng luôn 10, chia đều cho các câu, câu Đúng/Sai tính là 4 câu (mỗi ý bằng một câu trắc nghiệm). Ví dụ 6 MC + 3 SA + 1 Đúng/Sai → 10/13 ≈ 0,77 điểm mỗi câu/ý. Tự luận chia theo suất như cũ.
- `data/config/diem_rules.json`: ghi chú + `chia_lai_khi_thieu_phan: true`; `ra_de.html`: tỉ lệ % điểm xem trước theo cùng quy tắc; test cập nhật (`test_diem_service.py`, `test_tu_luan_nhieu_y.py`).
- Áp dụng cho MỌI đề thiếu dạng (đề ôn theo lỗi, đề chẩn đoán chỉ có MC + Đúng/Sai: 18 MC + 4 Đúng/Sai → 10/34 ≈ 0,29 điểm mỗi câu MC, 1,18 điểm mỗi câu Đúng/Sai).
- 13/12/2026: sửa chữ nút 'Làm bài' (/bai-giao) bị trùng màu nền xanh trong thẻ ngà; nút nền màu trong `.vt-the` luôn chữ trắng (giao_dien.css).

### 13/12/2026 — Luyện tập: chọn "tất cả các chương" hoặc một chương cụ thể (CLAUDE THEM 13/12/2026 — cô Lan duyệt lại)
- `/hoc-luc`: thẻ "Luyện tập theo lỗi của em" có hai lựa chọn: nút "Luyện tập tất cả các chương" và ô chọn một chương + nút "Luyện tập chương này".
- `POST /api/luyen-tap-tiep` (`phan_tich.py`): `chuong = "tat_ca"` → lấy kế hoạch trên mọi chương em đã làm, giới hạn trong lớp của đơn vị yếu nhất (đề gắn một lớp), chọn câu theo từng chương rồi gộp, xếp đúng thứ tự phần; `pham_vi_chuong` lưu dạng "4,5". Chọn một chương: chạy như cũ. Không AI; vẫn khoá số lần/ngày.

## CLAUDE THEM 13/12/2026 — cô Lan duyệt lại — Chế độ tiếng Anh cho các trang mới
- **Từ điển giao diện**: thêm `data/i18n/en_hoc_luc.json` (~150 mục): `/hoc-luc`, `/ly-thuyet`, `/bai-giao`, nút luyện tập theo lỗi, `teacher/phan_tich`, `teacher/thong_ke`, và các `message` của `/api/luyen-tap-tiep`, `/api/gv/de-on-lop`. Từ điển tự gộp mọi `data/i18n/en_*.json`.
- **Mã lỗi tiếng Anh**: `data/i18n/ma_loi_en.json` (93 mục: 80 mã L10 chương 4 + mã chung 80–90, 97, 98; khoá dạng `B8_040.01` hoặc `98`; mục `_don_vi` = tên 25 đơn vị). Công thức `$...$` giữ nguyên từ bản tiếng Việt (đã kiểm số lượng `$` khớp). Tên tệp KHÔNG bắt đầu `en_` để từ điển cắt đoạn không gộp nhầm.
- **Mã mới** `app/services/ma_loi_en.py`: `khoa_ma_loi`, `dich_noi_dung_ma`, `ten_don_vi_en`, `dich_phan_hoi` (duyệt JSON, dict có `ma` + ten/mo_ta/cach_sua thì thay bản tiếng Anh khi `lay_ngon_ngu(request)=="en"`). Mã chưa có bản dịch giữ tiếng Việt.
- **Nối vào** `app/routers/phan_tich.py`: `/api/phan-tich/hoc-sinh`, `/gv/phan-tich/data` (dịch phản hồi), `trang_hoc_luc` (tên đơn vị), `trang_ly_thuyet` (tên đơn vị + hộp lỗi).
- **Không dịch được**: nội dung lý thuyết (.tex tiếng Việt trong `data/ly_thuyet`) và tên đơn vị/mã lớp 11 (chưa làm lớp 11).
- **Chưa kiểm thử trên web** (sandbox thiếu fastapi nên `tests/test_i18n*.py` chưa chạy được): cô chạy `pytest tests/test_i18n.py tests/test_i18n_ra_de.py` trên Mac/Codespaces trước khi đẩy.
- Việc đã kiểm: render 3 trang sang EN không còn đoạn chữ Việt hiển thị; bản dịch không thêm dấu nháy/ngoặc nhọn.

## TỔNG KẾT PHIÊN 12–13/12/2026 (để nối sang cuộc trò chuyện mới)
- Mục tiêu hiện tại: giao **lớp 10 chương 4 (Vectơ)** cho học sinh trước; **lớp 11 hoãn** (cần mã hoá lại ngân hàng câu theo đơn vị kiến thức cho L11 C4 để nút luyện tập chạy được; lý thuyết L11 đã gắn mã lỗi).
- Đã làm: gắn `% MA_LOI:` vào lý thuyết L10/L11 (`gan_ma_loi.py` giữ CRLF, chạy lại không đổi); `anh_xa.json`, `ma_loi_ly_thuyet.json`; sửa công thức MathJax; giao diện vũ trụ + thẻ nền ngà (`.vt-the`), nút Giao diện tối/sáng, chữ đậm hơn ở giao diện sáng; `/bai-giao`, `/hoc-luc`, `/ly-thuyet` cùng giao diện; thống kê: mỗi mã lỗi một dòng + MathJax; luyện tập theo lỗi (học sinh: tất cả các chương hoặc một chương; giáo viên: `POST /api/gv/de-on-lop` tạo đề ôn cho lớp); sắp xếp phần I→II→III trong đề luyện tập; quy tắc chấm điểm mới (đủ 4 dạng → 3/2/2/3; thiếu dạng → chia đều tổng 10, câu Đúng/Sai tính 4 ý); chế độ tiếng Anh (mục trên).
- Chưa kiểm trên web: toàn bộ trang/endpoint mới (chỉ kiểm cú pháp, Jinja, 92 test chạy được). Cần: `day web`, trên VPS `pip install -r requirements.txt` (cần `openpyxl`), tải lại cứng Cmd+Shift+R.
- Còn mở: tên đơn vị thân thiện trên `/gv/phan-tich` và mục "Em cần ôn thêm" sau khi nộp bài; có bỏ `cach_sua` ở trang giáo viên không; file cũ `bang_ma_loi_day_du_*.md`, `docs/31_YEU_CAU_MA_LOI.md` dòng 14, `bao_cao_L10_C4.txt`, `scripts/bao_cao_khoa_loi.py`; vùng trống dưới tiêu đề phần ở trang sau khi làm bài (chưa tìm nguyên nhân).
- Quy tắc làm việc: Claude chỉ sửa trên Mac, không push; Lan tự `day web`; mọi thay đổi ghi nối vào file này.


===============================================================================

## 13/12/2026 - Thời gian làm bài (đồng hồ đếm ngược) và dọn dữ liệu cũ

Quy tắc cô Lan chốt: claude/quyet_dinh_thoi_gian_lam_bai.md (trong Project). Tóm tắt:

- Hệ số 1 = 45 phút; hệ số 2, 3 = 90 phút; đề chẩn đoán = 90 phút; giáo viên ghi đè được khi giao bài (cột `bai_giao.thoi_gian_phut`).
- Giờ do MÁY CHỦ giữ (bảng `luot_lam_bai`: bat_dau, han_nop, trang_thai, con_lai_luc_ngat_giay, cong_them). Trang làm bài chỉ hiển thị, đồng bộ mỗi phút, tự nộp khi hết giờ. Bài tự luyện cũng đếm ngược, có nút "Nộp bài" bất cứ lúc nào.
- Làm lại lượt chưa nộp: thời gian mới = min(còn lại + 5 phút, thời gian gốc), có thông báo giải thích. Chỉ cộng 5 phút MỘT lần cho mỗi lượt dở (tải lại trang tiếp theo giữ nguyên hạn cũ) để không kéo dài giờ bằng cách tải lại trang.
- Máy chủ KHÔNG từ chối bài nộp muộn (tránh mất bài vì rớt mạng); hết giờ thì trình duyệt tự nộp.
- File mới: `app/services/thoi_gian_logic.py` (hàm thuần), `app/services/thoi_gian_service.py`, `app/routers/thoi_gian.py` (`POST /api/thoi-gian/bat-dau`, `GET /api/thoi-gian/con-lai/{luot_id}`), `scripts/sql/2026_12_13_luot_lam_bai.sql` (CHẠY TRƯỚC KHI DEPLOY), `tests/test_thoi_gian_logic.py`, `tests/test_thoi_gian_service.py`.
- Sửa: `app/main.py` (đăng ký router; nâng nhóm luồng mặc định 40 -> 200 để 40 học sinh vào cùng lúc không làm đứng web), `app/routers/exam.py::grade_endpoint` (đánh dấu lượt đã nộp), `app/services/bai_giao_service.py` + `app/routers/bai_giao.py` + `teacher/de_da_tao.html` (ô ghi đè số phút), `chat/lam_bai.html` (đồng hồ).
- Dọn dữ liệu: `scripts/cleanup_du_lieu_cu.py` (mặc định chỉ đếm; `--xoa` mới xoá): exam_history và bai_giao 183 ngày, luot_lam_bai và gia_su_hoi_dap 30 ngày, gia_su_luot và phan_tich_luot 3 ngày. Không đụng profiles, classroom_roster, classroom_oauth_gv, lop_giao_vien.
- SỬA LỖI CŨ: `cleanup_chat_history.py` và `cleanup_classroom_coursework.py` dùng khoá anon (`supabase`) nên từ khi bật RLS (v2.47) xoá được 0 dòng mà không báo lỗi. Đã đổi sang `supabase_admin` (service_role).

## 13/12/2026 (tối) — Lý thuyết tiếng Anh + chọn lớp không phụ thuộc Classroom
- `data/ly_thuyet_en/<tệp>.txt`: bản tiếng Anh của 33 tệp lý thuyết đang được ánh xạ (khớp từng khối/dòng với bản Việt; kiểm bằng `python3 scripts/kiem_ly_thuyet_en.py`).
- `ly_thuyet_service`: tham số `en` ở `tim_doan`, `tim_doan_tu_do`, `khoi_cho_don_vi`, `thanh_van_ban_lenh`. Gia sư chỉ dùng bản Anh khi trang English VÀ đề có bản tiếng Anh (`ngu_canh["ban_anh"]`); đề không có bản Anh vẫn ra tiếng Việt. Trang `/ly-thuyet/...` và khung chat kiến thức tự do theo ngôn ngữ trang.
- Thông báo "làm lại +5 phút" có bản tiếng Anh (`thong_bao_en`).
- Trang tham gia Classroom: thêm nút "Vào học ngay"; học sinh luôn thuộc lớp đã chọn trên web, Classroom chỉ là phần thêm.

## 14/12/2026 — Rà soát và bổ sung L10 chương 6 (CLAUDE THEM, cô Lan duyệt lại)
- `data/python_bank/toan10/L10_C6.py`: TF_A, TF_B mỗi ý có 5 đúng và 5 sai (trước 1 đúng 1 sai). Thêm TF_C..TF_F lấy từ ngân hàng cố định (mỗi ý >= 3 đúng, >= 3 sai).
- Thêm 8 câu trả lời ngắn còn thiếu: TH088, TH090, TH091 (đọc từ đồ thị), TH093, TH094, TH097, TH100, TH102. TH091: bản đại số cũ chuyển thành SA_B, thêm MC_B (ngoài YCCĐ, luyện tập thêm).
- Sửa lỗi in LaTeX: TH100 in "f(x) - 0" thay vì "<"; bọc `_lam_sach_latex` bỏ "1x", "x - 0", "+ -N" ở mọi hàm chương 6.
- Mapping: thêm hàng mới, thống nhất "Dang" cho các cặp MC-SA; `id_mc_sa_ngoai_le.json` thêm NB086, NB089, TH095, NB099; `tests/id_mc_sa_ton_dong.json` xoá phần L10_C6 (không còn lỗi).
- Mã lỗi: `data/ma_loi/L10_C6.json` (9/20 đơn vị đã mã hoá), `_ba_nhieu6(..., ma={...})` gắn mã vào nhiễu của 13 hàm; test mới `tests/test_ma_loi_l10_c6.py`.

===============================================================================

## 15–16/12/2026 — Mã lỗi và cách phân tích học sinh, lớp (ghi chép vấn đề + quy tắc đã chốt)

### 1. Mã lỗi: quy ước và vấn đề đã gặp
- Dạng mã: `<mã năng lực có mức>.<NN>`, ví dụ `L10_C4_B7_NB037.02`. NN là số thứ tự lỗi RIÊNG của đơn vị (`data/ma_loi/L10_C4.json`, L11_C4.json). Gắn theo ĐÚNG PHƯƠNG ÁN SAI (không theo chữ A/B/C/D vì phương án bị xáo mỗi lần sinh đề).
- NN đặc biệt dùng chung mọi đơn vị: `.80`–`.96` lỗi chung của toán (`data/ma_loi/CHUNG_TOAN.json`: nhầm dấu, quên nhân hệ số, sai biến đổi đại số, nhầm tỉ số...); `.97` hiếm gặp; `.98` đọc đề chưa kĩ; `.99` bỏ trống; `.00` sai nhưng chưa phân loại.
- Câu Đúng/Sai: mỗi ý một mã (`ma_loi_hai_chieu`): chọn ngược đáp án đúng của ý nào thì ghi mã lỗi của ý đó; `don_vi_y` cho biết ý đó thuộc đơn vị nào. Vì vậy một câu Đ/S được tính thành 4 "mục đánh giá" riêng.
- Vấn đề 1 (sai mức trong mã): cùng một lỗi của đơn vị có thể xuất hiện ở câu mức NB lẫn TH; mã đầy đủ lấy mức CỦA CÂU đang làm (`B7_037.02` ở câu TH là `L10_C4_B7_TH037.02`). Khi thống kê lớp thì gộp theo `<đơn vị>.<NN>`, không tách theo mức.
- Vấn đề 2 (mã không có ở đơn vị): một số phương án nhiễu lấy mã chung `.8x/.9x` thay vì mã đơn vị; thống kê phải xếp riêng nhóm "lỗi chung của toán", không cộng vào lỗi của một đơn vị.
- Vấn đề 3 (lệch bộ mã giữa các đợt): bộ mã lỗi và đáp án của đề chẩn đoán được sửa nhiều lần (07/12 rồi 12–13/12). Bài đã làm trước khi sửa vẫn mang mã cũ; chỉ đối chiếu lại bằng `data/chan_doan/L10_C4_dapan.json` hiện hành. Nếu phát hiện đáp án đúng một câu bị sai (ví dụ tỉ lệ đúng của một câu chỉ vài %) thì sửa đáp án trước rồi mới kết luận về đơn vị.
- Quy tắc hiển thị: MÃ LỖI VÀ TÊN LỖI CHỈ XUẤT HIỆN Ở KHU GIÁO VIÊN. Học sinh KHÔNG thấy mã lỗi, tên lỗi, cách sửa (xem mục 4).

### 2. Cách phân tích HỌC SINH (một em)
- Nguồn: các lượt làm bài đã chấm; mỗi câu (hoặc mỗi ý của câu Đ/S) là một sự kiện gắn với một đơn vị kiến thức.
- Mỗi đơn vị: tỉ lệ đúng = số sự kiện đúng / tổng. Cần ít nhất 3 sự kiện mới kết luận, ít hơn là "Chưa đủ dữ liệu".
- Nhóm: dưới 50% = Yếu; từ 50% đến dưới 75% = Cần củng cố; từ 75% trở lên = Vững. Một ngưỡng duy nhất cho học sinh và cho lớp.
- Tổng hợp mọi chương (trang giáo viên Phân tích học sinh): gom theo CHƯƠNG, không tách từng đơn vị; lỗi chung của toán gộp chung một nhóm vì thuộc năng lực chung.
- Giáo viên xem thêm: mã lỗi hay gặp (tối đa 5), lộ trình ôn, so sánh lần 1 – lần 2.

### 3. Cách phân tích LỚP và định hướng ra đề
- Gộp mọi học sinh của lớp theo đơn vị: đúng/tổng, tỉ lệ, nhóm, số học sinh Yếu trên tổng, danh sách các bạn Yếu (hiển thị bằng mã `<khối><lớp>_<STT>` khi xuất Excel, ví dụ `10C3B_03`; STT lấy từ tiền tố email tài khoản `NN_hovaten_c3b@...`; bạn không làm bài thì bỏ qua).
- Mã lỗi của lớp: số học sinh mắc, số lần, đơn vị chính; `.99` và `.00` ghi riêng.
- Định hướng ra đề giao cho lớp: chỉ xét đơn vị Yếu và Cần củng cố; mức gợi ý NB nếu Yếu, TH nếu Cần củng cố; trọng số = (3 nếu Yếu, 2 nếu Cần củng cố) × (0,5 + số HS yếu / số HS); chia mặc định 10 câu theo trọng số, mỗi đơn vị ít nhất 1 câu; mỗi đơn vị nhắm tối đa 3 mã lỗi nhiều nhất (bỏ `.99`, `.00`).
- Xuất Excel (Phân tích lớp / Phân tích học sinh): các sheet theo đúng thứ tự các bước trên web, có biểu đồ Excel gốc, không để họ tên (dùng mã học sinh); sheet "Phương án chọn" = hàng là học sinh, cột là câu (`1`…`18`, `19a`…`22d`), có dòng "Đáp án đúng", ô xanh đúng, ô hồng sai.
- Việc kiểm: dùng dữ liệu giả và LibreOffice để xem sheet; CHƯA kiểm trên Excel thật với dữ liệu 10C3B trước khi đẩy.

### 4. Phía học sinh: chỉ cho biết YẾU Ở ĐÂU, không có mã lỗi (16/12/2026, cô Lan yêu cầu)
- Học sinh cần biết: mình yếu CHƯƠNG nào, BÀI nào, ĐƠN VỊ KIẾN THỨC nào. Không hiện mã lỗi, tên lỗi, "cách sửa" (mã lỗi chỉ là công cụ của giáo viên).
- `app/routers/phan_tich.py`: `GET /api/phan-tich/hoc-sinh` loại `ma_loi_hay_gap` và `chi_ngoai_yccd` khỏi từng đơn vị TRƯỚC khi trả về; `_van_ban_hoc_sinh` (dùng cho "Hỏi thêm") chỉ còn tên đơn vị + nhóm + tỉ lệ; lời dặn AI bỏ ý "vì sao hay sai/cách sửa", đổi thành gợi ý cách ôn lại; trang `/ly-thuyet/{don_vi}` không còn hộp "Lỗi em hay gặp" (tham số `?ma=` vẫn chọn đúng khối lý thuyết).
- `app/templates/student/hoc_luc.html`: trang "Đánh giá học lực" gom Chương → Bài → Đơn vị, có % đúng của chương (trung bình có trọng số theo số lần làm), nhóm Yếu/Cần củng cố/Vững, liên kết "Ôn lý thuyết"; nút luyện tập đổi tên "Luyện tập phần em còn yếu". Chọn câu luyện tập vẫn dùng mã lỗi ở phía máy chủ (`ma_loi_uu_tien`), học sinh không nhìn thấy.
- `app/templates/chat/lam_bai.html`: mục "Em cần ôn thêm phần nào?" sau khi nộp bài hiện "Lớp · Chương · Bài · Đơn vị" thay cho mã thô, bỏ dòng "Hay mắc lỗi/Cách sửa".
- Chưa kiểm trên web (sandbox thiếu fastapi): chỉ kiểm cú pháp Python, Jinja và JS (`node --check`). Cần: `day web`, Cmd+Shift+R, đăng nhập tài khoản học sinh thử vào `/hoc-luc` và nộp một bài để xem mục "Em cần ôn thêm".


===============================================================================

## 18/12/2026 — Tài khoản quản trị: danh sách lớp, gán giáo viên, mật khẩu tạm

Cô Lan yêu cầu (học sinh dùng email không thật nên không tự lấy lại mật khẩu được). CLAUDE THÊM, cô duyệt lại. Không dùng AI.

- Vai trò `quan_tri` (đã có trong `profiles.vai_tro` từ docs/21) nay có quyền riêng. SQL nâng tài khoản: `scripts/sql/2026_12_18_quan_tri.sql`. Hàm mới `deps.yeu_cau_quan_tri` (chặn ở máy chủ, giáo viên thường nhận 403).
- Router mới `app/routers/quan_tri.py`:
  - `GET /gv/lop/{khoi}/{lop}` — danh sách học sinh của lớp (họ tên, email, đã đồng ý chia sẻ chưa). Quản trị xem mọi lớp; giáo viên chỉ xem lớp mình phụ trách (`lop_giao_vien`).
  - `GET /gv/quan-tri/tim?q=` và `?chua_lop=1` — tìm theo tên/email, hoặc liệt kê học sinh chưa có lớp.
  - `POST /gv/quan-tri/gan-lop` — gán / bỏ giáo viên phụ trách lớp (ghi bảng `lop_giao_vien`; chỉ gán cho tài khoản giáo viên/quản trị). Thay cho việc chạy SQL bằng tay.
  - `POST /gv/quan-tri/tai-khoan/{uid}/reset-mat-khau` — đặt mật khẩu tạm 8 ký tự (bỏ ký tự dễ nhầm 0/O/1/l/I), hiện MỘT lần trên màn hình; ghi qua `auth.admin.update_user_by_id`. Log chỉ ghi email quản trị và email học sinh, KHÔNG ghi mật khẩu.
  - `POST .../sua` đổi họ tên / khối / lớp; `POST .../khoa` khoá/mở khoá đăng nhập (`ban_duration`).
  - Không thao tác được lên tài khoản `quan_tri` (kể cả chính mình).
- Giao diện: `/gv/lop` — quản trị có ô chọn giáo viên cho từng lớp, ô tìm học sinh; bấm tên lớp mở danh sách. Trang mới `teacher/lop_hoc_sinh.html`.
- Quy trình khi học sinh quên mật khẩu (email không thật): em liên hệ quản trị viên → bấm "Mật khẩu tạm" → gửi em → em vào `/cai-dat` đổi lại. (Tài khoản chỉ đăng nhập Google không có mật khẩu: đặt mật khẩu tạm sẽ thêm cách đăng nhập bằng email + mật khẩu cho tài khoản đó.)
- Xuất Excel danh sách học sinh (18/12/2026, CLAUDE THÊM): `GET /gv/lop/{khoi}/{lop}/tai-excel` (quản trị mọi lớp; giáo viên lớp mình phụ trách), `GET /gv/quan-tri/tai-excel-tat-ca` (mỗi lớp một sheet + sheet "Chưa có lớp"), `GET /gv/quan-tri/tai-excel-tim`. Cột: STT, Họ tên, Email, Khối, Lớp, Chia sẻ dữ liệu. Không có mật khẩu. File: `app/routers/quan_tri.py`.
- Sửa lỗi hộp thoại (Sửa / Mật khẩu tạm) trong suốt trên giao diện tối, không thấy gì (18/12/2026): nay nền ngà chữ tối. Thêm nút "Đặt mật khẩu tạm cả lớp": `POST /gv/quan-tri/lop/{khoi}/{lop}/reset-ca-lop` trả file Excel (họ tên, email, mật khẩu tạm mỗi em một mật khẩu); chỉ học sinh của lớp; mật khẩu không vào log. CLAUDE THÊM.
- Test: `tests/test_quan_tri.py`. Chưa chạy trên web thật (cần Supabase): đã kiểm cú pháp, chặn quyền, render 2 trang. Cần thử: đăng nhập quản trị, gán lớp, mở lớp, đặt mật khẩu tạm cho 1 học sinh thử rồi đăng nhập bằng mật khẩu đó.

## 16/12/2026 (tối) — Đồng ý chia sẻ dữ liệu khi đăng ký + Cài đặt tài khoản (đổi mật khẩu)

Cô Lan yêu cầu. CLAUDE THÊM, cô duyệt lại.

### 1. Nút đồng ý chia sẻ họ tên và kết quả bài làm
- Khi đăng ký (`/register/student`) có ô tick (mặc định KHÔNG tick): "Tôi đồng ý chia sẻ họ tên và kết quả các bài làm để đánh giá năng lực cho mô hình AI". Tài khoản đăng ký bằng Google chọn ở màn hình `/chon-vai-tro` (tick rồi bấm ô "Học sinh").
- Cột mới `profiles.dong_y_chia_se` (true / false / null) và `profiles.ngay_dong_y`. `null` = chưa trả lời (tài khoản cũ) -> tính như CHƯA đồng ý.
- Không đồng ý: dùng web bình thường (tạo đề, làm bài, xem điểm, đánh giá học lực) nhưng KHOÁ mọi chỗ hỏi AI. Giáo viên / quản trị không bị khoá.
- Chỗ bị khoá (máy chủ chặn, không chỉ ẩn nút): `POST /api/giasu/hoi` (vẫn trả lời giải chuẩn có sẵn, không qua AI), `GET /api/giasu/de-gan-nhat`, `POST /chat` khi câu hỏi là hỏi kiến thức / hỏi bài (`chat.py::_khoa_chua_dong_y`), `POST /api/phan-tich/hoi-them` với `pham_vi=hoc_sinh` (gửi kết quả học sinh cho AI). `GET /api/giasu/luot` trả thêm `khoa`.
- Hàm: `profile_service.lay_dong_y`, `dat_dong_y`, `gia_su_bi_khoa`, `thong_bao_khoa` (Việt/Anh). Tạo chat thường (tạo đề qua n8n) KHÔNG bị khoá.
- Đọc lỗi cột (chưa chạy SQL) -> coi như chưa đồng ý (khoá), có in cảnh báo trong log.

### 2. Cài đặt tài khoản (`/cai-dat`)
- File mới: `app/routers/cai_dat.py`, `app/templates/auth/cai_dat.html`, `app/templates/auth/_dong_y_chia_se.html` (khối tick dùng chung), `tests/test_cai_dat.py`. Liên kết: thanh bên chat ("Cài đặt tài khoản"), thanh trên khu giáo viên ("Cài đặt").
- Học sinh: xem họ tên/email, bật/tắt chia sẻ (`POST /cai-dat/chia-se`, ghi lại thời điểm).
- Đổi mật khẩu (`POST /cai-dat/doi-mat-khau`): CHỈ hiện và chỉ chấp nhận với tài khoản có đăng nhập bằng mật khẩu (`app_metadata.providers` có `email`); tài khoản chỉ đăng nhập Google/email-liên-kết-Google không có mật khẩu thì không hiện mục này (máy chủ cũng từ chối). Phải nhập đúng mật khẩu hiện tại (kiểm bằng `sign_in`), mật khẩu mới >= 6 ký tự, khác mật khẩu cũ, nhập lại khớp; ghi bằng `supabase_admin.auth.admin.update_user_by_id`. Log chỉ ghi email, không ghi mật khẩu.

### 3. Việc cần làm khi triển khai
1. Chạy `scripts/sql/2026_12_16_dong_y_chia_se.sql` trên Supabase TRƯỚC khi deploy.
2. Lưu ý: học sinh đang dùng (cột `null`) sẽ bị khoá hỏi AI cho tới khi vào Cài đặt tick đồng ý. Muốn bật sẵn cho cả lớp thì dùng câu lệnh tuỳ chọn trong file SQL (cân nhắc: chưa có sự đồng ý rõ ràng của từng em).
3. Kiểm trên web: đăng ký học sinh thử (tick / không tick), vào chat hỏi "giải thích câu 3" -> bị khoá/hoạt động đúng; vào `/cai-dat` bằng tài khoản mật khẩu (có mục đổi mật khẩu) và tài khoản Google (không có mục đó).
4. Chưa chạy trên web thật: đã kiểm cú pháp Python, render Jinja của 4 trang và test hàm.

## 16/12/2026 (đêm) — Sửa lỗi 500 Luyện tập, chữ mờ trang học sinh, giao diện tối trang Cài đặt, thanh bên GV

Cô Lan báo sau khi thử trên web. CLAUDE SỬA, cô kiểm lại.

- LỖI 500 "Luyện tập chương này / tất cả các chương" (`POST /api/luyen-tap-tiep`): hàm đọc `payload.phan_bo` nhưng `LuyenTapRequest` không có trường này (chỉ `DeOnLopRequest` có; hai dòng bị chép nhầm) -> `AttributeError` mỗi lần bấm. Đã bỏ hai dòng, số câu = `payload.so_cau` hoặc `LUYEN_TAP_SO_CAU_MAC_DINH`. File: `app/routers/phan_tich.py`.
- Chữ mờ trên thẻ ngà ở `/hoc-luc`, `/bai-giao`, `/ly-thuyet` (giao diện Vũ trụ): luật "chữ phụ sáng trên kính mờ" (`.text-slate-500` -> #d3d7ee, 14/12) đè lên luật chữ tối trong thẻ -> chữ trắng trên nền ngà. Đã thêm luật có độ ưu tiên cao hơn cho `.vt-the` (chữ phụ #374151, báo lỗi đỏ đậm, liên kết xanh đậm) ở cuối `app/static/css/giao_dien.css`; đổi `?v=` của giao_dien.css thành 20261216a ở mọi trang để trình duyệt tải lại.
- Trang `/cai-dat` có giao diện tối/sáng như các trang học sinh khác (nền sao, thẻ ngà chữ tối, nút chuyển giao diện góc dưới); thông báo thành công/lỗi dùng màu tương phản cao.
- Thanh bên trang chat của GIÁO VIÊN: bỏ "Đánh giá học lực", "Thống kê năng lực (GV)", "Bài được giao"; chỉ còn "Khu vực giáo viên" (đổi tên từ "Khu giáo viên"), Hướng dẫn, Cài đặt, Đăng xuất. Học sinh vẫn thấy Đánh giá học lực và Bài được giao. Trang Thống kê năng lực vẫn vào được từ trong khu giáo viên.
- Chưa chạy trên web: đã kiểm cú pháp Python và render Jinja. Cần thử: tài khoản học sinh bấm "Luyện tập chương này" (cần đã có bài chấm trong chương), xem `/hoc-luc`, `/bai-giao`, `/cai-dat` ở cả hai giao diện, và tài khoản giáo viên xem thanh bên.

## 16/12/2026 (đêm, tiếp) — Đề luyện tập 20 câu; sửa chữ đề bài tối trên nền tối ở trang làm bài

- Đề "Luyện tập phần em còn yếu": mặc định 20 câu (`config.LUYEN_TAP_SO_CAU_MAC_DINH` 10 -> 20; biến môi trường cùng tên trong `.env` trên VPS, nếu có, vẫn ghi đè). Cô Lan: 10 câu quá ít để đánh giá.
- `luyen_tap_service.chon_cau_luyen_tap`: BÙ CÂU THIẾU. Đơn vị yếu ít dạng trong ngân hàng thì kế hoạch không đủ số câu; nay lấy thêm dạng chưa chọn trong cùng chương (ưu tiên đơn vị có trong kế hoạch, dạng chưa làm gần đây, mức thấp), không lặp một dạng trong cùng đề. Kiểm bằng dữ liệu giả L10 chương 4 (8 đơn vị yếu): đủ 20 câu, 20 dạng khác nhau. Chương mà ngân hàng không đủ dạng thì đề vẫn ngắn hơn 20.
- Nguồn đề luyện tập: các hàm sinh Python trong `data/python_bank/toan<lớp>/L<lớp>_C<chương>.py` (chỉ MC và trả lời ngắn), chọn theo kế hoạch của `phan_tich_service.ke_hoach_luyen_tap` từ kết quả chấm của chính học sinh; không AI tự nghĩ đề.
- CSS: luật nền mờ 14/12 ép chữ tối (#1f2937) lên `.cau-hoi`, `.ket-qua` ở trang làm bài, vốn là thẻ TỐI -> đề bài tối trên nền tối. Đã bỏ hai lớp này khỏi luật ép chữ tối, đặt chữ sáng #eae6d6. `giao_dien.css?v=20261216b`.

## 19/12/2026 - Lớp -> Năng lực từng chương (cô Lan duyệt)
- Trang mới `/gv/lop/nang-luc-chuong` (+ `/data`, `/xlsx`): gộp MỌI lần làm của lớp, kể cả em tự bấm "Luyện tập tiếp" (không có bài giao), xếp Yếu / Cần củng cố / Vững cho từng chương và từng đơn vị. Chọn nguồn: mọi bài làm / chỉ tự luyện tập / chỉ đề chẩn đoán.
- `app/services/nang_luc_chuong_service.py` (quy tắc cố định, không AI): dùng lại `phan_tich_hs_service.tong_hop` nên khớp trang Phân tích học sinh và nút "Củng cố". Phân loại đề: blueprint.chan_doan / loai_he_so=LuyenTap.
- Excel `xuat_excel_service.nang_luc_chuong_xlsx` (3 sheet: Theo chương, Đơn vị, Từng học sinh) GIỮ HỌ TÊN ĐẦY ĐỦ vì đây là trang cá nhân của cô; khi đưa đi nơi khác cô tự đổi tên. KHÁC Phân tích lớp (xuất mã Lớp_STT).
- Menu Lớp thêm "Năng lực từng chương". Test: `tests/test_nang_luc_chuong.py` (4). Không đổi bảng/SQL.

## 20/12/2026 - Thêm 3 dạng tự luận từ bộ đề ôn CKI Toán 10 (CLAUDE THÊM, cô Lan duyệt lại)
- Nguồn: 6 đề ôn CKI cô Lan yêu cầu (bám ma trận + YCCĐ). Đối chiếu mapping L10 chương 4, 5: các dạng trắc nghiệm, trả lời ngắn, đúng/sai đã có; thiếu 3 dạng tự luận hai ý.
- `L10_C4_TH051_TH052_TL_A_01` (toạ độ, độ dài vectơ AB; điểm M thuộc trục hoành để A, B, M thẳng hàng; B = A + k.AM nên M luôn nguyên).
- `L10_C4_TH058_VD061_TL_A_01` (tam giác đều cạnh a, trọng tâm G: tổng ba tích vô hướng; giá trị nhỏ nhất của T và vị trí M - câu chốt VDC) và `_02` (hình chữ nhật tâm O: OA.OC; giá trị nhỏ nhất của MA.MC+MB.MD). Cùng dạng, khác lời dẫn.
- `L10_C5_TH080_TH081_TL_A_01` (mẫu 9-11 số liệu: khoảng biến thiên, khoảng tứ phân vị, phương sai, độ lệch chuẩn; quy ước tứ phân vị của SGK, `_tu_phan_vi`).
- Thêm 3 dòng Mapping (`cac_y`), thêm `L10_C4_TH058_VD061_TL_A` vào `CHO_PHEP_NHIEU_HAM`. Chưa dịch bản tiếng Anh (cô Lan tự dịch); chưa chạy trên web thật.
- Test: `tests/test_l10_tl_cki_20_12.py` tính lại đáp số độc lập từ chính đề bài.

## 21/12/2026 - Soi kỹ chương 5 lớp 10 (CLAUDE THEM, cô Lan duyệt lại)
- Chạy 150 lần mỗi hàm cho cả 59 hàm `L10_C5_*`: không lỗi, đáp án SA ≤ 4 kí tự, 4 phương án khác nhau, đúng một `\True`.
- Thêm 3 bản trả lời ngắn cùng chữ cái, cùng dạng với bản MC: `L10_C5_B12_NB063_SA_A_01` (gọi lại hàm MC với dang=2), `L10_C5_B14_TH080_SA_B_01` (gọi lại hàm MC), `L10_C5_B12_TH071_SA_A_01` (viết riêng, làm tròn đến hàng phần trăm vì bản MC làm tròn hàng phần nghìn sẽ dài 5 kí tự).
- Chuẩn hoá cột `Dang` của 16 dòng SA trong `data/mapping/toan10/L10_C5.json` cho trùng chữ với dòng MC cùng dạng (chỉ đổi mô tả, không đổi ID, không đổi hàm).
- Sửa 2 dòng Mapping tự luận hai ý (`L10_C4_TH058_VD061_TL_A`, `L10_C5_TH080_TH081_TL_A`): `content` ghép đúng từ curriculum và `muc_do` đúng theo curriculum (trước đó làm hỏng `test_mapping_curriculum`).
- `tests/id_mc_sa_ton_dong.json`: bỏ 19 ID của L10_C5 đã sửa xong (còn 8 ID chỉ-MC: NB062, NB064, NB065, NB070, TH067, TH076, NB085, TH083 - lý thuyết/trả lời chữ, đề xuất làm ngoại lệ, chờ cô Lan duyệt).
- Test: `tests/test_l10_c5_soi_ky_21_12.py` tính lại độc lập trung bình, trung vị, tứ phân vị, mốt, khoảng biến thiên, khoảng tứ phân vị, phương sai, độ lệch chuẩn, giá trị bất thường và sai số tuyệt đối từ chính mẫu số liệu trong đề.
- Soi kỹ học kỳ 1 (chương 1-4, cùng bộ kiểm tra 60 lần/hàm): chỉ có 1 lỗi hình thức, đã sửa: `L10_C1_B1_NB007_MC_A_01` có một phương án kết thúc bằng dấu chấm trong khi 3 phương án còn lại không. `thieu.py 10 --cuoiki1`: thiếu 0.
- Đọc lại code chương 5, sửa thêm 2 lỗi logic (CLAUDE, cô Lan duyệt lại):
  - `L10_C5_B13_VD077_TL_A_01`: lời giải câu c viết "cả số trung bình lẫn trung vị cao hơn" nhưng khoảng 12% bộ số có hai số đặc trưng nghiêng về hai bạn khác nhau hoặc trung vị bằng nhau. Nay chỉ giữ bộ số mà hai số đặc trưng cùng chiều.
  - `L10_C5_TF_B_01` ý b (ý sai "khoảng tứ phân vị bằng Q2"): khoảng 4% bộ số có Q3 - Q1 = Q2 nên ý sai thành đúng. Nay loại các bộ số đó.
  - Thêm test độc lập: đếm dòng sai ở bảng tổng (VD070 MC và SA), cùng chiều trung bình/trung vị (VD077 TL), hai mẫu cùng trung bình và kết luận ổn định đúng (VD083, VD084 TL), TF_B không có ý sai thành đúng.
  - Rà số phương án trắc nghiệm có giá trị số trùng nhau (C1-C5, 40 lần mỗi hàm): không có.

## 22/12/2026 - Câu "ai bắn ổn định hơn" (L10_C5_B14_VD083_MC_A_01): bỏ phương án làm lộ đáp án

Cô Lan báo: đáp án đúng nhắc cả điểm trung bình nên dài nhất, học sinh quen chọn câu dài. CLAUDE SỬA, cô kiểm lại.

- 4 phương án nay cùng một khuôn, dài như nhau: (An / Bình) x (vì có độ lệch chuẩn nhỏ hơn / lớn hơn). Không nhắc điểm trung bình. Muốn chọn đúng phải vừa tính độ lệch chuẩn, vừa hiểu nhỏ hơn là ổn định hơn.
- Thêm xuống dòng trước câu hỏi "Ai bắn ổn định hơn và vì sao?" (trước đây dính vào dòng số liệu của Bình).
- Sửa cả bản tiếng Anh (`python_bank_en`) và từ điển `data/i18n/bank/en_L10_C5.json`. Không đổi ID, Mapping, `math_type.py`.

## 22/12/2026 - Đúng/Sai chương 5 lớp 10 (L10_C5_TF_A_01, TF_B_01): cho mẫu bằng bảng tần số

Cô Lan yêu cầu. CLAUDE VIẾT LẠI, cô kiểm lại. Bản cũ (cho dãy số) còn trong git.

- a) NB bài 13: mốt, vị trí trung vị, công thức số trung bình, Q2. b) TH bài 14: khoảng biến thiên, khoảng tứ phân vị. c) VD: TF_A hỏi bài 13 (số trung bình so với trung vị, đếm số liệu lớn hơn số trung bình), TF_B hỏi bài 14 (phương sai, độ lệch chuẩn, giá trị ngoại lệ, đếm quanh số trung bình). d) VDC: cộng / bớt / nhân / chia / nhân rồi cộng mọi giá trị, hỏi một số đặc trưng bất kì tăng, giảm bao nhiêu đơn vị, bao nhiêu lần hay không đổi.
- Mỗi ý có ít nhất 3 phát biểu đúng và số phát biểu sai bằng số đúng, rút ngẫu nhiên. Số trung bình gọn 1 chữ số, phương sai gọn 2 chữ số thập phân.
- Đã sửa cột "Dang" của hai dòng Mapping, dịch bản Anh. Bản Anh chương 5 còn thiếu 6 hàm `_02` thêm ngày 09/12 (39 đoạn chưa dịch) - có từ trước, chưa làm.
- Test kiểm đáp án độc lập: `tests/test_l10_c5_tf_bang_tan_so.py`.

## 22/12/2026 - Phần III chương 5 lớp 10: bỏ câu bảng tổng, thêm mẫu ban đầu ~20 giá trị, sửa câu biểu đồ hộp

Cô Lan yêu cầu. CLAUDE LÀM, cô kiểm lại.

- BỎ khỏi ngân hàng L10_C5_B12_VD070_SA_A và bản trắc nghiệm cùng câu VD070_MC_A (đếm dòng sai trong bảng tổng). Lưu ở `data/luu_tru/L10_C5_luu_tru.py`, `L10_C5_mapping_luu_tru.json`. Bản tự luận VD070_TL_A còn giữ.
- THÊM dạng B: mẫu ban đầu 18-22 giá trị CHƯA sắp xếp, bối cảnh thực tế. VD077_MC_B, VD077_SA_B hỏi trung vị / Q1 / Q3; VD084_MC_B, VD084_SA_B hỏi khoảng tứ phân vị. Nhiễu MC có kết quả do quên sắp xếp.
- VIẾT LẠI VD078_MC_A_01, VD078_SA_A_01: trục số có chia vạch, mỗi chấm tròn là một số liệu, không đánh dấu riêng giá trị ngoại lệ; hỏi CÓ BAO NHIÊU giá trị bất thường (1-4), luôn có số liệu nằm xa hộp nhưng chưa vượt ngưỡng.
- Đã dịch bản Anh; test đáp án độc lập nằm chung `tests/test_l10_c5_tf_bang_tan_so.py`.

## 22/12/2026 (tiếp) - Chương 5 lớp 10: đổi hết các câu "tìm giá trị ngoại lệ", bỏ tự luận bảng tổng, dịch đủ bản Anh

Cô Lan duyệt đổi hết. CLAUDE LÀM.

- VD084_MC_A, VD084_SA_A: bảng 14-16 số chưa sắp xếp, hỏi có bao nhiêu giá trị bất thường. VD078_SA_A_02: bảng số liệu kèm biểu đồ hộp (đọc Q1, Q3 từ hình rồi đếm trong bảng). VD078_TL_A_01: hình mới, ý c) đếm và nêu các giá trị bất thường.
- BỎ VD070_TL_A (bảng tổng). Đơn vị VD070 nay không còn hàm nào; bản cũ ở `data/luu_tru/`.
- Dịch nốt 6 hàm `_02` của chương 5 sang tiếng Anh: kiểm tương đương 59 hàm, lệch 0.
- `scripts/day.sh`: tự gỡ `.git/index.lock` bị bỏ quên khi không có tiến trình git nào chạy, để `day` / `day web` không bị kẹt.

## 22/12/2026 (sáng) - Gộp bản vá 20-21/12 vào dự án

- Bản vá `Chuong5_va_HK1_soi_ky_21_12_2026.patch` chưa từng được áp dụng; nay gộp chung với các sửa đổi chương 5 ngày 22/12.
- Chỗ trùng nhau thì GIỮ bản 22/12 cô Lan đã chốt: VD070 (đã bỏ), VD078, VD084 (đếm số giá trị bất thường), TF_B (bảng tần số; phát biểu sai trùng giá trị đúng đã được loại). Bỏ các test của bản cũ tương ứng.
- TH080_SA_B: lời hỏi bản trả lời ngắn đổi thành "Tìm giá trị bất thường của mẫu số liệu trên".
- VD077_MC_A_01: rút gọn bốn phương án cho dài như nhau (đáp án đúng trước đây dài nhất nên lộ). Gộp xung đột chương 4: giữ cả TF_E và ba tự luận CKI.

## 22/12/2026 (trưa) - Biểu đồ hộp chương 5: bỏ râu vẽ sai

Cô Lan phát hiện. VD078 (MC_A_01, SA_A_01, SA_A_02, TL_A_01) kéo râu tới số nhỏ nhất, lớn nhất, trái với SGK KNTT (râu dừng ở Q1 - 1,5.Delta_Q và Q3 + 1,5.Delta_Q, chấm ngoài râu là giá trị bất thường). Vẽ râu đúng thì lộ đáp án, nên nay chỉ vẽ phần hộp và ghi rõ "chưa vẽ hai râu"; học sinh tự tính hai mốc.

## 22/12/2026 (tối) - Bổ sung các dạng của đề CK1 Toán 10 (ma trận 1.1 của tổ) vào ngân hàng

Cô Lan yêu cầu. CLAUDE LÀM trên máy Mac, cô kiểm lại.

- THÊM L10_C4_TF_F_01: Đúng/Sai hình chữ nhật ABCD tâm O biết hai cạnh, M trung điểm BC hoặc CD. a) hai vectơ cùng phương; b) hệ thức trung điểm, tích vô hướng; c) tự gắn hệ trục: côsin góc của tam giác, điểm N để hai đoạn vuông góc; d) giá trị nhỏ nhất của tích vô hướng, bán kính đường tròn ngoại tiếp, hình chiếu.
- THÊM L10_C5_TF_D_01: Đúng/Sai bảng tần số. a) xu thế trung tâm; b) ý nghĩa của độ phân tán; c) phương sai, độ lệch chuẩn, giá trị ngoại lệ; d) gộp hai mẫu, nhân rồi cộng.
- Đề thi dùng thang Biết, Biết, Hiểu, Vận dụng của ma trận tổ; trong ngân hàng cô Lan chốt GIỮ thang NB, TH, VD, VDC vì luyện tập cần khó hơn thi.
- THÊM L10_C5_B13_TH076_MC_B, SA_B: mẫu có một giá trị bất thường, số trung bình hay trung vị đại diện tốt hơn, bằng bao nhiêu. Dãy số luôn được chọn sao cho quên sắp xếp thì ra kết quả sai.
- THÊM L10_C4_B11_VD061_TL_B: hai lối đi trong khu đất hình tam giác. _01 tính AM, tìm N để BN vuông góc AM; _02 cho N, chứng minh vuông góc, tính BN.
- THÊM biến thể L10_C3_B6_VD036_SA_B_02: đảo giữa hồ, có hình. Sửa "Dang" của VD036_MC_B, SA_B cho bao đủ các biến thể. Đã dịch bản Anh.
- BỔ SUNG ý cho L10_C5_TF_A, TF_B (ý b): ghi nhầm giá trị lớn nhất thì khoảng biến thiên đổi, khoảng tứ phân vị không đổi.
- Bản Anh của các hàm mới ở chương 4, 5 CHƯA dịch (chờ cô duyệt bản Việt).
- Test đáp án độc lập: `tests/test_l10_de_ck1_22_12.py`, `tests/test_l10_c5_tf_bang_tan_so.py`.

## 22/12/2026 (tối) - THÊM L10_C5_TF_C_01: Đúng/Sai hai mẫu số liệu cho bằng hai bảng tần số

Cô Lan yêu cầu. Hai mẫu đo cùng một đại lượng, cùng cỡ mẫu (20 hoặc 50), cùng số trung bình, cùng khoảng biến thiên, khác tứ phân vị; đúng một mẫu có giá trị bất thường nhưng lại tập trung hơn. a) NB bài 13 một mẫu; b) TH bài 14 mẫu còn lại; c) VD bài 13 cả hai mẫu; d) VDC bài 14: bên nào ổn định hơn, nên chọn bên nào. Sáu bối cảnh (đường đi học, pin, giao hàng, cà chua, xe buýt, máy rót nước). Bản Anh CHƯA dịch (chờ cô duyệt bản Việt). Test: `tests/test_l10_c5_tf_bang_tan_so.py::test_tf_c_hai_mau`.

## 24/12/2026 - Đưa bộ đề kiểm tra chương 5 lớp 10 (mã 1009-1012) vào ngân hàng: cùng đơn vị kiến thức, khác cách hỏi

Cô Lan yêu cầu ra bộ đề khác cách hỏi để học sinh không học tủ, duyệt đề rồi bảo đưa vào ngân hàng. CLAUDE LÀM trên máy Mac, cô kiểm lại.

- BIẾN THỂ: NB063_MC_A_03 (biết sai số tuyệt đối, tìm số gần đúng); NB085_MC_A_04 (tính số đặc trưng để làm gì); TH074_MC_A_02 (biết Q1 hoặc Q3, tìm số liệu còn thiếu); TH082_MC_A_02, SA_A_02 (tổng bình phương độ lệch và độ lệch chuẩn); VD083_MC_A_02 (đọc hai biểu đồ cột); VD078_MC_A_02, SA_A_03 (từ phần hộp, đếm số nguyên là giá trị bất thường); TF_A_02 (ý d đổi số câu đúng thành số điểm).
- DẠNG MỚI: VD077_MC_C, SA_C (nhập sai một số liệu thì số đặc trưng nào thay đổi); VD084_MC_C, SA_C (đếm số liệu thuộc đoạn từ số trung bình trừ s đến số trung bình cộng s). Hai dạng này có ghi "boi_canh".
- Sửa cột "Dang" của NB063_A, NB085_A, TH074_A, TH082_A, VD083_A, TF_A cho bao đủ các biến thể. Không đổi ID cũ, `math_type.py`, Curriculum.
- Bản Anh của các hàm mới CHƯA dịch (chờ cô duyệt bản Việt).
- Test đáp án độc lập: `tests/test_l10_c5_hoi_khac_24_12.py`.
- Cô Lan DUYỆT bản Việt chiều 24/12/2026. Theo yêu cầu của cô, mọi hình biểu đồ hộp VD078 (MC_A, SA_A, TL_A) ghi kí hiệu Q_1, Q_2, Q_3 trên hộp; bản Anh chưa có kí hiệu này, làm khi dịch.
- TF_A_02 ý d): viết lại câu dẫn cách tính điểm (tặng điểm khi bắt đầu thi, cộng điểm mỗi câu đúng) cho học sinh dễ hiểu, theo yêu cầu cô Lan.

## 28/12/2026 (tối) - Gửi dạng: một nút chép lời nhắn và mở Gemini, thay Gem đã bị Google ngừng

Cô Lan phát hiện trang Gửi dạng không còn đường vào Gem. Nguyên nhân: `GEM_SOAN_DANG_URL` trống nên nút không hiện, và Google đã ngừng Gem (xoá 17/12/2026) nên link cũ cũng không mở được. CLAUDE LÀM trên máy Mac, cô kiểm lại.

- THÊM `app/services/soan_dang_service.py` và `GET /gv/gui-dang/loi-nhan`: ghép lời nhắn từ `docs/gem_soan_dang/` (chỉ dẫn, chuẩn hàm, hàm mẫu đúng loại câu) và danh mục ID của bài đã chọn, đọc trực tiếp từ `data/`. Web không gọi AI, không tốn lượt.
- Trang Gửi dạng: Bước 1 chọn bài, loại câu, dán đề, bấm "Chép lời nhắn và mở Gemini" (hoặc tải lời nhắn thành tệp). Bước 2 dán cả câu trả lời vào ô 1, trang tự tách code xuống ô 2; có phiếu mẫu, code mẫu. Hàng chờ duyệt và cách duyệt giữ nguyên.
- BỎ `GEM_URL`. Đổi "Gem" thành "Gemini" ở thông báo lỗi, trang Hướng dẫn, `docs/30_HUONG_DAN_SU_DUNG.md`; thêm bản dịch tiếng Anh.
- Test: `tests/test_soan_dang_28_12.py`.

## 29/12/2026 - Lớp 10 chương 6, Bài 15 Hàm số: thêm cách hỏi (20 hàm)

Cô Lan bảo làm tiếp phần hàm số. Trước đó mỗi dạng của Bài 15 (trừ cước điện thoại VDC) chỉ có một hàm _01 nên đề hay lặp kiểu câu. CLAUDE LÀM trên máy Mac, cô duyệt lại.

- BIẾN THỂ: NB086_MC_A_02 (công thức nào cho / không cho y là hàm số của x); NB087_MC_A_02 (tập xác định, chỉ một điều kiện), NB087_SA_A_02 (tìm đầu mút m của tập xác định); NB089_MC_A_02 (bốn hình vẽ, hình nào là / không là đồ thị hàm số); TH088_MC_A_02, SA_A_02 (hàm số cho bằng bảng); TH088_MC_A_03, SA_A_03 (hàm số cho bằng hai công thức); TH090_MC_A_02 (chọn khoảng đồng biến, nghịch biến), SA_A_02 (tính a + b); TH091_MC_A_02, SA_A_02 (đạt giá trị lớn nhất, nhỏ nhất tại x nào); VD092_MC_A_02, SA_A_02 (tiền taxi, VD); VD092_MC_B_04, SA_B_04 (tiền taxi, VDC, hỏi ngược).
- DẠNG MỚI: NB087_MC_B, SA_B (tập giá trị đọc từ đồ thị); NB089_MC_B, SA_B (điểm thuộc đồ thị).
- SỬA LỖI HÌNH `_hinh_gap_khuc` (bản Việt và bản Anh): ô lưới bước 1 cm trong khi đơn vị trục là 0,8 cm nên lưới lệch số nguyên, không đọc được toạ độ. Nay lưới đúng 1 đơn vị và có ghi số trên hai trục; áp dụng cho mọi câu đọc đồ thị của Bài 15.
- Sửa lời giải TH090_MC_A_01: "giảm từ 1 lên -2" thành "giảm từ 1 đến -2".
- Mapping: sửa cột "Dang" cho bao đủ biến thể; VD092 thêm "boi_canh" tien_taxi. Không đổi ID cũ, `math_type.py`, Curriculum.
- Các phương án nhiễu mới CHƯA gắn mã lỗi. Bản Anh CHƯA dịch (chờ cô duyệt bản Việt).
- Test đáp án độc lập: `tests/test_l10_c6_b15_29_12.py`.

## 29/12/2026 (chiều) - Lớp 10 chương 6: Bài 16, 17, 18 (63 hàm), rà lại toàn bộ hàm cũ, dịch xong bản Anh

Cô Lan DUYỆT Bài 15 và bảo làm tiếp các dạng, bài sau, kiểm tra thật chặt. CLAUDE LÀM trên máy Mac; 63 hàm mới chờ cô duyệt lại.

- THEO DUYỆT CỦA CÔ: câu nhận ra hàm số từ BẢNG giá trị chuyển từ NB089_MC_A_01 sang NB086_MC_A_03; câu bốn hình vẽ nay là NB089_MC_A_01. Lưới vectơ chương 4 (`_c4_luoi`) sửa thành đúng 1 ô = 1 đơn vị, cả bản Anh.
- BÀI 16 (28 hàm): biến thể _02, _03 cho NB096_A, TH093_A, TH094_A, TH095_A, TH097_A, VD098_A (cầu treo; cổng hỏi ngược). Dạng mới: NB096_B (giao điểm với trục tung), NB096_C (phát biểu đúng, sai về parabol), TH097_B (tìm b, c từ đồ thị), VD098_B (rào vườn, độ cao quả bóng), VD098_C (giá vé để doanh thu lớn nhất, VDC), VD098_TL_B.
- BÀI 17 (24 hàm): biến thể cho NB099_A, TH100_A, TH101_A, TH102_A. Dạng mới: NB099_SA_A, NB099_B (biệt thức), NB099_C (phát biểu về định lí dấu), TH100_B (tham số m, LUYỆN TẬP THÊM ngoài YCCĐ), VD103_B (mảnh vườn), VD103_C (giá bán để có lãi, VDC), VD103_TL_B.
- BÀI 18 (8 hàm): biến thể cho TH104_A, TH105_A; dạng mới TH105_MC_B (chọn hệ tương đương, chỉ có MC - ghi trong id_mc_sa_ngoai_le.json).
- TỰ LUẬN HAI ĐƠN VỊ (3 hàm): TH094_TH105_TL_A, TH095_TH101_TL_A, TH101_TH104_TL_A.
- LỖI CŨ ĐÃ SỬA: TF_F ý c ("Tổng các nghiệm của phương trình (1) bằng ...") có trường hợp chấm SAI một phát biểu ĐÚNG khi nghiệm ngoại lai bằng 0; hình parabol không ghi số nào trên trục; TH100_MC_A có phương án khoảng ngược (5; 3); TH101_MC_A in lệnh \le ngoài công thức; TH093_SA_A lời giải mất số hạng 0; "2 . -1" thiếu ngoặc; VD103 bỏ "vận tốc ban đầu" vì không dùng khi giải; "4; ...; 4" ở TH100_SA, TH102_SA.
- MÃ LỖI: thêm mã cho 11 đơn vị của Bài 16, 17, 18 (096-105, 093-095) và gắn vào nhiễu của các hàm mới - cô duyệt lại.
- Curriculum: thêm mục dang_luyen_tap_them cho TH091, TH100 (chỉ ghi chú, không đổi YCCĐ).
- BẢN ANH: dịch xong cả chương 6 (138/138 hàm, gồm TF_A..TF_F); `scripts/kiem_tuong_duong.py L10_C6` lệch 0. Nếu cô sửa bản Việt thì chỉ dịch lại đoạn đổi.
- Test độc lập (đọc đề rồi tự tính, xét cả bốn phương án): `test_l10_c6_b15_29_12.py`, `test_l10_c6_b15_cu_29_12.py`, `test_l10_c6_b16_b18_29_12.py`, `test_l10_c6_tf_29_12.py`. Chạy nhiều lần hơn: `CHV_LAN=1000 pytest ...`.

## 29/12/2026 (tối) - Lớp 10: đa dạng lời văn chương 6, chương 7; mở rộng và sửa chương 7 (44 -> 124 hàm)

Cô Lan yêu cầu ngân hàng đủ lớn, học sinh đọc vào không thấy là câu đã làm; được thay vài chữ nhưng không đổi nghĩa. CLAUDE LÀM trên máy Mac, chờ cô duyệt lại.

- MỚI `data/python_bank/cach_hoi.py`: lớp đổi lời văn dùng chung. Mỗi tệp chương khai báo `CACH_HOI` (câu gốc và các cách nói cùng nghĩa) và `BOI_CANH`, rồi gọi `ap_dung(...)` ở cuối tệp. Không đổi ID, số liệu, đáp án; bản Việt và bản Anh rút giống nhau khi cùng hạt giống. Tắt khi cần: `cach_hoi.BAT = False`.
- CHƯƠNG 6 (138 hàm) và CHƯƠNG 7 (124 hàm): mỗi câu hỏi và mỗi phát biểu Đúng/Sai có từ 3 cách nói; bài thực tế đổi được tên, bối cảnh.
- CHƯƠNG 7, 80 hàm mới: vectơ pháp tuyến, chỉ phương, đường cao, trung tuyến, diện tích với hai trục (Bài 19); giao điểm, hai đường song song, côsin, đồng quy (Bài 20); đường tròn theo đường kính, điều kiện là đường tròn, vòng đu quay, vùng phủ sóng (Bài 21); elip, hypebol, parabol, chảo ăng-ten, tháp làm mát, đường hầm, tàu gần đảo - VDC (Bài 22); ba câu tự luận hai đơn vị.
- ĐÚNG/SAI CHƯƠNG 7: viết lại TF_A, TF_B (trước đây mỗi ý chỉ có 1 phát biểu đúng, 1 phát biểu sai), thêm TF_C, TF_D, TF_E, TF_F; mỗi ý có ít nhất 3 đúng và 3 sai, xếp NB - TH - VD - VDC.
- LỖI CŨ ĐÃ SỬA Ở CHƯƠNG 7: NB106_MC_B_01, TH107_MC_A_01, TH107_MC_B_01, TH108_MC_A_01 có lúc HAI phương án cùng đúng; VD114_MC_A_01 có lúc trùng phương án khi tâm là O; TH110_MC_A_01 làm tròn khoảng cách mà viết dấu bằng; "-3^2" thiếu ngoặc, "1x", "+ 0"; bài vệ tinh số liệu vô lí đổi thành máy bay mô hình.
- LỖI TRÌNH BÀY ĐÃ SỬA Ở CHƯƠNG 6: "1x" trong dấu căn (TH104_MC_A, TH104_SA_A); "(x--2)", "(x-0)", "m^2-0" trong lời giải TF_C, TF_F.
- Mapping chương 7: thêm 43 dòng (sau khi gộp ID, xem mục dưới), MC và SA cùng chữ là cùng dạng; tệp tồn đọng ID giảm. Không sửa `math_type.py`, Curriculum chương 7, ID cũ.
- Bản Anh chương 6, chương 7 đủ hàm, `kiem_tuong_duong.py` lệch 0.
- CHƯA LÀM: mã lỗi chương 7; đối chiếu với thư mục NganHangDe_CoDinh (chưa có quyền mở).
- Test: `test_cach_hoi.py`, `test_l10_c7_29_12.py`, `test_l10_c7_tf_29_12.py` (đọc đề rồi tự tính lại, xét cả bốn phương án). Chạy nhiều lần hơn: `CHV_LAN=500 CH_LAN=60 pytest ...`.

### Cô Lan DUYỆT chương 6, chương 7 (29/12/2026) - gộp ID các dạng na ná nhau ở chương 7

- QUY TẮC (cô Lan): các dạng giống nhau, na ná nhau, cùng kiểm tra một đơn vị kiến thức phải để CHUNG MỘT ID; khác nhau thì là biến thể _01, _02, _03 và lấy ngẫu nhiên trong đó.
- Gộp (MC và SA như nhau; số hàm vẫn là 124): NB106_D -> C_02 (vectơ pháp tuyến, chỉ phương), NB106_E -> D; TH110_B -> A_03 (khoảng cách); TH111_B -> A_03 (góc, côsin); TH112_B, C -> A_02, A_03 (lập phương trình đường tròn); NB119_C -> B_02 (tiêu điểm của ba đường conic).
- VD123_MC_A thêm boi_canh "chao_ang_ten" để không ra cùng đề với VD123_B.

## 29/12/2026 (đêm) - Câu Đúng/Sai chương 6, 7 nhiều phát biểu hơn; đổi câu dẫn ngẫu nhiên cho chương 1 đến 5 lớp 10

Cô Lan: "có thể làm nhiều hơn 3 ý đúng sai càng tốt... random câu dẫn khác ngay trong ID, không phát sinh thêm dạng mới"; "rà soát lại cả những chương trước". CLAUDE LÀM trên máy Mac, chờ cô xem. KHÔNG thêm, không đổi ID nào.

- ĐÚNG/SAI L10_C6_TF_A..F, L10_C7_TF_A..F: thêm phát biểu cho từng ý (trước 3 đến 5 kiểu mỗi loại, nay phần lớn từ 5 đến 9 kiểu đúng và 5 đến 9 kiểu sai; ít nhất là 4), vẫn theo thang NB - TH - VD - VDC. Mỗi câu dẫn có 6 đến 8 cách nói và có thể kèm một trong bốn lời yêu cầu ("Mỗi phát biểu sau đây đúng hay sai?"...). C7_TF_F đổi được bối cảnh trạm phát sóng, trạm ra-đa, trạm phát thanh. Có đủ bản Anh.
- MỚI `data/python_bank/cach_hoi_chung.py`: đổi câu dẫn dùng chung cho L10_C1 đến L10_C5 (Việt và Anh), gọi `ap_dung_chung(...)` ở cuối tệp chương. Chỉ đổi lời hỏi thường gặp ("Cho...", "Tính...", "Khẳng định nào sau đây..."); không đụng công thức, số liệu, hình, phương án, lời giải và phần dẫn lịch sử. Tắt khi cần: `cach_hoi_chung.BAT = False`.
- Số hàm chỉ có MỘT kiểu câu dẫn (chạy 20 đến 25 lần): C1 100 -> 6, C2 107 -> 9, C3 348 -> 33, C4 100 -> 14, C5 39 -> 15. Các hàm còn lại phần lớn là bài thực tế, lịch sử có lời dẫn riêng.
- `tests/conftest.py` (mới): tắt lớp đổi câu dẫn khi chạy các test tính toán cũ. Test mới: `test_cach_hoi_chung.py`; `test_l10_c6_tf_29_12.py`, `test_l10_c7_tf_29_12.py` thêm phần xét đúng, sai của mọi phát biểu mới.


## 29/12/2026 (khuya) - Toàn bộ ngân hàng có nhiều biến thể câu dẫn, chọn ngẫu nhiên ngay trong ID

Cô Lan: "được. tôi duyệt. chuyển toàn bộ ngân hàng đề đang có về dạng nhiều biến thể câu dẫn như vậy". CLAUDE LÀM trên máy Mac, chờ cô xem. KHÔNG thêm, không đổi ID nào.

- MỚI `data/python_bank/mau_cau.py`: bảng mẫu câu dẫn viết tay (Việt và Anh), mỗi dòng "câu gốc || cách khác || cách khác"; muốn thêm cách nói chỉ cần thêm vào dòng đó, giữ đủ các ô @1, ~1. `cach_hoi_chung.py` xét bảng này trước rồi tới các luật chung.
- Gắn `ap_dung_chung(...)` cho L10_C8, L10_C9, L11_C1 đến L11_C9, L12_C2, L12_C6 và bản Anh L10_C8, L10_C9. L10_C6, L10_C7 vẫn dùng `cach_hoi.py` riêng.
- Câu Đúng/Sai chưa có lời yêu cầu thì có thể kèm một lời ngẫu nhiên ("Mỗi phát biểu sau đây đúng hay sai?"...). Cách hỏi "... nào sau đây" chỉ dùng khi câu có phương án A, B, C, D.
- Chạy 20 lần mỗi hàm: bản Việt không còn hàm nào chỉ có một kiểu câu dẫn; bản Anh còn 2 đến 4 hàm.
- `scripts/kiem_tuong_duong.py` so Việt - Anh trên lời văn gốc. `test_cach_hoi_chung.py`: kiểm mọi chương đều có lớp này, mọi mẫu giữ đủ công thức, mọi hàm giữ nguyên số liệu, phương án, đáp án, lời giải.

## 29/12/2026 (khuya) - L10_C8_B24_NB131, NB132, NB133: hỏi công thức, không hỏi "bài toán nào là..."

Cô Lan: "không hỏi bài toán gì... đưa công thức, số cụ thể nhưng không tính ra, nó sẽ được coi là bài nhận biết". CLAUDE LÀM trên máy Mac, chờ cô xem. ID giữ nguyên.

- Bỏ câu "Trong các bài toán đếm sau, bài toán nào là bài toán hoán vị (chỉnh hợp, tổ hợp)?". Mỗi ID nay random ba kiểu: công thức với n, k; khái niệm với số cụ thể; tình huống đếm với số cụ thể (5 tình huống mỗi ID). Phương án để nguyên 5!, A_5^3, C_5^3 hoặc phân số giai thừa, không tính ra.
- Bốn phương án luôn khác giá trị nhau (đã loại trường hợp trùng như A_5^4 = 5!). Có đủ bản Anh; đổi mô tả `Dang` trong mapping và danh mục ID. Test mới: `tests/test_l10_c8_nhan_biet_29_12.py`.
- Tiếp theo cùng đêm: L10_C8_B23_TH125, TH126 đổi cùng cách: tình huống có số cụ thể (hai hoặc ba nhóm, 7 tình huống mỗi ID), phương án là biểu thức chưa tính như 5 + 7, 5·7, (5 + 7)·3. Có bản Anh, có test tính lại.
- Cô Lan (21:00): Claude được tự nghĩ thêm đề hay để ngân hàng phong phú, không bắt buộc lấy từ ngân hàng cố định, miễn đúng quy định của ngân hàng đề. Quy tắc lớp đổi câu dẫn đã ghi vào `10_PYTHON_GENERATOR.md`.

## 29/12/2026 (đêm, tác vụ hẹn giờ) - L10_C8, L10_C9 nhiều tình huống hơn trong từng ID; rà soát sai sót toán học toàn bộ lớp 10

Cô Lan: "làm tốt toàn bộ đề lớp 10... không được sai sót toán học, phải nằm trong chương trình học". CLAUDE LÀM trên máy Mac, chờ cô xem. KHÔNG thêm, đổi, xoá ID nào; không sửa `math_type.py`; chưa commit.

**1. Thêm tình huống (random ngay trong ID; MC và SA cùng chữ cái là cùng kiểu bài)**
- L10_C8: TH127, TH128 (MC_A, SA_A, MC_B, SA_B), TH129_MC_A (sơ đồ cây có hình), VD130 (MC_A, SA_A 13 kiểu chung; MC_B, SA_B, TL_A), VD138 (MC_A 11 kiểu, SA_A 15 kiểu, MC_B, SA_B, TL_A, TL_B), VD141 (MC_A, SA_A 5 kiểu chung; TL_A). TF_A có 4 bối cảnh; TF_A, TF_B mỗi ý ít nhất 4 phát biểu đúng, 4 phát biểu sai.
- L10_C9: NB142 đến NB149, NB153; TH150, TH151, TH152, TH154 (MC, SA); VD155 (MC_A, MC_B, SA_A, TL_A). TF_A đến TF_E mỗi ý ít nhất 4 đúng, 4 sai.
- Khung chung: `_cau8` (chương 8), `_xs9` (chương 9). Mapping (cột Dang) và danh mục ID lớp 10 đã đổi mô tả theo. Có đủ bản Anh.

**2. Lỗi có sẵn đã sửa**
- Sai toán, ảnh hưởng đáp án: `L10_C3` hàm `_tri` đưa dấu trừ ra trước một tổng mà thiếu ngoặc (-1 - √3 in thành -1 + √3), dùng ở nhiều hàm; NB029_MC_A_03 có thể có hai phương án cùng đúng; `L10_C1` NB005_MC_A_01 có phương án nhiễu tương đương với đáp án ("là số chẵn" và "không phải là số lẻ").
- Sai trong lời giải: C1 VD014_TL_A_01 (phản ví dụ n = 15 "không chia hết cho 15"); C3 TH032_MC_A_02 (AB² tính ngược từ số đã làm tròn); C9 TH154_SA (nhầm A_6^2), C_60^2 in sai.
- In hỏng: C3 TH032 SA_N_02, MC_N_02 in chữ None; C1 NB005_MC_B_01 in "{dapso}"; C1 TH019_TL_A_01 in "\n" và câu "vẽ bằng TikZ"; C1 TH003_MC_C_01 còn chữ m, k; C4 TH046_MC_B_01 phân số nhiều chữ số; C4 NB049_MC_A_03 "+ -j"; C8 "1 + 1x".
- Làm tròn: không còn dấu "=" với số đã làm tròn (C1, C3 TH035, VD036, TF); C3 TH032_MC_A_02, VD036_MC_B_01 (cả phương án viết đủ hai chữ số thập phân) và các SA của C9 nói rõ làm tròn đến hàng nào; C5 TH071_MC_A_01 giữ đủ ba chữ số thập phân; C3 NB029_MC_B_01, C_01 rút gọn căn (√16 thành 4, √40 thành 2√10).
- Kí hiệu: C3 bỏ arccos trong lời giải (học sinh lớp 10 bấm máy tìm góc). C1 thay câu "Hai góc đối đỉnh bằng nhau khi và chỉ khi chúng là hai góc đối đỉnh" (vô nghĩa). C4 VD054_TL_A_01 đáp số ý a ghi đủ hai vectơ.
- Tự luận C8 (VD130, VD138, VD141), C9 (VD155): nay hàm viết sẵn đúng hai ý. Trước đó bước rút còn hai ý ghép lời giải của ý đã bỏ vào ý sau, làm lời giải có đoạn thừa hoặc nhắc biến cố E chưa cho trong đề.
- Treo máy: C8 TH135, TH139_MC_A, TH139_MC_B, TH140_MC_A lặp mãi khi hết số để đổi.

**3. Đã kiểm tra thế nào**
- Test mới: `test_l10_c8_tinh_huong_29_12.py`, `test_l10_c9_tinh_huong_29_12.py` (đọc đề, tự liệt kê để tính lại), `test_l10_ra_soat_29_12.py` (mỗi lỗi ở mục 2 của C1, C3, C4, C5 một phép tính lại; quét chuỗi hỏng mọi hàm C1 đến C9). Mặc định 250 đề mỗi hàm; đã chạy `CHV_LAN=1000`.
- Quét máy mọi hàm C1 đến C9: trùng phương án, "None", "1x", "+ -", đáp số trả lời ngắn quá 4 kí tự, mọi đẳng thức số trong lời giải.
- Đọc bằng mắt mỗi hàm chưa có test riêng ở C1, C2, C4, C5 một đề; C3 đọc các hàm trắc nghiệm, tự luận, Đúng/Sai đại diện (biến thể _02, _03 và câu trả lời ngắn cùng kiểu chỉ quét máy).
- Chạy toàn bộ test trước và sau: không có lỗi mới; các lỗi còn lại đều có sẵn từ trước phiên này.

**4. Còn lại**
- Bản Anh L10_C4 chưa dịch đủ từ trước (chỉ sửa song song những chỗ đã đổi).
- C3 TH034, VD032, TF_T: lời giải thay số trung gian đã làm tròn nên bấm lại có thể lệch ở chữ số cuối; đáp số vẫn tính từ giá trị chính xác.
- Một số hàm C3 đến C7 không sinh đủ khi xin 10 mã trong một lần gọi (web luôn gọi từng câu nên không ảnh hưởng).
- Các hàm tự luận ba ý của chương 1 đến 7 (khoảng 30 hàm) vẫn rút còn hai ý theo cách cũ: đáp số đúng, nhưng lời giải ý sau có thể kèm bước của ý đã bỏ.
- L11_C1 trở đi chưa làm thêm tình huống.

## 29/12/2026 (đêm) - Mã lỗi cho L10_C8 và L10_C9

Cô Lan: "khi đề ổn rồi thì làm mã lỗi cho tôi luôn". CLAUDE LÀM trên máy Mac, chờ cô duyệt bảng mã. ID, đề, đáp án, lời giải không đổi; chưa commit.

- MỚI `data/ma_loi/L10_C8.json` (17 đơn vị, 143 mã), `data/ma_loi/L10_C9.json` (14 đơn vị, 87 mã): mỗi mã có loại, tên, mô tả, cách sửa. Mã đếm riêng từng đơn vị; dùng thêm .80 (nhầm dấu) và .98 (đọc đề chưa kĩ) có sẵn.
- `L10_C8.py`, `L10_C9.py`: phương án nhiễu viết dạng (giá trị, mã); `_ma8`, `_ma9` gom mã theo giá trị. Một giá trị ứng với hai lỗi khác nhau thì KHÔNG gắn mã; nhiễu chỉ lệch 1, 2 đơn vị cũng không gắn: hệ thống ghi .00. Trả lời ngắn ưu tiên giữ các giá trị có mã.
- Câu Đúng/Sai: ý nào cũng mang đơn vị kiến thức và mức (NB, TH, VD, VDC); ý sai có mã lỗi riêng.
- Trả lời ngắn NB143_SA_A, TH150_SA_A: thay nhiễu lệch đơn vị bằng giá trị của lỗi thật (cộng thay vì nhân, quên thứ tự...). TH135_MC_A thêm nhiễu n^2.
- Bản Anh mang cùng mã. Tên lỗi tiếng Anh chưa dịch (trang tiếng Anh hiện tên tiếng Việt, như chương 6).
- Test mới `test_ma_loi_l10_c8_c9.py`: mã nào dùng cũng có trong bảng, bảng không có mã thừa, mã không in ra đề, đáp án đúng không mang mã, tính lại giá trị của nhiều mã từ số liệu trong đề. Các test nội dung toán của chương 8, 9 bỏ qua macro ẩn.
- Còn lại: mã lỗi chương 1, 2, 3, 5, 7; gắn mã vào tệp lý thuyết chương 8, 9; mã trong hàm chương 4 (đã vô hiệu từ 12/12/2026).

## 30/12/2026 - Bật mã lỗi trong câu hỏi: L10_C4, C5, C6, C7; thêm sáu lỗi chung

Cô Lan: "bật mã lỗi, gắn vào ID python. và chú ý cả các lỗi chung ví dụ sai khi để mẫu là số 0 chẳng hạn". CLAUDE LÀM trên máy Mac, chờ cô duyệt bảng mã. ID, đề, đáp án, lời giải không đổi (so từng câu bản cũ và mới, bỏ macro ẩn thì trùng hoàn toàn, cả bản Anh); chưa commit.

- ĐÍNH CHÍNH mục 29/12/2026 (đêm): mã trong L10_C4 KHÔNG tắt hẳn; phần lớn câu trắc nghiệm vẫn có mã, còn thiếu ở câu trả lời ngắn và một số hàm. Chỗ tắt hẳn là L11_C4 (chưa làm trong đợt này).
- SỬA LỖI THẬT ở L10_C4: câu Đúng/Sai TF_A, TF_B, TF_C dùng số mã theo bảng CŨ mà không đổi sang bảng mới, nên báo sai tên lỗi cho học sinh (ví dụ .06 cũ là "sai điều kiện cùng phương", bảng mới là lỗi khác). Nay đổi qua `_ma_tf`. Bản Anh của L10_C4 cũng dùng số cũ: đã thêm lớp đổi mã như bản Việt.
- MỚI `data/python_bank/gan_ma.py`: trong hàm chỉ cần bọc giá trị sai `_ml(NN, giá trị)`; khi dựng câu, phương án nào trùng giá trị đó thì tự mang mã. Không đổi cách sinh số liệu. Trùng hai lỗi khác nhau thì để trống (.00). Tắt: `gan_ma.BAT = False`.
- MỚI `data/ma_loi/don_vi_y.json`: đơn vị kiến thức của từng ý trong 17 hàm Đúng/Sai chương 5, 6, 7 (trước đây chưa có).
- Lỗi chung (`CHUNG_TOAN.json`, thêm .91 đến .96): .91 để mẫu bằng 0; .92 để biểu thức dưới căn âm; .93 không đối chiếu kết quả với điều kiện; .94 quên đổi chiều bất phương trình khi nhân, chia số âm; .95 đơn vị đo; .96 làm tròn. Có tên tiếng Anh. Đã gắn .91, .92, .94 vào tập xác định chương 6 (NB087, TF_C); .93, .95, .96 mới có trong bảng, chưa hàm nào dùng.
- Bảng mã: C5 mới (24 đơn vị, 108 mã), C7 mới (19 đơn vị, 139 mã), C6 thêm 4 đơn vị còn thiếu (20 đơn vị, 110 mã), C4 thêm mã (25 đơn vị, 111 mã).
- `cach_hoi.py`: phát biểu Đúng/Sai của C6, C7 đôi khi bị đổi nhầm thành câu lệnh ("Viết phương trình đường tròn (H). phương trình chính tắc của một parabol"); nay phát biểu chỉ dùng các cách viết trần thuật.
- KHÔNG gắn mã: câu trả lời ngắn dạng ĐẾM số khẳng định đúng (chủ yếu C4), nhiễu chỉ lệch 1, 2 đơn vị; bản Anh C4, C5 vẫn thiếu một số hàm như trước.
- Test: `tests/test_ma_loi_l10_gan_ma.py` (mã có trong bảng, đáp án đúng không mang mã, không in ra đề, bật hay tắt thì đề như nhau, tính lại giá trị của mã mẫu bằng 0, căn âm, khoảng cách quên chia, thống kê). Bốn test đọc nguyên văn đề tắt mã khi chạy. Toàn bộ test: không có lỗi mới so với trước phiên.

## 30/12/2026 (tiếp) - Mã lỗi chương 2 lớp 10

- L10_C2: gắn mã cho 97/110 hàm (MC, SA, Đúng/Sai) theo cùng cách `_ml(NN, giá trị)`; bảng mới `data/ma_loi/L10_C2.json` (7 đơn vị, 54 mã). Đề, đáp án, lời giải không đổi (so từng câu cũ, mới, cả bản Anh).
- 13 hàm chưa có mã vì nhiễu chỉ là số lệch ngẫu nhiên: VD028_MC_A_01, SA_A_02, SA_B/D/F/H_02 và _03, SA_J_02, SA_K_01, SA_K_02.
- Lỗi chung dùng thêm: .94 (đổi dấu hai vế mà quên đổi chiều bất phương trình) ở TF_A_03 ý c.
- Test: thêm hai phép tính lại độc lập (giá trị F tại một điểm; diện tích, chiều bất phương trình); quét 200 hạt cho mọi hàm C2, C5, C6, C7 đạt.

## 30/12/2026 (tiếp) - Bảng mã lỗi bản PDF để đọc

- MỚI `docs/bang_ma_loi/Bang_ma_loi_Lop10.pdf` (chương 2, 4-9 và lỗi chung 80-96) và `Bang_ma_loi_Lop11.pdf` (chương 4): có mục lục, mã năng lực, tên lỗi, mô tả, cách sửa.
- MỚI `scripts/bang_ma_loi_pdf.py`: dựng lại các tệp PDF từ `data/ma_loi/*.json` sau khi sửa bảng mã (`python3 scripts/bang_ma_loi_pdf.py`, cần pdflatex). Chương mới có bảng thì tự được thêm vào.
- Sửa chữ trong `L10_C2.json` (bỏ `\textbf`, đổi dấu ngoặc kép kiểu LaTeX vì web hiện nguyên văn) và tên chương ghi nhầm ở phần `_meta` của C2, C5, C7. Mã không đổi.

## 30/12/2026 (tiếp) - Trang chủ: lá cờ Việt/Anh che lời chào

- Lỗi: nút cờ tự dò chỗ trống nhưng chỉ xét phần tử cách mép phải dưới 480px; lời chào có tên dài vượt ngưỡng nên bị cờ đè lên.
- Sửa: `index.html` có sẵn ô `#chv-lang-cho` trong thanh đầu trang; `i18n_service.py` đưa nút cờ vào ô đó. Trang không có ô này giữ cách đặt cũ.
- Lời chào chỉ hiện từ màn hình rộng 1024px, tên quá dài thì rút gọn bằng dấu ba chấm.

## 30/12/2026 (tiếp) - Bảng mã lỗi trên web, mục Lớp

Cô Lan: "bảng mã lỗi này để ở trên web luôn, chỗ LỚP, vì mã lỗi đi theo học sinh và lớp".

- MỚI trang `GET /gv/lop/ma-loi` (thẻ "Bảng mã lỗi" trong mục Lớp): chọn chương, tìm theo mã hoặc tên lỗi; `?ma=<mã đầy đủ>` thì mở đúng chương và tô sáng mã đó. Chỉ giáo viên xem được.
- Dữ liệu: `GET /gv/lop/ma-loi/data?chuong=`, `GET /gv/lop/ma-loi/mot?ma=`; `app/services/bang_ma_loi_service.py` đọc thẳng `data/ma_loi/*.json`, thêm chương mới thì trang tự có.
- Mã lỗi ở ba trang Phân tích lớp, Năng lực từng chương, Phân tích học sinh bấm được: hiện hộp tên lỗi, học sinh đã làm gì, cách sửa (`app/static/js/ma_loi.js`). Tên lỗi có công thức được vẽ bằng MathJax.
- `data/i18n/en_ui.json`: thêm 11 chữ của trang mới. Test: `tests/test_bang_ma_loi_tren_web.py`.

## 30/12/2026 (tiếp) - Mục Lớp bản tiếng Anh không còn lẫn tiếng Việt

Cô Lan: "lỗi nửa tiếng Anh nửa tiếng Việt".

- Dịch 740 mã lỗi (tên, mô tả, cách sửa) và 125 tên đơn vị kiến thức vào `data/i18n/ma_loi_en.json`: đủ chương 2, 4-9 lớp 10 và chương 4 lớp 11. Cột Loại, tên chương, mã .00, .97, .98, .99 cũng có bản tiếng Anh.
- SỬA LỖI THẬT: khoá tra bản dịch trước đây bỏ tên chương nên 17 mã lớp 11 (bài 10, 11) hiện nhầm tên lỗi lớp 10. Nay tra theo cả chương (`ma_loi_en.khoa_ma_loi`). Thêm bảng mã chương mới thì thêm bản dịch với khoá đầy đủ, ví dụ `L10_C1_B1_001.01`.
- Dịch 185 chữ giao diện ở các trang mục Lớp. Menu: "Lớp" là Class (trước ghi Grade), "Cài đặt" là Settings (trước ghi Install). Nút đổi giao diện sáng, tối cũng theo ngôn ngữ trang.
- Test: `tests/test_bang_ma_loi_tren_web.py` báo lỗi khi có mã, đơn vị hoặc chữ giao diện ở mục Lớp chưa dịch.

## 30/12/2026 (tiếp) - Trang Ra đề: phần giải thích thu vào ô nhỏ cạnh con chuột

Cô Lan: "phần giải thích nhìn dài và rối, chỉ để dòng đầu tiên, giải thích hiện ra ở ô nhỏ ngay chỗ con chuột".

- `teacher/ra_de.html`: mỗi lựa chọn chỉ còn dòng đầu và nút "?"; rê chuột vào dòng thì hiện giải thích, chia thành gạch đầu dòng ngắn. Điện thoại chạm nút "?". Tên ô nhập và cách ra đề không đổi.
- MỚI `static/js/giai_thich.js` dùng chung: bọc `data-gt`, nút `.gt-nut`, nội dung ẩn `.gt-noi`. Chữ mới đã có bản tiếng Anh trong `en_ui.json`.

## 31/12/2026 - Thu gọn phần giải thích ở trang Đưa đề lên và Đề đã tạo

- `nap_de_excel.html`, `de_da_tao.html` (kể cả hộp Giao cho lớp): chỉ để dòng đầu, giải thích hiện cạnh con chuột (`static/js/giai_thich.js`), giống trang Ra đề. "Cách đánh dấu đáp án đúng" gập lại, bấm để mở. Tên ô nhập và cách lưu không đổi.
- Dịch thêm chữ giao diện của hai trang này và trang Bài giao.

## 31/12/2026 (tiếp) - Trang Ra đề rộng hết khung

Cô Lan: "để cho bảng rộng sẵn ra luôn, nhìn đỡ trống bên phải".

- `teacher/ra_de.html`: biểu mẫu luôn rộng hết khung, tích hay không tích ma trận theo bài. Lớp, Số mã đề, Loại bài, Chương xếp hai cột.
- Bảng ma trận theo bài thu ô lại để thấy đủ cột Tổng và Tỉ lệ % điểm trên màn hình của cô, không phải kéo ngang; bỏ nút tăng giảm trong ô, gõ số trực tiếp.
- Sửa lời giải thích cách tính % điểm khi đề thiếu dạng cho khớp cách trang đang tính (chia đều 10 điểm, câu Đúng/Sai tính bằng 4 câu).

## 31/12/2026 (tiếp) - Lớp 10 chương 6: bổ sung dạng còn thiếu theo SGK, SBT

Cô Lan: "kiểm tra trong sách giáo khoa và sách bài tập để bổ sung thêm các dạng chưa có"; duyệt bảng dạng dòng 1-23, bỏ 24-27: "xuất đề kèm mã lỗi luôn đi".

- `L10_C6.py`: thêm 59 hàm (138 lên 197, chưa tính Đúng/Sai). Chỉ lấy ý tưởng dạng của sách; lời, số liệu, bối cảnh tự viết. Không đổi, không xoá ID cũ.
- Biến thể thêm vào ID cũ: NB087_A_03 (mẫu bậc hai, căn ở mẫu, tổng hai căn), TH088_A_04 (biểu đồ cột), VD092_A_03, B_05 (thuê theo ngày), VD092_B_06 (tiền điện, tiền nước), TH097_MC_A_04 (dấu của b, của biệt thức), VD098_B_03 (rào kín bốn phía), VD098_C_02 (giá bán, doanh thu), TH100_B_02 (m ở cả b và c), TH101_MC_A_04 và TH105_MC_A_04 (nghiệm chứa căn).
- ID mới (MC và SA cùng chữ, do Claude đặt, cô kiểm tra lại): NB087_C, NB087_D, TH088_B, TH090_B, VD092_C (VDC), TH094_B, TH097_C, VD098_D, VD098_E (VDC), TH100_C, TH101_B, VD103_D (VDC), VD103_E, TH105_C.
- Luyện tập thêm (`ngoai_yccd`): TH097_C (xác định parabol), TH100_C (tham số m), TH105_C (bài toán dẫn đến phương trình chứa căn). TH105_C ở mức VD nhưng Bài 18 chỉ có đơn vị mức TH: chọn "Chỉ theo YCCĐ" thì không ra; cho thêm câu ngoài YCCĐ thì có thể vào suất TH, kèm cảnh báo.
- Mã lỗi: thêm 32 mã vào `data/ma_loi/L10_C6.json` (đơn vị 087, 088, 090, 092, 097, 098, 100, 103, 105), có bản Anh. Bản Anh của chương đủ 2118/2118 đoạn. `CACH_HOI` thêm 15 luật để mỗi hàm mới có ít nhất 3 cách hỏi.
- Kiểm tra: MỚI `tests/test_l10_c6_sgk_sbt_31_12.py` tính lại đáp án độc lập từ đề đã in, 200 hạt mỗi hàm (SA_C của TH097: 60 hạt). So với trước khi sửa: không có test hỏng mới.
- PDF mẫu: `docs/phieu_duyet/De_L10_C6_bo_sung_SGK_SBT_kem_ma_loi.pdf`; dựng lại `docs/bang_ma_loi/Bang_ma_loi_Lop10.pdf`.

## 31/12/2026 (tiếp) - Gộp bớt mã lỗi lớp 10

Cô Lan: "lỗi chung quá chi tiết", "gộp bớt mã lại, quá nhiều mã".

- Mã riêng lớp 10: 784 còn 270. Lỗi chung 80-96: 17 còn 6 mã dùng cho mọi chương (80, 84, 85, 86, 91, 95), thêm 81 chỉ ở chương Vectơ, 89 chỉ ở chương Hệ thức lượng và Vectơ.
- Không xoá, không đổi số mã nào. Mã bị gộp có `"gop_vao": "NN"` trong `data/ma_loi/*.json`; mã chung có `"chi_chuong"` thì chỉ dùng ở chương đó. `phan_tich_service.ma_sau_gop` quy đổi lúc đọc, nên bài học sinh đã làm và hàm Python giữ nguyên mã cũ vẫn ra mã mới. Muốn tách lại mã nào thì xoá `gop_vao` của mã đó.
- Bảng mã lỗi trên web, phiếu Excel và PDF chỉ hiện mã sau gộp; ghi mã cũ trong Excel vẫn nhận.
- Lớp 11 chương 4 chưa gộp mã riêng. Test: `tests/test_gop_ma_loi_31_12.py`.

## 31/12/2026 (tiếp) - Trang tiếng Anh còn sót chữ Việt ở menu chat, Cài đặt tài khoản

Cô Lan báo: thanh bên trang chat bản tiếng Anh còn "Khu vực giáo viên".

- Nguyên nhân: chữ mới thêm ngày 16/12 chưa có trong `data/i18n/en_ui.json`; "Cài đặt tài khoản" bị dịch từng phần thành "Install tài khoản".
- Thêm 36 mục vào `en_ui.json`: menu chat (Teacher area, Account settings), trang `/cai-dat` cùng các thông báo của trang, khối đồng ý chia sẻ, trang chọn vai trò, nút hiện/ẩn mật khẩu. Không sửa template, không sửa code.

### Dịch hết chữ giao diện còn thiếu

Cô Lan: "dịch hết".

- Thêm 243 mục vào `en_ui.json` cho mọi trang trong `app/templates` (Hướng dẫn, Học sinh của lớp, Đánh giá theo bảng, Phân tích, Thống kê, Bài giao, Học lực, Ôn lý thuyết, lời chào chat...). `python3 scripts/i18n_trich_chuoi.py --chua-dich` không còn đoạn nào.
- Cố ý giữ tiếng Việt (bản dịch bằng chính nó): "PHẦN I", "PHẦN II", "Câu 1.", "ĐÁP ÁN" và đề mẫu ở trang Nạp đề, vì web đọc file Word theo đúng các chữ này; biểu thức dò câu trả lời trong `chat.html`.
- Nút "Giao" đổi riêng trong `teacher/de_da_tao.html` và `huong_dan.html`, không đưa vào từ điển vì sẽ dịch nhầm "Giao điểm" trong đề toán.
- Tên lớn ở trang chủ bản tiếng Anh: "AI Exam Bank" (trước là "Question Bank Đề AI"), sửa trong `index.html`. "Practise" đổi thành "Practice" theo tiếng Anh Mỹ.

## 31/12/2026 (tiếp) - Viết lại trang Hướng dẫn cho khớp web hiện tại; bảng quy tắc đã chốt

Cô Lan: "sửa hết hướng dẫn theo đúng những cái mới đã chốt, nhớ ghi vào sổ tay kỹ thuật để tránh làm sai hướng mỗi lần qua cuộc trò chuyện mới".

- `huong_dan.html` và `docs/30_HUONG_DAN_SU_DUNG.md` (nay cùng một nội dung). Sửa chỗ cũ: tiếng Anh Chương 1 đến 9 (trước ghi 1 đến 4); 30 lượt hỏi mỗi ngày (trước ghi 20); hết giờ web tự nộp thì lượt sau có đủ thời gian gốc (trước ghi còn lại + 5 phút); menu giáo viên mới, bỏ phần Thống kê; Đánh giá học lực đã dùng được; số dạng câu 1.304 / 1.395, YCCĐ 387.
- Thêm mục: 3.4 Đưa đề của thầy/cô lên web, 3.5 Phân tích lớp và học sinh, 4.4 Xem học lực và luyện tập; đồng ý chia sẻ, Cài đặt tài khoản, mật khẩu tạm, khoá bài giao, thang điểm, Vào học ngay. Gia sư AI, Gửi dạng, Chat AI đổi số thành 3.6, 3.7, 3.8; đường dẫn `#...` cũ giữ nguyên.
- Khuyến nghị tạo đề đổi thành Lớp 10 đủ 9 chương (trước chỉ khuyên Chương 1, 2, 3 và Giữa kỳ 1). Cô Lan xem lại câu này.
- Bản tiếng Anh đủ. Bổ sung ba chữ ở thanh menu giáo viên mà lần "dịch hết" bỏ sót (Ra đề mới, Đưa đề lên Word/LaTeX, Về trang chủ), do bộ trích chữ không quét được thanh menu.
- MỚI `tests/test_huong_dan_khop_code.py`: đổi số trong code mà quên sửa hướng dẫn thì báo lỗi.
- MỚI bảng QUY TẮC ĐÃ CHỐT ở đầu `docs/README.md`.
- Chưa làm: ảnh 03, 04, 05, 06 chụp ngày 22/11 còn giao diện và menu cũ, cần chụp lại.

## 01/01/2027 - Kiểm tra lại câu dẫn ngẫu nhiên: mọi hàm có từ 3 kiểu trở lên

Cô Lan: "sao đề bài vẫn chỉ có 1 câu dẫn", ví dụ L10_C5_B12_NB065_MC_A_01.

- Trong thân hàm chỉ có câu gốc; các câu dẫn khác nằm ở `mau_cau.py`, được `ap_dung_chung(...)` cuối tệp chương lấy ngẫu nhiên khi sinh đề. Muốn thêm cách nói thì thêm vào dòng của câu đó trong `mau_cau.py`.
- SỬA LỖI: đề có dấu cách ở đầu (vd L10_C4_B7_NB037_MC_D_01) trước đây không đổi được câu đầu tiên.
- Thêm câu dẫn viết tay cho các hàm chỉ có 2 kiểu: 92 hàm bản Việt, 190 hàm bản Anh. Không đổi ID, số liệu, phương án, lời giải.
- Test mới trong `test_cach_hoi_chung.py`: hàm nào dưới 3 kiểu câu dẫn thì báo lỗi.

## 01/01/2027 (tiếp) - Đề đã tạo: tự xoá đề đã mất tệp, thêm ngày giờ tạo

Cô Lan: "khi nào file dữ liệu mất thì xoá luôn hàng đề đã tạo", "cần thêm thông tin thời gian tạo đề, gồm cả giờ".

- Danh sách ở `/gv/de-da-tao` và "Đề tạo gần đây" ở `/gv` không hiện đề đã mất hết tệp; thêm cột **Ngày giờ tạo** (giờ Việt Nam).
- `history_service.don_de_mat_tep`: xoá `de_da_sinh` + `file_de` của các đề đó. Chạy nền khi giáo viên mở Đề đã tạo, và trong `scripts/cleanup_du_lieu_cu.py --xoa` cho mọi giáo viên.
- Không xoá: đề tạo chưa quá 24 giờ; đề đang giao cho lớp; đề đã có bài làm trong `exam_history` (trang phân tích cần tên đề, loại đề; chỉ ẩn khỏi danh sách nếu mất tệp); đề có tệp nằm ngoài thư mục dự án của máy đang chạy (mở web thử trên Mac không xoá nhầm đề trên VPS). Không đụng đề học sinh tự tạo.
- Đề còn ít nhất một tệp (kể cả bản tiếng Anh, đề nạp từ Excel/Word, đề chẩn đoán) vẫn hiện.
- Test: `tests/test_de_mat_tep.py`.

## 01/01/2027 (tối) - 35 em tạo đề cùng lúc: bớt chờ

Cô Lan hỏi: "một lớp 35hs vào có bị đứng như trước nữa không". Giả lập 35 em tạo đề cùng lúc trên máy thử 2 nhân:

- Đề giữa kì 2: em cuối chờ 140 giây, nay 31 giây. Đề chương 6: trên 120 giây, nay 26 giây. Không em nào lỗi. Giờ thật trên VPS có thể khác (PDF trong phép thử là giả lập 6 giây CPU).
- Nguyên nhân 1: `cach_hoi.py` (chương 6, 7) dựng lại hàng trăm biểu thức ở MỖI câu, trong lúc giữ khoá sinh câu. Nay nhớ lại (`lru_cache`).
- Nguyên nhân 2: ảnh hình vẽ (em đang chờ) tranh lượt với PDF chạy nền (chưa ai cần). `pdf_service.luot_bien_dich(nen=True)`: việc nền nhường chỗ và luôn chừa một chỗ; `exam_assembler_service.bien_dich_pdf_nen` dùng cho luồng nền.
- Không đổi đề, ID, n8n. Test: `test_tao_de_dong_thoi.py::test_viec_nen_nhuong_hinh_ve`.

## 01/01/2027 (đêm) - Lớp 10 chương 8: các dạng bổ sung theo SGK, SBT

Cô Lan duyệt bảng dạng thiếu ("Làm cho tôi"). Thêm 39 hàm vào `L10_C8.py`, 24 ID mới, không đổi ID cũ:

- Bài 23: VD130_MC_C/SA_C (hai phương án có phần chung); VD130_MC_A_02/SA_A_02 (mật khẩu, mã số, số điện thoại); VD130_MC_B_02, _03 (chia hết cho 3, 9; trong một khoảng).
- Bài 24: VD138_MC/SA C (đủ ba loại, ít nhất hai, nhiều nhất hai), D (nhiều công đoạn), E (xếp theo nhóm), F (chỗ có điều kiện), G (chọn xong chỉ một cách xếp), H (biết kết quả tìm n); VD138_TL_A_02.
- Bài 25: TH139, TH140 _02 (hai biến x, y); VD141_MC/SA B (tổng, hiệu, căn), C (gần đúng, ước tính), A_02 (không chứa x), A_03 (số hạng thứ k); VD141_TL_A_02.
- Tự luận hai đơn vị `L10_C8_VD130_VD138_TL_A_01, _02`; Đúng/Sai `L10_C8_TF_C_01`.
- Luyện tập thêm, ngoài YCCĐ: TH134_MC/SA_C (tìm n từ đẳng thức), VD138_MC/SA_I (phần tử giống nhau).
- Dạng 8-10 (tam giác từ điểm trên ba cạnh) đã có trong VD138_SA_B_01 nên không viết thêm.
- Không thêm mã lỗi mới; mã 134.09 mở rộng tên cho mọi đẳng thức chứa A, C. Có bản tiếng Anh.
- Test: `test_l10_c8_bo_sung_sgk_sbt_01_01.py` đọc đề rồi tự đếm lại bằng liệt kê. Đề mẫu: `docs/phieu_duyet/De_L10_C8_bo_sung_SGK_SBT_kem_ma_loi.pdf`.

## 01/01/2027 (đêm) - Câu dẫn: tính theo từng tình huống, không chỉ theo hàm

Cô Lan hỏi: "Mỗi câu đã có nhiều câu dẫn khác nhau chưa". Test cũ chỉ đếm theo hàm (từ 3 kiểu trở lên), nên một tình huống trong hàm vẫn có thể chỉ có 1 cách viết.

- `cach_hoi_chung.py`: thêm luật dự phòng cho câu hỏi "Hỏi ... bao nhiêu", "Từ các chữ số ..., lập được bao nhiêu", "Số ... là", "hãy ước tính"; bản Anh thêm "Find the number of ...".
- `mau_cau.py`: thêm mẫu cho các câu hay gặp còn 1 cách viết (chương 1, 2, 4, 5, 9).
- Test mới: mỗi tình huống của các dạng bổ sung chương 8 có từ 3 cách viết trở lên. Các chương khác còn một phần tình huống 1, 2 cách viết.
- Cô Lan: "làm dần cho hết, ưu tiên chương của học kỳ 2"; "những câu nào đặc biệt, khó sinh thêm nhiều câu dẫn thì để 1, 2, 3 đều được". Học kì 2 (chương 6, 7, 8, 9) XONG cả bản Việt và bản Anh: `CACH_HOI` của `L10_C6.py` thêm 18 mẫu, `mau_cau.py`, `cach_hoi_chung.py` thêm mẫu cho chương 8, 9. Học kì 1 (chương 1 đến 5): bản Việt xong phần viết được; số còn 1 cách chủ yếu là định nghĩa, kí hiệu, đề dài có hình, tự luận. Còn lại: lớp 11, và bản Anh của chương 1 đến 5.

## 01/01/2027 (khuya) - Lớp 10 chương 9: các dạng bổ sung theo SGK, SBT

Cô Lan duyệt bảng dạng; "làm dần cho hết, ưu tiên chương của học kỳ 2". Thêm 31 hàm vào `L10_C9.py`, 21 ID mới, không đổi ID cũ:

- Bài 26: TH150_MC_A_02/SA_A_02 (phép thử ghép, biến cố có chữ "hoặc"); TH150_MC/SA_B (tập hợp mô tả biến cố đối); NB147_MC_A_02 (chọn cặp biến cố đối khi có từ ba khả năng).
- Bài 27: TH151 B (lấy từ hai, ba hộp), A_02 (đồng xu và xúc xắc, tích, tổng); TH154 B (mỗi bước một dụng cụ), A_02 (tình huống đời sống); VD155 C (chọn từ ba loại), D (ước tính số lần), E (biết xác suất tìm số phần tử), F (ba xúc xắc, quay ba lần), G (bốc thăm trúng thưởng, có cả tự luận), MC_A_02 (xếp hàng dọc).
- Tự luận hai đơn vị: `L10_C9_TH150_TH154_TL_A_01, _02`, `L10_C9_TH151_TH152_TL_A_01, _02`.
- Luyện tập thêm, ngoài YCCĐ: VD155_MC/SA_H (xếp quanh bàn tròn có ghế đánh số).
- Không thêm mã lỗi mới. Có bản tiếng Anh. Câu dẫn "Xác suất để ... bằng bao nhiêu?" đổi thành "... là bao nhiêu?" để không lặp chữ "bằng".
- Test: `test_l10_c9_bo_sung_sgk_sbt_02_01.py` đọc đề, tự dựng không gian mẫu và đếm lại. Đề mẫu: `docs/phieu_duyet/De_L10_C9_bo_sung_SGK_SBT_kem_ma_loi.pdf`.
