# DEPLOYMENT

Version: 2.0

Trạng thái

🟢 Chuẩn chính thức

---

# Mục tiêu

Triển khai toàn bộ hệ thống Ngân Hàng Đề AI lên VPS.

---

# Kiến trúc triển khai

Internet → Nginx → FastAPI → n8n → Python Generator → LaTeX Engine
→ Supabase

---

# Thành phần

## VPS

Chạy FastAPI, n8n, Python, LaTeX.

## FastAPI

Cung cấp API. Giao tiếp Frontend. Giao tiếp n8n.

## n8n

Chạy toàn bộ Workflow:
WF000_Gateway, WF001_GenerateExam, WF002_GenerateExamByAbility,
WF003_StudentAnalysis, WF004_DownloadFile, WF005_Help,
WF006_Reject, WF007_GradeExam.

## Python Generator

Sinh Question Object.

## LaTeX Engine

Sinh .tex, .pdf.

## Supabase

Lưu User, Class, Learning History, Exam History, Metadata.

---

# Thư mục dự án

/root/NganHangDe

---

# Dữ liệu / Kết quả sinh / Log

data/ , output/ , logs/

---

# Khởi động hệ thống

Nginx → FastAPI → n8n → Python

---

# Luồng hoạt động

User → Frontend → FastAPI → WF000_Gateway → Workflow → Python
→ LaTeX → Response

---

# Backup

Source Code, Database, data/, output/

---

# Không triển khai

- Python riêng lẻ.
- n8n riêng lẻ.
- Frontend gọi trực tiếp n8n hoặc Python.

---

# Quy tắc

- Mọi yêu cầu đi qua FastAPI.
- Mọi Workflow chạy trong n8n.
- Python chỉ sinh Question Object.
- LaTeX chỉ sinh PDF.
- Database chỉ lưu dữ liệu.
- Source Code quản lý bằng GitHub.


===============================================================================

# Thông tin vận hành thực tế (cập nhật 2026-08-06)

## Truy cập

- VPS: 103.82.27.226 (Ubuntu 24.04), SSH bằng `ssh root@103.82.27.226`.
- Thư mục dự án trên VPS: /root/NganHangDe
- Service systemd: `nganhangde`
  Lệnh thường dùng:
  - `sudo systemctl restart nganhangde`
  - `sudo systemctl status nganhangde --no-pager`
  - `sudo journalctl -u nganhangde -n 60 --no-pager` (xem log lỗi)
- GitHub repo: https://github.com/lantuan/NganHangDe (nhánh `main`)
- n8n: https://fqrpl.n8npanel.com (chứa Webhook + Switch + các node xử lý)
- Web công khai: https://nganhangdechv.tech (HTTPS qua Let's Encrypt/Certbot)
- Supabase project: https://supabase.com/dashboard/project/myrpporibfjiaculsjbm
  (SQL Editor dùng để chạy migration/sửa bảng thủ công khi cần)

## Quy trình sửa code (BẮT BUỘC — không sửa trực tiếp trên VPS)

1. Sửa code trên Mac (VS Code / Terminal), trong thư mục repo local.
2. Kiểm tra cú pháp: `python3 -c "import py_compile; py_compile.compile('duong_dan_file.py', doraise=True)"`
3. `git add ...` → `git commit -m "..."` → `git push`
4. SSH vào VPS (`ssh root@103.82.27.226`), vào thư mục dự án
   (`cd ~/NganHangDe` hoặc `cd /root/NganHangDe`), chạy `git pull`.
5. `sudo systemctl restart nganhangde`
6. Nếu có lỗi, xem `sudo journalctl -u nganhangde -n 60 --no-pager`.

## Ngoại lệ — cấu hình Nginx

Nginx được sửa TRỰC TIẾP trên VPS (không qua git), vì đây là cấu hình hạ
tầng, không phải code ứng dụng. File cấu hình:
- /etc/nginx/sites-available/nganhangdechv.tech
- /etc/nginx/sites-available/fqrpl.n8npanel.com

