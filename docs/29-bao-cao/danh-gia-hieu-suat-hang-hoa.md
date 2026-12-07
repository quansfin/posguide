---
title: "Đánh giá vòng quay và số ngày tồn kho"
description: "Báo cáo – Đánh giá vòng quay và số ngày tồn kho"
---

# Đánh giá vòng quay và số ngày tồn kho

<span class="doc-code">Hướng dẫn 29.8 · Báo cáo</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bạn cần biết hàng trong kho quay được bao nhiêu vòng trong kỳ và một đơn vị hàng nằm kho trung bình bao nhiêu ngày, để quyết định giảm hay tăng lượng nhập. |
| **Trước khi bắt đầu** | Đặt xong khoảng tháng và phạm vi ở thanh lọc dùng chung — xem cách khai ở công việc [Theo dõi nhập - xuất - tồn theo mặt hàng](../29-bao-cao/theo-doi-nhap-xuat-ton.md). |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

## Các bước thực hiện


1. Vào **Báo cáo** › **Nhập - Xuất - Tồn & Hiệu suất hàng hoá**, khai bộ lọc rồi bấm **Xem báo cáo**.

2. Bấm thẻ **Hiệu suất hàng hoá**.

3. Chọn cách tính tồn bình quân: **Đầu kỳ + cuối kỳ** lấy trung bình tồn đầu kỳ và tồn cuối kỳ; **Trung bình nhiều điểm** lấy theo chuỗi tồn cuối của từng tháng trong khoảng. Đổi lựa chọn là toàn bộ chỉ tiêu vòng quay tính lại.

    ![Hai cách tính tồn bình quân và khối công thức đang áp dụng](img/hd_21_hieu_suat_cach_tinh.png){ loading=lazy }

4. Đọc khối **Công thức đang áp dụng** ở đầu thẻ để biết hệ thống đang tính vòng quay theo công thức nào, và đọc khối **Lưu ý chất lượng dữ liệu trong trang này** nếu có.

5. Đọc bảng theo từng mặt hàng: **Bán thuần (SL)**, **Giá vốn hàng bán**, **Tồn bình quân (SL)**, **Tồn bình quân (giá trị)**, **Vòng quay (SL)**, **Vòng quay (giá trị)**, **Số ngày tồn kho** và **Vòng quay quy năm**.

    ![Bảng hiệu suất hàng hoá theo từng mặt hàng](img/hd_22_hieu_suat_bang.png){ loading=lazy }

## Kết quả

Bạn có vòng quay và số ngày tồn kho của từng mặt hàng trong đúng kỳ và phạm vi đã lọc, so sánh được giữa các mặt hàng trong cùng một cách tính.

!!! warning "Lưu ý"

    Mặt hàng có tồn bình quân bằng 0 thì cột vòng quay ghi **Không xác định** chứ không ghi 0 — chia cho 0 không có nghĩa. Mặt hàng không suy được đơn giá vốn thì cột **Giá vốn hàng bán** và **Vòng quay (giá trị)** để trống, kèm cảnh báo chất lượng dữ liệu; đừng đọc ô trống thành "vòng quay bằng không".


!!! warning "Lưu ý"

    Giá vốn dùng ở thẻ này là số **phân bổ theo tỉ lệ** nên vòng quay theo giá trị chỉ mang tính xấp xỉ. Dùng nó để so sánh tương đối giữa các mặt hàng thì hợp lý; đưa vào báo cáo kế toán thì phải lấy số từ **Báo cáo kho** đã chốt.


!!! tip "Mẹo"

    So sánh hai kỳ dài ngắn khác nhau thì đọc cột **Vòng quay quy năm** thay vì **Vòng quay (giá trị)** — cột này đã quy đổi về một năm nên một kỳ hai tháng và một kỳ sáu tháng đặt cạnh nhau được.



---

<p class="kw">Từ khóa tìm kiếm: vòng quay hàng hoá, số ngày tồn kho, tồn bình quân, hiệu suất hàng hoá, vòng quay quy năm</p>
