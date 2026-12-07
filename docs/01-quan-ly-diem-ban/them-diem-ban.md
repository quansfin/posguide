---
title: "Thêm điểm bán hoặc hub mới"
description: "Quản lý điểm bán – Thêm điểm bán hoặc hub mới"
---

# Thêm điểm bán hoặc hub mới

<span class="doc-code">Hướng dẫn 01.2 · Quản lý điểm bán</span>

| Thông tin | Nội dung |
|---|---|
| **Khi nào dùng** | Khi có một điểm bán hoặc hub mới cần đưa vào hệ thống để bắt đầu bán hàng và quản lý kho. |
| **Trước khi bắt đầu** | Bạn cần quyền tạo điểm bán. Chuẩn bị trước: mã điểm bán do đơn vị cấp (quy định 6 chữ số), tên, email, số điện thoại liên hệ, và biết điểm bán trực thuộc bưu điện tỉnh, bưu điện xã nào. |
| **Ai thực hiện** | [:material-office-building: Tổng công ty](../vai-tro/tong-cong-ty.md){ .role-chip } [:material-city: Bưu điện tỉnh](../vai-tro/buu-dien-tinh.md){ .role-chip } [:material-home-city: Bưu điện xã](../vai-tro/buu-dien-xa.md){ .role-chip } |

<div class="admonition video"><p class="admonition-title">Video hướng dẫn</p><div class="video-box"><div class="video-wrap"><iframe src="https://drive.google.com/file/d/1ALnlNtdltb8kVeSoOXw_yq3tSqx58Fmo/preview" allow="autoplay; fullscreen" allowfullscreen loading="lazy" title="Video hướng dẫn"></iframe></div><p class="video-link"><a href="https://drive.google.com/file/d/1ALnlNtdltb8kVeSoOXw_yq3tSqx58Fmo/view" target="_blank" rel="noopener">Mở video trên Google Drive (xem toàn màn hình / tải về)</a></p></div></div>


## Các bước thực hiện


1. Vào **Vận hành** › **Quản lý cửa hàng**.


    **Vận hành** nằm gần cuối danh sách menu bên trái — cuộn xuống, hoặc gõ *quản lý cửa hàng* vào ô **Tìm menu** ở đầu danh sách.

    ![Đường vào chức năng: menu Vận hành rồi Quản lý cửa hàng](img/hd_00_menu.png){ loading=lazy }

2. Bấm **Thêm điểm bán** ở góc trên bên phải màn hình.

    ![Nút Thêm điểm bán trên màn hình danh sách](img/hd_03_nut_them.png){ loading=lazy }

3. Màn hình **Thêm điểm bán / hub** mở ra, ban đầu **chỉ có mục Cấp** trong nhóm **THÔNG TIN TỔ CHỨC**. Chọn một trong ba: **TCT**, **Tỉnh** hoặc **Xã**.

    Đây là cấp đơn vị sẽ quản lý điểm bán. Bạn chỉ chọn được từ cấp của mình trở xuống: người dùng Tổng công ty chọn được cả ba, người dùng cấp tỉnh chỉ chọn được **Tỉnh** và **Xã**, người dùng cấp xã chỉ chọn được **Xã**.

    ![Màn hình thêm điểm bán khi mới mở, chỉ có mục Cấp](img/hd_04_chon_cap.png){ loading=lazy }

4. Chọn xong cấp, mục **Phân loại** và toàn bộ các trường còn lại mới hiện ra. Danh sách phân loại **phụ thuộc cấp bạn vừa chọn** (xem bảng ngay dưới); hệ thống chọn sẵn phân loại đầu tiên, bạn đổi nếu cần.

    ![Màn hình thêm điểm bán sau khi đã chọn cấp Xã](img/hd_04b_ngan_them.png){ loading=lazy }

| Cấp đã chọn | Phân loại chọn được |
|---|---|
| TCT | **chỉ Hub** |
| Tỉnh | **chỉ Hub** |
| Xã | Pos mini, Pos plus, Hub |

*Bảng: Phân loại tương ứng với từng cấp*{ .tbl-cap }

| Trường | Bắt buộc | Cách nhập |
|---|---|---|
| **Cấp** | Có | Chọn **TCT**, **Tỉnh** hoặc **Xã**. Chỉ có ở màn hình thêm mới. |
| **Phân loại** | Có | Chọn theo bảng trên. Không sửa được sau khi lưu. |
| **Mã điểm bán** | Có | Mã do đơn vị cấp, tối đa 45 ký tự, không trùng điểm bán khác. Quy định là **6 ký tự**: nhập dài hơn thì hệ thống cảnh báo nhưng vẫn cho lưu. Chọn phân loại Hub thì trường đổi tên thành **Mã Hub** và không có giới hạn 6 ký tự. Không sửa được sau khi lưu. |
| **Tên điểm bán** | Có | Tối đa 200 ký tự. Chọn phân loại Hub thì trường đổi tên thành **Tên Hub**. |
| **Bưu điện tỉnh/thành phố** | Có | Đơn vị bưu điện cấp tỉnh chủ quản, hiện dạng *mã – tên*. Chỉ có khi chọn cấp **Tỉnh** hoặc **Xã**. Người dùng cấp tỉnh được điền sẵn tỉnh của mình. |
| **Bưu điện xã/phường** | Có | Đơn vị bưu điện cấp xã chủ quản, chỉ liệt kê các xã thuộc tỉnh vừa chọn. Chỉ có khi chọn cấp **Xã**. |
| **Email** | Có | Đúng dạng `ten@tenmien.vn`. |
| **Số điện thoại** | Có | Chỉ gồm chữ số. |
| **SĐT người quản lý** | Không | Số liên hệ của người phụ trách. |
| **Địa chỉ chi tiết** | Không | Gõ số nhà, đường, thôn/xóm; hệ thống gợi ý địa chỉ khớp ngay bên dưới, chọn một gợi ý để tự điền toạ độ. |
| **Tỉnh/TP** | Không | Địa giới hành chính nơi đặt điểm bán. |
| **Xã/Phường** | Không | Liệt kê theo **Tỉnh/TP** đã chọn. |
| **Vĩ độ** | Không | Số từ -90 đến 90. Thường tự điền khi chọn gợi ý địa chỉ hoặc chọn trên bản đồ. |
| **Kinh độ** | Không | Số từ -180 đến 180. Thường tự điền như **Vĩ độ**. |

