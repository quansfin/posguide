---
title: "Khai báo chính sách đổi trả và ngưỡng hoàn trả bất thường"
description: "Cấu hình đơn hàng và thanh toán – Khai báo chính sách đổi trả và ngưỡng hoàn trả bất thường"
---

# Khai báo chính sách đổi trả và ngưỡng hoàn trả bất thường

<span class="doc-code">Hướng dẫn 07.3.1 · Cấu hình đơn hàng và thanh toán</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần đặt số ngày khách còn được trả hàng kể từ ngày mua, hoặc đặt mức tiền hoàn trả mà từ đó hệ thống phải cảnh báo cho người quản lý để tránh thất thoát. |
| **Trước khi bắt đầu** | Bạn cần quyền truy cập nhóm cấu hình **Đơn hàng**. Nên thống nhất trước với bộ phận nghiệp vụ bán hàng về số ngày cho phép trả hàng và mức tiền cần cảnh báo. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/107Qmw9hNLFwDZyRkMPzFNz5Ix-Czs82A/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/107Qmw9hNLFwDZyRkMPzFNz5Ix-Czs82A/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Cấu hình** rồi chọn nhóm **Đơn hàng** trong danh sách bên trái.

    Màn hình gồm hai khối cấu hình xếp dọc, mỗi khối có công tắc riêng và ô nhập kèm nút **Lưu** riêng. Các trường như sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | Công tắc **Cấu hình đơn đổi trả** | Không | Bật tắt chính sách đổi trả. Lưu ngay khi bấm. |
    | **Giới hạn thời gian trả hàng** | Có điều kiện | Chỉ hiện khi công tắc **Cấu hình đơn đổi trả** đang bật. Số nguyên lớn hơn hoặc bằng 0, đơn vị **Ngày**. Mặc định là 7. |
    | Công tắc **Cấu hình ngưỡng hoàn trả bất thường** | Không | Bật tắt cảnh báo hoàn trả bất thường. Lưu ngay khi bấm. |
    | **Số tiền hoàn trả lớn hơn hoặc bằng** | Có điều kiện | Chỉ hiện khi công tắc **Cấu hình ngưỡng hoàn trả bất thường** đang bật. Số nguyên lớn hơn hoặc bằng 0, đơn vị **VND**, hiển thị có phân tách hàng nghìn. Mặc định là 25.000. |

    *Bảng: Các trường của màn hình Cấu hình đơn hàng*{ .tbl-cap }

2. Bật **công tắc** ở dòng **Cấu hình đơn đổi trả**. Hệ thống báo *"Đã bật cấu hình đổi trả"* và hiện ô nhập bên dưới.

3. Bật **công tắc** ở dòng **Cấu hình ngưỡng hoàn trả bất thường**. Hệ thống báo *"Đã bật cấu hình ngưỡng hoàn trả bất thường"* và hiện ô nhập số tiền.

    ![Hai công tắc Cấu hình đơn đổi trả và Cấu hình ngưỡng hoàn trả bất thường được khoanh](img/hd_01_cau_hinh_don_hang.png){ loading=lazy }

4. Nhập số ngày vào ô **Giới hạn thời gian trả hàng** rồi bấm **Lưu** ngay bên phải ô đó.

5. Nhập số tiền vào ô **Số tiền hoàn trả lớn hơn hoặc bằng** rồi bấm **Lưu** ngay bên phải ô đó.

    ![Ô Giới hạn thời gian trả hàng và ô Số tiền hoàn trả lớn hơn hoặc bằng được khoanh](img/hd_02_don_hang_o_nhap.png){ loading=lazy }

## Kết quả

Hệ thống báo *"Lưu cấu hình đổi trả thành công"* và *"Lưu cấu hình ngưỡng hoàn trả bất thường thành công"*. Từ lúc này, phiếu trả hàng chỉ lập được trong khoảng số ngày đã khai kể từ ngày mua, và mọi khoản hoàn trả từ ngưỡng đã đặt trở lên đều phát cảnh báo cho người quản lý.

!!! warning "Lưu ý"

    **Hai khối cấu hình lưu riêng nhau.** Mỗi ô nhập có nút **Lưu** của nó. Sửa cả hai ô rồi chỉ bấm một nút thì ô còn lại không được ghi.


!!! warning "Lưu ý"

    Nút **Lưu** ở trạng thái mờ khi giá trị trong ô trùng đúng giá trị đang lưu. Đây là dấu hiệu bạn chưa sửa gì, không phải thiếu quyền.


!!! warning "Lưu ý"

    Tắt công tắc là ô nhập tương ứng **biến mất** khỏi màn hình. Giá trị đã khai không mất, bật lại là hiện đúng như cũ — nhưng trong lúc tắt thì hệ thống không áp dụng giới hạn hay cảnh báo nào.


!!! tip "Mẹo"

    Đưa chuột vào biểu tượng dấu hỏi cạnh tên từng cấu hình để xem giải thích ngắn ngay trên màn hình, không phải mở tài liệu.



---

<p class="kw">Từ khóa tìm kiếm: cấu hình đơn hàng, đổi trả, thời gian trả hàng, ngưỡng hoàn trả, hoàn trả bất thường</p>
