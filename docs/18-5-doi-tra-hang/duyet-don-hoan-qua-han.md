---
title: "Duyệt hoặc từ chối đơn hoàn trả quá hạn"
description: "Đổi trả hàng – Duyệt hoặc từ chối đơn hoàn trả quá hạn"
---

# Duyệt hoặc từ chối đơn hoàn trả quá hạn

<span class="doc-code">Hướng dẫn 18.5.7 · Đổi trả hàng</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bạn là người có thẩm quyền duyệt của điểm bán và cần xử lý các đơn hoàn trả lập sau thời hạn cho phép trả, đang nằm chờ ở trạng thái **Chờ duyệt**. |
| **Trước khi bắt đầu** | Bạn cần quyền duyệt đơn hoàn trả. Nên hỏi nhân viên lập đơn lý do khách trả muộn, và kiểm tình trạng hàng khách mang lại trước khi quyết định. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1u-xHhJE9afCOuZVaW2A3UxVmCrsn0o3y/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1u-xHhJE9afCOuZVaW2A3UxVmCrsn0o3y/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Đơn hàng** › **Đơn hàng đổi trả**.

    ![Đường vào chức năng: menu Đơn hàng rồi mục Đơn hàng đổi trả](img/hd_00_menu.png){ loading=lazy }

2. Chọn **Chờ duyệt** ở ô **Chọn trạng thái** để lọc ra những đơn cần bạn xử lý.

    ![Ô Chọn trạng thái trên hàng bộ lọc được khoanh](img/hd_20_loc_trang_thai.png){ loading=lazy }

3. Đọc cột **Trạng thái** của từng dòng. Ba giá trị như sau:

    | Trạng thái | Ý nghĩa |
    |---|---|
    | **Chờ duyệt** | Đơn lập sau thời hạn cho phép trả. Hàng **chưa** nhập lại kho, tiền **chưa** hoàn |
    | **Hoàn thành** | Đơn đã có hiệu lực: hàng đã nhập lại kho, tiền đã hoàn, đơn gốc đã cập nhật |
    | **Từ chối** | Đơn quá hạn đã bị người duyệt từ chối. Không tác động gì tới kho và đơn gốc |

    *Bảng: Ba trạng thái của đơn hoàn trả*{ .tbl-cap }

    ![Cột Trạng thái trên dòng đơn Chờ duyệt được khoanh](img/hd_21_cot_trang_thai.png){ loading=lazy }

4. Trên dòng đơn **Chờ duyệt**, cột **Hành động** có ba biểu tượng: dấu tích màu xanh để phê duyệt, chữ **i** trong vòng tròn để xem chi tiết, dấu nhân màu đỏ để từ chối.

    ![Ba biểu tượng ở cột Hành động của dòng đơn Chờ duyệt được khoanh](img/hd_22_nut_duyet_tu_choi.png){ loading=lazy }

5. Bấm dấu tích màu xanh để phê duyệt. Hệ thống hỏi lại **Xác nhận phê duyệt đơn hoàn trả hàng quá hạn?** — bấm **Đồng ý**.

    ![Hộp xác nhận phê duyệt đơn hoàn trả hàng quá hạn](img/hd_23_xac_nhan_duyet.png){ loading=lazy }

6. Với đơn không đồng ý cho trả, bấm dấu nhân màu đỏ. Hệ thống hỏi **Xác nhận không phê duyệt đơn hoàn trả hàng quá hạn?** — bấm **Đồng ý**.

    ![Hộp xác nhận không phê duyệt đơn hoàn trả hàng quá hạn](img/hd_24_xac_nhan_tu_choi.png){ loading=lazy }

## Kết quả

Đơn được duyệt thì hệ thống báo **Phê duyệt đơn hoàn trả thành công**, trạng thái đổi sang **Hoàn thành**, hàng khách trả được nhập lại kho, điểm tích luỹ của khách được hoàn lại và đơn gốc cập nhật số lượng cùng tổng tiền. Đơn bị từ chối thì báo **Từ chối đơn hoàn trả thành công** và trạng thái đổi sang **Từ chối**.

!!! warning "Lưu ý"

    Đơn ở trạng thái **Chờ duyệt** nghĩa là **chưa có gì xảy ra**: hàng chưa vào kho, tiền chưa hoàn, đơn gốc chưa đổi. Nếu nhân viên đã trả tiền cho khách trước khi đơn được duyệt thì quỹ thực tế lệch với sổ. Hãy duyệt hoặc từ chối sớm, đừng để đơn treo qua ngày.


!!! warning "Lưu ý"

    Duyệt xong thì hệ thống **tự lập phiếu nhập kho hàng trả**, không ai phải nhập tay. Bạn tra lại phiếu này ở lịch sử xuất nhập kho, thẻ phiếu nhập kho. Ba dấu hiệu nhận biết đó là phiếu sinh từ đổi trả: **mã hoá đơn chứng từ trùng đúng mã đơn trả**, **nguồn nhập là khách hàng**, và **ghi chú tự sinh** nêu rõ nhập kho hàng hoàn từ đơn gốc nào.


!!! warning "Lưu ý"

    **Đừng huỷ phiếu nhập kho hàng trả đó.** Huỷ phiếu là tồn kho lệch với đơn hoàn trả đã duyệt, mà đơn hoàn trả thì không sửa lại được. Cần điều chỉnh thì làm việc với kế toán kho trước.


!!! warning "Lưu ý"

    Duyệt lại một đơn đã duyệt thì hệ thống **không cộng trùng tồn kho** — nó nhận ra phiếu nhập kho đã lập rồi và bỏ qua. Ngược lại, đơn không còn ở trạng thái **Chờ duyệt** thì hệ thống báo **Đơn hoàn không ở trạng thái chờ duyệt** và dừng. Gặp báo này thì tải lại danh sách, thường là người khác đã xử lý trước bạn.


!!! warning "Lưu ý"

    Đơn hoàn trả **chỉ gồm quà tặng** mà nhân viên chọn khấu trừ tiền thay vì thu lại quà thì hệ thống **không đưa quà vào phiếu nhập kho** — đúng, vì thực tế không có hàng nào về kho.


!!! tip "Mẹo"

    Hai nút phê duyệt và từ chối **chỉ hiện trên dòng Chờ duyệt** và chỉ hiện với người có quyền duyệt. Dòng nào chỉ có một biểu tượng **i** thì hoặc đơn đã xử lý xong, hoặc bạn không có quyền duyệt — kiểm cột **Trạng thái** trước khi nghĩ tới lỗi phân quyền.


!!! tip "Mẹo"

    Bấm biểu tượng **i** để mở chi tiết đơn trước khi quyết định — xem công việc [Xem chi tiết một đơn hoàn trả](../18-5-doi-tra-hang/xem-chi-tiet-don-hoan-tra.md). Đọc danh sách hàng và lý do trả rồi hãy duyệt.



---

<p class="kw">Từ khóa tìm kiếm: duyệt đơn hoàn trả, từ chối đơn hoàn, hoàn quá hạn, chờ duyệt, phê duyệt trả hàng</p>
