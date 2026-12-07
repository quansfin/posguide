---
title: "Đồng bộ nhân sự từ HRM"
description: "Quản lý nhân viên – Đồng bộ nhân sự từ HRM"
---

# Đồng bộ nhân sự từ HRM

<span class="doc-code">Hướng dẫn 02.10 · Quản lý nhân viên</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi hệ thống quản lý nhân sự (HRM) của Tổng công ty có nhân viên mới, nhân viên đổi thông tin hoặc có đơn vị mới, và bạn cần đưa thay đổi đó vào hệ thống bán hàng ngay thay vì chờ lần đồng bộ tự động. Cũng dùng khi cần xem một lần đồng bộ trước đó có lỗi hay không. |
| **Trước khi bắt đầu** | Bạn cần quyền thêm nhân viên. Thông tin kết nối tới HRM phải được bộ phận kỹ thuật cấu hình sẵn. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1as5sj-GWZCzRQZwmfjagoYYmzUmV_3n5/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1as5sj-GWZCzRQZwmfjagoYYmzUmV_3n5/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Ở màn hình danh sách nhân viên, bấm **Đồng bộ nhân sự HRM** ở góc trên bên phải.

    ![Nút Đồng bộ nhân sự HRM trên màn hình danh sách nhân viên](img/hd_36_nut_dong_bo_hrm.png){ loading=lazy }

2. Hộp **Đồng bộ nhân sự HRM** hiện ra, báo rằng hệ thống sẽ đồng bộ dữ liệu nhân sự có thay đổi. Bấm **Bắt đầu đồng bộ**.

    ![Hộp Đồng bộ nhân sự HRM](img/hd_37_hop_dong_bo.png){ loading=lazy }

3. Hệ thống báo *Đã gửi yêu cầu đồng bộ thành công!*. Việc đồng bộ chạy ở nền; danh sách nhân viên tự tải lại.

4. Muốn xem kết quả hoặc đồng bộ cả **đơn vị**, vào **Vận hành** › **Đồng bộ từ HRM**. Thẻ **Lịch sử đồng bộ** liệt kê từng phiên đồng bộ, phía trên là bốn ô tổng hợp **Tổng bản ghi**, **Đã tạo mới**, **Đã cập nhật**, **Đồng bộ lỗi**.

    ![Màn hình Đồng bộ từ HRM, thẻ Lịch sử đồng bộ](img/hd_38_lich_su_dong_bo.png){ loading=lazy }

5. Lọc phiên theo **Kiểu đồng bộ** (**Thủ công** hoặc **Tự động**), **Loại đồng bộ** (**Nhân sự** hoặc **Đơn vị**), **Trạng thái** và khoảng ngày.

6. Bấm biểu tượng **Xem chi tiết phiên** ở cột **Hành động** để xem thời gian bắt đầu, kết thúc, người thực hiện, số bản ghi tạo mới, cập nhật, lỗi và **Ghi chú lỗi** nếu có. Bấm **Xem danh sách nhân sự** (hoặc **Xem danh sách đơn vị**) để xem từng bản ghi của phiên đó.

    ![Thông tin một phiên đồng bộ](img/hd_39_chi_tiet_phien.png){ loading=lazy }

7. Cần đồng bộ ngay từ màn hình này thì bấm **Đồng bộ ngay** ở góc trên bên phải. Hộp **Đồng bộ dữ liệu HRM** có thêm ô **Loại đồng bộ** để chọn **Nhân sự** hoặc **Đơn vị**; chọn xong bấm **Bắt đầu đồng bộ**.

    ![Hộp Đồng bộ dữ liệu HRM với lựa chọn Nhân sự hoặc Đơn vị](img/hd_40_dong_bo_ngay.png){ loading=lazy }

## Kết quả

Một phiên đồng bộ mới xuất hiện ở đầu thẻ **Lịch sử đồng bộ** với kiểu **Thủ công**. Khi trạng thái chuyển sang **Thành công**, nhân viên và đơn vị thay đổi bên HRM đã có trong hệ thống.

| Trạng thái phiên | Nghĩa là |
|---|---|
| **Đang xử lý** | Phiên đang chạy, chưa có kết quả cuối |
| **Thành công** | Mọi bản ghi đều vào được |
| **Thành công 1 phần** | Một số bản ghi lỗi; xem **Ghi chú lỗi** và danh sách bản ghi của phiên |
| **Thất bại** | Phiên không chạy được, thường do mất kết nối tới HRM |

*Bảng: Trạng thái của một phiên đồng bộ HRM*{ .tbl-cap }

!!! warning "Lưu ý"

    Đồng bộ **đơn vị trước, nhân sự sau**. Nhân viên thuộc một đơn vị chưa có trong hệ thống sẽ bị lỗi ở phiên đồng bộ nhân sự. Gặp lỗi kiểu này thì chạy đồng bộ **Đơn vị** rồi đồng bộ **Nhân sự** lại.


!!! warning "Lưu ý"

    Mỗi lúc chỉ chạy được **một phiên**. Phiên trước còn **Đang xử lý** thì yêu cầu mới bị từ chối — chờ phiên đó xong rồi bấm lại.


!!! tip "Mẹo"

    Thẻ **Cấu hình kết nối** chứa địa chỉ máy chủ HRM, thời gian chờ và lịch đồng bộ tự động. Đây là phần của bộ phận kỹ thuật — chỉ đổi khi được yêu cầu. Lịch tự động bật hay tắt và thời điểm **Lần đồng bộ gần nhất** xem được ngay ở thẻ này.



---

<p class="kw">Từ khóa tìm kiếm: đồng bộ HRM, lấy nhân sự từ HRM, cập nhật nhân viên từ HRM, đồng bộ đơn vị, lịch sử đồng bộ, đồng bộ lỗi</p>
