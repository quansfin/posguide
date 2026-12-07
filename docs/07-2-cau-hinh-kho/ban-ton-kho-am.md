---
title: "Khai báo cho phép bán tồn kho âm"
description: "Cấu hình kho – Khai báo cho phép bán tồn kho âm"
---

# Khai báo cho phép bán tồn kho âm

<span class="doc-code">Hướng dẫn 07.2.3 · Cấu hình kho</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần cho một số điểm bán tiếp tục bán hàng ngay cả lúc tồn kho trên hệ thống không đủ — thường gặp ở điểm bán có luồng hàng luân chuyển nhanh, hàng đã về quầy nhưng phiếu nhập chưa kịp ghi nhận. |
| **Trước khi bắt đầu** | Bạn phải là quản trị viên cấp Tổng công ty. Mô hình tổ chức phải được khai báo trước. Nên thống nhất danh sách đơn vị được phép bán âm với bộ phận kế toán kho. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1I7XsZLJIXqpbqsTYp1MLZyKSNoOfESV1/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1I7XsZLJIXqpbqsTYp1MLZyKSNoOfESV1/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Cấu hình** rồi chọn nhóm **Bán tồn kho âm** trong danh sách bên trái.

2. Đọc nội dung đang có trên biểu mẫu **Cấu hình bán tồn kho âm**. Các trường như sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Tên cấu hình** | Có | Gõ tên gợi nhớ cho chính sách này. Bỏ trống thì hệ thống báo *"Vui lòng nhập tên cấu hình"*. |
    | **Mô tả** | Không | Ghi chú lý do áp dụng, tối đa 200 ký tự. Góc dưới ô nhập hiển thị số ký tự đã gõ. |
    | **Phạm vi áp dụng** | Có | Bộ chọn đơn vị. Chọn cấp ở ô **Áp dụng cho** rồi tích các đơn vị ở các cột bên dưới. Không chọn đơn vị nào thì hệ thống báo *"Vui lòng chọn ít nhất một phạm vi áp dụng"*. |
    | Công tắc kích hoạt | Không | Nằm ở góc trên bên phải tiêu đề. Quyết định cấu hình có hiệu lực hay không. |

    *Bảng: Các trường của màn hình Cấu hình bán tồn kho âm*{ .tbl-cap }

3. Nhập nội dung vào ô **Tên cấu hình** và ô **Mô tả**.

    ![Ô Tên cấu hình và công tắc kích hoạt được khoanh](img/hd_20_ban_ton_kho_am.png){ loading=lazy }

4. Ở ô **Áp dụng cho**, chọn **Bưu điện tỉnh**, **Bưu điện xã** hoặc **Điểm bán**, rồi tích chọn các đơn vị trong các cột bên dưới.

5. Bấm **Lưu cấu hình** ở góc dưới bên phải.

    ![Ô Áp dụng cho và nút Lưu cấu hình được khoanh](img/hd_21_ban_ton_kho_am_pham_vi.png){ loading=lazy }

6. Sau khi lưu thành công, bật **công tắc** ở góc trên bên phải tiêu đề để cấu hình có hiệu lực. Hệ thống báo *"Đã bật cấu hình bán tồn kho âm"*.

## Kết quả

Hệ thống báo *"Lưu cấu hình bán tồn kho âm thành công"*. Sau khi bật công tắc, các đơn vị trong phạm vi đã chọn bán hàng được ngay cả khi tồn kho ghi nhận không đủ, cho tới khi cấu hình bị tắt hoặc phạm vi thay đổi.

!!! warning "Lưu ý"

    **Phải lưu trước rồi mới bật được công tắc.** Bật công tắc khi chưa từng lưu cấu hình thì hệ thống báo *"Vui lòng nhập tên cấu hình trước khi kích hoạt"* hoặc *"Vui lòng chọn ít nhất một phạm vi áp dụng"* và giữ nguyên trạng thái tắt.


!!! warning "Lưu ý"

    Hệ thống chỉ giữ **một** cấu hình bán tồn kho âm duy nhất. Mỗi lần lưu là **ghi đè** toàn bộ cấu hình cũ, kể cả danh sách đơn vị. Muốn thêm một điểm bán vào phạm vi thì phải giữ nguyên các đơn vị đang có rồi tích thêm — bỏ tích đơn vị cũ là đơn vị đó mất quyền bán âm ngay khi lưu.


!!! warning "Lưu ý"

    Cho phép bán âm **chỉ áp cho bán hàng**. Chuyển kho, trả nhà cung cấp và các phiếu kho khác vẫn bị chặn khi vượt tồn, dù đơn vị nằm trong phạm vi bán âm.


!!! warning "Lưu ý"

    Nhóm cấu hình này chỉ hiện với tài khoản Tổng công ty; người dùng cấp tỉnh, xã và điểm bán không thấy nhóm **Bán tồn kho âm** trong danh sách cấu hình.


!!! warning "Lưu ý"

    Bán tồn kho âm khiến số tồn trên hệ thống có thể xuống dưới 0. Số liệu tồn kho và giá vốn của các đơn vị này chỉ khớp trở lại sau khi phiếu nhập bù được ghi nhận — cân nhắc kỹ trước khi mở phạm vi rộng.


!!! tip "Mẹo"

    Tích ô **Hiển thị các đơn vị đã chọn** ở dòng trạng thái của bộ chọn phạm vi để soát lại đúng những đơn vị đang được chọn, không phải cuộn hết cả danh sách.



---

<p class="kw">Từ khóa tìm kiếm: bán tồn kho âm, bán âm, tồn kho không đủ, cho phép bán khi hết tồn</p>
