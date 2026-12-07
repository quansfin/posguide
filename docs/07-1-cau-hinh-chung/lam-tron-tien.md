---
title: "Khai báo cách làm tròn tiền"
description: "Cấu hình chung – Khai báo cách làm tròn tiền"
---

# Khai báo cách làm tròn tiền

<span class="doc-code">Hướng dẫn 07.1.1 · Cấu hình chung</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần quy định hệ thống làm tròn tổng tiền trên chứng từ tới bậc nào — về hàng nghìn để tránh tiền lẻ khi thu tại quầy, hoặc giữ lại số lẻ để bảo toàn độ chính xác khi đối chiếu sổ sách. |
| **Trước khi bắt đầu** | Bạn phải là quản trị viên cấp Tổng công ty và có quyền cấu hình đơn hàng. Nên thống nhất trước với bộ phận kế toán về bậc làm tròn, vì giá trị này áp cho mọi chứng từ của toàn hệ thống ngay khi lưu. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1NmO00aFVACgIxfu3S7Iq8gpFKNADi7_v/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1NmO00aFVACgIxfu3S7Iq8gpFKNADi7_v/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Cấu hình** rồi chọn nhóm **Làm tròn tiền** trong danh sách bên trái.

2. Bấm **Sửa** trên thẻ **Cấu hình làm tròn tiền**. Bấm vào thân thẻ cũng mở được màn hình nhập.

    ![Thẻ Cấu hình làm tròn tiền với nút Sửa được khoanh](img/hd_02_the_lam_tron_tien.png){ loading=lazy }

    Màn hình **Cấu hình làm tròn tiền** mở ra với các trường sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Đơn vị làm tròn** | Có | Gõ một số nguyên từ **-3 đến 3**. Số dương làm tròn về bên trái dấu thập phân: 0 là hàng đơn vị, 1 là hàng chục, 2 là hàng trăm, 3 là hàng nghìn. Số âm giữ lại số chữ số thập phân tương ứng: -2 giữ hai chữ số lẻ. Bỏ trống thì hệ thống báo *"Vui lòng nhập số chữ số làm tròn"*. |
    | **Phương thức làm tròn** | Không | Chọn **Làm tròn thông thường (0.5 làm tròn lên)**, **Luôn làm tròn lên** hoặc **Luôn làm tròn xuống**. Mặc định là **Làm tròn thông thường (0.5 làm tròn lên)**. |
    | **Xem trước kết quả** | Không | Ô chỉ đọc. Hệ thống lấy số mẫu *12,345.678* rồi hiện kết quả sau khi áp hai giá trị bạn vừa nhập. |

    *Bảng: Các trường của màn hình Cấu hình làm tròn tiền*{ .tbl-cap }

3. Nhập giá trị vào ô **Đơn vị làm tròn** và chọn giá trị ở ô **Phương thức làm tròn**.

    ![Ô Đơn vị làm tròn và ô Phương thức làm tròn được khoanh trên màn hình Cấu hình làm tròn tiền](img/hd_03_nhap_lam_tron_tien.png){ loading=lazy }

4. Đối chiếu ô **Xem trước kết quả** để chắc chắn quy tắc ra đúng ý trước khi lưu.

5. Bấm **Lưu cấu hình**.

    ![Nút Lưu cấu hình trên màn hình Cấu hình làm tròn tiền được khoanh](img/hd_04_luu_lam_tron_tien.png){ loading=lazy }

## Kết quả

Hệ thống báo *"Lưu cấu hình làm tròn thành công"* và đóng màn hình nhập. Quy tắc làm tròn mới có hiệu lực ngay cho mọi chứng từ phát sinh sau đó, không cần khởi động lại hệ thống.

!!! warning "Lưu ý"

    Làm tròn tiền **không tắt được** — thẻ này không có công tắc, chỉ có nút **Sửa**. Nếu trước đây cấu hình từng bị tắt, lần lưu đầu tiên sẽ bật lại.


!!! warning "Lưu ý"

    Nhập lại đúng giá trị đang lưu thì hệ thống báo *"Không có thay đổi cấu hình"* và **không** ghi gì cả. Đây là thông báo bình thường, không phải lỗi lưu.


!!! warning "Lưu ý"

    Cấu hình này áp cho **tổng tiền đơn hàng bán**. Tiền của phiếu kho và giá vốn dùng một cấu hình riêng do quản trị hệ thống thiết lập, không sửa ở màn hình này.


!!! tip "Mẹo"

    Đóng màn hình nhập mà chưa bấm **Lưu cấu hình** thì các ô tự khôi phục về đúng giá trị đang lưu. Lỡ gõ nhầm thì cứ đóng lại, không cần sửa từng ô về như cũ.



---

<p class="kw">Từ khóa tìm kiếm: làm tròn tiền, đơn vị làm tròn, phương thức làm tròn, làm tròn số tiền, quy tắc làm tròn</p>
