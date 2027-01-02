# 30. HƯỚNG DẪN SỬ DỤNG NGÂN HÀNG ĐỀ AI

Bản cập nhật 31/12/2026 (khớp từng chữ với trang `/huong-dan`) · Tác giả: Mai Hà Lan

> **Bản trên web:** trang công khai `/huong-dan` (template `app/templates/huong_dan.html`, route `app/routers/home.py`),
> có tab ở trang chủ, khu giáo viên và thanh bên trang Chat. Sửa nội dung thì sửa CẢ hai nơi: tệp này và template,
> rồi dịch đoạn mới vào `data/i18n/en_ui.json` (`python3 scripts/i18n_trich_chuoi.py --chua-dich`).
> Ảnh minh hoạ: `app/static/images/huong_dan/*.webp` (bản web) và `docs/hinh_huong_dan/*.webp` (bản GitHub), cùng tên tệp.
> Ảnh có tên học sinh thật phải che tên trước khi đẩy lên (ảnh 05 đã che).
> Mã mời giáo viên KHÔNG ghi ở đây và KHÔNG ghi trên trang web (xem docs/21, mục "Quên mã mời thì tìm ở đâu").

## 1. Giới thiệu

Ngân Hàng Đề AI là website luyện đề và ra đề Toán THPT. Đề, đáp án và lời giải được sinh bằng Python từ ngân hàng câu hỏi do giáo viên biên soạn; AI chỉ hiểu yêu cầu, giảng lại lời giải và không tự tính đáp án.

- **Tác giả:** cô Mai Hà Lan, Trường THPT Chuyên Hùng Vương, tỉnh Gia Lai.
- **Đối tượng:** học sinh luyện đề, làm bài trực tuyến; giáo viên ra đề nhiều mã, tải file, giao bài cho lớp và xem phân tích năng lực của lớp, của từng em.
- **Song ngữ:** nút Tiếng Việt | English ở góc phải trên. Ngân hàng tiếng Anh hiện có Lớp 10, Chương 1–9.
- **Giao diện:** nút **Giao diện sáng** / **Giao diện tối** đổi màu nền, web nhớ lựa chọn trên máy đó.

| Nội dung ngân hàng (31/12/2026) | Số lượng |
| --- | --- |
| Dạng câu đã có hàm sinh | 1.304 / 1.395 dạng khai báo |
| Lớp 10 · Lớp 11 | đủ 100% dạng |
| Lớp 12 | 24 / 115 dạng, đang bổ sung |
| Yêu cầu cần đạt (YCCĐ) bám theo | 387 |
| Loại câu | Trắc nghiệm, Đúng/Sai, Trả lời ngắn, Tự luận |

**Khuyến nghị khi tạo đề.** Nên chọn **Lớp 10**: đủ 9 chương, nhiều dạng nhất và có cả bản tiếng Anh. Lớp 11 đủ dạng nhưng ít cách hỏi hơn. Lớp 12 còn thiếu nhiều dạng.

![Trang chủ Ngân Hàng Đề AI](hinh_huong_dan/01_trang_chu.webp)

## 2. Truy cập và đăng nhập

Mở trình duyệt (máy tính hoặc điện thoại) và vào nganhangdechv.tech.

Mọi tính năng đều cần đăng nhập. Có thể cài web thành ứng dụng trên điện thoại hoặc máy tính (xem mục 5).

![Mã QR mở nganhangdechv.tech](hinh_huong_dan/qr_web.png)

#### Học sinh

1. Bấm **Đăng ký** → chọn **Học sinh**, điền họ tên, email, mật khẩu; hoặc bấm **Đăng ký bằng Google**.
2. **Đồng ý chia sẻ họ tên và kết quả bài làm** cho mô hình AI: em tự quyết định. Không tích thì vẫn tạo đề, làm bài, xem điểm bình thường, chỉ khoá phần hỏi thầy/cô AI.
3. Lần đầu vào, chọn **lớp Toán** em đang học. Chọn nhầm thì quay lại trang Chọn lớp để đổi. Bước chọn lớp **không cần** tài khoản Google Classroom.
4. Nếu lớp đã nối Google Classroom, trang tiếp theo hiện **mã lớp**: mở Classroom bằng đúng tài khoản Google của em → bấm **+** → **Tham gia lớp học** → nhập mã. Bước này không bắt buộc: bấm **Vào học ngay** thì em vẫn thuộc lớp đã chọn, bài giao và điểm trên web vẫn đầy đủ.

