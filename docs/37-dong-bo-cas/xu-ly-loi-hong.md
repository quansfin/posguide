---
title: "Xử lý chứng từ lỗi / hỏng"
description: "Đồng bộ chứng từ sang CAS – Xử lý chứng từ lỗi / hỏng"
---

# Xử lý chứng từ lỗi / hỏng

<span class="doc-code">Hướng dẫn 37.5 · Đồng bộ chứng từ sang CAS</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Hằng ngày, để chắc không còn chứng từ kẹt chưa sang được CAS. |
| **Trước khi bắt đầu** | Xem cần quyền xem; nút gửi cần quyền xử lý. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1oQaSBO0lQuJB_oh5Ulr6PuXVHc0BVMlv/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1oQaSBO0lQuJB_oh5Ulr6PuXVHc0BVMlv/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Bấm thẻ **Lỗi / hỏng**. Bảng liệt kê chứng từ **Lỗi dữ liệu**, **Gửi hỏng**, **Gửi lỗi** trong phạm vi.

2. Đọc cột **Lỗi**. Lỗi dữ liệu thì sửa dữ liệu gốc của chứng từ — hệ thống tự gửi lại khi hết lỗi.

3. Bấm **Gửi lại thông điệp hỏng**, nhập lý do, xác nhận.

    ![Thẻ Lỗi / hỏng khoanh số 1 và nút Gửi lại thông điệp hỏng khoanh số 3](img/hd_09_loi_hong.png){ loading=lazy }

4. Kiểm lại ở thẻ **Chứng từ** sau ít phút.

    ![Thẻ Chứng từ để kiểm trạng thái sau khi gửi lại](img/hd_01_chung_tu.png){ loading=lazy }

## Kết quả

Mọi chứng từ **Gửi hỏng** trong phạm vi về **Chờ gửi**, số lần thử đếm lại từ đầu; hệ thống báo số chứng từ đã đưa vào hàng chờ.

!!! warning "Lưu ý"

    Chứng từ **Gửi lỗi** đang được hệ thống tự thử lại — không cần thao tác.


!!! warning "Lưu ý"

    Nhiều chứng từ cùng **Gửi hỏng** một lúc thường do kênh truyền sang CAS gặp sự cố — báo bộ phận vận hành trước khi gửi lại hàng loạt.


!!! tip "Mẹo"

    Muốn xử lý riêng vài dòng, tích chọn rồi dùng **Gửi lại (n)** / **Huỷ chứng từ (n)** như ở [Gửi lại hoặc huỷ chứng từ đã chọn](../37-dong-bo-cas/gui-lai-huy-da-chon.md).



---

<p class="kw">Từ khóa tìm kiếm: gửi hỏng, gửi lỗi, lỗi dữ liệu, gửi lại thông điệp hỏng</p>
