---
title: "Quản lý nhóm chức năng và chức năng"
description: "Quản lý phân quyền – Quản lý nhóm chức năng và chức năng"
---

# Quản lý nhóm chức năng và chức năng

<span class="doc-code">Hướng dẫn 31.5 · Quản lý phân quyền</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi hệ thống bổ sung một nghiệp vụ mới và cần khai báo nó thành một chức năng để cấp cho vai trò, hoặc khi cần sắp xếp lại cây nhóm chức năng cho dễ tra. |
| **Trước khi bắt đầu** | Bạn cần quyền **Tạo chức năng**. Xác định trước chức năng mới thuộc nhóm nào — trường **Nhóm chức năng** là bắt buộc, không bỏ trống được. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1dxSrr_nGcB2G-zW6X6_rF64tq66jCNrJ/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1dxSrr_nGcB2G-zW6X6_rF64tq66jCNrJ/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Quản lý vai trò** › **Chức năng**, rồi bấm **Thêm nhóm chức năng** ở góc trên bên phải.

    ![Nút Thêm nhóm chức năng ở góc trên bên phải được khoanh](img/hd_28_nut_them_nhom_chuc_nang.png){ loading=lazy }

    Màn hình **Thêm mới nhóm chức năng** mở ra với các trường sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Nhóm chức năng cha** | Không | Chọn nhóm cấp trên. Bỏ trống nghĩa là tạo một nhóm gốc |
    | **Mã nhóm chức năng** | Có | Mã định danh nhóm. Không sửa được sau khi tạo |
    | **Tên nhóm chức năng** | Có | Tên hiển thị trên cây |
    | **Thứ tự** | Không | Số nguyên từ 0 trở lên, mặc định 0. Số nhỏ đứng trước |

    *Bảng: Các trường của màn hình Thêm mới nhóm chức năng*{ .tbl-cap }

    ![Màn hình Thêm mới nhóm chức năng](img/hd_29_man_hinh_them_nhom_chuc_nang.png){ loading=lazy }

2. Nhập thông tin rồi bấm **Xác nhận**.

    ![Nút Xác nhận ở cuối màn hình Thêm mới nhóm chức năng được khoanh](img/hd_30_xac_nhan_nhom_chuc_nang.png){ loading=lazy }

3. Thêm một chức năng: bấm **Thêm chức năng** ở góc trên bên phải.

    ![Nút Thêm chức năng ở góc trên bên phải được khoanh](img/hd_31_nut_them_chuc_nang.png){ loading=lazy }

    Màn hình **Thêm chức năng** mở ra với các trường sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Mã chức năng** | Có | Chỉ gồm chữ cái không dấu, chữ số, dấu gạch dưới và dấu gạch ngang. Không sửa được sau khi tạo |
    | **Tên chức năng** | Có | Tên hiển thị trên cây và trên màn hình gán chức năng cho vai trò |
    | **Nhóm chức năng** | Có | Chọn trên cây nhóm. Chỉ chọn được **nhóm con**; dòng nhóm gốc trong cây này không bấm chọn được |
    | **Thứ tự ưu tiên** | Không | Số nguyên từ 0 trở lên, mặc định 0 |

    *Bảng: Các trường của màn hình Thêm chức năng*{ .tbl-cap }

    ![Màn hình Thêm chức năng](img/hd_32_man_hinh_them_chuc_nang.png){ loading=lazy }

4. Chọn **Nhóm chức năng**.

    ![Ô chọn Nhóm chức năng được khoanh](img/hd_33_chon_nhom_chuc_nang.png){ loading=lazy }

5. Bấm **Xác nhận**.

    ![Nút Xác nhận ở cuối màn hình Thêm chức năng được khoanh](img/hd_34_xac_nhan_chuc_nang.png){ loading=lazy }

6. Sửa hoặc xoá một nhóm: đưa chuột vào dòng nhóm trên cây, cụm nút bên phải gồm **Thêm nhóm con**, **Thêm chức năng**, **Sửa** và **Xoá**.

    ![Cụm nút thao tác bên phải dòng nhóm chức năng được khoanh](img/hd_35_thao_tac_dong_nhom.png){ loading=lazy }

7. Sửa hoặc xoá một chức năng: mở nhóm ra, trên dòng chức năng bấm **Sửa** hoặc **Xoá**.

    ![Hai nút Sửa và Xoá trên dòng chức năng được khoanh](img/hd_36_thao_tac_dong_chuc_nang.png){ loading=lazy }

    Hệ thống hỏi lại *Bạn có muốn xoá chức năng này không?* — bấm **OK** để xoá.

    ![Hộp xác nhận Bạn có muốn xoá chức năng này không?](img/hd_37_xac_nhan_xoa_chuc_nang.png){ loading=lazy }

## Kết quả

Với nhóm chức năng, hệ thống báo **Thêm mới thành công** hoặc **Cập nhật thành công**. Với chức năng, hệ thống báo **Xác nhận thành công** cho cả thêm mới lẫn cập nhật. Nhánh cây liên quan tự nạp lại để bạn thấy bản ghi vừa lưu.

!!! warning "Lưu ý"

    Chức năng của một nhóm **chỉ được nạp khi bạn mở nhóm đó**. Nhóm đang đóng luôn trông như rỗng. Đừng tạo trùng một chức năng chỉ vì chưa mở nhóm ra xem.


!!! warning "Lưu ý"

    Trong ô **Nhóm chức năng**, các dòng nhóm **gốc** không bấm chọn được — chỉ chọn được nhóm con. Muốn đặt chức năng thẳng vào một nhóm gốc thì phải tạo trước một nhóm con bên dưới nó.


!!! warning "Lưu ý"

    Xoá xong một chức năng, hệ thống báo **Xoá quyền thành công** chứ không phải "Xoá chức năng thành công". Đây là nhãn thông báo bị đặt nhầm chữ trong giao diện; thao tác vẫn đúng là xoá chức năng.


!!! warning "Lưu ý"

    Xoá một chức năng làm mọi vai trò đang được cấp chức năng đó mất phần việc tương ứng, ngay lập tức và không hoàn tác được. Trước khi xoá, hãy bấm **Gán vai trò** trên chính dòng đó để xem những vai trò nào đang dùng.


!!! warning "Lưu ý"

    Bấm vào **tên nhóm** trên cây sẽ mở thẳng màn hình **Cập nhật nhóm chức năng**, còn bấm vào **tên chức năng** sẽ mở màn hình **Chi tiết chức năng**. Đây là lối tắt, không phải thao tác nhầm.


!!! tip "Mẹo"

    **Thứ tự** và **Thứ tự ưu tiên** chỉ ảnh hưởng cách sắp xếp trên cây, không ảnh hưởng quyền hạn. Đánh số cách quãng (10, 20, 30) để sau này chèn thêm mà không phải đánh số lại cả nhóm.



---

<p class="kw">Từ khóa tìm kiếm: chức năng, nhóm chức năng, thêm chức năng, sửa chức năng, xoá chức năng, thứ tự ưu tiên</p>
