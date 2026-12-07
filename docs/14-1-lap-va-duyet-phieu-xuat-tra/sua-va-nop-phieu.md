---
title: "Sửa và nộp phiếu xuất trả"
description: "Lập và duyệt phiếu xuất trả – Sửa và nộp phiếu xuất trả"
---

# Sửa và nộp phiếu xuất trả

<span class="doc-code">Hướng dẫn 14.1.2 · Lập và duyệt phiếu xuất trả</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bạn cần sửa lại phiếu đã lập — thêm bớt mặt hàng, đổi lô, đổi serial, sửa số lượng hay lý do — hoặc khi cần nộp một phiếu đang để **Nháp** cho cấp trên duyệt. |
| **Trước khi bắt đầu** | Phiếu phải do chính điểm bán của bạn lập và đang ở trạng thái **Nháp** hoặc **Chờ duyệt**. Phiếu đã được cấp trên duyệt, đã gom, đã tách hay đã xử lý thì không sửa được nữa. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1uano7PYOLK4qzONGhOjJjDy3hi9KClCy/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1uano7PYOLK4qzONGhOjJjDy3hi9KClCy/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Kho hàng** › **Xuất trả NCC**, tìm dòng phiếu cần sửa rồi bấm **Xử lý** ở cột **Hành động**.

    ![Menu Xử lý của một phiếu Nháp với ba việc Sửa, Nộp phiếu, Huỷ phiếu được khoanh](img/hd_10_menu_xu_ly_nhap.png){ loading=lazy }

2. Việc **Sửa** mở ra màn hình **Sửa phiếu nháp xuất trả nhà cung cấp**.

    Màn hình giống hệt màn hình lập phiếu mới, chỉ khác hai điểm: nguồn hàng luôn mở sẵn ở **Theo SKU / Mã lô / Serial** để bạn thêm bớt tự do, và nút chính ở cuối màn hình mang nhãn **Nộp phiếu (chờ duyệt)** thay cho **Tạo phiếu (chờ duyệt)**. Ý nghĩa các trường xem bảng ở công việc [Lập phiếu xuất trả nhà cung cấp](../14-1-lap-va-duyet-phieu-xuat-tra/tao-phieu-xuat-tra.md).

    ![Màn hình sửa phiếu với bảng Danh sách sản phẩm trả](img/hd_02_man_hinh_tao.png){ loading=lazy }

3. Sửa nội dung phiếu: thêm mặt hàng qua ô **Thêm sản phẩm theo SKU**, **Mã lô hàng** hoặc **Nhập / quét serial**; xoá dòng không trả nữa bằng biểu tượng thùng rác ở cuối dòng; sửa **SL trả**, **Lô**, **Serial** và **Lý do trả hàng**.

4. Bấm **Lưu nháp** để giữ nguyên trạng thái phiếu, hoặc **Nộp phiếu (chờ duyệt)** để chuyển phiếu sang chờ cấp trên duyệt.

    ![Hai nút Lưu nháp và Tạo phiếu (chờ duyệt) ở cuối màn hình được khoanh](img/hd_09_nut_luu.png){ loading=lazy }

5. Nộp một phiếu **Nháp** mà không cần sửa gì thì chọn thẳng **Nộp phiếu** trong menu **Xử lý**, rồi bấm **OK** trong hộp xác nhận.

    ![Hộp xác nhận Nộp phiếu nháp](img/hd_11_xac_nhan_nop.png){ loading=lazy }

## Kết quả

Hệ thống báo **Đã cập nhật phiếu xuất trả** khi bạn lưu, hoặc **Đã nộp phiếu — chờ duyệt** khi bạn nộp. Phiếu vừa nộp đổi nhãn từ **Nháp** sang **Chờ duyệt** trên danh sách và các cấp duyệt nhìn thấy nó.

!!! warning "Lưu ý"

    Khi bạn lưu, hệ thống **thay toàn bộ** danh sách hàng của phiếu bằng danh sách đang hiển thị trên màn hình — không phải cộng thêm. Dòng nào bạn xoá khỏi màn hình là mất khỏi phiếu. Hệ thống cũng lấy lại giá gốc lô và tính lại tổng tiền phiếu.


!!! warning "Lưu ý"

    Phiếu đang ở **Chờ duyệt** vẫn sửa được, nhưng lúc lưu hệ thống kiểm tra lại tồn kho cho bộ hàng mới. Kho không còn đủ thì bị chặn kèm số lượng còn lại thật — hãy giảm số lượng cho khớp rồi lưu lại.


!!! warning "Lưu ý"

    Nộp phiếu khi phiếu **chưa có sản phẩm nào** sẽ bị chặn với thông báo "Phiếu nháp chưa có sản phẩm để nộp". Thêm ít nhất một dòng hàng có số lượng lớn hơn 0 rồi nộp lại.


!!! tip "Mẹo"

    Bấm **Nộp phiếu** trên một phiếu đã ở trạng thái **Chờ duyệt** thì hệ thống bỏ qua, không tạo phiếu trùng và không đổi gì. Bấm nhầm hai lần không gây hại.



---

<p class="kw">Từ khóa tìm kiếm: sửa phiếu trả, nộp phiếu, phiếu nháp, lưu nháp, chỉnh sửa yêu cầu trả hàng</p>
