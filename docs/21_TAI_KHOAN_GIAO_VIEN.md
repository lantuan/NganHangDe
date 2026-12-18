# TÀI KHOẢN GIÁO VIÊN

Version: 1.0 — 2026-09-13

Trạng thái

🟢 ĐÃ TRIỂN KHAI (Version 2.46 — 2026-09-13). Tài liệu này giữ nguyên phần
thiết kế để tra cứu; phần "đã làm / chưa làm" ở cuối file.

---

# 1. Hiện trạng (đã kiểm tra trong mã nguồn ngày 13/09/2026)

| Nội dung | Hiện trạng | Tệp |
|---|---|---|
| Đăng ký | Chỉ có luồng học sinh (`/register/student`). `/register/teacher` chuyển sang `/teacher-coming-soon` | `app/routers/auth.py` |
| Phân quyền | KHÔNG có. Các route `/gv/*` chỉ kiểm tra ĐÃ ĐĂNG NHẬP (`get_current_user`), không kiểm tra vai trò | `app/routers/classroom.py` |
| Kết nối Classroom | Lưu vào bảng `classroom_oauth` **chỉ một dòng, id = 1** | `classroom_service.luu_refresh_token()` |
| Thống kê | `/gv/thong-ke` hiện thống kê theo khối/lớp, không lọc theo giáo viên | `app/routers/classroom.py` |
| `app/routers/teacher.py` | Tệp rỗng | — |

Hai hệ quả phải sửa, theo thứ tự nghiêm trọng:

1. **Bất kỳ học sinh nào biết đường dẫn `/gv/thong-ke` đều xem được điểm cả
   lớp.** Đây là lỗi lộ dữ liệu, phải sửa trước tiên.
2. **Hệ thống hiện chỉ phục vụ được ĐÚNG MỘT giáo viên.** Giáo viên thứ hai
   bấm kết nối Classroom sẽ GHI ĐÈ refresh_token của giáo viên thứ nhất, và
   từ đó bài của học sinh sẽ đăng nhầm sang Classroom của người kia.

---

# 2. Nguyên tắc thiết kế

Giữ đúng các nguyên tắc đã có trong docs/00, 01, 13:

- Mọi dữ liệu đi qua FastAPI. Frontend không gọi thẳng Supabase.
- Phân quyền kiểm tra ở TẦNG SERVER, không chỉ ẩn nút trên giao diện.
- Không dùng AI ở bất kỳ bước nào của phần này.
- Giáo viên chỉ thấy dữ liệu của lớp mình dạy.

---

# 3. Kế hoạch thi công — 5 bước

Làm đúng thứ tự. Mỗi bước chạy được và kiểm tra được trước khi sang bước sau.

## Bước 1 — Thêm cột vai trò và chặn cửa (ưu tiên cao nhất)

**Cơ sở dữ liệu.** Chạy trong Supabase > SQL Editor:

```sql
alter table profiles
  add column if not exists vai_tro text not null default 'hoc_sinh'
  check (vai_tro in ('hoc_sinh', 'giao_vien', 'quan_tri'));

-- Nâng tài khoản của mình lên giáo viên
update profiles set vai_tro = 'giao_vien' where email = 'lantuan2605@gmail.com';
```

**Mã nguồn.** Thêm vào `app/core/deps.py`:

```python
def lay_vai_tro(request) -> str:
    """Doc vai_tro tu bang profiles. Mac dinh 'hoc_sinh' neu khong doc duoc."""
    user = get_current_user(request)
    if user is None:
        return "khach"
    ...  # truy van profiles theo user.id, tra ve vai_tro


def yeu_cau_giao_vien(request):
    """Dung o dau moi route /gv/*. Tra ve RedirectResponse neu khong du quyen."""
    vai_tro = lay_vai_tro(request)
    if vai_tro == "khach":
        return RedirectResponse("/login", status_code=303)
    if vai_tro not in ("giao_vien", "quan_tri"):
        raise HTTPException(status_code=403, detail="Chuc nang danh cho giao vien.")
    return None
```

