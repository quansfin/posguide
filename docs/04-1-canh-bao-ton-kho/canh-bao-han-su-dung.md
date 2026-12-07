---
title: "Cài đặt ngưỡng cảnh báo hạn sử dụng"
description: "Cảnh báo tồn kho – Cài đặt ngưỡng cảnh báo hạn sử dụng"
---

# Cài đặt ngưỡng cảnh báo hạn sử dụng

<span class="doc-code">Hướng dẫn 04.1.4 · Cảnh báo tồn kho</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bạn muốn hệ thống báo sớm các lô sắp hết hạn, và mỗi nhóm hàng cần khoảng báo trước khác nhau — sữa cần báo trước 60 ngày, đồ khô 15 ngày là đủ. |
| **Trước khi bắt đầu** | Bạn cần quyền cấu hình cảnh báo tồn kho và đang đăng nhập ở cấp **Bưu điện tỉnh** hoặc **Tổng công ty** — cấp điểm bán và cấp xã không có thẻ này. Biết trước nhóm hàng hoặc danh sách sản phẩm cần cài, cùng số ngày muốn báo trước. |
| **Ai thực hiện** | [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1NZoinkX-p4xF1kP3G6BeTGjjeMNGDGYY/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1NZoinkX-p4xF1kP3G6BeTGjjeMNGDGYY/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Ở màn hình **Cài đặt cảnh báo**, mở thẻ **Cảnh báo hết hạn**.

    ![Thẻ Cảnh báo hết hạn với danh sách cấu hình](img/hd_17_the_canh_bao_het_han.png){ loading=lazy }

2. Bấm **Thêm cấu hình** ở góc trên bên phải bảng.

    ![Nút Thêm cấu hình](img/hd_18_nut_them_cau_hinh.png){ loading=lazy }

3. Màn hình **Thêm cấu hình ngưỡng cảnh báo hết hạn** mở ra, gồm hai thẻ **Cấu hình** và **Phạm vi khu vực**. Nhập các trường ở thẻ **Cấu hình** theo bảng dưới.

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Tên cấu hình** | Có | Gõ tên gợi nhớ, ví dụ *Cảnh báo HSD sữa các loại*. |
| **Số ngày trước hạn sử dụng để cảnh báo (chung)** | Có | Số ngày không âm, mặc định 30. Áp cho mọi sản phẩm trong cấu hình, trừ sản phẩm được đặt số ngày riêng. |
| **Đối tượng áp dụng** | Có | Chọn một trong ba: **Toàn bộ sản phẩm**, **Ngành hàng**, **Sản phẩm (SKU)**. Mặc định **Toàn bộ sản phẩm**. Lựa chọn này quyết định trường nào hiện tiếp bên dưới. |
| **Ngành hàng** | Có, khi chọn **Ngành hàng** | Chọn một hoặc nhiều ngành hàng; cấu hình áp cho cả các ngành con. |
| **Sản phẩm (SKU)** | Có, khi chọn **Sản phẩm (SKU)** | Tìm theo tên, mã sản phẩm hoặc mã vạch rồi chọn để thêm vào danh sách bên dưới. Mỗi sản phẩm trong danh sách có thể đặt **Số ngày cảnh báo** riêng, để trống thì dùng số ngày chung. |
| **Phạm vi khu vực** (thẻ thứ hai) | Không | Chọn tỉnh, xã hoặc điểm bán cần áp. Không chọn thì cấu hình áp theo phạm vi bạn đang đăng nhập. |

*Bảng: Các trường của màn hình Thêm cấu hình ngưỡng cảnh báo hết hạn*{ .tbl-cap }

   ![Nhập tên cấu hình và số ngày cảnh báo](img/hd_19_nhap_cau_hinh_han.png){ loading=lazy }

4. Muốn giới hạn khu vực áp dụng: mở thẻ **Phạm vi khu vực** rồi chọn tỉnh, xã hoặc điểm bán.

    ![Chọn phạm vi khu vực áp dụng](img/hd_20_pham_vi_khu_vuc.png){ loading=lazy }

5. Bấm **Lưu** ở góc dưới bên phải.

6. Nếu hệ thống báo **Cấu hình đã tồn tại** cho cùng đối tượng và khu vực, chọn **Ghi đè** để thay cấu hình cũ, hoặc thoát ra sửa lại đối tượng áp dụng.

## Kết quả

Hệ thống hiện thông báo *Đã lưu cấu hình* và dòng cấu hình mới xuất hiện trong bảng với các cột **Tên cấu hình**, **Đối tượng áp dụng**, **Chi tiết**, **Phạm vi**, **Số ngày cảnh báo**, **Kích hoạt** — cột **Phạm vi** cho biết cấu hình áp cho tỉnh, xã hay điểm bán nào. Từ lúc này, nhóm **Sắp hết hạn** ở màn hình **Cảnh báo tồn kho** tính theo số ngày bạn vừa đặt.

!!! warning "Lưu ý"

    Số ngày đặt riêng cho một sản phẩm luôn **thắng** số ngày chung của cấu hình. Đặt số ngày chung là 30 nhưng để một sản phẩm là 7 thì sản phẩm đó chỉ được báo trước 7 ngày.


!!! warning "Lưu ý"

    Cột **Kích hoạt** trong bảng bật hoặc tắt cấu hình ngay tại chỗ. Tắt cấu hình thì các lô thuộc phạm vi đó không còn được báo sắp hết hạn nữa, dù cấu hình vẫn nằm trong danh sách — khi thấy nhóm **Sắp hết hạn** trống bất thường, hãy kiểm tra cột này trước.


!!! tip "Mẹo"

    Số ngày cảnh báo trong bảng sửa trực tiếp được, không cần mở lại màn hình thêm cấu hình.



---

<p class="kw">Từ khóa tìm kiếm: cảnh báo hết hạn, ngưỡng hạn sử dụng, số ngày trước hạn, HSD</p>
