---
title: "Theo dõi và dọn danh sách hàng xả kho"
description: "Quản lý tồn kho – Theo dõi và dọn danh sách hàng xả kho"
---

# Theo dõi và dọn danh sách hàng xả kho

<span class="doc-code">Hướng dẫn 04.5.7 · Quản lý tồn kho</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần biết đơn vị đang có những lô nào phải đẩy nhanh tiêu thụ, và dọn khỏi danh sách những lô đã bán hết hoặc không còn cần xả. |
| **Trước khi bắt đầu** | Bạn cần quyền xem cảnh báo tồn kho. Đã có lô được chuyển sang hàng xả kho. Người ở cấp Tổng công ty **bắt buộc** chọn tỉnh, xã hoặc điểm bán trước. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1M5kPDz-FTb0-hrgLl5PZ3IKJvz_PjsSp/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1M5kPDz-FTb0-hrgLl5PZ3IKJvz_PjsSp/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Kho hàng** › **Hàng xả kho**.

    ![Màn hình Hàng xả kho](img/hd_02_man_hinh_hang_xa_kho.png){ loading=lazy }

2. Chọn phạm vi ở ô **Lọc theo tỉnh / xã / điểm bán**. Cấp xã và cấp tỉnh được đặt mặc định theo đơn vị của mình.

    ![Chọn phạm vi tỉnh, xã, điểm bán](img/hd_22_chon_pham_vi_xa_kho.png){ loading=lazy }

3. Gõ mã sản phẩm, tên sản phẩm hoặc mã lô vào ô **Tìm SKU, tên sản phẩm, mã lô** để thu hẹp danh sách.

    ![Tìm kiếm trong danh sách hàng xả kho](img/hd_23_tim_hang_xa_kho.png){ loading=lazy }

4. Đọc bảng danh sách. Ý nghĩa từng cột như sau.

| Cột | Ý nghĩa |
|---|---|
| **Sản phẩm** | Tên, phân loại và mã sản phẩm. |
| **Đơn vị** | Đơn vị tính. |
| **Lô / HSD** | Mã lô và hạn sử dụng; lô không có mã hiển thị **Không mã lô**, lô đã hết hạn được làm nổi bật. |
| **SL xả** | Số lượng ghi nhận tại thời điểm chuyển sang xả kho. |
| **Tồn thực hiện tại** | Tồn hiện tại của lô, dùng để đối chiếu với số lượng xả. |
| **Trạng thái** | Chờ xử lý, đã tạo chương trình khuyến mại, đã xử lý hoặc đã hủy. |
| **Ngày đẩy** | Ngày lô được chuyển sang danh sách xả kho. |
| **Thao tác** | Nút **Bỏ khỏi hàng xả**. |

*Bảng: Các cột trên bảng danh sách hàng xả kho*{ .tbl-cap }

5. Bấm **Bỏ khỏi hàng xả** ở dòng không còn cần xả, rồi xác nhận ở màn hình hỏi lại.

    ![Nút Bỏ khỏi hàng xả](img/hd_24_nut_bo_khoi_hang_xa.png){ loading=lazy }

## Kết quả

Hệ thống hiện thông báo *Đã bỏ khỏi danh sách xả kho* và dòng đó không còn xuất hiện trong danh sách. Các dòng còn lại giữ nguyên.

!!! warning "Lưu ý"

    **SL xả** là số lượng lúc chuyển sang xả kho, còn **Tồn thực hiện tại** là số còn lại bây giờ. Hai số lệch nhau là bình thường, nghĩa là hàng đã bán được một phần. Tồn thực hiện tại bằng 0 thì lô đã bán hết, nên bỏ khỏi danh sách.


!!! warning "Lưu ý"

    Cấp Tổng công ty chưa chọn đơn vị thì hệ thống **chưa truy vấn**; danh sách trống kèm hướng dẫn chọn tỉnh, xã hoặc điểm bán.


!!! warning "Lưu ý"

    Chỉ cấp Bưu điện tỉnh và Tổng công ty được cập nhật trạng thái hoặc gán chương trình khuyến mại cho dòng hàng xả kho.


!!! tip "Mẹo"

    Bỏ khỏi hàng xả **không** làm thay đổi tồn kho, chỉ bỏ lô khỏi danh sách theo dõi. Muốn loại hàng khỏi kho thì phải lập phiếu xuất.



---

<p class="kw">Từ khóa tìm kiếm: hàng xả kho, bỏ khỏi hàng xả, danh sách xả kho, tồn thực hiện tại</p>
