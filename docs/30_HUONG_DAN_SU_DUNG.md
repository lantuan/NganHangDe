# 30. HƯỚNG DẪN SỬ DỤNG NGÂN HÀNG ĐỀ AI

Bản cập nhật 22/11/2026 (nội dung theo "Hướng dẫn sử dụng Ngân Hàng Đề AI-1.docx") · Tác giả: Mai Hà Lan

> **Bản trên web:** trang công khai `/huong-dan` (template `app/templates/huong_dan.html`, route `app/routers/home.py`),
> có tab ở trang chủ, khu giáo viên và thanh bên trang Chat. Sửa nội dung thì sửa CẢ hai nơi: tệp này và template,
> rồi dịch đoạn mới vào `data/i18n/en_ui.json` (`python3 scripts/i18n_trich_chuoi.py --chua-dich`).
> Ảnh minh hoạ: `app/static/images/huong_dan/*.webp` (bản web) và `docs/hinh_huong_dan/*.webp` (bản GitHub), cùng tên tệp.
> Ảnh có tên học sinh thật phải che tên trước khi đẩy lên (ảnh 05 đã che).
> Mã mời giáo viên KHÔNG ghi ở đây và KHÔNG ghi trên trang web (xem docs/21, mục "Quên mã mời thì tìm ở đâu").

## 1. Giới thiệu

Ngân Hàng Đề AI là website luyện đề và ra đề Toán THPT. Đề, đáp án và lời giải được sinh bằng Python từ ngân hàng câu hỏi do giáo viên biên soạn; AI chỉ hiểu yêu cầu, giảng lại lời giải và không tự tính đáp án.

- **Tác giả:** cô Mai Hà Lan, Trường THPT Chuyên Hùng Vương, tỉnh Gia Lai.
- **Đối tượng:** học sinh luyện đề, làm bài trực tuyến; giáo viên ra đề nhiều mã, tải file, giao bài qua Google Classroom.
- **Song ngữ:** nút Tiếng Việt | English ở góc phải trên. Ngân hàng tiếng Anh hiện có Lớp 10, Chương 1–4.

| Nội dung ngân hàng (22/10/2026) | Số lượng |
| --- | --- |
| Dạng câu đã có hàm sinh | 1.113 / 1.204 dạng khai báo |
| Lớp 10 · Lớp 11 | đủ 100% dạng |
| Lớp 12 | 24 / 115 dạng, đang bổ sung |
| Yêu cầu cần đạt (YCCĐ) bám theo | 382 |
| Loại câu | Trắc nghiệm, Đúng/Sai, Trả lời ngắn, Tự luận |

> **Khuyến nghị khi tạo đề.** Ngân hàng đề hiện chưa đủ lớn, số lượng câu hỏi còn hạn chế. Để có trải nghiệm tốt nhất, nên tạo đề:
> - **Lớp 10.**
> - Loại bài kiểm tra **Kiểm tra thường xuyên**: chọn Chương 1, 2 hoặc 3.
> - Hoặc loại bài kiểm tra **Giữa kỳ 1**.

![Trang chủ](hinh_huong_dan/01_trang_chu.webp)

## 2. Truy cập và đăng nhập

Mở trình duyệt (máy tính hoặc điện thoại) và vào **nganhangdechv.tech** (trên web có mã QR để mở bằng điện thoại). Mọi tính năng đều cần đăng nhập. Có thể cài web thành ứng dụng trên điện thoại hoặc máy tính (xem mục 5).

**Học sinh**

1. Bấm **Đăng ký** → chọn **Học sinh**, điền họ tên, email, mật khẩu; hoặc bấm **Đăng ký bằng Google**.
2. Lần đầu vào, chọn **lớp Toán** em đang học. Chọn nhầm thì quay lại trang Chọn lớp để đổi.
3. Nếu lớp đã nối Google Classroom, trang tiếp theo hiện **mã lớp**: mở Classroom bằng đúng tài khoản Google của em → bấm **+** → **Tham gia lớp học** → nhập mã. Bước này có thể bỏ qua.

**Giáo viên**

