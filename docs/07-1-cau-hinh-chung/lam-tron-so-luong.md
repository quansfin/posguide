---
title: "Khai báo cách làm tròn số lượng"
description: "Cấu hình chung – Khai báo cách làm tròn số lượng"
---

# Khai báo cách làm tròn số lượng

<span class="doc-code">Hướng dẫn 07.1.2 · Cấu hình chung</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần quy định số lượng hàng hoá được giữ lại bao nhiêu chữ số thập phân. Hàng bán theo cân, theo mét thường cần giữ số lẻ; hàng bán theo cái thì làm tròn về số nguyên cho gọn chứng từ. |
| **Trước khi bắt đầu** | Bạn phải là quản trị viên cấp Tổng công ty và có quyền cấu hình đơn hàng. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1Drg8gt1cWsHdu_riP70WXULtHc9EVJAc/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1Drg8gt1cWsHdu_riP70WXULtHc9EVJAc/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Cấu hình** rồi chọn nhóm **Làm tròn số lượng** trong danh sách bên trái.

2. Bật **công tắc** ở góc phải thẻ **Cấu hình làm tròn số lượng** nếu cấu hình đang tắt. Hệ thống báo *"Đã bật cấu hình làm tròn số lượng"*.

3. Bấm **Sửa** trên thẻ cấu hình.

    ![Thẻ Cấu hình làm tròn số lượng với công tắc và nút Sửa được khoanh](img/hd_05_the_lam_tron_so_luong.png){ loading=lazy }

    Màn hình **Cấu hình làm tròn số lượng** mở ra với các trường sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Đơn vị làm tròn** | Có | Gõ một số nguyên từ **0 đến 3** — là số chữ số thập phân được giữ lại của số lượng. Nhập 0 nghĩa là làm tròn về số nguyên. Mặc định là 2. Bỏ trống thì hệ thống báo *"Vui lòng nhập đơn vị làm tròn"*. |
    | **Phương thức làm tròn** | Không | Chọn **Làm tròn thông thường (0.5 làm tròn lên)**, **Luôn làm tròn lên** hoặc **Luôn làm tròn xuống**. Quy tắc này áp lên phần thập phân của số lượng. |
    | **Xem trước kết quả** | Không | Ô chỉ đọc. Hệ thống lấy số mẫu *12.3456* rồi hiện kết quả theo giá trị bạn đang nhập. |

    *Bảng: Các trường của màn hình Cấu hình làm tròn số lượng*{ .tbl-cap }

4. Nhập giá trị vào ô **Đơn vị làm tròn**, chọn giá trị ở ô **Phương thức làm tròn**, đối chiếu ô **Xem trước kết quả** rồi bấm **Lưu cấu hình**.

    ![Ô Đơn vị làm tròn, ô Phương thức làm tròn và nút Lưu cấu hình được khoanh](img/hd_06_nhap_lam_tron_so_luong.png){ loading=lazy }

## Kết quả

Hệ thống báo *"Lưu cấu hình làm tròn số lượng thành công"* và đóng màn hình nhập. Số chữ số thập phân mới có hiệu lực ngay cho mọi nghiệp vụ ghi nhận số lượng phát sinh sau đó.

!!! warning "Lưu ý"

    Đừng nhầm hai nhóm **Làm tròn tiền** và **Làm tròn số lượng**. Ô **Đơn vị làm tròn** cùng tên nhưng mang nghĩa khác hẳn: ở làm tròn tiền, giá trị 2 nghĩa là làm tròn về **hàng trăm đồng**; ở làm tròn số lượng, giá trị 2 nghĩa là **giữ lại hai chữ số lẻ**. Đây là chỗ dễ khai nhầm nhất.


!!! warning "Lưu ý"

    Giảm số chữ số thập phân — chẳng hạn từ 3 xuống 0 — là hệ thống thôi ghi nhận phần lẻ của số lượng cho mọi chứng từ mới. Hàng bán theo cân, theo mét sẽ bị làm tròn về số nguyên. Cân nhắc kỹ trước khi hạ giá trị này.


!!! warning "Lưu ý"

    Nhập lại đúng giá trị đang lưu thì hệ thống báo *"Không có thay đổi cấu hình"* và không ghi gì.


!!! tip "Mẹo"

    Ô **Xem trước kết quả** đổi ngay khi bạn gõ, chưa cần bấm lưu. Thử vài giá trị để nhìn thấy tận mắt kết quả trước khi chốt.



---

<p class="kw">Từ khóa tìm kiếm: làm tròn số lượng, số chữ số thập phân, đơn vị làm tròn số lượng, số lẻ số lượng</p>
