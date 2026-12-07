---
title: "Theo dõi nhập - xuất - tồn theo mặt hàng"
description: "Báo cáo – Theo dõi nhập - xuất - tồn theo mặt hàng"
---

# Theo dõi nhập - xuất - tồn theo mặt hàng

<span class="doc-code">Hướng dẫn 29.6 · Báo cáo</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bạn cần biết trong khoảng vài tháng, mỗi mặt hàng vào kho bao nhiêu, ra kho bao nhiêu và còn lại bao nhiêu — cả số lượng lẫn giá trị. |
| **Trước khi bắt đầu** | Bạn cần quyền xem báo cáo kho. Màn hình này không tự nạp số khi mở: phải chọn khoảng tháng rồi bấm **Xem báo cáo**. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1OVZNV1x5BKPtV6wC0IWaRhBFsXyWQl03/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1OVZNV1x5BKPtV6wC0IWaRhBFsXyWQl03/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Báo cáo** › **Nhập - Xuất - Tồn & Hiệu suất hàng hoá**.

2. Chọn khoảng tháng ở **Kỳ báo cáo (tháng)**: chọn nhanh **Tháng trước**, **Tháng này**, **3 tháng gần nhất**, **6 tháng gần nhất**, **Từ đầu năm**, hoặc điền tay hai ô **Từ tháng** và **Đến tháng**.

    ![Thanh lọc của báo cáo nhập - xuất - tồn](img/hd_15_nxt_loc.png){ loading=lazy }

3. Thu hẹp thêm nếu cần:

    - **Mã hàng / tên hàng** — gõ mã hàng, mã SKU hoặc tên hàng.
    - **Nhóm hàng** — chọn một nhóm trên cây danh mục. Chọn nhóm cha thì hệ thống tự tính cả nhóm con, không phải tích từng nhóm con.
    - **Chọn khu vực / điểm bán** — để trống là **Toàn bộ phạm vi** bạn được phép.

4. Bấm ô **Chọn khu vực / điểm bán** để mở màn hình chọn phạm vi. Màn hình chia ba cột: cấp Tổng công ty và tỉnh, cấp xã hoặc phường, rồi danh sách điểm bán. Tích **nhiều tỉnh** để xem gộp, hoặc tích **nhiều xã** trong một tỉnh, hoặc tích **từng điểm bán**. Chọn một đơn vị cấp trên nghĩa là xem toàn bộ đơn vị cấp dưới của nó. Bấm **Xác nhận** để áp dụng.

    ![Màn hình chọn khu vực và điểm bán ba cột](img/hd_16_nxt_khu_vuc.png){ loading=lazy }

5. Bấm **Xem báo cáo**.

6. Đọc sáu thẻ tổng hợp của toàn phạm vi đang lọc: **Tồn đầu kỳ**, **Tổng nhập trong kỳ**, **Tổng xuất trong kỳ**, **Điều chỉnh**, **Chênh lệch kiểm kê**, **Tồn cuối kỳ**.

7. Đọc bảng **Nhập - Xuất - Tồn theo mặt hàng**. Mỗi dòng là một mặt hàng tại một điểm bán trong một tháng, có **Tồn đầu kỳ**, **Nhập trong kỳ**, **Xuất trong kỳ**, **Điều chỉnh**, **Tồn cuối kỳ** (đủ số lượng và giá trị), **Chênh lệch kiểm kê**, **Hàng đi đường** và **Trạng thái** là **Đã chốt** hoặc **Tạm tính**.

    ![Bảng nhập - xuất - tồn theo mặt hàng](img/hd_17_nxt_bang.png){ loading=lazy }

8. Cần soi tới từng lô thì bấm thẻ **Nhập - Xuất - Tồn theo lô**; bộ lọc giữ nguyên.

    ![Thẻ nhập - xuất - tồn theo lô](img/hd_18_nxt_theo_lo.png){ loading=lazy }

9. Cần đưa số ra bảng tính thì bấm **Xuất Excel** — nút này chỉ có ở thẻ nhập - xuất - tồn.

## Kết quả

Bảng hiển thị biến động của từng mặt hàng theo đúng khoảng tháng và phạm vi đã chọn; tệp xuất ra mang tên dạng *bao-cao-nhap-xuat-ton* kèm thời điểm xuất.

!!! warning "Lưu ý"

    Cột **Hàng đi đường** tính tại **thời điểm bạn đang xem**, không theo khoảng tháng đã lọc — đây là lượng đã xuất kho nguồn mà kho đích chưa nhận. Đổi khoảng tháng thì cột này không đổi, đúng như thiết kế.


!!! warning "Lưu ý"

    Cột **Điều chỉnh** chỉ có phần giá trị, không có phần số lượng. Còn **Chênh lệch kiểm kê** là cột riêng: dương là kiểm kê thừa, âm là kiểm kê thiếu, và **không** được cộng vào phần nhập hay xuất.


!!! warning "Lưu ý"

    Đã chọn cấp **Bưu điện xã** thì chỉ được chọn tối đa **một** Bưu điện tỉnh; vi phạm thì khi bấm **Xem báo cáo** hệ thống nhắc *Khi đã chọn Bưu điện xã thì chỉ được chọn tối đa một Bưu điện tỉnh*.


!!! tip "Mẹo"

    Phạm vi lọc trộn nhiều đơn vị tính thì hệ thống hiện dòng cảnh báo và chỉ hiển thị tổng theo **giá trị** — cộng số lượng của hộp với cái và với thùng là con số vô nghĩa. Muốn có tổng theo số lượng thì lọc lại theo nhóm hàng cùng đơn vị tính.



---

<p class="kw">Từ khóa tìm kiếm: nhập xuất tồn, NXT, tồn đầu kỳ, tồn cuối kỳ, hàng đi đường, báo cáo kho theo tháng, nhập xuất tồn theo lô</p>
