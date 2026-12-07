---
title: "Gán chức năng cho quyền"
description: "Quản lý phân quyền – Gán chức năng cho quyền"
---

# Gán chức năng cho quyền

<span class="doc-code">Hướng dẫn 31.9 · Quản lý phân quyền</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bạn vừa khai một quyền mới và cần đưa nó vào nhiều chức năng cùng lúc. Làm theo chiều này nhanh hơn việc mở từng chức năng rồi tìm lại quyền đó trong cây quyền. |
| **Trước khi bắt đầu** | Quyền và các chức năng đều đã tồn tại. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1Zsw0VgRrosNRBB7pDm7VAVpdnM4w_9n0/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1Zsw0VgRrosNRBB7pDm7VAVpdnM4w_9n0/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Quản lý vai trò** › **Quyền (API)**, mở nhóm chứa quyền rồi bấm biểu tượng **cái ghim** ở cột **Thao tác** của dòng quyền đó.

    ![Biểu tượng cái ghim ở cột Thao tác của dòng quyền được khoanh](img/hd_57_nut_gan_chuc_nang_quyen.png){ loading=lazy }

    Màn hình **Phân quyền chức năng** mở ra kèm tên quyền trên tiêu đề, hiển thị cây chức năng. Những chức năng đang chứa quyền này được tích sẵn. Phía trên cây có ô tìm kiếm và một ô lọc ba giá trị **Tất cả**, **Đã chọn**, **Chưa chọn**.

    ![Màn hình Phân quyền chức năng với cây chức năng và ô chọn](img/hd_58_man_hinh_phan_quyen_chuc_nang.png){ loading=lazy }

2. Tích ô chọn ở đầu dòng chức năng cần cấp quyền; bỏ tích những chức năng không còn dùng quyền này.

    ![Ô chọn ở đầu dòng chức năng trong cây được khoanh](img/hd_59_tich_chuc_nang_cho_quyen.png){ loading=lazy }

3. Bấm **Xác nhận** ở cuối màn hình.

    ![Nút Xác nhận ở cuối màn hình Phân quyền chức năng được khoanh](img/hd_60_xac_nhan_phan_quyen.png){ loading=lazy }

## Kết quả

Hệ thống báo **Phân quyền thành công** và đóng màn hình. Quyền này được thêm vào đúng những chức năng bạn vừa tích.

!!! warning "Lưu ý"

    Đây là cùng một dữ liệu với công việc [Gán quyền cho chức năng](../31-quan-ly-phan-quyen/gan-quyen-cho-chuc-nang.md), nhìn từ chiều ngược lại. Sửa ở một chiều thì chiều kia đổi theo.


!!! warning "Lưu ý"

    Mở màn hình rồi bấm **Xác nhận** mà không đổi gì thì hệ thống nhận ra danh sách chức năng không thay đổi và bỏ qua việc cập nhật, nhưng vẫn báo thành công.


!!! tip "Mẹo"

    Chọn **Đã chọn** ở ô lọc phía trên cây để chỉ xem những chức năng đang dùng quyền này — cách nhanh nhất để trả lời câu hỏi "xoá quyền này thì hỏng những chức năng nào".



---

<p class="kw">Từ khóa tìm kiếm: phân quyền chức năng, gán chức năng cho quyền, quyền này dùng ở đâu</p>
