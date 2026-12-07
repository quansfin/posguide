---
title: "Xoá đơn vị tổ chức"
description: "Mô hình tổ chức – Xoá đơn vị tổ chức"
---

# Xoá đơn vị tổ chức

<span class="doc-code">Hướng dẫn 32.3 · Mô hình tổ chức</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi một đơn vị được khai sai hoặc không còn tồn tại trong mô hình tổ chức và bạn cần gỡ nó khỏi cây. |
| **Trước khi bắt đầu** | Bạn cần quyền xoá đơn vị tổ chức. Đơn vị phải **không còn đơn vị cấp dưới** nào — xử lý hết cấp dưới trước, nếu không hệ thống chặn. Đơn vị loại **Điểm bán** không xoá được từ cây tổ chức. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1kSO5MKDdQudD0NA53z15EeL8QCOEL5TI/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1kSO5MKDdQudD0NA53z15EeL8QCOEL5TI/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Ở màn hình **Mô hình tổ chức**, chọn đơn vị cần xoá trên cây và đối chiếu lại thông tin ở khung chi tiết bên phải.

2. Bấm **Xoá** ở dãy nút của khung chi tiết.

    ![Nút Xoá ở khung chi tiết đơn vị được khoanh](img/hd_15_nut_xoa.png){ loading=lazy }

3. Đọc hộp xác nhận **Xoá đơn vị** — nội dung nêu rõ tên đơn vị sắp bị xoá — rồi bấm **Xoá** để xác nhận.

    ![Hộp xác nhận Xoá đơn vị với hai nút Xoá và Huỷ](img/hd_16_xac_nhan_xoa.png){ loading=lazy }

## Kết quả

Hệ thống báo **Xoá đơn vị thành công**, làm mới cây tổ chức và bỏ chọn đơn vị; khung chi tiết trở về dòng **Vui lòng chọn một đơn vị để xem chi tiết**.

!!! warning "Lưu ý"

    Đây là **xoá mềm**: đơn vị được đánh dấu đã xoá nhưng hệ thống vẫn giữ trong dữ liệu để tra cứu lịch sử. Liên kết tới các điểm bán trực thuộc bị gỡ.


!!! warning "Lưu ý"

    Đơn vị **còn cấp dưới thì không xoá được**. Hệ thống báo lỗi và yêu cầu bạn chuyển hoặc xoá các đơn vị cấp dưới trước. Đừng xoá lần lượt từ trên xuống — phải đi từ nhánh thấp nhất lên.


!!! warning "Lưu ý"

    Nút **Xoá** không hiện khi đơn vị đang chọn là **Điểm bán**. Điểm bán chỉ xử lý ở màn hình quản lý cửa hàng.


!!! tip "Mẹo"

    Đơn vị vẫn còn hoạt động nhưng tạm thời không dùng thì đừng xoá — chuyển **Trạng thái hoạt động** sang **Ngừng hoạt động** ở màn hình cập nhật, xem công việc [Thêm và cập nhật đơn vị tổ chức](../32-mo-hinh-to-chuc/them-va-cap-nhat-don-vi.md). Cách này giữ nguyên mọi liên kết và số liệu đã phát sinh.


!!! tip "Mẹo"

    Đơn vị bị **gộp** vào đơn vị khác không cần xoá tay: khi quyết định gộp được áp dụng, hệ thống tự chuyển đơn vị nguồn sang trạng thái ngừng hoạt động.



---

<p class="kw">Từ khóa tìm kiếm: xoá đơn vị, gỡ đơn vị khỏi cây, xoá mềm đơn vị tổ chức</p>
