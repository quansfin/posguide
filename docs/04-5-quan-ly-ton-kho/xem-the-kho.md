---
title: "Xem thẻ kho của một sản phẩm"
description: "Quản lý tồn kho – Xem thẻ kho của một sản phẩm"
---

# Xem thẻ kho của một sản phẩm

<span class="doc-code">Hướng dẫn 04.5.3 · Quản lý tồn kho</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi số tồn của một sản phẩm không như bạn nghĩ và cần truy lại từng lần nhập, xuất trong kỳ để tìm chỗ lệch. |
| **Trước khi bắt đầu** | Bạn cần quyền xem thông tin nhập kho. Biết trước sản phẩm và kho cần xem; khoảng thời gian muốn xem không vượt 186 ngày. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/13BDQTd_0_efBcRZLEzzOXzjjFhl7DE6u/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/13BDQTd_0_efBcRZLEzzOXzjjFhl7DE6u/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Kho hàng** › **Xuất nhập kho**, chọn thẻ **Thẻ kho**.

    ![Thẻ Thẻ kho trên màn hình Xuất nhập kho](img/hd_09_the_the_kho.png){ loading=lazy }

2. Chọn kho ở ô **Chọn kho**. Hệ thống tự nhận kho bạn đang chọn; người ở cấp trên điểm bán chọn kho cần xem.

    ![Chọn kho cần xem thẻ kho](img/hd_10_chon_kho_the_kho.png){ loading=lazy }

3. Chọn sản phẩm ở ô **Tìm sản phẩm**.

    ![Chọn sản phẩm cần xem thẻ kho](img/hd_11_chon_san_pham.png){ loading=lazy }

4. Chọn khoảng thời gian; mặc định là 30 ngày gần nhất.

5. Đọc bốn chỉ tiêu tổng: **Tồn đầu kỳ**, **Tổng nhập**, **Tổng xuất**, **Tồn cuối kỳ**.

    ![Bốn chỉ tiêu tổng của thẻ kho](img/hd_12_chi_tieu_the_kho.png){ loading=lazy }

6. Đọc bảng phát sinh theo thời gian. Ý nghĩa từng cột như sau.

| Cột | Ý nghĩa |
|---|---|
| **Sản phẩm** | Sản phẩm và phân loại. |
| **Loại** | Loại phát sinh: nhập kho, xuất kho, kiểm kho, chuyển kho, xuất huỷ. |
| **Mã phiếu** | Mã phiếu làm phát sinh. |
| **Thời gian** | Thời điểm phát sinh. |
| **Nhập** | Số lượng nhập của phát sinh, chỉ hiện với phát sinh nhập. |
| **Xuất** | Số lượng xuất của phát sinh, chỉ hiện với phát sinh xuất. |
| **Tồn sau** | Tồn ngay sau phát sinh đó. |
| **Ghi chú** | Ghi chú của phát sinh. |

*Bảng: Các cột trên bảng thẻ kho*{ .tbl-cap }

## Kết quả

Bạn thấy đủ diễn biến tồn của sản phẩm tại kho trong kỳ: bắt đầu từ tồn đầu kỳ, từng lần nhập xuất và tồn còn lại sau mỗi lần, khớp với tồn cuối kỳ.

!!! warning "Lưu ý"

    Thẻ kho bắt buộc chọn **cả kho và sản phẩm**. Thiếu một trong hai thì hệ thống chưa truy vấn, bảng vẫn trống chứ không báo lỗi.


!!! warning "Lưu ý"

    Khoảng thời gian tối đa là **186 ngày**. Chọn dài hơn, hệ thống thông báo và không truy vấn. Cần xem cả năm thì chia thành nhiều lần xem.


!!! warning "Lưu ý"

    Sản phẩm có đơn vị quy đổi được hiển thị theo **đơn vị chính** kèm số quy đổi tương đương. Đối chiếu với phiếu gốc nhớ để ý đơn vị, tránh kết luận sai lệch số lượng.


!!! tip "Mẹo"

    Cột **Tồn sau** là chỗ nhanh nhất để tìm phát sinh gây lệch: dò từ trên xuống tới dòng đầu tiên mà tồn sau khác kỳ vọng của bạn.



---

<p class="kw">Từ khóa tìm kiếm: thẻ kho, phát sinh nhập xuất, tồn đầu kỳ, tồn cuối kỳ, tồn sau</p>
