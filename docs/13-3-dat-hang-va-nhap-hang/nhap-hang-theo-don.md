---
title: "Nhập hàng theo đơn đặt hàng, nhiều đợt"
description: "Đặt hàng và nhập hàng – Nhập hàng theo đơn đặt hàng, nhiều đợt"
---

# Nhập hàng theo đơn đặt hàng, nhiều đợt

<span class="doc-code">Hướng dẫn 13.3.4 · Đặt hàng và nhập hàng</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi nhà cung cấp giao hàng và bạn cần ghi nhận số thực nhận vào kho, kể cả khi họ giao thành nhiều lần. |
| **Trước khi bắt đầu** | Đơn phải ở trạng thái **NCC xác nhận** hoặc **Giao một phần**, và bạn phải thuộc đơn vị nhận hàng. Cần quyền thêm phiếu nhập kho. Chuẩn bị sẵn số hoá đơn hoặc chứng từ của nhà cung cấp, và thông tin lô của từng mặt hàng. |
| **Ai thực hiện** | [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1B3FJJ7JzS8Sq2jlhS2XwfuMRRmF3SjR6/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1B3FJJ7JzS8Sq2jlhS2XwfuMRRmF3SjR6/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Mở màn hình chi tiết đơn đặt hàng rồi bấm **Nhập kho** ở cuối màn hình.

    ![Nút Nhập kho ở cuối màn hình chi tiết được khoanh](img/hd_29_nut_nhap_kho.png){ loading=lazy }

    Màn hình **Phiếu nhập kho** mở ra, đã điền sẵn dữ liệu từ đơn đặt hàng, với các trường sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Điểm bán / kho** | Có | Chỉ hiện với người dùng cấp trên điểm bán. Mở từ đơn đặt hàng thì khoá theo kho nhận hàng của đơn |
    | **Mã hoá đơn / chứng từ** | Có | Số hoá đơn hoặc chứng từ của nhà cung cấp cho đợt giao này. Bỏ trống báo "Nhập mã hoá đơn / chứng từ" |
    | **Thời gian tạo phiếu** | Có | Mặc định là thời điểm hiện tại, định dạng giờ:phút ngày/tháng/năm |
    | **Nhập từ** | Có | Mở từ đơn đặt hàng thì cố định là **NCC** và không sửa được |
    | **Nhà cung cấp** | Có | Điền sẵn theo đơn đặt hàng, không sửa được |
    | **Người nhập** | Có | Nhân viên chịu trách nhiệm nhập kho; mặc định là người đang đăng nhập |
    | **Mã phiếu đặt hàng** | Không | Mở từ đơn đặt hàng thì điền sẵn và khoá. Lập phiếu nhập trực tiếp thì gõ mã rồi bấm **Tải** để lấy dữ liệu đơn |
    | **Ghi chú** | Không | Gõ tự do |
    | **Chứng từ** | Không | Bấm **Chứng từ đính kèm** để tải hoá đơn, biên bản giao nhận; số tệp đã đính hiện ngay trên nút |
    | **SL nhập kho** | Có | Sửa trên từng dòng của bảng **Thông tin sản phẩm**; điền sẵn bằng phần còn thiếu của đơn |
    | **Mức giá**, **Giảm giá** | Theo dòng | Điền sẵn theo đơn đặt hàng; giảm giá không nhỏ hơn 0 |
    | **Serial / Lô** | Có | Bấm **Nhập lô / serial** trên từng dòng để khai mã lô, ngày sản xuất, hạn sử dụng và serial |

    *Bảng: Các trường của màn hình Phiếu nhập kho theo đơn đặt hàng*{ .tbl-cap }

2. Nhập **Mã hoá đơn / chứng từ** của đợt giao này.

    ![Ô Mã hoá đơn / chứng từ được khoanh](img/hd_30_ma_hoa_don.png){ loading=lazy }

3. Sửa **SL nhập kho** của từng dòng cho đúng số thực nhận. Cột **SL đặt hàng** và **SL đã nhập trước đó** đặt cạnh bên để bạn đối chiếu.

    ![Cột SL nhập kho của bảng Thông tin sản phẩm được khoanh](img/hd_31_sl_nhap_kho.png){ loading=lazy }

4. Bấm **Nhập lô / serial** trên từng dòng để khai lô.

    ![Nút Nhập lô / serial trên một dòng sản phẩm được khoanh](img/hd_32_nut_nhap_lo.png){ loading=lazy }

5. Trong màn hình **Nhập lô hàng**, nhập **Mã lô** hoặc bấm biểu tượng làm mới ở cuối ô để hệ thống sinh mã, chọn **Ngày sản xuất** và **Hạn sử dụng**, nhập **SL** của lô. Một đợt gồm nhiều lô sản xuất thì bấm **Thêm lô** rồi khai tiếp.

    ![Màn hình Nhập lô hàng với các ô Mã lô, Ngày sản xuất, Hạn sử dụng và SL](img/hd_33_man_hinh_nhap_lo.png){ loading=lazy }

6. Đối chiếu hai chỉ số **SL cần phân bổ** và **Đã phân bổ** ở đầu màn hình, rồi bấm **Lưu**.

    ![Hai chỉ số SL cần phân bổ, Đã phân bổ và nút Lưu được khoanh](img/hd_34_phan_bo_lo.png){ loading=lazy }

7. Bấm **Nhập kho** ở cuối màn hình phiếu để ghi nhận, hoặc bấm **Tạo phiếu nháp** nếu chưa muốn cộng tồn kho ngay.

    ![Nút Tạo phiếu nháp và nút Nhập kho ở cuối màn hình được khoanh](img/hd_35_nut_nhap_kho_cuoi.png){ loading=lazy }

8. Nhập ít hơn số nhà cung cấp đã xác nhận thì màn hình **Nhập kho thiếu so với số đã xác nhận** mở ra, liệt kê từng mặt hàng còn thiếu. Chọn **Tạo đơn giao sau (kết thúc phiếu này)** hoặc **Để sau — tiếp tục nhập vào phiếu này**.

    ![Màn hình Nhập kho thiếu so với số đã xác nhận và hai nút chọn cách xử lý](img/hd_36_nhap_thieu.png){ loading=lazy }

## Kết quả

Hệ thống báo nhập kho thành công. Cột **Đã nhập kho** trên màn hình chi tiết đơn cộng thêm số vừa nhận. Nhận chưa đủ thì phiếu mang nhãn **Giao một phần** và nút **Nhập kho** vẫn mở cho đợt sau; nhận đủ thì phiếu chuyển sang **Đã giao** và nút **Nhập kho** biến mất.

!!! warning "Lưu ý"

    Chọn **Tạo đơn giao sau** là thao tác **không quay lại được**: phần còn thiếu chuyển sang một đơn đặt hàng mới, đơn gốc chuyển sang **Đã đóng** và không nhập thêm được nữa. Còn định nhận nốt vào đơn cũ thì chọn **Để sau**.


!!! warning "Lưu ý"

    Số thực nhận được phép lớn hơn số đã xác nhận nhưng chỉ trong **dung sai khai cho từng nhà cung cấp**. Vượt trần thì hệ thống báo **Vượt quá dung sai cho phép** kèm tỷ lệ và số tối đa, đồng thời tự kéo số lượng về đúng mức tối đa. Nhà cung cấp không khai dung sai thì coi như không được nhận thừa. Trần này tính trên **tổng luỹ kế của mọi đợt**, nên đợt sau chỉ còn phần chưa dùng hết.


!!! warning "Lưu ý"

    Mỗi đợt nhập là **một phiếu nhập kho riêng với chứng từ riêng**. Khai lô cho từng đợt, đừng dùng lại mã lô của đợt trước nếu hàng thuộc lô sản xuất khác — hạn sử dụng được ghi nhận theo từng lô và dùng cho cảnh báo hàng sắp hết hạn về sau.


!!! warning "Lưu ý"

    Ở các đợt sau, ô **SL nhập kho** được điền sẵn bằng phần còn thiếu, số **Hàng tặng** đã trừ phần đã nhận ở các đợt trước, và phần chiết khấu chỉ còn lại phần chưa dùng. Đừng cộng lại bằng tay.


!!! warning "Lưu ý"

    Một đơn đặt hàng gắn **nhiều** phiếu đề xuất thì hệ thống **không tự chia** số thực nhận về từng phiếu — bạn phải tự phân bổ. Chỉ khi đơn gắn đúng một phiếu đề xuất thì số lượng và trạng thái phiếu đề xuất mới được cập nhật tự động.


!!! tip "Mẹo"

    Nút **Nhập lô / serial** đổi màu cảnh báo khi dòng chưa khai đủ thông tin lô. Quét một lượt các nút còn đỏ trước khi bấm **Nhập kho** sẽ nhanh hơn là bấm rồi đọc danh sách lỗi.



---

<p class="kw">Từ khóa tìm kiếm: nhập kho theo đơn đặt hàng, nhập nhiều đợt, đơn giao sau, nhập lô serial, dung sai</p>