#### Giáo viên

1. Bấm **Đăng ký** → chọn **Giáo viên**. Nên dùng đúng Gmail đang dùng cho Google Classroom.
2. Nhập **mã mời giáo viên** do quản trị cấp (xin mã qua email nganhangdetoanchv@gmail.com).
3. Đăng nhập xong, hệ thống mở **Khu làm việc giáo viên** (đường dẫn `/gv`).

**Quên mật khẩu:** bấm **Quên mật khẩu?** ở trang Đăng nhập. Học sinh đăng ký bằng email không có thật thì không nhận được thư: em báo thầy/cô hoặc quản trị để được cấp **mật khẩu tạm**, đăng nhập xong thì đổi lại.

**Cài đặt tài khoản** (thanh bên trang Chat, hoặc thanh trên khu giáo viên): đổi mật khẩu; học sinh bật hoặc tắt chia sẻ kết quả cho mô hình AI. Tài khoản đăng ký bằng Google không có mục đổi mật khẩu.

Tích **Ghi nhớ đăng nhập** để giữ đăng nhập 7 ngày trên máy đó.

![Trang tạo tài khoản, chọn Học sinh hoặc Giáo viên](hinh_huong_dan/02_dang_ky.webp)

## 3. Dành cho giáo viên

Thanh trên cùng của khu giáo viên có **Trang chính · Ra đề · Lớp · Giáo viên · Hướng dẫn · Cài đặt**. Ba mục có thẻ con:

- **Ra đề**: Ra đề mới · Đề đã tạo · Bài giao · Đưa đề lên Word/LaTeX.
- **Lớp**: Danh sách lớp · Phân tích lớp · Năng lực từng chương · Bảng mã lỗi · Phân tích học sinh.
- **Giáo viên**: Gia sư AI · Gửi dạng · Chat AI.

Dòng nào có dấu **?** thì đưa chuột vào (điện thoại: chạm) để xem giải thích.

### 3.1. Ra đề kiểm tra (Ra đề → Ra đề mới)

1. Nhập **Tiêu đề đề thi**, chọn **Lớp** và **Số mã đề**. Nhiều mã đề cùng cấu trúc, cùng đơn vị kiến thức, chỉ khác số liệu.
2. Chọn **Loại bài kiểm tra** (thường xuyên, giữa kì, cuối kì). Kiểm tra thường xuyên thì chọn thêm **Chương**; chương chưa có ngân hàng sẽ được ghi chú.
3. Chọn **Phạm vi câu hỏi**: chỉ theo YCCĐ của Bộ, hoặc cho thêm câu luyện tập (câu ngoài YCCĐ vào đề sẽ được ghi chú để thầy/cô giữ hoặc thay).
4. Ma trận mức độ (chọn một trong ba cách):
    - Không tích gì: dùng bảng ma trận mặc định của loại bài kiểm tra.
    - **Tự đặt ma trận mức độ**: nhập số câu và tỉ lệ NB / TH / VD / VDC cho trắc nghiệm, trả lời ngắn, tự luận; mỗi hàng phải đủ 100%. Câu Đúng/Sai giữ cấu trúc 4 ý.
    - **Đặt số câu cụ thể theo bài**: điền bảng giống ma trận đề của Bộ; số nhỏ dưới mỗi ô là số hàm sinh câu có sẵn, ô gạch ngang là chưa có. Tỉ lệ % điểm tự tính.
5. Thang điểm: đề đủ bốn dạng thì trắc nghiệm 3, Đúng/Sai 2, trả lời ngắn 2, tự luận 3. Đề thiếu dạng nào thì 10 điểm chia đều cho các câu, mỗi câu Đúng/Sai tính bằng 4 câu.
6. Tùy chọn: **Chế độ nháp** (thiếu câu thì chèn dòng [THIẾU CÂU HỎI] thay vì báo lỗi) và **Tạo kèm đề tiếng Anh tương ứng** (cùng câu, cùng số liệu, cùng thứ tự).
7. Bấm **Tạo đề** một lần và chờ khoảng 30–60 giây cho mỗi mã đề (hệ thống biên dịch LaTeX ra PDF). Không bấm lại nhiều lần.

