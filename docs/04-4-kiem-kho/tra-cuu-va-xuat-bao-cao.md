---
title: "Tra cứu phiên và xuất báo cáo chênh lệch kiểm kho"
description: "Kiểm kho – Tra cứu phiên và xuất báo cáo chênh lệch kiểm kho"
---

# Tra cứu phiên và xuất báo cáo chênh lệch kiểm kho

<span class="doc-code">Hướng dẫn 04.4.5 · Kiểm kho</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần đối chiếu lại kết quả một đợt kiểm đã chốt, làm biên bản kiểm kê, hoặc gửi số liệu chênh lệch cho kế toán. |
| **Trước khi bắt đầu** | Bạn cần quyền xem thông tin kiểm kho. Phiên cần tra đã tồn tại; muốn xuất báo cáo chênh lệch thì phiên phải đã chốt và có phiếu kiểm kho gộp. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1VFk5AqQduD5nb5ugtuustckJfh0y3JSG/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1VFk5AqQduD5nb5ugtuustckJfh0y3JSG/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Kho hàng** › **Kiểm kho**, đặt bộ lọc: chọn kho hoặc điểm bán, gõ mã vào ô **Tìm kiếm theo mã**, chọn **Trạng thái** (**Đang mở**, **Đã chốt** hoặc **Đã hủy** với phiên kiểm; **Nháp** hoặc **Đã áp dụng** với phiếu kiểm) và khoảng thời gian.

    ![Lọc danh sách phiên kiểm kho](img/hd_22_loc_danh_sach_phien.png){ loading=lazy }

2. Mở thẻ **Phiếu kiểm kho** khi muốn tra theo từng phiếu thay vì theo phiên.

    ![Thẻ Phiếu kiểm kho](img/hd_23_the_phieu_kiem.png){ loading=lazy }

3. Bấm **Xem** ở cột **Hành động** để mở phiên.

4. Ở phiên đã chốt, mở thẻ **Phiếu kiểm kho gộp** để xem kết quả cuối cùng đã áp vào tồn kho, hoặc thẻ **Phiếu kiểm kho** để xem số đếm của từng nhân viên.

    ![Thẻ Phiếu kiểm kho gộp của phiên đã chốt](img/hd_24_phieu_gop.png){ loading=lazy }

5. Bấm **Xuất excel chênh lệch** ở thanh dưới cùng để tải báo cáo chênh lệch của phiên.

    ![Nút Xuất excel chênh lệch](img/hd_25_nut_xuat_excel.png){ loading=lazy }

## Kết quả

Tệp Excel chênh lệch của phiên được tải về máy, gồm các dòng đã kiểm kèm tồn hệ thống, tồn thực tế, số lượng và giá trị chênh lệch. Bạn cũng xem lại được toàn bộ phiếu kiểm của từng nhân viên trong phiên.

!!! warning "Lưu ý"

    Nút **Xuất excel chênh lệch** chỉ hiện với phiên **đã chốt** và có phiếu kiểm kho gộp. Phiên đang mở chưa có số liệu tổng hợp để xuất.


!!! warning "Lưu ý"

    Thiếu quyền xem lịch sử kho của điểm bán thì hệ thống từ chối xuất báo cáo, dù bạn mở được phiên.


!!! tip "Mẹo"

    Phiếu kiểm không có dòng nào thì tệp xuất ra chỉ có hàng tiêu đề — kiểm lại xem có phải bạn đang xuất đúng phiên cần lấy.



---

<p class="kw">Từ khóa tìm kiếm: xuất excel chênh lệch, báo cáo kiểm kho, tra cứu phiên kiểm kho, phiếu kiểm kho gộp</p>
