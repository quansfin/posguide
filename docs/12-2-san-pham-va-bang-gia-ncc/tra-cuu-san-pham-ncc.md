---
title: "Tra cứu mặt hàng của nhà cung cấp"
description: "Sản phẩm và bảng giá nhà cung cấp – Tra cứu mặt hàng của nhà cung cấp"
---

# Tra cứu mặt hàng của nhà cung cấp

<span class="doc-code">Hướng dẫn 12.2.1 · Sản phẩm và bảng giá nhà cung cấp</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bạn cần biết một nhà cung cấp đang cung cấp những mặt hàng nào, giá nhập hiện tại là bao nhiêu, và mặt hàng nào đang lấy giá từ bảng giá đã quá hạn. |
| **Trước khi bắt đầu** | Bạn cần quyền xem danh sách sản phẩm nhà cung cấp và đã biết nhà cung cấp cần tra. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/135f0z5_aCVWEQPsl-nzrHP_wsJWNQNKL/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/135f0z5_aCVWEQPsl-nzrHP_wsJWNQNKL/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Nhà cung cấp** › **Nhà cung cấp**, tìm nhà cung cấp cần xem.

    ![Đường vào chức năng: menu Nhà cung cấp rồi mục Nhà cung cấp](img/hd_00_menu.png){ loading=lazy }

2. Bấm **Sản phẩm** ở cột **Sản phẩm** của dòng nhà cung cấp đó.

    ![Nút Sản phẩm ở cột Sản phẩm trên danh sách nhà cung cấp được khoanh](img/hd_03_nut_san_pham.png){ loading=lazy }

3. Gõ mã SKU, tên sản phẩm, hoặc mã, tên hàng của nhà cung cấp vào ô **Tìm theo SKU / tên SP / mã, tên NCC** rồi nhấn phím Enter.

    ![Ô Tìm theo SKU / tên SP / mã, tên NCC được khoanh](img/hd_04_o_tim_san_pham.png){ loading=lazy }

4. Đọc kết quả trong bảng: tên sản phẩm, mã SKU, hình thức mua đứt hay ký gửi, đơn vị tính, nguồn cung cấp, giá nhập, có phải nhà cung cấp mặc định không, và ngày cập nhật gần nhất.

5. Trỏ chuột vào biểu tượng cảnh báo màu vàng ở cột **Giá nhập** để biết mặt hàng nào đang lấy giá từ bảng giá đã cũ.

    ![Biểu tượng cảnh báo giá hết hiệu lực ở cột Giá nhập được khoanh](img/hd_05_canh_bao_gia.png){ loading=lazy }

!!! tip "Mẹo"

    Mỗi dòng mặt hàng có biểu tượng **Sửa mã / tên SP của NCC** để ghi **Mã SP của NCC** và **Tên SP của NCC** — đúng mã, tên mà nhà cung cấp dùng. Đơn đặt hàng in và gửi email theo mã này, nên khai đủ để nhà cung cấp nhận đúng hàng.


!!! tip "Mẹo"

    Nút **Mapping tên hàng NCC** ở góc trên mở màn **Tên hàng trên hoá đơn nhà cung cấp**: ghép tên hàng và đơn vị tính in trên hoá đơn điện tử của NCC với SKU của hệ thống, để đối soát hoá đơn tự nhận ra đúng sản phẩm. Thay đổi áp dụng cho lần đối soát sau.


## Kết quả

Bảng hiển thị các mặt hàng khớp từ khoá tìm kiếm kèm giá nhập đang áp dụng cho đơn vị của bạn.

!!! warning "Lưu ý"

    Biểu tượng cảnh báo ở cột **Giá nhập** nghĩa là giá đó lấy từ **bảng giá đã hết hiệu lực** — con số vẫn hiện nhưng không còn là giá được duyệt. Gặp mặt hàng như vậy thì phải lập bảng giá mới trước khi đặt hàng, xem công việc [Lập bảng giá nhà cung cấp](../12-2-san-pham-va-bang-gia-ncc/lap-bang-gia.md).


!!! warning "Lưu ý"

    Cột **Nguồn cung cấp** cho biết cấp nào khai báo mặt hàng này. Mặt hàng do Tổng công ty khai thì đơn vị cấp dưới dùng chung, không tự gỡ được.


!!! tip "Mẹo"

    Cột **Mặc định** ghi **Có** nghĩa là khi lập đơn đặt hàng cho mặt hàng đó, hệ thống chọn sẵn nhà cung cấp này. Mỗi mặt hàng nên có đúng một nhà cung cấp mặc định để nhân viên không phải cân nhắc lúc lập đơn.


!!! tip "Mẹo"

    Cột **Hình thức** phân biệt **Mua đứt** và **Ký gửi**. Hàng ký gửi có cách theo dõi công nợ khác hẳn, nên hãy kiểm cột này trước khi đối chiếu tiền với nhà cung cấp.



---

<p class="kw">Từ khóa tìm kiếm: sản phẩm nhà cung cấp, mặt hàng ncc, giá nhập, tra cứu sku ncc, giá hết hiệu lực</p>