Rồi thêm hai dòng đầu MỌI route `/gv/*` trong `app/routers/classroom.py`:

```python
chan = yeu_cau_giao_vien(request)
if chan is not None:
    return chan
```

**Kiểm tra:** đăng nhập bằng một tài khoản học sinh, mở `/gv/thong-ke`, phải
nhận 403. Đây là bước quan trọng nhất của cả tài liệu này.

## Bước 2 — Đăng ký tài khoản giáo viên

- Bỏ trang `/teacher-coming-soon`, làm thật `/register/teacher`.
- Biểu mẫu: họ tên, email, mật khẩu, tên trường, tổ chuyên môn, **mã mời**.
- **Mã mời** (một chuỗi đặt trong `.env`, ví dụ `MA_MOI_GIAO_VIEN`) là cách
  đơn giản nhất để học sinh không tự đăng ký thành giáo viên. Không cần dựng
  luồng duyệt tài khoản phức tạp.
- Sau khi tạo tài khoản, đặt `vai_tro = 'giao_vien'`.

### Đăng ký giáo viên bằng Google

Trang `/register/teacher` có nút **"Đăng ký bằng Google"** giống trang học
sinh (cô Lan yêu cầu 29/09/2026). Nhưng luồng Google **không mang theo
được mã mời**, mà mã mời thì tuyệt đối không được lọt ra trình duyệt — nó
chỉ nằm trong `.env` trên VPS và chỉ máy chủ được kiểm. Nên luồng chạy
như sau:

1. Bấm "Đăng ký bằng Google" → trang ghi vào `sessionStorage` **một
   đường dẫn** `nhd_sau_dang_nhap = "/toi-la-giao-vien"`. Chỉ đường dẫn,
   **không bao giờ** là mã mời.
2. Đăng nhập Google xong → `auth/callback.html` đọc đường dẫn đó. Nó chỉ
   nhận những đường dẫn trong danh sách cho phép (`/toi-la-giao-vien`,
   `/chon-vai-tro`, `/chat`) — tránh việc ai đó sửa `sessionStorage`
   thành trang ngoài rồi lừa người khác bấm vào.
3. Sang `/toi-la-giao-vien`, người dùng nhập mã mời **một lần**, máy chủ
   kiểm (`app/routers/auth.py`), đúng thì nâng `vai_tro = 'giao_vien'`.

Trình duyệt chặn `sessionStorage` thì vẫn đăng ký được: vào `/chat` sẽ bị
hỏi chọn vai trò rồi cũng ra đúng chỗ đó.

Đăng ký bằng email + mật khẩu thì nhập mã mời ngay trên biểu mẫu, máy chủ
kiểm trong `POST /register/teacher` — không đổi gì.

`tests/test_dang_ky_gv_bang_google.py` giữ cho nút này không bị gỡ, giữ
cho trang được cấp khoá Supabase, và soi rằng không chỗ nào ghi mã mời
vào bộ nhớ trình duyệt.

### Quên mã mời thì tìm ở đâu

Mã mời **chỉ nằm trong `.env` trên VPS** (biến `MA_MOI_GIAO_VIEN`). Cố ý như
vậy: nó không có trong kho mã nguồn, không có trong tài liệu, và cũng không
có trong `.env` trên máy cá nhân. `app/core/config.py` đọc biến này; nếu để
trống thì `app/routers/auth.py` chặn hết, **không ai đăng ký được giáo viên**
— an toàn mặc định, tránh trường hợp quên đặt biến là ai cũng tự nâng mình
lên giáo viên.

Xem mã đang đặt, chạy trên máy cá nhân:

```bash
mamoi
```

