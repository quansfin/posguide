---
title: "Mở màn hình lịch sử và đọc hiểu bảng kết quả"
description: "Lịch sử thao tác người dùng – Mở màn hình lịch sử và đọc hiểu bảng kết quả"
---

# Mở màn hình lịch sử và đọc hiểu bảng kết quả

<span class="doc-code">Hướng dẫn 33.1 · Lịch sử thao tác người dùng</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Bạn muốn xem lại các thao tác thay đổi dữ liệu vừa phát sinh trong phạm vi đơn vị mình quản lý — kiểm tra định kỳ, hoặc bắt đầu lần tra soát khi nghi ngờ có ai đó vừa sửa dữ liệu. |
| **Trước khi bắt đầu** | Đã đăng nhập và có quyền mở màn hình lịch sử thao tác. Không cần chuẩn bị dữ liệu gì; hệ thống tự ghi lại thao tác của người dùng. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1lODhrkkTvjXZ9OCyZmEVLqlmHxhZG-yU/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1lODhrkkTvjXZ9OCyZmEVLqlmHxhZG-yU/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào menu **Vận hành** rồi bấm mục **Lịch sử người dùng**.

    ![Mục Lịch sử người dùng trong menu Vận hành được khoanh](img/hd_01_menu.png){ loading=lazy }

2. Đọc bảng kết quả. Mỗi dòng là một lần ai đó thay đổi dữ liệu; dòng trên cùng là thao tác mới nhất.

    ![Màn hình lịch sử thao tác người dùng với hàng bộ lọc và bảng kết quả](img/hd_02_man_hinh_chinh.png){ loading=lazy }

    | Cột | Cho bạn biết |
    |---|---|
    | **STT** | Số thứ tự dòng, đánh lại từ đầu mỗi trang |
    | **Nhóm nghiệp vụ** | Dữ liệu thuộc lĩnh vực nào bị đổi, ví dụ Bảng giá sản phẩm, Đơn vị tổ chức |
    | **Đối tượng** | Bản ghi cụ thể bị thay đổi, ví dụ mã sản phẩm hay tên đơn vị |
    | **Hành động** | Việc đã làm, hiển thị dạng nhãn màu để nhận ra nhanh trong danh sách dài |
    | **Người thao tác** | Tên nhân viên đã thay đổi, mã nhân viên ở dòng dưới cỡ nhỏ |
    | **Vai trò** | Vai trò của người đó tại thời điểm thao tác |
    | **Đơn vị** | Đơn vị của người thao tác tại thời điểm thao tác |
    | **IP** | Địa chỉ mạng của máy đã dùng để thao tác |
    | **Thời gian** | Thời điểm thao tác, dạng ngày/tháng/năm giờ:phút:giây |

    *Bảng: Ý nghĩa các cột của bảng lịch sử thao tác*{ .tbl-cap }

3. Xem hết trang thì bấm số trang ở thanh phân trang phía dưới bảng, hoặc đổi ô **20 / trang** sang số dòng lớn hơn.

    ![Thanh phân trang phía dưới bảng lịch sử thao tác được khoanh](img/hd_03_phan_trang.png){ loading=lazy }

## Kết quả

Bạn có trước mắt danh sách các thao tác đã thay đổi dữ liệu, mới nhất trước, đủ để nhận ra ngay thao tác nào đáng chú ý và chuyển sang bước lọc hoặc xem chi tiết.

!!! warning "Lưu ý"

    Danh sách chỉ hiện thao tác của **đơn vị bạn và các đơn vị trực thuộc**; cấp Tổng công ty thì thấy toàn chuỗi. Không tìm thấy một thao tác mà bạn biết chắc đã xảy ra thì nhiều khả năng người thao tác thuộc đơn vị ngoài phạm vi của bạn, chứ không phải hệ thống bỏ sót.


!!! warning "Lưu ý"

    Bản ghi được chuyển về nơi lưu trữ theo cơ chế nền, nên một thao tác vừa xảy ra có thể xuất hiện chậm hơn vài giây. Vừa sửa xong mà chưa thấy dòng tương ứng thì chờ một lát rồi mở lại màn hình.


!!! warning "Lưu ý"

    Ô **Vai trò**, **Đơn vị** hoặc tên người thao tác hiển thị dấu `---` nghĩa là đối tượng đó đã bị xoá khỏi danh mục sau khi thao tác diễn ra. Bản ghi vẫn nguyên vẹn, chỉ phần tên không tra lại được; mã nhân viên ở dòng dưới vẫn giúp bạn nhận ra người thao tác.


!!! tip "Mẹo"

    Màu nhãn ở cột **Hành động** cố định theo loại việc: xanh lá là Thêm mới, xanh dương là Cập nhật, đỏ là Xóa. Quét màu đỏ trước là cách nhanh nhất để phát hiện thao tác xoá dữ liệu trong một danh sách dài.



---

<p class="kw">Từ khóa tìm kiếm: lịch sử thao tác, nhật ký, ai đã sửa, audit, vết thao tác, người thao tác</p>
