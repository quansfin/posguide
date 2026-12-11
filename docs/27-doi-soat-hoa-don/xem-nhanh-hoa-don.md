---
title: "Xem nội dung một hoá đơn và các hoá đơn cùng phiếu"
description: "Đối soát hóa đơn – Xem nội dung một hoá đơn và các hoá đơn cùng phiếu"
---

# Xem nội dung một hoá đơn và các hoá đơn cùng phiếu

<span class="doc-code">Hướng dẫn 27.3 · Đối soát hóa đơn</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần kiểm tra hệ thống đọc hoá đơn có đúng không, hoặc cần xem một phiếu đặt hàng đã nhận về những hoá đơn nào — gốc, điều chỉnh, thay thế — trước khi quyết định hạch toán. |
| **Trước khi bắt đầu** | Hoá đơn đã có trong danh sách ở thẻ **Theo hoá đơn**. |
| **Ai thực hiện** | <span class="role-chip">Nhân viên mua hàng</span> <span class="role-chip">Kế toán</span> |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1ifimUvCR03xfaVqL-Am-ZEIJNjji6nNq/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1ifimUvCR03xfaVqL-Am-ZEIJNjji6nNq/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Ở thẻ **Hoá đơn chưa gắn PO**, bấm **Chi tiết** ở cột **Thao tác** của dòng hoá đơn. Ở thẻ **Theo phiếu PO**, bấm vào số hoá đơn trên dòng phiếu cũng mở đúng màn hình này.

    ![Nút Chi tiết ở cột Thao tác của dòng hoá đơn](img/hd_20_nut_chi_tiet.png){ loading=lazy }

2. Màn hình **Chi tiết hoá đơn** mở ra. Phần trên là thông tin đầu hoá đơn:

    | Mục | Cho biết |
    |---|---|
    | **Mã PO** | Phiếu đặt hàng mà hoá đơn này được ghép vào. Để trống nghĩa là chưa ghép được. |
    | **Số hoá đơn** | Ký hiệu và số hoá đơn, ví dụ `1C26TDP - 0000418`. |
    | **Ngày phát hành** | Ngày nhà cung cấp xuất hoá đơn. |
    | **Nguồn** | **Từ email** kèm hòm thư đã nhận, hoặc **Thủ công**. |
    | **Nhà cung cấp** · **MST người bán** | Tên và mã số thuế của bên bán đọc từ hoá đơn. |
    | **Tổng tiền** | Tổng tiền sau thuế của hoá đơn. |
    | **Trạng thái đối soát** | **Khớp**, **Lệch** hoặc **Chưa đối soát**. |
    | **Hạch toán công nợ** | Trạng thái hạch toán của phiếu đặt hàng chứa hoá đơn này. |
    | **File** | Tên tệp gốc. Bấm biểu tượng tải xuống bên cạnh để lấy tệp về máy. |

    *Bảng: Thông tin đầu hoá đơn trên màn hình Chi tiết hoá đơn*{ .tbl-cap }

    ![Màn hình Chi tiết hoá đơn với thông tin đầu hoá đơn](img/hd_21_man_xem_nhanh.png){ loading=lazy }

3. Kéo xuống bảng **Danh sách hoá đơn của PO** để xem mọi hoá đơn cùng thuộc phiếu đặt hàng, mỗi dòng ghi rõ **Loại** (Gốc, Điều chỉnh, Thay thế), số hoá đơn, tổng tiền và **Dấu điều chỉnh**.

    ![Bảng Danh sách hoá đơn của PO](img/hd_22_hoa_don_cua_po.png){ loading=lazy }

4. Bấm **Xem** ở cột **Chi tiết** của một dòng để mở riêng nội dung hoá đơn đó; bảng **Chi tiết hàng hoá** ở cuối liệt kê dòng hàng đọc được từ tệp.

## Kết quả

Bạn nắm được hệ thống đã đọc hoá đơn ra những con số nào và phiếu đặt hàng đang có bao nhiêu hoá đơn thuộc về nó.

!!! warning "Lưu ý"

    Bảng **Chi tiết hàng hoá** ở cuối màn hình là số liệu của **cả nhóm hoá đơn** — hoá đơn gốc cộng trừ các hoá đơn điều chỉnh — đặt cạnh số của phiếu nhập kho, không phải riêng hoá đơn bạn vừa mở. Muốn xem đúng dòng hàng của một hoá đơn thì mở **Chi tiết hoá đơn con** ở bước 4.


!!! warning "Lưu ý"

    Hoá đơn điều chỉnh có thêm dòng **Hoá đơn gốc liên quan** ghi số và ngày của hoá đơn bị điều chỉnh. Dòng này trống nghĩa là hệ thống không đọc được liên kết đó từ tệp — khi đối soát phải chọn dấu điều chỉnh bằng tay (bước 7), xem [Xem đối soát chi tiết hoá đơn với phiếu đặt hàng và phiếu nhập kho](../27-doi-soat-hoa-don/xem-doi-soat-chi-tiet.md).



---

<p class="kw">Từ khóa tìm kiếm: xem hoá đơn, chi tiết hoá đơn, hoá đơn điều chỉnh, hoá đơn thay thế, dòng hàng hoá đơn</p>
