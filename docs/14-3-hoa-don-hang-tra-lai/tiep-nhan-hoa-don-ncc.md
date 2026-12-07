---
title: "Tiếp nhận hoá đơn điều chỉnh giảm của nhà cung cấp"
description: "Hóa đơn hàng trả lại – Tiếp nhận hoá đơn điều chỉnh giảm của nhà cung cấp"
---

# Tiếp nhận hoá đơn điều chỉnh giảm của nhà cung cấp

<span class="doc-code">Hướng dẫn 14.3.1 · Hóa đơn hàng trả lại</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi nhà cung cấp đã nhận hàng trả và gửi lại hoá đơn điều chỉnh giảm, bạn phải đưa hoá đơn đó vào hệ thống để đối soát và ghi giảm công nợ. |
| **Trước khi bắt đầu** | Đợt trả phải đã phát sinh và còn hiệu lực — mang nhãn **Chờ NCC xác nhận** hoặc **Chờ đối soát hoá đơn**. |
| **Ai thực hiện** | [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1uxLOKkZCIHrE7WVecXEqu-qc5IW9mJbR/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1uxLOKkZCIHrE7WVecXEqu-qc5IW9mJbR/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Kho hàng** › **Xuất trả NCC**, mở màn hình chi tiết của phiếu rồi cuộn xuống khối **Các đợt trả nhà cung cấp**. Tìm đợt mang thẻ **Chưa tiếp nhận**.

2. Bấm **Tiếp nhận hoá đơn NCC** trên đợt đó.

    ![Nút Tiếp nhận hoá đơn NCC trong khối Hoá đơn điều chỉnh giảm được khoanh](img/hd_02_khoi_hoa_don.png){ loading=lazy }

    Màn hình **Đối soát hoá đơn điều chỉnh giảm với phiếu xuất kho trả NCC** mở ra ở chế độ tiếp nhận, gồm các trường sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | Dải nhắc căn cứ pháp lý | — | Chỉ hiển thị: nêu Nghị định 70/2025/NĐ-CP và mục đích tiếp nhận |
    | **Tệp hoá đơn điện tử** | Có | Kéo thả tệp vào vùng nét đứt, hoặc bấm vào vùng đó để chọn tệp. Chỉ nhận tệp XML hoá đơn điện tử, tối đa 10MB, mỗi lần một tệp |

    *Bảng: Các trường của màn hình tiếp nhận hoá đơn điều chỉnh giảm*{ .tbl-cap }

    ![Màn hình tiếp nhận hoá đơn điều chỉnh giảm của nhà cung cấp](img/hd_03_man_hinh_tiep_nhan.png){ loading=lazy }

3. Kéo thả tệp hoá đơn vào vùng nét đứt, hoặc bấm vào vùng đó rồi chọn tệp trên máy.

    ![Vùng kéo thả tệp XML hoá đơn điều chỉnh được khoanh](img/hd_04_vung_keo_tha.png){ loading=lazy }

!!! tip "Mẹo"

    Cũng có thể tải hoá đơn hàng loạt ở **Đối soát** › **Đối soát HĐ trả hàng NCC**, bấm **Upload XML** trên đúng dòng đợt trả — xem [Đối soát hoá đơn trả hàng, duyệt và gửi kế toán](../14-3-hoa-don-hang-tra-lai/doi-soat-va-chot-chung-tu.md).


## Kết quả

Hệ thống tự đọc số hoá đơn, ngày, người bán, người mua, tiền hàng, tiền thuế, lý do và hoá đơn gốc được điều chỉnh, rồi đối soát chéo ngay với phiếu xuất kho trả nhà cung cấp. Màn hình chuyển sang hiển thị kết quả đối soát kèm một trong ba thông báo: **Đã đọc XML — đối soát KHỚP với phiếu xuất trả**, **Đã đọc XML — đối soát LỆCH, xem chi tiết bên dưới**, hoặc **Đã đọc XML, chưa đối soát được — bấm Đối soát lại để xem lý do**.

![Màn hình đối soát hoá đơn với kết quả khớp](img/hd_06_doi_soat_khop.png){ loading=lazy }

!!! warning "Lưu ý"

    Hệ thống **chỉ nhận hoá đơn điều chỉnh giảm** cho hàng trả lại. Tải lên hoá đơn loại khác sẽ bị chặn với thông báo "Chỉ tiếp nhận hoá đơn điều chỉnh giảm cho hàng trả lại".


!!! warning "Lưu ý"

    Một hoá đơn chỉ ghi nhận được **một lần**. Tải lại đúng hoá đơn đã tiếp nhận cho đợt khác sẽ bị chặn với thông báo "Hoá đơn này đã được tiếp nhận cho một đợt trả khác". Mỗi đợt trả gắn với đúng một hoá đơn, không gán một hoá đơn cho hai đợt.


!!! warning "Lưu ý"

    Tệp vượt 10MB bị từ chối ngay tại giao diện với thông báo nêu tên tệp, chưa gửi lên hệ thống. Tệp không đọc được thì báo "Đọc XML thất bại" — hãy hỏi lại nhà cung cấp tệp hoá đơn điện tử gốc thay vì bản chụp hay bản in ra PDF.


!!! warning "Lưu ý"

    Nhà cung cấp thuộc diện **phải có hoá đơn** thì đợt trả không xác nhận được cho tới khi có hoá đơn đã chốt chứng từ. Gặp thông báo "Đợt trả này chưa có hoá đơn cho hàng trả lại đã chốt chứng từ" thì làm xong việc tiếp nhận và chốt trước, rồi mới xác nhận đợt trả.


!!! tip "Mẹo"

    Hoá đơn cũng có thể về hệ thống qua hộp thư điện tử của đơn vị và được tự phân loại về đúng đợt trả. Trước khi đi xin lại tệp, hãy mở khối hoá đơn của đợt xem đã có sẵn chưa — cột **Nguồn tiếp nhận** trên màn hình đối soát cho biết hoá đơn đến bằng đường nào.



---

<p class="kw">Từ khóa tìm kiếm: tiếp nhận hoá đơn, hoá đơn điều chỉnh giảm, tải xml, hoá đơn ncc, hàng trả lại</p>
