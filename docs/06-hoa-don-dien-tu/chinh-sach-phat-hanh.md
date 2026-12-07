---
title: "Khai báo chính sách phát hành hóa đơn"
description: "Hóa đơn điện tử – Khai báo chính sách phát hành hóa đơn"
---

# Khai báo chính sách phát hành hóa đơn

<span class="doc-code">Hướng dẫn 06.2 · Hóa đơn điện tử</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần quy định cách xuất hóa đơn cho giao dịch **khách không lấy hóa đơn** của một tỉnh, một xã hoặc một điểm bán: xuất riêng từng giao dịch, hay gom thành hóa đơn tổng cuối ngày. |
| **Trước khi bắt đầu** | Bưu điện Tỉnh chủ quản đã khai báo mã số thuế và đã kết nối phần mềm hóa đơn điện tử (xem [Kết nối phần mềm hóa đơn điện tử cho đơn vị phát hành](../06-hoa-don-dien-tu/ket-noi-hoa-don-dien-tu.md)). |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

## Các bước thực hiện


1. Vào **Hóa đơn điện tử** › **Chính sách phát hành**. Màn hình **Chính sách phát hành hóa đơn** liệt kê chính sách của từng đơn vị kèm **Phương án phát hành**, **Gom hóa đơn tổng**, **MST tỉnh** và **Trạng thái**. Lọc theo **Cấp đơn vị** hoặc **Phương án phát hành** nếu cần.

    ![Màn hình Chính sách phát hành hóa đơn](img/hd_20_chinh_sach_danh_sach.png){ loading=lazy }

2. Bấm **Thêm chính sách** ở góc trên bên phải để khai báo cho đơn vị chưa có chính sách riêng, hoặc bấm **Sửa** trên dòng cần đổi. Màn hình **Thêm chính sách phát hành** mở ra.

    ![Nút Thêm chính sách ở góc trên bên phải](img/hd_21_nut_them_chinh_sach.png){ loading=lazy }

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Đơn vị áp dụng** | Có | Chọn Bưu điện Tỉnh, Bưu điện Xã hoặc điểm bán. Khóa khi sửa — muốn đổi đơn vị thì xóa chính sách rồi khai báo lại. |
| **Phương án phát hành** | Có | **Xuất theo từng giao dịch** (mỗi giao dịch một hóa đơn ngay sau thanh toán) hoặc **Xuất hóa đơn tổng cuối ngày**. Mặc định **Xuất hóa đơn tổng cuối ngày**. |
| **Phạm vi gom hóa đơn tổng** | Có | Chỉ hiện khi chọn **Xuất hóa đơn tổng cuối ngày**. **Theo điểm bán**, **Theo Bưu điện Xã** hoặc **Theo Bưu điện Tỉnh** (mặc định). |
| **Mốc chốt cuối ngày** | Có | Chỉ hiện với hóa đơn tổng. Giờ:phút theo giờ Việt Nam, bước 5 phút, mặc định 22:00. Sau mốc này hệ thống tự gom và phát hành. |
| **Số dòng tối đa mỗi hóa đơn** | Có | Chỉ hiện với hóa đơn tổng. Từ 50 đến 5.000, bước 50, mặc định 500. Vượt ngưỡng thì hóa đơn tổng được cắt thành nhiều phần. |
| **Đang áp dụng** | Không | Công tắc, mặc định bật. Tắt thì đơn vị áp theo chính sách của cấp trên. |

*Bảng: Các trường của màn hình Thêm chính sách phát hành*{ .tbl-cap }

3. Chọn **Đơn vị áp dụng** và **Phương án phát hành**; với hóa đơn tổng, chọn thêm phạm vi gom, mốc chốt và số dòng tối đa.

    ![Màn hình Thêm chính sách phát hành với các trường của hóa đơn tổng](img/hd_22_form_chinh_sach.png){ loading=lazy }

4. Bấm **Lưu chính sách** ở chân màn hình.

5. Muốn bỏ chính sách riêng của một đơn vị, bấm **Xóa** trên dòng đó rồi bấm **Xóa** để xác nhận.

## Kết quả

Hệ thống báo **Lưu chính sách phát hành thành công** và dòng chính sách hiện trong danh sách với trạng thái **Đang áp dụng**. Chính sách có hiệu lực với đơn vị đã chọn và các đơn vị trực thuộc chưa có chính sách riêng.

!!! warning "Lưu ý"

    Chính sách **chỉ áp cho giao dịch khách không lấy hóa đơn**. Khách yêu cầu hóa đơn tại quầy hoặc gửi thông tin qua mã QR trên biên lai thì luôn được xuất hóa đơn riêng, không phụ thuộc chính sách.


!!! warning "Lưu ý"

    Chính sách áp theo cây tổ chức, **cấp gần nhất thắng**: điểm bán → Bưu điện Xã → Bưu điện Tỉnh → Tổng công ty. Điểm bán không thuộc cấp nào có chính sách thì mặc định xuất theo từng giao dịch.


!!! warning "Lưu ý"

    Dòng có thẻ đỏ **Chưa khai báo MST** ở cột **MST tỉnh** vẫn lưu được, nhưng hóa đơn của đơn vị đó **bị chặn phát hành** cho tới khi Bưu điện Tỉnh khai báo mã số thuế tại màn hình cơ cấu tổ chức.


!!! tip "Mẹo"

    Dòng mang thẻ **Chế độ cũ, cần đổi** là chính sách "Chỉ xuất khi khách yêu cầu" không còn hợp lệ — hệ thống đang xử lý như **Xuất theo từng giao dịch**. Bấm **Sửa** và chọn lại một trong hai phương án.



---

<p class="kw">Từ khóa tìm kiếm: chính sách phát hành, hóa đơn tổng, mốc chốt, phạm vi gom, xuất theo từng giao dịch, khách không lấy hóa đơn</p>
