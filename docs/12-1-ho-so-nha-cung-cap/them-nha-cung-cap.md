---
title: "Thêm nhà cung cấp mới"
description: "Hồ sơ nhà cung cấp – Thêm nhà cung cấp mới"
---

# Thêm nhà cung cấp mới

<span class="doc-code">Hướng dẫn 12.1.3 · Hồ sơ nhà cung cấp</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi đơn vị bạn bắt đầu làm việc với một nhà cung cấp mới và cần khai báo hồ sơ để dùng cho đặt hàng, nhập hàng và theo dõi công nợ. |
| **Trước khi bắt đầu** | Bạn cần quyền thêm nhà cung cấp. Nhóm nhà cung cấp phải khai báo trước vì trường **Nhóm NCC** là bắt buộc — xem công việc [Quản lý nhóm nhà cung cấp](../12-1-ho-so-nha-cung-cap/quan-ly-nhom-ncc.md). Chuẩn bị sẵn: mã và tên nhà cung cấp, số điện thoại, địa bàn, tên và số điện thoại của người nhận đơn và người xử lý khiếu nại. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1-cY-olZyc_Gc76bVM9A1j0lCZ3iQZ3ce/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1-cY-olZyc_Gc76bVM9A1j0lCZ3iQZ3ce/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Trên màn hình danh sách, bấm **Thêm mới** ở góc trên bên phải.

    ![Nút Thêm mới ở góc trên bên phải màn hình danh sách được khoanh](img/hd_10_nut_them_moi.png){ loading=lazy }

2. Màn hình **Thêm nhà cung cấp** mở ra với bốn nhóm thông tin. Điền các trường theo bảng dưới đây.

    ![Màn hình Thêm nhà cung cấp với nhóm Thông tin cơ bản](img/hd_11_man_hinh_them.png){ loading=lazy }

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Mã Nhà cung cấp** | Có | Gõ mã do đơn vị bạn quy ước. Mã dùng để phân biệt và tra cứu nhà cung cấp. |
    | **Tên Nhà cung cấp** | Có | Gõ tên gọi thường dùng của nhà cung cấp. |
    | **Số điện thoại** | Có | Gõ số điện thoại liên hệ chính. Sai định dạng thì hệ thống báo **Số điện thoại không hợp lệ** và chặn lưu. |
    | **Tỉnh / Thành phố** | Có | Chọn từ danh mục hành chính. Gõ để tìm nhanh. |
    | **Phường / Xã** | Có | Chọn từ danh mục. Danh sách chỉ nạp sau khi bạn đã chọn tỉnh; đổi tỉnh thì ô này bị xoá trắng và phải chọn lại. |
    | **Nhóm NCC** | Có | Chọn một nhóm đã khai báo. Chưa có nhóm nào thì phải tạo nhóm trước mới lưu được hồ sơ. |
    | **Tên công ty** | Không | Gõ tên đầy đủ theo đăng ký kinh doanh, nếu khác tên thường dùng. |
    | **Mã số thuế** | Không | Gõ mã số thuế của nhà cung cấp. |
    | **Email** | Không | Gõ email liên hệ chung. |
    | **Địa chỉ cụ thể** | Không | Số nhà, đường của nhà cung cấp. |
    | **Ghi chú** | Không | Gõ ghi chú nội bộ về nhà cung cấp. |
    | **Tên người nhận đơn** | Có | Thuộc nhóm **Thông tin khi đặt hàng**. Gõ tên người của nhà cung cấp tiếp nhận đơn đặt hàng. |
    | **Số điện thoại** (nhóm đặt hàng) | Có | Số của người nhận đơn. Kiểm tra định dạng như số điện thoại chính. |
    | **Email** (nhóm đặt hàng) | Không | Có thể nhập **nhiều email**, nhấn Enter hoặc dấu phẩy sau mỗi email. Đơn đặt hàng gửi tới tất cả các địa chỉ. |
    | **Số lượng tối thiểu khi đặt hàng** | Không | Gõ số lượng ít nhất mà nhà cung cấp nhận đơn. Để trống thì hệ thống lưu là 0. |
    | **Giá trị tối thiểu khi đặt hàng (MOV)** | Không | Tổng tiền đơn đặt hàng (sau VAT, sau giảm giá, không tính hàng tặng) phải đạt mức này thì đơn mới lưu được. |
    | **Dung sai (%)** | Có | Gõ tỷ lệ chênh lệch số lượng chấp nhận được, từ 0 đến 100, tối đa hai chữ số thập phân. Mặc định 0. |
    | **Giảm thuế GTGT - hộ kinh doanh (%)** | Không | Chỉ khai khi nhà cung cấp là hộ kinh doanh được giảm thuế GTGT theo quy định, ví dụ tỷ lệ 1% × 20% = 0,2. Đơn đặt hàng lập sau khi khai sẽ tự trừ khoản giảm trên từng dòng. Để trống là **Không giảm**. |
    | **Tên người xử lí khiếu nại** | Có | Thuộc nhóm **Thông tin xử lí khiếu nại**. Gõ tên người của nhà cung cấp tiếp nhận khiếu nại hàng hoá. |
    | **Số điện thoại** (nhóm khiếu nại) | Có | Số của người xử lý khiếu nại. Kiểm tra định dạng như số điện thoại chính. |
    | **Email** (nhóm khiếu nại) | Không | Email của người xử lý khiếu nại. |
    | **Ngân hàng** | Không | Thuộc nhóm **Khai báo thông tin tài khoản ngân hàng**. Chọn từ danh mục ngân hàng; gõ tên hoặc tên viết tắt để tìm nhanh. |
    | **Số tài khoản** | Không | Gõ số tài khoản của nhà cung cấp. |
    | **Tên chủ tài khoản** | Không | Gõ tên chủ tài khoản đúng như đăng ký với ngân hàng. |
    | **Ngày cuối kỳ (mua đứt)** | Không | Ngày chốt kỳ đối soát hoá đơn mua đứt với nhà cung cấp. Chỉ hiện với người có quyền xem kỳ; chưa cấu hình thì có cảnh báo *Nhà cung cấp chưa cấu hình kỳ*. |

    *Bảng: Các trường của màn hình Thêm nhà cung cấp*{ .tbl-cap }

