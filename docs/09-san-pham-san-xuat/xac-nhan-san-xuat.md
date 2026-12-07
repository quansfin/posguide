---
title: "Xác nhận sản xuất"
description: "Sản phẩm sản xuất – Xác nhận sản xuất"
---

# Xác nhận sản xuất

<span class="doc-code">Hướng dẫn 09.3 · Sản phẩm sản xuất</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi đã sản xuất xong trên thực tế và muốn hệ thống trừ nguyên liệu, nhập thành phẩm vào kho theo đúng phiếu đã lập. |
| **Trước khi bắt đầu** | Phiếu phải đang ở trạng thái **Nháp** và có ít nhất một thành phẩm. Nguyên liệu phải còn đủ tồn **tại thời điểm xác nhận** — tồn có thể đã bị bán hoặc chuyển đi từ lúc lập phiếu. Bạn cần quyền tạo phiếu sản xuất. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1uGts_ag96KxHMfU36r8JssXr6j0oJ_eo/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1uGts_ag96KxHMfU36r8JssXr6j0oJ_eo/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Kho hàng** › **Sản xuất sản phẩm** và tìm phiếu cần xác nhận trong danh sách.

2. Bấm **Xác nhận** ở cột **Thao tác** của dòng phiếu đó. Nút này chỉ hiện với phiếu **Nháp**.

    ![Nút Xác nhận trên dòng phiếu nháp](img/hd_21_nut_xac_nhan_phieu.png){ loading=lazy }

3. Hệ thống hỏi lại *Xác nhận sản xuất? Hệ thống sẽ xuất nguyên liệu và nhập thành phẩm.* Bấm **Xác nhận** để thực hiện, hoặc **Hủy** để bỏ qua.

    ![Hộp thoại hỏi lại trước khi xác nhận sản xuất](img/hd_22_hop_thoai_xac_nhan.png){ loading=lazy }

4. Kiểm tra lại dòng phiếu trong danh sách: trạng thái phải chuyển sang **Hoàn thành** và tổng giá vốn được cập nhật theo giá vốn thực.

    ![Phiếu đã chuyển sang trạng thái Hoàn thành](img/hd_23_phieu_hoan_thanh.png){ loading=lazy }

## Kết quả

Hệ thống báo *Xác nhận sản xuất thành công*. Nguyên liệu bị trừ khỏi kho theo đúng lô và serial đã chọn, thành phẩm được nhập kho với giá vốn bằng tổng chi phí nguyên liệu chia cho số lượng làm ra. Phiếu chuyển sang **Hoàn thành**, ghi lại người và thời gian xác nhận. Nút **Xác nhận** biến mất khỏi dòng phiếu.

!!! warning "Lưu ý"

    Đây là thao tác **không hoàn tác được**. Hệ thống chưa có chức năng sửa phiếu, hủy phiếu hay trả lại tồn sau khi xác nhận. Xác nhận nhầm thì phải xử lý bằng nghiệp vụ kho khác, chẳng hạn kiểm kho để đưa tồn về đúng.


!!! warning "Lưu ý"

    Một lần xác nhận sinh ra **hai chứng từ kho** ở màn hình Nhập xuất kho: một phiếu xuất mang mã phiếu sản xuất kèm đuôi **-NL** cho phần nguyên liệu, và một phiếu nhập kèm đuôi **-TP** cho phần thành phẩm. Thấy hai chứng từ này là bình thường, không phải nhập trùng.


!!! warning "Lưu ý"

    Tổng giá vốn sau khi xác nhận thường **lệch** so với con số lúc phiếu còn **Nháp**. Số lúc nháp là ước tính theo giá vốn hiện tại; số sau khi xác nhận là giá vốn thực của đúng những lô đã xuất.


!!! warning "Lưu ý"

    Nguyên liệu bị hụt tồn trong khoảng thời gian từ lúc lập phiếu đến lúc xác nhận thì hệ thống báo lỗi và **không** hoàn tất — không có chuyện trừ được một nửa. Hãy nhập bổ sung nguyên liệu rồi xác nhận lại.


!!! tip "Mẹo"

    Nên xác nhận ngay sau khi sản xuất xong. Để phiếu nháp qua nhiều ngày thì tồn và giá vốn của nguyên liệu đã đổi, số liệu trên phiếu không còn phản ánh đúng lúc làm.


!!! tip "Mẹo"

    Giao dịch sản xuất là nội bộ nên **không phát sinh công nợ** với ai. Hai chứng từ kho sinh ra đều ở trạng thái đã thanh toán đủ.



---

<p class="kw">Từ khóa tìm kiếm: xác nhận sản xuất, hoàn thành phiếu sản xuất, trừ nguyên liệu, nhập thành phẩm vào kho</p>
