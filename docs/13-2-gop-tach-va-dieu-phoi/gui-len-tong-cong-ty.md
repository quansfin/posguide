---
title: "Gửi yêu cầu lên Tổng công ty"
description: "Gộp, tách và điều phối đề xuất – Gửi yêu cầu lên Tổng công ty"
---

# Gửi yêu cầu lên Tổng công ty

<span class="doc-code">Hướng dẫn 13.2.5 · Gộp, tách và điều phối đề xuất</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi phiếu đã duyệt, các kho trong tỉnh không đủ hàng, và bạn muốn Tổng công ty điều phối nguồn hàng từ nơi khác thay vì tự đi mua. |
| **Trước khi bắt đầu** | Bạn cần quyền gửi phiếu đề xuất lên Tổng công ty và phải ở cấp **Bưu điện tỉnh**. Phiếu phải ở trạng thái **Đã duyệt**. Nên kiểm tra tồn kho nội bộ trước — xem công việc [Kiểm tra tồn kho nội bộ và tạo phiếu chuyển kho](../13-2-gop-tach-va-dieu-phoi/kiem-tra-ton-kho-va-chuyen-kho.md). |
| **Ai thực hiện** | [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1tuYTN8C397q-1kwYqTOqo1WNoROCLfD_/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1tuYTN8C397q-1kwYqTOqo1WNoROCLfD_/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Mở chi tiết phiếu đề xuất đã duyệt, rồi bấm **Gửi lên Tổng công ty** ở cuối màn hình.

    ![Nút Gửi lên Tổng công ty ở cuối màn hình chi tiết phiếu được khoanh](img/hd_30_nut_gui_tct.png){ loading=lazy }

2. Màn hình **Gửi lên tổng công ty** mở ra. Điền các trường theo bảng dưới đây.

    ![Màn hình Gửi lên tổng công ty](img/hd_31_man_hinh_gui_tct.png){ loading=lazy }

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Mã phiếu đề xuất TCT** | Không | Hệ thống sinh sẵn theo ngày mỗi lần mở màn hình. Bạn sửa lại được, hoặc để trống để hệ thống tự tạo. |
    | **Kho nhận hàng** | Có | Chọn **kho trung chuyển** của tỉnh — đây là kho sẽ nhận hàng do Tổng công ty giao xuống. Bỏ trống thì hệ thống chặn gửi. |
    | **Mô tả** | Không | Gõ diễn giải thêm cho Tổng công ty, ví dụ lý do cần gấp. |

    *Bảng: Các trường của màn hình Gửi lên tổng công ty*{ .tbl-cap }

3. Chọn kho ở ô **Kho nhận hàng**.

    ![Ô Kho nhận hàng được khoanh](img/hd_32_chon_kho_nhan.png){ loading=lazy }

4. Nhập **Mô tả** nếu cần nói rõ thêm với Tổng công ty.

    ![Ô Mô tả trên màn hình Gửi lên tổng công ty được khoanh](img/hd_33_o_mo_ta.png){ loading=lazy }

5. Bấm **Xác nhận gửi**.

    ![Nút Xác nhận gửi ở cuối màn hình được khoanh](img/hd_34_nut_xac_nhan_gui.png){ loading=lazy }

## Kết quả

Hệ thống báo đã gửi phiếu lên tổng công ty. Màn hình đóng lại, phiếu của tỉnh chuyển sang trạng thái đã gửi Tổng công ty, và một phiếu mới được tạo bên Tổng công ty để họ xử lý.

!!! warning "Lưu ý"

    Chỉ gửi được phiếu ở trạng thái **Đã duyệt**. Phiếu chưa duyệt xong thì hệ thống báo phiếu không ở trạng thái đã duyệt và chặn thao tác.


!!! warning "Lưu ý"

    Ô **Kho nhận hàng** chỉ chọn được **kho trung chuyển**, không phải kho của điểm bán đang cần hàng. Hàng về kho trung chuyển trước, sau đó bạn lập tiếp phiếu chuyển kho đưa hàng về đúng kho có nhu cầu.


!!! warning "Lưu ý"

    Tổng công ty có thể **từ chối**. Khi đó phiếu của tỉnh nhận trạng thái bị từ chối và bạn phải điều phối lại — mua ngoài hoặc chuyển kho nội bộ.


!!! warning "Lưu ý"

    Tỉnh và Tổng công ty có thể nằm ở hai vùng dữ liệu khác nhau, nên trạng thái phiếu được đồng bộ qua cơ chế nội bộ. Trạng thái chưa đổi ngay sau khi gửi là bình thường, hãy tải lại phiếu sau ít phút.


!!! tip "Mẹo"

    Hãy kiểm tra tồn kho nội bộ trước khi gửi. Chuyển kho trong tỉnh nhanh hơn nhiều so với chờ Tổng công ty điều phối, và không tốn thêm chặng vận chuyển.


!!! tip "Mẹo"

    Viết **Mô tả** cụ thể — cần trước ngày nào, phục vụ việc gì. Người xử lý ở Tổng công ty nhìn dòng này để xếp thứ tự ưu tiên giữa nhiều tỉnh cùng xin hàng.



---

<p class="kw">Từ khóa tìm kiếm: gửi lên tổng công ty, gửi tct, kho trung chuyển, điều phối nguồn hàng toàn chuỗi</p>
