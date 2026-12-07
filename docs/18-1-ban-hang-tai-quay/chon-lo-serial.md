---
title: "Chọn lô và số sê-ri cho hàng bán"
description: "Bán hàng tại quầy – Chọn lô và số sê-ri cho hàng bán"
---

# Chọn lô và số sê-ri cho hàng bán

<span class="doc-code">Hướng dẫn 18.1.4 · Bán hàng tại quầy</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Bán mặt hàng có quản lý lô hoặc quản lý số sê-ri — hệ thống cần biết bạn xuất đúng lô nào, chiếc nào, để tính giá vốn và theo hạn dùng. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/12uDDdbV2amOdhMf_7wspzWrT6vaYpks4/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/12uDDdbV2amOdhMf_7wspzWrT6vaYpks4/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Trước khi bắt đầu

Đã mở một tab đơn. Mặt hàng phải còn lô tồn trong kho của điểm bán; hết lô thì bảng lô hiện **Không có lô nào** và bạn không phân bổ được.

Việc phân bổ lô diễn ra trên một màn hình riêng mang tiêu đề **Chọn sản phẩm**, mở ra ngay khi bạn thêm mặt hàng có quản lý lô vào đơn:

![Màn hình Chọn sản phẩm mở ra với khối thông tin cơ bản và bảng lô](img/hd_14_man_hinh_chon_san_pham.png){ loading=lazy }

Các trường của màn hình này như sau:

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Tên sản phẩm** | Không | Hệ thống điền theo mặt hàng vừa chọn, không sửa được |
| **Đơn vị** | Có | Chọn đơn vị bán. Đổi đơn vị thì tồn kho và giá bán tính lại theo đơn vị đó |
| **Tồn kho** | Không | Hệ thống tính theo đơn vị đang chọn, không sửa được |
| **Số lượng** | Có | Số lượng cần bán, phải lớn hơn 0. Có nút tăng, giảm; hàng cân nhận cả số lẻ |
| **Chọn theo lô** | Không | Công tắc bật, tắt bảng lô. Mặc định theo thiết lập của sản phẩm |
| **Mã lô** | Có nếu bật chọn theo lô | Cột trong bảng lô, chọn từ danh sách lô còn hàng |
| **Tồn kho** (trong bảng lô) | Không | Số lượng còn lại của lô, hệ thống tính |
| **SL chọn** | Có nếu bật chọn theo lô | Số lượng lấy từ lô đó. Tổng các lô phải bằng đúng số lượng bán |
| **Xóa** (trên dòng lô) | Không | Bỏ một lô khỏi bảng phân bổ |
| **+ Thêm lô** | Có nếu bật chọn theo lô | Thêm một dòng lô nữa vào bảng. Ô này chỉ hiện khi còn lô chưa nằm trong bảng; danh sách liệt kê lô còn hàng kèm số lượng còn lại |
| **VAT** | Không | Thuế suất của mặt hàng, hệ thống điền |
| **Giá bán gồm VAT** | Không | Giá niêm yết đã gồm thuế, hệ thống điền |
| **Giảm giá (%)** | Không | Mức giảm riêng cho dòng hàng này, từ 0 đến 100 |
| **Giá bán sau giảm (gồm VAT)** | Không | Hệ thống tính lại theo mức giảm, không sửa được |
| **Ghi chú** | Không | Ghi chú riêng của dòng hàng, ví dụ yêu cầu của khách |

Bảng: Các trường của màn hình Chọn sản phẩm

## Các bước thực hiện


1. Tích ô **Tự động mở chọn lô** ở cột bên phải màn hình bán hàng, để mỗi lần thêm hàng có lô là hệ thống tự mở màn hình phân bổ.

    ![Ô Tự động mở chọn lô ở cột bên phải màn hình bán hàng được khoanh](img/hd_13b_o_tu_dong_mo_chon_lo.png){ loading=lazy }

