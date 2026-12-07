---
title: "Xuất danh sách khách hàng ra tệp Excel"
description: "Quản lý khách hàng – Xuất danh sách khách hàng ra tệp Excel"
---

# Xuất danh sách khách hàng ra tệp Excel

<span class="doc-code">Hướng dẫn 19.11 · Quản lý khách hàng</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bạn cần danh sách khách hàng dưới dạng tệp bảng tính để báo cáo, đối chiếu hoặc gửi cho đơn vị cấp trên. |
| **Trước khi bắt đầu** | Bạn cần quyền xem khách hàng. Tệp kết xuất lấy đúng bộ lọc đang áp dụng trên màn hình danh sách, nên hãy lọc trước rồi mới xuất — xem [Tra cứu và tìm kiếm khách hàng](../19-quan-ly-khach-hang/tra-cuu-khach-hang.md). |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/13IG8cFelHIE4UHEF3pmVU0bsNoQUoT3v/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/13IG8cFelHIE4UHEF3pmVU0bsNoQUoT3v/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Ở màn hình **Quản lý khách hàng**, đặt từ khoá và các bộ lọc đúng như danh sách bạn muốn xuất.

2. Bấm **Xuất Excel** ở góc trên bên phải.

    ![Nút Xuất Excel ở góc trên bên phải màn hình danh sách](img/hd_40_nut_xuat_excel.png){ loading=lazy }

    Màn hình **Xuất excel danh sách khách hàng** mở ra, gồm khối tạo yêu cầu ở trên và khối **Lịch sử xuất excel** ở dưới.

    ![Màn hình Xuất excel danh sách khách hàng](img/hd_41_man_hinh_xuat_excel.png){ loading=lazy }

3. Bấm **Xuất file excel** trong khối **Xuất dữ liệu theo bộ lọc hiện tại**.

4. Bấm **Cập nhật trạng thái** nếu dòng tệp vừa tạo còn ghi **Đang xử lý**.

5. Bấm **Tải xuống** ở cột **Hành động** khi tệp đã sẵn sàng.

    ![Nút Xuất file excel, Cập nhật trạng thái và Tải xuống](img/hd_42_xuat_excel_cac_thao_tac.png){ loading=lazy }

## Kết quả

Hệ thống báo "Đã tạo yêu cầu xuất dữ liệu" và thêm một dòng vào **Lịch sử xuất excel**. Khi tệp xong, cột **Hành động** hiện liên kết **Tải xuống** để bạn lấy tệp về máy.

!!! warning "Lưu ý"

    Tệp chỉ được lưu **trong vòng 7 ngày** — dòng chữ này ghi ngay trên bảng lịch sử. Quá 7 ngày, hệ thống không còn giữ tệp và bạn phải kết xuất lại.


!!! warning "Lưu ý"

    Hệ thống chưa xác định được điểm bán để kết xuất thì cảnh báo "Vui lòng chọn điểm bán trước khi xuất dữ liệu" và không tạo yêu cầu. Chọn điểm bán ở ô chọn cửa hàng trên thanh đầu trang rồi bấm lại.


!!! warning "Lưu ý"

    Bộ lọc trên màn hình danh sách quyết định nội dung tệp. Không có khách nào thoả bộ lọc thì hệ thống vẫn tạo tệp, nhưng tệp không có dòng dữ liệu nào.


!!! tip "Mẹo"

    Dòng nào ở cột **Hành động** ghi **Thất bại** thì lần kết xuất đó lỗi — bấm **Xuất file excel** lần nữa để tạo yêu cầu mới, không cần chờ.



---

<p class="kw">Từ khóa tìm kiếm: xuất excel khách hàng, kết xuất danh sách khách hàng, tải file khách hàng, lịch sử xuất excel</p>
