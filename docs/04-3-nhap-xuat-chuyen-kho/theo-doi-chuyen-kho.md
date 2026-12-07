---
title: "Theo dõi trạng thái phiếu chuyển kho"
description: "Nhập, xuất và chuyển kho – Theo dõi trạng thái phiếu chuyển kho"
---

# Theo dõi trạng thái phiếu chuyển kho

<span class="doc-code">Hướng dẫn 04.3.8 · Nhập, xuất và chuyển kho</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần biết hàng đã chuyển đi tới đâu, phiếu nào đơn vị nhận chưa xác nhận, hoặc rà soát cuối kỳ xem còn phiếu nào treo. |
| **Trước khi bắt đầu** | Bạn cần quyền xem phiếu chuyển kho. Người ở cấp trên điểm bán biết trước điểm bán muốn xem, nếu muốn lọc hẹp. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1sUba8HxYK47IE7G-ttf4NraAEuGi-kkP/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1sUba8HxYK47IE7G-ttf4NraAEuGi-kkP/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Kho hàng** › **Chuyển kho**.

    ![Màn hình Chuyển kho](img/hd_02_man_hinh_chuyen_kho.png){ loading=lazy }

2. Đặt điều kiện lọc: gõ mã phiếu vào ô **Tìm kiếm**, chọn khoảng thời gian, chọn **Lọc theo trạng thái** và **Lọc theo điểm bán / kho**.

    ![Bộ lọc trên màn hình Chuyển kho](img/hd_37_bo_loc_chuyen_kho.png){ loading=lazy }

3. Đọc ba thẻ số tổng hợp: **Số phiếu đang xử lý**, **Tổng hàng chuyển** và thẻ giá trị, tính theo bộ lọc đang áp dụng.

    ![Ba thẻ số tổng hợp phiếu chuyển kho](img/hd_38_the_tong_hop.png){ loading=lazy }

4. Đọc bảng danh sách. Ý nghĩa từng cột như sau.

| Cột | Ý nghĩa |
|---|---|
| **Mã HĐ/CT** | Mã phiếu chuyển kho. |
| **Chi nhánh chuyển** | Đơn vị và kho xuất hàng. |
| **Ngày chuyển** | Ngày lập phiếu. |
| **Chi nhánh nhận** | Đơn vị và kho nhận hàng. |
| **Ngày nhận** | Ngày điểm nhận xác nhận; chưa xác nhận thì hiện **Chưa nhận**. |
| **Giá trị chuyển** | Giá trị hàng trên phiếu. Phiếu chưa xác nhận là **giá tạm tính**, có chú thích khi đưa con trỏ vào. |
| **Trạng thái** | Đã chuyển, Chờ xác nhận, Đang đi đường, Chờ nhận (đang đi đường), Đã nhận, Đã từ chối, Đã nhập lại kho, Đã hủy. |
| **Hành động** | **Chi tiết** — mở phiếu để xem, hoặc mở màn hình xác nhận nếu bạn là điểm nhận của phiếu đang chờ. |

*Bảng: Các cột trên bảng danh sách phiếu chuyển kho*{ .tbl-cap }

5. Bấm **Chi tiết** để mở một phiếu và xem tiến trình cùng danh sách hàng.

    ![Mở chi tiết một phiếu chuyển kho](img/hd_39_chi_tiet_chuyen_kho.png){ loading=lazy }

## Kết quả

Bạn thấy đầy đủ phiếu chuyển kho trong kỳ theo phạm vi đơn vị của mình, biết phiếu nào đã nhận, phiếu nào còn treo và giá trị hàng đang luân chuyển.

!!! warning "Lưu ý"

    Cùng một phiếu nhưng **trạng thái hiển thị khác nhau theo vai trò người xem**: điểm chuyển thấy **Đã chuyển**, điểm nhận thấy **Chờ xác nhận**, cấp trên thấy trạng thái chung. Đừng kết luận hai bên đang xem hai phiếu khác nhau.


!!! warning "Lưu ý"

    **Giá trị chuyển** của phiếu chưa xác nhận là giá **tạm tính**, sẽ chốt lại theo số thực nhận. Không dùng số này để đối chiếu công nợ khi phiếu chưa ở trạng thái **Đã nhận**.


!!! tip "Mẹo"

    Phiếu ở trạng thái **Đã từ chối** hoặc **Đã nhập lại kho** có lý do kèm theo — đưa con trỏ vào thẻ trạng thái để xem, không phải mở chi tiết.



---

<p class="kw">Từ khóa tìm kiếm: theo dõi phiếu chuyển kho, trạng thái chuyển kho, hàng đang đi đường, phiếu chờ xác nhận</p>
