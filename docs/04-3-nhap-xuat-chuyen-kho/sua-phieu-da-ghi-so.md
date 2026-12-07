---
title: "Sửa phiếu nhập kho đã ghi sổ"
description: "Nhập, xuất và chuyển kho – Sửa phiếu nhập kho đã ghi sổ"
---

# Sửa phiếu nhập kho đã ghi sổ

<span class="doc-code">Hướng dẫn 04.3.4 · Nhập, xuất và chuyển kho</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi phát hiện phiếu nhập kho đã ghi sổ bị sai số lượng thực nhận, sai đơn giá, hàng bị ghi vào sai kho, thiếu một sản phẩm đã thực nhận, hoặc cần bổ sung ghi chú. |
| **Trước khi bắt đầu** | Bạn cần quyền sửa phiếu nhập kho; muốn sửa **đơn giá** hoặc thêm sản phẩm ngoài phiếu đặt hàng có giá thì cần thêm quyền điều chỉnh giá phiếu nhập. Phiếu phải là phiếu nhập kho **đã ghi sổ**, do người lập (không phải phiếu hệ thống sinh), tháng của phiếu và kỳ kho hiện tại chưa chốt, phiếu đặt hàng liên quan chưa chốt hạch toán công nợ. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1pob-c1eEQYU1htiWILQwL2O5kIr66lrN/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1pob-c1eEQYU1htiWILQwL2O5kIr66lrN/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Mở chi tiết phiếu nhập kho cần sửa từ danh sách, rồi bấm **Điều chỉnh phiếu**.

    ![Nút Điều chỉnh phiếu ở chi tiết phiếu nhập](img/hd_18_nut_dieu_chinh.png){ loading=lazy }

2. Màn hình **Điều chỉnh phiếu nhập đã ghi sổ** mở ra với năm mục: **Sửa số lượng / đơn giá** (chỉ là **Sửa số lượng** nếu bạn không có quyền điều chỉnh giá), **Đổi kho**, **Thêm sản phẩm**, **Sửa ghi chú**, **Lịch sử điều chỉnh**. Đọc khối chữ đầu màn hình và các dòng cảnh báo màu đỏ, màu vàng nếu có.

3. **Sửa số lượng / đơn giá:** ở mục đầu tiên, nhập **SL mới** cho từng dòng cần đổi số lượng, và nếu có quyền thì nhập đơn giá mới ở cột đơn giá. Ý nghĩa các cột như sau.

    ![Màn hình Điều chỉnh phiếu nhập đã ghi sổ](img/hd_19_man_hinh_dieu_chinh.png){ loading=lazy }

| Cột | Ý nghĩa |
|---|---|
| **Sản phẩm** | Tên, phân loại và mã lô. Một dòng hàng có nhiều lô thì tách mỗi lô một dòng để sửa số lượng riêng từng lô. |
| **ĐVT** | Đơn vị tính của dòng. |
| **SL gốc** | Số lượng trên phiếu gốc lúc mới ghi sổ. |
| **SL hiện hành** | Số lượng sau các lần điều chỉnh trước đó. |
| **Tồn còn của lô** | Tồn hiện tại của lô, dùng để đối chiếu khi giảm số lượng. |
| **SL mới** | Số lượng bạn muốn ghi lại; phải khác **SL hiện hành** và không nhỏ hơn 0. |
| **Đơn giá** | Đơn giá hiện hành theo đơn vị tính của dòng, sau chiết khấu, **chưa VAT**. Nhập giá mới để lập chứng từ tăng hoặc giảm giá. Dòng hàng tặng và hàng ký gửi không sửa giá. Giá sửa theo cả dòng hàng, không theo từng lô. |
| **VAT**, **Thành tiền sau VAT** | Thành tiền dự kiến theo số lượng và đơn giá mới; số chính xác do hệ thống làm tròn khi lập chứng từ. |
| **Serial** | Chỉ với hàng quản lý serial: tăng số lượng thì nhập serial mới, giảm số lượng thì chọn serial giữ lại. |

*Bảng: Các cột trên mục Sửa số lượng / đơn giá*{ .tbl-cap }

   ![Nhập số lượng mới cho dòng hàng](img/hd_20_sua_so_luong.png){ loading=lazy }

4. Nhập nội dung vào ô **Lý do điều chỉnh** ở cuối màn hình, tối đa 500 ký tự.

    ![Ô Lý do điều chỉnh](img/hd_21_ly_do_dieu_chinh.png){ loading=lazy }

5. Bấm **Lập chứng từ điều chỉnh SL / giá** (hoặc **Lập chứng từ điều chỉnh SL**) ở góc dưới bên phải.

    ![Nút Lập chứng từ điều chỉnh SL](img/hd_22_nut_lap_chung_tu.png){ loading=lazy }