(hoặc `bash scripts/ma_moi.sh` nếu chưa đặt lối tắt). Script mở **một** kết
nối ssh, lần lượt tìm trong `Environment=` của unit systemd, rồi tới các tệp
`EnvironmentFile=` mà systemd đang đọc, cuối cùng là `/root/NganHangDe/.env`.
Nó chỉ ĐỌC, không sửa gì.

Đặt lối tắt `mamoi` một lần trên máy cá nhân:

```bash
echo 'alias mamoi="bash /Users/mailan/Desktop/NganHangDe_Lan/web/NganHangDe/scripts/ma_moi.sh"' >> ~/.zshrc
source ~/.zshrc
```

**Đổi mã mời:** sửa dòng `MA_MOI_GIAO_VIEN` trong `.env` trên VPS rồi
`systemctl restart nganhangde`. Không cần đẩy mã nguồn, không cần `day web`.

Nhớ cập nhật trigger `handle_new_user` (xem docs/12 và Version 2.15) để nó
nhận thêm khóa `vai_tro` từ metadata lúc đăng ký.

## Bước 3 — Mỗi giáo viên một kết nối Classroom riêng

Đây là bước sửa lỗi ghi đè ở Mục 1.

```sql
-- Bo bang classroom_oauth 1 dong, chuyen sang moi giao vien 1 dong
create table classroom_oauth_gv (
  user_id       uuid primary key references profiles(id) on delete cascade,
  refresh_token text not null,
  email_google  text,
  updated_at    timestamptz default now()
);

-- Chuyen du lieu cu sang (thay <user_id_cua_chi> bang id that)
insert into classroom_oauth_gv (user_id, refresh_token)
select '<user_id_cua_chi>', refresh_token from classroom_oauth where id = 1;
```

Sửa `classroom_service.py`:

- `luu_refresh_token(user_id, refresh_token)` — thêm tham số `user_id`.
- `lay_refresh_token(user_id)` — thêm tham số `user_id`.
- Mọi hàm gọi API Classroom nhận thêm `user_id` để lấy đúng token.
- Khi học sinh nộp bài: tra giáo viên phụ trách lớp của học sinh đó, lấy token
  của chính giáo viên ấy rồi mới đăng bài.

Cần thêm một bảng nối lớp với giáo viên:

```sql
create table lop_giao_vien (
  khoi     text not null,
  lop      text not null,
  user_id  uuid not null references profiles(id) on delete cascade,
  primary key (khoi, lop)
);
```

**Lưu ý bảo mật:** `refresh_token` là chìa khóa vào tài khoản Google của giáo
viên. Bảng này phải bật Row Level Security trong Supabase và chỉ cho đọc bằng
service key ở phía máy chủ, tuyệt đối không để lộ ra Frontend.

## Bước 4 — Khu làm việc của giáo viên

Dựng `app/routers/teacher.py` (đang rỗng) với các đường dẫn:

| Đường dẫn | Nội dung |
|---|---|
| `GET /gv` | Trang chính: các lớp đang dạy, số đề đã giao, lối tắt sang các mục dưới |
| `GET /gv/ra-de` | Biểu mẫu ra đề đầy đủ cho giáo viên: chọn lớp, phạm vi, loại bài, **số mã đề**, và tuỳ chọn ma trận chi tiết |
| `GET /gv/de-da-tao` | Danh sách đề đã tạo, tải lại PDF đề / lời giải / **tệp `.tex`** |
| `GET /gv/lop` | Danh sách lớp và học sinh, mã lớp Classroom |
| `GET /gv/thong-ke` | Giữ như hiện tại, thêm lọc theo lớp mà giáo viên đó dạy |

Phần ra đề dùng lại nguyên `generate_exam_pdf_auto` đang có, chỉ khác ở chỗ
truyền `role="teacher"` và `socau_ma_de` theo số giáo viên nhập.

## Bước 5 — Tải mã nguồn LaTeX của đề

