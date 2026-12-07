---
title: "Xác nhận đơn giao thẳng và chuyển tiếp về kho yêu cầu"
description: "Đặt hàng và nhập hàng – Xác nhận đơn giao thẳng và chuyển tiếp về kho yêu cầu"
---

# Xác nhận đơn giao thẳng và chuyển tiếp về kho yêu cầu

<span class="doc-code">Hướng dẫn 13.3.5 · Đặt hàng và nhập hàng</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi Tổng công ty đặt hàng nhà cung cấp và nhà cung cấp giao thẳng về kho của đơn vị bạn, bạn phải xác nhận số thực nhận để hàng vào tồn kho. |
| **Trước khi bắt đầu** | Đơn phải ở trạng thái **Chờ xác nhận**, và đơn vị bạn phải là bên nhận hàng của đơn đó. Cần quyền thêm phiếu nhập kho. |
| **Ai thực hiện** | [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1KAQCnluWX1_vdAevsyXMhoWqwJMkyTf-/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1KAQCnluWX1_vdAevsyXMhoWqwJMkyTf-/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Kho hàng** › **Đặt hàng NCC**, rồi bấm **Phiếu nhập hàng từ NCC thuộc TCT** ở góc trên bên phải. Khi có đơn cần xử lý, đầu màn hình cũng hiện dải cảnh báo kèm nút **Xem danh sách**.

    ![Nút Phiếu nhập hàng từ NCC thuộc TCT ở góc trên bên phải được khoanh](img/hd_37_nut_giao_thang.png){ loading=lazy }

2. Trên màn hình **Đơn giao thẳng cần xác nhận**, gõ mã đơn vào ô tìm kiếm hoặc chọn trạng thái để thu hẹp danh sách.

    ![Ô tìm theo mã PO và ô chọn trạng thái được khoanh](img/hd_38_loc_giao_thang.png){ loading=lazy }

3. Bấm **Chi tiết** ở cột **Hành động**, hoặc bấm vào dòng đơn, để mở màn hình chi tiết.

    ![Nút Chi tiết ở cột Hành động được khoanh](img/hd_39_nut_chi_tiet_giao_thang.png){ loading=lazy }

4. Đối chiếu khối **Thông tin chung** và bảng **Danh sách sản phẩm**, rồi sửa cột **SL nhận** cho đúng số thực nhận từng mặt hàng.

    ![Cột SL nhận của bảng Danh sách sản phẩm trên màn hình chi tiết đơn giao thẳng được khoanh](img/hd_40_sl_nhan.png){ loading=lazy }

5. Với mặt hàng quản lý theo lô hoặc serial, bấm nút ở cột **Mã lô / Serial** để khai lô và serial cho đợt nhận này.

    ![Cột Mã lô / Serial trên bảng Danh sách sản phẩm được khoanh](img/hd_41_ma_lo_serial.png){ loading=lazy }

6. Bấm **Xác nhận** ở cuối màn hình, rồi bấm **Xác nhận** trong hộp thoại **Xác nhận đơn giao thẳng?**.

    ![Nút Xác nhận ở cuối màn hình chi tiết đơn giao thẳng được khoanh](img/hd_42_nut_xac_nhan_giao_thang.png){ loading=lazy }

7. Còn dòng chưa khai đủ thông tin lô thì hệ thống không hỏi xác nhận mà mở thẳng màn hình **Nhập mã lô / serial** của dòng đó. Chọn **Ngày sản xuất** và **Hạn sử dụng**, bấm **Xong**, rồi bấm **Xác nhận** lại.

    ![Màn hình Nhập mã lô / serial mở ra khi còn dòng chưa khai lô](img/hd_43_nhac_khai_lo.png){ loading=lazy }

8. Hàng không đúng cam kết và bạn không nhận thì bấm **Từ chối**, nhập **Lý do từ chối** rồi bấm **Xác nhận từ chối**.

    ![Màn hình Từ chối nhận đơn giao thẳng với ô Lý do từ chối](img/hd_44_tu_choi_giao_thang.png){ loading=lazy }

## Kết quả

Hệ thống báo đã xác nhận đơn giao thẳng, tạo phiếu nhập kho tại Tổng công ty rồi chuyển kho về đơn vị bạn, và màn hình quay lại danh sách. Đơn chuyển sang trạng thái **Đã xác nhận**; hai ô **Người nhận** và **Ngày nhận** ở khối **Thông tin khác** được điền.

!!! warning "Lưu ý"

    Ở đơn giao thẳng, đơn vị nhận **không tự lập phiếu nhập kho**. Màn hình chi tiết đơn đặt hàng của bạn hiện nút **Xác nhận đơn giao thẳng** thay cho nút **Nhập kho** — đó là đường đi đúng, hàng phải qua bước nhập kho ở Tổng công ty rồi mới chuyển về kho của bạn.


!!! warning "Lưu ý"

    Chỉ đơn ở trạng thái **Chờ xác nhận** mới xác nhận được. Đơn đã **Nhận một phần**, **Đã xác nhận** hoặc **Đã huỷ** thì màn hình chỉ còn để xem, không có nút **Xác nhận** và **Từ chối**.


!!! warning "Lưu ý"

    Từ chối nhận là thao tác **không hoàn tác được**: đơn chuyển sang trạng thái từ chối và không nhập kho. Trên danh sách đơn đặt hàng, đơn này hiện nhãn **Tỉnh từ chối**.


!!! warning "Lưu ý"

    Serial nhập vào không được trùng với serial đã có trong kho, kể cả serial đã nhập ở các đợt trước. Trùng thì hệ thống liệt kê các mã trùng và không cho xác nhận cho tới khi bạn sửa.


!!! warning "Lưu ý"

    Nhận thiếu so với số nhà cung cấp xác nhận thì phần chưa nhận vẫn được theo dõi tách bạch là **hàng đang đi đường**, không bị coi là mất. Đừng khai bù cho đủ số.


!!! tip "Mẹo"

    Hàng về tới kho tỉnh mới là nửa chặng. Muốn đưa tiếp về đúng kho của điểm bán đã đề xuất, lập phiếu chuyển kho — xem tài liệu **Gộp tách phiếu và điều phối nguồn hàng**.



---

<p class="kw">Từ khóa tìm kiếm: đơn giao thẳng, phiếu nhập hàng từ ncc thuộc tct, xác nhận nhận hàng, từ chối nhận hàng</p>
