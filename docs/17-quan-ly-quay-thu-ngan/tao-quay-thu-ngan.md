---
title: "Khai báo một quầy thu ngân mới"
description: "Quản lý quầy thu ngân – Khai báo một quầy thu ngân mới"
---

# Khai báo một quầy thu ngân mới

<span class="doc-code">Hướng dẫn 17.1 · Quản lý quầy thu ngân</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bưu cục mở thêm một vị trí thu tiền và bạn muốn vị trí đó có sổ tiền mặt riêng, để cuối ngày kiểm quỹ và quy trách nhiệm cho đúng nhân viên trực quầy. |
| **Trước khi bắt đầu** | Bạn cần quyền tạo quỹ. Nếu bạn ở cấp trên điểm bán, hãy chọn điểm bán cần khai báo ở ô **Chọn điểm bán** trước — chưa chọn thì nút **Thêm quầy** còn mờ. Bạn cũng nên thống nhất trước cách đặt mã quầy trong đơn vị, vì mã quầy phải không trùng nhau trong cùng một điểm bán. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1fLuhYHp2A-wUjraajt0yxf76voLNKotY/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1fLuhYHp2A-wUjraajt0yxf76voLNKotY/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Bấm **Thêm quầy** ở góc trên bên phải màn hình **Quản lý quầy thu ngân**.

    ![Nút Thêm quầy ở góc trên bên phải màn hình danh sách được khoanh](img/hd_02_nut_them_quay.png){ loading=lazy }

2. Màn hình **Thêm quầy thu ngân** mở ra với hai ô nhập. Các trường như sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Tên quầy** | Có | Gõ tên gọi quen thuộc của quầy, tối đa 255 ký tự. Ô nhập gợi ý ví dụ "Quầy 1". Nên đặt tên nói rõ quầy làm việc gì, ví dụ "Quầy 2 - Tài chính bưu chính" |
    | **Mã quầy** | Có | Gõ mã ngắn để phân biệt quầy, tối đa 100 ký tự. Ô nhập gợi ý ví dụ "Q01". Không được chỉ gồm khoảng trắng. Mã không được trùng với quầy nào khác đang hoạt động trong cùng điểm bán |

    *Bảng: Các trường của màn hình Thêm quầy thu ngân*{ .tbl-cap }

    ![Màn hình Thêm quầy thu ngân với ô Tên quầy và ô Mã quầy](img/hd_03_man_hinh_them_quay.png){ loading=lazy }

3. Nhập **Tên quầy**.

    ![Ô Tên quầy trên màn hình Thêm quầy thu ngân được khoanh](img/hd_04_o_ten_quay.png){ loading=lazy }

4. Nhập **Mã quầy**.

    ![Ô Mã quầy trên màn hình Thêm quầy thu ngân được khoanh](img/hd_05_o_ma_quay.png){ loading=lazy }

5. Bấm **Đồng ý** để lưu.

    ![Nút Đồng ý ở chân màn hình Thêm quầy thu ngân được khoanh](img/hd_06_nut_ok_them_quay.png){ loading=lazy }

## Kết quả

Hệ thống báo **Tạo quầy thu ngân thành công**, màn hình nhập đóng lại và quầy mới xuất hiện ở đầu danh sách với nhãn **Đang hoạt động** ở cột **Trạng thái**.

!!! warning "Lưu ý"

    Cùng lúc tạo quầy, hệ thống **tự lập một sổ quỹ tiền mặt riêng cho quầy đó**. Bạn không phải sang màn hình **Quản lý quỹ** để tạo tay, và cũng không nên tạo thêm — mỗi quầy chỉ được có đúng một sổ quỹ tiền mặt.


!!! warning "Lưu ý"

    Nếu mã quầy đã có ở một quầy khác trong cùng điểm bán, hệ thống báo **Mã quầy đã tồn tại** và giữ nguyên dữ liệu bạn vừa nhập để sửa lại. Mã quầy không sửa được sau khi tạo. Mã của quầy **đã ngừng hoạt động** thì dùng lại được.


!!! warning "Lưu ý"

    Việc tạo quầy và lập sổ quỹ đi liền một mạch. Nếu một trong hai bước hỏng, hệ thống huỷ cả hai — không có trường hợp quầy được tạo mà thiếu sổ quỹ.


!!! tip "Mẹo"

    Khai báo tất cả các quầy của bưu cục ngay trong lần đầu, trước khi nhân viên bắt đầu mở ca. Nhân viên bắt buộc phải chọn quầy khi mở ca, nên thiếu quầy là ca sáng bị tắc.



---

<p class="kw">Từ khóa tìm kiếm: thêm quầy, tạo quầy thu ngân, khai báo quầy, quầy mới, mã quầy</p>
