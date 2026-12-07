---
title: "Tra cứu và lọc danh sách đơn hàng"
description: "Quản lý đơn hàng – Tra cứu và lọc danh sách đơn hàng"
---

# Tra cứu và lọc danh sách đơn hàng

<span class="doc-code">Hướng dẫn 18.4.1 · Quản lý đơn hàng</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khách quay lại hỏi về một đơn đã mua, bạn cần đối chiếu doanh thu trong ngày, hoặc tìm những đơn khách còn nợ để đi thu. |
| **Trước khi bắt đầu** | Bạn cần quyền xem đơn hàng. Nếu ở cấp trên điểm bán, hãy chọn điểm bán cần xem trước. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1zp9QFA07mDvRtf2FrImpurooBzDA4w97/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1zp9QFA07mDvRtf2FrImpurooBzDA4w97/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Đơn hàng** › **Đơn hàng đã tạo**. Danh sách tải sẵn theo bộ lọc mặc định: đơn trong ngày, tất cả trạng thái.

    ![Màn hình Quản lý đơn hàng với danh sách đơn trong ngày](img/hd_02_danh_sach_mac_dinh.png){ loading=lazy }

    Các trường của vùng bộ lọc như sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | Ô tìm kiếm | Không | Gõ mã đơn hoặc số điện thoại khách. Ô nhập gợi ý **Tìm kiếm mã đơn hàng, số điện thoại khách hàng**. Quét mã đơn rồi bấm Enter thì hệ thống mở thẳng chi tiết nếu chỉ có một kết quả |
    | Trạng thái đơn | Có | Chọn **Tất cả**, **Đơn đã hoàn thành**, **Đơn đã thanh toán**, **Đã trả hết**, **Đã trả một phần**, **Đơn còn nợ**, **Tạm nộp** hoặc **Đặt hàng trước**. Mặc định **Tất cả** |
    | **Trạng thái hoá đơn** | Không | Chọn **Chưa tạo hoá đơn**, **Đã tạo hoá đơn**, **Đã phát hành** hoặc **Bị từ chối**. Chỉ hiện khi điểm bán bật hoá đơn |
    | **Trạng thái tạm nộp** | Không | Chọn **Tạm nộp** hoặc **Không tạm nộp** |
    | Khoảng thời gian | Không | Chọn khoảng ngày, hoặc dùng các mốc nhanh có sẵn. Mặc định là ngày hôm nay |

    *Bảng: Các trường của vùng bộ lọc danh sách đơn hàng*{ .tbl-cap }

2. Chọn khoảng thời gian ở ô cuối hàng bộ lọc.

    ![Ô chọn khoảng thời gian trên hàng bộ lọc được khoanh](img/hd_03_o_khoang_thoi_gian.png){ loading=lazy }

3. Chọn trạng thái đơn cần xem ở ô thứ hai của hàng bộ lọc.

    ![Ô chọn trạng thái đơn trên hàng bộ lọc được khoanh](img/hd_04_o_trang_thai_don.png){ loading=lazy }

4. Gõ mã đơn hoặc số điện thoại khách vào ô tìm kiếm để thu hẹp danh sách.

    ![Ô tìm kiếm mã đơn hàng, số điện thoại khách hàng được khoanh](img/hd_05_o_tim_kiem_don.png){ loading=lazy }

5. Có máy quét thì quét mã đơn trên biên lai của khách rồi bấm Enter. Chỉ có đúng một đơn khớp thì hệ thống mở thẳng chi tiết đơn đó.

## Kết quả

Bảng **Danh sách đơn hàng** hiển thị đúng những đơn khớp bộ lọc, kèm tổng số đơn ở tiêu đề bảng. Các thẻ thống kê phía trên cũng tính lại theo cùng bộ lọc.

!!! warning "Lưu ý"

    Bộ lọc mặc định chỉ lấy **đơn trong ngày**. Không thấy đơn của hôm qua không có nghĩa là đơn bị mất — hãy mở rộng khoảng thời gian trước khi báo sự cố.


!!! warning "Lưu ý"

    Quét mã đơn mà không có kết quả thì hệ thống báo **Không tìm thấy hoá đơn**. Thường là do quét biên lai của điểm bán khác, hoặc mã đã bị mờ. Hãy gõ tay mã đơn để kiểm lại.


!!! warning "Lưu ý"

    Trạng thái **Đơn còn nợ** lọc theo đơn **đã hoàn thành mà còn công nợ**, không phải đơn đặt hàng trước. Đơn đặt hàng trước chưa thu tiền nằm ở trạng thái **Đặt hàng trước** riêng.


!!! tip "Mẹo"

    Bấm trực tiếp vào thẻ thống kê **Đặt hàng trước** hoặc **Còn nợ** là lọc luôn nhóm đó, nhanh hơn mở ô chọn trạng thái.



---

<p class="kw">Từ khóa tìm kiếm: tra cứu đơn, tìm đơn hàng, lọc đơn, quét mã đơn, đơn còn nợ, đơn đặt hàng trước</p>
