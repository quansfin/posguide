---
title: "Nhập số đếm theo sản phẩm, lô và serial"
description: "Kiểm kho – Nhập số đếm theo sản phẩm, lô và serial"
---

# Nhập số đếm theo sản phẩm, lô và serial

<span class="doc-code">Hướng dẫn 04.4.2 · Kiểm kho</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bạn đang đứng tại kho, đếm hàng thực tế và cần ghi số đếm vào phiếu kiểm của mình. |
| **Trước khi bắt đầu** | Bạn cần quyền cập nhật phiếu kiểm kho và đã có phiếu kiểm trong phiên đang mở. Chuẩn bị sẵn cách đếm: theo sản phẩm, theo lô hay theo từng serial, tuỳ mặt hàng. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1IJroq8Poi_dRNtHyBcnzjX5ct7A5UTEg/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1IJroq8Poi_dRNtHyBcnzjX5ct7A5UTEg/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Ở màn hình **Kiểm kho** của phiếu, nhập **Mã hoá đơn / chứng từ** cho phiếu kiểm.

    ![Khối thông tin phiếu kiểm kho](img/hd_05_thong_tin_phieu_kiem.png){ loading=lazy }

2. Thêm sản phẩm cần kiểm: gõ tên hoặc mã vào ô tìm sản phẩm rồi chọn.

    ![Thêm sản phẩm vào phiếu kiểm](img/hd_06_them_san_pham_kiem.png){ loading=lazy }

3. Nhập số đếm vào cột **SL cập nhật** của từng dòng. Ý nghĩa các cột như sau.

| Cột | Ý nghĩa |
|---|---|
| **Sản phẩm** | Tên, phân loại và mã sản phẩm. |
| **PP tính giá vốn** | Phương pháp tính giá vốn của sản phẩm: bình quân, nhập trước xuất trước, thực tế đích danh hay giá tiêu chuẩn. |
| **Đơn vị** | Đơn vị tính của số đếm. |
| **SL trong kho** | Tồn hệ thống tại thời điểm đếm. |
| **SL cập nhật** | Số lượng bạn đếm được; bạn nhập vào đây. |
| **Serial / Lô** | Mở màn hình đếm theo lô hoặc theo serial của dòng. |
| **Chênh lệch** | Số thực đếm trừ tồn hệ thống; dương là thừa, âm là thiếu. |
| **Thời gian kiểm** | Thời điểm ghi số đếm của dòng. |
| **Lý do chênh lệch** | Chọn một lý do trong danh sách; bắt buộc với dòng có chênh lệch. Danh sách lấy từ **Cấu hình** › **Danh mục lý do** (nhóm lý do kiểm kho), gom theo nhóm. |

*Bảng: Các cột trên bảng đếm của phiếu kiểm kho*{ .tbl-cap }

   ![Nhập số lượng thực đếm](img/hd_07_nhap_so_dem.png){ loading=lazy }

4. Với hàng quản lý theo lô hoặc serial, bấm vào ô ở cột **Serial / Lô** để đếm theo từng lô, từng serial rồi lưu lại.

    ![Đếm theo lô và serial](img/hd_08_dem_theo_lo.png){ loading=lazy }

5. Chọn **Lý do chênh lệch** cho các dòng lệch.

    ![Chọn lý do chênh lệch](img/hd_09_ly_do_chenh_lech.png){ loading=lazy }

6. Bấm **Lưu thông tin** để lưu tạm phiếu nếu bạn còn đếm tiếp.

    ![Nút Lưu thông tin](img/hd_10_nut_luu_thong_tin.png){ loading=lazy }

7. Đếm xong toàn bộ, bấm **Xác nhận đếm** để chốt phiếu của mình.

    ![Nút Xác nhận đếm](img/hd_11_nut_xac_nhan_dem.png){ loading=lazy }

## Kết quả

Phiếu kiểm của bạn chuyển sang trạng thái **Đã chốt** và xuất hiện như vậy ở màn hình phiên. Tồn kho **chưa** thay đổi — số liệu chỉ được cập nhật khi người điều hành chốt cả phiên.

!!! warning "Lưu ý"

    Đếm ra **0 vẫn phải ghi nhận**. Bỏ trống dòng nghĩa là "chưa đếm", khác hẳn với "đếm được 0"; lô chưa ai đếm sẽ bị áp tồn về 0 nếu phiên vẫn được chốt.


!!! warning "Lưu ý"

    Hàng quản lý theo lô bắt buộc nhập mã lô, và mã lô phải thuộc đúng sản phẩm, còn tồn. Hàng quản lý serial phải nhập đủ danh sách serial bằng số lượng thực đếm.


!!! warning "Lưu ý"

    Ô **Lý do chênh lệch** không cho gõ lý do tự do. Danh sách trống, kèm dòng *Chưa khai báo lý do kiểm kho trong Danh mục lý do*, nghĩa là đơn vị chưa khai lý do kiểm kho — báo quản trị khai ở **Cấu hình** › **Danh mục lý do** trước khi kiểm.


!!! warning "Lưu ý"

    Dòng có chênh lệch mà thiếu **Lý do chênh lệch** sẽ chặn việc chốt phiên. Ghi lý do ngay lúc đếm đỡ phải quay lại tìm.


!!! warning "Lưu ý"

    Đã bấm **Xác nhận đếm** mà phát hiện đếm sai thì dùng nút **Sửa phiếu** để mở lại phiếu và đếm tiếp, miễn là phiên chưa chốt.


!!! tip "Mẹo"

    Hàng quản lý serial cho phép **nhiều nhân viên cùng kiểm một mã lô**, miễn là serial không trùng nhau. Hàng không quản lý serial thì mỗi lô chỉ một người đếm.



---

<p class="kw">Từ khóa tìm kiếm: nhập số đếm, kiểm kho theo lô, kiểm serial, xác nhận đếm, lý do chênh lệch</p>
