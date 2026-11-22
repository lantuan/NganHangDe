# API SPECIFICATION

Version: 2.0

Trạng thái

🟢 Chuẩn chính thức

---

# Mục tiêu

Toàn bộ Frontend, n8n và Python chỉ giao tiếp qua FastAPI.
Không Node nào được đọc file trực tiếp nếu đã có API.

---

# Kiến trúc

Frontend → FastAPI → Data → n8n → Python

---

# Response chuẩn (bắt buộc cho MỌI API)

{
    "success": true,
    "message": "",
    "data": {}
}

Nếu lỗi:

{
    "success": false,
    "message": "Error message",
    "data": null
}

---

# PPCT

GET /api/data/ppct/{subject}
Ví dụ: /api/data/ppct/toan10
Output: PPCT JSON (bọc trong Response chuẩn)

---

# Curriculum

GET /api/data/curriculum/{subject}/{chapter}
Ví dụ: /api/data/curriculum/toan10/L10_C1

---

# Mapping

GET /api/data/mapping/{subject}/{chapter}
Ví dụ: /api/data/mapping/toan10/L10_C1

---

## Exam Scope

GET
/api/data/exam-scope/{lop}/{ki_thi}

Query param (bắt buộc khi `ki_thi = thuong_xuyen`)
pham_vi_chuong

Ví dụ
/api/data/exam-scope/10/thuong_xuyen?pham_vi_chuong=chuong_1
/api/data/exam-scope/10/cuoi_ky_1

`ki_thi` hợp lệ
thuong_xuyen
giua_ky_1
cuoi_ky_1
giua_ky_2
cuoi_ky_2

Output

HeSo1 (thuong_xuyen)

```json
{
    "loai_he_so": "HeSo1",
    "chuong_so": 1,
    "pham_vi_bai": ["L10_C1_B1", "L10_C1_B2"]
}
```

HeSo2_HeSo3 (giữa kỳ / cuối kỳ)

```json
{
    "loai_he_so": "HeSo2_HeSo3",
    "ki_thi": "cuoi_ky_1",
    "pham_vi_chuong": [1, 2, 3, 4, 5],
    "pham_vi_bai": ["..."],
    "phan_bo_ty_le": {
        "truoc_giua_ky": {"ti_le": 0.3, "pham_vi_bai": ["..."]},
        "sau_giua_ky": {"ti_le": 0.7, "pham_vi_bai": ["..."]}
    }
}
```

Giữa kỳ không có `phan_bo_ty_le` (trả về `null`).

---

# Python Bank

GET /api/data/python_bank/{subject}/{chapter}
Output: Generator Information (không trả source code)

---

# Generate Exam

POST /api/exam/generate
Input: Blueprint
Output: Exam Object

---

# Generate PDF / LaTeX / Web Test

POST /api/exam/pdf
POST /api/exam/latex
POST /api/exam/web
Input: Exam Object

---

# Grade Exam (mới)

POST /api/exam/grade

Input:

{
  "exam_id": "",
  "answers": [
    {"question_id":"", "answer":""}
  ]
}

Output: Kết quả chấm từng câu (MC/TF/SA chấm ngay, TL do
CHV_Grader chấm) + tổng điểm.

---

# Student Analysis

POST /api/student/analysis
Input: Student ID
Output: Learning Report (weak_points, strong_points, nhận xét,
gợi ý lệnh luyện tập tiếp theo)

---

# Download

GET /api/download/{file_id}
Output: PDF, LaTeX, JSON

---

# Upload

POST /api/upload
Output: File ID

---

# Authentication

POST /api/auth/login
POST /api/auth/register
POST /api/auth/logout
GET /api/auth/me

---

# Admin

GET /api/admin/users
GET /api/admin/classes
POST /api/admin/create_class

---

# Quy tắc

- Frontend không đọc file trực tiếp.
- n8n không đọc file trực tiếp nếu có API.
- Python không trả dữ liệu cho Frontend.
- Mọi dữ liệu đều đi qua FastAPI.
- API chỉ trả JSON hoặc File, luôn bọc theo Response chuẩn.
- Không trả HTML.
- Validate whitelist tham số path (subject, chapter) trước khi
  ghép vào đường dẫn file — không cho phép path traversal.