![Mục Ra đề: bảng đặt số câu theo bài](hinh_huong_dan/03_ra_de.webp)

### 3.2. Tải đề (Ra đề → Đề đã tạo)

Mỗi đề có các liên kết tải: **PDF đề · PDF lời giải · Word đề · Word lời giải · .tex**. Đề có tích tiếng Anh thì có thêm hàng *Tiếng Anh* cùng 5 loại tệp.

- Cột **Ngày giờ tạo** giúp tìm đúng đề cần lấy lại. Đề không còn tệp nào thì tự xoá khỏi danh sách.
- Tích **Tải kèm bản tiếng Anh** để nhận một tệp .zip có cả bản Việt và bản Anh.
- Tệp .tex tải về là bản có lời giải; muốn bản đề thì đổi `[loigiai]` thành `[dethi]` ở dòng `usepackage{ex_test}`.

Tệp PDF và Word được dọn sau 10 ngày, .tex sau 1 ngày: cần giữ lâu thì tải về máy.

![Mục Đề đã tạo với các liên kết tải](hinh_huong_dan/04_de_da_tao.webp)

### 3.3. Giao bài cho lớp (Ra đề → Đề đã tạo, Bài giao)

Cả lớp nhận chung một đề. Học sinh thấy bài ở mục **Bài được giao** và làm ngay trên web.

1. Vào **Đề đã tạo**, bấm **Giao cho lớp**, chọn khối và lớp (giữ Ctrl, máy Mac giữ Cmd, để chọn nhiều lớp).
2. **Thời gian làm bài (phút)**: để trống thì web tự tính, đề hệ số 1 là **45 phút**, đề hệ số 2–3 và đề chẩn đoán là **90 phút**. Nhập số khác nếu muốn đổi.
3. Đặt **Hạn nộp** (bỏ trống là không giới hạn), **Số lần làm** (mặc định 2, để em làm lại khi rớt mạng) và **Tính điểm** (lần cao nhất hoặc lần cuối), rồi bấm **Giao**.
4. Theo dõi ở **Bài giao**: xem kết quả cả lớp, ai chưa nộp, xuất CSV.

- **Khoá bài**: học sinh vẫn thấy tên bài nhưng không vào làm và không mở được đề nữa. Bấm **Mở khoá** để cho làm lại.
- **Google Classroom** (không bắt buộc): ở **Danh sách lớp**, bấm **Lấy mã** để nhận mã lớp phát cho học sinh, **Mở lớp** để vào lớp trên Classroom. Tài khoản chưa kết nối thì bấm **Kết nối ngay** ở Trang chính. Lớp đã nối thì đề, lời giải và điểm tự đăng lên Classroom khi học sinh nộp bài.

![Cửa sổ Giao đề cho lớp](hinh_huong_dan/giao_de_cho_lop.webp)

### 3.4. Đưa đề của thầy/cô lên web (Ra đề → Đưa đề lên Word/LaTeX)

Dùng khi thầy/cô đã có đề riêng bằng Word hoặc LaTeX (gói ex_test). Hiện nhận đề Chương IV của Lớp 10 và Lớp 11.

1. Tải đề lên để nhận **phiếu Excel**. Trang có sẵn tệp mẫu Word, LaTeX và Excel.
2. Mở phiếu, điền **Đơn vị** và **Mã lỗi** vào các ô màu vàng; tra mã ở sheet Bảng mã lỗi.
3. Tải phiếu đã điền lên. Đề nằm trong **Đề đã tạo**, giao cho lớp như mục 3.3.

- **Word**: chữ cái của phương án đúng (A hoặc A.) gạch chân hoặc đổi màu. Câu Đúng/Sai: chữ a), b), c), d) có màu hoặc gạch chân là ý đúng, để nguyên là ý sai.
- **LaTeX**: đặt lệnh True trước phương án đúng hoặc ý đúng, theo gói ex_test.

### 3.5. Phân tích lớp và học sinh (mục Lớp)

Mọi bảng tính bằng quy tắc cố định từ bài đã chấm, không dùng AI. Mỗi đơn vị kiến thức cần ít nhất 3 câu mới kết luận: đúng dưới 50% là **Yếu**, từ 50% đến dưới 75% là **Cần củng cố**, từ 75% là **Vững**.