2. Thêm mặt hàng có quản lý lô vào đơn. Màn hình phân bổ lô mở ra, hệ thống điền sẵn tên hàng, đơn vị và tồn kho.

3. Nhập **Số lượng** cần bán.

    ![Ô Số lượng trên màn hình Chọn sản phẩm được khoanh](img/hd_14b_o_so_luong_chon_sp.png){ loading=lazy }

4. Bật công tắc **Chọn theo lô** nếu công tắc còn tắt. Bảng lô hiện ra bên dưới.

    ![Công tắc Chọn theo lô trên màn hình Chọn sản phẩm được khoanh](img/hd_15_cong_tac_chon_theo_lo.png){ loading=lazy }

5. Bấm **+ Thêm lô** rồi chọn mã lô trong danh sách. Mỗi dòng lô hiện mã lô và số lượng còn lại.

    ![Ô + Thêm lô trên màn hình Chọn sản phẩm được khoanh](img/hd_16_them_lo.png){ loading=lazy }

6. Nhập **SL chọn** cho từng lô. Theo dõi dòng **Đã phân bổ** ngay dưới bảng: con số bên trái phải bằng con số bên phải mới đủ.

    ![Cột SL chọn trong bảng lô được khoanh](img/hd_17_sl_chon_theo_lo.png){ loading=lazy }

7. Bấm **Cập nhật** ở chân màn hình để ghi dòng hàng vào đơn.

    ![Nút Cập nhật ở chân màn hình Chọn sản phẩm được khoanh](img/hd_18_nut_cap_nhat.png){ loading=lazy }

8. Với hàng quản lý theo số sê-ri, hệ thống mở màn hình **Chọn Serial** thay cho bảng lô. Bấm chọn đúng số sê-ri của những chiếc khách lấy, đủ theo số lượng bán.

## Kết quả

Dòng hàng nằm trong bảng hàng đã chọn kèm thông tin lô đã phân bổ. Sau khi thanh toán, tồn kho trừ đúng từng lô bạn đã chọn.

!!! warning "Lưu ý"

    Phân bổ chưa đủ hoặc vượt số lượng bán thì hệ thống chặn ở nút **Cập nhật** và báo **Tổng số lượng lô lớn hơn số lượng sản phẩm. Vui lòng kiểm tra lại**. Hãy sửa **SL chọn** cho khớp dòng **Đã phân bổ**, đừng đổi số lượng bán để lách.


!!! warning "Lưu ý"

    Để trống **Số lượng** thì hệ thống tự phân bổ **toàn bộ tồn kho** của mặt hàng vào bảng lô và hiện dòng **Đã chọn tất cả lô**. Hãy nhập số lượng cần bán trước khi phân bổ, nếu không bạn phải xoá bớt từng dòng lô.


!!! warning "Lưu ý"

    Hàng quản lý theo số sê-ri **bắt buộc** chọn sê-ri, không bỏ qua được. Số lượng bán phải lớn hơn hoặc bằng số mã sê-ri đã chọn, nếu không hệ thống báo **Số lượng sản phẩm phải lớn hơn hoặc bằng số mã serial**.


!!! warning "Lưu ý"

    Không trộn lô xả kho với lô thường trong cùng một dòng hàng. Gặp trường hợp này hệ thống yêu cầu **tách sản phẩm thành hai dòng riêng**: một dòng chọn lô xả kho, một dòng chọn lô thường. Cách làm là thêm mặt hàng đó vào đơn hai lần rồi phân bổ riêng.


!!! tip "Mẹo"

    Mỗi lần đổi lô của một dòng hàng, hệ thống đều ghi lại vào nhật ký thao tác của người dùng với nhóm nghiệp vụ **Thay đổi lô khi bán hàng**. Có tranh chấp về việc xuất lô nào thì tra ở đó, kèm mã đơn hàng.



---

<p class="kw">Từ khóa tìm kiếm: chọn lô, chọn serial, phân bổ lô, hạn sử dụng, lô xuất bán, số sê-ri</p>
