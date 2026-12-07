---
title: "Tra cứu danh sách phiếu nhập kho và phiếu xuất kho"
description: "Nhập, xuất và chuyển kho – Tra cứu danh sách phiếu nhập kho và phiếu xuất kho"
---

# Tra cứu danh sách phiếu nhập kho và phiếu xuất kho

<span class="doc-code">Hướng dẫn 04.3.1 · Nhập, xuất và chuyển kho</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần tìm lại một phiếu đã lập, kiểm xem hàng của một nhà cung cấp đã nhập chưa, hoặc xem trong kỳ đã nhập, xuất bao nhiêu và từ nguồn nào. |
| **Trước khi bắt đầu** | Bạn cần quyền xem phiếu nhập kho hoặc phiếu xuất kho. Người ở cấp trên điểm bán cần biết điểm bán muốn tra. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/12onUJ3YGz0FNWETA9eagJMZ6UYCZ2N_J/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/12onUJ3YGz0FNWETA9eagJMZ6UYCZ2N_J/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Kho hàng** › **Xuất nhập kho**.

    ![Màn hình Lịch sử xuất nhập kho](img/hd_01_man_hinh_xuat_nhap.png){ loading=lazy }

2. Chọn thẻ **Phiếu nhập kho** hoặc **Phiếu xuất kho**.

    ![Chọn thẻ Phiếu xuất kho](img/hd_03_the_phieu_xuat.png){ loading=lazy }

3. Nếu bạn ở cấp trên điểm bán: chọn điểm bán hoặc kho ở ô **Chọn điểm bán / kho** đầu dải bộ lọc.

    ![Chọn điểm bán hoặc kho cần tra](img/hd_04_chon_diem_ban.png){ loading=lazy }

4. Đặt các điều kiện lọc theo bảng dưới.

| Ô lọc | Cách dùng |
|---|---|
| **Chọn điểm bán / kho** | Chỉ hiện với cấp trên điểm bán. Chưa chọn thì nội dung thẻ chưa được nạp. |
| **Tìm kiếm theo mã** | Gõ mã hoá đơn hoặc mã chứng từ của phiếu. |
| **Nguồn nhập/ xuất** | Lọc theo **đối tượng** đối ứng: nhà cung cấp, khách hàng, nhân viên, nội bộ. Chọn xong hệ thống hiện thêm ô để chọn đúng đối tượng đó. |
| **Phân loại phiếu nhập** hoặc **Phân loại phiếu xuất** | Lọc theo **nghiệp vụ** sinh ra phiếu, tức đúng giá trị ở cột **Lý do nhập** hoặc **Lý do xuất**. Ô này đổi theo thẻ đang mở. |
| Ô phân loại sản phẩm | Giới hạn theo nhóm sản phẩm. |
| Ô chọn kỳ | Khoảng thời gian xem, mặc định 30 ngày gần nhất. |

*Bảng: Các ô lọc trên màn hình Lịch sử xuất nhập kho*{ .tbl-cap }

5. Đọc khối thống kê phía trên bảng: tổng số lượng, tổng giá trị, số phiếu và tỉ trọng theo từng nguồn của kỳ đang lọc.

    ![Khối thống kê theo nguồn nhập](img/hd_05_thong_ke_nguon.png){ loading=lazy }

6. Đọc bảng danh sách. Cột **Trạng thái** cho biết phiếu ở bước nào: **Nháp**, **Đã hoàn thành**, **Đã huỷ**, **Đã xóa**.

7. Bấm vào mã phiếu ở cột **Mã HĐ / CT**, hoặc bấm **Chi tiết** ở cột **Hành động**, để mở chi tiết phiếu.

    ![Mở chi tiết một phiếu từ danh sách](img/hd_06_mo_chi_tiet.png){ loading=lazy }

## Kết quả

Danh sách hiển thị đúng các phiếu thuộc phạm vi, kỳ và điều kiện lọc bạn đặt; khối thống kê phía trên được tính lại theo cùng điều kiện đó.

!!! warning "Lưu ý"

    Ô **Phân loại phiếu nhập** và **Phân loại phiếu xuất** có hai danh sách giá trị **khác nhau**, nhưng giá trị đã chọn vẫn được giữ khi bạn đổi thẻ. Vì vậy sau khi chuyển thẻ mà danh sách trống, hãy xoá lựa chọn phân loại rồi chọn lại giá trị của thẻ mới.


!!! warning "Lưu ý"

    Ô **Nguồn nhập/ xuất** và ô **Phân loại phiếu** lọc theo hai chiều khác nhau: một cái theo đối tượng đối ứng, một cái theo nghiệp vụ. Đặt cả hai cùng lúc mà không khớp nhau thì danh sách rỗng dù phiếu vẫn tồn tại.


!!! warning "Lưu ý"

    Khối thống kê chỉ tính **phiếu đã ghi sổ**. Phiếu nháp và phiếu đã huỷ không được cộng vào, nên tổng ở đây thường nhỏ hơn số dòng bạn nhìn thấy trong bảng.


!!! tip "Mẹo"

    Thẻ **Phiếu xuất kho** gồm cả phiếu xuất kho và phiếu trả hàng. Muốn tách riêng, dùng ô **Phân loại phiếu xuất** với giá trị **Xuất trả hàng**.



---

<p class="kw">Từ khóa tìm kiếm: danh sách phiếu nhập kho, danh sách phiếu xuất kho, lịch sử xuất nhập kho, tra cứu phiếu kho</p>