1. Bấm **Đăng ký** → chọn **Giáo viên**. Nên dùng đúng Gmail đang dùng cho Google Classroom.
2. Nhập **mã mời giáo viên** do quản trị cấp (xin mã qua email nganhangdetoanchv@gmail.com).
3. Đăng nhập xong, hệ thống mở **Khu làm việc giáo viên** (đường dẫn /gv).

Quên mật khẩu: bấm **Quên mật khẩu?** ở trang Đăng nhập. Tích **Ghi nhớ đăng nhập** để giữ đăng nhập 7 ngày trên máy đó.

![Trang tạo tài khoản, chọn Học sinh / Giáo viên](hinh_huong_dan/02_dang_ky.webp)

## 3. Dành cho giáo viên

Khu giáo viên có thanh điều hướng: **Trang chính · Ra đề · Đề đã tạo · Lớp · Thống kê · Gia sư AI · Gửi dạng · Chat AI · Hướng dẫn**. Nút Việt/Anh nằm dưới thanh tài khoản.

### 3.1. Ra đề kiểm tra (mục Ra đề)

1. Nhập **Tiêu đề đề thi**, chọn **Lớp** và **Số mã đề**. Nhiều mã đề cùng cấu trúc, cùng đơn vị kiến thức, chỉ khác số liệu.
2. Chọn **Loại bài kiểm tra** (thường xuyên, giữa kì, cuối kì). Kiểm tra thường xuyên thì chọn thêm **Chương**; chương chưa có ngân hàng sẽ được ghi chú.
3. Chọn **Phạm vi câu hỏi**: chỉ theo YCCĐ của Bộ, hoặc cho thêm câu luyện tập (câu ngoài YCCĐ vào đề sẽ được ghi chú để thầy/cô giữ hoặc thay).
4. Ma trận mức độ (chọn một trong ba cách):
    - Không tích gì: dùng bảng ma trận mặc định của loại bài kiểm tra.
    - **Tự đặt ma trận mức độ**: nhập số câu và tỉ lệ NB / TH / VD / VDC cho trắc nghiệm, trả lời ngắn, tự luận; mỗi hàng phải đủ 100%. Câu Đúng/Sai giữ cấu trúc 4 ý.
    - **Đặt số câu cụ thể theo bài**: điền bảng giống ma trận đề của Bộ; số nhỏ dưới mỗi ô là số hàm sinh câu có sẵn, ô gạch ngang là chưa có. Tỉ lệ % điểm tự tính.
5. Tùy chọn: **Chế độ nháp** (thiếu câu thì chèn dòng [THIẾU CÂU HỎI] thay vì báo lỗi) và **Tạo kèm đề tiếng Anh tương ứng** (cùng câu, cùng số liệu, cùng thứ tự).
6. Bấm **Tạo đề** một lần và chờ khoảng 30–60 giây cho mỗi mã đề (hệ thống biên dịch LaTeX ra PDF). Không bấm lại nhiều lần.

![Mục Ra đề: bảng đặt số câu cụ thể theo bài](hinh_huong_dan/03_ra_de.webp)

### 3.2. Tải đề (mục Đề đã tạo)

Mỗi đề có các liên kết tải: **PDF đề · PDF lời giải · Word đề · Word lời giải · .tex**. Đề có tích tiếng Anh thì có thêm hàng *Tiếng Anh* cùng 5 loại tệp.

- Tích **Tải kèm bản tiếng Anh** để nhận một tệp .zip có cả bản Việt và bản Anh.
- Tệp .tex tải về là bản có lời giải; muốn bản đề thì đổi `[loigiai]` thành `[dethi]` ở dòng `\usepackage{ex_test}`.
- Tệp PDF và Word được dọn sau 10 ngày, .tex sau 1 ngày: cần giữ lâu thì tải về máy.

![Mục Đề đã tạo](hinh_huong_dan/04_de_da_tao.webp)

### 3.3. Giao bài và theo dõi lớp

