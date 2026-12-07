---
title: "Tạo phiếu đề xuất từ gợi ý nhập hàng"
description: "Phiếu đề xuất và phê duyệt – Tạo phiếu đề xuất từ gợi ý nhập hàng"
---

# Tạo phiếu đề xuất từ gợi ý nhập hàng

<span class="doc-code">Hướng dẫn 13.1.2 · Phiếu đề xuất và phê duyệt</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bạn cần biết kho đang thiếu những mặt hàng nào và nên nhập bao nhiêu, thay vì tự nhớ và tự tính. Đây là cách lập phiếu nhanh nhất cho công việc bổ sung hàng định kỳ. |
| **Trước khi bắt đầu** | Bạn cần quyền tạo phiếu đề xuất nhập hàng và quyền xem cảnh báo tồn kho. Các mặt hàng cần có định mức tồn đã khai báo, vì hệ thống lấy định mức làm mốc tính. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1bDDFdSdcNKo8CIV_dmaYiRiRkWPLVNWk/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1bDDFdSdcNKo8CIV_dmaYiRiRkWPLVNWk/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Kho hàng** › **Cảnh báo tồn kho**, rồi bấm **Đề xuất nhập hàng** ở góc trên bên phải.

    ![Nút Đề xuất nhập hàng trên màn hình Cảnh báo tồn kho được khoanh](img/hd_07_nut_de_xuat_nhap_hang.png){ loading=lazy }

2. Chọn kho cần tính ở ô **Điểm bán / Kho**. Ô này chỉ hiện với người dùng cấp xã, tỉnh và Tổng công ty; người dùng tại điểm bán luôn tính cho chính điểm bán mình.

    ![Ô Điểm bán / Kho trên màn hình Đề xuất nhập hàng được khoanh](img/hd_08_chon_diem_ban.png){ loading=lazy }

3. Nhập **Số ngày dự phòng** — số ngày bạn muốn còn hàng thêm, ngoài thời gian chờ nhà cung cấp giao.

    ![Ô Số ngày dự phòng được khoanh](img/hd_09_so_ngay_du_phong.png){ loading=lazy }

4. Bấm **Tính gợi ý**. Hệ thống quét tồn kho và trả về bảng **Mặt hàng cần nhập bổ sung**, mặc định chọn hết các dòng.

    ![Nút Tính gợi ý được khoanh](img/hd_10_nut_tinh_goi_y.png){ loading=lazy }

5. Đọc bảng kết quả. Mỗi dòng cho biết lý do đề xuất, tồn hiện tại, số đang về, tốc độ bán, số ngày còn bán được, định mức cần đạt và số lượng đề xuất.

    ![Bảng Mặt hàng cần nhập bổ sung với các cột lý do, tồn hiện tại và số lượng đề xuất](img/hd_11_bang_goi_y.png){ loading=lazy }

6. Bỏ tích các dòng không cần nhập đợt này.

    ![Ô tích chọn dòng trên bảng gợi ý được khoanh](img/hd_12_bo_chon_dong.png){ loading=lazy }

7. Sửa lại số ở cột **Số lượng đề xuất** nếu bạn muốn khác con số hệ thống tính.

    ![Cột Số lượng đề xuất với ô nhập số được khoanh](img/hd_13_sua_so_luong.png){ loading=lazy }

8. Bấm **Tạo phiếu đề xuất** ở thanh phía trên bảng, rồi bấm **Tạo phiếu** trong hộp xác nhận.

    ![Nút Tạo phiếu đề xuất được khoanh](img/hd_14_nut_tao_phieu.png){ loading=lazy }

## Kết quả

Hệ thống báo đã tạo phiếu đề xuất kèm số mặt hàng, rồi chuyển bạn về danh sách phiếu đề xuất. Toàn bộ dòng đã chọn nằm trong **một** phiếu duy nhất ở trạng thái **Phiếu nháp**.

!!! warning "Lưu ý"

    Phiếu tạo từ gợi ý **không gắn nhà cung cấp** — nhà cung cấp chỉ được chọn ở bước đặt hàng. Đây là chủ ý, vì điểm bán không nắm được mặt hàng nào do nhà cung cấp nào cung cấp.


!!! warning "Lưu ý"

    Cột **Đang về** là số hàng đã đề xuất hoặc đã đặt nhưng chưa nhập kho, và hệ thống **đã trừ** số này khỏi số lượng đề xuất. Đừng cộng thêm lần nữa, nếu không lần sau sẽ đề xuất trùng phần đã đặt.


!!! warning "Lưu ý"

    Dòng gắn nhãn **Chưa đủ lịch sử** là mặt hàng chưa có đủ 30 ngày bán, nên hệ thống **không dùng dự báo** cho dòng đó mà chỉ áp định mức tồn. Cột **Bán/ngày** của các dòng này để trống — đó là bình thường, không phải lỗi dữ liệu.


!!! warning "Lưu ý"

    Dòng để số lượng bằng 0 sẽ không được đưa vào phiếu. Bỏ tích hết hoặc để tất cả bằng 0 thì hệ thống báo chưa chọn mặt hàng nào và không tạo phiếu.


!!! tip "Mẹo"

    Chưa bấm **Tính gợi ý** thì bảng chỉ hiện hướng dẫn, hệ thống chưa tính gì. Đổi số ngày dự phòng thì bấm lại nút này để tính lại.


!!! tip "Mẹo"

    Đưa chuột vào con số ở cột **Định mức cần đạt** để đọc chú giải: hệ thống nêu rõ thời gian chờ nhà cung cấp, kỳ dự phòng và số ngày tồn an toàn đang áp cho chính dòng đó.


!!! tip "Mẹo"

    Cột **NCC gợi ý** bị ẩn mặc định, bật ở nút cài đặt cột nếu muốn tham khảo. Cột này thường trống vì phần lớn mặt hàng chưa gán nhà cung cấp, và dù có cũng không ảnh hưởng tới phiếu.



---

<p class="kw">Từ khóa tìm kiếm: gợi ý đặt hàng, đề xuất nhập hàng tự động, tính gợi ý, định mức cần đạt, tồn dưới định mức</p>
