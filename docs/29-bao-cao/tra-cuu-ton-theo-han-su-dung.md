---
title: "Tra cứu tồn kho theo hạn sử dụng"
description: "Báo cáo – Tra cứu tồn kho theo hạn sử dụng"
---

# Tra cứu tồn kho theo hạn sử dụng

<span class="doc-code">Hướng dẫn 29.10 · Báo cáo</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bạn cần biết trong phạm vi mình quản lý còn bao nhiêu lô đã hết hạn hoặc sắp hết hạn, giá trị bao nhiêu tiền, để đẩy tiêu thụ hoặc trả nhà cung cấp trước khi mất hàng. |
| **Trước khi bắt đầu** | Bạn cần quyền xem báo cáo kho. Báo cáo tính theo **lô**, nên lô không khai hạn sử dụng sẽ nằm ở nhóm riêng chứ không lẫn vào nhóm còn hạn lâu. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1bO4JYXAC8XtZS0i6O4387FN6QiOqEGuF/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1bO4JYXAC8XtZS0i6O4387FN6QiOqEGuF/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Báo cáo** › **Tồn kho theo hạn sử dụng**.

2. Khai bộ lọc trên đầu trang:

    - **Mốc tính** — ngày dùng làm mốc đếm số ngày còn lại, mặc định là hôm nay.
    - **Ngưỡng cảnh báo (ngày)** — ba mốc ngày chia nhóm hạn, điền từ nhỏ đến lớn.
    - **Từ khoá** — gõ mã lô, tên sản phẩm hoặc SKU.
    - **Nhóm hàng** — chọn một nhóm trên cây danh mục.
    - **Sở hữu** — để trống là **Tất cả**, hoặc chọn **Mua đứt** hay **Ký gửi**.
    - **Khu vực / điểm bán / kho** — để trống là **Toàn bộ phạm vi** bạn được phép.

    ![Thanh lọc của báo cáo tồn kho theo hạn sử dụng](img/hd_25_hsd_loc.png){ loading=lazy }

3. Bấm **Xem báo cáo**.

4. Đọc dải thẻ nhóm hạn: **Đã hết hạn**, ba nhóm theo ba ngưỡng ngày bạn vừa đặt, nhóm còn hạn dài hơn ngưỡng cuối, và nhóm **Không có HSD**. Mỗi thẻ cho biết số lô và giá trị tồn của nhóm.

5. Đọc bảng chi tiết theo từng lô: **Điểm bán**, **Kho**, **Sản phẩm**, **ĐVT**, **Mã lô**, **NSX**, **HSD**, **Còn lại**, **Nhóm hạn**, **Sở hữu**, **SL tồn**, **Khả dụng** và **Giá trị tồn**.

    ![Bảng chi tiết tồn kho theo từng lô](img/hd_26_hsd_bang.png){ loading=lazy }

## Kết quả

Bạn có danh sách lô cần xử lý, xếp theo mức cấp bách của hạn sử dụng, kèm số lượng và giá trị tiền tương ứng.

!!! warning "Lưu ý"

    Nhóm **Không có HSD** là lô **chưa khai hạn sử dụng lúc nhập kho**, không phải lô còn hạn lâu — hệ thống cố ý tách riêng chứ không dồn vào nhóm còn hạn dài nhất. Nhóm này thường rất lớn ở dữ liệu nhập từ trước, cần rà lại chứ không được coi là an toàn.


!!! warning "Lưu ý"

    Lô chưa có giá vốn thì không tính được **Giá trị tồn**; những dòng đó không được cộng vào giá trị tồn của thẻ nhóm hạn phía trên, nên tổng tiền ở thẻ có thể thấp hơn thực tế.


!!! tip "Mẹo"

    Lọc **Sở hữu** là **Ký gửi** để tách riêng hàng của nhà cung cấp: hàng ký gửi sắp hết hạn thường xử lý bằng cách trả lại nhà cung cấp theo hợp đồng, khác hẳn hàng mua đứt phải tự xả.



---

<p class="kw">Từ khóa tìm kiếm: tồn theo hạn sử dụng, lô sắp hết hạn, đã hết hạn, không có HSD, nhóm hạn, hàng ký gửi sắp hết hạn</p>
