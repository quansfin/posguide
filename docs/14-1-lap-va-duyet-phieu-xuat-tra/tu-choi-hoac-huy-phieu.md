---
title: "Từ chối hoặc huỷ phiếu xuất trả"
description: "Lập và duyệt phiếu xuất trả – Từ chối hoặc huỷ phiếu xuất trả"
---

# Từ chối hoặc huỷ phiếu xuất trả

<span class="doc-code">Hướng dẫn 14.1.5 · Lập và duyệt phiếu xuất trả</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi điểm bán lập nhầm phiếu và muốn bỏ, hoặc khi cấp duyệt xét thấy đề nghị trả hàng không hợp lệ và cần trả phiếu về. |
| **Trước khi bắt đầu** | Phiếu phải đang ở một trong ba trạng thái **Chờ duyệt**, **Xã đã duyệt** hoặc **Đã duyệt**. Phiếu đã gom, đã tách hoặc đã xử lý thì không huỷ và không từ chối được nữa. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1bcDITRTzh1l7Ak2wbt_g_bTwpfn3V7xP/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1bcDITRTzh1l7Ak2wbt_g_bTwpfn3V7xP/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Kho hàng** › **Xuất trả NCC**, tìm dòng phiếu rồi bấm **Xử lý** ở cột **Hành động**.

2. Chọn việc ở cuối menu: người dùng cấp điểm bán thấy **Huỷ phiếu**, người dùng cấp xã, tỉnh hoặc Tổng công ty thấy **Từ chối**.

    ![Menu Xử lý với việc Từ chối được khoanh](img/hd_22_menu_tu_choi.png){ loading=lazy }

3. Với **Từ chối**: gõ **Lý do từ chối** vào ô văn bản trong hộp xác nhận, rồi bấm **Từ chối**. Với **Huỷ phiếu**: bấm **Huỷ phiếu** trong hộp xác nhận, không cần nhập lý do.

    ![Hộp xác nhận Từ chối phiếu trả với ô Lý do từ chối](img/hd_23_xac_nhan_tu_choi.png){ loading=lazy }

## Kết quả

Hệ thống báo **Đã từ chối phiếu** hoặc **Đã huỷ phiếu**. Phiếu đổi nhãn sang **Từ chối** hoặc **Đã huỷ** trên danh sách và không còn nút thao tác nào ngoài **Chi tiết**.

![Màn hình danh sách với phiếu đã đổi trạng thái](img/hd_01_man_hinh_danh_sach.png){ loading=lazy }

!!! warning "Lưu ý"

    **Huỷ** và **Từ chối** là hai việc khác nhau. Điểm bán huỷ phiếu của chính mình, phiếu thành **Đã huỷ**. Cấp duyệt từ chối phiếu của cấp dưới, phiếu thành **Từ chối** và mang theo lý do để điểm bán biết đường sửa. Cùng một nút ở cuối menu **Xử lý** nhưng đổi nhãn theo cấp của người đang đăng nhập.


!!! warning "Lưu ý"

    Từ chối phiếu ở trạng thái **Đã duyệt** thì số hàng đã bị khoá tồn được hoàn về kho điểm bán. Trên dải vòng đời phiếu, mốc duyệt đang dở chuyển sang màu đỏ để thấy phiếu dừng ở đâu.


!!! warning "Lưu ý"

    Bỏ trống **Lý do từ chối** sẽ bị chặn với thông báo "Vui lòng nhập lý do từ chối". Lý do gõ chỉ có khoảng trắng cũng bị coi là bỏ trống.


!!! tip "Mẹo"

    Muốn bỏ vài dòng hàng chứ không bỏ cả phiếu thì đừng từ chối. Ở màn hình duyệt, hạ **SL duyệt** của những dòng đó xuống 0 rồi vẫn bấm **Duyệt** — phần cắt bớt tự hoàn về kho điểm bán, phần còn lại đi tiếp.



---

<p class="kw">Từ khóa tìm kiếm: huỷ phiếu trả, từ chối phiếu, lý do từ chối, huỷ yêu cầu trả hàng</p>
