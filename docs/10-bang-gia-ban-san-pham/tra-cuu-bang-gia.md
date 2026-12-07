---
title: "Tra cứu, lọc danh sách bảng giá và xuất ra tệp Excel"
description: "Bảng giá bán sản phẩm – Tra cứu, lọc danh sách bảng giá và xuất ra tệp Excel"
---

# Tra cứu, lọc danh sách bảng giá và xuất ra tệp Excel

<span class="doc-code">Hướng dẫn 10.1 · Bảng giá bán sản phẩm</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bạn cần kiểm tra một bảng giá đã được lập chưa, xem bảng giá nào đang có hiệu lực tại một đơn vị, tìm các bảng giá còn chờ phê duyệt, hoặc lấy danh sách bảng giá ra tệp Excel để đối chiếu. |
| **Trước khi bắt đầu** | Bạn cần quyền xem bảng giá. Không cần chuẩn bị dữ liệu gì. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1rqD8Roa_HvwkSqC2dtqNqPQh9RcAEvma/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1rqD8Roa_HvwkSqC2dtqNqPQh9RcAEvma/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Sản phẩm** › **Bảng giá bán**.

    ![Đường vào chức năng: menu Sản phẩm rồi Bảng giá](img/hd_00_menu.png){ loading=lazy }

2. Nhập tên cần tìm vào ô **Nhập tên bảng giá**, hoặc chọn trạng thái ở ô **Trạng thái**.

    Hệ thống tự tìm ngay khi bạn ngừng gõ, không cần bấm nút nào.

    ![Ô tìm tên bảng giá và ô chọn Trạng thái được khoanh](img/hd_02_bo_loc.png){ loading=lazy }

3. Thu hẹp kết quả bằng các ô lọc còn lại: **Trạng thái phê duyệt**, **Trạng thái áp dụng**, **Phân loại bảng giá** (**Bảng giá theo khu vực** hoặc **Bảng giá theo khách hàng**), khoảng thời gian hiệu lực và **Phạm vi khu vực**.

    Ô **Phạm vi khu vực** mở ra màn hình chọn đơn vị trong cây tổ chức; chọn một đơn vị để lọc ra các bảng giá áp dụng cho đơn vị đó.

4. Chọn khoảng thời gian hiệu lực ở ô ngày. Ngày bắt đầu là bắt buộc, ngày kết thúc để trống nghĩa là không giới hạn.

    ![Ô chọn khoảng thời gian hiệu lực được khoanh](img/hd_03_pham_vi_ap_dung.png){ loading=lazy }

5. Xem kết quả trong bảng **Danh sách bảng giá**. Bấm vào **tên bảng giá** để mở chi tiết.

6. Cần lấy danh sách ra tệp thì bấm **Xuất Excel** ở góc trên bên phải.

    ![Nút Xuất Excel ở góc trên bên phải màn hình danh sách](img/hd_04_nut_xuat_excel.png){ loading=lazy }

7. Màn hình kết xuất mở ra và nhận đúng các điều kiện lọc bạn đang đặt. Gửi yêu cầu rồi tải tệp về khi tệp đã sẵn sàng.

    ![Màn hình kết xuất danh sách bảng giá ra tệp Excel](img/hd_05_man_xuat_excel.png){ loading=lazy }

!!! tip "Mẹo"

    Cột **Phân loại bảng giá** cho biết bảng giá áp theo khu vực hay theo khách hàng; cột **Giá gồm thuế** hiện **Bao gồm VAT** hoặc **Chưa bao gồm VAT** để bạn đọc đúng đơn giá.


## Kết quả

Danh sách hiển thị các bảng giá khớp điều kiện, kèm ba cột trạng thái và thời gian tạo. Không có bảng giá nào khớp thì bảng để trống. Với thao tác xuất Excel, bạn nhận được tệp chứa đúng các bảng giá đang hiển thị theo điều kiện lọc.

!!! warning "Lưu ý"

    Danh sách bạn thấy phụ thuộc **cấp đơn vị** của bạn. Người dùng cấp Tổng công ty thấy toàn bộ bảng giá trong hệ thống. Người dùng cấp tỉnh, xã, điểm bán **chỉ thấy bảng giá do đơn vị mình lập** — tìm không thấy một bảng giá không có nghĩa là nó chưa được lập, có thể nó thuộc đơn vị khác.


!!! warning "Lưu ý"

    Chọn khoảng thời gian mà ngày kết thúc nhỏ hơn ngày bắt đầu thì hệ thống báo *"Ngày kết thúc lọc không được nhỏ hơn ngày bắt đầu lọc."* và **không trả về kết quả nào** — danh sách trống lúc này là do điều kiện lọc sai, không phải do không có dữ liệu.


!!! tip "Mẹo"

    Ở cột **Thời gian hiệu lực**, bảng giá nào có khung giờ áp dụng sẽ hiện thêm một biểu tượng đồng hồ. Đưa chuột vào biểu tượng đó để xem khung giờ áp dụng hằng ngày mà không phải mở chi tiết.


!!! tip "Mẹo"

    Cần soát các bảng giá còn chờ duyệt thì đặt ô **Trạng thái phê duyệt** thành **Chờ phê duyệt** — danh sách còn lại đúng những bảng giá cần bạn hoặc cấp trên xử lý.


!!! warning "Lưu ý"

    Bảng giá do đơn vị khác lập vẫn hiện các biểu tượng ở cột **Thao tác**, nhưng bấm vào hệ thống sẽ từ chối vì bạn không thuộc đơn vị đã lập. Chỉ đơn vị lập bảng giá mới sửa, xoá và đổi trạng thái được.



---

<p class="kw">Từ khóa tìm kiếm: tra cứu bảng giá, tìm bảng giá, lọc bảng giá, xuất excel bảng giá, danh sách bảng giá</p>
