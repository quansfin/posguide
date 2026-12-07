---
title: Hỏi đáp thường gặp
---

# Hỏi đáp thường gặp

Các câu hỏi người dùng hay gặp, xếp theo phân hệ. Bấm vào câu hỏi để xem câu trả lời.

## Quản lý điểm bán (Quản trị chuỗi)

??? question "Tại sao không thấy nút Thiết lập và Gắn nhân viên trên dòng Hub?"

    Hub là điểm trung chuyển, không bán lẻ. Theo FR-2.7, dòng Hub trong danh sách ẩn nút Thiết lập và Gắn nhân viên.

??? question "Muốn tạm ngừng điểm bán nhưng hệ thống báo lỗi thì sao?"

    Điểm bán còn tồn kho hoặc công nợ chưa tất toán thì không được tạm ngừng. Phải xử lý hết tồn kho và công nợ trước, hoặc nếu hệ thống báo không kiểm tra được thì thử lại sau.

??? question "Mã điểm bán có thể sửa sau khi tạo không?"

    Không. Mã điểm bán, Cấp và Phân loại không cho sửa sau khi đã tạo.

??? question "Cấp Tỉnh có tạo được Pos mini không?"

    Không. Cấp TCT và Tỉnh chỉ tạo được Hub. Pos mini và Pos plus chỉ tạo ở cấp Xã.

??? question "Nhập Excel với mã cửa hàng đã có thì sao?"

    Hệ thống cập nhật thông tin điểm bán theo mã đó thay vì tạo mới (FR-5.5).

??? question "Mã điểm bán phải đúng 6 chữ số không?"

    Quy định là 6 chữ số, nhưng nhập dài hơn thì hệ thống cảnh báo 'Mã vượt quá ký tự quy định' và cho chọn Vẫn lưu hoặc Quay lại sửa. Tối đa 45 ký tự.

??? question "Khi tạm ngừng điểm bán, nhân viên đang đăng nhập có bị ảnh hưởng không?"

    Có. Khi tạm ngừng, toàn bộ nhân viên thuộc điểm bán bị đăng xuất ngay lập tức.

??? question "File lỗi khi nhập Excel lấy ở đâu?"

    Bấm 'Tải file lỗi' ở kết quả phiên nhập hoặc từ dòng tương ứng trong thẻ Lịch sử nhập. File lỗi là tập tin gốc kèm thêm cột 'Lỗi import'.

## Quản lý nhân viên

??? question "Mã nhân viên và tên đăng nhập có sửa được không?"

    Không. Mã nhân viên và tên đăng nhập chỉ đặt một lần khi khai báo, sau đó bị khoá không cho sửa ở mọi chức năng (CT-1, CT-2).

??? question "Nhân viên có thể công tác tại nhiều đơn vị không?"

    Có. Mỗi nhân viên có thể có nhiều phân công tại nhiều đơn vị khác nhau, mỗi phân công gắn với một vai trò. Tuy nhiên không được gán trùng đơn vị cho cùng một nhân viên (CT-4).

??? question "Cổng SSO lỗi thì nhân viên có đăng nhập được không?"

    Có. Khi cổng SSO không phản hồi hoặc chưa cấu hình, hệ thống tự chuyển sang kiểm tra tài khoản nội bộ của POS, không gián đoạn việc đăng nhập (FR-7.4).

??? question "Hồ sơ do HRM quản lý thì sửa ở đâu?"

    Các trường có nguồn gốc từ HRM (mã NV, họ tên, chức vụ, đơn vị, trạng thái) bị khoá trên POS. Phải điều chỉnh trên hệ thống HRM, dữ liệu sẽ được đồng bộ về POS ở phiên đồng bộ tiếp theo (FR-9.9, FR-9.10).

??? question "Tài khoản bị khoá thì xử lý thế nào?"

    Tài khoản bị tạm khoá 30 phút sau 5 lần đăng nhập sai liên tiếp. Có thể chờ hết thời gian khoá hoặc nhờ quản trị viên mở khoá trước thời hạn (NFR-25, NFR-26).

??? question "Người ở điểm bán có quyền thêm hoặc sửa nhân viên không?"

    Không. Nhân viên quản lý điểm bán chỉ có quyền tra cứu, xem chi tiết và xuất Excel. Quyền thêm, sửa, điều chuyển thuộc về nhân viên quản lý cấp trên (bưu điện xã/tỉnh) và quản trị viên.

## Quản lý ca và lịch làm việc

??? question "Tôi muốn đổi khung giờ ca nhưng hệ thống báo lỗi, phải làm sao?"

    Ca đã có phiên chốt sổ giao dịch thì không đổi được khung giờ. Hãy ngừng hoạt động ca cũ rồi tạo ca mới với khung giờ mong muốn.

??? question "Tại sao tôi không xoá được ca?"

    Ca đã từng gán nhân viên, phát sinh giao dịch hoặc đã chốt sổ thì không xoá được. Chỉ có thể chuyển sang trạng thái ngừng hoạt động. Chỉ ca chưa từng sử dụng mới xoá vĩnh viễn.

??? question "Xếp lịch cho nhiều nhân viên nhưng hệ thống báo trùng, không lịch nào được tạo?"

    Khi có bất kỳ lịch nào bị trùng ca, hệ thống huỷ toàn bộ lô xếp lịch. Hãy kiểm tra tên ca và ngày bị trùng trong thông báo lỗi, sửa rồi xếp lại.

??? question "Mở ca bị báo 'đang có ca chưa chốt' dù tôi không thấy ca nào đang mở?"

    Có thể ca trước đó chưa được chốt (ở trạng thái Đang mở hoặc Tạm chốt). Hệ thống sẽ mở thẳng màn hình chốt ca để bạn chốt ca cũ trước.

??? question "Chốt ca mà tiền trong két lệch, có chốt được không?"

    Được, nhưng phải nhập giải trình chênh lệch. Nội dung giải trình sẽ thành phiếu chênh lệch chờ quản lý điểm bán duyệt. Việc duyệt không ảnh hưởng đến việc chốt ca.

??? question "Ca đã tạm chốt rồi nhưng tôi đóng màn hình, có mất dữ liệu không?"

    Không mất. Ca vẫn ở trạng thái Tạm chốt, bạn bấm 'Tiếp tục chốt' trên dòng ca để quay lại bước xác nhận chốt.

??? question "Bán hàng ngoại tuyến thì ca hoạt động thế nào?"

    Máy bán hàng ngoại tuyến có màn hình Ca làm việc offline riêng. Mở/chốt ca lưu trên máy, khi có mạng sẽ tự đồng bộ lên hệ thống. Ca đồng bộ lỗi sẽ hiện nút 'Xem lỗi'.

??? question "Báo cáo chốt ca hiển thị chênh lệch trống là sao?"

    Từ phiên bản 1.8, chênh lệch chưa tính được (ví dụ đơn offline chưa về đủ) hiển thị trống thay vì 0 đ để tránh nhầm lẫn.

## Quản lý kho hàng

??? question "Phiếu xuất kho lập ở đâu?"

    Từ phiên bản 1.4, không lập phiếu xuất kho thủ công nữa. Phiếu xuất do hệ thống tự sinh khi bán hàng, chuyển kho, trả hàng NCC, xuất huỷ. Nhân viên tra cứu tại tab Phiếu xuất kho trong Lịch sử xuất nhập kho.

??? question "Có mấy phương pháp tính giá vốn?"

    Bốn phương pháp: Bình quân gia quyền liên hoàn, FIFO (nhập trước xuất trước), Thực tế đích danh, và Giá tiêu chuẩn. Phương pháp gán cho từng sản phẩm, hệ thống tự tính khi nhập/xuất.

??? question "Muốn điều chỉnh phiếu nhập kho đã ghi sổ thì làm sao?"

    Mở chi tiết phiếu nhập, bấm Điều chỉnh phiếu. Có thể sửa số lượng, đổi kho, thêm sản phẩm hoặc sửa ghi chú. Mỗi lần sửa sinh chứng từ điều chỉnh riêng, phiếu gốc giữ nguyên trên sổ. Bắt buộc nhập lý do.

??? question "Chuyển kho hai chế độ khác nhau thế nào?"

    Hàng không đi đường: hệ thống chỉ giữ chỗ ở kho nguồn, chờ kho đích xác nhận rồi mới xuất. Hàng đi đường: hệ thống xuất ngay tại kho nguồn, hàng được theo dõi ở trạng thái đang đi đường cho đến khi kho đích xác nhận.

??? question "Khi kiểm kho, nhiều nhân viên có thể đếm cùng lúc không?"

    Có. Mỗi nhân viên mở phiếu kiểm riêng trong cùng phiên. Tuy nhiên, không được kiểm trùng lô (hàng không quản lý serial) hoặc trùng serial giữa hai phiếu. Hệ thống kiểm tra khi chốt phiên.

??? question "Sau khi chốt tồn kho tháng thì có mở lại được không?"

    Không. Sau khi chốt, mọi phiếu nhập, xuất và chứng từ điều chỉnh thuộc tháng đã chốt bị chặn. Chỉ cho sửa ghi chú phiếu (không sinh bút toán).

??? question "Hàng xả kho là gì?"

    Danh sách hàng cần đẩy nhanh tiêu thụ, chủ yếu là các lô sắp hết hạn được chuyển từ màn hình Cảnh báo tồn kho. Có thể bỏ khỏi danh sách khi không còn nhu cầu xả.

??? question "Thẻ kho xem được tối đa bao lâu?"

    Tối đa 186 ngày. Bắt buộc chọn một kho và một sản phẩm cụ thể.

## Bán âm tồn kho và cân chỉnh giá vốn

??? question "Điểm bán chưa được cho phép bán âm thì có bán vượt tồn được không?"

    Không. Chỉ điểm bán thuộc phạm vi cấu hình bán tồn kho âm đang hiệu lực mới được bán vượt tồn. Điểm bán ngoài phạm vi sẽ bị chặn với thông báo 'Số lượng trong kho không đủ'.

??? question "Giá vốn tạm tính lúc bán âm lấy ở đâu?"

    Với sản phẩm thông thường: lấy giá nhập gần nhất. Với sản phẩm giá tiêu chuẩn: lấy giá khai báo trong danh mục đơn vị tính.

??? question "Nếu nhập bù chưa đủ số lượng bán âm thì sao?"

    Hệ thống ghi nhận trạng thái 'Đã bù một phần' và tiếp tục cân chỉnh ở các lần nhập bù sau cho tới khi bù đủ.

??? question "Chuyển kho có được bán âm (vượt tồn) không?"

    Không. Từ phiên bản 1.6, bán âm chỉ áp dụng cho nghiệp vụ bán hàng. Chuyển kho (kể cả chuyển xuất ngay) và nghiệp vụ xuất khác luôn bị chặn khi vượt tồn khả dụng.

??? question "Hàng ký gửi bán vượt tồn có được cân chỉnh giá vốn không?"

    Không. Hàng ký gửi vẫn cho bán vượt tồn nhưng không gán giá vốn tạm tính, không lưu bản ghi theo dõi bán âm, giá vốn giữ theo giá hợp đồng ký gửi tại ngày bán.