- **Danh sách lớp**: bấm tên lớp để xem học sinh và tải danh sách Excel.
- **Phân tích lớp**: xem một bài theo bốn bước: ai đã làm, năng lực, mã lỗi, định hướng ra đề. Ở bước cuối, web tạo được đề ôn đúng phần lớp còn yếu (tối đa 10 đề mỗi ngày).
- **Năng lực từng chương**: gộp mọi lần làm của lớp, kể cả bài học sinh tự luyện.
- **Phân tích học sinh**: các lần làm, đáp án em đã chọn, năng lực, mã lỗi và định hướng ôn của một em.
- **Bảng mã lỗi**: tra nghĩa của từng mã. Hiện có Lớp 10 Chương 2, 4–9 và Lớp 11 Chương 4. Bấm vào mã ở các trang phân tích cũng xem được nghĩa.
- Ba trang phân tích đều có nút **Xuất Excel**.

- **Mã lỗi chỉ thầy/cô thấy.** Học sinh chỉ biết mình yếu chương, bài, đơn vị kiến thức nào.
- **Bỏ trống bất thường**: em bỏ trống từ 25% số mục hoặc từ 4 mục liên tiếp. Lần làm đó không tính vào số liệu chung của lớp, nhưng em vẫn được đánh giá trên các câu đã làm.

### 3.6. Kiểm tra hỏi đáp của AI (Giáo viên → Gia sư AI)

Mỗi lần học sinh bấm **💬 Hỏi thầy/cô AI về câu này**, câu hỏi của em và câu trả lời của AI được lưu **nguyên văn**, kèm **đáp án chuẩn do Python tính sẵn**. Vào **Giáo viên** → **Gia sư AI** để xem 200 lượt hỏi mới nhất, đối chiếu xem AI có giảng lệch không.

![Mục Gia sư AI: nhật kí hỏi đáp](hinh_huong_dan/05_gia_su_ai.webp)

| Cột | Ý nghĩa, cách dùng |
| --- | --- |
| **Thời điểm** | Lúc em hỏi. |
| **Học sinh** | Họ tên và lớp. Bấm tên em để chỉ xem các lượt của em đó; bấm **Xem tất cả →** để bỏ lọc. |
| **Câu** | Số câu trong đề và **mã dạng** (ví dụ `L10_C1_B2_VD020_SA_A`), cho biết câu sinh từ dạng nào trong ngân hàng. |
| **Em hỏi** | Nguyên văn câu em gõ (ví dụ “Giảng lại”). |
| **AI trả lời** | Nguyên văn câu trả lời. Nếu AI không trả lời, ô này ghi lí do: từ chối vì hỏi ngoài câu đang xem, em đã hết lượt, chưa bật AI, hoặc lỗi gọi mô hình. Các trường hợp đó em vẫn xem được lời giải chuẩn. |
| **Đáp án Python** | Đáp án chuẩn của câu. Dòng nhỏ **✓ có nhắc lại đáp án chuẩn**: câu trả lời của AI có nêu đúng đáp án này. **— không nhắc đáp án**: bình thường nếu em chỉ hỏi về một bước. |
| **Lượt** | Số lượt hỏi của em trong ngày (mặc định 30, tính chung hỏi thầy/cô AI và hỏi trong khung chat). Nhập số mới rồi bấm **Đặt** để nâng hoặc giảm; chỉ có hiệu lực trong hôm nay. |

#### Cách kiểm tra một lượt hỏi đáp

1. Đọc cột **AI trả lời** cạnh cột **Đáp án Python**: kết luận cuối của AI phải trùng đáp án Python.
2. Soát các bước: số liệu AI dùng phải đúng số liệu của câu đó (ví dụ: 35 học sinh, 14 em không tham gia, nên n(A ∪ B) = 21) và cách làm phải trong chương trình đã học.
3. Nếu AI giảng sai: nhắc em đối chiếu **lời giải chuẩn** (luôn hiện ngay cạnh câu trả lời của AI trên trang của em), và gửi **mã dạng** ở cột Câu cho quản trị (nganhangdetoanchv@gmail.com) để xem lại.
4. Thấy một em hỏi nhiều lần về cùng một câu hoặc một dạng: bấm tên em để xem hết các lượt, biết em đang vướng ở đâu.

