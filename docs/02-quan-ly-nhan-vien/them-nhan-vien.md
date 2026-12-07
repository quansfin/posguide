---
title: "Thêm nhân viên mới"
description: "Quản lý nhân viên – Thêm nhân viên mới"
---

# Thêm nhân viên mới

<span class="doc-code">Hướng dẫn 02.2 · Quản lý nhân viên</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi có nhân viên mới cần được cấp tài khoản để làm việc trên hệ thống. |
| **Trước khi bắt đầu** | Bạn cần quyền thêm nhân viên. Chuẩn bị trước: mã nhân viên do đơn vị cấp, họ tên, số điện thoại, và biết nhân viên sẽ làm việc ở đơn vị nào với vai trò gì. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1Gerk0GpIBvliRz9N2elvc7470olfwxME/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1Gerk0GpIBvliRz9N2elvc7470olfwxME/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Ở màn hình danh sách nhân viên, bấm **Thêm mới** ở góc trên bên phải.

    ![Nút Thêm mới trên màn hình danh sách nhân viên](img/hd_05_nut_them_moi.png){ loading=lazy }

2. Màn hình **Thêm nhân viên** mở ra, chia làm ba cột thông tin và một mục **Vai trò** ở dưới cùng.

    ![Màn hình Thêm nhân viên](img/hd_06_man_hinh_them.png){ loading=lazy }

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Mã nhân viên** | Có | Mã do đơn vị cấp. **Không sửa được sau khi lưu** |
| **Tên đăng nhập** | Có | Từ 6 đến 50 ký tự, chỉ gồm chữ, số và các ký tự chấm, gạch dưới, gạch ngang. Không được chứa khoảng trắng. **Không sửa được sau khi lưu** |
| **Tên nhân viên** | Có | Họ và tên đầy đủ |
| **Ảnh đại diện** | Không | Ảnh vuông 320 x 320 điểm ảnh, định dạng JPEG hoặc JPG, tối đa 2 MB. Tải lên rồi cắt lại khung cho vừa |
| **Số điện thoại** | Có | Số di động Việt Nam. Sai định dạng thì hệ thống báo *Số điện thoại không hợp lệ* |
| **Căn cước công dân** | Không | Số căn cước công dân |
| **Ngày bắt đầu làm việc** | Không | Chọn từ lịch, định dạng ngày/tháng/năm |
| **Chi nhánh trả lương** | Không | Chọn trên cây tổ chức. Có thể khác đơn vị làm việc |
| **Giới tính** | Không | Chọn **Nam**, **Nữ** hoặc **Khác** |
| **Ngày sinh** | Không | Chọn từ lịch, định dạng ngày/tháng/năm |
| **Địa chỉ** | Không | Địa chỉ chi tiết nơi ở |
| **Chức danh** | Không | Chọn từ danh mục chức danh; chỉ hiện các chức danh đang hoạt động. Danh mục này do bạn tự quản lý — xem [Quản lý danh mục chức danh](../02-quan-ly-nhan-vien/quan-ly-chuc-danh.md) |
| **Vai trò** | Có | Ít nhất một dòng gồm đơn vị, vai trò và trạng thái. Xem bước 4 |

*Bảng: Các trường của màn hình Thêm nhân viên*{ .tbl-cap }

3. Nhập lần lượt các trường theo bảng trên, bắt đầu từ **Mã nhân viên**.

4. Ở mục **Vai trò** dưới cùng, bấm **+ Thêm vai trò và đơn vị quản lý** rồi khai ba ô trên một dòng.

    ![Mục Vai trò với nút Thêm vai trò và đơn vị quản lý](img/hd_07_them_vai_tro.png){ loading=lazy }

| Ô | Cách nhập |
|---|---|
| **Chọn đơn vị** | Đơn vị nhân viên sẽ làm việc, chọn trên cây tổ chức. Nếu bạn là người dùng cấp tỉnh, cấp xã hoặc cửa hàng trưởng, dòng đầu tiên được **điền sẵn đơn vị của bạn** |
| **Chọn vai trò** | **Chỉ chọn được sau khi đã chọn đơn vị.** Danh sách vai trò phụ thuộc cấp của đơn vị vừa chọn. Đổi lại đơn vị thì vai trò đã chọn **bị xoá**, phải chọn lại |
| **Chọn trạng thái** | **Đang làm** hoặc **Đã nghỉ**. Hệ thống điền sẵn **Đang làm** |

*Bảng: Ba ô của một dòng vai trò*{ .tbl-cap }

5. Nhân viên làm việc ở nhiều đơn vị thì bấm **+ Thêm vai trò và đơn vị quản lý** thêm lần nữa để khai dòng tiếp theo. Bấm **Xóa** ở cuối dòng để bỏ một dòng khai thừa.

6. Bấm **Lưu**.

    ![Nút Lưu trên màn hình Thêm nhân viên](img/hd_08_nut_luu.png){ loading=lazy }

!!! warning "Lưu ý"

    Mỗi nhân viên chỉ giữ **một vai trò trong cùng một đơn vị**. Khai hai dòng cùng một đơn vị thì hệ thống báo *Mỗi nhân viên chỉ được gán một vai trò trong cùng một đơn vị* và chưa lưu. Chưa khai dòng vai trò nào thì hệ thống báo *Vui lòng chọn vai trò nhân viên*.


## Kết quả

Hệ thống báo thêm thành công, màn hình đóng lại, và nhân viên mới xuất hiện trong danh sách với trạng thái tài khoản **Kích hoạt**.

!!! warning "Lưu ý"

    **Mã nhân viên** và **Tên đăng nhập** khoá lại ngay sau khi lưu, không sửa được nữa. Kiểm tra kỹ hai ô này trước khi bấm **Lưu** — sai thì phải khoá tài khoản rồi tạo tài khoản mới.


!!! tip "Mẹo"

    Chưa có chức danh phù hợp trong danh sách thì cứ để trống ô **Chức danh**, lưu nhân viên trước, rồi thêm chức danh sau và quay lại sửa. Chức danh chỉ để hiển thị, không ảnh hưởng quyền của nhân viên.



---

<p class="kw">Từ khóa tìm kiếm: thêm nhân viên, tạo nhân viên mới, khai báo nhân viên, cấp tài khoản nhân viên</p>
