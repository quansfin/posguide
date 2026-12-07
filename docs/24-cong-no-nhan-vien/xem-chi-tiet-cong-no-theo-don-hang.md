---
title: "Xem chi tiết công nợ theo đơn hàng của một nhân viên"
description: "Công nợ nhân viên – Xem chi tiết công nợ theo đơn hàng của một nhân viên"
---

# Xem chi tiết công nợ theo đơn hàng của một nhân viên

<span class="doc-code">Hướng dẫn 24.3 · Công nợ nhân viên</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bạn đã thấy một nhân viên có tổng tiền khách nợ lớn và muốn biết cụ thể khách nào, phiếu nào còn nợ, mỗi phiếu đã thu được bao nhiêu. |
| **Trước khi bắt đầu** | Bạn mở màn hình này từ thẻ **Công nợ theo đơn hàng**, bằng nút **Chi tiết** hoặc bằng cách chọn thẳng vào tên nhân viên. Nhân viên phải đang được phân công ở ít nhất một điểm bán thì mới có số liệu. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1poNVU9TzxGB6J5x2wAylR-QeMRuND-WV/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1poNVU9TzxGB6J5x2wAylR-QeMRuND-WV/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Từ thẻ **Công nợ theo đơn hàng**, bấm **Chi tiết** trên dòng nhân viên cần xem.

    ![Nút Chi tiết ở cột Hành động được khoanh](img/hd_06_nut_chi_tiet_don_hang.png){ loading=lazy }

    Hệ thống mở hồ sơ nhân viên ở thẻ **Công nợ nhân viên**, liệt kê các phiếu khách còn nợ trong ba mươi ngày gần nhất.

    ![Thẻ Công nợ nhân viên trong hồ sơ nhân viên](img/hd_09_chi_tiet_don_hang.png){ loading=lazy }

2. Chọn cửa hàng ở ô đầu tiên nếu nhân viên làm việc tại nhiều điểm bán. Nhân viên chỉ làm ở một điểm bán thì ô này hiện sẵn tên và không đổi được.

    ![Ô chọn cửa hàng được khoanh](img/hd_10_chon_cua_hang.png){ loading=lazy }

3. Đổi khoảng ngày nếu bạn cần xem xa hơn ba mươi ngày.

    ![Ô chọn khoảng ngày được khoanh](img/hd_11_chon_khoang_ngay_nv.png){ loading=lazy }

4. Gõ tên khách hàng hoặc mã đơn vào ô tìm kiếm để tìm nhanh một phiếu. Hệ thống tự tìm sau khi bạn ngừng gõ.

    ![Ô tìm kiếm theo tên khách hàng hoặc mã đơn được khoanh](img/hd_12_tim_kiem_khach.png){ loading=lazy }

5. Ô trạng thái mặc định là **Còn nợ**; chọn **Đã thanh toán** để xem các phiếu đã trả hết (kể cả phiếu hết nợ do khách trả hàng). Bảng có các cột **Ngày tạo**, **Mã phiếu**, **Khách hàng**, **Phân loại**, **Tổng tiền phát sinh**, **Đã thanh toán**, **Còn nợ**, **Trạng thái**.

    ![Ô chọn trạng thái được khoanh](img/hd_13_chon_trang_thai.png){ loading=lazy }

6. Bấm dấu cộng ở đầu một dòng để bung ra lịch sử các lần khách đã trả tiền cho phiếu đó, kèm thời gian và số tiền từng lần.

    ![Dòng phiếu đã bung ra lịch sử thu tiền](img/hd_14_mo_rong_dong.png){ loading=lazy }

7. Chọn vào **Mã phiếu** để mở đơn hàng gốc nếu bạn cần kiểm tra nội dung đơn.

    ![Mã phiếu dạng liên kết được khoanh](img/hd_15_ma_phieu.png){ loading=lazy }

## Kết quả

Bạn biết chính xác từng phiếu còn nợ của nhân viên: khách nào, phát sinh bao nhiêu, đã thu được bao nhiêu, còn lại bao nhiêu, và tiền đã được thu vào những lần nào.

!!! warning "Lưu ý"

    Cột **Phân loại** phân biệt ba loại phiếu khác nhau: nhãn cam **Phiếu nợ đơn hàng** là đơn bán còn nợ tiền, nhãn đỏ **Phiếu ghi nợ** là khoản ghi nợ lập riêng, nhãn xanh lá **Thanh toán** là phiếu thu tiền. Đừng cộng gộp ba loại này lại khi đối chiếu.


!!! warning "Lưu ý"

    Nhân viên chưa được phân công ở điểm bán nào thì bảng để trống hoàn toàn, kể cả khi thẻ **Công nợ theo đơn hàng** vẫn hiện tên người đó. Trường hợp này phải bổ sung phân công trong hồ sơ nhân viên trước.


!!! warning "Lưu ý"

    Phiếu không có mã đơn thì không bung ra được lịch sử thu tiền — dấu cộng ở đầu dòng sẽ không hiện.


!!! tip "Mẹo"

    Đổi cửa hàng, đổi ngày, đổi trạng thái hay tìm kiếm đều đưa bảng về trang đầu. Nếu bạn đang ở trang 3 mà bảng đột nhiên nhảy về trang 1, đó là do một trong các ô lọc vừa thay đổi.



---

<p class="kw">Từ khóa tìm kiếm: chi tiết công nợ, phiếu khách còn nợ, lịch sử thu tiền, đơn còn nợ của nhân viên</p>
