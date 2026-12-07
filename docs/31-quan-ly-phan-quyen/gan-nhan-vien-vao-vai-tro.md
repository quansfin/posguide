---
title: "Gán nhân viên vào vai trò"
description: "Quản lý phân quyền – Gán nhân viên vào vai trò"
---

# Gán nhân viên vào vai trò

<span class="doc-code">Hướng dẫn 31.3 · Quản lý phân quyền</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi có nhân viên mới nhận việc, khi nhân viên đổi chức danh, hoặc khi một người nghỉ và bạn cần cắt quyền của họ. |
| **Trước khi bắt đầu** | Nhân viên phải đã có hồ sơ trong hệ thống — tại đây chỉ chọn lại, không khai mới. Vai trò phải đã có phạm vi đúng với đơn vị bạn định gán. Bạn cần quyền **Gán nhân viên hàng loạt cho đơn vị**. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1ty6jlOsHGgjJbYemZWv3-I-G_lZqSWrs/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1ty6jlOsHGgjJbYemZWv3-I-G_lZqSWrs/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Quản lý vai trò** › **Vai trò**, tìm dòng vai trò rồi bấm **Gán nhân viên** ở cột **Thao tác**.

    ![Nút Gán nhân viên ở cột Thao tác của dòng vai trò được khoanh](img/hd_18_nut_gan_nhan_vien.png){ loading=lazy }

    Màn hình **Gán nhân viên** mở ra với các trường sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Lọc theo Đơn vị/Chi nhánh** | Không | Thu hẹp danh sách bên dưới về một đơn vị. Bỏ trống nghĩa là xem tất cả. Bị khoá khi vai trò thuộc phạm vi Tổng Công Ty |
    | **Lọc nhân viên** | Không | Gõ tên hoặc số điện thoại rồi bấm **Tìm kiếm** để lọc danh sách phân công |
    | **Vai trò** | — | Tên vai trò đang thao tác, chỉ đọc, không sửa được |
    | **Đơn vị/Chi nhánh** (từng dòng) | Có | Chọn đơn vị đúng cấp tổ chức của vai trò, hiển thị dạng *tên - mã*. Điền sẵn khi chỉ có đúng một đơn vị hợp lệ; bị khoá khi vai trò thuộc phạm vi Tổng Công Ty |
    | **Nhân viên** (từng dòng) | Có | Chọn trong danh sách nhân viên của chuỗi, hiển thị dạng *tên - mã nhân viên - số điện thoại*. Gõ để tìm, cuộn xuống để nạp thêm |
    | **Trạng thái** (từng dòng) | Có | Chọn **Đang làm** hoặc **Đã nghỉ**. Dòng mới thêm mặc định **Đang làm** |

    *Bảng: Các trường của màn hình Gán nhân viên*{ .tbl-cap }

    ![Màn hình Gán nhân viên với danh sách phân công theo dòng](img/hd_19_man_hinh_gan_nhan_vien.png){ loading=lazy }

2. Chọn **Lọc theo Đơn vị/Chi nhánh** nếu bạn chỉ muốn làm việc với phân công của một đơn vị.

    ![Ô Lọc theo Đơn vị/Chi nhánh ở đầu màn hình được khoanh](img/hd_20_loc_don_vi.png){ loading=lazy }

3. Bấm **Thêm nhân viên & chi nhánh** ở cuối danh sách để thêm một dòng phân công mới.

    ![Nút Thêm nhân viên & chi nhánh ở cuối danh sách được khoanh](img/hd_21_nut_them_dong_phan_cong.png){ loading=lazy }

4. Trên dòng vừa thêm, chọn **Đơn vị/Chi nhánh**, chọn **Nhân viên**, rồi chọn **Trạng thái**.

    ![Ba ô Đơn vị/Chi nhánh, Nhân viên và Trạng thái trên dòng vừa thêm được khoanh](img/hd_22_dong_phan_cong_moi.png){ loading=lazy }

5. Bấm **Xác nhận** ở cuối màn hình.

    ![Nút Xác nhận ở cuối màn hình Gán nhân viên được khoanh](img/hd_23_xac_nhan_gan_nhan_vien.png){ loading=lazy }

## Kết quả

Hệ thống báo **Gán nhân viên thành công**, làm mới quyền của những nhân viên vừa thay đổi và đóng màn hình. Nhân viên vừa được gán có quyền mới ngay ở lần thao tác kế tiếp.

!!! warning "Lưu ý"

    Ô **Đơn vị/Chi nhánh** chỉ liệt kê đơn vị **đúng cấp tổ chức của vai trò**. Vai trò phạm vi Bưu Điện Tỉnh thì chỉ chọn được bưu điện tỉnh, không chọn được điểm bán. Không thấy đơn vị mình cần thì nguyên nhân gần như luôn là chọn nhầm vai trò, chứ không phải thiếu dữ liệu đơn vị.


!!! warning "Lưu ý"

    Nút **Thêm nhân viên & chi nhánh** bị khoá khi không có đơn vị nào đúng phạm vi vai trò. Gặp trường hợp này, hãy kiểm lại phạm vi của vai trò trước.


!!! warning "Lưu ý"

    Dòng phân công **đã lưu** không có nút xoá trên màn hình này — chỉ dòng bạn vừa thêm mới gỡ được. Muốn cắt quyền một người đang giữ vai trò thì đổi **Trạng thái** dòng của họ sang **Đã nghỉ** rồi **Xác nhận**, chứ không xoá dòng.


!!! warning "Lưu ý"

    Một nhân viên chỉ được khai **một lần trong cùng một đơn vị** cho cùng vai trò. Khai trùng thì hệ thống chặn lưu với thông báo *Nhân viên đã được chọn trùng trong cùng một đơn vị/chi nhánh* và không dòng nào được ghi.


!!! warning "Lưu ý"

    Khi chỉ **một phần** các dòng bị hệ thống từ chối — đơn vị không còn tồn tại, nhân viên không thuộc chuỗi, hoặc nhân viên đã được gán ở đơn vị đó — hệ thống hiện thông báo kèm lý do của **dòng lỗi đầu tiên** rồi tải lại danh sách. Những dòng hợp lệ có thể đã được ghi. Đọc lại danh sách sau khi màn hình tải lại, đừng bấm **Xác nhận** lần nữa theo phản xạ.


!!! warning "Lưu ý"

    Với vai trò phạm vi **Tổng Công Ty**, đơn vị được cố định là *Tổng công ty - VNPOST* ở cả ô lọc lẫn từng dòng; hai ô này bị khoá và đó là hành vi đúng.


!!! tip "Mẹo"

    Danh sách phân công hiển thị 30 dòng mỗi trang. Vai trò đông người thì dùng ô **Lọc theo Đơn vị/Chi nhánh** hoặc **Lọc nhân viên** để tìm đúng dòng cần sửa, thay vì lật từng trang.



---

<p class="kw">Từ khóa tìm kiếm: gán nhân viên, phân công, cấp vai trò cho nhân viên, đơn vị, chi nhánh</p>
