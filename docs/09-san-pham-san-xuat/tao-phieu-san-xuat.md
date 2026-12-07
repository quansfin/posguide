---
title: "Tạo phiếu sản xuất"
description: "Sản phẩm sản xuất – Tạo phiếu sản xuất"
---

# Tạo phiếu sản xuất

<span class="doc-code">Hướng dẫn 09.1 · Sản phẩm sản xuất</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bạn chuẩn bị chế biến hoặc đóng gói một sản phẩm từ nguyên liệu đang có trong kho — pha trà sữa, làm bánh mì, gói combo quà tặng — và cần ghi nhận việc đó vào hệ thống. |
| **Trước khi bắt đầu** | Bạn cần quyền tạo phiếu sản xuất. Sản phẩm cần làm phải được đánh dấu là **sản phẩm chế biến** và **đã khai báo công thức nguyên liệu** ở danh mục sản phẩm; chưa có công thức thì hệ thống không tính được tiêu hao và không lưu được phiếu. Nguyên liệu phải còn đủ tồn trong kho sản xuất. Người ở cấp trên điểm bán phải chọn điểm bán và kho trước. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/142TDG7HV9OZhmfWoPaBJv_txHvePhYoN/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/142TDG7HV9OZhmfWoPaBJv_txHvePhYoN/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Kho hàng** › **Sản xuất sản phẩm**.

    ![Màn hình Sản xuất sản phẩm](img/hd_01_man_hinh_san_xuat.png){ loading=lazy }

2. Bấm **Tạo phiếu sản xuất** ở góc trên bên phải.

    ![Nút Tạo phiếu sản xuất](img/hd_04_nut_tao_phieu.png){ loading=lazy }

3. Màn hình **Tạo phiếu sản xuất** mở ra. Điền các trường theo bảng dưới.

    ![Màn hình Tạo phiếu sản xuất](img/hd_05_man_hinh_tao_phieu.png){ loading=lazy }

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Kho sản xuất** | Có | Chọn kho sẽ trừ nguyên liệu và nhập thành phẩm. Người ở cấp điểm bán chỉ chọn kho; hệ thống điền sẵn kho mặc định của điểm bán. |
| **Điểm bán / kho sản xuất** | Có | Thay cho **Kho sản xuất** khi bạn ở cấp Bưu điện xã, tỉnh hoặc Tổng công ty: chọn điểm bán rồi chọn kho của điểm bán đó. Đổi điểm bán hoặc kho thì danh sách thành phẩm đã chọn bị xoá hết, phải chọn lại. |
| **Ghi chú** | Không | Diễn giải cho phiếu, gõ tự do. Nên ghi lý do hoặc ca sản xuất để dễ tra lại sau. |
| **Thêm sản phẩm chế biến** | Có | Ô tìm kiếm thành phẩm. Chỉ hiện sau khi đã chọn xong kho. Tìm theo **Tên SP**, **SKU** hoặc **Barcode**; chỉ ra kết quả là sản phẩm chế biến. |
| **Số lượng** | Có | Số thành phẩm cần làm, nhập trên thẻ của từng sản phẩm. Mặc định là 1; phải lớn hơn 0 thì phiếu mới nhận dòng đó. |
| **Lô / serial** (thành phẩm) | Theo sản phẩm | Mã lô và serial của hàng làm ra — xem [Ghi mã lô, serial và phân bổ lô nguyên liệu](../09-san-pham-san-xuat/nhap-lo-serial.md). |
| **Lô / serial** (nguyên liệu) | Theo sản phẩm | Lô tồn sẽ bị trừ cho từng nguyên liệu — xem [Ghi mã lô, serial và phân bổ lô nguyên liệu](../09-san-pham-san-xuat/nhap-lo-serial.md). |

*Bảng: Các trường của màn hình Tạo phiếu sản xuất*{ .tbl-cap }

4. Bấm vào ô **Tìm sản phẩm chế biến theo tên / SKU / barcode**, rồi chọn sản phẩm và phân loại cần làm trong danh sách hiện ra.

    ![Ô tìm sản phẩm chế biến](img/hd_07_tim_san_pham.png){ loading=lazy }

