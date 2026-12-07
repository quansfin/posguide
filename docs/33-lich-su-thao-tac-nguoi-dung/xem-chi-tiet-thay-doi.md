---
title: "Xem chi tiết một thao tác và đối chiếu thuộc tính đã đổi"
description: "Lịch sử thao tác người dùng – Xem chi tiết một thao tác và đối chiếu thuộc tính đã đổi"
---

# Xem chi tiết một thao tác và đối chiếu thuộc tính đã đổi

<span class="doc-code">Hướng dẫn 33.3 · Lịch sử thao tác người dùng</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Bạn đã tìm ra dòng cần soi trong danh sách và muốn biết chính xác thao tác đó đã đổi những gì — thuộc tính nào, từ giá trị nào sang giá trị nào. |
| **Trước khi bắt đầu** | Đang xem danh sách lịch sử thao tác và đã xác định được dòng cần kiểm tra. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1zNIgd_lMB1YbhsbWI6ZUMUfgsOVrh9wc/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1zNIgd_lMB1YbhsbWI6ZUMUfgsOVrh9wc/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Bấm biểu tượng **Xem chi tiết** ở cột **Hành động** cuối dòng cần soi.

    ![Biểu tượng Xem chi tiết ở cuối dòng đầu tiên của bảng được khoanh](img/hd_10_nut_xem_chi_tiet.png){ loading=lazy }

2. Đọc khối **Thông tin chung** ở đầu màn hình **Chi tiết lịch sử thao tác** để xác nhận đúng thao tác cần tìm.

    ![Khối Thông tin chung trên màn hình chi tiết lịch sử thao tác](img/hd_11_thong_tin_chung.png){ loading=lazy }

    | Trường | Ý nghĩa |
    |---|---|
    | **Nhóm nghiệp vụ** | Lĩnh vực dữ liệu bị tác động |
    | **Hành động** | Việc đã làm, hiển thị nhãn màu giống ở danh sách |
    | **Người thao tác** | Tên nhân viên, mã nhân viên trong ngoặc cỡ nhỏ |
    | **Vai trò** | Vai trò của người đó tại thời điểm thao tác |
    | **Đơn vị** | Đơn vị của người thao tác tại thời điểm thao tác |
    | **IP Address** | Địa chỉ mạng của máy đã dùng |
    | **Thời gian** | Thời điểm thực hiện thao tác |
    | **Mã đối tượng** | Mã của bản ghi bị tác động, thường kèm luôn tên; hiển thị trên nền xám để dễ chọn và sao chép |

    *Bảng: Các trường của khối Thông tin chung*{ .tbl-cap }

3. Đọc bảng ở thẻ **So sánh thuộc tính** — thẻ này mở sẵn. Mỗi dòng là một thuộc tính đã đổi: tên thuộc tính theo nghiệp vụ ở trên, tên kỹ thuật gốc ở dòng dưới cỡ nhỏ; giá trị cũ hiển thị chữ đỏ, giá trị mới chữ xanh in đậm.

    ![Bảng So sánh thuộc tính với các cột Thuộc tính, Giá trị cũ, Giá trị mới](img/hd_12_bang_so_sanh.png){ loading=lazy }

4. Xem xong thì bấm dấu nhân ở góc trên bên trái để đóng và quay lại danh sách.

## Kết quả

Bạn biết chính xác thao tác đó đã đổi những thuộc tính nào và nội dung trước – sau của từng thuộc tính, đủ cơ sở để kết luận thay đổi là đúng hay sai.

!!! warning "Lưu ý"

    Bảng so sánh **chỉ liệt kê thuộc tính đã đổi**; thuộc tính giữ nguyên không xuất hiện. Không thấy một thuộc tính trong bảng nghĩa là thao tác đó không chạm tới nó.


!!! warning "Lưu ý"

    Bảng hiện dòng **Không phát hiện thay đổi thuộc tính hoặc dữ liệu trống** khi bản ghi không có nội dung so sánh. Hai trường hợp thường gặp: người thao tác bấm lưu mà không sửa gì, hoặc thao tác thuộc loại **Kích hoạt** và **Ngừng kích hoạt** — loại này chỉ lưu phần dữ liệu sau thay đổi. Với thao tác **Thêm mới**, cột **Giá trị cũ** để trống là đúng, vì trước đó chưa có gì.


!!! warning "Lưu ý"

    Ô hiển thị dấu `--` nghĩa là giá trị **trống**, khác hẳn giá trị bằng **0** hay chuỗi rỗng — đừng đọc nhầm hai thứ này khi đối chiếu số tiền hay số lượng.


!!! tip "Mẹo"

    Đóng màn hình chi tiết thì bộ lọc và trang bạn đang xem được giữ nguyên, nên có thể mở lần lượt nhiều dòng trong cùng một kết quả lọc mà không phải đặt lại điều kiện.



---

<p class="kw">Từ khóa tìm kiếm: chi tiết lịch sử, so sánh thuộc tính, giá trị cũ, giá trị mới, đổi gì, sửa gì</p>
