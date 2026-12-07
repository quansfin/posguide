---
title: "Quét mã vạch để thêm hàng vào đơn"
description: "Bán hàng tại quầy – Quét mã vạch để thêm hàng vào đơn"
---

# Quét mã vạch để thêm hàng vào đơn

<span class="doc-code">Hướng dẫn 18.1.3 · Bán hàng tại quầy</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Bán hàng có mã vạch in trên bao bì — cách nhanh nhất là quét, không phải gõ tìm từng mặt hàng. |
| **Trước khi bắt đầu** | Máy quét mã vạch đã cắm vào máy tính và hoạt động như bàn phím. Đã mở một tab đơn trên màn hình bán hàng. Bạn không cần đưa con trỏ vào ô tìm kiếm trước khi quét. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1bceKsEL3zDw7XnZb0ipJ8Vh5SFpQASYW/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1bceKsEL3zDw7XnZb0ipJ8Vh5SFpQASYW/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Đứng ở màn hình bán hàng, chĩa máy quét vào mã vạch trên hàng rồi quét. Hệ thống nhận dãy số ở bất kỳ vị trí nào trên màn hình và tự thêm hàng vào đơn.

    ![Bảng hàng đã chọn có thêm một dòng hàng ngay sau khi quét mã vạch](img/hd_12_ket_qua_quet.png){ loading=lazy }

2. Cần nhiều cái cùng loại thì gõ số lượng, dấu **nhân** rồi quét mã, ví dụ `6*8938505974197`. Hệ thống hiểu là quét mã đó với số lượng 6. Số lượng phải là số nguyên từ 1 đến 999.

3. Với hàng cân, quét mã vạch do cân in ra. Hệ thống tách sẵn mã hàng và khối lượng trong cùng dãy số, rồi ghi khối lượng vào số lượng của dòng hàng.

4. Muốn tự gõ dãy số mã vạch thay vì quét, chọn tiêu chí **Barcode** ở ô chọn tiêu chí tìm kiếm rồi gõ mã vào ô tìm kiếm và chọn trong danh sách gợi ý.

    ![Ô chọn tiêu chí tìm kiếm đang mở với ba mục Tên, SKU và Barcode, mục Barcode được khoanh](img/hd_13_tieu_chi_barcode.png){ loading=lazy }

5. Quét liên tiếp nhiều mặt hàng cho cùng một khách. Hệ thống xếp hàng xử lý lần lượt từng lần quét và tự bỏ con trỏ khỏi ô nhập sau mỗi lần, sẵn sàng cho lần quét kế tiếp.

## Kết quả

Mỗi lần quét thành công, hàng xuất hiện thành một dòng trong bảng hàng đã chọn với số lượng đúng, khối tiền bên phải cập nhật theo.

!!! warning "Lưu ý"

    Quét mã không có trong hệ thống thì báo **Mã vạch/SKU không tồn tại (mã vừa quét)** và ô tìm kiếm được xoá. Đây thường là hàng chưa khai mã vạch, không phải máy quét lỗi — hãy tìm lại theo **Tên** hoặc **SKU** để bán, rồi báo người phụ trách danh mục bổ sung mã vạch.


!!! warning "Lưu ý"

    Mã vạch hàng cân bị sai hoặc thiếu ký tự kiểm tra thì báo **Barcode hàng cân sai checksum, vui lòng quét lại** hoặc **Barcode hàng cân thiếu checksum**; khối lượng đọc ra bằng 0 thì báo **Barcode hàng cân có trọng lượng không hợp lệ**. Cả ba trường hợp đều nên cân lại và in tem mới, đừng gõ tay số lượng theo tem cũ.


!!! warning "Lưu ý"

    Trong lúc **màn hình thanh toán đang mở**, hệ thống ngừng nhận dữ liệu mã vạch và số cân. Muốn thêm hàng nữa thì đóng màn hình thanh toán lại trước.


!!! tip "Mẹo"

    Một mã vạch có thể khớp nhiều mặt hàng; khi đó hệ thống báo **Mã vạch/SKU trùng lặp. Vui lòng chọn thủ công** và bạn chọn đúng dòng trong danh sách gợi ý.



---

<p class="kw">Từ khóa tìm kiếm: quét mã vạch, barcode, máy quét, hàng cân, quét nhiều cái, mã vạch cân</p>
