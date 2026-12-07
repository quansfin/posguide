---
title: "Liên kết và quản lý tài khoản thanh toán"
description: "Cấu hình đơn hàng và thanh toán – Liên kết và quản lý tài khoản thanh toán"
---

# Liên kết và quản lý tài khoản thanh toán

<span class="doc-code">Hướng dẫn 07.3.3 · Cấu hình đơn hàng và thanh toán</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần khai báo tài khoản ngân hàng để đơn vị nhận tiền bán hàng, kiểm tra tài khoản nào đang kết nối được, hoặc lấy mã QR thanh toán của một tài khoản để in dán tại quầy. |
| **Trước khi bắt đầu** | Bạn phải là quản trị viên cấp Tổng công ty hoặc cán bộ quản lý cấp tỉnh. Chuẩn bị sẵn số tài khoản, tên chủ tài khoản viết hoa không dấu, số giấy tờ tuỳ thân, số điện thoại và địa chỉ thư điện tử của chủ tài khoản. Chủ tài khoản phải cầm sẵn điện thoại để nhận mã xác thực do ngân hàng gửi. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1ZZmNYav50TO4d0MpwAq1vnFyqzKC8fWv/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1ZZmNYav50TO4d0MpwAq1vnFyqzKC8fWv/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Cấu hình** rồi chọn nhóm **Quản lý tài khoản thanh toán** trong danh sách bên trái.

2. Màn hình **Liên kết tài khoản thanh toán tích hợp** mở ra. Hệ thống chỉ dùng hình thức liên kết tích hợp: tiền về thì hệ thống tự nhận thông báo, nhân viên không phải tự xác nhận.

3. Xem danh sách tài khoản đã liên kết. Mỗi tài khoản là một thẻ, gồm tên ngân hàng, số tài khoản, tên chủ tài khoản, đơn vị áp dụng và nhãn **Trạng thái kết nối**. Nhãn nhận các giá trị **Đang kết nối**, **Chưa xác thực** hoặc **Đã hủy kết nối**.

    Chưa có tài khoản nào thì hệ thống hiển thị lời mời liên kết kèm nút **Liên kết tài khoản mới**.

4. Bấm **Liên kết tài khoản mới** ở góc trên bên phải.

    ![Nút Liên kết tài khoản mới được khoanh trên danh sách tài khoản](img/hd_41_danh_sach_tai_khoan_tich_hop.png){ loading=lazy }

5. Màn hình **Chọn ngân hàng** mở ra. Bấm **Kết nối** ở ngân hàng cần liên kết.

    ![Nút Kết nối của một ngân hàng trên màn hình Chọn ngân hàng được khoanh](img/hd_43_chon_ngan_hang.png){ loading=lazy }

    Màn hình **Thêm thông tin chi tiết** mở ra với các trường sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Đơn vị áp dụng** | Có | Chọn trên cây đơn vị tổ chức. Bỏ trống thì hệ thống báo *"Đơn vị áp dụng không được để trống"*. |
    | **Họ và tên** | Có | Tên chủ tài khoản, **viết hoa không dấu**. Hệ thống tự bỏ dấu khi bạn gõ. Sai định dạng thì báo *"Họ tên phải viết hoa và không dấu"*. |
    | **Loại giấy tờ tùy thân** | Không | Chọn **CCCD/CMND**, **hộ chiếu**, **giấy phép lái xe** hoặc **đăng ký kinh doanh**. Mặc định là **CCCD/CMND**. Đổi loại sẽ xoá số giấy tờ đã nhập. |
    | **Số CCCD/CMND** | Không | Nhãn ô nhập đổi theo loại giấy tờ đã chọn. Với CCCD/CMND và giấy phép lái xe chỉ nhận chữ số. |
    | **Số tài khoản ngân hàng** | Có | Chỉ nhận chữ số. Bỏ trống thì báo *"Số tài khoản thanh toán không được để trống"*. |
    | **Số điện thoại** | Không | Từ 8 đến 15 chữ số. Sai thì báo *"Số điện thoại không hợp lệ"*. |
    | **Email** | Không | Đúng định dạng địa chỉ thư điện tử. Sai thì báo *"Email không hợp lệ"*. |
    | Ô tích đồng ý điều khoản | Có | Phải tích. Chưa tích thì báo *"Bạn phải đồng ý với điều khoản"*. |

    *Bảng: Các trường của màn hình Thêm thông tin chi tiết*{ .tbl-cap }

6. Chọn giá trị ở ô **Đơn vị áp dụng**, nhập nội dung vào ô **Họ và tên** và ô **Số tài khoản ngân hàng**.

    ![Ô Đơn vị áp dụng, ô Họ và tên và ô Số tài khoản ngân hàng được khoanh](img/hd_44_khai_bao_tai_khoan.png){ loading=lazy }

7. Điền nốt số giấy tờ tuỳ thân, số điện thoại và địa chỉ thư điện tử, tích ô đồng ý điều khoản, rồi bấm **Liên kết tài khoản**.

8. Ngân hàng gửi mã xác thực tới chủ tài khoản. Nhập mã vào màn hình **Nhập mã xác nhận kết nối VietQR** rồi bấm **Xác thực**.

9. Cần mã QR của một tài khoản để in dán tại quầy thì bấm **In mã QR** trên thẻ tài khoản đó. Cần xem thông tin đầy đủ thì bấm **Chi tiết**.

    ![Nút In mã QR và nút Chi tiết trên thẻ tài khoản được khoanh](img/hd_42_the_tai_khoan.png){ loading=lazy }

## Kết quả

Hệ thống báo *"Thêm tài khoản thanh toán thành công"*, ghi nhận tài khoản mới và làm mới danh sách. Thẻ tài khoản hiện nhãn **Đang kết nối** và tài khoản sẵn sàng nhận tiền bán hàng. Thao tác **In mã QR** tải về máy một tệp ảnh mã QR, tên tệp gồm ngân hàng, chủ tài khoản và số tài khoản.

!!! warning "Lưu ý"

    Ô **Họ và tên** chỉ nhận **chữ hoa không dấu**. Hệ thống tự bỏ dấu khi bạn gõ nhưng **không** tự viết hoa — gõ chữ thường là vẫn báo lỗi. Gõ đúng như tên in trên giấy tờ ngân hàng, sai một chữ là ngân hàng từ chối liên kết.


!!! warning "Lưu ý"

    Tài khoản chỉ dùng được sau khi **xác thực bằng mã ngân hàng gửi**. Bỏ dở ở bước nhập mã thì tài khoản nằm ở trạng thái **Chưa xác thực** và chưa nhận được tiền — đây là chỗ hay bị bỏ quên nhất.


!!! warning "Lưu ý"

    Đổi ô **Loại giấy tờ tùy thân** sẽ **xoá** số giấy tờ đã nhập. Chọn đúng loại giấy tờ trước rồi mới nhập số.


!!! warning "Lưu ý"

    Ngân hàng hoặc hệ thống thanh toán không phản hồi thì hệ thống báo *"Có lỗi xảy ra, xin vui lòng thử lại sau ít phút"* và giữ nguyên danh sách tài khoản hiện có. Đợi ít phút rồi thử lại, không khai báo lại từ đầu ngay.




---

<p class="kw">Từ khóa tìm kiếm: tài khoản thanh toán, liên kết ngân hàng, VietQR, mã QR thanh toán, thanh toán tích hợp</p>
