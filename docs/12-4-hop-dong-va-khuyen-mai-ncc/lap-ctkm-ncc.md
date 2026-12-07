---
title: "Lập chương trình khuyến mãi đặt hàng"
description: "Hợp đồng và khuyến mại nhà cung cấp – Lập chương trình khuyến mãi đặt hàng"
---

# Lập chương trình khuyến mãi đặt hàng

<span class="doc-code">Hướng dẫn 12.4.6 · Hợp đồng và khuyến mại nhà cung cấp</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi nhà cung cấp công bố chính sách ưu đãi mua hàng cho một giai đoạn và bạn cần đưa lên hệ thống để ưu đãi được tự tính khi nhân viên lập đơn đặt hàng. |
| **Trước khi bắt đầu** | Bạn cần quyền sửa nhà cung cấp. Nhà cung cấp phải đã khai báo trong hệ thống, và các mặt hàng được ưu đãi phải đã gán cho nhà cung cấp đó. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1_Hn4wrDaaVqtAnpXi8PcP_9qmR_OE-jc/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1_Hn4wrDaaVqtAnpXi8PcP_9qmR_OE-jc/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Trên màn hình khuyến mãi, bấm **Thêm mới** ở góc trên bên phải.

    ![Nút Thêm mới ở góc trên bên phải màn hình khuyến mãi được khoanh](img/hd_28_nut_them_ctkm.png){ loading=lazy }

2. Màn hình **Thêm chương trình khuyến mãi** mở ra. Điền các trường theo bảng dưới đây.

    ![Màn hình Thêm chương trình khuyến mãi](img/hd_29_man_hinh_them_ctkm.png){ loading=lazy }

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Tên chương trình** | Có | Gõ tên dễ nhận biết theo đợt và nhà cung cấp. |
    | **Nhà cung cấp** | Có | Chọn nhà cung cấp ban hành chương trình. Phải chọn trước thì mới chọn được mã SKU trong các quy tắc. |
    | **Thời gian hiệu lực** | Có | Chọn ngày bắt đầu và ngày kết thúc của chương trình. |
    | **Giá trị đơn tối thiểu** | Không | Gõ giá trị đơn hàng tối thiểu để được hưởng ưu đãi. Để trống là không ràng buộc. |
    | **Số lượng đơn tối thiểu** | Không | Gõ số lượng tối thiểu của đơn để được hưởng ưu đãi. Để trống là không ràng buộc. |
    | **Ghi chú** | Không | Gõ ghi chú nội bộ về chương trình. |
    | **Hình thức** (dòng quy tắc) | Có | Chọn **Chiết khấu % toàn đơn**, **Giảm tiền toàn đơn**, **Mua X tặng Y**, **Giảm tiền cả dòng sản phẩm**, **Giảm tiền trên mỗi đơn vị sản phẩm**, **Chiết khấu % cả dòng sản phẩm** hoặc **Chiết khấu % trên mỗi đơn vị sản phẩm**. |
    | **Phạm vi** (dòng quy tắc) | Có | Chọn **Toàn đơn**, **Sản phẩm** hoặc **Ngành hàng**. |
    | **SKU / Ngành hàng** (dòng quy tắc) | Có điều kiện | Chọn mã SKU khi phạm vi là sản phẩm, chọn ngành hàng khi phạm vi là ngành hàng. Phạm vi toàn đơn thì ô này hiện chữ **Toàn đơn** và không nhập. |
    | **Điều kiện (SL / tiền)** (dòng quy tắc) | Không | Gõ số lượng tối thiểu và giá trị tối thiểu để quy tắc này có hiệu lực. |
    | **Ưu đãi** (dòng quy tắc) | Có | Nội dung ô đổi theo hình thức: gõ phần trăm với chiết khấu %, gõ số tiền với hai hình thức giảm tiền, gõ số lượng **Mua** và **Tặng** với hình thức mua X tặng Y. |

    *Bảng: Các trường của màn hình Thêm chương trình khuyến mãi*{ .tbl-cap }