??? question "Cân chỉnh giá vốn có cần người dùng thao tác gì không?"

    Không cần thao tác riêng. Khi nhân viên kho xác nhận phiếu nhập bù (hoặc phiếu chuyển kho), hệ thống tự động cân chỉnh giá vốn bán âm, miễn là điểm bán đã bật tự động cân chỉnh.

??? question "Sản phẩm đích danh (theo lô/serial) bán âm khác gì sản phẩm thường?"

    Phải chọn lô hoặc serial khi bán âm. Khi nhập bù, hệ thống chỉ bù khi phiếu nhập chứa đúng mã lô hoặc số serial đã bán, không bù chéo lô/serial khác.

## Hóa đơn điện tử

??? question "Phương án 'chỉ xuất khi khách yêu cầu' có còn không?"

    Không, phương án này đã bỏ từ 08/11/2026 (FR-1.2). Hiện chỉ còn hai phương án: xuất theo từng giao dịch hoặc xuất hóa đơn tổng cuối ngày.

??? question "Khách hàng quét mã QR trên biên lai nhưng thấy thông báo 'đã quá hạn đăng ký'. Vì sao?"

    Giao dịch đã được gom vào hóa đơn tổng đã ký trước khi yêu cầu của khách được xử lý. Hệ thống không xuất thêm hóa đơn riêng cho trường hợp này (FR-6.7).

??? question "Hóa đơn bị phần mềm hóa đơn điện tử từ chối thì xử lý thế nào?"

    Trên màn hình Theo dõi hóa đơn, bấm 'Sửa thông tin người mua & phát hành lại' để sửa thông tin rồi phát hành lại trên chính hóa đơn đó (FR-8.5). Lượt bị từ chối được giữ trong lịch sử xử lý.

??? question "Tại sao hóa đơn tổng bị chặn phát hành?"

    Thường do Bưu điện Tỉnh chưa khai báo mã số thuế hoặc chưa kết nối phần mềm hóa đơn điện tử (CT-1), hoặc tổng tiền hóa đơn tổng lệch tổng tiền các giao dịch (CT-8), hoặc điểm bán lệch vùng dữ liệu (CT-10).

??? question "Kế toán có thể gom hóa đơn tổng sớm hơn mốc chốt không?"

    Có, Nhân viên kế toán có quyền chủ động gom và phát hành hóa đơn tổng ngay (FR-4.12). Hệ thống cảnh báo giao dịch phát sinh sau thời điểm gom sẽ không nằm trong hóa đơn vừa phát hành. Ở cấp Tổng công ty, phải gõ lại ngày gom để xác nhận (FR-4.16).

??? question "Yêu cầu xuất hóa đơn của khách gửi qua mã QR bị lỗi, kế toán xử lý thế nào?"

    Mở màn hình 'Yêu cầu xuất hóa đơn của khách', xem cột Diễn giải để biết nguyên nhân (thường do tỉnh chưa khai MST hoặc chưa kết nối), xử lý xong bấm 'Thử lại' mà không cần khách gửi lại (FR-6.13).

??? question "Khách trả hàng nhưng hóa đơn gốc chưa ký xong, hệ thống xử lý thế nào?"

    Hệ thống không tự hủy hay điều chỉnh. Phiếu trả chuyển sang trạng thái chờ người xử lý thủ công (FR-5.3).

??? question "Thông tin người mua cá nhân khi xuất hóa đơn có bắt buộc không?"

    Không bắt buộc (FR-8.13). Khách không nhập thì hóa đơn ghi 'Bán cho người tiêu dùng'. CCCD chỉ nhận đúng 12 chữ số.

## Cấu hình

??? question "Ai được quyền sửa cấu hình chung toàn hệ thống?"

    Chỉ Quản trị viên cấp Tổng công ty. Người dùng khác chỉ xem giá trị đang áp dụng; nhóm cấu hình không có quyền sẽ không hiển thị trong danh sách.

??? question "Thay đổi cấu hình xong có cần khởi động lại hệ thống không?"

    Không. Giá trị cấu hình sau khi lưu có hiệu lực ngay cho các giao dịch phát sinh tiếp theo, không cần khởi động lại.

??? question "Cấu hình bán tồn kho âm có thể tạo nhiều cấu hình khác nhau không?"

    Không. Hệ thống chỉ giữ duy nhất một cấu hình bán tồn kho âm; lần lưu sau ghi đè cấu hình trước. Tương tự với cấu hình nhận đặt hàng trước.

??? question "Phương thức Thẻ VISA còn dùng được không?"

    Không. Phương thức Thẻ VISA đã bỏ khỏi cấu hình và màn bán hàng từ 17/11/2026.

??? question "Nếu cấu hình hạn mức duyệt có nhiều khoảng tiền, thứ tự bước duyệt được xử lý thế nào?"

    Mỗi khoảng tiền có bảng bước duyệt riêng. Thứ tự ưu tiên trong cùng một khoảng không được trùng. Vai trò duyệt chỉ lấy theo đúng cấp tổ chức đã chọn ở bước duyệt đó.

??? question "Sửa hòm mail nhận hoá đơn mà để trống mật khẩu thì sao?"

    Hệ thống giữ nguyên mật khẩu đang lưu. Chỉ khi thêm mới hòm mail thì mật khẩu mới bắt buộc.

??? question "Tại sao không tìm thấy nhóm cấu hình Bán tồn kho âm trong danh sách?"

    Nhóm này chỉ hiển thị cho Quản trị viên cấp Tổng công ty. Người dùng cấp tỉnh, xã, điểm bán không thấy. Tương tự với Hạn mức duyệt và Nhận đặt hàng trước.

??? question "Nhiều cấu hình luồng phê duyệt đặt hàng khớp cùng một đơn vị thì áp dụng cái nào?"

    Hệ thống áp dụng cấu hình của cấp gần đơn vị nhất theo thứ tự: Điểm bán > Bưu điện xã > Bưu điện tỉnh > Tổng công ty. Chưa có cấu hình khớp thì chạy theo mặc định.

## Quản lý sản phẩm

??? question "Ai được phép sửa và xoá sản phẩm?"

    Với sản phẩm thường và sản phẩm sản xuất, chỉ người dùng cấp tổng công ty mới thấy và dùng được nút sửa, xoá, cấu hình ngừng kích hoạt (kể cả khi cấp khác có quyền tương ứng). Sản phẩm gộp không giới hạn cấp tổng công ty cho cấu hình ngừng kích hoạt.

??? question "Mã vạch có bắt buộc không?"

    Từ phiên bản 1.12, mã vạch không bắt buộc khi thêm sản phẩm. Nếu nhập thì vẫn phải duy nhất trong hệ thống.

??? question "Thay đổi phương pháp giá vốn có cần lưu ý gì?"

    Hệ thống hiện hộp thoại cảnh báo ảnh hưởng báo cáo doanh thu/lợi nhuận. Phương pháp mới bị chặn nếu kỳ tồn kho tháng hiệu lực đã chốt hoặc tháng đó đã phát sinh giao dịch kho/bán hàng (phương pháp mới chỉ áp từ ngày 01 tháng kế tiếp).

??? question "Muốn bật/tắt quản lý theo lô thì cần điều kiện gì?"

    Sản phẩm phải đã hết tồn ở mọi cửa hàng thì mới bật/tắt được. Sản phẩm FIFO hoặc thực tế đích danh luôn quản lý theo lô, không tắt được.

??? question "Sản phẩm gộp (combo) có tồn kho riêng không?"

    Không. Tồn khả dụng của combo được tính từ tồn của các sản phẩm thành phần: lấy min(tồn thành phần / định lượng) qua các thành phần có quản lý tồn. Khi bán, hệ thống trừ tồn trên từng thành phần chứ không trừ trên combo.

??? question "Giá bán sản phẩm gộp khai ở đâu?"

    Giá bán khai trong bảng giá bán theo mã SKU của sản phẩm gộp, giống mọi mặt hàng khác. Màn hình thêm/cập nhật sản phẩm gộp không có trường giá bán.

??? question "Hệ thống tự động gom sản phẩm gộp từ hàng lẻ trên đơn hoạt động thế nào?"

    Hệ thống liên tục đối chiếu hàng lẻ trong đơn với combo đã khai báo, chọn tổ hợp cho tổng tiền thấp nhất cho khách, áp dụng tự động sau 0,3 giây. Có thể tách lại thành hàng lẻ bằng nút 'Tách combo về sản phẩm con'.

??? question "Ngừng kích hoạt danh mục ảnh hưởng gì?"

    Ngừng kích hoạt danh mục sẽ đồng thời ngừng kích hoạt tất cả danh mục con và sản phẩm trực thuộc theo phạm vi khu vực đã chọn. Phạm vi kế thừa từ danh mục cha không bỏ chọn được.

## Sản xuất sản phẩm (Kho hàng)

??? question "Phiếu sản xuất có thể gồm nhiều thành phẩm không?"

    Có, từ phiên bản 1.1 hệ thống hỗ trợ nhiều thành phẩm trên một phiếu sản xuất.

??? question "Nguyên liệu tiêu hao được tính như thế nào?"

    Hệ thống tự tính theo công thức đã khai báo nhân với số lượng sản xuất. Người dùng không nhập tay lượng nguyên liệu.

??? question "Nếu nguyên liệu không đủ tồn thì có lưu phiếu được không?"

    Không. Nút Lưu phiếu bị khoá và hiển thị thông báo 'Có nguyên liệu không đủ tồn — không thể lưu phiếu.' Dòng nguyên liệu thiếu tô đỏ.

??? question "Thành phẩm không quản lý theo lô có cần khai lô không?"

    Không bắt buộc. Chỉ thành phẩm quản lý theo lô mới phải khai ít nhất một lô với mã lô, ngày sản xuất, hạn sử dụng và số lượng.

??? question "Lô nguyên liệu tiêu hao được phân bổ thế nào?"

    Hệ thống tự phân bổ vào các lô tồn cũ nhất tại kho. Người dùng có thể điều chỉnh thông qua ngăn Phân bổ lô tiêu hao. Nguyên liệu quản lý theo thực tế đích danh bắt buộc phân bổ đủ theo lô.

??? question "Ai có quyền xác nhận phiếu sản xuất?"

    Chỉ vai trò được cấp quyền xác nhận phiếu sản xuất mới thấy và bấm được nút Xác nhận. Quyền do cấu hình vai trò quyết định, không suy ra từ cấp tổ chức.

??? question "Giá vốn thành phẩm được tính ra sao?"

    Giá vốn thành phẩm bằng tổng chi phí nguyên liệu tiêu hao chia cho số lượng thành phẩm, không bóc thuế GTGT. Khi lưu nháp là giá ước tính; khi xác nhận là giá vốn thực.

??? question "Có thể hủy hoặc sửa phiếu đã xác nhận không?"

    Không. Hủy phiếu, sửa phiếu và hoàn tác tồn sau khi xác nhận nằm ngoài phạm vi chức năng này.

## Quản lý bảng giá sản phẩm

