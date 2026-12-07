---
title: "Thêm một cấu hình cảnh báo hàng sắp hết hạn"
description: "Cấu hình kho – Thêm một cấu hình cảnh báo hàng sắp hết hạn"
---

# Thêm một cấu hình cảnh báo hàng sắp hết hạn

<span class="doc-code">Hướng dẫn 07.2.4 · Cấu hình kho</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần đặt số ngày trước hạn sử dụng mà hệ thống bắt đầu cảnh báo lô hàng sắp hết hạn. Mỗi nhóm hàng có nhịp tiêu thụ khác nhau nên cần ngưỡng khác nhau: bánh tươi vài ngày là đủ, sữa bột thì cần vài chục ngày để kịp luân chuyển. |
| **Trước khi bắt đầu** | Bạn phải thuộc cấp Tổng công ty hoặc Bưu điện tỉnh. Danh mục ngành hàng và danh mục sản phẩm phải được khai báo trước. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1vSwBBOh29w0ZXe9cNAilVAIy9L4vRb47/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1vSwBBOh29w0ZXe9cNAilVAIy9L4vRb47/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Cấu hình** rồi chọn nhóm **Cảnh báo hết hạn** trong danh sách bên trái.

2. Bấm **Thêm cấu hình** ở phía trên bảng danh sách.

    ![Ô Tìm SKU / ngành hàng và nút Thêm cấu hình được khoanh](img/hd_40_danh_sach_canh_bao_het_han.png){ loading=lazy }

    Màn hình **Thêm cấu hình ngưỡng cảnh báo hết hạn** mở ra, chia làm hai thẻ. Các trường như sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Tên cấu hình** | Có | Gõ tên gợi nhớ, ví dụ *Cảnh báo HSD sữa các loại*. Bỏ trống thì hệ thống báo *"Nhập tên cấu hình"*. |
    | **Số ngày trước hạn sử dụng để cảnh báo (chung)** | Có | Số nguyên lớn hơn hoặc bằng 0. Đây cũng là số ngày mặc định gán cho từng sản phẩm khi bạn thêm sản phẩm vào danh sách. Bỏ trống thì hệ thống báo *"Nhập số ngày"*. |
    | **Đối tượng áp dụng** | Có | Chọn **Toàn bộ sản phẩm**, **Ngành hàng** hoặc **Sản phẩm (SKU)**. Lựa chọn này quyết định phần khai báo bên dưới. |
    | **Ngành hàng** | Có điều kiện | Chỉ hiện khi đối tượng là **Ngành hàng**. Chọn trên cây ngành hàng; cấu hình áp cho cả ngành hàng con. Bỏ trống thì hệ thống báo *"Chọn ngành hàng"*. |
    | **Sản phẩm (SKU)** | Có điều kiện | Chỉ hiện khi đối tượng là **Sản phẩm (SKU)**. Tìm theo tên, mã SKU hoặc mã vạch rồi thêm vào danh sách bên dưới. Chưa thêm sản phẩm nào thì hệ thống báo *"Vui lòng thêm ít nhất 1 SKU"*. |
    | **Số ngày cảnh báo** theo từng sản phẩm | Không | Cột bên phải mỗi dòng sản phẩm đã thêm. Mặc định lấy số ngày chung; sửa lại được cho riêng từng sản phẩm. |
    | **Phạm vi khu vực** (thẻ 2) | Không | Bộ chọn đơn vị. Không chọn thì hệ thống áp dụng theo phạm vi đang lọc trên màn hình danh sách, hoặc theo phạm vi của chính bạn. |

    *Bảng: Các trường của màn hình Thêm cấu hình ngưỡng cảnh báo hết hạn*{ .tbl-cap }

