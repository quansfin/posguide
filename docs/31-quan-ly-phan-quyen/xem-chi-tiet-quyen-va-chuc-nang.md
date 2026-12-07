---
title: "Xem chi tiết quyền và chức năng"
description: "Quản lý phân quyền – Xem chi tiết quyền và chức năng"
---

# Xem chi tiết quyền và chức năng

<span class="doc-code">Hướng dẫn 31.10 · Quản lý phân quyền</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần tra một quyền cụ thể đang được chức năng nào dùng, hoặc kiểm xem một chức năng gồm những quyền gì — thường là lúc đi tìm nguyên nhân "người dùng có chức năng rồi mà vẫn bị chặn". |
| **Trước khi bắt đầu** | Không cần điều kiện gì ngoài việc mở được màn hình. Đây là thao tác chỉ đọc, không thay đổi dữ liệu. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1a6vDOSRPLc447sXh9RHwmJnQ4TRa9-J-/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1a6vDOSRPLc447sXh9RHwmJnQ4TRa9-J-/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Xem chi tiết một quyền: vào **Quản lý vai trò** › **Quyền (API)**, mở nhóm rồi bấm biểu tượng **chữ i** ở cột **Thao tác** của dòng quyền.

    ![Biểu tượng chữ i ở cột Thao tác của dòng quyền được khoanh](img/hd_61_nut_chi_tiet_quyen.png){ loading=lazy }

    Màn hình **Chi tiết quyền** mở ra, chia hai khối. Khối **Thông tin quyền** liệt kê **Code**, **Tên**, **Scope**, **Method**, **Pattern Path**, **Normalized Path**, **Trạng thái**, **Owner Only**, **Prefix**, **Mô tả**, **Ngày tạo** và **Ngày cập nhật**. Khối **Chức năng được phép truy cập** liệt kê các chức năng đang chứa quyền này.

    ![Màn hình Chi tiết quyền với khối Thông tin quyền và khối Chức năng được phép truy cập](img/hd_62_man_hinh_chi_tiet_quyen.png){ loading=lazy }

2. Xem chi tiết một chức năng: vào **Quản lý vai trò** › **Chức năng**, mở nhóm rồi bấm vào **tên chức năng** trên cây.

    ![Tên chức năng trên cây được khoanh](img/hd_63_mo_chi_tiet_chuc_nang.png){ loading=lazy }

    Màn hình **Chi tiết chức năng** mở ra: dải đầu ghi **Mã chức năng** và **Tên chức năng**, bên dưới là bảng **Danh sách API phân quyền** với các cột **Mã API**, **Tên API**, **API** và **Trạng thái**, kèm thanh phân trang và dòng ghi tổng số bản ghi.

    ![Màn hình Chi tiết chức năng với bảng Danh sách API phân quyền](img/hd_64_man_hinh_chi_tiet_chuc_nang.png){ loading=lazy }

3. Xem xong bấm **Đóng**.

## Kết quả

Bạn đọc được đầy đủ thông tin của quyền hoặc chức năng và danh sách liên kết của nó. Không có dữ liệu nào bị thay đổi.

!!! warning "Lưu ý"

    Ở màn hình **Chi tiết quyền**, giá trị **Ngày cập nhật** hiện đang lấy đúng bằng **Ngày tạo**. Đừng dùng con số này để kết luận quyền vừa được sửa hay chưa.


!!! warning "Lưu ý"

    Quyền có **Trạng thái** là **Inactive** nghĩa là đã bị vô hiệu hoá. Chức năng chứa quyền đó vẫn nhìn thấy quyền trong danh sách, nhưng người dùng thao tác vẫn bị chặn. Đây là nguyên nhân hay bị bỏ sót nhất khi đi tìm lỗi phân quyền.


!!! warning "Lưu ý"

    Trên màn hình **Quyền (API)**, bấm vào **tên quyền** mở màn hình sửa chứ không phải màn hình xem. Chỉ muốn tra cứu thì luôn dùng biểu tượng **chữ i**.


!!! tip "Mẹo"

    **Pattern Path** và **Normalized Path** ở màn hình chi tiết đều có nút chép nhanh. Khi báo lỗi phân quyền cho đội phát triển, chép nguyên hai giá trị này gửi kèm là đủ để họ tra ngay.



---

<p class="kw">Từ khóa tìm kiếm: chi tiết quyền, chi tiết chức năng, tra cứu quyền, danh sách API phân quyền</p>
