"""Quiz theo từng phần của lớp 08/01/2027 + sửa câu lỗi trong ngân hàng quiz theo quy trình.

Chạy riêng: python _tools/quiz_lop.py   (ghi quiz-lop-data.js, sửa quiz-e2e-data.js tại chỗ)
build_slides.py cũng gọi sua_ngan_hang() và ghi_lop() khi sinh lại site.
Mỗi câu: (câu hỏi, đáp án đúng, [3 phương án sai], giải thích, slide). Trang quiz tự đảo thứ tự phương án."""
import json, pathlib, re

LOP = 'Lớp đào tạo 08/01/2027'
PHAN = [
 (1, 'Kế hoạch thí điểm, giới thiệu chung, quản trị', [
  ('Điểm bán đang thí điểm POS được bán trên phần mềm PRS khi nào?', 'Khi có thông báo chuyển của Ban chỉ đạo',
   ['Khi quầy đông khách và cần bán cho nhanh hơn', 'Khi cửa hàng trưởng thấy cần thiết', 'Khi khách hàng yêu cầu'],
   'PRS chỉ để dự phòng. Điểm bán không tự ý chuyển khi chưa có thông báo của Ban chỉ đạo.', '4'),
  ('Quầy vừa bán xong một đơn. Tồn kho trên máy thay đổi thế nào?', 'Giảm ngay theo số hàng vừa bán',
   ['Chỉ giảm sau khi nhân viên kết ca', 'Chỉ giảm khi lập thêm phiếu xuất kho', 'Chỉ giảm khi Bưu điện tỉnh xác nhận'],
   'Màn hình bán hàng và trang quản trị dùng chung dữ liệu: bán xong một đơn thì tồn kho giảm.', '6'),
  ('Bưu điện tỉnh A có xem được doanh thu của Bưu điện tỉnh B không?', 'Không, chỉ xem được đơn vị mình và cấp dưới',
   ['Có, vì tất cả các tỉnh dùng chung một hệ thống', 'Có, nhưng chỉ xem được số của ngày hôm qua', 'Có, nếu hai tỉnh cùng tham gia thí điểm'],
   'Cấp trên xem được dữ liệu cấp dưới; tỉnh này không xem được tỉnh khác.', '7'),
  ('Đồng nghiệp không đăng nhập được, muốn mượn tài khoản của bạn để bán hàng. Bạn làm gì?', 'Không cho mượn, báo hỗ trợ kiểm tra tài khoản của người đó',
   ['Cho mượn, vì hai người làm cùng một điểm bán', 'Cho mượn, rồi đổi mật khẩu ngay sau khi hết ca', 'Bán hộ và ghi tên đồng nghiệp vào ghi chú của từng đơn'],
   'Mỗi người một tài khoản. Bạn chịu trách nhiệm về mọi đơn hàng và khoản tiền phát sinh dưới tài khoản của mình.', '9'),
  ('Đăng nhập xong, bạn thấy tên điểm bán trên màn hình không phải nơi mình làm việc. Bạn làm gì?', 'Dừng lại, báo người quản trị sửa đơn vị',
   ['Cứ bán bình thường, cuối ngày mới báo', 'Bán bằng tài khoản của người khác trong ngày', 'Mở ca, rồi ghi tên điểm bán đúng vào biên lai'],
   'Bán khi sai điểm bán thì tiền, hàng và báo cáo ghi nhầm nơi. Phải báo người quản trị sửa trước.', '9'),
  ('Công việc của bạn cần menu Kho hàng nhưng màn hình không có menu này. Nguyên nhân thường gặp là gì?', 'Vai trò được gán chưa có quyền này',
   ['Bạn chưa mở ca bán hàng', 'Kho của điểm bán đang hết hàng', 'Máy tính chưa kết nối máy in'],
   'Vai trò quyết định bạn thấy menu và nút nào. Thiếu menu thì báo người quản trị kiểm tra vai trò.', '9, 11'),
  ('Nhân viên báo không mở được ca. Bạn kiểm tra những gì?', 'Lịch làm việc, quầy đang hoạt động, ca cũ chưa chốt',
   ['Bảng giá, chương trình khuyến mại, tồn kho của điểm bán', 'Máy in, máy quét và giấy in biên lai', 'Công nợ, phiếu nộp tiền và báo cáo ca'],
   'Kiểm tra lần lượt ba điều: có lịch hôm nay chưa, quầy có hoạt động không, còn ca cũ chưa chốt không.', '10'),
  ('Nhân viên mới đã có tài khoản và vai trò nhưng chưa được xếp lịch hôm nay. Điều gì xảy ra?', 'Nhân viên chưa mở được ca',
   ['Nhân viên bán hàng bình thường', 'Nhân viên chỉ thu được tiền qua mã QR', 'Nhân viên mở được ca nhưng không in được biên lai'],
   'Nhân viên phải có lịch làm việc trong ngày mới mở được ca.', '10'),
  ('Một nhân viên thôi làm ở điểm bán A nhưng vẫn làm ở điểm bán B. Bạn xử lý thế nào?', 'Đổi trạng thái tại điểm bán A sang Đã nghỉ',
   ['Khóa tài khoản của nhân viên đó', 'Khóa tài khoản cũ và tạo tài khoản mới cho điểm bán B', 'Giữ nguyên, chỉ báo nhân viên không đăng nhập ở A'],
   'Khóa tài khoản là chặn trên toàn hệ thống, nhân viên sẽ không làm được cả ở điểm bán B.', '11'),
  ('Sắp đến ngày bán thật trên POS, trên PRS còn chứng từ treo mà bạn không tự xử lý được. Bạn làm gì?', 'Báo ngay đầu mối của đơn vị',
   ['Để lại, vì sắp không dùng PRS nữa', 'Xóa chứng từ đó khỏi PRS', 'Chờ bán ổn định trên POS rồi xử lý'],
   'Chứng từ treo phải xử lý xong trước ngày bán thật; vướng thì báo ngay đầu mối của đơn vị.', '12'),
 ]),
 (2, 'Bán hàng, thanh toán, hóa đơn điện tử', [
  ('Bạn mở ca, máy báo quầy này đang có ca chưa chốt của người khác. Bạn làm gì?', 'Nhờ người đó chốt ca, hoặc chọn quầy khác',
   ['Bán luôn trong ca của người đó', 'Khởi động lại máy, rồi mở ca lại tại quầy đó', 'Tạo thêm một quầy mới trùng tên'],
   'Mỗi quầy phải chốt ca cũ trước khi mở ca mới. Ca của ai thì người đó chốt.', '15'),
  ('Đơn đủ điều kiện hai chương trình khuyến mại, trong đó một chương trình ghi “Áp dụng chung: Không”. Bạn chọn thế nào?', 'So sánh mức giảm rồi chọn một trong hai',
   ['Chọn cả hai để khách được giảm nhiều nhất', 'Bỏ cả hai vì hai chương trình không hợp nhau', 'Tách thành hai đơn, rồi cộng tiền giảm vào một đơn'],
   'Chương trình ghi “Áp dụng chung: Không” sẽ loại các chương trình khác.', '17'),
  ('Bạn đã bấm Xác nhận thanh toán nhưng màn hình phản hồi chậm. Bạn làm gì?', 'Chờ, rồi kiểm tra danh sách đơn hàng',
   ['Bấm Xác nhận thêm vài lần', 'Tạo lại đơn mới cho khách', 'Đóng phần mềm, mở lại và thu tiền lần nữa'],
   'Chỉ bấm Xác nhận thanh toán một lần. Nghi ngờ thì tra danh sách đơn hàng, không tạo đơn mới.', '19'),
  ('Khách nói đã quét mã QR và trả tiền, nhưng máy chưa báo nhận tiền. Bạn làm gì?', 'Bấm Kiểm tra giao dịch, tra đơn và tiền về',
   ['Thu tiền mặt thay, rồi hẹn trả lại sau', 'Tạo lại đơn mới và cho khách quét lại', 'Giao hàng luôn vì khách có ảnh chuyển tiền'],
   'Không thu lần hai, không tạo lại đơn. Kiểm tra giao dịch trước, chưa được thì báo hỗ trợ cấp 1.', '20, 59'),
  ('Khách công ty cần hóa đơn điện tử nhưng chưa nhớ mã số thuế. Bạn làm gì khi bán?', 'Vẫn tích Xuất hóa đơn điện tử, khách tự điền sau',
   ['Bỏ tích, hẹn khách hôm khác quay lại lấy hóa đơn', 'Nhập tạm mã số thuế của công ty khác', 'Xuất cho cá nhân, rồi sửa lại hóa đơn sau'],
   'Biên lai có mã QR để khách tự điền thông tin xuất hóa đơn.', '21'),
  ('Khách trả 1 trong 3 món đã mua. Bạn quên sửa số lượng trên phiếu trả hàng thì chuyện gì xảy ra?', 'Máy hoàn tiền cả 3 món',
   ['Máy tự nhận ra khách chỉ trả 1 món', 'Máy báo lỗi và không cho lập phiếu', 'Máy hoàn tiền món có giá thấp nhất'],
   'Máy mặc định đưa toàn bộ hàng của đơn vào phiếu trả, nên phải sửa đúng số lượng khách trả.', '23'),
  ('Khách trả hàng khi đơn đã quá hạn. Máy cho lập phiếu ở trạng thái Chờ duyệt. Bạn làm gì tiếp?', 'Chờ quản lý duyệt rồi mới hoàn tiền',
   ['Trả tiền trước, quản lý duyệt phiếu sau', 'Đổi cho khách món khác cùng giá', 'Nhập hàng về kho trước, tiền trả sau'],
   'Chưa duyệt thì chưa trả tiền và chưa nhập hàng về kho. Đơn quá hạn chỉ hoàn trả, không đổi hàng.', '24'),
  ('Khách mua hàng hôm qua. Bạn mở danh sách đơn hàng nhưng không thấy đơn. Vì sao?', 'Danh sách mặc định chỉ hiện đơn trong ngày',
   ['Đơn đã tự xóa sau khi kết ca', 'Đơn chỉ xem được ở Bưu điện tỉnh', 'Đơn đã bị mất, cần tạo lại đơn khác cho khách'],
   'Đổi khoảng thời gian sang ngày hôm qua, hoặc tìm theo mã đơn, số điện thoại khách.', '25'),
  ('Cuối ca, tiền trong két thiếu 20.000 đ so với số trên máy. Bạn làm gì?', 'Đếm lại; vẫn thiếu thì nhập giải trình rồi chốt',
   ['Bỏ tiền túi vào cho đủ rồi chốt ca', 'Nhập số tiền bằng đúng số trên máy', 'Để ca mở, hôm sau tìm ra số tiền thiếu rồi mới chốt'],
   'Đếm lại trước, vẫn lệch thì ghi giải trình đúng thực tế. Không tự bù tiền và không nhập cho khớp.', '26, 27'),
  ('Bạn đã bấm Tạm chốt rồi ra về. Ca đã đóng chưa?', 'Chưa, còn phải bấm Xác nhận chốt ca',
   ['Rồi, Tạm chốt là bước cuối cùng', 'Rồi, máy tự đóng ca khi bạn đăng xuất khỏi POS', 'Chưa, phải chờ Bưu điện tỉnh xác nhận'],
   'Kết ca có hai bước: Tạm chốt để so tiền, Xác nhận chốt ca thì ca mới kết thúc.', '26'),
 ]),
 (3, 'Hàng hóa, giá bán, khuyến mại', [
  ('Hàng có trên kệ, có tồn kho, nhưng máy báo sản phẩm không nằm trong bảng giá nào. Bạn làm gì?', 'Chưa bán, báo người phụ trách giá',
   ['Tự gõ giá ghi trên bao bì rồi bán', 'Bán bằng mã của mặt hàng cùng giá', 'Lập thêm phiếu nhập cho mặt hàng đó'],
   'Hàng chưa có giá tại điểm bán thì chưa bán được. Người ở quầy không sửa giá.', '27, 30'),
  ('Một mặt hàng không bán được. Ba điều cần kiểm tra là gì?', 'Đang kinh doanh, có giá đang áp dụng, còn tồn kho',
   ['Có khuyến mại, có hình ảnh, có mô tả sản phẩm', 'Có hóa đơn đầu vào, có hợp đồng, có nhà cung cấp', 'Đã mở ca, đã in thử biên lai, đã nộp tiền'],
   'Thiếu một trong ba điều này thì hàng không bán được tại quầy.', '30'),
  ('Bảng giá mới vừa lập xong, chưa ai phê duyệt. Tại quầy giá thay đổi thế nào?', 'Chưa đổi, giá mới chưa xuống điểm bán',
   ['Đổi ngay khi người lập bảng giá bấm lưu', 'Đổi sau khi nhân viên mở ca mới', 'Đổi khi điểm bán khởi động lại máy'],
   'Người có quyền duyệt xong thì giá mới có hiệu lực ở điểm bán.', '30, 32'),
  ('Bạn sửa giá một mặt hàng trong bảng giá đã được duyệt. Cần làm gì để giá mới áp dụng?', 'Đưa bảng giá đi phê duyệt lại',
   ['Không cần làm gì, vì bảng giá đã được duyệt', 'Báo từng điểm bán tự sửa giá', 'Xóa hết đơn đã bán theo giá cũ'],
   'Sửa bảng giá đã duyệt thì phải duyệt lại.', '32'),
  ('Lập bảng giá nhưng chọn nhầm nơi áp dụng rộng hơn cần thiết. Hậu quả là gì?', 'Nhiều điểm bán bị sai giá',
   ['Tồn kho của điểm bán bị trừ sai', 'Nhân viên không mở được ca', 'Báo cáo ngày không xuất được Excel'],
   'Trước khi lưu và duyệt, hãy kiểm tra kỹ khu vực hoặc điểm bán áp dụng.', '32'),
  ('Trước khi khai báo một mặt hàng mới, bạn nên làm gì?', 'Tra cứu xem hàng đã có trên hệ thống chưa',
   ['Tạo ngay, có trùng thì xóa sau', 'Lập sẵn chương trình khuyến mại cho hàng đó', 'Kiểm kho toàn bộ điểm bán'],
   'Trùng mã hàng hoặc mã vạch thì hệ thống không cho lưu, nên cần tra cứu trước.', '31'),
  ('Gõ tên hàng trong danh sách sản phẩm nhưng không ra kết quả. Bạn thử cách nào trước?', 'Tìm theo mã hàng, mã vạch và xem lại bộ lọc',
   ['Khai báo mặt hàng đó thành hàng mới', 'Kết luận là điểm bán không có hàng này', 'Báo Nhà thầu là phần mềm bị mất dữ liệu hàng hóa'],
   'Có thể tìm theo Tên, SKU (mã hàng) hoặc Barcode (mã vạch).', '31'),
  ('Tạo chương trình khuyến mại mà để trống phần đối tượng áp dụng thì ai được giảm giá?', 'Tất cả khách hàng',
   ['Không ai được giảm', 'Chỉ khách mua lần đầu', 'Chỉ khách là doanh nghiệp'],
   'Để trống nghĩa là áp dụng cho mọi khách. Muốn giới hạn thì phải chọn đối tượng.', '33'),
  ('Chương trình khuyến mại bị dừng lúc 10 giờ. Đơn bán lúc 10 giờ 30 có được giảm giá không?', 'Không, dừng là có hiệu lực ngay',
   ['Có, chương trình còn áp dụng đến hết ngày', 'Có, nếu ca bán hàng mở trước 10 giờ', 'Có, nếu khách hỏi mua từ trước đó'],
   'Đơn bán sau khi dừng chương trình không còn được giảm giá.', '33'),
  ('Vừa phát hành xong chương trình khuyến mại, việc nên làm ngay là gì?', 'Bán thử một đơn để kiểm tra mức giảm',
   ['Dừng chương trình rồi phát hành lại', 'Sửa lại giá bán của các mặt hàng được giảm', 'Chốt tồn kho của tháng'],
   'Bán thử giúp phát hiện sớm nếu nhập sai mức giảm, điều kiện hoặc nơi áp dụng.', '33'),
 ]),
 (4, 'Mua hàng và quản lý kho', [
  ('Hàng chuyển từ tỉnh đã về đến cửa hàng nhưng máy vẫn báo hết hàng. Vì sao?', 'Điểm bán chưa xác nhận nhận hàng trên máy',
   ['Điểm bán chưa kết ca bán hàng', 'Hàng chưa được dán tem giá', 'Tổng công ty chưa duyệt báo cáo ngày hôm trước'],
   'Chưa bấm xác nhận nhận hàng thì tồn kho điểm bán chưa tăng.', '36'),
  ('Máy gợi ý số lượng cần nhập, trong khi sắp đến dịp Tết. Bạn nên làm gì?', 'Xem lại và tự sửa số lượng cho phù hợp',
   ['Giữ nguyên, vì số do máy tính ra luôn đúng', 'Bỏ gợi ý và không lập phiếu nữa', 'Chờ hết hàng rồi mới lập phiếu'],
   'Số gợi ý chỉ để tham khảo. Sắp có lễ, tết hoặc chương trình bán hàng thì sửa lại.', '37'),
  ('Đặt nhà cung cấp 60 hộp, đợt này họ giao 50 hộp. Bạn nhập kho bao nhiêu?', 'Nhập 50, phần còn lại nhập ở đợt sau',
   ['Nhập 60 cho khớp với đơn đặt hàng', 'Chưa nhập, chờ giao đủ 60 mới nhập', 'Nhập 50, rồi lập phiếu xuất 10 hộp'],
   'Luôn nhập đúng số thực nhận. Một đơn đặt hàng nhập được nhiều lần.', '38'),
  ('Đang lập phiếu chuyển kho và đã thêm hàng, bạn đổi sang kho chuyển khác. Điều gì xảy ra?', 'Danh sách hàng bị xóa, phải chọn lại',
   ['Danh sách hàng giữ nguyên như cũ', 'Phiếu được gửi luôn cho kho nhận', 'Tồn của cả hai kho cùng bị trừ ngay'],
   'Hãy chọn đúng kho chuyển trước khi thêm hàng.', '39'),
  ('Phiếu chuyển ghi 50 sản phẩm, bạn đếm được 48. Bạn nhập số thực nhận là bao nhiêu?', '48, ghi chú rõ và báo bên chuyển',
   ['50, rồi đi tìm 2 sản phẩm còn thiếu', '50, rồi lập phiếu kiểm kho giảm 2', '49, chia đôi phần thiếu với bên chuyển'],
   'Xác nhận đủ khi hàng thiếu thì phần thiếu thành chênh lệch ở kho của bạn.', '40'),
  ('Khi kiểm kho, bạn nhập số lượng nào vào phiếu?', 'Số đếm được từ hàng thật',
   ['Số tồn đang hiện trên máy', 'Số lượng của lần kiểm kho trước', 'Số lượng ghi trên phiếu nhập gần nhất'],
   'Đếm hàng thật rồi mới nhập, không chép lại số trên máy.', '41'),
  ('Phiên kiểm kho đã đếm xong nhưng chưa chốt được. Nguyên nhân thường gặp là gì?', 'Có dòng chênh lệch chưa ghi lý do',
   ['Điểm bán chưa lập phiếu nộp tiền', 'Bảng giá chưa được phê duyệt lại', 'Số đếm được khớp với số trên máy'],
   'Phải ghi lý do cho từng dòng chênh lệch thì mới chốt được phiên.', '41'),
  ('Đã chốt tồn kho tháng 12, sau đó phát hiện còn sót một phiếu nhập của tháng 12. Có mở lại tháng 12 để nhập được không?', 'Không, đã chốt thì không mở lại được',
   ['Có, cửa hàng trưởng mở lại được bất cứ lúc nào', 'Có, trong vòng 7 ngày sau khi chốt', 'Có, nếu phiếu nhập dưới 10 mặt hàng'],
   'Vì vậy phải kiểm tra mọi phiếu nhập, xuất, chuyển của tháng đã xong trước khi chốt.', '42'),
  ('Máy báo còn 10 sản phẩm, trên kệ chỉ còn 7. Việc đầu tiên cần làm là gì?', 'Kiểm tra phiếu nhận, phiếu chuyển còn treo',
   ['Bán tiếp bình thường cho đến khi máy báo hết hàng', 'Lập phiếu xuất hủy 3 sản phẩm', 'Đề xuất nhập thêm 3 sản phẩm'],
   'Tìm phiếu còn treo trước, sau đó mới kiểm kho và ghi rõ lý do.', '43'),
  ('Trong kho có một lô hàng đã hết hạn sử dụng. Bạn xử lý thế nào?', 'Không bán, lập phiếu xuất hủy theo quy định',
   ['Chuyển sang hàng xả kho để bán giảm giá cho nhanh', 'Dùng làm quà tặng kèm cho khách', 'Chuyển sang điểm bán khác bán nhanh hơn'],
   'Xả kho chỉ dành cho hàng sắp hết hạn. Hàng đã hết hạn thì tuyệt đối không bán.', '43'),
 ]),
 (5, 'Đối soát và công nợ', [
  ('Trong ca, bạn thu 3 triệu đồng tiền mặt và 2 triệu đồng qua mã QR. Công nợ của bạn tăng bao nhiêu?', '3.000.000 đ',
   ['5.000.000 đ', '2.000.000 đ', '1.000.000 đ'],
   'Chỉ tiền mặt bạn đang giữ mới tính vào công nợ. Tiền chuyển khoản và mã QR không tính.', '45'),
  ('Đầu kỳ bạn còn nợ 500.000 đ, hôm nay thu tiền mặt 6.000.000 đ, đã nộp và được xác nhận 5.000.000 đ, không có khoản nào khác. Bạn còn phải nộp bao nhiêu?', '1.500.000 đ',
   ['1.000.000 đ', '500.000 đ', '6.500.000 đ'],
   '500.000 + 6.000.000 − 5.000.000 = 1.500.000 đ.', '46'),
  ('Bạn vừa lập phiếu nộp 4 triệu đồng, đơn vị nhận chưa xác nhận. Công nợ của bạn lúc này thế nào?', 'Chưa giảm, chờ đơn vị nhận xác nhận',
   ['Giảm ngay 4 triệu đồng', 'Giảm một nửa, xác nhận xong giảm nốt', 'Tăng thêm 4 triệu đồng'],
   'Phiếu đang chờ xác nhận chưa được trừ nợ. (Đơn vị đặt chính sách hậu kiểm thì phiếu được trừ nợ ngay.)', '46, 49'),
  ('Khách trả hàng, bạn hoàn cho khách 200.000 đ tiền mặt. Công nợ của bạn thay đổi thế nào?', 'Giảm 200.000 đ',
   ['Tăng 200.000 đ', 'Không thay đổi', 'Giảm 400.000 đ'],
   'Tiền mặt bạn đang giữ ít đi 200.000 đ nên công nợ giảm tương ứng.', '46'),
  ('Người giao ca khai bàn giao 2.000.000 đ, người nhận đếm được 1.950.000 đ. Phần lệch 50.000 đ ghi cho ai?', 'Tạm ghi nợ người giao, chờ phân bổ',
   ['Ghi nợ người nhận ca', 'Chia đều ngay cho hai người', 'Bỏ qua vì số tiền nhỏ'],
   'Phần lệch tạm ghi nợ người giao. Cửa hàng trưởng phân bổ cho từng người và ghi rõ lý do.', '47'),
  ('Bạn nộp tiền mặt trực tiếp cho thủ quỹ Bưu điện xã. Có cần đính kèm ảnh bằng chứng không?', 'Có, hình thức nộp nào cũng cần ảnh',
   ['Không, vì đã đưa tiền tận tay', 'Không, chỉ chuyển khoản mới cần ảnh', 'Chỉ cần khi nộp trên 5 triệu đồng'],
   'Bắt buộc có ảnh bằng chứng với cả ba hình thức nộp.', '48'),
  ('Phiếu nộp ghi 5.000.000 đ nhưng thủ quỹ Bưu điện xã chỉ nhận được 4.500.000 đ. Xử lý thế nào?', 'Từ chối phiếu, ghi lý do để nhân viên lập lại',
   ['Xác nhận phiếu, rồi nhắc nhân viên nộp bù phần thiếu', 'Xác nhận, phần thiếu thủ quỹ tạm bù', 'Để phiếu treo đến cuối tháng đối soát'],
   'Không xác nhận khi chưa nhận đủ tiền. Từ chối thì công nợ giữ nguyên, nhân viên lập lại phiếu đúng số.', '49'),
  ('Điểm bán bấm Chốt ngày nhưng không được. Nguyên nhân thường gặp là gì?', 'Còn ca chưa kết hoặc giao dịch chưa tra soát',
   ['Chưa in báo cáo doanh thu trong ngày', 'Còn mặt hàng sắp hết trong kho', 'Trong ngày chưa có đơn nào xuất hóa đơn điện tử'],
   'Kết hết các ca và xử lý xong giao dịch chờ tra soát thì mới chốt được ngày.', '50'),
  ('Khi đối soát, tiền mã QR trên POS lệch với tiền thực về ở một giao dịch. Bạn làm gì?', 'Tìm nguyên nhân và ghi giải thích giao dịch đó',
   ['Sửa số trên POS cho khớp với tiền về', 'Bù phần lệch bằng tiền mặt trong két', 'Bỏ qua nếu tổng tiền cả ngày chỉ lệch một ít'],
   'Lệch khoản nào thì tìm nguyên nhân và ghi giải thích khoản đó. Không sửa số cho khớp.', '51'),
  ('Kết ca, máy cảnh báo có sản phẩm tồn âm vì hàng đã về nhưng chưa nhập trên máy. Bạn làm gì?', 'Ghi lại danh sách, kết ca, rồi nhập đúng số thực nhận',
   ['Để ca mở cho đến khi hết sản phẩm tồn âm', 'Nhập đại một số lượng cho hết tồn âm, rồi mới kết ca', 'Bỏ qua cảnh báo, không cần làm gì thêm'],
   'Tồn âm vẫn kết ca được, nhưng phải tìm phiếu còn thiếu và nhập bù đúng số thực nhận, không nhập khống.', '52'),
 ]),
 (6, 'Báo cáo quản trị', [
  ('Muốn biết hôm qua điểm bán đạt bao nhiêu phần trăm kế hoạch, bạn mở báo cáo nào?', 'Báo cáo kinh doanh ngày',
   ['Báo cáo nhập – xuất – tồn', 'Cảnh báo tồn kho', 'Công nợ nhân viên'],
   'Báo cáo kinh doanh ngày có doanh thu ngày, lũy kế tháng và % hoàn thành.', '54, 55'),
  ('Cửa hàng trưởng muốn biết nhân viên nào còn giữ tiền bán hàng. Xem ở đâu?', 'Công nợ nhân viên',
   ['Báo cáo doanh thu', 'Báo cáo tuần', 'Cảnh báo tồn kho'],
   'Ai đang giữ tiền mặt thì người đó đang có công nợ.', '54'),
  ('Vì sao Báo cáo kinh doanh ngày không cho chọn ngày hôm nay?', 'Số liệu hôm nay chưa được chốt',
   ['Tài khoản của bạn không có quyền xem', 'Hôm nay chưa có đơn hàng nào', 'Báo cáo chỉ dành cho Tổng công ty'],
   'Số liệu được chốt lúc 02:00 sáng, nên báo cáo hiện số của ngày hôm qua trở về trước.', '55'),
  ('Mở Báo cáo kinh doanh ngày, bạn thấy có dải đỏ cảnh báo. Điều này nghĩa là gì?', 'Số liệu cần kiểm tra lại trước khi dùng',
   ['Doanh thu không đạt kế hoạch ngày', 'Điểm bán có hàng sắp hết hạn', 'Điểm bán chưa nộp đủ tiền của ngày hôm qua'],
   'Có dải đỏ thì chưa nên dùng số liệu đó để báo cáo.', '55'),
  ('Báo cáo doanh thu có vẻ thiếu các đơn bán sáng nay. Bạn kiểm tra gì trước?', 'Thời gian tổng hợp báo cáo lần cuối',
   ['Số lượng tồn kho của từng mặt hàng', 'Trạng thái phê duyệt của bảng giá mới', 'Danh sách nhân viên đang trong ca'],
   'Dòng này cho biết số liệu tính đến lúc nào. Bấm Làm mới để tải lại số liệu.', '56'),
  ('Trong Báo cáo doanh thu, muốn biết xã nào của tỉnh bán tốt nhất, bạn làm thế nào?', 'Bấm vào tên tỉnh để xem các đơn vị cấp dưới',
   ['Gọi điện hỏi từng Bưu điện xã', 'Đăng nhập lần lượt bằng tài khoản của từng xã', 'Mở báo cáo ca của từng nhân viên'],
   'Bấm tên đơn vị để xem cấp dưới: từ tỉnh xuống xã, từ xã xuống điểm bán.', '56'),
  ('Mở báo cáo Nhập – Xuất – Tồn mà màn hình trống. Bạn làm gì?', 'Chọn khoảng tháng rồi bấm Xem báo cáo',
   ['Báo lỗi vì phần mềm mất dữ liệu', 'Chờ đến 02:00 sáng để máy tự hiện', 'Lập thêm phiếu nhập để có số liệu'],
   'Màn hình này không tự hiện số, phải chọn tháng rồi bấm Xem báo cáo.', '57'),
  ('Trong báo cáo Nhập – Xuất – Tồn, kỳ có nhãn “Tạm tính” nghĩa là gì?', 'Tháng chưa chốt tồn kho, số còn thay đổi',
   ['Số liệu sai, không được sử dụng', 'Tháng này không có phiếu nhập nào', 'Báo cáo chưa được Bưu điện tỉnh phê duyệt'],
   'Tháng đã chốt tồn kho thì số liệu mới cố định.', '57'),
 ]),
 (7, 'Báo lỗi và chuyển sang PRS', [
  ('Quầy bị mất mạng khi đang bán hàng. Việc cần làm ngay là gì?', 'Kiểm tra dây mạng, chuyển sang 4G',
   ['Chuyển sang bán trên phần mềm PRS', 'Ngừng bán hàng đến hết ngày', 'Kết ca và đăng xuất khỏi POS'],
   'Tự xử lý tại chỗ trước; chưa được thì báo hỗ trợ cấp 1. Không tự ý chuyển sang PRS.', '59, 62'),
  ('Máy quét mã vạch bị hỏng, khách đang chờ. Bạn làm gì?', 'Nhập mã bằng tay để bán, báo cấp 1 nếu chưa sửa được',
   ['Bán và ghi ra giấy, cuối ngày mới nhập lại các đơn', 'Mời khách quay lại khi có máy quét mới', 'Chọn mặt hàng khác có giá gần bằng'],
   'Khởi động lại, kiểm tra dây; trong lúc đó vẫn nhập mã bằng tay để bán được hàng.', '59'),
  ('Đang bán thì hóa đơn điện tử phát hành lỗi. Bạn làm gì với đơn hàng?', 'Vẫn hoàn tất đơn, báo kế toán phát hành lại',
   ['Hủy đơn và bán lại từ đầu', 'Trả lại tiền và không bán cho khách nữa', 'Tạo thêm một đơn giống hệt để xuất hóa đơn'],
   'Phát hành lỗi không làm mất đơn bán. Kiểm tra thông tin người mua rồi phát hành lại.', '22, 59'),
  ('Tin báo lỗi nào giúp bộ phận hỗ trợ xử lý nhanh nhất?', '“Điểm bán A, 09:15, màn hình Thanh toán, đơn DH0001, chưa báo tiền QR, 1 máy, có ảnh”',
   ['“Máy ở cửa hàng mình bị lỗi từ sáng đến giờ, nhờ các bạn xem giúp gấp, khách đang chờ rất đông”', '“Phần mềm hôm nay chạy chậm hơn hôm qua, đề nghị kiểm tra và nâng cấp sớm cho điểm bán”', '“Mã QR không dùng được, nhân viên đã thử nhiều lần, đề nghị gọi lại ngay cho cửa hàng”'],
   'Mẫu báo lỗi có 7 thông tin: điểm bán; người báo, số điện thoại; thời gian; màn hình bị lỗi; mã đơn; mô tả và số máy bị ảnh hưởng; ảnh chụp.', '60'),
  ('Chụp màn hình để báo lỗi thế nào là đúng?', 'Chụp cả màn hình, thấy rõ nguyên văn thông báo',
   ['Chỉ chụp phần chữ màu đỏ cho gọn', 'Chụp màn hình sau khi đã tắt thông báo', 'Không cần chụp, chỉ mô tả lỗi bằng lời qua điện thoại'],
   'Nguyên văn thông báo giúp tìm đúng nguyên nhân. Tránh để lộ thông tin riêng của khách không liên quan.', '60'),
  ('Điểm bán gặp lỗi không tự xử lý được thì gọi ai đầu tiên?', 'Hỗ trợ cấp 1 của đơn vị',
   ['Nhà thầu phần mềm', 'Đội hỗ trợ của Tổng công ty', 'Điểm bán gần nhất'],
   'Điểm bán chỉ cần gọi cấp 1. Cấp 1 chuyển tiếp lên cấp 2, cấp 3 khi cần.', '61'),
  ('Khi POS gặp sự cố nghiêm trọng, ai quyết định chuyển sang bán trên PRS?', 'Ban chỉ đạo',
   ['Nhân viên thu ngân', 'Cửa hàng trưởng', 'Nhà thầu phần mềm'],
   'Điểm bán báo sự cố và chờ thông báo, không tự quyết định chuyển.', '62'),
  ('Đang bán trên PRS theo thông báo, bạn thấy POS mở lên được. Khi nào thì bán lại trên POS?', 'Khi có thông báo cho quay lại POS',
   ['Ngay khi thấy màn hình POS mở lên được', 'Khi bán xong khách đang chờ', 'Sáng hôm sau, khi mở ca mới'],
   'Chuyển sang PRS và quay lại POS đều phải theo thông báo.', '62'),
  ('Trong thời gian bán trên PRS, vì sao phải giữ đủ chứng từ từng giao dịch?', 'Để nhập bù vào POS và đối chiếu',
   ['Để đổi lấy hàng khuyến mại', 'Để khách không trả lại hàng', 'Để thay cho phiếu chốt ca'],
   'Khi quay lại POS, các giao dịch đã bán trên PRS được nhập bù, kế toán đối chiếu tiền, hóa đơn, tồn kho.', '4, 62'),
  ('Khách đã trả tiền cho đơn trên POS thì POS ngừng, sau đó có thông báo chuyển sang PRS. Xử lý đơn này thế nào?', 'Kiểm tra lại đơn, không bán lại trên PRS',
   ['Bán lại trên PRS và thu tiền lần nữa', 'Bán lại trên PRS nhưng không thu thêm tiền', 'Trả tiền cho khách và bỏ đơn đó'],
   'Đơn đã trả tiền trên POS mà bán lại trên PRS thì bị trùng tiền, trùng hàng.', '63'),
 ]),
]

