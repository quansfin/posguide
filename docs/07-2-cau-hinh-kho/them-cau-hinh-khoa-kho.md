---
title: "Thêm một cấu hình khoá kho"
description: "Cấu hình kho – Thêm một cấu hình khoá kho"
---

# Thêm một cấu hình khoá kho

<span class="doc-code">Hướng dẫn 07.2.1 · Cấu hình kho</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần chặn phát sinh giao dịch kho với một nhóm hàng hoặc một số sản phẩm cụ thể — chẳng hạn nhà cung cấp thông báo thu hồi lô hàng, một ngành hàng đang rà soát hạn sử dụng, hoặc một điểm bán đang kiểm kho nên phải dừng mọi nhập xuất. |
| **Trước khi bắt đầu** | Danh mục ngành hàng, danh mục sản phẩm và mô hình tổ chức phải được khai báo trước. Nên xác định sẵn ba việc: khoá ở những đơn vị nào, khoá theo ngành hàng hay theo từng sản phẩm, và lý do khoá. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1SVgJGmqbwiqEnLyF-ukBtanRQwK82d9j/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1SVgJGmqbwiqEnLyF-ukBtanRQwK82d9j/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Cấu hình** rồi chọn nhóm **Khoá kho** trong danh sách bên trái.

2. Xem bảng **Danh sách cấu hình khoá kho** để biết hệ thống đang khoá những gì. Chưa có cấu hình nào thì bảng hiển thị *"Chưa có cấu hình khoá kho nào"*.

3. Bấm **Thêm cấu hình khoá kho** ở góc trên bên phải bảng.

    ![Nút Thêm cấu hình khoá kho ở góc trên bên phải bảng danh sách](img/hd_01_danh_sach_khoa_kho.png){ loading=lazy }

    Màn hình **Thêm cấu hình khoá kho** mở ra, chia làm ba thẻ. Các trường như sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Phạm vi áp dụng** (thẻ 1) | Có | Bộ chọn đơn vị ba cột. Phải chọn ít nhất một đơn vị, nếu không hệ thống báo *"Vui lòng chọn ít nhất một phạm vi khu vực"*. |
    | **Hình thức khoá** (thẻ 2) | Có | Chọn **Theo danh mục** hoặc **Theo SKU**. Mặc định là **Theo danh mục**. Lựa chọn này quyết định phần khai báo bên dưới. |
    | **Loại hàng hoá** | Có điều kiện | Chỉ hiện khi khoá **Theo danh mục**. Chọn **Sản phẩm** hoặc **Combo**. Đổi giá trị này sẽ **xoá sạch** các danh mục đã tích chọn. |
    | **Tìm kiếm danh mục** | Không | Chỉ hiện khi khoá **Theo danh mục**. Gõ tên để lọc cây danh mục bên dưới. |
    | **Kiểu chọn danh mục** | Không | Chỉ hiện khi khoá **Theo danh mục**. **Lọc theo cây danh mục** (mặc định): tích một ngành hàng là tích luôn mọi ngành con. **Lọc chính xác danh mục**: chỉ tích đúng ngành hàng bạn bấm, ngành con giữ nguyên. |
    | **Cây danh mục** | Không | Chỉ hiện khi khoá **Theo danh mục**. Tích chọn từng ngành hàng, hoặc tích **Chọn tất cả**. Không tích danh mục nào nghĩa là khoá **toàn bộ** hàng hoá trong phạm vi. |
    | **Tìm mã SKU hoặc tên sản phẩm** | Không | Chỉ hiện khi khoá **Theo SKU**. Ô chọn bên trái cho phép đổi tiêu chí tìm; gõ vào ô bên phải rồi chọn sản phẩm để thêm vào danh sách. |
    | **Danh sách sản phẩm đã chọn** | Không | Chỉ hiện khi khoá **Theo SKU**. Gồm số thứ tự, tên sản phẩm, mã SKU và nút xoá từng dòng. Chưa chọn thì hiển thị *"Chưa chọn sản phẩm nào"*. |
    | **Lý do khoá kho** (thẻ 3) | Không | Gõ lý do; nội dung này hiển thị lại ở cột **Lý do** trên bảng danh sách. |

    *Bảng: Các trường của màn hình Thêm cấu hình khoá kho*{ .tbl-cap }

4. Ở thẻ **Phạm vi áp dụng**, tích chọn các đơn vị chịu khoá.

    ![Thẻ Phạm vi áp dụng với bộ chọn đơn vị được khoanh](img/hd_02_khoa_kho_pham_vi.png){ loading=lazy }

5. Chuyển sang thẻ **Danh mục / SKU**. Chọn **Theo danh mục** rồi gõ vào ô **Tìm kiếm danh mục** để tìm ngành hàng cần khoá, sau đó tích chọn trên cây danh mục.

    ![Nút chọn Theo danh mục và ô Tìm kiếm danh mục được khoanh](img/hd_03_khoa_kho_danh_muc.png){ loading=lazy }

6. Muốn khoá theo từng sản phẩm thì chọn **Theo SKU** rồi gõ vào ô **Tìm mã SKU hoặc tên sản phẩm** và chọn sản phẩm để thêm vào bảng bên dưới.

    ![Nút chọn Theo SKU và ô Tìm mã SKU hoặc tên sản phẩm được khoanh](img/hd_04_khoa_kho_sku.png){ loading=lazy }

7. Chuyển sang thẻ **Thông tin khác**, nhập nội dung vào ô **Lý do khoá kho**, rồi bấm **Áp dụng khoá kho**.

    ![Ô Lý do khoá kho và nút Áp dụng khoá kho được khoanh](img/hd_05_khoa_kho_ly_do.png){ loading=lazy }

## Kết quả

Hệ thống báo *"Áp dụng khoá kho thành công"*, đóng màn hình khai báo và làm mới bảng danh sách. Cấu hình mới xuất hiện thành một dòng với đối tượng khoá, phạm vi áp dụng và lý do vừa nhập. Từ lúc này, ngành hàng hoặc sản phẩm đã chọn không phát sinh được giao dịch kho tại các đơn vị trong phạm vi, cho tới khi cấu hình bị bỏ khoá.

!!! warning "Lưu ý"

    **Không tích danh mục nào và không chọn sản phẩm nào nghĩa là khoá TOÀN BỘ hàng hoá** trong phạm vi đã chọn — không phải là "chưa khai báo gì nên không khoá gì". Đây là chỗ dễ gây hậu quả lớn nhất: chọn nhầm cả tỉnh rồi bấm áp dụng là toàn tỉnh dừng nhập xuất kho.


!!! warning "Lưu ý"

    Đổi ô **Loại hàng hoá** từ **Sản phẩm** sang **Combo** hoặc ngược lại thì hệ thống **xoá sạch** các danh mục bạn đã tích chọn trước đó. Chọn loại hàng hoá trước, tích danh mục sau.


!!! warning "Lưu ý"

    Ba thẻ khai báo được lưu **một lần** khi bạn bấm **Áp dụng khoá kho**. Đóng màn hình giữa chừng là mất toàn bộ lựa chọn đang nhập dở, không có bản nháp.


!!! tip "Mẹo"

    Luôn ghi **Lý do khoá kho** thật cụ thể, kèm số hiệu văn bản nếu có. Cột **Lý do** trên bảng danh sách là chỗ duy nhất người khác biết vì sao hàng đang bị khoá và khi nào được bỏ khoá.



---

<p class="kw">Từ khóa tìm kiếm: khoá kho, chặn giao dịch kho, khoá ngành hàng, khoá sản phẩm, khoá SKU</p>
