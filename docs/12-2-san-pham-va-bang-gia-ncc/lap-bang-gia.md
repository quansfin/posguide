---
title: "Lập bảng giá nhà cung cấp"
description: "Sản phẩm và bảng giá nhà cung cấp – Lập bảng giá nhà cung cấp"
---

# Lập bảng giá nhà cung cấp

<span class="doc-code">Hướng dẫn 12.2.5 · Sản phẩm và bảng giá nhà cung cấp</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi nhà cung cấp gửi báo giá mới cho kỳ tới, hoặc khi giá hiện tại sắp hết hạn và bạn cần chuẩn bị bảng giá thay thế. |
| **Trước khi bắt đầu** | Bạn cần quyền thêm, sửa bảng giá nhà cung cấp. Nhà cung cấp phải **đã có hợp đồng còn hiệu lực** vì trường **Hợp đồng nhà cung cấp** là bắt buộc; chưa có thì phải khai hợp đồng trước. Các mặt hàng cần khai giá cũng phải đã được gán cho nhà cung cấp — xem công việc [Gán thêm mặt hàng cho nhà cung cấp](../12-2-san-pham-va-bang-gia-ncc/gan-san-pham-cho-ncc.md). |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1bzrkn9apsP24FtVXVqOClrxk8RPZm8jb/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1bzrkn9apsP24FtVXVqOClrxk8RPZm8jb/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Trên màn hình bảng giá, bấm **Tạo bảng giá** ở góc trên bên phải.

    ![Nút Tạo bảng giá ở góc trên bên phải được khoanh](img/hd_20_nut_tao_bang_gia.png){ loading=lazy }

2. Màn hình **Tạo bảng giá mới** mở ra ở thẻ **Thông tin bảng giá**. Điền các trường theo bảng dưới đây.

    ![Màn hình Tạo bảng giá mới ở thẻ Thông tin bảng giá](img/hd_21_man_hinh_tao_bang_gia.png){ loading=lazy }

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Tên bảng giá** | Có | Gõ tên dễ nhận biết theo kỳ và nhà cung cấp, ví dụ *Bảng giá Q2/2026 - NCC ABC*. |
    | **Thời gian hiệu lực** | Có | Chọn ngày bắt đầu và ngày kết thúc. Để trống ngày kết thúc nghĩa là vô thời hạn. |
    | **Hợp đồng nhà cung cấp** | Có | Chọn một hợp đồng còn hiệu lực của nhà cung cấp. Nhà cung cấp chưa có hợp đồng thì ô này bị khoá kèm chú thích **Nhà cung cấp chưa có hợp đồng hiệu lực**. |
    | **Ghi chú** | Không | Gõ ghi chú nội bộ về bảng giá này. |
    | **SKU** (dòng mặt hàng) | Có | Gõ mã SKU của mặt hàng cần khai giá. Mã phải thuộc danh sách mặt hàng của nhà cung cấp. |
    | **Loại giá** (dòng mặt hàng) | Có | Chọn **Giá gốc** hoặc **Khuyến mại**. Mặc định là **Giá gốc**. |
    | **SL áp dụng (từ)** (dòng mặt hàng) | Không | Gõ số lượng tối thiểu để mức giá có hiệu lực. Để trống thì dòng hiện nhãn **Mọi SL**. |
    | **Giá nhập trước VAT** (dòng mặt hàng) | Có | Gõ đơn giá **chưa gồm thuế** — đây là **giá nguồn** của bảng giá, nhận tới 6 chữ số lẻ. |
    | **VAT (%)** (dòng mặt hàng) | Không | Gõ thuế suất áp cho mặt hàng. |
    | **Giá nhập sau VAT** (dòng mặt hàng) | — | Chỉ đọc. Hệ thống tự tính từ giá trước VAT và thuế suất. |
    | **Mô tả** (dòng mặt hàng) | Không | Gõ diễn giải mức giá, ví dụ *Mua 10 tặng 1*. |
    | **Chứng từ đính kèm** | Không | Kéo thả hoặc bấm để tải lên tệp báo giá, công văn của nhà cung cấp làm căn cứ cho bảng giá này. |

    *Bảng: Các trường của màn hình Tạo bảng giá mới*{ .tbl-cap }

3. Bấm **Thêm dòng** để khai từng mặt hàng thủ công, rồi điền mã SKU và đơn giá cho dòng vừa thêm.

    ![Nút Thêm dòng phía trên bảng mặt hàng được khoanh](img/hd_22_nut_them_dong.png){ loading=lazy }

4. Khai nhiều mặt hàng cùng lúc thì bấm **Tải file mẫu** để lấy tệp Excel đúng cấu trúc, điền dữ liệu vào tệp, rồi bấm **Import Excel** và chọn tệp đó.

    ![Nút Tải file mẫu và nút Import Excel được khoanh](img/hd_23_import_excel_gia.png){ loading=lazy }

5. Chuyển sang thẻ **Phạm vi áp dụng** và chọn các đơn vị được dùng bảng giá này.

    ![Thẻ Phạm vi áp dụng trên màn hình tạo bảng giá được khoanh](img/hd_24_the_pham_vi.png){ loading=lazy }

6. Bấm **Lưu nháp** ở cuối màn hình.

    ![Nút Lưu nháp ở cuối màn hình tạo bảng giá được khoanh](img/hd_25_nut_luu_nhap.png){ loading=lazy }

## Kết quả

Bảng giá xuất hiện trong danh sách ở trạng thái **Nháp**, chưa có tác dụng với đơn đặt hàng cho tới khi bạn ban hành.

!!! warning "Lưu ý"

    **Phạm vi áp dụng là bắt buộc.** Bảng giá không chọn phạm vi thì không đơn vị nào nhìn thấy giá, dù bạn đã ban hành. Thẻ này có dấu sao đỏ ngay trên tên thẻ — đừng lưu khi chưa vào thẻ đó.


!!! warning "Lưu ý"

    Người dùng cấp tỉnh chỉ chọn được các xã và điểm bán **trong tỉnh mình**. Chọn ra ngoài tỉnh thì hệ thống từ chối khi lưu.


!!! warning "Lưu ý"

    **Giá nhập trước VAT là giá gốc** của bảng giá; ô **Giá nhập sau VAT** chỉ để xem. Nhà cung cấp báo giá đã gồm thuế thì tự chia ra giá trước thuế rồi nhập. Đơn đặt hàng, phiếu nhập và đối soát hoá đơn đều tính tiền từ giá trước VAT này.


!!! warning "Lưu ý"

    Tệp Excel mẫu khai cột **Giá nhập trước VAT**. Tệp cũ dùng cột **Giá nhập sau VAT** vẫn nhập được — hệ thống tự suy ngược ra giá trước thuế. Dòng có giá nhập bằng 0 sẽ được cảnh báo để bạn kiểm lại.


!!! tip "Mẹo"

    Một mặt hàng khai được nhiều dòng với **Loại giá** khác nhau và **SL áp dụng (từ)** khác nhau — đó là cách thể hiện giá bậc thang và giá khuyến mại trong cùng một bảng.


!!! tip "Mẹo"

    Bảng giá lưu nháp sửa lại thoải mái. Cứ lưu nháp sớm để không mất công nhập lại nếu phải dừng giữa chừng.



---

<p class="kw">Từ khóa tìm kiếm: tạo bảng giá ncc, lập bảng giá nhà cung cấp, nhập giá từ excel, phạm vi áp dụng bảng giá, lưu nháp bảng giá</p>