===============================================================================

# Hiện trạng triển khai (Version 2.3 — 2026-07-28)

Các route dưới đây là API THẬT đang chạy trên VPS, thay thế phần
"Generate Exam / Generate PDF" dự kiến ở trên (chưa xây theo đúng
tên đó). Response vẫn theo cấu trúc chuẩn ở phần trên khi trả JSON;
khi trả file thì trả thẳng file nhị phân (không bọc JSON).

## Exam — chính thức (qua Curriculum, dùng cho Chat/n8n)

POST /api/exam/blueprint
POST /api/exam/blueprint-and-select
POST /api/exam/generate-pdf-auto

Input chung (generate-pdf-auto):
{
  "lop": 10,
  "tieu_de": "",
  "role": "teacher" | "student",
  "loai_he_so": "HeSo1" | "HeSo2_HeSo3",
  "ki_thi": null,
  "pham_vi_chuong": "chuong_1",
  "cau_truc_tu_hoc_sinh": null,
  "socau_ma_de": null,
  "cho_phep_thieu": false,
  "dinh_dang": "pdf",
  "kem_tieng_anh": null,
  "chi_yccd": null
}

Output: file PDF/TEX/ZIP (theo `dinh_dang`).

`chi_yccd` (thêm 21/10/2026): `true` = "📘 Đúng chương trình" (chỉ các dạng theo YCCĐ của Bộ), `false` =
"🚀 Nâng cao thêm" (có cả dạng luyện tập thêm). `null` (n8n không gửi) = tra lựa chọn đã ghi theo
`conversation_id` (`/chat` nhận trường form `chi_yccd` = "1" | "0" và ghi lại, `tuy_chon_de_service`);
không có ghi nhận thì `false` như trước. Lưu vào `blueprint.chi_yccd` của đề để `/api/exam/lam-de-khac` giữ
đúng lựa chọn.

## Exam — thủ công / debug (không qua Curriculum)

GET  /api/exam/scope
POST /api/exam/generator
POST /api/exam/resolve-rules
POST /api/exam/select-questions
POST /api/exam/generate-pdf

## Đăng nhập / Đăng ký (KHÔNG theo /api/auth/* như dự kiến)

Triển khai thực tế dùng Supabase Auth + trang HTML (Jinja2), không
phải API JSON riêng:

GET  /login              (trang đăng nhập)
POST /login               (form, redirect /chat)
GET  /register            (chọn vai trò)
GET  /register/student
POST /register/student
GET  /register/teacher    (coming soon)

## Chat

GET  /chat                (trang chat)
POST /chat                (form message → n8n webhook → kết quả)

## Chưa triển khai (vẫn là TODO thật, không phải chỉ thiếu tài liệu)

