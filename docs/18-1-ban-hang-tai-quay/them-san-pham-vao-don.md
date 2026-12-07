---
title: "Tìm và thêm sản phẩm vào đơn"
description: "Bán hàng tại quầy – Tìm và thêm sản phẩm vào đơn"
---

# Tìm và thêm sản phẩm vào đơn

<span class="doc-code">Hướng dẫn 18.1.2 · Bán hàng tại quầy</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Mỗi lần khách đưa hàng ra quầy và bạn cần đưa hàng đó vào đơn để tính tiền. |
| **Trước khi bắt đầu** | Đã mở một tab đơn trên màn hình bán hàng. Hàng bạn cần bán phải đang kinh doanh và có mặt trong một bảng giá đang hiệu lực tại điểm bán — thiếu điều kiện này hệ thống chặn không cho thêm. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1WqaWzHcv6VViLTbfzfHVD4S7P_ImEhbC/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1WqaWzHcv6VViLTbfzfHVD4S7P_ImEhbC/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Chọn tiêu chí tìm ở ô bên trái ô tìm kiếm. Có ba tiêu chí như sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Tên** | Có | Tiêu chí mặc định. Tìm theo tên sản phẩm, gõ một phần tên cũng ra. Phím tắt **F3** |
    | **SKU** | Có | Tìm theo mã sản phẩm nội bộ. Phím tắt **F4** |
    | **Barcode** | Có | Tìm theo mã vạch in trên hàng, dùng khi bạn tự gõ dãy số. Phím tắt **F6** |
    | **Ô tìm kiếm** | Không | Gõ từ khoá theo tiêu chí đã chọn. Ô nhập gợi ý **Tìm kiếm sản phẩm / dịch vụ (F3)**. Đổi tiêu chí thì hệ thống xoá từ khoá và kết quả cũ |

    *Bảng: Các trường của vùng tìm sản phẩm trên màn hình bán hàng*{ .tbl-cap }

    ![Ô chọn tiêu chí tìm kiếm và ô tìm sản phẩm ở thanh trên màn hình bán hàng, ô chọn tiêu chí được khoanh](img/hd_07_tieu_chi_tim.png){ loading=lazy }

2. Gõ từ khoá vào ô tìm kiếm. Hệ thống hiện danh sách gợi ý; mỗi dòng gợi ý là một sản phẩm kèm biến thể và đơn vị tính cụ thể.

    ![Danh sách gợi ý sản phẩm hiện ra dưới ô tìm kiếm, ô tìm kiếm được khoanh](img/hd_08_go_tu_khoa.png){ loading=lazy }

3. Bấm vào dòng sản phẩm cần bán trong danh sách gợi ý. Sản phẩm được thêm vào bảng hàng với số lượng 1.

    ![Dòng sản phẩm trong danh sách gợi ý được khoanh](img/hd_09_chon_san_pham_goi_y.png){ loading=lazy }

4. Với mặt hàng hay bán, bấm thẳng vào thẻ sản phẩm trong khối **Danh sách sản phẩm** thay vì gõ tìm. Chọn danh mục ở ô **Lọc theo danh mục** để thu hẹp các thẻ. Mỗi thẻ hiện tên hàng, giá bán và tồn kho theo đơn vị đang bán.

    ![Thẻ sản phẩm trong khối Danh sách sản phẩm được khoanh](img/hd_10_the_san_pham_ban_chay.png){ loading=lazy }

5. Kiểm lại bảng hàng đã chọn. Mỗi dòng hàng gồm tên, giá bán, số lượng, đơn vị và tổng tiền của dòng; khối tiền ở cột bên phải cập nhật ngay theo từng lần thêm hàng.

    ![Bảng hàng đã chọn với ba dòng hàng và khối tiền bên phải đã cập nhật](img/hd_11_gio_hang_da_co_hang.png){ loading=lazy }

## Kết quả

Hàng của khách nằm đủ trong bảng hàng đã chọn, khối tiền bên phải hiện **Tổng tiền**, **VAT** và **Cần thanh toán** đúng theo giỏ hàng, hai nút **Thanh toán sau** và **Thanh toán** đã sáng lên.

!!! warning "Lưu ý"

    Hàng đã hết tồn hoặc số lượng vượt tồn kho thì hệ thống chỉ **cảnh báo** rồi vẫn cho bán tiếp — thông báo là **Chú ý: Sản phẩm này đã hết hàng** hoặc **Chú ý: Số lượng đang vượt quá số lượng tồn kho**. Nhưng đến lúc bấm thanh toán, hệ thống kiểm tồn lần nữa và **chặn hoàn tất** nếu thật sự không đủ hàng, kèm bảng liệt kê mặt hàng thiếu. Thấy cảnh báo ở bước này thì nên kiểm kho ngay, đừng để khách đứng chờ tới lúc trả tiền mới biết.


!!! warning "Lưu ý"

    Hàng đã ngừng kinh doanh báo **Sản phẩm '&lt;tên>' đã bị ngừng kinh doanh hoặc ngừng bán**, hàng không nằm trong bảng giá nào báo **Sản phẩm không nằm trong bảng giá nào đang có hiệu lực tại điểm bán**. Hai trường hợp này hệ thống **không** thêm hàng vào đơn; bạn phải liên hệ người phụ trách danh mục hoặc bảng giá, không có cách nào bán vòng qua.


!!! warning "Lưu ý"

    Không bán được dịch vụ nhiều buổi hay combo liệu trình cho khách vãng lai — hệ thống báo **Không thể bán dịch vụ nhiều buổi cho khách lẻ** hoặc **Không thể bán combo liệu trình cho khách lẻ**. Hãy chọn hoặc tạo khách hàng trước rồi thêm lại.


!!! tip "Mẹo"

    Khối danh sách sản phẩm ẩn được bằng biểu tượng thu gọn ở thanh trên; khi đã ẩn, bấm **Danh sách sản phẩm** để hiện lại. Ẩn khối này thì bảng hàng đã chọn dài ra, dễ theo dõi với đơn nhiều mặt hàng.



---

<p class="kw">Từ khóa tìm kiếm: thêm sản phẩm, tìm sản phẩm, chọn hàng, danh sách sản phẩm, lọc theo danh mục, thêm hàng vào đơn</p>
