---
title: "Tra cứu và lọc danh sách điểm bán"
description: "Quản lý điểm bán – Tra cứu và lọc danh sách điểm bán"
---

# Tra cứu và lọc danh sách điểm bán

<span class="doc-code">Hướng dẫn 01.1 · Quản lý điểm bán</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bạn cần tìm một điểm bán hoặc hub cụ thể, kiểm tra một điểm bán đang hoạt động hay đã tạm ngừng, xem một điểm bán có bao nhiêu nhân viên, hoặc xem toàn bộ điểm bán thuộc phạm vi quản lý của mình. |
| **Trước khi bắt đầu** | Bạn đã đăng nhập và được cấp quyền xem điểm bán. Không có quyền này thì mục **Quản lý cửa hàng** không xuất hiện trong menu. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1HWaNsIBkqJhQf_CFStSJf-IvgQksYStp/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1HWaNsIBkqJhQf_CFStSJf-IvgQksYStp/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Vận hành** › **Quản lý cửa hàng**.


    **Vận hành** nằm gần cuối danh sách menu bên trái — cuộn xuống, hoặc gõ *quản lý cửa hàng* vào ô **Tìm menu** ở đầu danh sách.

    ![Đường vào chức năng: menu Vận hành rồi Quản lý cửa hàng](img/hd_00_menu.png){ loading=lazy }

    Màn hình mở ra bảng **Danh sách điểm bán**, kèm tổng số điểm bán trong phạm vi của bạn ngay trên tiêu đề — ví dụ *Danh sách điểm bán (Tổng số: 1.284)*.

    ![Màn hình danh sách điểm bán](img/hd_01_danh_sach.png){ loading=lazy }

2. Gõ tên hoặc mã điểm bán vào ô **Tìm theo tên, mã điểm bán**.

    Bạn gõ được một phần tên, không cần gõ đủ và không cần gõ dấu tiếng Việt chính xác từ đầu. **Không cần bấm Enter** — ngừng gõ khoảng nửa giây là hệ thống tự tìm.

3. Thu hẹp kết quả bằng ba bộ lọc bên cạnh ô tìm kiếm:

    - **Phân loại** — **Pos mini**, **Pos plus** hoặc **Hub**.
    - **Trạng thái** — **Đang hoạt động** hoặc **Tạm ngừng**.
    - **Bưu điện tỉnh** rồi **Bưu điện phường / xã** — lọc theo đơn vị bưu điện chủ quản. Mỗi đơn vị hiện kèm **mã đơn vị đứng trước tên**, gõ mã để tìm nhanh.

    ![Vùng tìm kiếm và bộ lọc](img/hd_02_bo_loc.png){ loading=lazy }

4. Bấm dấu **x** trên một bộ lọc để bỏ điều kiện đó, hoặc chọn giá trị khác để lọc lại. Mỗi lần đổi điều kiện, danh sách tự quay về trang 1.

5. Đọc kết quả trên bảng. Bảng có 10 cột, màn hình hẹp thì **kéo ngang** để xem hết; cột **Hành động** luôn đứng yên bên phải.

## Kết quả

Bảng hiển thị các điểm bán khớp điều kiện. Không có điểm bán nào khớp thì bảng để trống.

### Các cột trong bảng

| Cột | Nội dung | Cần biết |
|---|---|---|
| STT | Số thứ tự | Đánh số tiếp theo trang, sang trang 2 không quay về 1 |
| Tên điểm bán / hub | Tên hiển thị | |
| Mã điểm | Mã định danh do đơn vị cấp | Dùng mã này khi đối chiếu với chứng từ |
| Phân loại | **Pos mini**, **Pos plus** hoặc **Hub** | |
| Bưu điện Xã | Đơn vị bưu điện cấp xã chủ quản | |
| Bưu điện Tỉnh | Đơn vị bưu điện cấp tỉnh chủ quản | |
| SĐT người quản lý | Số điện thoại người phụ trách | Chưa khai thì hiện dấu **-** |
| Trạng thái | Thẻ màu xanh **Đang hoạt động** hoặc màu vàng **Tạm ngừng** | Hiện **Không xác định** nghĩa là dữ liệu điểm bán có vấn đề, báo quản trị hệ thống |
| Số lượng nhân viên | Số nhân viên đang gắn với điểm bán, kèm liên kết **Xem danh sách** | Hub luôn hiện dấu **-** vì hub không gắn nhân viên |
| Hành động | Bốn biểu tượng: **Chi tiết**, **Sửa**, **Thiết lập** (bánh răng xanh lá), **Gắn nhân viên** (mắt xích) | Chỉ hiện biểu tượng ứng với quyền bạn có. Dòng Hub **không có** hai biểu tượng **Thiết lập** và **Gắn nhân viên**, vì hub không bán hàng và không gắn nhân viên |

*Bảng: Các cột trên màn hình danh sách điểm bán*{ .tbl-cap }

**Xem nhiều hơn 10 dòng:** Mặc định mỗi trang 10 dòng. Thanh phân trang ở giữa cuối bảng cho phép chuyển trang, và ô chọn bên cạnh cho phép tăng số dòng mỗi trang.

!!! tip "Mẹo"

    Bộ lọc **Bưu điện phường / xã** chỉ liệt kê các xã thuộc tỉnh bạn đã chọn ở **Bưu điện tỉnh**. Chọn tỉnh trước, rồi mới chọn xã.


!!! tip "Mẹo"

    Muốn biết nhanh một điểm bán có những ai, bấm **Xem danh sách** ngay ở cột **Số lượng nhân viên** — không cần mở màn hình Chi tiết.


!!! warning "Lưu ý"

    Bạn chỉ thấy các điểm bán trong phạm vi quản lý của mình. Người dùng cấp tỉnh chỉ thấy điểm bán thuộc tỉnh mình, người dùng Tổng công ty thấy toàn chuỗi. Tìm không ra một điểm bán **không có nghĩa là nó không tồn tại** — có thể nó nằm ngoài phạm vi của bạn. Trường hợp này liên hệ đơn vị cấp trên.


!!! warning "Lưu ý"

    Màn hình này hiển thị điểm bán ở **mọi trạng thái**, kể cả đang tạm ngừng. Các màn hình khác trong hệ thống thường chỉ hiện điểm bán **đang hoạt động** — nên một điểm bán thấy được ở đây mà không thấy ở nơi khác thì rất có thể nó đang tạm ngừng.



---

<p class="kw">Từ khóa tìm kiếm: tìm điểm bán, tra cứu cửa hàng, lọc điểm bán, danh sách hub, tìm theo mã điểm, xem điểm bán tạm ngừng</p>
