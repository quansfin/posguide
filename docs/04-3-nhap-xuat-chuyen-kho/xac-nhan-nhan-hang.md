---
title: "Xác nhận nhận hàng chuyển kho"
description: "Nhập, xuất và chuyển kho – Xác nhận nhận hàng chuyển kho"
---

# Xác nhận nhận hàng chuyển kho

<span class="doc-code">Hướng dẫn 04.3.7 · Nhập, xuất và chuyển kho</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi hàng chuyển kho về tới đơn vị bạn và bạn cần đối chiếu thực nhận rồi ghi tăng tồn. |
| **Trước khi bắt đầu** | Bạn cần quyền xác nhận phiếu chuyển kho và thuộc **điểm nhận** của phiếu. Phiếu đang ở trạng thái **Chờ xác nhận** hoặc **Đang đi đường**. Hàng đã được kiểm đếm thực tế, có biên bản giao nhận để đối chiếu. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/14-tcUmlwftUwOpjGxa6R7lPo_2AyZFg-/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/14-tcUmlwftUwOpjGxa6R7lPo_2AyZFg-/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Kho hàng** › **Chuyển kho**, tìm phiếu cần xác nhận rồi bấm **Chi tiết** ở cột **Hành động**.

    ![Mở phiếu chuyển kho cần xác nhận](img/hd_33_mo_phieu_xac_nhan.png){ loading=lazy }

2. Màn hình **Xác nhận phiếu nhập kho** mở ra — đây là bước xác nhận nhận hàng của phiếu chuyển kho, tên màn hình ghi "phiếu nhập kho" vì kho nhận đang nhập hàng vào. Đối chiếu khối **Thông tin phiếu chuyển kho** và khối **Bảng tính giá trị**.

    ![Màn hình Xác nhận phiếu nhập kho mở từ phiếu chuyển kho](img/hd_34_man_hinh_xac_nhan.png){ loading=lazy }

3. Nhập thông tin thực nhận cho từng dòng hàng theo bảng dưới.

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Số lượng nhận** | Có | Mặc định bằng số lượng chuyển. Không nhỏ hơn 0 và không lớn hơn số lượng chuyển. Với hàng quản lý serial, số này bằng số serial bạn tích chọn. |
| **Mã lô nhận** | Có với hàng quản lý lô | Mặc định là mã lô lúc xuất; sửa được. Không được trùng mã lô có sẵn ở kho nhận mà khác ngày sản xuất hoặc hạn sử dụng. |
| **Serial nhận** | Có với hàng quản lý serial | Mặc định chọn toàn bộ serial đã xuất; bỏ tích những serial không nhận được. Số serial phải bằng số lượng nhận quy về đơn vị chính. |
| **Ghi chú** | Không | Mặc định lấy ghi chú của phiếu chuyển; sửa được. |

*Bảng: Các trường của màn hình Xác nhận phiếu nhập kho*{ .tbl-cap }

   ![Nhập số lượng thực nhận cho từng dòng hàng](img/hd_35_so_luong_nhan.png){ loading=lazy }

4. Bấm **Xác nhận** ở góc dưới bên phải.

    ![Nút Xác nhận](img/hd_36_nut_xac_nhan.png){ loading=lazy }

5. Nếu số lượng nhận **ít hơn** số lượng chuyển, màn hình **Lý do thiếu hụt sản phẩm** hiện tổng giá trị thiếu và yêu cầu chọn một trong hai cách xử lý:

    - **Ghi nhận bồi thường (do đơn vị vận chuyển)** — phần thiếu coi là mất, hệ thống mở tiếp màn hình ghi nhận bồi thường theo đơn vị vận chuyển. Phần thiếu **không** nhập lại kho chuyển.
    - **Kho chuyển thiếu (cộng lại tồn kho chuyển)** — phần thiếu được nhập lại tồn cho kho chuyển theo đúng giá gốc lúc xuất, serial chưa nhận vẫn ở lại kho chuyển.

6. Nếu mã lô nhận trùng lô có sẵn ở kho nhận, chọn **Gộp vào lô hiện có** hoặc **Sửa mã lô** rồi đặt mã khác.

## Kết quả

Hệ thống hiện thông báo *Xác nhận phiếu chuyển thành công*. Tồn kho nhận tăng theo số thực nhận với đúng giá gốc lúc xuất; tồn và phần hàng đi đường ở kho chuyển được cập nhật; phiếu chuyển sang trạng thái **Đã nhận** kèm ngày nhận.

!!! warning "Lưu ý"

    Số serial thực nhận **phải bằng** số lượng nhận quy về đơn vị chính. Lệch nhau, hệ thống mở màn hình **Số serial không khớp số lượng** và liệt kê từng dòng lệch kèm số đã chọn, số cần chọn — sửa hết mới xác nhận được.


!!! warning "Lưu ý"

    Lô ở kho nhận **trùng mã nhưng khác ngày sản xuất hoặc hạn sử dụng** thì hệ thống **không cho gộp**; bạn phải đặt mã lô khác. Gộp bừa hai lô khác hạn dùng là mất dấu hạn sử dụng của hàng.


!!! warning "Lưu ý"

    Chọn **Ghi nhận bồi thường** mà phiếu không liên kết được đơn vận chuyển thì hệ thống thông báo phiếu **đã xác nhận** nhưng không ghi nhận được bồi thường. Phiếu vẫn chuyển sang **Đã nhận**, phần thiếu cần xử lý riêng.


!!! warning "Lưu ý"

    Hàng không đúng, không nhận được thì dùng nút **Từ chối** kèm lý do, thay vì xác nhận số lượng bằng 0. Với hàng đang đi đường, sau khi từ chối kho nguồn tự lập phiếu nhập lại kho.


!!! tip "Mẹo"

    Bấm **Chi tiết** trên phiếu mà bạn là điểm nhận và phiếu đang chờ xác nhận thì hệ thống mở thẳng màn hình xác nhận, không phải màn hình chỉ để xem.



---

<p class="kw">Từ khóa tìm kiếm: xác nhận phiếu chuyển kho, nhận hàng chuyển kho, thiếu hụt chuyển kho, từ chối phiếu chuyển</p>
