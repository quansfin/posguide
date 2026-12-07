---
title: "Bật xuất hoá đơn điện tử và nhập thông tin xuất hoá đơn"
description: "Khách hàng và ưu đãi trên đơn – Bật xuất hoá đơn điện tử và nhập thông tin xuất hoá đơn"
---

# Bật xuất hoá đơn điện tử và nhập thông tin xuất hoá đơn

<span class="doc-code">Hướng dẫn 18.2.4 · Khách hàng và ưu đãi trên đơn</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khách yêu cầu hoá đơn điện tử cho đơn mua, thường là khách doanh nghiệp cần chứng từ để hạch toán. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1KBrbY0BA_6dEfFqai6xYNfuiwqEuP7vh/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1KBrbY0BA_6dEfFqai6xYNfuiwqEuP7vh/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Trước khi bắt đầu

Điểm bán đã được bật chức năng hoá đơn điện tử. Bạn cần hỏi khách đủ thông tin xuất hoá đơn: khách là cá nhân hay đơn vị, tên, mã số thuế, địa chỉ và email nhận hoá đơn.

Thông tin xuất hoá đơn nhập trên một màn hình riêng mang tiêu đề **Thông tin xuất hoá đơn**:

![Màn hình Thông tin xuất hoá đơn với các trường của người mua](img/hd_14_man_hinh_thong_tin_xuat_hd.png){ loading=lazy }

Các trường của màn hình này như sau:

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Đối tượng mua hàng** | Có | Chọn **Cá nhân** hoặc **Doanh nghiệp / Tổ chức**. Lựa chọn này quyết định các trường bên dưới hiện hay ẩn, và trường nào bắt buộc |
| **Tên đơn vị** | Có | Chỉ hiện với **Doanh nghiệp / Tổ chức**. Tên đầy đủ theo giấy đăng ký, ví dụ Công ty TNHH Thương mại Hồng Phát |
| **Mã số thuế** | Có | Chỉ hiện với **Doanh nghiệp / Tổ chức**. Gõ 10 chữ số, ví dụ 0100686209 |
| **Họ và tên người mua** | Không | Với **Doanh nghiệp / Tổ chức** trường này đổi tên thành **Người mua** |
| **CCCD** | Không | Chỉ hiện với **Cá nhân**. Gõ 9 hoặc 12 chữ số |
| **Số điện thoại** | Không | Số của người mua, ví dụ 0912345678 |
| **Email nhận hoá đơn** | Có | Hoá đơn điện tử gửi về địa chỉ này, nên phải đúng định dạng thư điện tử |
| **Địa chỉ** | Có với đơn vị | Với **Cá nhân** trường mang tên **Địa chỉ** và không bắt buộc; với đơn vị trường đổi tên thành **Địa chỉ đơn vị** và bắt buộc. Gõ số nhà, đường, phường/xã, tỉnh/thành phố |

Bảng: Các trường của màn hình Thông tin xuất hoá đơn

## Các bước thực hiện


1. Tích ô **Xuất hoá đơn điện tử** ở cột bên phải màn hình bán hàng.

    ![Ô Xuất hoá đơn điện tử ở cột bên phải được khoanh](img/hd_15_o_xuat_hoa_don.png){ loading=lazy }

2. Bấm liên kết **Thông tin xuất HĐ** vừa hiện ra bên phải ô chọn.

    ![Liên kết Thông tin xuất HĐ bên phải ô chọn được khoanh](img/hd_16_lien_ket_thong_tin_hd.png){ loading=lazy }

3. Chọn **Đối tượng mua hàng** là **Cá nhân** hoặc **Doanh nghiệp / Tổ chức**. Các trường bên dưới đổi theo lựa chọn này.

    ![Ô chọn Đối tượng mua hàng trên màn hình Thông tin xuất hoá đơn được khoanh](img/hd_17_doi_tuong_mua_hang.png){ loading=lazy }

4. Nhập các trường theo bảng trên. Hệ thống điền sẵn thông tin của khách đã gắn vào đơn nếu có.

5. Bấm **Xác nhận** ở chân màn hình để ghi thông tin vào đơn. Nhập sai và muốn làm lại thì bấm **Xoá thông tin**.

    ![Cụm nút Huỷ, Xoá thông tin, Xác nhận ở chân màn hình được khoanh](img/hd_18_nut_xac_nhan_hd.png){ loading=lazy }

## Kết quả

Ô **Xuất hoá đơn điện tử** ở trạng thái đã tích và thông tin người mua được lưu vào đơn. Sau khi thanh toán, đơn được đánh dấu chờ phát hành hoá đơn; việc phát hành làm ở màn hình **Quản lý đơn hàng**.

!!! warning "Lưu ý"

    Tích ô **Xuất hoá đơn điện tử** mà **không** nhập thông tin xuất hoá đơn thì biên lai in ra kèm mã QR để khách tự điền thông tin sau. Đây là cách xử lý bình thường khi khách chưa nhớ mã số thuế, nhưng phải nói rõ với khách là họ cần quét mã trên biên lai để hoàn tất.


!!! warning "Lưu ý"

    **Email nhận hoá đơn** là trường bắt buộc và là nơi hệ thống gửi hoá đơn. Gõ sai một ký tự là khách không nhận được, và sửa lại sau khi hoá đơn đã phát hành phải làm thủ tục điều chỉnh.


!!! warning "Lưu ý"

    Chọn **Doanh nghiệp / Tổ chức** thì **Tên đơn vị** và **Mã số thuế** trở thành bắt buộc, còn **Họ và tên người mua** đổi thành **Người mua**. Với **Cá nhân** không trường nào bắt buộc; khách không cung cấp thông tin thì hoá đơn để trống phần người mua. Đổi lựa chọn giữa lúc đang nhập làm một số ô biến mất, hãy chọn đúng ngay từ đầu.


!!! tip "Mẹo"

    Cùng bộ thông tin này là bộ mà khách tự điền khi quét mã QR trên biên lai, nên nhập tại quầy hay để khách tự điền đều cho ra hoá đơn giống nhau.



---

<p class="kw">Từ khóa tìm kiếm: hoá đơn điện tử, xuất hoá đơn, HĐĐT, mã số thuế, thông tin xuất hoá đơn, email nhận hoá đơn</p>