Thêm `GET /api/exam/tai-tex/{de_id}`:

- Chỉ cho tài khoản có `vai_tro` là `giao_vien` hoặc `quan_tri`.
- Trả về tệp `.tex` của đề đó (hệ thống đã lưu sẵn, xem Version 2.4).
- Nếu tệp đã bị dọn (quá 1 ngày) thì sinh lại từ danh sách mã câu hỏi đã lưu.
- Nên trả kèm cả tệp `.tex` của lời giải trong một tệp nén.

---

# 4. Thứ tự làm và thời gian ước lượng

| Bước | Nội dung | Ước lượng | Ghi chú |
|---|---|---|---|
| 1 | Vai trò + chặn cửa `/gv/*` | 1 buổi | **Làm ngay**, đang là lỗ hổng dữ liệu |
| 2 | Đăng ký giáo viên có mã mời | 1 buổi | |
| 3 | Tách kết nối Classroom theo từng giáo viên | 1--2 buổi | Phải chuyển dữ liệu cũ, làm cẩn thận |
| 4 | Khu làm việc giáo viên | 2--3 buổi | Phần nhiều mã đề nằm ở đây |
| 5 | Tải tệp `.tex` | nửa buổi | |

Bước 1 nên làm trước cả việc sửa lỗi nhiều mã đề, vì đó là vấn đề lộ dữ liệu
chứ không phải vấn đề tiện dụng.

---

# 5. Những chỗ dễ sai

- **Chỉ ẩn nút trên giao diện mà không chặn ở server.** Người dùng gõ thẳng
  đường dẫn là vào được. Luôn kiểm tra ở route.
- **Quên `vai_tro` cho tài khoản đăng ký trước khi thêm cột.** Cột có
  `default 'hoc_sinh'` nên các tài khoản cũ đều thành học sinh — đúng ý, nhưng
  nhớ nâng tài khoản giáo viên lên bằng tay.
- **Đổi tên hàm trong `classroom_service.py` mà quên chỗ gọi.** Hàm này được
  gọi từ `chat.py` và `exam.py`; tìm hết trước khi đổi.
- **Chuyển dữ liệu `classroom_oauth` sang bảng mới mà chưa kiểm tra.** Kiểm tra
  đăng được bài lên Classroom bằng bảng mới rồi mới xoá bảng cũ.


===============================================================================

# 6. Tình trạng sau khi thi công (2026-09-13)

## Đã làm

| Bước | Nội dung | Tệp |
|---|---|---|
| 1 | Cột `vai_tro`, hàm `lay_vai_tro`/`yeu_cau_giao_vien`, chặn cả 6 route `/gv/*` | `app/services/profile_service.py`, `app/core/deps.py`, `app/routers/classroom.py` |
| 2 | Đăng ký giáo viên có mã mời; xoá route `/register/teacher` cũ | `app/routers/auth.py`, `app/templates/auth/register_teacher.html` |
| 3 | `classroom_oauth_gv` + `lop_giao_vien`, mọi hàm nhận `user_id` | `app/services/classroom_service.py` |
| 4 | Khu làm việc `/gv`, `/gv/ra-de`, `/gv/de-da-tao`, `/gv/lop` | `app/routers/teacher.py`, `app/templates/teacher/*` |
| 5 | `GET /api/exam/tai-tex/{de_id}` | `app/routers/exam.py` |

## Một chỗ suýt sai, ghi lại để nhớ

Route `GET /register/teacher` **cũ** (trả về trang "Coming soon") nằm ở đầu
`auth.py`. Nếu chỉ thêm route mới ở cuối file thì FastAPI vẫn dùng route
đăng ký TRƯỚC, và trang đăng ký mới không bao giờ hiện ra — không báo lỗi gì
cả. Phát hiện bằng cách liệt kê `router.routes` và thấy `/register/teacher`
xuất hiện hai lần. Khi thêm route trùng đường dẫn, luôn kiểm tra lại như vậy.