Sau khi sửa trực tiếp trên VPS, PHẢI sao lưu lại bản sao vào git (không
sửa ngược từ git ra VPS, chỉ sao lưu 1 chiều VPS → git để có bản lưu):
xem deploy/nginx/*.conf trong repo, cập nhật thủ công (copy nội dung
file thật trên VPS vào file .conf tương ứng trong deploy/nginx/) mỗi
khi có thay đổi cấu hình nginx.

## Test API thủ công

Swagger UI: https://nganhangdechv.tech/docs — dùng để test trực tiếp
từng endpoint (vd /api/exam/generate-pdf-auto, /api/exam/export-loigiai,
/api/exam/grade, /api/exam/debug-parse-answer) mà không cần qua n8n/chat.

## n8n — cấu trúc thực tế (khác với sơ đồ WF000-WF007 mục tiêu ở trên)

Xem chi tiết ở docs/06_N8N_WORKFLOW.md, mục "Trạng thái triển khai thực
tế". Tóm tắt: hiện chỉ có 1 Workflow gộp (không tách WF001-WF007 riêng),
Switch có 2 nhánh hoạt động (generate_exam, download_file), phần Business
Logic (Blueprint, Question Selector, Generator, Assembler) nằm trong
FastAPI (app/services/), n8n chỉ gọi 1 API duy nhất cho mỗi nhánh.



===============================================================================

# Cập nhật 2026-08-16 — Google Classroom OAuth (Version 2.20 → 2.22)

## Biến môi trường mới (.env trên VPS — KHÔNG qua git, sửa trực tiếp
bằng SSH, xem mục "Quy trình sửa code" ở trên chỉ áp dụng cho code)

- GOOGLE_CLASSROOM_CLIENT_ID
- GOOGLE_CLASSROOM_CLIENT_SECRET

OAuth Client RIÊNG cho tính năng đồng bộ/tham gia lớp Classroom, KHÁC
Client đang dùng cho nút "Đăng nhập bằng Google" qua Supabase (2 Client
độc lập trong cùng 1 project Google Cloud Console).

## Google Cloud Console — cấu hình bắt buộc

- Bật Google Classroom API.
- Scope: classroom.rosters, classroom.profile.emails,
  classroom.courses.readonly (đủ 3 scope — chi tiết lý do từng scope
  xem docs/16_CHANGELOG.md Version 2.20/2.21).
  >>> ĐÃ THAY ĐỔI: từ Version 2.44 cần 6 scope và phải bật thêm Google
  >>> Drive API. Xem mục "Cập nhật 2026-09-13" ở cuối file này.
- Authorized redirect URI: https://nganhangdechv.tech/gv/classroom/callback
- App đang ở chế độ Testing (chưa verify với Google) — CHỈ tài khoản
  được thêm làm Test user mới kết nối được; tài khoản khác bị Google
  chặn ngay ở màn hình đồng ý quyền.

## Giới hạn đã biết — không sửa được bằng cấu hình

Google KHÔNG cho phép thêm thẳng học sinh vào lớp qua API
(courses.students.create) trừ khi tài khoản gọi API là quản trị viên
domain Google Workspace for Education. Vì Classroom ở đây dùng tài
khoản Gmail cá nhân, tính năng chỉ dừng ở mức tạo link + mã lớp để học
sinh tự tham gia (xem docs/16_CHANGELOG.md Version 2.22).


===============================================================================

# Cập nhật 2026-09-13 — Classroom: scope + Drive API (Version 2.43 → 2.44)

Mục 2026-08-16 ở trên viết "đủ 3 scope" — điều đó CHỈ đúng khi tính năng
mới dừng ở đồng bộ danh sách lớp. Từ Version 2.43 hệ thống còn phải ĐĂNG
đề + đáp án + điểm lên Classroom, nên cấu hình bắt buộc thay đổi như sau.

## 6 scope hiện tại (app/services/classroom_service.py, hằng SCOPES)

| Scope | Dùng để làm gì |
|---|---|
| classroom.rosters | đọc danh sách học sinh trong lớp |
| classroom.profile.emails | lấy email học sinh để khớp với profiles |
| classroom.courses.readonly | liệt kê lớp của giáo viên |
| classroom.coursework.students | courses.courseWork — bài tập CÓ hạn nộp |
| classroom.courseworkmaterials | courses.courseWorkMaterials — TÀI LIỆU |
| drive.file | tải PDF lên Drive của giáo viên (chỉ file app tự tạo) |

Hai scope coursework Google tách RIÊNG, không bao nhau. Hàm
`_tao_coursework_material()` gọi `.../courses/{id}/courseWorkMaterials`
nên bắt buộc phải có `classroom.courseworkmaterials`. Thiếu nó Google
trả về 403 `"Request had insufficient authentication scopes"`
(reason: `ACCESS_TOKEN_SCOPE_INSUFFICIENT`) — lỗi thật gặp ngày 13/09.

## Google Cloud Console — phải bật CẢ HAI API

- Google Classroom API
- **Google Drive API** — dễ quên. Thiếu nó, VPS log ra 403
  `"Google Drive API has not been used in project 299388243103 before
  or it is disabled"`. Bật ở Console > APIs & Services > Library, chờ
  khoảng 1–2 phút cho lan truyền rồi thử lại.

Project Google Cloud đang dùng: **299388243103**.

## Quy trình BẮT BUỘC mỗi khi đổi scope

Đổi scope trong code là CHƯA đủ. refresh_token cũ chỉ mang quyền cũ, có
pull code mới vẫn 403 y như trước. Phải làm đủ 3 bước, đúng thứ tự:

1. Deploy code mới lên VPS (git pull + `systemctl restart nganhangde`).
2. Console > APIs & Services > **Data Access** (OAuth consent screen) >
   Add or remove scopes > thêm scope mới > Update > Save.
3. Vào lại `https://nganhangdechv.tech/gv/classroom/connect`, bấm đồng ý
   quyền lại từ đầu để Google cấp refresh_token MỚI. Bảng `profiles`
   ghi đè token cũ.

Bỏ bước 3 là nguyên nhân phổ biến nhất của "đã sửa rồi mà vẫn 403".

## Cách đọc lỗi khi đăng không lên

Từ Version 2.43 trang làm bài có ô `#trang-thai-classroom` hiện lý do
ngay trên web thay vì im lặng. Log chi tiết vẫn ở VPS:

    journalctl -u nganhangde -f | grep -i classroom

Ba lỗi đã gặp và cách phân biệt:

- `403 ... has not been used in project` → chưa bật Drive API (bước Console).
- `403 ACCESS_TOKEN_SCOPE_INSUFFICIENT` → thiếu scope, hoặc còn dùng
  refresh_token cũ (làm lại bước 2 + 3).
- Không thấy dòng log nào → request chưa tới router, xem lại phía
  frontend/`/api/chat/dang-classroom`.

---

# Lenh got tat: scripts/day.sh

Viet ngay 27/09/2026. Muc dich: co Lan khong phai nho chuoi lenh push + pull +
restart nua, va khong bao gio con day len GitHub roi QUEN cap nhat VPS.

## Cach dung

    day          -> chi day len GitHub  (dung cho SKKN, tai lieu, docs/)
    day web      -> day len GitHub + cap nhat VPS + kiem tra web con song
    day -h       -> xem huong dan

Script tu tim thu muc du an (dua vao vi tri cua chinh no) nen goi tu dau cung
duoc, khong can cd truoc.

## Dat got tat mot lan duy nhat

    echo 'alias day="/Users/mailan/Desktop/NganHangDe_Lan/web/NganHangDe/scripts/day.sh"' >> ~/.zshrc
    source ~/.zshrc

Neu chua dat alias thi goi truc tiep:  ./scripts/day.sh

## Script lam gi, theo dung thu tu

1. Vao thu muc du an, kiem tra co phai kho git khong.
2. Kiem tra dang o nhanh nao. Neu khong phai main thi HOI lai truoc khi day.
3. Neu con tep sua ma chua commit: in danh sach ra, hoi co muon luu khong. Neu
   co thi hoi mot cau mo ta roi commit tat ca.
4. git fetch, roi so may nay voi GitHub:
     - GitHub moi hon  -> DUNG LAI, nhac chay git pull --rebase truoc.
       (Day la buoc quan trong nhat: day de len khi GitHub moi hon se that bai
        hoac gay xung dot, tot nhat la chan ngay tu dau.)
     - Khong co gi moi -> noi ro va dung, khong day vo ich.
     - Co gi moi        -> in danh sach commit sap day roi day.
5. Neu KHONG goi voi tham so "web" thi dung o day, kem mot dong nhac rang VPS
   chua duoc cap nhat.
6. Neu goi "day web": ssh vao may chu, git pull --ff-only, restart dich vu, doi
   3 giay roi bao trang thai dich vu.
7. Kiem tra https://nganhangdechv.tech tra ve ma gi. 200/302/307 la binh thuong.
   Ma khac -> bao loi va chi cho co Lan lenh xem nhat ki.

## Vi sao dung ten mien thay vi dia chi IP khi ssh

Kho ma nguon nay cong khai cho hoi dong cham xem. Ten mien da tro ve dung may
chu do nen dung ten mien khong he tiet lo them gi, ma cung khong can sua script
neu sau nay doi may chu.

## Cai script CO Y KHONG lam

- Khong tu chay git pull khi GitHub moi hon. Pull co the sinh xung dot phai
  nguoi xem, may khong nen tu quyet.
- Khong tu day khi dang o nhanh khac main, phai hoi.
- Khong bao "xong" khi chua kiem tra web that su tra ve gi. Restart thanh cong
  ma web loi van la loi.

---

# Lenh xem con thieu gi: scripts/thieu.py

Viet ngay 27/09/2026. Ngan hang de duoc xay dan, nen can mot cho nhin ra ngay
CON THIEU CHO NAO va MA CAN BO SUNG LA GI.

## Cach dung

    python3 scripts/thieu.py              tom tat ca ba khoi
    python3 scripts/thieu.py 10           chi tiet lop 10
    python3 scripts/thieu.py 11 5         chi tiet lop 11 chuong 5
    python3 scripts/thieu.py 10 --tomtat  chi dem, khong liet ke tung ma

## Hai loai thieu

THIEU O MAPPING  yeu cau can dat chua duoc khai dang cau hoi nao.
                 Sua bang cach them dong vao data/mapping/toan{lop}/L{lop}_C{n}.json

THIEU O PYTHON   da khai dang trong Mapping nhung chua viet ham sinh.
                 Sua bang cach viet ham trong data/python_bank/toan{lop}/L{lop}_C{n}.py

## Ten ham phai dat the nao

Lay dung ma dang trong Mapping roi them duoi _01 (hoac _02, _03 cho cac bien
the khac nhau cua cung mot dang):

    Mapping: L10_C2_B3_NB022_MC_A
    Ham    : def L10_C2_B3_NB022_MC_A_01(socau, dang=1):

Duoi hai chu so la BAT BUOC. generator_service tim bien the theo mau
^<ma>_\d{2}$ nen ham khong co duoi se khong bao gio duoc tim thay - da tung
mat cong vi loi nay mot lan (ham L10_C1_B2_NB017_SA_C).

## Viet den dau, chuong tu mo den do

/danh-sach-chuong bao chuong da san sang hay chua bang cach DEM SO DANG DA CO
HAM, khong phai dem so dong Mapping. Nen khong phai sua code hay cau hinh gi:
viet xong ham la chuong do tu hien ra cho hoc sinh chon.

## Tinh trang 27/09/2026

    Lop 10: 154 yeu cau can dat | 259 dang | 34 dang da co ham
    Lop 11: 148 yeu cau can dat | 238 dang | 0
    Lop 12:  58 yeu cau can dat | 113 dang | 0

Khong con cho nao thieu o Mapping. Con 576 dang cho viet ham.

Chuong nho nhat de lam truoc: lop 10 chuong 2 (13 dang), lop 12 chuong 2 (10
dang), lop 12 chuong 6 (12 dang).

===============================================================================

CAI THU VIEN PYTHON TREN VPS (Ubuntu moi chan pip)

Ubuntu 24.04 tro len khong cho pip cai thang vao Python he thong:

    error: externally-managed-environment   (PEP 668)

Cach lam dung la cai bang CHINH con python ma dich vu dang chay, khong phai
go "pip install" chung chung. Tim con python do:

    systemctl show -p ExecStart --value nganhangde

TUYET DOI KHONG chay ca requirements.txt tren python HE THONG
---------------------------------------------------------------
Da gap that 29/09/2026:

    python3 -m pip install --break-system-packages -r requirements.txt
    ...
    ERROR: Cannot uninstall urllib3 2.0.7, RECORD file not found.
           Hint: The package was installed by debian.

Ubuntu cai san urllib3 bang APT (goi python3-urllib3). Goi do khong co tep
RECORD nen pip KHONG go duoc; requirements.txt lai ghim urllib3==2.7.0 nen
pip buoc phai go ban cu truoc -> DUT CA LENH, cac goi dang sau khong duoc
cai. Ma nguon cua minh khong he import urllib3 truc tiep (no chi la goi phu
cua requests) nen ep dung ban ghim vua vo ich vua co the lam hong cac cong
cu he thong khac cung dung goi do.

CACH DUNG: chi cai nhung goi THIEU HAN. Co san tep soat:

    python3 /root/NganHangDe/scripts/thu_vien_thieu.py

No in ra danh sach goi thieu va IN LUON lenh cai dung nhung goi ay, vi du:

    python3 -m pip install --break-system-packages num2words==0.5.14

Goi nao chi LECH BAN (dang co ban khac ban ghim) thi de yen, khong dong vao.

Neu dich vu chay trong venv thi khong vuong chuyen nay, cai binh thuong:

    /root/NganHangDe/venv/bin/python -m pip install -r /root/NganHangDe/requirements.txt

Khong can nho: chay "day web" o MAY MAC, no tu tim con python cua dich vu,
tu chay tep soat va in ra dung lenh can go.

LUU Y: "day" la lenh tat tren MAY MAC cua co Lan, KHONG co tren VPS. Dang o
trong ssh cua VPS thi phai thoat ra (go exit) roi moi chay day web.

===============================================================================

DO NGHE VE HINH TREN VPS

Cau co hinh ve chi hien duoc tren web khi VPS co xelatex VA it nhat mot
cong cu doi PDF sang anh:

    apt-get install -y poppler-utils        (cho pdftocairo, pdftoppm)

Kiem tra:  bash scripts/kiem_tra_hinh.sh   (chay trong /root/NganHangDe)

XUAT WORD CHO GIAO VIEN (tu 30/09/2026) can them pandoc tren VPS:

    apt-get install -y pandoc

(scripts/cai_xelatex_vps.sh da gom san pandoc.) Thieu pandoc thi nut
"Word de" / "Word loi giai" bao loi 500 "May chu chua cai pandoc".
Hoac cu chay "day web" o may Mac, no tu kiem va bao.

===============================================================================

# Chuyển sang VPS mới (12/10/2026)

Toàn bộ quy trình, bản sao lưu riêng (`.env`, service, nginx) và hai nút bấm đúp
`1_SAO_LUU_VPS.command` / `2_CHUYEN_VPS.command` được mô tả trong
docs/29_CHUYEN_VPS.md. Mẫu dịch vụ systemd: deploy/nganhangde.service.
Mẫu .env (chỉ tên biến): .env.example.


===============================================================================

# Cập nhật 2026-12-13 — Dự án Google Cloud chứa OAuth Client Classroom

- Dự án: **NganHangDeWeb** (project ID `nganhangdeweb`, mã số dự án `299388243103`).
- Tài khoản Google sở hữu: tài khoản `nganhangdetoanchv` (đăng nhập Chrome, chữ "L").
  Không phải tài khoản logo trường trong Safari, cũng không phải `nganhangde-497106`
  (dự án đó chỉ có khoá API Vertex AI, không có OAuth Client).
- Mở trực tiếp: `https://console.cloud.google.com/auth/clients?project=nganhangdeweb`
- Hai OAuth Client (đăng nhập Google qua Supabase, và Classroom) nằm chung dự án này.
  Mã số dự án = 12 chữ số đầu của `GOOGLE_CLASSROOM_CLIENT_ID` trong `.env` trên VPS.
- Ngày 13/12/2026 Google Cloud báo hết gói dùng thử (free trial) và nhắc nâng cấp; chỉ
  nâng cấp nếu dự án thật sự dùng dịch vụ tính phí.
- Thu hồi token Classroom khi cần coi token cũ đã lộ (không cần tìm trong danh sách
  Google): `venv/bin/python3 scripts/thu_hoi_token_classroom.py` (xem trước),
  thêm `--thu-hoi` để thu hồi thật; sau đó giáo viên vào `/gv/classroom/connect` cấp lại.
