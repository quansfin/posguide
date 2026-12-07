---
title: "Xem chi tiết và bỏ khoá một cấu hình khoá kho"
description: "Cấu hình kho – Xem chi tiết và bỏ khoá một cấu hình khoá kho"
---

# Xem chi tiết và bỏ khoá một cấu hình khoá kho

<span class="doc-code">Hướng dẫn 07.2.2 · Cấu hình kho</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần biết chính xác một cấu hình đang khoá những ngành hàng, sản phẩm và đơn vị nào; hoặc khi lý do khoá đã được giải quyết và phải cho hàng lưu thông trở lại. |
| **Trước khi bắt đầu** | Xác nhận với bộ phận đề nghị khoá rằng lý do khoá đã hết. Bỏ khoá là hàng phát sinh giao dịch được ngay, không có bước phê duyệt nào chặn lại. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1IXhs1FDM3xaaXRLyudGflxeKvwhjnPpy/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1IXhs1FDM3xaaXRLyudGflxeKvwhjnPpy/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Cấu hình** rồi chọn nhóm **Khoá kho** trong danh sách bên trái.

2. Tìm dòng cần xử lý trong bảng **Danh sách cấu hình khoá kho**. Danh sách dài thì chọn đơn vị ở ô **Lọc theo phạm vi áp dụng** để chỉ xem các cấu hình áp cho đơn vị đó; không có cấu hình nào thì bảng báo *Không có cấu hình khoá kho nào ở phạm vi này*. Bảng có các cột sau:

    | Cột | Ý nghĩa |
    |---|---|
    | **STT** | Số thứ tự dòng, đánh liên tục từ 1 |
    | **Đối tượng khoá** | Loại hàng hoá bị khoá: **Toàn bộ**, **Danh mục** hoặc **Sản phẩm / SKU**. Một cấu hình có thể có nhiều loại cùng lúc |
    | **Phạm vi áp dụng** | Các cấp đơn vị bị ảnh hưởng: **Tổng công ty**, **Bưu điện tỉnh**, **Bưu điện xã**, **Điểm bán** |
    | **Lý do** | Lý do khoá đã nhập lúc khai báo; không có thì hiển thị dấu gạch |
    | **Hành động** | Chứa nút **Xem chi tiết** và nút **Bỏ khoá** |

    *Bảng: Các cột của bảng Danh sách cấu hình khoá kho*{ .tbl-cap }

3. Bấm **Xem chi tiết** ở cột **Hành động** của dòng cần xem.

    ![Nút Xem chi tiết và nút Bỏ khoá ở cột Hành động được khoanh](img/hd_06_khoa_kho_hanh_dong.png){ loading=lazy }

4. Đọc màn hình **Chi tiết cấu hình khoá kho**: phần đầu là **Lý do khoá kho**, bên dưới là hai thẻ **Phạm vi áp dụng** và **Danh mục / SKU** liệt kê đầy đủ đơn vị và đối tượng bị khoá, kèm số lượng trên tên thẻ.

    ![Màn hình Chi tiết cấu hình khoá kho với nút Bỏ khoá được khoanh](img/hd_07_khoa_kho_chi_tiet.png){ loading=lazy }

5. Bỏ khoá được ngay tại màn hình chi tiết bằng nút **Bỏ khoá**, hoặc đóng lại rồi bấm **Bỏ khoá** trên dòng tương ứng của bảng danh sách.

6. Hệ thống hỏi *"Bỏ khoá cấu hình này?"*. Bấm **Bỏ khoá** để xác nhận, hoặc **Hủy** để giữ nguyên.

    ![Hộp xác nhận Bỏ khoá cấu hình này?](img/hd_08_khoa_kho_xac_nhan_bo_khoa.png){ loading=lazy }

## Kết quả

Hệ thống báo *"Đã bỏ khoá kho"*, xoá dòng khỏi bảng danh sách và đóng màn hình chi tiết nếu đang mở. Ngành hàng và sản phẩm trong cấu hình đó phát sinh giao dịch kho bình thường trở lại ngay lập tức.

!!! warning "Lưu ý"

    Người dùng cấp tỉnh chỉ **xem** được các cấu hình do Tổng công ty lập hoặc cấu hình phủ nhiều cấp — dòng đó không có nút **Bỏ khoá**. Muốn bỏ thì đề nghị Tổng công ty thực hiện.


!!! warning "Lưu ý"

    Bỏ khoá là **xoá hẳn cấu hình**, không phải tạm dừng. Không có nút bật lại — muốn khoá tiếp thì phải khai báo lại từ đầu. Xem kỹ chi tiết trước khi bỏ khoá.


!!! warning "Lưu ý"

    Một sản phẩm có thể bị **nhiều cấu hình** khoá cùng lúc, ví dụ vừa bị khoá theo ngành hàng ở cấp tỉnh, vừa bị khoá theo mã sản phẩm ở một điểm bán. Bỏ một cấu hình mà hàng vẫn không giao dịch được thì hãy rà nốt các dòng còn lại trong bảng.


!!! tip "Mẹo"

    Cột **Đối tượng khoá** hiển thị nhãn **Toàn bộ** là dấu hiệu cấu hình đó chặn mọi hàng hoá trong phạm vi. Đây là dòng cần soát trước tiên khi có người báo *"điểm bán không nhập xuất được gì cả"*.



---

<p class="kw">Từ khóa tìm kiếm: bỏ khoá kho, mở khoá kho, huỷ khoá kho, xem chi tiết khoá kho</p>
