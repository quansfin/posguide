---
title: "Theo dõi cảnh báo tồn kho"
description: "Cảnh báo tồn kho – Theo dõi cảnh báo tồn kho"
---

# Theo dõi cảnh báo tồn kho

<span class="doc-code">Hướng dẫn 04.1.1 · Cảnh báo tồn kho</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Đầu ngày hoặc trước mỗi kỳ đặt hàng, khi bạn cần biết mặt hàng nào đã hết, mặt hàng nào sắp hết và mặt hàng nào tồn quá lâu tại kho của mình. |
| **Trước khi bắt đầu** | Bạn cần quyền xem cảnh báo tồn kho. Điểm bán nên được cài định mức tồn tối thiểu và tối đa trước, vì các nhóm **Dưới định mức Min** và **Vượt định mức Max** chỉ tính cho sản phẩm đã có định mức. Người dùng từ cấp Bưu điện xã trở lên cần biết mã hoặc tên điểm bán muốn xem. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1qK-sVOKv3Y2awL1lxkvNjGKgbApHkKd0/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1qK-sVOKv3Y2awL1lxkvNjGKgbApHkKd0/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Kho hàng** › **Cảnh báo tồn kho**.

    ![Màn hình Cảnh báo tồn kho khi mới mở](img/hd_01_man_hinh_canh_bao.png){ loading=lazy }

2. Nếu bạn ở cấp Bưu điện xã, tỉnh hoặc Tổng công ty: bấm ô **Chọn điểm bán / kho cần xem** rồi chọn điểm bán. Điểm bán có nhiều kho thì ô chọn kho hiện ra bên cạnh: không chọn kho thì số cảnh báo là **tổng của mọi kho**, chọn một kho để xem riêng kho đó. Điểm bán chỉ có một kho thì ô này tự ẩn.

    ![Chọn điểm bán hoặc kho cần xem](img/hd_02_chon_diem_ban.png){ loading=lazy }

3. Chọn nhóm cảnh báo cần theo dõi trên dải thẻ, ví dụ **Hết hàng**.

    ![Chọn nhóm cảnh báo Hết hàng](img/hd_03_nhom_canh_bao.png){ loading=lazy }

4. Đọc bảng kết quả. Ý nghĩa từng cột như sau.

| Cột | Ý nghĩa |
|---|---|
| **Sản phẩm** | Mã, tên sản phẩm và phân loại. |
| **Đơn vị** | Đơn vị tính dùng để so với định mức. |
| **Nguồn cấu hình** | Cấp đã cài định mức đang áp: tự cấu hình, Bưu điện tỉnh hay Tổng công ty. Không hiện ở nhóm **Tồn lâu ngày** và hai nhóm hạn sử dụng. |
| **Tồn hiện tại** | Số lượng đang có theo sổ sách. |
| **Tồn khả dụng** | Phần còn bán hoặc xuất được, đã trừ hàng giữ chỗ và hàng đang đi đường. |
| **Ngưỡng Min**, **Ngưỡng Max** | Định mức đang áp cho sản phẩm. |
| **SL đã đề xuất**, **SL đã đặt hàng** | Số lượng đang chờ về theo phiếu đề xuất và đơn đặt hàng. |
| **Xuất TB/Ngày** | Số lượng xuất bình quân mỗi ngày. |
| **Số ngày hết hàng** | Ước lượng số ngày còn bán được; nhỏ hơn 0 thì hiện thẻ **Đã hết hàng**. |
| **SL tồn lâu**, **Tuổi tồn cũ nhất**, **Tuổi tồn TB**, **Ngày nhập cũ nhất** | Chỉ có ở nhóm **Tồn lâu ngày**. |
| **Lô / Serial**, **SL sắp hết hạn** hoặc **SL đã hết hạn**, **Trạng thái** | Chỉ có ở hai nhóm **Sắp hết hạn** và **Đã hết hạn**. |

*Bảng: Các cột trên bảng cảnh báo tồn kho*{ .tbl-cap }

5. Tích chọn các sản phẩm cần nhập bổ sung, rồi bấm **Tạo yêu cầu nhập hàng** vừa xuất hiện ở phía trên bảng. Nhãn nút kèm số dòng đang chọn.

    ![Tạo yêu cầu nhập hàng từ các sản phẩm đã chọn](img/hd_05_tao_yeu_cau_nhap_hang.png){ loading=lazy }

## Kết quả

Bảng hiển thị đúng danh sách sản phẩm của nhóm cảnh báo và phạm vi bạn đã chọn. Khi bấm **Tạo yêu cầu nhập hàng**, hệ thống mở màn hình lập phiếu đề xuất với các sản phẩm đã chọn được điền sẵn.

!!! warning "Lưu ý"

    Người dùng từ cấp Bưu điện xã trở lên mà chưa chọn điểm bán thì bảng hiện **trống** chứ không báo lỗi — đừng hiểu là điểm bán không có cảnh báo nào.


!!! warning "Lưu ý"

    Ở hai nhóm **Sắp hết hạn** và **Đã hết hạn**, nút thao tác đổi thành **Chuyển sang Hàng xả kho** và **Xuất huỷ hàng hết hạn**; không có nút tạo yêu cầu nhập hàng, vì hàng sắp hết hạn cần đẩy đi chứ không nhập thêm.


!!! tip "Mẹo"

    Mở màn hình từ thông báo trong hệ thống thì nhóm cảnh báo, điểm bán và kho được chọn sẵn theo đúng nội dung thông báo — không phải chọn lại.



---

<p class="kw">Từ khóa tìm kiếm: cảnh báo tồn kho, hết hàng, dưới định mức, sắp hết hàng, tồn lâu ngày, sắp hết hạn</p>
