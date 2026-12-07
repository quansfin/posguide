---
title: "Gán quyền cho chức năng"
description: "Quản lý phân quyền – Gán quyền cho chức năng"
---

# Gán quyền cho chức năng

<span class="doc-code">Hướng dẫn 31.6 · Quản lý phân quyền</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bạn vừa tạo một chức năng và cần chỉ định chức năng đó gồm những quyền nào, hoặc khi một chức năng đang thiếu quyền khiến người dùng bấm vào thì bị từ chối. |
| **Trước khi bắt đầu** | Chức năng và các quyền cần gán đều đã tồn tại. Bạn cần quyền **Cấu hình vai trò**. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1pinf1P4CJ_bt09-Blv_YQxnNUzsTl0Du/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1pinf1P4CJ_bt09-Blv_YQxnNUzsTl0Du/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Quản lý vai trò** › **Chức năng**, mở nhóm chứa chức năng cần cấu hình rồi bấm **Gán quyền** trên dòng chức năng đó.

    ![Nút Gán quyền trên dòng chức năng được khoanh](img/hd_38_nut_gan_quyen.png){ loading=lazy }

    Màn hình **Gán quyền chức năng** mở ra kèm tên chức năng trên tiêu đề, hiển thị cây nhóm quyền. Những quyền chức năng đang có được tích sẵn.

    ![Màn hình Gán quyền chức năng với cây nhóm quyền và ô chọn](img/hd_39_man_hinh_gan_quyen.png){ loading=lazy }

2. Tích ô chọn ở dòng nhóm quyền để lấy trọn nhóm — tích nhóm cấp trên cùng là lấy luôn quyền của mọi nhóm con — hoặc mở nhóm ra rồi tích từng quyền. Gõ tên vào ô tìm kiếm để lọc nhanh chức năng.

    ![Ô chọn ở đầu dòng nhóm quyền được khoanh](img/hd_40_tich_nhom_quyen.png){ loading=lazy }

3. Bấm **Xác nhận** ở cuối màn hình.

    ![Nút Xác nhận ở cuối màn hình Gán quyền chức năng được khoanh](img/hd_41_xac_nhan_gan_quyen.png){ loading=lazy }

## Kết quả

Hệ thống báo **Gán quyền thành công** và đóng màn hình. Danh sách quyền của chức năng được ghi đè bằng đúng những gì bạn vừa tích, và nhánh cây chứa chức năng đó tự nạp lại.

!!! warning "Lưu ý"

    Danh sách quyền của một nhóm **chỉ nạp khi bạn mở nhóm**. Nhưng tích thẳng vào ô chọn của dòng nhóm thì hệ thống tự nạp rồi chọn hết quyền trong nhóm — kể cả những quyền bạn chưa nhìn thấy. Nhóm lớn thì nên mở ra xem trước khi tích cả nhóm.


!!! warning "Lưu ý"

    Danh sách được **ghi đè**. Bỏ tích một quyền là gỡ quyền đó khỏi chức năng, và mọi vai trò đang có chức năng này đều mất theo.


!!! warning "Lưu ý"

    Nếu bạn mở màn hình rồi bấm **Xác nhận** mà không đổi gì, hệ thống nhận ra danh sách quyền không thay đổi và **bỏ qua việc cập nhật** — vẫn báo thành công. Đây là hành vi đúng, không phải lưu hụt.


!!! warning "Lưu ý"

    Màn hình này chỉ đụng tới danh sách **quyền**. Danh sách vai trò đang gắn với chức năng được giữ nguyên.


!!! tip "Mẹo"

    Ô tìm kiếm phía trên cây tìm được theo tên, mã, đường dẫn và tiền tố của quyền. Khi cần gom mọi quyền của một nghiệp vụ, gõ tiền tố đường dẫn là ra nhanh nhất.


!!! tip "Mẹo"

    Tích **Chỉ hiển thị mục đã chọn** trên thanh phía trên cây để soát lại đúng những quyền sắp lưu; con số **Đã chọn** bên cạnh cho bạn biết chức năng này đang gồm bao nhiêu quyền.



---

<p class="kw">Từ khóa tìm kiếm: gán quyền, quyền của chức năng, ghép quyền, chức năng gồm những quyền nào</p>
