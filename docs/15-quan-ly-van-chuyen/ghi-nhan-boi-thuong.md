---
title: "Ghi nhận bồi thường khi nhận hàng chuyển kho bị thiếu"
description: "Quản lý vận chuyển – Ghi nhận bồi thường khi nhận hàng chuyển kho bị thiếu"
---

# Ghi nhận bồi thường khi nhận hàng chuyển kho bị thiếu

<span class="doc-code">Hướng dẫn 15.7 · Quản lý vận chuyển</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi kho nhận xác nhận phiếu chuyển kho với số lượng nhận ít hơn số chuyển và lỗi thuộc đơn vị vận chuyển. |
| **Trước khi bắt đầu** | Phiếu chuyển kho đã có đơn vận chuyển liên kết (xem [Tạo đơn vận chuyển cho phiếu chuyển kho](../15-quan-ly-van-chuyen/tao-don-van-chuyen.md)); không có đơn vận chuyển thì không ghi nhận bồi thường được. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1vwAfbIhTOa_mcIxP84m_SubjgxpVgUeR/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1vwAfbIhTOa_mcIxP84m_SubjgxpVgUeR/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Khi xác nhận nhận hàng chuyển kho với số lượng thiếu, hộp **Lý do thiếu hụt sản phẩm** hiện ra kèm tổng giá trị thiếu hụt. Bấm **Ghi nhận bồi thường (do đơn vị vận chuyển)**.

2. Màn hình **Ghi nhận bồi thường** mở ra, đầu màn hình ghi **ĐVVC**, **Mã phiếu chuyển** và **Số tiền thiếu hụt (gợi ý)**.

    ![Màn hình Ghi nhận bồi thường với số tiền gợi ý](img/hd_70_ghi_nhan_boi_thuong.png){ loading=lazy }

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Số tiền bồi thường** | Có | Điền sẵn theo số tiền gợi ý; sửa được nếu thỏa thuận khác. Phải lớn hơn 0. |
| **Lý do** | Có | Mô tả hàng thiếu, ví dụ "Thiếu 5 sản phẩm SKU XYZ". Điền sẵn theo dòng thiếu. |

*Bảng: Các trường của màn hình Ghi nhận bồi thường*{ .tbl-cap }

3. Kiểm **Số tiền bồi thường** và **Lý do**, rồi bấm **Lưu** ở chân màn hình.

    ![Ô Số tiền bồi thường và Lý do](img/hd_71_nhap_boi_thuong.png){ loading=lazy }

## Kết quả

Hệ thống báo **Ghi nhận bồi thường thành công**; phiếu bồi thường ở trạng thái **Đang áp dụng** trong thẻ **Lịch sử bồi thường** của đơn vị vận chuyển, trừ vào số tiền phải trả đơn vị đó.

!!! warning "Lưu ý"

    Chọn **Ghi nhận bồi thường** thì phiếu chuyển được xác nhận trước và **hàng thiếu coi như mất, không cộng lại tồn kho chuyển**. Hàng thực ra còn ở kho chuyển thì chọn **Kho chuyển thiếu (cộng lại tồn kho chuyển)** thay vì ghi nhận bồi thường.


!!! tip "Mẹo"

    Phát hiện thiếu sau khi đã xác nhận phiếu chuyển thì mở **Chi tiết đơn vận chuyển** và bấm **Ghi nhận bồi thường**; số tiền gợi ý lúc đó là tổng giá vốn phiếu chuyển.



---

<p class="kw">Từ khóa tìm kiếm: bồi thường vận chuyển, hàng thiếu, thiếu hụt chuyển kho, đơn vị vận chuyển làm mất hàng, ghi nhận bồi thường</p>
