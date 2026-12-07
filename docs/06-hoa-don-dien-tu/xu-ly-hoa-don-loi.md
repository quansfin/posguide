---
title: "Sửa thông tin và xuất lại hóa đơn lỗi phát hành"
description: "Hóa đơn điện tử – Sửa thông tin và xuất lại hóa đơn lỗi phát hành"
---

# Sửa thông tin và xuất lại hóa đơn lỗi phát hành

<span class="doc-code">Hướng dẫn 06.4 · Hóa đơn điện tử</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi hóa đơn ở trạng thái **Lỗi phát hành** — thường do thông tin người mua sai (mã số thuế, tên đơn vị) hoặc do cấu hình đơn vị — và cần sửa rồi phát hành lại. |
| **Trước khi bắt đầu** | Đọc nguyên nhân lỗi ghi dưới cột **Trạng thái**. Lỗi do Bưu điện Tỉnh chưa khai báo mã số thuế hoặc chưa kết nối phải được quản trị viên xử lý trước (xem [Kết nối phần mềm hóa đơn điện tử cho đơn vị phát hành](../06-hoa-don-dien-tu/ket-noi-hoa-don-dien-tu.md)). |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1SrAgi1yrDqR3jvL26dc2K5ZhFgTWuqA0/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1SrAgi1yrDqR3jvL26dc2K5ZhFgTWuqA0/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Hóa đơn điện tử** › **Theo dõi hóa đơn**, bấm **Xem hóa đơn lỗi** trên khung cảnh báo đỏ để lọc hóa đơn lỗi phát hành.

2. Bấm **Xuất HĐ** ở cột **Thao tác** của hóa đơn lỗi. Màn hình **Sửa thông tin và xuất HĐ** mở ra, đầu màn hình ghi **Nguyên nhân lỗi**.

    ![Nút Xuất HĐ trên dòng hóa đơn Lỗi phát hành](img/hd_40_nut_xuat_hd.png){ loading=lazy }

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Đối tượng mua** | Có | **Cá nhân** hoặc **Doanh nghiệp (có MST)**. Quyết định các trường bên dưới. |
| **Mã số thuế** | Có | Chỉ hiện với doanh nghiệp. 10 chữ số, hoặc 10 chữ số kèm 3 chữ số đơn vị trực thuộc, ví dụ 0100686209-001. |
| **Tên đơn vị** | Có | Chỉ hiện với doanh nghiệp. Tối đa 255 ký tự. |
| **Địa chỉ đơn vị** | Có | Chỉ hiện với doanh nghiệp. Chỉ gồm chữ, số và các dấu , . / -; tối đa 500 ký tự. |
| **Người mua hàng** | Không | Chỉ hiện với doanh nghiệp. Tên người đại diện mua, chỉ gồm chữ và dấu cách. |
| **Họ và tên** | Không | Chỉ hiện với cá nhân. Chỉ gồm chữ và dấu cách. |
| **CCCD** | Không | Chỉ hiện với cá nhân. Đúng 12 chữ số. |
| **Email nhận hóa đơn** | Không | Đúng định dạng email, tối đa 100 ký tự. Hóa đơn phát hành xong được gửi tới địa chỉ này. |
| **Số điện thoại** | Không | 10 chữ số bắt đầu bằng 0, hoặc dạng +84. |
| **Địa chỉ** | Không | Chỉ hiện với cá nhân. Quy tắc như **Địa chỉ đơn vị**. |

*Bảng: Các trường của màn hình Sửa thông tin và xuất HĐ*{ .tbl-cap }

3. Sửa các trường sai theo nguyên nhân lỗi, bắt đầu từ **Đối tượng mua**.

    ![Màn hình Sửa thông tin và xuất HĐ với Nguyên nhân lỗi ở đầu](img/hd_41_sua_thong_tin.png){ loading=lazy }

4. Bấm **Xem trước HĐ** nếu muốn kiểm bản nháp, rồi bấm **Xuất HĐ** ở chân màn hình.

## Kết quả

Hệ thống gửi lại hóa đơn sang phần mềm hóa đơn điện tử. Dòng hóa đơn chuyển sang **Đang xử lý** rồi **Đã phát hành** khi có kết quả; nếu vẫn thất bại, hóa đơn giữ **Lỗi phát hành** kèm nguyên nhân mới.

!!! warning "Lưu ý"

    Màn hình ghi **Lỗi cấu hình đơn vị** ở đầu thì nút **Xuất HĐ** bị khóa — lỗi nằm ở mã số thuế hoặc kết nối của đơn vị, sửa thông tin người mua không giải quyết được. Báo quản trị viên sửa cấu hình trước.


!!! warning "Lưu ý"

    Với cá nhân, mọi trường đều không bắt buộc; bỏ trống hết thì hóa đơn ghi người mua là **người tiêu dùng**. Chứng từ điều chỉnh (trả, đổi hàng) bị lỗi thì **Xuất HĐ** phát hành lại theo phiếu trả, người mua giữ theo hóa đơn gốc, không mở màn hình sửa.


!!! tip "Mẹo"

    Hệ thống cũng tự phát hành lại theo lịch với số lần giới hạn; hết số lần mà vẫn lỗi thì hóa đơn nằm lại ở **Lỗi phát hành** chờ bạn xử lý.



---

<p class="kw">Từ khóa tìm kiếm: xuất HĐ, phát hành lại hóa đơn, hóa đơn lỗi, sửa thông tin người mua, sửa mã số thuế, lỗi phát hành</p>
