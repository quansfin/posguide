---
title: "Tra cứu phiếu và xem chi tiết"
description: "Lập và duyệt phiếu xuất trả – Tra cứu phiếu và xem chi tiết"
---

# Tra cứu phiếu và xem chi tiết

<span class="doc-code">Hướng dẫn 14.1.3 · Lập và duyệt phiếu xuất trả</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bạn cần biết một phiếu trả đang nằm ở đâu trong luồng xử lý, ai đã duyệt, đã trả được bao nhiêu cho nhà cung cấp và còn lại bao nhiêu. |
| **Trước khi bắt đầu** | Bạn chỉ thấy phiếu thuộc phạm vi đơn vị mình: điểm bán thấy phiếu của điểm bán mình, xã thấy phiếu trong xã, tỉnh thấy phiếu trong tỉnh, Tổng công ty thấy phiếu đã gửi lên. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1H-5xI9wJj3MLZrIA1fTlZ5N_exErg0Zy/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1H-5xI9wJj3MLZrIA1fTlZ5N_exErg0Zy/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Kho hàng** › **Xuất trả NCC**. Danh sách hiện sẵn toàn bộ phiếu trong phạm vi của bạn, sắp theo ngày tạo mới nhất trước.

2. Thu hẹp danh sách bằng vùng lọc ở đầu màn hình: chọn **Trạng thái**, gõ mã phiếu vào ô tìm kiếm, hoặc chọn khoảng **Từ ngày tạo** đến **Đến ngày tạo**, rồi bấm **Tìm kiếm**.

    ![Vùng lọc gồm Trạng thái, ô tìm mã phiếu và khoảng ngày tạo được khoanh](img/hd_12_loc_danh_sach.png){ loading=lazy }

3. Bấm **Chi tiết** ở cột **Hành động** của dòng phiếu muốn xem.

    ![Nút Chi tiết ở cột Hành động được khoanh](img/hd_13_nut_chi_tiet.png){ loading=lazy }

    Màn hình **Chi tiết phiếu xuất trả NCC** mở ra, gồm khối thông tin chung, dải vòng đời phiếu, bảng **Danh sách sản phẩm**, và khối **Các đợt trả nhà cung cấp** khi phiếu đã phát sinh đợt trả.

    ![Màn hình Chi tiết phiếu xuất trả NCC](img/hd_14_man_hinh_chi_tiet.png){ loading=lazy }

4. Đọc dải vòng đời phiếu ngay dưới khối thông tin chung để biết phiếu đang chờ ai làm gì. Mốc đã xong hiện dấu tích màu xanh, mốc chưa tới hiện số thứ tự màu xám.

    ![Dải vòng đời phiếu trên màn hình chi tiết được khoanh](img/hd_15_vong_doi_phieu.png){ loading=lazy }

5. Bấm **Xem lịch sử** ở cuối màn hình chi tiết để xem phiếu đã đi qua những cấp nào và mỗi cấp đã xử lý bao nhiêu.

    ![Nút Xem lịch sử ở cuối màn hình chi tiết được khoanh](img/hd_24_nut_xem_lich_su.png){ loading=lazy }

    ![Màn hình Lịch sử xử lý với các cấp phiếu đã đi qua](img/hd_16_lich_su_xu_ly.png){ loading=lazy }

## Kết quả

Bạn nắm được trạng thái hiện tại của phiếu, số lượng đã duyệt, đã trả nhà cung cấp, đã nhập lại kho, đã huỷ và số còn lại của từng dòng hàng.

Ý nghĩa các cột số lượng trong bảng **Danh sách sản phẩm**:

| Cột | Ý nghĩa |
|---|---|
| **SL trả** | Số lượng điểm bán đề nghị trả lúc lập phiếu |
| **SL duyệt** | Số lượng cấp trên đồng ý cho trả; để trống khi phiếu chưa được duyệt |
| **Đã trả** | Số lượng đã giao cho nhà cung cấp qua các đợt trả |
| **Đã nhập lại** | Số lượng đã nhập lại vào kho của cấp đang xử lý thay vì trả nhà cung cấp |
| **Đã huỷ** | Số lượng đã ghi nhận huỷ vì vỡ hỏng |
| **Còn lại** | Số lượng chưa xử lý, bằng **SL duyệt** trừ ba cột trên |
| **Giá gốc lô** | Giá của lô lúc nhập kho, giữ nguyên qua mọi cấp |

*Bảng: Ý nghĩa các cột số lượng trên màn hình chi tiết phiếu*{ .tbl-cap }

!!! warning "Lưu ý"

    Mốc **Chờ nhập kho về tỉnh** trên dải vòng đời không nằm trên trục thời gian như các mốc khác. Hàng có thể đã được trả cho nhà cung cấp hoặc đã huỷ trong khi mốc này vẫn xám — đó là trường hợp hàng rời kho điểm bán nhưng chưa nhập vào kho nào, không phải lỗi hiển thị.


!!! warning "Lưu ý"

    Phiếu mang nhãn **Đã xử lý xong** mà đợt trả vẫn còn **Chờ NCC xác nhận** thì dải vòng đời vẫn dừng ở mốc **Trả hàng / Xử lý**. Việc trả hàng chỉ khép lại khi nhà cung cấp đã xác nhận nhận hàng.


!!! tip "Mẹo"

    Từ màn hình chủ, bấm vào con số đếm phiếu cần xử lý sẽ mở thẳng danh sách đã lọc sẵn theo các trạng thái mà cấp của bạn cần làm — nhanh hơn tự chọn từng trạng thái.



---

<p class="kw">Từ khóa tìm kiếm: tra cứu phiếu trả, tìm phiếu xuất trả, chi tiết phiếu, lịch sử xử lý, vòng đời phiếu</p>