**Nút 🔌 Kiểm tra kết nối n8n**: gửi một phép thử sang AI, không tốn lượt hỏi của học sinh nào. Kết quả **✅ Hoạt động đúng** là gia sư AI đang chạy.

Nếu báo một trong ba lỗi **❌ Không gọi được webhook**, **❌ n8n chưa nạp câu lệnh hệ thống**, **⚠️ Chưa bật AI** thì học sinh tạm thời chỉ xem được lời giải chuẩn; báo quản trị.

Trong nhật kí, công thức hiện ở dạng mã LaTeX (có dấu đô la bao quanh), đó là chữ AI gửi về, không phải lỗi.

### 3.7. Gửi dạng toán vào ngân hàng chung (Giáo viên → Gửi dạng)

Thầy/cô có bài toán hay muốn đưa vào ngân hàng chung: nhờ **Gemini** viết thành hàm Python đúng chuẩn ngân hàng (web chép sẵn lời nhắn), rồi gửi lên web. Quản trị chạy thử, duyệt rồi mới đưa vào ngân hàng; sau đó câu được Python tự sinh với số liệu mới mỗi lần ra đề. Web không chạy code thầy/cô gửi và không tốn lượt AI nào của web.

#### Bước 1. Nhờ Gemini viết code

1. Đăng nhập tài khoản giáo viên, vào **Giáo viên** → **Gửi dạng**. Chọn bài học, loại câu và dán đề bài. Mỗi lần một bài toán.
2. Bấm **Chép lời nhắn và mở Gemini**. Trong Gemini, dán vào ô chat (đề là ảnh thì đính kèm thêm ảnh) rồi gửi. Cần đăng nhập tài khoản Google.
3. Gemini trả về hai phần: **PHIẾU GỬI DUYỆT** (tên hàm, đơn vị kiến thức, dạng mới hay biến thể, bối cảnh, có ngoài yêu cầu cần đạt không) và **code Python**. Thường có cả bản trắc nghiệm (MC) và trả lời ngắn (SA) của cùng dạng.
4. Đọc phiếu: đơn vị kiến thức phải đúng bài, đúng mức độ. Thấy chưa đúng thì nói lại với Gemini (ví dụ “bài này thuộc Bài 6, mức Hiểu”) để Gemini sửa.

#### Bước 2. Gửi lên web

1. Chép cả câu trả lời của Gemini, dán vào ô 1 ở Bước 2 của trang Gửi dạng: web tự tách code xuống ô 2.
2. Xem lại phiếu và code (có phiếu mẫu, code mẫu để đối chiếu), rồi bấm **Gửi duyệt**.
3. Gửi được: trang báo **✅ Đã gửi bài … Bài đang chờ duyệt**. Web chưa nhận: trang hiện **❌ Code chưa đúng chuẩn ngân hàng** kèm danh sách lỗi (ví dụ tên hàm sai chuẩn ID, thiếu socau, gọi hàm sai tham số). Thầy/cô **chép nguyên các dòng lỗi gửi lại Gemini**, Gemini sửa xong thì dán code mới và gửi lại; nội dung đã dán vẫn giữ nguyên trên trang.

#### Bước 3. Theo dõi kết quả

| Trạng thái | Nghĩa là |
| --- | --- |
| Chờ duyệt | Quản trị chưa xem. Không cần gửi lại. |
| Đã duyệt | Bài đã vào ngân hàng chung. Lời nhắn thường ghi mã ID cuối cùng của câu. |
| Trả lại | Chưa dùng được. Đọc **lời nhắn của người duyệt**, đưa lời nhắn đó cho Gemini sửa, rồi gửi bài mới. |

Bảng **Bài thầy/cô đã gửi** ở cuối trang Gửi dạng ghi lúc gửi, các hàm, trạng thái và lời nhắn của từng bài. Mỗi thầy/cô gửi tối đa 30 bài mỗi ngày.

### 3.8. Chat AI (Giáo viên → Chat AI)

Giáo viên cũng có thể tạo đề, chat với AI (giống tính năng của học sinh, xem phần 4).

Để quay lại, bấm **Khu vực giáo viên** ở góc dưới bên trái.

![Trang Chat AI của giáo viên](hinh_huong_dan/06_chat_ai_giao_vien.webp)

## 4. Dành cho học sinh