## Chưa làm (để lần sau)

- Màn hình tự gán lớp cho giáo viên — hiện gán bằng SQL trong bảng
  `lop_giao_vien`.
- Đặt ma trận chi tiết cho từng đề: ĐÃ CÓ chế độ "Đặt số câu cụ thể theo bài"
  (xem docs/16_CHANGELOG.md, 14/10/2026).
- Sinh một lượt nhiều mã đề thành **các đề riêng biệt**: ô "số mã đề" đã có
  và đã truyền xuống `socau_ma_de`, nhưng cách ghép hiện tại dồn nhiều khối
  `\begin{ex}` vào CÙNG một đề, nên ra một đề mà mỗi câu lặp lại N lần chứ
  chưa phải N đề riêng. Đây là việc tiếp theo.
- Bật Row Level Security cho `classroom_oauth_gv`.


===============================================================================

# 7. Nâng vai trò cho tài khoản đăng nhập bằng Google (Version 2.50)

Luồng "Đăng nhập bằng Google" không đi qua `/register/teacher` (supabase-js
→ `POST /auth/set-session`), nên không có chỗ nhập mã mời và không hỏi vai
trò — mọi tài khoản Google mặc định là học sinh.

Giải pháp: trang nâng cấp cho người **đã đăng nhập**.

    GET  /toi-la-giao-vien   — form nhập mã mời
    POST /toi-la-giao-vien   — đúng mã → vai_tro='giao_vien' → chuyển /gv

Đặt ở `app/routers/auth.py`, **không** đặt ở `teacher.py`: `teacher.py`
chặn hết người chưa phải giáo viên, mà trang này dành cho đúng những
người đó.

Lối vào: cuối trang Chọn lớp có dòng *"Thầy/cô đăng nhập nhầm vào đây? →
Tôi là giáo viên"*.

Dùng được cả cho tài khoản cũ đã trót thành học sinh — không phải xoá đi
đăng ký lại.

**Chưa làm:** giới hạn số lần nhập sai mã mời. Hiện chỉ ghi log mỗi lần
sai kèm email người thử. Mã mời đủ dài thì dò rất khó, nhưng khi mở rộng
cho nhiều trường thì nên thêm giới hạn (ví dụ 5 lần sai thì khoá 15 phút).


---

## Đường đi giữa Chat AI và khu giáo viên (25/09/2026, v2.68)

### Việc đã xảy ra

Cô Lan đăng nhập bằng tài khoản giáo viên, vào thẳng Chat AI, rồi **mắc kẹt ở
đó** — thanh bên không có mục nào dẫn sang `/gv`. Từ `/gv` thì có mục *Chat AI*
để đi sang, nhưng **chiều ngược lại không có gì**. Muốn quay lại phải tự biết mà
gõ địa chỉ, không ai đoán ra.

Cô: *"chỉ là không có đường dẫn quay lại khu quản lý của gv"*.

### Đã sửa

Thanh bên Chat AI thêm mục **🎓 Khu giáo viên** → `/gv`, đặt trên *Đăng xuất*.

Và một lỗi phát hiện kèm: mục **"Thống kê năng lực (GV)"** trước đây hiện cho
**cả học sinh** — bấm vào là bị chặn 403. Vừa khó hiểu, vừa để lộ là có khu
riêng. Nay cả hai mục đều bọc trong `{% if la_giao_vien %}`.

`la_giao_vien` đã có sẵn trong context của `/chat` từ v2.55, không phải thêm gì.

### Thanh giáo viên hiện email

`profiles` có **hai tài khoản cùng tên "Lan Mai", cùng lớp C9**:

| Email | vai_tro |
|---|---|
| `lantuan2605@gmail.com` | giao_vien |
| `maihalan2605@gmail.com` | hoc_sinh |

