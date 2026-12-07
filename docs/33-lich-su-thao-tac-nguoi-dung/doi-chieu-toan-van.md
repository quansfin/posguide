---
title: "Đối chiếu toàn văn dữ liệu trước và sau thay đổi"
description: "Lịch sử thao tác người dùng – Đối chiếu toàn văn dữ liệu trước và sau thay đổi"
---

# Đối chiếu toàn văn dữ liệu trước và sau thay đổi

<span class="doc-code">Hướng dẫn 33.4 · Lịch sử thao tác người dùng</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Bảng so sánh thuộc tính chưa đủ để bạn kết luận — thuộc tính bị đổi là một danh sách dài (danh sách sản phẩm trong bảng giá, danh sách điều kiện của chiến dịch), hoặc bạn cần xem trọn vẹn dữ liệu của đối tượng tại hai thời điểm chứ không chỉ phần đã đổi. |
| **Trước khi bắt đầu** | Đang mở màn hình chi tiết của một bản ghi lịch sử thao tác. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/15HN9DadQPa9vaDGGZI5yQ0YuVyD5-ka6/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/15HN9DadQPa9vaDGGZI5yQ0YuVyD5-ka6/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Trong khối **Chi tiết thay đổi**, bấm thẻ **JSON đầy đủ** bên cạnh thẻ **So sánh thuộc tính**.

    ![Thẻ JSON đầy đủ trong khối Chi tiết thay đổi được khoanh](img/hd_13_the_json.png){ loading=lazy }

2. Đối chiếu hai cột: **Trước thay đổi** bên trái và **Sau thay đổi** bên phải. Mỗi cột cuộn riêng, nên bạn kéo được từng bên để so từng phần dữ liệu tương ứng.

    ![Toàn văn dữ liệu trước và sau thay đổi trình bày ở hai cột cạnh nhau](img/hd_14_json_hai_ben.png){ loading=lazy }

3. Quay lại thẻ **So sánh thuộc tính** khi cần xem lại danh sách rút gọn các thuộc tính đã đổi.

## Kết quả

Bạn thấy trọn vẹn dữ liệu của đối tượng ở hai thời điểm, đủ để tự đối chiếu những phần mà bảng so sánh gom lại thành một dòng mô tả.

!!! warning "Lưu ý"

    Cột bên trái ghi **Không có dữ liệu trước thay đổi** là bình thường với thao tác **Thêm mới** — trước đó đối tượng chưa tồn tại. Tương tự, cột bên phải ghi **Không có dữ liệu sau thay đổi** với thao tác **Xóa**.


   ![Cột Trước thay đổi ghi không có dữ liệu ở một bản ghi thêm mới](img/hd_15_json_khong_co_truoc.png){ loading=lazy }

!!! warning "Lưu ý"

    Nội dung hai cột là bản chụp dữ liệu tại đúng thời điểm thao tác, **không** cập nhật theo các thay đổi phát sinh sau đó. Vì vậy chúng có thể khác dữ liệu hiện tại của đối tượng — đó là đúng bản chất của lịch sử, không phải sai lệch.


!!! warning "Lưu ý"

    Tên các mục trong toàn văn dữ liệu là tên kỹ thuật gốc, không phải nhãn nghiệp vụ. Cần đọc bằng tên tiếng Việt thì dùng thẻ **So sánh thuộc tính**; thẻ đó hiển thị cả hai tên cạnh nhau nên tra chéo được.


!!! tip "Mẹo"

    Trước khi kéo sâu vào toàn văn dữ liệu, hãy xem thẻ **So sánh thuộc tính** để biết cần soi mục nào — dữ liệu toàn văn của bảng giá hay chiến dịch thường rất dài, đọc tuần tự từ đầu sẽ mất thời gian vô ích.



---

<p class="kw">Từ khóa tìm kiếm: toàn văn dữ liệu, trước thay đổi, sau thay đổi, JSON đầy đủ, đối chiếu chi tiết</p>