Học sinh làm mọi việc trong trang **Chat AI**: tạo đề, làm bài trên web, xem điểm và lời giải ngay, hỏi lại câu chưa hiểu, rồi luyện tiếp.

Thanh bên trái có thêm **Đánh giá học lực** (em đang yếu phần nào) và **Bài được giao** (bài thầy/cô giao cho lớp).

![Vòng học của học sinh: tạo đề, làm bài, nộp bài, xem lời giải](hinh_huong_dan/07_vong_hoc.webp)

### 4.1. Tạo đề

1. Bấm **📝 Tạo đề mới**, chọn **Lớp**, **Loại kiểm tra**, **Chương**; **Số câu** để trống là theo chuẩn.
2. Hoặc gõ yêu cầu bình thường, ví dụ: *“Cho em đề 15 phút chương 2 lớp 10”*. AI hiểu yêu cầu và lấy đề từ ngân hàng, không tự nghĩ ra đề.
3. Mức luyện tập do em tự chọn: **Đúng chương trình** / **Nâng cao thêm**.
4. Muốn có bản tiếng Anh thì tích **Kèm bản tiếng Anh** trước khi tạo (hiện có Lớp 10, Chương 1–9).
5. Muốn học lí thuyết: làm một đề của chương đó, rồi hỏi thầy/cô AI về câu trong đề để được giảng lí thuyết của câu.
6. Đề tạo xong có nút **📄 Tải file** (PDF) và liên kết **Làm bài trực tiếp trên web**.

![Tạo đề trong trang Chat AI](hinh_huong_dan/08_tao_de_chat.webp)

### 4.2. Làm bài và xem kết quả

1. Bấm **Làm bài trực tiếp trên web**, hoặc vào **Bài được giao** → **Làm bài**. Làm các câu trắc nghiệm, Đúng/Sai, trả lời ngắn.
2. Trên đầu trang có **đồng hồ đếm ngược** luôn hiện. Thời gian do thầy/cô đặt khi giao bài; nếu không đặt thì bài hệ số 1 là **45 phút**, bài hệ số 2–3 và đề chẩn đoán là **90 phút**. Còn **5 phút** đồng hồ chuyển đỏ và nhấp nháy; **hết giờ hệ thống tự nộp**. Tải lại trang hay đóng tab không làm đổi giờ. Bài tự luyện cũng đếm ngược như vậy.
3. Làm xong sớm thì bấm **Nộp bài** bất cứ lúc nào; không cần chờ hết giờ.
4. Bấm **Nộp bài**: có điểm ngay, kèm đáp án và **lời giải chuẩn của thầy/cô** từng câu.
5. Phần tự luận (nếu có) em làm ra giấy và nộp cho thầy/cô như bình thường.
6. **Làm lại khi còn lượt**:
    - Lượt trước **đã nộp** (em bấm nộp, hoặc hết giờ web tự nộp): lượt mới có đủ thời gian gốc.
    - Lượt trước **chưa nộp** (mất mạng, thoát giữa chừng): lượt mới có **thời gian còn lại + 5 phút** để em đánh dấu lại các câu đã làm, không vượt thời gian gốc. Mỗi lượt dở chỉ được cộng 5 phút một lần.
    - Bài được giao: điểm lấy lần cao nhất hoặc lần cuối, theo cách thầy/cô đã chọn.
7. Nếu lớp đã nối Classroom, đề, bài giải và điểm tự đăng lên Google Classroom của em.
8. Bài đang làm **tự lưu trong máy**; mất mạng lúc nộp thì có mạng lại sẽ tự nộp (xem mục 5.4).

![Trang làm bài có đồng hồ đếm ngược](hinh_huong_dan/lam_bai_dong_ho.webp)

![Trang kết quả sau khi nộp bài](hinh_huong_dan/09_ket_qua.webp)

### 4.3. Hỏi gia sư AI