- **Lớp**: bấm **Lấy mã** để nhận mã lớp Google Classroom phát cho học sinh; **Mở lớp** để vào thẳng lớp trên Classroom. Tài khoản chưa kết nối Classroom thì bấm **Kết nối ngay** ở Trang chính.
- Khi học sinh nộp bài trên web, đề, lời giải và điểm tự đăng lên Google Classroom của lớp.
- **Thống kê**: điểm trung bình và những chương, bài học sinh hay sai, lọc theo khối, lớp, từng em (đang phát triển).
- **Gia sư AI**: nhật kí mọi lượt học sinh hỏi AI, đặt cạnh đáp án Python để thầy/cô đối chiếu xem AI có nói lệch không. Mặc định 20 lượt/em/ngày; có thể nâng riêng cho một em trong ngày. Cách kiểm tra: xem mục 3.4.

### 3.4. Kiểm tra hỏi đáp của AI (mục Gia sư AI)

Mỗi lần học sinh bấm **💬 Hỏi thầy/cô AI về câu này**, câu hỏi của em và câu trả lời của AI được lưu **nguyên văn**, kèm **đáp án chuẩn do Python tính sẵn**. Thầy/cô bấm **Gia sư AI** trên thanh điều hướng để xem 200 lượt hỏi mới nhất, đối chiếu xem AI có giảng lệch không.

![Mục Gia sư AI: nhật kí hỏi đáp (tên học sinh đã che)](hinh_huong_dan/05_gia_su_ai.webp)

| Cột | Ý nghĩa, cách dùng |
| --- | --- |
| **Thời điểm** | Lúc em hỏi. |
| **Học sinh** | Họ tên và lớp. Bấm tên em để chỉ xem các lượt của em đó; bấm **Xem tất cả →** để bỏ lọc. |
| **Câu** | Số câu trong đề và **mã dạng** (ví dụ L10_C1_B2_VD020_SA_A), cho biết câu sinh từ dạng nào trong ngân hàng. |
| **Em hỏi** | Nguyên văn câu em gõ (ví dụ "Giảng lại"). |
| **AI trả lời** | Nguyên văn câu trả lời. Nếu AI không trả lời, ô này ghi lí do: từ chối vì hỏi ngoài câu đang xem, em đã hết lượt, chưa bật AI, hoặc lỗi gọi mô hình. Các trường hợp đó em vẫn xem được lời giải chuẩn. |
| **Đáp án Python** | Đáp án chuẩn của câu. Dòng nhỏ **✓ có nhắc lại đáp án chuẩn**: câu trả lời của AI có nêu đúng đáp án này. **— không nhắc đáp án**: bình thường nếu em chỉ hỏi về một bước. |
| **Lượt** | Số lượt hỏi của em trong ngày (mặc định 20). Nhập số mới rồi bấm **Đặt** để nâng hoặc giảm; chỉ có hiệu lực trong hôm nay. |

**Cách kiểm tra một lượt hỏi đáp**

1. Đọc cột **AI trả lời** cạnh cột **Đáp án Python**: kết luận cuối của AI phải trùng đáp án Python.
2. Soát các bước: số liệu AI dùng phải đúng số liệu của câu đó (ví dụ: 35 học sinh, 14 em không tham gia, nên n(A ∪ B) = 21) và cách làm phải trong chương trình đã học.
3. Nếu AI giảng sai: nhắc em đối chiếu **lời giải chuẩn** (luôn hiện ngay cạnh câu trả lời của AI trên trang của em), và gửi **mã dạng** ở cột Câu cho quản trị (nganhangdetoanchv@gmail.com) để xem lại.
4. Thấy một em hỏi nhiều lần về cùng một câu hoặc một dạng: bấm tên em để xem hết các lượt, biết em đang vướng ở đâu.

**Nút 🔌 Kiểm tra kết nối n8n**: gửi một phép thử sang AI, không tốn lượt hỏi của học sinh nào. Kết quả **✅ Hoạt động đúng** là gia sư AI đang chạy. Nếu báo một trong ba lỗi **❌ Không gọi được webhook**, **❌ n8n chưa nạp câu lệnh hệ thống**, **⚠️ Chưa bật AI** thì học sinh tạm thời chỉ xem được lời giải chuẩn; báo quản trị.