# ------------------------------------------------------------------ sửa ngân hàng quiz theo quy trình
BO = [  # (mẫu trong câu hỏi, lý do bỏ)
    (r'ngay sau bước ".*" là bước nào', 'Hỏi thứ tự bước lấy theo tài liệu, không đúng thứ tự làm việc thực tế'),
    (r'bước nào dùng để: Kết thúc ca trực, đối soát tiền mặt cuối ca, khoá số liệu', 'Lặp bước Chốt ca'),
    (r'bước nào dùng để: Bắt đầu ca làm việc gắn với một quầy|hoàn thành bước "Mở ca tại quầy"', 'Trùng bước Mở ca, hai phương án cùng đúng'),
    (r'^Cổng xác thực SSO', 'Quá kỹ thuật với người học'),
    (r'^Mô hình phân quyền của hệ thống POS gồm bao nhiêu lớp', 'Quá kỹ thuật với người học'),
]
THAY = [  # (chữ cũ, chữ mới, lý do)
    ('Khi thanh toán, hệ thống phát hiện tồn kho không đủ cho sản phẩm trong đơn. Điều gì xảy ra?',
     'Điểm bán không được phép bán âm. Khi thanh toán, hệ thống phát hiện tồn kho không đủ cho sản phẩm trong đơn. Điều gì xảy ra?',
     'Slide 16 có ngoại lệ cho điểm bán được phép bán âm'),
    ('Nếu không đủ tồn thì hiển thị bảng chi tiết sản phẩm thiếu và chặn hoàn tất thanh toán.',
     'Không đủ tồn thì hệ thống hiện bảng sản phẩm thiếu và chặn thanh toán, trừ điểm bán được phép bán âm.', ''),
    ('Hồ sơ nhân viên do hệ thống HRM quản lý, người dùng muốn sửa đơn vị công tác trên POS. Điều gì xảy ra?',
     'Hồ sơ nhân viên lấy từ phần mềm quản lý nhân sự. Bạn muốn sửa đơn vị công tác trên POS thì điều gì xảy ra?', 'Bỏ tên viết tắt'),
    ('Hệ thống khoá trường và thông báo phải điều chỉnh tại hệ thống HRM', 'Không sửa được trên POS, phải sửa ở phần mềm quản lý nhân sự', ''),
    ('Các trường có nguồn gốc từ HRM bị khoá chỉnh sửa và hệ thống nêu rõ phải điều chỉnh tại HRM.', 'Thông tin lấy từ phần mềm quản lý nhân sự thì phải sửa ở phần mềm đó.', ''),
    ('Mọi điểm bán đã có nợ đầu kỳ đã ký và cùng pod với tỉnh', 'Mọi điểm bán của tỉnh đã có nợ đầu kỳ đã ký', 'Bỏ từ kỹ thuật “pod”'),
    ('Chỉ mở được kỳ đối soát khi mọi điểm bán của tỉnh đã có nợ đầu kỳ đã ký và cùng pod với tỉnh.', 'Chỉ mở được kỳ đối soát khi mọi điểm bán của tỉnh đã có nợ đầu kỳ đã ký.', ''),
    ('Từ 11/2026 mã quầy bị khoá', 'Mã quầy bị khoá', 'Bỏ thông tin lịch sử thay đổi'),
    (' (từ 11/2026 không còn tự sinh từ hợp đồng)', '', 'Bỏ thông tin lịch sử thay đổi'),
    ('Theo đặc tả màn hình xác nhận nhập kho một phần, hệ thống', 'Khi nhập kho một phần, hệ thống', 'Bỏ chữ kỹ thuật trong giải thích'),
    ('Phiếu nộp tiền chỉ có ba hình thức A, B, C.', 'Phiếu nộp tiền có ba hình thức: nộp thủ quỹ Bưu điện xã, chuyển khoản, nộp cho nhân viên thu tiền.', 'Giải thích rõ hơn'),
]
KHONG_POS = re.compile(r'mở kỳ đối soát công nợ bán hàng|^Bút toán treo dòng tiền|^Nợ đầu kỳ điểm bán đã ký')


