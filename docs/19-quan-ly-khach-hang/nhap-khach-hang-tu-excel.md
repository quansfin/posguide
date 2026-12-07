---
title: "Nhập khách hàng từ tệp Excel"
description: "Quản lý khách hàng – Nhập khách hàng từ tệp Excel"
---

# Nhập khách hàng từ tệp Excel

<span class="doc-code">Hướng dẫn 19.10 · Quản lý khách hàng</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bạn cần đưa nhiều khách hàng vào hệ thống cùng lúc, ví dụ chuyển danh sách khách đang quản lý trên sổ hoặc trên tệp bảng tính sang phần mềm. |
| **Trước khi bắt đầu** | Bạn cần quyền tạo khách hàng. Dữ liệu phải được điền đúng theo tệp mẫu của hệ thống; tệp nhập là **.xls** hoặc **.xlsx** và nhỏ hơn 30MB. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1waBJJc0cbG6886mm6zJ0i3IxVIj6MJ6Q/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1waBJJc0cbG6886mm6zJ0i3IxVIj6MJ6Q/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Ở màn hình **Quản lý khách hàng**, bấm **Nhập Excel** ở góc trên bên phải.

    ![Nút Nhập Excel ở góc trên bên phải màn hình danh sách](img/hd_35_nut_nhap_excel.png){ loading=lazy }

    Màn hình **Nhập khách hàng từ file excel** mở ra với hai tab: **Nhập file** và **Lịch sử nhập**.

    ![Màn hình Nhập khách hàng từ file excel](img/hd_36_man_hinh_nhap_excel.png){ loading=lazy }

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Tệp Excel** | Có | Kéo thả tệp vào vùng nét đứt hoặc bấm vào vùng đó để chọn tệp. Chỉ nhận **.xls**, **.xlsx**, dung lượng dưới 30MB, mỗi lần một tệp. |
| **Dừng lại khi có lỗi** | Không | Mặc định tắt. Bật thì hệ thống dừng ngay ở dòng lỗi đầu tiên; tắt thì hệ thống vẫn nhập các dòng hợp lệ và chỉ báo lỗi những dòng không hợp lệ. |
| **Khoảng thời gian** | Không | Bộ lọc ở tab **Lịch sử nhập**; ngày bắt đầu không được sau ngày kết thúc. |
| **Trạng thái** | Không | Bộ lọc ở tab **Lịch sử nhập**: Chờ xử lý, Khởi tạo, Đang xử lý, Thành công, Thất bại. |

*Bảng: Các trường của màn hình Nhập khách hàng từ file excel*{ .tbl-cap }

2. Bấm **Tải về file mẫu** ở góc trên bên phải rồi điền dữ liệu khách hàng vào tệp mẫu đó.

3. Kéo thả tệp đã điền vào vùng **Kéo thả hoặc bấm để chọn file**, hoặc bấm vào vùng đó để chọn tệp từ máy.

4. Tích **Dừng lại khi có lỗi** nếu bạn muốn hệ thống ngừng ngay khi gặp dòng sai.

    ![Nút Tải về file mẫu, vùng chọn tệp và ô Dừng lại khi có lỗi](img/hd_37_nhap_excel_cac_thao_tac.png){ loading=lazy }

5. Bấm **Xác nhận nhập**.

    ![Nút Xác nhận nhập ở đáy màn hình nhập tệp](img/hd_38_nut_xac_nhan_nhap.png){ loading=lazy }

6. Bấm tab **Lịch sử nhập** để theo dõi kết quả các lần nhập.

7. Bấm **Tải file lỗi** ở cột **Thao tác** của lần nhập có dòng lỗi để lấy tệp liệt kê những dòng chưa vào được.

    ![Tab Lịch sử nhập và nút Tải file lỗi](img/hd_39_lich_su_nhap_excel.png){ loading=lazy }

## Kết quả

Hệ thống xử lý tệp ở chế độ nền, hiển thị trạng thái đang xử lý rồi tự cập nhật. Xong việc, màn hình hiện "Import thành công" hoặc "Import thất bại" kèm tổng số dòng, số dòng thành công và số dòng thất bại. Các dòng hợp lệ đã thành hồ sơ khách hàng trên danh sách.

!!! warning "Lưu ý"

    Chưa chọn tệp mà bấm **Xác nhận nhập** thì hệ thống báo "Vui lòng chọn file excel" ngay dưới vùng chọn tệp và không gửi gì đi. Tệp sai định dạng bị loại khỏi danh sách chọn kèm thông báo "&lt;tên tệp&gt; không đúng định dạng file"; tệp từ 30MB trở lên bị từ chối kèm "&lt;tên tệp&gt; có kích thước quá lớn (tối đa 30MB)".


!!! warning "Lưu ý"

    Bật **Dừng lại khi có lỗi** thì các dòng **sau** dòng lỗi đầu tiên **không** được nhập, kể cả khi chúng hợp lệ. Muốn nhập được càng nhiều càng tốt rồi sửa phần lỗi sau thì để tắt.


!!! warning "Lưu ý"

    Đóng màn hình trong lúc hệ thống đang xử lý **không** làm hỏng lần nhập — tiến trình vẫn chạy ở chế độ nền. Mở lại tab **Lịch sử nhập** để xem kết quả.


!!! tip "Mẹo"

    Nút **Tải file lỗi** chỉ dùng được với lần nhập ở trạng thái **Thất bại**, hoặc **Thành công** nhưng còn dòng lỗi. Sửa đúng tệp lỗi đó rồi nhập lại thì không sinh khách trùng.


!!! tip "Mẹo"

    Sau khi xử lý xong, bấm **Import lại** để xoá kết quả và tệp cũ, quay về bước chọn tệp mà không phải đóng rồi mở lại màn hình.



---

<p class="kw">Từ khóa tìm kiếm: nhập khách hàng từ excel, import khách hàng, file mẫu khách hàng, dừng lại khi có lỗi, file lỗi</p>
