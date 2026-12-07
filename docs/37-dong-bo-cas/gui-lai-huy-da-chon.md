---
title: "Gửi lại hoặc huỷ chứng từ đã chọn"
description: "Đồng bộ chứng từ sang CAS – Gửi lại hoặc huỷ chứng từ đã chọn"
---

# Gửi lại hoặc huỷ chứng từ đã chọn

<span class="doc-code">Hướng dẫn 37.3 · Đồng bộ chứng từ sang CAS</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi CAS báo thiếu hoặc lệch một vài chứng từ cụ thể (gửi lại), hoặc cần CAS xoá các dòng của chứng từ không còn hiệu lực (huỷ). |
| **Trước khi bắt đầu** | Bạn cần quyền xử lý đồng bộ CAS. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1kmeUk7bx1jAw01e0cfASBMGVGa_zut8j/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1kmeUk7bx1jAw01e0cfASBMGVGa_zut8j/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Ở thẻ **Chứng từ** hoặc **Lỗi / hỏng**, tích chọn các chứng từ cần xử lý.

2. Bấm **Gửi lại (n)** hoặc **Huỷ chứng từ (n)** — n là số chứng từ đã chọn.

    ![Ba chứng từ đã chọn, nút Gửi lại (3) và Huỷ chứng từ (3) được khoanh](img/hd_04_chon_gui_lai.png){ loading=lazy }

3. Nhập **Lý do** rồi bấm **Xác nhận**.

    ![Hộp xác nhận gửi lại, ô Lý do được khoanh](img/hd_05_nhap_ly_do.png){ loading=lazy }

## Kết quả

Hệ thống báo "&lt;thao tác>: n chứng từ vào hàng chờ — trạng thái cập nhật sau ít phút". Gửi lại: thông điệp được dựng lại từ dữ liệu gốc. Huỷ: thông điệp đổi thành loại **Huỷ**, CAS xoá các dòng của chứng từ.

!!! warning "Lưu ý"

    **Lý do bắt buộc** (tối đa 500 ký tự) và được ghi vào nhật ký thao tác.


!!! warning "Lưu ý"

    Gửi lại luôn đưa vào hàng chờ **kể cả khi nội dung không đổi**. Chứng từ không còn đủ điều kiện (đơn chưa chốt, trước mốc bắt đầu đồng bộ) thì kết quả "Không đủ điều kiện".


!!! warning "Lưu ý"

    Huỷ chứng từ chưa từng gửi sang CAS thì không cần: "Chứng từ chưa từng vào hàng chờ CAS — không cần phát huỷ".


!!! tip "Mẹo"

    Đơn bán và các phiếu trả của cùng đơn luôn sang CAS đúng thứ tự, nên gửi lại cả đơn lẫn phiếu trả một lượt là an toàn.



---

<p class="kw">Từ khóa tìm kiếm: gửi lại CAS, huỷ chứng từ CAS, lý do, hàng chờ</p>
