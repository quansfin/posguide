---
title: "Cấu hình danh mục báo cáo tuỳ chỉnh"
description: "Báo cáo – Cấu hình danh mục báo cáo tuỳ chỉnh"
---

# Cấu hình danh mục báo cáo tuỳ chỉnh

<span class="doc-code">Hướng dẫn 29.14 · Báo cáo</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bạn cần đưa một bảng điều khiển đã dựng sẵn trên nền tảng phân tích vào hệ thống thành một báo cáo cho người dùng, hoặc cần đổi tên, đổi thứ tự, tạm ẩn, xoá một báo cáo khỏi danh mục. |
| **Trước khi bắt đầu** | Bạn cần quyền cấu hình báo cáo. Bảng điều khiển phải được dựng và **bật chế độ nhúng** trên nền tảng phân tích trước, và bạn phải có mã định danh của nó — không có mã này thì không khai được. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1k-DttRBz31RUwAOi3pTpI_IeZogASucR/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1k-DttRBz31RUwAOi3pTpI_IeZogASucR/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Báo cáo** › **Báo cáo tuỳ chỉnh**, bấm **Cấu hình báo cáo** ở góc trên bên phải.

    ![Nút cấu hình báo cáo ở đầu trang báo cáo tuỳ chỉnh](img/hd_33_cau_hinh_nut.png){ loading=lazy }

2. Màn hình **Cấu hình báo cáo** liệt kê **toàn bộ** báo cáo trong danh mục, kể cả báo cáo đang ẩn, với các cột **STT**, **Tên menu**, **Superset UUID**, **Trạng thái** và **Hành động**.

    ![Màn hình cấu hình danh mục báo cáo tuỳ chỉnh](img/hd_34_cau_hinh_ds.png){ loading=lazy }

3. Bấm **Thêm mới** để khai báo cáo mới, hoặc bấm **Sửa** trên một dòng để chỉnh báo cáo đã có.

    ![Màn hình thêm báo cáo tuỳ chỉnh](img/hd_35_cau_hinh_them.png){ loading=lazy }

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Tên menu** | Có | Tên hiển thị của báo cáo trên thanh báo cáo, ví dụ *Báo cáo doanh thu*. Bỏ trống thì hệ thống nhắc *Nhập tên menu*. |
| **Superset UUID (embedded)** | Có | Mã định danh của bảng điều khiển đã bật chế độ nhúng trên nền tảng phân tích. Bỏ trống thì hệ thống nhắc *Nhập UUID dashboard đã bật embedding*. Ở bảng danh sách, cột này hiển thị với nhãn **Superset UUID**. |
| **Thứ tự** | Không | Số quyết định vị trí trên thanh báo cáo, không nhỏ hơn 0. Khi thêm mới, hệ thống đặt sẵn bằng số báo cáo hiện có cộng một. |
| **Hiển thị** | Không | Bật là báo cáo xuất hiện với người dùng, tắt là chỉ còn trong danh mục cấu hình. Khi thêm mới, ô này được bật sẵn. |

*Bảng: Các trường của màn hình Thêm báo cáo tuỳ chỉnh*{ .tbl-cap }

4. Nhập các trường theo bảng trên, bắt đầu từ **Tên menu**.

5. Bấm **Lưu**. Bấm **Hủy** nếu muốn bỏ dữ liệu đang nhập.

6. Cần bỏ một báo cáo khỏi danh mục thì bấm **Xoá** trên dòng đó rồi xác nhận ở câu hỏi **Xoá báo cáo này?**.

7. Bấm **Đóng** để quay lại trang báo cáo.

## Kết quả

Hệ thống báo *Tạo báo cáo thành công* khi thêm mới hoặc *Cập nhật thành công* khi sửa, danh sách cấu hình nạp lại, và thanh báo cáo của người dùng cập nhật theo danh mục mới ngay.

!!! warning "Lưu ý"

    Tắt ô **Hiển thị** là báo cáo **biến mất khỏi thanh báo cáo của mọi người dùng** nhưng vẫn còn trong danh mục cấu hình — dùng cách này khi muốn tạm dừng một báo cáo. Bấm **Xoá** thì báo cáo mất khỏi danh mục, muốn dùng lại phải khai lại từ đầu kèm mã định danh.


!!! warning "Lưu ý"

    Mã định danh khai sai, hoặc bảng điều khiển chưa bật chế độ nhúng, thì báo cáo vẫn nằm trong danh mục và người dùng vẫn thấy tên trên thanh báo cáo, nhưng khung nội dung báo **Không tải được báo cáo**. Khai xong nên tự mở trang báo cáo tuỳ chỉnh xem thử một lần.


!!! tip "Mẹo"

    Đặt **Thứ tự** cách quãng — 10, 20, 30 — để sau này chèn thêm báo cáo vào giữa mà không phải sửa lại số của các báo cáo khác.



---

<p class="kw">Từ khóa tìm kiếm: cấu hình báo cáo, thêm báo cáo tuỳ chỉnh, ẩn báo cáo, thứ tự báo cáo, superset uuid</p>
