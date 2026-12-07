---
title: "Tải tệp mẫu và chuẩn bị dữ liệu tồn đầu kỳ"
description: "Tồn kho đầu kỳ – Tải tệp mẫu và chuẩn bị dữ liệu tồn đầu kỳ"
---

# Tải tệp mẫu và chuẩn bị dữ liệu tồn đầu kỳ

<span class="doc-code">Hướng dẫn 04.2.1 · Tồn kho đầu kỳ</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Trước khi khai báo tồn đầu kỳ, khi bạn cần lấy đúng tệp mẫu và biết mỗi cột phải điền gì. |
| **Trước khi bắt đầu** | Bạn cần quyền tạo phiếu nhập kho và một máy tính mở được tệp Excel. Chuẩn bị sẵn kết quả kiểm kê thực tế của kho: mã sản phẩm, số lượng, giá vốn, và mã lô nếu hàng quản lý theo lô. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1edNHsqgl8mgBbbsnNncEVAZLFGp8jD_x/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1edNHsqgl8mgBbbsnNncEVAZLFGp8jD_x/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Ở màn hình **Nhập tồn kho đầu kỳ**, bấm **Khai báo tồn đầu kỳ** ở góc trên bên phải.

    ![Nút Khai báo tồn đầu kỳ](img/hd_02_nut_khai_bao.png){ loading=lazy }

2. Ở mục **1. Tải file mẫu**, bấm **Tải mẫu excel** rồi mở tệp vừa tải về.

    ![Màn hình khai báo với mục Tải file mẫu](img/hd_03_man_hinh_khai_bao.png){ loading=lazy }

3. Điền dữ liệu vào tệp theo các cột sau.

| Cột trong tệp Excel | Bắt buộc | Cách nhập |
|---|---|---|
| **Mã điểm bán / kho** | Không | Bỏ trống thì khai cho điểm bán đang chọn. Điền mã điểm bán để khai nhiều điểm bán trong cùng một tệp. |
| **SKU** | Có | Mã sản phẩm; hệ thống đối chiếu theo mã này. |
| **Tên SP** | Không | Chỉ để bạn dễ đọc, hệ thống không dùng để đối chiếu. |
| **Tên biến thể** | Không | Ghi rõ khi sản phẩm có nhiều phân loại. |
| **Đơn vị** | Có | Đơn vị tính của số lượng khai báo. |
| **Mã lô** | Có với hàng tính giá vốn theo nhập trước xuất trước hoặc thực tế đích danh | Hàng tính giá bình quân hoặc giá tiêu chuẩn bỏ trống thì hệ thống tự sinh mã lô. |
| **Serial** | Có với hàng đích danh yêu cầu serial | Mỗi serial cách nhau bằng dấu phẩy; số serial phải bằng số lượng quy về đơn vị chính. |
| **Số lượng** | Có | Số lớn hơn 0. |
| **Giá vốn** | Có | Số không âm; là giá trị một đơn vị hàng, không phải tổng tiền. Hệ thống lưu và hiển thị giá vốn tới **6 chữ số lẻ**, nên giá chia lẻ từ hoá đơn vẫn giữ đúng. |
| **Ghi chú** | Không | Ghi thêm cho dòng, ví dụ vị trí kệ. |
| **Hạn sử dụng** | Không | Định dạng ngày/tháng/năm, ví dụ 31/12/2026. |

*Bảng: Các cột của tệp Excel tồn kho đầu kỳ*{ .tbl-cap }

4. Lưu tệp lại và giữ nguyên định dạng `.xlsx` hoặc `.xls`.

    ![Vùng nạp tệp Excel đã điền](img/hd_04_vung_nap_tep.png){ loading=lazy }

## Kết quả

Bạn có một tệp Excel điền đủ dữ liệu, đúng cột của tệp mẫu, sẵn sàng để nạp lên hệ thống theo công việc *Khai báo tồn đầu kỳ từ tệp Excel*.

!!! warning "Lưu ý"

    Viết hạn sử dụng dưới dạng chữ mà cả ngày và tháng đều nhỏ hơn 13 (ví dụ 03/05/2027), hoặc năm chỉ có hai chữ số, thì hệ thống hiểu theo thứ tự **ngày/tháng/năm** và gắn cảnh báo cho dòng đó. Cách chắc chắn nhất là định dạng ô đó thành ô ngày trong Excel.


!!! warning "Lưu ý"

    Cột **Giá vốn** là giá của **một đơn vị**. Điền tổng giá trị của cả lô vào đây là giá vốn bị thổi lên gấp nhiều lần, và mọi báo cáo lãi lỗ sau đó đều sai mà không có thông báo nào.


!!! tip "Mẹo"

    Mỗi điểm bán chỉ khai báo tồn đầu kỳ một lần, nên hãy soát tệp cùng người kiểm kê trước khi nạp — sửa sau khi đã ghi nhận phải dùng tới nghiệp vụ kiểm kho hoặc chứng từ điều chỉnh.



---

<p class="kw">Từ khóa tìm kiếm: tải mẫu excel tồn đầu kỳ, file mẫu tồn kho ban đầu, chuẩn bị dữ liệu tồn đầu kỳ</p>
