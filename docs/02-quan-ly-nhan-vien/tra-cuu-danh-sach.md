---
title: "Tra cứu danh sách nhân viên"
description: "Quản lý nhân viên – Tra cứu danh sách nhân viên"
---

# Tra cứu danh sách nhân viên

<span class="doc-code">Hướng dẫn 02.1 · Quản lý nhân viên</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bạn cần tìm một nhân viên cụ thể, hoặc xem danh sách nhân viên đang làm việc tại một đơn vị. |
| **Trước khi bắt đầu** | Bạn cần quyền xem nhân viên. Bạn chỉ thấy nhân viên thuộc đơn vị mình quản lý và các đơn vị cấp dưới. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1sw9WpUmk8EFONxZjHdjjmXZzyiYnHBf3/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1sw9WpUmk8EFONxZjHdjjmXZzyiYnHBf3/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Nhân viên** › **Quản lý nhân viên**.

    ![Đường dẫn vào chức năng Quản lý nhân viên](img/hd_00_menu.png){ loading=lazy }

2. Màn hình danh sách mở ra, hiển thị toàn bộ nhân viên trong phạm vi của bạn. Tổng số nhân viên hiện ở tiêu đề bảng.

    ![Màn hình danh sách nhân viên](img/hd_01_danh_sach.png){ loading=lazy }

3. Gõ tên hoặc số điện thoại vào ô **Tìm kiếm theo tên và số điện thoại** rồi nhấn phím Enter.

    Ô này chỉ tìm theo tên và số điện thoại. Muốn tìm theo mã nhân viên thì dùng chức năng xuất Excel rồi tìm trong tệp.

    ![Ô tìm kiếm trên màn hình danh sách nhân viên](img/hd_02_o_tim_kiem.png){ loading=lazy }

4. Thu hẹp kết quả bằng bốn bộ lọc bên cạnh ô tìm kiếm.

    ![Bốn bộ lọc trên màn hình danh sách nhân viên](img/hd_03_bo_loc.png){ loading=lazy }

| Bộ lọc | Cách dùng |
|---|---|
| **Chọn chi nhánh làm việc** | Chọn một đơn vị trên cây tổ chức; mỗi đơn vị hiện kèm mã đơn vị đứng trước tên. Chọn đơn vị cha thì thấy cả nhân viên của đơn vị con. **Đổi chi nhánh sẽ xoá điều kiện vai trò đang áp dụng** |
| **Chọn vai trò** | **Chỉ dùng được sau khi đã chọn chi nhánh làm việc.** Danh sách vai trò thay đổi theo cấp của đơn vị đã chọn |
| **Trạng thái tài khoản** | **Kích hoạt** hoặc **Khóa** — tài khoản còn đăng nhập được hay không |
| **Trạng thái làm việc** | **Đang làm** hoặc **Đã nghỉ** — nhân viên còn làm tại đơn vị hay không |

*Bảng: Các bộ lọc trên màn hình danh sách nhân viên*{ .tbl-cap }

5. Bấm nút ô vuông có dấu **+** ở đầu một dòng (chú thích *Xem chi nhánh & vai trò*) để xem nhân viên đó giữ vai trò nào, ở những đơn vị nào. Bấm lại (lúc này là dấu **−**) để thu gọn. Nhân viên chưa có vai trò nào thì đầu dòng chỉ có dấu gạch ngang.

    ![Dòng nhân viên đã mở rộng, hiện danh sách vai trò và đơn vị](img/hd_04_mo_rong_dong.png){ loading=lazy }

## Kết quả

Bảng hiển thị các nhân viên khớp điều kiện lọc. Dòng đã mở rộng cho thấy đầy đủ các đơn vị nhân viên đang làm việc, kèm vai trò và trạng thái làm việc tại từng đơn vị.

!!! warning "Lưu ý"

    Một nhân viên làm việc ở nhiều đơn vị sẽ xuất hiện **nhiều dòng** trong bảng khi bạn lọc theo chi nhánh. Đừng nhầm là dữ liệu bị trùng — mỗi dòng ứng với một phân công khác nhau.


!!! tip "Mẹo"

    Tìm theo số điện thoại thì gõ kiểu nào cũng ra — hệ thống tìm cả dạng bắt đầu bằng số 0 lẫn dạng có mã quốc gia.


!!! tip "Mẹo"

    Bấm biểu tượng bánh răng ở góc phải tiêu đề bảng để ẩn bớt cột không cần. Lựa chọn này được **ghi nhớ cho lần đăng nhập sau**.


!!! tip "Mẹo"

    Cột **Trạng thái** ở bảng ngoài là trạng thái *tài khoản*, còn cột **Trạng thái làm việc** trong dòng mở rộng là trạng thái tại *từng đơn vị*. Nhân viên đã nghỉ ở một đơn vị vẫn có thể đang làm ở đơn vị khác, nên tài khoản vẫn **Kích hoạt**.



---

<p class="kw">Từ khóa tìm kiếm: tra cứu nhân viên, tìm nhân viên, danh sách nhân viên, lọc nhân viên, xem vai trò nhân viên</p>
