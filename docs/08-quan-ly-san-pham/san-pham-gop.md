---
title: "Quản lý sản phẩm gộp"
description: "Quản lý sản phẩm – Quản lý sản phẩm gộp"
---

# Quản lý sản phẩm gộp

<span class="doc-code">Hướng dẫn 08.9 · Quản lý sản phẩm</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần bán một bộ hàng gồm nhiều mặt hàng dưới một mã duy nhất — ví dụ combo quà tết, bộ văn phòng phẩm — và muốn hệ thống tự trừ tồn của từng mặt hàng thành phần khi bán bộ đó. |
| **Trước khi bắt đầu** | Bạn cần quyền quản trị sản phẩm và phải đang đứng ở cấp Tổng công ty. **Các sản phẩm thành phần phải được khai báo trước** — xem [Thêm sản phẩm mới](../08-quan-ly-san-pham/them-san-pham.md). Danh mục cho sản phẩm gộp cũng phải có sẵn. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1TsNMpNIgaezfYrqVNclg250YCxbisvqJ/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1TsNMpNIgaezfYrqVNclg250YCxbisvqJ/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Sản phẩm** › **Combo sản phẩm**.

2. Màn hình **Quản lý Sản phẩm gộp** hiển thị danh sách nhóm theo đường dẫn danh mục, tương tự màn hình sản phẩm. Có hai thẻ: **Sản phẩm gộp** và **Sản phẩm gộp tự doanh**.

    ![Màn hình Quản lý Sản phẩm gộp](img/hd_24_san_pham_gop.png){ loading=lazy }

3. Bấm **Thêm mới** ở thanh tiêu đề.

4. Màn hình **Thêm mới sản phẩm gộp** mở ra, gồm bốn khối: **Thông tin cơ bản**, **Sản phẩm**, **Thông tin vật lý** và **Thông tin thêm**. Điền khối **Thông tin cơ bản** theo bảng dưới.

    ![Màn hình Thêm mới sản phẩm gộp](img/hd_25_them_san_pham_gop.png){ loading=lazy }

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Tên sản phẩm gộp** | Có | Tên bộ hàng sẽ hiện khi bán. |
| **Danh mục** | Có | Chọn **danh mục cấp cuối**. Chưa có thì bấm **Thêm danh mục** để tạo ngay. |
| **Mã SKU** | Có | Hệ thống điền sẵn một mã ngẫu nhiên, sửa lại theo quy ước. Bấm bánh răng bên phải để sinh mã mới. |
| **Mã vạch** | Có | Gõ hoặc quét mã vạch của bộ hàng. Bấm bánh răng để sinh mã ngẫu nhiên. |
| **Mã barcode phụ** | Không | Các mã vạch khác cùng trỏ về bộ này. Mỗi mã kết thúc bằng phím Enter. |
| **Mã kế toán** | Có | Mã dùng để hạch toán, do kế toán cấp. |
| **Thương hiệu** | Không | Chọn trong danh sách. Chưa có thì bấm **Thêm thương hiệu**. |
| **Loại đơn vị quản lý** | Có | **Tập trung** hoặc **Tự doanh**. Mặc định **Tập trung**. |
| **Đơn vị quản lý** | Có | Điền sẵn theo cấp của bạn và **khoá không cho sửa**. |
| **Phân nhóm báo cáo** | Không | Nhóm dùng để thống kê báo cáo. |
| **Loại hàng hóa / vật tư** | Không | **Không phân loại**, **Hàng hóa** hoặc **Vật tư, ấn phẩm**. Mặc định **Không phân loại**. |
| **Hình thức phân phối** | Có | **Mua bán** hoặc **Ký gửi**. Mặc định **Mua bán**. Chọn **Ký gửi** thì hiện thêm **Loại hàng ký gửi**. **Không sửa được sau khi lưu.** |
| **Tích điểm** | Không | Bật khi bộ hàng này được cộng điểm cho khách. |
| **Đơn vị** | Có | Đơn vị tính của cả bộ, ví dụ *Bộ* hoặc *Combo*. Nằm ở khối **Sản phẩm**. |
| **Thêm sản phẩm vào sản phẩm gộp** | Có | Chọn các sản phẩm thành phần. Phải có ít nhất một thành phần. Nằm ở khối **Sản phẩm**. |

