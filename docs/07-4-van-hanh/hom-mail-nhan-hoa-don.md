---
title: "Khai báo và kiểm tra hòm mail nhận hoá đơn nhà cung cấp"
description: "Cấu hình vận hành – Khai báo và kiểm tra hòm mail nhận hoá đơn nhà cung cấp"
---

# Khai báo và kiểm tra hòm mail nhận hoá đơn nhà cung cấp

<span class="doc-code">Hướng dẫn 07.4.4 · Cấu hình vận hành</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần khai báo hộp thư để hệ thống tự động lấy hoá đơn do nhà cung cấp gửi tới, hoặc khi hoá đơn không tự về và phải kiểm tra xem hòm mail có còn kết nối được không. |
| **Trước khi bắt đầu** | Bạn phải thuộc cấp Tổng công ty hoặc Bưu điện tỉnh. Hộp thư phải được nhà cung cấp dịch vụ thư cho phép truy cập từ bên ngoài. Chuẩn bị sẵn địa chỉ thư, mật khẩu ứng dụng, tên máy chủ và cổng kết nối. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1rex0N8he_0_QZn4Nb4ZdOdhnHOSApTj_/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1rex0N8he_0_QZn4Nb4ZdOdhnHOSApTj_/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Cấu hình** rồi chọn nhóm **Hòm mail nhận hoá đơn** trong danh sách bên trái.

2. Xem bảng **Hòm mail nhận hoá đơn NCC**. Bảng có các cột sau:

    | Cột | Ý nghĩa |
    |---|---|
    | **Đơn vị** | Mã đơn vị kèm nhãn cấp: **Tổng công ty** hoặc **Bưu điện tỉnh** |
    | **Email (username)** | Địa chỉ thư dùng để đăng nhập hòm mail |
    | **Máy chủ** | Ghép từ máy chủ, cổng và giao thức, ví dụ *imap.example.com:993 (imaps)* |
    | **Mật khẩu** | Nhãn **Đã đặt** hoặc **Chưa đặt**; hệ thống không hiển thị mật khẩu thật |
    | **Đọc từ** | Mốc thời gian bắt đầu đọc thư |
    | **Trạng thái** | **Bật** hoặc **Tắt** |
    | **Poll gần nhất** | Lần hệ thống kiểm tra thư gần nhất; đưa chuột vào để xem lỗi gần nhất nếu có |
    | **Hành động** | Chứa nút **Sửa**, **Kiểm tra** và **Xoá** |

    *Bảng: Các cột của bảng Hòm mail nhận hoá đơn NCC*{ .tbl-cap }

3. Bấm **Thêm hòm mail** ở góc trên bên phải bảng.

    ![Nút Thêm hòm mail được khoanh](img/hd_60_danh_sach_hom_mail.png){ loading=lazy }

    Màn hình **Thêm hòm mail** mở ra với các trường sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Cấp đơn vị** | Có | Chọn **Tổng công ty** hoặc **Bưu điện tỉnh**. Người dùng cấp tỉnh không sửa được ô này. Bỏ trống thì báo *"Chọn cấp đơn vị"*. |
    | **Tỉnh** | Có điều kiện | Chỉ hiện với người dùng cấp Tổng công ty khi chọn cấp **Bưu điện tỉnh**. Bỏ trống thì báo *"Chọn tỉnh"*. |
    | **Đơn vị (mã)** | Không | Chỉ đọc, hiển thị mã đơn vị của bạn trong các trường hợp còn lại. |
    | **Email (username)** | Có | Địa chỉ thư dùng đăng nhập hòm mail. Bỏ trống thì báo *"Nhập email hòm mail"*. |
    | **Mật khẩu / App Password** | Có điều kiện | Bắt buộc khi thêm mới. Khi sửa, nhãn đổi thành **Mật khẩu (để trống = giữ nguyên)** — để trống nghĩa là giữ mật khẩu cũ. Bỏ trống lúc thêm mới thì báo *"Nhập mật khẩu"*. |
    | **Host IMAP** | Có | Tên máy chủ thư, ví dụ *imap.gmail.com*. Bỏ trống thì báo *"Nhập host"*. |
    | **Port** | Có | Cổng kết nối, mặc định **993**. Bỏ trống thì báo *"Port"*. |
    | **Giao thức** | Không | Chọn **imaps (SSL/993)** hoặc **imap (STARTTLS/143)**. Mặc định là **imaps (SSL/993)**. |
    | **STARTTLS** | Không | Công tắc, dùng khi kết nối theo giao thức **imap**. Mặc định tắt. |
    | **SSL trust** | Không | Dùng cho máy chủ nội bộ có chứng thư tự ký; để trống với dịch vụ thư công cộng. |
    | **Folder hộp thư** | Không | Thư mục chứa thư cần đọc, mặc định **INBOX**. |
    | **Folder đã xử lý** | Không | Để trống nghĩa là chỉ đánh dấu thư đã đọc, không chuyển thư mục. |
    | **Chỉ đọc thư từ thời điểm** | Không | Bỏ qua thư cũ hơn mốc này; để trống nghĩa là đọc tất cả. |
    | **Kích hoạt** | Không | Công tắc quyết định hệ thống có kiểm tra hòm mail này định kỳ hay không. Mặc định bật. |

    *Bảng: Các trường của màn hình Thêm hòm mail*{ .tbl-cap }