*Bảng: Các trường của màn hình Thêm điểm bán / hub*{ .tbl-cap }

5. Nhập **Mã điểm bán** và **Tên điểm bán**.

6. Chọn **Bưu điện tỉnh/thành phố**, và với cấp **Xã** thì chọn thêm **Bưu điện xã/phường**.

7. Ở mục **THÔNG TIN LIÊN HỆ**, nhập **Email**, **Số điện thoại** và nếu có thì **SĐT người quản lý**.

8. Ở mục **ĐỊA CHỈ**, gõ **Địa chỉ chi tiết** rồi chọn một dòng trong danh sách gợi ý; chọn tiếp **Tỉnh/TP** và **Xã/Phường**.

    Đây là địa giới hành chính, khác với bưu điện tỉnh/xã ở bước 6 — bưu điện là đơn vị chủ quản, địa giới là nơi điểm bán đặt trụ sở.

9. Kiểm tra mục **VỊ TRÍ**. Toạ độ chưa có hoặc chưa đúng thì bấm **Chọn trên bản đồ** rồi bấm đúng vị trí, hoặc nhập tay **Vĩ độ** và **Kinh độ**.

10. Bấm **Xác nhận** ở góc dưới bên phải màn hình. Muốn bỏ ngang thì bấm **Hủy**.

    Mã điểm bán dài quá 6 ký tự thì hộp **Mã vượt quá ký tự quy định** hiện ra: bấm **Vẫn lưu** để tiếp tục, hoặc **Quay lại sửa** để đổi mã.

    ![Điểm bán mới xuất hiện đầu danh sách](img/hd_05_ket_qua_them.png){ loading=lazy }

## Kết quả

Hệ thống báo *Thêm điểm bán thành công*, màn hình nhập đóng lại, và điểm bán mới xuất hiện trong danh sách với trạng thái **Đang hoạt động**, số lượng nhân viên bằng 0. Hệ thống đồng thời tạo một đơn vị tương ứng trong cây tổ chức của chuỗi.

Với Pos mini và Pos plus, hệ thống còn **tự tạo sẵn** hai ca làm việc (**Ca sáng** 07:30–12:00, **Ca chiều** 13:00–19:00) và một quầy thu ngân **Quầy 01**, rồi mở ngay màn hình **Thiết lập điểm bán** để bạn khai tồn đầu kỳ, gán nhân viên và xếp lịch — xem [Thiết lập điểm bán mới (tồn đầu kỳ, nhân viên, lịch làm việc)](../01-quan-ly-diem-ban/thiet-lap-diem-ban.md). Hub không có bước này.

!!! warning "Lưu ý"

    **Mã điểm bán** và **Phân loại** không sửa được sau khi lưu. Chọn nhầm thì phải tạo lại điểm bán khác. Kiểm kỹ hai trường này trước khi bấm **Xác nhận**.


!!! warning "Lưu ý"

    Gõ địa chỉ mà không chọn gợi ý nào, khi bấm **Xác nhận** hệ thống tự tra toạ độ theo địa chỉ đó. Không tra được và hai ô toạ độ còn trống thì hệ thống báo *Không tìm thấy tọa độ. Vui lòng nhập vĩ độ và kinh độ thủ công.* và chưa lưu — lúc này dùng **Chọn trên bản đồ**.


!!! tip "Mẹo"

    Muốn tạo Pos mini hoặc Pos plus mà mục **Phân loại** chỉ có **Hub**, nghĩa là bạn đang chọn cấp **TCT** hoặc **Tỉnh** — hai phân loại này chỉ tạo được ở cấp **Xã**.


### Các thông báo thường gặp khi lưu không thành công

| Thông báo | Nghĩa là | Cách xử lý |
|---|---|---|
| Mã điểm bán đã tồn tại | Đã có điểm bán khác dùng mã này | Tra lại trong danh sách rồi đổi sang mã khác |
| Email không đúng định dạng | Email thiếu ký tự @ hoặc phần đuôi | Nhập lại đúng dạng `ten@tenmien.vn` |
| Số điện thoại không hợp lệ | Sai số chữ số hoặc có ký tự lạ | Nhập lại, chỉ gồm chữ số |
| Vĩ độ phải là số từ -90 đến 90 | Toạ độ nhập tay nằm ngoài khoảng hợp lệ | Dùng **Chọn trên bản đồ** thay vì nhập tay |
| Kinh độ phải là số từ -180 đến 180 | Toạ độ nhập tay nằm ngoài khoảng hợp lệ | Dùng **Chọn trên bản đồ** thay vì nhập tay |

*Bảng: Thông báo lỗi khi thêm điểm bán*{ .tbl-cap }


---

<p class="kw">Từ khóa tìm kiếm: thêm điểm bán, tạo cửa hàng mới, mở điểm bán, tạo hub, khai báo điểm bán</p>
