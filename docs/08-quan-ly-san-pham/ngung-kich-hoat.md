---
title: "Ngừng kích hoạt sản phẩm theo khu vực và kích hoạt lại"
description: "Quản lý sản phẩm – Ngừng kích hoạt sản phẩm theo khu vực và kích hoạt lại"
---

# Ngừng kích hoạt sản phẩm theo khu vực và kích hoạt lại

<span class="doc-code">Hướng dẫn 08.4 · Quản lý sản phẩm</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi một sản phẩm không còn được bán ở một số khu vực — ví dụ mặt hàng theo mùa chỉ bán ở vài tỉnh, hoặc hàng bị thu hồi trong một địa bàn — nhưng bạn không muốn xoá sản phẩm khỏi danh mục vì còn dữ liệu bán hàng cũ. |
| **Trước khi bắt đầu** | Bạn cần quyền sửa sản phẩm và phải đang đứng ở cấp Tổng công ty. Xác định trước danh sách bưu điện tỉnh, bưu điện xã hoặc điểm bán sẽ ngừng bán. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1y6voSmKuJBACDETkOuDx3DX_ZK-Oyetj/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1y6voSmKuJBACDETkOuDx3DX_ZK-Oyetj/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Trên màn hình danh sách sản phẩm, tìm sản phẩm cần xử lý rồi mở menu **Thao tác** ở cột **Hành động**.

2. Chọn **Cấu hình ngừng kích hoạt**.

    Sản phẩm đã có cấu hình sẵn thì mục này mang tên **Cập nhật cấu hình ngừng kích hoạt**.

    ![Menu Thao tác với mục Cấu hình ngừng kích hoạt được khoanh](img/hd_12_menu_thao_tac.png){ loading=lazy }

3. Màn hình **Chọn phạm vi ngừng bán** mở ra, kèm tên sản phẩm trên tiêu đề. Nhập **Lý do ngừng bán** nếu cần — trường này không bắt buộc.

4. Ở mục **Áp dụng cho**, chọn cấp phạm vi: **Bưu điện tỉnh**, **Bưu điện xã** hoặc **Điểm bán**. Mặc định là **Điểm bán**.

    ![Màn hình Chọn phạm vi ngừng bán](img/hd_13_chon_pham_vi.png){ loading=lazy }

5. Tích chọn các đơn vị trong ba cột **CẤP TỈNH**, **CẤP XÃ / PHƯỜNG** và **ĐIỂM BÁN**.

    Ba cột phụ thuộc nhau: phải chọn tỉnh trước thì cột xã mới có dữ liệu, chọn xã trước thì cột điểm bán mới có dữ liệu. Dùng ô **Tìm kiếm** trong từng cột khi danh sách dài, hoặc ô **Lọc theo vùng** phía trên để thu hẹp theo vùng địa lý.

6. Bấm **Áp dụng** ở góc dưới bên phải màn hình.

## Kết quả

Hệ thống báo *Áp dụng phạm vi khu vực thành công*. Trong danh sách, trạng thái sản phẩm đổi sang **Khóa một phần** nếu bạn chỉ chọn một số khu vực, hoặc **Ngừng kích hoạt** nếu phạm vi bao trọn hệ thống.

![Trạng thái Khóa một phần trong cột Trạng thái của danh sách](img/hd_14_trang_thai.png){ loading=lazy }

**Kích hoạt lại sản phẩm:** Mở menu **Thao tác** của sản phẩm đang ngừng kích hoạt rồi chọn **Kích hoạt lại**. Hệ thống hỏi *Bạn có chắc chắn muốn kích hoạt lại sản phẩm không?* — bấm **Đồng ý** thì toàn bộ cấu hình ngừng bán bị gỡ và sản phẩm trở lại trạng thái **Kích hoạt** ở mọi khu vực.

**Gỡ riêng cấu hình hiện tại:** Trên màn hình cấu hình, bỏ tích hết các khu vực rồi bấm **Áp dụng** — hệ thống báo *Đã xóa cấu hình ngừng bán hiện tại*.

!!! warning "Lưu ý"

    Chưa chọn khu vực nào mà bấm **Áp dụng** thì hệ thống nhắc *Vui lòng chọn ít nhất một phạm vi khu vực* và không lưu gì.


!!! warning "Lưu ý"

    Có những khu vực bạn **không bỏ tích được** — đó là các khu vực đã bị ngừng bán ở mức **danh mục**, sản phẩm chỉ thừa hưởng lại. Cố bỏ tích thì hệ thống báo *Không thể bỏ chọn các phạm vi ngừng bán được kế thừa từ danh mục!* và chặn lưu. Muốn mở lại các khu vực đó thì phải sửa cấu hình của danh mục, xem [Quản lý danh mục sản phẩm](../08-quan-ly-san-pham/quan-ly-danh-muc.md).


!!! tip "Mẹo"

    Tích ô **Hiển thị các đơn vị đã chọn** ở đầu màn hình để chỉ xem những đơn vị đang bị ngừng bán — nhanh hơn cuộn cả cây tổ chức để đối chiếu.



---

<p class="kw">Từ khóa tìm kiếm: ngừng bán, ngừng kích hoạt, khoá sản phẩm, kích hoạt lại, phạm vi khu vực, khóa một phần</p>