3. Nhập nội dung vào ô **Tên cấu hình**, nhập số vào ô **Số ngày trước hạn sử dụng để cảnh báo (chung)**, rồi chọn giá trị ở ô **Đối tượng áp dụng**.

    ![Ô Tên cấu hình, ô Số ngày cảnh báo chung và ô Đối tượng áp dụng được khoanh](img/hd_42_canh_bao_them_toan_bo.png){ loading=lazy }

4. Chọn **Ngành hàng** ở ô **Đối tượng áp dụng** thì chọn tiếp ngành hàng cần cảnh báo ở ô **Ngành hàng**.

    ![Ô Ngành hàng được khoanh trên màn hình thêm cấu hình](img/hd_43_canh_bao_nganh_hang.png){ loading=lazy }

5. Chọn **Sản phẩm (SKU)** ở ô **Đối tượng áp dụng** thì gõ vào ô **Tìm theo tên / SKU / barcode** để tìm và thêm từng sản phẩm. Đặt lại số ngày riêng cho sản phẩm nào cần khác mức chung.

    ![Ô Tìm theo tên / SKU / barcode được khoanh](img/hd_44_canh_bao_sku.png){ loading=lazy }

6. Chuyển sang thẻ **Phạm vi khu vực**, tích chọn các đơn vị áp dụng, rồi bấm **Lưu**.

    ![Thẻ Phạm vi khu vực và nút Lưu được khoanh](img/hd_45_canh_bao_pham_vi_khu_vuc.png){ loading=lazy }

7. Hệ thống dò xem đã có cấu hình nào trùng phạm vi và trùng đối tượng chưa. Có thì màn hình **Cấu hình đã tồn tại** hiện ra liệt kê các cấu hình sẽ bị ghi đè — bấm **Ghi đè** để chấp nhận, hoặc huỷ để quay lại sửa.

## Kết quả

Hệ thống báo *"Đã lưu cấu hình"*, đóng màn hình khai báo và làm mới bảng danh sách. Cấu hình mới xuất hiện với đối tượng áp dụng, chi tiết và số ngày cảnh báo vừa nhập. Từ đó hệ thống cảnh báo lô hàng sắp hết hạn theo đúng ngưỡng và phạm vi này.

!!! warning "Lưu ý"

    **Không chọn phạm vi khu vực nào không có nghĩa là áp cho toàn hệ thống.** Hệ thống lấy phạm vi đang lọc trên màn hình danh sách, hoặc phạm vi của chính bạn. Muốn chắc chắn thì cứ chọn rõ đơn vị ở thẻ **Phạm vi khu vực**.


!!! warning "Lưu ý"

    Cấu hình bạn lưu có thể **ghi đè** cấu hình đã có nếu trùng cả phạm vi lẫn đối tượng. Đọc kỹ danh sách trong màn hình **Cấu hình đã tồn tại** trước khi bấm **Ghi đè** — cấu hình bị ghi đè không khôi phục lại được.


!!! warning "Lưu ý"

    Người dùng cấp Bưu điện tỉnh chỉ khai báo được cho phạm vi tỉnh mình. Chọn đơn vị thuộc tỉnh khác thì hệ thống từ chối với thông báo *"Không có quyền cấu hình phạm vi tỉnh khác"*.


!!! tip "Mẹo"

    Ô **Số ngày trước hạn sử dụng để cảnh báo (chung)** vừa là giá trị của cấu hình, vừa là số ngày điền sẵn cho từng sản phẩm bạn thêm vào. Đặt mức chung sát với thực tế trước rồi mới thêm sản phẩm thì đỡ phải sửa lại từng dòng.


!!! tip "Mẹo"

    Cấu hình theo **Ngành hàng** áp cho cả ngành hàng con, nên chọn ngành hàng cha là bao được cả nhánh — không phải khai từng ngành hàng con một.



---

<p class="kw">Từ khóa tìm kiếm: cảnh báo hết hạn, hạn sử dụng, HSD, ngưỡng cảnh báo, hàng sắp hết hạn, số ngày cảnh báo</p>
