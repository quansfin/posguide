---
title: "Khai báo cho phép nhận đặt hàng trước"
description: "Cấu hình vận hành – Khai báo cho phép nhận đặt hàng trước"
---

# Khai báo cho phép nhận đặt hàng trước

<span class="doc-code">Hướng dẫn 07.4.1 · Cấu hình vận hành</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần cho phép một số điểm bán tiếp nhận nhu cầu mua của khách và giữ chỗ hàng hoá trước khi xuất bán chính thức — thường áp cho điểm bán ở khu vực đông dân, hàng hay hết trong ngày. |
| **Trước khi bắt đầu** | Bạn phải là quản trị viên cấp Tổng công ty. Mô hình tổ chức phải được khai báo trước. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1TjiJ7dX4_LB6N26i0QTjfceVngWSltiY/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1TjiJ7dX4_LB6N26i0QTjfceVngWSltiY/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Cấu hình** rồi chọn nhóm **Nhận đặt hàng trước** trong danh sách bên trái.

    Toàn bộ cấu hình nằm trên một biểu mẫu duy nhất. Các trường như sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Tên cấu hình** | Có | Gõ tên gợi nhớ cho chính sách này. Bỏ trống thì hệ thống báo *"Vui lòng nhập tên cấu hình"*. |
    | **Mô tả** | Không | Ghi chú lý do áp dụng, tối đa 200 ký tự. Góc dưới ô nhập hiển thị số ký tự đã gõ. |
    | **Phạm vi áp dụng** | Có | Bộ chọn đơn vị. Chọn cấp ở ô **Áp dụng cho** rồi tích các đơn vị. Không chọn thì báo *"Vui lòng chọn ít nhất một phạm vi áp dụng"*. |
    | Công tắc kích hoạt | Không | Nằm ở góc trên bên phải tiêu đề. Chỉ bật được sau khi cấu hình đã lưu. |

    *Bảng: Các trường của màn hình Cấu hình nhận đặt hàng trước*{ .tbl-cap }

2. Nhập nội dung vào ô **Tên cấu hình** và ô **Mô tả**.

    ![Ô Tên cấu hình và công tắc kích hoạt được khoanh](img/hd_01_nhan_dat_hang_truoc.png){ loading=lazy }

3. Ở ô **Áp dụng cho**, chọn **Bưu điện tỉnh**, **Bưu điện xã** hoặc **Điểm bán**, rồi tích chọn các đơn vị trong các cột bên dưới.

4. Bấm **Lưu cấu hình** ở góc dưới bên phải.

    ![Ô Áp dụng cho và nút Lưu cấu hình được khoanh](img/hd_02_nhan_dat_hang_truoc_pham_vi.png){ loading=lazy }

5. Sau khi lưu thành công, bật **công tắc** ở góc trên bên phải tiêu đề.

## Kết quả

Hệ thống báo *"Lưu cấu hình nhận đặt hàng trước thành công"*, sau đó báo *"Đã bật cấu hình nhận đặt hàng trước"* khi bạn bật công tắc. Các điểm bán trong phạm vi đã chọn nhận đặt hàng trước được ngay.

!!! warning "Lưu ý"

    Mỗi lần lưu, hệ thống **đồng bộ lại quyền** cho toàn bộ điểm bán: điểm bán trong phạm vi được cấp quyền nhận đặt hàng trước, còn điểm bán bị đưa ra khỏi phạm vi so với lần lưu trước thì **bị thu hồi quyền** ngay. Bỏ tích nhầm một điểm bán là điểm đó mất quyền nhận đặt hàng trước từ lúc bấm lưu.


!!! warning "Lưu ý"

    Hệ thống chỉ giữ **một** cấu hình nhận đặt hàng trước duy nhất, lần lưu sau ghi đè lần trước kể cả danh sách đơn vị. Muốn thêm điểm bán thì giữ nguyên các đơn vị đang tích rồi tích thêm.


!!! warning "Lưu ý"

    **Tắt công tắc là thu hồi quyền của toàn bộ điểm bán trong phạm vi**, không phải chỉ tạm dừng ghi nhận đơn mới. Cân nhắc kỹ trước khi tắt.


!!! warning "Lưu ý"

    Bật công tắc khi cấu hình chưa từng được lưu thì hệ thống báo *"Vui lòng nhập tên cấu hình trước khi kích hoạt"* và giữ nguyên trạng thái tắt. Hệ thống chưa có cấu hình nào thì báo *"Chuỗi chưa có cấu hình cho phép đặt hàng giữ chỗ"*.


!!! tip "Mẹo"

    Điểm bán mới lập hoặc chuyển sang đơn vị khác được hệ thống tự đồng bộ lại quyền theo cấu hình đang hiệu lực — không phải vào đây tích tay từng điểm bán mới.



---

<p class="kw">Từ khóa tìm kiếm: nhận đặt hàng trước, đặt trước, giữ chỗ hàng hoá, booking</p>
