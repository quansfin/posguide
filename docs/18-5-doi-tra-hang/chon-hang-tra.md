---
title: "Chọn hàng khách trả lại và lý do trả"
description: "Đổi trả hàng – Chọn hàng khách trả lại và lý do trả"
---

# Chọn hàng khách trả lại và lý do trả

<span class="doc-code">Hướng dẫn 18.5.2 · Đổi trả hàng</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Ngay sau khi đã chọn được đơn gốc. Khách hiếm khi trả toàn bộ đơn, nên bước này là bước chỉnh cho đúng phần khách thật sự trả. |
| **Trước khi bắt đầu** | Màn hình đổi trả đã mở với tab **Hoàn trả:** kèm mã đơn gốc, bảng **Hàng hoàn trả** đã nạp hàng của đơn gốc. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1E0wi-J2RMTHQoZyHXo690AMdPhlP9wPh/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1E0wi-J2RMTHQoZyHXo690AMdPhlP9wPh/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Sửa **Số lượng** trên từng dòng của bảng **Hàng hoàn trả** cho đúng số khách trả. Số lượng lớn nhất là số đã bán trên đơn gốc.

    ![Ô Số lượng trên một dòng của bảng Hàng hoàn trả được khoanh](img/hd_05_o_so_luong_tra.png){ loading=lazy }

2. Mặt hàng khách **không** trả thì bấm biểu tượng ở cột **Thao tác** để bỏ dòng đó khỏi đơn trả. Cần đưa lại thì bấm **Đưa lại vào hàng hoàn trả**.

    ![Cột Thao tác trên dòng hàng hoàn trả được khoanh](img/hd_06_cot_thao_tac_tra.png){ loading=lazy }

3. Chọn **Lý do trả hàng** ở cột bên phải. Danh sách lý do gồm:

    | Mã lý do | Dùng khi nào |
    |---|---|
    | **R01: Không còn nhu cầu (đổi ý)** | Khách đổi ý, hàng vẫn nguyên |
    | **R02: Sản phẩm không khớp với mô tả** | Khác chất liệu, màu sắc hoặc kích cỡ so với mô tả |
    | **R03: Gửi sai sản phẩm** | Bưu cục giao sai mặt hàng |
    | **R04: Kiện hàng hoặc sản phẩm bị lỗi, hư hỏng** | Bao bì hỏng, hàng rò rỉ, trầy xước hoặc vỡ |
    | **R05: Chất lượng kém** | Hàng đúng loại nhưng chất lượng không đạt |
    | **R06: Nghi ngờ hàng giả, hàng nhái** | Khách nghi hàng không chính hãng |
    | **R07: Khác** | Không thuộc các nhóm trên. Nên ghi rõ thêm vào ghi chú |

    *Bảng: Các lý do trả hàng*{ .tbl-cap }

    ![Ô Lý do trả hàng ở cột bên phải được khoanh](img/hd_07_o_ly_do_tra_hang.png){ loading=lazy }

4. Đọc dòng **Tổng tiền trả hàng** ở khối tiền để đối chiếu với giá trị hàng khách thật sự trả.

## Kết quả

Bảng **Hàng hoàn trả** chỉ còn đúng phần hàng khách trả với số lượng đúng, và dòng **Tổng tiền trả hàng** khớp với giá trị phần hàng đó.

!!! warning "Lưu ý"

    Đơn trả **phải có ít nhất một mặt hàng**. Bỏ hết hàng ra khỏi bảng rồi bấm **Đổi trả hàng** thì hệ thống báo **Đơn trả hàng cần có ít nhất một sản phẩm trả**.


!!! warning "Lưu ý"

    Chỉ thêm được vào bảng trả những mặt hàng **có trong đơn gốc**. Gõ tìm mặt hàng khác thì hệ thống báo **Chỉ có thể thêm sản phẩm có trong đơn hàng gốc**. Hàng khách lấy thay thế phải đưa vào bảng hàng đổi ở nửa dưới màn hình.


!!! warning "Lưu ý"

    Dòng **quà tặng bắt buộc hoàn trả** không cho sửa số lượng — hệ thống báo **Quà tặng bắt buộc hoàn trả nên không được thay đổi số lượng**. Xử lý quà tặng làm ở một bước riêng.


!!! warning "Lưu ý"

    Hàng bán theo **combo** bị ràng buộc theo từng thành phần: số lượng trả của mỗi thành phần không được vượt số còn lại của thành phần đó trong combo. Vượt thì hệ thống báo **Số lượng hoàn không hợp lệ** và không lập được đơn.


!!! warning "Lưu ý"

    Để lại dòng **hàng xả kho** trong bảng trả thì hệ thống **từ chối cả đơn** với thông báo **Không thể trả hàng xả kho** — không phải chỉ bỏ riêng dòng đó. Bỏ hết dòng hàng xả kho ra khỏi bảng rồi lập lại.


!!! tip "Mẹo"

    Chọn đúng mã lý do giúp bộ phận nghiệp vụ phân biệt lỗi từ nhà cung cấp với việc khách đổi ý. Đừng chọn **R07: Khác** cho tiện, vì như vậy sẽ mất dấu vết nguyên nhân thật.



---

<p class="kw">Từ khóa tìm kiếm: hàng hoàn trả, số lượng trả, lý do trả hàng, trả một phần, bỏ hàng khỏi đơn trả</p>
