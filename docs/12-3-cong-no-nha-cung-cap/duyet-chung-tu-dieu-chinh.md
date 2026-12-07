---
title: "Duyệt, từ chối và đảo chứng từ điều chỉnh"
description: "Công nợ nhà cung cấp – Duyệt, từ chối và đảo chứng từ điều chỉnh"
---

# Duyệt, từ chối và đảo chứng từ điều chỉnh

<span class="doc-code">Hướng dẫn 12.3.6 · Công nợ nhà cung cấp</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bạn là người có thẩm quyền duyệt công nợ và cần xử lý các chứng từ điều chỉnh đang chờ, hoặc khi phát hiện một chứng từ đã duyệt bị sai và cần triệt tiêu. |
| **Trước khi bắt đầu** | Bạn cần quyền duyệt công nợ của đơn vị. Nên đọc biên bản đối chiếu kèm theo trước khi duyệt. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1ySSsk3r9DvXTMCXYzQt6eW-iCgOP62Nw/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1ySSsk3r9DvXTMCXYzQt6eW-iCgOP62Nw/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Trên màn hình **Công nợ NCC**, bấm thẻ **Chứng từ điều chỉnh**.

    ![Thẻ Chứng từ điều chỉnh trên dải thẻ được khoanh](img/hd_21_the_chung_tu.png){ loading=lazy }

2. Chọn **Chờ duyệt** ở ô **Trạng thái duyệt** để lọc ra các chứng từ cần xử lý.

    ![Ô Trạng thái duyệt được khoanh](img/hd_27_loc_trang_thai_duyet.png){ loading=lazy }

3. Đọc hai thẻ tổng **Chứng từ chờ duyệt** và **Chứng từ nháp** để nắm khối lượng đang tồn.

    ![Hai thẻ tổng số chứng từ chờ duyệt và nháp](img/hd_28_the_tong_chung_tu.png){ loading=lazy }

4. Soát từng dòng: ngày, mã chứng từ, loại, đơn vị, nhà cung cấp, số tiền, số biên bản và trạng thái.

    ![Bảng danh sách chứng từ điều chỉnh](img/hd_29_bang_chung_tu.png){ loading=lazy }

5. Bấm **Duyệt** ở cột **Thao tác** của chứng từ hợp lệ, rồi xác nhận trong hộp thoại hiện ra.

    ![Nút Duyệt ở cột Thao tác được khoanh](img/hd_30_nut_duyet.png){ loading=lazy }

6. Bấm **Từ chối** với chứng từ không hợp lệ, rồi xác nhận.

    ![Nút Từ chối ở cột Thao tác được khoanh](img/hd_31_nut_tu_choi.png){ loading=lazy }

7. Với chứng từ đã duyệt nhưng phát hiện sai, bấm **Đảo chứng từ** và xác nhận.

    ![Nút Đảo chứng từ trên dòng chứng từ đã duyệt được khoanh](img/hd_32_nut_dao_chung_tu.png){ loading=lazy }

## Kết quả

Chứng từ đổi trạng thái tương ứng. Chứng từ vừa duyệt làm số dư công nợ cập nhật **ngay lập tức**, và khoản đó xuất hiện trong các thẻ tổng của **Công nợ NCC theo kỳ**.

!!! warning "Lưu ý"

    Duyệt xong thì **không sửa được chứng từ nữa** và số dư đổi ngay. Kiểm số tiền, chiều điều chỉnh và số biên bản trước khi bấm **Duyệt**.


!!! warning "Lưu ý"

    **Đảo chứng từ không xoá chứng từ gốc.** Hệ thống ghi thêm một chứng từ ngược dấu, cả hai cùng nằm trên sổ. Đây là cách sửa đúng về mặt kế toán, nhưng đồng nghĩa danh sách sẽ có hai dòng cho một sự việc.


!!! warning "Lưu ý"

    Một chứng từ đảo **không đảo tiếp được** — nút không hiện trên dòng đó. Đảo nhầm thì phải lập chứng từ điều chỉnh mới.


!!! warning "Lưu ý"

    **Người lập chứng từ không được tự duyệt chứng từ của mình** — hệ thống từ chối và yêu cầu người khác duyệt. Chứng từ bạn tự lập phải chuyển cho người có thẩm quyền khác xử lý.


!!! warning "Lưu ý"

    Nếu hệ thống kế toán **chưa khai quy tắc định khoản** cho bản chất khoản tiền này, việc duyệt vẫn hoàn tất và số dư vẫn cập nhật, nhưng **chưa sinh bút toán hạch toán**. Số công nợ đúng mà sổ kế toán còn thiếu bút toán — cần báo kế toán bổ sung quy tắc rồi kiểm lại.


!!! warning "Lưu ý"

    Chứng từ ở trạng thái **Nháp** chỉ có thao tác **Nộp duyệt**, không duyệt trực tiếp được.


!!! tip "Mẹo"

    Nút **Duyệt** và **Từ chối** chỉ hiện trên dòng ở trạng thái **Chờ duyệt**; nút **Đảo chứng từ** chỉ hiện trên chứng từ gốc **Đã duyệt**. Không thấy nút nào thì kiểm cột trạng thái trước khi nghĩ tới lỗi phân quyền.



---

<p class="kw">Từ khóa tìm kiếm: duyệt chứng từ điều chỉnh, từ chối chứng từ, đảo chứng từ công nợ, chứng từ chờ duyệt</p>