5. Hệ thống thêm một thẻ cho sản phẩm vừa chọn, bên dưới là danh sách **Nguyên liệu tiêu hao** lấy theo công thức.

    ![Thẻ sản phẩm và nguyên liệu tiêu hao](img/hd_08_the_san_pham.png){ loading=lazy }

6. Nhập **Số lượng** cần sản xuất trên thẻ sản phẩm. Mỗi lần đổi số lượng, hệ thống tính lại toàn bộ lượng nguyên liệu tiêu hao.

    ![Ô Số lượng trên thẻ sản phẩm](img/hd_09_nhap_so_luong.png){ loading=lazy }

7. Đối chiếu từng dòng nguyên liệu: hệ thống hiện **Cần** *(lượng tiêu hao)* và **Tồn** *(lượng đang có trong kho)*, kèm nhãn **Đủ** màu xanh hoặc **Thiếu** màu đỏ. Dòng thiếu tồn được tô nền đỏ nhạt.

    ![Cảnh báo nguyên liệu không đủ tồn](img/hd_11_canh_bao_thieu_ton.png){ loading=lazy }

8. Ghi mã lô và serial cho thành phẩm cũng như cho nguyên liệu bằng nút **Lô / serial** — xem [Ghi mã lô, serial và phân bổ lô nguyên liệu](../09-san-pham-san-xuat/nhap-lo-serial.md).

9. Bấm **Lưu phiếu** ở góc dưới bên phải.

    ![Nút Lưu phiếu](img/hd_10_nut_luu_phieu.png){ loading=lazy }

## Kết quả

Hệ thống báo *Tạo phiếu sản xuất thành công*, đóng màn hình và thêm phiếu mới vào danh sách ở trạng thái **Nháp**, kèm tổng giá vốn ước tính. Tồn kho **chưa** thay đổi ở bước này — nguyên liệu chỉ bị trừ khi bạn xác nhận phiếu, xem [Xác nhận sản xuất](../09-san-pham-san-xuat/xac-nhan-san-xuat.md).

!!! warning "Lưu ý"

    Còn một nguyên liệu nào **Thiếu** thì nút **Lưu phiếu** bị khoá và màn hình hiện dòng chữ đỏ *Có nguyên liệu không đủ tồn — không thể lưu phiếu*. Hãy giảm số lượng sản xuất, nhập bổ sung nguyên liệu, hoặc bỏ sản phẩm đó khỏi phiếu bằng nút thùng rác trên thẻ.


!!! warning "Lưu ý"

    Lượng nguyên liệu là do hệ thống tính theo công thức, bạn **không sửa được**. Muốn đổi định lượng thì phải sửa công thức ở danh mục sản phẩm, rồi lập lại phiếu.


!!! warning "Lưu ý"

    Thẻ sản phẩm hiện dòng *Chưa có công thức nguyên liệu* nghĩa là sản phẩm đó chưa được khai báo công thức. Cứ để nguyên rồi bấm lưu thì hệ thống báo lỗi *Sản phẩm chưa khai báo công thức nguyên liệu* và không tạo phiếu.


!!! warning "Lưu ý"

    Đổi điểm bán hoặc đổi kho sau khi đã chọn thành phẩm sẽ **xoá sạch** mọi sản phẩm, lô và serial đã nhập trên phiếu. Hãy chốt kho trước rồi mới chọn hàng.


!!! tip "Mẹo"

    Tổng giá vốn hiện trên danh sách lúc phiếu còn **Nháp** chỉ là số **ước tính** theo giá vốn tồn hiện tại. Con số chính thức được tính lại tại thời điểm bạn xác nhận phiếu, nên hai số có thể lệch nhau.


!!! tip "Mẹo"

    Một phiếu chứa được nhiều thành phẩm. Cả ca sản xuất nhiều món trong cùng một kho thì nên gộp vào một phiếu thay vì lập nhiều phiếu lẻ.



---

<p class="kw">Từ khóa tìm kiếm: tạo phiếu sản xuất, lập phiếu sản xuất, sản xuất sản phẩm chế biến, pha chế, đóng gói combo</p>
