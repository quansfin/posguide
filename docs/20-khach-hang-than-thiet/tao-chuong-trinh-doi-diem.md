---
title: "Tạo chương trình đổi điểm"
description: "Khách hàng thân thiết – Tạo chương trình đổi điểm"
---

# Tạo chương trình đổi điểm

<span class="doc-code">Hướng dẫn 20.2 · Khách hàng thân thiết</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi điểm bán muốn khách dùng điểm đã tích để được giảm trừ tiền trên đơn, và bạn phải khai một điểm đổi được bao nhiêu tiền. |
| **Trước khi bắt đầu** | Điểm bán của bạn chưa có chương trình đổi điểm — ô **Chương trình đổi điểm** đang hiện liên kết **Thêm chương trình đổi điểm**. Nên có sẵn chương trình tích điểm trước, vì khách phải tích được điểm thì mới có gì để đổi. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1ElWaIIm29Fs2_ObALc1vdt25z1UkzYPa/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1ElWaIIm29Fs2_ObALc1vdt25z1UkzYPa/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Loyalty** › **Chiến dịch Loyalty**, rồi bấm **Thêm chương trình đổi điểm** ở giữa ô bên phải.

    ![Liên kết Thêm chương trình đổi điểm ở ô bên phải được khoanh](img/hd_17_nut_them_doi_diem.png){ loading=lazy }

    Màn hình **Tạo chương trình đổi điểm** mở ra với các trường sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Sử dụng chương trình đổi điểm** | Không | Công tắc bật/tắt hiệu lực chương trình, bật sẵn khi tạo mới |
    | **Điểm thành viên** | Không | Cố định bằng 1, không sửa được |
    | **Số tiền chi tiêu** | Có | Giá trị ưu đãi khách nhận được khi đổi 1 điểm. Phải lớn hơn 0; nhập 0 hoặc bỏ trống báo "Số tiền chi tiêu phải lớn hơn 0" |
    | **Thời gian bắt đầu** | Có | Khoảng ngày. Ngày bắt đầu bắt buộc, mặc định là ngày hôm nay; để trống ô ngày kết thúc nghĩa là chạy không giới hạn. Bỏ trống báo "Vui lòng chọn thời gian bắt đầu" |
    | **Giá trị đơn hàng tối thiểu** | Không | Ô tích. Tích rồi mới nhập được ô số tiền bên cạnh |
    | Ô số tiền cạnh **Giá trị đơn hàng tối thiểu** | Không | Đơn dưới mức này không được dùng điểm. Bị khoá cho tới khi tích ô bên trái |
    | **Toàn hệ thống** / **Chọn phạm vi cụ thể** | Có | Nằm ở thẻ **Phạm vi áp dụng**, chọn sẵn **Toàn hệ thống**. Xem công việc [Chọn phạm vi áp dụng của chương trình](../20-khach-hang-than-thiet/chon-pham-vi-ap-dung.md) |

    *Bảng: Các trường của màn hình Tạo chương trình đổi điểm*{ .tbl-cap }

    ![Màn hình Tạo chương trình đổi điểm](img/hd_18_man_hinh_tao_doi_diem.png){ loading=lazy }

2. Nhập **Số tiền chi tiêu** trong khối **Tỷ lệ đổi điểm**. Dòng chữ xám bên dưới diễn giải lại quy tắc bạn vừa đặt.

    ![Ô Số tiền chi tiêu trong khối Tỷ lệ đổi điểm được khoanh](img/hd_19_ty_le_doi_diem.png){ loading=lazy }

3. Chọn **Thời gian bắt đầu** trong khối **Thời gian áp dụng**.

    ![Ô chọn khoảng ngày trong khối Thời gian áp dụng được khoanh](img/hd_20_thoi_gian_doi_diem.png){ loading=lazy }

4. Tích **Giá trị đơn hàng tối thiểu** trong khối **Điều kiện** rồi nhập số tiền, nếu chỉ cho dùng điểm với đơn từ một mức trở lên.

    ![Ô tích Giá trị đơn hàng tối thiểu được khoanh](img/hd_21_dieu_kien_doi_diem.png){ loading=lazy }

5. Bấm **Xác nhận** ở góc trên bên phải màn hình.

    ![Nút Xác nhận ở góc trên bên phải màn hình được khoanh](img/hd_27_nut_xac_nhan_doi_diem.png){ loading=lazy }

## Kết quả

Hệ thống báo **Tạo chương trình đổi điểm thành công** và đóng màn hình cấu hình. Ô **Chương trình đổi điểm** trên màn hình chính hiện câu tóm tắt "Thành viên có thể đổi 1 điểm để nhận ưu đãi trị giá…" kèm nhãn trạng thái.

![Màn hình Quản lý chiến dịch Loyalty sau khi tạo chương trình đổi điểm](img/hd_01_man_hinh_chinh.png){ loading=lazy }

!!! warning "Lưu ý"

    **Số tiền chi tiêu** ở đây mang ý nghĩa **ngược** với chương trình tích điểm. Ở tích điểm, đó là số tiền khách phải chi để được 1 điểm. Ở đổi điểm, đó là số tiền ưu đãi khách nhận được khi tiêu 1 điểm. Cùng một nhãn nhưng hai nghĩa khác nhau — đọc dòng diễn giải phía dưới ô nhập để chắc chắn không nhầm.


!!! warning "Lưu ý"

    Chương trình đổi điểm bắt buộc **lớn hơn 0**, khác chương trình tích điểm chỉ cần không âm. Để 0 là bị chặn với thông báo "Số tiền chi tiêu phải lớn hơn 0".


!!! warning "Lưu ý"

    Cũng như chương trình tích điểm, không kích hoạt được chương trình có **ngày bắt đầu ở tương lai** hoặc **ngày kết thúc** không lớn hơn hôm nay. Muốn khai trước cho kỳ sau thì tắt công tắc **Sử dụng chương trình đổi điểm**, lưu lại, tới ngày mới vào bật.


!!! warning "Lưu ý"

    Màn hình đổi điểm **không có** phần chọn loại tích điểm, điều kiện loại trừ và đối tượng khách hàng. Chương trình đổi điểm áp cho mọi khách có điểm, không giới hạn theo nhóm.


!!! tip "Mẹo"

    Nút đóng ở màn hình này mang nhãn **Đóng**, còn ở màn hình tích điểm là **Hủy**. Cả hai đều bỏ dữ liệu đang nhập và không lưu gì.



---

<p class="kw">Từ khóa tìm kiếm: đổi điểm, chương trình đổi điểm, tỷ lệ đổi điểm, ưu đãi, dùng điểm</p>
