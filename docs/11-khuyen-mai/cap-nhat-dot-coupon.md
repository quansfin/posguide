---
title: "Cập nhật đợt coupon, in và huỷ mã, xoá đợt phát hành"
description: "Khuyến mại – Cập nhật đợt coupon, in và huỷ mã, xoá đợt phát hành"
---

# Cập nhật đợt coupon, in và huỷ mã, xoá đợt phát hành

<span class="doc-code">Hướng dẫn 11.10 · Khuyến mại</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần sửa ưu đãi của một đợt đã phát hành, phát thêm mã, in mã ra giấy để phát cho khách, huỷ những mã chưa dùng, hoặc bỏ hẳn một đợt lập sai. |
| **Trước khi bắt đầu** | Bạn cần quyền xem coupon; thao tác huỷ mã còn cần quyền tương ứng. Cân nhắc trước: đợt chỉ cần dừng tạm thì tắt công tắc **Đợt phát hành Coupon**, đừng xoá. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/123RNB5Z1cy2tILc0qdd5tkiSC-Jds-fx/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/123RNB5Z1cy2tILc0qdd5tkiSC-Jds-fx/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Trên màn hình **Danh sách coupon**, tìm đợt cần xử lý rồi bấm biểu tượng sửa ở cột thao tác (hoặc bấm vào **tên đợt phát hành**).

    ![Biểu tượng mở chi tiết đợt coupon ở cột thao tác được khoanh](img/hd_40_nut_chi_tiet_coupon.png){ loading=lazy }

2. Màn hình **Cập nhật đợt phát hành coupon** mở ra với bốn thẻ: **Thông tin**, **Tạo mã coupon**, **Phạm vi áp dụng** và **Danh sách coupon**.

    ![Thẻ Thông tin của màn hình đợt phát hành coupon](img/hd_37_the_thong_tin_coupon.png){ loading=lazy }

Điểm khác so với màn hình tạo mới:

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| Thẻ **Danh sách coupon** | — | Chỉ có ở đợt đã phát hành. Chứa toàn bộ mã của đợt kèm trạng thái. |
| Nút **Lưu thay đổi** | — | Thay cho nút **Xác nhận** của màn hình tạo mới. |

*Bảng: Điểm khác của màn hình Cập nhật đợt phát hành coupon*{ .tbl-cap }

Các trường còn lại giống hệt màn hình tạo mới — xem bảng trường ở công việc [Tạo và phát hành đợt coupon](../11-khuyen-mai/tao-dot-coupon.md).

3. Sửa các trường cần đổi ở thẻ **Thông tin**. Cần tạm dừng đợt thì tắt công tắc **Đợt phát hành Coupon**.

4. Cần phát thêm mã thì sang thẻ **Tạo mã coupon** và bổ sung dòng cấu hình mới.

    ![Thẻ Tạo mã coupon với các trường cú pháp sinh mã](img/hd_38_the_tao_ma_coupon.png){ loading=lazy }

5. Sang thẻ **Danh sách coupon** để tra mã. Dùng ô **Tìm theo mã coupon, tên coupon** và ô **Lọc trạng thái** để thu hẹp danh sách.

6. Cần in mã phát cho khách thì tích chọn các mã rồi bấm **In mã coupon**. Nút hiện kèm số mã đang chọn trong ngoặc.

7. Cần huỷ mã thì tích chọn các mã **chưa sử dụng** rồi bấm **Xóa**.

8. Bấm **Lưu thay đổi** ở góc trên bên phải để lưu các sửa đổi ở ba thẻ đầu.

9. Cần bỏ hẳn một đợt thì về danh sách, bấm biểu tượng xoá màu đỏ ở cột thao tác, rồi bấm **Đồng ý** trên bong bóng xác nhận.

    ![Biểu tượng xoá đợt phát hành ở cột thao tác được khoanh](img/hd_41_nut_xoa_dot_coupon.png){ loading=lazy }

## Kết quả

Hệ thống báo *"Cập nhật đợt phát hành coupon thành công"* và làm mới danh sách; mã bổ sung theo cấu hình mới được sinh thêm. Với thao tác huỷ mã, hệ thống báo *"Xoá mã coupon thành công"*. Với thao tác xoá đợt, hệ thống báo *"Xoá đợt phát hành coupon thành công"* và đợt cùng toàn bộ mã của nó không còn trong danh sách.

!!! warning "Lưu ý"

    **Chỉ huỷ được mã chưa sử dụng.** Nút **Xóa** chỉ bật khi mọi mã bạn đang chọn đều ở trạng thái chưa dùng — tích lẫn một mã đã dùng là nút tắt. Mã đã dùng không huỷ được vì nó gắn với đơn hàng đã phát sinh.


!!! warning "Lưu ý"

    Xoá đợt phát hành là xoá **cả đợt và toàn bộ mã thuộc đợt**, và **không hoàn tác được** — hộp thoại xác nhận ghi rõ điều này. Đợt chỉ cần dừng tạm thì tắt công tắc **Đợt phát hành Coupon** ở thẻ **Thông tin**.


!!! warning "Lưu ý"

    Tắt công tắc **Đợt phát hành Coupon** làm **toàn bộ mã của đợt không dùng được khi bán hàng**, kể cả mã đã phát cho khách. Khách mang mã tới quầy sẽ bị từ chối.


!!! tip "Mẹo"

    Thẻ **Tạo mã coupon** chỉ **thêm** mã, không thay thế. Muốn phát thêm 200 mã cho một đợt đang chạy thì thêm một dòng cấu hình với số lượng 200, đừng sửa số lượng của dòng cũ.


!!! tip "Mẹo"

    Lọc trạng thái ở thẻ **Danh sách coupon** để đo hiệu quả nhanh: số mã **đã sử dụng** so với tổng số mã phát hành cho biết tỷ lệ khách thực sự dùng coupon.



---

<p class="kw">Từ khóa tìm kiếm: cập nhật đợt coupon, in mã coupon, huỷ mã coupon, xoá đợt phát hành, tắt đợt coupon, danh sách mã</p>
