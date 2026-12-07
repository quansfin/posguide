---
title: "Xem lịch sử ghi nợ và thanh toán của một nhà cung cấp"
description: "Công nợ nhà cung cấp – Xem lịch sử ghi nợ và thanh toán của một nhà cung cấp"
---

# Xem lịch sử ghi nợ và thanh toán của một nhà cung cấp

<span class="doc-code">Hướng dẫn 12.3.3 · Công nợ nhà cung cấp</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bạn cần biết số còn nợ một nhà cung cấp hình thành từ những chứng từ nào, hoặc cần tìm lại một lần thanh toán cũ. |
| **Trước khi bắt đầu** | Bạn cần quyền công nợ cửa hàng. Không cần chuẩn bị dữ liệu gì. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1ilSQ9_ESlO3UE5AmNagm5wgw2szihUAi/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1ilSQ9_ESlO3UE5AmNagm5wgw2szihUAi/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Trên thẻ **Công nợ nhà cung cấp**, bấm **Chi tiết** ở cột **Thao tác** của nhà cung cấp cần xem.

    ![Nút Chi tiết ở cột Thao tác được khoanh](img/hd_05_nut_chi_tiet.png){ loading=lazy }

2. Màn hình **Lịch sử ghi nợ và thanh toán** mở ra, hiện **Tổng còn nợ** ở đầu màn hình.

    ![Màn hình Lịch sử ghi nợ và thanh toán của một nhà cung cấp](img/hd_10_man_hinh_lich_su.png){ loading=lazy }

3. Chọn khoảng thời gian ở ô chọn ngày phía trên bên phải để giới hạn dữ liệu hiển thị.

    ![Ô chọn khoảng thời gian trên màn hình lịch sử được khoanh](img/hd_11_loc_ngay_lich_su.png){ loading=lazy }

4. Bấm thẻ **Lịch sử ghi nợ** để xem các chứng từ làm tăng nợ: phiếu ghi nợ và phiếu nhập kho.

    ![Thẻ Lịch sử ghi nợ được khoanh](img/hd_12_the_lich_su_ghi_no.png){ loading=lazy }

5. Bấm thẻ **Lịch sử thanh toán** để xem các lần đã chi tiền.

    ![Thẻ Lịch sử thanh toán được khoanh](img/hd_13_the_lich_su_thanh_toan.png){ loading=lazy }

6. Bấm thẻ **Lịch sử trả hàng NCC** để xem các phiếu trả hàng làm giảm nợ.

7. Bấm biểu tượng ở cột **Chi tiết** của một dòng để mở chứng từ gốc.

    ![Biểu tượng Chi tiết trên một dòng chứng từ được khoanh](img/hd_14_nut_chi_tiet_dong.png){ loading=lazy }

## Kết quả

Bạn thấy đầy đủ chứng từ làm phát sinh và giảm trừ công nợ với nhà cung cấp đó, cùng số **Tổng còn nợ** hiện tại.

!!! warning "Lưu ý"

    Ba thẻ **không hiện cùng bộ cột**. Thẻ **Lịch sử ghi nợ** có cột **Mã PO** nhưng không có cột **Phân loại**; hai thẻ **Lịch sử thanh toán** và **Lịch sử trả hàng NCC** thì ngược lại — có cột **Phân loại** để phân biệt loại chứng từ, không có cột **Mã PO**. Đừng tìm cột không thuộc thẻ mình đang đứng.


!!! warning "Lưu ý"

    Ở thẻ **Lịch sử ghi nợ**, nhìn **Mã Phiếu** để biết nguồn gốc khoản nợ: mã bắt đầu bằng *PN* là phiếu nhập kho, bắt đầu bằng *PGN* là phiếu ghi nợ. Phần lớn công nợ nhà cung cấp sinh ra **tự động từ phiếu nhập kho**, không phải do ai đó lập phiếu ghi nợ bằng tay.


!!! warning "Lưu ý"

    Cột **Mã PO** để trống là bình thường — đó là các lần nhập lẻ không qua đơn đặt hàng. Đừng coi dòng trống mã PO là dữ liệu thiếu.


!!! warning "Lưu ý"

    Khi bạn lọc theo khoảng thời gian, một dòng điều chỉnh có thể **không tìm được chứng từ gốc** trong kết quả — vì chứng từ gốc nằm ngoài khoảng đã chọn. Lúc đó hệ thống hiển thị nó thành một dòng riêng đứng độc lập. Muốn thấy nó nằm dưới chứng từ gốc thì bỏ lọc thời gian.


!!! warning "Lưu ý"

    Biểu tượng ở cột **Chi tiết** chỉ hiện với dòng có chứng từ gốc để tra cứu. Dòng không có biểu tượng là bình thường, không phải lỗi phân quyền.


!!! tip "Mẹo"

    Dòng điều chỉnh được lồng ngay dưới chứng từ gốc và không có số thứ tự riêng. Nhìn số thứ tự để biết đâu là chứng từ gốc, đâu là điều chỉnh của nó.


!!! tip "Mẹo"

    Để trống ô khoảng thời gian thì hệ thống liệt kê toàn bộ lịch sử từ đầu. Khi cần đối chiếu tổng còn nợ với nhà cung cấp, cứ để trống cho đủ chứng từ.



---

<p class="kw">Từ khóa tìm kiếm: lịch sử ghi nợ, lịch sử thanh toán ncc, phiếu nhập kho công nợ, trả hàng ncc</p>
