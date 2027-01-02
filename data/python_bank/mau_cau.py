r"""Mẫu câu dẫn viết tay cho từng dạng bài, dùng trong cach_hoi_chung.py (cô Lan 29/12/2026: chuyển TOÀN BỘ ngân hàng
đề về dạng nhiều biến thể câu dẫn, chọn ngẫu nhiên ngay trong ID).

Mỗi dòng:  câu gốc || cách viết khác || cách viết khác ...
  @1..@9 : một công thức $...$ (hoặc một câu trích ``...'')        ~1..~9 : cụm chữ bất kì trong cùng một câu
  ^1     : như ~1 hoặc @1 nhưng viết hoa chữ cái đầu
Dòng đặt trước được ưu tiên; câu đã khớp một dòng thì các dòng sau và luật chung không đổi nữa.
KHÔNG viết số trực tiếp trong mẫu, KHÔNG thêm hay bớt công thức: mọi cách viết của một dòng phải dùng đủ các @, ~.
"""

VIET = r"""
Chọn mệnh đề kí hiệu đúng cho mệnh đề: @1. || Mệnh đề @1 được viết bằng kí hiệu như thế nào là đúng? || Chọn cách viết đúng bằng kí hiệu của mệnh đề: @1.
Chiều cao @1 gần nhất với giá trị nào sau đây || Giá trị nào sau đây gần nhất với chiều cao @1 || Trong các giá trị sau, giá trị nào gần nhất với chiều cao @1
Khi đó vệ tinh cách trạm ở Huế bao xa || Hỏi khi đó vệ tinh cách trạm ở Huế bao xa || Tại thời điểm đó, vệ tinh cách trạm ở Huế bao xa
Hướng từ @1 tới @2 (~1) là || Hướng đi từ @1 tới @2 (~1) là || Như vậy, hướng từ @1 tới @2 (~1) là
Cách viết chuẩn của diện tích (sau khi quy tròn) là || Sau khi quy tròn, cách viết chuẩn của diện tích là || Diện tích (sau khi quy tròn) được viết chuẩn là
Công thức tính sai số tuyệt đối @1 của số gần đúng @2 so với số đúng @3 là || Sai số tuyệt đối @1 của số gần đúng @2 so với số đúng @3 được tính bằng công thức || Với số đúng @3 và số gần đúng @2, công thức tính sai số tuyệt đối @1 là
Vectơ đối của vectơ @1 là || Vectơ nào là vectơ đối của vectơ @1? || Cho vectơ @1. Vectơ đối của vectơ đó là
Tập hợp @1 được viết dưới dạng tính chất đặc trưng là || Viết tập hợp @1 dưới dạng tính chất đặc trưng, ta được || Bằng cách chỉ ra tính chất đặc trưng, tập hợp @1 được viết là
Trong @1, phần bù của tập hợp @2 là || Phần bù của tập hợp @2 trong @1 là || Cho tập hợp @2. Phần bù của tập hợp đó trong @1 là
Cặp số @1 là nghiệm của bất phương trình nào sau đây? || Bất phương trình nào sau đây nhận cặp số @1 làm nghiệm? || Trong các bất phương trình sau, cặp số @1 là nghiệm của bất phương trình nào?
Giá trị lớn nhất của biểu thức @1 trên miền đó bằng || Trên miền đó, biểu thức @1 có giá trị lớn nhất bằng || Trên miền đó, giá trị lớn nhất của biểu thức @1 là
Dùng sơ đồ hình cây, hãy cho biết có bao nhiêu diễn biến khác nhau của trận đấu || Vẽ sơ đồ hình cây rồi cho biết trận đấu có bao nhiêu diễn biến khác nhau || Dựa vào sơ đồ hình cây, hãy đếm số diễn biến khác nhau của trận đấu
Dùng sơ đồ hình cây, tính xác suất để ~1 xuất hiện đúng @1 lần. || Vẽ sơ đồ hình cây rồi tính xác suất để ~1 xuất hiện đúng @1 lần. || Dựa vào sơ đồ hình cây, hãy tính xác suất để ~1 xuất hiện đúng @1 lần.
Một đa giác lồi có @1 đường chéo. || Cho đa giác lồi có @1 đường chéo. || Biết một đa giác lồi có tất cả @1 đường chéo.
Tập hợp @1 gồm các kết quả thuận lợi cho biến cố nào sau đây? || Biến cố nào sau đây có tập hợp các kết quả thuận lợi là @1? || Tập hợp @1 mô tả biến cố nào sau đây?
Định nghĩa cổ điển của xác suất áp dụng cho phép thử có hữu hạn kết quả và thoả mãn thêm điều kiện nào sau đây? || Ngoài việc có hữu hạn kết quả, phép thử phải thoả mãn điều kiện nào sau đây để áp dụng được định nghĩa cổ điển của xác suất? || Để dùng định nghĩa cổ điển của xác suất, phép thử có hữu hạn kết quả còn phải thoả mãn điều kiện nào sau đây?
hoạt động nào \textbf{không phải} là phép thử ngẫu nhiên? || hoạt động nào \textbf{không} là phép thử ngẫu nhiên? || đâu \textbf{không phải} là phép thử ngẫu nhiên?
# ----- 01/01/2027 (tối), cô Lan: TỪNG TÌNH HUỐNG cũng phải có nhiều câu dẫn -----
Giá trị nhỏ nhất của biểu thức @1 với @2 thuộc miền nghiệm của hệ bất phương trình @3 là || Xét @2 thuộc miền nghiệm của hệ bất phương trình @3. Giá trị nhỏ nhất của biểu thức @1 là || Với @2 thuộc miền nghiệm của hệ bất phương trình @3, giá trị nhỏ nhất của biểu thức @1 là
Giá trị lớn nhất của biểu thức @1 với @2 thuộc miền nghiệm của hệ bất phương trình @3 là || Xét @2 thuộc miền nghiệm của hệ bất phương trình @3. Giá trị lớn nhất của biểu thức @1 là || Với @2 thuộc miền nghiệm của hệ bất phương trình @3, giá trị lớn nhất của biểu thức @1 là
Tổng của giá trị nhỏ nhất và giá trị lớn nhất của biểu thức @1 với @2 thuộc miền nghiệm của hệ bất phương trình @3 là || Xét @2 thuộc miền nghiệm của hệ bất phương trình @3. Tổng của giá trị nhỏ nhất và giá trị lớn nhất của biểu thức @1 là || Với @2 thuộc miền nghiệm của hệ bất phương trình @3, tổng của giá trị nhỏ nhất và giá trị lớn nhất của biểu thức @1 là
Tích của giá trị nhỏ nhất và giá trị lớn nhất của biểu thức @1 với @2 thuộc miền nghiệm của hệ bất phương trình @3 là || Xét @2 thuộc miền nghiệm của hệ bất phương trình @3. Tích của giá trị nhỏ nhất và giá trị lớn nhất của biểu thức @1 là || Với @2 thuộc miền nghiệm của hệ bất phương trình @3, tích của giá trị nhỏ nhất và giá trị lớn nhất của biểu thức @1 là
Hãy xác định khoảng chênh lệch giữa hai tứ phân vị của hai mẫu số liệu? || Hai tứ phân vị của hai mẫu số liệu chênh lệch nhau bao nhiêu? || Hãy xác định khoảng chênh lệch giữa hai tứ phân vị của hai mẫu số liệu.
mệnh đề nào là ~1 của định lí đã cho? || mệnh đề nào là ~1 của định lí trên? || đâu là ~1 của định lí đã cho?
Vectơ nào biểu diễn vận tốc của ~1 đang di chuyển theo ~2 với tốc độ @1 km/h? || Vận tốc của ~1 đang di chuyển theo ~2 với tốc độ @1 km/h được biểu diễn bởi vectơ nào? || Hãy cho biết vectơ nào biểu diễn vận tốc của ~1 đang di chuyển theo ~2 với tốc độ @1 km/h.
Số liệu nào trong bảng là \textbf{không hợp lí}? || Trong bảng có một số liệu \textbf{không hợp lí}. Đó là số liệu nào? || Hãy chỉ ra số liệu \textbf{không hợp lí} trong bảng. || Hỏi số liệu nào trong bảng là \textbf{không hợp lí}?
những số nào bị \textbf{thay đổi} do lỗi này? || lỗi này làm \textbf{thay đổi} những số nào? || những số nào \textbf{thay đổi} khi có lỗi này?
Theo nguyên lí xác suất bé, kết luận nào sau đây hợp lí? || Dựa vào nguyên lí xác suất bé, kết luận nào sau đây hợp lí? || Kết luận nào sau đây phù hợp với nguyên lí xác suất bé?
Số phần tử của không gian mẫu @1 bằng bao nhiêu? || Không gian mẫu @1 có bao nhiêu phần tử? || Hỏi không gian mẫu @1 có bao nhiêu phần tử? || Tính số phần tử của không gian mẫu @1.
của tuyến nào \textbf{biến động nhiều hơn}, vì sao? || của tuyến nào \textbf{biến động nhiều hơn} và vì sao? || của tuyến nào có \textbf{biến động lớn hơn}, vì sao?
của cửa hàng nào \textbf{biến động nhiều hơn}, vì sao? || của cửa hàng nào \textbf{biến động nhiều hơn} và vì sao? || của cửa hàng nào có \textbf{biến động lớn hơn}, vì sao?
của máy nào \textbf{ổn định hơn}, vì sao? || của máy nào \textbf{ổn định hơn} và vì sao? || của máy nào \textbf{đồng đều hơn}, vì sao?
# ----- 01/01/2027, cô Lan: hàm nào cũng phải có nhiều câu dẫn - các hàm trước đó mới có 1, 2 kiểu -----
Cho số gần đúng @1 có sai số tuyệt đối @2. Công thức nào sau đây là công thức tính \textbf{sai số tương đối} @3? || Số gần đúng @1 có sai số tuyệt đối là @2. \textbf{Sai số tương đối} @3 của số gần đúng đó được tính theo công thức nào sau đây? || Gọi @2 là sai số tuyệt đối của số gần đúng @1. Công thức nào dưới đây dùng để tính \textbf{sai số tương đối} @3? || Biết sai số tuyệt đối của số gần đúng @1 là @2. Khi đó, \textbf{sai số tương đối} @3 bằng biểu thức nào sau đây? || Khi biết số gần đúng @1 và sai số tuyệt đối @2 của nó, ta tính \textbf{sai số tương đối} @3 bằng công thức nào sau đây? || Trong các công thức sau, công thức nào cho biết \textbf{sai số tương đối} @3 của số gần đúng @1 có sai số tuyệt đối @2?
Với giá trị nào của @1 thì mệnh đề chứa biến @2 là mệnh đề ~1? || Mệnh đề chứa biến @2 là mệnh đề ~1 khi @1 nhận giá trị nào? || Mệnh đề chứa biến @2 trở thành mệnh đề ~1 với giá trị nào của @1? || Để mệnh đề chứa biến @2 là mệnh đề ~1 thì @1 nhận giá trị nào?
Với giá trị nào của @1 (@2) thì mệnh đề chứa biến @3 là mệnh đề ~1? || Mệnh đề chứa biến @3 là mệnh đề ~1 với giá trị nào của @1 (@2)? || Để mệnh đề chứa biến @3 là mệnh đề ~1 thì @1 (@2) nhận giá trị nào?
Tập hợp @1 bằng tập hợp nào dưới đây? || Tập hợp nào dưới đây bằng tập hợp @1? || Cho tập hợp @1. Tập hợp đó bằng tập hợp nào dưới đây? || Viết tập hợp @1 theo cách khác, ta được tập hợp nào dưới đây?
Tập hợp @1 có bao nhiêu phần tử? || Hỏi tập hợp @1 có bao nhiêu phần tử? || Số phần tử của tập hợp @1 là bao nhiêu? || Tìm số phần tử của tập hợp @1.
Tập @1 có bao nhiêu phần tử? || Hỏi tập @1 có bao nhiêu phần tử? || Số phần tử của tập @1 là bao nhiêu? || Tìm số phần tử của tập @1.
Tập hợp @1 có bao nhiêu số nguyên? || Hỏi tập hợp @1 chứa bao nhiêu số nguyên? || Có bao nhiêu số nguyên thuộc tập hợp @1? || Tìm số các số nguyên thuộc tập hợp @1.
Tập hợp @1 có nhiều phần tử nhất thoả mãn @2 và @3 là || Biết @2 và @3. Tập hợp @1 có nhiều phần tử nhất là || Trong các tập hợp @1 thoả mãn @2 và @3, tập hợp có nhiều phần tử nhất là
Tập hợp @1 có nhiều phần tử nhất thoả mãn @2 và @3 có bao nhiêu phần tử? || Tập hợp @1 thoả mãn @2 và @3 có nhiều nhất bao nhiêu phần tử? || Hỏi tập hợp @1 thoả mãn @2 và @3 có tối đa bao nhiêu phần tử?
Cặp số @1 \textbf{không} là nghiệm của bất phương trình nào sau đây? || Bất phương trình nào sau đây \textbf{không} nhận cặp số @1 làm nghiệm? || Trong các bất phương trình sau, cặp số @1 \textbf{không} là nghiệm của bất phương trình nào?
Trong các cặp số ~1, có bao nhiêu cặp số là nghiệm của bất phương trình đã cho? || Có bao nhiêu cặp số trong các cặp số ~1 là nghiệm của bất phương trình đã cho? || Hỏi trong các cặp số ~1, có mấy cặp số là nghiệm của bất phương trình đã cho?
Trong các cặp số @1, @2, @3, @4, @5, có bao nhiêu cặp số là nghiệm của bất phương trình đã cho? || Có bao nhiêu cặp số trong các cặp số @1, @2, @3, @4, @5 là nghiệm của bất phương trình đã cho? || Bất phương trình đã cho nhận bao nhiêu cặp số trong các cặp số @1, @2, @3, @4, @5 làm nghiệm?
Hỏi hệ có bao nhiêu nghiệm nguyên @1? || Hệ có tất cả bao nhiêu nghiệm nguyên @1? || Số nghiệm nguyên @1 của hệ là bao nhiêu? || Có bao nhiêu cặp số nguyên @1 là nghiệm của hệ?
có bao nhiêu điểm thuộc miền nghiệm của hệ? || có mấy điểm thuộc miền nghiệm của hệ? || có bao nhiêu điểm nằm trong miền nghiệm của hệ?
Giá trị nhỏ nhất của biểu thức @1 trên miền đó bằng || Trên miền đó, biểu thức @1 có giá trị nhỏ nhất bằng || Trên miền đó, giá trị nhỏ nhất của biểu thức @1 là
Cặp số @1 nào sau đây biểu diễn một phương án ~1? || Trong các cặp số @1 sau, cặp số nào biểu diễn một phương án ~1? || Phương án ~1 được biểu diễn bởi cặp số @1 nào sau đây? || Cặp số @1 nào dưới đây ứng với một phương án ~1?
Số điểm thưởng cao nhất mà một đội có thể nhận được là || Một đội có thể nhận được số điểm thưởng cao nhất là || Khi đó, số điểm thưởng lớn nhất mà một đội có thể nhận được là
Để nhận được số điểm thưởng cao nhất, đội chơi cần pha chế bao nhiêu lít ~1? || Đội chơi cần pha chế bao nhiêu lít ~1 để nhận được số điểm thưởng cao nhất? || Muốn có số điểm thưởng cao nhất thì đội chơi phải pha chế bao nhiêu lít ~1?
Miền nghiệm của hệ bất phương trình mô tả các điều kiện của bài toán là một đa giác có bao nhiêu đỉnh? || Hệ bất phương trình mô tả các điều kiện của bài toán có miền nghiệm là một đa giác. Đa giác đó có bao nhiêu đỉnh? || Biểu diễn các điều kiện của bài toán bằng một hệ bất phương trình thì miền nghiệm là đa giác có bao nhiêu đỉnh?
Miền nghiệm của hệ bất phương trình mô tả các điều kiện của bài toán có bao nhiêu đỉnh? || Hệ bất phương trình mô tả các điều kiện của bài toán có miền nghiệm với bao nhiêu đỉnh? || Hỏi miền nghiệm của hệ bất phương trình mô tả các điều kiện của bài toán có mấy đỉnh?
Nếu một đội chỉ pha chế ~1 (~2) thì đội đó pha chế được tối đa bao nhiêu lít ~1? || Một đội chỉ pha chế ~1 (~2) thì pha chế được nhiều nhất bao nhiêu lít ~1? || Giả sử một đội chỉ pha chế ~1 (~2). Đội đó pha chế được tối đa bao nhiêu lít ~1?
Nếu chỉ mua thức ăn ~1 (~2) thì cần mua tối thiểu bao nhiêu bao ~1 để hỗn hợp thoả mãn cả ba yêu cầu? || Giả sử hợp tác xã chỉ mua thức ăn ~1 (~2). Cần mua ít nhất bao nhiêu bao ~1 để hỗn hợp thoả mãn cả ba yêu cầu? || Để hỗn hợp thoả mãn cả ba yêu cầu mà chỉ mua thức ăn ~1 (~2) thì phải mua ít nhất bao nhiêu bao ~1?
Nếu phân xưởng chỉ sản xuất sản phẩm ~1 (~2) thì mỗi ngày sản xuất được tối đa bao nhiêu tấn sản phẩm ~1? || Giả sử phân xưởng chỉ sản xuất sản phẩm ~1 (~2). Mỗi ngày phân xưởng sản xuất được nhiều nhất bao nhiêu tấn sản phẩm ~1? || Mỗi ngày phân xưởng làm được tối đa bao nhiêu tấn sản phẩm ~1 nếu chỉ sản xuất sản phẩm ~1 (~2)?
Nếu người đó chỉ uống ~1 (~2) thì mỗi ngày cần uống tối thiểu bao nhiêu cốc ~1 để đủ cả ba yêu cầu? || Giả sử người đó chỉ uống ~1 (~2). Mỗi ngày người đó cần uống ít nhất bao nhiêu cốc ~1 để đủ cả ba yêu cầu? || Để đủ cả ba yêu cầu mà chỉ uống ~1 (~2) thì mỗi ngày người đó phải uống ít nhất bao nhiêu cốc ~1?
Cho góc @1 với @2 và @3. || Góc @1 thoả mãn @2 và @3. || Biết góc @1 thoả mãn @2 và @3. || Xét góc @1 thoả mãn @2 và @3.
Cho góc @1 @2 thoả mãn @3. || Góc @1 @2 thoả mãn @3. || Biết góc @1 @2 thoả mãn @3. || Xét góc @1 @2 sao cho @3.
Rút gọn biểu thức @1 ta được || Biểu thức @1 rút gọn được kết quả là || Khi rút gọn biểu thức @1, ta được
Cho góc @1 với @2. || Góc @1 thoả mãn @2. || Biết góc @1 thoả mãn @2. || Xét góc @1 thoả mãn @2.
Độ dài đường chéo @1 bằng || Đường chéo @1 có độ dài bằng || Khi đó, đường chéo @1 dài
Số đo góc @1 bằng bao nhiêu độ? || Góc @1 có số đo bằng bao nhiêu độ? || Hỏi góc @1 bằng bao nhiêu độ? || Tính số đo góc @1 theo đơn vị độ.
Chu vi của tam giác @1 bằng || Tam giác @1 có chu vi bằng || Khi đó, chu vi tam giác @1 là
Góc giữa hai vectơ @1 và @2 bằng bao nhiêu độ? || Hai vectơ @1 và @2 tạo với nhau một góc bao nhiêu độ? || Số đo góc giữa hai vectơ @1 và @2 là bao nhiêu độ? || Tính số đo (đơn vị: độ) của góc giữa hai vectơ @1 và @2.
Tính tích vô hướng @1. || Tích vô hướng @1 bằng bao nhiêu? || Tìm giá trị của tích vô hướng @1. || Hãy tính tích vô hướng @1.
Độ lớn của @1 bằng || Vectơ @1 có độ lớn bằng || Khi đó, độ lớn của @1 là
Hãy phân tích @1 theo hai vectơ @2 và @3. || Phân tích vectơ @1 theo hai vectơ @2 và @3. || Biểu diễn vectơ @1 theo hai vectơ @2 và @3. || Biểu thị @1 qua hai vectơ @2 và @3, ta được kết quả nào sau đây?
Nếu @1 thì giá trị của @2 bằng bao nhiêu? || Biết @1. Giá trị của @2 bằng bao nhiêu? || Cho biết @1. Tìm giá trị của @2. || Tìm số thực @2 sao cho @1.
Để giữ khẩu pháo không lao xuống, mỗi sợi dây còn lại phải chịu lực căng bao nhiêu niutơn (~1)? || Mỗi sợi dây còn lại phải chịu lực căng bao nhiêu niutơn (~1) để giữ khẩu pháo không lao xuống? || Muốn khẩu pháo không lao xuống thì mỗi sợi dây còn lại phải chịu lực căng bằng bao nhiêu niutơn (~1)?
Đi đường mới thì số người tối thiểu cần để kéo khẩu pháo ít hơn đường cũ bao nhiêu người? || So với đường cũ, đi đường mới thì số người tối thiểu cần để kéo khẩu pháo giảm bao nhiêu người? || Số người tối thiểu cần để kéo khẩu pháo khi đi đường mới ít hơn khi đi đường cũ bao nhiêu người?
Cho hai điểm phân biệt @1, @2. Điều kiện cần và đủ để điểm @3 là trung điểm của đoạn thẳng @4 là || Với hai điểm phân biệt @1, @2, điểm @3 là trung điểm của đoạn thẳng @4 khi và chỉ khi || Cho hai điểm phân biệt @1, @2. Điểm @3 là trung điểm của đoạn thẳng @4 khi và chỉ khi || Xét hai điểm phân biệt @1, @2. Điều kiện cần và đủ để @3 là trung điểm của đoạn thẳng @4 là
Điều kiện cần và đủ để điểm @1 là trọng tâm của tam giác @2 là || Điểm @1 là trọng tâm của tam giác @2 khi và chỉ khi || Để @1 là trọng tâm của tam giác @2, điều kiện cần và đủ là
Với điểm @1 thay đổi, tìm giá trị nhỏ nhất của @2. || Điểm @1 thay đổi. Tìm giá trị nhỏ nhất của @2. || Cho điểm @1 thay đổi trong mặt phẳng, tìm giá trị nhỏ nhất của @2.
Cho số đúng @1 và số gần đúng của nó là @2. || Số đúng @1 có số gần đúng là @2. || Biết @2 là số gần đúng của số đúng @1. || Lấy @2 làm số gần đúng của số đúng @1.
Sai số tuyệt đối @1 bằng bao nhiêu? || Tính sai số tuyệt đối @1. || Sai số tuyệt đối @1 là bao nhiêu? || Tìm sai số tuyệt đối @1 của số gần đúng đó.
Trong các số gần đúng của @1 sau đây, số nào có sai số tuyệt đối bằng @2? || Số gần đúng nào sau đây của @1 có sai số tuyệt đối bằng @2? || Sai số tuyệt đối bằng @2 ứng với số gần đúng nào sau đây của @1?
Cho số gần đúng @1 với độ chính xác @2. || Số gần đúng @1 có độ chính xác @2. || Biết số gần đúng @1 có độ chính xác @2. || Xét số gần đúng @1 với độ chính xác @2.
Sai số tương đối @1 không vượt quá bao nhiêu phần trăm? || Hỏi sai số tương đối @1 không vượt quá bao nhiêu phần trăm? || Sai số tương đối @1 lớn nhất là bao nhiêu phần trăm?
Hãy quy tròn số @1. || Quy tròn số @1. || Viết số quy tròn của số @1. || Tìm số quy tròn của @1.
Độ lệch chuẩn của mẫu số liệu bằng bao nhiêu? || Tính độ lệch chuẩn của mẫu số liệu. || Mẫu số liệu có độ lệch chuẩn bằng bao nhiêu? || Tìm độ lệch chuẩn của mẫu số liệu đó.
Cho góc lượng giác @1 có số đo @2. || Góc lượng giác @1 có số đo @2. || Biết góc lượng giác @1 có số đo @2. || Xét góc lượng giác @1 có số đo @2.
Cho @1 và @2. Tính @3. || Biết @1 và @2. Tính @3. || Biết rằng @1 và @2. Hãy tính @3. || Tính @3, biết @1 và @2.
Cho @1. Mặt phẳng @2 chứa @3 và cắt @4 theo giao tuyến @5. || Biết @1. Mặt phẳng @2 chứa @3 và cắt @4 theo giao tuyến @5. || Giả sử @1 và mặt phẳng @2 chứa @3, cắt @4 theo giao tuyến @5.
Trong các hàm số sau, hàm số nào là hàm số mũ? || Hàm số nào sau đây là hàm số mũ? || Trong các hàm số dưới đây, đâu là hàm số mũ? || Hàm số mũ là hàm số nào trong các hàm số sau?
Cho @1 và @2. Khi đó || Biết @1 và @2. Khi đó || Nếu @1 và @2 thì || Giả sử @1 và @2. Khi đó
Cho @1 và @2 nằm trong @3, vuông góc với giao tuyến của hai mặt phẳng. Khi đó || Biết @1 và @2 nằm trong @3, vuông góc với giao tuyến của hai mặt phẳng. Khi đó || Giả sử @1, đường thẳng @2 nằm trong @3 và vuông góc với giao tuyến của hai mặt phẳng. Khi đó
# ----- tổ hợp, đếm -----
Một lớp có @1 học sinh nam và @2 học sinh nữ. || Một lớp học gồm @1 học sinh nam và @2 học sinh nữ. || Lớp học nọ có @1 bạn nam và @2 bạn nữ. || Trong một lớp có @1 học sinh nam và @2 học sinh nữ.
Giáo viên cần chọn @1 học sinh của lớp đi dự đại hội đoàn trường. || Cần chọn @1 học sinh của lớp tham dự đại hội đoàn trường. || Giáo viên chủ nhiệm muốn cử @1 học sinh của lớp đi dự đại hội đoàn trường.
Hỏi có bao nhiêu cách chọn? || Số cách chọn là bao nhiêu? || Có tất cả bao nhiêu cách chọn? || Hỏi có tất cả mấy cách chọn?
Hỏi có bao nhiêu cách? || Có tất cả bao nhiêu cách? || Số cách thực hiện là bao nhiêu? || Hỏi có bao nhiêu cách thực hiện?
Một cửa hàng có @1 loại áo và @2 loại quần. || Một cửa hàng thời trang bán @1 loại áo và @2 loại quần. || Trong một cửa hàng có @1 loại áo và @2 loại quần.
Hỏi khách đó có bao nhiêu cách chọn? || Người khách có bao nhiêu cách chọn? || Số cách chọn của người khách đó là bao nhiêu?
Một nhà hàng có @1 món khai vị, @2 món chính và @3 món tráng miệng. || Thực đơn của một nhà hàng gồm @1 món khai vị, @2 món chính và @3 món tráng miệng. || Một nhà hàng phục vụ @1 món khai vị, @2 món chính và @3 món tráng miệng.
Sơ đồ hình cây đó có bao nhiêu nhánh ở tầng cuối cùng? || Hỏi tầng cuối cùng của sơ đồ hình cây đó có bao nhiêu nhánh? || Số nhánh ở tầng cuối cùng của sơ đồ hình cây đó là bao nhiêu?
Từ thành phố @1 đến thành phố @2 bắt buộc phải đi qua thành phố @3. || Muốn đi từ thành phố @1 đến thành phố @2 thì phải đi qua thành phố @3. || Đường đi từ thành phố @1 đến thành phố @2 bắt buộc qua thành phố @3.
Hỏi có bao nhiêu cách đi từ @1 đến @2? || Có tất cả bao nhiêu cách đi từ @1 đến @2? || Số cách đi từ @1 đến @2 là bao nhiêu?
Một câu lạc bộ có @1 học sinh nam và @2 học sinh nữ, các học sinh đôi một khác nhau. || Một câu lạc bộ gồm @1 học sinh nam và @2 học sinh nữ, các học sinh đôi một khác nhau. || Câu lạc bộ của trường có @1 học sinh nam và @2 học sinh nữ, các học sinh đôi một khác nhau.
Một câu lạc bộ có @1 thành viên. || Một câu lạc bộ gồm @1 thành viên. || Câu lạc bộ của trường có @1 thành viên. || Trong một câu lạc bộ có @1 thành viên.
Một tổ có @1 học sinh nam và @2 học sinh nữ, các học sinh đôi một khác nhau. || Một tổ gồm @1 học sinh nam và @2 học sinh nữ, các học sinh đôi một khác nhau. || Xét một tổ có @1 học sinh nam và @2 học sinh nữ, các học sinh đôi một khác nhau.
Một tổ có @1 học sinh nam và @2 học sinh nữ. || Một tổ gồm @1 học sinh nam và @2 học sinh nữ. || Trong một tổ có @1 bạn nam và @2 bạn nữ.
Giá trị của @1 bằng bao nhiêu? || Tính @1. || Tính giá trị của @1. || Hãy cho biết giá trị của @1. || @1 có giá trị bằng bao nhiêu?
Dùng máy tính cầm tay, tính @1. Kết quả bằng bao nhiêu? || Dùng máy tính cầm tay tính @1, kết quả nào sau đây đúng? || Sử dụng máy tính cầm tay, tính @1. || Tính giá trị của @1 bằng máy tính cầm tay.
Xếp @1 học sinh, trong đó có hai bạn An và Bình, thành một hàng ngang. || Cần xếp @1 học sinh, trong đó có hai bạn An và Bình, thành một hàng ngang. || Người ta xếp @1 học sinh, trong đó có An và Bình, thành một hàng ngang.
Hỏi có bao nhiêu cách xếp? || Có tất cả bao nhiêu cách xếp? || Tính số cách xếp.
Hỏi có bao nhiêu cách xếp sao cho ~1? || Có bao nhiêu cách xếp sao cho ~1? || Tính số cách xếp sao cho ~1. || Có bao nhiêu cách xếp để ~1?
Khai triển nhị thức Newton @1 ta được kết quả nào sau đây? || Khai triển nhị thức Newton của @1 là biểu thức nào sau đây? || Biểu thức nào dưới đây là khai triển của @1? || Khai triển @1, ta được kết quả nào dưới đây?
Tính tổng tất cả các hệ số trong khai triển của @1. || Tìm tổng tất cả các hệ số trong khai triển của @1. || Tổng tất cả các hệ số trong khai triển của @1 bằng bao nhiêu? || Khai triển @1, tổng tất cả các hệ số bằng bao nhiêu?
Tìm hệ số của @1 trong khai triển @2. || Hệ số của @1 trong khai triển @2 bằng bao nhiêu? || Tính hệ số của số hạng chứa @1 trong khai triển @2. || Trong khai triển @2, hệ số của @1 bằng bao nhiêu?
Tìm hệ số của @1 trong khai triển của biểu thức @2. || Hệ số của @1 trong khai triển của biểu thức @2 bằng bao nhiêu? || Khai triển biểu thức @2, hệ số của @1 bằng bao nhiêu?
Xét khai triển nhị thức Newton của @1. || Cho khai triển nhị thức Newton của @1. || Cho biểu thức @1 và khai triển nhị thức Newton của nó.
Một đa giác lồi có @1 cạnh thì có bao nhiêu đường chéo? || Số đường chéo của một đa giác lồi có @1 cạnh là bao nhiêu? || Hỏi đa giác lồi @1 cạnh có bao nhiêu đường chéo? || Cho đa giác lồi có @1 cạnh. Đa giác đó có bao nhiêu đường chéo?
Cho hai đường thẳng song song @1 và @2. || Hai đường thẳng @1 và @2 song song với nhau. || Xét hai đường thẳng song song @1 và @2.
Hỏi có bao nhiêu tam giác mà ba đỉnh là ba trong các điểm đó? || Có bao nhiêu tam giác có ba đỉnh lấy từ các điểm đó? || Có thể lập được bao nhiêu tam giác có ba đỉnh là ba trong các điểm đó?
Một giải bóng đá vô địch quốc gia có @1 câu lạc bộ tham gia. || Có @1 câu lạc bộ tham gia một giải bóng đá vô địch quốc gia. || Giải bóng đá vô địch quốc gia của một nước có @1 câu lạc bộ tham dự.
Trong khai triển @1 theo luỹ thừa giảm dần của @2, số hạng đứng giữa là || Khai triển @1 theo luỹ thừa giảm dần của @2, số hạng đứng giữa là || Số hạng đứng giữa trong khai triển @1 theo luỹ thừa giảm dần của @2 là
Khai triển @1 có tất cả bao nhiêu số hạng? || Hỏi khai triển @1 có bao nhiêu số hạng? || Số số hạng trong khai triển @1 là bao nhiêu? || Sau khi khai triển @1, ta được bao nhiêu số hạng?
# ----- xác suất -----
Gieo một con xúc xắc cân đối liên tiếp @1 lần. || Gieo @1 lần liên tiếp một con xúc xắc cân đối. || Một con xúc xắc cân đối được gieo liên tiếp @1 lần. || Bạn An gieo một con xúc xắc cân đối liên tiếp @1 lần.
Gieo đồng thời hai con xúc xắc cân đối và đồng chất. || Gieo cùng lúc hai con xúc xắc cân đối và đồng chất. || Hai con xúc xắc cân đối và đồng chất được gieo đồng thời.
Gieo đồng thời hai con xúc xắc cân đối. || Gieo cùng lúc hai con xúc xắc cân đối. || Hai con xúc xắc cân đối được gieo đồng thời.
Gieo một con xúc xắc cân đối. Biến cố nào sau đây là ~1? || Gieo một con xúc xắc cân đối. Trong các biến cố sau, biến cố nào là ~1? || Khi gieo một con xúc xắc cân đối, biến cố nào dưới đây là ~1? || Xét phép thử gieo một con xúc xắc cân đối. Biến cố nào sau đây là ~1?
Trong các hoạt động sau, hoạt động nào là một ~1? || Hoạt động nào sau đây là một ~1? || Trong các hoạt động dưới đây, đâu là một ~1? || Hoạt động nào dưới đây là một ~1?
Theo ~1, khẳng định nào sau đây đúng? || Theo ~1, khẳng định nào dưới đây đúng? || Dựa vào ~1, phát biểu nào sau đây đúng? || Phát biểu nào sau đây đúng theo ~1?
Theo định nghĩa cổ điển, xác suất của biến cố @1 được tính bằng || Theo định nghĩa cổ điển của xác suất, xác suất của biến cố @1 bằng || Xác suất của biến cố @1 theo định nghĩa cổ điển là
Trong hệ trục tọa độ @1 cho || Trong mặt phẳng tọa độ @1, cho || Trên hệ trục tọa độ @1 cho || Xét trong hệ trục tọa độ @1 các điểm
Tính xác suất để ~1 (~2). || Tìm xác suất để ~1 (~2). || Xác suất để ~1 là bao nhiêu (~2)? || Hãy tính xác suất để ~1 (~2).
Tính xác suất để ~1. || Tìm xác suất để ~1. || Xác suất để ~1 là bao nhiêu? || Hãy tính xác suất để ~1. || Hỏi xác suất để ~1 là bao nhiêu?
Tính xác suất của biến cố ~1: @1. || Tìm xác suất của biến cố ~1: @1. || Hãy tính xác suất của biến cố ~1: @1. || Xét biến cố ~1: @1. Tính xác suất của biến cố đó.
Tính xác suất của biến cố đối ~1 (~2). || Tìm xác suất của biến cố đối ~1 (~2). || Xác suất của biến cố đối ~1 bằng bao nhiêu (~2)?
Tính xác suất của biến cố ~1. || Tìm xác suất của biến cố ~1. || Xác suất của biến cố ~1 bằng bao nhiêu?
Tính số phần tử của không gian mẫu. || Không gian mẫu có bao nhiêu phần tử? || Tìm số phần tử của không gian mẫu. || Xác định số phần tử của không gian mẫu.
Chọn ngẫu nhiên một số nguyên dương không vượt quá @1. || Lấy ngẫu nhiên một số nguyên dương không vượt quá @1. || Một số nguyên dương không vượt quá @1 được chọn ngẫu nhiên.
Xét tính đúng sai của các khẳng định sau: || Mỗi khẳng định sau đây đúng hay sai? || Hãy cho biết mỗi khẳng định sau đúng hay sai. || Trong các khẳng định sau, khẳng định nào đúng, khẳng định nào sai? || Xét tính đúng, sai của từng khẳng định dưới đây.
Một nhà máy có hai dây chuyền sản xuất. || Trong một nhà máy có hai dây chuyền sản xuất. || Một nhà máy vận hành hai dây chuyền sản xuất.
Một hộp có @1 viên bi đỏ và @2 viên bi xanh (các viên bi đôi một khác nhau). || Một hộp đựng @1 viên bi đỏ và @2 viên bi xanh (các viên bi đôi một khác nhau). || Trong hộp có @1 viên bi đỏ và @2 viên bi xanh (các viên bi đôi một khác nhau). || Một chiếc hộp chứa @1 viên bi đỏ và @2 viên bi xanh (các viên bi đôi một khác nhau).
Lấy ngẫu nhiên đồng thời @1 viên bi. || Chọn ngẫu nhiên đồng thời @1 viên bi. || Từ hộp, lấy ra ngẫu nhiên cùng lúc @1 viên bi.
Một học sinh lần lượt làm hai bài kiểm tra một cách độc lập. || Bạn Minh lần lượt làm hai bài kiểm tra một cách độc lập. || Một học sinh lần lượt làm hai bài kiểm tra độc lập với nhau.
Một sản phẩm phải đi qua ba công đoạn kiểm tra độc lập nhau. || Một sản phẩm được kiểm tra qua ba công đoạn độc lập nhau. || Mỗi sản phẩm của nhà máy phải qua ba công đoạn kiểm tra độc lập nhau.
Ba máy hoạt động độc lập với nhau. || Một phân xưởng có ba máy hoạt động độc lập với nhau. || Có ba máy hoạt động độc lập với nhau.
Ba xạ thủ bắn vào cùng một mục tiêu một cách độc lập. || Ba xạ thủ độc lập bắn vào cùng một mục tiêu. || Có ba xạ thủ cùng bắn vào một mục tiêu một cách độc lập.
# ----- lượng giác lớp 11 -----
Đổi số đo góc @1 sang radian. || Đổi góc @1 sang đơn vị radian. || Số đo theo radian của góc @1 bằng bao nhiêu? || Góc @1 có số đo bằng bao nhiêu radian?
Đổi số đo góc @1 sang độ. || Đổi góc @1 sang đơn vị độ. || Số đo theo độ của góc @1 bằng bao nhiêu? || Góc @1 có số đo bằng bao nhiêu độ?
Trên đường tròn lượng giác, điểm biểu diễn góc lượng giác có số đo @1 thuộc góc phần tư nào? || Điểm biểu diễn góc lượng giác có số đo @1 trên đường tròn lượng giác thuộc góc phần tư nào? || Góc lượng giác có số đo @1 được biểu diễn trên đường tròn lượng giác bởi điểm thuộc góc phần tư nào? || Hỏi điểm biểu diễn góc lượng giác số đo @1 trên đường tròn lượng giác nằm ở góc phần tư nào?
Cho ba tia @1, @2, @3 với @4 và @5. || Xét ba tia @1, @2, @3 với @4 và @5. || Ba tia @1, @2, @3 thoả mãn @4 và @5. || Cho ba tia @1, @2, @3, biết @4 và @5.
Rút gọn biểu thức @1. || Biểu thức @1 được rút gọn thành biểu thức nào sau đây? || Biểu thức @1 bằng biểu thức nào sau đây? || Thu gọn biểu thức @1. || Hãy rút gọn biểu thức @1.
Dùng máy tính cầm tay, tính @1 (~1). || Tính @1 bằng máy tính cầm tay (~1). || Sử dụng máy tính cầm tay, tính giá trị của @1 (~1). || Dùng máy tính cầm tay, tìm giá trị của @1 (~1).
Dùng máy tính cầm tay, giá trị của @1 (~1) bằng || Tính bằng máy tính cầm tay, giá trị của @1 (~1) là || Giá trị của @1 tính bằng máy tính cầm tay (~1) bằng
Biến đổi tích thành tổng: @1 bằng || Biến đổi biểu thức @1 thành tổng, ta được || Viết @1 dưới dạng tổng, ta được || Theo công thức biến đổi tích thành tổng, @1 bằng
Biến đổi tổng thành tích: @1 bằng || Biến đổi biểu thức @1 thành tích, ta được || Viết @1 dưới dạng tích, ta được || Theo công thức biến đổi tổng thành tích, @1 bằng
Một chiếc guồng nước quay đều, trục của guồng cách mặt nước @1 mét, bán kính guồng bằng @2 mét (xem hình). || Trục của một chiếc guồng nước quay đều cách mặt nước @1 mét, bán kính guồng bằng @2 mét (xem hình). || Một guồng nước có bán kính @2 mét quay đều quanh trục cách mặt nước @1 mét (xem hình). || Xét một chiếc guồng nước quay đều có trục cách mặt nước @1 mét và bán kính bằng @2 mét (xem hình).
Tính độ cao đó tại thời điểm @1 phút. || Tại thời điểm @1 phút, độ cao đó bằng bao nhiêu? || Tìm độ cao đó tại thời điểm @1 phút. || Hỏi độ cao đó bằng bao nhiêu tại thời điểm @1 phút?
Tính @1 tại thời điểm @2 phút (~1). || Tìm @1 tại thời điểm @2 phút (~1). || Tại thời điểm @2 phút, @1 bằng bao nhiêu (~1)?
Tập xác định của hàm số @1 là || Hàm số @1 có tập xác định là || Cho hàm số @1. Tập xác định của hàm số đó là || Tìm tập xác định của hàm số @1.
Hình vẽ sau là đồ thị của hàm số nào? || Đồ thị trong hình vẽ sau là của hàm số nào? || Đường cong trong hình vẽ sau là đồ thị của hàm số nào dưới đây? || Hàm số nào dưới đây có đồ thị như hình vẽ sau?
Dựa vào đồ thị dưới đây, khẳng định nào sau đây về hàm số ĐÚNG? || Quan sát đồ thị dưới đây và cho biết khẳng định nào về hàm số là ĐÚNG. || Từ đồ thị dưới đây, khẳng định nào về hàm số là ĐÚNG? || Dựa vào đồ thị dưới đây, chọn khẳng định ĐÚNG về hàm số.
Một vật dao động điều hoà có li độ (tính bằng xentimét) ở thời điểm @1 giây được cho bởi || Li độ (tính bằng xentimét) của một vật dao động điều hoà ở thời điểm @1 giây được cho bởi || Một vật dao động điều hoà, li độ (tính bằng xentimét) của vật ở thời điểm @1 giây là
Tính li độ của vật tại thời điểm @1 giây (~1). || Tại thời điểm @1 giây, li độ của vật bằng bao nhiêu (~1)? || Tìm li độ của vật tại thời điểm @1 giây (~1). || Li độ của vật tại thời điểm @1 giây bằng bao nhiêu (~1)?
Tính li độ của vật tại thời điểm @1 giây. || Tại thời điểm @1 giây, li độ của vật bằng bao nhiêu? || Tìm li độ của vật tại thời điểm @1 giây. || Li độ của vật tại thời điểm @1 giây bằng bao nhiêu?
Với @1, nghiệm của phương trình @2 là || Nghiệm của phương trình @2 (với @1) là || Với @1, phương trình @2 có nghiệm là
Giải phương trình @1 (với @2). || Tìm nghiệm của phương trình @1 (với @2). || Nghiệm của phương trình @1 là gì (với @2)? || Phương trình @1 có nghiệm nào sau đây (với @2)?
Giải các phương trình lượng giác sau (với @1). || Tìm nghiệm của các phương trình lượng giác sau (với @1). || Hãy giải các phương trình lượng giác sau (với @1). || Giải các phương trình dưới đây (với @1).
Tìm số nghiệm của phương trình @1 trên nửa khoảng @2. || Phương trình @1 có bao nhiêu nghiệm trên nửa khoảng @2? || Trên nửa khoảng @2, phương trình @1 có bao nhiêu nghiệm? || Số nghiệm của phương trình @1 trên nửa khoảng @2 là bao nhiêu?
Hỏi LẦN ĐẦU TIÊN độ cao đó bằng @1 mét là ở thời điểm nào? || Độ cao đó bằng @1 mét LẦN ĐẦU TIÊN ở thời điểm nào? || Tìm thời điểm LẦN ĐẦU TIÊN độ cao đó bằng @1 mét.
Hỏi lần đầu tiên vật có li độ bằng @1 cm là ở thời điểm nào (~1)? || Vật có li độ bằng @1 cm lần đầu tiên ở thời điểm nào (~1)? || Tìm thời điểm lần đầu tiên vật có li độ bằng @1 cm (~1).
Đồ thị của một hàm số ~1 có đặc điểm hình học nào sau đây? || Đặc điểm hình học nào sau đây là của đồ thị một hàm số ~1? || Đồ thị hàm số ~1 có tính chất hình học nào dưới đây? || Nếu một hàm số là hàm số ~1 thì đồ thị của nó có đặc điểm hình học nào sau đây?
Cho hàm số @1 và phương trình @2. || Xét hàm số @1 và phương trình @2. || Cho biết hàm số @1 và phương trình @2.
# ----- dãy số, cấp số -----
Dãy số nào sau đây là một cấp số ~1? || Trong các dãy số sau, dãy số nào là một cấp số ~1? || Dãy số nào dưới đây là một cấp số ~1? || Trong các dãy số dưới đây, đâu là một cấp số ~1?
Cho cấp số cộng @1 có số hạng đầu @2 và công sai @3. || Xét cấp số cộng @1 có số hạng đầu @2 và công sai @3. || Cấp số cộng @1 có số hạng đầu @2 và công sai @3. || Biết cấp số cộng @1 có công sai @3 và số hạng đầu @2.
Cho cấp số nhân @1 có số hạng đầu @2 và công bội @3. || Xét cấp số nhân @1 có số hạng đầu @2 và công bội @3. || Cấp số nhân @1 có số hạng đầu @2 và công bội @3. || Biết cấp số nhân @1 có công bội @3 và số hạng đầu @2.
Cho cấp số ~1 @1 có @2 và ~2 @3. || Xét cấp số ~1 @1 có @2 và ~2 @3. || Cấp số ~1 @1 có @2 và ~2 @3. || Biết cấp số ~1 @1 có ~2 @3 và @2.
Cho cấp số ~1 @1 có @2 và @3. || Xét cấp số ~1 @1 có @2 và @3. || Cấp số ~1 @1 có @2 và @3. || Biết cấp số ~1 @1 có @2 và @3.
Tính tổng @1 của @2 số hạng đầu tiên. || Tổng @1 của @2 số hạng đầu tiên bằng bao nhiêu? || Tìm tổng @1 của @2 số hạng đầu tiên. || Hãy tính tổng @2 số hạng đầu tiên @1.
Tính tổng của cấp số nhân lùi vô hạn có số hạng đầu @1 và công bội @2. || Tổng của cấp số nhân lùi vô hạn có số hạng đầu @1 và công bội @2 bằng bao nhiêu? || Cho cấp số nhân lùi vô hạn có số hạng đầu @1 và công bội @2. Tính tổng của cấp số nhân đó. || Tìm tổng của cấp số nhân lùi vô hạn, biết số hạng đầu @1 và công bội @2.
Cho dãy số @1 với || Xét dãy số @1 với || Dãy số @1 được cho bởi || Cho dãy số @1 xác định bởi
Cho dãy số @1 và hàm số @2. || Xét dãy số @1 và hàm số @2. || Cho hàm số @2 và dãy số @1.
# ----- quan hệ song song, hình học không gian -----
Cho hình chóp @1 có || Xét hình chóp @1 có || Hình chóp @1 có
Cho hình chóp @1, đáy || Xét hình chóp @1, đáy || Hình chóp @1 có đáy
Cho hình lập phương @1. || Xét hình lập phương @1. || Cho trước hình lập phương @1.
Cho hình lập phương @1 cạnh @2. || Xét hình lập phương @1 cạnh @2. || Hình lập phương @1 có cạnh bằng @2.
Cho hình hộp @1. || Xét hình hộp @1. || Cho trước hình hộp @1.
Trong không gian cho @1 điểm phân biệt, trong đó không có bốn điểm nào đồng phẳng. || Trong không gian có @1 điểm phân biệt, trong đó không có bốn điểm nào đồng phẳng. || Xét @1 điểm phân biệt trong không gian sao cho không có bốn điểm nào đồng phẳng.
Hỏi có bao nhiêu mặt phẳng đi qua ba trong @1 điểm đó? || Có tất cả bao nhiêu mặt phẳng đi qua ba trong @1 điểm đó? || Số mặt phẳng đi qua ba trong @1 điểm đó là bao nhiêu?
Có bao nhiêu mặt phẳng đi qua ba trong @1 điểm đó? || Hỏi có tất cả bao nhiêu mặt phẳng đi qua ba trong @1 điểm đó? || Số mặt phẳng đi qua ba trong @1 điểm đó là bao nhiêu?
Cho hai mặt phẳng phân biệt @1 và @2, || Xét hai mặt phẳng phân biệt @1 và @2, || Hai mặt phẳng @1 và @2 phân biệt,
Hình chóp ~1 có bao nhiêu mặt bên? || Hỏi hình chóp ~1 có bao nhiêu mặt bên? || Số mặt bên của hình chóp ~1 là bao nhiêu? || Một hình chóp ~1 có tất cả bao nhiêu mặt bên?
Ba điểm nào dưới đây không xác định một mặt phẳng? || Bộ ba điểm nào dưới đây không xác định một mặt phẳng? || Hỏi ba điểm nào sau đây không xác định một mặt phẳng? || Trong các bộ ba điểm dưới đây, bộ nào không xác định một mặt phẳng?
Trong không gian, cho hai đường thẳng @1, @2 và mặt phẳng @3. Mệnh đề nào đúng? || Trong không gian, cho hai đường thẳng @1, @2 và mặt phẳng @3. Mệnh đề nào sau đây đúng? || Cho hai đường thẳng @1, @2 và mặt phẳng @3 trong không gian. Khẳng định nào đúng? || Trong không gian, xét hai đường thẳng @1, @2 và mặt phẳng @3. Chọn mệnh đề đúng.
Chứng minh rằng ~1. || Chứng tỏ rằng ~1. || Hãy chứng minh rằng ~1.
Chứng minh ~1. || Chứng minh rằng ~1. || Chứng tỏ ~1. || Hãy chứng minh ~1.
Tìm giao tuyến của @1 và @2. || Xác định giao tuyến của hai mặt phẳng @1 và @2. || Hãy tìm giao tuyến của @1 và @2. || Giao tuyến của @1 và @2 là đường thẳng nào?
Tìm giao điểm của ~1. || Xác định giao điểm của ~1. || Hãy tìm giao điểm của ~1.
Xác định ~1. || Hãy xác định ~1. || Tìm ~1.
Điều kiện nào sau đây ĐỦ để kết luận ~1? || Để kết luận ~1, điều kiện nào sau đây là ĐỦ? || Trong các điều kiện sau, điều kiện nào ĐỦ để kết luận ~1?
Hình chiếu vuông góc của điểm @1 trên mặt phẳng @2 là || Trên mặt phẳng @2, hình chiếu vuông góc của điểm @1 là || Điểm @1 có hình chiếu vuông góc trên mặt phẳng @2 là
Hai mặt phẳng gọi là ~1 với nhau khi nào? || Khi nào hai mặt phẳng được gọi là ~1 với nhau? || Hai mặt phẳng được gọi là ~1 với nhau nếu điều nào sau đây xảy ra?
Đường thẳng @1 gọi là song song với mặt phẳng @2 khi nào? || Khi nào đường thẳng @1 được gọi là song song với mặt phẳng @2? || Đường thẳng @1 được gọi là song song với mặt phẳng @2 nếu điều nào sau đây xảy ra?
Tính thể tích khối chóp cụt đều có hai đáy là hai hình vuông cạnh @1 và @2, chiều cao bằng @3. || Một khối chóp cụt đều có hai đáy là hai hình vuông cạnh @1 và @2, chiều cao bằng @3. Tính thể tích của khối chóp cụt đó. || Tìm thể tích của khối chóp cụt đều có chiều cao bằng @3, hai đáy là hai hình vuông cạnh @1 và @2. || Thể tích của khối chóp cụt đều có hai đáy là hai hình vuông cạnh @1 và @2, chiều cao bằng @3 là bao nhiêu?
Tính thể tích của khối chóp ĐỀU ban đầu (trước khi cắt). || Tìm thể tích của khối chóp ĐỀU ban đầu (trước khi cắt). || Khối chóp ĐỀU ban đầu (trước khi cắt) có thể tích bằng bao nhiêu? || Hỏi khối chóp ĐỀU ban đầu (trước khi cắt) có thể tích bằng bao nhiêu?
Một khối chóp cụt đều có hai đáy là hai hình vuông cạnh @1 và @2, chiều cao bằng @3. || Cho khối chóp cụt đều có chiều cao bằng @3, hai đáy là hai hình vuông cạnh @1 và @2. || Xét một khối chóp cụt đều có hai đáy là hai hình vuông cạnh @1 và @2, chiều cao bằng @3.
Tính thể tích của ~1 có đáy ~2. || Tìm thể tích của ~1 có đáy ~2. || Thể tích của ~1 có đáy ~2 bằng bao nhiêu? || Cho ~1 có đáy ~2. Tính thể tích của khối đó.
# ----- giới hạn, liên tục -----
Một quả bóng được thả rơi từ độ cao @1 mét. || Thả một quả bóng rơi từ độ cao @1 mét. || Từ độ cao @1 mét, người ta thả rơi một quả bóng. || Một bạn thả rơi một quả bóng từ độ cao @1 mét.
Nếu quá trình khuấy kéo dài vô hạn thì nồng độ muối tiến tới giá trị nào? || Khi quá trình khuấy kéo dài vô hạn, nồng độ muối tiến tới giá trị nào? || Nồng độ muối tiến tới giá trị nào nếu quá trình khuấy kéo dài vô hạn? || Hỏi nồng độ muối dần tới giá trị nào khi quá trình khuấy kéo dài vô hạn?
Khi thời gian nuôi cấy kéo dài vô hạn thì số lượng vi khuẩn tiến tới giá trị nào (~1)? || Nếu thời gian nuôi cấy kéo dài vô hạn thì số lượng vi khuẩn tiến tới giá trị nào (~1)? || Số lượng vi khuẩn tiến tới giá trị nào khi thời gian nuôi cấy kéo dài vô hạn (~1)?
Hàm số nào sau đây liên tục trên @1? || Trong các hàm số sau, hàm số nào liên tục trên @1? || Hàm số nào dưới đây liên tục trên @1? || Trong các hàm số dưới đây, hàm số nào liên tục trên @1?
Hàm số nào sau đây KHÔNG liên tục trên @1? || Trong các hàm số sau, hàm số nào KHÔNG liên tục trên @1? || Hàm số nào dưới đây KHÔNG liên tục trên @1?
Hàm số @1 gián đoạn tại điểm nào sau đây? || Cho hàm số @1. Hàm số gián đoạn tại điểm nào sau đây? || Điểm nào sau đây là điểm gián đoạn của hàm số @1? || Hỏi hàm số @1 gián đoạn tại điểm nào dưới đây?
Cho hàm số @1 khi @2 và @3. || Xét hàm số @1 khi @2 và @3. || Hàm số @1 khi @2 và @3.
Cho hai hàm số @1 và @2. || Xét hai hàm số @1 và @2. || Hai hàm số được cho bởi @1 và @2.
Tìm @1 để hàm số liên tục tại @2. || Với giá trị nào của @1 thì hàm số liên tục tại @2? || Hàm số liên tục tại @2 khi @1 bằng bao nhiêu? || Xác định giá trị của @1 để hàm số liên tục tại @2.
Xét tính liên tục của hàm số tại @1. || Hàm số có liên tục tại @1 hay không? || Hãy xét tính liên tục của hàm số tại @1.
# ----- mũ, lôgarit -----
Với @1, biểu thức @2 được viết dưới dạng luỹ thừa với số mũ hữu tỉ là || Cho @1. Viết biểu thức @2 dưới dạng luỹ thừa với số mũ hữu tỉ, ta được || Dạng luỹ thừa với số mũ hữu tỉ của biểu thức @2 (với @1) là || Với @1, viết @2 dưới dạng luỹ thừa với số mũ hữu tỉ, ta được
Với @1, rút gọn biểu thức @2. || Cho @1. Rút gọn biểu thức @2. || Rút gọn biểu thức @2 (với @1). || Với @1, biểu thức @2 bằng biểu thức nào sau đây?
Một người gửi tiết kiệm @1 triệu đồng theo thể thức lãi kép với lãi suất @2 một năm. || Bác Hoà gửi tiết kiệm @1 triệu đồng theo thể thức lãi kép với lãi suất @2 một năm. || Một người gửi @1 triệu đồng vào ngân hàng theo thể thức lãi kép với lãi suất @2 một năm. || Theo thể thức lãi kép với lãi suất @2 một năm, một người gửi tiết kiệm @1 triệu đồng.
Sau @1 năm, số tiền cả vốn lẫn lãi người đó nhận được là || Số tiền cả vốn lẫn lãi người đó nhận được sau @1 năm là || Hỏi sau @1 năm, người đó nhận được cả vốn lẫn lãi bao nhiêu tiền?
Tính số tiền cả vốn lẫn lãi người đó nhận được sau @1 năm (~1). || Sau @1 năm, người đó nhận được cả vốn lẫn lãi bao nhiêu tiền (~1)? || Tìm số tiền cả vốn lẫn lãi người đó nhận được sau @1 năm (~1).
Hỏi sau bao nhiêu năm người đó nhận được @1 triệu đồng? || Sau bao nhiêu năm thì người đó nhận được @1 triệu đồng? || Để nhận được @1 triệu đồng, người đó phải gửi bao nhiêu năm?
Giá trị của @1 bằng || Tính @1, ta được kết quả là || @1 bằng || Giá trị của @1 là
Tính giá trị của biểu thức @1. || Biểu thức @1 có giá trị bằng bao nhiêu? || Giá trị của biểu thức @1 bằng bao nhiêu? || Hãy tính giá trị của biểu thức @1.
Tính giá trị của @1. || Tính @1. || @1 bằng bao nhiêu? || Giá trị của @1 bằng bao nhiêu?
Với @1, @2 và @3, @4, @5 thoả mãn điều kiện có nghĩa, khẳng định nào sau đây ĐÚNG? || Cho @1, @2 và @3, @4, @5 thoả mãn điều kiện có nghĩa. Khẳng định nào sau đây ĐÚNG? || Với @1, @2 và @3, @4, @5 thoả mãn điều kiện có nghĩa, khẳng định nào dưới đây ĐÚNG? || Cho @1, @2 và @3, @4, @5 thoả mãn điều kiện có nghĩa. Chọn khẳng định ĐÚNG.
Một trận động đất có cường độ gấp @1 lần cường độ chuẩn thì có độ lớn bằng || Độ lớn của một trận động đất có cường độ gấp @1 lần cường độ chuẩn bằng || Nếu cường độ của một trận động đất gấp @1 lần cường độ chuẩn thì độ lớn của nó bằng
Cường độ trận @1 gấp bao nhiêu lần cường độ trận @2? || Hỏi cường độ trận @1 gấp bao nhiêu lần cường độ trận @2? || Trận @1 có cường độ gấp bao nhiêu lần trận @2?
Tính độ pH của dung dịch đó. || Độ pH của dung dịch đó bằng bao nhiêu? || Tìm độ pH của dung dịch đó.
Tính nồng độ ion hiđrô của dung dịch này. || Tìm nồng độ ion hiđrô của dung dịch này. || Nồng độ ion hiđrô của dung dịch này bằng bao nhiêu?
Công thức tính khối lượng chất phóng xạ còn lại sau @1 ngày là || Khối lượng chất phóng xạ còn lại sau @1 ngày được tính bởi công thức || Sau @1 ngày, khối lượng chất phóng xạ còn lại được tính theo công thức
Hỏi sau @1 ngày thì khối lượng chất phóng xạ còn lại bao nhiêu gam? || Sau @1 ngày, khối lượng chất phóng xạ còn lại là bao nhiêu gam? || Tính khối lượng (đơn vị: gam) chất phóng xạ còn lại sau @1 ngày.
Giải phương trình @1 (~1). || Tìm nghiệm của phương trình @1 (~1). || Nghiệm của phương trình @1 là bao nhiêu (~1)?
Giải phương trình @1. || Tìm nghiệm của phương trình @1. || Nghiệm của phương trình @1 là gì? || Hãy giải phương trình @1.
Giải các phương trình và bất phương trình sau. || Hãy giải các phương trình và bất phương trình sau. || Giải các phương trình, bất phương trình dưới đây.
Sau bao lâu thì số vi khuẩn đạt @1 con? || Hỏi sau bao lâu thì số vi khuẩn đạt @1 con? || Số vi khuẩn đạt @1 con sau bao lâu? || Cần bao lâu để số vi khuẩn đạt @1 con?
Sau bao nhiêu giờ thì số vi khuẩn đạt @1 con? || Hỏi sau bao nhiêu giờ thì số vi khuẩn đạt @1 con? || Số vi khuẩn đạt @1 con sau bao nhiêu giờ?
Cho @1, @2 và các số thực dương @3, @4. || Xét các số @1, @2 và các số thực dương @3, @4. || Với @1, @2 và @3, @4 là các số thực dương, xét các phát biểu dưới đây.
# ----- đạo hàm -----
Một chất điểm chuyển động thẳng có phương trình quãng đường || Cho một chất điểm chuyển động thẳng có phương trình quãng đường || Phương trình quãng đường của một chất điểm chuyển động thẳng là || Xét một chất điểm chuyển động thẳng có phương trình quãng đường
Một chất điểm chuyển động theo phương trình || Cho một chất điểm chuyển động theo phương trình || Phương trình chuyển động của một chất điểm là || Xét một chất điểm chuyển động theo phương trình
Vận tốc TỨC THỜI của chất điểm tại thời điểm @1 được tính bằng đại lượng nào sau đây? || Đại lượng nào sau đây cho biết vận tốc TỨC THỜI của chất điểm tại thời điểm @1? || Tại thời điểm @1, vận tốc TỨC THỜI của chất điểm được tính bằng đại lượng nào dưới đây?
Tính ~1 tức thời của chất điểm tại thời điểm @1 giây (~2). || Tại thời điểm @1 giây, ~1 tức thời của chất điểm bằng bao nhiêu (~2)? || Tìm ~1 tức thời của chất điểm tại thời điểm @1 giây (~2). || ^1 tức thời của chất điểm tại thời điểm @1 giây bằng bao nhiêu (~2)?
Tính ~1 tức thời của chất điểm tại thời điểm @1 giây (~2@2). || Tại thời điểm @1 giây, ~1 tức thời của chất điểm bằng bao nhiêu (~2@2)? || Tìm ~1 tức thời của chất điểm tại thời điểm @1 giây (~2@2). || ^1 tức thời của chất điểm tại thời điểm @1 giây bằng bao nhiêu (~2@2)?
Đạo hàm của hàm số tại @1 được định nghĩa là giới hạn nào sau đây? || Theo định nghĩa, đạo hàm của hàm số tại @1 là giới hạn nào sau đây? || Giới hạn nào sau đây là định nghĩa đạo hàm của hàm số tại @1?
Hệ số góc của tiếp tuyến của @1 tại điểm có hoành độ @2 bằng bao nhiêu? || Tiếp tuyến của @1 tại điểm có hoành độ @2 có hệ số góc bằng bao nhiêu? || Tính hệ số góc của tiếp tuyến của @1 tại điểm có hoành độ @2. || Tìm hệ số góc của tiếp tuyến với @1 tại điểm có hoành độ @2.
Dùng định nghĩa, tính đạo hàm của hàm số @1 tại điểm @2. || Tính đạo hàm của hàm số @1 tại điểm @2 bằng định nghĩa. || Bằng định nghĩa, hãy tính đạo hàm của hàm số @1 tại @2. || Cho hàm số @1. Dùng định nghĩa, tính đạo hàm của hàm số tại điểm @2.
Tính hệ số góc của tiếp tuyến của đồ thị hàm số tại điểm có hoành độ @1. || Tiếp tuyến của đồ thị hàm số tại điểm có hoành độ @1 có hệ số góc bằng bao nhiêu? || Hệ số góc của tiếp tuyến của đồ thị hàm số tại điểm có hoành độ @1 bằng bao nhiêu? || Tìm hệ số góc của tiếp tuyến của đồ thị hàm số tại điểm có hoành độ @1.
Viết phương trình tiếp tuyến của đồ thị hàm số @1 tại điểm có hoành độ @2. || Tìm phương trình tiếp tuyến của đồ thị hàm số @1 tại điểm có hoành độ @2. || Cho hàm số @1. Viết phương trình tiếp tuyến của đồ thị hàm số tại điểm có hoành độ @2. || Tiếp tuyến của đồ thị hàm số @1 tại điểm có hoành độ @2 có phương trình nào sau đây?
Tính đạo hàm của hàm số @1. || Tìm đạo hàm của hàm số @1. || Đạo hàm của hàm số @1 là hàm số nào? || Hàm số @1 có đạo hàm là gì?
Tính đạo hàm cấp hai @1. || Tìm đạo hàm cấp hai @1. || Đạo hàm cấp hai @1 bằng biểu thức nào? || Hãy tính đạo hàm cấp hai @1.
Cho hàm số @1 có đồ thị @2. || Xét hàm số @1 có đồ thị @2. || Gọi @2 là đồ thị của hàm số @1. || Hàm số @1 có đồ thị @2.
Cho hàm số @1 xác định trên || Xét hàm số @1 xác định trên || Hàm số @1 xác định trên
Cho hàm số @1. || Xét hàm số @1. || Hàm số được cho bởi @1.
# ----- toạ độ trong không gian lớp 12 -----
Trong không gian @1, cho || Trong không gian với hệ toạ độ @1, cho || Trong không gian @1, xét || Trong không gian toạ độ @1, cho
Toạ độ của vectơ @1 là || Vectơ @1 có toạ độ là || Khi đó, vectơ @1 có toạ độ là
Độ dài đoạn thẳng @1 bằng || Đoạn thẳng @1 có độ dài bằng || Khi đó, độ dài đoạn thẳng @1 bằng
Tổng @1 bằng vectơ nào sau đây? || Vectơ nào sau đây bằng tổng @1? || Tổng các vectơ @1 bằng vectơ nào dưới đây? || Hỏi @1 bằng vectơ nào sau đây?
Cho hai biến cố @1 và @2 với @3 và @4. || Xét hai biến cố @1 và @2 với @3 và @4. || Hai biến cố @1 và @2 có @3 và @4. || Cho hai biến cố @1 và @2, biết @3 và @4.
# ----- các bài còn lại của lớp 10, chương 1 đến 5 -----
Phát biểu bằng lời mệnh đề: @1. || Mệnh đề @1 được phát biểu bằng lời là || Cách phát biểu bằng lời của mệnh đề @1 là || Hãy phát biểu bằng lời mệnh đề: @1.
Cho @1 là một số tự nhiên và hai mệnh đề || Xét số tự nhiên @1 và hai mệnh đề || Với @1 là một số tự nhiên, cho hai mệnh đề
Xét tính đúng sai của mệnh đề @1. || Mệnh đề @1 đúng hay sai? || Hãy cho biết mệnh đề @1 đúng hay sai.
Xét tính đúng sai của mệnh đề đảo @1. || Mệnh đề đảo @1 đúng hay sai? || Hãy cho biết mệnh đề đảo @1 đúng hay sai.
Dùng kí hiệu @1 hoặc @2 để viết mỗi mệnh đề sau và xét tính đúng sai của nó. || Viết mỗi mệnh đề sau bằng cách dùng kí hiệu @1 hoặc @2 rồi cho biết mệnh đề đó đúng hay sai. || Hãy viết các mệnh đề sau dưới dạng kí hiệu @1 hoặc @2 và xét tính đúng sai của mỗi mệnh đề.
Liệt kê các phần tử của tập hợp @1, ta được || Tập hợp @1 viết dưới dạng liệt kê các phần tử là || Viết tập hợp @1 bằng cách liệt kê các phần tử, ta được || Dạng liệt kê các phần tử của tập hợp @1 là
Tập hợp @1 được viết dưới dạng chỉ ra tính chất đặc trưng của các phần tử là || Viết tập hợp @1 bằng cách chỉ ra tính chất đặc trưng của các phần tử, ta được || Dạng chỉ ra tính chất đặc trưng của các phần tử của tập hợp @1 là
Vẽ biểu đồ Venn biểu diễn các tập hợp trên. || Biểu diễn các tập hợp trên bằng biểu đồ Venn. || Hãy vẽ biểu đồ Venn biểu diễn các tập hợp trên.
Tính tổng số học sinh chỉ thích duy nhất một môn. || Có tất cả bao nhiêu học sinh chỉ thích duy nhất một môn? || Tìm số học sinh chỉ thích đúng một môn.
Miền nghiệm của hệ bất phương trình @1 là || Hệ bất phương trình @1 có miền nghiệm là || Cho hệ bất phương trình @1. Miền nghiệm của hệ là
Ghép bất phương trình @1 với bất phương trình nào dưới đây thì được ~1? || Bất phương trình nào dưới đây ghép với bất phương trình @1 thì được ~1? || Để được ~1, cần ghép bất phương trình @1 với bất phương trình nào sau đây?
Số điểm thưởng đội đó nhận được là || Đội đó nhận được số điểm thưởng là || Khi đó, số điểm thưởng của đội là
Chi phí của phương án đó là || Phương án đó có chi phí là || Khi đó, chi phí phải trả là
Tiền lãi của phương án đó là || Phương án đó cho tiền lãi là || Khi đó, tiền lãi thu được là
Biểu thức @1, với @2 thuộc miền nghiệm của hệ @3, đạt giá trị lớn nhất tại điểm nào sau đây? || Với @2 thuộc miền nghiệm của hệ @3, biểu thức @1 đạt giá trị lớn nhất tại điểm nào sau đây? || Tại điểm nào sau đây thì biểu thức @1, với @2 thuộc miền nghiệm của hệ @3, đạt giá trị lớn nhất?
Diện tích khu vực tìm kiếm mở rộng @1 (đơn vị @2, ~1) là || Khu vực tìm kiếm mở rộng @1 có diện tích (đơn vị @2, ~1) là || Khi đó, diện tích khu vực tìm kiếm mở rộng @1 (đơn vị @2, ~1) là
Tính diện tích khu vực tìm kiếm mở rộng @1 (đơn vị @2, ~1). || Diện tích khu vực tìm kiếm mở rộng @1 bằng bao nhiêu (đơn vị @2, ~1)? || Hãy tính diện tích khu vực tìm kiếm mở rộng @1 (đơn vị @2, ~1).
Số tiền lãi của phương án đó là || Phương án đó cho số tiền lãi là || Khi đó, số tiền lãi thu được là
Trong các điểm ~1, có bao nhiêu điểm thuộc miền nghiệm đó? || Có bao nhiêu điểm trong các điểm ~1 thuộc miền nghiệm đó? || Hỏi trong các điểm ~1, có mấy điểm thuộc miền nghiệm đó?
Giá trị của biểu thức @1 bằng || Biểu thức @1 có giá trị bằng || Tính biểu thức @1, ta được kết quả là
Xác định @1. || Tìm @1. || Tính @1. || Giá trị của @1 là bao nhiêu?
Giá trị nào sau đây bằng @1? || Trong các giá trị sau, giá trị nào bằng @1? || Giá trị lượng giác nào dưới đây bằng @1?
Với mọi góc @1 @2, biểu thức @3 luôn nhận giá trị bằng || Khi góc @1 thay đổi @2, biểu thức @3 luôn có giá trị bằng || Biểu thức @3 có giá trị không đổi với mọi góc @1 @2, giá trị đó bằng
Tam giác @1 có ba cạnh tỉ lệ @2. || Cho tam giác @1 có ba cạnh tỉ lệ @2. || Ba cạnh của tam giác @1 tỉ lệ @2. || Xét tam giác @1 có ba cạnh tỉ lệ @2.
Số đo góc lớn nhất của tam giác bằng bao nhiêu độ? || Góc lớn nhất của tam giác có số đo bằng bao nhiêu độ? || Tính số đo (theo độ) góc lớn nhất của tam giác.
Tính tỉ số @1 (~1). || Tỉ số @1 bằng bao nhiêu (~1)? || Tìm tỉ số @1 (~1).
Diện tích của tam giác @1 bằng bao nhiêu? || Tính diện tích của tam giác @1. || Tam giác @1 có diện tích bằng bao nhiêu? || Hỏi tam giác @1 có diện tích bằng bao nhiêu?
Hỏi tàu cách vị trí xuất phát xấp xỉ bao nhiêu kilômet? || Khi đó tàu cách vị trí xuất phát xấp xỉ bao nhiêu kilômet? || Khoảng cách từ tàu đến vị trí xuất phát xấp xỉ bao nhiêu kilômet?
Xác định tính đúng/sai của các phát biểu sau: || Mỗi phát biểu sau đây đúng hay sai? || Xét tính đúng, sai của các phát biểu sau. || Hãy cho biết mỗi phát biểu sau đúng hay sai.
Chiếc diều bay cao bao nhiêu mét so với mặt đất (~1)? || Hỏi chiếc diều ở độ cao bao nhiêu mét so với mặt đất (~1)? || Tính độ cao (theo mét) của chiếc diều so với mặt đất (~1).
Đường mới ngắn hơn đường cũ bao nhiêu ki-lô-mét (~1)? || Hỏi đường mới ngắn hơn đường cũ bao nhiêu ki-lô-mét (~1)? || So với đường cũ, đường mới ngắn hơn bao nhiêu ki-lô-mét (~1)?
Chiều cao @1 của tháp (~1) là || Tháp có chiều cao @1 (~1) là || Khi đó, chiều cao @1 của tháp (~1) là
Sau @1 giờ thì khoảng cách giữa hai tàu là bao nhiêu hải lí (~1)? || Hỏi sau @1 giờ, hai tàu cách nhau bao nhiêu hải lí (~1)? || Khoảng cách giữa hai tàu sau @1 giờ là bao nhiêu hải lí (~1)?
Sau bao nhiêu giờ thì hai tàu cách nhau @1 hải lí (~1)? || Hỏi sau bao nhiêu giờ, hai tàu cách nhau @1 hải lí (~1)? || Hai tàu cách nhau @1 hải lí sau bao nhiêu giờ (~1)?
Ngọn hải đăng cách bờ biển bao nhiêu mét (~1)? || Hỏi ngọn hải đăng cách bờ biển bao nhiêu mét (~1)? || Tính khoảng cách (theo mét) từ ngọn hải đăng đến bờ biển (~1).
Hỏi Bình phải đi bao nhiêu km nữa để đến đích (~1)? || Để đến đích, Bình phải đi thêm bao nhiêu km nữa (~1)? || Quãng đường Bình còn phải đi để đến đích là bao nhiêu km (~1)?
Chiều cao của cây (~1) là || Cây có chiều cao (~1) là || Khi đó, chiều cao của cây (~1) là
Khoảng cách từ @1 đến khinh khí cầu (~1) là || Khinh khí cầu cách @1 một khoảng (~1) là || Khi đó, khoảng cách từ @1 đến khinh khí cầu (~1) là
Khoảng cách từ vòi phun đến mỗi bờ vườn (~1) là || Vòi phun cách mỗi bờ vườn một khoảng (~1) là || Khi đó, khoảng cách từ vòi phun đến mỗi bờ vườn (~1) là
Ước lượng diện tích của xã Dân Hóa cũ (đơn vị @1, ~1). || Hãy ước lượng diện tích của xã Dân Hóa cũ (đơn vị @1, ~1). || Diện tích ước lượng của xã Dân Hóa cũ là bao nhiêu (đơn vị @1, ~1)?
Ước lượng diện tích của xã Dân Hóa cũ (~1 @1) là || Diện tích ước lượng của xã Dân Hóa cũ (~1 @1) là || Khi đó, diện tích ước lượng của xã Dân Hóa cũ (~1 @1) là
Khoảng cách từ @1 đến @2 bằng bao nhiêu mét (~1)? || Hỏi @1 cách @2 bao nhiêu mét (~1)? || Tính khoảng cách (theo mét) từ @1 đến @2 (~1).
Trong các đại lượng sau, đại lượng nào là đại lượng ~1, tức là cần cả độ lớn lẫn hướng để mô tả? || Đại lượng nào sau đây là đại lượng ~1, tức là cần cả độ lớn lẫn hướng để mô tả? || Trong các đại lượng dưới đây, đâu là đại lượng ~1, tức là cần cả độ lớn lẫn hướng để mô tả?
Với ba điểm @1, @2, @3 bất kì, khẳng định nào sau đây ~1? || Cho ba điểm @1, @2, @3 bất kì. Khẳng định nào sau đây ~1? || Với ba điểm bất kì @1, @2, @3, đẳng thức nào dưới đây ~1?
Với ba điểm @1, @2, @3 bất kì, hiệu @4 bằng vectơ nào sau đây? || Cho ba điểm @1, @2, @3 bất kì. Hiệu @4 bằng vectơ nào sau đây? || Với ba điểm bất kì @1, @2, @3, vectơ nào dưới đây bằng hiệu @4?
Trong mặt phẳng toạ độ @1 với hai vectơ đơn vị @2, @3, toạ độ của vectơ @4 là || Trong mặt phẳng toạ độ @1 với hai vectơ đơn vị @2, @3, vectơ @4 có toạ độ là || Trên mặt phẳng toạ độ @1 có hai vectơ đơn vị @2, @3, toạ độ của vectơ @4 là
Sau @1 giờ, ca nô ở vị trí nào? || Hỏi sau @1 giờ, ca nô ở vị trí nào? || Vị trí của ca nô sau @1 giờ là điểm nào?
Tìm ~1 vị trí của ca nô sau @1 giờ. || Sau @1 giờ, ~1 vị trí của ca nô bằng bao nhiêu? || Xác định ~1 vị trí của ca nô sau @1 giờ.
Hỏi so với @1 người ban đầu, phải bổ sung tối thiểu bao nhiêu người để kéo được khẩu pháo? || Để kéo được khẩu pháo, phải bổ sung tối thiểu bao nhiêu người so với @1 người ban đầu? || So với @1 người ban đầu, cần thêm tối thiểu bao nhiêu người để kéo được khẩu pháo?
Cần tối thiểu bao nhiêu người để kéo được khẩu pháo? || Hỏi cần ít nhất bao nhiêu người để kéo được khẩu pháo? || Để kéo được khẩu pháo, cần tối thiểu bao nhiêu người?
Cần tối thiểu tổng cộng bao nhiêu người ở hai nhóm? || Hỏi hai nhóm cần tổng cộng tối thiểu bao nhiêu người? || Tổng số người tối thiểu cần có ở hai nhóm là bao nhiêu?
Cho đoạn thẳng @1. Tập hợp các điểm @2 thoả mãn @3 là || Cho đoạn thẳng @1. Các điểm @2 thoả mãn @3 tạo thành || Xét đoạn thẳng @1. Tập hợp các điểm @2 sao cho @3 là
Một phép đo cho kết quả @1. Giá trị đúng @2 nằm trong khoảng nào? || Kết quả của một phép đo là @1. Giá trị đúng @2 nằm trong khoảng nào? || Một phép đo cho kết quả @1. Hỏi giá trị đúng @2 thuộc khoảng nào sau đây?
Nên dùng số đặc trưng nào để đại diện cho mức đóng góp của khu phố này, và vì sao? || Số đặc trưng nào phù hợp để đại diện cho mức đóng góp của khu phố này, và vì sao? || Để đại diện cho mức đóng góp của khu phố này, nên chọn số đặc trưng nào, và vì sao?
Hãy tính số đặc trưng ~1 phù hợp nhất cho mẫu này. || Tính số đặc trưng ~1 phù hợp nhất cho mẫu này. || Tìm giá trị của số đặc trưng ~1 phù hợp nhất cho mẫu này.
Mẫu số liệu trên có bao nhiêu giá trị bất thường (giá trị ngoại lệ)? || Hỏi mẫu số liệu trên có bao nhiêu giá trị bất thường (giá trị ngoại lệ)? || Có bao nhiêu giá trị bất thường (giá trị ngoại lệ) trong mẫu số liệu trên? || Số giá trị bất thường (giá trị ngoại lệ) của mẫu số liệu trên là bao nhiêu?
Ai bắn ~1 hơn và vì sao? || Xạ thủ nào bắn ~1 hơn, vì sao? || Hỏi ai là người bắn ~1 hơn và vì sao?
Tính độ lệch chuẩn của bạn bắn ~1. || Tìm độ lệch chuẩn của bạn bắn ~1. || Độ lệch chuẩn của bạn bắn ~1 bằng bao nhiêu?
Đọc ba tứ phân vị @1, @2, @3 từ biểu đồ. || Từ biểu đồ, hãy đọc ba tứ phân vị @1, @2, @3. || Dựa vào biểu đồ, xác định ba tứ phân vị @1, @2, @3.
Điểm bắn trong @1 lần của hai xạ thủ An và Bình được ghi lại: || Kết quả bắn trong @1 lần của hai xạ thủ An và Bình như sau: || Dưới đây là điểm bắn trong @1 lần của hai xạ thủ An và Bình:
Khối lượng trung bình của ba nhóm học sinh đó là || Cân nặng trung bình của cả ba nhóm học sinh đó là || Tính chung cả ba nhóm, cân nặng trung bình của mỗi học sinh là
Phương sai của mẫu số liệu trên gần với số nào nhất? || Số nào dưới đây gần với phương sai của mẫu số liệu trên nhất? || Hỏi phương sai của mẫu số liệu trên gần với số nào nhất?
Có bao nhiêu số nguyên thuộc đoạn @1 mà nếu xuất hiện trong mẫu số liệu này thì số đó là giá trị bất thường (giá trị ngoại lệ)? || Hỏi có bao nhiêu số nguyên thuộc đoạn @1 mà nếu xuất hiện trong mẫu số liệu này thì là giá trị bất thường (giá trị ngoại lệ)? || Trong các số nguyên thuộc đoạn @1, có bao nhiêu số mà nếu xuất hiện trong mẫu số liệu này thì là giá trị bất thường (giá trị ngoại lệ)?
Với @1. || Cho @1. || Xét @1.
"""

