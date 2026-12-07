---
title: "Quản lý nhóm quyền và quyền"
description: "Quản lý phân quyền – Quản lý nhóm quyền và quyền"
---

# Quản lý nhóm quyền và quyền

<span class="doc-code">Hướng dẫn 31.8 · Quản lý phân quyền</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi đội phát triển bổ sung một điểm truy cập nghiệp vụ mới và bạn phải khai nó thành một quyền để ghép vào chức năng. Đây là công việc kỹ thuật nhất của phân hệ, thường làm theo danh sách do đội phát triển cung cấp. |
| **Trước khi bắt đầu** | Bạn cần mã quyền, tên quyền, phương thức và đường dẫn mẫu — bốn thông tin này phải lấy từ đội phát triển, không tự đặt. Khai sai đường dẫn thì quyền không khớp thao tác nào và người dùng vẫn bị chặn dù đã được cấp đủ. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/19j5-jW-fzSHxtB6befZZv8yXlwOvIEg6/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/19j5-jW-fzSHxtB6befZZv8yXlwOvIEg6/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Quản lý vai trò** › **Quyền (API)**, rồi bấm **Thêm nhóm quyền** ở góc trên bên phải.

    ![Nút Thêm nhóm quyền ở góc trên bên phải được khoanh](img/hd_46_nut_them_nhom_quyen.png){ loading=lazy }

    Màn hình **Thêm mới nhóm quyền** mở ra với các trường sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Nhóm quyền cha** | Không | Chỉ liệt kê các nhóm **gốc**, nên cây nhóm quyền chỉ sâu được hai cấp. Bỏ trống nghĩa là tạo một nhóm gốc |
    | **Mã nhóm quyền** | Có | Chỉ gồm chữ cái không dấu, chữ số, dấu gạch dưới và dấu gạch ngang. Không sửa được sau khi tạo |
    | **Tên nhóm quyền** | Có | Tên hiển thị trên cây |
    | **Thứ tự** | Không | Số nguyên từ 0 trở lên, mặc định 0 |

    *Bảng: Các trường của màn hình Thêm mới nhóm quyền*{ .tbl-cap }

    ![Màn hình Thêm mới nhóm quyền](img/hd_47_man_hinh_them_nhom_quyen.png){ loading=lazy }

2. Nhập thông tin rồi bấm **Xác nhận**.

    ![Nút Xác nhận ở cuối màn hình Thêm mới nhóm quyền được khoanh](img/hd_48_xac_nhan_nhom_quyen.png){ loading=lazy }

3. Thêm một quyền: bấm **Thêm quyền** ở góc trên bên phải.

    ![Nút Thêm quyền ở góc trên bên phải được khoanh](img/hd_49_nut_them_quyen.png){ loading=lazy }

    Màn hình **Thêm mới quyền** mở ra với các trường sau — nhãn của màn hình này để nguyên tiếng Anh:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Mã quyền** | Có | Chỉ gồm chữ cái không dấu, chữ số, dấu gạch dưới và dấu gạch ngang. Không sửa được sau khi tạo |
    | **Tên quyền** | Có | Tên tiếng Việt mô tả thao tác, hiện ở cột **Tên** trên cây |
    | **Method** | Có | Loại thao tác: **GET** đọc dữ liệu, **POST** tạo mới, **PUT** cập nhật, **DELETE** xoá. Mặc định **GET** |
    | **Scope** | Có | Mức xác thực: **Chỉ nội bộ (theo vai trò)**, **Yêu cầu đăng nhập**, **Công khai (không cần đăng nhập)**. Mặc định **Chỉ nội bộ (theo vai trò)** |
    | **Nhóm quyền** | Không | Nhóm chứa quyền này. Bỏ trống thì quyền không nằm dưới nhánh nào trên cây |
    | **Owner Only** | Không | Công tắc. Bật nghĩa là chỉ người tạo ra dữ liệu mới thực hiện được thao tác này. Mặc định tắt |
    | **Pattern Path** | Có | Đường dẫn mẫu do đội phát triển cung cấp, chép nguyên văn |
    | **Description** | Không | Mô tả để người sau đọc hiểu quyền này dùng làm gì |

    *Bảng: Các trường của màn hình Thêm mới quyền*{ .tbl-cap }

    ![Màn hình Thêm mới quyền](img/hd_50_man_hinh_them_quyen.png){ loading=lazy }

