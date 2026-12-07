---
title: "Ghi nợ chính thức cho kỳ"
description: "Hàng ký gửi – Ghi nợ chính thức cho kỳ"
---

# Ghi nợ chính thức cho kỳ

<span class="doc-code">Hướng dẫn 16.5 · Hàng ký gửi</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Bước cuối của một kỳ ký gửi — khi hoá đơn nhà cung cấp đã khớp biên bản và bạn cần chuyển số đã đối soát thành công nợ chính thức để mở đường cho việc chi tiền. |
| **Trước khi bắt đầu** | Kỳ phải ở trạng thái **Đã chốt**, đã có hoá đơn nhà cung cấp trong kỳ, và kết quả đối chiếu phải là **Khớp biên bản** — xem công việc [Ghi nhận hoá đơn nhà cung cấp cho kỳ](../16-hang-ky-gui/ghi-nhan-hoa-don-ncc.md). Bạn cần biết kho nào của đơn vị sẽ đứng ra ghi khoản nợ này. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1Y64-wG-0he1Nsq0VYv0iDeLIuYksGn3Z/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1Y64-wG-0he1Nsq0VYv0iDeLIuYksGn3Z/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Ở thẻ **Hoá đơn NCC** của kỳ, kiểm tra ô thông báo đầu thẻ đang là **Khớp biên bản**.

2. Bấm **Ghi nợ chính thức** ở cuối thẻ.

    ![Nút Ghi nợ chính thức ở cuối thẻ Hoá đơn NCC được khoanh](img/hd_31_nut_ghi_no.png){ loading=lazy }

3. Đọc màn hình **Ghi nợ chính thức cho kỳ này?** — ô cảnh báo màu vàng nêu rõ hệ quả của bước này.

    ![Màn hình xác nhận ghi nợ chính thức với ô chọn kho ghi nợ](img/hd_32_man_ghi_no.png){ loading=lazy }

Màn hình xác nhận chỉ có một trường phải khai:

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Kho ghi nợ** | Có | Chọn từ danh sách. Danh sách chỉ gồm kho thuộc đúng đơn vị đứng tên kỳ và đã phát sinh chứng từ với nhà cung cấp của kỳ; nhãn mỗi lựa chọn gồm tên kho và số chứng từ. Chỉ có một kho hợp lệ thì hệ thống điền sẵn; nhiều kho thì để trống, bạn tự chọn. |

*Bảng: Trường của màn hình xác nhận ghi nợ chính thức*{ .tbl-cap }

4. Chọn kho ở ô **Kho ghi nợ**. Nhãn mỗi lựa chọn gồm tên kho và số chứng từ kho đó đã phát sinh với nhà cung cấp của kỳ.

    ![Ô chọn Kho ghi nợ được khoanh](img/hd_33_o_kho_ghi_no.png){ loading=lazy }

5. Bấm **Ghi nợ chính thức** để xác nhận.

    ![Nút Ghi nợ chính thức trên màn hình xác nhận được khoanh](img/hd_34_nut_xac_nhan_ghi_no.png){ loading=lazy }

## Kết quả

Hệ thống báo **Đã ghi nợ chính thức**. Khoản nợ vào sổ công nợ nhà cung cấp và cộng vào dư nợ của kho bạn chọn. Nhãn trạng thái kỳ đổi thành **Đã ghi nợ**, nút chuyển thành **Đã ghi nợ chính thức** và không bấm được nữa.

!!! warning "Lưu ý"

    Chỉ có một kho hợp lệ thì hệ thống điền sẵn. Nhiều kho thì ô để trống và bạn phải tự chọn — hệ thống cố ý không đoán hộ, vì chọn sai kho là khoản nợ không hiện trên màn hình công nợ của kho đúng.


!!! warning "Lưu ý"

    Ô **Kho ghi nợ** chỉ liệt kê kho thuộc **đúng đơn vị đứng tên kỳ** và đã phát sinh chứng từ với nhà cung cấp của kỳ. Chọn kho của đơn vị khác thì hệ thống chặn và nói rõ kho đó thuộc đơn vị nào.


!!! warning "Lưu ý"

    Ô báo **Không có kho nào đã phát sinh chứng từ với nhà cung cấp của kỳ này** nghĩa là kỳ không có kho hợp lệ để ghi nợ. Rà lại đơn vị của kỳ và các phiếu nhập xuất đã phát sinh với nhà cung cấp đó.


!!! warning "Lưu ý"

    Bút toán sinh ra sau khi ghi nợ **không sửa trực tiếp được**, chỉ điều chỉnh bằng chứng từ điều chỉnh. Đọc lại số tiền trên hoá đơn và biên bản một lần nữa trước khi xác nhận.


!!! warning "Lưu ý"

    Bấm ghi nợ lại một kỳ đã ghi nợ thì hệ thống bỏ qua và thông báo kỳ đã ghi nợ trước đó, không tạo dữ liệu trùng.


!!! tip "Mẹo"

    Kỳ không phát sinh nghĩa vụ, hoặc phần giảm trừ lớn hơn phần phát sinh, thì hệ thống không ghi nợ nhưng vẫn khép kỳ lại — đây là trường hợp bình thường, không cần xử lý thêm.


!!! tip "Mẹo"

    Việc chi tiền cho nhà cung cấp làm ở màn hình **Công nợ NCC**, và chỉ mở khoá khi nhà cung cấp đó **không còn** khoản nào ở trạng thái **Tạm tính** — kể cả khoản thuộc kỳ khác. Còn bị chặn thì tra lại ở màn hình **Công nợ hàng ký gửi**, xem công việc [Tra cứu công nợ hàng ký gửi](../16-hang-ky-gui/tra-cuu-cong-no-ky-gui.md).



---

<p class="kw">Từ khóa tìm kiếm: ghi nợ chính thức, kho ghi nợ, công nợ chính thức ký gửi, mở khoá lệnh chi</p>
