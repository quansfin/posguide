---
title: "Lập chương trình khuyến mại theo sản phẩm"
description: "Khuyến mại – Lập chương trình khuyến mại theo sản phẩm"
---

# Lập chương trình khuyến mại theo sản phẩm

<span class="doc-code">Hướng dẫn 11.4 · Khuyến mại</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi ưu đãi gắn với **mặt hàng cụ thể** — giảm giá bán một sản phẩm, mua 2 tặng 1, hoặc mua sản phẩm A thì được mua sản phẩm B với giá thấp. Dùng cả khi đối tượng là combo hoặc cả một ngành hàng. |
| **Trước khi bắt đầu** | Bạn cần quyền tạo chương trình. Sản phẩm, combo và danh mục phải đã được khai báo trong phân hệ **Sản phẩm**. Xác định trước: mua từ bao nhiêu thì được ưu đãi, ưu đãi là gì, và áp cho sản phẩm nào. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1qwZumFnXWZM1FnIOkeAR0yPzhXR0_G63/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1qwZumFnXWZM1FnIOkeAR0yPzhXR0_G63/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Trên màn hình **Quản lý chương trình khuyến mại**, bấm **Thêm mới chương trình**, rồi khai thẻ **Thông tin chung** như ở công việc [Lập chương trình khuyến mại theo đơn hàng](../11-khuyen-mai/tao-ctkm-theo-don-hang.md) — các trường tên, điều kiện, đối tượng, thời gian giống hệt nhau.

2. Xuống khối **Phân loại khuyến mại**, bấm thẻ **Theo sản phẩm** (thẻ này được chọn sẵn).

    ![Hai thẻ phân loại: Theo sản phẩm và Theo đơn hàng](img/hd_09_phan_loai_khuyen_mai.png){ loading=lazy }

3. Chọn **Hình thức khuyến mại**: **Giảm giá bán**, **Tặng kèm sản phẩm khác** hoặc **Được mua sản phẩm bất kỳ giá thấp**.

    ![Ba lựa chọn của Hình thức khuyến mại được khoanh](img/hd_11_theo_san_pham.png){ loading=lazy }

Các trường của khối **Điều kiện n** — khối này có ở cả ba hình thức:

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Mua từ** | Có | Nhập số lượng tối thiểu, từ 0,01 trở lên, tối đa hai chữ số thập phân. |
| Ô chọn loại đối tượng (bên phải **Mua từ**) | Không | Chọn **Sản phẩm**, **Combo sản phẩm** hoặc **Sản phẩm trong danh mục**. Mặc định **Sản phẩm**. Quyết định trường bên cạnh là ô tìm sản phẩm hay cây danh mục. |
| **Sản phẩm áp dụng** | Có, khi loại đối tượng là **Sản phẩm** hoặc **Combo sản phẩm** | Tìm theo tên rồi chọn trong danh sách gợi ý. Danh sách hiện tên, mã sản phẩm, mã vạch và đơn vị tính; cuộn xuống cuối để tải thêm. |
| **Danh mục áp dụng** | Có, khi loại đối tượng là **Sản phẩm trong danh mục** | Chọn trong cây danh mục. Có ô chọn loại danh mục để đổi giữa danh mục sản phẩm và danh mục combo. |
| **Được giảm giá cho mỗi sản phẩm** | Có, với hình thức **Giảm giá bán** | Nhập số tiền hoặc phần trăm; chọn đơn vị **VND** hoặc **%** ngay cạnh ô. Phần trăm không vượt quá 100. |
| **Được tặng kèm** | Có, với hình thức **Tặng kèm sản phẩm khác** | Chọn **Sản phẩm** hoặc **Sản phẩm trong danh mục**, rồi thêm từng dòng vào bảng quà tặng và nhập **Số lượng**. |
| **Được mua** | Có, với hình thức **Được mua sản phẩm bất kỳ giá thấp** | Chọn **Sản phẩm bất kỳ giá thấp** hoặc lựa chọn theo danh mục, rồi thêm dòng và nhập mức **Giảm giá** cho từng dòng. |
| **Tích điểm sản phẩm** | Không | Ô tích trong khối **Tùy chọn áp dụng**. Được tích sẵn. |
| **Áp dụng cho lô hàng xả kho** | Không | Ô tích trong khối **Tùy chọn áp dụng**. |

*Bảng: Các trường của khối Điều kiện trong khuyến mại theo sản phẩm*{ .tbl-cap }

4. Nhập **Mua từ**, rồi chọn loại đối tượng ở ô bên cạnh. Chọn **Combo sản phẩm** nếu điều kiện là một combo, chọn **Sản phẩm trong danh mục** nếu áp cho cả ngành hàng.

    ![Ô chọn loại đối tượng của khối Điều kiện được khoanh](img/hd_11d_loai_doi_tuong_dieu_kien.png){ loading=lazy }