??? question "Bảng giá theo khu vực và bảng giá theo khách hàng khác nhau thế nào?"

    Bảng giá theo khu vực áp dụng cho các đơn vị (tỉnh/xã/điểm bán) được chọn. Bảng giá theo khách hàng áp dụng cho nhóm khách hàng hoặc khách hàng cụ thể, trên toàn bộ điểm bán, không gắn khu vực. Một bảng giá chỉ thuộc đúng một loại.

??? question "Khi điểm bán có nhiều bảng giá cùng hiệu lực, hệ thống chọn giá nào?"

    Ưu tiên bảng giá có phạm vi cụ thể hơn (điểm bán > xã > tỉnh), rồi ngày bắt đầu muộn hơn, rồi bảng tạo sau. Nếu đơn có khách hàng, bảng giá theo khách hàng khớp với khách đó được ưu tiên trước bảng giá theo khu vực; sản phẩm không có trong bảng giá theo khách hàng vẫn lấy giá từ bảng giá theo khu vực.

??? question "Tại sao không lưu được bảng giá sau khi sửa?"

    Có thể do: (1) chưa đổi Tên phiên bản khi bảng giá đã phê duyệt, (2) phiên bản trùng phiên bản đã từng duyệt, (3) không có thay đổi nào, (4) thiếu trường bắt buộc, hoặc (5) tên bảng giá trùng. Kiểm tra thông báo lỗi để xác định nguyên nhân.

??? question "Nhập bảng giá từ Excel có xóa sản phẩm đang có không?"

    Không. Khi cập nhật từ Excel, sản phẩm có trong tệp được thêm mới hoặc cập nhật giá; sản phẩm đang có nhưng không có trong tệp được giữ nguyên, không bị xóa.

??? question "Ai có quyền phê duyệt bảng giá?"

    Người dùng có quyền phê duyệt (approved_price_product), thường là Nhân viên quản lý cấp trên ở TCT. Người lập không tự phê duyệt được nếu không có quyền này.

??? question "Bảng giá đã phê duyệt mà sửa lại thì sao?"

    Hệ thống tự chuyển về trạng thái Chờ phê duyệt. Bảng giá phải được phê duyệt lại mới áp dụng tại điểm bán. Khi sửa phải đổi Tên phiên bản, không được dùng lại phiên bản đã từng duyệt.

??? question "Combo sản phẩm có gì đặc biệt trong bảng giá?"

    Giá combo luôn quản lý theo giá sau thuế. Bảng giá cấu hình 'Chưa bao gồm VAT' không được chứa combo. Nếu đổi phương thức sang chưa bao gồm VAT khi đang có combo, hệ thống yêu cầu xác nhận xóa toàn bộ combo.

??? question "Muốn xóa bảng giá thì dữ liệu có mất không?"

    Bảng giá bị xóa không còn hiển thị trên danh sách và không áp dụng tại điểm bán, nhưng dữ liệu vẫn được lưu để tra cứu lịch sử.

## Khuyến mại

??? question "Coupon và voucher khác nhau thế nào?"

    Coupon là mã giảm giá áp dụng trước khi thanh toán (giảm theo % hoặc VND trên đơn hàng). Voucher là phương thức thanh toán: mỗi đơn dùng một mã voucher, bật tắt theo cấu hình chuỗi, độc lập với coupon. Đơn thanh toán bằng voucher không được hoàn trả.

??? question "Người dùng cấp Tỉnh có thể sửa chương trình do Tổng công ty tạo không?"

    Chỉ khi chương trình đó có ngân sách và Tổng công ty cho phép cấp Tỉnh phân bổ lại. Khi lưu, hệ thống thực hiện phân bổ lại ngân sách cho các đơn vị trong tỉnh.

??? question "Lưu nháp chương trình có kiểm tra dữ liệu không?"

    Có. Lưu nháp vẫn kiểm tra đầy đủ biểu mẫu như khi lưu phát hành (kể cả phạm vi áp dụng).

??? question "Ngân sách chương trình được quản lý như thế nào khi bán hàng?"

    Ngân sách trừ qua 4 bước: giữ khi lưu nháp/đặt trước, chốt khi thanh toán, nhả khi xoá đơn nháp, hoàn khi trả hàng. Đơn tại quầy thiếu ngân sách bị chặn. Đơn offline đồng bộ lên vẫn ghi kể cả vượt ngân sách và được đánh dấu vượt. Hệ thống đối chiếu định kỳ 10 phút.

??? question "Chương trình có thể áp dụng cho sản phẩm combo không?"

    Có. Mọi nơi cho phép chọn sản phẩm trong chương trình đều cho phép chọn combo thay thế, thông qua ô chọn loại đối tượng (Sản phẩm / Combo sản phẩm / Sản phẩm trong danh mục). Cũng có thể chọn theo danh mục combo.

??? question "Từ 26/11/2026, tùy chọn 'xác định nhóm khách hàng ngay trong đơn' còn tác dụng không?"

    Tùy chọn được giữ trên form cấu hình nhưng không còn tác dụng khi bán. Mọi chương trình chỉ xét nhóm khách hiện tại của khách (FR-4.15).

??? question "Có thể xoá mã coupon đã sử dụng không?"

    Không. Chỉ mã coupon ở trạng thái chưa sử dụng mới được xoá (CT-7).

??? question "Mã coupon có thể in ra giấy không?"

    Có. Hỗ trợ in theo khổ A4 (lưới 3 cột) hoặc tem nhãn 50x30mm, 40x30mm, 35x22mm; chọn được cỡ chữ mã và độ rộng vạch barcode.

## Quản lý nhà cung cấp

??? question "Tại sao không xoá được nhà cung cấp?"

    Hệ thống không cung cấp chức năng xoá NCC trên giao diện. Thay vào đó, người dùng cấp trên điểm bán ngừng kích hoạt NCC. NCC ngừng sẽ không xuất hiện trong mặc định danh sách và không dùng cho nghiệp vụ mới.

??? question "Tại sao không gỡ được sản phẩm ký gửi khỏi nhà cung cấp?"

    Mỗi SKU ký gửi chỉ gắn với đúng một NCC trên toàn hệ thống và không gỡ được. Muốn đổi NCC cho hàng ký gửi phải khai SKU mới.

??? question "Bảng giá bắt buộc gắn hợp đồng, nhưng NCC chưa có hợp đồng thì sao?"

    Phải tạo hợp đồng NCC trước (menu Nhà cung cấp > Hợp đồng nhà cung cấp) và phê duyệt sang trạng thái Hiệu lực. Sau đó mới tạo bảng giá và chọn hợp đồng đó.

??? question "Khi một điểm bán thuộc nhiều bảng giá, giá nào được ưu tiên?"

    Phạm vi hẹp hơn được ưu tiên: điểm bán > bưu điện xã > bưu điện tỉnh > tổng công ty. Cùng cấp thì bảng giá ban hành gần nhất ưu tiên. Mặt hàng khu vực chưa khai giá thì lấy theo bảng giá TCT.

??? question "Hàng ký gửi có được hưởng khuyến mãi khi đặt hàng không?"

    Không. Hàng ký gửi không được áp chương trình khuyến mãi NCC, chặn ở 3 lớp: khi tạo chương trình, khi tính ưu đãi và khi lưu phiếu đặt hàng. Dòng ký gửi hiển thị nhãn "Hàng ký gửi - Không áp dụng khuyến mại".

??? question "Tại sao không thanh toán được công nợ NCC?"

    Kiểm tra: (1) Phải mở ca làm việc; (2) Nếu NCC còn khoản ký gửi chưa qua đối soát kỳ thì hệ thống chặn; (3) Số tiền phải > 0 và không vượt công nợ hiện tại.

??? question "Hợp đồng ngừng kích hoạt khác gì hết hiệu lực?"

    Ngừng kích hoạt là tạm dừng thủ công bởi người dùng (có thể kích hoạt lại), hợp đồng vẫn ở trạng thái Hiệu lực nhưng không được chọn cho nghiệp vụ mới. Hết hiệu lực là do quá ngày kết thúc, hệ thống tự chuyển.

??? question "Giá nhập trước VAT hay sau VAT là giá gốc?"

    Từ v1.7, giá nhập trước VAT là giá nguồn (nhận tối đa 6 chữ số lẻ). Giá sau VAT chỉ đọc, hệ thống tự tính. Đơn đặt hàng, phiếu nhập, đối soát hoá đơn đều tính từ giá trước VAT.

## Đặt hàng nhà cung cấp

??? question "Phiếu đề xuất và phiếu đặt hàng khác nhau thế nào?"

    Phiếu đề xuất là yêu cầu bổ sung hàng do điểm bán/đơn vị lập, phải qua phê duyệt. Phiếu đặt hàng nhà cung cấp là chứng từ gửi NCC để mua hàng, được tạo từ một hoặc nhiều phiếu đề xuất đã duyệt.

??? question "Gợi ý đặt hàng tự động tính số lượng đề xuất như thế nào?"

    Hệ thống tính định mức cần đạt = max(định mức tối thiểu, tốc độ bán bình quân × tổng ngày cần phủ), rồi trừ tồn hiện tại và hàng đang về. Số được làm tròn lên bội số đơn vị NCC bán (ví dụ bán theo thùng 24). Mặt hàng chưa đủ lịch sử bán chỉ áp định mức tồn.

??? question "Tại sao bấm 'Gửi nhà cung cấp' mà NCC không nhận được email?"

    Nút 'Gửi nhà cung cấp' trên chi tiết phiếu chỉ đổi trạng thái sang Đã gửi NCC, không gửi thư. Muốn gửi thư phải dùng nút 'Gửi NCC (n)' trên màn hình danh sách hoặc 'Gửi lại' trong khối email của chi tiết phiếu.

??? question "Cấp tỉnh muốn đặt hàng NCC cấp Tổng công ty thì làm sao?"

    Tỉnh tạo phiếu đặt hàng và chọn NCC cấp TCT, bấm 'Gửi phê duyệt'. Phiếu chuyển sang Chờ TCT duyệt. TCT duyệt chọn kho đứng tên đặt hàng rồi gửi phiếu cho NCC.

??? question "NCC giao ít hơn số đã xác nhận thì xử lý thế nào?"

    Nhập kho đúng số thực nhận. Hệ thống hỏi chọn: 'Tạo đơn giao sau' (đóng phiếu gốc, tạo phiếu mới cho phần thiếu) hoặc 'Để sau' (giữ phiếu Giao một phần để nhập tiếp đợt sau).

??? question "Có thể nhập nhiều phiếu đặt hàng cùng lúc không?"

    Có, dùng chức năng Nhập Excel trên danh sách phiếu đặt hàng. Các dòng cùng mã phiếu gộp thành một phiếu, giá lấy theo bảng giá NCC, CTKM áp tự động.

??? question "Mẫu thư đơn đặt hàng do ai cấu hình?"

    NCC cấp TCT do TCT cấu hình; NCC cấp tỉnh do chính tỉnh đó cấu hình. Tỉnh không sửa được mẫu cấp TCT và mẫu tỉnh khác. Tỉnh chưa có mẫu riêng thì dùng mẫu cấp TCT.

