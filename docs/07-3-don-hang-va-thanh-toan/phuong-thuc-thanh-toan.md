---
title: "Bật tắt các phương thức thanh toán được phép dùng"
description: "Cấu hình đơn hàng và thanh toán – Bật tắt các phương thức thanh toán được phép dùng"
---

# Bật tắt các phương thức thanh toán được phép dùng

<span class="doc-code">Hướng dẫn 07.3.4 · Cấu hình đơn hàng và thanh toán</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần quy định nhân viên được thu tiền bằng những phương thức nào khi lập chứng từ bán hàng — chẳng hạn tắt **Thanh toán bằng điểm** khi chưa triển khai khách hàng thân thiết. |
| **Trước khi bắt đầu** | Bạn phải là quản trị viên cấp Tổng công ty hoặc cán bộ quản lý cấp tỉnh. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1sIlptOK34DmoQ8auHkSBy0KBVioTf_0N/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1sIlptOK34DmoQ8auHkSBy0KBVioTf_0N/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Cấu hình** rồi chọn nhóm **Cấu hình phương thức thanh toán** trong danh sách bên trái.

2. Đọc khối **Phương thức thanh toán hỗ trợ**. Mỗi dòng là một phương thức kèm công tắc bật tắt:

    | Phương thức | Ý nghĩa |
    |---|---|
    | **Tiền mặt** | Thu tiền mặt tại quầy |
       | **PostPay** | Thanh toán qua ví điện tử của Tổng công ty Bưu điện Việt Nam |
    | **Thanh toán bằng điểm** | Trừ điểm tích luỹ của khách hàng thân thiết |
       | **Đa phương thức** | Cho phép một chứng từ thanh toán bằng nhiều phương thức cùng lúc |

    *Bảng: Các phương thức thanh toán bật tắt được*{ .tbl-cap }

3. Bật hoặc tắt **công tắc** của phương thức cần thay đổi. Màn hình không có **Chuyển khoản** (giữ nguyên trạng thái hiện có, quản lý qua tài khoản thanh toán) và không có **Thẻ VISA** (hệ thống không hỗ trợ). Không có nút lưu riêng — thay đổi được ghi ngay.

    ![Công tắc của hai phương thức thanh toán được khoanh](img/hd_60_phuong_thuc_thanh_toan.png){ loading=lazy }

    ![Khối Phương thức thanh toán hỗ trợ sau khi đã tắt một phương thức](img/hd_61_phuong_thuc_da_tat.png){ loading=lazy }

## Kết quả

Hệ thống báo *"Cập nhật thành công"*. Từ lúc này, khi lập chứng từ bán hàng nhân viên chỉ chọn được những phương thức đang bật.

!!! warning "Lưu ý"

    Phương thức **chưa từng được khai báo** được hệ thống coi là **đang bật**, và công tắc hiển thị ở trạng thái bật. Lần đầu vào màn hình thấy tất cả đều bật là bình thường, không phải ai đó đã cấu hình sẵn.


!!! warning "Lưu ý"

    Mỗi lần bấm một công tắc, hệ thống ghi lại **trạng thái của toàn bộ** phương thức chứ không ghi riêng phương thức bạn vừa bấm. Vì vậy đừng mở màn hình này ở hai nơi cùng lúc — lần ghi sau đè lên lần ghi trước.


!!! warning "Lưu ý"

    Cập nhật thất bại thì công tắc **tự trở lại trạng thái trước đó**. Bấm xong thấy công tắc nhảy ngược lại kèm thông báo lỗi nghĩa là hệ thống chưa ghi được, không phải bạn bấm hụt.


!!! warning "Lưu ý"

    Phải còn **ít nhất một** phương thức đang bật. Tắt phương thức cuối cùng thì hệ thống báo *Phải bật ít nhất một phương thức thanh toán* và không lưu, vì quầy sẽ không còn cách thu tiền.


!!! tip "Mẹo"

    Tắt **Đa phương thức** buộc mỗi chứng từ chỉ dùng một phương thức duy nhất. Dùng khi muốn đơn giản hoá đối soát cuối ca tại các điểm bán ít giao dịch.



---

<p class="kw">Từ khóa tìm kiếm: phương thức thanh toán, tiền mặt, PostPay, thanh toán bằng điểm, đa phương thức</p>
