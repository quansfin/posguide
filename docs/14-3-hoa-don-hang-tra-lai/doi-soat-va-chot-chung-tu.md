---
title: "Đối soát hoá đơn trả hàng, duyệt và gửi kế toán"
description: "Hóa đơn hàng trả lại – Đối soát hoá đơn trả hàng, duyệt và gửi kế toán"
---

# Đối soát hoá đơn trả hàng, duyệt và gửi kế toán

<span class="doc-code">Hướng dẫn 14.3.2 · Hóa đơn hàng trả lại</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi đợt trả đã có hoá đơn điều chỉnh giảm (nhà cung cấp gửi hoặc VNPost phát hành) và cần kiểm hoá đơn khớp phiếu xuất trả rồi chuyển sang kế toán. |
| **Trước khi bắt đầu** | Bạn có quyền đối soát hoá đơn trả hàng nhà cung cấp. |
| **Ai thực hiện** | [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1T5NprXKG7i-dTlZwFOVR7DhWkt3CMGy0/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1T5NprXKG7i-dTlZwFOVR7DhWkt3CMGy0/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Đối soát** › **Đối soát HĐ trả hàng NCC**. Bảng **Danh sách đợt trả NCC** liệt kê từng đợt với **Phiếu trả hàng NCC**, **Phiếu xuất trả**, **Nhà cung cấp**, **Đơn vị trả**, **Hoá đơn**, **Bên phát hành**, số lượng và tiền của phiếu so với hoá đơn, **Trạng thái đối soát**, **Trạng thái xử lý**.

    ![Màn hình Đối soát hoá đơn trả hàng NCC](img/hd_30_doi_soat_tra_hang.png){ loading=lazy }

2. Đợt chưa có hoá đơn (**Thiếu hoá đơn**) thì bấm **Upload XML** ở cột **Thao tác** và chọn tệp hoá đơn XML của nhà cung cấp (tối đa 10 MB). Hệ thống đọc tệp và đối soát ngay, báo **KHỚP** hoặc **CHÊNH LỆCH**.

3. Lọc theo nhà cung cấp, **Trạng thái đối soát**, **Trạng thái xử lý** hoặc **Bên phát hành** nếu cần. Bấm vào dòng để mở chi tiết khi muốn xem đối chiếu từng dòng hàng.

4. Tích chọn các dòng đã **Khớp** rồi bấm **Duyệt**, xác nhận ở hộp **Duyệt N hoá đơn trả hàng?**.

    ![Chọn dòng khớp và nút Duyệt](img/hd_31_duyet_hoa_don_tra.png){ loading=lazy }

5. Tích chọn các dòng **Đã duyệt** rồi bấm **Gửi kế toán**. Màn hình **Gửi hoá đơn trả hàng sang kế toán** liệt kê các hoá đơn sẽ gửi kèm **Giảm nợ khi kế toán duyệt**; ghi chú nếu cần rồi bấm **Gửi kế toán**.

    ![Nút Gửi kế toán](img/hd_32_gui_ke_toan.png){ loading=lazy }

## Kết quả

Các hoá đơn chuyển sang **Đã gửi kế toán** và được gom thành một **bảng kê** chờ kế toán duyệt — xem [Kế toán duyệt bảng kê hoá đơn trả hàng](../14-3-hoa-don-hang-tra-lai/ke-toan-duyet.md).

| Trạng thái xử lý | Nghĩa là |
|---|---|
| **Chưa xử lý** | Mới có hoá đơn, chưa duyệt |
| **Đã duyệt** | Đã duyệt, chưa gửi kế toán |
| **Đã gửi kế toán** | Nằm trong bảng kê chờ kế toán |
| **Kiểm tra lại** | Kế toán trả lại, cần xem lại rồi duyệt lại |
| **Kế toán đã duyệt** | Đã hạch toán xong |

*Bảng: Trạng thái xử lý hoá đơn trả hàng*{ .tbl-cap }

!!! warning "Lưu ý"

    Chỉ duyệt được hoá đơn **Khớp** và đang **Chưa xử lý** hoặc **Kiểm tra lại**. Hoá đơn đã duyệt không đối soát lại, đổi dấu, nhập VAT hay xoá được cho tới khi **Huỷ duyệt** hoặc kế toán trả lại.


!!! warning "Lưu ý"

    Chọn hoá đơn của nhiều đơn vị lưu trữ cùng lúc thì không gửi được; hệ thống báo gửi kế toán từng nhóm đơn vị.


!!! tip "Mẹo"

    Hoá đơn và phiếu xuất trả được so theo **giá trước VAT** và **SL NCC chấp nhận** của đợt; chi tiết hiện hai dòng hoá đơn / phiếu trả cho từng sản phẩm để dễ nhìn chỗ lệch.



---

<p class="kw">Từ khóa tìm kiếm: đối soát hoá đơn trả hàng, upload XML, duyệt hoá đơn, gửi kế toán, bảng kê, chốt chứng từ</p>
