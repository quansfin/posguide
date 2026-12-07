---
title: "Lọc để tìm đúng thao tác cần kiểm tra"
description: "Lịch sử thao tác người dùng – Lọc để tìm đúng thao tác cần kiểm tra"
---

# Lọc để tìm đúng thao tác cần kiểm tra

<span class="doc-code">Hướng dẫn 33.2 · Lịch sử thao tác người dùng</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Bạn đang tra soát một sự việc cụ thể — giá bán bị đổi bất thường, một đơn vị biến mất khỏi cây tổ chức, một chương trình khuyến mại bị tắt — và cần lọc ra đúng vài dòng liên quan thay vì cuộn qua toàn bộ danh sách. |
| **Trước khi bắt đầu** | Đang ở màn hình lịch sử thao tác người dùng. Nên biết trước ít nhất một trong ba điều: dữ liệu nào bị đổi, ai có thể đã đổi, hoặc khoảng thời gian sự việc xảy ra. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1H12AWmrCOEkHGsyyztPw6v3fFVbDMBSp/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1H12AWmrCOEkHGsyyztPw6v3fFVbDMBSp/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Cần tìm theo người: gõ tên hoặc mã nhân viên vào ô **Tìm theo tên người thao tác** ở đầu hàng lọc. Hệ thống tự lọc lại sau khi bạn ngừng gõ, không cần bấm nút tìm.

    ![Ô Tìm theo tên người thao tác trên hàng bộ lọc được khoanh](img/hd_04_o_tim_nguoi.png){ loading=lazy }

2. Cần thu hẹp theo lĩnh vực dữ liệu: chọn một giá trị ở ô **Nhóm nghiệp vụ**.

    ![Ô Nhóm nghiệp vụ đang mở danh sách lựa chọn, được khoanh](img/hd_05_o_nhom_nghiep_vu.png){ loading=lazy }

3. Cần thu hẹp theo loại việc: chọn một giá trị ở ô **Hành động**, ví dụ **Xóa** để soi riêng các thao tác xoá dữ liệu.

    ![Ô Hành động đang mở danh sách lựa chọn, được khoanh](img/hd_06_o_hanh_dong.png){ loading=lazy }

4. Cần khoanh vùng thời gian: bấm ô **Từ ngày** – **Đến ngày** rồi chọn khoảng thời gian cần xem.

    ![Ô chọn khoảng thời gian Từ ngày Đến ngày được khoanh](img/hd_07_o_thoi_gian.png){ loading=lazy }

5. Đọc kết quả. Các điều kiện lọc cộng dồn với nhau: chọn cả nhóm nghiệp vụ lẫn hành động thì chỉ còn dòng thoả **cả hai**.

    ![Danh sách sau khi lọc theo nhóm nghiệp vụ Bảng giá sản phẩm](img/hd_08_ket_qua_loc.png){ loading=lazy }

6. Bỏ một điều kiện: bấm dấu nhân nhỏ ở góc phải ô lọc đó. Bỏ hết điều kiện thì danh sách trở lại đầy đủ.

## Kết quả

Bảng chỉ còn các thao tác thoả toàn bộ điều kiện bạn đặt, và luôn quay về trang đầu sau mỗi lần đổi bộ lọc, nên bạn không bị sót dòng do vẫn đang đứng ở trang cũ.

!!! warning "Lưu ý"

    Ô tìm theo tên khớp **một phần**, không phân biệt chữ hoa chữ thường, và tìm được cả theo mã nhân viên. Nhưng nếu không nhân viên nào trong chuỗi khớp từ khoá, kết quả trả về **rỗng** — bảng trống lúc này nghĩa là gõ sai tên, không phải người đó chưa từng thao tác.


!!! warning "Lưu ý"

    Bộ lọc không nới rộng được phạm vi xem. Dù bạn không chọn điều kiện nào, danh sách vẫn chỉ gồm đơn vị bạn và các đơn vị trực thuộc.


!!! warning "Lưu ý"

    Bảng hiện **Không có dữ liệu** khi không dòng nào khớp bộ lọc. Trước khi kết luận "thao tác đó không xảy ra", hãy nới khoảng thời gian và bỏ bớt điều kiện — khoảng thời gian hẹp là nguyên nhân thường gặp nhất.


   ![Bảng lịch sử thao tác ở trạng thái không có dữ liệu](img/hd_09_khong_co_du_lieu.png){ loading=lazy }

!!! tip "Mẹo"

    Khi chưa biết ai đã sửa, hãy lọc theo **Nhóm nghiệp vụ** cộng khoảng thời gian trước, rồi mới nhìn cột **Người thao tác** — nhanh hơn là đoán tên rồi gõ vào ô tìm kiếm.



---

<p class="kw">Từ khóa tìm kiếm: lọc lịch sử, tìm người thao tác, nhóm nghiệp vụ, hành động, khoảng thời gian, ai đã sửa bảng giá</p>
