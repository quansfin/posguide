---
title: "Tạo, sửa và xoá vai trò"
description: "Quản lý phân quyền – Tạo, sửa và xoá vai trò"
---

# Tạo, sửa và xoá vai trò

<span class="doc-code">Hướng dẫn 31.1 · Quản lý phân quyền</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi hệ thống có thêm một nhóm người làm cùng công việc cần được cấp quyền giống nhau — ví dụ mở thêm chức danh "Kiểm soát viên Bưu điện tỉnh" — hoặc khi một chức danh không còn dùng nữa. |
| **Trước khi bắt đầu** | Bạn cần quyền **Tạo vai trò** để thêm và sửa, quyền **Xoá vai trò** để xoá. Trước khi tạo, hãy xác định vai trò mới thuộc **cấp tổ chức** nào, vì phạm vi quyết định sau này vai trò được cấp cho nhân viên ở đơn vị loại nào. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1urI0demS4Z_28u2Iy3H-DkbpXkTqcf87/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1urI0demS4Z_28u2Iy3H-DkbpXkTqcf87/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Quản lý vai trò** › **Vai trò**, rồi bấm **Thêm vai trò** ở góc trên bên phải.

    ![Nút Thêm vai trò ở góc trên bên phải màn hình Quản lý vai trò được khoanh](img/hd_04_nut_them_vai_tro.png){ loading=lazy }

    Màn hình **Thêm mới vai trò** mở ra với các trường sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Mã vai trò** | Có | Chỉ gồm chữ cái không dấu, chữ số, dấu gạch dưới và dấu gạch ngang. Không sửa được sau khi đã tạo, nên đặt một lần cho đúng |
    | **Tên vai trò** | Có | Tên hiển thị cho người đọc, viết tiếng Việt có dấu được |
    | **Phạm vi** | Có | Chọn một trong năm giá trị: **Tổng Công Ty**, **Bưu Điện Tỉnh**, **Bưu Điện Xã**, **Pos Plus**, **Điểm Bán** |
    | **Mô tả** | Không | Ghi chú công việc của vai trò; nội dung này hiện ở cột **Ghi chú** trên danh sách |

    *Bảng: Các trường của màn hình Thêm mới vai trò*{ .tbl-cap }

    ![Màn hình Thêm mới vai trò](img/hd_05_man_hinh_them_vai_tro.png){ loading=lazy }

2. Nhập **Mã vai trò** và **Tên vai trò**.

    ![Hai ô Mã vai trò và Tên vai trò được khoanh](img/hd_06_ma_va_ten_vai_tro.png){ loading=lazy }

3. Chọn **Phạm vi**.

    ![Ô chọn Phạm vi được khoanh](img/hd_07_chon_pham_vi.png){ loading=lazy }

4. Bấm **Xác nhận**.

    ![Nút Xác nhận ở cuối màn hình Thêm mới vai trò được khoanh](img/hd_08_xac_nhan_vai_tro.png){ loading=lazy }

5. Sửa lại một vai trò đã có: trên danh sách, bấm biểu tượng **bút chì** ở cột **Thao tác** của dòng vai trò đó.

    ![Biểu tượng bút chì ở cột Thao tác của dòng vai trò được khoanh](img/hd_09_nut_sua_vai_tro.png){ loading=lazy }

    Màn hình **Cập nhật vai trò** mở ra với đúng bốn trường như khi thêm mới, đã điền sẵn dữ liệu. Khác biệt duy nhất: ô **Mã vai trò** bị khoá, không sửa được.

    ![Màn hình Cập nhật vai trò với ô Mã vai trò bị khoá](img/hd_10_man_hinh_sua_vai_tro.png){ loading=lazy }

6. Xoá một vai trò: bấm biểu tượng **dấu X đỏ** ở cột **Thao tác** của dòng vai trò.

    ![Biểu tượng dấu X đỏ ở cột Thao tác của dòng vai trò được khoanh](img/hd_11_nut_xoa_vai_tro.png){ loading=lazy }

    Màn hình **Xác nhận xóa vai trò** mở ra, liệt kê toàn bộ nhân viên đang giữ vai trò này trong bảng **Nhân viên đang được gán** kèm số điện thoại, đơn vị và trạng thái làm việc.

    ![Màn hình Xác nhận xóa vai trò kèm bảng Nhân viên đang được gán](img/hd_12_man_hinh_xac_nhan_xoa.png){ loading=lazy }

7. Đọc kỹ danh sách, rồi bấm **Xóa vai trò**.

    ![Nút Xóa vai trò ở cuối màn hình xác nhận được khoanh](img/hd_13_nut_xac_nhan_xoa.png){ loading=lazy }

## Kết quả

Hệ thống báo **Thêm mới thành công** hoặc **Cập nhật thành công** khi lưu vai trò, và **Xóa vai trò thành công** khi xoá. Danh sách vai trò tự làm mới, vai trò mới nằm dưới nhóm cấp tổ chức tương ứng.

!!! warning "Lưu ý"

    **Mã vai trò không sửa được sau khi tạo.** Đặt sai thì cách duy nhất là xoá vai trò rồi tạo lại — mà xoá thì mất toàn bộ phân công nhân viên đã khai. Thống nhất quy ước đặt mã trước khi tạo hàng loạt.


!!! warning "Lưu ý"

    Xoá vai trò **xoá kèm toàn bộ dòng phân công nhân viên** bên dưới nó và không hoàn tác được. Bảng **Nhân viên đang được gán** trên màn hình xác nhận chính là danh sách những người sẽ mất quyền ngay sau khi bạn bấm. Bảng dài nhiều trang thì chuyển hết các trang để xem trước khi quyết định.


!!! warning "Lưu ý"

    Nút **Xóa vai trò** bị khoá khi hệ thống chưa tải xong danh sách nhân viên, hoặc khi tải danh sách thất bại. Gặp khung báo **Không tải được danh sách nhân viên đang được gán** thì đóng màn hình lại và thử lại — đừng cố xoá khi chưa nhìn thấy ai đang bị ảnh hưởng.


!!! warning "Lưu ý"

    Ô **Phạm vi** có năm lựa chọn, nhưng cây danh sách gom vai trò thành năm nhóm với tên hơi khác: vai trò phạm vi **Điểm Bán** nằm dưới nhóm **ĐIỂM BÁN (POS MINI)**. Đây là cùng một cấp, chỉ khác cách gọi trên hai màn hình.


!!! tip "Mẹo"

    Đổi **Phạm vi** của một vai trò đang có nhân viên là thao tác nguy hiểm âm thầm: những nhân viên đang gắn với đơn vị thuộc cấp cũ sẽ không còn khớp phạm vi mới. Nếu buộc phải đổi, hãy mở màn hình **Gán nhân viên** ngay sau đó để rà lại từng dòng.



---

<p class="kw">Từ khóa tìm kiếm: vai trò, thêm vai trò, sửa vai trò, xoá vai trò, phạm vi, cấp tổ chức</p>
