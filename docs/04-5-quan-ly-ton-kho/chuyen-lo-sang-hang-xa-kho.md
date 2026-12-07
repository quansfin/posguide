---
title: "Chuyển lô sắp hết hạn sang hàng xả kho"
description: "Quản lý tồn kho – Chuyển lô sắp hết hạn sang hàng xả kho"
---

# Chuyển lô sắp hết hạn sang hàng xả kho

<span class="doc-code">Hướng dẫn 04.5.6 · Quản lý tồn kho</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi có lô hàng sắp hết hạn và bạn muốn đưa nó vào danh sách hàng cần đẩy nhanh tiêu thụ, thay vì để đến lúc quá hạn phải xuất huỷ. |
| **Trước khi bắt đầu** | Bạn cần quyền xem cảnh báo tồn kho. Điểm bán đã có cấu hình ngưỡng cảnh báo hạn sử dụng, và nhóm **Sắp hết hạn** đang có sản phẩm. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1SBFSz_Y48EJ-sYKdugFQ_rqE7fHiVyVv/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1SBFSz_Y48EJ-sYKdugFQ_rqE7fHiVyVv/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Kho hàng** › **Cảnh báo tồn kho**, chọn nhóm **Sắp hết hạn**.

    ![Nhóm cảnh báo Sắp hết hạn](img/hd_18_nhom_sap_het_han.png){ loading=lazy }

2. Bấm **Xem** ở cột **Lô / Serial** của một sản phẩm để đối chiếu từng lô.

    ![Nút Xem ở cột Lô / Serial](img/hd_19_nut_xem_lo.png){ loading=lazy }

3. Màn hình **Chi tiết lô / serial sắp hết hạn** mở ra. Tích chọn các lô cần chuyển, rồi bấm **Chuyển sang hàng xả kho**.

    ![Chọn lô cần chuyển sang hàng xả kho](img/hd_20_chon_lo_chuyen_xa.png){ loading=lazy }

4. Cách nhanh hơn khi không cần soát từng lô: tích chọn nhiều sản phẩm ngay trên danh sách cảnh báo rồi bấm **Chuyển sang Hàng xả kho** ở phía trên bảng.

    ![Chuyển nhiều sản phẩm sang hàng xả kho](img/hd_21_chuyen_nhieu_san_pham.png){ loading=lazy }

## Kết quả

Hệ thống hiện thông báo *Đã chuyển N lô sang Hàng xả kho*, kèm số lô đã cập nhật nếu có. Cột **Trạng thái** của sản phẩm đổi thành **Đã chuyển xả kho** hoặc **Đã chuyển một phần**, và các lô xuất hiện ở màn hình **Hàng xả kho**.

!!! warning "Lưu ý"

    Lô đã chuyển trước đó bị **vô hiệu hoá** trên danh sách chọn và không tạo bản ghi trùng: hệ thống chỉ cập nhật lại số lượng cho lô đó. Vì vậy đừng lo bấm chuyển hai lần làm nhân đôi danh sách.


!!! warning "Lưu ý"

    Chọn cả sản phẩm mà mọi lô đều đã chuyển thì hệ thống báo *Không có lô hàng nào để chuyển* và không ghi nhận gì.


!!! warning "Lưu ý"

    Cấp xã, tỉnh, Tổng công ty chuyển hộ điểm bán thì bản ghi vẫn thuộc **phạm vi tổ chức của điểm bán đích**, không thuộc đơn vị của người thao tác.


!!! tip "Mẹo"

    Nhóm **Đã hết hạn** không có nút chuyển xả kho, vì hàng quá hạn thì phải xuất huỷ. Ở nhóm đó dùng nút **Xuất huỷ hàng hết hạn**.



---

<p class="kw">Từ khóa tìm kiếm: chuyển sang hàng xả kho, lô sắp hết hạn, đẩy hàng xả kho</p>
