---
title: "Lập phiếu nhập kho"
description: "Nhập, xuất và chuyển kho – Lập phiếu nhập kho"
---

# Lập phiếu nhập kho

<span class="doc-code">Hướng dẫn 04.3.2 · Nhập, xuất và chuyển kho</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi hàng về kho và cần ghi tăng tồn: hàng mua từ nhà cung cấp, hàng nhập tay, hàng nhận lại từ nhân viên hoặc khách hàng. |
| **Trước khi bắt đầu** | Bạn cần quyền tạo phiếu nhập kho. Có sẵn hoá đơn hoặc biên bản giao hàng để đối chiếu số lượng, giá nhập; nếu hàng thuộc đơn đặt hàng nhà cung cấp thì có mã phiếu đặt hàng. Sản phẩm không nằm trong phạm vi kho đang bị khoá. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/14Rrngc6TXZhnF69X0TYrpEOQ9JV7CMUM/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/14Rrngc6TXZhnF69X0TYrpEOQ9JV7CMUM/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Ở màn hình **Lịch sử xuất nhập kho**, bấm **Nhập kho** ở góc trên bên phải.

    ![Nút Nhập kho](img/hd_07_nut_nhap_kho.png){ loading=lazy }

2. Màn hình **Phiếu nhập kho** mở ra. Nhập các trường ở khối **Thông tin phiếu nhập kho** theo bảng dưới.

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Điểm bán / kho** | Có với cấp trên điểm bán | Chọn điểm bán và kho sẽ nhận hàng. Cấp điểm bán không thấy trường này. |
| **Mã hoá đơn / chứng từ** | Có | Gõ mã hoá đơn hoặc số chứng từ của hàng về. |
| **Thời gian tạo phiếu** | Có | Mặc định là thời điểm hiện tại. Không được thuộc kỳ kho đã chốt. |
| **Nhập từ** | Có | Chọn đối tượng giao hàng: nhà cung cấp, nhân viên hoặc khách hàng. Lựa chọn này quyết định trường tiếp theo. |
| **Nhà cung cấp** | Có khi chọn nhập từ nhà cung cấp | Chọn nhà cung cấp trong danh mục. |
| **Nhân viên** | Có khi chọn nhập từ nhân viên | Chọn nhân viên giao hàng. |
| **Khách hàng** | Có khi chọn nhập từ khách hàng | Chọn khách trả hàng. |
| **Người nhập** | Có | Mặc định là người đang đăng nhập; đổi được sang nhân viên khác. |
| **Mã phiếu đặt hàng** | Không | Nhập mã phiếu đặt hàng nhà cung cấp để liên kết. Liên kết rồi, hệ thống nạp sẵn danh sách hàng và số lượng còn phải nhận. |
| **Ghi chú** | Không | Diễn giải thêm cho phiếu. |
| **Chứng từ** | Không | Đính kèm ảnh hoặc tệp hoá đơn, biên bản giao hàng. |

*Bảng: Các trường của màn hình Phiếu nhập kho*{ .tbl-cap }

   ![Khối thông tin phiếu nhập kho](img/hd_08_thong_tin_phieu_nhap.png){ loading=lazy }

3. Ở khối **Thông tin sản phẩm**, gõ tên hoặc mã vào ô **Tìm kiếm sản phẩm** rồi chọn sản phẩm cần nhập.

    ![Tìm và thêm sản phẩm vào phiếu](img/hd_09_them_san_pham.png){ loading=lazy }

4. Nhập cho từng dòng hàng: đơn vị tính, số lượng, mức giá nhập. Với hàng quản lý theo lô hoặc serial, bấm vào ô ở cột **Serial / Lô** để khai mã lô, hạn sử dụng và serial.

    ![Nhập số lượng, giá và lô cho từng dòng hàng](img/hd_10_dong_hang_nhap.png){ loading=lazy }

5. Đối chiếu khối **Bảng tính chi phí** ở bên phải: **Tổng tiền**, **VAT** nếu có, **Tổng tiền thanh toán**.

    ![Bảng tính chi phí của phiếu nhập](img/hd_11_bang_tinh_chi_phi.png){ loading=lazy }

6. Bấm **Tạo phiếu nháp** nếu chưa muốn ghi tăng tồn, hoặc bấm **Nhập kho** để ghi sổ ngay.

    ![Nút Nhập kho ở cuối màn hình phiếu](img/hd_12_nut_ghi_so_nhap.png){ loading=lazy }

7. Xác nhận ở màn hình **Xác nhận nhập kho**.

## Kết quả

Hệ thống hiện thông báo *Nhập kho thành công* (hoặc *Tạo phiếu nháp thành công* nếu bạn chỉ lưu nháp). Phiếu xuất hiện ở thẻ **Phiếu nhập kho** với trạng thái **Đã hoàn thành** hoặc **Nháp**; tồn kho và giá vốn của các sản phẩm trong phiếu được cập nhật theo phương pháp giá vốn của từng sản phẩm.

!!! warning "Lưu ý"

    Sản phẩm tính giá vốn theo **giá tiêu chuẩn** bị ép giá nhập bằng giá đã khai báo; sản phẩm chưa khai giá tiêu chuẩn thì hệ thống **chặn nhập**. Sản phẩm tính giá theo **nhập trước xuất trước** hoặc **thực tế đích danh** bắt buộc có mã lô; hàng yêu cầu serial phải khai đủ serial bằng số lượng.


!!! warning "Lưu ý"

    Phiếu đã bấm **Nhập kho** là đã ghi sổ, **không xoá được**. Muốn sửa số lượng hay huỷ thì phải lập chứng từ điều chỉnh — xem hai công việc *Sửa phiếu nhập kho đã ghi sổ* và *Huỷ phiếu nhập kho đã ghi sổ*. Chỉ phiếu nháp mới xoá được.


!!! warning "Lưu ý"

    Với hàng ký gửi, giá trên bảng giá nhà cung cấp **đã gồm VAT**. Bật hoặc tắt nút VAT sai là giá vốn lệch mà hệ thống không báo gì.


!!! tip "Mẹo"

    Nhập hàng theo đơn đặt hàng thì hãy điền **Mã phiếu đặt hàng** trước khi thêm sản phẩm: hệ thống nạp sẵn danh sách hàng, số lượng đặt và số đã nhận trước đó, bạn chỉ cần sửa số thực nhận.



---

<p class="kw">Từ khóa tìm kiếm: lập phiếu nhập kho, nhập hàng vào kho, phiếu nhập, nhập kho từ nhà cung cấp</p>
