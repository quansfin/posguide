---
title: "Xuất danh sách tồn kho ra Excel"
description: "Quản lý tồn kho – Xuất danh sách tồn kho ra Excel"
---

# Xuất danh sách tồn kho ra Excel

<span class="doc-code">Hướng dẫn 04.5.5 · Quản lý tồn kho</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần đưa số liệu tồn kho ra ngoài hệ thống: làm biên bản, gửi cấp trên, hoặc đối chiếu với sổ tay của kho. |
| **Trước khi bắt đầu** | Bạn cần quyền xem báo cáo biến động tồn kho và đã chọn điểm bán hoặc kho ở màn hình **Tổng quan kho**. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1xfr94cGT1KroPLdD3E4yLmodvEYtGrTI/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1xfr94cGT1KroPLdD3E4yLmodvEYtGrTI/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Ở màn hình **Tổng quan kho**, đặt trước từ khoá và danh mục muốn xuất.

    ![Bộ lọc trước khi xuất Excel](img/hd_05_loc_danh_muc.png){ loading=lazy }

2. Bấm **Xuất excel** ở phía trên bảng tồn kho.

    ![Nút Xuất excel](img/hd_14_nut_xuat_excel.png){ loading=lazy }

3. Màn hình **Xuất excel sản phẩm tồn kho** mở ra. Chọn phạm vi dữ liệu theo bảng dưới.

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Xuất dữ liệu** | Có | Chọn **Tất cả tồn kho hiện tại** để xuất toàn bộ, hoặc **Theo bộ lọc nâng cao** để giới hạn lại. |
| **Phân loại** | Có khi chọn bộ lọc nâng cao | Chọn **Tất cả** hoặc **Sản phẩm**. |
| **Danh mục** | Không | Chỉ hiện khi phân loại là **Sản phẩm**; chọn nhóm hàng cần xuất. |

*Bảng: Các trường của màn hình Xuất excel sản phẩm tồn kho*{ .tbl-cap }

   ![Màn hình xuất Excel danh sách tồn kho](img/hd_15_man_hinh_xuat_excel.png){ loading=lazy }

4. Bấm **Xuất file excel**.

    ![Nút Xuất file excel](img/hd_16_nut_xuat_file.png){ loading=lazy }

5. Chờ hệ thống xử lý, rồi bấm **Cập nhật trạng thái** ở khối **Lịch sử xuất excel** để làm mới.

6. Khi dòng của bạn chuyển sang trạng thái thành công, bấm **Tải xuống** ở cột **Hành động**.

    ![Khối Lịch sử xuất excel và nút Tải xuống](img/hd_17_lich_su_xuat_excel.png){ loading=lazy }

## Kết quả

Tệp Excel danh sách tồn kho được tải về máy. Bản ghi của lần xuất này nằm trong khối **Lịch sử xuất excel** kèm tên tệp, thời gian và trạng thái.

!!! warning "Lưu ý"

    Tệp được sinh **xử lý nền**, không tải về ngay lúc bấm. Dòng ở lịch sử chuyển từ **Đang xử lý** sang thành công rồi mới có nút **Tải xuống**.


!!! warning "Lưu ý"

    Tệp chỉ giữ trong vòng **7 ngày**, sau đó bị dọn. Cần lưu lâu thì tải về và lưu ở nơi khác.


!!! warning "Lưu ý"

    Chưa chọn điểm bán hoặc kho thì hệ thống không cho tạo yêu cầu xuất. Thiếu quyền xem báo cáo biến động tồn kho thì nút **Xuất excel** không hiện.


!!! tip "Mẹo"

    Muốn xuất riêng một nhóm hàng, hãy chọn **Theo bộ lọc nâng cao** rồi chọn danh mục — đỡ phải mở tệp hàng nghìn dòng rồi tự lọc.



---

<p class="kw">Từ khóa tìm kiếm: xuất excel tồn kho, tải danh sách tồn kho, xuất file tồn kho</p>