3. Chọn **Nhà cung cấp** trước khi khai quy tắc — chưa chọn thì ô mã SKU trong quy tắc hiện chữ **Chọn NCC trước** và không mở được.

    ![Ô Nhà cung cấp trên màn hình thêm chương trình được khoanh](img/hd_30_chon_ncc_ctkm.png){ loading=lazy }

4. Bấm **Thêm quy tắc** để thêm một dòng ưu đãi vào bảng **Danh sách quy tắc ưu đãi**.

    ![Nút Thêm quy tắc được khoanh](img/hd_31_nut_them_quy_tac.png){ loading=lazy }

5. Chọn **Hình thức** và **Phạm vi** cho dòng vừa thêm, rồi điền mã SKU hoặc ngành hàng nếu phạm vi yêu cầu.

    ![Cột Hình thức và cột Phạm vi trên bảng quy tắc ưu đãi được khoanh](img/hd_32_hinh_thuc_pham_vi.png){ loading=lazy }

6. Điền cột **Điều kiện (SL / tiền)** và cột **Ưu đãi** cho từng quy tắc.

    ![Cột Điều kiện và cột Ưu đãi trên bảng quy tắc ưu đãi được khoanh](img/hd_33_dieu_kien_uu_dai.png){ loading=lazy }

7. Bấm **Lưu** ở cuối màn hình.

    ![Nút Lưu ở cuối màn hình thêm chương trình được khoanh](img/hd_34_nut_luu_ctkm.png){ loading=lazy }

## Kết quả

Chương trình xuất hiện trong danh sách ở trạng thái **Nháp**. Ưu đãi chưa được tính lên đơn đặt hàng cho tới khi bạn kích hoạt chương trình.

!!! warning "Lưu ý"

    Điều kiện có **hai tầng**. Tầng chương trình là **Giá trị đơn tối thiểu** và **Số lượng đơn tối thiểu**, áp cho cả chương trình. Tầng quy tắc là cột **Điều kiện (SL / tiền)** của từng dòng. Đơn phải thoả cả hai tầng thì quy tắc đó mới được áp.


!!! warning "Lưu ý"

    Mọi điều kiện và ưu đãi khai **trước VAT**: cột **Điều kiện (SL / tiền trước VAT)**, **Ưu đãi (trước VAT)** và ô **Giá trị đơn tối thiểu (trước VAT)**. Phần trăm được quy ra tiền trên giá trước thuế lúc áp vào đơn đặt hàng.


!!! warning "Lưu ý"

    Một SKU không được vừa hưởng chiết khấu % vừa giảm tiền trong cùng chương trình. Với **Mua X tặng Y**, hàng tặng Y có thể là SKU khác X; trên đơn đặt hàng dòng tặng lấy đúng sản phẩm và đơn vị tính của Y.


!!! warning "Lưu ý"

    Ô **Ưu đãi** đổi hình dạng theo **Hình thức** bạn chọn. Đổi hình thức sau khi đã nhập giá trị thì phải kiểm lại ô này — con số cũ có thể không còn nghĩa gì với hình thức mới.


!!! tip "Mẹo"

    Một chương trình chứa được nhiều quy tắc với hình thức khác nhau. Chính sách kiểu "mua trên 50 triệu chiết khấu 5%, riêng mặt hàng A mua 10 tặng 1" khai gọn thành hai dòng trong cùng một chương trình.


!!! tip "Mẹo"

    Lưu ở dạng nháp trước, đọc lại toàn bộ quy tắc rồi mới kích hoạt. Chương trình nháp không ảnh hưởng gì tới đơn đặt hàng đang lập.



---

<p class="kw">Từ khóa tìm kiếm: tạo ctkm ncc, khai chương trình ưu đãi mua hàng, mua x tặng y, chiết khấu toàn đơn, quy tắc ưu đãi</p>