ANH = r"""
Using a tree diagram, find || Use a tree diagram to find || Draw a tree diagram to find
Using a tree diagram, count || Use a tree diagram to count || Draw a tree diagram to count
According to the principle of small probability, which of the following conclusions is reasonable? || By the principle of small probability, which of the following conclusions is reasonable? || Which of the following conclusions agrees with the principle of small probability?
The set @1 consists of the outcomes favorable to which of the following events? || Which of the following events has @1 as its set of favorable outcomes? || Which of the following events is described by the set @1?
The classical definition of probability applies to an experiment with finitely many outcomes that also satisfies which of the following conditions? || Besides having finitely many outcomes, which of the following conditions must an experiment satisfy for the classical definition of probability to apply? || To use the classical definition of probability, an experiment with finitely many outcomes must also satisfy which of the following conditions?
Which of the following events is described by the set @1? || The set @1 describes which of the following events? || The set @1 consists of the outcomes favorable to which of the following events?
# ----- 01/01/2027 -----
Given an approximation @1 with absolute error @2. Which of the following is the formula for the \textbf{relative error} @3? || The approximation @1 has absolute error @2. Which formula below gives the \textbf{relative error} @3? || Let @2 be the absolute error of the approximation @1. Which of the following formulas is used to find the \textbf{relative error} @3? || Suppose the absolute error of the approximation @1 is @2. The \textbf{relative error} @3 is given by which of the following? || Given the approximation @1 and its absolute error @2, which of the following gives the \textbf{relative error} @3?
For which value of @1 is the predicate @2 a ~1? || For what value of @1 is the predicate @2 a ~1? || The predicate @2 is a ~1 for which value of @1? || Which value of @1 makes the predicate @2 a ~1?
For which value of @1 (@2) is the predicate @3 a ~1? || For what value of @1 (@2) is the predicate @3 a ~1? || The predicate @3 is a ~1 for which value of @1 (@2)?
Which of the following is the negation of the statement: || Which of the following is the correct negation of the statement: || Choose the negation of the statement:
How many elements does the set @1 have? || The set @1 has how many elements? || What is the number of elements of the set @1? || Find the number of elements of the set @1.
How many integers does the set @1 contain? || The set @1 contains how many integers? || How many integers belong to the set @1? || Find the number of integers in the set @1.
How many elements does the largest set @1 satisfying @2 and @3 have? || The largest set @1 satisfying @2 and @3 has how many elements? || What is the number of elements of the largest set @1 satisfying @2 and @3?
How many integers @1 are there such that || How many integers @1 satisfy the condition that || Find the number of integers @1 such that
find the measure of angle @1 (in degrees). || determine the measure of angle @1 (in degrees). || what is the measure of angle @1 (in degrees)?
How many of the following statements are ~1? || Of the following statements, how many are ~1? || Among the following statements, how many are ~1? || How many of the statements below are ~1?
How many integer values of the parameter @1 in the closed interval @2 make || What is the number of integer values of the parameter @1 in the closed interval @2 that make || In the closed interval @2, how many integer values of the parameter @1 make
The figure shows the solution region of which of the following systems of inequalities || The figure represents the solution region of which of the following systems of inequalities || Which of the following systems of inequalities has the solution region shown in the figure
which of the following statements is ~1? || which statement below is ~1? || which one of the following statements is ~1?
By how many kilometers is the new road shorter than the old road || How many kilometers shorter is the new road than the old road || The new road is shorter than the old road by how many kilometers
After how many hours will the two ships be @1 nautical miles apart || How many hours later will the two ships be @1 nautical miles apart || How long, in hours, does it take until the two ships are @1 nautical miles apart
Estimate the area of || Find the approximate area of || Calculate the approximate area of
Find the area of the expanded search zone || Calculate the area of the expanded search zone || Determine the area of the expanded search zone || Work out the area of the expanded search zone
the coordinate pair of the vector @1 is || the vector @1 has coordinates || the coordinates of the vector @1 are
Find the outlier of the data set above. || Identify the outlier of the data set above. || Which value is the outlier of the data set above? || Determine the outlier of the data set above.
Choose the true statement. || Which statement below is true? || Select the true statement.
Which of the following pairs of sets are equal? || Which pair of sets below are equal? || In which of the following pairs are the two sets equal?
How many of the sets are empty? || How many empty sets are there among them? || Among these sets, how many are empty?
How many of the equalities are true? || How many true equalities are there among them? || Among these equalities, how many are true?
The shaded region in the diagram represents which of the following sets? || Which of the following sets is represented by the shaded region in the diagram? || Which set below does the shaded region in the diagram represent?
Which figure below shows || Which of the figures below shows || Which one of the figures below shows
The ordered pair @1 is \textbf{not} a solution of which of the following inequalities? || Which of the following inequalities does \textbf{not} have the ordered pair @1 as a solution? || For which inequality below is the ordered pair @1 \textbf{not} a solution?
Which inequality, when paired with || Which inequality below, when paired with || Which of the following inequalities, when paired with
The solution region of the system of inequalities @1 is || The system of inequalities @1 has as its solution region || Given the system of inequalities @1. Its solution region is
How many integer solutions @1 does the system have? || The system has how many integer solutions @1? || What is the number of integer solutions @1 of the system?
How many vertices does this polygon have? || This polygon has how many vertices? || What is the number of vertices of this polygon?
how many lie in the solution region of the system? || how many belong to the solution region of the system? || how many are in the solution region of the system?
The minimum value of the expression @1 on that region equals || On that region, the minimum value of the expression @1 is || On that region, the expression @1 has minimum value
attains its maximum value at which of the following points? || reaches its maximum value at which of the following points? || has its maximum value at which point below?
Find the maximum value of the expression @1 on || Determine the maximum value of the expression @1 on || What is the maximum value of the expression @1 on
What type of triangle is triangle @1? || Triangle @1 is what type of triangle? || Which type of triangle is triangle @1?
Express @1 in terms of the two vectors @2 and @3. || Write @1 in terms of the two vectors @2 and @3. || Represent @1 in terms of the two vectors @2 and @3.
The angle between the vectors @1 and @2 equals || The vectors @1 and @2 form an angle of || The measure of the angle between the vectors @1 and @2 is
The magnitude of @1 equals || The vector @1 has magnitude || Then the magnitude of @1 is
the measure of angle @1 is || angle @1 measures || angle @1 has measure
Prove that @1. || Show that @1. || Verify that @1.
Write the number @1 in standard form @2 with @3. || Express the number @1 in standard form @2 with @3. || Rewrite the number @1 in standard form @2 with @3.
Using a handheld calculator, compute @1 and round || Use a handheld calculator to compute @1 and round || With a handheld calculator, compute @1 and round
Which measure should be used || Which statistical measure should be used || Which measure is suitable
Who shoots more \textbf{consistently}, and why? || Which of the two shoots more \textbf{consistently}, and why? || Which shooter is more \textbf{consistent}, and why?
How many terms does the expansion of @1 have in total? || The expansion of @1 has how many terms in total? || What is the total number of terms in the expansion of @1?
Find the coefficient of @1 in the expansion of @2. || What is the coefficient of @1 in the expansion of @2? || Determine the coefficient of @1 in the expansion of @2. || In the expansion of @2, find the coefficient of @1.
To keep the gun from sliding down, what tension, in newtons, must each remaining rope bear (~1)? || What tension, in newtons, must each remaining rope bear to keep the gun from sliding down (~1)? || How many newtons of tension must each remaining rope bear so that the gun does not slide down (~1)?
On the new road, how many fewer people are needed (at minimum) to haul the gun than on the old road? || Compared with the old road, how many fewer people are needed (at minimum) to haul the gun on the new road? || By how many people is the minimum number needed to haul the gun reduced on the new road compared with the old road?
Read the three quartiles @1, @2, @3 from the plot. || From the plot, read the three quartiles @1, @2, @3. || Use the plot to read off the three quartiles @1, @2, @3.
the expression @1 always takes the value || the expression @1 always equals || the value of the expression @1 is always
Use the symbol @1 or @2 to write each of the following statements || Write each of the following statements using the symbol @1 or @2 || Rewrite each of the following statements with the symbol @1 or @2
Which number is closest to || Which of the numbers below is closest to || Which one of these numbers is closest to
Among the points ~1, how many lie in that solution region? || How many of the points ~1 lie in that solution region? || Find how many of the points ~1 lie in that solution region.
Using a scientific calculator, the value of @1 (~1) is || Computed with a scientific calculator, the value of @1 (~1) is || The value of @1 obtained with a scientific calculator (~1) is
Approximately how many kilometers is the ship from its starting position? || About how many kilometers is the ship from its starting position? || What is the approximate distance, in kilometers, from the ship to its starting position?
After @1 hours, what is the distance between the two boats, in nautical miles (~1)? || What is the distance between the two boats after @1 hours, in nautical miles (~1)? || Find the distance between the two boats after @1 hours, in nautical miles (~1).
After how many hours will the two ships be @1 nautical miles apart (~1)? || How many hours will it take for the two ships to be @1 nautical miles apart (~1)?
How many meters is the lighthouse from the coast (~1)? || Find the distance, in meters, from the lighthouse to the coast (~1).
Find the area of the expanded search zone @1 (~1 @2, ~2). || What is the area of the expanded search zone @1 (~1 @2, ~2)?
At least how many pumping stations are needed ~1? || What is the minimum number of pumping stations needed ~1? || Find the minimum number of pumping stations needed ~1.
How many degrees is this angle (~1)? || Find the measure of this angle in degrees (~1). || What is the measure of this angle in degrees (~1)?
To go straight from @1 to @2, on what bearing, in degrees, must the team travel (~1)? || On what bearing, in degrees, must the team travel to go straight from @1 to @2 (~1)?
By how many meters of pipe is the detour through @1 longer than the straight route from @2 to @3 (~1)? || How many more meters of pipe does the detour through @1 need than the straight route from @2 to @3 (~1)?
Find that value. || What is that value? || Determine that value.
Compared with the initial @1 people, at least how many more people are needed to haul the gun? || At least how many more people are needed to haul the gun, compared with the initial @1 people? || What is the minimum number of additional people, compared with the initial @1 people, needed to haul the gun?
Using a handheld calculator, compute @1 and round the result to ~1. || Use a handheld calculator to compute @1 and round the result to ~1.
Consider the following data set: || Given the following data set: || The following data set is given:
How many branches does that tree diagram have at the last level? || Find the number of branches of that tree diagram at the last level. || At the last level, how many branches does that tree diagram have?
Determine whether the ~1 @1 is true or false. || Is the ~1 @1 true or false? || State whether the ~1 @1 is true or false.
the coordinate pair of the vector @1 is || the vector @1 has the coordinate pair
How many integer values of the parameter @1 in the closed interval @2 make the statement @3 true? || Find the number of integer values of the parameter @1 in the closed interval @2 that make the statement @3 true.
How many more km must Binh walk to reach the destination (~1)? || To reach the destination, how many more km must Binh walk (~1)? || Find how many more km Binh must walk to reach the destination (~1).
How high is the kite above the ground (~1)? || Find the height of the kite above the ground (~1). || What is the height of the kite above the ground (~1)?
After @1 h, where is the motorboat? || Where is the motorboat after @1 h? || What is the position of the motorboat after @1 h?
At least how many people are needed to haul the gun? || What is the minimum number of people needed to haul the gun? || Find the minimum number of people needed to haul the gun.
At least how many people in total are needed in the two groups? || What is the minimum total number of people needed in the two groups? || Find the minimum total number of people needed in the two groups.
In how many ways can one travel from @1 to @2? || How many ways are there to travel from @1 to @2? || Find the number of ways to travel from @1 to @2.
In how many ways can the customer choose? || How many ways are there for the customer to choose? || Find the number of ways the customer can choose.
Write the number @1 in standard form @2 with @3. || Express the number @1 in standard form @2 with @3.
Which measure should be used to represent ~1, and why? || Which measure best represents ~1, and why?
Which number is closest to the variance of the data set above? || The variance of the data set above is closest to which number?
Given two distinct points @1, @2. || Let @1, @2 be two distinct points. || Consider two distinct points @1, @2.
Given the sets @1 and @2, where || Consider the sets @1 and @2, where
The expression @1, where @2 lies in the solution region of the system @3, attains its maximum value at which of the following points? || At which of the following points does the expression @1, where @2 lies in the solution region of the system @3, attain its maximum value?
Which inequality, when paired with the inequality @1, gives ~1? || Which inequality gives ~1 when paired with the inequality @1?
In which interval does the true value @1 lie? || The true value @1 lies in which interval? || To which interval does the true value @1 belong?
According to the ~1, which of the following statements is true? || Which of the following statements is true according to the ~1? || Based on the ~1, which of the following statements is true?
Use a calculator to compute @1 and round the result to ~1. || Compute @1 with a calculator and round the result to ~1. || Using a calculator, compute @1 and round the result to ~1.
Determine whether each of the following statements is true or false: || Is each of the following statements true or false? || State whether each of the following statements is true or false.
For every angle @1 @2, the expression @3 always takes the value || The expression @3 takes the same value for every angle @1 @2; that value is
By how many kilometers is the new road shorter than the old road (~1)? || How many kilometers shorter is the new road than the old road (~1)?
The shaded region in the diagram represents which of the following sets? || Which of the following sets is represented by the shaded region in the diagram?
Who shoots more ~1, and why? || Of the two shooters, who shoots more ~1, and why?
Consider the inequality @1. || Given the inequality @1. || Let us consider the inequality @1.
What is ~1 (~2)? || Find ~1 (~2). || Determine ~1 (~2).
Which of the following situations requires ~1? || Which one of the following situations requires ~1? || Among the following situations, which one requires ~1?
What is the value of @1? || Find the value of @1. || Calculate @1. || Evaluate @1.
What is the result? || Give the result. || Which result is obtained?
What is ~1? || Find ~1. || Determine ~1.
How many integer values of the parameter @1 in @2 are there such that ~1? || Find the number of integer values of the parameter @1 in @2 such that ~1. || For how many integer values of the parameter @1 in @2 is it the case that ~1?
How many positive integers @1 make ~1? || Find the number of positive integers @1 that make ~1. || Determine how many positive integers @1 make ~1.
How many of the statements are true? || Find the number of true statements. || Among these statements, how many are true?
How many outliers does the data set above have? || Find the number of outliers of the data set above. || Determine how many outliers the data set above has.
How many diagonals does a convex polygon with @1 sides have? || Find the number of diagonals of a convex polygon with @1 sides. || A convex polygon has @1 sides. How many diagonals does it have?
How many integers @1 satisfy @2? || Find the number of integers @1 satisfying @2. || Determine how many integers @1 satisfy @2.
How many sets @1 satisfy @2? || Find the number of sets @1 satisfying @2. || Determine how many sets @1 satisfy @2.
How many elements does @1 have? || Find the number of elements of @1. || Determine how many elements @1 has.
How many triangles have their three vertices among these points? || Find the number of triangles whose three vertices are among these points. || Determine how many triangles have their three vertices among these points.
Which of the following systems of inequalities correctly describes ~1? || Which system of inequalities below correctly describes ~1? || Among the following systems of inequalities, which one correctly describes ~1?
Which of the following inequalities expresses ~1? || Which inequality below expresses ~1? || Among the following inequalities, which one expresses ~1?
Which of the following pairs @1 represents ~1? || Which pair @1 below represents ~1? || Among the following pairs @1, which one represents ~1?
Which of the following points lies in ~1? || Which point below lies in ~1? || Among the following points, which one lies in ~1?
Which of the following is ~1? || Which one of the following is ~1? || Among the options below, which one is ~1?
In which of the following situations is ~1? || In which situation below is ~1? || Among the following situations, in which one is ~1?
To maximize the profit, how many tons ~1? || How many tons ~1 in order to maximize the profit? || In order to maximize the profit, how many tons ~1?
To minimize the cost, how many bags ~1? || How many bags ~1 in order to minimize the cost? || In order to minimize the cost, how many bags ~1?
To receive the maximum bonus score, how many liters ~1? || How many liters ~1 in order to receive the maximum bonus score? || In order to receive the maximum bonus score, how many liters ~1?
Using a handheld calculator, compute @1. || Use a handheld calculator to compute @1. || Compute @1 with a handheld calculator.
Using a calculator, compute @1 (~1). || Use a calculator to compute @1 (~1). || Compute @1 with a calculator (~1).
Write the set @1 by listing its elements. || List the elements of the set @1. || Express the set @1 by listing its elements.
Listing the elements of the set @1, we get || The set @1 written by listing its elements is || By listing its elements, the set @1 can be written as
The solution region of the system of inequalities @1 is || The system of inequalities @1 has as its solution region
Express the following statement in words: || State the following proposition in words: || Write the following statement in words:
The value of the expression @1 is || The expression @1 has the value || Evaluating the expression @1, we obtain
The value of @1 is approximately || Approximately, the value of @1 is || To the required accuracy, @1 is approximately
The value of @1 is || @1 has the value || Evaluating @1, we obtain
The value of @1 equals || @1 is equal to || Evaluating @1, we obtain
The area of triangle @1 equals || Triangle @1 has area || Hence the area of triangle @1 equals
The set @1 is || Hence the set @1 is || We have that the set @1 is
Simplify the expression @1. || Reduce the expression @1 to its simplest form. || Write the expression @1 in its simplest form.
Given an approximation @1 with ~1 @2. || Suppose that @1 is an approximation with ~1 @2. || An approximation @1 has ~1 @2.
Given an exact number @1 and its approximation @2. || Consider the exact number @1 and its approximation @2. || The exact number @1 has the approximation @2.
Given two parallel lines @1 and @2. || Lines @1 and @2 are parallel. || Consider two parallel lines @1 and @2.
Given the expression @1. || Consider the expression @1. || Let us consider the expression @1.
Given segment @1. || Consider segment @1. || Let segment @1 be given.
Given the predicate @1 with || Consider the predicate @1 with
Given the predicate @1. || Consider the predicate @1.
Given the following statements: || Consider the following statements: || The following statements are given:
Consider the following data set of @1 values: || The following data set has @1 values: || Given the following data set of @1 values:
Given an acute angle @1 with @2. || Let @1 be an acute angle with @2. || Suppose that @1 is an acute angle with @2.
Given an acute angle @1. || Let @1 be an acute angle. || Consider an acute angle @1.
Given @1. || Suppose that @1. || It is given that @1.
Triangle @1 has @2, @3, @4. || In triangle @1, @2, @3, @4. || Let triangle @1 have @2, @3, @4. || Consider triangle @1 with @2, @3, @4.
Triangle @1 has @2, @3 and @4. || In triangle @1, @2, @3 and @4. || Let triangle @1 have @2, @3 and @4. || Consider triangle @1 with @2, @3 and @4.
Triangle @1 has @2, @3. || In triangle @1, @2, @3. || Let triangle @1 have @2, @3. || Consider triangle @1 with @2, @3.
Triangle @1 has side lengths in the ratio @2. || The side lengths of triangle @1 are in the ratio @2. || Consider triangle @1 with side lengths in the ratio @2.
Triangle @1 is right-angled at @2 with @3. || Let triangle @1 be right-angled at @2 with @3. || Consider triangle @1, right-angled at @2, with @3.
Triangle @1 is inscribed in || Suppose that triangle @1 is inscribed in || A triangle @1 is inscribed in
In triangle @1, @2, @3 and @4. || Triangle @1 has @2, @3 and @4. || Consider triangle @1 with @2, @3 and @4.
For any three points @1, @2, @3, ~1? || Let @1, @2, @3 be any three points. Then ~1? || Given any three points @1, @2, @3, ~1?
Roll a fair die @1 times. || A fair die is rolled @1 times. || Someone rolls a fair die @1 times.
Set up a system of inequalities that describes the conditions of the problem. || Write a system of inequalities describing the conditions of the problem. || Describe the conditions of the problem by a system of inequalities.
A person on a diet needs || Someone on a diet needs || A person following a diet needs
A livestock cooperative plans to mix || A livestock cooperative wants to mix || A livestock cooperative is going to mix
In a mixology contest, each team || In a drink-mixing contest, each team || At a mixology contest, each team
A workshop has || A certain workshop has || There is a workshop that has
The sample space of the experiment is || The sample space of this experiment is || What is the sample space of the experiment?
The number of elements of the sample space is || How many elements does the sample space have? || The sample space of this experiment has how many elements?
The ~1 (~2) is || Hence the ~1 (~2) is || It follows that the ~1 (~2) is
The ~1 is || Hence the ~1 is || It follows that the ~1 is
"""


def doc(khoi):
    """Tách bảng mẫu thành danh sách (câu gốc, [các cách viết])."""
    return [[x.strip() for x in d.split("||")] for d in khoi.strip().split("\n") if d.strip() and not d.startswith("#")]
