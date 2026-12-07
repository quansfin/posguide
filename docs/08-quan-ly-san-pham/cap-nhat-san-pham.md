---
title: "Xem chi tiết và cập nhật sản phẩm"
description: "Quản lý sản phẩm – Xem chi tiết và cập nhật sản phẩm"
---

# Xem chi tiết và cập nhật sản phẩm

<span class="doc-code">Hướng dẫn 08.3 · Quản lý sản phẩm</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần kiểm tra đầy đủ thông tin một sản phẩm, hoặc sửa lại thông tin đã khai sai hay đã thay đổi. |
| **Trước khi bắt đầu** | Xem chi tiết cần quyền xem sản phẩm. Muốn sửa thì cần thêm quyền sửa sản phẩm và phải đang đứng ở cấp Tổng công ty. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1t6LGfdjd_fhItWQHt3UXtnKkA6vqOIC2/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1t6LGfdjd_fhItWQHt3UXtnKkA6vqOIC2/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Trên màn hình danh sách sản phẩm, bấm vào **tên sản phẩm** cần xem. Hoặc mở menu **Thao tác** ở cột **Hành động** rồi chọn **Xem chi tiết**.

2. Màn hình **Chi tiết sản phẩm** mở ra, gồm các nhóm: **Thông tin chung**, **Quy đổi đơn vị**, danh sách biến thể, thông tin vật lý, và với sản phẩm sản xuất là thêm công thức nguyên liệu.

    ![Màn hình Chi tiết sản phẩm với nút Sửa thông tin ở góc trên bên phải](img/hd_10_chi_tiet.png){ loading=lazy }

3. Muốn sửa thì bấm **Sửa thông tin** ở góc trên bên phải màn hình chi tiết.

4. Màn hình **Cập nhật sản phẩm** mở ra với dữ liệu hiện có đã nạp sẵn. Sửa các trường cần thay đổi.

    ![Màn hình Cập nhật sản phẩm với dữ liệu đã nạp sẵn](img/hd_11_cap_nhat.png){ loading=lazy }

5. Bấm **Cập nhật** ở góc dưới bên phải màn hình.

## Kết quả

Hệ thống báo *Cập nhật thành công*, màn hình đóng lại và danh sách hiển thị thông tin mới.

Bố cục màn hình cập nhật giống màn hình thêm mới, nên các quy tắc nhập từng trường xem ở [Thêm sản phẩm mới](../08-quan-ly-san-pham/them-san-pham.md). Điểm khác biệt là các trường sau **không sửa được**:

| Trường | Vì sao không sửa được |
|---|---|
| **Đơn vị quản lý** | Gắn với cấp đơn vị đã khai lúc tạo sản phẩm |
| **Hình thức phân phối** | Đổi Mua bán thành Ký gửi (hoặc ngược lại) làm sai toàn bộ số liệu giá vốn và công nợ đã ghi |
| **SKU**, **Mã barcode**, **Mã barcode phụ** — khi sản phẩm có biến thể | Ba trường này khai theo từng biến thể ở bảng bên dưới; ô ở khối trên hiện chữ *Quản lý theo biến thể bên dưới* và bị khoá |
| **Phương pháp tính giá vốn** — với hàng **Ký gửi** | Hàng ký gửi tính giá vốn theo bảng giá của nhà cung cấp, không chọn phương pháp được |

*Bảng: Các trường không sửa được ở màn hình Cập nhật sản phẩm*{ .tbl-cap }

Màn hình cập nhật có thêm một trường không có ở màn hình thêm mới: **Giá trị cảnh báo** — ngưỡng tồn kho để hệ thống nhắc nhập thêm hàng.

!!! warning "Lưu ý"

    Đổi **Phương pháp tính giá vốn** của sản phẩm đang quản lý tồn kho, hệ thống sẽ hỏi lại một lần nữa và cảnh báo rằng việc này **có thể ảnh hưởng tới báo cáo doanh thu và lợi nhuận**. Riêng khi đổi từ **Bình quân gia quyền** sang **FIFO**, sản phẩm không quản lý theo lô sẽ được hệ thống gom về **một lô mặc định**. Bấm **Đồng ý** thì mới đổi, bấm huỷ thì hệ thống trả lại phương pháp cũ.


!!! tip "Mẹo"

    Sản phẩm hiện trạng thái **Khóa một phần** thì thông tin sản phẩm vẫn sửa bình thường — phạm vi khu vực ngừng bán là cấu hình riêng, sửa ở [Ngừng kích hoạt sản phẩm theo khu vực và kích hoạt lại](../08-quan-ly-san-pham/ngung-kich-hoat.md).



---

<p class="kw">Từ khóa tìm kiếm: xem chi tiết sản phẩm, sửa sản phẩm, cập nhật sản phẩm, đổi phương pháp giá vốn</p>
