---
title: "Đọc thống kê nhập xuất và biến động tồn kho"
description: "Quản lý tồn kho – Đọc thống kê nhập xuất và biến động tồn kho"
---

# Đọc thống kê nhập xuất và biến động tồn kho

<span class="doc-code">Hướng dẫn 04.5.4 · Quản lý tồn kho</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần con số tổng của cả kỳ thay vì từng phiếu: kỳ này nhập bao nhiêu, từ nguồn nào, xuất bao nhiêu và đi đâu. |
| **Trước khi bắt đầu** | Bạn cần quyền xem phiếu nhập kho hoặc phiếu xuất kho. Người ở cấp trên điểm bán chọn điểm bán trước. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1w8kGNzJlg3hYLj4yYsxbLwirrhH_1bnD/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1w8kGNzJlg3hYLj4yYsxbLwirrhH_1bnD/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Kho hàng** › **Xuất nhập kho**, chọn thẻ **Phiếu nhập kho** hoặc **Phiếu xuất kho**.

    ![Khối thống kê theo nguồn nhập](img/hd_13_thong_ke_nguon.png){ loading=lazy }

2. Đặt kỳ cần xem ở ô chọn thời gian trong dải bộ lọc, và các điều kiện lọc khác nếu cần.

3. Đọc ba chỉ tiêu tổng của kỳ: tổng số lượng, tổng giá trị và số phiếu.

4. Đọc bảng phân tổ theo nguồn. Ý nghĩa từng cột như sau.

| Cột | Ý nghĩa |
|---|---|
| **Nguồn** | Nghiệp vụ làm phát sinh phiếu, ví dụ nhập mua từ nhà cung cấp, luân chuyển từ kho khác, tồn đầu kỳ, xuất bán hàng, xuất trả nhà cung cấp. |
| **%** | Tỉ trọng của nguồn, tính theo số lượng. |
| **Số lượng** | Tổng số lượng của nguồn trong kỳ. |
| **Giá trị nhập** hoặc **Giá trị xuất** | Tổng giá trị của nguồn; với phiếu xuất, giá trị tính theo giá vốn. |

*Bảng: Các cột trên bảng thống kê theo nguồn*{ .tbl-cap }

5. Muốn xem biến động tồn theo thời gian của một sản phẩm, chuyển sang thẻ **Thẻ kho** — xem công việc *Xem thẻ kho của một sản phẩm*.

    ![Biến động tồn kho theo thời gian ở thẻ kho](img/hd_12_chi_tieu_the_kho.png){ loading=lazy }

## Kết quả

Bạn có số liệu tổng hợp của kỳ đang lọc: tổng lượng và giá trị nhập, xuất, số phiếu và tỉ trọng từng nguồn; kèm khả năng lần xuống diễn biến tồn của từng sản phẩm.

!!! warning "Lưu ý"

    Thống kê chỉ tính **phiếu đã ghi sổ**. Phiếu nháp và phiếu đã huỷ không được cộng, nên tổng ở đây thường nhỏ hơn số dòng trong bảng danh sách.


!!! warning "Lưu ý"

    Nguồn phát sinh không thuộc danh mục chuẩn được gom vào dòng **Nguồn khác**. Dòng này không phải lỗi dữ liệu, nó bảo đảm tổng không bị thiếu.


!!! tip "Mẹo"

    Tỉ trọng tính theo **số lượng**, không theo tiền. Một nguồn chiếm tỉ trọng nhỏ vẫn có thể chiếm phần lớn giá trị nếu hàng đắt — hãy đọc cả cột giá trị.



---

<p class="kw">Từ khóa tìm kiếm: thống kê nhập xuất kho, tỉ trọng nguồn nhập, biến động tồn kho, số phiếu trong kỳ</p>
