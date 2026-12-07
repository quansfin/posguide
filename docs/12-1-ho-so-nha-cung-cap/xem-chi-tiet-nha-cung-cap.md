---
title: "Xem chi tiết nhà cung cấp và lịch sử giao dịch"
description: "Hồ sơ nhà cung cấp – Xem chi tiết nhà cung cấp và lịch sử giao dịch"
---

# Xem chi tiết nhà cung cấp và lịch sử giao dịch

<span class="doc-code">Hướng dẫn 12.1.2 · Hồ sơ nhà cung cấp</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bạn cần xem đầy đủ thông tin một nhà cung cấp — số tài khoản để chi trả, đầu mối liên hệ khi có khiếu nại — hoặc cần soát lại đã đặt hàng, nhập hàng và trả hàng cho nhà cung cấp đó những gì. |
| **Trước khi bắt đầu** | Bạn cần quyền xem nhà cung cấp và đã tìm được nhà cung cấp cần xem trong danh sách. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1m4BUAtNAPv31mFWNr2uPa0-V0UU1lFmL/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1m4BUAtNAPv31mFWNr2uPa0-V0UU1lFmL/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Trên màn hình danh sách, bấm biểu tượng **Xem chi tiết** ở cột **Hành động** của dòng nhà cung cấp cần xem.

    ![Biểu tượng Xem chi tiết ở cột Hành động được khoanh](img/hd_06_nut_xem_chi_tiet.png){ loading=lazy }

2. Đọc thẻ **Thông tin nhà cung cấp**. Thẻ này chia làm năm khối: **Thông tin cơ bản**, **Thông tin liên hệ**, **Thông tin ngân hàng**, **Thông tin khi đặt hàng** và **Thông tin xử lí khiếu nại**.

    ![Màn hình Thông tin nhà cung cấp với các khối thông tin cơ bản, liên hệ và ngân hàng](img/hd_07_chi_tiet_thong_tin.png){ loading=lazy }

3. Bấm thẻ **Hợp đồng** để xem các hợp đồng đã ký với nhà cung cấp này, kèm số hợp đồng, thời hạn hiệu lực, tổng giá trị và trạng thái.

    ![Thẻ Hợp đồng trên màn hình chi tiết nhà cung cấp được khoanh](img/hd_08_the_hop_dong.png){ loading=lazy }

4. Bấm thẻ **Đơn đặt hàng** để xem các đơn đã gửi cho nhà cung cấp. Lọc theo mã phiếu, điểm bán hoặc kho, trạng thái và khoảng ngày tạo.

    ![Thẻ Đơn đặt hàng với danh sách phiếu và các ô lọc](img/hd_09_the_don_dat_hang.png){ loading=lazy }

5. Bấm thẻ **Phiếu nhập kho** để xem hàng đã nhập từ nhà cung cấp này.

6. Bấm thẻ **Phiếu trả hàng** để xem hàng đã trả lại cho nhà cung cấp này.

7. Bấm **Sửa thông tin** ở cuối màn hình khi cần chỉnh sửa hồ sơ. Màn hình chi tiết đóng lại và màn hình chỉnh sửa mở ra.

!!! tip "Mẹo"

    Ngoài các thẻ trên, màn hình chi tiết còn thẻ **Phiếu trả hàng** (các lần trả hàng cho nhà cung cấp) và, tuỳ quyền của bạn, thẻ **Kỳ đối soát** (lịch chốt kỳ hoá đơn mua đứt, sửa được nếu có quyền) và thẻ **Kết nối API**. Thẻ **Kết nối API** dành cho bộ phận kỹ thuật: cấp hoặc thu hồi khoá Open API cho nhà cung cấp và khai **URL nhận webhook** để nhà cung cấp nhận đơn đặt hàng tự động.


## Kết quả

Bạn thấy đầy đủ hồ sơ nhà cung cấp và lịch sử giao dịch theo từng thẻ. Trạng thái hoạt động hiện thành nhãn màu ngay cạnh tiêu đề **Thông tin nhà cung cấp**.

!!! warning "Lưu ý"

    Hai thẻ **Phiếu nhập kho** và **Phiếu trả hàng** mặc định chỉ hiện chứng từ trong **30 ngày gần nhất**. Cần soát xa hơn thì phải nới khoảng ngày ở ô lọc, đừng kết luận là chưa từng nhập hàng.


!!! warning "Lưu ý"

    Thẻ **Phiếu trả hàng** không hiện phiếu còn ở dạng nháp. Phiếu bạn vừa lập mà chưa hoàn tất sẽ không xuất hiện ở đây.


!!! warning "Lưu ý"

    Nút **Sửa thông tin** không hiện với nhà cung cấp do **Tổng công ty** quản lý khi bạn đứng ở đơn vị cấp dưới. Hồ sơ đó chỉ Tổng công ty mới sửa được.


!!! tip "Mẹo"

    Ở thẻ **Đơn đặt hàng**, bấm vào một dòng để mở thẳng chi tiết đơn đặt hàng đó. Màn hình chi tiết nhà cung cấp sẽ đóng lại, nên hãy xem xong các thẻ khác trước khi bấm.


!!! tip "Mẹo"

    Người dùng ở điểm bán không thấy ô lọc **điểm bán / kho** — hệ thống tự lọc theo điểm bán của bạn nên không cần chọn.



---

<p class="kw">Từ khóa tìm kiếm: chi tiết nhà cung cấp, thông tin ncc, lịch sử nhập hàng ncc, đơn đặt hàng của ncc, hợp đồng của ncc</p>