## Trả hàng nhà cung cấp

??? question "Tồn kho điểm bán bị trừ lúc nào?"

    Tồn kho chỉ bị trừ khi cấp tỉnh (hoặc TCT) duyệt phiếu, theo số lượng duyệt. Lúc tạo phiếu, tồn kho chưa thay đổi.

??? question "Phiếu trả có mấy luồng duyệt?"

    Từ 29/10/2026 có bốn luồng: Điểm bán – theo lô; Điểm bán – không theo lô (thêm bước Kinh doanh Tỉnh chọn NCC + giá và xác nhận xuất kho); Kho tỉnh – gắn PNK; Kho TCT – gắn PNK. Các luồng gom/tách phiếu cũ đã gỡ.

??? question "Muốn sửa phiếu đã nộp (Chờ duyệt) thì làm sao?"

    Vẫn sửa được: vào Sửa phiếu, chỉnh hàng rồi chọn Lưu nháp (rút về Nháp) hoặc Nộp phiếu (giữ Chờ duyệt). Phiếu đã Duyệt hoặc xử lý thì không sửa được.

??? question "Nhà cung cấp từ chối đợt trả thì xử lý thế nào?"

    Bấm 'NCC từ chối', nhập lý do; sau đó cấp đang giữ hàng chọn Huỷ hàng hoặc Giữ lại trong kho. Công nợ đã giảm lúc xuất kho sẽ được đảo lại.

??? question "Đối soát hoá đơn lệch thì phải làm gì?"

    Nút Chốt chứng từ bị khoá khi lệch. Phải sửa phiếu trả hoặc đề nghị NCC phát hành lại hoá đơn, rồi bấm Đối soát lại cho tới khi khớp.

??? question "Có thể huỷ phiếu ở trạng thái nào?"

    Huỷ được ở mọi trạng thái trừ Đã tách phiếu, Đã gom phiếu và Đã xử lý xong.

??? question "Giá trả hàng lấy từ đâu?"

    Hệ thống giữ nguyên giá gốc lô khi nhập, người dùng không được nhập giá. Giá này được dùng qua mọi cấp để tính công nợ.

??? question "Dung sai đối soát hoá đơn là bao nhiêu?"

    SL phải khớp tuyệt đối sau quy đổi về đơn vị gốc. Chênh lệch tiền tối đa 10 đồng.

## Quản lý vận chuyển

??? question "Đơn vận chuyển tạo ở đâu?"

    Chỉ tạo được từ màn hình chi tiết phiếu chuyển kho, khi phiếu chưa có đơn vận chuyển và đang ở trạng thái chờ xác nhận hoặc đang vận chuyển. Danh sách đơn vận chuyển không có nút thêm mới.

??? question "Trạng thái giao hàng có bắt buộc đi theo thứ tự không?"

    Không. Hệ thống cho phép chọn bất kỳ trạng thái nào (Chờ giao, Đang giao, Đã giao), kể cả quay lại trạng thái trước.

??? question "Tổng nợ có bao gồm bồi thường không?"

    Thẻ 'Tổng nợ' trên màn Lịch sử ghi nợ tính cả bồi thường (bồi thường giảm nợ, thu hồi tăng nợ). Nhưng ô 'Nợ hiện tại' trên form Thanh toán công nợ chỉ tính Tổng tiền giao hàng − Đã thanh toán giao hàng, không trừ bồi thường.

??? question "Mã vận đơn được sinh như thế nào?"

    Hệ thống tự sinh theo format VD-{mã điểm bán}-{8 ký tự}. Người dùng có thể chỉnh lại nhưng không được trùng.

??? question "Bồi thường ảnh hưởng công nợ ra sao?"

    Lập phiếu bồi thường làm giảm công nợ của đơn vị (công nợ có thể âm nếu bồi thường vượt cước). Thu hồi bồi thường làm tăng công nợ trở lại.

??? question "Nhân viên vận chuyển có đổi sang đơn vị khác được không?"

    Không. Khi cập nhật nhân viên, đơn vị vận chuyển bị khóa chỉ đọc. Nếu cần chuyển, phải xóa và tạo lại ở đơn vị mới.

??? question "Dữ liệu vận chuyển của cấp trên có gộp cấp dưới không?"

    Danh sách đơn vị và nhân viên chỉ hiện dữ liệu do đúng đơn vị người dùng tạo, cấp trên không xem gộp. Riêng danh sách đơn vận chuyển, cấp trên thấy đơn có đơn vị đi hoặc đến thuộc mã tổ chức của mình.

## Hàng ký gửi

??? question "Hàng ký gửi khác hàng mua đứt ở điểm nào?"

    Hàng ký gửi vẫn thuộc sở hữu NCC trong suốt thời gian nằm trong kho; nhập kho không phát sinh công nợ, nghĩa vụ phải trả chỉ hình thành khi bán được hàng. Hàng mua đứt phát sinh công nợ ngay khi nhập kho.

??? question "Tại sao bán hàng ký gửi bị chặn chốt hoá đơn?"

    Hệ thống chặn khi mặt hàng ký gửi chưa khai giá hoặc chưa gán NCC. Cần vào Nhà cung cấp khai bảng giá (đã công bố, đơn giá > 0) hoặc gán SKU cho NCC trước.

??? question "Nghĩa vụ phải trả NCC có giảm khi bán giá thấp hơn giá ký gửi không?"

    Không. Nghĩa vụ luôn tính đủ theo đơn giá ký gửi, không giảm theo khuyến mãi hoặc giá bán thực tế (CT-5).

??? question "Chốt kỳ rồi phát hiện sai số liệu thì xử lý thế nào?"

    Chốt kỳ là thao tác một chiều, không mở lại được. Nếu cần điều chỉnh phải lập chứng từ điều chỉnh ở kỳ hiện tại.

??? question "Muốn chi tiền cho NCC nhưng bị chặn thì phải làm gì?"

    Hệ thống chặn chi tiền khi NCC còn khoản nghĩa vụ ở trạng thái tạm tính. Phải hoàn tất đối soát và chốt tất cả các kỳ liên quan trước khi chi tiền.

??? question "Từ 11/2026, kỳ đối soát tạo như thế nào?"

    Người dùng bấm Tạo kỳ đối soát, chọn NCC và thời gian kỳ (nằm trong cùng một tháng, liền kề kỳ trước). Hệ thống không còn tự sinh kỳ từ hợp đồng.

??? question "Phiếu nhập kho hàng ký gửi có hiển thị thanh toán không?"

    Phiếu toàn hàng ký gửi ẩn toàn bộ khối thanh toán, thay bằng dòng giải thích 'nhập kho không phát sinh công nợ'. Phiếu trộn hai loại vẫn hiển thị thanh toán cho phần hàng mua đứt.

??? question "Đối soát theo file với NCC gồm những bước gì?"

    Bắt đầu đối soát chụp số liệu (File 1 gửi NCC) → Tải File 2 của NCC (hệ thống so từng dòng: Khớp/Chênh lệch/Dòng lạ) → BĐT lưu đề xuất và xác nhận → Tải File Final → Xác nhận số lượng (kỳ chuyển Đã chốt kỳ). Có thể Huỷ đối soát, chụp lại.

## Quản lý Quầy thu ngân

??? question "Mỗi quầy có bao nhiêu quỹ tiền mặt?"

    Mỗi quầy gắn đúng một quỹ tiền mặt, được tạo tự động khi tạo quầy. Không dùng chung quỹ giữa các quầy.

??? question "Muốn thu tiền mặt bán hàng thì cần làm gì trước?"

    Phải mở ca tại một quầy thu ngân trước. Chưa mở ca thì hệ thống chặn không cho thu tiền mặt.

??? question "Có thể đổi mã quầy sau khi tạo không?"

    Không. Từ 11/2026 mã quầy bị khoá ở màn hình cập nhật, chỉ đổi được tên quầy.

??? question "Ngừng quầy thì dữ liệu ca và quỹ cũ có mất không?"

    Không. Dữ liệu lịch sử được giữ nguyên; quỹ tiền mặt của quầy cũng ngừng hoạt động nhưng không xoá.

??? question "Chốt ca bị lệch quỹ thì phải làm sao?"

    Nhập nội dung giải trình chênh lệch (bắt buộc) trước khi bấm Xác nhận chốt ca. Hệ thống tự lập phiếu chênh lệch chờ quản lý điểm bán duyệt; việc duyệt không cản chốt ca.

??? question "Ca tạm tính là gì và xử lý thế nào?"

    Ca có đơn offline chưa đồng bộ đủ hoặc bút toán chưa khớp sẽ được đánh dấu Tạm tính. Bấm Tính lại để hệ thống tính lại; nếu vẫn chưa đủ, bấm Chốt số nhập lý do để chốt dù đơn chưa về đủ.

??? question "Sổ quỹ cửa hàng / Quỹ thu từ bán hàng còn dùng không?"

    Đã ngừng sử dụng từ 25/09/2026. Tiền mặt bán hàng chỉ ghi vào quỹ của quầy thu ngân.

## Bán hàng (Đơn hàng)

??? question "Có thể mở nhiều đơn hàng cùng lúc không?"

    Có, hệ thống hỗ trợ mở nhiều đơn song song dạng tab; mỗi tab là một đơn độc lập. Phím F1 mở tab mới, F2 đóng tab.

??? question "Nếu chưa mở ca tại quầy thì có bán được không?"

    Vẫn tạo đơn được nhưng không thu được tiền mặt. Hệ thống chặn với thông báo 'Chưa mở ca tại quầy nên không ghi nhận được tiền mặt'. Thanh toán bằng phương thức khác (QR, chuyển khoản) không bị chặn.

??? question "Đơn nháp và Đặt hàng trước khác nhau thế nào?"

    Từ phiên bản 1.4, nút 'Lưu nháp' đổi thành 'Đặt hàng trước' và trạng thái đơn hiển thị 'Đặt hàng trước' thay cho 'Đơn nháp'. Nghiệp vụ giống nhau: đơn được lưu tạm, chưa thanh toán, có thể mở lại để tiếp tục.

??? question "Phương thức thanh toán nào có thể dùng?"

    Tiền mặt, Chuyển khoản, Quét QR (VietQR/PostPay), Thanh toán bằng điểm, Đa phương thức kết hợp. Thẻ VISA đã bỏ từ 17/11/2026. Bán ngoại tuyến chỉ dùng tiền mặt.

??? question "Đổi trả hàng xả kho được không?"

    Đơn gốc chỉ gồm hàng xả kho thì nút Đổi trả bị vô hiệu. Đơn có lẫn hàng thường vẫn vào được màn đổi trả nhưng hệ thống chặn trả dòng hàng xả kho.

??? question "Quét mã vạch hàng cân hoạt động thế nào?"

    Mã vạch hàng cân (tiền tố 20–29) được tách thành mã hàng và phần khối lượng, có kiểm tra checksum. Khối lượng sai hoặc bằng 0 sẽ báo lỗi.

