# -*- coding: utf-8 -*-
# Mã lỗi theo ĐƠN VỊ KIẾN THỨC - chương IV lớp 11 (Quan hệ song song trong không gian, KNTT). Bổ sung SAU các mã đã có trong
# đề chẩn đoán (de_L11_C4.py, giữ nguyên số thứ tự). Mỗi mục: (loại, tên, mô tả sai gì, cách sửa). CLAUDE THEM 12/12/2026.
EXTRA = {
"048": [
 ("KN","Nhầm ký hiệu thuộc / nằm trong","Dùng ∈ giữa đường thẳng và mặt phẳng, hoặc ⊂ giữa điểm và đường thẳng.","Điểm ∈ đường thẳng, điểm ∈ mặt phẳng; đường thẳng ⊂ mặt phẳng."),
 ("KN","Cho rằng một điểm chung là đủ để đường thẳng nằm trong mặt phẳng","Kết luận d ⊂ (P) khi d chỉ có một điểm thuộc (P).","Đường thẳng có hai điểm phân biệt thuộc mặt phẳng thì nằm trong mặt phẳng đó."),
 ("KN","Không nhận ra giao của hai mặt phẳng là đường thẳng","Cho rằng hai mặt phẳng phân biệt có một điểm chung thì chỉ giao nhau tại điểm đó.","Hai mặt phẳng phân biệt có một điểm chung thì có chung một đường thẳng đi qua điểm đó (giao tuyến)."),
],
"049": [
 ("KN","Chọn ba điểm thẳng hàng để xác định mặt phẳng","Cho rằng ba điểm bất kì xác định một mặt phẳng.","Chỉ ba điểm KHÔNG thẳng hàng mới xác định duy nhất một mặt phẳng."),
 ("DK","Quên điều kiện của các cách xác định mặt phẳng","Dùng hai đường thẳng chéo nhau, hoặc điểm thuộc đường thẳng, để xác định mặt phẳng.","Điểm phải không thuộc đường thẳng; hai đường thẳng phải cắt nhau (hoặc song song). Hai đường chéo nhau không cùng nằm trong mặt phẳng nào."),
 ("TT","Đếm sai số mặt phẳng xác định bởi các điểm","Đếm cả các bộ ba điểm thẳng hàng, hoặc bỏ sót bộ ba.","Bốn điểm không đồng phẳng xác định 4 mặt phẳng (mỗi bộ ba điểm một mặt)."),
],
"050": [
 ("KN","Cho rằng hai mặt phẳng cắt nhau tại một điểm","Coi giao của hai mặt phẳng phân biệt là một điểm.","Hai mặt phẳng phân biệt hoặc song song, hoặc cắt nhau theo một đường thẳng (giao tuyến)."),
 ("TT","Kết luận giao tuyến chỉ từ một điểm chung","Chỉ ra một điểm chung của hai mặt phẳng rồi vẽ đường thẳng tuỳ ý.","Giao tuyến cần hai điểm chung phân biệt, hoặc một điểm chung và phương (song song với hai đường thẳng song song nằm trong hai mặt phẳng)."),
],
"051": [
 ("TT","Không chọn được mặt phẳng phụ chứa đường thẳng","Tìm giao điểm của d và (P) mà không dựng mặt phẳng chứa d.","Chọn mặt phẳng (Q) chứa d, tìm giao tuyến Δ của (Q) và (P); giao điểm của d và Δ (cùng thuộc (Q)) là giao điểm cần tìm."),
 ("DK","Kết luận có giao điểm khi đường thẳng song song giao tuyến","Lấy giao của d và Δ khi d // Δ.","Nếu d // Δ (trong (Q)) thì d // (P): không có giao điểm."),
],
"052": [
 ("TT","Xác định sai thiết diện","Thiếu hoặc thừa cạnh của thiết diện vì không tìm đủ giao tuyến với từng mặt của hình.","Tìm giao tuyến của mặt phẳng cắt với từng mặt của hình, nối các đoạn giao tuyến liên tiếp thành thiết diện."),
 ("TT","Chứng minh ba điểm thẳng hàng hoặc ba đường đồng quy không dùng giao tuyến","Không chỉ ra ba điểm cùng thuộc giao tuyến của hai mặt phẳng.","Chứng minh ba điểm đều là điểm chung của hai mặt phẳng phân biệt nên cùng thuộc giao tuyến."),
],
"053": [
 ("KN","Đếm sai số đỉnh, cạnh, mặt của hình chóp","Cho hình chóp đáy n cạnh có n mặt hoặc n cạnh.","Hình chóp đáy n cạnh: n + 1 đỉnh, 2n cạnh, n + 1 mặt."),
 ("KN","Nhầm hình chóp tứ giác với tứ diện","Coi tứ diện có đáy là tứ giác hoặc có 5 mặt.","Tứ diện: 4 đỉnh, 6 cạnh, 4 mặt tam giác; hình chóp tứ giác: 5 đỉnh, 8 cạnh, 5 mặt."),
],
"054": [
 ("DC","Không mô hình hoá hình ảnh thực tế bằng điểm, đường, mặt phẳng","Gọi sai vị trí tương đối của các đối tượng thực tế (dây, cột, mặt sàn).","Chuyển mỗi đối tượng thành điểm, đường thẳng hoặc mặt phẳng rồi xét quan hệ liên thuộc, cắt nhau, song song."),
 ("DC","Không dùng điều kiện ba điểm không thẳng hàng xác định mặt phẳng trong thực tế","Không giải thích được vì sao ba chân đỡ luôn tiếp xúc một mặt phẳng.","Ba điểm không thẳng hàng xác định duy nhất một mặt phẳng."),
],
"055": [
 ("KN","Cho rằng hai đường thẳng không có điểm chung thì song song","Bỏ trường hợp chéo nhau.","Không có điểm chung: song song (cùng một mặt phẳng) hoặc chéo nhau (không cùng mặt phẳng)."),
 ("TT","Đếm sai số cặp cạnh chéo nhau của hình","Đếm thiếu hoặc thừa cặp chéo nhau trong hình chóp, hình hộp.","Liệt kê từng cạnh, loại các cặp có điểm chung và các cặp song song; còn lại là cặp chéo nhau."),
],
"056": [
 ("CT","Sai tính chất bắc cầu của song song","Cho rằng hai đường cùng song song với đường thứ ba có thể cắt nhau, hoặc không cần phân biệt.","Hai đường thẳng phân biệt cùng song song với đường thẳng thứ ba thì song song với nhau."),
 ("KN","Cho rằng hai đường cùng vuông góc với đường thứ ba thì song song","Dùng tính chất của hình học phẳng trong không gian.","Trong không gian, hai đường cùng vuông góc với một đường thứ ba có thể song song, cắt nhau hoặc chéo nhau."),
],
"057": [
 ("DC","Không nhận ra các đường song song, chéo nhau trong hình ảnh thực tế","Không chỉ ra được cặp đường song song hay chéo nhau trong khung nhà, hình hộp.","Chuyển hình ảnh thành hình hộp hoặc hình chóp, gọi tên cạnh, rồi xét từng cặp theo vị trí tương đối."),
 ("TT","Không dùng giao tuyến song song để xác định đường thực tế","Không xác định được đường giao của hai mặt (tường – mái) song song với đường cho trước.","Hai mặt phẳng chứa hai đường song song, cắt nhau thì giao tuyến song song với hai đường đó."),
],
"058": [
 ("KN","Cho rằng đường thẳng song song mặt phẳng thì song song mọi đường nằm trong mặt phẳng","Suy ra a // b với mọi b ⊂ (P).","d // (P): d không có điểm chung với (P); d chỉ song song hoặc chéo nhau với các đường nằm trong (P)."),
 ("DK","Quên d // (P) nghĩa là không có điểm chung","Kết luận d // (P) khi d cắt (P) tại một điểm.","Có đúng một điểm chung: d cắt (P); không có điểm chung: d // (P); nhiều hơn một điểm chung: d ⊂ (P)."),
],
"059": [
 ("TT","Chứng minh song song bằng một mặt phẳng khác thay cho đường thẳng","Kết luận d // (P) vì d // (Q) với (Q) là mặt phẳng khác.","Phải chỉ ra đường thẳng a ⊂ (P) với d // a và d ⊄ (P) (hoặc (P) // (Q) và d ⊂ (Q))."),
],
"060": [
 ("CT","Sai tính chất giao tuyến song song","Cho rằng giao tuyến của (Q) chứa d với (P) cắt d, dù d // (P).","d // (P), (Q) chứa d, (Q) ∩ (P) = Δ ⇒ Δ // d."),
 ("CT","Sai hệ quả của hai mặt phẳng cắt nhau cùng song song với một đường","Cho rằng giao tuyến của hai mặt phẳng cắt nhau cùng song song với d thì cắt d.","Hai mặt phẳng cắt nhau cùng song song với đường thẳng d thì giao tuyến của chúng song song với d."),
 ("KN","Cho rằng qua một điểm ngoài mặt phẳng chỉ có một đường thẳng song song với mặt phẳng","Nhầm với: qua một điểm ngoài đường thẳng chỉ có một đường song song (mặt phẳng).","Qua một điểm ngoài mặt phẳng có vô số đường thẳng song song với mặt phẳng đó (chúng nằm trong một mặt phẳng song song)."),
],
"061": [
 ("DC","Không nhận ra đường thẳng song song mặt phẳng trong hình ảnh thực tế","Không chỉ ra được đường thẳng song song với mặt sàn, mặt tường trong mô hình.","Mô hình hoá thành hình hộp; đường thẳng song song mặt phẳng khi song song với một đường nằm trong mặt phẳng đó."),
 ("TT","Không dùng tính chất giao tuyến để dựng đường song song trong mặt phẳng","Không xác định được giao tuyến của mặt phẳng chứa d với mặt phẳng đã cho.","d // (P), (Q) ⊃ d thì giao tuyến của (Q) và (P) song song với d: dựng qua điểm chung đường song song với d."),
],
"062": [
 ("KN","Cho rằng hai mặt phẳng phân biệt có thể có đúng một điểm chung","Không phân biệt song song với cắt nhau.","Hai mặt phẳng phân biệt: không có điểm chung (song song) hoặc cắt nhau theo một đường thẳng."),
 ("KN","Cho rằng hai mặt phẳng cùng song song với một đường thẳng thì song song","Dùng sai tính chất bắc cầu.","Hai mặt phẳng cùng song song với một đường thẳng có thể cắt nhau. Hai mặt phẳng cùng song song với mặt phẳng thứ ba thì song song."),
],
"063": [
 ("KN","Dùng một đường thẳng song song để kết luận hai mặt phẳng song song","Chỉ ra (P) chứa một đường thẳng song song (Q) rồi kết luận (P) // (Q).","Cần hai đường thẳng CẮT NHAU trong (P) cùng song song với (Q)."),
],
"064": [
 ("KN","Cho rằng qua một điểm ngoài mặt phẳng có nhiều mặt phẳng song song với nó","Không nhớ tính duy nhất.","Qua một điểm nằm ngoài mặt phẳng có duy nhất một mặt phẳng song song với mặt phẳng đó."),
 ("KN","Cho rằng hai mặt phẳng cùng song song với mặt phẳng thứ ba thì cắt nhau","Nhầm tính chất bắc cầu của mặt phẳng song song.","Hai mặt phẳng phân biệt cùng song song với mặt phẳng thứ ba thì song song với nhau."),
],
"065": [
 ("CT","Lập sai tỉ số trong định lí Thalès","Lấy tỉ số của các đoạn không tương ứng giữa hai cát tuyến.","Ba mặt phẳng song song chắn trên hai cát tuyến những đoạn tương ứng tỉ lệ: AB/A'B' = BC/B'C'."),
 ("DK","Áp dụng Thalès khi các mặt phẳng không song song","Dùng tỉ lệ khi điều kiện song song chưa được chứng minh.","Phải chứng minh các mặt phẳng song song (hoặc các đường song song trong hình phẳng) trước khi lập tỉ số."),
],
"066": [
 ("KN","Nhầm tính chất của lăng trụ","Cho rằng mặt bên của lăng trụ là hình chữ nhật hoặc hai đáy không bằng nhau.","Lăng trụ: hai đáy là hai đa giác bằng nhau nằm trong hai mặt phẳng song song; các mặt bên là hình bình hành."),
 ("KN","Cho rằng mọi mặt của hình hộp là hình chữ nhật","Nhầm hình hộp với hình hộp chữ nhật.","Hình hộp có 6 mặt là hình bình hành; hình hộp chữ nhật có 6 mặt là hình chữ nhật."),
 ("KN","Nhầm tính chất đường chéo của hình hộp","Cho rằng bốn đường chéo không có điểm chung.","Bốn đường chéo của hình hộp cắt nhau tại trung điểm của mỗi đường."),
],
"067": [
 ("DC","Không mô hình hoá tình huống thực tế bằng hai mặt phẳng song song","Không nhận ra mặt nước (hoặc mặt sàn) song song với mặt đáy.","Vẽ hình: mặt nước song song với đáy bể; thước bị cắt bởi hai mặt phẳng song song nên các đoạn tỉ lệ (Thalès)."),
 ("TT","Lập sai tỉ lệ đoạn thước bị cắt bởi hai mặt phẳng song song","Nhầm đoạn so sánh (phần ướt với cả thước, phần ướt với phần khô).","Ghi rõ đoạn nào so với đoạn nào trước khi thay số; kiểm tra bằng hình vẽ."),
],
"068": [
 ("KN","Cho rằng phép chiếu song song giữ nguyên độ dài và góc","Cho rằng ảnh của đoạn thẳng luôn có độ dài bằng đoạn gốc.","Phép chiếu song song không bảo toàn độ dài và góc; chỉ giữ tính thẳng hàng và tỉ số trên cùng một đường thẳng."),
 ("KN","Quên trường hợp đường thẳng song song phương chiếu","Cho rằng ảnh của đường thẳng luôn là đường thẳng.","Đường thẳng song song (hoặc trùng) phương chiếu có ảnh là một điểm; các đường khác có ảnh là đường thẳng."),
 ("DK","Chọn phương chiếu song song với mặt phẳng chiếu","Dùng phương chiếu không cắt mặt phẳng chiếu.","Phương chiếu phải cắt mặt phẳng chiếu (không song song với nó)."),
],
"069": [
 ("TT","Tìm ảnh của điểm sai","Không kẻ đường thẳng qua điểm song song với phương chiếu.","Ảnh của M là giao điểm của đường thẳng qua M song song với phương chiếu và mặt phẳng chiếu."),
 ("KN","Cho rằng ảnh của hai đường song song luôn song song","Bỏ trường hợp hai đường song song với phương chiếu hoặc nằm trong mặt phẳng song song phương chiếu.","Hai đường song song, không song song với phương chiếu, có ảnh song song hoặc trùng nhau."),
 ("CT","Lập tỉ số ảnh bằng đoạn không cùng một đường thẳng","So sánh tỉ số của hai đoạn thuộc hai đường thẳng khác nhau.","Chỉ bảo toàn tỉ số của hai đoạn cùng nằm trên một đường thẳng (hoặc hai đường song song)."),
],
"070": [
 ("KN","Vẽ sai quy tắc hình biểu diễn","Vẽ các đường song song không song song, hoặc không dùng nét đứt cho phần khuất.","Hình biểu diễn giữ tính song song; cạnh bị che khuất vẽ bằng nét đứt."),
 ("KN","Nhầm hình biểu diễn của hình vuông, hình chữ nhật, hình tròn","Vẽ hình biểu diễn của hình chữ nhật là hình chữ nhật.","Hình biểu diễn của hình vuông, hình chữ nhật là hình bình hành; của hình tròn là hình elip."),
 ("TT","Không giữ tỉ số khi vẽ trung điểm, điểm chia đoạn","Vẽ điểm không đúng tỉ lệ trên hình biểu diễn.","Điểm chia đoạn theo tỉ số nào ở hình gốc thì chia theo đúng tỉ số đó ở hình biểu diễn."),
],
"071": [
 ("KN","Không nhận ra bóng nắng là phép chiếu song song","Coi tia nắng không song song hoặc bỏ phương chiếu.","Tia nắng coi như song song: bóng là ảnh qua phép chiếu song song lên mặt đất."),
 ("TT","Dùng tính chất phép chiếu để tính độ dài thực sai","Lập tỉ lệ giữa bóng và chiều cao của hai vật không cùng điều kiện.","Hai vật thẳng đứng cùng thời điểm có tỉ lệ bóng : chiều cao bằng nhau; ghi rõ đoạn nào tương ứng đoạn nào."),
],
}
