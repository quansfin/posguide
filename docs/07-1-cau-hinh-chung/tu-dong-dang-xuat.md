---
title: "Khai báo thời gian chờ tự động đăng xuất"
description: "Cấu hình chung – Khai báo thời gian chờ tự động đăng xuất"
---

# Khai báo thời gian chờ tự động đăng xuất

<span class="doc-code">Hướng dẫn 07.1.5 · Cấu hình chung</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần quy định sau bao lâu không thao tác thì hệ thống tự đăng xuất người dùng. Đây là biện pháp bảo vệ máy tại quầy khi nhân viên rời chỗ mà quên khoá. |
| **Trước khi bắt đầu** | Bạn phải là quản trị viên cấp Tổng công ty và có quyền cấu hình đơn hàng. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1_f_msqzvHbbq8tExlR8EHZOmTw4OPVGg/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1_f_msqzvHbbq8tExlR8EHZOmTw4OPVGg/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Cấu hình** rồi chọn nhóm **Tự động đăng xuất** trong danh sách bên trái.

2. Đọc dòng **Thời gian chờ** ngay dưới tên thẻ để biết mức đang áp dụng. Cấu hình đang tắt thì dòng này hiển thị **Đang tắt**.

3. Bật **công tắc** ở góc phải thẻ **Cấu hình Tự động đăng xuất** nếu cấu hình đang tắt. Hệ thống báo *"Đã bật cấu hình tự động khóa màn hình"*.

4. Bấm **Sửa** trên thẻ cấu hình.

    ![Thẻ Cấu hình Tự động đăng xuất với công tắc và nút Sửa được khoanh](img/hd_11_the_tu_dong_dang_xuat.png){ loading=lazy }

    Màn hình **Cấu hình Tự động đăng xuất** mở ra với các trường sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Thời gian chờ tự động đăng xuất** | Có | Chọn **1 phút**, **5 phút**, **10 phút**, **15 phút** hoặc **30 phút**. Mặc định là **5 phút**. Không gõ được số tuỳ ý, chỉ chọn trong danh sách. Bỏ trống thì hệ thống báo *"Vui lòng chọn thời gian chờ"*. |
    | **Mô tả** | Không | Ghi chú lý do chọn mức thời gian này, tối đa 200 ký tự. Góc dưới ô nhập hiển thị số ký tự đã gõ. |

    *Bảng: Các trường của màn hình Cấu hình Tự động đăng xuất*{ .tbl-cap }

5. Chọn giá trị ở ô **Thời gian chờ tự động đăng xuất**, nhập nội dung vào ô **Mô tả** rồi bấm **Lưu cấu hình**.

    ![Ô Thời gian chờ tự động đăng xuất và nút Lưu cấu hình được khoanh](img/hd_12_nhap_tu_dong_dang_xuat.png){ loading=lazy }

## Kết quả

Hệ thống báo *"Lưu cấu hình thời gian chờ tự động đăng xuất thành công"*, đóng màn hình nhập và cập nhật lại dòng **Thời gian chờ** trên thẻ.

!!! warning "Lưu ý"

    Thời gian chờ mới **chỉ áp cho các phiên đăng nhập tiếp theo**. Người đang đăng nhập vẫn theo mức cũ cho tới khi họ đăng xuất rồi đăng nhập lại — đổi xong mà thấy máy tại quầy chưa theo mức mới thì không phải hệ thống lỗi.


!!! warning "Lưu ý"

    Đặt **1 phút** là mức rất ngắn với quầy giao dịch: nhân viên vừa tư vấn khách vừa nhập liệu rất dễ bị đăng xuất giữa chừng và mất đơn đang lập dở. Cân nhắc **10 phút** hoặc **15 phút** cho điểm bán đông khách.


!!! warning "Lưu ý"

    Tắt hẳn công tắc nghĩa là hệ thống **không** tự đăng xuất nữa. Máy tại quầy để mở sẽ ở nguyên phiên đăng nhập của nhân viên — chỉ tắt khi đơn vị có biện pháp khoá máy khác.



---

<p class="kw">Từ khóa tìm kiếm: tự động đăng xuất, thời gian chờ, khoá màn hình, hết phiên làm việc, timeout</p>