??? question "Sản phẩm chưa có bảng giá thì có bán được không?"

    Dòng sản phẩm vẫn vào giỏ nhưng mọi nút thanh toán bị khoá với thông báo 'Đơn hàng có sản phẩm chưa nằm trong bảng giá nào đang có hiệu lực tại điểm bán'.

## Quản lý khách hàng

??? question "Mã khách hàng có bắt buộc không? Có thể tự đặt hay hệ thống tự sinh?"

    Mã khách hàng bắt buộc, không được trùng trong chuỗi, chỉ gồm chữ/số/-/_, tối thiểu 2 ký tự. Trên biểu mẫu có nút biểu tượng bánh răng để sinh mã ngẫu nhiên.

??? question "Số điện thoại có được trùng giữa các khách hàng không?"

    Có, từ phiên bản 1.3 số điện thoại được phép trùng. Khách hàng được định danh bằng mã khách hàng, không phải số điện thoại.

??? question "Có thể sửa mã khách hàng hoặc số điện thoại sau khi tạo không?"

    Không thể đổi mã khách hàng khi sửa. Số điện thoại đã có cũng không đổi được, chỉ bổ sung khi đang trống.

??? question "Muốn xóa khách hàng nhưng hệ thống báo lỗi thì phải làm gì?"

    Khách còn công nợ thì không xóa được. Cần thu hồi hoặc xử lý hết công nợ trước. Ngoài ra, có thể dùng chức năng Ngừng hoạt động thay cho xóa.

??? question "Phân loại kế toán công nợ dùng để làm gì?"

    Trường Phân loại kế toán công nợ quyết định tài khoản ghi Nợ khi khách còn nợ: 'Khách lẻ vãng lai' treo trách nhiệm giao dịch viên, 'Khách sỉ / Đại lý' ghi công nợ phải thu.

??? question "Nhập khách hàng từ Excel có thể dùng file .csv không?"

    Có, hệ thống chấp nhận tệp .xls, .xlsx và .csv, dung lượng dưới 30MB.

??? question "Tab Khách hàng offline dùng khi nào?"

    Dùng để xem và đồng bộ khách hàng đã tạo khi mất mạng. Khi có mạng lại, bấm 'Đồng bộ ngay' để đẩy khách offline lên hệ thống.

??? question "Người dùng cấp chuỗi và cấp điểm bán khác nhau gì khi dùng phân hệ này?"

    Cấp điểm bán thao tác trong phạm vi điểm bán (thêm/sửa/xóa/tra cứu khách). Cấp chuỗi chỉ tra cứu toàn chuỗi, có thêm bộ lọc trạng thái, loại khách hàng, nhóm và chi nhánh.

## Khách hàng thân thiết (Loyalty)

??? question "Mỗi điểm bán có thể chạy bao nhiêu chương trình tích điểm cùng lúc?"

    Mỗi chuỗi chỉ có tối đa một chương trình tích điểm và một chương trình đổi điểm đang bật tại một thời điểm (CT-1). Muốn bật chương trình mới phải tắt chương trình hiện tại trước.

??? question "Xoá chương trình có mất dữ liệu không?"

    Không. Xoá chương trình chỉ đặt trạng thái Ngừng hoạt động, bản ghi vẫn được giữ lại. Giao diện hiện chưa có nút Xoá, chỉ thao tác qua bật/tắt công tắc.

??? question "Tích điểm theo đơn hàng và theo sản phẩm khác nhau thế nào?"

    Theo đơn hàng: tính điểm dựa trên tổng giá trị thanh toán của đơn. Theo sản phẩm: tính điểm dựa trên giá bán sau thuế của từng sản phẩm, có thể lọc thêm theo ngành hàng và loại trừ sản phẩm giảm giá.

??? question "Khách thanh toán một phần bằng điểm thì phần còn lại có được tích điểm không?"

    Có. Cấu hình 'Không tích điểm cho hóa đơn thanh toán bằng điểm' chỉ quyết định có cộng thêm điểm tương ứng phần tiền đã trả bằng điểm hay không — phần tiền còn lại vẫn được tích điểm (FR-1.6).

??? question "Có thể giới hạn chương trình cho một số điểm bán cụ thể không?"

    Có. Ở thẻ 'Phạm vi áp dụng', chọn 'Chọn phạm vi cụ thể' rồi chọn đơn vị theo bưu điện tỉnh, bưu điện xã hoặc điểm bán (FR-1.11, FR-2.7).

??? question "Điểm được tính như thế nào khi bán hàng?"

    Số điểm = phần nguyên của (số tiền làm căn cứ ÷ số tiền chi tiêu cho 1 điểm). Ví dụ tỷ lệ 10.000đ = 1 điểm, đơn 95.000đ → 9 điểm. Không tích điểm (0 điểm) khi khách ngoài nhóm áp dụng, đơn dưới giá trị tối thiểu, hoặc vi phạm điều kiện loại trừ (FR-1.12).

??? question "Khách đổi điểm được giảm trừ bao nhiêu tiền?"

    Số tiền giảm trừ = số điểm sử dụng × giá trị 1 điểm, tối đa bằng tổng tiền đơn hàng. Phải thỏa: chương trình đang bật, trong thời gian hiệu lực, điểm bán thuộc phạm vi, đơn đạt giá trị tối thiểu, khách đủ điểm (FR-2.8).

## Hoàn trả và Đổi hàng cho khách

??? question "Đơn đã quá hạn hoàn trả thì xử lý thế nào?"

    Vẫn lập được phiếu hoàn trả nhưng phiếu ở trạng thái Chờ duyệt. Quản lý điểm bán hoặc cấp trên phê duyệt thì mới hoàn tất. Tuy nhiên đơn quá hạn không được đổi hàng.

??? question "Đơn thanh toán bằng voucher có hoàn trả được không?"

    Không. Hệ thống chặn hoàn trả đơn đã áp dụng voucher.

??? question "Sản phẩm xả kho có được trả lại không?"

    Không. Sản phẩm thuộc chương trình xả kho hoặc lô xả kho không được trả, kể cả khi duyệt vượt quyền.

??? question "Phí trả hàng tính như thế nào?"

    Phí trả hàng do nhân viên nhập, trừ vào tiền hoàn cho khách. Phí không được lớn hơn số tiền hoàn trả.

??? question "Tiền hoàn cho khách tính ra sao nếu đơn còn nợ?"

    Tiền thực chi cho khách = giá trị hàng hoàn - số nợ còn lại của đơn - phí trả hàng. Hệ thống cấn trừ nợ trước khi chi tiền.

??? question "Quà tặng kèm đơn gốc xử lý như thế nào khi hoàn trả?"

    Quà tặng phải trả lại; nếu không trả được, hệ thống thu bù bằng phiếu thu riêng, không trừ vào tiền hoàn.

??? question "Có cần mở ca tại quầy mới hoàn trả được không?"

    Có, nếu hoàn tiền mặt thì bắt buộc phải có ca đang mở tại quầy thu ngân có quỹ tiền mặt. Duyệt phiếu quá hạn chỉ cần ca khi thực sự phải chi tiền.

??? question "Hàng đổi có được áp khuyến mại không?"

    Có. Hàng đổi được xét chương trình khuyến mại và coupon như một đơn mới, tách khỏi khuyến mại của đơn gốc.

## Công nợ nhà cung cấp

??? question "Số còn nợ trên màn hình danh sách được tính như thế nào?"

    Số còn nợ = Tổng tiền phát sinh − Đã thanh toán − Hoàn trả hàng − Chiết khấu ngoài hoá đơn − Điều chỉnh đối chiếu đã duyệt (FR-1.5).

??? question "Tại sao phiếu nhập đã có nhưng chưa thấy ghi nợ trên sổ?"

    Từ v1.5, nợ phiếu nhập mua hàng chỉ ghi khi kế toán duyệt bảng kê hoá đơn ở màn Kế toán duyệt công nợ NCC, không còn ghi ngay khi xác nhận hạch toán theo PO (FR-3.4).

??? question "Tôi lập chứng từ điều chỉnh xong mà số dư chưa thay đổi?"

    Chứng từ điều chỉnh chỉ cộng vào số dư sau khi được người khác duyệt (CT-6). Nháp và chờ duyệt chưa ảnh hưởng số dư.

??? question "Tại sao tôi không duyệt được chứng từ điều chỉnh mình vừa lập?"

    Người lập không được tự duyệt chứng từ của mình (CT-5). Phải nhờ người quản lý cấp trên khác duyệt.

??? question "Chứng từ đã duyệt bị sai thì sửa thế nào?"

    Không được sửa hay xoá chứng từ đã duyệt. Phải dùng chức năng Đảo chứng từ để ghi thêm một chứng từ ngược dấu, sau đó lập chứng từ mới nếu cần (CT-7).

??? question "Tại sao hệ thống chặn thanh toán và báo NCC còn hàng ký gửi?"

    Nếu NCC còn hàng ký gửi chưa đối soát, hệ thống không cho chi tiền (CT-10). Cần hoàn tất đối soát hàng ký gửi trước.

??? question "Nhóm PO chưa xác định hạn gồm những đơn nào?"

    Là các PO còn nợ nhưng chưa gắn hợp đồng NCC, nên không suy ra được hạn thanh toán. Cột hạn thanh toán bị ẩn hẳn ở nhóm này (FR-5.8).

## Quản lý công nợ nộp tiền Điểm bán – Bưu điện tỉnh – Tổng công ty

??? question "Kết ca lệch tiền có bị chặn không?"

    Không. Hệ thống tự lập phiếu chênh lệch két khi kết ca lệch tiền nhưng không chặn kết ca. Sổ quỹ quầy chỉ được nắn về số đếm thực tế khi quản lý duyệt giải trình.

??? question "Muốn xác nhận nhận tiền từng phiếu tại Bưu điện tỉnh được không?"

    Không. Hệ thống từ chối xác nhận lẻ từng phiếu. Bưu điện tỉnh phải lập chuyến bàn giao (thẻ Bưu điện Tỉnh nhận tiền), kiểm đếm từng túi rồi xác nhận cả chuyến để sinh bút toán ghi tiền vào quỹ.

??? question "Mở kỳ đối soát cần điều kiện gì?"

    Cần mọi điểm bán của tỉnh đã có nợ đầu kỳ đã ký, cùng pod với tỉnh, kỳ tròn tháng và nối liền kỳ trước (kỳ đầu tiên miễn điều kiện nối liền).

??? question "Chốt ngày cần điều kiện gì?"

    Không còn ca chưa kết và không còn giao dịch tạm nộp chờ tra soát. Nếu còn, hệ thống hiển thị lý do cụ thể và chặn chốt.

??? question "Nợ đầu kỳ đã ký có sửa được không?"

    Không sửa trực tiếp. Muốn đổi phải lập bản khai điều chỉnh. Bỏ trống số nợ khác với khai bằng 0 — phải nhập rõ ràng.

??? question "Tiền bàn giao cho đơn vị vận chuyển mà đơn vị vận chuyển giao thiếu thì xử lý thế nào?"

    Khoản lệch giữa số điểm bán giao và số Bưu điện tỉnh đếm được là nợ của đơn vị vận chuyển, ghi vào sổ nợ đơn vị vận chuyển. Điểm bán được ghi đủ số đã giao, không chịu trách nhiệm.