Nhìn tên không phân biệt được đang đăng nhập bằng cái nào — mà đó chính là câu
hỏi đầu tiên khi bị chặn. Nay `_base_gv.html` hiện email cạnh nút *Đăng xuất*.

`teacher.py::_ngu_canh_chung(user)` gom thứ phải có ở **mọi** trang `/gv`, mỗi
route trải vào context của mình. `test_moi_trang_gv_deu_truyen_email` đọc chính
mã nguồn và bắt lỗi nếu có trang nào quên — để lần sau thêm trang mới không sót.


---

## Bước 6 — Tải đề / lời giải dạng Word (30/09/2026)

Cô Lan: *"tài khoản gv được xuất thêm dạng word. công thức thì ra công thức của
word"*.

- `GET /api/exam/tai-word/{de_id}?ban=de` — đề (không đáp án, không lời giải).
- `GET /api/exam/tai-word/{de_id}?ban=loigiai` — đề + đáp án (Chọn đáp án B,
  (Đúng)/(Sai) từng ý, Đáp số) + lời giải chi tiết.
- Chỉ `giao_vien` / `quan_tri` (dùng `yeu_cau_giao_vien` như `/tai-tex`).
- Nút "Word đề", "Word lời giải" ở *Khu làm việc* và *Đề đã tạo*.

Cách làm (`app/services/word_service.py`):

1. Lấy tệp `.tex` **đã lưu** lúc sinh đề — không sinh lại, nên Word khớp PDF.
2. Tách từng mã đề (`\tieude`), từng PHẦN và từng `\begin{ex}`; mỗi câu đọc bằng
   `answer_parser_service.trich_dap_an` (dùng chung với trang làm bài web).
3. Đổi lệnh riêng sang LaTeX chuẩn: `\heva`/`\hoac` → `cases`/ngoặc vuông,
   `\vv` → `\overrightarrow`, `listEX`/`itemchoice` → a), b); `enumerate` → 1., 2.;
   `\immini{chữ}{hình}` → chữ rồi hình.
4. Hình TikZ / bảng biến thiên → ảnh PNG (dùng lại `hinh_ve_service`, có bộ nhớ đệm).
5. `pandoc -f latex -t docx`: công thức ra **phương trình gốc của Word (Office
   Math)** — bấm vào sửa được bằng Equation, không phải ảnh.
6. Sửa lại file: Times New Roman 12, căn giữa tiêu đề, ngắt trang giữa các mã đề.

**Không tốn token AI**: chỉ Python + pandoc chạy trên VPS, mỗi đề 1–5 giây (lần
đầu có hình thì lâu hơn do phải dịch hình). VPS cần `apt-get install -y pandoc`.

Câu nào LaTeX hỏng (thiếu `$`...) thì pandoc bỏ cả file — nên khi lỗi, hệ thống dò
từng câu, câu hỏng được thay bằng dòng *"[Câu này chưa chuyển được sang Word - xem
bản PDF.]"*, các câu khác vẫn ra đủ. Khi chạy thử toàn bộ ngân hàng (lớp 10, 11,
12) đã tìm và sửa 3 lỗi gõ ở hàm sinh câu (xem CHANGELOG 3.54);
`tests/test_xuat_word.py` quét mọi hàm để không lọt lại `%d`, `%s`, `\%%`.


---

# 8. Tài khoản quản trị (18/12/2026)

`vai_tro = 'quan_tri'` nay có quyền riêng (xem docs/16_CHANGELOG.md, mục 18/12/2026): gán giáo viên cho lớp ngay trên `/gv/lop` (hết cần SQL — mục "Chưa làm" ở trên đã xong), xem danh sách học sinh mọi lớp, đặt mật khẩu tạm, sửa họ tên/lớp, khoá tài khoản. Giáo viên thường chỉ xem danh sách lớp mình phụ trách. Nâng tài khoản: `scripts/sql/2026_12_18_quan_tri.sql`.

