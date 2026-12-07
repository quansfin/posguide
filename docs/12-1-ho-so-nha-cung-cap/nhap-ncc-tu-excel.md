---
title: "Khai báo hàng loạt nhà cung cấp từ tệp Excel"
description: "Hồ sơ nhà cung cấp – Khai báo hàng loạt nhà cung cấp từ tệp Excel"
---

# Khai báo hàng loạt nhà cung cấp từ tệp Excel

<span class="doc-code">Hướng dẫn 12.1.6 · Hồ sơ nhà cung cấp</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bạn cần khai báo nhiều nhà cung cấp cùng lúc — thường là lúc đưa đơn vị mới lên hệ thống hoặc chuyển danh sách nhà cung cấp từ sổ sách cũ sang. |
| **Trước khi bắt đầu** | Bạn cần quyền thêm nhà cung cấp và phải đứng ở đơn vị **cấp trên điểm bán** — người dùng tại điểm bán không thấy nút này. Các nhóm nhà cung cấp và danh mục khu vực ghi trong tệp phải trùng khớp với danh mục đang có trên hệ thống. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1dNpiVdfbtPAl050cdFrrBurd1ut0mC6T/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1dNpiVdfbtPAl050cdFrrBurd1ut0mC6T/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Trên màn hình danh sách, bấm **Nhập từ Excel** ở góc trên bên phải.

    ![Nút Nhập từ Excel ở góc trên bên phải được khoanh](img/hd_21_nut_nhap_excel.png){ loading=lazy }

2. Màn hình **Nhập NCC từ Excel** mở ra ở bước **Upload file**. Bấm **Tải file mẫu** để lấy tệp Excel đúng cấu trúc và điền dữ liệu vào đó.

    ![Bước Upload file với nút Tải file mẫu được khoanh](img/hd_22_tai_file_mau.png){ loading=lazy }

3. Kéo thả tệp đã điền vào vùng tải lên, hoặc bấm vào vùng đó để chọn tệp. Hệ thống nhận tệp `.xlsx` hoặc `.xls`, mỗi lần một tệp, tối đa 30MB.

4. Bấm **Tiếp tục** để hệ thống đọc tệp.

    ![Nút Tiếp tục ở bước Upload file được khoanh](img/hd_23_nut_tiep_tuc.png){ loading=lazy }

5. Ở bước **Review & sửa**, đọc dòng thống kê **Tổng**, **Hợp lệ**, **Cảnh báo**, **Lỗi** để biết tệp đọc được bao nhiêu dòng và bao nhiêu dòng có vấn đề.

    ![Bước Review và sửa với dòng thống kê số dòng hợp lệ, cảnh báo và lỗi](img/hd_24_buoc_review.png){ loading=lazy }

6. Bấm các nút lọc **Tất cả**, **Hợp lệ**, **Cảnh báo**, **Lỗi** để xem riêng từng nhóm dòng.

    ![Nhóm nút lọc trạng thái dòng được khoanh](img/hd_25_loc_trang_thai_dong.png){ loading=lazy }

7. Sửa dòng có vấn đề: bấm biểu tượng sửa ở cột **Hành động** của dòng đó, chỉnh lại trên màn hình **Sửa dòng** rồi lưu. Dòng không dùng thì bấm biểu tượng xoá và xác nhận.

    ![Màn hình Sửa dòng với các trường dữ liệu đọc từ tệp Excel](img/hd_26_sua_dong.png){ loading=lazy }

8. Tích **Bỏ qua cảnh báo (import luôn dòng WARNING)** nếu bạn chấp nhận tạo cả các dòng đang ở trạng thái cảnh báo.

    ![Ô tích Bỏ qua cảnh báo ở cuối màn hình được khoanh](img/hd_27_bo_qua_canh_bao.png){ loading=lazy }

9. Bấm nút **Xác nhận tạo … NCC** ở góc dưới bên phải. Số ghi trên nút chính là số nhà cung cấp sắp được tạo.

    ![Nút Xác nhận tạo nhà cung cấp được khoanh](img/hd_28_xac_nhan_tao.png){ loading=lazy }

## Kết quả

Màn hình chuyển sang bước **Kết quả**, cho biết đã tạo thành công bao nhiêu nhà cung cấp và bao nhiêu dòng thất bại kèm lý do. Bấm **Đóng** để quay về danh sách đã được tải lại.

!!! warning "Lưu ý"

    Dòng ở trạng thái **Lỗi** không bao giờ được tạo, kể cả khi bạn đã tích **Bỏ qua cảnh báo**. Ô tích đó chỉ mở đường cho dòng **Cảnh báo**. Muốn tạo dòng lỗi thì bắt buộc phải sửa cho hết lỗi.


!!! warning "Lưu ý"

    Bấm **Tải lên file mới** hoặc **Hủy** ở bước xem lại sẽ **bỏ toàn bộ dữ liệu đang xem lại**, kể cả các dòng bạn vừa sửa tay. Sửa xong nhiều dòng thì nên tạo luôn, đừng quay lại tải tệp khác.


!!! warning "Lưu ý"

    Cột **Khu vực** và **Nhóm** phải khớp danh mục đang có trên hệ thống. Gõ tên nhóm chưa từng khai báo là dòng đó bị báo lỗi hoặc cảnh báo, nên hãy tạo nhóm nhà cung cấp trước khi nhập tệp.


!!! tip "Mẹo"

    Khi có dòng lỗi, bấm **Xuất dòng lỗi** để tải riêng các dòng đó ra tệp Excel. Sửa trong tệp rồi tải lên lại thường nhanh hơn sửa từng dòng trên màn hình khi số dòng lỗi nhiều.


!!! tip "Mẹo"

    Trỏ chuột vào nhãn trạng thái của một dòng để đọc chi tiết lỗi theo từng trường, biết ngay phải sửa ô nào.



---

<p class="kw">Từ khóa tìm kiếm: nhập ncc từ excel, import nhà cung cấp, tải file mẫu ncc, khai báo hàng loạt nhà cung cấp, dòng lỗi excel</p>
