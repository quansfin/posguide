---
title: "Nhập file sai lệch CAS"
description: "Đồng bộ chứng từ sang CAS – Nhập file sai lệch CAS"
---

# Nhập file sai lệch CAS

<span class="doc-code">Hướng dẫn 37.7 · Đồng bộ chứng từ sang CAS</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi CAS gửi về tệp Excel danh sách chứng từ sai lệch (thiếu, thừa, lệch, ghi lỗi) và cần xử lý rồi trả kết quả. |
| **Trước khi bắt đầu** | Bạn cần quyền xử lý. Tệp đúng mẫu, có trang tính "Danh sách sai lệch", tối đa 5.000 dòng. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/10wiIGEUqDmHeVlrhwEAbSzbVbZVzuAtw/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/10wiIGEUqDmHeVlrhwEAbSzbVbZVzuAtw/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Bấm **Nhập file sai lệch CAS**.

    ![Nút Nhập file sai lệch CAS được khoanh](img/hd_11_nut_sai_lech.png){ loading=lazy }

2. Bấm **Chọn file sai lệch** và chọn tệp CAS gửi.

3. Đọc bảng đề xuất: từng mã có trong nhật ký hay không, đề xuất **Gửi lại**, **Gửi huỷ**, **POS không có**, **Gửi lại cả tháng** hoặc **Cần kiểm tra**.

4. Nhập lý do rồi bấm **Xác nhận xử lý**.

    ![Màn hình Nhập file sai lệch CAS với bảng đề xuất, nút Xác nhận xử lý được khoanh](img/hd_12_sai_lech.png){ loading=lazy }

5. Bấm **Tải file kết quả** để nhận tệp gốc đã điền kết quả, gửi lại cho CAS.

## Kết quả

Hệ thống gửi lại các mã **Gửi lại**, gửi huỷ các mã **Gửi huỷ**, báo "Đã đưa n chứng từ vào hàng chờ". Tệp kết quả có cột kết quả: Đã gửi lại, Đã sửa dữ liệu, Đã gửi huỷ, POS không có, Không đủ điều kiện.

!!! warning "Lưu ý"

    Dòng **Cần kiểm tra** và **Gửi lại cả tháng** không tự xử lý — dùng gửi lại bảng kê hoặc gửi lại theo khoảng ngày ([Gửi lại theo danh sách mã hoặc khoảng ngày](../37-dong-bo-cas/gui-lai-theo-ma-ngay.md)).


!!! warning "Lưu ý"

    Tệp không có trang tính đúng tên thì báo "File không có sheet "Danh sách sai lệch" — dùng đúng file mẫu".



---

<p class="kw">Từ khóa tìm kiếm: file sai lệch CAS, đối chiếu CAS, gửi huỷ, tải file kết quả</p>
