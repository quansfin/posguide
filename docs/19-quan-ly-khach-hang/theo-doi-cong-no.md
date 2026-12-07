---
title: "Theo dõi và thu hồi công nợ khách hàng"
description: "Quản lý khách hàng – Theo dõi và thu hồi công nợ khách hàng"
---

# Theo dõi và thu hồi công nợ khách hàng

<span class="doc-code">Hướng dẫn 19.9 · Quản lý khách hàng</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi khách đến trả tiền cho những đơn còn nợ, hoặc khi bạn cần biết khách còn nợ bao nhiêu và nợ ở những đơn nào. |
| **Trước khi bắt đầu** | Bạn cần quyền xem và thao tác công nợ tại điểm bán. Khách phải có ít nhất một đơn còn nợ, nếu không nút **Thanh toán** bị khoá. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1a99Q4KhAKMiqvGvUbLD-_cl4mYJDYeaj/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1a99Q4KhAKMiqvGvUbLD-_cl4mYJDYeaj/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Bấm tab **Công nợ khách hàng** trên màn hình chi tiết khách hàng.

    ![Tab Công nợ khách hàng trên màn hình chi tiết](img/hd_29_tab_cong_no.png){ loading=lazy }

    Bốn thẻ phía trên hiển thị **Số đơn còn nợ**, **Tổng phải thu**, **Tổng đã thu** và **Tổng còn nợ** (in màu đỏ). Bảng bên dưới liệt kê từng đơn còn nợ theo khoảng thời gian đã chọn.

    ![Bốn thẻ tổng hợp công nợ và danh sách đơn còn nợ](img/hd_30_cong_no_the_tong_hop.png){ loading=lazy }

2. Bấm **Thanh toán** ở bên phải, phía trên bảng.

    ![Nút Thanh toán trên tab Công nợ khách hàng](img/hd_31_nut_thanh_toan.png){ loading=lazy }

    Màn hình **Thanh toán nợ khách hàng** mở ra, tiêu đề mang tên khách và khoảng thời gian đang xem.

    ![Màn hình Thanh toán nợ khách hàng](img/hd_32_man_hinh_thanh_toan_no.png){ loading=lazy }

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Thời gian** | Có | Thời điểm lập phiếu thu, hệ thống điền sẵn giờ hiện tại. |
| **Cửa hàng** | Có | Điểm bán thu tiền; hệ thống điền sẵn và khoá không cho sửa. |
| **Nhân viên tạo phiếu** | Có | Chọn nhân viên đứng tên phiếu thu. |
| **Nợ hiện tại** | Không | Tổng số khách đang nợ; chỉ đọc, không sửa được. |
| **Số tiền thanh toán** | Có | Số tiền khách trả lần này, phải lớn hơn 0 và không vượt quá **Nợ hiện tại**. Nhập xong hệ thống tự chia tiền vào từng khoản nợ. |
| **Phương thức thanh toán** | Có | Chọn một trong: Tiền mặt (mặc định), Chuyển khoản, Thẻ VISA, Thẻ trả trước, Thanh toán bằng điểm, COD, Thanh toán tự động, Mã QR. |
| **Tài khoản** | Có khi chuyển khoản | Chỉ hiện khi **Phương thức thanh toán** là **Chuyển khoản**; chọn tài khoản nhận tiền. |
| **Quỹ thu** | Không | Chọn quỹ ghi nhận khoản tiền vừa thu. |
| **Ghi chú** | Không | Ghi chú cho phiếu thu. |
| **Hình ảnh chứng từ đính kèm** | Không | Tải lên tối đa 20 ảnh chứng từ. |

*Bảng: Các trường của màn hình Thanh toán nợ khách hàng*{ .tbl-cap }

3. Chọn **Nhân viên tạo phiếu**.

4. Nhập **Số tiền thanh toán**, rồi chọn lại **Phương thức thanh toán** nếu khách không trả bằng tiền mặt.

5. Tích chọn các đơn cần thu trong bảng **Danh sách phiếu được thanh toán**, và sửa số tiền ở cột **Thanh toán** của từng dòng nếu khách chỉ trả một phần.

    ![Các ô cần nhập và bảng chọn phiếu được thanh toán](img/hd_33_thanh_toan_cac_o_can_nhap.png){ loading=lazy }

6. Bấm **Lưu** ở góc trên bên phải.

    ![Nút Lưu ở góc trên bên phải màn hình thanh toán nợ](img/hd_34_nut_luu_phieu_thanh_toan.png){ loading=lazy }

## Kết quả

Công nợ của khách giảm đúng số tiền vừa thu, hệ thống sinh một phiếu thu loại "Thu hồi nợ", và bốn thẻ tổng hợp cập nhật lại ngay.

!!! warning "Lưu ý"

    Bỏ trống hoặc nhập 0 ở **Số tiền thanh toán** thì hệ thống báo "Vui lòng nhập số tiền thanh toán lớn hơn 0" và không lập phiếu.


!!! warning "Lưu ý"

    Thao tác này **tạo ra phiếu thu thật** trong sổ quỹ, không chỉ ghi giảm nợ trên hồ sơ khách. Chọn sai **Quỹ thu** hoặc sai **Nhân viên tạo phiếu** là sai luôn số liệu quỹ — kiểm lại trước khi bấm **Lưu**.


!!! warning "Lưu ý"

    Bảng đơn nợ chỉ lấy theo khoảng thời gian đang chọn phía trên. Khách nợ đơn từ tháng trước mà bạn để khoảng thời gian mặc định thì đơn đó không xuất hiện, và cũng không thu được — hãy nới rộng khoảng thời gian trước.


!!! warning "Lưu ý"

    Khách đã trả hết nợ thì không còn tên trong danh sách khách nợ và nút **Thanh toán** chuyển sang trạng thái khoá. Đó là bình thường, không phải mất dữ liệu.


!!! tip "Mẹo"

    Bấm vào mã phiếu trên bảng để xem toàn bộ các lần khách đã thanh toán cho đơn đó — dùng khi khách và điểm bán lệch nhau về số đã trả.



---

<p class="kw">Từ khóa tìm kiếm: công nợ khách hàng, thu hồi nợ, thanh toán nợ, đơn còn nợ, phiếu thu, gạch nợ</p>
