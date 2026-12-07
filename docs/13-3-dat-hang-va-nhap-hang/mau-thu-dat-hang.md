---
title: "Cấu hình mẫu thư đặt hàng và xem lịch sử gửi thư"
description: "Đặt hàng và nhập hàng – Cấu hình mẫu thư đặt hàng và xem lịch sử gửi thư"
---

# Cấu hình mẫu thư đặt hàng và xem lịch sử gửi thư

<span class="doc-code">Hướng dẫn 13.3.2 · Đặt hàng và nhập hàng</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi bạn muốn đổi lời văn thư gửi nhà cung cấp cho đơn vị mình, hoặc khi cần kiểm xem một đơn đã gửi thư tới nhà cung cấp chưa và gửi lại nếu lần trước hỏng. |
| **Trước khi bắt đầu** | Cấu hình mẫu thư cần quyền cấu hình template email đơn đặt hàng. Xem lịch sử gửi cần quyền xem lịch sử gửi email, gửi lại cần quyền gửi lại email. Khối lịch sử gửi chỉ xuất hiện trên phiếu đã tới bước gửi nhà cung cấp. |
| **Ai thực hiện** | [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1cJRrzJTM6VlW-dC_oqOuU3vgK-4_ORlo/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1cJRrzJTM6VlW-dC_oqOuU3vgK-4_ORlo/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Kho hàng** › **Đặt hàng NCC**, rồi bấm **Template email đặt hàng** ở góc trên bên phải.

    ![Nút Template email đặt hàng ở góc trên bên phải được khoanh](img/hd_14_nut_template.png){ loading=lazy }

2. Đọc dải giải thích **Template áp dụng theo cấp của nhà cung cấp** và bảng **Danh sách template** để biết đơn vị mình đang dùng bản nào.

    ![Bảng Danh sách template và dải giải thích phân cấp](img/hd_15_danh_sach_template.png){ loading=lazy }

3. Bấm **Thêm template** ở góc trên bên phải để khai bản mới, hoặc bấm biểu tượng bút chì ở cột **Thao tác** để sửa bản đã có.

    ![Nút Thêm template được khoanh](img/hd_16_nut_them_template.png){ loading=lazy }

    Màn hình biểu mẫu mở ra với các trường sau:

    | Trường | Bắt buộc | Cách nhập |
    |---|---|---|
    | **Áp dụng cho** | Có | Chọn **Nhà cung cấp cấp Tổng công ty** hoặc **Nhà cung cấp của Bưu điện tỉnh**. Không đổi được khi đang sửa bản đã tạo |
    | **Bưu điện tỉnh áp dụng** | Có, khi áp dụng cho nhà cung cấp của Bưu điện tỉnh | Chỉ hiện với người dùng Tổng công ty; chọn đơn vị từ cây tổ chức. Không sửa được khi đang cập nhật bản đã tạo |
    | **Mã đơn vị tỉnh** | Không | Thay cho ô trên với người dùng cấp tỉnh; gõ mã đơn vị, ví dụ 010000. Không sửa được khi đang cập nhật bản đã tạo |
    | **Tên template** | Có | Tên để phân biệt các bản của cùng một đơn vị, không xuất hiện trong thư gửi đi. Bỏ trống báo "Vui lòng nhập tên template" |
    | **Tiêu đề thư** | Có | Gõ một dòng, chèn tham số bằng cách bấm hoặc kéo thả từ khối **Tham số dùng được**. Bỏ trống báo "Vui lòng nhập tiêu đề thư" |
    | **Nội dung thư** | Có | Soạn nội dung có định dạng, chèn tham số cùng cách với tiêu đề. Chi tiết mặt hàng luôn được gửi kèm dưới dạng tệp Excel nên không cần đưa vào nội dung. Bỏ trống báo "Vui lòng nhập nội dung thư" |
    | **Trạng thái** | Không | Bật là **Đang dùng**, tắt là **Đang tắt**. Bật bản này sẽ tự tắt bản đang dùng của cùng đơn vị |

    *Bảng: Các trường của màn hình biểu mẫu mẫu thư đặt hàng*{ .tbl-cap }

4. Bấm một tham số trong khối **Tham số dùng được** bên phải để chèn vào ô đang soạn, hoặc kéo thả tham số vào đúng vị trí muốn đặt.

    ![Khối Tham số dùng được bên phải biểu mẫu được khoanh](img/hd_17_tham_so.png){ loading=lazy }

5. Chuyển sang thẻ **Xem trước** để đọc thử thư với dữ liệu mẫu, rồi quay lại thẻ **Soạn thảo** nếu cần sửa.

    ![Thẻ Xem trước của biểu mẫu mẫu thư](img/hd_18_xem_truoc.png){ loading=lazy }

6. Bấm **Xác nhận** ở cuối biểu mẫu để lưu.

    ![Nút Xác nhận ở cuối biểu mẫu được khoanh](img/hd_19_nut_xac_nhan_template.png){ loading=lazy }

7. Để kiểm việc gửi thư của một đơn, mở màn hình chi tiết đơn đó rồi cuộn tới khối **Lịch sử gửi email cho nhà cung cấp**. Bảng liệt kê từng lần gửi, mới nhất lên đầu.

    ![Khối Lịch sử gửi email cho nhà cung cấp trên màn hình chi tiết phiếu](img/hd_20_lich_su_gui_email.png){ loading=lazy }

8. Lần gửi gần nhất hỏng thì bấm **Gửi lại file đến NCC** phía trên bảng để dựng lại thư từ dữ liệu phiếu hiện tại và gửi ngay.

    ![Nút Gửi lại file đến NCC và nút Tải lại phía trên bảng lịch sử được khoanh](img/hd_21_nut_gui_lai.png){ loading=lazy }

!!! tip "Mẹo"

    Ở danh sách đơn đặt hàng, tích chọn một hoặc nhiều đơn ở trạng thái đã xác nhận, đã gửi hoặc nhà cung cấp đã xác nhận rồi bấm **Gửi file đến NCC** để gửi lại tệp đơn qua email tới mọi địa chỉ nhận đơn của nhà cung cấp. Màn hình **Kết quả gửi file đến nhà cung cấp** cho biết từng đơn gửi tới email nào và thành công hay không.


## Kết quả

Sau khi lưu mẫu thư, hệ thống báo thêm hoặc cập nhật template thành công và bảng danh sách hiện bản mới với trạng thái tương ứng. Sau khi gửi lại thư, bảng lịch sử có thêm một dòng với **Lần gửi** tăng thêm một và trạng thái **Đã gửi**.

!!! warning "Lưu ý"

    Mẫu thư phân cấp theo **cấp của nhà cung cấp**, không theo cấp của người lập phiếu. Nhà cung cấp cấp Tổng công ty dùng mẫu của Tổng công ty; nhà cung cấp của Bưu điện tỉnh dùng mẫu của chính tỉnh đó. Cấp tỉnh không sửa được mẫu cấp Tổng công ty và không sửa được mẫu của tỉnh khác.


!!! warning "Lưu ý"

    Mẫu cấp Tổng công ty **không có nút xoá** vì đó là bản dùng chung cho các tỉnh chưa cấu hình riêng. Xoá mẫu của tỉnh thì tỉnh đó quay về dùng mẫu cấp Tổng công ty.


!!! warning "Lưu ý"

    Địa chỉ nhận thư **chỉ** lấy từ email đặt hàng khai trong hồ sơ nhà cung cấp. Nhà cung cấp chưa có email đặt hàng thì hệ thống không gửi, ghi một dòng lịch sử trạng thái **Chưa có email đặt hàng** kèm dải cảnh báo, và **phiếu vẫn chuyển sang Đã gửi NCC**. Bổ sung email cho nhà cung cấp rồi quay lại bấm **Gửi lại file đến NCC**.


!!! warning "Lưu ý"

    Gửi thư thất bại **không chặn** việc chuyển phiếu sang **Đã gửi NCC**. Hệ thống chỉ ghi lại kết quả thất bại kèm nguyên nhân, nên sau khi gửi đơn hãy mở khối lịch sử kiểm lại thay vì mặc định là thư đã tới nơi.


!!! warning "Lưu ý"

    Mỗi đơn vị lưu được nhiều bản mẫu thư nhưng chỉ **một bản đang dùng**. Bấm biểu tượng dấu tích ở cột **Thao tác** để chuyển sang dùng bản khác; bản đang dùng cũ sẽ tự tắt.


!!! tip "Mẹo"

    Luôn chèn tham số bằng cách bấm hoặc kéo thả từ khối bên phải, đừng gõ tay. Gõ sai tên tham số thì thư gửi đi in ra nguyên chuỗi thay vì số phiếu và tên đơn vị thật.


!!! tip "Mẹo"

    Tệp bảng tính đính kèm giữ **đúng đơn vị tính trên phiếu**, không quy đổi về đơn vị gốc, nên nhà cung cấp đối chiếu được trực tiếp với chứng từ bạn nhìn thấy.



---

<p class="kw">Từ khóa tìm kiếm: template email đặt hàng, mẫu thư, tham số, lịch sử gửi email, gửi lại email</p>
