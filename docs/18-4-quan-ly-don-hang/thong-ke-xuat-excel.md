---
title: "Đọc thẻ thống kê và xuất danh sách ra Excel"
description: "Quản lý đơn hàng – Đọc thẻ thống kê và xuất danh sách ra Excel"
---

# Đọc thẻ thống kê và xuất danh sách ra Excel

<span class="doc-code">Hướng dẫn 18.4.2 · Quản lý đơn hàng</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Cuối ngày hoặc cuối kỳ, bạn cần con số tổng để đối chiếu quỹ, hoặc cần danh sách đơn ra tệp để gửi báo cáo. |
| **Trước khi bắt đầu** | Đã lọc danh sách theo đúng khoảng thời gian và trạng thái cần báo cáo — cả thống kê và tệp Excel đều lấy theo bộ lọc đang áp. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1MKbgXp5u3G49kPpEJphc84p3TOXirwr8/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1MKbgXp5u3G49kPpEJphc84p3TOXirwr8/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Đọc dãy thẻ thống kê ngay trên bảng danh sách. Ý nghĩa từng thẻ như sau:

    | Thẻ | Ý nghĩa |
    |---|---|
    | **Doanh số** | Tổng tiền các đơn bán khớp bộ lọc (không trừ phí trả hàng) |
    | **Doanh thu** | Phần doanh số chưa gồm thuế GTGT |
    | **Tiền thuế VAT** | Phần thuế GTGT trong doanh số; **Doanh thu** + **Tiền thuế VAT** = **Doanh số** |
    | **Đặt hàng trước** | Tổng tiền các đơn đang giữ ở trạng thái đặt hàng trước |
    | **Đã thanh toán** | Tổng số tiền đã thu được |
    | **Thanh toán qua thẻ trả trước** | Tổng tiền thu qua thẻ trả trước. Thẻ này chỉ hiện khi có phát sinh |
    | **Chênh lệch tổng tiền** | Lệch giữa số đã thu và tổng tiền đơn, thường do làm tròn |
    | **Còn nợ** | Tổng công nợ của các đơn khớp bộ lọc |

    *Bảng: Ý nghĩa các thẻ thống kê*{ .tbl-cap }

    ![Dãy thẻ thống kê trên màn hình Quản lý đơn hàng](img/hd_06_the_thong_ke.png){ loading=lazy }

2. Bấm vào một thẻ để lọc danh sách theo đúng nhóm đó.

    ![Thẻ thống kê Còn nợ được khoanh](img/hd_07_the_con_no.png){ loading=lazy }

3. Bấm **Xuất excel** ở thanh công cụ của bảng để tải danh sách theo bộ lọc hiện tại.

    ![Nút Xuất excel ở thanh công cụ bảng danh sách được khoanh](img/hd_08_nut_xuat_excel.png){ loading=lazy }

## Kết quả

Các thẻ thống kê hiện đúng số theo bộ lọc, và tệp Excel danh sách đơn được tải về máy.

!!! warning "Lưu ý"

    Thống kê và tệp Excel luôn theo **bộ lọc đang áp**, kể cả ô tìm kiếm. Còn từ khoá trong ô tìm kiếm mà bạn không để ý thì con số báo cáo bị hẹp lại. Xoá sạch ô tìm kiếm trước khi lấy số tổng.


!!! warning "Lưu ý"

    Thẻ **Chênh lệch tổng tiền** khác 0 là dấu hiệu số thu và tổng tiền đơn không khớp. Phần lớn là do làm tròn và bình thường, nhưng con số lớn bất thường thì phải soát lại từng đơn trong kỳ.


!!! tip "Mẹo"

    Cần đối chiếu quỹ tiền mặt cuối ngày thì so thẻ **Đã thanh toán** với số tiền thực có trong quầy, sau khi đã trừ phần thu qua ngân hàng.



---

<p class="kw">Từ khóa tìm kiếm: thống kê, doanh thu, xuất excel, tải danh sách đơn, chênh lệch tổng tiền</p>
