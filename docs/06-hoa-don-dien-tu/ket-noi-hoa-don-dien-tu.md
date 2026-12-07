---
title: "Kết nối phần mềm hóa đơn điện tử cho đơn vị phát hành"
description: "Hóa đơn điện tử – Kết nối phần mềm hóa đơn điện tử cho đơn vị phát hành"
---

# Kết nối phần mềm hóa đơn điện tử cho đơn vị phát hành

<span class="doc-code">Hướng dẫn 06.1 · Hóa đơn điện tử</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi Tổng công ty hoặc một Bưu điện Tỉnh bắt đầu phát hành hóa đơn điện tử, khi cần đổi mẫu hóa đơn mặc định, hoặc khi cần tạm ngừng phát hành hóa đơn của một đơn vị. |
| **Trước khi bắt đầu** | Đơn vị đã khai báo **mã số thuế** tại màn hình cơ cấu tổ chức. Mẫu số và ký hiệu hóa đơn đã được đăng ký cho mã số thuế đó trên phần mềm hóa đơn điện tử VNPost. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1jfpH2WFsshR-KmEGZjJh-1G_eDVOD979/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1jfpH2WFsshR-KmEGZjJh-1G_eDVOD979/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Hóa đơn điện tử** › **Kết nối hóa đơn điện tử**. Bảng **Kết nối theo đơn vị** liệt kê Tổng công ty và từng Bưu điện Tỉnh kèm **Trạng thái**, **Mã số thuế**, **Mẫu số · Ký hiệu** và **Hiệu lực từ**. Đầu màn hình báo số đơn vị chưa kết nối.

    ![Màn hình Kết nối hóa đơn điện tử với bảng Kết nối theo đơn vị](img/hd_10_ket_noi_danh_sach.png){ loading=lazy }

2. Tìm đơn vị cần kết nối bằng ô **Tìm theo tên đơn vị, mã đơn vị hoặc MST**, hoặc chọn **Chưa kết nối** ở ô trạng thái. Bấm **Xem đơn vị chưa kết nối** trên khung cảnh báo để lọc nhanh.

3. Bấm **Kết nối** ở cột **Thao tác** của đơn vị chưa kết nối (đơn vị đã kết nối thì bấm **Cập nhật** để đổi mẫu). Màn hình **Kết nối hóa đơn điện tử** của đơn vị mở ra.

    ![Nút Kết nối ở cột Thao tác của đơn vị chưa kết nối](img/hd_11_nut_ket_noi.png){ loading=lazy }

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Đơn vị** | Không | Tên đơn vị đang kết nối, chỉ để đối chiếu, không sửa được. |
| **Mã số thuế phát hành** | Không | Lấy từ cơ cấu tổ chức, không sửa được. Trống thì đầu màn hình báo **Đơn vị chưa khai báo mã số thuế** và ô **Mẫu hóa đơn** bị khóa. |
| **Mẫu hóa đơn** | Có | Chọn trong danh sách mẫu lấy từ phần mềm hóa đơn điện tử VNPost theo mã số thuế của đơn vị; gõ để tìm. Mỗi mục hiện mẫu số, ký hiệu và tên mẫu. |

*Bảng: Các trường của màn hình Kết nối hóa đơn điện tử*{ .tbl-cap }

4. Chọn **Mẫu hóa đơn** rồi bấm **Lưu kết nối** ở chân màn hình.

    ![Màn hình Kết nối hóa đơn điện tử của một đơn vị, chọn Mẫu hóa đơn rồi bấm Lưu kết nối](img/hd_12_chon_mau_luu.png){ loading=lazy }

5. Muốn tạm dừng phát hành hóa đơn của một đơn vị, bấm **Ngừng** ở cột **Thao tác** rồi bấm **Ngừng kết nối** để xác nhận.

## Kết quả

Hệ thống báo **Lưu kết nối hóa đơn điện tử thành công**; dòng của đơn vị chuyển sang **Đang kết nối** kèm mẫu số, ký hiệu vừa chọn. Mọi điểm bán thuộc tỉnh dùng chung kết nối này để phát hành hóa đơn.

!!! warning "Lưu ý"

    Bấm **Ngừng** với một Bưu điện Tỉnh thì **toàn bộ điểm bán thuộc tỉnh không phát hành được hóa đơn** cho tới khi kết nối lại. Hóa đơn phát sinh trong thời gian ngừng chuyển sang **Lỗi phát hành**.


!!! warning "Lưu ý"

    Dòng có thẻ **Cần chọn lại mẫu** nghĩa là mã số thuế của đơn vị đã đổi hoặc chưa có mẫu mặc định — bấm **Cập nhật** và chọn lại **Mẫu hóa đơn**. Mẫu đang lưu không còn trong danh sách mới thì ô tự để trống để bạn chọn lại.


!!! tip "Mẹo"

    Không tải được danh sách mẫu thì màn hình hiện thông báo **Không tải được danh sách mẫu hóa đơn từ VNPost** kèm nút **Thử lại**. Tài khoản kết nối do hệ thống quản lý chung nên bạn không phải nhập tài khoản, mật khẩu.



---

<p class="kw">Từ khóa tìm kiếm: kết nối hóa đơn điện tử, mẫu hóa đơn, ký hiệu hóa đơn, ngừng kết nối, HĐĐT, chưa kết nối</p>
