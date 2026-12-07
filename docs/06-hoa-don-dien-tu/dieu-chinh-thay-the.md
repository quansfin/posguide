---
title: "Điều chỉnh hoặc thay thế hóa đơn đã phát hành"
description: "Hóa đơn điện tử – Điều chỉnh hoặc thay thế hóa đơn đã phát hành"
---

# Điều chỉnh hoặc thay thế hóa đơn đã phát hành

<span class="doc-code">Hướng dẫn 06.6 · Hóa đơn điện tử</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi hóa đơn đã phát hành bị sai số lượng, đơn giá hoặc thuế suất và cần lập chứng từ điều chỉnh tăng, giảm; hoặc khi cần lập hóa đơn mới thay hẳn hóa đơn gốc. |
| **Trước khi bắt đầu** | Hóa đơn ở trạng thái **Đã phát hành**. Bạn có quyền điều chỉnh hóa đơn đơn hàng — thiếu quyền thì không thấy nút **Điều chỉnh** và **Thay thế**. **Thay thế** chỉ có trên hóa đơn gốc; **Điều chỉnh** có trên hóa đơn gốc và hóa đơn đã bị điều chỉnh. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

## Các bước thực hiện


1. Mở chi tiết hóa đơn (xem [Xem chi tiết một hóa đơn điện tử](../06-hoa-don-dien-tu/xem-chi-tiet-hoa-don.md)), bấm **Điều chỉnh** hoặc **Thay thế** ở góc trên bên phải. Màn hình **Điều chỉnh hóa đơn** hoặc **Thay thế hóa đơn** mở ra.

    ![Nút Điều chỉnh và Thay thế ở góc trên bên phải màn hình chi tiết hóa đơn](img/hd_60_nut_dieu_chinh.png){ loading=lazy }

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Loại điều chỉnh** | Có | Chỉ có khi điều chỉnh. **Điều chỉnh tăng** (ghi thiếu hàng, thuế suất thấp hơn thực tế) hoặc **Điều chỉnh giảm**. |
| **Mã nguyên nhân (Phụ lục XVII)** | Có | Chọn mã nguyên nhân theo quy định, gõ để tìm. |
| **Lý do** | Có | Nội dung giải thích, tối đa 255 ký tự. |
| **Dòng hàng** | Có | Bảng điền sẵn theo hóa đơn gốc: **Tên hàng hóa, dịch vụ**, **Tính chất** (Hàng hóa, Chiết khấu, Khuyến mại), **Đơn vị**, **Số lượng**, **Đơn giá**, **Chiết khấu**, **Thuế suất**. Bấm **Thêm dòng** để thêm, biểu tượng thùng rác để xóa dòng. |
| **Thông tin người mua** | Có | Chỉ có khi thay thế. **Đối tượng mua**, **Tên đơn vị**, **Mã số thuế**, **Người mua**, **CCCD**, **Địa chỉ đơn vị**, **Email**, **Số điện thoại** — quy tắc như màn hình sửa hóa đơn lỗi. |

*Bảng: Các trường của màn hình Điều chỉnh hóa đơn và Thay thế hóa đơn*{ .tbl-cap }

2. Với điều chỉnh, chọn **Loại điều chỉnh**; chọn **Mã nguyên nhân (Phụ lục XVII)** và nhập **Lý do**.

    ![Màn hình Điều chỉnh hóa đơn với Loại điều chỉnh, Mã nguyên nhân và Lý do](img/hd_61_form_dieu_chinh.png){ loading=lazy }

3. Sửa bảng dòng hàng: chứng từ điều chỉnh chỉ ghi **phần chênh lệch**; hóa đơn thay thế ghi **toàn bộ** dòng hàng mới.

4. Bấm **Lập chứng từ điều chỉnh** (hoặc **Lập hóa đơn thay thế**) ở chân màn hình, đọc lại hộp xác nhận rồi bấm **Lập chứng từ** (hoặc **Lập hóa đơn thay thế**).

## Kết quả

Hệ thống báo **Đã lập chứng từ điều chỉnh hóa đơn** hoặc **Đã lập hóa đơn thay thế**; chứng từ mới hiện ở khối **Chuỗi chứng từ liên quan** của hóa đơn gốc. Hóa đơn gốc không bị sửa.

!!! warning "Lưu ý"

    Điều chỉnh giảm **nhập số dương** — hệ thống tự đổi dấu khi gửi VNPost. Chứng từ giảm ghi giá gốc, dòng chiết khấu toàn đơn do hệ thống tự tính theo tỷ lệ hàng giảm, không sửa tay; chứng từ tăng ghi giá sau chiết khấu.


!!! warning "Lưu ý"

    Chứng từ đã gửi VNPost **không rút lại được**. Sai tên, mã số thuế hoặc địa chỉ người mua thì không lập chứng từ ở đây — đơn vị điều chỉnh thông tin trực tiếp trên hệ thống hóa đơn điện tử VNPost (hoadon.vnpost.vn).


!!! warning "Lưu ý"

    Khung **Cần sửa trước khi gửi** liệt kê lỗi của bảng dòng hàng; khung **Còn điều chỉnh tự động đang chờ xử lý** nghĩa là hóa đơn đang có chứng từ do trả, đổi hàng chưa xong — chờ chứng từ đó phát hành rồi mới điều chỉnh tay.


!!! tip "Mẹo"

    Trả, đổi hàng tại quầy thì hệ thống **tự lập** chứng từ điều chỉnh (xem [Theo dõi hóa đơn điều chỉnh khi trả, đổi, bổ sung hàng](../06-hoa-don-dien-tu/hoa-don-dieu-chinh-tra-doi.md)); chỉ dùng chức năng này cho sai sót ngoài luồng trả, đổi hàng.



---

<p class="kw">Từ khóa tìm kiếm: điều chỉnh hóa đơn, hóa đơn điều chỉnh tăng, hóa đơn điều chỉnh giảm, thay thế hóa đơn, hóa đơn thay thế, mã nguyên nhân phụ lục XVII</p>
