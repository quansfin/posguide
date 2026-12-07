---
title: "Xem đối soát chi tiết hoá đơn với phiếu đặt hàng và phiếu nhập kho"
description: "Đối soát hóa đơn – Xem đối soát chi tiết hoá đơn với phiếu đặt hàng và phiếu nhập kho"
---

# Xem đối soát chi tiết hoá đơn với phiếu đặt hàng và phiếu nhập kho

<span class="doc-code">Hướng dẫn 27.4 · Đối soát hóa đơn</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi một hoá đơn hoặc phiếu đặt hàng báo **Lệch** và bạn cần biết lệch ở dòng nào, lệch số lượng hay tiền. |
| **Trước khi bắt đầu** | Hoá đơn đã được tải lên. Bạn có quyền đối soát hoá đơn, chứng từ. |
| **Ai thực hiện** | <span class="role-chip">Nhân viên mua hàng</span> <span class="role-chip">Kế toán</span> |

## Các bước thực hiện


1. Bấm **Đối soát** ở cột **Thao tác** của dòng hoá đơn (thẻ **Hoá đơn chưa gắn PO**), hoặc **Xem** trên dòng phiếu (thẻ **Theo phiếu PO**).

    ![Nút Đối soát ở cột Thao tác được khoanh](img/hd_30_nut_doi_soat.png){ loading=lazy }

2. Màn hình **Đối soát hoá đơn, chứng từ** mở ra ở thẻ **Thông tin đối soát**: bảng **Thông tin hoá đơn** liệt kê các hoá đơn của phiếu (gốc, điều chỉnh, thay thế) với ngày hoá đơn, tháng hoá đơn và phiếu nhập kho.

    ![Màn hình Đối soát hoá đơn, chứng từ](img/hd_31_man_chi_tiet.png){ loading=lazy }

3. Đọc bảng **Ma trận đối soát PO**: mỗi dòng hàng có hai hàng số **Hoá đơn XML** và **Phiếu nhập kho** cho số lượng, đơn giá trước VAT, thành tiền, VAT, cột **Ghép theo**, **Dữ liệu chênh lệch** và kết quả **Đối soát**.

    ![Bảng Ma trận đối soát PO được khoanh](img/hd_32_ket_qua_doi_soat_xml.png){ loading=lazy }

4. Ở phần chứng từ cuối trang, bấm **Tải về** để lấy tệp gốc, hoặc **Upload chứng từ** để đính kèm thêm.

    ![Nút Tải về ở phần chứng từ được khoanh](img/hd_35_tep_chung_tu.png){ loading=lazy }

5. Cần gỡ một hoá đơn tải nhầm khỏi phiếu thì bấm **Xoá XML** cạnh tên ma trận rồi xác nhận ở hộp **Xoá hoá đơn XML đối soát?**.

    ![Nút Xoá XML được khoanh](img/hd_36_nut_xoa_xml.png){ loading=lazy }

6. Bấm thẻ **Đối soát công nợ** để xem tổng hợp của cả phiếu: **Σ tiền hoá đơn**, **Σ tiền phiếu nhập**, giảm trừ và kết luận **Đủ điều kiện** / **Chưa khớp**.

    ![Thẻ Đối soát công nợ được khoanh](img/hd_37_the_doi_soat_cong_no.png){ loading=lazy }

7. Hoá đơn điều chỉnh chưa rõ làm tăng hay giảm thì chọn **▲ Tăng**, **▼ Giảm** hoặc **● Không đổi** ở cột **Tính chất / Dấu** của bảng **Hoá đơn thuộc PO**.

    ![Ô chọn dấu điều chỉnh được khoanh](img/hd_38_chon_dau_dieu_chinh.png){ loading=lazy }

8. Bấm thẻ **Lịch sử thao tác** để xem ai đã tải lên, duyệt, huỷ duyệt, gửi kế toán, vào lúc nào.

    ![Thẻ Lịch sử thao tác được khoanh](img/hd_39_lich_su_thao_tac.png){ loading=lazy }

## Kết quả

Bạn xác định được dòng nào lệch và lệch ở số lượng hay tiền, để sửa hoá đơn ([Sửa lại thông tin hoá đơn và cho đối chiếu lại](../27-doi-soat-hoa-don/chinh-sua-hoa-don.md)), bổ sung phiếu nhập, hoặc duyệt khi đã khớp ([Duyệt hoá đơn và gửi kế toán](../27-doi-soat-hoa-don/duyet-va-gui-ke-toan.md)).

!!! warning "Lưu ý"

    Hoá đơn và phiếu nhập được so theo **giá trước VAT**. Dòng hàng trên hoá đơn không ghép được với sản phẩm nào thì bấm **Gán SP (master data)** để chỉ rõ sản phẩm tương ứng.


!!! warning "Lưu ý"

    Hoá đơn đã **Duyệt** hoặc đã chuyển kế toán thì không xoá, không sửa được; phải **Huỷ duyệt** trước.



---

<p class="kw">Từ khóa tìm kiếm: đối soát chi tiết, ma trận đối soát, dòng lệch, đối soát công nợ, dấu điều chỉnh, lịch sử thao tác, xoá XML</p>