3. Cuộn xuống nhóm **Thông tin khi đặt hàng** và điền đầu mối nhận đơn cùng dung sai.

    ![Nhóm Thông tin khi đặt hàng trên màn hình Thêm nhà cung cấp](img/hd_12_nhom_dat_hang.png){ loading=lazy }

4. Điền nhóm **Thông tin xử lí khiếu nại** và nhóm **Khai báo thông tin tài khoản ngân hàng**.

    ![Nhóm Thông tin xử lí khiếu nại và nhóm tài khoản ngân hàng](img/hd_13_nhom_khieu_nai.png){ loading=lazy }

5. Nhà cung cấp mua đứt thì khai **Ngày cuối kỳ (mua đứt)** ở cuối màn hình.

6. Bấm **Xác nhận** ở cuối màn hình để lưu.

    ![Nút Xác nhận ở cuối màn hình Thêm nhà cung cấp được khoanh](img/hd_14_nut_xac_nhan.png){ loading=lazy }

!!! warning "Lưu ý"

    Chưa cấu hình **Ngày cuối kỳ (mua đứt)** thì hoá đơn mua đứt của nhà cung cấp **chưa duyệt đối soát được**. Khai kỳ ngay khi lập hồ sơ để kế toán không bị vướng cuối tháng.


## Kết quả

Hệ thống báo **Thêm thành công**, màn hình nhập liệu đóng lại và nhà cung cấp mới xuất hiện trong danh sách ở trạng thái **Đang hoạt động**.

!!! warning "Lưu ý"

    Nhà cung cấp có tới **ba số điện thoại khác nhau** trên cùng một màn hình: số liên hệ chính ở nhóm **Thông tin cơ bản**, số của người nhận đơn ở nhóm **Thông tin khi đặt hàng**, và số của người xử lý khiếu nại. Cả ba đều bắt buộc và đều bị kiểm tra định dạng, nên đừng bỏ qua hai nhóm dưới vì tưởng đã điền rồi.


!!! warning "Lưu ý"

    Trường **Dung sai (%)** là bắt buộc dù giá trị mặc định là 0. Nếu bạn xoá trắng ô này, hệ thống báo **Vui lòng nhập dung sai** và chặn lưu.


!!! warning "Lưu ý"

    Chọn lại **Tỉnh / Thành phố** sẽ xoá trắng ô **Phường / Xã** đang chọn. Sau khi đổi tỉnh, luôn chọn lại phường/xã trước khi bấm **Xác nhận**.


!!! tip "Mẹo"

    Bốn nhóm thông tin nằm trên cùng một màn hình cuộn dọc. Bấm **Xác nhận** mà thấy báo lỗi nhưng không thấy ô nào đỏ thì hãy cuộn lên đầu màn hình — ô lỗi thường nằm ở nhóm bạn chưa cuộn tới.



---

<p class="kw">Từ khóa tìm kiếm: thêm nhà cung cấp, khai báo ncc, tạo mới nhà cung cấp, nhập thông tin ncc, tài khoản ngân hàng ncc</p>
