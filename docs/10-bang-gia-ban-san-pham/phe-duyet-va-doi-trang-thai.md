---
title: "Phê duyệt bảng giá, kích hoạt và ngừng kích hoạt"
description: "Bảng giá bán sản phẩm – Phê duyệt bảng giá, kích hoạt và ngừng kích hoạt"
---

# Phê duyệt bảng giá, kích hoạt và ngừng kích hoạt

<span class="doc-code">Hướng dẫn 10.5 · Bảng giá bán sản phẩm</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bạn là người có thẩm quyền và cần đưa một bảng giá vào áp dụng thật ở các điểm bán (phê duyệt), hoặc khi cần bật tắt nhanh hiệu lực của một bảng giá mà không muốn vào màn hình sửa. |
| **Trước khi bắt đầu** | Phê duyệt cần quyền phê duyệt bảng giá và bảng giá phải đang ở trạng thái **Chờ phê duyệt**. Kích hoạt hoặc ngừng kích hoạt cần quyền sửa bảng giá **và** bạn phải thuộc đơn vị đã lập bảng giá đó. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/16lWilMgmk7aBkDCfVVDL5nREC1YYzaCr/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/16lWilMgmk7aBkDCfVVDL5nREC1YYzaCr/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Trên màn hình **Quản lý bảng giá**, tìm bảng giá cần xử lý. Đặt ô lọc **Trạng thái phê duyệt** thành **Chờ phê duyệt** cho nhanh.

2. Bấm biểu tượng dấu tích ở cột **Thao tác** để phê duyệt.

    ![Biểu tượng phê duyệt ở cột Thao tác được khoanh](img/hd_22_nut_phe_duyet.png){ loading=lazy }

3. Bấm **Đồng ý** trên hộp xác nhận **Xác nhận phê duyệt bảng giá?**.

    ![Hộp xác nhận phê duyệt bảng giá](img/hd_23_xac_nhan_phe_duyet.png){ loading=lazy }

4. Cần bật hoặc tắt hiệu lực của bảng giá thì bấm biểu tượng đổi trạng thái ở cột **Thao tác**. Biểu tượng đổi theo trạng thái hiện tại: bảng giá đang **Kích hoạt** thì hiện biểu tượng tạm dừng màu cam, đang **Ngừng kích hoạt** thì hiện biểu tượng phát màu xanh.

    ![Biểu tượng ngừng kích hoạt ở cột Thao tác được khoanh](img/hd_24_nut_doi_trang_thai.png){ loading=lazy }

5. Bấm **Đồng ý** trên hộp xác nhận.

    ![Hộp xác nhận ngừng kích hoạt bảng giá](img/hd_25_xac_nhan_ngung_kich_hoat.png){ loading=lazy }

## Kết quả

Với phê duyệt, hệ thống báo *"Phê duyệt bảng giá thành công"*, cột **Trạng thái phê duyệt** chuyển thành **Đã phê duyệt** và giá được đưa xuống các điểm bán trong phạm vi áp dụng. Với đổi trạng thái, hệ thống báo *"Kích hoạt bảng giá thành công"* hoặc *"Ngừng kích hoạt bảng giá thành công"* và cột **Trạng thái** đổi theo.

!!! warning "Lưu ý"

    Phê duyệt là bước **duy nhất** đưa giá xuống điểm bán. Bảng giá **Chờ phê duyệt** dù đang **Kích hoạt** và đang trong khoảng ngày hiệu lực thì quầy vẫn bán theo giá cũ.


!!! warning "Lưu ý"

    Phê duyệt một bảng giá đang **Ngừng kích hoạt** thì hệ thống vẫn ghi nhận đã duyệt, nhưng bảng giá **chưa được dùng** cho tới khi bạn kích hoạt nó. Duyệt xong nhớ kiểm cột **Trạng thái**.


!!! warning "Lưu ý"

    Đổi trạng thái một bảng giá **đã phê duyệt** thì hệ thống cập nhật lại luôn dữ liệu giá ở các điểm bán trong phạm vi — tức là **giá ở quầy đổi ngay**. Với bảng giá chưa phê duyệt, thao tác này chỉ đổi nhãn trạng thái, không ảnh hưởng điểm bán nào.


!!! warning "Lưu ý"

    Chỉ đơn vị đã lập bảng giá mới đổi được trạng thái. Đơn vị khác bấm vào sẽ nhận thông báo *"Bạn chỉ được kích hoạt / ngừng kích hoạt bảng giá do đơn vị mình tạo"*.


!!! tip "Mẹo"

    Đang mở màn hình **Sửa bảng giá** của một bảng giá chờ duyệt thì có nút **Phê duyệt** ngay ở góc trên bên phải — duyệt luôn tại đó, không phải quay về danh sách.



---

<p class="kw">Từ khóa tìm kiếm: phê duyệt bảng giá, duyệt giá, kích hoạt bảng giá, ngừng kích hoạt bảng giá, tạm dừng bảng giá</p>