def sua_ngan_hang(quiz, nhat_ky=None):
    """Bỏ / sửa câu lỗi tại chỗ. Chạy nhiều lần cho cùng kết quả."""
    nk = nhat_ky if nhat_ky is not None else []
    for p in quiz:
        giu, da_co = [], set()
        for q in p['qs']:
            ly = next((l for m, l in BO if re.search(m, q['q'])), None)
            if not ly and q['q'] in da_co:
                ly = 'Câu lặp trong cùng quy trình'
            if ly:
                nk.append((p['i'], 'Bỏ', q['q'], '', ly))
                continue
            for cu, moi, l in THAY:
                if cu == moi or (moi and moi in (q['q'], q['why'], *q['o'])):
                    continue
                truoc = (q['q'], list(q['o']), q['why'])
                q['q'], q['o'], q['why'] = q['q'].replace(cu, moi), [x.replace(cu, moi) for x in q['o']], q['why'].replace(cu, moi)
                if l and truoc != (q['q'], q['o'], q['why']):
                    nk.append((p['i'], 'Sửa', cu, moi or '(bỏ đoạn này)', l))
            if KHONG_POS.search(q['q']) and 'POS' in q['aud']:
                q['aud'] = [a for a in q['aud'] if a != 'POS']
                nk.append((p['i'], 'Sửa', q['q'], 'Không đưa vào bài của Điểm bán', 'Nghiệp vụ kế toán của tỉnh, Tổng công ty'))
            da_co.add(q['q'])
            giu.append(q)
        p['qs'] = giu
    return nk


