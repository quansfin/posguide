---
title: "Xuất Excel ma trận phân quyền"
description: "Quản lý phân quyền – Xuất Excel ma trận phân quyền"
---

# Xuất Excel ma trận phân quyền

<span class="doc-code">Hướng dẫn 31.4 · Quản lý phân quyền</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần rà soát toàn cảnh "vai trò nào đang có chức năng nào" — chuẩn bị họp bàn giao, kiểm tra định kỳ, hoặc lưu hồ sơ trước một đợt điều chỉnh lớn. Xem trên màn hình cây thì chỉ thấy được từng vai trò một; tệp Excel cho bạn nhìn cả bảng. |
| **Trước khi bắt đầu** | Bạn cần quyền **Xem vai trò**. Tệp được tạo ở chế độ nền, nên chuẩn bị đợi vài phút với dữ liệu lớn. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1Lg-6iLOZOwlRtXJvmRmK4GMyydbQZU07/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1Lg-6iLOZOwlRtXJvmRmK4GMyydbQZU07/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Quản lý vai trò** › **Vai trò**, rồi bấm **Xuất excel** ở góc trên bên phải.

    ![Nút Xuất excel ở góc trên bên phải màn hình Quản lý vai trò được khoanh](img/hd_24_nut_xuat_excel.png){ loading=lazy }

    Màn hình **Xuất excel ma trận phân quyền** mở ra với các trường sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Vai trò** | Không | Chọn nhiều vai trò cùng lúc. Bỏ trống nghĩa là **Tất cả vai trò** |
    | **Phạm vi (cấp)** | Không | Giới hạn theo một cấp tổ chức. Bỏ trống nghĩa là **Tất cả cấp** |
    | **Nhóm chức năng** | Không | Giới hạn cột chức năng về một nhóm. Bỏ trống nghĩa là **Tất cả nhóm chức năng** |
    | **Chỉ chức năng đã được gán** | Không | Công tắc. Bật thì tệp chỉ liệt kê chức năng đang được cấp cho ít nhất một vai trò trong phạm vi lọc; tắt thì liệt kê toàn bộ danh mục |

    *Bảng: Các trường của màn hình Xuất excel ma trận phân quyền*{ .tbl-cap }

    ![Màn hình Xuất excel ma trận phân quyền với bộ lọc và bảng Lịch sử xuất excel](img/hd_25_man_hinh_xuat_excel.png){ loading=lazy }

2. Chọn các điều kiện lọc trong khối **Bộ lọc dữ liệu**.

    ![Ba ô lọc Vai trò, Phạm vi (cấp) và công tắc Chỉ chức năng đã được gán được khoanh](img/hd_26_bo_loc_xuat_excel.png){ loading=lazy }

3. Bấm **Xuất file excel**.

    ![Nút Xuất file excel ở cuối khối bộ lọc được khoanh](img/hd_27_nut_xuat_file_excel.png){ loading=lazy }

4. Chờ dòng mới xuất hiện trong bảng **Lịch sử xuất excel** bên dưới chuyển sang trạng thái có nút **Tải xuống**, rồi bấm **Tải xuống**. Trạng thái chậm cập nhật thì bấm **Cập nhật trạng thái**.

## Kết quả

Hệ thống báo **Đã tạo yêu cầu xuất ma trận phân quyền** và thêm một dòng vào bảng **Lịch sử xuất excel** với cột **Hành động** ghi **Đang xử lý**. Khi tệp làm xong, cột này đổi thành nút **Tải xuống**.

!!! warning "Lưu ý"

    Tệp **không tải về ngay**. Hệ thống nhận yêu cầu rồi mới dựng tệp ở chế độ nền, nên đừng bấm **Xuất file excel** nhiều lần vì tưởng lần đầu không ăn — mỗi lần bấm là thêm một dòng trong lịch sử.


!!! warning "Lưu ý"

    Tệp đã xuất **chỉ tồn tại 7 ngày**, đúng như dòng chữ ghi trên bảng lịch sử. Cần lưu hồ sơ lâu dài thì tải về và cất ở nơi khác.


!!! warning "Lưu ý"

    Cột **Hành động** hiện chữ **Thất bại** màu đỏ nghĩa là hệ thống dựng tệp không xong. Thu hẹp bộ lọc rồi xuất lại; xuất **Tất cả vai trò** kèm **Tất cả nhóm chức năng** ở hệ thống lớn là trường hợp hay hỏng nhất.


!!! tip "Mẹo"

    Bật **Chỉ chức năng đã được gán** khi mục đích là rà soát ai đang có gì — tệp gọn hơn hẳn vì bỏ hết cột chức năng chưa ai dùng. Tắt công tắc này khi cần tìm chức năng bị bỏ quên, chưa cấp cho vai trò nào.



---

<p class="kw">Từ khóa tìm kiếm: xuất excel, ma trận phân quyền, rà soát quyền, báo cáo phân quyền</p>
