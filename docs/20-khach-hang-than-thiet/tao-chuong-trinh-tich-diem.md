---
title: "Tạo chương trình tích điểm"
description: "Khách hàng thân thiết – Tạo chương trình tích điểm"
---

# Tạo chương trình tích điểm

<span class="doc-code">Hướng dẫn 20.1 · Khách hàng thân thiết</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi điểm bán muốn khách hàng tích được điểm sau mỗi lần mua, và bạn phải khai quy tắc quy đổi tiền chi tiêu ra điểm. |
| **Trước khi bắt đầu** | Điểm bán của bạn chưa có chương trình tích điểm — ô **Chương trình tích điểm** đang hiện liên kết **Thêm chương trình tích điểm**. Nếu định giới hạn cho một số nhóm khách, các nhóm đó phải đã được khai sẵn. Nếu định tích điểm theo ngành hàng, danh mục sản phẩm phải đã có trên hệ thống. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

## Các bước thực hiện


1. Vào **Loyalty** › **Chiến dịch Loyalty**, rồi bấm **Thêm chương trình tích điểm** ở giữa ô bên trái.

    ![Liên kết Thêm chương trình tích điểm ở ô bên trái được khoanh](img/hd_03_nut_them_tich_diem.png){ loading=lazy }

    Màn hình **Tạo chương trình tích điểm** mở ra với các trường sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Sử dụng chương trình tích điểm** | Không | Công tắc bật/tắt hiệu lực chương trình, bật sẵn khi tạo mới. Tắt thì chương trình vẫn lưu nhưng không tính điểm cho khách |
    | **Đơn hàng** / **Sản phẩm** | Có | Hai thẻ chọn loại tích điểm, chọn sẵn **Đơn hàng**. Bấm vào thẻ để chọn. Khi tạo mới, hai thẻ chỉ hiện lúc công tắc đang bật |
    | **Số tiền chi tiêu** | Có | Số tiền khách phải chi để được 1 điểm. Bỏ trống hoặc nhập số âm báo "Vui lòng nhập số tiền chi tiêu". Trường đổi tên thành **Giá bán sau thuế (VAT)** khi chọn loại **Sản phẩm** |
    | **Điểm thành viên** | Không | Cố định bằng 1, không sửa được |
    | **Thời gian bắt đầu** | Có | Khoảng ngày. Ngày bắt đầu bắt buộc, mặc định là ngày hôm nay; để trống ô **Ngày kết thúc** nghĩa là chạy không giới hạn. Bỏ trống báo "Vui lòng chọn thời gian áp dụng" |
    | **Không tích điểm cho sản phẩm giảm giá** | Không | Ô tích, không chọn sẵn |
    | **Không tích điểm cho hóa đơn giảm giá** | Không | Ô tích, không chọn sẵn |
    | **Không tích điểm cho hóa đơn thanh toán bằng điểm thưởng** | Không | Ô tích, không chọn sẵn |
    | **Giá trị đơn hàng tối thiểu** | Không | Ô tích. Tích rồi mới nhập được ô số tiền bên cạnh |
    | Ô số tiền cạnh **Giá trị đơn hàng tối thiểu** | Không | Đơn dưới mức này không được tích điểm. Bị khoá cho tới khi tích ô bên trái |
    | **Tích điểm sản phẩm theo ngành hàng** | Không | Ô tích, chỉ hiện khi loại tích điểm là **Sản phẩm** |
    | **Chọn loại danh mục** | Có khi tích ngành hàng | Chọn **Danh mục sản phẩm** hoặc **Danh mục combo**, chọn sẵn **Danh mục sản phẩm**. Đổi loại thì danh mục đang chọn bị xoá |
    | **Tìm kiếm theo danh mục** | Có khi tích ngành hàng | Chọn nhiều danh mục, có ô tìm kiếm; chỉ chọn được danh mục cấp cuối. Bỏ trống báo "Vui lòng chọn danh mục hoặc combo" |
    | **Toàn bộ khách hàng** / **Nhóm khách hàng** | Có | Hai nút tròn chọn đối tượng áp dụng. Bỏ trống báo "Vui lòng chọn đối tượng áp dụng" |
    | **Tìm kiếm và chọn nhóm khách hàng...** | Có khi chọn nhóm | Chỉ hiện khi chọn **Nhóm khách hàng**. Gõ để tìm rồi chọn từng nhóm; nhóm đã chọn hiện xuống bảng bên dưới. Bỏ trống báo "Vui lòng chọn ít nhất một nhóm khách hàng" |
    | **Toàn hệ thống** / **Chọn phạm vi cụ thể** | Có | Nằm ở thẻ **Phạm vi áp dụng**, chọn sẵn **Toàn hệ thống**. Xem công việc [Chọn phạm vi áp dụng của chương trình](../20-khach-hang-than-thiet/chon-pham-vi-ap-dung.md) |

    *Bảng: Các trường của màn hình Tạo chương trình tích điểm*{ .tbl-cap }

    ![Màn hình Tạo chương trình tích điểm](img/hd_04_man_hinh_tao_tich_diem.png){ loading=lazy }

2. Kiểm công tắc **Sử dụng chương trình tích điểm**. Để bật nếu muốn chương trình có hiệu lực ngay sau khi lưu.

    ![Công tắc Sử dụng chương trình tích điểm được khoanh](img/hd_05_cong_tac_su_dung.png){ loading=lazy }

3. Chọn loại tích điểm bằng cách bấm vào thẻ **Đơn hàng** hoặc thẻ **Sản phẩm**.

    ![Hai thẻ Đơn hàng và Sản phẩm được khoanh](img/hd_06_chon_loai_tich_diem.png){ loading=lazy }

