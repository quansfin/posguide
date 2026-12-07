---
title: "Thu bằng điểm tích luỹ của khách"
description: "Thanh toán và biên lai – Thu bằng điểm tích luỹ của khách"
---

# Thu bằng điểm tích luỹ của khách

<span class="doc-code">Hướng dẫn 18.3.5 · Thanh toán và biên lai</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khách có điểm tích luỹ và muốn dùng điểm để trừ vào tiền của đơn. |
| **Trước khi bắt đầu** | Đơn **phải** đã gắn khách hàng định danh, và chương trình đổi điểm của chuỗi phải đang hoạt động. Thiếu một trong hai thì phương thức này không hiện trong danh sách. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1Ck8SNAjsjg0R5Nt0766j3-fe_RNkPkgC/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1Ck8SNAjsjg0R5Nt0766j3-fe_RNkPkgC/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Chọn phương thức **Thanh toán bằng điểm** ở cột trái màn hình **Thanh toán**.

    ![Phương thức Thanh toán bằng điểm ở cột trái được khoanh](img/hd_14_phuong_thuc_diem.png){ loading=lazy }

2. Đọc ba dòng thông tin của khối **Thanh toán bằng điểm tích luỹ** rồi nhập số điểm. Các trường như sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Số điểm sử dụng** | Có | Gõ số điểm khách muốn dùng. Không vượt điểm khả dụng và không vượt số điểm tương ứng với số tiền cần thanh toán |
    | **Số tiền quy đổi** | Không | Hệ thống tính bằng số điểm nhân tỉ lệ quy đổi, không sửa được |
    | **Điểm khả dụng** | Không | Điểm còn dùng được của khách, hệ thống lấy từ hồ sơ khách |
    | **Quy đổi** | Không | Tỉ lệ đổi điểm, dạng một điểm bằng bao nhiêu tiền. Do chương trình đổi điểm quy định |
    | **Tổng cần thanh toán** | Không | Số tiền phải thu của đơn, để bạn đối chiếu với tiền quy đổi được |

    *Bảng: Các trường của khối Thanh toán bằng điểm tích luỹ*{ .tbl-cap }

    ![Ô Số điểm sử dụng trong khối Thanh toán bằng điểm tích luỹ được khoanh](img/hd_15_o_so_diem_su_dung.png){ loading=lazy }

3. Bấm **Xác nhận thanh toán** ở chân màn hình.

    ![Nút Xác nhận thanh toán ở chân màn hình được khoanh](img/hd_09_nut_xac_nhan_thanh_toan.png){ loading=lazy }

4. Hệ thống có thể yêu cầu khách xác thực bằng mã gửi về điện thoại. Nhập đủ 6 số mã vào màn hình **Xác thực OTP thanh toán điểm** rồi xác nhận.

## Kết quả

Điểm của khách bị trừ đúng số bạn nhập, phần tiền quy đổi được ghi vào đơn. Số tiền quy đổi nhỏ hơn tổng cần thanh toán thì phần còn lại phải thu bằng phương thức khác.

!!! warning "Lưu ý"

    Điểm quy đổi thường **không đủ** cho cả đơn. Phần còn lại vẫn phải thu — dùng phương thức **Đa phương thức** để vừa trừ điểm vừa thu tiền trong một lần, đừng thu hai lần rời rạc.


!!! warning "Lưu ý"

    Các thông báo hay gặp và ý nghĩa: **Chương trình đổi điểm đang tắt** là chuỗi chưa bật đổi điểm; **Vui lòng chọn khách hàng để thanh toán bằng điểm** là đơn còn là đơn khách lẻ; **Chưa có cấu hình quy đổi điểm tích luỹ** là thiếu tỉ lệ quy đổi; **Số điểm thanh toán vượt quá điểm khả dụng** là nhập nhiều hơn điểm khách có.


!!! warning "Lưu ý"

    Khách chưa có số điện thoại trong hồ sơ thì không nhận được mã xác thực — hệ thống báo **Khách hàng chưa có số điện thoại để nhận OTP**. Phải bổ sung số điện thoại vào hồ sơ khách trước.


!!! tip "Mẹo"

    Nhắc khách xem dòng **Điểm khả dụng** ngay trên màn hình. Con số này đã trừ phần điểm đang bị giữ ở các đơn khác, nên đáng tin hơn số khách tự nhớ.



---

<p class="kw">Từ khóa tìm kiếm: thanh toán bằng điểm, đổi điểm, điểm tích luỹ, điểm khả dụng, quy đổi điểm</p>
