---
title: "Phát hành hoá đơn điện tử cho đơn hàng"
description: "Quản lý đơn hàng – Phát hành hoá đơn điện tử cho đơn hàng"
---

# Phát hành hoá đơn điện tử cho đơn hàng

<span class="doc-code">Hướng dẫn 18.4.6 · Quản lý đơn hàng</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khách yêu cầu hoá đơn điện tử cho đơn đã mua, hoặc cuối ngày bạn phát hành hàng loạt cho các đơn đã tích chọn xuất hoá đơn (mỗi đơn một hoá đơn). |
| **Trước khi bắt đầu** | Điểm bán phải được bật chức năng hoá đơn điện tử; không bật thì các mục về hoá đơn không hiện. Đơn phải đủ điều kiện phát hành — đơn đã huỷ hoặc đã phát hành rồi thì không chọn được. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1wtqEDIy91LC_AXCBESHN7NP3n5D0eH1D/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1wtqEDIy91LC_AXCBESHN7NP3n5D0eH1D/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Đơn hàng** › **Đơn hàng đã tạo**, lọc theo **Trạng thái hoá đơn** là **Chưa tạo hoá đơn** để thấy các đơn còn phải phát hành.

    ![Ô Trạng thái hoá đơn trên hàng bộ lọc được khoanh](img/hd_23_o_trang_thai_hoa_don.png){ loading=lazy }

2. Tích ô chọn ở đầu dòng của các đơn cần phát hành. Một lần chọn tối đa 20 đơn.

    ![Ô chọn ở đầu dòng đơn hàng trong bảng danh sách được khoanh](img/hd_24_tich_chon_don.png){ loading=lazy }

3. Bấm **Phát hành hoá đơn điện tử (số đơn)** vừa hiện ở thanh công cụ của bảng.

    ![Nút Phát hành hoá đơn điện tử ở thanh công cụ bảng được khoanh](img/hd_25_nut_phat_hanh.png){ loading=lazy }

4. Màn hình **Xác nhận xuất hoá đơn** mở ra với câu hỏi xác nhận và bảng các đơn được chọn, gồm các cột **Mã đơn**, **Loại hoá đơn**, **Mẫu hoá đơn**, **Thuế**, **Tổng tiền**, **Trạng thái** và **Thao tác**.

    ![Màn hình Xác nhận xuất hoá đơn với bảng các đơn được chọn](img/hd_26_man_hinh_xac_nhan_phat_hanh.png){ loading=lazy }

5. Chọn **Mẫu hoá đơn** cho từng dòng đơn ở cột tương ứng, rồi bấm **Xác nhận** ở góc trên bên phải.

    ![Ô Chọn mẫu hoá đơn trên dòng đơn trong bảng được khoanh](img/hd_28_o_chon_mau_hoa_don.png){ loading=lazy }

6. Phát hành cho một đơn lẻ thì không cần tích chọn: bấm **Thao tác** ở cuối dòng đơn rồi chọn **Phát hành hoá đơn**.

    ![Menu Thao tác đang mở với mục Phát hành hoá đơn được khoanh](img/hd_27_menu_phat_hanh_hoa_don.png){ loading=lazy }

7. Xem hoá đơn đã phát hành bằng cách bấm **Thao tác** rồi chọn **Xem thông tin hoá đơn**.

## Kết quả

Hệ thống báo **Phát hành hoá đơn thành công**. Cột **TT. Hoá đơn** của các đơn đổi sang **Đã phát hành**, và cột **TT. CQT** cập nhật theo phản hồi của cơ quan thuế.

!!! warning "Lưu ý"

    Chọn quá 20 đơn thì hệ thống báo **Bạn chỉ có thể chọn tối đa 20 đơn hàng**. Hãy chia thành nhiều lượt, đừng cố chọn cả trang.


!!! warning "Lưu ý"

    Đơn không đủ điều kiện phát hành bị **vô hiệu ô chọn** — thường là đơn đã huỷ, đơn đặt hàng trước, hoặc đơn đã phát hành hoá đơn. Không phải lỗi hệ thống.


!!! warning "Lưu ý"

    Phát hành lỗi thì hệ thống báo **Có lỗi xảy ra trong quá trình phát hành hoá đơn, vui lòng kiểm tra lại**. Nguyên nhân hay gặp là thiếu thông tin người mua hoặc mã số thuế sai. Mở chi tiết đơn, kiểm khối **Thông tin hoá đơn** rồi phát hành lại.


!!! warning "Lưu ý"

    Hoá đơn đã phát hành **không sửa được** bằng cách phát hành lại. Sai thông tin thì phải làm thủ tục điều chỉnh hoặc thay thế trên phân hệ hoá đơn điện tử.


!!! tip "Mẹo"

    Cuối ngày lọc **Trạng thái hoá đơn** là **Chưa tạo hoá đơn** để soát nốt các đơn khách đã yêu cầu hoá đơn mà chưa phát hành, tránh để sang ngày sau.



---

<p class="kw">Từ khóa tìm kiếm: phát hành hoá đơn, hoá đơn điện tử, HĐĐT, xuất hoá đơn hàng loạt, mẫu hoá đơn</p>
