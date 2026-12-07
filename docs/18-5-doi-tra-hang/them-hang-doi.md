---
title: "Thêm hàng đổi mới và nhập phí trả hàng"
description: "Đổi trả hàng – Thêm hàng đổi mới và nhập phí trả hàng"
---

# Thêm hàng đổi mới và nhập phí trả hàng

<span class="doc-code">Hướng dẫn 18.5.3 · Đổi trả hàng</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khách không lấy tiền mà đổi sang mặt hàng khác, hoặc bưu cục thu phí cho việc nhận lại hàng. |
| **Trước khi bắt đầu** | Đã chọn xong hàng khách trả ở bảng **Hàng hoàn trả**. Hàng khách lấy thay thế phải đang kinh doanh và có trong bảng giá đang hiệu lực, giống như bán hàng bình thường. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

## Các bước thực hiện


1. Gõ tên hàng vào ô **Tìm kiếm sản phẩm đổi** ở nửa dưới màn hình, rồi chọn trong danh sách gợi ý.

    ![Ô Tìm kiếm sản phẩm đổi ở nửa dưới màn hình đổi trả được khoanh](img/hd_08_o_tim_san_pham_doi.png){ loading=lazy }

2. Sửa **Số lượng** và các thông tin khác của dòng hàng đổi như khi bán hàng thường. Hàng có quản lý lô thì hệ thống mở màn hình phân bổ lô.

    ![Bảng hàng đổi với dòng hàng mới vừa thêm](img/hd_09_bang_hang_doi.png){ loading=lazy }

3. Nhập **Phí trả hàng** ở cột bên phải nếu bưu cục thu phí. Ô nhập gợi ý **Nhập phí trả hàng**.

    ![Ô Phí trả hàng ở cột bên phải được khoanh](img/hd_10_o_phi_tra_hang.png){ loading=lazy }

4. Đọc khối tiền để biết ai trả tiền cho ai:

    | Dòng | Ý nghĩa |
    |---|---|
    | **Tổng tiền trả hàng** | Giá trị hàng khách trả lại |
    | **Chiết khấu đơn trả** | Phần chiết khấu của đơn gốc phân bổ cho hàng trả, trừ vào tiền hoàn |
    | **Tổng tiền đổi hàng** | Giá trị hàng khách lấy thay thế |
    | **Chiết khấu đơn đổi** | Chiết khấu áp cho hàng đổi |
    | **Phí trả hàng** | Khoản bưu cục thu của khách, trừ vào tiền hoàn |
    | **Cần thanh toán (Cửa hàng trả)** | Bưu cục phải hoàn lại cho khách số này |
    | **Cần thanh toán (Khách trả)** | Khách phải trả thêm số này, do hàng đổi đắt hơn hàng trả |

    *Bảng: Các dòng của khối tiền trên màn hình đổi trả*{ .tbl-cap }

    ![Khối tiền bên phải màn hình đổi trả với dòng Cần thanh toán](img/hd_11_khoi_tien_doi_tra.png){ loading=lazy }

## Kết quả

Khối tiền hiện đúng một trong hai dòng **Cần thanh toán (Cửa hàng trả)** hoặc **Cần thanh toán (Khách trả)**, cho biết chiều tiền của giao dịch.

!!! warning "Lưu ý"

    Đổi sang hàng **đắt hơn** thì khối tiền chuyển thành **Cần thanh toán (Khách trả)**, và khi bấm **Đổi trả hàng** hệ thống mở màn hình thanh toán để bạn thu thêm tiền trước khi tạo đơn. Đây là bước bắt buộc, đừng bỏ dở giữa chừng.


!!! warning "Lưu ý"

    Chiết khấu của đơn gốc được **phân bổ** cho phần hàng trả, nên tiền hoàn thường **nhỏ hơn** giá niêm yết của hàng. Nói rõ điều này với khách để tránh tranh cãi tại quầy: khách đã được giảm giá lúc mua thì lúc trả cũng hoàn theo giá đã giảm.


!!! warning "Lưu ý"

    Phí trả hàng trừ thẳng vào tiền hoàn. Chỉ nhập khi có quy định của đơn vị, và nên nói với khách trước khi chốt đơn.


!!! tip "Mẹo"

    Không cần đổi ngang giá. Khách lấy hàng rẻ hơn thì bưu cục hoàn phần chênh, lấy hàng đắt hơn thì khách trả thêm — hệ thống tính cả hai chiều.


!!! tip "Mẹo"

    Hàng đổi được xét chương trình khuyến mại **như một đơn bán mới**, tách riêng khỏi khuyến mại của đơn gốc. Hàng đổi có quản lý lô thì chọn lô và số lượng theo lô như khi bán hàng.



---

<p class="kw">Từ khóa tìm kiếm: hàng đổi, đổi sang hàng khác, chênh lệch, phí trả hàng, khách trả thêm</p>
