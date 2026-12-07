---
title: "Theo dõi đơn và ghi nhận số lượng nhà cung cấp xác nhận"
description: "Đặt hàng và nhập hàng – Theo dõi đơn và ghi nhận số lượng nhà cung cấp xác nhận"
---

# Theo dõi đơn và ghi nhận số lượng nhà cung cấp xác nhận

<span class="doc-code">Hướng dẫn 13.3.3 · Đặt hàng và nhập hàng</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Sau khi đã gửi đơn cho nhà cung cấp, khi bạn cần biết đơn đang ở bước nào, và khi nhà cung cấp trả lời số lượng họ cam kết giao. |
| **Trước khi bắt đầu** | Đơn phải đang ở trạng thái **Đã gửi NCC** thì mới ghi nhận được số lượng xác nhận. Bạn cần quyền cập nhật trạng thái NCC xác nhận đơn. |
| **Ai thực hiện** | [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1G0bxCH3UFoNCor-aH7brComh08rPS-Yz/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1G0bxCH3UFoNCor-aH7brComh08rPS-Yz/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Kho hàng** › **Đặt hàng NCC**, dùng vùng lọc để thu hẹp danh sách rồi bấm **Tìm kiếm**.

    ![Vùng lọc và nút Tìm kiếm trên màn hình danh sách được khoanh](img/hd_22_loc_danh_sach.png){ loading=lazy }

2. Bấm vào một dòng phiếu để mở màn hình chi tiết.

    ![Một dòng phiếu trên bảng Phiếu đặt hàng được khoanh](img/hd_23_chon_dong_phieu.png){ loading=lazy }

3. Đọc nhãn trạng thái bên cạnh **Mã phiếu** để biết đơn đang ở bước nào, và đối chiếu ba cột **Đặt hàng**, **NCC xác nhận**, **Đã nhập kho** trong bảng **Danh sách sản phẩm** để biết còn thiếu bao nhiêu.

    ![Nhãn trạng thái phiếu và ba cột số lượng của bảng Danh sách sản phẩm](img/hd_24_ba_cot_so_luong.png){ loading=lazy }

4. Đơn còn ở trạng thái **Đã duyệt** thì bấm **Gửi nhà cung cấp** ở cuối màn hình, rồi bấm **Gửi** trong hộp xác nhận.

    ![Nút Gửi nhà cung cấp ở cuối màn hình chi tiết được khoanh](img/hd_25_nut_gui_ncc.png){ loading=lazy }

5. Khi nhà cung cấp đã trả lời, bấm **NCC xác nhận** ở cuối màn hình chi tiết.

    ![Nút NCC xác nhận ở cuối màn hình chi tiết được khoanh](img/hd_26_nut_ncc_xac_nhan.png){ loading=lazy }

    Màn hình **NCC xác nhận số lượng** mở ra với các trường sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Ngày NCC xác nhận giao hàng** | Có | Chọn ngày theo định dạng ngày/tháng/năm. Bỏ trống thì hệ thống báo "Vui lòng chọn ngày NCC xác nhận giao hàng" |
    | **Ghi chú** | Không | Gõ tự do, ví dụ nhà cung cấp xác nhận qua điện thoại ngày nào |
    | **SL NCC xác nhận** | Có | Sửa trực tiếp trên từng dòng hàng, nhỏ nhất là 0. Dòng hàng tặng bị khoá, số lượng tự tính lại theo dòng hàng chính cùng sản phẩm |

    *Bảng: Các trường của màn hình NCC xác nhận số lượng*{ .tbl-cap }

6. Chọn **Ngày NCC xác nhận giao hàng**, sửa **SL NCC xác nhận** của từng dòng cho khớp với số nhà cung cấp cam kết, rồi bấm **Xác nhận**.

    ![Ô Ngày NCC xác nhận giao hàng và cột SL NCC xác nhận được khoanh](img/hd_27_nhap_so_luong_xac_nhan.png){ loading=lazy }

7. Nhà cung cấp từ chối đơn, hoặc hai bên thống nhất không giao nữa, thì bấm **Huỷ phiếu** rồi xác nhận trong hộp bung ra ngay trên nút.

    ![Nút Huỷ phiếu và hộp xác nhận huỷ](img/hd_28_huy_phieu.png){ loading=lazy }

## Kết quả

Hệ thống báo đã xác nhận nhà cung cấp đồng ý, phiếu chuyển sang nhãn **NCC xác nhận**, cột **NCC xác nhận** trong bảng sản phẩm hiện số vừa nhập, và nút **Nhập kho** xuất hiện ở cuối màn hình.

!!! warning "Lưu ý"

    Số ở cột **NCC xác nhận** là **mốc kiểm tra khi nhập kho**, không phải con số tham khảo. Nhập ít hơn số này thì hệ thống hỏi cách xử lý phần thiếu; nhập nhiều hơn thì bị chặn theo dung sai của nhà cung cấp.


!!! warning "Lưu ý"

    Phiếu chỉ huỷ được khi **chưa phát sinh nhập kho**, tức đang ở **Bản nháp**, **Chờ TCT duyệt**, **Đã duyệt** hoặc **Đã gửi NCC**. Phiếu đã **Giao một phần** thì không huỷ; phần còn thiếu xử lý bằng cách tạo đơn giao sau hoặc để nhập tiếp.


!!! warning "Lưu ý"

    Với phiếu do cấp dưới gửi lên, chỉ **Tổng công ty** mới thấy nút **Gửi nhà cung cấp** và **NCC xác nhận**. Tổng công ty duyệt phiếu bằng nút **Duyệt phiếu** — hộp thoại bắt buộc chọn kho đặt hàng của Tổng công ty — hoặc từ chối bằng nút **Từ chối**, bắt buộc nhập lý do.


!!! warning "Lưu ý"

    Phiếu tự đặt còn ở **Bản nháp** thì màn hình chi tiết có nút **Xác nhận phiếu** để chuyển thẳng sang **Đã duyệt**, không phải vào màn hình sửa rồi bấm **Lưu**.


!!! tip "Mẹo"

    Số lượng dòng **Hàng tặng** không sửa tay ở màn hình này — hệ thống tự tính lại theo chương trình khuyến mại mỗi khi bạn đổi số lượng của dòng hàng chính cùng sản phẩm.



---

<p class="kw">Từ khóa tìm kiếm: theo dõi đơn đặt hàng, ncc xác nhận, số lượng xác nhận, huỷ phiếu, duyệt phiếu đặt hàng</p>
