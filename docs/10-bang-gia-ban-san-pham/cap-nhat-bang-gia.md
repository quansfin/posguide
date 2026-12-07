---
title: "Cập nhật bảng giá đã lập"
description: "Bảng giá bán sản phẩm – Cập nhật bảng giá đã lập"
---

# Cập nhật bảng giá đã lập

<span class="doc-code">Hướng dẫn 10.3 · Bảng giá bán sản phẩm</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần đổi giá của một vài sản phẩm, thêm hoặc bớt sản phẩm, gia hạn ngày kết thúc, hoặc thêm bớt đơn vị áp dụng của một bảng giá đã lập. |
| **Trước khi bắt đầu** | Bạn cần quyền sửa bảng giá **và** phải thuộc đúng đơn vị đã lập bảng giá đó. Nắm trước hệ quả: bảng giá đã phê duyệt mà bị sửa sẽ **quay lại trạng thái chờ phê duyệt**. |
| **Ai thực hiện** | [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1345BFfvg8zoMBqRwvcykctO8skomO-pB/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1345BFfvg8zoMBqRwvcykctO8skomO-pB/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Trên màn hình **Quản lý bảng giá**, tìm bảng giá cần sửa rồi bấm biểu tượng sửa ở cột **Thao tác**.

    ![Biểu tượng sửa ở cột Thao tác được khoanh](img/hd_17_nut_sua.png){ loading=lazy }

2. Màn hình **Sửa bảng giá** mở ra với dữ liệu đã nạp sẵn. Sửa các trường cần đổi ở thẻ **Thông tin chung**.

    ![Thẻ Thông tin chung của màn hình Sửa bảng giá với dữ liệu đã nạp sẵn](img/hd_18_man_sua.png){ loading=lazy }

Trường không sửa được và trường chỉ có ở màn hình sửa:

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Phương thức tính thuế VAT** | Không | Vẫn đổi được, nhưng chuyển sang **Đơn giá chưa bao gồm VAT** khi bảng giá còn combo thì hệ thống hỏi xác nhận xoá toàn bộ combo. |
| Bảng **Sản phẩm thêm mới** | — | Chỉ có ở màn hình sửa. Chứa các sản phẩm bạn vừa đưa vào trong lần sửa này, đặt phía trên bảng sản phẩm hiện có. |
| Bảng sản phẩm hiện có | — | Chỉ có ở màn hình sửa. Chứa các sản phẩm đã lưu trong bảng giá; sửa **Đơn giá** hoặc xoá dòng ngay tại đây. |
| Nút **Phê duyệt** | — | Chỉ hiện khi bảng giá đang **Chờ phê duyệt** và bạn có quyền phê duyệt. Nằm ở góc trên bên phải. |

*Bảng: Điểm khác của màn hình Sửa bảng giá*{ .tbl-cap }

Các trường còn lại giống hệt màn hình thêm mới — xem bảng trường ở công việc [Lập bảng giá mới](../10-bang-gia-ban-san-pham/lap-bang-gia-moi.md).

3. Cần thêm bớt đơn vị thì chuyển sang thẻ **Phạm vi khu vực** rồi tích thêm hoặc bỏ tích đơn vị.

4. Cần đổi giá hoặc thêm bớt sản phẩm thì chuyển sang thẻ **Sản phẩm**. Sửa trực tiếp ô **Đơn giá** trên từng dòng; bấm biểu tượng xoá ở cột **Thao tác** để bỏ một dòng.

    ![Bảng sản phẩm hiện tại ở màn hình sửa, kèm ô nhập Đơn giá được khoanh](img/hd_28_hai_bang_san_pham.png){ loading=lazy }

5. Bấm **Lưu** ở thanh cuối trang, rồi bấm **Lưu** một lần nữa trên hộp xác nhận.

    ![Nút Lưu và nút Huỷ ở thanh cuối trang](img/hd_16_nut_luu.png){ loading=lazy }

## Kết quả

Hệ thống báo *"Cập nhật bảng giá thành công"* và đưa bạn về màn hình danh sách. Cột **Trạng thái phê duyệt** của bảng giá chuyển về **Chờ phê duyệt**.

!!! warning "Lưu ý"

    Đây là hệ quả dễ bị bỏ qua nhất: **bảng giá đã phê duyệt mà bạn sửa nội dung sẽ tự động quay về Chờ phê duyệt**, và giá cũ ngừng được dùng cho tới khi có người duyệt lại. Đừng sửa bảng giá đang chạy vào giờ cao điểm bán hàng nếu chưa hẹn được người duyệt.


!!! warning "Lưu ý"

    Chỉ đơn vị đã lập bảng giá mới sửa được. Bấm sửa một bảng giá của đơn vị khác thì hệ thống báo *"Bạn chỉ được sửa bảng giá do đơn vị mình tạo"* — không phải lỗi quyền của bạn mà là ranh giới đơn vị.


!!! warning "Lưu ý"

    Bỏ tích **hết** đơn vị ở thẻ **Phạm vi khu vực** thì hệ thống không cho lưu, báo *"Vui lòng chọn ít nhất một khu vực áp dụng"*. Muốn bảng giá thôi áp dụng ở mọi nơi thì dùng **Ngừng kích hoạt** hoặc xoá bảng giá, đừng bỏ trống phạm vi.


!!! tip "Mẹo"

    Xoá một sản phẩm rồi lại thêm nó vào trong **cùng một lần sửa** thì hệ thống giữ lại sản phẩm đó thay vì xoá — bạn không cần huỷ rồi làm lại từ đầu khi bấm xoá nhầm.



---

<p class="kw">Từ khóa tìm kiếm: sửa bảng giá, cập nhật bảng giá, đổi giá bán, thêm sản phẩm vào bảng giá đã có, bỏ đơn vị áp dụng</p>
