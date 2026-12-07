---
title: "Xem báo cáo nhân viên theo ca làm việc và hàng hoá đã bán"
description: "Báo cáo – Xem báo cáo nhân viên theo ca làm việc và hàng hoá đã bán"
---

# Xem báo cáo nhân viên theo ca làm việc và hàng hoá đã bán

<span class="doc-code">Hướng dẫn 29.12 · Báo cáo</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bạn cần biết từng nhân viên bán được bao nhiêu trong kỳ, bán vào ca nào và bán mặt hàng gì — phục vụ đánh giá kết quả, bố trí ca trực hoặc tính thưởng. |
| **Trước khi bắt đầu** | Bạn cần quyền xem báo cáo nhân viên. Số liệu tổng hợp theo tháng; khoảng thời gian chưa có số thì phải chạy tổng hợp trước khi đọc. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1yRWVlkJuA_1jp1VEoyGKh0kTWAfUMyC9/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1yRWVlkJuA_1jp1VEoyGKh0kTWAfUMyC9/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Báo cáo** › **Báo cáo nhân viên**.

2. Chọn **Khoảng thời gian** cần xem; ô này có các lựa chọn nhanh theo kỳ.

3. Chọn đơn vị ở ô **Chọn điểm bán** — để trống là **Tất cả đơn vị** trong phạm vi bạn được phép. Người dùng cấp điểm bán chỉ thấy đơn vị của mình và không đổi được ô này.

4. Tìm nhanh một người bằng ô **Tên, mã hoặc SĐT**.

5. Đọc ba thẻ chỉ tiêu **Tổng doanh số**, **Tổng đơn hàng**, **Tổng sản phẩm** của phạm vi đang lọc, rồi đọc bảng **Danh sách nhân viên** với các cột **Nhân viên**, **Điểm bán**, **Tỉnh**, **Xã**, **Số đơn**, **Sản lượng**, **Doanh số**.

    ![Thẻ chỉ tiêu và danh sách nhân viên](img/hd_29_nhan_vien_bang.png){ loading=lazy }

6. Bấm một dòng nhân viên để mở màn hình chi tiết của người đó. Màn hình mở sẵn ở thẻ **Đơn hàng đã bán** và có ba thẻ:

    - **Đơn hàng đã bán** — **Mã đơn**, **Thời gian**, **Khách hàng**, **SL sản phẩm**, **Doanh số**, **Trạng thái**.
    - **Hàng hóa đã bán** — **SKU**, **Hàng hóa**, **Ca làm**, **Số lượng**, **Doanh thu**.
    - **Thống kê theo ca làm** — từng ngày, từng **Ca làm** kèm số đơn, sản lượng, doanh thu.

    ![Màn hình chi tiết nhân viên, thẻ đơn hàng đã bán](img/hd_30_nhan_vien_chi_tiet.png){ loading=lazy }

7. Sang thẻ **Thống kê theo ca làm**, bấm một dòng ca để lọc thẻ **Hàng hóa đã bán** theo đúng ca đó.

8. Khoảng thời gian chưa có số liệu thì bấm **Tổng hợp báo cáo nhân viên** và chờ chạy xong. Chỉ cần nạp lại theo bộ lọc cũ thì bấm **Tải lại**. Cần đưa danh sách ra bảng tính thì bấm nút xuất Excel.

## Kết quả

Bạn có bảng xếp hạng nhân viên theo ba chỉ tiêu và tra được xuống từng ca, từng mặt hàng của một người. Sau khi tổng hợp, hệ thống báo *Tổng hợp báo cáo nhân viên thành công*.

!!! warning "Lưu ý"

    Đơn không gắn được vào ca nào được gom vào nhóm **Chưa có ca** nhưng **vẫn tính vào tổng** của nhân viên. Vì vậy tổng ở thẻ chi tiết theo ca luôn khớp với dòng của người đó trong bảng xếp hạng; đừng bỏ nhóm này ra khi cộng tay.


!!! warning "Lưu ý"

    Báo cáo chỉ tính **đơn đã hoàn tất**; đơn nháp, đơn huỷ, đơn chưa xác nhận không tính, và hàng trả ghi giảm vào tháng phát sinh trả. Doanh số ghi cho **người tạo đơn**, mỗi đơn chỉ ghi cho một người — nên nhân viên hỗ trợ bán cùng một đơn sẽ không thấy số ở đây.


!!! warning "Lưu ý"

    Bấm **Tổng hợp báo cáo nhân viên** là hệ thống tính lại **trọn các tháng mà khoảng thời gian đang chọn phủ tới**, không riêng phần ngày bạn chọn. Nút bị khoá trong lúc đang chạy nên không có hai lượt tổng hợp chồng nhau.


!!! tip "Mẹo"

    Đừng gộp ba chỉ tiêu thành một điểm số. Doanh số cao với ít đơn là người bán được hàng giá trị lớn; nhiều đơn mà doanh số thấp là người phục vụ được lượng khách lớn — hai năng lực khác nhau, dùng cho hai mục đích khác nhau.



---

<p class="kw">Từ khóa tìm kiếm: báo cáo nhân viên, doanh số nhân viên, thống kê theo ca, chưa có ca, hàng hoá đã bán, năng suất nhân viên</p>
