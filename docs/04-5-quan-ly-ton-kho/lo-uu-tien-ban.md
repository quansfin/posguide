---
title: "Đặt lô ưu tiên bán cho sản phẩm"
description: "Quản lý tồn kho – Đặt lô ưu tiên bán cho sản phẩm"
---

# Đặt lô ưu tiên bán cho sản phẩm

<span class="doc-code">Hướng dẫn 04.5.9 · Quản lý tồn kho</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi một sản phẩm có nhiều lô trong kho và bạn muốn quầy bán lô nào trước — ví dụ đẩy lô sắp hết hạn ra bán trước lô mới về. |
| **Trước khi bắt đầu** | Bạn đang làm việc ở cấp **điểm bán** và có quyền xem lô ưu tiên bán; muốn sửa thứ tự thì cần thêm quyền cập nhật. Sản phẩm phải tính giá vốn theo **bình quân gia quyền**, **giá tiêu chuẩn**, hoặc **thực tế đích danh quản lý theo lô**. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1P1svkK1nrmIEkRlgECgjhEJEJTiaX_ls/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1P1svkK1nrmIEkRlgECgjhEJEJTiaX_ls/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Kho hàng** › **Tổng quan kho**, chọn kho của điểm bán, rồi bấm **Quản lý lô ưu tiên bán** ở góc trên bên phải.

    ![Nút Quản lý lô ưu tiên bán trên màn hình Tổng quan kho](img/hd_40_nut_lo_uu_tien.png){ loading=lazy }

2. Màn hình **Quản lý lô ưu tiên bán hàng** mở ra. Chọn kho ở ô **Chọn Kho / Điểm bán**, lọc theo danh mục hoặc loại (**Sản phẩm**, **Combo**), hoặc gõ vào ô **Tìm kiếm theo tên sản phẩm, SKU**. Bảng liệt kê sản phẩm kèm **PP tính giá vốn** và **Tồn kho**.

    ![Màn hình Quản lý lô ưu tiên bán hàng](img/hd_41_man_hinh_lo_uu_tien.png){ loading=lazy }

3. Bấm mở rộng một dòng sản phẩm để xem danh sách lô: **Mã lô**, **SL còn lại**, **Hạn sử dụng**, **Độ ưu tiên**.

4. Tích ô ở đầu những lô muốn ưu tiên bán. Lô được tích chuyển lên nhóm trên cùng và được đánh số **Độ ưu tiên** 1, 2, 3…

    ![Danh sách lô của một sản phẩm, chọn lô ưu tiên và nút Lưu](img/hd_42_dat_thu_tu_lo.png){ loading=lazy }

5. Kéo thả các lô trong nhóm ưu tiên để đổi thứ tự — lô số 1 ở trên cùng được bán trước nhất. Bỏ tích để đưa lô về nhóm thường.

6. Bấm **Lưu** ở cuối danh sách lô của sản phẩm đó.

## Kết quả

Hệ thống báo *Đã lưu thứ tự ưu tiên bán cho các lô*. Khi bán hàng tại quầy, sản phẩm đó sẽ trừ tồn từ lô có độ ưu tiên cao nhất trước.

!!! warning "Lưu ý"

    Sản phẩm tính giá vốn **nhập trước xuất trước** hoặc quản lý theo **serial** không đặt được lô ưu tiên — dòng sản phẩm bị khoá ô tích kèm lý do. Hàng nhập trước xuất trước đã tự đi theo thứ tự nhập kho.


!!! warning "Lưu ý"

    Thứ tự ưu tiên lưu **riêng cho từng sản phẩm**. Nút **Lưu** chỉ bấm được khi sản phẩm đó có thay đổi; sửa xong sản phẩm nào thì lưu ngay sản phẩm ấy.


!!! tip "Mẹo"

    Sản phẩm có nhãn vàng **Ưu tiên HSD** là sản phẩm đã bật tự động ưu tiên lô có hạn sử dụng gần nhất. Không cần sắp tay cho những sản phẩm này.


!!! tip "Mẹo"

    Chỉ có quyền xem thì vẫn mở được màn hình để biết lô nào đang được ưu tiên, nhưng ô tích bị khoá, không kéo thả được và không có nút **Lưu**.



---

<p class="kw">Từ khóa tìm kiếm: lô ưu tiên bán, bán lô nào trước, ưu tiên lô sắp hết hạn, thứ tự xuất lô, ưu tiên HSD</p>
