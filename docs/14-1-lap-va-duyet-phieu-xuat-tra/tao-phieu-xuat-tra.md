---
title: "Lập phiếu xuất trả nhà cung cấp"
description: "Lập và duyệt phiếu xuất trả – Lập phiếu xuất trả nhà cung cấp"
---

# Lập phiếu xuất trả nhà cung cấp

<span class="doc-code">Hướng dẫn 14.1.1 · Lập và duyệt phiếu xuất trả</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi điểm bán có hàng cần trả lại nhà cung cấp — hàng bán chậm, hàng lỗi hoặc lý do khác — và bạn phải lập chứng từ đề nghị trả để cấp trên duyệt. |
| **Trước khi bắt đầu** | Bạn đăng nhập ở cấp điểm bán, hoặc ở cấp tỉnh / Tổng công ty khi trả hàng từ kho tỉnh / kho tổng (khi đó chỉ lập được theo phiếu nhập kho). Hàng cần trả phải còn trong kho của điểm bán bạn. Nếu trả theo phiếu nhập kho thì cần có sẵn mã phiếu nhập hoặc phiếu chuyển kho đã đưa số hàng đó về kho. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1oi0qPmzlZW65FLFqEm79ivNtuNLFjyRC/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1oi0qPmzlZW65FLFqEm79ivNtuNLFjyRC/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Kho hàng** › **Xuất trả NCC**, rồi bấm **Tạo phiếu trả** ở góc trên bên phải.

    ![Nút Tạo phiếu trả ở góc trên bên phải màn hình danh sách được khoanh](img/hd_03_nut_tao_phieu.png){ loading=lazy }

    Màn hình **Tạo phiếu xuất trả nhà cung cấp** mở ra với các trường sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Theo phiếu nhập kho** / **Theo SKU / Mã lô / Serial** | Có | Hai nút chọn nguồn hàng, luôn chọn sẵn **Theo phiếu nhập kho**. Chọn nguồn nào thì các ô bên dưới đổi theo nguồn đó |
    | **Mã phiếu nhập / chuyển kho** | Có | Chỉ hiện khi nguồn là **Theo phiếu nhập kho**. Gõ mã phiếu rồi bấm **Tìm**; hệ thống nạp toàn bộ sản phẩm và lô còn tồn của phiếu đó |
    | **Thêm sản phẩm theo SKU** | Không | Chỉ hiện khi nguồn là **Theo SKU / Mã lô / Serial**. Gõ mã hoặc tên hàng rồi chọn; chọn được nhiều mặt hàng một lượt |
    | **Mã lô hàng** | Không | Chỉ hiện khi nguồn là **Theo SKU / Mã lô / Serial**. Gõ mã lô rồi bấm **Tìm** để thêm sản phẩm của lô đó |
    | **Nhập / quét serial** | Không | Chỉ hiện khi nguồn là **Theo SKU / Mã lô / Serial**. Quét hoặc gõ serial rồi bấm **Tìm** để thêm đúng sản phẩm mang serial đó |
    | **Kho trả** | Có | Kho xuất hàng trả. |
    | **Lý do trả hàng** | Có | Chọn **Lỗi kỹ thuật**, **Hư hỏng bao bì**, **Cận/hết hạn sử dụng**, **Tồn chậm luân chuyển (theo thoả thuận thu hồi)** hoặc **Lý do khác**. Bỏ trống báo "Chọn lý do trả hàng" |
    | **Nội dung lý do** | Có | Chỉ hiện khi **Lý do trả hàng** là **Lý do khác**. Gõ tự do; bỏ trống báo "Nhập lý do trả hàng" |
    | **Nhà cung cấp nhận trả** | Có điều kiện | Bắt buộc khi trả hàng **có quản lý lô** ở điểm bán và khi trả từ kho tỉnh / kho tổng. Hàng **không quản lý lô** ở điểm bán thì ô bị khoá: Kinh doanh Tỉnh chọn nhà cung cấp và giá trả sau khi xã duyệt |
    | **Đính kèm biên bản / ảnh hàng** | Không | Bấm **Chọn tệp** để đính kèm biên bản hoặc ảnh hàng hỏng |
    | **ĐVT trả** | Có | Cột trong bảng **Danh sách sản phẩm trả**. Chọn đơn vị tính muốn trả; hàng có serial bị khoá về đơn vị nhỏ nhất |
    | **SL trả** | Có | Cột trong bảng. Số lượng đề nghị trả, không vượt quá **SL khả dụng** |
    | **Lô** | Có | Cột trong bảng. Chọn lô cần trả; hàng nhiều lô thì nhập số lượng cho từng lô |
    | **Serial** | Có với hàng serial | Cột trong bảng. Chọn hoặc quét đúng số serial bằng **SL trả** |

    *Bảng: Các trường của màn hình Tạo phiếu xuất trả nhà cung cấp*{ .tbl-cap }

2. Chọn nguồn hàng bằng một trong hai nút **Theo phiếu nhập kho** hoặc **Theo SKU / Mã lô / Serial**.

    ![Hai nút chọn nguồn hàng ở đầu màn hình tạo phiếu được khoanh](img/hd_04_chon_nguon_hang.png){ loading=lazy }