??? question "Bút toán cấn trừ sinh khi nào?"

    Chỉ khi biên bản quyết toán nội bộ được ký đủ chữ ký lãnh đạo hai cấp (Bưu điện tỉnh ký trước, Tổng công ty ký sau). Kỳ chuyển sang trạng thái đã cấn trừ, chốt sổ.

??? question "Đối soát chuyển khoản có cần sao kê ngân hàng không?"

    Nếu chưa nạp sao kê ngân hàng, hệ thống cảnh báo kết quả mới đối chiếu hai nguồn (điểm bán và cổng thanh toán), chưa xác nhận tiền đã về tài khoản.

## Công nợ nhân viên

??? question "Công nợ theo đơn hàng và công nợ với cửa hàng khác nhau thế nào?"

    Công nợ theo đơn hàng là tiền khách hàng còn nợ trên các đơn do nhân viên lập (ghi nợ khi bán). Công nợ với cửa hàng là tiền nhân viên nợ cửa hàng do thiếu hụt khi kiểm kho hoặc hàng hỏng khi xuất kho. Hai loại này theo dõi trên hai tab riêng.

??? question "Tôi là quản lý cấp tỉnh, có thanh toán được công nợ cho nhân viên không?"

    Không. Chỉ người dùng cấp điểm bán tại đúng điểm bán của mình mới thấy nút Thanh toán và thực hiện được. Cấp trên (xã, tỉnh, Tổng công ty) chỉ xem.

??? question "Hệ thống phân bổ tiền thanh toán như thế nào?"

    Khi nhập tổng tiền, hệ thống tự phân bổ vào các khoản nợ theo thứ tự phát sinh từ cũ đến mới. Có thể sửa tay số tiền trả của từng khoản, hệ thống sẽ tự cập nhật lại ô tổng tiền.

??? question "Đơn nháp hoặc đơn hủy có xuất hiện trong công nợ theo đơn hàng không?"

    Không. Chỉ đơn hàng đã hoàn thành hoặc kết thúc thanh toán mới được tính. Đơn khách đã trả đủ tiền cũng không hiển thị (trừ khi xem chi tiết với trạng thái Đã thanh toán).

??? question "Có xuất được danh sách công nợ ra file không?"

    Có, bấm nút Xuất Excel trên tab Công nợ theo đơn hàng. Tệp lấy đúng bộ lọc đang áp dụng và giữ nguyên cấu trúc cột như giao diện. Chỉ người được cấp quyền mới thấy nút này.

??? question "Nhân viên làm ở nhiều điểm bán thì xem công nợ thế nào?"

    Trên tab Công nợ với cửa hàng, nhân viên làm nhiều điểm bán hiện thành nhiều dòng (mỗi dòng một điểm bán). Chi tiết công nợ theo đơn hàng có ô chọn cửa hàng để chuyển đổi.

??? question "Tại sao tôi không thấy nút Thanh toán trên chi tiết công nợ?"

    Hai trường hợp: (1) Nhân viên không còn khoản nợ nào chưa thanh toán → nút bị khóa; (2) Bạn là người dùng cấp trên điểm bán → chỉ xem, không có nút Thanh toán.

## Công nợ nội bộ giữa Bưu điện tỉnh và Tổng công ty

??? question "Ai có thể khai báo thanh toán?"

    Cả hai phía đều khai báo được: bên trả tiền (bưu điện tỉnh) hoặc bên nhận tiền (Tổng công ty). Người khai báo phải thuộc một trong hai đơn vị của cặp công nợ.

??? question "Khai báo xong thì số nợ có giảm ngay không?"

    Không. Phiếu sau khi khai báo ở trạng thái Chờ xác nhận, số còn nợ chưa thay đổi. Chỉ khi bên đối ứng xác nhận thì tiền mới được cấn trừ.

??? question "Phiếu bị từ chối thì xử lý thế nào?"

    Phiếu bị từ chối không thay đổi số liệu công nợ. Người khai báo nhận thông báo kèm lý do từ chối, và có thể khai báo phiếu mới nếu cần.

??? question "Tôi ở bưu điện tỉnh, có thấy công nợ của tỉnh khác không?"

    Không. Người dùng chỉ xem và thao tác được trên dữ liệu công nợ thuộc phạm vi tổ chức của mình. Bưu điện tỉnh chỉ thấy khoản nợ của chính đơn vị mình.

??? question "Phân bổ tự động hoạt động thế nào?"

    Nhập tổng số tiền muốn trả vào ô Phân bổ tự động, hệ thống rải lần lượt vào các phiếu nợ cũ trước, mỗi phiếu tối đa bằng phần còn nợ của nó, cho tới khi hết tiền. Có thể điều chỉnh tay sau đó.

??? question "Tại sao tôi không thấy nút Xác nhận/Từ chối trên phiếu?"

    Nút chỉ hiển thị trên phiếu đang Chờ xác nhận mà người dùng được phép xử lý. Phiếu đã xác nhận/từ chối thì cột thao tác để trống. Ngoài ra, người dùng cấp điểm bán không thấy nút trên phiếu do chính mình khai báo.

??? question "Giá trị hàng trả lại xử lý thế nào?"

    Khi tỉnh trả hàng về Tổng công ty, giá trị hàng trả được cấn trừ thẳng vào số còn nợ mà không cần lập phiếu thanh toán. Hệ thống xác định cặp công nợ theo mã tỉnh của đơn vị trả hàng.

??? question "Dữ liệu hai bên có bị lệch không?"

    Hai bên mỗi bên lưu một bản ghi công nợ theo góc nhìn riêng, nhưng mọi thao tác khai báo/xác nhận/từ chối đều được truyền sang bên còn lại tự động (chạy nền). Khi truyền xong, hai bên luôn khớp nhau.

## Phiếu thu

??? question "Phiếu thu bán hàng có sửa hoặc xoá được không?"

    Không. Phiếu thu tiền bán hàng và phiếu thu do hệ thống tự sinh không được chỉnh sửa và không được xoá (CT-5). Biểu tượng sửa và xoá bị vô hiệu trên các phiếu này.

??? question "Thu tiền mặt mà chưa mở ca thì có lập phiếu thu được không?"

    Nếu không chọn quỹ thu cụ thể và chưa mở ca tại quầy, hệ thống từ chối lưu và báo 'Chưa mở ca tại quầy nên không ghi nhận được tiền mặt'. Cần mở ca hoặc chọn quỹ quầy thu ngân cụ thể.

??? question "Phiếu thu bằng chuyển khoản có ghi vào quỹ không?"

    Không. Phiếu thu bằng phương thức khác tiền mặt không ghi vào quỹ tiền mặt của quầy thu ngân. Chỉ phiếu thu tiền mặt mới ghi nhận quỹ.

??? question "Xoá phiếu thu có mất dữ liệu không?"

    Xoá phiếu thu là xoá mềm: phiếu ra khỏi danh sách và huỷ ghi nhận quỹ, nhưng dữ liệu vẫn được lưu để phục vụ tra soát (CT-7).

??? question "Người dùng bị giới hạn phạm vi dữ liệu thì thấy gì?"

    Chỉ thấy phiếu thu do chính mình lập (CT-9, FR-1.13). Các phiếu thu do người khác lập hoặc hệ thống tự sinh sẽ không hiển thị.

??? question "Thẻ VISA còn dùng để thu phiếu thu không?"

    Từ phiên bản 1.2, thẻ VISA đã bỏ khỏi phương thức thanh toán (FR-1.6). Chỉ phiếu cũ trước đó mới có phương thức thẻ VISA.

??? question "Danh mục mặc định của hệ thống có xoá hoặc sửa được không?"

    Không. Danh mục mặc định của hệ thống chỉ được xem, không được sửa và không được xoá (CT-8, FR-4.6).

??? question "Cấp trên (xã/tỉnh/TCT) có xem được phiếu thu của điểm bán cấp dưới không?"

    Có, từ phiên bản 1.2 (FR-1.1), cấp trên chọn đơn vị hoặc điểm bán để xem danh sách, chi tiết, in và xuất Excel phiếu thu.

## Đối soát hoá đơn

??? question "Hoá đơn tải lên không tự khớp được phiếu đặt hàng thì phải làm sao?"

    Hoá đơn sẽ nằm ở thẻ Hoá đơn chưa gắn PO. Nhân viên dùng thao tác 'Gán PO' để chỉ định phiếu đặt hàng thủ công, sau đó hệ thống đối soát lại.

??? question "Hoá đơn điều chỉnh chưa xác định dấu tăng/giảm thì xử lý thế nào?"

    Kế toán vào thẻ Đối soát công nợ trong chi tiết đối soát, chọn tính chất điều chỉnh (Tăng/Giảm/Không đổi) cho hoá đơn đó. Chưa chọn thì phiếu không đủ điều kiện hạch toán.

??? question "Duyệt nhầm hoá đơn thì sửa được không?"

    Nếu hoá đơn còn ở trạng thái Duyệt (chưa gửi kế toán), bấm Huỷ duyệt để đưa hoá đơn về Kiểm tra lại.

??? question "Khi nào công nợ nhà cung cấp được ghi nhận?"

    Từ phiên bản 2.0, không còn tự động hạch toán. Bộ phận đối soát Duyệt rồi Gửi kế toán tạo bảng kê. Kế toán duyệt hoá đơn trong bảng kê thì hệ thống mới ghi nợ nhà cung cấp (trạng thái Chốt).

??? question "Có thể nạp hoá đơn tự động từ email không?"

    Có. Quản trị đơn vị cấu hình hòm thư IMAP tại Cấu hình → Hòm mail nhận hoá đơn. Hệ thống định kỳ lấy thư, tách tệp XML và nạp vào luồng đối soát tự động.

??? question "Tải hoá đơn trùng thì hệ thống xử lý thế nào?"

    Hệ thống từ chối hoá đơn trùng ký hiệu, số và mã số thuế người bán — cả tải tay lẫn nạp email, kể cả đổi tên tệp. Báo rõ hoá đơn nào trùng và phiếu đặt hàng đang gắn.

??? question "Dung sai đối soát là bao nhiêu?"

    Dung sai tiền là 10 đồng; số lượng phải khớp tuyệt đối. Kết luận khớp/lệch chỉ dựa trên hoá đơn và phiếu nhập kho.

??? question "Xuất file gì từ phân hệ đối soát?"

    Hai loại: (1) Excel danh sách hoá đơn XML chi tiết theo dòng hàng, (2) Công văn xác nhận hạch toán (.docx) theo nhà cung cấp và tháng hoá đơn, có bước xem trước.

## Kế toán tự động

??? question "Nhân viên bán hàng tại điểm bán có cần thao tác kế toán không?"

    Không. Phân hệ Kế toán tự động sinh bút toán ngầm khi chứng từ được duyệt. Nhân viên điểm bán không nhìn thấy và không được vào màn hình kế toán.

??? question "Bút toán đã ghi sổ bị sai thì sửa thế nào?"

    Không sửa được bút toán đã ghi sổ. Phải lập chứng từ đảo hoặc chứng từ điều chỉnh ở màn hình nghiệp vụ tương ứng (kho, mua hàng, bán hàng).

