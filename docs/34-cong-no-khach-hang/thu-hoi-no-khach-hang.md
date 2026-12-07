---
title: "Lập phiếu thanh toán thu hồi nợ khách hàng"
description: "Công nợ khách hàng – Lập phiếu thanh toán thu hồi nợ khách hàng"
---

# Lập phiếu thanh toán thu hồi nợ khách hàng

<span class="doc-code">Hướng dẫn 34.4 · Công nợ khách hàng</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi khách mang tiền tới trả nợ và bạn cần ghi nhận số tiền đó, trừ đúng vào các khoản khách đang nợ và sinh phiếu thu vào quỹ. |
| **Trước khi bắt đầu** | Điểm bán phải đang có **ca làm việc mở** — chưa mở ca thì hệ thống chặn ngay từ đầu. Bạn cần quyền xem thông tin công nợ khách hàng, đang đứng ở thẻ **Công nợ khách hàng** của khách và khách phải có ít nhất một khoản còn nợ trong kỳ đang xem. Danh mục quỹ thu và tài khoản ngân hàng của điểm bán phải được khai báo trước. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1MGb172B9De5d-wAYX6DKNND6FK9YVH2c/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1MGb172B9De5d-wAYX6DKNND6FK9YVH2c/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Bấm **Thanh toán** ở góc phải, phía trên bảng các khoản còn nợ.

    ![Nút Thanh toán trên thẻ Công nợ khách hàng được khoanh](img/hd_14_nut_thanh_toan.png){ loading=lazy }

2. Màn hình **Thanh toán nợ khách hàng** mở ra, tiêu đề ghi tên khách và kỳ đang xem. Hệ thống đã điền sẵn thời gian, cửa hàng, nhân viên tạo phiếu và số nợ hiện tại.

    ![Màn hình lập phiếu thanh toán nợ khách hàng](img/hd_15_man_hinh_lap_phieu.png){ loading=lazy }

    Các trường trên màn hình này:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Thời gian** | Có | Hệ thống điền thời điểm hiện tại, không sửa được. |
    | **Cửa hàng** | Có | Hệ thống điền điểm bán bạn đang làm việc, không sửa được. |
    | **Nhân viên tạo phiếu** | Có | Hệ thống điền sẵn người đang đăng nhập. Chọn lại được trong danh sách nhân viên của điểm bán. |
    | **Nợ hiện tại** | Không | Chỉ đọc. Là tổng còn nợ của khách trong kỳ đang xem, đồng thời là mức trần cho số tiền thanh toán. |
    | **Số tiền thanh toán** | Có | Gõ tổng số tiền khách trả. Phải lớn hơn 0 và không vượt quá **Nợ hiện tại**. Nhập xong hệ thống tự chia tiền vào từng khoản nợ. |
    | **Phương thức thanh toán** | Có | Chọn một trong: Tiền mặt, Chuyển khoản, Thẻ VISA, Thẻ trả trước, Thanh toán bằng điểm, COD, Thanh toán tự động, Mã QR. Để sẵn **Tiền mặt**. |
    | **Tài khoản** | Có khi chuyển khoản | Chỉ hiện khi **Phương thức thanh toán** là **Chuyển khoản**. Chọn tài khoản ngân hàng của điểm bán. |
    | **Quỹ thu** | Không | Chọn quỹ nhận tiền. Bỏ trống được, và xoá lại lựa chọn được. |
    | **Thanh toán** (từng dòng trong bảng) | Có điều kiện | Sửa trực tiếp trên dòng. Không được vượt quá số ở cột **Còn nợ** của chính dòng đó. |
    | **Ghi chú** | Không | Ghi chú chung của phiếu. |
    | **Hình ảnh chứng từ đính kèm** | Không | Bấm **Thêm ảnh**. Phải là tệp ảnh, mỗi ảnh dưới 800 KB, tối đa 20 ảnh cho một phiếu. |

    *Bảng: Các trường của màn hình Thanh toán nợ khách hàng*{ .tbl-cap }

3. Kiểm tra **Nhân viên tạo phiếu**. Nếu người thu tiền không phải bạn, chọn lại đúng người trong danh sách.

4. Gõ tổng số tiền khách trả vào ô **Số tiền thanh toán**.

    ![Ô Số tiền thanh toán được khoanh](img/hd_16_so_tien_thanh_toan.png){ loading=lazy }

