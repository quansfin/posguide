---
title: "Tính và tạo đề xuất nhập hàng theo tốc độ bán"
description: "Cảnh báo tồn kho – Tính và tạo đề xuất nhập hàng theo tốc độ bán"
---

# Tính và tạo đề xuất nhập hàng theo tốc độ bán

<span class="doc-code">Hướng dẫn 04.1.5 · Cảnh báo tồn kho</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Đến kỳ đặt hàng, khi bạn muốn hệ thống tự tính xem mặt hàng nào cần nhập bổ sung và cần nhập bao nhiêu, thay vì tự nhìn tồn rồi đoán. |
| **Trước khi bắt đầu** | Bạn cần quyền tạo phiếu đề xuất nhập hàng. Điểm bán phải có dữ liệu tồn kho và nên đã được cài định mức tồn tối thiểu, tối đa. Người dùng từ cấp Bưu điện xã trở lên cần biết điểm bán muốn tính đề xuất. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1v-tO9EzvoS1sWvcU1omiOAhrK2q11w8I/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1v-tO9EzvoS1sWvcU1omiOAhrK2q11w8I/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Ở màn hình **Cảnh báo tồn kho**, bấm **Đề xuất nhập hàng** ở góc trên bên phải.

    ![Nút Đề xuất nhập hàng](img/hd_21_nut_de_xuat_nhap_hang.png){ loading=lazy }

2. Nếu bạn không ở cấp điểm bán: bấm ô **Điểm bán / Kho** rồi chọn điểm bán hoặc kho cần đề xuất.

    ![Chọn điểm bán cần tính đề xuất](img/hd_22_chon_diem_ban_de_xuat.png){ loading=lazy }

3. Nhập **Số ngày dự phòng** — số ngày muốn có hàng dự trữ thêm. Mặc định là 7, nhận giá trị từ 0 đến 365.

    ![Nhập số ngày dự phòng](img/hd_23_so_ngay_du_phong.png){ loading=lazy }

4. Bấm **Tính gợi ý**.

    ![Kết quả tính gợi ý nhập hàng](img/hd_24_ket_qua_tinh_goi_y.png){ loading=lazy }

5. Đọc bảng **Mặt hàng cần nhập bổ sung**. Ý nghĩa từng cột như sau.

| Cột | Ý nghĩa |
|---|---|
| **Sản phẩm** | Mã, tên và phân loại mặt hàng. |
| **Đơn vị** | Đơn vị tính của số lượng đề xuất. |
| **Lý do** | Vì sao mặt hàng được gợi ý: **Hết hàng**, **Dưới định mức**, **Hết trong 7 ngày**, **Hết trong 30 ngày**, **Chưa đủ lịch sử**. Một mặt hàng có thể có nhiều lý do. |
| **Tồn hiện tại** | Số lượng đang có trong kho. |
| **Đang về** | Số đã nằm trên phiếu đề xuất chưa xong và đơn đặt hàng chưa nhập; phần này **đã được trừ** khỏi số lượng đề xuất. |
| **Bán/ngày** | Số lượng bán bình quân một ngày. Hiện dấu gạch khi mặt hàng chưa đủ 30 ngày lịch sử bán. |
| **Còn bán được** | Số ngày còn bán được với tồn hiện tại. |
| **Định mức cần đạt** | Mức tồn đích, lấy giá trị lớn hơn giữa định mức tối thiểu và nhu cầu dự báo. Đưa con trỏ vào ô để xem chi tiết thời gian chờ nhà cung cấp, chu kỳ đặt và số ngày tồn an toàn. |
| **NCC gợi ý** | Nhà cung cấp hệ thống gợi ý, nếu có. |
| **Số lượng đề xuất** | Số lượng hệ thống tính ra; bạn sửa được trực tiếp trong ô. |

*Bảng: Các cột trên bảng Mặt hàng cần nhập bổ sung*{ .tbl-cap }

6. Bỏ tích các dòng không cần nhập, và sửa lại **Số lượng đề xuất** ở những dòng cần điều chỉnh.

7. Bấm **Tạo phiếu đề xuất** ở phía trên bảng, rồi chọn **Tạo phiếu** ở màn hình xác nhận.

## Kết quả

Hệ thống hiện thông báo *Đã tạo phiếu đề xuất gồm N mặt hàng* và chuyển sang danh sách **Phiếu đề xuất đặt hàng**. Phiếu mới ở trạng thái nháp, bạn tiếp tục xử lý theo tài liệu *Đặt hàng nhà cung cấp*.

!!! warning "Lưu ý"

    Đổi điểm bán sau khi đã tính gợi ý thì hệ thống **xoá kết quả cũ** và bạn phải bấm **Tính gợi ý** lại. Đây là cách phòng việc tạo phiếu đề xuất cho sai điểm bán.


!!! warning "Lưu ý"

    Mặt hàng chưa đủ 30 ngày lịch sử bán được gắn lý do **Chưa đủ lịch sử**: hệ thống không dự báo theo tốc độ bán mà chỉ áp định mức tồn. Với hàng mới về, bạn nên tự kiểm lại số lượng đề xuất.


!!! warning "Lưu ý"

    Mặt hàng có số lượng cần nhập bằng hoặc nhỏ hơn 0 sau khi trừ phần **Đang về** sẽ **không xuất hiện** trong danh sách. Không thấy một mặt hàng đang thiếu, hãy kiểm tra xem nó đã nằm trên phiếu đề xuất hoặc đơn đặt hàng nào chưa.


!!! tip "Mẹo"

    Số lượng đề xuất được làm tròn lên theo đơn vị đặt hàng của nhà cung cấp, nên con số hiện ra có thể lớn hơn phần thiếu thực tế — đó là cách để đặt đủ thùng, đủ kiện.



---

<p class="kw">Từ khóa tìm kiếm: đề xuất nhập hàng, tính gợi ý, nhập bổ sung, tốc độ bán, số ngày dự phòng</p>
