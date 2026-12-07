---
title: "Xem báo cáo đối soát hoá đơn mua hàng và công nợ nhà cung cấp"
description: "Báo cáo – Xem báo cáo đối soát hoá đơn mua hàng và công nợ nhà cung cấp"
---

# Xem báo cáo đối soát hoá đơn mua hàng và công nợ nhà cung cấp

<span class="doc-code">Hướng dẫn 29.11 · Báo cáo</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bạn cần biết còn phải trả nhà cung cấp bao nhiêu trong tháng, và đơn đặt hàng nào đang lệch giữa đơn đặt, phiếu nhập kho và hoá đơn. |
| **Trước khi bắt đầu** | Bạn cần quyền xem báo cáo đối soát. Người dùng cấp điểm bán không mở được màn hình này. Số liệu là số đã tổng hợp — xem mốc **Thời gian tổng hợp báo cáo lần cuối** trên thanh thông tin. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/19kzKuT3GHPoZJCVck2gHtTnwkFbj6HPi/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/19kzKuT3GHPoZJCVck2gHtTnwkFbj6HPi/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Báo cáo** › **Báo cáo đối soát**.

2. Chọn tháng ở ô tháng báo cáo. Đổi tháng là danh sách quay về trang đầu và bỏ nhà cung cấp đang chọn.

3. Gõ tên nhà cung cấp vào ô **Tìm NCC...** rồi bấm **Lọc báo cáo** hoặc nhấn phím Enter. Thu hẹp thêm bằng ô trạng thái đối soát (**Tất cả đối soát**, **Khớp**, **Lệch**, **Chưa đối soát**) và ô trạng thái thanh toán (**Chưa thanh toán**, **Thanh toán một phần**, **Đã thanh toán toàn bộ**).

4. Đọc dải thẻ chỉ tiêu: **Tổng nợ phải trả NCC**, **Nợ đến hạn thanh toán**, **Nợ quá hạn**, **Tổng NCC đang giao dịch**, cùng các thẻ đếm **PO khớp đối soát**, **PO lệch đối soát**, **PO chưa đối soát**.

5. Đọc bảng **Danh sách công nợ từng nhà cung cấp**: **Nợ đầu kỳ**, **Phát sinh**, **Giảm trừ trả hàng**, **Đã thanh toán**, **Nợ cuối kỳ** và cột **Đối soát PO** cho biết đã đối soát bao nhiêu đơn trên tổng số.

    ![Thẻ chỉ tiêu và bảng công nợ từng nhà cung cấp](img/hd_27_doi_soat_bang.png){ loading=lazy }

6. Bấm xem chi tiết ở cột **Thao tác** của một nhà cung cấp để mở màn hình **Chi tiết đối soát PO**. Bảng liệt kê từng đơn đặt hàng với ba nguồn đặt cạnh nhau: **PO (đặt hàng)**, **Phiếu nhập kho**, **XML**, kèm **Trạng thái đối soát**, **TT Thanh toán** và **Lệch tiền**.

    ![Màn hình chi tiết đối soát theo từng đơn đặt hàng](img/hd_28_doi_soat_chi_tiet.png){ loading=lazy }

7. Tìm một đơn cụ thể bằng ô **Tìm theo mã PO**; mở **Đối soát chi tiết** của một đơn để xem **Dòng sản phẩm** và **Kết quả đối soát XML**.

8. Cần số mới nhất thì bấm **Tổng hợp lại báo cáo**; cần đưa số ra bảng tính thì bấm **Xuất dữ liệu**.

## Kết quả

Bạn có công nợ từng nhà cung cấp trong tháng và biết đơn nào lệch bao nhiêu tiền giữa các nguồn. Sau khi tổng hợp lại, hệ thống báo *Tổng hợp báo cáo thành công*.

!!! warning "Lưu ý"

    Trạng thái **Chưa đối soát** nghĩa là đơn còn **thiếu hoá đơn hoặc thiếu phiếu nhập kho**, không phải đơn có vấn đề. Trạng thái **Lệch** mới là đơn cần xử lý: cả ba nguồn đều có nhưng tổng không khớp, và cột **Lệch tiền** cho biết lệch bao nhiêu.


!!! warning "Lưu ý"

    Nợ cuối kỳ bằng nợ đầu kỳ cộng phát sinh trừ giảm trừ trả hàng và trừ đã thanh toán. Cột **Giảm trừ trả hàng** chỉ ghi nhận hàng đã trả có chứng từ; hàng trả chưa chốt chứng từ chưa vào cột này nên nợ cuối kỳ còn cao hơn số hai bên đang thống nhất.


!!! tip "Mẹo"

    Chốt công nợ tháng thì lọc trạng thái thanh toán là **Chưa thanh toán** kết hợp thẻ **Nợ đến hạn thanh toán** — ra ngay danh sách nhà cung cấp phải trả trước, thay vì đọc toàn bộ bảng.



---

<p class="kw">Từ khóa tìm kiếm: báo cáo đối soát, công nợ nhà cung cấp, đối soát PO, lệch tiền, hoá đơn XML, nợ đến hạn</p>