6. **Đổi kho:** mở mục **Đổi kho**, chọn **Kho mới** cho từng dòng hàng cần chuyển, nhập lý do rồi bấm **Lập chứng từ đổi kho**.

    ![Chọn kho mới cho dòng hàng](img/hd_23_doi_kho.png){ loading=lazy }

7. **Thêm sản phẩm:** mở mục **Thêm sản phẩm**, tìm sản phẩm cần thêm, nhập **Đơn giá chưa VAT**, **SL thêm**, mã lô (với hàng quản lý lô), **Kho nhận** và serial nếu có, nhập lý do rồi bấm **Lập chứng từ thêm sản phẩm**. Phiếu theo đơn đặt hàng thì dòng còn trong đơn lấy giá theo đơn; sản phẩm ngoài đơn được điền sẵn giá từ bảng giá nhà cung cấp và sửa được (chưa có bảng giá thì nhập tay).

8. **Sửa ghi chú:** mở mục **Sửa ghi chú**, sửa **Ghi chú phiếu** và nếu cần thì **Ghi chú từng dòng**, rồi bấm **Lưu ghi chú**. Dòng hàng tặng kèm không sửa ghi chú dòng.

    ![Sửa ghi chú phiếu](img/hd_24_sua_ghi_chu.png){ loading=lazy }

9. Mở mục **Lịch sử điều chỉnh** để xem lại các chứng từ đã lập cho phiếu, gồm **Mã CT**, **Loại** (**Tăng SL**, **Giảm SL**, **Đổi kho**, **Thêm SP**, **Tăng giá**, **Giảm giá**), **Sản phẩm** và **Ghi chú**.

    ![Lịch sử điều chỉnh của phiếu](img/hd_25_lich_su_dieu_chinh.png){ loading=lazy }

## Kết quả

Hệ thống hiện thông báo *Đã lập chứng từ điều chỉnh* (hoặc *Đã cập nhật ghi chú* khi chỉ sửa ghi chú). Phiếu gốc **giữ nguyên** trên sổ và được gắn nhãn **Đã điều chỉnh**; tồn kho, lô, serial và giá vốn được cập nhật theo phần chênh lệch; chứng từ mới xuất hiện ở mục **Lịch sử điều chỉnh**.

!!! warning "Lưu ý"

    Không có thao tác sửa trực tiếp phiếu đã ghi sổ. Mỗi lần sửa sinh một **chứng từ điều chỉnh riêng** ghi phần chênh lệch, có lưu vết người làm, thời điểm và lý do. Thao tác **không thể hoàn tác**.


!!! warning "Lưu ý"

    Tháng của phiếu gốc hoặc kỳ kho đã chốt thì không điều chỉnh được. Phiếu đặt hàng liên quan đã chốt hạch toán công nợ cũng bị chặn. Đây là lý do hay gặp nhất khi nút lập chứng từ không bấm được — đọc dòng đỏ đầu màn hình.


!!! warning "Lưu ý"

    Hàng đã bán hoặc xuất bớt, lô không còn đủ thì chỉ bị chặn các thao tác **rút hàng ra** (giảm số lượng, đổi kho). Tăng số lượng, sửa giá và sửa ghi chú vẫn làm được.


!!! warning "Lưu ý"

    Phiếu đặt hàng đã có hoá đơn nhà cung cấp để đối soát **vẫn điều chỉnh được** phiếu nhập. Tuy nhiên phiếu đã thêm sản phẩm hoặc đã sửa giá qua chứng từ điều chỉnh thì **không huỷ toàn bộ được nữa** — muốn bỏ hàng thì đưa số lượng về 0.


!!! warning "Lưu ý"

    Phiếu do hệ thống sinh và bản thân chứng từ điều chỉnh đều **không** điều chỉnh tiếp được.


!!! tip "Mẹo"

    Ở mục **Thêm sản phẩm**, dòng có nhãn cảnh báo **Lệch bảng giá > 10%** là giá bạn nhập chênh nhiều so với bảng giá nhà cung cấp — kiểm lại trước khi lập chứng từ. Đơn đặt hàng còn có cảnh báo *đã tạo đơn giao sau cho phần thiếu*: sau khi điều chỉnh, kiểm lại đơn giao sau để không đặt trùng.


!!! tip "Mẹo"

    Các dòng cảnh báo màu đỏ ở đầu màn hình là điều kiện **chặn**, màu vàng là cảnh báo nhưng vẫn cho làm. Đọc hai khối này trước khi nhập số liệu sẽ đỡ mất công.



---

<p class="kw">Từ khóa tìm kiếm: sửa phiếu nhập đã ghi sổ, điều chỉnh phiếu nhập, chứng từ điều chỉnh, đổi kho lưu, sửa số lượng thực nhận</p>
