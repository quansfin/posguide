---
title: "Khai báo tồn đầu kỳ từ tệp Excel"
description: "Tồn kho đầu kỳ – Khai báo tồn đầu kỳ từ tệp Excel"
---

# Khai báo tồn đầu kỳ từ tệp Excel

<span class="doc-code">Hướng dẫn 04.2.2 · Tồn kho đầu kỳ</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi điểm bán bắt đầu dùng hệ thống và cần đưa toàn bộ số hàng đang có trong kho vào sổ sách, kèm giá vốn ban đầu. |
| **Trước khi bắt đầu** | Bạn cần quyền tạo phiếu nhập kho và tệp Excel đã điền theo công việc *Tải tệp mẫu và chuẩn bị dữ liệu tồn đầu kỳ*. Điểm bán chưa từng khai báo tồn đầu kỳ — mỗi điểm bán chỉ khai được một lần. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/10_FrPrlqf4sLcZ4UzTp23ulsZV3TnwGT/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/10_FrPrlqf4sLcZ4UzTp23ulsZV3TnwGT/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Ở màn hình **Nhập tồn kho đầu kỳ**, bấm **Khai báo tồn đầu kỳ**.

    ![Nút Khai báo tồn đầu kỳ](img/hd_02_nut_khai_bao.png){ loading=lazy }

2. Kéo tệp Excel đã điền vào vùng **Kéo thả file Excel hoặc bấm để chọn** ở mục **2. Upload file đã điền**.

    ![Vùng nạp tệp Excel đã điền](img/hd_04_vung_nap_tep.png){ loading=lazy }

3. Chờ hệ thống đọc tệp. Trong lúc chạy, màn hình hiện vòng tiến trình cùng dòng *Đang xử lý file Excel…* và số dòng đã xử lý. Không đóng màn hình này.

4. Khi hệ thống báo *Đã xử lý xong file. Vui lòng kiểm tra danh sách.*, đọc năm ô tổng hợp ở đầu bảng: **Tổng dòng**, **Hợp lệ**, **Lỗi**, **Tổng SL**, **Tổng giá trị**.

    ![Bảng xem trước dữ liệu khai báo tồn kho đầu kỳ](img/hd_05_xem_truoc.png){ loading=lazy }

5. Soát từng dòng trong bảng **Xem trước dữ liệu khai báo tồn kho đầu kỳ**. Ý nghĩa các cột như sau.

| Cột | Ý nghĩa |
|---|---|
| **Dòng** | Số thứ tự dòng trong tệp Excel, dùng để tìm lại trong tệp gốc. |
| **Điểm bán / kho** | Nơi hàng được ghi vào; hiện **Mặc định** khi bạn bỏ trống cột mã điểm bán. |
| **Tên sản phẩm** | Sản phẩm hệ thống đối chiếu được theo mã. |
| **Đơn vị**, **Mã lô**, **Hạn sử dụng**, **Serial** | Thông tin lô và serial của dòng. |
| **Số lượng**, **Giá vốn**, **Thành tiền** | Số lượng và giá trị khai báo. |
| **Trạng thái** | **Hợp lệ**, **Cảnh báo** hoặc **Lỗi**. |
| **Ghi chú** | Lý do lỗi hoặc cảnh báo của dòng. |

*Bảng: Các cột trên bảng xem trước dữ liệu tồn đầu kỳ*{ .tbl-cap }

6. Sửa dòng sai: bấm biểu tượng bút chì ở cuối dòng, chỉnh lại số lượng, giá vốn, mã lô hoặc hạn sử dụng rồi lưu.

    ![Sửa một dòng trong bản xem trước](img/hd_06_sua_dong.png){ loading=lazy }

7. Xoá dòng không cần khai: bấm biểu tượng thùng rác ở cuối dòng rồi xác nhận.

8. Nhập nội dung vào ô **Ghi chú phiếu nhập**, ví dụ *Tồn kho đầu kỳ tháng 5/2026*.

    ![Ô ghi chú phiếu nhập](img/hd_07_ghi_chu_phieu.png){ loading=lazy }

9. Bấm **Tạo phiếu nhập kho đầu kỳ** ở góc dưới bên phải, rồi xác nhận.

    ![Nút Tạo phiếu nhập kho đầu kỳ](img/hd_08_nut_tao_phieu.png){ loading=lazy }

## Kết quả

Hệ thống hiện dấu tích xanh cùng dòng *Đã tạo phiếu nhập tồn đầu kỳ thành công*. Lượt khai báo chuyển sang trạng thái **Đã xác nhận**, tồn kho và giá vốn của các sản phẩm vừa khai đã được cập nhật, và phiếu nhập tương ứng xuất hiện trong danh sách **Xuất nhập kho**.

!!! warning "Lưu ý"

    Nút **Tạo phiếu nhập kho đầu kỳ** chỉ bấm được khi **không còn dòng nào ở trạng thái Lỗi** và có ít nhất một dòng hợp lệ. Còn dòng lỗi thì phải sửa hoặc xoá hết, không có cách bỏ qua.


!!! warning "Lưu ý"

    Sản phẩm đã có tồn trong kho vẫn khai báo được, nhưng hệ thống gắn **Cảnh báo** và số lượng sẽ được **cộng dồn** vào tồn hiện có. Nạp lại cùng một tệp hai lần là tồn bị gấp đôi.


!!! warning "Lưu ý"

    Bấm **Tải lên file excel mới** sẽ **huỷ bản xem trước hiện tại** cùng mọi chỉnh sửa bạn vừa làm trên các dòng. Chỉ dùng khi muốn thay hẳn bằng tệp khác.


!!! tip "Mẹo"

    Với các dòng bị cảnh báo về hạn sử dụng, xem cột **Ghi chú** để biết hệ thống đã hiểu thành ngày nào, rồi sửa ngay tại bảng bằng biểu tượng bút chì — không cần sửa tệp và nạp lại.



---

<p class="kw">Từ khóa tìm kiếm: khai báo tồn đầu kỳ, nhập tồn kho ban đầu, tạo phiếu nhập tồn đầu kỳ, tồn đầu kỳ</p>
