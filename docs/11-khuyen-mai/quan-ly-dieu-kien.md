---
title: "Quản lý điều kiện đơn hàng"
description: "Khuyến mại – Quản lý điều kiện đơn hàng"
---

# Quản lý điều kiện đơn hàng

<span class="doc-code">Hướng dẫn 11.8 · Khuyến mại</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi ưu đãi chỉ áp dụng cho đơn đạt một ngưỡng tiền nhất định, hoặc đơn phải có sẵn một số sản phẩm cụ thể. Điều kiện khai một lần và dùng lại được cho nhiều chương trình. |
| **Trước khi bắt đầu** | Bạn cần quyền quản lý điều kiện. Nếu điều kiện có ràng buộc sản phẩm thì sản phẩm phải đã được khai báo trong phân hệ **Sản phẩm**. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/17_dUF2awdnWELB6M3TZ3gw7SwmMVUrFZ/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/17_dUF2awdnWELB6M3TZ3gw7SwmMVUrFZ/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Khuyến mãi** › **Danh sách điều kiện**.

    ![Màn hình Danh sách điều kiện](img/hd_30_danh_sach_dieu_kien.png){ loading=lazy }

2. Bấm **Thêm điều kiện** ở góc trên bên phải.

    ![Nút Thêm điều kiện ở góc trên bên phải được khoanh](img/hd_31_nut_them_dieu_kien.png){ loading=lazy }

3. Màn hình **Thêm mới điều kiện đơn hàng** mở ra.

    ![Màn hình Thêm mới điều kiện đơn hàng](img/hd_32_man_them_dieu_kien.png){ loading=lazy }

Các trường của màn hình thêm điều kiện:

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Tên điều kiện** | Có | Gõ tên gợi nhớ, ví dụ *Hóa đơn từ 1.000.000đ trở lên và gồm 1 sản phẩm A, 2 sản phẩm B*. Tên này là thứ bạn sẽ chọn khi lập chương trình, nên đặt càng rõ càng dễ dùng. |
| **Điều kiện giá trị đơn hàng trước giảm** | Không | Đã chọn sẵn một phương án. Chọn **Tính theo giá trị tối thiểu của tổng đơn hàng**, **Tính theo giá trị tổng số tiền của các sản phẩm được cài đặt yêu cầu**, hoặc **Không áp dụng**. |
| Ô nhập số tiền | Có, khi không chọn **Không áp dụng** | Nhập số tiền, phải lớn hơn 0. |
| Cách xử lý sản phẩm ràng buộc | Không | Chọn **Cần có các sản phẩm được cài đặt** hoặc **Không yêu cầu**. |
| Ô chọn loại sản phẩm | Có, khi có yêu cầu sản phẩm | Chọn loại mặt hàng trước khi tìm. |
| Ô tìm sản phẩm | Có, khi có yêu cầu sản phẩm | Tìm theo tên hoặc mã sản phẩm rồi chọn để thêm dòng vào bảng bên dưới. |
| **Số lượng** (trên từng dòng sản phẩm) | Có | Nhập số lượng tối thiểu của sản phẩm đó trong đơn. |

*Bảng: Các trường của màn hình Thêm mới điều kiện đơn hàng*{ .tbl-cap }

4. Nhập **Tên điều kiện**.

5. Ở mục **Điều kiện giá trị đơn hàng trước giảm**, chọn cách tính ngưỡng tiền rồi nhập số tiền vào ô bên dưới.

    ![Ba lựa chọn cách tính ngưỡng giá trị đơn hàng được khoanh](img/hd_33_nguong_gia_tri.png){ loading=lazy }

6. Cần đơn phải có sẵn sản phẩm nhất định thì chọn **Cần có các sản phẩm được cài đặt**, sau đó tìm và thêm từng sản phẩm vào bảng, nhập **Số lượng** cho mỗi dòng.

7. Bấm **Xác nhận**.

8. Cần sửa điều kiện thì bấm biểu tượng **Chỉnh sửa** ở cột **Hành động**; cần bỏ thì bấm biểu tượng **Xóa** màu đỏ rồi xác nhận.

    ![Biểu tượng xoá ở cột Hành động được khoanh](img/hd_34_nut_xoa_dieu_kien.png){ loading=lazy }

## Kết quả

Hệ thống báo *"Thêm thành công"* (hoặc *"Cập nhật thành công"*) và làm mới danh sách. Điều kiện mới xuất hiện trong danh sách và chọn được ở trường **Điều kiện áp dụng** khi lập chương trình.

!!! warning "Lưu ý"

    Hai cách tính ngưỡng khác nhau ở chỗ lấy số nào so với ngưỡng. **Tính theo giá trị tối thiểu của tổng đơn hàng** so với tiền của **cả đơn**. **Tính theo giá trị tổng số tiền của các sản phẩm được cài đặt yêu cầu** chỉ cộng tiền của **các sản phẩm bạn liệt kê** rồi so với ngưỡng — phần còn lại của đơn không được tính.


!!! warning "Lưu ý"

    Nhập ngưỡng bằng 0 hoặc để trống thì hệ thống báo *"Vui lòng nhập giá trị lớn hơn 0. Nếu không muốn áp dụng vui lòng chọn Không áp dụng"*. Không cần ngưỡng tiền thì chọn hẳn **Không áp dụng**, đừng để 0.


!!! warning "Lưu ý"

    Bật yêu cầu sản phẩm mà chưa thêm sản phẩm nào thì hệ thống báo *"Vui lòng thêm ít nhất 01 sản phẩm"* và không cho lưu.


!!! tip "Mẹo"

    Đặt tên điều kiện theo đúng nội dung ràng buộc, ví dụ *Hoá đơn từ 300.000đ*, thay vì *Điều kiện 1*. Lúc lập chương trình bạn chỉ thấy tên trong ô chọn, không thấy chi tiết bên trong.



---

<p class="kw">Từ khóa tìm kiếm: điều kiện đơn hàng, ngưỡng giá trị đơn, hoá đơn tối thiểu, sản phẩm bắt buộc trong đơn, khai điều kiện khuyến mại</p>
