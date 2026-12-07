---
title: "Xoá một phiếu thu lập sai"
description: "Phiếu thu – Xoá một phiếu thu lập sai"
---

# Xoá một phiếu thu lập sai

<span class="doc-code">Hướng dẫn 26.4 · Phiếu thu</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi một phiếu thu bị lập nhầm — trùng phiếu, sai điểm bán, hoặc khoản tiền thực tế không phát sinh — và cần đưa phiếu ra khỏi danh sách đồng thời huỷ ghi nhận quỹ. |
| **Trước khi bắt đầu** | Bạn cần quyền sửa phiếu thu chi. Xác nhận với người lập phiếu rằng khoản thu này thực sự không phát sinh; cân nhắc **sửa lại phiếu** thay vì xoá nếu chỉ sai vài thông tin. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1tiffe4pYweqjs5ao1XLUQymvAK_G1M5s/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1tiffe4pYweqjs5ao1XLUQymvAK_G1M5s/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Tài chính** › **Phiếu thu** và tìm dòng phiếu cần xoá.

2. Bấm biểu tượng **dấu nhân** màu đỏ ở cột **Hành động** của dòng đó.

    ![Biểu tượng bút chì, máy in và dấu nhân ở cột Hành động được khoanh](img/hd_04_hanh_dong_dong.png){ loading=lazy }

3. Hệ thống hỏi *"Hành động này sẽ không thể hoàn tác, bạn có chắc chắn muốn xóa?"*. Bấm **Đồng ý** để xoá, hoặc **Hủy** để giữ nguyên phiếu.

    ![Hộp xác nhận xoá phiếu thu với nút Đồng ý được khoanh](img/hd_60_xac_nhan_xoa.png){ loading=lazy }

## Kết quả

Hệ thống báo *"Xóa thành công"* và làm mới danh sách. Phiếu biến mất khỏi danh sách, không còn tính vào dòng **Tổng tiền thu**, và khoản ghi nhận quỹ tương ứng bị huỷ — số dư quỹ giảm đúng bằng số tiền trên phiếu.

!!! warning "Lưu ý"

    **Xoá là thao tác không hoàn tác được từ giao diện.** Dữ liệu phiếu vẫn được hệ thống lưu lại để tra soát, nhưng bạn không tự khôi phục phiếu về danh sách được — muốn ghi nhận lại khoản thu thì phải lập một phiếu mới.


!!! warning "Lưu ý"

    Xoá phiếu là **huỷ luôn ghi nhận quỹ**, số dư quỹ giảm ngay. Đây là lý do phải chắc chắn khoản tiền thực sự không phát sinh trước khi xoá.


!!! warning "Lưu ý"

    **Phiếu do hệ thống tự sinh không xoá được** — biểu tượng dấu nhân trên dòng đó ở trạng thái mờ. Cố gửi yêu cầu xoá thì hệ thống từ chối với thông báo *"Không được xoá phiếu thu được tạo bởi hệ thống"*. Với phiếu thu tiền bán hàng, thông báo là *"Không được xoá phiếu thu tiền bán hàng"*.


!!! warning "Lưu ý"

    Muốn huỷ một khoản thu phát sinh từ bán hàng thì phải xử lý ở phân hệ **Bán hàng** (huỷ hoặc hoàn đơn), không xoá ở đây.


!!! tip "Mẹo"

    Phiếu chỉ sai số tiền, sai danh mục hay sai đối tượng thì **sửa lại** thay vì xoá — hệ thống tự điều chỉnh ghi nhận quỹ theo dữ liệu mới, và bạn giữ được mã phiếu cùng lịch sử thao tác.



---

<p class="kw">Từ khóa tìm kiếm: xoá phiếu thu, huỷ phiếu thu, phiếu thu lập sai</p>
