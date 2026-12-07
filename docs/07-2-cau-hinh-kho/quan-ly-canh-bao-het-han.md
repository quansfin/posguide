---
title: "Tra cứu, sửa nhanh và xoá cấu hình cảnh báo hết hạn"
description: "Cấu hình kho – Tra cứu, sửa nhanh và xoá cấu hình cảnh báo hết hạn"
---

# Tra cứu, sửa nhanh và xoá cấu hình cảnh báo hết hạn

<span class="doc-code">Hướng dẫn 07.2.5 · Cấu hình kho</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần kiểm tra một sản phẩm hoặc một ngành hàng đang được cảnh báo trước bao nhiêu ngày, điều chỉnh lại ngưỡng cho sát thực tế, tạm ngừng một cảnh báo, hoặc xoá cấu hình không còn dùng. |
| **Trước khi bắt đầu** | Không cần chuẩn bị dữ liệu gì. Bạn phải thuộc cấp Tổng công ty hoặc Bưu điện tỉnh. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/16OqXfcvvNQO5IYbqEFLQxUA6_RTyui4m/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/16OqXfcvvNQO5IYbqEFLQxUA6_RTyui4m/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Cấu hình** rồi chọn nhóm **Cảnh báo hết hạn** trong danh sách bên trái.

2. Thu hẹp danh sách bằng ô **Lọc theo tỉnh / xã / điểm bán** ở phía trên. Bỏ trống ô này thì hệ thống lấy phạm vi cấp Tổng công ty.

3. Gõ mã sản phẩm hoặc tên ngành hàng vào ô **Tìm SKU / ngành hàng** rồi bấm biểu tượng kính lúp để lọc.

    ![Ô Tìm SKU / ngành hàng và nút Thêm cấu hình được khoanh](img/hd_40_danh_sach_canh_bao_het_han.png){ loading=lazy }

4. Đọc kết quả trong bảng. Bảng có các cột sau:

    | Cột | Ý nghĩa |
    |---|---|
    | **Tên cấu hình** | Tên đã đặt lúc khai báo; không có thì hiển thị dấu gạch |
    | **Đối tượng áp dụng** | **Toàn bộ sản phẩm**, **Ngành hàng** hoặc **Sản phẩm (SKU)** |
    | **Chi tiết** | Với sản phẩm hiển thị mã SKU kèm tên; với ngành hàng hiển thị tên ngành hàng; với toàn bộ hiển thị *"Áp dụng cho tất cả sản phẩm"* |
    | **Số ngày cảnh báo** | Ô nhập sửa được trực tiếp trên dòng |
    | **Kích hoạt** | Công tắc bật tắt hiệu lực; bị vô hiệu hoá với cấu hình mặc định của hệ thống |
    | **Thao tác** | Chứa nút **Xóa**; cấu hình mặc định hiển thị dấu gạch thay cho nút |

    *Bảng: Các cột của bảng Cảnh báo hết hạn*{ .tbl-cap }

5. Sửa số ngày ngay trên dòng: nhập giá trị mới vào ô ở cột **Số ngày cảnh báo** rồi bấm ra ngoài ô. Hệ thống lưu ngay và báo *"Đã cập nhật số ngày"*.

6. Tạm ngừng một cảnh báo: tắt **công tắc** ở cột **Kích hoạt** của dòng đó.

7. Xoá hẳn một cấu hình: bấm **Xóa** ở cột **Thao tác**, hệ thống hỏi *"Xóa cấu hình?"*, xác nhận để xoá.

    ![Ô Số ngày cảnh báo, công tắc Kích hoạt và nút Xóa trên cùng một dòng được khoanh](img/hd_41_canh_bao_sua_nhanh.png){ loading=lazy }

## Kết quả

Với thao tác sửa số ngày, hệ thống báo *"Đã cập nhật số ngày"* và làm mới bảng. Với thao tác xoá, hệ thống báo *"Đã xóa"* và dòng biến mất khỏi bảng. Ngưỡng cảnh báo mới có hiệu lực ngay cho các lô hàng trong phạm vi.

!!! warning "Lưu ý"

    Dòng **Cấu hình mặc định toàn hệ thống** không xoá và không tắt được — cột **Thao tác** hiển thị dấu gạch, công tắc **Kích hoạt** ở trạng thái mờ. Đây là cấu hình nền do hệ thống lập sẵn, áp cho mọi sản phẩm chưa có cấu hình riêng. Muốn đổi ngưỡng nền thì sửa số ngày ngay trên dòng đó.


!!! warning "Lưu ý"

    Ô **Số ngày cảnh báo** chỉ lưu **khi bạn bấm ra ngoài ô**. Gõ số mới rồi đóng trang ngay là giá trị không được ghi.


!!! warning "Lưu ý"

    Danh sách bạn thấy phụ thuộc ô **Lọc theo tỉnh / xã / điểm bán** đang đặt. Tìm không thấy một cấu hình không có nghĩa là nó chưa được lập — có thể nó thuộc phạm vi đơn vị khác.


!!! tip "Mẹo"

    Cần tạm ngừng cảnh báo một thời gian rồi bật lại thì dùng công tắc **Kích hoạt**, đừng xoá. Xoá là mất hẳn cấu hình, phải khai báo lại từ đầu.



---

<p class="kw">Từ khóa tìm kiếm: sửa số ngày cảnh báo, tắt cảnh báo hết hạn, xoá cấu hình cảnh báo, tra cứu ngưỡng cảnh báo</p>
