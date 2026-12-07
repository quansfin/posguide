---
title: "Khai báo hạn mức duyệt phiếu đề xuất"
description: "Phiếu đề xuất và phê duyệt – Khai báo hạn mức duyệt phiếu đề xuất"
---

# Khai báo hạn mức duyệt phiếu đề xuất

<span class="doc-code">Hướng dẫn 13.1.1 · Phiếu đề xuất và phê duyệt</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi đưa hệ thống vào vận hành lần đầu, hoặc khi đơn vị đổi chính sách kiểm soát chi — ví dụ muốn phiếu trên 50 triệu phải qua thêm một cấp duyệt. |
| **Trước khi bắt đầu** | Bạn cần quyền vào màn hình **Cấu hình**. Danh mục vai trò của từng cấp tổ chức phải khai báo xong, vì mỗi bước duyệt phải gắn với một vai trò cụ thể. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1Qx-YeoBbkBtt7CuRX_DjsvporiFU7zAE/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1Qx-YeoBbkBtt7CuRX_DjsvporiFU7zAE/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Cấu hình** › **Hạn mức duyệt**.

    ![Màn hình Cấu hình hạn mức duyệt với danh sách cấu hình](img/hd_02_man_hinh_han_muc.png){ loading=lazy }

2. Bấm vào một cấu hình trong danh sách để sửa, hoặc bấm nút thêm mới để khai cấu hình mới. Điền các trường theo bảng dưới đây.

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Mã cấu hình** | Có | Gõ mã nghiệp vụ được duyệt, ví dụ *STOCK_REQUESTS_APPROVE*. Chỉ nhập được khi tạo mới; mở lại cấu hình cũ thì ô này bị khoá. |
    | **Tên action** | Không | Gõ tên hiển thị cho người dùng, ví dụ *Duyệt phiếu đề xuất đặt hàng*. |
    | **Hiệu lực** | Không | Tích để cấu hình có tác dụng. Bỏ tích thì cấu hình không được áp dụng khi duyệt phiếu. |
    | **Min (>=)** | Có | Gõ giá trị đầu của khoảng tiền. Giá trị bằng đúng số này **được tính vào** khoảng. |
    | **Max (&lt;)** | Có | Gõ giá trị cuối của khoảng tiền. Giá trị bằng đúng số này **không tính vào** khoảng, nó thuộc khoảng kế tiếp. |
    | **Ưu tiên** | Có | Gõ thứ tự thực hiện bước duyệt trong khoảng tiền. Hệ thống tự gán số kế tiếp khi bạn thêm bước mới. |
    | **Tên bước** | Không | Gõ diễn giải bước duyệt, ví dụ *Kế toán cấp tỉnh duyệt lần 1*. |
    | **Cấp tổ chức** | Có | Chọn **Điểm bán**, **Bưu điện xã**, **Bưu điện tỉnh** hoặc **Tổng công ty**. |
    | **Vai trò** | Có | Chọn vai trò được duyệt bước này. Ô chỉ mở sau khi đã chọn cấp tổ chức, và danh sách chỉ hiện vai trò thuộc đúng cấp đó. |

    *Bảng: Các trường của màn hình Cấu hình hạn mức duyệt*{ .tbl-cap }

3. Bấm **Thêm khoảng tiền** để khai một mức giá trị mới. Mỗi khoảng mới được tạo kèm sẵn một bước duyệt.

    ![Nút Thêm khoảng tiền trên màn hình cấu hình được khoanh](img/hd_03_them_khoang_tien.png){ loading=lazy }

4. Nhập **Min (>=)** và **Max (&lt;)** cho khoảng tiền vừa thêm.

    ![Hai ô Min và Max của khoảng tiền được khoanh](img/hd_04_min_max.png){ loading=lazy }

5. Bấm **Thêm bước duyệt** trong khoảng tiền đó, rồi chọn **Cấp tổ chức** và **Vai trò** cho từng bước.

    ![Nút Thêm bước duyệt và bảng Các bước duyệt được khoanh](img/hd_05_them_buoc_duyet.png){ loading=lazy }

6. Bấm **Cập nhật** ở cuối màn hình để lưu. Với cấu hình mới, nút này hiện là **Tạo mới**.

    ![Nút Cập nhật ở cuối màn hình cấu hình được khoanh](img/hd_06_luu_cau_hinh.png){ loading=lazy }

## Kết quả

Hệ thống báo cập nhật thành công (hoặc tạo thành công) và cấu hình xuất hiện trong danh sách kèm số khoảng tiền, tổng số bước duyệt và trạng thái hiệu lực.

!!! warning "Lưu ý"

    Khoảng tiền theo quy ước **lấy đầu, hở cuối**: khoảng 0 đến 50.000.000 nhận phiếu đúng 0 đồng nhưng **không** nhận phiếu đúng 50.000.000 — phiếu đó thuộc khoảng sau. Khai hai khoảng liền nhau thì cho **Max** của khoảng trước bằng đúng **Min** của khoảng sau, không cộng trừ một đồng.


!!! warning "Lưu ý"

    Đổi cấu hình **không ảnh hưởng phiếu đang chờ duyệt**. Phiếu đã gửi duyệt vẫn đi theo tuyến đã dựng lúc gửi; chỉ phiếu gửi sau thời điểm lưu mới theo cấu hình mới. Đừng chờ phiếu cũ tự đổi tuyến.


!!! warning "Lưu ý"

    Đổi **Cấp tổ chức** của một bước sẽ **xoá vai trò đã chọn** của bước đó, vì danh sách vai trò lọc theo cấp. Sau khi đổi cấp, luôn chọn lại vai trò.


!!! warning "Lưu ý"

    Ngừng hiệu lực hoặc xoá một cấu hình đang có phiếu sử dụng thì hệ thống chỉ cảnh báo chứ **không chặn**. Hãy soát các phiếu đang chờ duyệt trước khi tắt hiệu lực.


!!! tip "Mẹo"

    Đặt **Tên bước** rõ ràng như *Kế toán cấp tỉnh duyệt lần 1* thì người duyệt nhìn tiến trình là hiểu ngay mình đang ở bước nào, không phải đoán theo số thứ tự.


!!! tip "Mẹo"

    Bật tắt hiệu lực nhanh ngay trên cột **Trạng thái** của danh sách cấu hình, không cần mở màn hình cập nhật.



---

<p class="kw">Từ khóa tìm kiếm: hạn mức duyệt, tuyến duyệt, khoảng tiền, bước duyệt, cấu hình phê duyệt phiếu đề xuất</p>