4. Nhập **Số tiền chi tiêu** trong khối **Tỷ lệ tích điểm**. Dòng chữ xám ngay dưới ô nhập diễn giải lại quy tắc bạn vừa đặt.

    ![Ô Số tiền chi tiêu trong khối Tỷ lệ tích điểm được khoanh](img/hd_07_ty_le_tich_diem.png){ loading=lazy }

5. Chọn **Thời gian bắt đầu** trong khối **Thời gian áp dụng**. Bỏ trống ô ngày kết thúc nếu chương trình chạy không giới hạn.

    ![Ô chọn khoảng ngày trong khối Thời gian áp dụng được khoanh](img/hd_08_thoi_gian_ap_dung.png){ loading=lazy }

6. Tích các ô trong khối **Điều kiện** nếu cần loại trừ trường hợp không muốn tính điểm, hoặc đặt mức đơn hàng tối thiểu.

    ![Ô tích Không tích điểm cho sản phẩm giảm giá và ô tích Giá trị đơn hàng tối thiểu được khoanh](img/hd_09_dieu_kien.png){ loading=lazy }

7. Với loại tích điểm **Sản phẩm**, tích **Tích điểm sản phẩm theo ngành hàng** rồi chọn loại danh mục và các danh mục áp dụng.

    ![Ô tích Tích điểm sản phẩm theo ngành hàng cùng hai ô chọn danh mục được khoanh](img/hd_10_tich_diem_nganh_hang.png){ loading=lazy }

8. Trong khối **Đối tượng áp dụng**, chọn **Toàn bộ khách hàng** hoặc **Nhóm khách hàng**.

    ![Hai nút tròn Toàn bộ khách hàng và Nhóm khách hàng được khoanh](img/hd_11_doi_tuong_ap_dung.png){ loading=lazy }

9. Chọn **Nhóm khách hàng** thì gõ vào ô **Tìm kiếm và chọn nhóm khách hàng...** rồi chọn từng nhóm. Nhóm đã chọn hiện xuống bảng bên dưới kèm số thành viên.

    ![Ô Tìm kiếm và chọn nhóm khách hàng được khoanh](img/hd_12_chon_nhom_khach_hang.png){ loading=lazy }

10. Bấm **Xác nhận** ở góc trên bên phải màn hình.

    ![Nút Xác nhận ở góc trên bên phải màn hình được khoanh](img/hd_13_nut_xac_nhan.png){ loading=lazy }

## Kết quả

Hệ thống báo **Tạo chương trình tích điểm thành công** và đóng màn hình cấu hình. Ô **Chương trình tích điểm** trên màn hình chính đổi từ liên kết thêm mới sang nội dung chương trình, kèm nhãn **Đang hoạt động** hoặc **Ngừng hoạt động** tuỳ công tắc bạn vừa đặt.

![Màn hình Quản lý chiến dịch Loyalty sau khi tạo chương trình](img/hd_01_man_hinh_chinh.png){ loading=lazy }

!!! warning "Lưu ý"

    Không kích hoạt được chương trình có **ngày bắt đầu ở tương lai**. Bật công tắc mà đặt ngày bắt đầu từ mai trở đi sẽ bị chặn với thông báo "Ngày bắt đầu ở trong tương lai, không thể kích hoạt chương trình". Muốn khai trước cho kỳ sau thì tắt công tắc, lưu lại, tới ngày mới vào bật.


!!! warning "Lưu ý"

    Đã đặt **ngày kết thúc** thì ngày đó phải lớn hơn hôm nay mới bật được chương trình, nếu không hệ thống báo "Ngày kết thúc phải lớn hơn thời gian hiện tại, không thể kích hoạt chương trình".


!!! warning "Lưu ý"

    Khi **tạo mới**, hai thẻ **Đơn hàng** và **Sản phẩm** chỉ hiện lúc công tắc **Sử dụng chương trình tích điểm** đang bật. Tắt công tắc rồi thì không thấy chỗ chọn loại tích điểm — đó là hoạt động bình thường, bật lại là hiện.


!!! warning "Lưu ý"

    Đổi **loại danh mục** giữa **Danh mục sản phẩm** và **Danh mục combo** sẽ **xoá sạch** các danh mục đang chọn. Chọn đúng loại trước rồi mới chọn danh mục, khỏi phải chọn lại từ đầu.


!!! warning "Lưu ý"

    Tích **Tích điểm sản phẩm theo ngành hàng** mà để trống danh mục thì bị chặn ở hai chỗ: ô nhập báo "Vui lòng chọn danh mục hoặc combo", và lúc bấm **Xác nhận** hệ thống báo "Bạn chưa chọn ngành hàng nào".


!!! tip "Mẹo"

    Chọn cùng một nhóm khách hàng hai lần thì hệ thống báo **Nhóm đã tồn tại trong danh sách** và không thêm trùng. Muốn bỏ một nhóm đã chọn thì bấm **Xóa** ở cột **Thao tác** của bảng bên dưới.


!!! tip "Mẹo"

    Chương trình tích điểm là đầu vào cho phân hệ Bán hàng. Sửa tỷ lệ ở đây là các đơn bán sau đó tính điểm theo tỷ lệ mới ngay, không cần thao tác gì thêm.



---

<p class="kw">Từ khóa tìm kiếm: tích điểm, chương trình tích điểm, tỷ lệ tích điểm, điểm thành viên, khách hàng thân thiết</p>