Lưu ý: trong nhật kí, công thức hiện ở dạng mã LaTeX (ví dụ `$35$`, `$n(A \cup B) = 21$`), đó là chữ AI gửi về, không phải lỗi.

### 3.5. Gửi dạng toán vào ngân hàng chung (mục Gửi dạng)

Thầy/cô có bài toán hay muốn đưa vào ngân hàng chung: nhờ **Gemini** viết thành hàm Python đúng chuẩn ngân hàng (web chép sẵn lời nhắn), rồi gửi lên web. Quản trị chạy thử, duyệt rồi mới đưa vào ngân hàng; sau đó câu được Python tự sinh với số liệu mới mỗi lần ra đề. Web không chạy code thầy/cô gửi và không tốn lượt AI nào của web.

**Bước 1. Nhờ Gemini viết code**

1. Đăng nhập tài khoản giáo viên, vào **Giáo viên** → **Gửi dạng**. Chọn bài học, loại câu và dán đề bài. Mỗi lần một bài toán.
2. Bấm **Chép lời nhắn và mở Gemini**. Trong Gemini, dán vào ô chat (đề là ảnh thì đính kèm thêm ảnh) rồi gửi. Cần đăng nhập tài khoản Google.
3. Gemini trả về hai phần: **PHIẾU GỬI DUYỆT** (tên hàm, đơn vị kiến thức, dạng mới hay biến thể, bối cảnh, có ngoài yêu cầu cần đạt không) và **code Python**. Thường có cả bản trắc nghiệm (MC) và trả lời ngắn (SA) của cùng dạng.
4. Đọc phiếu: đơn vị kiến thức phải đúng bài, đúng mức độ. Thấy chưa đúng thì nói lại với Gemini (ví dụ "bài này thuộc Bài 6, mức Hiểu") để Gemini sửa.

**Bước 2. Gửi lên web**

1. Chép cả câu trả lời của Gemini, dán vào ô 1 ở Bước 2 của trang Gửi dạng: web tự tách code xuống ô 2.
2. Xem lại phiếu và code (có phiếu mẫu, code mẫu để đối chiếu), rồi bấm **Gửi duyệt**.
3. Gửi được: trang báo **✅ Đã gửi bài ... Bài đang chờ duyệt**. Web chưa nhận: trang hiện **❌ Code chưa đúng chuẩn ngân hàng** kèm danh sách lỗi (ví dụ tên hàm sai chuẩn ID, thiếu socau, gọi hàm sai tham số). Thầy/cô **chép nguyên các dòng lỗi gửi lại Gemini**, Gemini sửa xong thì dán code mới và gửi lại; nội dung đã dán vẫn giữ nguyên trên trang.

**Bước 3. Theo dõi kết quả**

| Trạng thái | Nghĩa là |
| --- | --- |
| **Chờ duyệt** | Quản trị chưa xem. Không cần gửi lại. |
| **Đã duyệt** | Bài đã vào ngân hàng chung. Lời nhắn thường ghi mã ID cuối cùng của câu. |
| **Trả lại** | Chưa dùng được. Đọc **lời nhắn của người duyệt**, đưa lời nhắn đó cho Gemini sửa, rồi gửi bài mới. |

Bảng **Bài thầy/cô đã gửi** ở cuối trang Gửi dạng ghi lúc gửi, các hàm, trạng thái và lời nhắn của từng bài. Mỗi thầy/cô gửi tối đa 30 bài mỗi ngày.

### 3.6. Chat AI

Giáo viên cũng có thể tạo đề, chat với AI (giống tính năng của học sinh, xem phần 4). Để quay trở lại **Khu giáo viên**, bấm **Khu giáo viên** ở góc dưới bên trái.

![Trang Chat AI của giáo viên](hinh_huong_dan/06_chat_ai_giao_vien.webp)

## 4. Dành cho học sinh

Học sinh làm mọi việc trong trang **Chat AI**: tạo đề, làm bài trên web, xem điểm và lời giải ngay, hỏi lại câu chưa hiểu, rồi luyện tiếp đề cùng cấu trúc.

