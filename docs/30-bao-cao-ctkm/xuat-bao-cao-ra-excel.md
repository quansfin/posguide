---
title: "Xuất báo cáo hiệu quả ra tệp Excel"
description: "Báo cáo chương trình khuyến mại – Xuất báo cáo hiệu quả ra tệp Excel"
---

# Xuất báo cáo hiệu quả ra tệp Excel

<span class="doc-code">Hướng dẫn 30.4 · Báo cáo chương trình khuyến mại</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bạn cần đưa số liệu hiệu quả khuyến mại ra ngoài hệ thống — gửi báo cáo định kỳ, lưu bằng chứng đối chiếu, hoặc phân tích sâu bằng công cụ bảng tính. |
| **Trước khi bắt đầu** | Bạn cần quyền xuất báo cáo. Đặt xong bộ lọc trước khi bấm xuất, vì tệp lấy đúng bộ tiêu chí đang áp dụng tại thời điểm bấm nút. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1KGbaEmVaxP-83fHMcm28HxuLhY-PoPTe/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1KGbaEmVaxP-83fHMcm28HxuLhY-PoPTe/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Khai bộ lọc cho tập số liệu cần xuất, rồi bấm **Lọc** và kiểm lại danh sách trên màn hình.

    ![Hàng bộ lọc cần đặt xong trước khi xuất tệp](img/hd_05_bo_loc.png){ loading=lazy }

2. Bấm **Xuất Excel** ở góc trên bên phải màn hình.

    ![Nút xuất Excel ở đầu trang báo cáo](img/hd_10_xuat_excel.png){ loading=lazy }

    Màn hình **Xuất excel báo cáo hiệu quả CTKM** mở ra, gồm khối **Xuất dữ liệu theo bộ lọc hiện tại** ở trên và khối **Lịch sử xuất excel** ở dưới.

3. Bấm **Xuất file excel** trong khối **Xuất dữ liệu theo bộ lọc hiện tại**.

4. Tệp được tạo **chạy nền**. Bấm **Cập nhật trạng thái** nếu dòng tệp vừa tạo còn ghi **Đang xử lý**.

5. Bấm **Tải xuống** ở cột **Hành động** khi tệp đã sẵn sàng.

## Kết quả

Hệ thống báo "Đã tạo yêu cầu xuất dữ liệu" và thêm một dòng vào **Lịch sử xuất excel**; khi tệp xong, cột **Hành động** hiện **Tải xuống**. Tệp giữ nguyên thứ tự và tên cột như trên màn hình.

!!! warning "Lưu ý"

    Tệp chứa **toàn bộ** chương trình thoả bộ lọc, không chỉ trang đang xem. Ngược lại, tệp **không** chứa chương trình bị bộ lọc loại ra — muốn có bản đầy đủ thì xoá hết tiêu chí, chỉ để lại khoảng thời gian, rồi xuất lại.


!!! warning "Lưu ý"

    Đổi bộ lọc ngay sau khi bấm **Xuất Excel** không làm đổi nội dung tệp: tệp giữ đúng tiêu chí tại thời điểm bấm nút. Kết xuất thất bại thì dòng tệp trong **Lịch sử xuất excel** ghi **Thất bại** kèm lý do — bấm **Xuất file excel** lại sau ít phút. Tệp chỉ được lưu **trong vòng 7 ngày**.


!!! tip "Mẹo"

    Bộ lọc rỗng kết quả vẫn xuất được tệp, nhưng tệp chỉ có hàng tiêu đề cột. Kiểm bảng trên màn hình có dòng nào chưa trước khi xuất để không gửi đi một tệp trống.



---

<p class="kw">Từ khóa tìm kiếm: xuất excel khuyến mại, xuất báo cáo ctkm, tải tệp báo cáo hiệu quả</p>
