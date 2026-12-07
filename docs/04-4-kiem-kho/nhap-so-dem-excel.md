---
title: "Nhập số đếm hàng loạt từ tệp Excel"
description: "Kiểm kho – Nhập số đếm hàng loạt từ tệp Excel"
---

# Nhập số đếm hàng loạt từ tệp Excel

<span class="doc-code">Hướng dẫn 04.4.3 · Kiểm kho</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi kho có hàng trăm mặt hàng và bạn đã đếm ra giấy hoặc ra tệp Excel, nhập tay từng dòng trên màn hình sẽ quá lâu. |
| **Trước khi bắt đầu** | Bạn cần quyền cập nhật phiếu kiểm kho, phiếu kiểm đang ở bước đếm, và một máy tính mở được tệp Excel. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1lxLW_MFmF24ViSKNFxHlouiANTn0QGee/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1lxLW_MFmF24ViSKNFxHlouiANTn0QGee/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Ở màn hình **Kiểm kho** của phiếu, bấm **Tải mẫu** để lấy tệp Excel kèm sẵn tồn kho hiện tại.

    ![Nút Tải mẫu](img/hd_12_nut_tai_mau.png){ loading=lazy }

2. Điền số đếm vào tệp mẫu rồi lưu lại, giữ định dạng `.xlsx` hoặc `.xls`.

3. Bấm **Nhập từ Excel**.

    ![Nút Nhập từ Excel](img/hd_13_nut_nhap_excel.png){ loading=lazy }

4. Màn hình **Nhập số đếm từ Excel** mở ra. Kéo tệp vào vùng **Kéo thả file vào đây hoặc bấm để chọn file**, rồi chọn cách xử lý thời gian theo bảng dưới.

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| Tệp số đếm | Có | Chỉ nhận tệp Excel, mỗi lần một tệp. Chưa chọn thì hệ thống báo *Vui lòng chọn file Excel*. |
| **Thời gian kiểm đếm** | Có | Chọn **Giữ thời gian gốc** để không đổi thời điểm đã ghi, hoặc **Cập nhật lại theo tồn kho hiện tại**. Chỉ tác động tới dòng đã có trong phiếu; dòng mới luôn ghi thời điểm hiện tại. |

*Bảng: Các trường của màn hình Nhập số đếm từ Excel*{ .tbl-cap }

   ![Màn hình Nhập số đếm từ Excel](img/hd_14_man_hinh_nhap_excel.png){ loading=lazy }

5. Bấm **Nhập dữ liệu**.

    ![Nút Nhập dữ liệu](img/hd_15_nut_nhap_du_lieu.png){ loading=lazy }

6. Đọc kết quả: hệ thống hiện *Đã nhập x/y dòng* và bảng các dòng bị bỏ qua kèm **Dòng**, **SKU**, **Mã lô** và **Lý do bỏ qua**.

7. Sửa các dòng bị bỏ qua trong tệp rồi bấm **Chọn file khác** để nhập lại phần còn thiếu; hoặc bấm **Đóng** nếu đã xong.

## Kết quả

Số đếm trong tệp được ghi vào phiếu kiểm, các dòng hợp lệ hiện ngay trên bảng đếm với chênh lệch tương ứng. Bạn tiếp tục soát rồi bấm **Xác nhận đếm**.

!!! warning "Lưu ý"

    Hệ thống nhập **từng dòng độc lập**: dòng hợp lệ được ghi, dòng sai bị bỏ qua kèm lý do — thiếu mã lô, thiếu serial, mã lô không tồn tại, hoặc một mã sản phẩm trùng ở nhiều phân loại. Đừng cho rằng nhập được là cả tệp đã vào.


!!! warning "Lưu ý"

    Chỉ dùng tệp vừa **Tải mẫu** về, vì tệp đó mang sẵn danh sách hàng và tồn hiện tại của đúng kho đang kiểm. Tệp tự dựng dễ sai cột và bị bỏ qua hàng loạt.


!!! tip "Mẹo"

    Nhập tệp nhiều lần trong cùng một phiếu được: lần sau ghi lên số đếm của lần trước cho những dòng có trong tệp, các dòng khác giữ nguyên.



---

<p class="kw">Từ khóa tìm kiếm: nhập số đếm từ excel, import excel kiểm kho, tải mẫu kiểm kho</p>
