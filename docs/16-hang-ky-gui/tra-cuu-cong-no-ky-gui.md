---
title: "Tra cứu công nợ hàng ký gửi"
description: "Hàng ký gửi – Tra cứu công nợ hàng ký gửi"
---

# Tra cứu công nợ hàng ký gửi

<span class="doc-code">Hướng dẫn 16.1 · Hàng ký gửi</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bạn cần biết đơn vị đang treo những khoản phải trả nào cho nhà cung cấp hàng ký gửi, khoản nào đã qua đối soát và khoản nào còn tạm tính. |
| **Trước khi bắt đầu** | Bạn cần quyền xem báo cáo kho. Các khoản trên màn hình này do hệ thống tự treo khi bán được hàng ký gửi, bạn không lập bằng tay. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/11DtS3tdzgg1gDrsjbRvA4AKdVYCB_xmo/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/11DtS3tdzgg1gDrsjbRvA4AKdVYCB_xmo/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Đối soát, công nợ** › **Công nợ hàng ký gửi**.

    ![Đường vào chức năng: menu Đối soát, công nợ rồi mục Công nợ hàng ký gửi](img/hd_02_menu_cong_no.png){ loading=lazy }

2. Đọc ô thông báo màu xanh ở đầu màn hình: đây là số **tạm tính**, chỉ để tra cứu, không lập lệnh chi từ màn hình này.

3. Chọn phạm vi ở ô **Lọc theo tỉnh / xã / điểm bán** nếu bạn muốn thu hẹp về một đơn vị.

    ![Ô lọc theo tỉnh, xã hoặc điểm bán được khoanh](img/hd_03_loc_don_vi.png){ loading=lazy }

4. Gõ mã đơn bán vào ô **Mã đơn bán** rồi nhấn Enter để tìm các khoản phát sinh từ một đơn cụ thể.

    ![Ô tìm kiếm theo mã đơn bán được khoanh](img/hd_04_o_ma_don_ban.png){ loading=lazy }

5. Chọn ô **Trạng thái** để lọc riêng nhóm **Tạm tính**, **Đã đối soát** hoặc **Đã đảo**.

    ![Ô chọn trạng thái được khoanh](img/hd_05_loc_trang_thai.png){ loading=lazy }

6. Chọn khoảng ngày ở ô **Từ ngày** — **Đến ngày** để giới hạn theo ngày giao dịch.

    ![Ô chọn khoảng ngày giao dịch được khoanh](img/hd_06_khoang_ngay.png){ loading=lazy }

7. Đọc bảng kết quả: mỗi dòng là một khoản nghĩa vụ, kèm ngày giao dịch, đơn bán, mã hàng, nhà cung cấp, số lượng, đơn giá ký gửi và thành tiền.

    ![Bảng danh sách các khoản nghĩa vụ với cột Nguồn giá và Trạng thái](img/hd_07_bang_cong_no.png){ loading=lazy }

## Kết quả

Bạn nắm được các khoản phải trả từng nhà cung cấp hàng ký gửi và biết khoản nào đã qua đối soát, khoản nào còn tạm tính.

!!! warning "Lưu ý"

    Cột **Đơn bán** là mã đơn bán tại quầy, **không** phải số hoá đơn tài chính. Hoá đơn của nhà cung cấp nằm ở thẻ **Hoá đơn NCC** trong màn hình chi tiết kỳ — xem công việc [Ghi nhận hoá đơn nhà cung cấp cho kỳ](../16-hang-ky-gui/ghi-nhan-hoa-don-ncc.md).


!!! warning "Lưu ý"

    Dòng có cột **Nguồn giá** ghi **Danh mục sản phẩm** nghĩa là hệ thống không tìm được giá trong bảng giá nhà cung cấp nên phải lấy tạm giá vốn ở danh mục. Nên khai bổ sung bảng giá cho mặt hàng đó, nếu không số đưa nhà cung cấp ký sẽ khác giá hợp đồng.


!!! warning "Lưu ý"

    Ngày ở cột **Ngày giao dịch** quyết định khoản đó rơi vào kỳ đối soát nào. Sau khi kỳ đã chốt, phiếu thuộc kỳ đó **không sửa được ngày chứng từ** nữa; muốn điều chỉnh thì lập chứng từ điều chỉnh ở kỳ hiện tại.


!!! tip "Mẹo"

    Màn hình này cố ý không có nút chi tiền. Việc chi cho nhà cung cấp làm ở màn hình **Công nợ NCC**, và bị chặn khi nhà cung cấp còn bất kỳ khoản nào ở trạng thái **Tạm tính** — kể cả khoản thuộc kỳ khác. Muốn mở khoá thì chốt kỳ rồi ghi nợ chính thức.



---

<p class="kw">Từ khóa tìm kiếm: công nợ ký gửi, nghĩa vụ tạm tính, phải trả ncc ký gửi, tra cứu công nợ hàng ký gửi</p>
