---
title: "Điều hành phiên và chốt phiên kiểm kho"
description: "Kiểm kho – Điều hành phiên và chốt phiên kiểm kho"
---

# Điều hành phiên và chốt phiên kiểm kho

<span class="doc-code">Hướng dẫn 04.4.4 · Kiểm kho</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi mọi người trong đợt kiểm đã đếm xong và bạn cần chốt kết quả để tồn kho khớp với thực tế. |
| **Trước khi bắt đầu** | Bạn cần quyền cập nhật phiếu kiểm kho. Mọi phiếu kiểm trong phiên đã bấm **Xác nhận đếm**, không còn lô hay serial bị hai phiếu kiểm trùng, và các dòng chênh lệch đã có lý do. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1pVJvZD-6jdvhWRhEe-m-VFTff7jlxcYy/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1pVJvZD-6jdvhWRhEe-m-VFTff7jlxcYy/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Mở phiên: ở màn hình **Kiểm kho**, bấm **Xem** ở cột **Hành động** của phiên cần chốt.

    ![Mở chi tiết phiên kiểm kho](img/hd_16_mo_chi_tiet_phien.png){ loading=lazy }

2. Đọc bảng **Phiếu kiểm kho** của phiên: mã phiếu, nhân viên kiểm, số dòng và trạng thái từng phiếu.

    ![Màn hình phiên kiểm kho](img/hd_04_man_hinh_phien.png){ loading=lazy }

3. Điều hành phiên bằng các nút ở thanh dưới cùng và trong cột hành động của từng phiếu:

    - **Thêm phiếu kiểm của tôi** — tạo phiếu kiểm riêng cho bạn trong phiên.
    - **Tiếp tục đếm** — mở lại phiếu đang đếm.
    - **Sửa** — mở lại một phiếu đã chốt để đếm tiếp, khi phiên còn mở.
    - **Hủy phiếu** — bỏ một phiếu kiểm khỏi phiên.
    - **Hủy phiên** — bỏ cả phiên cùng các phiếu bên trong.

    ![Các nút điều hành phiên](img/hd_17_nut_dieu_hanh.png){ loading=lazy }

4. Bấm **Chốt phiên**.

    ![Nút Chốt phiên](img/hd_18_nut_chot_phien.png){ loading=lazy }

5. Màn hình **Xem lại bảng tổng hợp trước khi chốt phiên** mở ra. Soát từng dòng theo bảng dưới và bổ sung ghi chú còn thiếu.

| Cột | Ý nghĩa |
|---|---|
| **Sản phẩm** | Tên, phân loại và mã sản phẩm. |
| **Đơn vị** | Đơn vị tính. |
| **PP tính giá vốn** | Phương pháp tính giá vốn của sản phẩm. |
| **Serial / Lô** | Lô và serial được kiểm. |
| **Tồn kho hệ thống** | Tồn của đúng lô được kiểm. |
| **Tồn kho thực tế** | Tổng số đếm của các phiếu trong phiên. |
| **SL chênh lệch** | Tồn thực tế trừ tồn hệ thống. |
| **Giá trị chênh lệch** | Chênh lệch tính ra tiền theo giá vốn của lô. |
| **Cảnh báo** | Lô chưa kiểm, kiểm trùng hoặc lệch lớn. |
| **Ghi chú** | Lý do chênh lệch; bắt buộc với dòng có chênh lệch. |

*Bảng: Các cột trên bảng tổng hợp trước khi chốt phiên*{ .tbl-cap }

   ![Bảng tổng hợp chênh lệch trước khi chốt](img/hd_19_bang_tong_hop.png){ loading=lazy }

6. Bấm **Xác nhận chốt phiên**.

    ![Nút Xác nhận chốt phiên](img/hd_20_nut_xac_nhan_chot.png){ loading=lazy }

7. Nếu hệ thống cảnh báo **Còn lô/serial chưa được kiểm**, chọn **Quay lại kiểm tiếp** để đếm bổ sung, hoặc **Vẫn chốt (áp tồn về 0)** nếu chấp nhận đưa tồn các lô đó về 0.

8. Phiên có hao hụt thì bấm **Ghi nhận công nợ** ở thanh dưới để bóc tách phần thiếu theo nhân viên: chọn nhân viên chịu trách nhiệm, sửa **Số tiền ghi nợ**, ghi chú rồi bấm **Ghi nhận công nợ**. Không ghi nợ ai thì bấm **Bỏ qua**.

    ![Màn hình ghi nợ nhân viên](img/hd_21_ghi_no_nhan_vien.png){ loading=lazy }

## Kết quả

Hệ thống hiện thông báo *Đã chốt phiên và gộp phiếu kiểm kho*. Phiên chuyển sang **Đã chốt** cùng thời gian chốt; hệ thống tạo **Phiếu kiểm kho gộp** và cập nhật tồn kho, giá trị tồn theo chênh lệch của đúng các lô được kiểm, có lưu vết người thực hiện và thời điểm.

!!! warning "Lưu ý"

    Chốt phiên là bước **làm thay đổi tồn kho thật**. Trước đó mọi số đếm chỉ nằm trên phiếu.


!!! warning "Lưu ý"

    Hệ thống **chặn chốt** khi: phiên chưa có phiếu kiểm nào, còn phiếu chưa chốt, có lô hoặc serial bị kiểm trùng giữa hai phiếu, hoặc còn dòng chênh lệch chưa có ghi chú. Màn hình **Chưa thể chốt phiên** liệt kê rõ phiếu và nhân viên tương ứng — giữ một phiếu, huỷ hoặc sửa phiếu còn lại.


!!! warning "Lưu ý"

    Chọn **Vẫn chốt (áp tồn về 0)** sẽ đưa tồn của mọi lô cả phiên không ai đếm về 0. Với kho lớn mà mới đếm một phần, đây là thao tác **xoá sạch tồn** của phần chưa đếm — cân nhắc kỹ.


!!! warning "Lưu ý"

    Chỉ điều chỉnh tồn khi có chênh lệch. Không chênh lệch thì hệ thống không sinh điều chỉnh nào, đó là kết quả đúng chứ không phải chốt thất bại.


!!! tip "Mẹo"

    Bỏ qua bước ghi nợ nhân viên không ảnh hưởng gì đến tồn kho: phiên vẫn ở trạng thái **Đã chốt**, chỉ là không phát sinh công nợ.



---

<p class="kw">Từ khóa tìm kiếm: chốt phiên kiểm kho, gộp phiếu kiểm, cập nhật tồn theo kiểm kê, ghi nợ nhân viên, huỷ phiên</p>
