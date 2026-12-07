---
title: "Ghi mã lô, serial và phân bổ lô nguyên liệu"
description: "Sản phẩm sản xuất – Ghi mã lô, serial và phân bổ lô nguyên liệu"
---

# Ghi mã lô, serial và phân bổ lô nguyên liệu

<span class="doc-code">Hướng dẫn 09.2 · Sản phẩm sản xuất</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Trong lúc lập phiếu sản xuất, sau khi đã chọn thành phẩm và nhập số lượng, để ghi mã lô cho hàng làm ra và chỉ rõ nguyên liệu sẽ lấy từ lô nào. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1aDIF38O4ZpWNgzB6VamamV5IAjEJse45/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1aDIF38O4ZpWNgzB6VamamV5IAjEJse45/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Trước khi bắt đầu

Bạn đang mở màn hình **Tạo phiếu sản xuất** và đã chọn ít nhất một sản phẩm chế biến — xem [Tạo phiếu sản xuất](../09-san-pham-san-xuat/tao-phieu-san-xuat.md). Nguyên liệu cần phân bổ phải còn lô tồn trong kho sản xuất.

Nút **Lô / serial** xuất hiện ở hai chỗ, làm hai việc khác nhau:

- Nút trên **thanh xám của thẻ sản phẩm** — ghi mã lô, serial cho **thành phẩm** sắp nhập kho.
- Nút ở **cuối mỗi dòng nguyên liệu** — chọn lô tồn sẽ bị trừ của **nguyên liệu** đó.

Màu chữ của nút cho biết tình trạng: **đỏ** là chưa nhập gì, **cam** là nhập chưa đủ, **xanh** là đã đủ.

## Các bước thực hiện


1. Bấm nút **Lô / serial** trên thanh xám của thẻ sản phẩm.

    ![Nút Lô / serial của thành phẩm](img/hd_12_nut_lo_serial_thanh_pham.png){ loading=lazy }

2. Màn hình **Lô / serial sản phẩm sản xuất** mở ra, hiện **Số lượng sản xuất** và **Đã phân bổ**. Mỗi lô là một khối **Lô 1**, **Lô 2**…; bấm **Thêm lô** để chia thành phẩm ra nhiều lô. Điền mỗi lô theo bảng dưới.

    ![Màn hình Lô / serial sản phẩm sản xuất](img/hd_13_man_hinh_lo_serial_thanh_pham.png){ loading=lazy }

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| Số lượng sản xuất / Đã phân bổ | — | Chỉ đọc. **Đã phân bổ** là tổng số lượng các lô; phải bằng **Số lượng sản xuất** mới xác nhận được. |
| Số lượng lô | Có | Số lượng thuộc lô này. |
| **Mã lô** | Có | Gõ mã, hoặc bấm biểu tượng **Tạo mã lô** để hệ thống sinh mã. Mã lô không được trùng giữa các lô của cùng thành phẩm. |
| **Ngày sản xuất** | Có | Chọn ngày. Phải **trước** hạn sử dụng. |
| **Hạn sử dụng** | Có | Chọn ngày. |
| **Serial** | Có với sản phẩm quản lý theo serial | Chỉ hiện với sản phẩm cần theo dõi từng chiếc. Ô **Serial của lô**: gõ từng mã rồi nhấn Enter, hoặc dán cả loạt ngăn cách bằng dấu phẩy hay khoảng trắng. Mỗi lô phải đủ serial bằng số lượng lô (nhân hệ số quy đổi); nhập chưa đủ thì không xác nhận được. |

*Bảng: Các trường của màn hình Lô / serial sản phẩm sản xuất*{ .tbl-cap }

3. Nhập số lượng, mã lô, ngày sản xuất, hạn sử dụng cho từng lô; thêm lô nếu thành phẩm làm ra thuộc nhiều lô.

    ![Ô Mã lô của thành phẩm](img/hd_14_nhap_ma_lo.png){ loading=lazy }

4. Bấm **Xác nhận** để đóng màn hình và giữ lại mã lô, serial vừa nhập.

    ![Nút Xác nhận trên màn hình lô, serial thành phẩm](img/hd_15_nut_xac_nhan_lo_thanh_pham.png){ loading=lazy }

5. Quay lại thẻ sản phẩm, bấm nút **Lô / serial** ở cuối dòng nguyên liệu cần phân bổ.

    ![Nút Lô / serial của một dòng nguyên liệu](img/hd_16_nut_lo_serial_nguyen_lieu.png){ loading=lazy }

