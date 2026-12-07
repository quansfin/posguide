---
title: "Lập phiếu chuyển kho"
description: "Nhập, xuất và chuyển kho – Lập phiếu chuyển kho"
---

# Lập phiếu chuyển kho

<span class="doc-code">Hướng dẫn 04.3.6 · Nhập, xuất và chuyển kho</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi cần điều chuyển hàng giữa hai kho — hai kho trong cùng điểm bán, từ điểm bán này sang điểm bán khác, hoặc từ kho tỉnh này sang kho tỉnh khác. |
| **Trước khi bắt đầu** | Bạn cần quyền tạo phiếu chuyển kho. Hàng còn đủ tồn khả dụng ở kho nguồn. Biết trước kho nhận và có thống nhất với đơn vị nhận, vì họ phải xác nhận phiếu. |
| **Ai thực hiện** | [:material-storefront: Điểm bán](../vai-tro/diem-ban.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1Xkc2taSMQjh4bBm2cInVL8IXPR3e17-d/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1Xkc2taSMQjh4bBm2cInVL8IXPR3e17-d/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Kho hàng** › **Chuyển kho**, bấm **Chuyển kho** ở góc trên bên phải.

    ![Nút Chuyển kho](img/hd_28_nut_chuyen_kho.png){ loading=lazy }

2. Màn hình **Phiếu chuyển kho** mở ra. Nhập các trường theo bảng dưới.

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Kho chuyển** | Có | Chọn kho xuất hàng. Đổi kho chuyển sau khi đã thêm hàng thì danh sách hàng đã chọn bị xoá, hệ thống hỏi xác nhận trước. |
| **Kho nhận** | Có | Chọn kho nhận hàng; phải khác kho chuyển. Người dùng cấp tỉnh thấy được cả kho của **tỉnh khác** để chuyển hàng giữa hai tỉnh. Kho đã tắt không hiện trong danh sách. |
| **Mã hoá đơn / chứng từ** | Có | Gõ mã chứng từ của lần chuyển này. |
| **Người tạo phiếu** | Có | Mặc định là người đang đăng nhập; đổi được sang nhân viên khác. |
| **Thời gian tạo phiếu** | — | Hệ thống tự điền thời điểm hiện tại, không sửa được. |
| **Xuất kho ngay khi tạo phiếu (hàng đi đường)** | Không | Tích chọn thì hàng bị trừ tồn kho nguồn ngay, không chờ kho nhận xác nhận. Không tích thì tồn chỉ được giữ chỗ, trừ khi kho nhận xác nhận. |
| **Ghi chú** | Không | Diễn giải thêm cho phiếu. |
| **Ảnh đính kèm** | Không | Ảnh biên bản, hàng hoá lúc đóng gói. |

*Bảng: Các trường của màn hình Phiếu chuyển kho*{ .tbl-cap }

   ![Khối thông tin phiếu chuyển kho](img/hd_29_thong_tin_chuyen_kho.png){ loading=lazy }

3. Ở khối **Thông tin sản phẩm**, tìm và chọn hàng cần chuyển, rồi nhập số lượng cho từng dòng. Hàng quản lý theo lô hoặc serial thì chọn đúng lô và serial xuất.

    ![Thêm hàng vào phiếu chuyển kho](img/hd_30_them_hang_chuyen.png){ loading=lazy }

4. Đối chiếu khối **Bảng tính giá trị**: **Tổng số lượng chuyển** và **Tổng tiền chuyển**.

    ![Bảng tính giá trị phiếu chuyển](img/hd_31_bang_tinh_gia_tri.png){ loading=lazy }

5. Bấm **Tạo phiếu** ở góc dưới bên phải.

    ![Nút Tạo phiếu](img/hd_32_nut_tao_phieu_chuyen.png){ loading=lazy }

## Kết quả

Hệ thống hiện thông báo *Tạo phiếu chuyển kho thành công*. Phiếu xuất hiện trong danh sách **Chuyển kho** với trạng thái **Đã chuyển** khi bạn nhìn từ điểm chuyển, và **Chờ xác nhận** khi điểm nhận nhìn vào. Với chế độ hàng đi đường, tồn kho nguồn giảm ngay và phần hàng đó được theo dõi là hàng đang đi đường.

!!! warning "Lưu ý"

    Hai chế độ chuyển khác nhau ở thời điểm trừ tồn và ảnh hưởng tới giá vốn. **Xuất kho ngay (hàng đi đường)**: trừ tồn ngay, việc nhập kho ở điểm nhận không làm thay đổi giá vốn bình quân của phần hàng đang chuyển. **Không tích chọn**: chưa trừ tồn, việc nhập kho sẽ làm thay đổi giá vốn bình quân với cả phần hàng đang chuyển. Chọn sai chế độ là số liệu giá vốn hai bên lệch nhau.


!!! warning "Lưu ý"

    Chuyển kho **luôn bị chặn khi vượt tồn khả dụng** ở kho chuyển, kể cả khi điểm bán được cấu hình cho bán âm. Bán âm chỉ áp cho bán hàng; muốn chuyển thì nhập bù tồn trước.


!!! warning "Lưu ý"

    Chuyển hàng **giữa hai tỉnh** sinh công nợ nội bộ tỉnh – tỉnh và hoá đơn nội bộ ghi nhãn **Tỉnh → Tỉnh**. Kế toán hai tỉnh theo dõi khoản này ở màn hình **Công nợ nội bộ**.


!!! warning "Lưu ý"

    Sản phẩm chưa xác định được giá vốn (ví dụ hàng giá tiêu chuẩn chưa khai giá, hoặc thiếu tồn lô) thì hệ thống hiện hộp **Chưa xác định được giá vốn** kèm danh sách sản phẩm và không tạo phiếu. Khai giá hoặc kiểm lại tồn lô rồi làm lại.


!!! warning "Lưu ý"

    Giá gốc của lô được **giữ nguyên** khi chuyển kho; hệ thống không tính lại theo giá bình quân của kho nhận. Nhờ vậy việc di chuyển hàng không sinh lãi lỗ ảo.


!!! warning "Lưu ý"

    Nút **Tạo phiếu** chỉ bấm được khi đã có ít nhất một dòng hàng. Chưa chọn kho chuyển thì khối **Thông tin sản phẩm** chưa cho tìm hàng.


!!! tip "Mẹo"

    Phiếu vừa lập vẫn chưa vào tồn kho nhận. Hàng chỉ thực sự vào kho nhận sau khi bên đó làm công việc *Xác nhận nhận hàng chuyển kho* — nhớ nhắc đơn vị nhận xác nhận, nếu không phiếu treo ở trạng thái chờ.



---

<p class="kw">Từ khóa tìm kiếm: lập phiếu chuyển kho, điều chuyển hàng, chuyển hàng sang điểm bán khác, hàng đi đường</p>
