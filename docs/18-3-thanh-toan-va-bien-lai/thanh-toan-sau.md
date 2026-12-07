---
title: "Tạo đơn theo hình thức thanh toán sau"
description: "Thanh toán và biên lai – Tạo đơn theo hình thức thanh toán sau"
---

# Tạo đơn theo hình thức thanh toán sau

<span class="doc-code">Hướng dẫn 18.3.9 · Thanh toán và biên lai</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khách quen hoặc khách hợp đồng nhận hàng trước, thanh toán vào kỳ sau. Đơn hoàn tất, hàng xuất kho, nhưng chưa thu đồng nào. |
| **Trước khi bắt đầu** | Đơn **phải** đã gắn khách hàng định danh vì toàn bộ tiền ghi thành công nợ của khách đó. Nên có sự đồng ý của người quản lý điểm bán. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1wntwv3AkPavO7DoHl76fL5Rzg2z7fvpq/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1wntwv3AkPavO7DoHl76fL5Rzg2z7fvpq/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Chuẩn bị đơn như bình thường: thêm hàng, gắn khách hàng, áp ưu đãi nếu có.

2. Bấm **Thanh toán sau** ở khối tiền cuối cột bên phải màn hình bán hàng. Phím **F8** làm cùng việc này.

    ![Nút Thanh toán sau ở khối tiền cuối cột bên phải được khoanh](img/hd_24_nut_thanh_toan_sau.png){ loading=lazy }

3. Hệ thống kiểm tra hợp lệ rồi tạo đơn với số tiền phải thu bằng 0 và ghi nhận công nợ.

4. Kiểm lại đơn ở **Đơn hàng** › **Đơn hàng đã tạo**: đơn hiện với cột **Số tiền còn nợ** bằng đúng giá trị đơn.

    ![Danh sách đơn hàng với cột Số tiền còn nợ của đơn vừa ghi nợ](img/hd_25_don_con_no_tren_danh_sach.png){ loading=lazy }

## Kết quả

Hệ thống báo **Thanh toán thành công**, đơn được ghi nhận và tồn kho bị trừ như đơn đã bán. Toàn bộ số tiền của đơn thành công nợ, hiện ở cột **Số tiền còn nợ** trên màn hình **Quản lý đơn hàng**. Sau đó hệ thống mở màn hình điều hướng để bạn in biên lai hoặc mở đơn mới.

!!! warning "Lưu ý"

    Khác **Đặt hàng trước** ở chỗ đây là đơn **đã hoàn tất**: hàng thực xuất kho, tồn giảm, và khoản nợ vào báo cáo công nợ. Chọn nhầm giữa hai nút này là sai lệch cả tồn kho lẫn công nợ, phải huỷ đơn để sửa.


!!! warning "Lưu ý"

    Đơn đang áp chương trình khuyến mại tính theo thời gian thực **không** dùng được hình thức này — hệ thống báo **Thanh toán sau hoặc một phần không thể áp dụng cho chương trình khuyến mại cập nhật realtime**.


!!! warning "Lưu ý"

    Đơn hàng bán online **không** đặt hàng trước và **không** thanh toán sau được — hệ thống báo **Không thể lưu nháp với đơn online**.


!!! tip "Mẹo"

    Khách trả nợ về sau thì mở chi tiết đơn rồi bấm **+ Cập nhật thanh toán** ở khối **Lịch sử thanh toán**, không cần lập đơn mới.



---

<p class="kw">Từ khóa tìm kiếm: thanh toán sau, ghi nợ toàn bộ, F8, bán nợ, công nợ</p>