4. Chọn giá trị ở ô **Cấp đơn vị** và ô **Tỉnh** nếu có, rồi nhập nội dung vào ô **Email (username)**, ô **Mật khẩu / App Password** và ô **Host IMAP**.

    ![Ô Email (username), ô Mật khẩu và ô Host IMAP được khoanh](img/hd_62_them_hom_mail.png){ loading=lazy }

5. Điền nốt **Port**, **Giao thức**, các ô thư mục và mốc thời gian đọc thư, rồi bấm **Lưu**.

6. Bấm **Kiểm tra** ở cột **Hành động** của dòng vừa thêm để thử kết nối tới hòm mail.

    ![Nút Sửa, nút Kiểm tra và nút Xoá ở cột Hành động được khoanh](img/hd_61_hom_mail_hanh_dong.png){ loading=lazy }

7. Sửa một hòm mail thì bấm **Sửa** ở dòng đó. Xoá thì bấm **Xoá** và xác nhận ở màn hình **Xoá hòm mail?**.

## Kết quả

Hệ thống báo *"Thêm hòm mail thành công"* hoặc *"Cập nhật hòm mail thành công"*, đóng màn hình khai báo và làm mới bảng. Thao tác kiểm tra báo *"Kết nối IMAP thành công"* nếu kết nối được, ngược lại báo *"Kết nối thất bại"* kèm nguyên nhân. Hệ thống định kỳ kiểm tra hòm mail đang bật và lấy về hoá đơn do nhà cung cấp gửi tới đơn vị tương ứng.

!!! warning "Lưu ý"

    **Sửa hòm mail thì ô mật khẩu luôn để trống.** Để trống nghĩa là giữ nguyên mật khẩu cũ, không phải xoá mật khẩu. Chỉ nhập khi thực sự muốn đổi.


!!! warning "Lưu ý"

    Hầu hết dịch vụ thư công cộng **không** cho đăng nhập bằng mật khẩu thường của tài khoản. Phải tạo **mật khẩu ứng dụng** riêng trong phần bảo mật của hòm thư rồi nhập mật khẩu đó vào đây.


!!! warning "Lưu ý"

    Cột **Poll gần nhất** hiển thị **màu đỏ** khi lần kiểm tra thư gần nhất bị lỗi. Đưa chuột vào ô đó để đọc nguyên nhân — đây là chỗ đầu tiên cần xem khi hoá đơn nhà cung cấp không tự về.


!!! warning "Lưu ý"

    Người dùng cấp Bưu điện tỉnh chỉ thấy và chỉ thao tác được hòm mail của đơn vị mình. Thao tác lên hòm mail của đơn vị khác bị từ chối với thông báo *"Cấu hình không thuộc quyền quản lý của đơn vị"*.


!!! warning "Lưu ý"

    Ô **Folder đã xử lý** để trống nghĩa là hệ thống chỉ **đánh dấu thư đã đọc**, thư vẫn nằm trong hộp thư đến. Khai một thư mục vào ô này thì thư được chuyển sang thư mục đó sau khi xử lý xong — hộp thư đến gọn hơn nhưng phải tạo sẵn thư mục trên hòm thư.


!!! tip "Mẹo"

    Khai xong luôn bấm **Kiểm tra** ngay, đừng đợi tới chu kỳ tự động. Sai mật khẩu hay sai máy chủ thì biết trong vài giây, không phải chờ tới lúc nhà cung cấp báo hoá đơn không về.


!!! tip "Mẹo"

    Đặt mốc ở ô **Chỉ đọc thư từ thời điểm** khi khai một hòm thư đã dùng lâu — nếu không hệ thống sẽ quét lại toàn bộ thư cũ trong hộp.



---

<p class="kw">Từ khóa tìm kiếm: hòm mail, nhận hoá đơn, IMAP, hộp thư hoá đơn, kiểm tra kết nối mail</p>