![Vòng học của học sinh: 4 bước, quay lại với đề mới](hinh_huong_dan/07_vong_hoc.webp)

### 4.1. Tạo đề

1. Bấm **📝 Tạo đề mới**, chọn **Lớp**, **Loại kiểm tra**, **Chương**; **Số câu** để trống là theo chuẩn.
2. Hoặc gõ yêu cầu bình thường, ví dụ: *“Cho em đề 15 phút chương 2 lớp 10”*. AI hiểu yêu cầu và lấy đề từ ngân hàng, không tự nghĩ ra đề.
3. Mức luyện tập do em tự chọn: **Đúng chương trình** hoặc **Nâng cao thêm**.
4. Muốn có bản tiếng Anh thì tích **Kèm bản tiếng Anh** trước khi tạo (hiện có Lớp 10, Chương 1–4).
5. Đề tạo xong có nút **📄 Tải file** (PDF) và liên kết **Làm bài trực tiếp trên web**.

![Tạo đề trong trang Chat AI](hinh_huong_dan/08_tao_de_chat.webp)

### 4.2. Làm bài và xem kết quả

1. Bấm **Làm bài trực tiếp trên web**, làm các câu trắc nghiệm, Đúng/Sai, trả lời ngắn.
2. Bấm **Nộp bài**: có điểm ngay, kèm đáp án và **lời giải chuẩn của thầy/cô** từng câu.
3. Phần tự luận (nếu có) em làm ra giấy và nộp cho thầy/cô như bình thường.
4. Nếu lớp đã nối Classroom, đề, bài giải và điểm tự đăng lên Google Classroom của em.
5. Bài đang làm **tự lưu trong máy**; mất mạng lúc nộp thì có mạng lại sẽ tự nộp (xem mục 5.4).

![Trang kết quả sau khi nộp bài](hinh_huong_dan/09_ket_qua.webp)

### 4.3. Hỏi gia sư AI và luyện tiếp

- Câu nào chưa hiểu, bấm **💬 Hỏi thầy/cô AI về câu này** và gõ câu hỏi. AI chỉ giảng lại theo đáp án và lời giải có sẵn; lời giải chuẩn luôn hiện ngay bên cạnh để em đối chiếu.
- Với các chương Lớp 10 đã học, mục **📚 Tài liệu lí thuyết thầy/cô đã dùng** chỉ đúng chỗ cần học lại.
- Mỗi em có 20 lượt hỏi mỗi ngày.
- Bấm **🔄 Làm đề khác cùng cấu trúc** để có đề mới cùng dạng, khác số liệu.
- Bấm **💬 Hỏi lại đề cũ** để mở lại đề đã làm; gõ *“cho tôi lời giải”* để nhận file lời giải của đề vừa tạo.

![Hỏi gia sư AI về một câu](hinh_huong_dan/10_hoi_gia_su.webp)

![Làm đề khác cùng cấu trúc](hinh_huong_dan/11_lam_de_khac.webp)

## 5. Cài ứng dụng trên điện thoại và máy tính

Ngân Hàng Đề AI cài được như một ứng dụng, **không cần vào CH Play hay App Store**. Sau khi cài, màn hình có biểu tượng **Đề AI**; bấm vào là mở toàn màn hình, vào thẳng trang Chat AI. Ứng dụng luôn là bản mới nhất của website, không phải cập nhật.

### 5.1. Điện thoại Android (Chrome)

1. Mở **Chrome**, vào **nganhangdechv.tech** và đăng nhập.
2. Bấm dấu **⋮** ở góc trên bên phải → chọn **Cài đặt ứng dụng** (máy cũ ghi **Thêm vào màn hình chính**).
3. Bấm **Cài đặt**. Biểu tượng **Đề AI** hiện trên màn hình chính.

### 5.2. iPhone, iPad (Safari)

1. Mở **Safari**, vào **nganhangdechv.tech**. Chrome trên iPhone không cài được.
2. Bấm nút **Chia sẻ** (ô vuông có mũi tên lên, ở cạnh dưới màn hình).
3. Kéo xuống, chọn **Thêm vào MH chính** → bấm **Thêm**.

