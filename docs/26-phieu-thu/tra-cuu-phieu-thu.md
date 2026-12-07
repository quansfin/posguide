---
title: "Tra cứu, lọc, in và xuất danh sách phiếu thu"
description: "Phiếu thu – Tra cứu, lọc, in và xuất danh sách phiếu thu"
---

# Tra cứu, lọc, in và xuất danh sách phiếu thu

<span class="doc-code">Hướng dẫn 26.1 · Phiếu thu</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần kiểm tra một khoản tiền đã được lập phiếu chưa, xem hôm nay điểm bán thu được bao nhiêu, tìm lại phiếu thu của một khách hàng hay một nhà cung cấp, in lại phiếu cho khách, hoặc lấy danh sách ra tệp Excel để đối chiếu. |
| **Trước khi bắt đầu** | Bạn cần quyền xem thông tin thu chi tại điểm bán. Nếu bạn ở cấp xã, tỉnh hoặc Tổng công ty, chọn đơn vị hoặc điểm bán cần xem ở ô chọn đơn vị trên đầu trang; danh sách, chi tiết, bản in và tệp Excel đều theo đơn vị đang chọn. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1Nm7xrAf24k1s8TyUa0kPO2WBcIsZ3CNw/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1Nm7xrAf24k1s8TyUa0kPO2WBcIsZ3CNw/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Tài chính** › **Phiếu thu**. Hệ thống hiển thị các phiếu thu **trong ngày hôm nay**, sắp xếp theo thời gian tạo giảm dần.

2. Gõ mã phiếu vào ô **Tìm kiếm theo mã** rồi bấm phím Enter, chọn giá trị ở ô **Chọn nguồn thu**, hoặc đổi khoảng thời gian ở ô chọn ngày.

    ![Ô Tìm kiếm theo mã, ô Chọn nguồn thu và ô chọn khoảng thời gian được khoanh](img/hd_02_bo_loc.png){ loading=lazy }

3. Chọn xong ô **Chọn nguồn thu** thì hệ thống hiện thêm một ô chọn đối tượng cụ thể — nhà cung cấp, nhân viên hoặc khách hàng — để thu hẹp tiếp.

4. Chọn giá trị ở ô **Phân loại phiếu** để lọc theo danh mục lý do thu tiền.

5. Bấm một trong bốn thẻ **Tất cả**, **Tiền mặt**, **Chuyển khoản**, **Thẻ VISA** để lọc theo phương thức thanh toán. Đọc dòng **Tổng tiền thu** bên phải để biết tổng số tiền của toàn bộ phiếu thoả điều kiện.

    ![Bốn thẻ lọc phương thức thanh toán và dòng Tổng tiền thu được khoanh](img/hd_03_the_phuong_thuc.png){ loading=lazy }

6. Xem kết quả trong bảng danh sách. Bảng có các cột sau:

    | Cột | Ý nghĩa |
    |---|---|
    | **#** | Số thứ tự theo trang đang xem |
    | **Ngày tạo** | Thời điểm lập phiếu, dạng giờ:phút ngày/tháng/năm |
    | **Mã Phiếu** | Mã của phiếu thu |
    | **Phân loại phiếu** | Danh mục lý do thu tiền; không có danh mục thì hiển thị lý do thu |
    | **Thực hiện** | Tên nhân viên lập phiếu |
    | **Thu từ** | Đối tượng thu tiền, có tiền tố theo nguồn thu; nguồn nội bộ hiển thị **Nội bộ** |
    | **Tổng tiền** | Số tiền của phiếu, phân tách hàng nghìn kèm đơn vị tiền |
    | **Phương thức** | Tiền mặt, chuyển khoản, thẻ VISA… |
    | **Ghi chú** | Ghi chú người lập đã nhập |
    | **Hình ảnh / chứng từ** | Ảnh chứng từ thu nhỏ; bấm vào ảnh để phóng to |
    | **Hành động** | Ba biểu tượng: sửa, in phiếu và xoá |

    *Bảng: Các cột của bảng Quản lý phiếu thu*{ .tbl-cap }

7. Bấm biểu tượng **máy in** ở cột **Hành động** của dòng cần in để mở bản in phiếu thu đó.

    ![Ba biểu tượng sửa, in phiếu và xoá ở cột Hành động được khoanh](img/hd_04_hanh_dong_dong.png){ loading=lazy }

8. Cần lấy danh sách ra tệp thì bấm **Xuất excel** ở góc trên bên phải. Màn hình kết xuất nhận đúng các điều kiện lọc bạn đang đặt.

    ![Nút Xuất excel ở góc trên bên phải màn hình được khoanh](img/hd_05_xuat_excel.png){ loading=lazy }

## Kết quả

Danh sách hiển thị các phiếu thu khớp điều kiện lọc, kèm dòng **Tổng tiền thu** và thanh phân trang ghi rõ tổng số phiếu. Không có phiếu nào khớp thì bảng để trống và tổng tiền thu bằng không. Với thao tác xuất Excel, bạn nhận được tệp chứa đúng các phiếu đang lọc.

!!! warning "Lưu ý"

    Khoảng thời gian mặc định là **ngày hiện tại**. Đây là nguyên nhân số một của tình huống *"phiếu tôi lập hôm qua biến mất"* — nới rộng khoảng ngày trước khi kết luận thiếu dữ liệu.


!!! warning "Lưu ý"

    Dòng **Tổng tiền thu** tính trên **toàn bộ** phiếu thoả điều kiện lọc, không phải chỉ các phiếu đang hiển thị trên trang. Chuyển trang không làm đổi con số này.


!!! warning "Lưu ý"

    Tài khoản bị giới hạn phạm vi dữ liệu **chỉ thấy phiếu do chính mình lập**. Tra không ra phiếu của đồng nghiệp là đúng thiết kế, không phải lỗi.


!!! tip "Mẹo"

    Bấm thẻ **Chuyển khoản** thì hệ thống hiện thêm danh sách tài khoản ngân hàng của điểm bán ngay dưới thanh thẻ. Bấm vào một tài khoản để chỉ xem các khoản tiền về đúng tài khoản đó — rất tiện khi đối chiếu sao kê.


!!! tip "Mẹo"

    Ô **Tìm kiếm theo mã** không chỉ tìm theo mã phiếu mà còn tìm theo tên đối tượng thu, lý do thu và tên danh mục. Gõ tên khách hàng vào đây là ra hết phiếu của khách đó.



---

<p class="kw">Từ khóa tìm kiếm: tra cứu phiếu thu, lọc phiếu thu, tổng tiền thu, in phiếu thu, xuất excel phiếu thu</p>