6. Màn hình **Phân bổ lô tiêu hao** mở ra, hiện lượng cần phân bổ và một dòng lô đã điền sẵn theo nguyên tắc lô cũ trước.

    ![Màn hình Phân bổ lô tiêu hao](img/hd_17_man_hinh_phan_bo_lo.png){ loading=lazy }

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| Cần phân bổ / Cần chọn serial | — | Chỉ đọc; là lượng nguyên liệu phải lấy ra. Với hàng quản lý serial, con số này là **số serial** cần chọn. |
| **Mã lô** | Có | Chọn một lô còn tồn; danh sách ghi kèm tồn của từng lô và không cho chọn trùng lô đã dùng ở dòng khác. Chọn lô xong hệ thống tự điền lượng lấy từ lô đó. |
| **Serial** | Có với nguyên liệu quản lý theo serial | Chỉ hiện với nguyên liệu cần theo dõi từng chiếc, và chỉ bấm được sau khi đã chọn lô. Chọn đúng những serial thực sự đem ra dùng; serial đã chọn ở dòng lô khác không hiện lại. |
| Đã chọn / Tồn lô | — | Chỉ đọc; đối chiếu lượng lấy ở dòng này với tồn còn lại của lô. |

*Bảng: Các trường của màn hình Phân bổ lô tiêu hao*{ .tbl-cap }

7. Chọn lại **Mã lô** nếu muốn lấy từ lô khác với gợi ý của hệ thống.

    ![Ô Mã lô trên màn hình phân bổ](img/hd_18_chon_lo.png){ loading=lazy }

8. Một lô không đủ thì bấm **Thêm lô** để thêm dòng và chia lượng tiêu hao ra nhiều lô.

    ![Nút Thêm lô](img/hd_19_nut_them_lo.png){ loading=lazy }

9. Bấm **Xác nhận** khi dòng tổng kết ở góc dưới bên phải chuyển sang màu xanh.

    ![Nút Xác nhận trên màn hình phân bổ lô](img/hd_20_nut_xac_nhan_phan_bo.png){ loading=lazy }

10. Lặp lại bước 5 đến bước 9 cho từng nguyên liệu còn nút **Lô / serial** màu đỏ hoặc cam.

## Kết quả

Nút **Lô / serial** của thành phẩm và của mọi nguyên liệu đều chuyển sang màu xanh. Phiếu đã sẵn sàng để bấm **Lưu phiếu**.

!!! warning "Lưu ý"

    Nguyên liệu tính giá vốn theo **thực tế đích danh** **bắt buộc** phải phân bổ lô, và tổng lượng phân bổ phải **đúng bằng** lượng tiêu hao. Thiếu hoặc lệch thì lúc lưu phiếu hệ thống báo *Nguyên liệu … cần chọn lô tồn kho* hoặc *Tổng số lượng phân bổ theo lô … phải bằng số lượng tiêu hao* và không tạo phiếu.


!!! warning "Lưu ý"

    Số serial đếm theo **đơn vị gốc** của sản phẩm, không theo đơn vị ghi trong công thức. Nguyên liệu tính theo thùng mà mỗi thùng có 24 chai thì cần 1 thùng nghĩa là phải chọn 24 serial. Con số ở dòng *Cần* trên màn hình đã quy đổi sẵn, cứ chọn cho khớp con số đó.


!!! warning "Lưu ý"

    Hệ thống điền sẵn lô theo nguyên tắc **lô nhập trước dùng trước**. Đây chỉ là gợi ý — nếu thực tế bạn lấy hàng ở lô khác thì phải sửa lại, nếu không giá vốn thành phẩm sẽ tính theo lô không đúng.


!!! tip "Mẹo"

    Chưa bấm **Xác nhận** mà đóng màn hình thì mọi thứ vừa nhập bị bỏ. Nhập đến đâu xác nhận đến đó.


!!! warning "Lưu ý"

    Nút **Xác nhận** của màn hình lô thành phẩm chỉ bấm được khi tổng các lô bằng số lượng sản xuất, mỗi lô có mã lô không trùng, có ngày sản xuất trước hạn sử dụng và đủ serial (nếu có). Thiếu điều kiện nào, khi lưu phiếu hệ thống báo đúng điều kiện đó kèm tên thành phẩm, ví dụ *Thành phẩm "…": ngày sản xuất phải trước hạn sử dụng*.


!!! tip "Mẹo"

    Mã lô hệ thống sinh (biểu tượng **Tạo mã lô**) gồm ngày tháng năm kèm bốn ký tự ngẫu nhiên, đủ để không trùng nhau.



---

<p class="kw">Từ khóa tìm kiếm: mã lô sản xuất, serial thành phẩm, phân bổ lô tiêu hao, chọn lô nguyên liệu, thực tế đích danh</p>