5. Xem lại bảng **Danh sách phiếu được thanh toán**: hệ thống đã tự chia số tiền vừa nhập vào từng khoản nợ, lần lượt từ trên xuống cho tới khi hết tiền, và tự đánh dấu các dòng được chia.

    ![Bảng danh sách phiếu được thanh toán sau khi hệ thống chia tiền, được khoanh](img/hd_17_phan_bo_tu_dong.png){ loading=lazy }

6. Muốn chia khác đi thì tích hoặc bỏ tích ở ô đầu dòng, hoặc gõ thẳng số tiền vào cột **Thanh toán** của từng dòng.

    ![Ô chọn ở đầu dòng trong bảng danh sách phiếu được khoanh](img/hd_18_chon_phieu.png){ loading=lazy }

7. Chọn **Phương thức thanh toán** đúng với cách khách trả tiền.

    ![Ô Phương thức thanh toán được khoanh](img/hd_19_phuong_thuc_thanh_toan.png){ loading=lazy }

8. Chọn **Quỹ thu** sẽ nhận số tiền này.

    ![Ô Quỹ thu được khoanh](img/hd_20_quy_thu.png){ loading=lazy }

9. Nhập **Ghi chú** nếu cần.

10. Bấm **Thêm ảnh** để đính kèm ảnh chứng từ.

    ![Ô Ghi chú và nút Thêm ảnh được khoanh](img/hd_21_ghi_chu_va_anh.png){ loading=lazy }

11. Bấm **Lưu** ở góc trên bên phải.

    ![Nút Lưu ở góc trên bên phải được khoanh](img/hd_22_nut_luu.png){ loading=lazy }

## Kết quả

Hệ thống báo **Thêm thành công**, đóng màn hình lập phiếu và tải lại số liệu công nợ. Số còn nợ của các khoản vừa thu giảm đúng số tiền đã chia, và một phiếu thu mang nội dung **Thu hồi nợ** được sinh ra theo phương thức thanh toán và quỹ thu bạn đã chọn.

!!! warning "Lưu ý"

    Chọn **Chuyển khoản** thì màn hình hiện thêm ô **Tài khoản** — phải chọn tài khoản ngân hàng của điểm bán, nếu không phiếu thu sẽ không biết tiền vào đâu.

    ![Ô Tài khoản hiện ra khi chọn phương thức Chuyển khoản, được khoanh](img/hd_23_tai_khoan_ngan_hang.png){ loading=lazy }


!!! warning "Lưu ý"

    Điểm bán chưa mở ca làm việc thì hệ thống chặn ngay và báo **Yêu cầu mở ca làm việc mới để thao tác bán hàng**. Không có khoản nợ nào bị trừ, cũng không có phiếu thu nào được tạo — mở ca rồi lập lại phiếu từ đầu.


!!! warning "Lưu ý"

    Tổng số tiền chia ra không được vượt quá số nợ hiện tại của khách. Vượt thì hệ thống báo **Số tiền trả lớn hơn số tiền nợ** và **không ghi nhận bất kỳ thay đổi nào** — không có chuyện trừ được một phần rồi mới dừng.


!!! warning "Lưu ý"

    Nếu bạn không tích chọn dòng nào mà chỉ nhập tổng số tiền, hệ thống tự trừ nợ lần lượt từ khoản phát sinh xa nhất. Muốn thu đúng một khoản cụ thể, hãy tích chọn dòng đó thay vì tin vào cách chia mặc định.


!!! warning "Lưu ý"

    Bấm **Hủy** hoặc đóng màn hình sẽ bỏ toàn bộ nội dung đang nhập, kể cả ảnh đã đính kèm. Không có bản nháp nào được giữ lại.


!!! tip "Mẹo"

    Tích chọn một dòng sẽ gán ngay số tiền thu bằng đúng số còn nợ của dòng đó; bỏ tích sẽ đưa số tiền thu của dòng về không. Đây là cách nhanh nhất khi khách trả trọn một khoản.



---

<p class="kw">Từ khóa tìm kiếm: thu hồi nợ, thanh toán nợ khách hàng, khách trả nợ, lập phiếu thu nợ, trừ nợ khách</p>