*Bảng: Các trường của màn hình Thêm mới sản phẩm gộp*{ .tbl-cap }

5. Ở khối **Sản phẩm**, nhập **Đơn vị** rồi chọn sản phẩm ở ô **Thêm sản phẩm vào sản phẩm gộp**.

    Sản phẩm được chọn có nhiều phân loại thì bạn phải chọn thêm phân loại và đơn vị, nếu không nút **Thêm sản phẩm** vẫn bị khoá.

6. Bấm **Thêm sản phẩm** để đưa mặt hàng vào bảng thành phần, rồi nhập **Số lượng** cho từng dòng. Lặp lại cho từng thành phần.

    Bảng thành phần gồm các cột **Tên sản phẩm**, **Phân loại**, **Số lượng**, **Đơn vị** và cột xoá.

7. Điền **Thông tin vật lý** và **Thông tin thêm** (thuộc tính, ảnh sản phẩm, mô tả) nếu cần. Các phần này không bắt buộc.

8. Bấm **Xác nhận** ở góc trên bên phải màn hình.

## Kết quả

Hệ thống báo *Thêm thành công*, màn hình đóng lại và sản phẩm gộp mới xuất hiện trong danh sách với trạng thái **Kích hoạt**.

**Xem chi tiết:** Bấm vào tên sản phẩm gộp. Màn hình **Chi tiết sản phẩm gộp** hiển thị **Thông tin chung**, **Thông tin vật lý** và **Danh sách sản phẩm** thành phần. Bấm **Chỉnh sửa** ở góc trên bên phải để sửa.

![Màn hình Chi tiết sản phẩm gộp](img/hd_26_chi_tiet_san_pham_gop.png){ loading=lazy }

**Sửa, ngừng kích hoạt, xoá:** Menu **Thao tác** trên từng dòng có **Xem chi tiết**, **Cấu hình ngừng kích hoạt** (hoặc **Cập nhật cấu hình ngừng kích hoạt** và **Kích hoạt lại** khi sản phẩm đang ngừng) và **Xóa**. Cách làm giống sản phẩm thường, xem [Ngừng kích hoạt sản phẩm theo khu vực và kích hoạt lại](../08-quan-ly-san-pham/ngung-kich-hoat.md) và [Xoá sản phẩm](../08-quan-ly-san-pham/xoa-san-pham.md).

!!! warning "Lưu ý"

    Số lượng thành phần bạn nhập được hệ thống **quy đổi về đơn vị gốc** khi lưu. Ví dụ khai 2 Hộp mà 1 Hộp = 20 Chiếc thì hệ thống lưu 40 Chiếc — số hiện lại sau khi lưu có thể khác số bạn vừa gõ, đó là đúng chứ không phải lỗi.


!!! warning "Lưu ý"

    Khi **sửa** sản phẩm gộp, các thành phần bạn bấm xoá **chỉ thực sự bị gỡ sau khi bấm Xác nhận**. Đóng màn hình giữa đường thì danh sách thành phần vẫn nguyên như cũ.


!!! warning "Lưu ý"

    Bán được bao nhiêu bộ phụ thuộc vào tồn của **thành phần yếu nhất**. Thành phần nào thiếu tồn thì hệ thống chặn ngay lúc bán với thông báo dạng *Chỉ còn … bộ có thể bán, do sản phẩm thành phần … không đủ tồn*. Kiểm tồn các thành phần trước khi đưa combo lên bán.


!!! tip "Mẹo"

    Màn hình sản phẩm gộp **không có trường VAT** — thuế được tính theo từng sản phẩm thành phần. Đây là điểm khác so với màn hình thêm sản phẩm thường.



---

<p class="kw">Từ khóa tìm kiếm: sản phẩm gộp, combo, bộ sản phẩm, sản phẩm thành phần, combo quà tặng</p>
