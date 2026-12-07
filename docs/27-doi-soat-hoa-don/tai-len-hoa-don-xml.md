---
title: "Tải hoá đơn điện tử của nhà cung cấp lên hệ thống"
description: "Đối soát hóa đơn – Tải hoá đơn điện tử của nhà cung cấp lên hệ thống"
---

# Tải hoá đơn điện tử của nhà cung cấp lên hệ thống

<span class="doc-code">Hướng dẫn 27.1 · Đối soát hóa đơn</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi nhà cung cấp gửi tệp hoá đơn điện tử qua đường khác (đưa tay, gửi Zalo, tải từ cổng hoá đơn của nhà cung cấp) chứ không gửi vào hòm mail đơn vị đã khai, nên hoá đơn chưa tự về hệ thống. |
| **Ai thực hiện** | <span class="role-chip">Nhân viên mua hàng</span> <span class="role-chip">Kế toán</span> |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1-eyC26poCWG_DdV8Xke2G83EKFfO3-iJ/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1-eyC26poCWG_DdV8Xke2G83EKFfO3-iJ/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Trước khi bắt đầu

- Bạn đã có tệp hoá đơn đuôi `.xml` trên máy. Tệp `.pdf` in ra từ hoá đơn **không dùng được** — hệ thống chỉ đọc được tệp `.xml`.
- Phiếu đặt hàng tương ứng đã có trên hệ thống. Nếu chưa có, hoá đơn vẫn tải lên được nhưng sẽ nằm ở trạng thái **Chưa đối soát**.
- Bạn có quyền đối soát hoá đơn, chứng từ.

## Các bước thực hiện


1. Vào **Đối soát › Hàng mua bán › Đối soát hoá đơn**, bấm **Upload XML** ở góc trên bên phải màn hình.

    ![Nút Upload XML ở góc trên bên phải màn hình danh sách](img/hd_02_nut_upload.png){ loading=lazy }

2. Màn hình **Upload hoá đơn XML** mở ra. Kéo thả tệp vào khung giữa màn hình, hoặc bấm vào khung để chọn tệp từ máy.

    ![Khung kéo thả tệp trên màn hình Upload hoá đơn XML](img/hd_03_man_hinh_upload.png){ loading=lazy }

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Tệp hoá đơn XML** | Có | Chọn hoặc kéo thả tệp đuôi `.xml`. Chọn được nhiều tệp một lần — tối đa 10 tệp, mỗi tệp không quá 10MB. Tệp đã chọn hiện thành danh sách ngay dưới khung, bấm dấu xoá ở cuối dòng để bỏ tệp chọn nhầm. |

    *Bảng: Trường của màn hình Upload hoá đơn XML*{ .tbl-cap }

3. Bấm **Upload** ở góc dưới bên phải màn hình để đưa tệp lên.

    ![Nút Upload trên màn hình Upload hoá đơn XML](img/hd_04_nut_upload_xac_nhan.png){ loading=lazy }

4. Đợi hệ thống đọc xong. Màn hình tự đóng và danh sách hiện thêm các hoá đơn vừa nạp.

    ![Danh sách sau khi tải lên, hoá đơn mới đã có trạng thái đối soát](img/hd_05_ket_qua_upload.png){ loading=lazy }

## Kết quả

Hệ thống báo *"Đã upload và đối soát XML"*. Mỗi hoá đơn vừa nạp thành một dòng trong thẻ **Theo phiếu PO** (hoá đơn đã ghép được phiếu) hoặc **Hoá đơn chưa gắn PO**, kèm mã phiếu đặt hàng hệ thống tự tìm được và trạng thái ở cột **Đối soát**: **Khớp**, **Lệch** hoặc **Chưa đối soát**.

!!! warning "Lưu ý"

    Một tệp đọc lỗi không làm hỏng cả lô. Hệ thống báo *"Đã upload, có N file lỗi parse"* — nghĩa là N tệp không đọc được, số tệp còn lại vẫn đã vào hệ thống bình thường. Xem lại N tệp đó xem có đúng là hoá đơn điện tử không, rồi tải lại riêng chúng.


!!! warning "Lưu ý"

    Mỗi phiếu đặt hàng chỉ được có **một** hoá đơn gốc. Tải lên hoá đơn gốc thứ hai mang số khác cho cùng một phiếu thì hệ thống dừng lại và hỏi *"Thay thế hoá đơn gốc đã có?"*. Bấm **Thay thế** thì hoá đơn cũ bị thay bằng hoá đơn mới; bấm **Huỷ** thì không có gì thay đổi. Đọc kỹ danh sách hoá đơn hệ thống liệt kê trong hộp thoại trước khi bấm — thay nhầm là mất kết quả đối soát của hoá đơn cũ.


!!! warning "Lưu ý"

    Hoá đơn không tìm được phiếu đặt hàng nào sẽ nằm ở trạng thái **Chưa đối soát**, cột **Mã PO** để trống. Đây thường là do mã phiếu ghi trên hoá đơn sai hoặc thiếu — mở hoá đơn ra sửa lại mã rồi cho đối chiếu lại, xem [Sửa lại thông tin hoá đơn và cho đối chiếu lại](../27-doi-soat-hoa-don/chinh-sua-hoa-don.md).


!!! tip "Mẹo"

    Không cần tải từng tệp một. Chọn cả lô hoá đơn của một nhà cung cấp trong một lần, hệ thống đọc từng tệp và tự ghép về đúng phiếu đặt hàng của nó.



---

<p class="kw">Từ khóa tìm kiếm: tải hoá đơn, upload XML, hoá đơn điện tử, nạp hoá đơn, đối soát hoá đơn</p>
