---
title: "Khai báo thuế suất VAT mặc định"
description: "Cấu hình chung – Khai báo thuế suất VAT mặc định"
---

# Khai báo thuế suất VAT mặc định

<span class="doc-code">Hướng dẫn 07.1.4 · Cấu hình chung</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần đặt thuế suất giá trị gia tăng áp cho các sản phẩm chưa khai báo thuế suất riêng, hoặc khi chính sách thuế thay đổi và phải cập nhật lại mức mặc định của hệ thống. |
| **Trước khi bắt đầu** | Bạn phải là quản trị viên cấp Tổng công ty và có quyền cấu hình đơn hàng. Nên xác nhận mức thuế suất với bộ phận kế toán trước khi đổi. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1RFIOEBLij07NUtKr4T9gRYyFhrueoisG/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1RFIOEBLij07NUtKr4T9gRYyFhrueoisG/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Cấu hình** rồi chọn nhóm **VAT mặc định** trong danh sách bên trái.

2. Đọc dòng **Thuế suất** ngay dưới tên thẻ để biết hệ thống đang áp dụng mức nào. Cấu hình đang tắt thì dòng này hiển thị **Đang tắt**.

3. Bật **công tắc** ở góc phải thẻ **Cấu hình VAT mặc định** nếu cấu hình đang tắt. Hệ thống báo *"Đã bật cấu hình VAT mặc định"*.

4. Bấm **Sửa** trên thẻ cấu hình.

    ![Thẻ Cấu hình VAT mặc định với công tắc và nút Sửa được khoanh](img/hd_09_the_vat_mac_dinh.png){ loading=lazy }

    Màn hình **Cấu hình VAT mặc định** mở ra với các trường sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Chọn thuế suất VAT** | Có | Chọn **0%**, **5%**, **8%** hoặc **10%**. Mặc định là **8%**. Bỏ trống thì hệ thống báo *"Vui lòng chọn thuế suất VAT"*. |
    | **Mô tả** | Không | Ghi chú căn cứ áp dụng mức thuế suất, tối đa 200 ký tự. Góc dưới ô nhập hiển thị số ký tự đã gõ. |

    *Bảng: Các trường của màn hình Cấu hình VAT mặc định*{ .tbl-cap }

5. Chọn giá trị ở ô **Chọn thuế suất VAT**, nhập nội dung vào ô **Mô tả** rồi bấm **Lưu cấu hình**.

    ![Ô Chọn thuế suất VAT và nút Lưu cấu hình được khoanh](img/hd_10_nhap_vat_mac_dinh.png){ loading=lazy }

## Kết quả

Hệ thống báo *"Lưu cấu hình VAT mặc định thành công"*, đóng màn hình nhập và cập nhật lại dòng **Thuế suất** trên thẻ. Mức thuế suất mới được áp ngay cho các sản phẩm chưa khai báo thuế suất riêng.

!!! warning "Lưu ý"

    Mức này **chỉ áp cho sản phẩm chưa có thuế suất riêng**. Sản phẩm đã khai thuế suất trong phân hệ Sản phẩm vẫn giữ mức của nó — đổi VAT mặc định không kéo theo các sản phẩm đó.


!!! warning "Lưu ý"

    Mức thuế suất mới chỉ áp cho chứng từ phát sinh **sau khi lưu**. Chứng từ đã lập trước đó giữ nguyên mức thuế đã ghi, hệ thống không tính lại.


!!! tip "Mẹo"

    Ghi số hiệu văn bản pháp lý vào ô **Mô tả**, ví dụ *"Áp dụng theo Nghị định giảm thuế VAT còn 8%"*. Khi cơ quan thuế kiểm tra, đây là chỗ tra nhanh nhất căn cứ áp dụng.



---

<p class="kw">Từ khóa tìm kiếm: VAT mặc định, thuế suất, thuế giá trị gia tăng, thuế suất mặc định</p>