def du_lieu_lop():
    return {'ten': LOP, 'phan': [{'i': i, 'ten': t, 'qs': [
        {'q': q, 'o': [d] + s, 'a': 0, 'why': f'{w} (Slide {sl})'} for q, d, s, w, sl in qs]} for i, t, qs in PHAN]}


def _js(ten, x):
    return f'window.{ten}=' + json.dumps(x, ensure_ascii=False, separators=(',', ':')) + ';'


if __name__ == '__main__':
    G = pathlib.Path(__file__).resolve().parent.parent / 'docs'
    f = G / 'javascripts/quiz-e2e-data.js'
    t = f.read_text(encoding='utf-8')
    d = json.loads(t[t.index('{'):t.rindex('}') + 1])
    truoc = sum(len(p['qs']) for p in d['procs'])
    nk = sua_ngan_hang(d['procs'])
    sau = sum(len(p['qs']) for p in d['procs'])
    f.write_text(_js('QUIZ_E2E', d), encoding='utf-8')
    (G / 'javascripts/quiz-lop-data.js').write_text(_js('QUIZ_LOP', du_lieu_lop()), encoding='utf-8')
    if nk:
        pathlib.Path.home().joinpath('quiz_ra/nhat_ky.json').write_text(json.dumps(nk, ensure_ascii=False), encoding='utf-8')
    print('ngân hàng', truoc, '->', sau, '| bỏ', sum(x[1] == 'Bỏ' for x in nk), 'sửa', sum(x[1] == 'Sửa' for x in nk))
    print('lớp', [(i, len(q)) for i, _, q in PHAN])
