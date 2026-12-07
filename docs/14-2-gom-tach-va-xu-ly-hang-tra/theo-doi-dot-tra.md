---
title: "Theo dõi đợt trả và xử lý khi nhà cung cấp từ chối"
description: "Gom, tách và xử lý hàng trả – Theo dõi đợt trả và xử lý khi nhà cung cấp từ chối"
---

# Theo dõi đợt trả và xử lý khi nhà cung cấp từ chối

<span class="doc-code">Hướng dẫn 14.2.1 · Gom, tách và xử lý hàng trả</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Sau khi phiếu trả đã **xuất kho trả nhà cung cấp** và hệ thống tạo đợt trả: cần ghi nhận nhà cung cấp đã nhận bao nhiêu hàng, hoặc đã từ chối, rồi quyết định xử lý phần bị từ chối. |
| **Trước khi bắt đầu** | Bạn có quyền xử lý phiếu trả và thuộc đúng cấp được thao tác với đợt (nút chỉ hiện với cấp có quyền; cấp tỉnh chỉ xem đợt của nhà cung cấp cấp Tổng công ty). |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1H7bP0neumA8KlltjqQCmmQKL5E5Btyiw/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1H7bP0neumA8KlltjqQCmmQKL5E5Btyiw/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Kho hàng** › **Xuất trả NCC**, mở chi tiết phiếu rồi cuộn xuống khối **Các đợt trả nhà cung cấp**. Mỗi đợt là một khung ghi **Giá trị**, **Ngày tạo** và trạng thái.

    ![Màn hình chi tiết phiếu với khối Các đợt trả nhà cung cấp](img/hd_20_man_hinh_chi_tiet.png){ loading=lazy }

2. Nhà cung cấp đã nhận hàng thì bấm **NCC xác nhận** trên đợt mang nhãn **Chờ NCC xác nhận**.


3. Màn hình **NCC xác nhận đợt trả — số lượng NCC nhận** mở ra với **SL đã xuất** từng dòng. Nhập **SL NCC nhận** (nhận đủ thì giữ nguyên), rồi xác nhận.

4. Nhà cung cấp không nhận gì thì bấm **NCC từ chối** trên chính đợt đó, nhập lý do rồi bấm **NCC từ chối** trong hộp **NCC từ chối toàn bộ đợt trả?**.

    ![Nút NCC từ chối trên một đợt trả được khoanh](img/hd_23_nut_ncc_tu_choi.png){ loading=lazy }

    ![Nút NCC xác nhận trên một đợt trả được khoanh](img/hd_21_khoi_dot_tra.png){ loading=lazy }

5. Với đợt (hoặc phần) mang nhãn **NCC từ chối — chờ xử lý**, chọn cách xử lý hàng bị trả lại: **Huỷ hàng** hoặc **Giữ lại trong kho**.

    ![Cụm nút quyết định trên đợt bị từ chối được khoanh](img/hd_25_quyet_dinh_xu_ly.png){ loading=lazy }

## Kết quả

Đợt nhận đủ hay nhận một phần chuyển sang **Chờ đối soát hoá đơn** (sau đó xử lý ở tài liệu **Hoá đơn cho hàng trả lại nhà cung cấp**), cuối cùng là **Đã xử lý xong**. Phần bị từ chối chuyển sang **NCC từ chối — đã huỷ hàng** hoặc **NCC từ chối — đã nhập lại kho**.

!!! warning "Lưu ý"

    Công nợ nhà cung cấp đã được **ghi giảm lúc xuất kho**. Khi nhà cung cấp nhận ít hơn hoặc từ chối, hệ thống **đảo đúng phần không được nhận**, nên số công nợ luôn khớp với số hàng nhà cung cấp thực nhận.


!!! warning "Lưu ý"

    Nhập **SL NCC nhận** đúng số trên biên bản giao nhận. Hoá đơn điều chỉnh giảm và đối soát sau đó tính theo số này.


!!! tip "Mẹo"

    Các phiếu trả lập trước khi áp dụng quy trình mới (không có luồng) chỉ còn xem được, không thao tác tiếp.



---

<p class="kw">Từ khóa tìm kiếm: đợt trả, ncc xác nhận, ncc từ chối, hoàn về điểm bán, công nợ nhà cung cấp</p>
