---
title: "Xử lý quà tặng khuyến mại khi khách trả hàng"
description: "Đổi trả hàng – Xử lý quà tặng khuyến mại khi khách trả hàng"
---

# Xử lý quà tặng khuyến mại khi khách trả hàng

<span class="doc-code">Hướng dẫn 18.5.4 · Đổi trả hàng</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Đơn gốc có quà tặng theo chương trình khuyến mại, và khách đang trả lại phần hàng làm phát sinh quà đó. |
| **Trước khi bắt đầu** | Đã chọn xong hàng trả. Hỏi khách xem có mang quà tặng theo không — câu trả lời quyết định bạn chọn cách nào. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1l7ppvjhsX6V9jkIh1E02-cmFyAjJYny1/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1l7ppvjhsX6V9jkIh1E02-cmFyAjJYny1/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Kiểm bảng quà tặng ở màn hình đổi trả. Quà tặng của đơn gốc nằm ở một bảng riêng bên dưới bảng **Hàng hoàn trả**, mỗi dòng mang nhãn **Quà tặng**.

    ![Bảng quà tặng của đơn gốc trên màn hình đổi trả](img/hd_12_bang_qua_tang.png){ loading=lazy }

2. Hỏi khách có mang quà tặng trả lại hay không. Câu trả lời quyết định cách xử lý ở bước sau.

3. Bấm **Đổi trả hàng**. Đơn gốc có quà tặng thuộc chương trình còn hiệu lực thì hệ thống mở màn hình xử lý quà tặng thay vì tạo đơn ngay.

    ![Nút Đổi trả hàng ở cuối cột bên phải màn hình đổi trả được khoanh](img/hd_14_nut_hoan_tra.png){ loading=lazy }

4. Trên màn hình đó, bảng quà tặng có các cột **STT**, **Quà tặng**, **Số lượng**, **Đơn giá**, **Tổng tiền**, cùng hai cột lựa chọn **Thu hồi quà tặng** và **Khấu trừ giá trị quà tặng**. Chọn đúng một cách xử lý cho từng dòng quà:

    | Lựa chọn | Dùng khi nào | Ảnh hưởng tới tiền hoàn |
    |---|---|---|
    | **Thu hồi quà tặng** | Khách mang quà trả lại | Không trừ gì. Quà được nhập lại kho |
    | **Khấu trừ giá trị quà tặng** | Khách đã dùng hoặc không mang quà | Trừ giá trị quà vào số tiền hoàn cho khách |

    *Bảng: Hai cách xử lý quà tặng khi trả hàng*{ .tbl-cap }

5. Cần đổi lựa chọn thì bấm **Chuyển quà tặng sang cách xử lý ngược lại** trên dòng quà đó.

6. Xác nhận để đi tiếp sang bước hoàn tiền.

## Kết quả

Mỗi dòng quà tặng có đúng một cách xử lý. Chọn khấu trừ thì dòng **Cần thanh toán (Cửa hàng trả)** giảm đi đúng giá trị quà; chọn thu hồi thì tiền hoàn giữ nguyên và quà được nhập lại kho.

!!! warning "Lưu ý"

    Màn hình xử lý quà tặng **chỉ mở khi cần**: đơn gốc phải có quà tặng thuộc chương trình khuyến mại còn hiệu lực với phần hàng khách đang trả. Bấm **Đổi trả hàng** mà hệ thống tạo đơn luôn nghĩa là không có quà nào cần xử lý — không phải bạn bỏ sót bước.


!!! warning "Lưu ý"

    Khi màn hình đã mở thì không bỏ qua được. Chưa xử lý xong quà tặng thì hệ thống chặn với thông báo **Vui lòng thu hồi quà tặng hoặc xác nhận khấu trừ giá trị quà tặng vào số tiền hoàn trả trước khi tiếp tục**.


!!! warning "Lưu ý"

    Có chương trình đặt quà là **bắt buộc hoàn trả**. Với quà loại này hệ thống báo **Đơn hàng có quà tặng nên bắt buộc phải hoàn trả quà tặng** và không cho sửa số lượng — khách phải mang quà trả lại mới trả được hàng.


!!! warning "Lưu ý"

    Chọn **Thu hồi quà tặng** nghĩa là bạn khẳng định đã nhận lại quà **thật**. Chọn nhầm khi khách không mang quà là bưu cục mất hàng mà không có chứng từ nào ghi nhận.


!!! tip "Mẹo"

    Hỏi khách về quà tặng **ngay khi khách nói muốn trả hàng**, trước cả khi bạn mở màn hình đổi trả. Biết trước thì bạn giải thích được số tiền hoàn cho khách mà không phải sửa lại giữa lúc thao tác.



---

<p class="kw">Từ khóa tìm kiếm: quà tặng, thu hồi quà, khấu trừ giá trị quà tặng, trả hàng có quà, khuyến mại</p>