- Câu nào chưa hiểu, bấm **💬 Hỏi thầy/cô AI về câu này** và gõ câu hỏi. AI chỉ giảng lại theo đáp án và lời giải có sẵn; lời giải chuẩn luôn hiện ngay bên cạnh để em đối chiếu.
- Với các chương Lớp 10 đã học, mục **📚 Tài liệu lí thuyết thầy/cô đã dùng** chỉ đúng chỗ cần học lại. Khi trang đang ở **English**, tài liệu hiện bản tiếng Anh (chương nào chưa có bản Anh thì hiện bản Việt).
- Mỗi em có **30 lượt hỏi mỗi ngày**, tính chung hỏi thầy/cô AI và hỏi trong khung chat. Tạo đề bằng nút và làm bài không tính lượt.
- Chỉ hỏi được AI khi đã **đồng ý chia sẻ kết quả**. Muốn bật thì vào **Cài đặt tài khoản**.
- Bấm **🔄 Làm đề khác cùng cấu trúc** để có đề mới cùng dạng, khác số liệu.
- Bấm **💬 Hỏi lại đề cũ** để mở lại đề đã làm; gõ *“cho tôi lời giải”* để nhận file lời giải của đề vừa tạo.

![Hỏi gia sư AI về một câu](hinh_huong_dan/10_hoi_gia_su.webp)

![Nút Làm đề khác cùng cấu trúc](hinh_huong_dan/11_lam_de_khac.webp)

### 4.4. Xem học lực và luyện tập phần còn yếu

- Nộp bài xong, mục **Em cần ôn thêm phần nào?** cho biết em yếu chương, bài, đơn vị kiến thức nào. Bấm **📚 Luyện tập tiếp** để web chọn câu đúng phần đó.
- **❓ Hỏi thêm**: AI giải thích lại nhận xét, 3 lượt mỗi ngày.
- **Đánh giá học lực**: web xếp kết quả của em theo chương, bài, đơn vị kiến thức: **Yếu**, **Cần củng cố**, **Vững**. Mỗi đơn vị cần ít nhất 3 câu mới kết luận.
- Bấm **📖 Ôn lý thuyết** để đọc lại phần đó; bấm **Luyện tập chương này** hoặc **Luyện tập tất cả các chương** để có đề 20 câu đúng phần em còn yếu.
- Mỗi em tạo được 3 đề luyện tập mỗi ngày. Web chọn câu theo quy tắc cố định, không dùng AI. Đề luyện tập cũng có đồng hồ đếm ngược.

## 5. Cài ứng dụng trên điện thoại và máy tính

Ngân Hàng Đề AI cài được như một ứng dụng, **không cần vào CH Play hay App Store**. Sau khi cài, màn hình có biểu tượng **Đề AI**; bấm vào là mở toàn màn hình, vào thẳng trang Chat AI. Ứng dụng luôn là bản mới nhất của website, không phải cập nhật.

### 5.1. Android (Chrome)

1. Mở **Chrome**, vào **nganhangdechv.tech** và đăng nhập.
2. Bấm dấu **⋮** ở góc trên bên phải → chọn **Cài đặt ứng dụng** (máy cũ ghi **Thêm vào màn hình chính**).
3. Bấm **Cài đặt**. Biểu tượng **Đề AI** hiện trên màn hình chính.

### 5.2. iPhone, iPad (Safari)

1. Mở **Safari**, vào **nganhangdechv.tech**. Chrome trên iPhone không cài được.
2. Bấm nút **Chia sẻ** (ô vuông có mũi tên lên, ở cạnh dưới màn hình).
3. Kéo xuống, chọn **Thêm vào MH chính** → bấm **Thêm**.

### 5.3. Máy tính

1. Mở **nganhangdechv.tech** bằng Chrome hoặc Edge.
2. Bấm biểu tượng **màn hình có mũi tên** ở cuối thanh địa chỉ → **Cài đặt**. Nếu không thấy: bấm **⋮** → **Truyền, lưu và chia sẻ** → **Cài đặt trang dưới dạng ứng dụng**.
3. Ứng dụng mở thành cửa sổ riêng, có biểu tượng trên thanh tác vụ (Windows) hoặc Dock (Mac). Với Safari trên Mac: menu **Tệp** → **Thêm vào Dock**.

### 5.4. Khi mạng yếu hoặc mất mạng

- **Bài đang làm tự lưu trong máy** sau mỗi lần chọn hoặc gõ đáp án. Lỡ tải lại trang, tắt trình duyệt, mở lại vẫn còn bài, trang báo **💾 Đã khôi phục bài em đang làm dở**.
- **Mất mạng lúc bấm Nộp bài**: bài được giữ lại, trang báo **📶 Mất mạng … có mạng lại sẽ tự nộp**. Em không cần làm lại, chỉ cần **không đóng trang**; có mạng là bài tự nộp và hiện điểm.
- Đề đã mở khi có mạng thì lúc mất mạng vẫn mở lại được. Trang khác hiện thông báo **Mất kết nối** kèm nút **Thử lại**.
- Vẫn cần mạng: lần đầu mở một đề, chấm điểm, chat, tạo đề, hỏi gia sư AI, tải file.

