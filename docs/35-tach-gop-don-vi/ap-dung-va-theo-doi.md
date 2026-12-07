---
title: "Áp dụng quyết định và theo dõi kết quả"
description: "Tách, gộp đơn vị – Áp dụng quyết định và theo dõi kết quả"
---

# Áp dụng quyết định và theo dõi kết quả

<span class="doc-code">Hướng dẫn 35.6 · Tách, gộp đơn vị</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Sau ngày hiệu lực, để kiểm tra quyết định đã áp dụng đủ chưa; hoặc khi quyết định **Áp dụng lỗi** / có bước sau áp dụng bị lỗi cần chạy lại. |
| **Trước khi bắt đầu** | Bạn cần quyền duyệt. Đã tới ngày hiệu lực. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/11haN-S2Mjdpk3z_YelTMdsqfXVQzWQMm/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/11haN-S2Mjdpk3z_YelTMdsqfXVQzWQMm/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Bấm vào số quyết định **Đã áp dụng** để xem bảng **Các bước sau áp dụng**: mỗi bước (công nợ nội bộ, chứng từ dở dang, cấu hình, đồng bộ cửa hàng, cấu hình hoá đơn điện tử, kết chuyển số dư sổ, chuyển pod…) có kết quả DONE (xong), FAILED (lỗi), PENDING (đang chờ) hoặc SKIPPED (bỏ qua) kèm chi tiết.

    ![Chi tiết quyết định đã áp dụng với bảng các bước sau áp dụng](img/hd_18_chi_tiet_ap_dung.png){ loading=lazy }

2. Quyết định **Áp dụng lỗi**: đọc dòng **Lỗi áp dụng** trong chi tiết, xử lý nguyên nhân, rồi bấm **Áp dụng** và xác nhận **Áp dụng ngay**.

    ![Nút Áp dụng trên dòng quyết định được khoanh](img/hd_17_nut_ap_dung.png){ loading=lazy }

3. Quyết định **Đã áp dụng** có bước FAILED: xử lý nguyên nhân rồi bấm **Chạy lại** và xác nhận **Chạy lại bước lỗi**.

    ![Nút Chạy lại trên dòng quyết định đã áp dụng được khoanh](img/hd_19_nut_chay_lai.png){ loading=lazy }

## Kết quả

Hệ thống báo "Đã chạy áp dụng". Mở lại chi tiết để thấy kết quả các bước cập nhật.

!!! warning "Lưu ý"

    Bấm **Áp dụng** trước ngày hiệu lực sẽ bị từ chối — hệ thống tự áp dụng lúc 00:05 ngày hiệu lực.


!!! warning "Lưu ý"

    Áp dụng lỗi thì cây tổ chức **không thay đổi gì**; chỉ phần công nợ nội bộ đã kết chuyển được giữ và không ghi trùng khi áp dụng lại. Quyết định **Áp dụng lỗi** chỉ chạy lại bằng tay.


!!! warning "Lưu ý"

    Sau khi áp dụng, người dùng thuộc đơn vị mới và đơn vị nhận nhân sự bị **đăng xuất** và phải đăng nhập lại để nhận đơn vị mới.


!!! warning "Lưu ý"

    Bước sau áp dụng lỗi không làm hỏng các bước khác; hệ thống **tự chạy lại mỗi giờ**. Kết chuyển số dư sổ lỗi khi tháng đã khoá sổ hoặc sổ không cân — cần kế toán xử lý.


!!! warning "Lưu ý"

    Điểm bán phải chuyển sang pod mới bị **khoá ghi** trong lúc chuyển: lưu bất kỳ chứng từ nào cũng báo "Điểm bán đang chuyển dữ liệu do tách / gộp đơn vị, tạm thời không ghi được — vui lòng thử lại sau". Hệ thống tự mở khoá khi chuyển xong.


!!! tip "Mẹo"

    Bảng chứng từ / kết chuyển đã xử lý cho biết từng chứng từ đã huỷ, giao hay để chạy nốt, và từng cửa hàng chuyển pod tới bước nào.



---

<p class="kw">Từ khóa tìm kiếm: áp dụng quyết định, áp dụng ngay, áp dụng lỗi, chạy lại, các bước sau áp dụng, kết chuyển, chuyển pod</p>
