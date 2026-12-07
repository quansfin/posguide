---
title: "Tạo và phát hành đợt coupon"
description: "Khuyến mại – Tạo và phát hành đợt coupon"
---

# Tạo và phát hành đợt coupon

<span class="doc-code">Hướng dẫn 11.9 · Khuyến mại</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần phát hành một lô mã giảm giá để khách nhập lúc thanh toán — coupon khai trương, coupon tri ân, coupon phát kèm chiến dịch truyền thông. |
| **Trước khi bắt đầu** | Bạn cần quyền xem và tạo coupon. Xác định trước: giảm bao nhiêu, phát bao nhiêu mã, mã trông như thế nào, áp dụng ở đơn vị nào và trong khoảng thời gian nào. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1LwslnqFSGE1VHx0MPTyglh0-fDOTn7l6/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1LwslnqFSGE1VHx0MPTyglh0-fDOTn7l6/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Khuyến mãi** › **Danh sách coupon**.

    ![Màn hình Danh sách coupon](img/hd_35_danh_sach_coupon.png){ loading=lazy }

2. Bấm **Tạo và phát hành coupon** ở góc trên bên phải.

    ![Nút Tạo và phát hành coupon ở góc trên bên phải được khoanh](img/hd_36_nut_tao_coupon.png){ loading=lazy }

3. Màn hình **Thêm đợt phát hành coupon** mở ra với ba thẻ: **Thông tin**, **Tạo mã coupon** và **Phạm vi áp dụng**.

    ![Thẻ Thông tin của màn hình Thêm đợt phát hành coupon](img/hd_37_the_thong_tin_coupon.png){ loading=lazy }

Các trường của thẻ **Thông tin**:

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Đợt phát hành Coupon** | Không | Công tắc bật tắt trạng thái kích hoạt của đợt. Tắt thì mã của đợt không dùng được khi bán hàng. |
| **Tên đợt phát hành** | Có | Gõ tên đợt. |
| **Giá trị coupon** | Có | Nhập số tiền hoặc phần trăm; chọn đơn vị **VND** hoặc **%** ngay cạnh ô. Phần trăm không vượt quá 100. |
| **Số tiền tối đa** | Không | Nhập mức trần số tiền giảm. Dùng với coupon theo phần trăm để giới hạn thiệt hại trên đơn giá trị lớn. |
| **Thời gian bắt đầu** | Có | Chọn ngày bắt đầu áp dụng. |
| **Kết thúc** | Không | Chọn ngày kết thúc. Để trống nghĩa là không giới hạn. |
| **Áp dụng đồng thời với các chương trình khuyến mãi khác** | Không | Ô tích. Quyết định coupon có cộng dồn được với chương trình khuyến mại hay không. |
| **Giá trị đơn hàng tối thiểu từ** | Không | Ô tích. Tích vào mới nhập được số tiền ở ô bên cạnh. |

*Bảng: Các trường của thẻ Thông tin đợt coupon*{ .tbl-cap }

4. Nhập **Tên đợt phát hành**, **Giá trị coupon** và **Thời gian bắt đầu**. Đặt thêm **Số tiền tối đa** nếu coupon giảm theo phần trăm.

5. Cần ràng buộc giá trị đơn thì mở khối **Điều kiện**, tích **Giá trị đơn hàng tối thiểu từ** rồi nhập số tiền.

6. Chuyển sang thẻ **Tạo mã coupon** và khai cú pháp sinh mã.

    ![Thẻ Tạo mã coupon với các trường cú pháp sinh mã](img/hd_38_the_tao_ma_coupon.png){ loading=lazy }

Các trường của thẻ **Tạo mã coupon** — mỗi dòng là một cấu hình sinh mã:

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Số lượng mã coupon** | Có | Số mã cần sinh cho dòng này, **tối thiểu 1**. |
| **Ký tự bắt đầu** | Có | Phần đầu cố định của mã, ví dụ *AB*. |
| **Số lượng ký tự ngẫu nhiên** | Có | Số ký tự hệ thống tự sinh ở giữa mã, **tối thiểu 5**. |
| **Ký tự kết thúc** | Có | Phần cuối cố định của mã, ví dụ *XY*. |

*Bảng: Các trường của thẻ Tạo mã coupon*{ .tbl-cap }

7. Cần nhiều dải mã khác nhau trong cùng một đợt thì thêm dòng cấu hình nữa và khai tương tự.

8. Chuyển sang thẻ **Phạm vi áp dụng**, chọn cấp áp dụng rồi tích các đơn vị.

    ![Thẻ Phạm vi áp dụng của đợt coupon](img/hd_39_the_pham_vi_coupon.png){ loading=lazy }

9. Bấm **Xác nhận**.

## Kết quả

Hệ thống báo *"Tạo đợt phát hành coupon thành công"*, sinh toàn bộ mã theo cấu hình và làm mới danh sách. Đợt mới xuất hiện kèm **Mã phát hành**, **Số lượng mã**, **Giá trị coupon** và **Trạng thái phát hành**.

!!! warning "Lưu ý"

    Hai điều kiện ràng buộc mã coupon: mã dài **8 đến 15 ký tự** và phần ngẫu nhiên **tối thiểu 5 ký tự**. Khai ký tự bắt đầu và kết thúc quá dài sẽ không còn chỗ cho phần ngẫu nhiên. Số lượng mã nhỏ hơn 1 thì hệ thống báo *"Số lượng mã coupon phải lớn hơn hoặc bằng 1"*; phần ngẫu nhiên dưới 5 thì báo *"Số lượng ký tự phải lớn hơn hoặc bằng 5"*.


!!! warning "Lưu ý"

    Thẻ **Phạm vi áp dụng** **bắt buộc chọn tối thiểu một đơn vị**, nếu không hệ thống báo *"Vui lòng chọn khu vực áp dụng"* và không cho lưu.


!!! warning "Lưu ý"

    Bỏ trống một trường bắt buộc ở thẻ nào thì hệ thống **tự chuyển bạn về thẻ đó** và hiện lỗi ngay tại trường. Màn hình tự nhảy thẻ tức là còn thiếu dữ liệu, không phải hệ thống lỗi.


!!! tip "Mẹo"

    Với coupon giảm theo phần trăm, luôn đặt **Số tiền tối đa**. Không đặt thì một đơn giá trị lớn có thể được giảm nhiều hơn dự tính rất nhiều.


!!! tip "Mẹo"

    Dùng **Ký tự bắt đầu** để phân biệt nguồn phát hành — ví dụ *HK* cho bưu cục Hoàn Kiếm, *TT* cho chiến dịch Trung thu. Sau này tra mã là biết ngay mã thuộc đợt nào.



---

<p class="kw">Từ khóa tìm kiếm: tạo coupon, phát hành coupon, sinh mã coupon, cú pháp mã coupon, đợt phát hành</p>
