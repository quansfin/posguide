---
title: "Khai báo nội dung, kênh gửi và vai trò nhận thông báo"
description: "Cấu hình vận hành – Khai báo nội dung, kênh gửi và vai trò nhận thông báo"
---

# Khai báo nội dung, kênh gửi và vai trò nhận thông báo

<span class="doc-code">Hướng dẫn 07.4.3 · Cấu hình vận hành</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần quyết định một sự kiện nghiệp vụ có gửi thông báo hay không, gửi bằng kênh nào, nội dung ra sao và ai là người nhận. |
| **Trước khi bắt đầu** | Bạn cần quyền cấu hình thông báo. Danh mục vai trò phải được khai báo trước. Nên chuẩn bị sẵn nội dung thông báo và danh sách vai trò cần nhận cho từng kênh. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/14ls4hz02kssKeGsmTOgTqWlvmzUORAhh/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/14ls4hz02kssKeGsmTOgTqWlvmzUORAhh/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Cấu hình** rồi chọn nhóm **Cấu hình thông báo** trong danh sách bên trái.

2. Gõ vào ô **Tìm kiếm loại thông báo, theo tính năng** để tìm loại thông báo cần khai báo. Không tìm thấy thì hệ thống hiển thị *"Không tìm thấy loại thông báo"*.

3. Bấm **Chi tiết** ở dòng loại thông báo cần khai.

    ![Ô tìm kiếm loại thông báo và nút Chi tiết được khoanh](img/hd_40_danh_sach_thong_bao.png){ loading=lazy }

    Màn hình chi tiết mở ra với các trường sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Mã loại thông báo** | Có | Mã kỹ thuật của loại thông báo, ví dụ *TRANSFER_STOCK*. Không sửa khi đang xem loại thông báo đã có. |
    | **Tên hiển thị thông báo** | Có | Tên đọc được của sự kiện, ví dụ *Chuyển kho*. |
    | **Thuộc tính năng (Danh mục)** | Không | Chọn nhóm nghiệp vụ của loại thông báo này. |
    | **Trạng thái** | Không | Công tắc **Bật** / **Tắt** hiệu lực của loại thông báo. |
    | Ô tích chọn kênh | Có | Mỗi kênh là một ô tích. Kênh nào tích thì mới hiện phần khai nội dung của kênh đó. Kênh bị khoá không tích được. |
    | **Tiêu đề** | Có điều kiện | Bắt buộc với kênh đang bật. Thiếu thì hệ thống báo *"Vui lòng nhập đầy đủ tiêu đề và nội dung cho kênh"* kèm tên kênh. |
    | **Email người gửi** | Có điều kiện | Chỉ hiện với kênh thư điện tử. Sai định dạng thì báo *"Email người gửi không hợp lệ"*. |
    | **Vai trò nhận thông báo** | Có điều kiện | Chọn được nhiều vai trò. Bắt buộc với kênh đang bật; thiếu thì báo *"Vui lòng chọn vai trò nhận thông báo cho kênh"* kèm tên kênh. |
    | **Nội dung** | Có điều kiện | Bắt buộc với kênh đang bật. Chèn được tham số động vào vị trí con trỏ. |

    *Bảng: Các trường của màn hình chi tiết loại thông báo*{ .tbl-cap }

4. Tích chọn **ô tích** của kênh cần dùng. Phần khai nội dung của kênh đó hiện ra ngay bên dưới.

    ![Ô tích chọn kênh thông báo và nút Cập nhật được khoanh](img/hd_42_chi_tiet_thong_bao.png){ loading=lazy }

5. Với mỗi kênh đã tích, nhập nội dung vào ô **Tiêu đề** và ô **Nội dung**, rồi chọn giá trị ở ô **Vai trò nhận thông báo**. Riêng kênh thư điện tử nhập thêm ô **Email người gửi**.

6. Đặt con trỏ vào vị trí cần chèn trong ô **Nội dung**, rồi bấm vào một tham số trong khối **Các tham số có thể sử dụng (nhấn để chèn)**. Tham số được chèn vào đúng vị trí con trỏ dưới dạng `{{tên tham số}}`.

7. Bấm **Cập nhật** ở góc trên bên phải màn hình chi tiết.

8. Cần bật hoặc tắt nhanh một loại thông báo mà không mở chi tiết thì bấm **công tắc** ngay trên dòng đó ở danh sách.

    ![Công tắc bật tắt của một loại thông báo trên danh sách được khoanh](img/hd_41_thong_bao_bat_tat.png){ loading=lazy }

## Kết quả

Hệ thống báo *"Cập nhật cấu hình thông báo thành công"*, đóng màn hình chi tiết và làm mới danh sách. Với thao tác bật tắt nhanh trên danh sách, hệ thống báo *"Cập nhật trạng thái thông báo thành công"*. Loại thông báo được gửi theo đúng kênh, nội dung và danh sách vai trò vừa khai báo.

!!! warning "Lưu ý"

    Kênh nào **đang tích** thì bắt buộc phải có đủ **Tiêu đề**, **Nội dung** và **Vai trò nhận thông báo**. Thiếu một trong ba, hệ thống từ chối lưu **toàn bộ** cấu hình chứ không lưu riêng các kênh hợp lệ.


!!! warning "Lưu ý"

    Tham số động phải viết đúng dạng `{{tên tham số}}` và phải là tham số có trong khối gợi ý của chính loại thông báo đó. Gõ tay một tên tham số không có trong danh sách thì lúc gửi hệ thống để nguyên chuỗi đó trong nội dung, người nhận đọc được cả dấu ngoặc.


!!! warning "Lưu ý"

    Người khác sửa cùng cấu hình trong lúc bạn đang mở thì hệ thống báo *"Cấu hình đã được người khác cập nhật. Dữ liệu mới nhất đang được tải lại."* và tải lại bản mới nhất — **nội dung bạn đang gõ dở sẽ mất**. Thống nhất trước ai là người sửa, đừng mở cùng lúc.


!!! tip "Mẹo"

    Bấm vào tham số trong khối gợi ý thay vì gõ tay — hệ thống chèn đúng cú pháp vào đúng vị trí con trỏ, không sai chính tả tên tham số.


!!! tip "Mẹo"

    Muốn tạm ngừng một loại thông báo thì tắt công tắc ngay trên danh sách, nhanh hơn mở chi tiết rồi bỏ tích từng kênh — và nội dung đã khai vẫn giữ nguyên cho lần bật lại.



---

<p class="kw">Từ khóa tìm kiếm: cấu hình thông báo, kênh thông báo, vai trò nhận thông báo, mẫu thông báo, tham số động</p>