3. Với nguồn **Theo phiếu nhập kho**: gõ mã phiếu vào ô **Mã phiếu nhập / chuyển kho** rồi bấm **Tìm**.

    ![Ô Mã phiếu nhập / chuyển kho và nút Tìm được khoanh](img/hd_05_ma_phieu_nhap.png){ loading=lazy }

    Hệ thống nạp sản phẩm của phiếu vào bảng **Danh sách sản phẩm trả**, kèm **SL phiếu**, **SL khả dụng** và mã lô còn tồn.

    ![Bảng Danh sách sản phẩm trả sau khi tìm theo mã phiếu nhập](img/hd_06_bang_san_pham.png){ loading=lazy }

4. Nhập **SL trả** cho từng dòng hàng bạn muốn trả. Dòng nào không trả thì để nguyên số 0.

    ![Ô SL trả của dòng hàng đầu tiên được khoanh](img/hd_07_o_sl_tra.png){ loading=lazy }

5. Chọn **Lô** cần trả, và với hàng quản lý serial thì chọn hoặc quét đủ số **Serial** bằng **SL trả**.

6. Chọn **Lý do trả hàng** (chọn **Lý do khác** thì gõ thêm **Nội dung lý do**), chọn **Nhà cung cấp nhận trả** nếu ô này mở, và đính kèm biên bản nếu có.

    ![Ô Lý do trả hàng được khoanh](img/hd_08_ly_do_tra_hang.png){ loading=lazy }

7. Bấm **Lưu nháp** để giữ phiếu lại làm tiếp sau, hoặc bấm **Tạo phiếu (chờ duyệt)** để nộp phiếu ngay.

    ![Hai nút Lưu nháp và Tạo phiếu (chờ duyệt) ở cuối màn hình được khoanh](img/hd_09_nut_luu.png){ loading=lazy }

## Kết quả

Hệ thống báo **Đã tạo phiếu xuất trả — chờ duyệt** và quay về màn hình danh sách. Phiếu mới xuất hiện ở đầu danh sách với nhãn **Chờ duyệt**, hoặc nhãn **Nháp** nếu bạn chọn **Lưu nháp**.

![Màn hình danh sách với phiếu vừa lập ở đầu bảng](img/hd_01_man_hinh_danh_sach.png){ loading=lazy }

!!! warning "Lưu ý"

    Hàng **chưa bị trừ tồn** khi lập hay duyệt phiếu — hệ thống chỉ **giữ chỗ** số hàng đã duyệt, và trừ tồn thật lúc **xuất kho trả nhà cung cấp**. Trong lúc chờ, số hàng đó không bán được nữa.


!!! warning "Lưu ý"

    Phiếu ở điểm bán vừa có hàng quản lý lô vừa có hàng không quản lý lô thì khi lưu, hệ thống **tách thành hai phiếu**: một phiếu trả theo lô (bạn chọn nhà cung cấp) và một phiếu không theo lô (Kinh doanh Tỉnh chọn nhà cung cấp, giá).


!!! warning "Lưu ý"

    Hàng trả theo lô hoặc theo phiếu nhập lấy giá mua hiện hành của phiếu nhập nguồn (gồm các lần điều chỉnh); ô giá chỉ sửa được khi nguồn có nhiều đơn giá khác nhau. Hàng không quản lý lô ở điểm bán do Kinh doanh Tỉnh định giá trả.


!!! warning "Lưu ý"

    Với hàng quản lý serial, số serial khai báo phải **bằng đúng** số lượng trả. Thiếu hoặc thừa đều bị chặn kèm thông báo "Sản phẩm quản lý serial: số serial phải bằng số lượng".


!!! warning "Lưu ý"

    Hàng đã nhập kho quá số ngày được phép trả theo hợp đồng nhà cung cấp sẽ bị chặn **lúc nộp phiếu**, không phải lúc nhập số lượng. Gặp thông báo "Sản phẩm đã quá thời hạn trả hàng theo hợp đồng" thì bỏ dòng hàng đó ra khỏi phiếu.


!!! tip "Mẹo"

    Thêm sản phẩm theo mã lô trong khi mặt hàng đó đã có trong danh sách ở dạng trả theo serial thì hệ thống hỏi cách xử lý bằng ba lựa chọn: **Giữ theo serial hiện tại** giữ nguyên serial đã quét và bỏ mã lô vừa tìm; **Áp dụng theo lô** chuyển sang chọn serial theo lô và bỏ serial đã quét; **Áp dụng cả 2** giữ cả hai. Đọc kỹ trước khi bấm — chọn nhầm là mất số serial đã quét công phu.


!!! tip "Mẹo"

    Chưa khai xong sản phẩm vẫn **Lưu nháp** được. Phiếu nháp không bị kiểm tra tồn kho nên bạn cứ lưu lại rồi làm tiếp sau.



---

<p class="kw">Từ khóa tìm kiếm: tạo phiếu xuất trả, trả hàng nhà cung cấp, phiếu trả hàng, xuất trả ncc, lập phiếu trả</p>