5. Chọn mặt hàng ở trường **Sản phẩm áp dụng** (hoặc chọn danh mục ở **Danh mục áp dụng**).

6. Khai phần ưu đãi tương ứng với hình thức đã chọn ở bước 3:

    - **Giảm giá bán** — nhập **Được giảm giá cho mỗi sản phẩm** rồi chọn **VND** hay **%**.
    - **Tặng kèm sản phẩm khác** — chọn loại ở **Được tặng kèm**, thêm mặt hàng vào bảng và nhập số lượng.

      ![Khối cấu hình của hình thức Tặng kèm sản phẩm khác](img/hd_11b_tang_kem.png){ loading=lazy }

    - **Được mua sản phẩm bất kỳ giá thấp** — chọn loại ở **Được mua**, thêm mặt hàng và nhập mức giảm giá.

      ![Khối cấu hình của hình thức Được mua sản phẩm bất kỳ giá thấp](img/hd_11c_mua_gia_thap.png){ loading=lazy }

7. Cần nhiều mức ưu đãi khác nhau thì bấm **+ Thêm điều kiện khuyến mại** ở cuối khối để thêm **Điều kiện 2**, **Điều kiện 3** và khai tương tự.

8. Chuyển sang thẻ **Phạm vi áp dụng**, chọn cấp ở mục **Áp dụng cho** rồi tích các đơn vị.

    ![Ba lựa chọn của mục Áp dụng cho được khoanh](img/hd_13_chon_cap_ap_dung.png){ loading=lazy }

9. Bấm **Lưu** ở góc trên bên phải, hoặc **Lưu nháp** nếu chưa khai xong.

    ![Ba nút Hủy, Lưu nháp và Lưu ở góc trên bên phải](img/hd_14_nut_luu.png){ loading=lazy }

## Kết quả

Hệ thống báo *"Thêm thành công"* và đưa bạn về màn hình danh sách. Cột **Loại khuyến mại** hiển thị **Theo sản phẩm** hoặc **Theo danh mục** tuỳ loại đối tượng bạn đã chọn ở các khối điều kiện.

!!! warning "Lưu ý"

    Đổi một khối sang **Sản phẩm trong danh mục** thì hệ thống **tự chuyển toàn bộ các khối điều kiện còn lại sang cùng loại danh mục** và báo *"Đã đồng bộ loại điều kiện cho tất cả. Vui lòng kiểm tra lại."*, đồng thời xoá các lựa chọn không còn phù hợp. Ngược lại, **Sản phẩm** và **Combo sản phẩm** dùng xen kẽ giữa các khối được. Chốt trước là dùng danh mục hay dùng sản phẩm, tránh phải chọn lại từ đầu.


!!! warning "Lưu ý"

    Đổi **loại đối tượng** hoặc **loại danh mục** của một khối sẽ **xoá lựa chọn đang có ở khối đó**. Việc này không có hộp thoại hỏi lại.


!!! warning "Lưu ý"

    Hai khối điều kiện **không được trỏ tới cùng một mặt hàng với cùng số lượng** — hệ thống báo *"Không được trùng sản phẩm/danh mục và số lượng trong điều kiện"* và không cho lưu. Muốn nhiều mức ưu đãi cho cùng sản phẩm thì đặt **Mua từ** khác nhau, ví dụ mua từ 2 và mua từ 5.


!!! warning "Lưu ý"

    Thêm một mặt hàng đã có trong bảng quà tặng hoặc bảng mua kèm thì hệ thống báo *"Sản phẩm đã có trong bảng"* và **không thêm dòng mới** — cần đổi số lượng thì sửa ngay dòng đang có.


!!! tip "Mẹo"

    Combo được chọn như một sản phẩm bình thường: mọi chỗ chọn được sản phẩm đều chọn được combo, chỉ cần đổi ô loại đối tượng sang **Combo sản phẩm**. Dòng combo được gắn nhãn **Combo** trong bảng để bạn phân biệt với sản phẩm thường.


!!! tip "Mẹo"

    Với hình thức **Tặng kèm** và **Được mua giá thấp**, trường **Thứ tự được trừ của chương trình** ở thẻ **Thông tin chung** bị vô hiệu — hai hình thức này không tính trên số tiền còn lại của đơn nên không cần thứ tự ưu tiên.



---

<p class="kw">Từ khóa tìm kiếm: khuyến mại theo sản phẩm, giảm giá bán, tặng kèm sản phẩm, mua giá thấp, khuyến mại combo, khuyến mại theo danh mục</p>