??? question "Chứng từ bị chặn ghi sổ thì xử lý ở đâu?"

    Mở màn hình Hàng đợi bút toán lỗi. Mỗi dòng lỗi nêu nguyên nhân và hướng xử lý gợi ý. Khắc phục xong bấm 'Chạy lại' để hệ thống sinh lại bút toán.

??? question "Ai được cấu hình định khoản?"

    Chỉ nhân viên kế toán trưởng cấp Tổng công ty. Người dùng cấp điểm bán và cấp tỉnh không được truy cập màn hình cấu hình định khoản.

??? question "Điều chuyển hàng trong cùng bưu điện tỉnh có sinh bút toán không?"

    Không. Điều chuyển trong cùng đơn vị hạch toán không phát sinh bút toán. Chỉ điều chuyển giữa hai đơn vị hạch toán khác nhau mới sinh công nợ nội bộ.

??? question "Nạp tệp xác nhận có thay đổi số tiền bút toán không?"

    Không. Nạp tệp xác nhận chỉ cập nhật trạng thái đồng bộ (Chờ đồng bộ → Đã đồng bộ / Lỗi đồng bộ), không thay đổi nội dung và số tiền bút toán.

??? question "Chênh lệch kiểm kê xử lý thế nào?"

    Chênh lệch được treo vào tài khoản chờ xử lý khi chốt phiên kiểm kho. Sau đó kế toán mở danh sách phiếu chưa kết chuyển, gán lý do xử lý cho từng dòng (từ danh mục), rồi bấm Kết chuyển chênh lệch để ghi sang tài khoản cuối cùng.

## Báo cáo quản trị

??? question "Tại sao số liệu báo cáo khác số trên hệ thống bán hàng?"

    Báo cáo đọc từ số liệu đã tổng hợp, không tính lại trực tiếp. Có thể số liệu chưa được tổng hợp lại. Bấm nút Tổng hợp lại (nếu có) hoặc chờ tiến trình tổng hợp chạy định kỳ.

??? question "Báo cáo nhập-xuất-tồn hiện nhãn Tạm tính nghĩa là gì?"

    Nghĩa là kỳ tháng đó chưa được chốt trị giá tồn kho, số liệu còn có thể thay đổi khi có phát sinh thêm hoặc khi chốt kỳ.

??? question "Vì sao tôi không xem được dữ liệu của tỉnh khác?"

    Người dùng chỉ xem được dữ liệu trong phạm vi tổ chức được phân quyền. Liên hệ quản trị để mở rộng phạm vi nếu cần.

??? question "Báo cáo CTKM hiển thị Ước tính ở cột tiền giảm là sao?"

    Khi một hoá đơn áp dụng nhiều chương trình khuyến mại cùng lúc, tiền giảm được phân bổ theo tỉ lệ nên là số ước tính. Chương trình mà mọi hoá đơn chỉ áp 1 chương trình thì không có nhãn này.

??? question "Muốn chốt lại trị giá tồn kho tháng trước được không?"

    Được. Hệ thống cho phép chốt muộn tháng trước và chốt lại khi cần điều chỉnh (FR-3.4).

??? question "Thẻ kho yêu cầu chọn những gì?"

    Phải chọn đủ 3 điều kiện: kho, sản phẩm và khoảng thời gian. Chưa chọn đủ thì hệ thống không tải dữ liệu và khoá nút Xuất excel.

??? question "Bán chạy và chậm luân chuyển phân loại như thế nào?"

    Người dùng tự đặt ngưỡng: bán chạy là % dẫn đầu sản lượng bán thuần (mặc định 20%), chậm luân chuyển là từ N ngày tồn kho trở lên (mặc định 90 ngày). Hàng chết là hàng tồn nhưng không bán trong kỳ.

??? question "Tại sao sản lượng bán thuần có số âm?"

    Đây là số đúng. Khi hàng bán kỳ trước bị trả lại trong kỳ này, sản lượng bán thuần có thể âm vì tính theo kỳ phát sinh.

## Báo cáo hiệu quả chương trình khuyến mại

??? question "Tại sao tổng số hoá đơn của các chương trình lớn hơn số hoá đơn thực tế?"

    Một hoá đơn có thể áp dụng đồng thời nhiều chương trình khuyến mại và được tính cho mọi chương trình liên quan. Khối thẻ tổng hợp đã khử trùng đơn, nhưng tổng cột số hoá đơn theo từng dòng chương trình có thể lớn hơn.

??? question "Cột 'Tiền giảm giá' có nhãn 'Ước tính' là sao?"

    Khi hoá đơn áp nhiều chương trình, tiền giảm giá được phân bổ theo tỷ lệ cho từng chương trình thay vì đếm trực tiếp, nên gắn nhãn 'Ước tính' để phân biệt.

??? question "Doanh số tăng thêm so với kỳ nào?"

    So với kỳ trước liền kề có cùng số ngày với kỳ báo cáo, nằm ngay trước ngày bắt đầu chương trình. Chương trình chưa đến ngày bắt đầu thì cột này hiển thị 'Chưa có dữ liệu'.

??? question "Tại sao tôi không thấy số liệu của tỉnh khác?"

    Số liệu được giới hạn theo cấp tổ chức của tài khoản đăng nhập. Người dùng chỉ xem được nhánh tổ chức mình được phân công.

??? question "Xuất Excel có lấy hết dữ liệu không hay chỉ trang đang xem?"

    Tệp xuất chứa toàn bộ kết quả thoả tiêu chí lọc, không giới hạn theo trang đang xem trên giao diện.

??? question "Tệp Excel xuất nền, tải ở đâu?"

    Từ phiên bản 1.4, xuất Excel chạy nền; tệp nằm ở mục tệp đã xuất trong hệ thống để tải lại bất cứ lúc nào.

??? question "Màn hình chi tiết chương trình lấy số liệu theo kỳ nào?"

    Từ phiên bản 1.4, màn hình chi tiết lấy số liệu theo đúng khoảng ngày đang lọc ở danh sách, không phải toàn bộ thời gian hiệu lực chương trình.

## Quản lý phân quyền, chức năng, vai trò

??? question "Phân quyền trong hệ thống POS được tổ chức theo mô hình gì?"

    Mô hình ba lớp: Quyền (đơn vị nhỏ nhất, một điểm truy cập) → Chức năng (gom nhiều quyền thành đơn vị nghiệp vụ) → Vai trò (gom nhiều chức năng, gắn cấp tổ chức). Vai trò được gán cho nhân viên tại đơn vị/chi nhánh cụ thể.

??? question "Mã vai trò/chức năng/quyền có sửa được sau khi tạo không?"

    Không. Mã là duy nhất và bị khoá không cho sửa sau khi đã tạo (CT-2).

??? question "Xoá vai trò có ảnh hưởng gì đến nhân viên đang được gán?"

    Có. Khi xoá vai trò, toàn bộ phân công nhân viên bên dưới cũng bị xoá và không thể hoàn tác. Hệ thống hiển thị ngăn xác nhận liệt kê nhân viên đang gán trước khi xoá.

??? question "Một nhân viên có thể giữ cùng một vai trò tại nhiều đơn vị không?"

    Có thể, miễn mỗi phân công ở đơn vị/chi nhánh khác nhau. Hệ thống chỉ chặn khi nhân viên bị khai báo trùng trong cùng một đơn vị cho cùng một vai trò (CT-7).

??? question "Có thể xuất danh sách phân quyền ra Excel không?"

    Có. Trên màn hình Quản lý vai trò có nút 'Xuất excel' để xuất ma trận vai trò – quyền theo phạm vi đơn vị đang làm việc.

??? question "Nếu truy cập trực tiếp đường dẫn màn hình mà không có quyền thì sao?"

    Hệ thống chặn không cho mở màn hình (FR-4.4, bổ sung từ v1.4).

??? question "Dòng phân công nhân viên đã lưu có xoá được trên màn gán nhân viên không?"

    Không. Chỉ dòng vừa thêm mới (chưa lưu) mới có nút gỡ. Dòng đã lưu không hiển thị nút xoá trên màn hình này.

## Mô hình tổ chức

??? question "Làm sao tạo đơn vị con nhanh mà không phải chọn đơn vị cha?"

    Trỏ chuột vào nút trên cây tổ chức, bấm nút thêm nhanh hiện ra — đơn vị cha và loại đơn vị được điền sẵn theo nút đang chọn.

??? question "Mã đơn vị có sửa được sau khi tạo không?"

    Không. Trường Mã đơn vị bị khóa ở chế độ cập nhật; muốn đổi mã phải xóa và tạo lại.

??? question "Tại sao không xóa được đơn vị?"

    Đơn vị có thể là Điểm bán (không xóa được từ cây) hoặc đang còn đơn vị cấp dưới. Cần xử lý hết cấp dưới trước.

??? question "Mã điểm bán có bắt buộc bắt đầu bằng mã đơn vị cấp trên không?"

    Từ phiên bản 1.3 trở đi, mã điểm bán được nhập linh hoạt, không bắt buộc bắt đầu bằng mã đơn vị cấp trên.

??? question "Mỗi nhân viên có thể gán nhiều vai trò trong cùng đơn vị không?"

    Không. Mỗi nhân viên chỉ được gán một vai trò trong cùng một đơn vị tổ chức. Dòng vi phạm bị bỏ qua kèm lý do.

??? question "Ai được tạo điểm bán loại Pos mini?"

    Chỉ tạo Pos mini từ Bưu điện xã. Tổng công ty và Bưu điện tỉnh chỉ tạo được Hub.

??? question "Nút 'Gán nhân viên' không hiện là tại sao?"

    Nút không hiện với kho hub. Chỉ hiện với các loại đơn vị khác.

??? question "Chuyện gì xảy ra khi đơn vị ngừng hoạt động?"

    Phiên đăng nhập của người dùng được phân công tại đơn vị đó bị thu hồi ngay lập tức.

## Lịch sử thao tác người dùng

??? question "Phân hệ này ghi lại những thao tác nào?"

    Ghi lại thao tác thay đổi dữ liệu cấu hình và nghiệp vụ trọng yếu thuộc 21 nhóm nghiệp vụ (bảng giá, đơn vị tổ chức, khuyến mãi, ca làm việc, phân quyền…). Thao tác chỉ đọc (mở màn hình, xem báo cáo, xuất tệp) và đăng nhập/đăng xuất không được ghi.

??? question "Tại sao tôi không thấy bản ghi lịch sử nào?"

    Có thể do: (1) bộ lọc quá chặt — thử bỏ bớt; (2) đơn vị của bạn chưa được xác định trong cây tổ chức — hệ thống trả rỗng để bảo mật; (3) chưa có thao tác nào thuộc nhóm nghiệp vụ được theo dõi trong phạm vi đơn vị bạn.

??? question "Tôi có thể sửa hoặc xóa bản ghi lịch sử không?"

    Không. Bản ghi lịch sử chỉ ghi thêm, không có chức năng sửa hoặc xóa (CT-1). Điều này đảm bảo tính toàn vẹn khi đối chiếu.

