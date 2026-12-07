---
title: "Sửa thông tin nhân viên"
description: "Quản lý nhân viên – Sửa thông tin nhân viên"
---

# Sửa thông tin nhân viên

<span class="doc-code">Hướng dẫn 02.4 · Quản lý nhân viên</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi thông tin nhân viên thay đổi — đổi số điện thoại, đổi chức danh, hoặc cần thêm một phân công ở đơn vị mới. |
| **Trước khi bắt đầu** | Bạn cần quyền sửa nhân viên. Mở màn hình chi tiết của nhân viên đó trước — xem [Xem chi tiết hồ sơ nhân viên](../02-quan-ly-nhan-vien/xem-chi-tiet.md). |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1veJfp3ot686JYV0hOiJaYAySyJ5lRh27/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1veJfp3ot686JYV0hOiJaYAySyJ5lRh27/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Ở màn hình chi tiết nhân viên, bấm **Chỉnh sửa** ở góc trên bên phải.

    ![Nút Chỉnh sửa trên màn hình chi tiết nhân viên](img/hd_12_nut_chinh_sua.png){ loading=lazy }

2. Màn hình **Chỉnh sửa nhân viên** mở ra với thông tin đã điền sẵn. Các trường giống hệt màn hình thêm mới — xem bảng trường ở [Thêm nhân viên mới](../02-quan-ly-nhan-vien/them-nhan-vien.md) — trừ hai điểm khác biệt dưới đây.

    ![Màn hình Chỉnh sửa nhân viên](img/hd_13_man_hinh_sua.png){ loading=lazy }

| Trường | Ở màn hình sửa |
|---|---|
| **Mã nhân viên** | **Không sửa được**, ô bị làm mờ |
| **Tên đăng nhập** | **Không sửa được**, ô bị làm mờ |
| **Chức danh** | Chức danh đang gán vẫn nằm trong danh sách chọn kể cả khi đã ngừng hoạt động. Xoá trắng ô này rồi lưu thì nhân viên được bỏ chức danh |
| **Số điện thoại**, **Căn cước công dân** | Hệ thống chỉ hiện dạng che bớt chữ số, ví dụ *09\*\*\*\*\*567*, kèm nút **Thay đổi**. Không bấm thì giá trị cũ được giữ nguyên. Bấm **Thay đổi** thì hiện ô trống để nhập số mới; đổi ý thì bấm **Giữ giá trị cũ** |
| **Chi nhánh trả lương** | Xoá trắng ô này rồi lưu thì nhân viên được bỏ chi nhánh trả lương |

*Bảng: Những trường khác biệt ở màn hình Chỉnh sửa nhân viên*{ .tbl-cap }

3. Sửa các trường cần thay đổi.

4. Cần phân công nhân viên thêm ở một đơn vị nữa thì bấm **+ Thêm vai trò và đơn vị quản lý** rồi khai dòng mới.

    ![Nút Thêm vai trò và đơn vị quản lý ở màn hình sửa](img/hd_14_them_vai_tro_sua.png){ loading=lazy }

5. Bấm **Lưu**.

## Kết quả

Hệ thống báo cập nhật thành công, màn hình đóng lại và thông tin mới hiện ngay trên màn hình chi tiết. Quyền của nhân viên tại các đơn vị liên quan được làm mới ngay.

!!! danger "Quan trọng"

    Trạng thái tài khoản **tự đổi theo** các dòng vai trò, bạn không đặt tay được:

    - Còn **ít nhất một** dòng ở trạng thái **Đang làm** → tài khoản vẫn **Kích hoạt**.
    - **Toàn bộ** dòng chuyển sang **Đã nghỉ** → hệ thống tự chuyển nhân viên sang **Đã nghỉ**, ngừng mọi phân công và **thu hồi phiên đăng nhập đang mở**. Nhân viên bị đăng xuất ngay lập tức.

    Vì vậy đổi dòng cuối cùng sang **Đã nghỉ** có hậu quả ngang với khoá tài khoản — cân nhắc trước khi lưu.


!!! warning "Lưu ý"

    Các dòng vai trò **đã có từ trước** không xoá được — nút **Xóa** ở những dòng đó bị làm mờ. Muốn dừng một phân công cũ thì đổi ô trạng thái của dòng đó thành **Đã nghỉ**, hoặc dùng chức năng điều chuyển — xem [Điều chuyển nhân viên sang đơn vị khác](../02-quan-ly-nhan-vien/dieu-chuyen.md).



---

<p class="kw">Từ khóa tìm kiếm: sửa nhân viên, cập nhật thông tin nhân viên, đổi chức danh, thêm vai trò cho nhân viên</p>