4. Chọn **Method** và **Scope**.

    ![Hai ô Method và Scope được khoanh](img/hd_51_method_va_scope.png){ loading=lazy }

5. Nhập **Pattern Path**.

    ![Ô Pattern Path được khoanh](img/hd_52_pattern_path.png){ loading=lazy }

6. Bấm **Xác nhận**.

    ![Nút Xác nhận ở cuối màn hình Thêm mới quyền được khoanh](img/hd_53_xac_nhan_quyen.png){ loading=lazy }

7. Sửa hoặc xoá một nhóm quyền: đưa chuột vào dòng nhóm, cụm nút bên phải gồm **Thêm nhóm con**, **Thêm quyền**, **Sửa** và **Xoá**.

    ![Cụm nút thao tác bên phải dòng nhóm quyền được khoanh](img/hd_54_thao_tac_dong_nhom_quyen.png){ loading=lazy }

8. Sửa hoặc xoá một quyền: mở nhóm ra, trên dòng quyền bấm biểu tượng **bút chì** để sửa hoặc **dấu X đỏ** để xoá.

    ![Biểu tượng bút chì và dấu X đỏ trên dòng quyền được khoanh](img/hd_55_thao_tac_dong_quyen.png){ loading=lazy }

    Hệ thống hỏi lại *Xác nhận xoá quyền này?* — bấm **OK** để xoá.

    ![Hộp xác nhận Xác nhận xoá quyền này?](img/hd_56_xac_nhan_xoa_quyen.png){ loading=lazy }

## Kết quả

Hệ thống báo **Thêm mới thành công** hoặc **Cập nhật thành công**, và nhánh cây chứa bản ghi tự nạp lại. Quyền vừa tạo hiện trên cây kèm thẻ màu của **Method**, đường dẫn ở cột **API** và trạng thái **Hoạt động**.

!!! warning "Lưu ý"

    Các nút trên màn hình này **chưa gắn kiểm tra quyền** — ai mở được màn hình đều xoá được. Xoá nhầm một quyền làm mọi chức năng đang dùng nó ngừng hoạt động, và hệ thống không hỏi gì ngoài một hộp xác nhận nhỏ.


!!! warning "Lưu ý"

    **Nhóm quyền cha** chỉ liệt kê nhóm gốc, nên cây nhóm quyền tối đa hai cấp. Nút **Thêm nhóm con** cũng chỉ hiện trên dòng nhóm gốc, không hiện ở nhóm con.


!!! warning "Lưu ý"

    **Pattern Path** phải chép đúng nguyên văn từ đội phát triển, kể cả các chỗ trống đặt trong ngoặc nhọn. Gõ thiếu một ký tự thì quyền không khớp thao tác nào — cấp đủ cho người dùng mà họ vẫn bị từ chối, và không có thông báo nào chỉ ra nguyên nhân.


!!! warning "Lưu ý"

    Bấm vào **tên quyền** trên cây mở thẳng màn hình **Cập nhật quyền**. Chỉ muốn xem thông tin thì bấm biểu tượng **chữ i** ở cột **Thao tác** — xem công việc [Xem chi tiết quyền và chức năng](../31-quan-ly-phan-quyen/xem-chi-tiet-quyen-va-chuc-nang.md).


!!! tip "Mẹo"

    Đặt **Nhóm quyền** ngay khi tạo, đừng để trống rồi sắp sau. Quyền không có nhóm không hiện dưới nhánh nào trên cây, chỉ tìm được bằng ô tìm kiếm.



---

<p class="kw">Từ khóa tìm kiếm: quyền, API, nhóm quyền, thêm quyền, xoá quyền, method, scope, pattern path</p>
