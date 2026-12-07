---
title: "Hoàn tiền cho khách và chốt đơn hoàn trả"
description: "Đổi trả hàng – Hoàn tiền cho khách và chốt đơn hoàn trả"
---

# Hoàn tiền cho khách và chốt đơn hoàn trả

<span class="doc-code">Hướng dẫn 18.5.5 · Đổi trả hàng</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Bước cuối của nghiệp vụ đổi trả, sau khi đã chốt hàng trả, hàng đổi và cách xử lý quà tặng. |
| **Trước khi bắt đầu** | Bảng **Hàng hoàn trả** phải có ít nhất một mặt hàng. Chuẩn bị sẵn tiền mặt nếu hoàn bằng tiền mặt, hoặc thông tin tài khoản của khách nếu hoàn bằng chuyển khoản. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1hTbUQJK9I_dvjUgv81umIwq2WoUsbdzA/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1hTbUQJK9I_dvjUgv81umIwq2WoUsbdzA/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Đọc lại dòng **Cần thanh toán** ở khối tiền và nói rõ số tiền với khách trước khi chốt.

2. Chọn **Phương thức hoàn trả** ở cột bên phải. Hai lựa chọn như sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Tiền mặt** | Có | Lựa chọn mặc định. Bạn trả tiền mặt cho khách ngay tại quầy |
    | **Chuyển khoản** | Có | Bưu cục chuyển tiền vào tài khoản của khách. Cần thông tin tài khoản của khách |

    *Bảng: Các phương thức hoàn trả*{ .tbl-cap }

    ![Nhóm Phương thức hoàn trả với hai lựa chọn Tiền mặt và Chuyển khoản được khoanh](img/hd_13_phuong_thuc_hoan_tra.png){ loading=lazy }

3. Bấm **Đổi trả hàng** ở cuối cột bên phải.

    ![Nút Đổi trả hàng ở cuối cột bên phải màn hình đổi trả được khoanh](img/hd_14_nut_hoan_tra.png){ loading=lazy }

4. Trường hợp khách phải trả thêm tiền, hệ thống mở màn hình thanh toán. Thu tiền như một đơn bán bình thường rồi xác nhận — xem tài liệu hướng dẫn **Thu tiền đơn hàng**.

5. Trả tiền mặt cho khách, hoặc thực hiện chuyển khoản, theo phương thức bạn đã chọn.

## Kết quả

Hệ thống báo **Tạo đơn hoàn trả thành công**. Đơn hoàn trả có mã riêng và xuất hiện trong danh sách ở **Đơn hàng** › **Đơn hàng đổi trả**. Hệ quả tiếp theo phụ thuộc đơn gốc còn trong thời hạn trả hay không:

| Đơn gốc | Trạng thái đơn hoàn trả | Đã xảy ra những gì |
|---|---|---|
| Còn trong thời hạn cho phép trả | **Hoàn thành** | Hàng trả đã nhập lại kho, tiền đã hoàn, điểm tích luỹ của khách đã hoàn lại, đơn gốc đã cập nhật số lượng và tổng tiền |
| Đã quá thời hạn cho phép trả | **Chờ duyệt** | **Chưa** nhập kho, **chưa** hoàn tiền, **chưa** đổi đơn gốc. Chờ người có thẩm quyền duyệt |

*Bảng: Hệ quả của việc chốt đơn hoàn trả theo thời hạn của đơn gốc*{ .tbl-cap }

!!! warning "Lưu ý"

    Bấm **Đổi trả hàng** rồi thì đơn hoàn trả **không sửa được**. Đọc lại số tiền và danh sách hàng một lần nữa trước khi bấm.


!!! warning "Lưu ý"

    Đơn gốc **quá thời hạn trả** thì đừng trả tiền cho khách ngay sau khi chốt đơn. Kiểm cột **Trạng thái** ở **Đơn hàng** › **Đơn hàng đổi trả**: còn **Chờ duyệt** là tiền chưa được hoàn về mặt hệ thống, hàng cũng chưa vào kho. Trả tiền trước khi đơn được duyệt là quỹ thực tế lệch với sổ.


!!! warning "Lưu ý"

    Hoàn trả cũng **hoàn lại điểm tích luỹ** khách đã được cộng cho phần hàng trả. Khách đã dùng hết điểm đó thì số điểm có thể về âm cho tới khi khách mua bù — nói trước với khách để tránh thắc mắc.


!!! warning "Lưu ý"

    Báo **Tạo đơn hoàn trả thất bại** thì **chưa có gì được ghi nhận**: hàng chưa nhập kho, tiền chưa hoàn. Đừng trả tiền cho khách khi thấy thông báo này. Kiểm lại đơn ở **Đơn hàng** › **Đơn hàng đổi trả** rồi làm lại từ đầu.


!!! warning "Lưu ý"

    Việc hoàn tiền **không tự huỷ hoá đơn điện tử** của đơn gốc. Đơn gốc đã phát hành hoá đơn thì phải làm hoá đơn **điều chỉnh giảm** trên phân hệ hoá đơn điện tử. Bỏ bước này là số liệu thuế không khớp với thực tế bán.


!!! warning "Lưu ý"

    Hoàn bằng **Chuyển khoản** thì tiền chưa ra khỏi quỹ ngay lúc chốt đơn. Phải theo dõi để chuyển thật cho khách, nếu không khách mất tiền mà hệ thống đã ghi là đã hoàn.


!!! tip "Mẹo"

    In biên lai của đơn hoàn trả và giao cho khách một bản. Đây là chứng từ khách giữ để đối chiếu khi có thắc mắc về sau.



---

<p class="kw">Từ khóa tìm kiếm: hoàn tiền, phương thức hoàn trả, nút hoàn trả, chốt đơn trả, tạo đơn hoàn trả</p>