- /api/exam/grade, /api/student/analysis, /api/admin/*
- /api/auth/* dạng JSON (hiện dùng cookie/session của Supabase qua
  trang HTML thay vì API JSON riêng — cần quyết định lại nếu sau
  này tách Frontend riêng khỏi Jinja2)
- Switch_OutputFormat "web_test", "json" (chỉ có "pdf"/"tex"/"zip")
- CN_QuestionValidator (không có bước kiểm tra trùng lặp câu hỏi)


===============================================================================

# Trạng thái triển khai thực tế (cập nhật 2026-08-06)

Xem chi tiết ở docs/16_CHANGELOG.md, Version 2.4. Doc 16 (v2.3)
đã ghi nhận trước đó là các route trong doc này chưa khớp thực tế.
Danh sách endpoint ĐANG HOẠT ĐỘNG (khác với danh sách mục tiêu ở
trên):

- POST /chat — nhận {message, conversation_id} (form), yêu cầu đã
  đăng nhập (cookie), gọi n8n, trả {success, message, data}.
- GET /api/chat/history — danh sách hội thoại của user đang đăng
  nhập.
- GET /api/chat/history/{conversation_id} — toàn bộ tin nhắn của
  1 hội thoại.
- POST /api/exam/generate-pdf-auto — sinh đề tự động theo lop/role/
  loai_he_so/ki_thi/pham_vi_chuong, trả file (PDF/zip). Có
  user_id/conversation_id tuỳ chọn để lưu lịch sử.
- POST /api/exam/export-loigiai — nhận {conversation_id}, tái sử
  dụng đề đã sinh gần nhất trong hội thoại đó để xuất PDF lời giải.
- POST /login, /logout, GET/POST /register — Supabase Auth, set/xoá
  cookie sb_access_token, sb_refresh_token.

Các route generate/pdf/latex/web/grade/student/download/admin ở
trên vẫn là mục tiêu kiến trúc, chưa triển khai đúng path đó.


===============================================================================

# Cập nhật 2026-08-07 — Grade API (MC/SA)

POST /api/exam/grade nay ĐÃ hoạt động thật trên VPS cho câu MC/SA (chấm tự
động bằng so khớp với JSON đáp án lưu ở bước sinh đề), lưu kết quả vào bảng
exam_history. Câu TL trả về trạng thái can_cham_tay, chờ CHV_Grader (chưa
làm). Chi tiết xem docs/16_CHANGELOG.md, Version 2.6.


===============================================================================

# Cập nhật 2026-08-12 — Grade API bằng ẢNH (grade-photo)

POST /api/exam/grade-photo (mới) ĐÃ hoạt động thật trên VPS: nhận ảnh chụp
Phiếu trả lời trắc nghiệm (MC/TF/SA) và/hoặc ảnh bài làm Tự luận viết tay,
gọi 2 webhook n8n (DocPhieuTraLoi đọc phiếu, CHV_Grader chấm tự luận), gộp
kết quả theo đúng schema Grade Result (doc 03), lưu exam_history. Input:

```json
{
  "de_id": null,
  "conversation_id": "",
  "user_id": "",
  "anh_phieu_base64": "",
  "anh_tuluan_base64": ""
}
```

Câu TF (Đúng/Sai) trong nhánh chấm bằng ảnh vẫn trả về can_cham_tay,
nhưng KHÔNG phải vì answer_parser_service — ghi chú cũ ở Version 2.8 đã
lỗi thời, parser đọc đúng đáp án TF (kiểm chứng bằng
tests/test_answer_parser_bank.py, Version 2.36). Lý do còn lại: chưa viết
phần so khớp kết quả DocPhieuTraLoi với dap_an_dung của câu TF. Cả nhánh
chấm bằng ảnh đang tạm dừng — trang làm bài hiện thông báo "Chức năng
chấm tự luận đang được xây dựng". Đã kiểm chứng end-to-end trên
production bằng ảnh giả (không lỗi, đúng schema); chưa kiểm chứng độ
chính xác đọc bằng ảnh chụp thật.



===============================================================================

# Cập nhật 2026-08-16 — Chọn lớp + Google Classroom (Version 2.17 → 2.22)

Chi tiết đầy đủ xem docs/16_CHANGELOG.md. Route THẬT đang chạy:

## Chọn lớp (học sinh tự chọn, không cần giáo viên xác nhận)

GET  /chon-lop   — trang chọn lớp (yêu cầu đã đăng nhập)
POST /chon-lop   — lưu khoi/lop vào profiles, thử tạo link tham gia
                   Classroom (xem dưới), rồi vào /chat

## Google Classroom (giáo viên kết nối 1 lần, không phải API JSON)

GET /gv/classroom/connect       — chuyển hướng màn hình đồng ý Google
GET /gv/classroom/callback      — nhận code, đổi lấy refresh_token, lưu
GET /gv/classroom/sync          — đồng bộ toàn bộ roster (email học
                                   sinh) từ Classroom về classroom_roster
GET /gv/classroom/debug-roster  — xem dữ liệu đã đồng bộ (debug)

Cả 4 route yêu cầu đã đăng nhập web. Không có API JSON riêng cho
Classroom — toàn bộ là route redirect/HTML, gọi trực tiếp Google
Classroom REST API qua app/services/classroom_service.py (không dùng
SDK google-api-python-client).

GHI CHÚ QUAN TRỌNG: courses.students.create (thêm thẳng học sinh vào
lớp) bị Google chặn 403 PERMISSION_DENIED với tài khoản Gmail cá nhân
(chỉ quản trị viên domain Google Workspace mới thêm thẳng được) — xem
Version 2.22. Cách đang dùng: tạo link + mã lớp (enrollment code) để
học sinh tự bấm "Tham gia" trên Classroom, không gọi API ghi (write)
nào thành công thật trên Classroom ngoài đọc roster/enrollment code.


===============================================================================

# Cập nhật 2026-08-17 — Làm bài trực tiếp trên web (Version 2.23)

Chi tiết đầy đủ xem docs/16_CHANGELOG.md, Version 2.23.

## Xem đề để làm bài (ẩn đáp án)

GET /api/exam/quiz/{de_id}

Trả về danh sách câu hỏi KHÔNG có đáp án đúng (đề_bai + phương_án cho
MC, phát_biểu cho TF, không thêm gì cho SA, ghi_chú cho TL). Đọc từ
file dapan_json đã lưu lúc sinh đề — file này cùng vòng đời dọn dẹp
1 ngày với các file PDF/TEX (cron cleanup_old_files.py có sẵn), trả
410 nếu đã bị dọn.

## Trang làm bài (HTML, không phải JSON)

GET /lam-bai/{de_id}     — yêu cầu đăng nhập, gọi GET /api/exam/quiz/
                            {de_id} rồi POST /api/exam/grade khi nộp
GET /gv/thong-ke          — trang thống kê năng lực (GV)
GET /gv/thong-ke/data     — API JSON cho trang trên, lọc ?khoi=&lop=

## POST /api/exam/grade — cập nhật câu TF

Câu TF nay ĐÃ chấm tự động (trước đó luôn can_cham_tay) — chấm theo
tỉ lệ tuyến tính, xem docs/03_DATA_STRUCTURE.md mục Grade Result mở
rộng cho TF.

## POST /api/exam/grade-photo — dùng thêm cho câu tự luận trong trang
   làm bài web

Trang /lam-bai/{de_id} có thể gọi endpoint này (đã có sẵn từ Version
2.8, không đổi API) chỉ với anh_tuluan_base64 (không anh_phieu_base64)
để chấm riêng phần tự luận qua CHV_Grader, gộp kết quả với /grade ở
phía Frontend (JS thuần, không thêm API mới).


===============================================================================

# Cập nhật 2026-09-06 — Làm đề khác cùng cấu trúc (Version 2.37)

POST /api/exam/lam-de-khac

Input:

```json
{
  "de_id": "uuid của đề vừa làm",
  "user_id": "",
  "conversation_id": ""
}
```

Output:

```json
{
  "success": true,
  "message": "",
  "data": {
    "de_id": "uuid đề mới",
    "url_lam_bai": "/lam-bai/<uuid đề mới>",
    "so_cau_da_sinh": 20
  }
}
```

Đọc lại tham số của đề cũ trong bảng de_da_sinh (lop, role, loai_he_so,
ki_thi, pham_vi_chuong, blueprint) rồi gọi thẳng generate_exam_pdf_auto —
KHÔNG qua AI/n8n. Dùng cho nút "Làm đề khác cùng cấu trúc" ở cuối trang
kết quả làm bài. Lỗi: 404 nếu không tìm thấy đề cũ, 400 nếu đề cũ không
rõ lớp, 500 nếu sinh được đề nhưng không lưu được.


===============================================================================

# Cập nhật 2026-09-12 — Lời giải theo từng đề (Version 2.40)

GET /api/exam/tai-loigiai/{de_id}

Trả về PDF lời giải của ĐÚNG đề đó (không phải "đề mới nhất"). Nếu chưa
có sẵn thì biên dịch từ file .tex đã lưu rồi lưu lại cho lần sau. Dùng
cho nút "📄 Lời giải của đề này" gắn dưới từng đề trong hội thoại.

Lỗi: 404 nếu không tìm thấy đề; 410 nếu file .tex đã bị dọn (quá 1 ngày);
500 nếu biên dịch PDF lỗi.

POST /api/exam/export-loigiai giữ nguyên như cũ (theo conversation_id,
lấy đề mới nhất) — n8n và luồng chat cũ không phải sửa gì.



===============================================================================

# Cập nhật 2026-09-13 — Đăng kết quả lên Classroom (Version 2.43 → 2.44)

POST /api/chat/dang-classroom

Body:

    {
      "de_id": "...",
      "hoc_sinh_id": "...",
      "diem_so": 7.5,
      "diem_toi_da": 10
    }

`diem_toi_da` (mới ở 2.43) do trang làm bài gửi lên theo thang điểm thật
của đề — xem `diem_service.tinh_thang_diem`. Không gửi thì Classroom
hiển thị mặc định `/10`, có thể sai khi đề thiếu phần.

Response luôn có `thanh_cong` + `thong_bao`; trang làm bài đọc JSON này
và hiện vào ô `#trang-thai-classroom` (trước 2.43 lỗi bị nuốt im lặng).

Endpoint này gọi `classroom_service.dang_ket_qua_len_classroom`, bên
trong dùng `courses.courseWorkMaterials` (Classroom API) + upload PDF
(Drive API). Vì vậy tài khoản giáo viên phải cấp đủ 6 scope và project
Google Cloud phải bật CẢ Classroom API lẫn Drive API — chi tiết, bảng
scope và quy trình xin lại refresh_token xem docs/14_DEPLOYMENT.md mục
"Cập nhật 2026-09-13".


===============================================================================

# Cập nhật 2026-09-13 — Tài khoản giáo viên (Version 2.46)

## Phân quyền

Mọi đường dẫn bắt đầu bằng `/gv/` nay yêu cầu `profiles.vai_tro` thuộc
`('giao_vien', 'quan_tri')`, kiểm tra bằng `app/core/deps.py::yeu_cau_giao_vien`.

- Chưa đăng nhập → 303 về `/login`.
- Đã đăng nhập nhưng là học sinh → **403**.
- Chưa chạy SQL thêm cột `vai_tro` → **500** kèm thông báo chỉ rõ phải chạy
  SQL nào (không im lặng, và cũng không mở cửa).

## Đăng ký giáo viên

    GET  /register/teacher     — trang đăng ký
    POST /register/teacher     — fullname, email, password, confirm_password,
                                 ma_moi (bắt buộc), truong, to_chuyen_mon

`ma_moi` phải khớp biến môi trường `MA_MOI_GIAO_VIEN`. Biến để trống thì
không ai đăng ký được giáo viên. `/teacher-coming-soon` nay chuyển hướng
sang `/register/teacher`.

## Khu làm việc giáo viên (HTML, không phải JSON)

    GET  /gv             — trang chính
    GET  /gv/ra-de       — biểu mẫu ra đề (có ô SỐ MÃ ĐỀ, 1–8)
    POST /gv/ra-de       — lop, ki_thi, pham_vi_chuong, socau_ma_de,
                           tieu_de, cho_phep_thieu → sinh đề rồi 303 về
                           /gv/de-da-tao
    GET  /gv/de-da-tao   — danh sách đề đã tạo của chính giáo viên đó
    GET  /gv/lop         — danh sách lớp, mã Classroom, giáo viên phụ trách

`POST /gv/ra-de` gọi thẳng `generate_exam_pdf_auto` với `role="teacher"`
(xuất cả đề và lời giải) — KHÔNG qua n8n, KHÔNG gọi AI.

## Tải mã nguồn LaTeX

    GET /api/exam/tai-tex/{de_id}

CHỈ giáo viên. Trả về mã nguồn `.tex` đã lưu lúc sinh đề nên luôn khớp với
bản PDF đã phát — không sinh lại đề.

Trả về **một** tệp `.tex` duy nhất. Đề sinh cho giáo viên là **bản có lời
giải**; muốn bản đề thì đổi `[loigiai]` thành `[dethi]` ở dòng
`\usepackage{ex_test}`. Hai bản chỉ khác nhau đúng tham số đó nên không
lưu và không tải về cả hai.

Lỗi: 403 nếu không phải giáo viên; 404 nếu không tìm thấy đề; 410 nếu file
`.tex` đã bị cron dọn (sau 1 ngày).

## Gia sư AI — Mức A (thêm 16/09/2026)

Chi tiết nguyên lý và 3 lớp khoá: `docs/23_GIA_SU_AI.md`.

| Phương thức | Đường dẫn | Ai dùng | Ghi chú |
|---|---|---|---|
| POST | `/api/giasu/hoi` | học sinh đã đăng nhập | hỏi về **đúng 1 câu** trong đề vừa làm |
| GET | `/api/giasu/luot` | học sinh đã đăng nhập | còn bao nhiêu lượt hôm nay |
| GET | `/api/giasu/de-gan-nhat?conversation_id=` | học sinh đã đăng nhập | đề gần nhất trong hội thoại, chia PHẦN I–IV, mỗi câu kèm `hoi_duoc` |
| GET | `/gv/gia-su` | giáo viên | HTML — nhật kí hỏi đáp |
| POST | `/gv/gia-su/luot` | giáo viên | đặt hạn mức lượt trong ngày cho 1 em |

**`user_id` lấy từ cookie phiên đăng nhập, KHÔNG lấy từ body.** Gửi thêm `user_id`
trong body thì bị bỏ qua (`tests/test_gia_su.py::test_user_id_lay_tu_phien_...`).

### POST /api/giasu/hoi

Thân yêu cầu:

```json
{
  "de_id": "uuid của đề",
  "so_thu_tu": 3,
  "cau_hoi": "em chưa hiểu tại sao lại ra bước này",
  "lich_su": [{"vai": "hs", "noi": "..."}, {"vai": "ai", "noi": "..."}]
}
```

Trả về khi thành công:

```json
{
  "success": true,
  "message": "",
  "data": {
    "tra_loi": "<nguyên văn câu trả lời của mô hình>",
    "che_do": "ai",
    "dap_an_python": "B. $4$",
    "loi_giai_python": "Cộng trực tiếp: $2+2=4$.",
    "luot": {"da_dung": 1, "gioi_han": 20, "con_lai": 19},
    "trang_thai": "ok"
  }
}
```

`dap_an_python` và `loi_giai_python` **luôn có mặt** — đây là lớp khoá số 2, giao diện
bắt buộc vẽ chúng cạnh `tra_loi`.

`che_do`: `ai` (gọi mô hình bình thường) · `khong_ai` (chưa đặt `N8N_WEBHOOK_GIA_SU`,
chỉ trả lời giải chuẩn) · `du_phong` (đi kèm lỗi, xem dưới).

`trang_thai`: `ok` · `ngoai_pham_vi` (mô hình từ chối vì bị hỏi ra ngoài câu này).

### Lỗi đọc được — trả 200, không trả 4xx/5xx

Hết lượt, đề quá cũ, mô hình hỏng… đều trả **HTTP 200** với `success: false`, thông báo
tiếng Việt viết sẵn cho học sinh đọc, và **kèm lời giải chuẩn** nếu còn lấy được:

```json
{
  "success": false,
  "message": "Hôm nay em đã dùng hết 20 lượt hỏi rồi...",
  "data": {"tra_loi": null, "che_do": "du_phong",
           "dap_an_python": "...", "loi_giai_python": "..."}
}
```

Làm vậy để giao diện in thẳng câu đó vào khung hội thoại thay vì báo "lỗi kết nối" —
và để học sinh hết lượt **vẫn còn lời giải của cô mà đọc**.

Chỉ có **401** là mã lỗi thật: chưa đăng nhập.


===============================================================================

# Cập nhật 2026-11-22 — Trang Hướng dẫn sử dụng

GET /huong-dan   — trang hướng dẫn sử dụng, CÔNG KHAI (không cần đăng nhập); đã đăng nhập thì nút góc phải là "Vào Chat"
