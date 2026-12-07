---
title: "Chọn nhà cung cấp và đơn giá trả cho phiếu không theo lô"
description: "Lập và duyệt phiếu xuất trả – Chọn nhà cung cấp và đơn giá trả cho phiếu không theo lô"
---

# Chọn nhà cung cấp và đơn giá trả cho phiếu không theo lô

<span class="doc-code">Hướng dẫn 14.1.6 · Lập và duyệt phiếu xuất trả</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi điểm bán trả hàng **không quản lý lô** (luồng **Điểm bán – không theo lô**). Điểm bán không biết hàng của nhà cung cấp nào, nên sau khi xã duyệt, Kinh doanh Tỉnh chọn nhà cung cấp nhận trả và đơn giá trả cho từng dòng. |
| **Trước khi bắt đầu** | Phiếu ở trạng thái **Xã đã duyệt** (hoặc **Chờ duyệt** nếu điểm bán không thuộc xã). Bạn là cán bộ cấp tỉnh có quyền xử lý phiếu trả; phiếu của điểm bán Tổng công ty thì Tổng công ty làm. |
| **Ai thực hiện** | [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/14DwuEvzKn9xw_UKEeITYjRsJqYuqgIxE/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/14DwuEvzKn9xw_UKEeITYjRsJqYuqgIxE/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Kho hàng** › **Xuất trả NCC**, tìm phiếu rồi bấm **Xử lý** và chọn **Chọn NCC + giá**.

    ![Nút Chi tiết và cột Hành động trên danh sách phiếu trả](img/hd_13_nut_chi_tiet.png){ loading=lazy }

2. Màn hình **Chọn nhà cung cấp và đơn giá trả** mở ra với từng dòng hàng: **Sản phẩm**, **ĐVT**, **SL trả**, **Giá tạm tính**.

3. Cho mỗi dòng, chọn **Nhà cung cấp nhận trả**, nhập **Đơn giá trả (trước VAT)** và chọn **Thuế suất**. Cột **Thành tiền (gồm VAT)** tự tính; cột **Đơn giá nợ nội bộ** cho biết đơn giá dùng để cấn trừ nợ nội bộ với Tổng công ty.

4. Lưu lại. Phiếu chuyển sang trạng thái **KD Tỉnh đã chọn NCC + giá** và chờ lãnh đạo tỉnh **Duyệt**.

    ![Dải vòng đời phiếu trên màn hình chi tiết](img/hd_15_vong_doi_phieu.png){ loading=lazy }

## Kết quả

Phiếu đã có nhà cung cấp và đơn giá trả; các dòng khác nhà cung cấp sẽ tách thành đợt trả riêng khi xuất kho.

!!! warning "Lưu ý"

    **Giá tạm tính** chỉ là giá bán theo đơn vị của sản phẩm để tham khảo, không vào công nợ. Công nợ với nhà cung cấp tính theo **Đơn giá trả (trước VAT)** bạn nhập.


!!! warning "Lưu ý"

    Không đồng ý cho trả thì chọn **Từ chối** thay vì chọn nhà cung cấp; phiếu quay về đơn vị lập.



---

<p class="kw">Từ khóa tìm kiếm: chọn NCC trả hàng, giá trả nhà cung cấp, kinh doanh tỉnh, hàng không quản lý lô, đơn giá nợ nội bộ</p>
