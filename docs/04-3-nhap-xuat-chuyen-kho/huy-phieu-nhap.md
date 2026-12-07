---
title: "Huỷ phiếu nhập kho đã ghi sổ"
description: "Nhập, xuất và chuyển kho – Huỷ phiếu nhập kho đã ghi sổ"
---

# Huỷ phiếu nhập kho đã ghi sổ

<span class="doc-code">Hướng dẫn 04.3.5 · Nhập, xuất và chuyển kho</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi một phiếu nhập kho đã ghi sổ là sai hoàn toàn — nhập trùng, nhập sai nhà cung cấp, hàng thực tế không về — và cần xoá ảnh hưởng của nó khỏi tồn kho. |
| **Trước khi bắt đầu** | Bạn cần quyền sửa phiếu nhập kho. Phiếu phải là **phiếu nhập từ nhà cung cấp đã ghi sổ**, hàng còn nguyên trong kho (chưa bán, chưa xuất bớt), kỳ kho hiện tại đang mở, phiếu đặt hàng liên quan chưa chốt hạch toán công nợ và chưa có hoá đơn nhà cung cấp. Phiếu từng thêm sản phẩm hoặc sửa giá qua chứng từ điều chỉnh cũng không huỷ được. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1RUaUeB5Ab7Zr6gYtAX8PhkSmSYzPB0w0/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1RUaUeB5Ab7Zr6gYtAX8PhkSmSYzPB0w0/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Mở chi tiết phiếu nhập kho cần huỷ từ danh sách.

    ![Chi tiết phiếu nhập kho đã ghi sổ](img/hd_26_chi_tiet_phieu_nhap.png){ loading=lazy }

2. Bấm **Huỷ phiếu** ở thanh tiêu đề của chi tiết phiếu.

    ![Nút Huỷ phiếu](img/hd_27_nut_huy_phieu.png){ loading=lazy }

3. Màn hình **Huỷ phiếu nhập kho** mở ra. Đọc nội dung xác nhận và các cảnh báo màu vàng nếu có, rồi nhập các trường sau.

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| Nội dung xác nhận | — | Chỉ đọc; nêu rõ hệ thống sẽ lập chứng từ đảo trừ ngược toàn bộ số lượng đã nhập, gồm cả hàng khuyến mãi, và thao tác không thể hoàn tác. |
| Cảnh báo | — | Chỉ đọc; chỉ hiện khi có điều kiện cần lưu ý, ví dụ phiếu đặt hàng đã tạo đơn giao sau cho phần thiếu. |
| **Lý do điều chỉnh** | Có | Gõ lý do huỷ, tối đa 500 ký tự. Không nhập thì hệ thống chặn. |

*Bảng: Các trường của màn hình Huỷ phiếu nhập kho*{ .tbl-cap }

4. Bấm **Lập chứng từ** để hoàn tất, hoặc **Đóng** để thoát mà không huỷ phiếu.

## Kết quả

Hệ thống lập một chứng từ đảo trừ ngược toàn bộ phiếu gốc theo đúng giá nhập gốc và đúng các lô do phiếu gốc tạo, đồng thời hoàn tác số lượng đã nhận của phiếu đặt hàng và ghi bù công nợ nhà cung cấp. Phiếu gốc **giữ nguyên** trên sổ với nhãn **Đã huỷ (chứng từ đảo)**, kèm lý do, người thực hiện và thời điểm. Tồn kho trở về trạng thái trước khi nhập.

!!! warning "Lưu ý"

    Huỷ ở đây **không phải xoá**. Cả phiếu gốc và chứng từ đảo đều nằm trên sổ, và đều xuất hiện trong báo cáo. Phiếu đã huỷ thì không sửa và không huỷ lại được.


!!! warning "Lưu ý"

    Phiếu **chưa ghi sổ** (trạng thái **Nháp**) thì không dùng chức năng này — dùng thao tác xoá phiếu nháp ở chi tiết phiếu.


!!! warning "Lưu ý"

    Hàng đã bán hoặc xuất bớt là hệ thống **chặn huỷ**, kèm số tồn còn và số cần đảo. Lúc đó phải xử lý bằng nghiệp vụ khác, ví dụ điều chỉnh số lượng hoặc kiểm kho.


!!! warning "Lưu ý"

    Nút **Huỷ phiếu** bị khoá khi có điều kiện chặn. Đưa con trỏ vào nút để xem hệ thống nêu lý do chặn là gì, thường là kỳ kho đã chốt, phiếu đặt hàng đã có hoá đơn nhà cung cấp, hoặc phiếu đã thêm sản phẩm hay sửa giá qua chứng từ điều chỉnh. Ba trường hợp sau vẫn **điều chỉnh** được phiếu — muốn bỏ hàng thì đưa số lượng về 0, xem [Sửa phiếu nhập kho đã ghi sổ](../04-3-nhap-xuat-chuyen-kho/sua-phieu-da-ghi-so.md).


!!! tip "Mẹo"

    Chỉ sai một phần số lượng thì đừng huỷ cả phiếu — dùng công việc *Sửa phiếu nhập kho đã ghi sổ* để chỉnh đúng phần chênh lệch, sổ sách sẽ gọn hơn nhiều.



---

<p class="kw">Từ khóa tìm kiếm: huỷ phiếu nhập kho, chứng từ đảo, bút toán đảo, xoá phiếu nhập đã ghi sổ</p>
