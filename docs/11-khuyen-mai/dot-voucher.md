---
title: "Tạo và phát hành đợt voucher"
description: "Khuyến mại – Tạo và phát hành đợt voucher"
---

# Tạo và phát hành đợt voucher

<span class="doc-code">Hướng dẫn 11.11 · Khuyến mại</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi đơn vị phát hành phiếu quà tặng có mệnh giá để khách dùng **thay tiền** khi thanh toán — ví dụ voucher 100.000đ tặng khách doanh nghiệp. Voucher khác coupon: coupon là mã giảm giá, còn voucher là **một phương thức thanh toán**, nên đơn dùng voucher vẫn được cộng điểm tích luỹ bình thường. |
| **Trước khi bắt đầu** | Bạn cần quyền xem và tạo voucher. Chức năng voucher phải đang bật cho chuỗi; tắt thì menu **Danh sách voucher** không hiện. Chốt trước mệnh giá, số lượng mã, khu vực áp dụng và thời gian hiệu lực. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/19eXDHVdrqRKI6D1xgJLbJbWywXqQkzuc/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/19eXDHVdrqRKI6D1xgJLbJbWywXqQkzuc/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Khuyến mại** › **Danh sách voucher**. Đầu màn hình là ba ô **Tổng chương trình**, **Đang diễn ra**, **Đã kết thúc**; bảng bên dưới liệt kê các đợt phát hành với **Mã phát hành**, **Tên đợt phát hành**, **Số lượng mã**, **Giá trị voucher**, **Trạng thái phát hành**, **Phạm vi áp dụng**, **Thời gian hiệu lực**, **Trạng thái kích hoạt**.

    ![Màn hình Danh sách voucher](img/hd_50_danh_sach_voucher.png){ loading=lazy }

2. Bấm **Tạo và phát hành voucher** ở góc trên bên phải. Màn hình **Thêm đợt phát hành voucher** mở ra với thẻ **Thông tin**, **Phạm vi áp dụng** và **Danh sách voucher**.

    ![Màn hình Thêm đợt phát hành voucher](img/hd_51_them_dot_voucher.png){ loading=lazy }

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Tên đợt phát hành** | Có | Tên gợi nhớ của đợt. |
| **Giá trị voucher** | Có | Nhập số tiền và chọn **VND**, hoặc nhập phần trăm và chọn **%** (tối đa 100). |
| **Số tiền tối đa** | Không | Mức trừ tối đa khi giá trị tính theo %. |
| **Thời gian bắt đầu** | Có | Ngày voucher bắt đầu dùng được. |
| **Kết thúc** | Không | Bỏ trống là không giới hạn. |
| **Áp dụng đồng thời với các chương trình khuyến mại khác** | Không | Tích nếu đơn dùng voucher vẫn được hưởng khuyến mại khác. |
| **Giá trị đơn hàng tối thiểu từ** | Không | Tích rồi nhập giá trị đơn tối thiểu để dùng voucher. |
| **Sản phẩm cần có trong đơn hàng** | Không | Tích rồi chọn sản phẩm bắt buộc có trong đơn. |
| Số lượng mã voucher | Có | Ở phần **Tạo mã voucher**, tối thiểu 1. |
| Ký tự bắt đầu, số ký tự ngẫu nhiên, ký tự kết thúc | Có | **Cú pháp mã voucher**: mã dài 8–15 ký tự, trong đó ít nhất 5 ký tự ngẫu nhiên, ví dụ *AB#####XY*. |

*Bảng: Các trường của màn hình Thêm đợt phát hành voucher*{ .tbl-cap }

3. Nhập thông tin đợt, giá trị, thời gian và điều kiện theo bảng trên; khai số lượng và cú pháp mã ở phần **Tạo mã voucher**.

4. Chuyển sang thẻ **Phạm vi áp dụng** và chọn khu vực được dùng voucher.

5. Bấm lưu ở cuối màn hình.

## Kết quả

Hệ thống báo *Tạo đợt phát hành voucher thành công*, đợt mới xuất hiện trong danh sách. Mở chi tiết đợt để xem **Danh sách mã voucher** (trạng thái **Chưa sử dụng**, **Đã sử dụng**, **Đã hủy**), in mã ra khổ A4 hoặc tem nhãn, và xem **Lịch sử đơn hàng sử dụng**.

!!! warning "Lưu ý"

    Mỗi đơn hàng chỉ dùng **một mã voucher**. Tại quầy, nhân viên chọn phương thức thanh toán voucher rồi quét mã vạch hoặc gõ mã vào ô *Quét mã vạch hoặc nhập mã voucher...*.


!!! warning "Lưu ý"

    Chưa chọn khu vực nào ở thẻ **Phạm vi áp dụng** thì hệ thống báo *Vui lòng chọn ít nhất một khu vực áp dụng* và không lưu.


!!! tip "Mẹo"

    Coupon và voucher bật tắt độc lập theo cấu hình của chuỗi và có thể dùng song song. Muốn giảm giá cho khách thì dùng coupon ([Tạo và phát hành đợt coupon](../11-khuyen-mai/tao-dot-coupon.md)); muốn khách dùng phiếu thay tiền thì dùng voucher.



---

<p class="kw">Từ khóa tìm kiếm: voucher, phát hành voucher, mã voucher, phiếu quà tặng, thanh toán bằng voucher, in mã voucher</p>