### 5.3. Máy tính (Chrome, Edge; Safari trên Mac)

1. Mở **nganhangdechv.tech** bằng Chrome hoặc Edge.
2. Bấm biểu tượng **màn hình có mũi tên** ở cuối thanh địa chỉ → **Cài đặt**. Nếu không thấy: bấm **⋮** → **Truyền, lưu và chia sẻ** → **Cài đặt trang dưới dạng ứng dụng**.
3. Ứng dụng mở thành cửa sổ riêng, có biểu tượng trên thanh tác vụ (Windows) hoặc Dock (Mac). Với Safari trên Mac: menu **Tệp** → **Thêm vào Dock**.

### 5.4. Khi mạng yếu hoặc mất mạng

- **Bài đang làm tự lưu trong máy** sau mỗi lần chọn hoặc gõ đáp án. Lỡ tải lại trang, tắt trình duyệt, mở lại vẫn còn bài, trang báo **💾 Đã khôi phục bài em đang làm dở**.
- **Mất mạng lúc bấm Nộp bài**: bài được giữ lại, trang báo **📶 Mất mạng ... có mạng lại sẽ tự nộp**. Em không cần làm lại, chỉ cần **không đóng trang**; có mạng là bài tự nộp và hiện điểm.
- Đề đã mở khi có mạng thì lúc mất mạng vẫn mở lại được. Trang khác hiện thông báo **Mất kết nối** kèm nút **Thử lại**.
- Vẫn cần mạng: lần đầu mở một đề, chấm điểm, chat, tạo đề, hỏi gia sư AI, tải file.

## 6. Lưu ý và câu hỏi thường gặp

| Tình huống | Cách xử lý |
| --- | --- |
| Ra đề Lớp 12 báo thiếu câu | Lớp 12 mới có 24/115 dạng. Bật **Chế độ nháp** để vẫn ra đề với dòng [THIẾU CÂU HỎI], hoặc giảm số câu ô đó. |
| Đề tiếng Anh có dòng [MISSING] | Chương đó chưa có bản tiếng Anh (hiện có Lớp 10, Chương 1–4). |
| Trang đang ở English mà đề vẫn hiện tiếng Việt | Đề đó không tích Kèm bản tiếng Anh khi tạo. Tạo đề mới có tích, hoặc bấm Làm đề khác và tích ô này. |
| Hết lượt hỏi gia sư AI | Em vẫn xem được lời giải chuẩn; lượt được cấp lại ngày hôm sau. |
| AI từ chối trả lời | Câu hỏi nằm ngoài câu đang xem. Hỏi đúng về câu đó hoặc bước giải trong câu đó. |
| Không tải được file đề cũ | File được dọn sau 10 ngày (.tex sau 1 ngày). Tạo lại đề hoặc tải về máy ngay sau khi tạo. |
| Chọn nhầm vai trò Học sinh / Giáo viên | Vai trò chọn một lần; báo giáo viên phụ trách để đổi lại. |
| Không thấy mục Cài đặt ứng dụng | Tải lại trang 1–2 lần. iPhone phải dùng **Safari**. Mở link trong Zalo, Facebook, Messenger thì không cài được: mở bằng Chrome hoặc Safari. |
| Mất mạng khi đang làm bài | Cứ làm tiếp và bấm **Nộp bài**: bài lưu trong máy, có mạng lại sẽ tự nộp. Không đóng trang cho đến khi hiện điểm. |
| Gửi dạng báo "Code chưa đúng chuẩn ngân hàng" | Chép nguyên các dòng lỗi trên trang gửi lại **Gemini**, Gemini sửa xong thì dán code mới và bấm lại **Gửi duyệt**. |
| Bài gửi bị "Trả lại" | Đọc lời nhắn của người duyệt ở bảng cuối trang Gửi dạng, nhờ Gemini sửa theo lời nhắn rồi gửi bài mới. |

Mục **Đánh giá học lực** và ra đề theo năng lực đang xây dựng, chưa dùng được.

**Liên hệ hỗ trợ:** cô Mai Hà Lan · nganhangdetoanchv@gmail.com · website nganhangdechv.tech