## 6. Lưu ý và câu hỏi thường gặp

| Tình huống | Cách xử lý |
| --- | --- |
| Ra đề Lớp 12 báo thiếu câu | Lớp 12 mới có 24/115 dạng. Bật **Chế độ nháp** để vẫn ra đề với dòng [THIẾU CÂU HỎI], hoặc giảm số câu ô đó. |
| Đề tiếng Anh có dòng [MISSING] | Chương đó chưa có bản tiếng Anh (hiện có Lớp 10, Chương 1–9). |
| Trang đang ở English mà đề vẫn hiện tiếng Việt | Đề đó không tích Kèm bản tiếng Anh khi tạo. Tạo đề mới có tích, hoặc bấm Làm đề khác và tích ô này. |
| Hết lượt hỏi gia sư AI | Em vẫn xem được lời giải chuẩn, vẫn tạo đề bằng nút và làm bài; lượt được cấp lại ngày hôm sau. |
| Phần hỏi thầy/cô AI bị khoá | Em chưa đồng ý chia sẻ kết quả bài làm. Vào **Cài đặt tài khoản**, tích ô đồng ý rồi lưu. |
| AI từ chối trả lời | Câu hỏi nằm ngoài câu đang xem. Hỏi đúng về câu đó hoặc bước giải trong câu đó. |
| Không tải được file đề cũ | File được dọn sau 10 ngày (.tex sau 1 ngày). Tạo lại đề hoặc tải về máy ngay sau khi tạo. |
| Hết giờ mà em chưa làm xong | Web tự nộp phần em đã làm và chấm ngay. Nếu bài còn lượt, em vào làm lại với đủ thời gian gốc. |
| Vì sao thời gian làm lại không bằng lần đầu | Vì lượt trước em chưa nộp. Lượt mới chỉ có thời gian còn lại của lượt đó cộng 5 phút, không vượt thời gian gốc. Lượt trước đã nộp thì lượt mới có đủ thời gian gốc. |
| Bài được giao báo đã hết thời gian làm bài | Thầy/cô đã khoá bài, nên em không vào làm và không mở đề được nữa. Cần làm lại thì xin thầy/cô mở khoá. |
| Dữ liệu cũ có bị xoá không | Mỗi đêm hệ thống dọn dữ liệu cũ: nội dung chat sau 10 ngày; hỏi đáp gia sư AI sau 30 ngày; lượt làm bài sau 30 ngày; điểm và bài giao sau khoảng 6 tháng (hết học kì); bộ đếm lượt hỏi của các ngày trước. Danh sách lớp không bị xoá. Cần giữ lâu hơn thì tải hoặc ghi lại trước khi hết hạn. |
| Chọn nhầm vai trò Học sinh / Giáo viên | Vai trò chọn một lần; báo giáo viên phụ trách để đổi lại. |
| Không thấy mục Cài đặt ứng dụng | Tải lại trang 1–2 lần. iPhone phải dùng **Safari**. Mở link trong Zalo, Facebook, Messenger thì không cài được: mở bằng Chrome hoặc Safari. |
| Mất mạng khi đang làm bài | Cứ làm tiếp và bấm **Nộp bài**: bài lưu trong máy, có mạng lại sẽ tự nộp. Không đóng trang cho đến khi hiện điểm. |
| Gửi dạng báo Code chưa đúng chuẩn ngân hàng | Chép nguyên các dòng lỗi trên trang gửi lại **Gemini**, Gemini sửa xong thì dán code mới và bấm lại **Gửi duyệt**. |
| Bài gửi bị Trả lại | Đọc lời nhắn của người duyệt ở bảng cuối trang Gửi dạng, nhờ Gemini sửa theo lời nhắn rồi gửi bài mới. |

Chấm câu tự luận bằng ảnh đang xây dựng, chưa dùng được: em làm ra giấy và nộp cho thầy/cô.

Cần hỗ trợ thêm?

Cô Mai Hà Lan · nganhangdetoanchv@gmail.com
