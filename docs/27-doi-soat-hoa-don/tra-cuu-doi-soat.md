---
title: "Tra cứu tình trạng đối soát hoá đơn"
description: "Đối soát hóa đơn – Tra cứu tình trạng đối soát hoá đơn"
---

# Tra cứu tình trạng đối soát hoá đơn

<span class="doc-code">Hướng dẫn 27.2 · Đối soát hóa đơn</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần biết hoá đơn của một phiếu đặt hàng đã về chưa, đã khớp chưa và đang ở bước nào (chờ duyệt, đã duyệt, đã chuyển kế toán). |
| **Trước khi bắt đầu** | Bạn có quyền xem đối soát hoá đơn. |
| **Ai thực hiện** | <span class="role-chip">Nhân viên mua hàng</span> <span class="role-chip">Kế toán</span> |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1Yn_J6XQXMQp820MVGtH1vOFrDhpTjIDD/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1Yn_J6XQXMQp820MVGtH1vOFrDhpTjIDD/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Đối soát › Hàng mua bán › Đối soát hoá đơn**. Màn hình **Đối soát hoá đơn PO** mở ở thẻ **Theo phiếu PO**: mỗi dòng là một phiếu đặt hàng kèm các hoá đơn đã ghép, nhãn trạng thái xử lý và kỳ hoá đơn của từng hoá đơn, cùng **Tổng PO**, **Tổng phiếu nhập kho**, **Tổng hoá đơn**, **Đối soát** và **Hạch toán**.

    ![Màn hình Đối soát hoá đơn PO ở thẻ Theo phiếu PO](img/hd_01_man_hinh_chinh.png){ loading=lazy }

2. Gõ mã phiếu, số hoá đơn, mã số thuế hoặc tên nhà cung cấp vào ô **Mã PO, số HĐ, MST, NCC** để tìm nhanh.

    ![Ô tìm kiếm Mã PO, số HĐ, MST, NCC được khoanh](img/hd_10_o_tim_kiem.png){ loading=lazy }

3. Lọc theo **Trạng thái** (kết quả đối soát **Khớp**, **Lệch**, **Chưa đối soát**) và **Trạng thái xử lý** (đã duyệt, đã chuyển kế toán…), theo nhà cung cấp, hoặc theo khoảng ngày xuất hoá đơn, ngày thêm hoá đơn.

    ![Danh sách chọn Trạng thái xử lý được khoanh](img/hd_11_loc_trang_thai.png){ loading=lazy }

4. Bấm thẻ **Hoá đơn chưa gắn PO** để xem các hoá đơn hệ thống chưa tìm ra phiếu đặt hàng: mỗi dòng có **Mã PO trên XML**, **Hoá đơn**, **Nhà cung cấp**, **Mã số thuế**, **Nguồn**, **Tổng tiền**, **Đối soát** và **Trạng thái xử lý**.

    ![Thẻ Hoá đơn chưa gắn PO được khoanh](img/hd_12_the_chua_gan_po.png){ loading=lazy }

5. Bấm thẻ **Mail chưa lấy được XML** để xem các thư hoá đơn gửi tới hòm mail mà hệ thống chưa lấy được tệp XML, kèm lý do.

    ![Thẻ Mail chưa lấy được XML được khoanh](img/hd_13_the_mail.png){ loading=lazy }

## Kết quả

Bạn thấy từng phiếu đặt hàng đã có những hoá đơn nào, hoá đơn nào còn lệch, hoá đơn nào đã duyệt hoặc đã chuyển kế toán.

| Trạng thái xử lý | Nghĩa là |
|---|---|
| (trống) | Chưa xử lý |
| **Kiểm tra lại** | Bị huỷ duyệt hoặc kế toán trả lại, cần xem lại |
| **Duyệt** | Đã duyệt đối soát, chờ gửi kế toán |
| **Đã chuyển kế toán** | Nằm trong bảng kê chờ kế toán duyệt |
| **Chốt** | Kế toán đã duyệt, đã ghi nợ nhà cung cấp |
| **Đã thanh toán ngoài** | Hoá đơn đã được thanh toán ngoài bảng kê |

*Bảng: Trạng thái xử lý hoá đơn nhà cung cấp*{ .tbl-cap }

!!! warning "Lưu ý"

    Từ 26/10/2026 không còn thẻ **Theo hoá đơn**. Hoá đơn đã ghép phiếu xem ở thẻ **Theo phiếu PO**; hoá đơn chưa ghép xem ở thẻ **Hoá đơn chưa gắn PO**.


!!! tip "Mẹo"

    Phiếu do đơn vị khác nhận hàng chỉ hiện để theo dõi, ô chọn đầu dòng bị mờ — bạn không duyệt hay gửi kế toán thay đơn vị đó được.



---

<p class="kw">Từ khóa tìm kiếm: tra cứu đối soát, danh sách PO, hoá đơn chưa gắn PO, mail chưa lấy được XML, trạng thái xử lý</p>