??? question "Tại sao tên người thao tác hiển thị dấu gạch?"

    Tên được tra cứu tại thời điểm hiển thị từ danh mục nhân sự. Nếu người đó đã bị xóa khỏi danh mục thì tên hiển thị dấu thay chỗ, nhưng mã người thao tác vẫn được giữ.

??? question "Bản ghi có thể xuất hiện chậm hơn thời điểm thao tác không?"

    Có. Bản ghi được chuyển bất đồng bộ nên có thể xuất hiện trên màn hình tra cứu chậm hơn thời điểm thao tác một khoảng ngắn (AS-3).

??? question "Người cấp tỉnh có thấy bản ghi của tỉnh khác không?"

    Không. Người xem chỉ thấy bản ghi của đơn vị nằm trong cây đơn vị của mình. Chỉ người dùng cấp tổng công ty mới thấy toàn chuỗi.

??? question "Lọc theo vai trò có ảnh hưởng gì đặc biệt không?"

    Từ phiên bản 1.1, hệ thống không tự thêm vai trò người xem làm điều kiện lọc. Bạn thấy toàn bộ bản ghi trong phạm vi đơn vị, bất kể vai trò nào thực hiện; lọc vai trò chỉ áp dụng khi bạn chủ động chọn.

## Công nợ khách hàng

??? question "Ai được phép thu hồi nợ khách hàng?"

    Chỉ nhân viên thu ngân tại điểm bán mới được lập phiếu thanh toán thu hồi nợ. Cán bộ quản lý công nợ cấp tỉnh, xã, tổng công ty chỉ có quyền xem số liệu.

??? question "Muốn thu hồi nợ nhưng hệ thống báo 'Yêu cầu mở ca làm việc mới', phải làm sao?"

    Điểm bán phải đang có ca làm việc mở thì mới lập được phiếu thanh toán nợ. Cần mở ca làm việc tại điểm bán trước khi thao tác.

??? question "Nếu không chọn phiếu nào khi thu tiền thì hệ thống xử lý thế nào?"

    Hệ thống tự trừ nợ lần lượt từ khoản phát sinh xa nhất (cũ nhất) cho đến khi hết số tiền.

??? question "Khách vãng lai có hiển thị trong danh sách công nợ không?"

    Có, giao dịch khách vãng lai vẫn được cộng vào số liệu tổng hợp nhưng hiển thị 'Khách vãng lai' và không mở được màn hình chi tiết công nợ.

??? question "Tổng tiền đơn hàng tính như thế nào khi khách đã hoàn trả một phần hàng?"

    Tổng tiền đơn là giá trị sau khi trừ hàng khách đã hoàn (phiếu hoàn đã hoàn tất). Hệ thống trả kèm tổng đơn gốc và giá trị hàng hoàn để đối chiếu.

??? question "Cấp Tổng công ty có bị giới hạn theo điểm bán khi xem công nợ không?"

    Không. Người dùng cấp Tổng công ty xem được công nợ của khách trên toàn chuỗi, không giới hạn theo điểm bán.

??? question "Có xuất được danh sách công nợ ra Excel không?"

    Có, trên thẻ Công nợ của một khách hàng có nút Xuất Excel để xuất danh sách đơn theo đúng bộ lọc đang xem. Tác vụ xuất tệp chạy nền.

??? question "Thanh toán bằng chuyển khoản cần thao tác gì thêm?"

    Khi chọn phương thức Chuyển khoản, hệ thống hiển thị thêm ô chọn tài khoản ngân hàng của điểm bán, bắt buộc phải chọn trước khi lưu.

## Tách / gộp đơn vị tổ chức

??? question "Tách / gộp áp dụng cho những cấp đơn vị nào?"

    Chỉ Bưu điện tỉnh và Bưu điện xã. Tổng công ty và Điểm bán không tách gộp; điểm bán chỉ chuyển theo đơn vị cha.

??? question "Quyết định tách / gộp có hiệu lực ngay khi duyệt không?"

    Không. Sau khi duyệt, quyết định ở trạng thái 'Đã duyệt — chờ hiệu lực'. Hệ thống tự áp dụng lúc 00:05 ngày hiệu lực. Người có quyền duyệt cũng có thể bấm 'Áp dụng ngay' khi đã tới ngày hiệu lực.

??? question "Người lập có duyệt được quyết định do mình lập không?"

    Không. Hệ thống bắt buộc người duyệt phải khác người lập (CT-6).

??? question "Khi áp dụng, chứng từ dở dang có chặn việc áp dụng không?"

    Không. Ngày hiệu lực cố định, chứng từ dở dang không chặn áp dụng (CT-8). Chứng từ được xử lý tự động theo nhóm: tự huỷ, giao đơn vị mới, chạy nốt dưới đơn vị cũ, hoặc xử lý khi chuyển vùng.

??? question "Điểm bán có bán được trong lúc chuyển vùng xử lý không?"

    Không. Cửa hàng bị khoá ghi từ lúc áp dụng tới khi chuyển xong. Mọi thao tác ghi bị từ chối với thông báo 'Điểm bán đang chuyển dữ liệu do tách / gộp đơn vị'.

??? question "Đơn vị nguồn sau áp dụng có biến mất ngay không?"

    Không. Đơn vị nguồn không giữ mã chuyển sang trạng thái 'đang đóng' để nhân viên hoàn tất chứng từ cũ (đối soát, nộp tiền, trả nợ NCC...). Hệ thống tự đóng hẳn khi hết chứng từ mở và đã kết chuyển xong.

??? question "Có huỷ được quyết định đã áp dụng không?"

    Không. Chỉ huỷ được quyết định ở trạng thái Nháp, Chờ duyệt, Đã duyệt, Từ chối hoặc Áp dụng lỗi. Quyết định đã huỷ cũng không khôi phục được.

??? question "Nếu áp dụng bị lỗi thì sao?"

    Lỗi trong giao dịch đổi cây → cây không thay đổi, QĐ chuyển 'Áp dụng lỗi', chạy lại thủ công bằng nút 'Áp dụng'. Lỗi ở bước hậu kiểm → QĐ vẫn 'Đã áp dụng', hệ thống tự chạy lại mỗi giờ hoặc người dùng bấm 'Chạy lại'.

## Báo cáo kinh doanh ngày và Chỉ tiêu doanh thu

??? question "Báo cáo kinh doanh ngày được chốt lúc nào?"

    Hệ thống tự chốt lúc 02:00 hằng ngày theo giờ Việt Nam. Bản chốt phản ánh số liệu tới hết ngày hôm trước.

??? question "Nếu số liệu sai, có tính lại được không?"

    Có. Chỉ Tổng công ty được bấm nút Tính lại cho một ngày đã qua. Việc chạy nền, màn hình tự cập nhật khi xong.

??? question "Tại sao báo cáo tuần không hiện?"

    Báo cáo tuần chỉ có khi ngày báo cáo là Chủ nhật. Ngày khác sẽ hiện thông báo và nút chuyển sang Chủ nhật gần nhất.

??? question "Băng đỏ 'Bản chốt chưa đạt kiểm tra' nghĩa là gì?"

    Có mục kiểm mức Dừng chưa đạt (DW đủ dữ liệu, Đối chiếu nguồn hoặc Target ngành). Số liệu chưa được gửi. Xem chi tiết ở thẻ Kiểm tra số liệu.

??? question "Tôi ở cấp tỉnh, tại sao không thấy số toàn chuỗi?"

    Phạm vi dữ liệu theo đơn vị: Bưu điện tỉnh chỉ xem cửa hàng thuộc tỉnh mình. Muốn xem toàn chuỗi cần quyền cấp Tổng công ty.

??? question "KH chưa phân bổ là gì?"

    Là phần kế hoạch giao cho toàn chuỗi hoặc tỉnh chưa được chia xuống cửa hàng. Hiển thị thành dòng riêng trong báo cáo. Nếu âm (đỏ) nghĩa là tổng KH cửa hàng đã vượt KH giao.

??? question "Cấu hình ngành báo cáo thay đổi có ảnh hưởng ngay không?"

    Không. Thay đổi cấu hình ngành chỉ áp dụng từ lần chốt sau. Muốn áp cho ngày đã chốt phải bấm Tính lại ngày đó.

??? question "Xếp hạng cửa hàng tính như thế nào?"

    Dựa trên 5 chỉ số trọng số cố định: % HT Target (40%), %TT vs M-1 (25%), DT/đơn (15%), hao hụt (10%), ngày tồn (10%). Điểm = 100 × tổng trọng số × (N − hạng + 1) / N. Nhóm A: hạng ≤ 30%N, B: ≤ 70%N, còn lại C.

## Đồng bộ chứng từ bán hàng sang CAS

??? question "Chứng từ đồng bộ sang CAS tự động hay phải gửi tay?"

    Hệ thống tự quét mỗi 5 phút và gửi chứng từ đủ điều kiện (đơn đã chốt có thời điểm thanh toán, phiếu trả đã hoàn tất). Người dùng chỉ cần thao tác tay khi có lỗi hoặc CAS báo sai lệch.

??? question "Chứng từ Gửi hỏng nghĩa là gì và cần làm gì?"

    Gửi hỏng là chứng từ đã thử gửi 10 lần đều lỗi. Vào thẻ Lỗi / hỏng, bấm 'Gửi lại thông điệp hỏng' (nhập lý do) để đưa toàn bộ chứng từ Gửi hỏng vào hàng chờ lại, đếm số lần thử từ đầu.

??? question "Chứng từ Lỗi dữ liệu xử lý thế nào?"

    Lỗi dữ liệu do thuế suất/dòng tiền bất thường. Cần sửa dữ liệu gốc (ở phân hệ Bán hàng hoặc Trả hàng); khi hết lỗi hệ thống tự đưa vào hàng chờ gửi lại mà không cần thao tác tay.

??? question "CAS gửi file sai lệch về, quy trình xử lý là gì?"

    Bấm 'Nhập file sai lệch CAS', chọn file .xlsx đúng mẫu → hệ thống đề xuất xử lý từng mã (Gửi lại, Gửi huỷ, POS không có, Cần kiểm tra) → xác nhận (nhập lý do) → tải file kết quả trả CAS.

??? question "Tại sao trạng thái trên màn hình chưa cập nhật ngay sau khi thao tác?"

    Trạng thái đi qua kho dữ liệu báo cáo nên cập nhật trễ vài giây đến vài phút sau thao tác. Bấm Làm mới để nạp lại.

??? question "Muốn gửi lại chứng từ của cả tháng trước thì làm sao?"

    Dùng chức năng 'Gửi lại theo mã / khoảng ngày', chọn thẻ Theo khoảng ngày, chọn khoảng ngày (tối đa 31 ngày). Lưu ý CAS phải chạy lại tổng hợp tháng sau khi nhận.

??? question "Bảng kê cuối ngày được tạo khi nào?"

    Lượt đêm 01:30 hằng ngày tự dựng lại bảng kê các ngày đã qua. Ngoài ra có thể gửi lại bảng kê tay ở thẻ Bảng kê.
